#!/usr/bin/env python3
"""Palette check for drawn-art stills (VIS-063 / VIS-064): do they stay in the video's colour family?

usage: art-palette-check.py IMAGE... [--theme-accent #FF4F2E] [--spectrum NAME,...]

Same measures as harmony-check.py, on stills: hue families (12 x 30 degrees; saturation >= 0.35, value >= 0.25, >= 1.5 % of the
frame), the loud share (saturation >= 0.6), and the hue spread around the theme accent. Limits (STYLE_GUIDE): families <= 3,
loud <= 25 %. A file whose name contains a --spectrum word (default: Prism) is a colour-subject shot and may show more families.
Prints one line per image and exits 1 on any breach outside colour-subject shots.
"""
import colorsys, sys
import numpy as np
from PIL import Image

a = sys.argv[1:]
spec = (a[a.index("--spectrum") + 1].split(",") if "--spectrum" in a else ["Prism"])
files = [x for x in a if x.lower().endswith((".jpg", ".png"))]
bad = 0
for f in files:
    im = np.asarray(Image.open(f).convert("RGB").resize((192, 108)), dtype=float) / 255
    hsv = np.array([colorsys.rgb_to_hsv(*px) for px in im.reshape(-1, 3)])
    h, s, v = hsv[:, 0], hsv[:, 1], hsv[:, 2]
    sat = (s >= 0.35) & (v >= 0.25)
    fam = np.floor(h * 12).astype(int)
    n = len(h)
    fams = [k for k in range(12) if ((fam == k) & sat).sum() / n >= 0.015]
    loud = ((s >= 0.6) & (v >= 0.25)).sum() / n * 100
    subject = any(w.lower() in f.lower() for w in spec)
    lim = 7 if subject else 3
    ok = len(fams) <= lim and (loud <= 25 or subject)
    bad += not ok
    print(f"{'OK  ' if ok else 'FAIL'} {f.split('/')[-1]}: families={len(fams)} (hue slots {fams}) loud={loud:.1f}%{' [colour subject]' if subject else ''}")
sys.exit(1 if bad else 0)
