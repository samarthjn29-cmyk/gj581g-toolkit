#!/usr/bin/env python3
"""List the files an act needs that are missing from public/, with each asset's Drive file id (register column W),
so a fresh session fetches them in one batch of Drive downloads instead of reading the registry guard line by line.
(Streamlining, 7 Dec 2026: act 4 Gate 2 needed 20 sound files and one music bed found one at a time.)
usage: python3 scripts/missing-files.py src/episodes/epXX-actYY.json
Prints: ID  path  drive_id  (zip kits: one Drive file holds every path of the ID; unzip into the paths' folder).
Files over 10 MB cannot come through the Drive connector: stage them through a connected G: folder."""
import json, os, re, subprocess, sys

act = sys.argv[1]
out = subprocess.run(["node", "scripts/gate2-qa.mjs", act, "--plan-only"], capture_output=True, text=True).stdout
missing = re.findall(r"^  - ([A-Z]{3}-\d{3}): (\S+)$", out, re.M)
rows = json.load(open("scripts/data/registry_values.json"))
rows = rows["values"] if isinstance(rows, dict) else rows
link = {r[0]: (r + [""] * 25)[22] for r in rows if r}
seen = set()
for aid, path in missing:
    m = re.search(r"/d/([\w-]+)", link.get(aid, ""))
    did = m.group(1) if m else "(no Drive link: " + (link.get(aid) or "none") + ")"
    print(f"{aid}\t{path}\t{did}" + ("" if aid not in seen else "\t(same Drive file)"))
    seen.add(aid)
if not missing:
    print("nothing missing")
