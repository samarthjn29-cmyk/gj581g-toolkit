#!/usr/bin/env python3
"""text-clash-check.py ACT.json [--exit 0.5]

Sam, 6 Dec 2026 (WCL-E02 act 1 v7 at 0:40): "In the third frames the characters clash with each other which shouldn't
be there. Make sure this doesn't happen again." Cause: F2's first quote left at untilSec and took 0.5 s to un-wipe,
while the second quote landed 0.15 s later on the same spot. The look sheet only shows mid-shot stills and the overlay
check only counts items, so nothing looked at two texts during a hand-over.

Works on the act JSON before any still (estimate in text_clash.py): two texts whose on-screen intervals (exit included)
and boxes overlap FAIL. The six-channel kit's finish() now moves the earlier text's exit so the later one lands on a
clear spot; this check runs in preflight for every act, kit-built or not.
"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from text_clash import clashes

EXIT = float(sys.argv[sys.argv.index("--exit") + 1]) if "--exit" in sys.argv else 0.5
act = json.load(open([a for a in sys.argv[1:] if not a.startswith("--") and a != str(EXIT)][0]))
n = 0
for shot in act["beats"]:
    for a, b in clashes(shot, EXIT):
        n += 1
        t0 = max(a.get("line_at", a["at"]), b.get("line_at", b["at"])); t1 = min(a["end"], b["end"])
        print(f"CLASH {shot['id']}: {a['name']} and {b['name']} share a spot {shot['start'] + t0:.2f}-{shot['start'] + t1:.2f} s")
print(f"text-clash-check: {n} clash(es)" + ("" if n else "; every text leaves (exit included) before another lands on its spot"))
sys.exit(1 if n else 0)
