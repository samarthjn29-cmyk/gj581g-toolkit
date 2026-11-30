"""WCL-E01 act 6 'The eyes are opened' act file (src/episodes/ep01-act06.json) from the approved Gate 1 beat sheet
(Sam, 30 Nov 2026: "Approve"; limits "Raise all (Recommended)"), the plan (director/ep01-act06_plan.md), the Director's
brief (director/ep01-act06_brief.md) and Sam's final take (06_opened_paced_149wpm_even, NAR-006) after the 2.4 s slate.
Built straight in the house style of the reworked acts (LOK-033 Studio Cream, spoken-word chips with soft pops, one
accent, Henry's pages first, the episode's art set: linocut C1, abstract brush Q; no tag naming an art style).
Every cue is a word time of the take in act seconds; chips() and r() turn it into shot seconds.
Highlight boxes come from tesseract word boxes on the Henry pages (ocrbox.py), never placed by eye (LESSONS, act 2 v4).
Run from library/: python3 ../episodes_src/WCL-E01/gate2_act6/make_act6.py [OUT.json]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from ocrbox import box  # noqa: E402

G1 = os.path.join(HERE, "..", "gate1_act6")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep01-act06.json")
LEAD = 2.4
VOICE_SEC = 179.644  # ffprobe of public/episodes/wcl-e01/06_opened_paced_149wpm_even.mp3 (NAR-006)
ROWS = {r[0]: r for r in json.load(open(os.path.join(G1, "act6_rows.json")))}
BEAT = {k: (float(r[2]), float(r[3])) for k, r in ROWS.items()}
ACT_END = BEAT["E01-A6-71"][1]
assert len(ROWS) == 71 and abs(ACT_END - 184.40) < 0.01
WORDS = [(t.strip(".,;?!\"'").lower(), x + LEAD, y + LEAD) for t, x, y in json.load(open(os.path.join(G1, "06_opened_paced_words.json")))]


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


def ids(beats):
    out = []
    for b in beats:
        for col in range(8, 19):  # act6_rows.json: [Beat, Act, Start, End, E, F, G, Spoken, Visual .. Source (18), Proof ..]
            for x in str(ROWS[b][col]).split(","):
                x = x.strip()
                if x and x != "None" and x not in out:
                    out.append(x)
    return out


TRN = {"push": "TRN-006", "slide": "TRN-007", "match": "TRN-015", "band": "TRN-011", "block": "TRN-012", "lens": "TRN-017",
       "pageturn": "TRN-020", "dive": "TRN-022", "iris": "TRN-023", "leak": "TRN-024", "tear": "TRN-026", "cut": "TRN-001", "canvas": "TRN-004"}
shots = []
pops = []
B = lambda *n: [f"E01-A6-{k:02d}" for k in n]
SRC = "public/assets/sources/"
K = "public/sfx/kit/"
DESK = {"kind": "paper", "seed": 41, "tex": {"file": "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", "strength": 0.25}}
INSET = {"kind": "inset", "act": 6}
ACC = {"accent": True}
SCARLET, GREEN, BLUE = "#C8402F", "#4E8A3E", "#3D6BD6"
WASH = lambda p, fy: {"kind": "blur", "srcId": "SRC-067", "file": SRC + f"henry1854_p{p}.jpg", "size": [1600, 2804], "focus": [0.5, fy], "blurPx": 30, "brightness": 1.0, "wash": 0.5}
HENRY = lambda p: {"srcId": "SRC-067", "file": SRC + f"henry1854_p{p}.jpg", "imgSize": [1600, 2804]}


def shot(beats, sid, component, props, transitionIn, drop=(), extra=(), **kw):
    s, e = BEAT[beats[0]][0], BEAT[beats[-1]][1]
    r = lambda x: round(x - s, 2)
    assets = [x for x in ids(beats) if x not in drop and not x.startswith("TRN-")]
    trn = TRN[transitionIn]
    for x in [trn, "TRN-001", "LOK-033"] + list(extra):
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
    """cs: [(text, act_sec, x, y, extra)]; until: act sec the panel un-wipes (0.25 s)."""
    s = d["start"]
    for t, at, x, y, ex in cs:  # fit the column: a chip's text runs about 0.47 x size per character (measured on the v1 look sheet)
        room = maxw or ((1800 - x) if x >= 1000 else 760)
        size = min(size, int(room / (0.53 * len(t) + 0.8)))
    panel = {"size": size, "chips": [{"text": t, "atSec": round(at - s, 2), "x": x, "y": y, **ex} for t, at, x, y, ex in cs]}
    if until is not None:
        panel["untilSec"] = round(until - s, 2)
        panel["exitSec"] = 0.25
    d.setdefault("overlay", {}).setdefault("chips", []).append(panel)
    pops.extend(at for _, at, _, _, _ in cs)
    if "TXT-024" not in d["assets"]:
        d["assets"].append("TXT-024")


def hl(page, phrase, at, **kw):
    return [dict({"box": b, "atSec": at}, **kw) for b in box(page, phrase)]


CX = 1110  # the text column right of a page card (card 900 wide from x 120); chips sit low in it, under the quote
END = lambda d: d["end"] - 0.45  # a panel un-wipes 0.45 s before the cut (a tag leaves before its object)

# ---- A0: the title, matched from act 5 v2c's last frame (the cream eye plate, 'open it.')
a0 = shot(B(1), "A0_title", "SpectrumStrip", {"fromNm": 400, "toNm": 700, "ticks": False, "feather": True, "startSec": -1,
                                               "titleCue": {"text": "6 · THE EYES ARE OPENED", "atSec": 0.75, "x": 210, "y": 440}},
          "match", focus=[960, 518], ground=INSET, joinFrom={"id": "TRN-015", "file": "public/assets/joins/act5_end_166.34.jpg"},
          extra=["LOK-029"])
a0["assets"] = [x for x in a0["assets"] if x != "LOK-009"]

# ---- A: Manchester, the town of the 1794 talk; fifty years on
a = shot(B(2, 3, 4), "A_manchester", "ArchivalScanCard", lambda r: {
    "srcId": "SRC-009", "imgSize": [1920, 1280], "crop": [300, 0, 1260, 1200], "side": "left", "highlights": [],
    "quote": "", "quoteMarks": False, "source": "PLAN OF MANCHESTER · WILLIAM GREEN · 1794", "sourceSize": 24,
    "notes": [{"text": "THE TALK · 31 OCT 1794", "atSec": 0.4, "untilSec": r(6.6)},  # fact-check 2 FIX 1: the plan carries no 1844 claim
             ],
    "callout": {"atSec": r(word("manchester", 6.5)) - 0.2, "dim": 0.9}},  # FIX 1 (Designer M1): the plan dims before 1844 is said, so no 1844 reads as the plan's
    "slide", ground=DESK, extra=["LOK-027"])
chips(a, 100, [("fifty years", word("50"), CX, 760, ACC)], until=word("someone") - 0.25)
chips(a, 80, [("someone does.", word("someone"), CX, 780, {})], until=word("july") - 0.3)
chips(a, 72, [("Manchester, July", word("manchester", 6.5), CX, 560, {})], until=END(a))
chips(a, 120, [("1844", word("1844"), CX, 680, ACC)], until=END(a))

# ---- B: the famous old man (the Turner mezzotint); his atoms land on 'atom'
b = shot(B(5, 6, 7, 8, 9), "B_famous", "ArchivalScanCard", lambda r: {
    "srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "imgSize": [996, 1230], "crop": [60, 110, 880, 838], "side": "left",
    "highlights": [], "quote": "", "quoteMarks": False, "source": "JOHN DALTON · MEZZOTINT · 1834", "sourceSize": 24},  # fact-check 2 FIX 2
    "tear", ground=DESK, extra=["LOK-027"])
chips(b, 110, [("seventy-seven", word("77"), CX, 640, ACC)], until=word("he's", 12.0) - 0.2)
chips(b, 96, [("famous", word("famous"), CX, 660, {})], until=word("his", 14.0) - 0.2)
b["overlay"]["stickers"] = [{"srcId": "SRC-031", "file": SRC + "dalton1808_symbols_line.png", "size": [1000, 705], "at": [1450, 650], "w": 520,
                             "atSec": round(word("atom") - b["start"], 2), "tilt": 2.5, "untilSec": round(word("he's", 17.0) - b["start"] - 0.1, 2), "exit": "sink",
                             "tag": {"text": "HIS ATOMS · PLATE 4, 1808"}}]
chips(b, 72, [("the atom", word("atom"), CX, 900, {})], until=word("he's", 17.0) - 0.2)
chips(b, 100, [("president", word("president"), CX, 660, ACC)], until=word("he", 19.3) - 0.15)
chips(b, 64, [("where he first described", word("described"), CX, 660, {}), ("his eyes", word("eyes", 20.0), CX, 760, {})], until=END(b))

# ---- C1: the evening of the 26th (no picture exists: the linocut candle, honest as a drawing)
c1 = shot(B(10, 11), "C1_evening", "KeywordPanel", {"panel": {"chips": []}, "labels": []}, "leak",
          ground={"kind": "art", "art": "linocut", "scene": "candle", "prism": False, "seed": 7, "soften": 0.2}, transition={"side": "left"})
chips(c1, 100, [("the twenty-sixth", word("26th"), 1150, 300, ACC)], until=word("one") - 0.2)
chips(c1, 80, [("one last entry", word("last"), 1150, 300, {}), ("his weather diary", word("weather"), 1150, 420, {})], until=END(c1))

# ---- C2: Henry p.199: his last word, and his death
c2 = shot(B(12, 13, 14, 15), "C2_last_line", "ArchivalScanCard", lambda r: dict(HENRY(199), **{
    "crop": [40, 520, 1320, 1257], "side": "left", "source": "W. C. HENRY · 1854 · P. 199", "sourceSize": 24,
    "highlights": hl(199, "little rain this", r(word("little"))) + [{"box": [1235, 672, 113, 59], "atSec": r(word("day", 27.5))}]
                  + hl(199, "his housekeeper found him in a state of insensibility", r(word("found")))
                  + hl(199, "before medical attendance could be procured", r(word("before"))),
    "callout": {"atSec": r(word("early")), "dim": 0.55, "cover": [{"box": [30, 1508, 1330, 300]}]},  # the 1837 stroke account lower on the page stays dimmed (fact-check 2 FIX 3)
    "quote": "little rain this … day", "quoteAtSec": r(word("little")),
    "notes": [{"text": "MANCHESTER · 27 JULY 1844", "atSec": r(word("27th")), "accent": True}]}),
    "slide", ground=DESK, extra=["LOK-027"])
chips(c2, 80, [("found collapsed", word("found"), CX, 860, {})], until=word("dies") - 0.2)
chips(c2, 72, [("before a doctor can get there", word("before"), CX, 860, {})], until=END(c2))

# ---- D: the same page, lower: Joseph Ransome (inside the scene: LensSettle); then what Dalton asked: act 3's wish
# line (p.25) lands on the page as a strip (a single-beat D2 shot would leave E1's page under 4 s, gate2 rule)
d = shot(B(16, 17, 18), "D_ransome", "ArchivalScanCard", lambda r: dict(HENRY(199), **{
    "crop": [40, 1080, 1320, 1257], "side": "left", "source": "W. C. HENRY · 1854 · P. 199", "sourceSize": 24,
    "highlights": hl(199, "Daltons medical attendant", r(word("surgeon"))) + hl(199, "Mr Joseph A Ransome", r(word("joseph"))),
    "callout": {"atSec": 0.0, "dim": 0.55, "cover": [{"box": [30, 1508, 1330, 840]}]},  # the 1837 stroke lines below never read (FIX 3; Designer M2: dim from frame 0)
    "quote": "Mr. Joseph A. Ransome, Dalton's medical attendant", "quoteAtSec": r(word("surgeon"))}),
    "lens", ground=WASH(199, 0.55), drop=("LOK-027", "TEX-009"), extra=["LOK-028", "VIS-060", "SRC-007"], transition={"durSec": 0.7, "blur": 14})  # ground-check: no ground 3 shots running
chips(d, 84, [("Joseph Ransome", word("joseph"), CX, 800, ACC)], until=word("all") - 0.2)
chips(d, 72, [("all he can do", word("all"), CX, 820, {})], until=word("what", 42.5) - 0.3)
d["overlay"]["stickers"] = [{"srcId": "SRC-007", "file": SRC + "henry1854_p25_wish_line.png", "size": [1850, 170], "at": [1230, 720], "w": 1160, "highlights": [{"box": [598, 102, 822, 54], "atSec": round(word("what", 42.5) - d["start"], 2)}],
                             "atSec": round(word("now", 42.0) - d["start"] - 0.1, 2), "tilt": -1.0, "edge": 10, "untilSec": round(END(d) - 0.1, 2), "exit": "sink",
                             "tag": {"text": "W. C. HENRY · 1854 · P. 25", "align": "right"}}]  # the 'pale yellow' line of p.25 is never shown (fact-check 2 FIX 4)
chips(d, 100, [("what Dalton asked", word("what", 42.5), CX, 910, ACC)], until=END(d))

# ---- E1: Henry p.201, Ransome's own account (crop ends above 'The weight of the brain': FIX 5)
e1 = shot(B(19, 20), "E1_next_day", "ArchivalScanCard", lambda r: dict(HENRY(201), **{
    "crop": [30, 690, 1320, 1257], "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 201", "sourceSize": 24,
    "highlights": hl(201, "On the following day an examination of the head", r(word("next", 44.5))),
    "callout": {"atSec": r(word("next", 44.5)), "dim": 0.55},
    "quote": "On the following day, an examination of the head", "quoteAtSec": r(word("next", 44.5))}),
    "pageturn", ground=DESK, extra=["LOK-027"], transition={"durSec": 0.8})
chips(e1, 80, [("examines the head", word("examines"), CX, 860, {})], until=word("he", 48.0) - 0.2)
chips(e1, 80, [("the eyes, where they are", word("eyes", 48.5), CX, 860, {})], until=END(e1))

# ---- E2: p.202 (every crop starts below the first four lines, Mr Bally's phrenology: FIX 6)
PG202_TOP = [255, 500, 1320, 1257]
PG202_MID = [255, 1000, 1320, 1257]
PG202_LOW = [255, 1578, 1320, 1226]  # starts on a whole line (Designer S2)
e2 = shot(B(21, 22), "E2_in_situ", "ArchivalScanCard", lambda r: dict(HENRY(202), **{
    "crop": PG202_TOP, "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202", "sourceSize": 24,
    "highlights": hl(202, "The eyes in situ presented no peculiarity", 0.5)
                  + hl(202, "I removed them", r(word("removes")))
                  + hl(202, "at my leisure", r(word("study"))),
    "callout": {"atSec": 0.5, "dim": 0.55},
    "quote": "The eyes, in situ, presented no peculiarity", "quoteAtSec": 0.5}),
    "slide", ground=WASH(202, 0.3), drop=("LOK-027", "TEX-009"), extra=["LOK-028"])  # ground-check: a washed blur of the page breaks the desk run; E1 turned the page already: never two page turns in a row (TRN-020)
chips(e2, 96, [("they look normal", word("look", 50.0), CX, 820, ACC)], until=word("so", 51.5) - 0.2)
chips(e2, 72, [("removes them", word("removes"), CX, 840, {})], until=word("study") - 0.2)
chips(e2, 72, [("more carefully later", word("more", 53.9), CX, 840, {})], until=END(e2))

# ---- F: the same page, closer: the humours paragraph (inside the scene)
f = shot(B(23, 24, 25, 26), "F_pellucid", "ArchivalScanCard", lambda r: dict(HENRY(202), **{
    "crop": PG202_MID, "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202", "sourceSize": 24,
    "highlights": hl(202, "I sacrificed one to the determination of the colour of the three humours", r(word("first", 56.5)))
                  + hl(202, "perfectly pellucid and free from colour", r(word("perfectly"))),
    "callout": {"atSec": r(word("first", 56.5)), "dim": 0.55},
    "quote": "perfectly pellucid and free from colour", "quoteAtSec": r(word("perfectly"))}),
    "lens", ground=DESK, extra=["LOK-027"], transition={"durSec": 0.7, "blur": 14}, drop=("TXT-025",))
chips(f, 72, [("the first eye", word("first", 56.5), CX, 860, {})], until=word("the", 59.4) - 0.2)
chips(f, 72, [("the clear liquid at the front", word("clear", 59.4), CX, 860, {})], until=word("perfectly") - 0.2)
chips(f, 100, [("pellucid = see-through", word("pellucid", 64.0), CX, 840, ACC)], until=END(f))

# ---- F2: the jelly (EyeDissection, line art only; ILLUSTRATION)
f2 = shot(B(27, 28, 29), "F2_jelly", "EyeDissection", lambda r: {
    "cutAtSec": 0.2, "openAtSec": r(word("vitreous") - 0.3),
    "jellyTint": {"color": BLUE, "atSec": r(word("suspected")), "clearAtSec": r(word("colourless"))},
    "parts": [{"part": "jelly", "text": "VITREOUS HUMOUR", "atSec": r(word("vitreous"))}],
    "tag": {"parts": [{"text": "ILLUSTRATION", "atSec": 0.3}, {"text": "DALTON'S GUESS · A BLUE VITREOUS", "atSec": r(word("suspected")), "untilSec": r(word("colourless"))}]}},  # FC #34
    "dive", ground=INSET, extra=["LOK-029"], transition={"focus": [620, 420], "r0": 40, "durSec": 0.85})
chips(f2, 80, [("the one Dalton suspected", word("one", 70.5), 140, 820, {})], until=word("also", 72.0) - 0.2)
chips(f2, 96, [("also perfectly colourless", word("also", 72.0), 140, 820, ACC)], until=END(f2))

# ---- G: out of the eye to p.202's lens line; the act's first punch 'No blue.'
g = shot(B(30, 31, 32, 33), "G_lens", "ArchivalScanCard", lambda r: dict(HENRY(202), **{
    "crop": PG202_MID, "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202", "sourceSize": 24,
    "highlights": hl(202, "The crystalline lens was slightly amberColoured", r(word("lens")))
                  + hl(202, "as usual in persons of advanced age", r(word("normal", 77.0))),
    "callout": {"atSec": r(word("lens")), "dim": 0.55},
    "quote": "slightly amber-coloured, as usual in persons of advanced age", "quoteAtSec": r(word("lens"))}),
    "iris", ground=DESK, extra=["LOK-027"], hitSec=lambda r: r(word("no", 83.0)))
chips(g, 80, [("a little yellowish", word("little", 76.0), CX, 860, {})], until=word("normal", 77.0) - 0.2)
chips(g, 80, [("normal at Dalton's age", word("normal", 77.0), CX, 860, ACC)], until=word("most", 80.0) - 0.2)
chips(g, 64, [("lenses yellow as they get older", word("lenses"), CX, 860, {})], until=word("no", 83.0) - 0.25)
chips(g, 160, [("No blue.", word("no", 83.0), CX, 700, ACC)], until=END(g))

# ---- I1: the same page, lower: the second eye
i1 = shot(B(34, 35), "I1_second_eye", "ArchivalScanCard", lambda r: dict(HENRY(202), **{
    "crop": PG202_LOW, "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202", "sourceSize": 24,
    "highlights": hl(202, "In the other eye", r(word("second"))) + hl(202, "the posterior part being removed", r(word("cuts"))),
    "callout": {"atSec": r(word("second")), "dim": 0.55},
    "quote": "In the other eye, the posterior part being removed", "quoteAtSec": r(word("second"))}),
    "cut", ground=DESK, extra=["LOK-027"])
chips(i1, 96, [("something stranger", word("stranger"), CX, 840, ACC)], until=word("he", 89.0) - 0.2)
chips(i1, 72, [("cuts away the back", word("cuts"), CX, 860, {})], until=END(i1))

# ---- I2 + J + L: the window (LensDive on his 1834 portrait: brackets on his eye, the push, the guess, the open)
L0 = BEAT["E01-A6-36"][0]
lr = lambda x: round(x - L0, 2)
i2 = shot(B(*range(36, 48)), "I2_window", "LensDive", lambda r: {
    "srcId": "SRC-004", "imgSize": [996, 1230], "crop": [24, 180, 700, 394], "lens": {"x": 415, "y": 369, "r": 21},  # FIX 7: his eye
    "bracketsAtSec": r(word("window", 92.0)),
    "push": {"atSec": r(word("holds")), "sec": 1.1, "to": [1260, 520], "r": 330},
    "inside": {"scraps": [{"color": SCARLET, "x": -105, "y": 0, "w": 190, "h": 250, "rot": -4, "atSec": r(word("scarlet", 96.5))},
                          {"color": GREEN, "x": 105, "y": 6, "w": 190, "h": 250, "rot": 3, "atSec": r(word("green", 97.0))}],
               "tint": {"color": BLUE, "opacity": 0.62, "atSec": r(word("right", 100.0))}, "clearAtSec": r(word("doesn't", 106.0))},
    "open": {"atSec": r(word("world", 118.0)), "sec": 1.4},
    "labels": [{"text": "IF DALTON WAS RIGHT", "atSec": r(word("right", 100.0)), "untilSec": r(word("doesn't", 106.0))}],
    "tag": {"parts": [{"text": "JOHN DALTON · MEZZOTINT · 1834", "atSec": 0, "untilSec": r(word("holds") + 0.4)},
                      {"text": "ILLUSTRATION", "atSec": r(word("window", 92.0))}]}},
    "push", focus=[700, 640], hitSec=lambda r: r(word("doesn't", 106.0)), extra=["SRC-067", "TXT-025"])
chips(i2, 96, [("a little window", word("little", 92.0), 140, 820, ACC)], until=word("holds") - 0.1)
chips(i2, 80, [("scarlet", word("scarlet", 96.5), 140, 820, {"color": SCARLET}), ("green", word("green", 97.0), 470, 820, {"color": GREEN})], until=word("right", 100.0) - 0.2)
chips(i2, 80, [("dull and dark", word("dull"), 140, 820, {})], until=word("make") - 0.2)
chips(i2, 110, [("Make your guess.", word("make"), 140, 800, ACC)], until=word("doesn't", 106.0) - 0.15)
chips(i2, 140, [("It doesn't.", word("doesn't", 106.0), 140, 780, ACC)], until=word("difference") - 0.1)
i2["overlay"]["quotes"] = [{"size": 60, "untilSec": lr(word("it", 113.0) - 0.2), "lines": [
    {"x": 140, "y": 760, "words": [{"text": t, "atSec": lr(word(w, aft))} for t, w, aft in [("“was", "was", 110.0), ("as", "as", 110.0), ("great", "great", 110.0), ("as", "as", 111.2), ("ever”", "ever", 110.0)]]}],
    "source": {"text": "RANSOME · IN HENRY 1854 · P. 202", "atSec": lr(word("difference")), "x": 140, "y": 880, "untilSec": lr(word("it", 113.0) - 0.2)}}]  # fact-check 2 FIX 8
chips(i2, 72, [("the most literal attempt", word("literal"), 140, 760, {}), ("in history", word("history"), 140, 860, {})], until=word("through", 116.0) - 0.15)
chips(i2, 64, [("through someone else's eyes", word("through", 116.0), 140, 800, {})], until=word("and", 118.0) - 0.2)
chips(i2, 96, [("just as it always did", word("always"), 140, 800, ACC)], until=END(i2))

# ---- K: the verdict (EyeDissection open, the jelly clear)
k = shot(B(48, 49, 50), "K_wrong", "EyeDissection", lambda r: {
    "startSec": 0, "cutAtSec": -2, "openAtSec": -2,
    "parts": [{"part": "jelly", "text": "CLEAR", "atSec": r(word("clear", 127.0))}],
    "tag": {"parts": [{"text": "ILLUSTRATION", "atSec": 0.3}]}},
    "slide", ground=INSET, extra=["LOK-029"], hitSec=lambda r: r(word("wrong")))
chips(k, 80, [("Dalton's theory", word("theory", 122.0), 140, 640, {})], until=word("not", 124.0) - 0.2)
chips(k, 140, [("wrong", word("wrong"), 140, 780, ACC)], until=word("not", 124.0) - 0.2)
chips(k, 80, [("Not a little wrong.", word("not", 124.0), 140, 780, {})], until=word("fluids", 126.0) - 0.2)
chips(k, 72, [("the fluids were clear", word("fluids", 126.0), 140, 800, ACC)], until=END(k))

# ---- N1: p.202's last lines: Brewster
n1 = shot(B(51, 52, 53), "N1_brewster", "ArchivalScanCard", lambda r: dict(HENRY(202), **{
    "crop": PG202_LOW, "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202", "sourceSize": 24,
    "highlights": hl(202, "Sir David Brewster visited me", r(word("brewster"))) + hl(202, "as he agreed with me", r(word("they", 133.0))),
    "callout": {"atSec": r(word("brewster")), "dim": 0.55},
    "quote": "Sir David Brewster visited me … as he agreed with me", "quoteAtSec": r(word("brewster"))}),
    "lens", ground=DESK, extra=["LOK-027"], transition={"durSec": 0.7, "blur": 14})
chips(n1, 72, [("a Scottish scientist", word("scottish"), CX, 780, {}), ("who studied light", word("studied"), CX, 880, {})], until=word("they", 133.0) - 0.2)
chips(n1, 100, [("They agree.", word("they", 133.0), CX, 820, ACC)], until=END(n1))

# ---- N2: p.203's first lines, highlighted as said (the quote column carries the words)
n2 = shot(B(54, 55, 56), "N2_sensorial", "ArchivalScanCard", lambda r: dict(HENRY(203), **{
    "crop": [20, 200, 1320, 1257], "side": "left", "source": "RANSOME · IN W. C. HENRY · 1854 · P. 203", "sourceSize": 24,
    "highlights": hl(203, "vision arose from some deficient sensorial or perceptive", r(word("some", 138.0)))
                  + hl(203, "power rather than from any peculiarity in the eye itself", r(word("power"))),
    "callout": {"atSec": r(word("some", 138.0)), "dim": 0.55},
    "quote": "some deficient sensorial or perceptive power, rather than from any peculiarity in the eye itself", "quoteAtSec": r(word("some", 138.0))}),
    "pageturn", ground=DESK, extra=["LOK-027"], transition={"durSec": 0.8}, drop=("TXT-025",))

# ---- O: fine as a window; the open question at the optic nerve (FIX 9)
PLATE = {"x": 680, "y": 130, "w": 1060, "h": 830, "tilt": 1.0}
CAPS = [{"text": "THE EYE · SIMPLIFIED", "mono": True, "atSec": -1, "at": [724, 176]},
        {"text": "Cornea", "atSec": -1, "at": [736, 360], "anchor": [915, 470]},
        {"text": "Lens", "atSec": -1, "at": [880, 912], "anchor": [1050, 650]},
        {"text": "Retina", "atSec": -1, "at": [1560, 318], "anchor": [1428, 398]}]
o = shot(B(*range(57, 64)), "O_window", "EyeDiagram", lambda r: {
    "mode": "plate", "startSec": 0, "card": PLATE,
    "captions": CAPS + [{"text": "Optic nerve", "atSec": r(word("sensing")), "at": [1500, 800], "anchor": [1560, 640], "size": 30}],
    "outlines": [{"parts": ["aqueous", "vitreous"], "atSec": r(word("fine", 147.0)), "untilSec": r(word("whatever"))}],
    "question": {"atSec": r(word("part", 150.5)), "dimAtSec": r(word("check"))},
    "labels": [{"text": "ILLUSTRATION", "atSec": 0.4, "x": 120, "y": 960, "size": 20}]},
    "canvas", ground=INSET, extra=["LOK-029"], transition={"dir": "right", "pull": 0.78})  # TRN-007 is at its 26 per episode
chips(o, 96, [("fine as a window", word("fine", 147.0), 120, 640, ACC)], until=word("whatever") - 0.2, maxw=520)
chips(o, 64, [("the part", word("part", 150.5), 120, 560, {}), ("that does the sensing", word("sensing"), 120, 660, {})], until=word("ransom", 154.0) - 0.2, maxw=520)
chips(o, 64, [("a good one", word("good"), 120, 640, {})], until=word("but", 157.5) - 0.2, maxw=520)
chips(o, 110, [("1844", word("1844", 158.0), 120, 620, ACC)], until=word("nobody") - 0.15, maxw=520)
chips(o, 64, [("nobody can look", word("nobody"), 120, 640, {})], until=END(o), maxw=520)

# ---- P: p.203, the public funeral
p = shot(B(64, 65, 66, 67, 68), "P_funeral", "ArchivalScanCard", lambda r: dict(HENRY(203), **{
    "crop": [20, 560, 1320, 1257], "side": "left", "source": "W. C. HENRY · 1854 · P. 203", "sourceSize": 24,
    "highlights": hl(203, "The public funeral", r(word("public", 166.0))) + hl(203, "took place on Monday August 12", r(word("public", 166.0)))
                  + hl(203, "by upwards of forty thousand spectators", r(word("tens"))),
    "callout": {"atSec": r(word("public", 166.0)), "dim": 0.55},
    "quote": "The public funeral took place on Monday, August 12", "quoteAtSec": r(word("public", 166.0)),
    "notes": [{"text": "MANCHESTER · 12 AUGUST 1844", "atSec": r(word("couple")), "accent": True}]}),
    "band", ground=DESK, extra=["LOK-027"], transition={"dir": "up", "tone": "paper"})
chips(p, 100, [("tens of thousands", word("tens"), CX, 820, ACC)], until=word("very") - 0.2)
chips(p, 72, [("very few of them know", word("very"), CX, 840, {})], until=word("as", 174.5) - 0.2)
chips(p, 100, [("as he asked", word("as", 174.5), CX, 820, ACC)], until=END(p))

# ---- Q: put away, and it waits (abstract brush drift; the last frame is act 7's first)
q = shot(B(69, 70, 71), "Q_waits", "KeywordPanel", {"panel": {"chips": []}, "labels": []}, "leak",
         ground={"kind": "art", "art": "abstract", "layout": "drift", "seed": 9, "soften": 0.4}, transition={"side": "right"})
chips(q, 80, [("put away", word("put"), 1100, 380, {})], until=word("and", 180.0) - 0.2)
chips(q, 120, [("And it waits.", word("waits"), 1000, 560, ACC)], until=183.78)  # gone before act 7's first frame

# ---- sounds (Gate 3 sets the levels; house levels: hero ~15-17 dB under the voice in a pause, texture 21-29 dB under)
audio = [{"id": "SFX-001", "atSec": 0.02, "volumeDb": -24.0}]
tsound = {"slide": ("SFX-024", K + "whoosh/air_swish_v{}.wav", -21.0), "pageturn": ("SFX-016", K + "tactile/page_turn.wav", -14.0),
          "tear": ("SFX-016", K + "tactile/paper_move.wav", -18.0), "lens": ("SFX-006", None, -22.0), "dive": ("SFX-024", K + "whoosh/air_swish_v{}.wav", -21.0),
          "iris": ("SFX-024", K + "whoosh/air_swish_v{}.wav", -22.0), "push": ("SFX-020", K + "whoosh/low_whoosh_v{}.wav", -23.0),
          "canvas": ("SFX-024", K + "whoosh/air_swish_v{}.wav", -22.0), "leak": ("SFX-020", K + "whoosh/low_whoosh_v{}.wav", -25.0), "band": ("SFX-024", K + "whoosh/air_swish_v{}.wav", -21.0)}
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
audio.append({"id": "SFX-016", "file": K + "tactile/paper_move.wav", "atSec": round(word("atom") + 0.05, 2), "volumeDb": -26.0})  # the atoms sticker lands
audio.append({"id": "SFX-005", "atSec": round(word("no", 83.0), 2), "volumeDb": -20.0})  # 'No blue.' thump with the picture pop
seen = sorted(set(round(t, 2) for t in pops))
last = []
for t in seen:
    v = next(x for x in (1, 2, 3) if x not in last[-2:])
    last.append(v)
    audio.append({"id": "SFX-026", "file": f"{K}tactile/soft_pop_v{v}.wav", "atSec": t, "volumeDb": -25.0})
for c in audio:  # every sound's ID is listed on the shot it plays in
    for d_ in shots:
        if d_["start"] - 0.2 <= c["atSec"] < d_["end"] and c["id"] not in d_["assets"]:
            d_["assets"].append(c["id"])
            break
audio.sort(key=lambda c: c["atSec"])

act = {"finish": {}, "motionBlur": True, "episodeId": "WCL-E01-act06", "themeId": "LOK-033",
       "runningHead": {"text": "6 · THE EYES ARE OPENED", "fromSec": BEAT["E01-A6-02"][0], "untilSec": BEAT["E01-A6-68"][1]},
       "note": "Act 6 of WCL-E01 'The Man Who Saw Pink'. Gate 1 approved by Sam 30 Nov 2026. Built by gate2_act6/make_act6.py in the house style (LOK-033). Cues from 06_opened_paced_149wpm_even + 2.4 s slate.",
       "voice": {"id": "NAR-006", "atSec": LEAD, "tailSec": round(ACT_END - LEAD - VOICE_SEC, 2), "fadeOutSec": 0.03},
       "audio": audio, "beats": shots}
# reading time: a highlight keeps 2 s after it lands (gate2 rule)
for b_ in shots:
    if b_["component"] != "ArchivalScanCard":
        continue
    room = round(b_["end"] - b_["start"] - 2.75, 2)  # the 0.7 s wipe + 2 s to read (gate2-qa)
    for h in b_["props"].get("highlights", []):
        if h["atSec"] > room:
            print(f"  {b_['id']}: highlight {h['atSec']} -> {room} s (reading time)")
            h["atSec"] = room
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(shots), "shots,", shots[-1]["end"], "s;", len(seen), "pops;", len(audio), "sounds ->", OUT)
