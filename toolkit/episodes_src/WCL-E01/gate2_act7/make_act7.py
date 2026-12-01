"""WCL-E01 act 7 'What was left' act file (src/episodes/ep01-act07.json) from the approved Gate 1 beat sheet
(Sam, 30 Nov 2026: "Approve"; limits "Raise all (Recommended)"), the plan (director/ep01-act07_plan.md) and Sam's final
take (07_left_paced_149wpm_even, NAR-007) after the 2.4 s title lead. House style (LOK-033 Studio Cream, spoken-word chips
with soft pops, one accent, pages shown at least four ways; art set: abstract brush, screenprint).
Gate 2 changes from the Gate 1 plan (components only, every one an existing registered piece):
  - A0 + A1 are one shot (the act 6 plate keeps drifting under the title, then the chips: no jump at a cut);
  - K2 is a keyword shot on the washed 1793 page (MinimalDataChart takes 1-3 real numbers; eight invented readings would
    break its rule 'numbers the narration says');
  - L1 is a keyword shot on the softened screenprint bloom (no component draws an eye that colours what it looks at);
  - P1 is a keyword shot on the inset ground (SplitComparisonCard needs a registered source in every panel);
  - page shots: B1 clip, B2 card, C1 spotlight, I1 pan, K1 lift, L2 card on its washed page, N1 spotlight (page variety).
Run from library/: python3 ../episodes_src/WCL-E01/gate2_act7/make_act7.py [OUT.json]"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ocrbox import box  # noqa: E402

G1 = os.path.join(HERE, "..", "gate1_act7")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep01-act07.json")
LEAD = 2.4
VOICE_SEC = None  # set below from the 160 wpm take
ROWS = {r[0]: r for r in json.load(open(os.path.join(G1, "act7_rows.json")))}
BEAT = {k: (float(r[2]), float(r[3])) for k, r in ROWS.items()}
ACT_END = BEAT["E01-A7-86"][1]
assert len(ROWS) == 86 and abs(ACT_END - 219.15) < 0.01
WORDS = [(t.strip(".,;?!\"'").lower(), x + LEAD, y + LEAD) for t, x, y in json.load(open(os.path.join(G1, "07_left_paced160_words.json")))]
# Sam, 1 Dec 2026 at Gate 3: "the pauses were a little too long" -> the 160 wpm take; every hand-set `after` below
# is an act time on the old 149 wpm take and is warped onto the new take (gate1_act7/warp160.py).
sys.path.insert(0, G1)
from warp160 import warp  # noqa: E402
import soundfile as _sf  # noqa: E402
VOICE_SEC = round(_sf.info(os.path.join(G1, "07_left_paced_160wpm_even.wav")).duration, 3)


def word(w, after=0.0, end=False):
    after = warp(after) if after else 0.0
    for t, x, y in WORDS:
        if t == w and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


def ids(beats):
    out = []
    for b in beats:
        for col in range(8, 19):
            for x in str(ROWS[b][col]).split(","):
                x = x.strip()
                if x and x != "None" and x not in out:
                    out.append(x)
    return out


TRN = {"push": "TRN-006", "match": "TRN-015", "band": "TRN-011", "block": "TRN-012", "lens": "TRN-017", "flash": "TRN-013",
       "dive": "TRN-022", "leak": "TRN-024", "tear": "TRN-026", "cut": "TRN-001", "canvas": "TRN-004", "flood": "TRN-021",
       "whip": "TRN-028", "draft": "TRN-002", "sweep": "TRN-025", "ink": "TRN-005", "prism": "TRN-019"}
shots, pops = [], []
B = lambda *n: [f"E01-A7-{k:02d}" for k in n]
SRC = "public/assets/sources/"
K = "public/sfx/kit/"
DESK = {"kind": "paper", "seed": 41, "tex": {"file": "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", "strength": 0.25}}
INSET = {"kind": "inset", "act": 7}
ACC = {"accent": True}
PINK, SKY, RED = "#E79AB9", "#86B5E8", "#C8402F"
CARD_IDS = ("VIS-001", "MOT-001", "MOT-003", "LOK-027", "TEX-009")


def shot(beats, sid, component, props, transitionIn, drop=(), extra=(), **kw):
    s, e = BEAT[beats[0]][0], BEAT[beats[-1]][1]
    r = lambda x: round(x - s, 2)
    assets = [x for x in ids(beats) if x not in drop and not x.startswith("TRN-")]
    for x in [TRN[transitionIn], "TRN-001", "LOK-033"] + list(extra):
        if x not in assets:
            assets.append(x)
    d = {"id": sid, "beats": beats, "start": s, "end": e, "component": component, "assets": assets,
         "props": props(r) if callable(props) else props, "beatTimes": [[b, BEAT[b][0], BEAT[b][1]] for b in beats],
         "transitionIn": transitionIn}
    for k, v in kw.items():
        d[k] = v(r) if callable(v) else v
    shots.append(d)
    return d


def chips(d, size, cs, until=None, maxw=None):
    s = d["start"]
    for t, at, x, y, ex in cs:
        room = maxw or ((1800 - x) if x >= 1000 else 760)
        size = min(size, int(room / (0.53 * len(t) + 0.8)))
    for t, at, *_ in cs:  # Gate 3 act 7: a word() lookup can land on the same word in another shot
        assert d["start"] - 0.3 <= at <= d["end"], f"{d['id']}: chip '{t}' at {at} outside the shot"
    assert sum(1 for *_, ex in cs if ex.get("accent")) <= 1, f"{d['id']}: one accent chip per panel"
    if until is not None:
        assert d["start"] < until <= d["end"], f"{d['id']}: until {until} outside the shot"
    panel = {"size": size, "chips": [{"text": t, "atSec": round(at - s, 2), "x": x, "y": y, **ex} for t, at, x, y, ex in cs]}
    if until is not None:
        panel["untilSec"] = round(until - s, 2)
        panel["exitSec"] = 0.25
    d.setdefault("overlay", {}).setdefault("chips", []).append(panel)
    pops.extend(at for _, at, _, _, _ in cs)
    if "TXT-024" not in d["assets"]:
        d["assets"].append("TXT-024")


def hl(page, phrase, at, nth=0):
    return [{"box": b, "atSec": at} for b in box(page, phrase, nth=nth)]


CR = 1150
CX = 1110
END = lambda d: d["end"] - 0.45
ILL = lambda at=0.4, y=1000: {"text": "ILLUSTRATION", "atSec": at, "x": 120, "y": y, "size": 20}

# ---- A0+A1: act 6's last frame (the abstract plate 'drift') carries on; the title, then the remains
a = shot(B(1, 2, 3, 4), "A_title_manchester", "KeywordPanel", lambda r: {
    "panel": {"chips": []},
    "labels": [{"text": "7 · WHAT WAS LEFT", "atSec": 0.75, "untilSec": 2.25, "x": 210, "y": 470, "size": 64}]},
    "match", focus=[960, 540], ground={"kind": "art", "art": "abstract", "layout": "drift", "seed": 9, "soften": 0.4, "builtSec": 30},
    joinFrom={"id": "TRN-015", "file": "public/assets/joins/act6_end_184.36.jpg"}, extra=["TXT-009"])
chips(a, 96, [("for a long time", word("long"), 1000, 380, {}), ("Manchester", word("manchester"), 1000, 500, ACC)], until=word("in", 5.0) - 0.2)
chips(a, 80, [("the same society", word("same"), 1000, 420, {}), ("where he read his paper", word("read"), 1000, 540, {})], until=END(a))

# ---- A2: the museum record, text only (SRC-069; FIX 1)
a2 = shot(B(5, 6, 7), "A2_record", "CleanUICard", lambda r: {
    "kicker": "SCIENCE MUSEUM GROUP · COLLECTION RECORD", "title": "Remains of John Dalton's eyes",
    "nodes": [{"label": "Object number", "detail": "Y1997.6.38"}, {"label": "Made", "detail": "1844"},
              {"label": "Collection", "detail": "Manchester Lit & Phil"}],
    "firstSec": r(word("remains", 14.0)) - 0.2, "stepSec": 0.9},
    "block", ground=DESK, transition={"color": "#F2B48C", "side": "left"})
chips(a2, 96, [("listed simply as", word("simply"), 120, 900, {})], until=END(a2))

# ---- B1: Ransome's idea, in the eye (act 6's eye plate: the front clear, the question at the sensing part). Sam, 30 Nov
# 2026 at Gate 2: "In Episode 1 we had used a lot of text book notes which I feel is way too much" -> act 7 keeps 2 pages
PLATE = {"x": 680, "y": 130, "w": 1060, "h": 830, "tilt": 1.0}
CAPS = [{"text": "THE EYE · SIMPLIFIED", "mono": True, "atSec": -1, "at": [724, 176]},
        {"text": "Lens", "atSec": -1, "at": [880, 912], "anchor": [1050, 650]},
        {"text": "Retina", "atSec": -1, "at": [1560, 318], "anchor": [1428, 398]}]
b1 = shot(B(8, 9), "B1_sensing", "EyeDiagram", lambda r: {
    "mode": "plate", "startSec": 0, "card": PLATE, "captions": CAPS + [{"text": "Optic nerve", "atSec": 0.4, "at": [1500, 800], "anchor": [1560, 640], "size": 30}],
    "outlines": [{"parts": ["aqueous", "vitreous"], "atSec": 0.3, "untilSec": r(word("sensing"))}],
    "question": {"atSec": r(word("sensing"))},
    "labels": [{"text": "ILLUSTRATION", "atSec": 0.4, "x": 120, "y": 960, "size": 20}]},
    "band", ground=INSET, drop=CARD_IDS + ("TXT-011", "TXT-025", "SRC-067", "VIS-072"), extra=["VIS-019", "MOT-002", "MOT-013", "LOK-029"], transition={"dir": "up", "tone": "paper"})
chips(b1, 96, [("Ransome's idea", word("ransom's", 17.0), 120, 560, {})], until=word("sensing") - 0.2, maxw=520)
chips(b1, 96, [("in the sensing", word("sensing"), 120, 560, ACC), ("wasn't new", word("wasn't"), 120, 680, {})], maxw=520)

# ---- B2: Young's own 1807 page (SRC-068), the card with his comment
Y7 = "young1807_v2_p315"
b2 = shot(B(10, 11, 12), "B2_young", "ArchivalScanCard", lambda r: {
    "srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "imgSize": [2262, 3074], "crop": [1045, 2120, 880, 900], "side": "left",
    "highlights": hl(Y7, "Dalton on some facts relating", r(word("thomas"))) + hl(Y7, "to the vision", r(word("thomas"))) + hl(Y7, "of colours", r(word("thomas")), nth=1)
                  + hl(Y7, "it is much more simple to suppose the absence or", r(word("different"))) + hl(Y7, "para", r(word("different")))
                  + hl(Y7, "lysis of those fibres of the retina which are calculated to", r(word("different"))) + hl(Y7, "perceive red", r(word("different"))),
    "quote": "much more simple to suppose the absence or paralysis of those fibres of the retina, which are calculated to perceive red",
    "source": "THOMAS YOUNG · 1807 · VOL. 2 · P. 315"},
    "tear", ground=DESK)
chips(b2, 96, [("London · 1807", word("1807"), CX, 900, ACC)], until=word("a", 25.9) - 0.2)
chips(b2, 80, [("Thomas Young", word("thomas"), 1040, 780, ACC), ("a different guess", word("different"), 1040, 900, {})], until=END(b2), maxw=740)

# ---- C: Young's guess: a few kinds, three, the red one missing; hold that thought (one ConeTrio shot, no page)
c2 = shot(B(13, 14, 15, 16, 17, 18), "C_young_guess", "ConeTrio", lambda r: {
    "preset": "normal", "from": [1, 1, 1], "levels": [0.06, 1, 1], "atSec": r(word("red", 41.0)),
    "caption": "YOUNG'S GUESS · ILLUSTRATION", "startSec": r(word("few")) - 0.2},
    "dive", ground=INSET, drop=CARD_IDS + ("SRC-006", "VIS-072"), extra=["LOK-029", "MOT-002", "MOT-013"], transition={"focus": [700, 340], "r0": 40},
    hitSec=lambda r: r(word("red", 41.0)))
chips(c2, 96, [("the back of the eye", word("back", 31.0), 120, 400, {}), ("a few kinds of sensing parts", word("few"), 120, 520, {})], until=word("three") - 0.3, maxw=1500)
chips(c2, 140, [("Three.", word("three"), 120, 860, ACC)], until=word("and", 37.5) - 0.2, maxw=800)
chips(c2, 80, [("simply missing", word("missing"), 120, 880, {})], until=word("was", 42.0) - 0.2, maxw=700)
chips(c2, 96, [("Was Young right?", word("was", 42.0), 120, 880, ACC)], until=word("hold") - 0.2, maxw=800)
chips(c2, 96, [("Hold that thought.", word("hold"), 120, 880, {})], until=END(c2), maxw=800)

# ---- E1: 1844 to 1995 on the rail
e1 = shot(B(19, 20, 21), "E1_151_years", "TimelineRail", lambda r: {
    "from": 1830, "to": 2010, "pxPerYear": 10, "labelTone": "chip",
    "cams": [{"atSec": 0, "year": 1844}, {"atSec": r(word("1995")) - 0.4, "year": 1995, "sec": 1.6}],
    "items": [{"year": 1844, "atSec": 0.5, "text": "RANSOME'S EXAMINATION", "w": 300, "h": 110},
              {"year": 1995, "atSec": r(word("published")), "text": "PUBLISHED", "w": 240, "h": 110}],
    "yearLabels": [1844, 1995], "accents": [{"year": 1995, "atSec": r(word("published"))}],
    "bracket": {"fromYear": 1844, "toYear": 1995, "atSec": r(word("1995")) + 1.0, "text": "151 YEARS"}},
    "leak", transition={"side": "right"})
chips(e1, 120, [("151 years", word("hundred"), 140, 820, ACC)], until=word("1995") - 0.3)
chips(e1, 80, [("what was left of that eye", word("left", 54.0)), ][0:0] or [("what was left of that eye", word("left", 54.0), 140, 860, {})], until=END(e1), maxw=1500)

# ---- E2: the 1995 answer as a citation (SRC-070; FIX 3); the light cracks open on 'answer'
e2 = shot(B(22, 23, 24), "E2_answer", "CleanUICard", lambda r: {
    "kicker": "SCIENCE · 17 FEBRUARY 1995", "title": "The chemistry of John Dalton's color blindness",
    "nodes": [{"label": "Authors", "detail": "Hunt, Dulai, Bowmaker & Mollon"}, {"label": "Journal", "detail": "Science 267: 984-988"}],
    "firstSec": 0.5, "stepSec": 0.9},
    "flash", ground=DESK, extra=["VIS-073"],
    fx=lambda r: {"flare": {"atSec": r(word("answer")) - 0.2, "y": 470, "sec": 1.6}, "dolly": {"to": 1.03, "x": 960, "y": 480}})
chips(e2, 80, [("a tool Dalton couldn't have imagined", word("imagined") - 0.4, 120, 880, {})], until=word("and", 58.5) - 0.2, maxw=1500)
chips(e2, 110, [("the eye gave an answer", word("answer"), 120, 880, ACC)], until=word("that's", 62.5) - 0.2, maxw=1500)
chips(e2, 96, [("NEXT EPISODE", word("next", 63.0), 120, 880, {})], until=END(e2), maxw=1500)

# ---- F1: his life in two pieces (portrait + the geranium), the name
f1 = shot(B(25, 26, 27), "F1_name", "DuotoneCollage", lambda r: {
    "pieces": [{"color": SKY, "x": 1640, "y": 240, "w": 300, "h": 200, "rot": 6, "atSec": -1, "seed": 7},
               {"srcId": "SRC-004", "file": SRC + "dalton_turner1834_halftone.png", "imgSize": [760, 972], "x": 1380, "y": 500, "w": 560, "rot": -2.5,
                "atSec": -1, "caption": "JOHN DALTON · 1834", "captionAt": "top", "seed": 3},
               {"color": PINK, "x": 1160, "y": 820, "w": 300, "h": 200, "rot": -4, "atSec": r(word("name")) - 0.3, "seed": 5}],
    "lines": [{"text": "It gave the condition a name", "atSec": r(word("name")) - 0.2},
              {"text": "ESPECIALLY IN CONTINENTAL EUROPE", "atSec": r(word("continental")), "style": "mono"}]},
    "push", drop=("SRC-013",), focus=[1380, 500])
chips(f1, 80, [("something else, too", word("else")), ][0:0] or [("something else, too", word("else"), 140, 300, {})], until=word("it", 68.3) - 0.2)

# ---- F2: DALTONISM drops; daltonisme, daltonismo
f2 = shot(B(28, 29, 30), "F2_daltonism", "LetterDrop", lambda r: {
    "word": "DALTONISM", "atSec": r(word("daltonism")), "gloss": {"text": "FROM JOHN DALTON", "atSec": r(word("daltonism")) + 1.0}, "size": 200},
    "flood", ground=INSET, transition={"color": SKY, "at": [960, 540], "r0": 60}, extra=["LOK-029"])
chips(f2, 80, [("daltonisme · French", word("french"), 700, 800, {})], until=END(f2), maxw=1000)
chips(f2, 80, [("daltonismo · Spanish", word("spanish"), 700, 920, {})], until=END(f2), maxw=1000)

# ---- G: the list. Gate 3 (Sam, 1 Dec 2026: "This carousel feels redundant as it's just not giving enough information ...
# The colors also feel very dim"; "Replace with a real list (Recommended)"): the real things named after him, bright on the
# abstract 'rise' plate; the two the line names land as accents on their words. Facts: the dalton (Da, the unified atomic
# mass unit), Dalton's law of partial pressures, the lunar crater Dalton (IAU 1964), John Dalton Street in Manchester.
g = shot(B(31, 32, 33, 34, 35), "G_list", "KeywordPanel", lambda r: {
    "panel": {"chips": []},
    "labels": [{"text": "NAMED AFTER JOHN DALTON", "atSec": r(word("whole")) - 0.2, "x": 140, "y": 250, "size": 28}]},
    "whip", ground={"kind": "art", "art": "abstract", "layout": "rise", "seed": 21, "soften": 0.25, "veil": "left"},
    transition={"dir": "left"}, drop=("VIS-062",), extra=["VIS-064", "TXT-009"])
chips(g, 72, [("one thing named after them", word("one", 83.5), 140, 160, {})], until=word("whole") - 0.3, maxw=1500)
chips(g, 84, [("Dalton's law · gases", word("list") + 0.1, 140, 520, {}), ("Dalton crater · the Moon", word("list") + 0.45, 140, 640, {}),
              ("John Dalton Street · Manchester", word("list") + 0.8, 140, 760, {})], maxw=1300)
chips(g, 96, [("the dalton · 1 Da · weighs atoms", word("dalton", 89.5), 140, 340, ACC)], maxw=1400)
chips(g, 96, [("daltonism · the thing he couldn't see", word("thing", 93.0), 140, 900, ACC)], maxw=1500)

# ---- H: back to the candle in Kendal (act 1's world, the geranium cut-out)
h = shot(B(36, 37, 38), "H_kendal", "LayerStage", lambda r: {
    "worlds": [{"atSec": 0, "srcId": "SRC-011", "file": SRC + "candle_lighting_mixkit3458.mp4", "kind": "video", "size": [1080, 1920],
                "focus": [0.58, 0.56], "zoom": 1.2, "clipStartSec": 1.0, "light": "warm", "lightFrom": "left", "haze": 0.1,
                "why": "Same place, same time: the candle Dalton looked at the flower by, in Kendal in 1792 (act 1's evening, returned)."}],
    "carry": [{"srcId": "SRC-013", "file": SRC + "geranium_stang_flowerhead_cutout.png", "size": [1185, 769], "at": [1340, 640], "w": 680,
               "atSec": r(word("pink", 99.0)) - 0.2, "enter": "rise"}],
    "tag": {"at": "low-centre", "toCornerAtSec": 2.6, "untilSec": r(BEAT["E01-A7-38"][1]) - 0.5,
            "parts": [{"text": "KENDAL", "atSec": r(word("kendall")) - 0.6}, {"text": "AUTUMN 1792", "atSec": r(word("kendall")) - 0.5}]},
    "labels": [{"text": "CANDLE AND FLOWER TODAY", "atSec": 0.8, "x": 1800, "y": 1010, "align": "right", "size": 20}],
    "camera": {"pan": -60, "push": 0.03}},
    "leak", focus=[960, 560], transition={"side": "left"}, extra=["MOT-016", "VIS-073"],
    fx={"rays": {"x": 960, "y": 300, "angle": 90, "spread": 300, "opacity": 0.15, "color": "#FFD9A0", "atSec": 0.4},
        "dust": {"count": 24, "opacity": 0.38, "color": "#FFD9A0"}, "flicker": {"amount": 0.06}})  # texture (Sam, 30 Nov 2026: "create more texture and visual elements")
chips(h, 96, [("a pink flower", word("pink", 99.0), 140, 560, {}), ("a candle", word("candle", 99.5), 140, 680, {}), ("two brothers", word("brothers"), 140, 800, ACC)], until=END(h))

# ---- I1: the geranium itself (the photo), Newton's answer in words: not in the flower, not in the light
i1 = shot(B(39, 40, 41), "I1_newton", "FootagePlate", lambda r: {
    "srcId": "SRC-072", "file": SRC + "geranium_cockley_unsplash.jpg", "kind": "image", "size": [2600, 1733], "crop": [300, 0, 2300, 1294], "warmth": [0, 0], "push": 0.03, "labels": [],
    "tag": {"at": "corner", "parts": [{"text": "PHOTO TODAY", "atSec": 0.5}]}},
    "draft", drop=CARD_IDS + ("TXT-025", "SRC-005", "VIS-072", "SRC-013"), extra=["VIS-016", "SRC-072", "MOT-001", "VIS-073"], transition={"angle": 12, "dir": "right"},
    fx={"dolly": {"to": 1.05, "x": 1100, "y": 520}, "dust": {"count": 16, "opacity": 0.28}})
chips(i1, 96, [("Newton:", word("newton", 103.5), 140, 300, ACC)], until=END(i1))
chips(i1, 96, [("not in the flower", word("flower", 107.0), 140, 600, {}), ("not in the light", word("light", 108.5), 140, 720, {})], until=word("it", 109.5) - 0.2)
chips(i1, 110, [("in whoever is looking", word("whoever"), 140, 660, ACC)], until=END(i1), maxw=1400)

# ---- I2: one flower, two answers (act 1's swatches)
i2 = shot(B(42, 43), "I2_two_answers", "SwatchRows", lambda r: {
    "columns": ["ONE FLOWER"],
    "rows": [{"name": "MOST PEOPLE", "nameAtSec": 0.4, "atSec": 0, "cells": [{"color": PINK, "name": "PINK", "atSec": 0, "fillSec": r(word("two", 114.0))}]},
             {"name": "DALTON · BY DAY", "nameAtSec": r(word("different", 116.0)), "atSec": r(word("look", 115.0)),
              "cells": [{"color": SKY, "name": "SKY-BLUE", "atSec": r(word("look", 115.0)), "fillSec": r(word("different", 116.0))}]}],
    "labels": [{"text": "REPORTED COLOURS · DALTON 1798, PP. 29-30", "atSec": 1.2, "x": 960, "y": 940, "align": "center", "size": 22}, dict(ILL(0.6, 940), x=230)],
    "zoom": 1.15},
    "block", ground=INSET, transition={"color": PINK, "side": "right"})
chips(i2, 96, [("different answers", word("different", 116.0), 120, 96, ACC)], maxw=1500)

# ---- J: the series question, text alone
j = shot(B(44, 45, 46, 47), "J_your_red", "KineticLine", lambda r: {
    "lines": [{"text": "the question this whole series is about", "atSec": r(word("question")), "untilSec": r(word("if")) - 0.3},
              {"text": "If Dalton's pink wasn't your pink,", "atSec": r(word("pink", 124.0))},
              {"text": "is your red my red?", "atSec": r(word("red", 127.0))}],
    "align": "centre"},
    "sweep")

# ---- K: the weather in Dalton's diary, on the rail (1787 to the evening before he died; act 2's diary), then the instruments
k1 = shot(B(48, 49, 50), "K1_diary", "TimelineRail", lambda r: {
    "from": 1770, "to": 1860, "pxPerYear": 16, "labelTone": "chip",
    "cams": [{"atSec": 0, "year": 1787}, {"atSec": r(word("weather")) - 0.2, "year": 1815, "sec": 1.6}],
    "items": [{"year": 1787, "atSec": 0.4, "text": "THE DIARY BEGINS", "w": 260, "h": 110},
              {"year": 1844, "atSec": r(word("weather")) + 0.6, "text": "LAST ENTRY", "w": 220, "h": 110}],
    "yearLabels": [1787, 1844], "bracket": {"fromYear": 1787, "toYear": 1844, "atSec": r(word("weather")) + 1.0, "text": "A WEATHER DIARY · 57 YEARS"}},
    "whip", drop=CARD_IDS + ("SRC-035", "VIS-072"), extra=["VIS-055", "MOT-002"], transition={"dir": "left"})
chips(k1, 96, [("the comforting answer", word("comforting"), 140, 820, {})], until=word("like", 131.0) - 0.2, maxw=1500)
chips(k1, 96, [("something real is out there", word("real"), 140, 900, ACC)], maxw=1500)

# ---- K2: our own instruments (keywords on the inset glow)
k2 = shot(B(51, 52, 53), "K2_instruments", "FootagePlate", lambda r: {
    "srcId": "SRC-073", "file": SRC + "weather_station_mixkit11086.mp4", "kind": "video", "size": [1280, 720], "focus": 0.5, "zoom": 1.05,
    "clipStartSec": 0, "push": 0.03, "labels": [], "tag": {"at": "corner", "parts": [{"text": "A WEATHER STATION · TODAY", "atSec": 0.5}]}},
    "canvas", drop=("VIS-002", "SRC-035"), extra=["VIS-016", "SRC-073", "MOT-001"], transition={"dir": "left", "pull": 0.78})  # Gate 2 v4: an instrument that measures the weather (Sam: more video backgrounds)
chips(k2, 96, [("each of us measures it", word("measures"), 1040, 700, {}), ("with our own instrument", word("instrument"), 1040, 820, {})], until=word("of", 139.5) - 0.2)
chips(k2, 96, [("most of our instruments agree", word("of", 139.5), 1040, 760, {})], until=word("share") - 0.2)
chips(k2, 120, [("the same words", word("same", 142.0), 1040, 760, ACC)])

# ---- L1: stranger: only light, every pink made fresh (keywords on the softened screenprint bloom)
l1 = shot(B(54, 55, 56, 57, 58), "L1_made_fresh", "KeywordPanel", {"panel": {"chips": []}, "labels": [ILL(0.6, 1010)]},
          "ink", drop=("VIS-063",), extra=["VIS-063", "VIS-073"], transition={"at": [1520, 760], "tint": "#E79AB9"},
          fx={"dolly": {"to": 1.04, "x": 1500, "y": 760, "parallax": 0.4}, "dust": {"count": 14, "opacity": 0.25}},
          ground={"kind": "art", "art": "screenprint", "scene": "bloom", "seed": 11, "soften": 0.3, "veil": "left", "bloomX": 1500, "bloomY": 760, "bloomSize": 300})
chips(l1, 96, [("stranger than that", word("stranger"), 140, 380, {})], until=word("perhaps", 146.0) - 0.2, maxw=1100)
chips(l1, 96, [("no pink out there", word("no", 147.0), 140, 380, {}), ("only light", word("light", 150.0), 140, 500, ACC)], until=word("and", 151.0) - 0.2, maxw=1100)
chips(l1, 96, [("made fresh", word("fresh"), 140, 380, ACC), ("inside each person who looks", word("inside"), 140, 500, {})], until=END(l1), maxw=1100)

N90 = "newton_opticks1704_p90"
# ---- L2: Newton's words lean that way (the p.90 card on its washed page; FIX 7)
l2 = shot(B(59, 60), "L2_lean", "ArchivalScanCard", lambda r: {
    "srcId": "SRC-005", "file": SRC + N90 + ".jpg", "imgSize": [1600, 2321], "crop": [330, 980, 1220, 1100], "side": "left",
    "highlights": hl(N90, "the rays to peak properly are not coloured", 0.5),
    "quote": "the rays to speak properly are not coloured", "source": "NEWTON · OPTICKS · 1704 · P. 90"},
    "lens", ground={"kind": "blur", "srcId": "SRC-005", "file": SRC + N90 + ".jpg", "size": [1600, 2321], "focus": [0.5, 0.6], "blurPx": 30, "brightness": 1.0, "wash": 0.5},
    transition={"durSec": 0.7, "blur": 14}, drop=("LOK-027", "TEX-009"))
chips(l2, 96, [("the instruments", word("instruments", 160.0), CX, 780, ACC), ("can differ", word("differ", 160.0), CX, 900, {})], until=END(l2), maxw=700)

# ---- M: the road of the series (ColourPathMap: light and object lit, the eye next)
m = shot(B(61, 62, 63, 64, 65, 66, 67), "M_path", "ColourPathMap", lambda r: {
    "lit": ["light", "object"], "current": "eye", "kicker": "", "caption": "", "startSec": 0},
    "block", ground=INSET, transition={"color": "#FFC9A8", "side": "left"})
chips(m, 80, [("we can't settle that yet", word("settle"), 120, 160, {})], until=word("closer") - 0.2, maxw=1500)
chips(m, 96, [("a lot closer", word("closer"), 120, 160, ACC)], until=word("and", 168.0) - 0.2, maxw=1500)
chips(m, 80, [("one stop at a time", word("stop"), 120, 160, {})], until=END(m), maxw=1500)
STOPS = [("light", "light", 173.0, 346, {}), ("object", "object", 174.0, 653, {}), ("eye", "eye", 175.0, 960, ACC), ("brain", "brain", 176.0, 1266, {}), ("words", "words", 178.0, 1573, {})]
chips(m, 64, [(t, word(w, aft), round(cx - 64 * (0.53 * len(t) + 0.8) / 2), 680, ex) for t, w, aft, cx, ex in STOPS], until=END(m), maxw=1500)  # Gate 3: each stop named as it is spoken

# ---- N1: Newton's prism plate (Fig. 18, spotlight)
PL = "newton_opticks1704_plate4_part1"
n1 = shot(B(68, 69, 70, 71), "N1_sunlight", "PageStage", lambda r: {
    "srcId": "SRC-059", "file": SRC + PL + ".jpg", "imgSize": [2423, 3071], "mode": "spotlight", "cols": [300, 2300], "width": 1700,
    "frames": [{"atSec": 0, "y": 1050}], "spot": {"box": [560, 700, 1560, 640], "atSec": r(word("newton", 184.0)) - 0.2},
    "highlights": [], "source": "ISAAC NEWTON · OPTICKS · 1704 · PLATE IV, FIG. 18"},
    "prism", drop=CARD_IDS, extra=["VIS-072", "MOT-002"], transition={"y": 540, "splitX": 700})
chips(n1, 80, [("something to look at", word("look", 182.0)) ][0:0] or [("something to look at", word("look", 182.0), CR, 860, {})], until=word("newton", 184.0) - 0.2, maxw=760)
chips(n1, 80, [("white sunlight", word("white", 185.0), CR, 860, {})], until=word("every", 187.0) - 0.2, maxw=700)
chips(n1, 96, [("every kind of ray", word("every", 187.0), CR, 860, ACC)], until=END(n1), maxw=700)

# ---- N2: your screen, up close (act 1's plant paid off)
n2 = shot(B(72, 73, 74, 75, 76), "N2_screen", "FootagePlate", lambda r: {
    "srcId": "SRC-017", "file": SRC + "rgb_pixels_mixkit258.mp4", "kind": "video", "size": [1920, 1080], "focus": 0.5, "zoom": 1.0,
    "clipStartSec": 0, "playbackRate": 0.4, "push": 0.03, "labels": [],
    "tag": {"at": "corner", "parts": [{"text": "A SCREEN, UP CLOSE · TODAY", "atSec": 0.6}]}},
    "dive", focus=[960, 540], transition={"focus": [960, 540], "r0": 40}, extra=["VIS-073"],
    fx={"dolly": {"to": 1.08, "x": 960, "y": 540}})  # the push into the sub-pixels (FootagePlate push is capped at 3%)
chips(n2, 96, [("the white on most screens", word("white", 190.0), 140, 760, {})], until=word("like", 191.5) - 0.2, maxw=1200)
chips(n2, 110, [("like the one in front of you", word("front"), 140, 760, ACC)], until=word("look", 194.8) - 0.2, maxw=1200)
chips(n2, 96, [("three kinds of tiny light", word("three", 197.0), 140, 760, {})], until=word("red", 199.5) - 0.2, maxw=1200)
chips(n2, 120, [("red", word("red", 199.5), 140, 520, {}), ("green", word("green", 200.0), 140, 660, {}), ("blue", word("blue", 200.5), 140, 800, {})])

# ---- O: three lights against the whole rainbow
o = shot(B(77, 78), "O_three_lights", "SpectrumStrip", lambda r: {
    "fromNm": 400, "toNm": 700, "ticks": False, "feather": True, "startSec": r(word("rainbow", 206.0)) - 0.6},
    "flash")
chips(o, 120, [("red", word("three", 202.5), 1285, 300, {}), ("green", word("three", 202.5) + 0.15, 660, 300, {}), ("blue", word("three", 202.5) + 0.3, 295, 300, {})], until=END(o))
chips(o, 140, [("?", word("white", 204.0), 1620, 300, ACC)], until=END(o), maxw=300)
chips(o, 96, [("the whole rainbow?", word("whole", 206.0), 140, 860, ACC)], maxw=1500)

# ---- P1: the person next to you (keywords on the inset ground)
p1 = shot(B(79, 80, 81), "P1_next_to_you", "FootagePlate", lambda r: {
    "srcId": "SRC-071", "file": SRC + "friends_sky_meadow_mixkit36828.mp4", "kind": "video", "size": [1280, 720], "focus": 0.5, "zoom": 1.05,
    "clipStartSec": 0, "push": 0.03, "labels": [],
    "tag": {"at": "corner", "parts": [{"text": "TODAY", "atSec": 0.5}]}},
    "band", drop=("VIS-008", "MOT-003"), extra=["VIS-016", "SRC-071", "MOT-001"], transition={"dir": "down", "tone": "paper"})  # Gate 2 v4 (Sam: 'why are we not using any other type of video background?'): friends on the grass under one sky
chips(p1, 110, [("the person next to you", word("person", 209.0), 200, 400, ACC)], until=word("you", 211.0) + 0.6, maxw=1500)
chips(p1, 96, [("you both call the sky", word("sky"), 200, 400, {}), ("blue", word("blue", 212.5), 200, 520, {})], until=word("almost") - 0.2)
chips(p1, 96, [("almost the same thing", word("almost"), 200, 460, ACC)], until=END(p1))

# ---- P2: your blue, their blue
p2 = shot(B(82, 83, 84, 85), "P2_your_blue", "SwatchRows", lambda r: {
    "columns": ["THE SKY"],
    "rows": [{"name": "YOUR BLUE", "nameAtSec": 0.3, "atSec": 0, "cells": [{"color": SKY, "name": "BLUE", "atSec": 0, "fillSec": 0.4}]},
             {"name": "THEIR BLUE", "nameAtSec": r(word("differently")), "atSec": r(word("differently")) - 0.4,
              "cells": [{"color": "#7FA9DD", "name": "BLUE", "atSec": r(word("differently")) - 0.4, "fillSec": r(word("differently"))}]}],
    "labels": [dict(ILL(0.6, 940), x=230), {"text": "NEXT · THREE NUMBERS", "atSec": r(word("harder")), "x": 960, "y": 940, "align": "center", "size": 24}],
    "zoom": 1.15},
    "canvas", ground=INSET, transition={"dir": "right", "pull": 0.78})
chips(p2, 80, [("a colour-vision test", word("test"), 120, 96, {})], until=word("whether", 224.0) - 0.2, maxw=1500)
chips(p2, 80, [("whether their blue looks like yours", word("blue", 225.0), 120, 96, {})], until=word("harder") - 0.2, maxw=1500)
chips(p2, 80, [("a harder question", word("harder"), 120, 96, ACC)], maxw=1500)

# ---- Q: live well (abstract pool, plain end card)
q = shot(B(86), "Q_live_well", "KeywordPanel", lambda r: {
    "panel": {"chips": []},
    "labels": [{"text": "WHERE COLOUR LIVES · EPISODE 1", "atSec": r(word("well", 230.0)) + 1.0, "x": 960, "y": 760, "align": "center", "size": 30}]},
    "band", ground={"kind": "art", "art": "abstract", "layout": "pool", "seed": 13, "soften": 0.35}, transition={"dir": "up", "tone": "paper"}, extra=["TXT-009"])
chips(q, 140, [("live well.", word("live", 229.5), 700, 440, ACC)], until=ACT_END - 0.35)

# ---- sounds (Gate 3 sets the levels)
audio = [{"id": "SFX-024", "file": K + "whoosh/air_swish_v1.wav", "atSec": 0.02, "volumeDb": -24.0}]
SW = ("SFX-024", K + "whoosh/air_swish_v{}.wav", -21.0)
tsound = {"tear": ("SFX-016", K + "tactile/paper_move.wav", -18.0), "lens": ("SFX-006", None, -22.0), "block": SW, "band": SW, "canvas": SW,
          "dive": SW, "leak": SW, "flash": SW, "push": SW, "flood": SW, "whip": SW, "draft": SW, "sweep": SW, "ink": SW, "prism": SW}
vn = 0
for d_ in shots[1:]:
    tr = d_["transitionIn"]
    if tr not in tsound:
        continue
    sid, f_, db = tsound[tr]
    vn = vn % 3 + 1
    c = {"id": sid, "atSec": round(d_["start"] - 0.08, 2), "volumeDb": db}
    if f_:
        c["file"] = f_.format(vn) if "{}" in f_ else f_
    audio.append(c)
audio.append({"id": "SFX-005", "atSec": round(word("red", 41.0), 2), "volumeDb": -20.0})  # Young's red light goes dark
for k_ in range(9):  # DALTONISM letters land (ticks)
    audio.append({"id": "SFX-015", "atSec": round(word("daltonism") + 0.06 * k_, 2), "volumeDb": -30.0})
seen = sorted(set(round(t, 2) for t in pops))
last = []
for t in seen:
    v = next(x for x in (1, 2, 3) if x not in last[-2:])
    last.append(v)
    audio.append({"id": "SFX-026", "file": f"{K}tactile/soft_pop_v{v}.wav", "atSec": t, "volumeDb": -25.0})
for c in audio:
    for d_ in shots:
        if d_["start"] - 0.2 <= c["atSec"] < d_["end"] and c["id"] not in d_["assets"]:
            d_["assets"].append(c["id"])
            break
audio.sort(key=lambda c: c["atSec"])
for d_ in shots:  # drop sound IDs from a shot that has no cue of them (the sheet listed them per beat)
    have = {c["id"] for c in audio if d_["start"] - 0.2 <= c["atSec"] < d_["end"]}
    d_["assets"] = [x for x in d_["assets"] if not x.startswith("SFX-") or x in have]

act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E01-act07", "themeId": "LOK-033",
       "runningHead": {"text": "7 · WHAT WAS LEFT", "fromSec": BEAT["E01-A7-05"][0], "untilSec": BEAT["E01-A7-85"][1]},
       "note": "Act 7 of WCL-E01 'The Man Who Saw Pink'. Gate 1 approved by Sam 30 Nov 2026. Built by gate2_act7/make_act7.py (LOK-033). Cues from 07_left_paced_149wpm_even + 2.4 s title.",
       "voice": {"id": "NAR-007", "atSec": LEAD, "tailSec": round(ACT_END - LEAD - VOICE_SEC, 2), "fadeOutSec": 0.03},
       "audio": audio, "beats": shots}
for b_ in shots:  # reading time: a highlight keeps 2 s after it lands
    if b_["component"] not in ("ArchivalScanCard", "PageStage"):
        continue
    room = round(b_["end"] - b_["start"] - 2.75, 2)
    for hh in b_["props"].get("highlights", []):
        if hh["atSec"] > room:
            print(f"  {b_['id']}: highlight {hh['atSec']} -> {room} s (reading time)")
            hh["atSec"] = room
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(shots), "shots,", shots[-1]["end"], "s;", len(seen), "pops;", len(audio), "sounds ->", OUT)
