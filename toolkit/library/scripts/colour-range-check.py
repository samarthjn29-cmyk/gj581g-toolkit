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
  A saturated colour field (accent >= 30) is not FLAT: PolyMatter's red chart field and Search Party's chart panels have
  little light-to-dark range but carry full colour (3 Dec 2026: the old FLAT rule flagged 18 of 18 such channel frames).

per act (frames in order):
  family = brightness band (dark < 35 L*, light > 65, else mid) + hue bucket (60 deg) or 'neutral'
  FAIL if fewer than 3 brightness bands appear, or more than 3 frames in a row share one family,
  or fewer than 25% of frames carry an accent (>= 30), or more than 15% of frames are flagged dull.

Measured on the six channels (rules/CHANNEL_GRAMMAR.md, "Colour, measured"; 688 frames, 12 videos, same thresholds):
  median L* spread 65 (57-69 by channel); accent >= 30 in 39% of frames (12-68%; PolyMatter 51%, Search Party 68%);
  frames flagged dull 6-36% by video (PolyMatter 6-7%, Search Party 9-22%, Howtown's parchment drawings up to 81%);
  all three brightness bands in 10 of 12 videos; one colour family runs up to 8-13 frames (16-26 s) in their footage runs.
  So the per-frame thresholds are kept; the act gate imitates the vivid end of the six (PolyMatter/Search Party):
  dull frames at most 15% of the act, accent in at least 25% of frames, all three brightness bands, a family at most
  3 look-sheet tiles running (about 15 s at our shot length, inside the channels' 16-26 s).
usage: colour-range-check.py STILLS_DIR [--spacing S] [--exempt t03.png,t14.png]
  --exempt (Sam, 7 Dec 2026, act 4 Gate 2: "Exempt real pages"): frames of real pages and photos are still measured and printed
  (EXEMPT) but do not count toward the dull share; the share is taken over made frames only. preflight.sh builds the list
  from the act file (dull-exempt-tiles.py: groundClass FTG, PageStage, or a shot's own "dullExempt" with a reason)."""
import sys, glob, os
import numpy as np
from PIL import Image
from skimage import color

d = sys.argv[1]
files = sorted(glob.glob(os.path.join(d, '*.png')) + glob.glob(os.path.join(d, '*.jpg')))
ex = set(sys.argv[sys.argv.index('--exempt') + 1].split(',')) if '--exempt' in sys.argv else set()
bad = 0; nex = 0; fams = []; accents = 0; bands = set()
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
    if ls < 35 and acc < 30: flag = 'FLAT'
    elif hsd < 12 and acc < 30 and ls < 60: flag = 'ONE-TONE'
    elif acc < 25 and ls < 70 and C.mean() >= 6: flag = 'NO-ACCENT'
    if flag != 'ok' and os.path.basename(f) in ex: flag = 'EXEMPT-' + flag; nex += 1
    bad += flag in ('FLAT', 'ONE-TONE', 'NO-ACCENT'); accents += acc >= 30
    mL = L.mean(); band = 'dark' if mL < 35 else 'light' if mL > 65 else 'mid'; bands.add(band)
    fams.append(f"{band}/{'neutral' if hue is None or C.mean() < 6 else 'h%d' % hue}")
    print(f"{flag:8} Lspread {ls:4.0f} hueSD {hsd:4.0f} accent {acc:5.1f} {fams[-1]:12} {os.path.basename(f)}")
run, worst = 1, 1
for a, b in zip(fams, fams[1:]):
    run = run + 1 if a == b else 1; worst = max(worst, run)
n = max(len(files), 1)
act_fail = []
if len(bands) < 3: act_fail.append(f"only {sorted(bands)} brightness bands (need dark, mid and light)")
# run length in SECONDS (Sam, 6 Dec 2026 late, "recalibrate on full-size channel frames"): on 713 full-size frames of 7 channel
# videos (REFLIB VX4 VX5 SP3 SP5 PM4 PE4 HT3, 8 s apart) the longest one-family run is 16-56 s, median 24 s. --spacing S gives
# the seconds between our tiles (look sheet: act length / tiles); without it the old 3-tile rule stands.
sp = float(sys.argv[sys.argv.index("--spacing") + 1]) if "--spacing" in sys.argv else None
if sp:
    secs = (worst - 1) * sp
    if secs > 56: act_fail.append(f"one colour family runs {secs:.0f} s ({worst} tiles; channels 16-56 s, median 24 s)")
    elif secs > 24: print(f"ACT WARN: one colour family runs {secs:.0f} s ({worst} tiles; channels median 24 s, longest 56 s)")
elif worst > 3: act_fail.append(f"{worst} frames in a row share one colour family (max 3)")
if accents / n < 0.25: act_fail.append(f"accent colour in {accents}/{n} frames (need 25%)")
made = max(n - len([f for f in files if os.path.basename(f) in ex]), 1)
if bad / made > 0.15: act_fail.append(f"{bad}/{made} made frames dull ({100*bad//made}%; the vivid channels 6-22%, gate 15%; real pages/photos exempt)")
for m in act_fail: print("ACT FAIL:", m)
print(f"{bad} dull frames of {n} ({nex} more on real pages/photos, exempt); act checks {'FAIL' if act_fail else 'ok'}")
sys.exit(1 if act_fail else 0)
