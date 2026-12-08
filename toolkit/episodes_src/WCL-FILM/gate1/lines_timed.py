"""WCL-FILM Gate 1: the script lines (Claude Doc v4 Voice column, doc_sections/) timed on Sam's paced takes.
Film time: ch0 at 0; a printed chapter card in the silence between files (CARD s); each next file starts after it."""
import json, os, re, difflib, sys
HERE = os.path.dirname(os.path.abspath(__file__))
VOICE = os.environ.get("VOICE", "/mnt/user-data/uploads/Decked out Data/projects/WCL_FILM/voice/eleven")
PAIRS = {"0-1": ([("00_eyes", "01_00_eyes.md"), ("01_flower", "02_01_flower.md")], 0.0, 0),
         "2-3": ([("02_shutter", "03_02_shutter.md"), ("03_window", "04_03_window.md")], 310.75, 2)}   # ch1 voice ends 307.81 + 0.54 + 2.4
PAIR = os.environ.get("PAIR", "0-1")
FILES, T0, CH0 = PAIRS[PAIR]
CARD = 2.4                         # chapter card hold between files (s)
LEAD = 0.54                        # silence after the last word of a file before its card
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("kendall", "kendal").replace("colour", "color"))
NUM = {"1792": ["seventeen", "ninetytwo"], "1794": ["seventeen", "ninetyfour"], "150": ["a", "hundred", "and", "fifty"], "50": ["fifty"], "31": ["thirtyone"]}
def doc_lines(md):
    out = []
    for l in open(os.path.join(HERE, "..", "story", "doc_sections", md)):
        if l.startswith("| ") and not l.startswith("| Voice") and not l.startswith("| ---"):
            v, pic = [c.strip() for c in l.strip().strip("|").split(" | ", 1)]
            out.append({"text": re.sub(r"\[[^\]]*\]\s*", "", v).strip(), "pic": pic.rstrip(" |")})
    return out
def run():
    film, t_off, chapters = [], T0, []
    for k_, (rec, md) in enumerate(FILES):
        ch = CH0 + k_
        W = json.load(open(os.path.join(VOICE, f"{rec}_paced_words.json")))
        L = doc_lines(md)
        toks, owner = [], []
        for k, l in enumerate(L):
            for t in l["text"].split():
                toks.append(norm(t)); owner.append(k)
        wn = []
        for w, a, b in W:
            n = norm(w); wn.append(n)
        sm = difflib.SequenceMatcher(None, wn, toks, autojunk=False)
        first = {}
        for tag, i1, i2, j1, j2 in sm.get_opcodes():
            for k in range(min(i2 - i1, j2 - j1) if tag != "equal" else i2 - i1):
                ln = owner[j1 + k]
                first.setdefault(ln, i1 + k)
        for k, l in enumerate(L):
            i = first.get(k)
            if i is None:            # a line that only partly matched: take the next matched word
                i = min(v for kk, v in first.items() if kk > k)
            l["start"] = round(W[i][1] + t_off, 2); l["ch"] = ch; l["wi"] = i
        for k, l in enumerate(L):
            l["end"] = L[k + 1]["start"] if k + 1 < len(L) else round(W[-1][2] + t_off, 2)
        words = [[w, round(a + t_off, 3), round(b + t_off, 3), ch] for w, a, b in W]
        end = round(W[-1][2] + t_off + LEAD, 2)
        chapters.append({"ch": ch, "rec": rec, "start": t_off, "voice_end": round(W[-1][2] + t_off, 2), "card": [end, round(end + CARD, 2)]})       # every chapter is followed by a card (the next pair starts after it)
        film.append({"lines": L, "words": words})
        t_off = end + CARD
    json.dump({"chapters": chapters, "lines": [l for f in film for l in f["lines"]], "words": [w for f in film for w in f["words"]]},
              open(os.path.join(HERE, f"film_timed_ch{PAIR}.json"), "w"), indent=1, ensure_ascii=False)
    return chapters, film
if __name__ == "__main__":
    C, F = run()
    print(C)
    for f in F:
        for l in f["lines"]: print(f"{l['ch']} {l['start']:7.2f} {l['end']-l['start']:5.2f} | {l['text'][:80]}")
