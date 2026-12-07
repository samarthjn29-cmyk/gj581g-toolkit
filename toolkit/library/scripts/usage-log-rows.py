#!/usr/bin/env python3
"""usage-log-rows.py ACT.json EPISODE_ID "BEAT SHEET LABEL" [DATE]  -> JSON rows for the tracker's Episode_Usage_Log.

After "LOCKED FOR UPLOAD" every beat's asset IDs go into Episode_Usage_Log (gj581g-library-build Gate 3). This builds the
15 columns (Episode_ID, Beat_Sheet_File, Beat, Visual..Packaging IDs, Source_IDs, Date_Logged) from the LOCKED act file,
not the Gate 1 beat sheet, so the log matches what was rendered: shot-level IDs for every beat of the shot (beatTimes),
sound cues by their time inside the beat, music beds over the whole act and MUS-011 sweeps at their time.
Append the printed rows with the Sheets connector (append_values, range Episode_Usage_Log!A1).
7 Dec 2026: written for WCL-E02 act 3; act 2's rows (locked 4 Dec) were missing and were added the same day."""
import json, re, sys, datetime
act_path, ep, label = sys.argv[1:4]
date = sys.argv[4] if len(sys.argv) > 4 else datetime.date.today().isoformat()
a = json.load(open(act_path))
PREF = {"VIS": 3, "TXT": 4, "MOT": 5, "TRN": 6, "LOK": 7, "SFX": 8, "MUS": 9, "TEX": 10, "MAP": 11, "PKG": 12, "SRC": 13}
music = [m for m in a.get("music", []) if "id" in m]
rows = []
for b in a["beats"]:
    ids = set(re.findall(r"\b(?:VIS|TXT|MOT|TRN|LOK|TEX|MAP|PKG|SRC)-\d{3}\b", json.dumps({k: v for k, v in b.items() if k != "note"})))
    for bid, s, e in b.get("beatTimes", [[b["id"], b["start"], b["end"]]]):
        r = [ep, label, bid] + [""] * 11 + [date]
        cues = {c["id"] for c in a.get("audio", []) if s <= c["atSec"] < e}
        mus = set()
        for m in music:
            if m["id"] == "MUS-011":
                if s <= m.get("at", -1) < e: mus.add(m["id"])
            elif m.get("at", 0) < e and (m.get("until") is None or m["until"] > s):
                mus.add(m["id"])
        every = ids | cues | mus
        for p, i in PREF.items():
            r[i] = ", ".join(sorted(x for x in every if x.startswith(p)))
        rows.append(r)
print(json.dumps(rows, separators=(",", ":")))
print(f"{len(rows)} rows", file=sys.stderr)
