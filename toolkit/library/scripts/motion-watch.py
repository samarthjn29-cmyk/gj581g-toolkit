#!/usr/bin/env python3
"""D27 motion watch-through (CHANNEL_RULEBOOK.md, section G; Sam, 13 Dec 2026, on the ch5 v3 draft: "extremely bad work").

Still frames missed flying dust, sideways wipes, tilted cards, late underlines and long pauses: they only show when the
film plays. This script watches the cut in motion before any reviewer or Sam sees it, and prepares the sheets for the
human watch that follows.

usage: motion-watch.py CUT.mp4 --out DIR [--meta ch5_meta.json] [--words words.json] [--allow 12.0-14.5,...]
                       [--start 0] [--end END] [--pause-max 0.65] [--marking 38,70,160]
       motion-watch.py --signoff DIR/WATCH.md        (D28: fails until every shot row has a verdict and none says FIX)

Measures (FAIL blocks the cut; WARN must be answered in the hand-off):
  W1 sweep      a change front that travels across the frame (wipe, slide, tear, lift, whip), at a cut or inside a shot  FAIL
  W2 particles  many small isolated specks moving in a held shot (dust, motes, flying fibres)                           FAIL
  W3 tilt       a long straight edge 2-25 degrees off the frame's axes on a settled frame (a print laid crooked)        WARN
  W4 pauses     a gap between spoken words over 0.6 s (unless inside --allow or a meta shot marked "breath")             FAIL
                digital silence in the mix (below -70 dBFS for 0.2 s+) while the picture runs                         FAIL
  W5 underline  word-synced ink (cobalt underline, or words arriving on a card) that runs ahead of or behind the voice  FAIL
                (needs --meta with text items {"kind": "underline"|..., "anim": "words", "box": [...], "spoken": text})
  W6 colours    a colour the narration names (red, yellow, blue, green ...) not visible at its word                    WARN
  W7 cuts       transitions found in the picture: how many, how long, which kind (sweep / dissolve / other)            report
Writes DIR/sheets/sheet_NN.jpg (a frame every 0.5 s, labelled), DIR/cuts/cut_NN.jpg (every cut at full frame rate,
-3 to +12 frames) and DIR/WATCH.md (findings plus one sign-off row per shot for the person or agent who watches it).
Meta fields it reads: shot "breath": true (a planned long pause); shot "w2_exempt": "why" (real footage of dots, e.g.
a magnified screen, judged at the watch instead); text item "voice": the words as spoken when the page wording differs;
text item "w5_exempt": "why" (checked by eye). Shots with a camera move turn a W5 mismatch into a WARN.
Needs only numpy, Pillow and ffmpeg.
"""
import argparse, json, os, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

COBALT = np.array([38, 70, 160], np.float32)        # doc_test.COBALT, the film's marking colour (9 Dec 2026)
PAUSE_MAX = 0.65   # 'about 0.6 s' (13 Dec 2026); the 160 wpm pacer's 0.63 s sentence gap passes
COLOUR_WORDS = {  # hue ranges in degrees
    "red": [(345, 360), (0, 15)], "scarlet": [(345, 360), (0, 15)], "crimson": [(330, 360), (0, 10)],
    "orange": [(15, 40)], "yellow": [(40, 70)], "green": [(75, 165)], "teal": [(160, 195)], "cyan": [(170, 200)],
    "blue": [(195, 255)], "violet": [(255, 290)], "purple": [(265, 300)], "pink": [(300, 345)], "magenta": [(285, 330)]}


def font(n):
    for p in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",):
        if os.path.exists(p): return ImageFont.truetype(p, n)
    return ImageFont.load_default()


def decode(path, fps, w, h, gray=False, t0=0.0, t1=None):
    vf = f"fps={fps},scale={w}:{h}" if fps else f"scale={w}:{h}"
    cmd = ["ffmpeg", "-v", "error", "-ss", str(t0)] + (["-to", str(t1)] if t1 else []) + ["-i", path, "-vf", vf,
           "-f", "rawvideo", "-pix_fmt", "gray" if gray else "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout
    c = 1 if gray else 3
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w) if gray else np.frombuffer(raw, np.uint8).reshape(-1, h, w, c)


