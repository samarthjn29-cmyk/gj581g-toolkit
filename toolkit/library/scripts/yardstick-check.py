#!/usr/bin/env python3
"""yardstick-check.py ACT.json

Sam, 6 Dec 2026, after the blind panel found our frames in 24 of 24 trials (project styles/E02_YARDSTICK_STUDY_2026-12-06.md).
He adopted: "Drop most honesty tags", "Fewer caption cards", "Layered maps, denser frames" (and the 20% stock band,
checked by specificity-check.py). What gave us away, and what this checks:

  1 honesty tags   "TODAY", "NOT <x>", "SIMULATION", "ILLUSTRATION", "(simulated)" admit the picture is not the real
                   thing; the channels show the real thing or leave a stand-in unlabelled. FAIL on any such text.
                   A drawn reconstruction may carry one small "RECONSTRUCTION" tag when the beat has "drawn": true.
  2 caption cards  a sentence on screen (a label of 5+ words that is not a name chip / date stamp / small credit) at
                   most once per 30 s of the act; a question on screen ("?") is a FAIL: questions stay in the voice.
  3 maps           every TravellingMap shot carries at least two layers out of: 2+ pins, a route, a portrait badge,
                   a date stamp / timeline; a place shot over 3 s sits on the satellite ground (WARN otherwise).
Density (every picture shot shows its subject in context, no one-job frames) is judged by the Designer and by the
blind panel (study/blind_panel.py): act 3's stills must be found in at most 8 of 24 trials before Sam sees them.
exit 1 on any FAIL.
"""
import json, os, re, sys

act_path = [a for a in sys.argv[1:] if a.endswith(".json")][0]
act = json.load(open(act_path))
TAG = re.compile(r"\bTODAY\b|\bNOT (THE|DALTON|HIS|HER|A|AN)\b|SIMULATION|ILLUSTRATION|\(simulated\)|\bSIMULATED\b", re.I)
fails, warns, sentences = [], [], []
total = act["beats"][-1]["end"] - act["beats"][0]["start"]


def texts(l):
    return " ".join([l.get("text", "")] + list(l.get("lines") or []))


for b in act["beats"]:
    pl = (b.get("props") or {}).get("labels", [])
    labels = list((b.get("overlay") or {}).get("labels", [])) + (pl if isinstance(pl, list) else [])
    for l in labels:
        if not isinstance(l, dict):
            continue
        t = texts(l).strip()
        if not t:
            continue
        if TAG.search(t):
            fails.append(f"{b['id']}: honesty tag '{t[:50]}' (Sam 6 Dec: drop; honesty goes in the narration and description)")
        elif re.search(r"RECONSTRUCTION", t) and not b.get("drawn"):
            fails.append(f"{b['id']}: RECONSTRUCTION tag on a beat not marked \"drawn\": true")
        if l.get("device") in ("name", "date") or (l.get("size") or 32) < 30:
            continue
        if t.rstrip().endswith("?"):
            fails.append(f"{b['id']}: question on screen '{t[:50]}' (questions stay in the voice)")
        elif len(t.split()) >= 5:
            sentences.append((b["start"], b["id"], t[:50]))
    if b.get("component") == "TravellingMap":
        p = b.get("props") or {}
        body = json.dumps(b)
        layers = sum([len(p.get("pins") or []) >= 2, len(p.get("routes") or []) >= 1,
                      bool(re.search(r"badge|portrait", body, re.I)),
                      any((l.get("device") == "date") for l in (b.get("overlay") or {}).get("labels", [])) or "timeline" in body])
        if layers < 2:
            fails.append(f"{b['id']}: map with {layers} layer(s); needs 2+ (pins, route, portrait badge, date/timeline)")
        if b["end"] - b["start"] > 3 and "bluemarble" not in body:
            warns.append(f"{b['id']}: place map over 3 s not on the satellite ground (kit map_shot satellite=True)")
allowed = max(1, int(total // 30))
if len(sentences) > allowed:
    fails.append(f"{len(sentences)} sentence captions in {total:.0f} s (max {allowed}, one per 30 s): " + "; ".join(f"{i} '{t}'" for _, i, t in sentences))
for w in warns:
    print("WARN", w)
for f in fails:
    print("FAIL", f)
print(f"yardstick-check {os.path.basename(act_path)}: {len(fails)} FAIL, {len(warns)} WARN, {len(sentences)} sentence captions (max {allowed})")
sys.exit(1 if fails else 0)
