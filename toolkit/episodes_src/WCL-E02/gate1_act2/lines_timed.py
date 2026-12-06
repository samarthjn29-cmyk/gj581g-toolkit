"""act2_lines_timed.md: each script line of act 2 (story/WCL-E02_script_v5.json, scene 2, in take order) with its start
and end from the trimmed word times (act2_words_trimmed.json). A line ends on the first word, after the cursor, that
matches the line's last word."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("../story/WCL-E02_script_v5.json"))
L = [l for l in S["lines"] if l["scene"] == 2]
W = json.load(open("act2_words_trimmed.json"))
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
LAST = {"a2-06": "blindness", "a2-24": "pigments"}
import json as _j
_last_id = [l["id"] for l in L][-1]
LAST[_last_id] = "idea"  # 6 Dec 2026 take: the act ends after "idea." (act 3 opens on the cut last sentence)
i = 0
out = ["# WCL-E02 act 2: lines with times (02_shelf_v2.mp3, Sam 6 Dec 2026 re-record, trimmed 7.88-197.85 s of the take)", "",
       "| id | start s | end s | spoken | src | planned picture (script) |", "|---|---|---|---|---|---|"]
for l in L:
    last = LAST.get(l["id"], norm(l["text"].split()[-1]))
    j = i
    while norm(W[j][0]) != last:
        j += 1
    out.append(f"| {l['id']} | {W[i][1]:.2f} | {W[j][2]:.2f} | {l['say']} | {l['src']} | {l['pic']} |")
    i = j + 1
assert i == len(W), (i, len(W))
open("act2_lines_timed.md", "w").write("\n".join(out) + "\n")
print("\n".join(out[4:]))
