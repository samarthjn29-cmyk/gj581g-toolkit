#!/usr/bin/env python3
"""WCL-FILM documentary picture check, D19-D21 (Sam, 9 Dec 2026: "don't use dull pictures and don't repeat frames. Always
bring new things and new ideas to show something. I hope you make proper rules around this.")
Rules: library/rules/WCL_FILM_HARMONY.md, section "New pictures, never dull" (project styles/WCL_FILM_HARMONY_RULES.md).

Each shot is judged on its settled frame (85% into the shot, after its build and move):
D19 no repeated frame: the settled frame must differ from every earlier shot of this cut AND from every second of the film
    already made (--film FILM.mp4, sampled at 1 fps). "Same" = on 96x54 L* thumbnails the pictures' structure correlates
    at 0.88 or more (normalised cross-correlation) and their mean difference is under 5 L* (calibrated 9 Dec 2026: the jar,
    board, window and eye prints against the opening read 0.88-1.00 / 0.8-4.7; different pictures, even two pages or two
    dark diagrams, read <= 0.92 with >= 5.4, or <= 0.62). Allowed only for a through-line return ("returns" + "adds")
    whose added piece changes at least 2.5% of cells by more than 12 L*; a detail insert is not judged against its own
    wide shot. Chapter cards (one template by design) and text cards (D21) are not judged here.
D20 dull: the colour-range measure (colour-range-check.py: FLAT, ONE-TONE, NO-ACCENT, calibrated on the vivid channels).
    Made frames (reconstructions, diagrams; text cards are D21's) dull <= 15% of a chapter's made shots; a real picture (page, photo,
    painting, portrait, map, object) that is dull is a WARN: look for a richer real picture first.
D22 never idle (Sam, 10 Dec 2026: "the objects on some frames just sit idle which looks weird"; v1 was 48% idle): on
    blurred 192x108 frames every 0.5 s, a window is idle when the mean change is under 0.6 grey levels; a shot of 6 s or more
    also fails when over half its windows are idle (10 Dec review: events between still stretches hid D29, D45) (grain filtered
    out). FAIL: any shot with more than 2.5 s idle in a row (chapter cards and text cards: 4 s), or a chapter idle more
    than 35% of its time (the channels' still share: 22-43%, MOTION_TRANSITIONS_SIX_CHANNELS).
D21 text cards: plain quote cards (text on the night ink) are at most 15% of a chapter's screen time and never two within
    20 s; each one must say something the picture can't (the meta's "spoken" words, Dalton's or a source's own words).
usage: doc-picture-check.py META.json FRAMES_DIR [--film EARLIER.mp4] [--sheet OUT.jpg]   (exit 1 on any FAIL)"""
import sys, os, json, glob, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from skimage import color

FPS = 30
REAL = {"document", "painting", "portrait", "place", "collage", "object", "map", "footage"}
MADE = {"reconstruction", "diagram", "quote_card", "chapter_card", "burst"}


def thumb(im):
    a = np.asarray(im.convert("RGB").resize((96, 54), Image.BILINEAR)) / 255.0
    return color.rgb2lab(a)[..., 0]


def same(a, b):
    la, lb = a - a.mean(), b - b.mean(); ncc = (la * lb).sum() / np.sqrt((la ** 2).sum() * (lb ** 2).sum() + 1e-9)
    d = np.abs(a - b); return ncc >= 0.88 and d.mean() < 5.0, (d > 12).mean()


def dull(im):
    a = np.asarray(im.convert("RGB").resize((240, 135))) / 255.0
    lab = color.rgb2lab(a); L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2])
    ls = np.percentile(L, 95) - np.percentile(L, 5); acc = np.percentile(C, 95); sel = C > 8
    if sel.sum() > 50:
        h = np.arctan2(lab[..., 2], lab[..., 1])[sel]; R = np.hypot(np.cos(h).mean(), np.sin(h).mean())
        hsd = np.degrees(np.sqrt(-2 * np.log(max(R, 1e-6))))
    else: hsd = 0.0
    if ls < 35 and acc < 30: return "FLAT"
    if hsd < 12 and acc < 30 and ls < 60: return "ONE-TONE"
    if acc < 25 and ls < 70 and C.mean() >= 6: return "NO-ACCENT"
    return None


