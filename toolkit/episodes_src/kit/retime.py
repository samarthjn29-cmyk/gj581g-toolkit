"""Map times on an old narration take to a new take of the same script (Sam re-recorded WCL-E02 acts 1-2, 6 Dec 2026).

The two word lists ([word, start, end]) are matched word by word (difflib on normalised words); a time on the old take
maps to the new take by straight lines between matched word starts and ends (inside a pause, the pause is stretched
or shrunk in proportion). Use it to move hard-coded plan times (shot starts, word-search hints) onto the new take.
"""
import bisect, difflib, re

_n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())


def build(old, new):
    a, b = [_n(w[0]) for w in old], [_n(w[0]) for w in new]
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    pts = [(0.0, 0.0)]
    for blk in sm.get_matching_blocks():
        for k in range(blk.size):
            o, n = old[blk.a + k], new[blk.b + k]
            pts += [(o[1], n[1]), (o[2], n[2])]
    pts = sorted(set(pts))
    clean = [pts[0]]
    for p in pts[1:]:
        if p[0] > clean[-1][0] and p[1] >= clean[-1][1]:
            clean.append(p)
    xs, ys = [p[0] for p in clean], [p[1] for p in clean]
    matched = sum(blk.size for blk in sm.get_matching_blocks())

    def f(t):
        if t <= xs[0]:
            return ys[0]
        if t >= xs[-1]:
            return round(ys[-1] + (t - xs[-1]), 2)
        i = bisect.bisect_right(xs, t) - 1
        x0, x1, y0, y1 = xs[i], xs[i + 1], ys[i], ys[i + 1]
        return round(y0 + (t - x0) * (y1 - y0) / (x1 - x0), 2)

    f.matched, f.old_n, f.new_n = matched, len(old), len(new)
    return f
