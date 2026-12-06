"""act3_lines_timed.md: each script line of act 3 (story/WCL-E02_script_v5.json, scene 3, in take order) with its start
and end from Sam's word times (../voice/03_numbers_words.json, 03_numbers.mp3 = NAR-012, 204.12 s; no trim: the take opens
on 'Thomas' at 0.00 and the last word ends 203.86 s). A line ends on the first word, after the cursor, that matches the
line's last word."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("../story/WCL-E02_script_v5.json"))
L = [l for l in S["lines"] if l["scene"] == 3]
W = json.load(open("../voice/03_numbers_words.json"))
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("colour", "color").replace("neighbour", "neighbor"))
LAST = {"a3-37": "spec"}
i = 0
out = ["# WCL-E02 act 3: lines with times (03_numbers.mp3, NAR-012)", "",
       "| id | start s | end s | spoken | src | planned picture (script) |", "|---|---|---|---|---|---|"]
for l in L:
    toks = [norm(t) for t in l["text"].split() if norm(t)]
    tail = toks[-3:]
    if l["id"] in LAST:
        tail = [LAST[l["id"]]]
    j = i
    while [norm(W[k][0]) for k in range(max(j - len(tail) + 1, 0), j + 1)] != tail:
        j += 1
    out.append(f"| {l['id']} | {W[i][1]:.2f} | {W[j][2]:.2f} | {l['say']} | {l['src']} | {l['pic']} |")
    i = j + 1
print("words used", i, "of", len(W))
open("act3_lines_timed.md", "w").write("\n".join(out) + "\n")
print("\n".join(o.split("|")[1] + "|" + o.split("|")[2] + "|" + o.split("|")[3] for o in out[4:]))
