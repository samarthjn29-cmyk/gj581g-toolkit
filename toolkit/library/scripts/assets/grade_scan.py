#!/usr/bin/env python3
"""A print-contrast copy of an archive scan: levels to the print's own black and paper white, a little colour back.
  python3 scripts/assets/grade_scan.py SRC.jpg [...]   writes SRC_graded.jpg beside each (registered under the same SRC id)
Why (WCL-E02 act 3 Gate 2, 6 Dec 2026): pale 1807-1875 scans read ONE-TONE/FLAT (13 of 35 look-sheet frames dull,
gate 15%); the channels show scans at print contrast (PolyMatter, Phil Edwards). Same picture, no retouching."""
import os, sys
from PIL import Image, ImageOps, ImageEnhance
for p in sys.argv[1:]:
    im = Image.open(p).convert("RGB")
    im = ImageOps.autocontrast(im, cutoff=(4, 0.5)); im = ImageEnhance.Color(im).enhance(1.6)
    out = os.path.splitext(p)[0] + "_graded.jpg"; im.save(out, quality=92); print("wrote", out)
