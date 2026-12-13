#!/usr/bin/env python3
"""D36 on-screen numbers: every number printed on screen is one the narration says or the fact-check passed
(Sam, 13 Dec 2026: "If something can improve our workflow then use it"; rulebook P4 "unverified facts never on screen").

The fact-check gate checks the script. Numbers that only appear on screen (a chart's axis, "151 years", "1 in 100", a
caption under a plate) were never checked: a picture can carry a figure the voice never says. For each text item in
META (cards, captions, labels on diagrams, chart text) every number must be found in at least one of:
  - the narration near the shot (spoken words from 10 s before to 10 s after it; "eighteen forty-four" counts as 1844)
  - the fact-check rows for the chapter's lines (text and fix columns of the film's factcheck CSV)
  - the item's own "fact": "<factcheck row or line id>" whose row holds the number, or "verified": "<where>" (said why)
Source labels are left to D31 (dated labels).
With --cut, numbers drawn into made frames (types in --ocr-types: diagrams, reconstructions, cards, charts, maps) are
also read off the picture (tesseract, a frame at 85% of each shot), because a builder can draw text it never records.
  FAIL  a number on screen found in none of them (read off the picture: numbers of 2+ digits; single digits WARN)

usage: onscreen-facts.py META.json --words WORDS.json [--factcheck film_factcheck.csv] [--words-offset 5.0] [--cut CUT.mp4]
"""
import argparse, csv, json, os, re, sys

ap = argparse.ArgumentParser()
ap.add_argument("meta"); ap.add_argument("--words", required=True); ap.add_argument("--factcheck")
ap.add_argument("--words-offset", type=float, default=0.0); ap.add_argument("--near", type=float, default=10.0)
ap.add_argument("--cut"); ap.add_argument("--ocr-types", default="diagram,reconstruction,chapter_card,quote_card,chart,map")
a = ap.parse_args()

