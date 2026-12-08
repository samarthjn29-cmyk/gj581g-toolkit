#!/usr/bin/env python3
"""Legibility check for linocut stills (WCL-FILM v4, 8 Dec 2026; Sam on v3: "plain clothes · plain words" was
invisible dark type on a dark plate, a label sat under the player controls, words were cut by the frame edge, mirrored
word blocks appeared). Reads the still_<shot>_<pct>.json boxes the generator writes beside each still.
  python3 scripts/lino-legibility-check.py STILLS_DIR
Per word block: inside title-safe (x 96-1824, y 54-990: the bottom 90 px stay clear for the player); not cut by the
frame edge; contrast between its text pixels and the pixels just around it (or its own paper strip) at least 3.0:1
(WCAG large text); no two word blocks overlapping; no mirrored blocks anywhere. Blocks under a camera push are judged on screen as rendered (the boxes
are in sheet space, so a camera shot only gets the contrast test). Exit 1 on any FAIL."""
import glob, json, os, sys
import numpy as np
from PIL import Image
D = sys.argv[1]
lum = lambda a: (0.2126 * a[..., 0] + 0.7152 * a[..., 1] + 0.0722 * a[..., 2]) / 255
def rel(l): return np.where(l <= 0.03928, l / 12.92, ((l + 0.055) / 1.055) ** 2.4)
fails = n = 0
for jp in sorted(glob.glob(os.path.join(D, "still_*.json"))):
    J = json.load(open(jp)); im = np.asarray(Image.open(jp[:-5] + ".jpg").convert("RGB"), float)
    tag = os.path.basename(jp)[6:-5]
    if J.get("mirrored_blocks"): print(f"FAIL {tag}: mirrored block(s) {J['mirrored_blocks']}"); fails += 1
    B = J["boxes"]
    for i in range(len(B)):                    # two word blocks on top of each other (v4: a strip covered the ILLUSTRATION tag)
        for k in range(i + 1, len(B)):
            a, c = B[i]["box"], B[k]["box"]
            if min(a[2], c[2]) - max(a[0], c[0]) > 4 and min(a[3], c[3]) - max(a[1], c[1]) > 4:
                print(f"FAIL {tag}: {B[i]['name']} and {B[k]['name']} overlap"); fails += 1
    for b in J["boxes"]:
        n += 1; x0, y0, x1, y1 = b["box"]; issues = []
        if not b["camera"]:
            if x0 < 0 or y0 < 0 or x1 > 1920 or y1 > 1080: issues.append("cut by the frame edge")
            elif x0 < 95 or x1 > 1825 or y0 < 53 or y1 > 991: issues.append(f"outside title-safe / in the player band ({x0},{y0},{x1},{y1})")
        X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(1920, x1), min(1080, y1)
        if X1 - X0 > 8 and Y1 - Y0 > 8:
            inner = rel(lum(im[Y0:Y1, X0:X1]))
            if b["bg"]:                       # a paper strip: text against the strip itself
                bgv = np.percentile(inner, 90); tx = np.percentile(inner, 5)
            else:                             # bare words: text against the pixels just around the block
                pad = 14; ring = im[max(0, Y0 - pad):min(1080, Y1 + pad), max(0, X0 - pad):min(1920, X1 + pad)].copy()
                ring[pad:pad + (Y1 - Y0), pad:pad + (X1 - X0)] = np.nan
                r = rel(lum(ring)); bgv = np.nanmedian(r)
                tx = np.percentile(inner, 5) if bgv > 0.2 else np.percentile(inner, 95)
            hi, lo = max(bgv, tx), min(bgv, tx); cr = (hi + 0.05) / (lo + 0.05)
            if cr < 3.0: issues.append(f"contrast {cr:.1f}:1 < 3.0")
        if issues: fails += 1; print(f"FAIL {tag} {b['name']}: " + "; ".join(issues))
if n == 0: print("FAIL: no word-block boxes found (a gate with nothing to check never passes)"); sys.exit(1)
print(f"\n{n} word blocks checked, {fails} FAIL" + ("" if fails else ": PASS"))
sys.exit(1 if fails else 0)
