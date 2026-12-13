#!/usr/bin/env python3
"""Copy the approved beat sheet's plan into a chapter META (Sam, 13 Dec 2026: "Yes." to checking the plan first).

plan.json is the beat sheet as data, saved next to the Claude Doc when the beat sheet is written:
  {"film": "WCL-FILM", "chapter": 6, "science": true,
   "shots": [{"id": "D01", "type": "document", "dur": 6.0, "job": "...", "changes": "underline draws",
              "layers": ["desk ground", "page", "shadow"], "label": "DALTON · 1798", "files": ["dalton1798_p34.jpg"],
              "real_share": 1.0}, ...]}
Check it with `rules-check.py plan.json --plan` before Sam approves the beat sheet. After the render, run
`plan-merge.py plan.json chN_meta.json` so META carries job / changes / layers / real_share for the gate (D30, D33);
shots are matched by id. Exit 1 if a META shot has no plan row or a plan row has no META shot.
"""
import json, sys

plan, meta_path = json.load(open(sys.argv[1])), sys.argv[2]
meta = json.load(open(meta_path))
rows = {s["id"]: s for s in plan["shots"]}
keys = ("job", "changes", "layers", "real_share", "undated_ok")
seen, bad = set(), []
for s in meta["shots"]:
    r = rows.get(s["id"])
    if r is None:
        if s.get("type") not in ("chapter_card", "quote_card", "card"):
            bad.append(f"META shot {s['id']} has no row in the plan (a shot the beat sheet never had: add it to the beat sheet and show Sam)")
        continue
    seen.add(s["id"])
    for k in keys:
        if k in r:
            s[k] = r[k]
for k in ("science",):
    if k in plan:
        meta[k] = plan[k]
meta.pop("legacy_plan", None)
missing = [i for i in rows if i not in seen]
if missing:
    bad.append(f"plan rows with no shot in META (cut without telling Sam?): {', '.join(missing)}")
json.dump(meta, open(meta_path, "w"), indent=1)
print(f"merged {len(seen)} shots from the plan into {meta_path}")
for b in bad:
    print("FAIL " + b)
sys.exit(1 if bad else 0)
