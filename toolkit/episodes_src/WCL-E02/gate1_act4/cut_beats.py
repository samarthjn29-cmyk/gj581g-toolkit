"""Beat boundaries for WCL-E02 act 4 from Sam's assembled act 4 audio (04_page.mp3 with a4-51 dropped and the four insert clips
spliced in: assemble.py, act4_words_final.json / act4_lines_final.json). Every beat 2.0-3.5 s, cut in the middle of a pause
where one exists (method of gate1_act3/cut_beats.py). Forced cuts: every shot start (SHOTS: the first word of a line,
cut in the middle of the pause before it)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open("act4_words_final.json"))
LN = json.load(open("act4_lines_final.json"))
END = round(W[-1][2] + 0.0, 2)
bonus = lambda w: 1.0 if w.rstrip('"”').endswith((".", "?", "!")) else (0.3 if w.endswith((",", ";", ":")) else 0.0)
cands = [(round((W[i][2] + W[i + 1][1]) / 2, 2), W[i + 1][1] - W[i][2] + bonus(W[i][0])) for i in range(len(W) - 1)]
def before_line(lid):
    s = LN[lid][0]
    for i, (w, a, b) in enumerate(W):
        if abs(a - s) < 0.02: return round((W[i - 1][2] + a) / 2, 2)
    raise KeyError(lid)
SHOTS = [("A", "a4-01"), ("B", "a4-50"), ("C", "a4-50b"), ("D", "a4-05"), ("E", "a4-06"), ("F", "a4-09"), ("G", "a4-10"),
         ("H", "a4-13"), ("I", "a4-14"), ("J", "a4-64"), ("K", "a4-53"), ("L", "a4-54"), ("M", "a4-52"), ("N", "a4-55"),
         ("O", "a4-23"), ("P", "a4-66"), ("Q", "a4-29"), ("R", "a4-31"), ("S", "a4-61"), ("T", "a4-33"), ("U", "a4-37"),
         ("V", "a4-68"), ("W", "a4-62")]
NUDGE = {}
STARTS = [("A", 0.0)] + [(s, NUDGE.get(s, before_line(l))) for s, l in SHOTS[1:]]
def segment(t0, t1):
    pts = [(t0, 0.0)] + [c for c in cands if t0 + 1.9 < c[0] < t1 - 1.9] + [(t1, 0.0)]
    best = {0: (0.0, None)}
    for k in range(1, len(pts)):
        t, sc = pts[k]
        opts = [(best[j][0] + sc, j) for j in best if 2.0 <= t - pts[j][0] <= 3.5]
        if opts: best[k] = max(opts)
    k = len(pts) - 1
    if k not in best:
        if 2.0 <= t1 - t0 <= 4.0:
            print(f"NOTE one {t1 - t0:.2f} s beat {t0}-{t1}"); return [t1]
        mids = [(abs(c - (t0 + t1) / 2), c) for c, _ in cands if t0 + 1.85 <= c <= t1 - 1.85]
        if mids and t1 - t0 <= 7.0:
            c = min(mids)[1]; print(f"NOTE cut at {c} (nearest the middle of {t0}-{t1})"); return [c, t1]
        raise SystemExit(f"no 2.0-3.5 s layout between {t0} and {t1}")
    out = []
    while k is not None:
        out.append(pts[k][0]); k = best[k][1]
    return out[::-1][1:]
bounds = [t for _, t in STARTS] + [END]
cuts = [0.0]
for i in range(len(bounds) - 1): cuts += segment(bounds[i], bounds[i + 1])
shot_of = lambda t: [s for s, t0 in STARTS if t0 <= t + 1e-6][-1]
beats = []
for i in range(len(cuts) - 1):
    s, e = cuts[i], cuts[i + 1]
    line = " ".join(w for w, a, b in W if s - 0.01 <= a < e - 0.01)
    beats.append([f"E02-A4-{i + 1:02d}", round(s, 2), round(e, 2), line, shot_of(s)])
json.dump(beats, open("act4_cuts.json", "w"), indent=1, ensure_ascii=False)
for b in beats: print(b[0], f"{b[4]:2s}", f"{b[1]:7.2f} {b[2]:7.2f} {b[2]-b[1]:4.2f}", b[3])
print(len(beats), "beats; end", END)
