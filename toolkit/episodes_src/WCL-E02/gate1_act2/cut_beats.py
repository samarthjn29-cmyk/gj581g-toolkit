"""Beat boundaries for WCL-E02 act 2 'The shelf that waits' from Sam's final take, trimmed
(library/public/episodes/wcl-e02/02_shelf.mp3, 200.28 s). The word times in ../voice/02_shelf_words.json are for the
UNTRIMMED take: words before 7.45 s are dropped and 7.45 s is subtracted from the rest (never invented).
Every beat 2.0-3.5 s, cut in the middle of a pause where one exists (method of gate1_act1/cut_beats.py).
Act time = take time; the act ends at the take's end (200.28 s; last word ends 200.13 s): act 3 opens on the last frame.
Forced cuts: every shot start of the six-channel shot plan (act2_rows notes / act2_onscreen.md), each at the middle of
the pause before the shot's first word; in-shot changes are placed by the generator on words, not forced here."""
import json, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
TRIM = 7.45
W = [[w, round(a - TRIM, 2), round(b - TRIM, 2)] for w, a, b in json.load(open("../voice/02_shelf_words.json")) if a >= TRIM - 1e-6]
END = 197.95  # Sam 3 Dec 2026: last sentence "And it starts on the screen in front of you." cut (act 3 opens on it); take 02_shelf_v3
bonus = lambda w: 1.0 if w.rstrip('"”').endswith((".", "?", "!")) else (0.3 if w.endswith((",", ";", ":")) else 0.0)
cands = [(round((W[i][2] + W[i + 1][1]) / 2, 2), W[i + 1][1] - W[i][2] + bonus(W[i][0])) for i in range(len(W) - 1)]


def before(word, after):
    """the cut in the pause before the first `word` at or after `after` (act s)"""
    for i, (w, a, b) in enumerate(W):
        if w.strip('.,?!"').lower() == word.lower() and a >= after - 1e-6:
            return round((W[i - 1][2] + a) / 2, 2)
    raise KeyError(word)


# shot starts: (shot id, first word, search from)
SHOTS = [("A", None, 0), ("B", "First", 6.5), ("C", "They", 12.0), ("D", "Today", 17.5), ("E", "But", 21.0),
         ("F", "Edinburgh", 25.0), ("G", "In", 38.5), ("H", "And", 43.3), ("I", "Maxwell", 50.5), ("J", "But", 58.5),
         ("K", "A", 63.0), ("L", "I", 69.0), ("M", "But", 79.0), ("N", "Frithjof", 90.0), ("O", "Testing", 100.0),
         ("P", "A", 106.0), ("Q", "Either", 111.0), ("R", "Think", 118.0), ("S", "And", 126.6), ("T", "1986", 134.0),
         ("U", "The", 140.0), ("V", "Now", 152.5), ("W", "The", 159.0), ("X", "He", 165.0), ("Y", "Young's", 172.5),
         ("Z", "And", 181.5), ("ZA", "Which", 187.0), ("ZB", "First", 195.0)]
# E: 0.07 s earlier; K: 0.17 s later, inside the 62.41-63.15 pause, so 58.51-62.95 splits in two;
# E 0.07 s earlier than the pause middle (still inside the 20.85-21.55 pause) so 21.13-25.56 splits into two beats
NUDGE = {"E": 21.13, "K": 62.95}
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
    beats.append([f"E02-A2-{i + 1:02d}", round(s, 2), round(e, 2), line, shot_of(s)])
json.dump(beats, open("act2_cuts.json", "w"), indent=1, ensure_ascii=False)
json.dump(W, open("act2_words_trimmed.json", "w"))
for b in beats: print(b[0], f"{b[4]:2s}", f"{b[1]:7.2f} {b[2]:7.2f} {b[2]-b[1]:4.2f}", b[3])
print(len(beats), "beats, act", END, "s")
