#!/usr/bin/env python3
"""blind-panel-trials.py QA_DIR OUT_DIR [--n 24] [--seed 306]   2x2 trials: three channel frames + one of ours, same treatment.

Why (WCL-E02 act 3 Gate 2, 6 Dec 2026): the first panel put our full-size 1920 px renders beside the 192x84 study crops
in REF_DIR, upscaled; the judge named "crisp, uncompressed" as the tell in several trials. Every frame now goes through
the same path: cut to the reference crop's shape, scaled to the reference size, JPEG at the same quality, then all four
scaled up together. The key (which letter is ours) goes to OUT_DIR/key.json; the judge sees only the trial images and is
briefed from rules/AGENT_BRIEFS.md (blind judge). Pass: at most 8 of 24 found."""
import glob, io, json, os, random, sys
from PIL import Image
qa, out = sys.argv[1], sys.argv[2]
N = int(sys.argv[sys.argv.index("--n") + 1]) if "--n" in sys.argv else 24
random.seed(int(sys.argv[sys.argv.index("--seed") + 1]) if "--seed" in sys.argv else 306)
REF = os.environ.get("REF_DIR", "/home/claude/reflib")
refs = sorted(glob.glob(os.path.join(REF, "*.jpg")))
rw, rh = Image.open(refs[0]).size
def same_path(p):
    im = Image.open(p).convert("RGB"); w, h = im.size; th = int(w * rh / rw)
    if th <= h: im = im.crop((0, (h - th) // 2, w, (h - th) // 2 + th))
    im = im.resize((rw, rh), Image.LANCZOS); b = io.BytesIO(); im.save(b, "JPEG", quality=80); return Image.open(b).convert("RGB")
if "--ours" in sys.argv:
    od = sys.argv[sys.argv.index("--ours") + 1]; ours = sorted(glob.glob(os.path.join(od, "*.jpg")) + glob.glob(os.path.join(od, "*.png")))
else:
    ours = [x[2] for x in json.load(open(os.path.join(qa, "look_sheet_frames", "index.json")))]
by_video = {}
for r in refs: by_video.setdefault(os.path.basename(r).rsplit("_", 1)[0], []).append(r)
def three_refs():
    if "--mixed" in sys.argv: return random.sample(refs, 3)
    v = random.choice([k for k, x in by_video.items() if len(x) >= 9]); x = sorted(by_video[v]); k = len(x) // 3
    return [random.choice(x[i * k:(i + 1) * k]) for i in range(3)]   # one video, spread through it
picks = random.sample(ours, N) if len(ours) >= N else [random.choice(ours) for _ in range(N)]
os.makedirs(out, exist_ok=True); key = {}
for i, o in enumerate(picks):
    fr = three_refs() + [o]; random.shuffle(fr); W, H = rw * 4, rh * 4
    s = Image.new("RGB", (W * 2 + 10, H * 2 + 10), "white")
    for j, p in enumerate(fr):
        s.paste((same_path(p) if p == o else Image.open(p).convert("RGB")).resize((W, H), Image.LANCZOS), ((j % 2) * (W + 10), (j // 2) * (H + 10)))
    s.save(os.path.join(out, f"trial_{i + 1:02d}.jpg"), quality=85); key[i + 1] = "ABCD"[fr.index(o)]
json.dump(key, open(os.path.join(out, "key.json"), "w")); print(f"{N} trials in {out}; key.json kept out of the judge's view")
