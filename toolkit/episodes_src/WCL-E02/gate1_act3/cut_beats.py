"""Beat boundaries for WCL-E02 act 3 'Three numbers' from Sam's final take 03_numbers.mp3 (NAR-012, 204.12 s;
two parts joined, part 1's unfinished 'Your phone's been...' cut). Word times: ../voice/03_numbers_words.json (no trim:
the take opens on 'Thomas' at 0.00; the last word ends 203.86 s). Act time = take time; the act ends at the take's end
(204.12 s): act 4 opens on this act's last frame (the speck question), as act 3 opened on act 2's.
Every beat 2.0-3.5 s, cut in the middle of a pause where one exists (method of gate1_act2/cut_beats.py).
Forced cuts: every shot start (SHOTS below), each at the middle of the pause before the shot's first word; in-shot
changes are placed by the generator on words, not forced here."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
W = json.load(open("../voice/03_numbers_words.json"))
END = 204.12
bonus = lambda w: 1.0 if w.rstrip('"”').endswith((".", "?", "!")) else (0.3 if w.endswith((",", ";", ":")) else 0.0)
cands = [(round((W[i][2] + W[i + 1][1]) / 2, 2), W[i + 1][1] - W[i][2] + bonus(W[i][0])) for i in range(len(W) - 1)]


def before(word, after):
    """the cut in the pause before the first `word` at or after `after` (act s)"""
    for i, (w, a, b) in enumerate(W):
        if w.strip('.,?!"[]').lower() == word.strip(".,?!\"[]").lower() and a >= after - 1e-6:
            return round((W[i - 1][2] + a) / 2, 2)
    raise KeyError(word)


# shot starts: (shot id, first word, search from = the line's start s)
SHOTS = [("A", None, 0), ("B", "Find", 6.9), ("D", "Here's", 17.9), ("E", "So", 23.8), ("F", "The", 27.4),
         ("G", "Young", 37.7), ("H", "At", 44.1), ("I", "Three?", 51.6), ("J", "Remember", 57.5), ("K", "Now", 60.9),
         ("L", "Then", 75.9), ("M", "And", 80.6), ("N", "Maxwell,", 91.8), ("O", "Your", 98.9), ("P", "Today", 103.9),
         ("Q", "Each", 110.7), ("S", "Stay", 132.5), ("T", "That's", 148.7), ("U", "Now,", 157.0), ("V", "Look", 171.1),
         ("W", "Which", 184.4), ("X", "And", 200.2)]
NUDGE = {"E": 23.78, "X": 199.95}  # E: start 0.06 s later (inside the 23.54-23.90 pause) so 23.78-27.26 is 3.48 s, one beat; X: inside the 199.72-200.34 pause so 199.95-204.12 splits into 2.03 + 2.14
STARTS = [("A", 0.0)] + [(s, NUDGE.get(s, before(w, t))) for s, w, t in SHOTS[1:]]


def segment(t0, t1):
    pts = [(t0, 0.0)] + [c for c in cands if t0 + 1.9 < c[0] < t1 - 1.9] + [(t1, 0.0)]
    best = {0: (0.0, None)}
    for k in range(1, len(pts)):
        t, sc = pts[k]
        opts = [(best[j][0] + sc, j) for j in best if 2.0 <= t - pts[j][0] <= 3.5]
        if opts:
            best[k] = max(opts)
    k = len(pts) - 1
    if k not in best:
        if 2.0 <= t1 - t0 <= 4.0:
            print(f"NOTE one {t1 - t0:.2f} s beat {t0}-{t1}")
            return [t1]
        mids = [(abs(c - (t0 + t1) / 2), c) for c, _ in cands if t0 + 1.85 <= c <= t1 - 1.85]
        if mids and t1 - t0 <= 7.0:
            c = min(mids)[1]
            print(f"NOTE cut at {c} (word gap nearest the middle of {t0}-{t1})")
            return [c, t1]
        raise SystemExit(f"no 2.0-3.5 s layout between {t0} and {t1}")
    out = []
    while k is not None:
        out.append(pts[k][0]); k = best[k][1]
    return out[::-1][1:]


bounds = [t for _, t in STARTS] + [END]
cuts = [0.0]
for i in range(len(bounds) - 1):
    cuts += segment(bounds[i], bounds[i + 1])
shot_of = lambda t: [s for s, t0 in STARTS if t0 <= t + 1e-6][-1]
beats = []
for i in range(len(cuts) - 1):
    s, e = cuts[i], cuts[i + 1]
    line = " ".join(w for w, a, b in W if s - 0.01 <= a < e - 0.01)
    beats.append([f"E02-A3-{i + 1:02d}", round(s, 2), round(e, 2), line, shot_of(s)])
json.dump(beats, open("act3_cuts.json", "w"), indent=1, ensure_ascii=False)
for b in beats: print(b[0], f"{b[4]:2s}", f"{b[1]:7.2f} {b[2]:7.2f} {b[2]-b[1]:4.2f}", b[3])
print(len(beats), "beats, act", END, "s")
