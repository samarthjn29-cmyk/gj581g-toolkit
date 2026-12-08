"""Find a phrase's box on a scanned page (tesseract word boxes, fuzzy match). Cached to ocr_cache.json."""
import json, os, re, difflib
import pytesseract
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "ocr_cache.json")
_c = json.load(open(CACHE)) if os.path.exists(CACHE) else {}
norm = lambda s: re.sub(r"[^a-z]", "", s.lower().replace("ſ", "s"))

def words(path):
    if path not in _c:
        d = pytesseract.image_to_data(Image.open(path).convert("L"), output_type=pytesseract.Output.DICT)
        _c[path] = [(d["text"][i], d["left"][i], d["top"][i], d["width"][i], d["height"][i], d["line_num"][i], d["block_num"][i], d["par_num"][i])
                    for i in range(len(d["text"])) if d["text"][i].strip()]
        json.dump(_c, open(CACHE, "w"))
    return _c[path]

def boxes(path, phrase):
    """returns a list of line boxes (x0,y0,x1,y1) in image px covering the phrase, best fuzzy match"""
    W = words(path); target = [norm(t) for t in phrase.split() if norm(t)]
    seq = [norm(w[0]) for w in W]
    best, bi = 0, None
    for i in range(len(seq) - len(target) + 1):
        sc = sum(difflib.SequenceMatcher(None, a, b).ratio() for a, b in zip(seq[i:i + len(target)], target)) / len(target)
        if sc > best: best, bi = sc, i
    if bi is None or best < 0.6:
        raise KeyError((phrase, best))
    hit = W[bi:bi + len(target)]
    lines = {}
    for t, x, y, w, h, ln, bn, pn in hit:
        k = (bn, pn, ln); a = lines.setdefault(k, [x, y, x + w, y + h])
        a[0], a[1], a[2], a[3] = min(a[0], x), min(a[1], y), max(a[2], x + w), max(a[3], y + h)
    return [tuple(v) for v in sorted(lines.values(), key=lambda v: (v[1], v[0]))], best

if __name__ == "__main__":
    import sys
    print(boxes(sys.argv[1], sys.argv[2]))
