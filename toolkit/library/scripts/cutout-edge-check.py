"""Cut-out edge check (WCL-FILM v7, Sam 9 Dec 2026: "Check the area around geranium flower. This should have been
picked up earlier"). A cut-out's edge must be clean: no stain shards, spikes or bumps stuck to the outline.
Measure: the share of the cut-out that a disc opening (radius 1.4% of its height) removes. A clean outline loses
almost nothing; shards and spikes are removed whole.
Usage: python3 cutout-edge-check.py CUTOUT.png [...]   (alpha channel = mask)   exit 1 on any FAIL (> 0.25%)"""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import binary_opening, label

def ragged(mask):
    ys = np.nonzero(mask.any(1))[0]; h = (ys.max() - ys.min()) if len(ys) else 1
    r = max(2, int(round(h * 0.014))); yk, xk = np.mgrid[-r:r + 1, -r:r + 1]
    op = binary_opening(mask, structure=(xk ** 2 + yk ** 2) <= r * r)
    lab, n = label(op)
    if n: op = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    return (mask & ~op).sum() / max(1, mask.sum())

if __name__ == "__main__":
    bad = 0
    for p in sys.argv[1:]:
        a = np.asarray(Image.open(p).convert("RGBA"))[..., 3] > 127; s = ragged(a)
        ok = s <= 0.0025; bad += not ok
        print(f"{'PASS' if ok else 'FAIL'} {p}: ragged edge {s:.2%}")
    sys.exit(1 if bad else 0)
