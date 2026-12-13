#!/usr/bin/env python3
"""D34 cut scan: a cheap two-phase look at a whole cut before the long checks (Sam, 13 Dec 2026: "If something can
improve our workflow then use it"; also his ask to spend fewer tokens).

Phase 1, one ffmpeg pass over the cut (picture at 480 px), no Python per frame: scene changes (scdet), held picture
(freezedetect), black (blackdetect), quiet sound (silencedetect) and loudness over time (ebur128). Written to
OUT/map.json.
Phase 2, frames only where they are needed:
  OUT/sentences_NN.jpg  one frame per spoken sentence (its middle), captioned with its first words: the whole chapter
                        on two or three sheets, the first thing to look at after a render (cheaper than every 0.5 s sheet)
  OUT/windows/win_NN.jpg  5 frames a second around each flagged span (held picture, black, loud jump), nothing else
The every-0.5 s sheets and the signed watch (D27/D28) still follow; this catches broken cuts before that long pass.

Findings (FAIL blocks the gate, WARN is answered in the hand-off):
  K1 length    picture and sound lengths differ by more than 0.1 s, or the cut's length differs from META's end    FAIL
  K2 no sound  a cut with no audio stream (unless --draft)                                                         FAIL
  K3 black     black for 0.15 s or more that no META shot plans (transition_in "black", or a shot of type "black") FAIL
  K4 held      the picture does not change for over --held-max s (default 2.5)                                      WARN
  K5 quiet     sound under -50 dBFS for 0.8 s or more while the picture runs                                       WARN
  K6 jump      short-term loudness 8 LU or more above the chapter's integrated loudness                            WARN
usage: cut-scan.py CUT.mp4 --out DIR [--meta chN_meta.json] [--words words.json] [--held-max 2.5] [--draft]
"""
import argparse, json, os, re, subprocess, sys
from PIL import Image, ImageDraw

ap = argparse.ArgumentParser()
ap.add_argument("cut"); ap.add_argument("--out", required=True); ap.add_argument("--meta"); ap.add_argument("--words")
ap.add_argument("--words-offset", type=float, default=0.0, help="add to word times (chapter timeline -> film time, e.g. the card)")
ap.add_argument("--held-max", type=float, default=2.5); ap.add_argument("--draft", action="store_true")
a = ap.parse_args()
os.makedirs(os.path.join(a.out, "windows"), exist_ok=True)


def probe(kind):
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", kind, "-show_entries", "stream=duration", "-of", "csv=p=0", a.cut],
                       capture_output=True, text=True).stdout.strip().split("\n")[0]
    return float(r) if r and r != "N/A" else None


vdur, adur = probe("v:0"), probe("a:0")
fails, warns = [], []
if adur is None and not a.draft: fails.append("K2 the cut has no sound (set --draft / DRAFT=1 for a picture draft)")

# ---- phase 1: one pass
vf = f"[0:v]scale=480:-2,scdet=threshold=12,freezedetect=n=0.003:d={a.held_max},blackdetect=d=0.15:pix_th=0.06[v]"
af = "[0:a]silencedetect=n=-50dB:d=0.8,ebur128[a]"
cmd = ["ffmpeg", "-hide_banner", "-nostats", "-i", a.cut, "-filter_complex", vf + (";" + af if adur else ""),
       "-map", "[v]"] + (["-map", "[a]"] if adur else []) + ["-f", "null", "-"]
log = subprocess.run(cmd, capture_output=True, text=True).stderr
num = r"(-?[\d.]+)"
cuts = [float(x) for x in re.findall(r"lavfi\.scd\.time: " + num, log)]
pairs = lambda s, e: list(zip([float(x) for x in re.findall(s + r":\s*" + num, log)], [float(x) for x in re.findall(e + r":\s*" + num, log)]))
freezes = pairs(r"freeze_start", r"freeze_end")
blacks = [(float(s), float(e)) for s, e in re.findall(r"black_start:" + num + r" black_end:" + num, log)]
silences = pairs(r"silence_start", r"silence_end")
st = [(float(t), float(s)) for t, s in re.findall(r"t:\s*" + num + r"\s+TARGET.*?S:\s*" + num, log)]
im = re.findall(r"I:\s+" + num + r" LUFS", log); I = float(im[-1]) if im else None
starts = re.findall(r"freeze_start:\s*" + num, log)
if len(starts) > len(freezes): freezes.append((float(starts[-1]), vdur))          # held to the very end

# ---- findings
meta = json.load(open(a.meta)) if a.meta else None
if adur and vdur and abs(adur - vdur) > 0.1: fails.append(f"K1 picture {vdur:.2f} s but sound {adur:.2f} s")
if meta and meta.get("end") and vdur and abs(meta["end"] - vdur) > 0.1: fails.append(f"K1 cut is {vdur:.2f} s, META says {meta['end']:.2f} s")
planned = []
for s in (meta or {}).get("shots", []):
    if s.get("type") == "black": planned.append((s["t0"], s["t0"] + s["dur"]))
    tr = s.get("transition_in") or {}
    if tr.get("kind") == "black": planned.append((s["t0"] - 0.6, s["t0"] + tr.get("dur", 0.5) + 0.2))
