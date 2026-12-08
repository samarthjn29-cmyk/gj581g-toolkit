"""English captions (.srt) for the opening + chapter 1, from Sam's paced takes' word times, with the script's spellings."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "..", "gate1", "film_timed_ch0-1.json")))
FIX = [("Kendall", "Kendal"), ("back of a", "back off a"), ("color", "colour"), ("ceiling wax", "sealing-wax"), ("quaker", "Quaker"), ("sky blue", "sky-blue"),
       ("blue green", "blue-green"), ("They're as red as a cherry, John.", "“They’re as red as a cherry, John!”"), ("Lit and Phil", "Lit and Phil")]
cues, cur = [], []
for w, a, b, c in D["words"]:
    cur.append((w, a, b))
    txt = " ".join(x[0] for x in cur)
    end = w.endswith((".", "?", "!")) or (w.endswith(",") and len(txt) > 45)
    if (end and cur[-1][2] - cur[0][1] > 1.0) or len(txt) > 74:
        cues.append(cur); cur = []
if cur: cues.append(cur)
def ts(t):
    h, r = divmod(t, 3600); m, s = divmod(r, 60); return f"{int(h):02d}:{int(m):02d}:{int(s):02d},{int(round((s % 1) * 1000)) % 1000:03d}"
out = []
for i, c in enumerate(cues):
    txt = " ".join(x[0] for x in c)
    for a, b in FIX: txt = txt.replace(a, b)
    if len(txt) > 42:
        mid = len(txt) // 2; k = txt.rfind(" ", 0, mid + 6); txt = txt[:k] + "\n" + txt[k + 1:]
    a = c[0][1]; b = max(c[-1][2] + 0.25, a + 1.0)
    if i + 1 < len(cues): b = min(b, cues[i + 1][0][1] - 0.05)
    out.append(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{txt}\n")
open(sys.argv[1], "w").write("\n".join(out))
print(len(out), "cues")