def probe(path):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,r_frame_rate:format=duration",
                          "-of", "json", path], capture_output=True, check=True).stdout
    j = json.loads(out); fps = 30.0; audio = False
    for s in j["streams"]:
        if s["codec_type"] == "video": n, d = s["r_frame_rate"].split("/"); fps = float(n) / float(d)
        if s["codec_type"] == "audio": audio = True
    return fps, float(j["format"]["duration"]), audio


# ---------------------------------------------------------------- cuts and transitions (W1, W7)
def find_changes(g, fps):
    """g: full-rate gray frames (N,90,160). Returns hard cuts and transition runs as (start_frame, end_frame).
    Measured on a 40x22 pooled copy so grain and riso 'on twos' redraws don't read as cuts."""
    p = g[:, :88, :].reshape(len(g), 22, 4, 40, 4).astype(np.float32).mean((2, 4))
    d = np.abs(np.diff(p, axis=0)).mean((1, 2))
    med = np.array([np.median(d[max(0, i - 15):i + 16]) for i in range(len(d))])
    cuts, runs = [], []
    hot = d > np.maximum(2.5, 3.0 * med)
    hot[1:-1] |= hot[:-2] & hot[2:]          # riso moves on twos: a still frame between two changes stays in the run
    i = 0
    while i < len(d):
        if hot[i]:
            j = i
            while j + 1 < len(d) and hot[j + 1]: j += 1
            total = np.abs(p[j + 1] - p[i]).mean(); first = d[i]
            if first > max(15.0, 5 * med[i]) and first >= 0.6 * d[i:j + 1].sum():
                cuts.append((i, i + 1))                       # a hard cut (any settle after it is the next shot's arrival)
            elif first > max(15.0, 5 * med[i]) and j - i + 1 <= 2: cuts.append((i, i + 1))
            elif j - i + 1 >= 3 and total > 10: runs.append((i, j + 1))
            i = j + 1; continue
        i += 1
    return cuts, runs, d


