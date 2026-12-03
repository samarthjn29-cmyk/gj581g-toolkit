#!/usr/bin/env python3
"""Colour and contrast gate (Sam, 3 Dec 2026: "They look really dull and have almost same kind of color background").
The ground check measured texture only, so one-colour frames passed. This measures what the eye sees:

per frame (Lab, 240x135):
  Lspread = L* 95th - 5th percentile (dark-to-light range)
  hueSD   = spread of hue among coloured pixels (C* > 8); low = the whole frame is one colour family
  accent  = 95th percentile chroma; low = no strong colour anywhere
  FAIL ONE-TONE  if hueSD < 12 and accent < 30 and Lspread < 60   (one colour, no accent, no strong darks/lights)
  FAIL FLAT      if Lspread < 35                                  (washed-out, little dark-to-light range)
  FAIL NO-ACCENT if accent < 25 and Lspread < 70 on a tinted frame (mean C* >= 6): a pastel wash with nothing to hold the eye
  A black-and-white photo with real darks and lights passes; a beige page on beige does not.

per act (frames in order):
  family = brightness band (dark < 35 L*, light > 65, else mid) + hue bucket (60 deg) or 'neutral'
  FAIL if fewer than 3 brightness bands appear, or more than 3 frames in a row share one family,
  or fewer than 25% of frames carry an accent (>= 30).
usage: colour-range-check.py STILLS_DIR"""
import sys, glob, os
import numpy as np
from PIL import Image
from skimage import color

d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d, '*.png')) + glob.glob(os.path.join(d, '*.jpg')))
bad = 0; fams = []; accents = 0; bands = set()
for f in files:
    im = np.asarray(Image.open(f).convert('RGB').resize((240, 135))) / 255.
    lab = color.rgb2lab(im); L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2])
    ls = np.percentile(L, 95) - np.percentile(L, 5); acc = np.percentile(C, 95)
    sel = C > 8
    if sel.sum() > 50:
        h = np.arctan2(lab[..., 2], lab[..., 1])[sel]
        R = np.hypot(np.cos(h).mean(), np.sin(h).mean())          # circular spread
        hsd = np.degrees(np.sqrt(-2 * np.log(max(R, 1e-6))))
        hue = int((np.degrees(np.arctan2(np.sin(h).mean(), np.cos(h).mean())) % 360) // 60)
    else:
        hsd, hue = 0.0, None
    flag = 'ok'
    if ls < 35: flag = 'FLAT'
    elif hsd < 12 and acc < 30 and ls < 60: flag = 'ONE-TONE'
    elif acc < 25 and ls < 70 and C.mean() >= 6: flag = 'NO-ACCENT'
    bad += flag != 'ok'; accents += acc >= 30
    mL = L.mean(); band = 'dark' if mL < 35 else 'light' if mL > 65 else 'mid'; bands.add(band)
    fams.append(f"{band}/{'neutral' if hue is None or C.mean() < 6 else 'h%d' % hue}")
    print(f"{flag:8} Lspread {ls:4.0f} hueSD {hsd:4.0f} accent {acc:5.1f} {fams[-1]:12} {os.path.basename(f)}")
run, worst = 1, 1
for a, b in zip(fams, fams[1:]):
    run = run + 1 if a == b else 1; worst = max(worst, run)
n = max(len(files), 1)
act_fail = []
if len(bands) < 3: act_fail.append(f"only {sorted(bands)} brightness bands (need dark, mid and light)")
if worst > 3: act_fail.append(f"{worst} frames in a row share one colour family (max 3)")
if accents / n < 0.25: act_fail.append(f"accent colour in {accents}/{n} frames (need 25%)")
for m in act_fail: print("ACT FAIL:", m)
print(f"{bad} dull frames; act checks {'FAIL' if act_fail else 'ok'}")
sys.exit(1 if bad or act_fail else 0)
