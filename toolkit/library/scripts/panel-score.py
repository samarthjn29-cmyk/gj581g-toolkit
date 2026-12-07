#!/usr/bin/env python3
"""panel-score.py: score a blind judge's answers against the hidden key and append the result to the act's panel log.

  python3 scripts/panel-score.py KEY.json JUDGE.txt QA_DIR "label (what changed)" [--ref reflib_colour]

JUDGE.txt is the judge's reply as given (lines like `01 B high: tell`, then a last line of common tells).
Writes one row to QA_DIR/panel_log.csv and prints the trend against the previous rows.

Why (Sam, 7 Dec 2026, point 3): a single-production act stays identifiable to a blind judge at some level, so the panel is a
PROGRESS MEASURE, not a pass gate. What counts is the trend: fewer trials found, fewer high-confidence calls, and tells that
move from what we can fix (a look, a device) to what we cannot (that it is one production). Also replaces scoring by hand."""
import csv, datetime, json, os, re, sys

key_f, judge_f, qa, label = sys.argv[1:5]
ref = sys.argv[sys.argv.index("--ref") + 1] if "--ref" in sys.argv else os.environ.get("REF_DIR", "reflib")
key = json.load(open(key_f))
rows = re.findall(r"^\s*(\d{1,2})\s+([ABCD])\s+(high|medium|low)\s*:\s*(.+)$", open(judge_f).read(), re.M)
if len(rows) != len(key): sys.exit(f"read {len(rows)} answers, key has {len(key)}: check the judge's reply")
found = [r for r in rows if key[str(int(r[0]))] == r[1]]
conf = {c: sum(1 for r in rows if r[2] == c) for c in ("high", "medium", "low")}
found_high = sum(1 for r in found if r[2] == "high")
tells = open(judge_f).read().strip().splitlines()[-1][:300]
log = os.path.join(qa, "panel_log.csv"); new = not os.path.exists(log)
with open(log, "a", newline="") as f:
    w = csv.writer(f)
    if new: w.writerow(["date", "label", "ref_set", "trials", "found", "found_high", "high", "medium", "low", "common_tells"])
    w.writerow([datetime.date.today().isoformat(), label, os.path.basename(ref.rstrip("/")), len(rows), len(found), found_high, conf["high"], conf["medium"], conf["low"], tells])
hist = list(csv.DictReader(open(log)))
print(f"found {len(found)}/{len(rows)}; high-confidence {conf['high']} (found with high {found_high}); medium {conf['medium']}; low {conf['low']}")
print("trend (same reference set):")
for h in [h for h in hist if h["ref_set"] == os.path.basename(ref.rstrip("/"))]:
    print(f"  {h['date']}  found {h['found']:>2}/{h['trials']}  high {h['high']:>2}  low {h['low']:>2}  {h['label']}")
