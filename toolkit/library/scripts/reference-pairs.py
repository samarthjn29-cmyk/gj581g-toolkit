#!/usr/bin/env python3
"""Reference pairs: every look-sheet frame beside the closest real frames from the six channels (Sam, 3 Dec 2026:
"How will you make sure that our look sheet frames always follow the 6 channel outline?").

For each shot of the act: its grammar shot type and ground (grammar.py), then the channel frames of the SAME shot type
from the measured library (scripts/data/channel_frames_*.csv, cut from the study frame sheets into REF_DIR), ranked:
same ground first, then nearest in brightness range and accent. Writes
  <qa>/reference_pairs.jpg   our still | the two closest channel frames, labelled (channel, video, time, type, ground)
  <qa>/reference_pairs.md    per shot: verdict and why
Verdicts (measured, not by taste):
  FAIL  no channel frame of this shot type uses this kind of ground (the channels never do this)
  WARN  only one channel frame does it, or our brightness range / accent sits outside the 10th-90th percentile of the
        channels' frames of this shot type
  PASS  otherwise; the Designer still judges the pair by eye ("would ours sit in that video?")
The channel frames are private study material (Sam, 22 Nov 2026); they never appear in our videos.
usage: reference-pairs.py ACT.json QA_DIR      (needs QA_DIR/look_sheet_frames/index.json from look-sheet.py)
exit 1 on any FAIL."""
import csv, glob, json, os, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from skimage import color
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
import grammar
REF_DIR = os.environ.get("REF_DIR", "/home/claude/reflib")
act_path, qa = sys.argv[1], sys.argv[2]
act = json.load(open(act_path))

def metrics(im):
    a = np.asarray(im.convert("RGB").resize((240, 105))) / 255.; lab = color.rgb2lab(a)
    L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2])
    return np.percentile(L, 95) - np.percentile(L, 5), np.percentile(C, 95)

# channel library
csvf = sorted(glob.glob(os.path.join(HERE, "data", "channel_frames_*.csv")))[-1]
lib = []
for r in csv.DictReader(open(csvf)):
    p = os.path.join(REF_DIR, f"{r['video_code']}_{int(float(r['t_sec'])):05d}.jpg")
    if r["shot_type"] in ("HOST",) or not os.path.exists(p): continue
    im = Image.open(p); ls, acc = metrics(im)
    lib.append(dict(r, path=p, ls=ls, acc=acc))
if not lib: sys.exit(f"no reference frames in {REF_DIR}: run scripts/ref-library-build.py first")

idx = json.load(open(os.path.join(qa, "look_sheet_frames", "index.json")))
LINO = act.get("themeId") == "LOK-039"
first = {}
for t, fr, path, sid in idx: first.setdefault(sid, path)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 13)
W, H = 480, 270; rw, rh = 384, 216
rows, md, fails = [], ["| shot | type | ground | verdict | why | closest channel frames |", "|---|---|---|---|---|---|"], 0
for sid, comp, st, gr, dur in grammar.shots(act):
    same = [f for f in lib if f["shot_type"] == st]
    sg = [f for f in same if f["ground"] == gr]
    our = Image.open(first[sid]).convert("RGB") if sid in first else Image.new("RGB", (W, H), "black")
    ls, acc = metrics(our)
    why = []
    if not sg and LINO and gr in ("PAPER", "FLAT"):
        # a linocut act's one ground is its paper by Sam's style decision (LINOCUT_STYLE.md 1, 7 Dec 2026): reported, not failed
        verdict = "WARN"; why.append(f"linocut paper ground (LINOCUT_STYLE 1): no channel {grammar.SHOT_NAMES.get(st, st)} frame sits on {grammar.GROUND_NAMES.get(gr, gr)}")
    elif not sg:
        verdict = "FAIL"; why.append(f"no channel {grammar.SHOT_NAMES.get(st, st)} frame sits on {grammar.GROUND_NAMES.get(gr, gr)}")
    else:
        verdict = "PASS"
        if len(sg) == 1: verdict = "WARN"; why.append("only one channel frame does this")
        if same:
            l10, l90 = np.percentile([f["ls"] for f in same], [10, 90]); a10, a90 = np.percentile([f["acc"] for f in same], [10, 90])
            if not l10 <= ls <= l90: verdict = "WARN" if verdict == "PASS" else verdict; why.append(f"light-dark range {ls:.0f} outside channels' {l10:.0f}-{l90:.0f}")
            if not a10 <= acc <= a90: verdict = "WARN" if verdict == "PASS" else verdict; why.append(f"accent {acc:.0f} outside channels' {a10:.0f}-{a90:.0f}")
    fails += verdict == "FAIL"
    pool = sg or same
    best = sorted(pool, key=lambda f: abs(f["ls"] - ls) / 20 + abs(f["acc"] - acc) / 15)[:2]
    row = Image.new("RGB", (W + 2 * rw + 40, H + 30), (18, 18, 18)); d = ImageDraw.Draw(row)
    row.paste(our.resize((W, H)), (0, 0))
    col = {"PASS": (90, 200, 120), "WARN": (240, 190, 60), "FAIL": (240, 80, 70)}[verdict]
    d.text((4, H + 6), f"OURS {sid} · {st}/{gr} · {verdict}", fill=col, font=font)
    for k, f in enumerate(best):
        x = W + 20 + k * (rw + 20)
        row.paste(Image.open(f["path"]).convert("RGB").resize((rw, rh)), (x, (H - rh) // 2))
        d.text((x, H + 6), f"{f['channel']} {f['video_code']} {int(float(f['t_sec']))}s · {f['shot_type']}/{f['ground']}", fill=(200, 200, 200), font=font)
    rows.append(row)
    refs = "; ".join(f"{f['channel']} {f['video_code']} {int(float(f['t_sec']))} s ({f['ground']})" for f in best) or "none"
    md.append(f"| {sid} | {st} | {gr} | {verdict} | {'; '.join(why) or '-'} | {refs} |")
sheet = Image.new("RGB", (rows[0].width, sum(r.height for r in rows)), (18, 18, 18)); y = 0
for r in rows: sheet.paste(r, (0, y)); y += r.height
sheet.save(os.path.join(qa, "reference_pairs.jpg"), quality=82)
open(os.path.join(qa, "reference_pairs.md"), "w").write("\n".join(md) + "\n")
n = len(rows); c = {v: sum(f"| {v} |" in l for l in md) for v in ("PASS", "WARN", "FAIL")}
print("\n".join(md[2:])); print(f"reference pairs: {c['PASS']} PASS, {c['WARN']} WARN, {c['FAIL']} FAIL of {n} shots")
sys.exit(1 if fails else 0)