def sweep_kind(g, a, b):
    """Is the change between frames a..b a front travelling across the frame? Returns (is_sweep, direction, travel)."""
    W, H = g.shape[2], g.shape[1]; cx, cy, conc = [], [], []
    for k in range(a, b):
        m = np.abs(g[k + 1].astype(np.int16) - g[k].astype(np.int16)).astype(np.float32)
        col, row = m.sum(0), m.sum(1); tot = col.sum() + 1e-6
        cx.append((col * np.arange(W)).sum() / tot / W); cy.append((row * np.arange(H)).sum() / tot / H)
        top = np.sort(col)[::-1][:max(1, W // 5)].sum() / tot; topr = np.sort(row)[::-1][:max(1, H // 5)].sum() / tot
        conc.append(max(top, topr))
    cx, cy, conc = np.array(cx), np.array(cy), np.array(conc)
    if len(cx) < 3: return False, "", 0.0
    t = np.arange(len(cx))
    for arr, name in ((cx, "sideways"), (cy, "vertical")):
        travel = arr.max() - arr.min()
        r = np.corrcoef(t, arr)[0, 1] if arr.std() > 1e-6 else 0
        if travel > 0.35 and abs(r) > 0.85 and np.median(conc) > 0.45:
            return True, name, float(travel)
    return False, "", 0.0


# ---------------------------------------------------------------- particles (W2)
def _pool(f):
    a = f.astype(np.float32)
    return (a[0::2, 0::2] + a[1::2, 0::2] + a[0::2, 1::2] + a[1::2, 1::2]) / 4   # 240x135, grain averaged down


def _specks_mask(m):
    H, W = m.shape; c = 6; h, w = H // c, W // c
    cells = m[:h * c, :w * c].reshape(h, c, w, c).sum((1, 3))
    sparse = (cells >= 1) & (cells <= 6); busy = cells > 0
    nb = np.zeros_like(cells)
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            if dy or dx: nb += np.roll(np.roll(busy, dy, 0), dx, 1)
    return int((sparse & (nb <= 1)).sum())


def specks(f0, f1, compensate=False):
    """Count isolated small moving specks between two gray frames (480x270), ignoring film grain. With compensate,
    the camera's own push / pull / pan is matched first, so fine texture sliding under a camera move is not a speck."""
    a, b = _pool(f0), _pool(f1)
    if not compensate: return _specks_mask(np.abs(b - a) > 28)
    H, W = a.shape; best = None
    for sc in (1.0, 1.004, 0.996, 1.008, 0.992, 1.015, 0.985):
        A = a if sc == 1.0 else np.asarray(Image.fromarray(a).resize((round(W * sc), round(H * sc)), Image.BILINEAR))
        if sc != 1.0:   # centre-crop or pad back to W x H
            if sc > 1: y0, x0 = (A.shape[0] - H) // 2, (A.shape[1] - W) // 2; A = A[y0:y0 + H, x0:x0 + W]
            else: P = np.pad(A, (((H - A.shape[0]) // 2 + 1,) * 2, ((W - A.shape[1]) // 2 + 1,) * 2), mode="edge"); A = P[:H, :W]
        for dy in (-2, -1, 0, 1, 2):
            for dx in (-2, -1, 0, 1, 2):
                r = np.abs(b[4:-4, 4:-4] - np.roll(np.roll(A, dy, 0), dx, 1)[4:-4, 4:-4])
                e = r.mean()
                if best is None or e < best[0]: best = (e, r)
    return _specks_mask(best[1] > 28)


# ---------------------------------------------------------------- tilt (W3)
def tilt(gray):
    """Longest straight edge off the axes on a settled frame (480x270 gray). Returns (angle, strength) or (0, 0)."""
    g = gray.astype(np.float32)
    gx = np.zeros_like(g); gy = np.zeros_like(g)
    gx[:, 1:-1] = g[:, 2:] - g[:, :-2]; gy[1:-1] = g[2:] - g[:-2]
    mag = np.hypot(gx, gy); thr = max(40.0, np.percentile(mag, 97))
    ys, xs = np.nonzero(mag > thr)
    if len(xs) < 200: return 0.0, 0.0
    ang_px = np.degrees(np.arctan2(gy[ys, xs], gx[ys, xs]))
    W = g.shape[1]

    def score(a):
        th = np.radians(a)
        # edge normal must agree with the line's normal (within 10 degrees, either sign)
        dn = (ang_px - a + 90) % 180 - 90
        sel = np.abs(dn) < 10
        if sel.sum() < 50: return 0.0
        rho = xs[sel] * np.cos(th) + ys[sel] * np.sin(th)
        hist = np.bincount(np.round(rho - rho.min()).astype(int))
        return float(hist.max()) / W
    base = max(score(0), score(90))
    best = (0.0, 0.0)
    for a in list(np.arange(2, 25.5, 0.5)) + list(np.arange(-25, -1.5, 0.5)):
        s = max(score(a), score(a + 90))
        if s > best[1]: best = (float(a), s)
    if best[1] > 0.30 and best[1] > 0.8 * base: return best
    return 0.0, 0.0


# ---------------------------------------------------------------- audio (W4)
def silence_holes(path, t0, t1):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t0), "-to", str(t1), "-i", path, "-ac", "1", "-ar", "8000",
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, np.int16).astype(np.float32) / 32768
    win = 160; n = len(a) // win
    if n == 0: return []
    rms = np.sqrt((a[:n * win].reshape(n, win) ** 2).mean(1) + 1e-12); db = 20 * np.log10(rms + 1e-12)
    holes, i = [], 0
    while i < n:
        if db[i] < -70:
            j = i
            while j + 1 < n and db[j + 1] < -70: j += 1
            if (j - i + 1) * 0.02 >= 0.2: holes.append((t0 + i * 0.02, t0 + (j + 1) * 0.02))
            i = j + 1
        else: i += 1
    return holes


def hue_share(rgb, ranges):
    x = rgb.astype(np.float32) / 255; mx = x.max(-1); mn = x.min(-1); d = mx - mn + 1e-6
    s = d / (mx + 1e-6); r, g, b = x[..., 0], x[..., 1], x[..., 2]
    h = np.where(mx == r, (g - b) / d % 6, np.where(mx == g, (b - r) / d + 2, (r - g) / d + 4)) * 60
    ok = (s >= 0.35) & (mx >= 0.25)
    hit = np.zeros_like(ok)
    for lo, hi in ranges: hit |= (h >= lo) & (h < hi)
    return float((ok & hit).mean())


def norm(w): return re.sub(r"[^a-z']", "", w.lower())


def main():
    ap = argparse.ArgumentParser(); ap.add_argument("cut", nargs="?"); ap.add_argument("--out")
    ap.add_argument("--meta"); ap.add_argument("--words"); ap.add_argument("--allow", default="")
    ap.add_argument("--start", type=float, default=0.0); ap.add_argument("--end", type=float, default=None)
    ap.add_argument("--signoff"); ap.add_argument("--pause-max", type=float, default=PAUSE_MAX); ap.add_argument("--marking", default="38,70,160")
    a = ap.parse_args()

    mark = np.array([float(v) for v in a.marking.split(",")], np.float32)   # the film's marking colour (style sheet marking_rgb)
    if a.signoff:   # D28
        lines = open(a.signoff, encoding="utf-8").read().splitlines()
        try: h = lines.index("| Shot | Time | Verdict |")
        except ValueError: print("FAIL D28 no sign-off table in " + a.signoff); sys.exit(1)
        rows = [[c.strip() for c in l.strip().strip("|").split("|")] for l in lines[h + 2:] if l.startswith("|")]
        if not rows: print("FAIL D28 no shot rows in " + a.signoff); sys.exit(1)
        empty = [r[0] for r in rows if len(r) < 3 or not r[2]]
        fix = [r[0] for r in rows if len(r) >= 3 and re.search(r"\bFIX\b", r[2])]
        if empty: print(f"FAIL D28 {len(empty)} shot(s) not watched yet: {', '.join(empty[:12])}")
        if fix: print(f"FAIL D28 {len(fix)} shot(s) marked FIX: {', '.join(fix[:12])}")
        print("  ok: every shot watched in motion and signed" if not (empty or fix) else "D28 watch sign-off incomplete")
        sys.exit(1 if (empty or fix) else 0)

    if not (a.cut and a.out): ap.error("CUT.mp4 and --out are required")
    os.makedirs(os.path.join(a.out, "sheets"), exist_ok=True); os.makedirs(os.path.join(a.out, "cuts"), exist_ok=True)
    fps, dur, has_audio = probe(a.cut); t0 = a.start; t1 = a.end or dur
    meta = json.load(open(a.meta)) if a.meta else None
    shots = meta["shots"] if meta else None
    words = None
    if a.words:
        wj = json.load(open(a.words)); words = wj["words"] if isinstance(wj, dict) else wj
    allow = []
    for r in filter(None, a.allow.split(",")):
        x, y = r.split("-"); allow.append((float(x), float(y)))
    if shots:
        for s in shots:
            if s.get("breath") or s.get("type") in ("chapter_card", "card") or any(
                    tx.get("kind") == "chapter_card" for tx in s.get("text", [])):
                allow.append((s["t0"], s["t0"] + s["dur"]))
    fails, warns, notes = [], [], []

    # ---- full-rate small gray frames: cuts, transitions, sweeps
    g = decode(a.cut, None, 160, 90, gray=True, t0=t0, t1=t1)
    cuts, runs, dif = find_changes(g, fps)
    T = lambda k: t0 + k / fps
    sweeps, dissolves, others = [], [], []
    for (s_, e_) in runs:
        sw, direction, travel = sweep_kind(g, s_, e_)
        span = f"{T(s_):.2f}-{T(e_):.2f}s"
        if sw: sweeps.append(f"{span} {direction} (front travels {travel*100:.0f}% of the frame)")
        else:
            # dissolve: change spread evenly, frame k close to a mix of the ends
            A, B = g[s_].astype(np.float32), g[e_].astype(np.float32); mid = g[(s_ + e_) // 2].astype(np.float32)
            err = np.abs(mid - 0.5 * (A + B)).mean(); (dissolves if err < 6 else others).append(span)
    for s in sweeps: fails.append("W1 sweep " + s)
    notes.append(f"W7 picture changes: {len(cuts)} hard cuts, {len(sweeps)} sweeps, {len(dissolves)} dissolves, "
                 f"{len(others)} other moving changes (camera moves, arrivals, carries)")

    # shot spans: from meta, else from detected hard cuts
    if shots: spans = [(s["id"], s["t0"], s["t0"] + s["dur"]) for s in shots if s["t0"] < t1 and s["t0"] + s["dur"] > t0]
    else:
        bounds = [t0] + [T(c[1]) for c in cuts] + [t1]
        spans = [(f"S{i+1:02d}", bounds[i], bounds[i + 1]) for i in range(len(bounds) - 1) if bounds[i + 1] - bounds[i] > 0.2]

    # ---- cut strips
    fnt = font(14)
    for n, (c0, c1) in enumerate(cuts, 1):
        k0 = max(0, c0 - 3); k1 = min(len(g) - 1, c0 + 12)
        tt0 = T(k0); fr = decode(a.cut, None, 256, 144, t0=tt0, t1=T(k1) + 1 / fps)[: k1 - k0 + 1]
        sheet = Image.new("RGB", (256 * 8, (144 + 18) * ((len(fr) + 7) // 8)), (20, 20, 20)); dr = ImageDraw.Draw(sheet)
        for i, f in enumerate(fr):
            x, y = (i % 8) * 256, (i // 8) * 162; sheet.paste(Image.fromarray(f), (x, y + 18))
            dr.text((x + 4, y + 2), f"{tt0 + i / fps:7.2f}s" + (" CUT" if k0 + i == c1 else ""), fill=(255, 220, 120), font=fnt)
        sheet.save(os.path.join(a.out, "cuts", f"cut_{n:02d}.jpg"), quality=85)

    # ---- 2 fps sheets + per-shot measures on 480x270
    sf = 2.0
    big = decode(a.cut, sf, 480, 270, t0=t0, t1=t1)
    per = 30
    for n in range(0, len(big), per):
        chunk = big[n:n + per]; cols = 6
        sheet = Image.new("RGB", (240 * cols, 153 * ((len(chunk) + cols - 1) // cols)), (20, 20, 20)); dr = ImageDraw.Draw(sheet)
        for i, f in enumerate(chunk):
            x, y = (i % cols) * 240, (i // cols) * 153; sheet.paste(Image.fromarray(f).resize((240, 135)), (x, y + 18))
            tt = t0 + (n + i) / sf; sid = next((sp[0] for sp in spans if sp[1] <= tt < sp[2]), "")
            dr.text((x + 4, y + 2), f"{tt:7.1f}s {sid}", fill=(255, 220, 120), font=fnt)
        sheet.save(os.path.join(a.out, "sheets", f"sheet_{n // per + 1:02d}.jpg"), quality=85)

    # particles: 10 fps gray, held stretches only (skip 0.4 s around every change)
    pf = 10.0
    pg = decode(a.cut, pf, 480, 270, gray=True, t0=t0, t1=t1)
    change_t = [T(c[0]) for c in cuts] + [T(x) for r in runs for x in r]
    sp_hits = {}
    for k in range(1, len(pg)):
        tt = t0 + k / pf
        if any(abs(tt - c) < 0.4 for c in change_t): continue
        n_ = specks(pg[k - 1], pg[k])
        if n_ >= 18: n_ = specks(pg[k - 1], pg[k], compensate=True)
        if n_ >= 18:
            sid = next((sp[0] for sp in spans if sp[1] <= tt < sp[2]), "?"); sp_hits.setdefault(sid, []).append((tt, n_))
    exempt = {s["id"]: s["w2_exempt"] for s in (shots or []) if s.get("w2_exempt")}
    for sid, hits in sp_hits.items():
        if sid in exempt:
            notes.append(f"W2 {sid}: {len(hits)} speck frames, exempt in the meta ({exempt[sid]}); confirm at the watch"); continue
        if len(hits) >= 15 and max(h[1] for h in hits) >= 50:   # calibrated: ch5 v3 dust 44 frames / 67 specks; ch4 v8 drifting collage <= 17 / 37
            fails.append(f"W2 particles in {sid}: {len(hits)} frames at 10 fps with {max(h[1] for h in hits)} moving specks "
                         f"({hits[0][0]:.1f}-{hits[-1][0]:.1f}s)")
        elif len(hits) >= 3:
            warns.append(f"W2 possible specks in {sid} ({hits[0][0]:.1f}-{hits[-1][0]:.1f}s, {len(hits)} frames, up to "
                         f"{max(h[1] for h in hits)}): look at it in motion; drifting texture is fine, floating dust is not")

    # tilt: settled frame of each shot (85% in)
    for sid, s0, s1 in spans:
        k = int(((s0 + 0.85 * (s1 - s0)) - t0) * sf)
        if 0 <= k < len(big):
            gray = big[k].astype(np.float32).mean(-1)
            ang, st = tilt(gray)
            if st: warns.append(f"W3 {sid}: a long straight edge {ang:+.1f} degrees off square at {s0 + 0.85*(s1-s0):.1f}s "
                                "(prints stay full-frame and straight, 13 Dec 2026); confirm it is not a tilted print")

    # ---- pauses and silence
    if words:
        ws = [w for w in words if w[1] >= t0 and w[2] <= t1]
        for p, q in zip(ws, ws[1:]):
            gap = q[1] - p[2]
            if gap > a.pause_max and not any(x <= p[2] and q[1] <= y for x, y in allow):
                fails.append(f"W4 pause {gap:.2f}s at {p[2]:.2f}s after \"{p[0]}\" (cap {a.pause_max}s; trim it or mark the shot 'breath')")
    else: warns.append("W4/W5/W6 skipped: no --words file (voice word times)")
    if has_audio:
        for x, y in silence_holes(a.cut, t0, t1):
            fails.append(f"W4 digital silence {x:.2f}-{y:.2f}s in the mix (room tone must cover every gap)")

    # ---- underline / word-synced ink
    if shots and words:
        for s in shots:
            for tx in s.get("text", []):
                synced = tx.get("kind") == "underline" or tx.get("anim") == "words"
                if not synced: continue
                st0 = s["t0"] + tx.get("t_in", 0); st1 = s["t0"] + tx.get("t_out", s["dur"])
                if tx.get("w5_exempt"):
                    notes.append(f"W5 {s['id']}: checked by eye ({tx['w5_exempt']})"); continue
                raw = tx.get("voice") or (tx.get("spoken") if isinstance(tx.get("spoken"), str) else tx.get("text", ""))
                raw = re.sub(r"-\s+", "", raw)          # a word split across lines (para- lysis) is one spoken word
                said = [w for w in (norm(x) for x in raw.split()) if w]
                cand = [w for w in words if st0 - 1.0 <= w[1] <= st1 + 0.5]
                # locate the quoted words in the voice
                seq = [norm(w[0]) for w in cand]; best = None
                for i in range(len(seq)):
                    m = 0
                    for j, w in enumerate(said):
                        if i + j < len(seq) and seq[i + j] == w: m += 1
                    if said and (best is None or m > best[0]): best = (m, i)
                if not best or best[0] < max(2, 0.6 * len(said)):
                    warns.append(f"W5 {s['id']}: could not find the underlined words in the voice ({' '.join(said[:6])}...); "
                                 "if the page words differ from the voice, add \"voice\": the words as spoken"); continue
                vw = cand[best[1]:best[1] + len(said)]
                box = tx.get("box", [0, 0, 1920, 1080]); bx = [int(v * 480 / 1920) for v in box]
                k0 = max(0, int((st0 - t0) * pf)); k1 = min(len(pg) - 1, int((st1 - t0) * pf))
                rgb = decode(a.cut, pf, 480, 270, t0=t0 + k0 / pf, t1=min(t0 + k1 / pf + 0.1, st1 - 0.02))   # stop before the next shot's first frame
                area = []
                for f in rgb:
                    reg = f[bx[1]:bx[3], bx[0]:bx[2]].astype(np.float32)
                    mk = np.array(tx["colour"], np.float32) if "colour" in tx else mark   # a colour in the builder's meta wins over --marking
                    if tx.get("kind") == "underline": area.append(float((np.linalg.norm(reg - mk, axis=-1) < 45).mean()))
                    else: area.append(float(np.abs(reg - rgb[0][bx[1]:bx[3], bx[0]:bx[2]].astype(np.float32)).mean()))
                area = np.array(area)
                if area.max() - area.min() < 1e-4: warns.append(f"W5 {s['id']}: no ink growth measured in the box"); continue
                A = (area - area.min()) / (area.max() - area.min())
                tt = t0 + (k0 + np.arange(len(A))) / pf
                chars = np.cumsum([len(norm(w[0])) for w in vw]); chars = chars / chars[-1]
                S = np.interp(tt, [w[2] for w in vw], chars, left=0, right=1)
                lag_start = (tt[np.argmax(A > 0.05)] - vw[0][1]); lag_end = (tt[np.argmax(A > 0.95)] - vw[-1][2])
                gap = float(np.abs(A - S).max())
                msg = (f"W5 {s['id']}: ink starts {lag_start:+.2f}s from the first word, ends {lag_end:+.2f}s from the last "
                       f"(max mismatch {gap*100:.0f}% of the line)")
                cam = s.get("move") not in (None, "", "locked", "none", "lock")
                (fails if (abs(lag_start) > 0.35 or abs(lag_end) > 0.5 or gap > 0.30) and not tx.get("moves") and not cam
                 else (warns if abs(lag_start) > 0.35 or abs(lag_end) > 0.5 or gap > 0.30 else notes)).append(
                    msg + ("" if not cam else " (the shot has a camera move, so area is approximate: confirm by eye)"))
    elif shots is None:
        warns.append("W5 underline timing skipped: no --meta (pass the builder's chNN_meta.json)")

    # ---- named colours
    if words:
        for wi, w in enumerate(words):
            k = norm(w[0]).rstrip("s")
            if any(norm(x[0]) in ("not", "no", "never", "isn't", "nor", "without") for x in words[max(0, wi - 4):wi]): continue
            if k in COLOUR_WORDS and t0 <= w[1] <= t1:
                i = int((min(w[2] + 0.3, t1 - 0.01) - t0) * sf)
                if 0 <= i < len(big) and hue_share(big[i], COLOUR_WORDS[k]) < 0.008:
                    warns.append(f"W6 \"{w[0]}\" said at {w[1]:.2f}s but almost no {k} on screen (show named colours, 13 Dec 2026)")

    # ---- report
    L = [f"# Motion watch: {os.path.basename(a.cut)} ({t0:.1f}-{t1:.1f}s)", "",
         "Machine findings (D27). FAIL blocks the cut; every WARN gets an answer in the hand-off.", ""]
    L += [f"- FAIL {f}" for f in fails] + [f"- WARN {w}" for w in warns] + [f"- {n}" for n in notes]
    L += ["", "## Watch it in motion (D28)", "",
          "Play the whole cut at full speed with sound, then step through `sheets/` (a frame every 0.5 s) and `cuts/` "
          "(every cut). For each shot write a verdict: OK, or FIX plus what is wrong. Look for: anything floating or "
          "sweeping, crooked prints, words or underlines out of step with the voice, named colours missing, waits, "
          "repeated layouts, a frame that adds nothing. `motion-watch.py --signoff WATCH.md` fails until every row has "
          "a verdict and none says FIX.", "",
          "| Shot | Time | Verdict |", "|---|---|---|"]
    wp = os.path.join(a.out, "WATCH.md"); old = {}
    if os.path.exists(wp):   # keep verdicts already written for shots whose timing has not changed
        for l in open(wp, encoding="utf-8"):
            c = [x.strip() for x in l.strip().strip("|").split("|")]
            if len(c) == 3 and c[0] not in ("Shot", "---"): old[(c[0], c[1])] = c[2]
    L += [f"| {sid} | {s0:.1f}-{s1:.1f}s | {old.get((str(sid), f'{s0:.1f}-{s1:.1f}s'), '')} |" for sid, s0, s1 in spans]
    open(wp, "w", encoding="utf-8").write("\n".join(L) + "\n")
    for n in notes: print("  " + n)
    for w in warns: print("WARN " + w)
    for f in fails: print("FAIL " + f)
    print(f"  sheets and WATCH.md in {a.out}")
    print("  ok" if not fails else f"D27 motion watch: {len(fails)} problem(s)")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