for b0, b1 in blacks:
    if not any(p0 - 0.2 <= b0 and b1 <= p1 + 0.2 for p0, p1 in planned):
        fails.append(f"K3 black {b0:.2f}-{b1:.2f} s that no shot plans")
for f0, f1 in freezes:
    warns.append(f"K4 picture held {f0:.2f}-{f1:.2f} s ({f1 - f0:.1f} s): something should be acting (M1)")
for s0, s1 in silences:
    if vdur and s0 < vdur - 0.5: warns.append(f"K5 quiet {s0:.2f}-{s1:.2f} s ({s1 - s0:.1f} s)")
jumps = []
if I is not None:
    for t, s in st:
        if s > I + 8 and (not jumps or t - jumps[-1][1] > 1.0): jumps.append([t, t])
        elif s > I + 8: jumps[-1][1] = t
    for j0, j1 in jumps: warns.append(f"K6 loud {j0:.1f}-{j1:.1f} s: short-term loudness 8 LU over the chapter's {I:.1f} LUFS")


def grab(t, w):
    p = os.path.join(a.out, "_g.jpg")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{max(0, t):.3f}", "-i", a.cut, "-frames:v", "1", "-vf", f"scale={w}:-2", p], check=True)
    return Image.open(p).copy()


def sheet(tiles, path, cols, w):
    h = tiles[0][0].height; rows = (len(tiles) + cols - 1) // cols
    S = Image.new("RGB", (cols * w, rows * (h + 22)), (18, 18, 18)); d = ImageDraw.Draw(S)
    for i, (im_, cap) in enumerate(tiles):
        x, y = (i % cols) * w, (i // cols) * (h + 22); S.paste(im_, (x, y + 22)); d.text((x + 4, y + 5), cap[:60], fill=(235, 235, 235))
    S.save(path, quality=85)


# ---- phase 2a: a frame per sentence
n_sent = 0
if a.words:
    wj = json.load(open(a.words)); words = [[w, x + a.words_offset, y + a.words_offset] for w, x, y in (wj["words"] if isinstance(wj, dict) else wj)]
    sents, cur = [], []
    for w in words:
        cur.append(w)
        if re.search(r"[.!?]['\"”’)]*$", w[0]): sents.append(cur); cur = []
    if cur: sents.append(cur)
    tiles = [(grab((s[0][1] + s[-1][2]) / 2, 320), f"{s[0][1]:6.1f}s  " + " ".join(x[0] for x in s[:7])) for s in sents]
    for k in range(0, len(tiles), 30):
        sheet(tiles[k:k + 30], os.path.join(a.out, f"sentences_{k // 30 + 1:02d}.jpg"), 5, 320)
    n_sent = len(tiles)
# ---- phase 2b: dense frames only around flagged spans
spans = [(f0, f1, "held") for f0, f1 in freezes] + [(b0, b1, "black") for b0, b1 in blacks] + [(j0, j1, "loud") for j0, j1 in jumps]
for k, (s0, s1, why) in enumerate(sorted(spans)[:24]):
    t0, t1 = max(0, s0 - 0.6), min(vdur or s1, s1 + 0.6); n = min(30, max(4, int((t1 - t0) * 5)))
    sheet([(grab(t0 + (t1 - t0) * i / max(1, n - 1), 256), f"{why} {t0 + (t1 - t0) * i / max(1, n - 1):.2f}s") for i in range(n)],
          os.path.join(a.out, "windows", f"win_{k + 1:02d}.jpg"), 6, 256)
if os.path.exists(os.path.join(a.out, "_g.jpg")): os.remove(os.path.join(a.out, "_g.jpg"))

out = {"cut": a.cut, "video_s": vdur, "audio_s": adur, "integrated_lufs": I, "scene_changes": cuts, "held": freezes, "black": blacks,
       "quiet": silences, "loud_jumps": jumps, "fails": fails, "warns": warns}
json.dump(out, open(os.path.join(a.out, "map.json"), "w"), indent=1)
print(f"  map: {len(cuts)} scene changes, {len(freezes)} held, {len(blacks)} black, {len(silences)} quiet, {len(jumps)} loud jumps"
      f"{f', integrated {I:.1f} LUFS' if I is not None else ''}; {n_sent} sentence frames, {len(spans)} flagged windows -> {a.out}")
for w in warns: print("  WARN " + w)
for f in fails: print("  FAIL " + f)
print("  ok" if not fails else "  FAIL D34")
sys.exit(1 if fails else 0)
