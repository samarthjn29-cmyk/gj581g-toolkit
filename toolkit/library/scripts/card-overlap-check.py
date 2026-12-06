#!/usr/bin/env python3
"""card-overlap-check.py ACT.json   marks and shapes stay off a picture card unless they are about it.

Why (Sam, WCL-E02 act 3 Gate 2, 6 Dec 2026, frame 23: "Check the placement of red, green and blue dots ... their
placement can be shifted a little bit to the right. Red dot is also coming on Dalton's photo."): the three cone dots
were placed by hand at x 940-1580 while Dalton's card ran to x 990; no check compared a shape with a card.
Every overlay shape (its path's bounding box) and every plain label must keep 16 px clear of every sticker card box,
unless the shape says {"on": "card"} (a mark that points at something on the card). Runs in plan-check and preflight."""
import json, re, sys
GAP = 16   # px clear of a card edge (H_mind marks sit 20 px off its card and read clear on the still)
act = json.load(open(sys.argv[1])); bad = 0
def card_box(s):
    w = s["w"]; h = w * s["size"][1] / s["size"][0]; x, y = s["at"]
    return (x - w / 2, y - h / 2, x + w / 2, y + h / 2)
def path_box(d):
    """bounding box of an absolute SVG path (M, L, H, V, C, Q, A, Z); an arc adds its radius round its end points"""
    toks = re.findall(r"[A-Za-z]|-?\d+(?:\.\d+)?", d); xs, ys, i, cmd, cx, cy, pad = [], [], 0, "M", 0.0, 0.0, 0.0
    n = {"M": 2, "L": 2, "H": 1, "V": 1, "C": 6, "Q": 4, "A": 7, "Z": 0}
    while i < len(toks):
        if toks[i].isalpha(): cmd = toks[i].upper(); i += 1; continue
        a = [float(t) for t in toks[i:i + n[cmd]]]; i += n[cmd]
        if cmd == "H": cx = a[0]
        elif cmd == "V": cy = a[0]
        elif cmd == "A": cx, cy = a[5], a[6]; pad = max(pad, a[0], a[1])
        else:
            for k in range(0, len(a), 2): xs.append(a[k]); ys.append(a[k + 1])
            cx, cy = a[-2], a[-1]
        xs.append(cx); ys.append(cy)
    return (min(xs) - pad, min(ys) - pad, max(xs) + pad, max(ys) + pad)
for b in act["beats"]:
    ov = b.get("overlay") or {}
    cards = [card_box(s) for s in ov.get("stickers", []) if "w" in s and "size" in s]
    if not cards: continue
    for sh in ov.get("shapes", []):
        if sh.get("on") == "card" or "d" not in sh: continue
        x0, y0, x1, y1 = path_box(sh["d"])
        for cx0, cy0, cx1, cy1 in cards:
            if x0 < cx1 + GAP and x1 > cx0 - GAP and y0 < cy1 + GAP and y1 > cy0 - GAP:
                bad += 1; print(f"ON CARD {b['id']}: shape at x {x0:.0f}-{x1:.0f}, y {y0:.0f}-{y1:.0f} touches the card x {cx0:.0f}-{cx1:.0f} (keep {GAP} px clear, or mark it on: card)")
print(f"card-overlap-check: {bad} shape(s) on a card" + ("" if bad else "; all clear"))
sys.exit(1 if bad else 0)
