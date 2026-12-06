"""Shared estimate for timed texts that clash on screen (used by text-clash-check.py and the six-channel kit's hand-over).

Sam, 6 Dec 2026 (WCL-E02 act 1 v7 at 0:40): "the characters clash with each other which shouldn't be there".
Every timed text in a shot (labels/says/credits, quotes line by line and their source line) gets an on-screen interval
[atSec, untilSec + exit] and a generous box: width = characters x 0.56 x size, height = 1.25 x size per line, from
y - 0.25 size (align right/center respected). Two texts of different owners clash when the intervals overlap by more
than 0.04 s and the boxes overlap (6% side slack). Exit: quotes, labels and chip panels un-wipe in 0.5 s.
"""


def _box(x, y, size, lines, align="left"):
    w = max(len(t) for t in lines) * 0.56 * size
    h = 1.3 * size * len(lines)  # measured 6 Dec 2026 on a rendered quote: the mark band runs y+0.15 size to y+1.19 size
    x0 = x - w if align == "right" else (x - w / 2 if align == "center" else x)
    return (x0, y - 0.1 * size, x0 + w, y - 0.1 * size + h)


def items(shot, exit_sec=0.5):
    dur = shot["end"] - shot["start"]
    ov = shot.get("overlay") or {}
    out = []
    for i, l in enumerate(ov.get("labels", [])):
        lines = [l["text"]] + list(l.get("lines", []))
        out.append({"name": f"label '{l['text'][:28]}'", "owner": l, "at": l.get("atSec", 0),
                    "end": l.get("untilSec", dur) + exit_sec, "box": _box(l["x"], l["y"], l.get("size", 60), lines, l.get("align", "left"))})
    for q in ov.get("quotes", []):
        until = q.get("untilSec", dur)
        q_at = min(w["atSec"] for ln in q["lines"] for w in ln["words"])
        for ln in q["lines"]:
            text = " ".join(w["text"] for w in ln["words"])
            out.append({"name": f"quote line '{text[:28]}'", "owner": q, "at": q_at,
                        "line_at": min(w["atSec"] for w in ln["words"]),
                        "end": until + exit_sec, "box": _box(ln["x"], ln["y"], q.get("size", 80), [text])})
        if q.get("source"):
            s = q["source"]
            out.append({"name": f"quote source '{s['text'][:28]}'", "owner": q, "at": q_at,
                        "end": s.get("untilSec", until) + exit_sec, "box": _box(s["x"], s["y"], q.get("sourceSize", 26), [s["text"]])})
    return out


def _hit(a, b):
    sx = 0.06 * min(a[2] - a[0], b[2] - b[0])
    return a[0] + sx < b[2] and b[0] + sx < a[2] and a[1] < b[3] and b[1] < a[3]


def clashes(shot, exit_sec=0.5):
    its = items(shot, exit_sec)
    pairs = []
    for i in range(len(its)):
        for j in range(i + 1, len(its)):
            a, b = its[i], its[j]
            if a["owner"] is b["owner"] and not (a["name"].startswith("quote source") or b["name"].startswith("quote source")):
                continue  # lines of one quote are laid out together; its source line is checked against them (Sam, 6 Dec: the source under "present.")
            a0, b0 = a.get("line_at", a["at"]), b.get("line_at", b["at"])
            if min(a["end"], b["end"]) - max(a0, b0) > 0.04 and _hit(a["box"], b["box"]):
                pairs.append((a, b))
    return pairs
