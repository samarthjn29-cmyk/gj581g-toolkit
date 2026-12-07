#!/usr/bin/env python3
"""lino-check.py -- the colour and fill gate for a linocut act (LOK-039; LINOCUT_STYLE.md section 6, 7 Dec 2026).
The dull / plain / sparse gates (colour-range-check, ground-flat-check, frame-fill-check) were measured on the six
channels' dark, colourful frames; on cream paper they call every frame "dull" and "plain". A linocut act is judged by
what the style promises instead, per look-sheet frame (look_sheet_frames/index.json -> shot):
  INKS     made frames (plates, lists, text): at least 97% of pixels sit near one of the inks (paper, key ink,
           saffron) or, on a --colour shot, its own second block (pixels whose hue the shot's evidence carries).
           A stray screen colour (teal accent, RGB cone dots, glow) fails.
  PAPER    the frame's border is the paper (median within 26 of #EFE6D2) on made frames; evidence frames (groundClass
           FTG) are printed edge to edge and are exempt.
  INKED    at least 6% of the frame is printed (ink, saffron or colour block, not bare paper); less is empty paper: SPARSE.
  VALUE    the frame spans the press's range: its 2nd-98th luma percentile spread is at least 0.45 (a washed-out print
           or a muddy grey frame fails; this replaces 'dull' on paper).
           A shot whose point is smallness or emptiness (a speck of DNA) carries "linoSparse": "<reason, 25+ chars>".
  SAFFRON  saffron covers at most 12% of a frame (it is for our marks), except a shot that sets saffron as its field.
  SUBJECT  (colour study, 7 Dec 2026) made frames may print the locked subject inks (cone L/M/S, geranium) as their
           second block, but only ONE subject-ink set per frame (the cone trio counts as one); two sets fail, and a
           saffron mark touching the geranium pink fails (it vanishes for tritan viewers: mark it in key ink).
  DARK     (recommendation 3, 7 Dec 2026) a made picture frame carries at least 10% solid key ink (prints: median 16%);
           text frames (shotType TXT), reverse prints and linoSparse shots are exempt. Soft.
  ACCENT   act level, reported: the share of frames with a saffron or subject-ink accent (0.3%+ of the frame); the six
           channels show a strong accent in 36% of frames (22-68%). WARN outside 20-68%; does not change the verdict.
  Reverse (white-line) shots (linoReverse) are printed to the edge in ink: PAPER is not checked on them.
Act verdict: FAIL if any frame fails INKS or PAPER, or more than 15% of frames fail INKED / VALUE / SAFFRON.
Thresholds are provisional (set 7 Dec 2026 on the kit test); re-measure on the first approved linocut act.
usage: lino-check.py ACT.json QA_DIR      exit 0 PASS, 1 FAIL"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy.ndimage import binary_dilation
ndi_dilate = lambda m, r: binary_dilation(m, iterations=r)

PAPER, INK, SAFF = np.array([239, 230, 210.]), np.array([30, 23, 18.]), np.array([232, 169, 42.])
# locked subject inks (linocut_kit.INKS, colour study 7 Dec 2026), as sets: one set per made frame
SUBJ = {"cones": [np.array([157, 36, 11.]), np.array([83, 145, 100.]), np.array([21, 77, 174.])],
        "geranium": [np.array([235, 127, 172.])]}
act_p, qa = sys.argv[1:3]
act = json.load(open(act_p))
shots = {s["id"]: s for s in act["beats"]}
fdir = os.path.join(qa, "look_sheet_frames")
idx = json.load(open(os.path.join(fdir, "index.json")))
fails, soft, n = [], [], 0
accent_n = 0
for sec, frame, f, sid in idx:
    s = shots.get(sid, {})
    p = f if os.path.isabs(f) else os.path.join(fdir, os.path.basename(f))
    im = np.asarray(Image.open(p).convert("RGB").resize((480, 270)), float)
    px = im.reshape(-1, 3)
    d = lambda c: np.sqrt(((px - c) ** 2).sum(1))
    # along the paper-ink line (any blend of the two: anti-aliased edges, ink texture) counts as the key block
    t = np.clip(((px - INK) @ (PAPER - INK)) / ((PAPER - INK) @ (PAPER - INK)), 0, 1)
    off_line = np.sqrt(((px - (INK + t[:, None] * (PAPER - INK))) ** 2).sum(1))
    tt = np.clip(((px - PAPER) @ (SAFF - PAPER)) / ((SAFF - PAPER) @ (SAFF - PAPER)), 0, 1)
    off_saff = np.sqrt(((px - (PAPER + tt[:, None] * (SAFF - PAPER))) ** 2).sum(1))
    in_ink = (off_line < 30) | (off_saff < 30)
    near_set = {k: np.any([d(c) < 40 for c in cs], axis=0) for k, cs in SUBJ.items()}
    in_ink = in_ink | np.any(list(near_set.values()), axis=0)
    evidence = s.get("groundClass") == "FTG" or s.get("component") == "PageStage" or s.get("linoColour")
    lum = (0.299 * px[:, 0] + 0.587 * px[:, 1] + 0.114 * px[:, 2]) / 255
    border = np.concatenate([im[:12].reshape(-1, 3), im[-12:].reshape(-1, 3), im[:, :12].reshape(-1, 3), im[:, -12:].reshape(-1, 3)])
    row = []
    n += 1
    if not evidence and in_ink.mean() < 0.97:
        row.append(f"INKS {in_ink.mean():.1%} in the inks")
    if not evidence and not s.get("linoReverse") and np.sqrt(((np.median(border, 0) - PAPER) ** 2).sum()) > 26 and s.get("props", {}).get("field") in (None, "paper"):
        row.append(f"PAPER border {np.median(border, 0).round().astype(int).tolist()}")
    used = [k for k, m in near_set.items() if m.mean() > 0.005]
    if not evidence and len(used) > 1:
        row.append(f"SUBJECT {'+'.join(used)}: one subject-ink set a frame")
    if not evidence and "geranium" in used:
        g = ndi_dilate(near_set["geranium"].reshape(270, 480), 6) & (d(SAFF) < 45).reshape(270, 480)
        if g.mean() > 0.0005:
            row.append("SUBJECT saffron mark on the geranium pink (use key ink)")
    hard = list(row)
    inked = (d(PAPER) > 45).mean()                          # printed: anything not bare paper (ink, saffron, colour block)
    sparse_ok = len(str(s.get("linoSparse") or "")) >= 25    # the story point is emptiness or smallness, said in the act file
    if inked < 0.06 and not sparse_ok:
        row.append(f"INKED {inked:.1%}")
    spread = np.quantile(lum, 0.98) - np.quantile(lum, 0.02)
    if spread < 0.45 and not sparse_ok:
        row.append(f"VALUE spread {spread:.2f}")
    solid = (d(INK) < 45).mean()
    if not evidence and not sparse_ok and not s.get("linoReverse") and not s.get("join") and s.get("shotType") != "TXT" and s.get("component") != "WhatWeKnow" and solid < 0.10:
        row.append(f"DARK {solid:.1%} solid ink (target 10%+)")
    sf = (d(SAFF) < 45).mean()
    accent_n += int(sf > 0.003 or any(m.mean() > 0.003 for m in near_set.values()))
    if sf > 0.12 and (s.get("props", {}).get("field") or "").upper() not in ("#E8A92A",):
        row.append(f"SAFFRON {sf:.1%}")
    if hard:
        fails.append((sec, sid, row))
    elif row:
        soft.append((sec, sid, row))
for sec, sid, r in fails:
    print(f"FAIL  {sec:7.2f}s {sid:14s} " + "; ".join(r))
for sec, sid, r in soft:
    print(f"WARN  {sec:7.2f}s {sid:14s} " + "; ".join(r))
acc = accent_n / max(n, 1)
print(f"{'WARN ' if not 0.20 <= acc <= 0.68 else ''}ACCENT {acc:.0%} of frames carry a saffron or subject-ink accent (six channels: 36%, range 22-68%)")
share = len(soft) / max(n, 1)
ok = n > 0 and not fails and share <= 0.15   # no frames is never a pass
print(f"lino check: {n} frames, {len(fails)} FAIL (inks/paper), {len(soft)} soft ({share:.0%}, limit 15%)  ->  {'PASS' if ok else 'FAIL'}")
sys.exit(0 if ok else 1)
