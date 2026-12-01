"""English captions for WCL-E01 act 7 from Sam's word times (07_left_paced160_words.json, + 2.4 s slate): the heard
tokens with the transcriber's spellings fixed to the script (Ransome, Kendal, daltonisme, daltonismo, colour,
colour-sensing, fifty-one), cues <= 42 characters, split at sentence and clause ends, held 0.4 s, never over the
next cue.  Usage: make_srt.py OUT.srt"""
import json, os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "..", "gate1_act7", "07_left_paced160_words.json")))
FIX = {"Ransom's": "Ransome's", "Deltonisme.": "daltonisme.", "Deltonismo.": "daltonismo.", "Kendall.": "Kendal.",
       "color": "colour", "colors": "colours"}
toks = []
for i, (t, a, b) in enumerate(W):
    if t.startswith("-") and toks:
        toks[-1][0] += t; toks[-1][2] = b + 2.4
        continue
    toks.append([FIX.get(t, t), a + 2.4, b + 2.4])
caps, cur = [], []
for k, tok in enumerate(toks):
    cur.append(tok)
    text = " ".join(x[0] for x in cur)
    nxt = toks[k + 1][0] if k + 1 < len(toks) else ""
    end = re.search(r"[.?!]$", tok[0]) or (re.search(r"[,;:]$", tok[0]) and len(text) >= 18) or len(text + " " + nxt) > 42 or not nxt
    if end:
        caps.append([cur[0][1], cur[-1][2], text]); cur = []
merged = []
for c in caps:
    if merged and len(c[2].split()) == 1 and len(merged[-1][2] + ' ' + c[2]) <= 50 and not re.search(r'[.?!]$', merged[-1][2]):
        merged[-1][1] = c[1]; merged[-1][2] += ' ' + c[2]
    else:
        merged.append(c)
caps = merged
for i in range(len(caps)):
    nx = caps[i + 1][0] - 0.02 if i + 1 < len(caps) else caps[i][1] + 0.8
    caps[i][1] = min(caps[i][1] + 0.4, nx) if nx > caps[i][1] else caps[i][1]
ts = lambda t: f"{int(t // 3600):02d}:{int(t % 3600 // 60):02d}:{int(t % 60):02d},{int(round((t % 1) * 1000)) % 1000:03d}"
open(sys.argv[1], "w").write("\n".join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(caps)))
print(len(caps), "captions")