def main():
    meta = json.load(open(sys.argv[1])); fdir = sys.argv[2]
    film = sys.argv[sys.argv.index("--film") + 1] if "--film" in sys.argv else None
    sheet = sys.argv[sys.argv.index("--sheet") + 1] if "--sheet" in sys.argv else None
    files = {int(os.path.basename(f)[:5]): f for f in glob.glob(os.path.join(fdir, "*.jpg"))}
    shots = meta["shots"]; fails, warns = [], []
    def frame(s, u=0.85):
        k = int(round((s["t0"] + u * s["dur"]) * FPS))
        if not files: return None
        near = min(files, key=lambda x: abs(x - k))
        return Image.open(files[near]) if abs(near - k) <= max(3, s["dur"] * FPS * 0.5) else None
    earlier = []
    if film:
        raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", film, "-vf", "fps=1,scale=96:54", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
        fr = np.frombuffer(raw, np.uint8).reshape(-1, 54, 96, 3)
        earlier = [(f"film {k // 60}:{k % 60:02d}", color.rgb2lab(x / 255.0)[..., 0]) for k, x in enumerate(fr)]
    seen = []; ims = []
    for s in shots:
        im = frame(s)
        if im is None: warns.append(f"{s['id']}: no rendered frame to judge"); continue
        th = thumb(im); ims.append((s, im))
        if s["type"] in ("quote_card", "chapter_card"): continue
        parent = s.get("detail_of")
        for name, t2 in earlier + seen:
            if parent and name.startswith(parent + "@"): continue
            hit, ch = same(th, t2)
            if hit:
                if s.get("returns") and s.get("adds") and ch >= 0.025: continue
                fails.append(f"{s['id']} @ {s['t0']:.1f}s: D19 repeats {name.split('@')[-1]} (only {ch:.1%} of the picture changes); show something new")
                break
        seen.append((f"{s.get('src_file', '')}@{s['id']} @ {s['t0']:.1f}s", th))
        d = dull(im)
        if d:
            s["_dull"] = d
            if s["type"] in REAL: warns.append(f"{s['id']} @ {s['t0']:.1f}s: D20 a dull real picture ({d}); is there a richer one?")
    made = [s for s, _ in ims if s["type"] in MADE and s["type"] not in ("quote_card", "chapter_card")]
    nd = sum(1 for s in made if s.get("_dull"))
    if made and nd / len(made) > 0.15:
        fails.append(f"chapter: D20 {nd}/{len(made)} made shots are dull ({nd / len(made):.0%}; max 15%): " + ", ".join(f"{s['id']}({s['_dull']})" for s in made if s.get("_dull")))
    # D22 never idle
    def small(k):
        if not files: return None
        near = min(files, key=lambda x: abs(x - k))
        if abs(near - k) > 2: return None
        return np.asarray(Image.open(files[near]).convert("L").resize((192, 108)).filter(ImageFilter.GaussianBlur(1.5)), np.float32)
    idle_t = 0.0; judged = 0.0
    for s in shots:
        k0 = int(round(s["t0"] * FPS)); n = int(round(s["dur"] * FPS)); ks = list(range(k0 + 2, k0 + n - 2, 15)); run_, worst, idle_w = 0, 0, 0; prev = None
        for k in ks:
            cur = small(k)
            if cur is None: prev = None; continue
            if prev is not None:
                c = float(np.abs(cur - prev).mean()); judged += 0.5
                if c < 0.6: run_ += 1; idle_w += 1; idle_t += 0.5; worst = max(worst, run_)
                else: run_ = 0
            prev = cur
        lim = 4.0 if s["type"] in ("quote_card", "chapter_card") else 2.5
        if worst * 0.5 > lim: fails.append(f"{s['id']} @ {s['t0']:.1f}s: D22 nothing moves for {worst * 0.5:.1f} s (max {lim} s); give it motion")
        nw = max(1, len(ks) - 1)                                                       # review 10 Dec: a label or one fade-in resets the run, so a
        if s["type"] not in ("quote_card", "chapter_card") and s["dur"] >= 6 and idle_w / nw > 0.5:   # long shot can sit mostly still yet pass
            fails.append(f"{s['id']} @ {s['t0']:.1f}s: D22 still for {idle_w / nw:.0%} of a {s['dur']:.1f} s shot (max 50%); keep something moving throughout")
    if judged and idle_t / judged > 0.35: fails.append(f"chapter: D22 idle {idle_t / judged:.0%} of the time (max 35%)")
    if judged: print(f"D22: idle {idle_t / judged:.0%} of {judged:.0f} s judged")
    cards = [s for s in shots if s["type"] == "quote_card"]; tot = sum(s["dur"] for s in shots) or 1
    if sum(s["dur"] for s in cards) / tot > 0.15: fails.append(f"chapter: D21 text cards fill {sum(s['dur'] for s in cards) / tot:.0%} of the time (max 15%)")
    for a, b in zip(cards, cards[1:]):
        if b["t0"] - (a["t0"] + a["dur"]) < 20: fails.append(f"{b['id']} @ {b['t0']:.1f}s: D21 a second text card {b['t0'] - a['t0'] - a['dur']:.0f}s after the last (min 20 s)")
    if sheet and ims:
        n = len(ims); cols = 6; S = Image.new("RGB", (cols * 320, ((n + cols - 1) // cols) * 198), "black"); dr = ImageDraw.Draw(S)
        bad = {f.split(":")[0].split(" ")[0] for f in fails}
        for k, (s, im) in enumerate(ims):
            t = im.convert("RGB").resize((320, 180)); x, y = (k % cols) * 320, (k // cols) * 198; S.paste(t, (x, y))
            col = (255, 80, 80) if s["id"] in bad else (255, 200, 0) if s.get("_dull") else (200, 200, 200)
            dr.text((x + 4, y + 182), f"{s['id']} {s['type'][:10]} {s['t0']:.0f}s {s.get('_dull') or ''}", fill=col)
        S.save(sheet, quality=85)
    for m in fails: print("FAIL", m)
    for m in warns: print("WARN", m)
    print(f"{sys.argv[1]}: {len(shots)} shots, {len(fails)} FAIL, {len(warns)} WARN"); sys.exit(1 if fails else 0)


main()
