#!/usr/bin/env python3
"""Turn staged or made assets into Master_Asset_Registry row drafts (Sam's rule: no asset in a video without a registry row; best use AND limit in column K).
  python3 scripts/assets/register_rows.py STAGE/manifest.json [--first-id 170] > rows.tsv
Prints tab-separated draft rows: ID, folder, name, path, licence, credit, source url, best use & limit. Claude pastes them into the sheet with update_values (never into columns H or I)
and then runs registry-build; this script never touches the sheet. Made plates use kind "made, simulation" and licence "own work (simulation)"."""
import json, sys
mf = sys.argv[1]; first = int(sys.argv[sys.argv.index("--first-id") + 1]) if "--first-id" in sys.argv else 170
for k, h in enumerate(json.load(open(mf))):
    made = h.get("source") == "made"
    best = h.get("best") or ("Best use: one full-frame shot where it is the real thing the narration names. Limit: 1 beat run per episode; 8% of an act. Not for: under a caption it does not match." if not made else
            "Best use: the physical demonstration the narration names, full frame, with at most one label. Limit: 1 shot per episode. Not for: a second demonstration in the same act.")
    print("\t".join(["SRC-%03d" % (first + k), "11_Sources", h["title"][:80], h["file"], h["licence"], h["author"], h.get("page", ""), best]))
