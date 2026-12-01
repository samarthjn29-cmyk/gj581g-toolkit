"""Act-time warp for WCL-E01 act 7 re-paced at 160 wpm (Sam, 1 Dec 2026 at Gate 3: "In some places it felt like the
pauses were a little too long."; "Tighter, about 160 wpm (Recommended)"). Maps an act time on the 149 wpm take
(07_left_paced_words.json) to the same moment on the 160 wpm take (07_left_paced160_words.json), piecewise linear
between word starts and ends; inside a pause the shortened gap is scaled; before the first word and after the last the
offset is kept. LEAD 2.4 s title in both."""
import json, os, bisect
H = os.path.dirname(os.path.abspath(__file__))
LEAD = 2.4
O = json.load(open(os.path.join(H, "07_left_paced_words.json")))
N = json.load(open(os.path.join(H, "07_left_paced160_words.json")))
XS, YS = [], []
for (t, a, b), (_, c, d) in zip(O, N):
    XS += [a + LEAD, b + LEAD]; YS += [c + LEAD, d + LEAD]


def warp(t):
    if t <= XS[0]:
        return round(t - XS[0] + YS[0], 3)
    if t >= XS[-1]:
        return round(t - XS[-1] + YS[-1], 3)
    i = bisect.bisect_right(XS, t) - 1
    x0, x1, y0, y1 = XS[i], XS[i + 1], YS[i], YS[i + 1]
    return round(y0 + (t - x0) * ((y1 - y0) / (x1 - x0) if x1 > x0 else 1), 3)