UNITS = {w: i for i, w in enumerate("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split())}
TENS = {w: 10 * i for i, w in enumerate("_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()) if w != "_"}
SCALE = {"hundred": 100, "thousand": 1000, "million": 10 ** 6, "billion": 10 ** 9}
ORD = {"first": 1, "second": 2, "third": 3, "fourth": 4, "fifth": 5, "sixth": 6, "seventh": 7, "eighth": 8, "ninth": 9, "tenth": 10, "half": 0.5}


def toks(text):
    return [t for t in re.split(r"[^a-z0-9.%]+", text.lower().replace("-", " ")) if t]


def numbers_in_words(ts):
    """every number a run of spoken words can mean: cardinals, years said in pairs, digits, ordinals"""
    out, run = set(), []
    def flush():
        if not run: return
        vals = [v for v in run if v != "and"]
        if not vals: run.clear(); return
        total, cur = 0, 0
        for v in vals:
            if v in SCALE: cur = max(cur, 1) * SCALE[v]; total, cur = (total + cur, 0) if SCALE[v] >= 1000 else (total, cur)
            elif v in TENS: cur += TENS[v]
            else: cur += UNITS[v]
        out.add(total + cur)
        groups, g = [], 0                                      # "eighteen forty four" -> 18, 44 -> 1844
        for v in vals:
            if v in SCALE: groups = []; break
            if v in TENS: groups.append(g) if g else None; g = TENS[v]
            elif g and g % 10 == 0 and g >= 20 and UNITS[v] < 10: g += UNITS[v]; groups.append(g); g = 0
            else: groups.append(g) if g else None; g = UNITS[v]
        if g: groups.append(g)
        if len(groups) == 2 and 10 <= groups[0] <= 20: out.add(groups[0] * 100 + groups[1])
        if len(groups) == 2 and groups[1] == 0: out.add(groups[0] * 100)
        for x in vals:
            if x in UNITS: out.add(UNITS[x])
            if x in TENS: out.add(TENS[x])
        run.clear()
    for t in ts:
        if t in UNITS or t in TENS or t in SCALE or (t == "and" and run): run.append(t); continue
        flush()
        if t in ORD: out.add(ORD[t])
        for d in re.findall(r"\d+(?:\.\d+)?", t): out.add(float(d) if "." in d else int(d))
        if t in ("percent", "per", "cent"): pass
    flush()
    if "dozen" in ts: out.add(12)
    return out


def numbers_on_screen(text):
    t = text.replace(",", "")
    return {float(d) if "." in d else int(d) for d in re.findall(r"(?<![A-Za-z])\d+(?:\.\d+)?", t)}


meta = json.load(open(a.meta))
wj = json.load(open(a.words)); words = [(w, s + a.words_offset, e + a.words_offset) for w, s, e in (wj["words"] if isinstance(wj, dict) else wj)]
fc_rows = list(csv.DictReader(open(a.factcheck))) if a.factcheck else []
lines_here = {l for s in meta["shots"] for l in s.get("lines", [])}
fc_text = " ".join(f"{r.get('text', '')} {r.get('fix', '')}" for r in fc_rows if not lines_here or r.get("line") in lines_here)
fc_nums = numbers_in_words(toks(fc_text))
by_id = {}
for r in fc_rows:
    for k in (r.get("row"), r.get("line"), r.get("line_id")):
        if k: by_id.setdefault(k, set()).update(numbers_in_words(toks(f"{r.get('text', '')} {r.get('fix', '')} {r.get('evidence', '')}")))
fails, checked = [], 0
for s in meta["shots"]:
    near = numbers_in_words(toks(" ".join(w for w, ws, we in words if s["t0"] - a.near <= ws <= s["t0"] + s["dur"] + a.near)))
    for tx in s.get("text", []):
        if tx.get("kind") in ("source_label", "underline") or not tx.get("text"): continue
        if tx.get("verified"): continue
        own = by_id.get(tx.get("fact"), set())
        for n in sorted(numbers_on_screen(tx["text"]), key=float):
            checked += 1
            if n in near or n in fc_nums or n in own: continue
            fails.append(f"{s['id']} '{tx['text'][:60]}': {n} is not said near the shot and not in the fact-check rows "
                         "(fix the number, or add \"fact\": <row id> / \"verified\": <source>)")
warns = []
if a.cut:
    import subprocess, tempfile
    try:
        import pytesseract
        from PIL import Image
    except ImportError:
        pytesseract = None; warns.append("--cut given but pytesseract/tesseract is missing: drawn numbers not read (apt install tesseract-ocr; pip install pytesseract)")
    types = set(a.ocr_types.split(","))
    for s in meta["shots"] if pytesseract else []:
        if s.get("type") not in types: continue
        t = s["t0"] + 0.85 * s["dur"]; fp = tempfile.mktemp(suffix=".png")
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", f"{t:.2f}", "-i", a.cut, "-frames:v", "1", "-vf", "scale=1920:-2", fp], check=True)
        if not os.path.exists(fp): warns.append(f"{s['id']}: no frame at {t:.1f} s in the cut (META and cut lengths differ?)"); continue
        txt = pytesseract.image_to_string(Image.open(fp).convert("L")); os.remove(fp)
        known = set().union(*[numbers_on_screen(tx.get("text", "")) for tx in s.get("text", []) if tx.get("kind") == "source_label"] or [set()])
        near = numbers_in_words(toks(" ".join(w for w, ws, we in words if s["t0"] - a.near <= ws <= s["t0"] + s["dur"] + a.near)))
        for n in numbers_on_screen(txt):
            checked += 1
            if n in near or n in fc_nums or n in known or n in by_id.get(s.get("fact"), set()): continue
            msg = f"{s['id']} (read off the picture at {t:.1f} s): {n} is not said near the shot and not in the fact-check rows"
            pool = {str(k) for k in near | fc_nums | known}; sn = str(n)
            misread = any(len(k) == len(sn) and sum(x != y for x, y in zip(k, sn)) == 1 for k in pool)   # OCR read one digit wrong
            (fails if len(sn.replace('.', '')) >= 2 and not misread else warns).append(msg + (" (one digit off a known number: an OCR misread? check by eye)" if misread else ""))
print(f"  {checked} on-screen numbers checked")
for w in warns: print("  WARN D36 " + w)
for f in fails: print("  FAIL D36 " + f)
print("  ok" if not fails else "  FAIL D36")
sys.exit(1 if fails else 0)
