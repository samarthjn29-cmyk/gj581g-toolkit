"""Highlight boxes for Henry 1854 pages from tesseract word boxes (henry1854_pNNN.ocr.tsv, psm 4):
box(page, "phrase words") -> [[x, y, w, h], ...] one box per printed line the phrase covers, in image px."""
import csv, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
_cache = {}


def _words(page):
    if page not in _cache:
        rows = list(csv.DictReader(open(os.path.join(HERE, f"henry1854_p{page}.ocr.tsv")), delimiter="\t", quoting=3))
        ws = []
        for r in rows:
            if r["level"] == "5" and r["text"].strip():
                n = re.sub(r"[^a-z0-9]", "", r["text"].lower())
                if n:
                    ws.append((n, (r["block_num"], r["par_num"], r["line_num"]), int(r["left"]), int(r["top"]), int(r["width"]), int(r["height"])))
        _cache[page] = ws
    return _cache[page]


def box(page, phrase, pad=(4, 6), nth=0):
    toks = [re.sub(r"[^a-z0-9]", "", t.lower()) for t in phrase.split()]
    toks = [t for t in toks if t]
    ws = _words(page)
    hits = [i for i in range(len(ws) - len(toks) + 1) if all(ws[i + k][0] == toks[k] for k in range(len(toks)))]
    if len(hits) <= nth:
        raise KeyError(f"p{page}: {phrase!r} not found")
    i = hits[nth]
    span = ws[i:i + len(toks)]
    lines = {}
    for w in span:
        lines.setdefault(w[1], []).append(w)
    out = []
    for ln in lines.values():
        x = min(w[2] for w in ln); y = min(w[3] for w in ln)
        x2 = max(w[2] + w[4] for w in ln); y2 = max(w[3] + w[5] for w in ln)
        # lines are about 49 px tall: use the line's full height (ascenders and descenders) so boxes sit evenly
        out.append([x - pad[0], y - pad[1], x2 - x + 2 * pad[0], max(y2 - y, 46) + 2 * pad[1]])
    return out


if __name__ == "__main__":
    import sys
    print(box(int(sys.argv[1]), sys.argv[2]))
