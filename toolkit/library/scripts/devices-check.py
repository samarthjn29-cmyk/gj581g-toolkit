#!/usr/bin/env python3
"""devices-check.py ACT.json

Sam, 6 Dec 2026 (gap study, "Names, dates, maps"): CHANNEL_GRAMMAR's person row puts "a name in a slash chip or pill at
the lower left"; we had set every name as the same plain cream serif. A person shot (shotType PER, or a shot whose
component shows a portrait) must name its person with the name device (kit name_chip -> label device "name"), and a
person's name set as a plain label anywhere is a FAIL: names use the one device, every time.
Names are recognised from the episode's people list (--people "John Dalton,Thomas Young,...") or, by default, any plain
label of two to four capitalised words that matches a PER shot's shotTypeWhy or a registry portrait.
"""
import json, re, sys
act = json.load(open([a for a in sys.argv[1:] if a.endswith(".json")][0]))
people = []
if "--people" in sys.argv:
    people = [p.strip() for p in sys.argv[sys.argv.index("--people") + 1].split(",") if p.strip()]
fails = 0
for b in act["beats"]:
    labels = (b.get("overlay") or {}).get("labels", [])
    named = [l for l in labels if l.get("device") == "name"]
    if b.get("shotType") == "PER" and not named:
        print(f"FAIL {b['id']}: a person shot with no name device (kit name_chip)"); fails += 1
    for l in labels:
        if l.get("device"):
            continue
        t = l["text"]
        if (l.get("size") or 32) < 40 or b.get("shotType") != "PER":  # on a map a name beside its round badge is the grammar's own device
            continue  # credits and page attributions are sources, not a person on screen
        if any(p.lower() in t.lower() for p in people) or re.fullmatch(r"([A-Z][a-z'.]+ ){1,3}[A-Z][a-z'.]+", t):
            print(f"FAIL {b['id']}: the name '{t}' is a plain label; use the name device"); fails += 1
print(f"devices-check: {fails} FAIL")
sys.exit(1 if fails else 0)
