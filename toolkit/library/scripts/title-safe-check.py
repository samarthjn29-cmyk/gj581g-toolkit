#!/usr/bin/env python3
"""title-safe-check.py ACT.json   every on-screen text inside the title-safe area (90% of the frame: x 96-1824, y 54-1026).

Why (WCL-E02 act 3 Gate 2, 6 Dec 2026): IDENTICAL, NICKNAMES and ONE HONEST FOOTNOTE were placed at y 960-1000 and ran
off the bottom of the frame; every script passed, only the full-size look at the look sheet caught it. Captions are placed
by their TOP edge, so y + 1.1 x size must stay above 1026. Uses the text box estimate of text_clash.py (width trimmed to
0.5 x size per character, the headline serif's real average). Runs in preflight. exit 1 on any text outside."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from text_clash import items
X0, Y0, X1, Y1 = 96, 54, 1824, 1026
act = json.load(open(sys.argv[1])); bad = 0
for shot in act["beats"]:
    for it in items(shot):
        x0, y0, x1, y1 = it["box"]; cx = (x0 + x1) / 2; half = (x1 - x0) / 2 * (0.5 / 0.56)
        x0, x1 = cx - half, cx + half; y1 = y0 + (y1 - y0) * (1.1 / 1.25)
        out = [s for s, c in (("left", x0 < X0), ("top", y0 < Y0), ("right", x1 > X1), ("bottom", y1 > Y1)) if c]
        if out:
            bad += 1; print(f"OUTSIDE {shot['id']}: '{it['name']}' past the {'/'.join(out)} edge (box {x0:.0f},{y0:.0f}-{x1:.0f},{y1:.0f})")
print(f"title-safe-check: {bad} text(s) outside the title-safe area" + ("" if bad else "; all inside"))
sys.exit(1 if bad else 0)
