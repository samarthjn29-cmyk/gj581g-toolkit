#!/usr/bin/env python3
"""Which look-sheet tiles are real pages or photos, exempt from the dull share (Sam, 7 Dec 2026, act 4 Gate 2 card:
"Exempt real pages (Recommended)"). A shot is exempt when it shows its own real photograph or page (groundClass FTG,
or a PageStage), or carries "dullExempt": "<reason>" in the act file (e.g. a locked join frame Sam approved).
Made graphics are never exempt.
usage: dull-exempt-tiles.py ACT.json QA_DIR TILES_DIR   -> prints t03.png,t14.png,... (tiles in look-sheet order)"""
import json, os, sys
act, qa, tiles = sys.argv[1:4]
shots = {s["id"]: s for s in json.load(open(act))["beats"]}
idx = json.load(open(os.path.join(qa, "look_sheet_frames", "index.json")))
n_tiles = len([f for f in os.listdir(tiles) if f.endswith(".png")])
if n_tiles != len(idx):   # a blank tile was skipped: the order no longer maps; exempt nothing rather than guess
    print(f"dull-exempt-tiles: {n_tiles} tiles vs {len(idx)} frames, no exemptions", file=sys.stderr); print(""); sys.exit(0)
out = []
for k, row in enumerate(idx, 1):
    s = shots.get(row[3], {})
    if s.get("groundClass") == "FTG" or s.get("component") == "PageStage" or s.get("dullExempt"):
        out.append(f"t{k:02d}.png")
print(",".join(out))
