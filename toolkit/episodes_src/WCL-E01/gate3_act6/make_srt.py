"""English captions for WCL-E01 act 6 from Sam's word times (06_opened_paced_words.json, + 2.4 s slate): the heard
tokens with the transcriber's spellings fixed to the script (Ransome, see-through, Fifty), cues <= 42 characters,
split at sentence and clause ends, held 0.4 s, never over the next cue.  Usage: make_srt.py OUT.srt"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "..", "gate1_act6", "06_opened_paced_words.json")))
FIX = {"Ransom": "Ransome", "Ransom.": "Ransome.", "Ransom,": "Ransome,", "-through.": "see-through.", "50": "Fifty"}
toks = []
for i, (t, a, b) in enumerate(W):
    if t == "see" and i + 1 < len(W) and W[i + 1][0].startswith("-through"):
        continue
    if t.startswith("-through"):
        t = "see-through."
        a = W[i - 1][1]
    toks.append([FIX.get(t, t), a + 2.4, b + 2.4])
caps, cur = [], []
for k, tok in enumerate(toks):
    cur.append(tok)
    text = " ".join(x[0] for x in cur)
    nxt = toks[k + 1][0] if k + 1 < len(toks) else ""
    end = re.search(r"[.?!]$", tok[0]) or (re.search(r"[,;:]$", tok[0]) and len(text) >= 18) or len(text + " " + nxt) > 42 or not nxt
    if end:
        caps.append([cur[0][1], cur[-1][2], text]); cur = []
for i in range(len(caps)):
    nx = caps[i + 1][0] - 0.02 if i + 1 < len(caps) else caps[i][1] + 0.8
    caps[i][1] = min(caps[i][1] + 0.4, nx) if nx > caps[i][1] else caps[i][1]
ts = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t % 1) * 1000)) % 1000:03d}"
open(sys.argv[1], "w").write("\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(caps)))
print(len(caps), "captions")
