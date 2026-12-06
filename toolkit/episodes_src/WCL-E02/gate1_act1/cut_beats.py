"""Beat boundaries for WCL-E02 act 1 'The opened eye' from Sam's final take (01_fragments_paced160, 198.1 s):
every beat 2.0-3.5 s, cut in the middle of a pause where one exists (method of WCL-E01 gate1_act7/cut_beats.py).
Act time = take time (no lead: the act opens on the draw, plan shot A). The act ends at the plan's last shot end
(198.10) + the plan's 2.5 s of MUS-016 alone = 200.60; the last beat may run to 4.0 s into that tail.
Forced cuts: every shot start in the Director's plan section 4 (exact plan times), plus the in-shot changes the plan
fixes to words (cut 0.30 s before the word, the plan's own shot-start convention, never before the previous word's end;
the hit at 90.85 exactly; P's 'A watch-glass is' at 0.10 s before the word, the only layout that fits 2.0-3.5 s)."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
import sys
sys.path.insert(0, "../../kit")
W_OLD = json.load(open("../voice/01_fragments_paced160_words.json"))
TAIL = 2.5
# Sam re-recorded act 1 (6 Dec 2026, 01_fragments_v2.mp3, used as recorded): the plan times below are on the old paced
# take; retime.build maps each onto the new take by matched words.
W = json.load(open("../voice/01_fragments_v2_words.json"))
from retime import build
T = build(W_OLD, W)
END = round(W[-1][2] + 0.04 + TAIL, 2)
bonus = lambda w: 1.0 if w.rstrip('"”').endswith((".", "?", "!")) else (0.3 if w.endswith((",", ";", ":")) else 0.0)
cands = [(round((W[i][2] + W[i + 1][1]) / 2, 2), W[i + 1][1] - W[i][2] + bonus(W[i][0])) for i in range(len(W) - 1)]
# shot starts (plan section 4)
SHOTS = [("A", 0.00), ("B", 9.62), ("C", 17.56), ("D", 31.85), ("E", 43.33), ("F", 49.98), ("G", 55.40), ("H", 65.65),
         ("I", 72.93), ("J", 75.67), ("K", 99.28), ("L", 104.78), ("M", 126.04), ("N", 130.44), ("O", 135.04),
         ("P", 139.86), ("Q", 150.38), ("R", 154.79), ("S", 160.59), ("T", 170.78), ("U", 181.25), ("V", 190.53)]
# in-shot changes fixed to words (plan section 4): (word time, offset before the word)
INSHOT = [(23.66, .30), (27.99, .30), (78.85, .30), (86.67, .30), (90.85, 0.0), (94.11, .30), (110.09, .30),
          (117.01, .30), (121.16, .30), (144.18, .10), (158.13, .30), (163.71, .30), (174.32, .30), (186.61, .30)]
def inshot(t, off):
    if off == 0.0:
        return t
    prev_end = max(b for w, a, b in W if b <= t + 1e-6)
    return round(max(t - off, prev_end), 2)
SHOTS = [(k, T(t)) for k, t in SHOTS]
INSHOT = [(T(t), o) for t, o in INSHOT]
req = sorted({t for _, t in SHOTS[1:]} | {inshot(t, o) for t, o in INSHOT})
def segment(t0, t1, last=False):
    pts = [(t0, 0.0)] + [c for c in cands if t0 + 1.9 < c[0] < t1 - 1.9] + [(t1, 0.0)]
    best = {0: (0.0, None)}
    for k in range(1, len(pts)):
        t, sc = pts[k]
        hi = 4.0 if (last and k == len(pts) - 1) else 3.5
        opts = [(best[j][0] + sc, j) for j in best if 2.0 <= t - pts[j][0] <= hi]
        if opts:
            best[k] = max(opts)
    k = len(pts) - 1
    if k not in best:
        if 2.0 <= t1 - t0 <= 4.0:  # new take (6 Dec 2026): a stretch too short to split keeps one beat up to 4.0 s
            print(f"NOTE one {t1 - t0:.2f} s beat {t0}-{t1} (too short to split into two 2.0 s beats)")
            return [t1]
        mids = [(abs(c - (t0 + t1) / 2), c) for c, _ in cands if t0 + 1.85 <= c <= t1 - 1.85]
        if mids and t1 - t0 <= 7.0:  # new take: no pause-scored layout, so the word gap nearest the middle
            c = min(mids)[1]
            print(f"NOTE cut at {c} (nearest word gap to the middle of {t0}-{t1})")
            return [c, t1]
        raise SystemExit(f"no 2.0-3.5 s layout between {t0} and {t1}")
    out = []
    while k is not None:
        out.append(pts[k][0]); k = best[k][1]
    return out[::-1][1:]
bounds = [0.0] + req + [END]
cuts = [0.0]
for i in range(len(bounds) - 1):
    cuts += segment(bounds[i], bounds[i + 1], last=(i == len(bounds) - 2))
shot_of = lambda t: [s for s, t0 in SHOTS if t0 <= t + 1e-6][-1]
beats = []
for i in range(len(cuts) - 1):
    s, e = cuts[i], cuts[i + 1]
    line = " ".join(w for w, a, b in W if s - 0.01 <= a < e - 0.01)
    beats.append([f"E02-A1-{i + 1:02d}", round(s, 2), round(e, 2), line, shot_of(s)])
json.dump(beats, open("act1_cuts.json", "w"), indent=1, ensure_ascii=False)
for b in beats: print(b[0], b[4], f"{b[1]:7.2f} {b[2]:7.2f} {b[2]-b[1]:4.2f}", b[3])
print(len(beats), "beats, act", END, "s")
