"""WCL-E02 act 1 v7 publish notes: every SRC/MUS/SFX ID in the act, credited from the registry mirror.
Credits go in the description, never on screen. Captions: act 1's voice is unchanged since v4, so WCL-E02_act01_en.srt stands."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.join(HERE, "../../../library")
act = json.load(open(f"{LIB}/src/episodes/ep02-act01.json"))
used = sorted(set(re.findall(r"\b(?:SRC|MUS|SFX)-\d{3}\b", json.dumps({k: v for k, v in act.items() if k != "note"}))))
music_ids = {m["id"] for m in act["music"] if "id" in m}
used = [u for u in used if not u.startswith("MUS") or u in music_ids]
reg = {r[0]: r for r in json.load(open(f"{LIB}/scripts/data/registry_values.json"))["values"][1:] if r}
groups = {"SRC": "Sources used on screen (credit in description, never on screen)", "MUS": "Music", "SFX": "Sound effects"}
out = ["# WCL-E02 act 1 v7 — publish notes (credits for the description)", "", "Gate 3 candidate, 4 Dec 2026 (act 1 rebuilt with one use per picture per episode).", ""]
for g, title in groups.items():
    out += [f"## {title}"]
    for u in used:
        if u.startswith(g):
            r = reg.get(u)
            out.append(f"- {u} · {r[2]} — {r[3] or r[5]}" if r else f"- {u} · NOT IN REGISTRY MIRROR")
    out.append("")
os.makedirs(f"{LIB}/release/WCL-E02", exist_ok=True)
open(f"{LIB}/release/WCL-E02/act01_publish.md", "w").write("\n".join(out))
print("publish ids", len(used), [u for u in used if u not in reg], [u for u in used if u in reg and reg[u][6] != "Active"])
