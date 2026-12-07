"""WCL-E02 act 4 'The speck', Gate 2 act file (src/episodes/ep02-act04.json), from the approved Gate 1 beat sheet
(gate1_act4/act4_rows.json, 96 beats, 0-244.78 s; Sam approved Gate 1 on 7 Dec 2026, 17:20 IST, with: drawn share 76.5%
accepted, SRC-161 Twemoji registered, SRC-068/070 caps 11, "Try the 3D book").
Narration NAR-013 04_page.mp3 (Sam's takes, assembled at Gate 1, 244.98 s); word times voice/04_page_words.json.
Look system (project styles/E02_LOOK_SYSTEM_2026-12-07.md): real pictures first, full frame; every made graphic on the
neutral near-black SRC-160; saffron highlighter; L/M/S cone colours only on cone shapes; headline serif; "/ Name" chips;
flat Twemoji only; hard cuts, one dissolve (E2), one designed turn (L, the 3D book), one colour flood (W2).
Built from the six-channel kit plus VIS-082 PopUpBook (the 3D book, Sam: "Try the 3D book").
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act4/make_act4.py [OUT.json]"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import Act, SRC, CREAM, SAFFRON, SIGNAL, ROSE, FOREST

G1 = os.path.join(HERE, "..", "gate1_act4")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act04.json")
GRAPHITE = "LOK-009"
WORDS = [[t.rstrip(":"), a_, b_] for t, a_, b_ in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json")))]
ROWS = [[r[0], "4", r[2], r[3]] for r in json.load(open(os.path.join(G1, "act4_rows.json")))]
A = Act(ROWS, WORDS, "E02-A4")
B, word, cue = A.B, A.word, A.cue
A.reserved = {}
ACT_END = max(v[1] for v in A.BEAT.values())
VOICE_SEC = 244.98
say = lambda d, text, at, x, y, size=56, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", **o})
def name(d, text, at, until=None, x=120, y=880):
    A.name_chip(d, text, None, at, look="period", x=x, y=y, **({"until": until} if until else {}))
    A.ov(d)["labels"][-1]["deviceStyle"] = "slash"; A.ov(d)["labels"][-1]["size"] = 56
def stamp(d, text, at=None, until=None):
    A.date_stamp(d, text, at, until, look="period")
L_COL, M_COL, S_COL = "#FF5446", "#3CD26E", "#5A82FF"   # the cone colours (act 3 Q3/S), only on cone shapes
BLACK = {"kind": "photo", "srcId": "SRC-160", "file": SRC + "made_ground_nearblack.png", "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.0}
BLKW = "the episode's one made-graphic ground, neutral near-black RGB (26,26,27) as Vox Color names (look system, 7 Dec 2026)"
DESK = {"kind": "paper", "tone": "dark", "stock": "desk", "light": {"at": [960, 540], "size": 1150, "strength": 0.3}, "grain": 0.05}
HL = "rgba(255,196,0,0.4)"
TW = SRC + "twemoji_flat_act4/"
TWSZ = [1024, 1024]
rect = lambda x, y, w, h, rr=10: f"M {x + rr} {y} H {x + w - rr} Q {x + w} {y} {x + w} {y + rr} V {y + h - rr} Q {x + w} {y + h} {x + w - rr} {y + h} H {x + rr} Q {x} {y + h} {x} {y + h - rr} V {y + rr} Q {x} {y} {x + rr} {y} Z"
circ = lambda cx, cy, r_: f"M {cx - r_} {cy} A {r_} {r_} 0 1 0 {cx + r_} {cy} A {r_} {r_} 0 1 0 {cx - r_} {cy} Z"
GCB = {"of": "act 3 B_yellow (SRC-160)", "why": "the episode's one made-graphic ground: every drawn graphic sits on the same neutral near-black so the made layer reads as one system (look system, 7 Dec 2026)"}
def carrier_shot(beats, sid, uses, why, shotType="MEC", ground=BLACK, groundClass="BLK", groundClassWhy=BLKW, **kw):
    if ground is BLACK:
        kw.setdefault("callback", GCB)
    comp, props, ids = A._carrier()
    return A.shot(beats, sid, comp, props, uses=ids + ["SRC-160"] + list(uses), clean=True, themeId=GRAPHITE, shotType=shotType, shotTypeWhy=why,
                  groundClass=groundClass, groundClassWhy=groundClassWhy, ground=ground, **kw)
def shapes(d):
    return A.ov(d).setdefault("shapes", [])
def sticker(d, code, at, w, at_sec, until=None, tilt=0.0):
    A.need(d, "SRC-161", "VIS-060")
    s_ = {"srcId": "SRC-161", "file": TW + code + ".png", "size": TWSZ, "at": list(at), "w": w, "atSec": round(at_sec - d["start"], 2), "tilt": tilt}
    if until is not None:
        s_["untilSec"] = round(until - d["start"], 2)
    A.ov(d).setdefault("stickers", []).append(s_)
def bar(d, x, y_base, w, h, color, at, until=None, grow=0.6, ghost=False):
    s_ = {"d": rect(x, y_base - h, w, h, 8), "atSec": round(at - d["start"], 2), "sec": grow}
    s_.update({"stroke": CREAM, "width": 4, "dash": [14, 10]} if ghost else {"fill": color})
    if until is not None:
        s_["untilSec"] = round(until - d["start"], 2)
    shapes(d).append(s_)

# ================================================================ A · THE SPECK (0-2.93): act 3's last frame exactly (the join)
a = A.shot(B(1), "A_speck", "EngravingPlate", {"scene": "speck", "caption": False, "labels": False, "startSec": -6}, uses=["VIS-078", "VIS-079"], themeId=GRAPHITE,
           shotType="MEC", shotTypeWhy="the speck plate, one slow push, held from act 3 (Howtown)", clean=True, join="ep02-act03:X_speck",
           callback={"of": "act 3 X_speck", "why": "the frame act 3 ended on: act 4 opens on the very same frame, so the join is seamless"})
cue("SFX-024", word("speck") - 0.1, -26.0)

# ================================================================ B · WHO (2.93-11.45): Hunt's paper as a typed citation card on a paper desk, places, his name
b = carrier_shot(B(2, 3, 4), "B_who", ["SRC-070", "TXT-025"], "the paper itself as a typed citation card on a dark paper desk, the first author lit (Phil Edwards source card; Search Party '/ Name')",
                 shotType="DOC", ground=DESK, groundClass="PAPER", groundClassWhy="a dark paper desk under the card (CHANNEL_GRAMMAR: a document on its own sheet or desk)",
                 callback={"of": "act 1 M_result (Hunt 1995 citation)", "why": "the same paper the act-1 viewer met as a source line: now its team and first author are named"})
T_SAME = word("same", 3.0)
A.pquote(b, [(150, 330, [("The", T_SAME), ("chemistry", T_SAME), ("of", T_SAME), ("John", T_SAME), ("Dalton's", T_SAME)]),
             (150, 450, [("color", T_SAME), ("blindness", T_SAME)]),
             (150, 600, [("Hunt,", word("david", 8.5)), ("Dulai,", word("david", 8.5)), ("Bowmaker,", word("david", 8.5)), ("Mollon", word("david", 8.5))])],
         "SCIENCE · 1995 · VOL. 267 · PP. 984-988", (150, 760), size=88, ink=CREAM, mark=SAFFRON)
A.ov(b)["quotes"][-1]["lines"][2]["words"][0]["accent"] = True
A.ov(b)["quotes"][-1]["sourceSize"] = 40
A.ov(b)["quotes"][-1]["source"]["text"] = "SCIENCE · 1995 · LONDON AND CAMBRIDGE"
cue("SFX-006", b["start"] + 0.15, -20.0)
cue("SFX-026", word("david", 8.5) + 0.1, -26.0)

# ================================================================ C · KEEP ONE NUMBER (11.45-17.41): the viewer's job, words on black, an empty slot
c = carrier_shot(B(5, 6), "C_task", ["VIS-020"], "the viewer's task in big words on near-black, one empty slot to fill at the end (Search Party words on black)", shotType="TXT")
say(c, "Keep one number.", word("number", 11.5) - 0.2, 960, 470, size=110, align="center", until=word("kinds", 14.0) - 0.3)
say(c, "Kinds of cone", word("kinds", 14.0), 960, 470, size=96, align="center")
shapes(c).append({"d": circ(960, 700, 80), "atSec": round(word("kinds", 14.0) + 0.4 - c["start"], 2), "sec": 0.5, "stroke": SAFFRON, "width": 6, "dash": [16, 10]})
cue("SFX-026", word("number", 11.5), -26.0)
cue("SFX-026", word("kinds", 14.0) + 0.4, -26.0)

# ================================================================ D · THE RETINA (17.41-24.67): a real fundus photograph full frame, the back of the eye ringed
RET = ("SRC-162", SRC + "retina_fundus_cdc_phil20465.jpg", [2457, 2005])
d = A.photo_stage(B(7, 8, 9), "D_retina", *RET[:2], RET[2], "a real photograph of a living retina (CDC PHIL 20465), full frame on its own black: where the specks came from (PolyMatter: the real thing full frame)",
                  zoom=1.0, focus=(0.5, 0.48), push=0.03, theme=FOREST, shotType="FTM", shotTypeWhy="a real retina photograph full frame (PolyMatter, New Car, 0:46: the real thing full frame)", groundClass="FTG", groundClassWhy="the shot's own real photograph, full frame")
say(d, "Dried specks", word("dried"), 120, 880, size=60, until=word("retina") - 0.1)
say(d, "Retina", word("retina"), 120, 880, size=72, until=word("cones") - 0.1)
A.pen(d, "ring", [700, 470], word("cones"), r=210, ry=190)
cue("SFX-006", d["start"] + 0.1, -22.0)
cue("SFX-026", word("cones"), -26.0)

# ================================================================ E1 · A TINY AMOUNT (24.67-30.54): one faint strand of DNA, one dot on the black
e1 = A.shot(B(10, 11), "E1_tiny", "ScaleField", lambda r: {"phases": [{"atSec": r(word("catch")) , "total": 1, "cols": 1, "lit": 1, "litAtSec": r(word("tiny")), "seed": 4}],
            "lines": [{"text": "A tiny amount of DNA", "atSec": r(word("tiny")), "size": "large"}], "source": "", "startSec": -1},
            uses=["VIS-024", "SRC-160"], themeId=GRAPHITE, shotType="DAT", shotTypeWhy="one unit of DNA as one lit dot on the black (Anton unit grid; PolyMatter data on dark)",
            groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
cue("SFX-026", word("tiny"), -26.0)

# ================================================================ E2 · TODAY (30.54-35.83): a lab's multichannel pipette today (dissolve: a change of world)
PIP = ("SRC-081", SRC + "lab_multichannel_pipette_cdc_unsplash.jpg", [1920, 1280])
e2 = A.photo_stage(B(12, 13), "E2_lab", *PIP[:2], PIP[2], "a lab copying samples today, full frame, no words on it (stock never under a caption)", zoom=1.08, focus=(0.5, 0.5), push=0.03,
                   theme=FOREST, shotType="FTM", shotTypeWhy="a lab today full frame (Search Party / PolyMatter present-day footage)", groundClass="FTG", groundClassWhy="the shot's own real photograph, full frame",
                   callback={"of": "act 1 L_copies", "why": "'as we said at the start' sends the viewer back to the copying act 1 described; this is the one lab picture of that copying"})
cue("SFX-024", e2["start"] - 0.2, -26.0)

# ================================================================ E3 · COPIES OF COPIES (35.83-39.26): 1 -> 8 -> 1,000 dots, doubling
e3 = A.shot(B(14), "E3_copies", "ScaleField", lambda r: {"phases": [
                {"atSec": -1, "total": 8, "cols": 8, "lit": 8, "litAtSec": r(word("copied", 35.5)), "seed": 5},
                {"atSec": r(word("millions")), "total": 1000, "cols": 50, "lit": 1000, "litAtSec": r(word("millions")) + 0.1, "seed": 6}],
            "lines": [{"text": "Copied, then the copies copied", "atSec": r(word("copied", 35.5)), "untilSec": r(word("millions")) - 0.1, "size": "large"},
                      {"text": "Millions of copies", "atSec": r(word("millions")), "size": "large", "accent": True}], "source": "", "startSec": -1},
            uses=["VIS-024", "SRC-160"], themeId=GRAPHITE, shotType="DAT", shotTypeWhy="the copies double into a crowd of lit dots (Anton unit grid; numbers built up)", groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
cue("SFX-026", word("copied", 35.5), -26.0)

# ================================================================ F · THE PHOTOCOPIER (39.26-44.08): flat printer and a very long book on the black
F_AT = word("photocopier")
f = A.objects_on_black(B(15, 16), "F_copier", [
        {"srcId": "SRC-161", "file": TW + "1f5a8.png", "size": TWSZ, "at": [600, 520], "w": 760, "atSec": round(F_AT - 39.26, 2), "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False},
        {"srcId": "SRC-161", "file": TW + "1f4da.png", "size": TWSZ, "at": [1340, 520], "w": 760, "atSec": round(word("book") - 0.6 - 39.26, 2), "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False}],
        uses=["SRC-161"], themeId=GRAPHITE, ground=BLACK, groundClass="BLK", groundClassWhy=BLKW, callback=GCB, shotType="OBJ", shotTypeWhy="the analogy's two objects set down big on black (Phil Edwards, 90s, 8:34)")
say(f, "A very long book", word("very", 42.0), 1340, 900, size=60, align="center")
cue("SFX-026", F_AT + 0.7, -26.0); cue("SFX-006", word("book") + 0.1, -22.0)

# ================================================================ G-H · HOW DO YOU KNOW (44.08-67.30): the "What we know" card, two answers ticked
gi = A.shot(B(*range(17, 27)), "G_know", "WhatWeKnow", lambda r: {"title": "WHOSE DNA", "newPerReturn": 4, "numSize": 32, "startSec": -0.6, "side": "left", "lines": [
                {"text": "Taken from inside the eye", "atSec": r(word("inside"))},
                {"text": "Sterile gloves, a fresh room", "atSec": r(word("sterile")), "tickAtSec": r(word("one", 57.0))},
                {"text": "A different piece each run", "atSec": r(word("each", 59.0))},
                {"text": "Same result, every time", "atSec": r(word("same", 62.0)), "tickAtSec": r(word("two", 64.0))}]},
           uses=["VIS-054", "SRC-160"], themeId=GRAPHITE, shotType="TXT", shotTypeWhy="Johnny Harris's 'What we know' card, written line by line and ticked, the doubt answered step by step",
           groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
for t_ in (word("inside"), word("sterile"), word("each", 59.0), word("same", 62.0)):
    cue("SFX-026", t_, -26.0)
cue("SFX-015", word("one", 57.0), -24.0)

# ================================================================ I · THE ABSENCE (67.30-82.66): two piles of copies; a stray bar appears, then goes; the empty slot stays
i_ = carrier_shot(B(27, 28, 29, 30, 31, 32), "I_absence", [], "the argument drawn flat on black: piles of copies, a stray bar that comes and goes, the empty slot that stays (Howtown flat on dark)", shotType="MEC")
I0 = i_["start"]
for k_, x_ in enumerate([360, 760]):
    for j_ in range(5):
        shapes(i_).append({"d": rect(x_, 760 - j_ * 58, 300, 44, 8), "atSec": round(word("sneakier") - I0 + 0.15 * j_ + 0.3 * k_, 2), "sec": 0.4, "fill": "#E8DCC4"})
shapes(i_).append({"d": rect(1240, 300, 320, 504, 18), "atSec": round(word("find") - I0, 2), "sec": 0.5, "stroke": CREAM, "width": 5, "dash": [18, 12]})
shapes(i_).append({"d": rect(760, 412, 300, 44, 8), "atSec": round(word("show", 75.0) - I0, 2), "sec": 0.4, "fill": SAFFRON, "untilSec": round(word("vanish") - I0 + 0.3, 2)})
say(i_, "What they didn't find", word("find") - 0.4, 960, 900, size=64, align="center", until=word("stray") - 0.1)
say(i_, "Stray DNA adds things", word("stray"), 960, 900, size=64, align="center", until=word("vanish") - 0.1)
say(i_, "An absence is hard to fake", word("absence", 80.0), 960, 900, size=72, align="center")
cue("SFX-026", word("sneakier"), -26.0); cue("SFX-026", word("show", 75.0), -26.0); cue("SFX-021", word("vanish"), -26.0); cue("SFX-015", word("absence", 80.0), -24.0)

# ================================================================ J · YOUNG'S OWN WORDS (82.66-96.94): his 1807 note on Dalton, read on the page
J_COLS = [1040, 1960]
j = A.page_full(B(33, 34, 35, 36, 37, 38), "J_young", "SRC-068", SRC + "young1807_v2_p315.jpg", [2262, 3074], J_COLS, [(0, 2470), (word("much") - 0.6 - 82.66 + 82.66, 2580)],
                highlights=[([1210, 2602, 735, 44], word("much")), ([1088, 2648, 817, 44], word("those"))],
                ground=DESK, themeId=ROSE, groundInTheme=True, uses=["TXT-017"],
                shotTypeWhy="Young's own page fills the frame on a paper desk, each phrase lit as it is read (Howtown lit phrase; Vox highlighter)",
                callback={"of": "act 1 H_young / act 2 X_note", "why": "the guess the viewer has heard about twice is now read whole, in his own words, on the very page"})
j["props"]["markColor"] = HL
name(j, "Thomas Young", word("thomas") + 0.1, until=word("much") - 0.2)
cue("SFX-006", j["start"] + 0.1, -20.0)
cue("SFX-016", word("much"), -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ K · THREE NUMBERS (96.94-102.53): the three bars, equal, on black (act 3's answer)
k = carrier_shot(B(39, 40), "K_three", [], "three bars, one per cone kind, standing equal on the black: the three numbers from act 3 (PolyMatter chart on dark)", shotType="DAT",
                 callback={"of": "act 3 S_numbers", "why": "act 3's three numbers, now as the three bars the gene page will build: the same three, one per cone kind"})
for i_, (col, lab) in enumerate([(L_COL, "L"), (M_COL, "M"), (S_COL, "S")]):
    bar(k, 660 + i_ * 240, 780, 120, 380, col, word("showed") + 0.25 * i_)
    say(k, lab, word("showed") + 0.25 * i_ + 0.2, 720 + i_ * 240, 860, size=64, align="center", ink=col)
say(k, "Three numbers", word("three", 99.5), 960, 200, size=72, align="center")
cue("SFX-026", word("showed"), -26.0)

# ================================================================ L-M · THE GENE PAGE (102.53-133.53): the 3D book opens to one page; Dalton's page has no M
T_TURN = word("dalton's", 117.0)
lm = A.shot(B(*range(41, 53)), "L_book", "PopUpBook", lambda r: {"openSec": r(word("open", 102.5)) + 0.1, "durationSec": round(133.53 - 102.53, 2), "drift": 0.14,
             "turns": [r(T_TURN)], "pages": [
                 [{"gene": "L", "color": L_COL, "riseSec": r(word("both"))}, {"gene": "M", "color": M_COL, "riseSec": r(word("m", 116.0))}],
                 [{"gene": "L", "color": L_COL, "riseSec": r(word("rises", 119.0))}, {"gene": "M", "color": M_COL, "flat": True}]]},
           uses=["VIS-082", "SRC-160"], themeId=GRAPHITE, shotType="MEC", shotTypeWhy="the genome as a very long book: one page opens and its genes stand up like a pop-up card; Dalton's page has no M (mechanism in its world, one input swapped)",
           groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
P1 = lm["start"]
say(lm, "On the X chromosome", word("x", 108.0), 960, 140, size=60, align="center", until=word("typical") - 0.2)
say(lm, "A typical page", word("typical"), 960, 140, size=60, align="center", until=T_TURN - 0.2)
say(lm, "Dalton's page", T_TURN, 960, 140, size=60, align="center", until=word("nothing") + 0.6)
A.pquote(lm, [(120, 860, [("“a", word("nothing") + 1.2), ("LW", word("nothing") + 1.2), ("but", word("nothing") + 1.2), ("no", word("nothing") + 1.2, True), ("MW", word("nothing") + 1.2, True),
                            ("opsin", word("nothing") + 1.2), ("gene", word("nothing") + 1.2), ("is", word("nothing") + 1.2), ("present”", word("nothing") + 1.2)])],
         "HUNT ET AL. · SCIENCE · 1995 · P. 985", (120, 960), size=54, ink=CREAM, mark=SAFFRON, until=word("photocopier", 124.0) - 0.2)
A.need(lm, "SRC-074", "SRC-070")
A.ov(lm)["quotes"][-1]["sourceSize"] = 40
lm["focus"] = [960, 540]
# M: the photocopier returns (callback of F) beside the book: the L line copies, the M tray stays empty
say(lm, "L: copied", word("photocopier", 124.0), 960, 140, size=60, align="center", until=word("trade") - 0.2)
say(lm, "M tray: empty", word("trade"), 960, 140, size=60, align="center")
cue("SFX-020", lm["start"] - 0.1, -22.0)
for t_ in (word("both"), word("m", 116.0)):
    cue("SFX-026", t_ + 0.3, -26.0)
cue("SFX-016", T_TURN, -22.0, file="public/sfx/kit/tactile/paper_move.wav")
cue("SFX-026", word("rises", 119.0) + 0.3, -26.0)
cue("SFX-005", word("nothing") + 0.2, -22.0)
lm["hitSec"] = round(word("nothing") + 0.2 - P1, 2)

# ================================================================ N · TWO NUMBERS (133.53-141.07): L and S stand, M lies flat; Dalton named
n = carrier_shot(B(53, 54, 55), "N_two", [], "the whole act in one frame: two bars stand, the M slot is an outline (PolyMatter chart on dark)", shotType="DAT")
N0 = word("built")
bar(n, 660, 780, 120, 380, L_COL, N0); bar(n, 900, 780, 120, 380, M_COL, N0, ghost=True); bar(n, 1140, 780, 120, 380, S_COL, N0 + 0.2)
for i_, (col, lab) in enumerate([(L_COL, "L"), (M_COL, "M"), (S_COL, "S")]):
    say(n, lab, N0 + 0.3, 720 + i_ * 240, 860, size=64, align="center", ink=col)
say(n, "Two, not three", word("two", 138.5), 960, 140, size=72, align="center")
cue("SFX-026", N0, -26.0); cue("SFX-005", word("two", 138.5) + 0.3, -22.0)

# ================================================================ O · NOT RED. GREEN. (141.07-151.88): the act's peak: the old label moves to the empty slot
o = carrier_shot(B(56, 57, 58, 59, 60), "O_green", ["TXT-023", "TXT-020"], "the old label 'red' slides off the long-wave bar onto the empty M slot and becomes 'green' (Vox labelled chart; the one crisp move of the act)", shotType="DAT")
bar(o, 660, 780, 120, 380, L_COL, o["start"] - 1); bar(o, 900, 780, 120, 380, M_COL, o["start"] - 1, ghost=True); bar(o, 1140, 780, 120, 380, S_COL, o["start"] - 1)
say(o, "Red", word("gone"), 720, 320, size=72, align="center", ink=CREAM, until=word("not", 144.5) - 0.1)
say(o, "Not red.", word("not", 144.5), 720, 320, size=80, align="center", ink=CREAM, until=word("deuteranope") - 0.1)
say(o, "Green.", word("green", 145.0), 960, 140, size=96, align="center", ink=M_COL)
say(o, "Deuteranope", word("deuteranope"), 960, 900, size=72, align="center")
say(o, "No middle-wave pigment", word("pigment", 149.0) - 0.4, 1500, 600, size=56, align="center")
cue("SFX-025", word("not", 144.5) - 0.25, -20.0)
o["hitSec"] = round(word("green", 145.0) - o["start"], 2)

# ================================================================ P · YOUNG WAS RIGHT (151.88-163.16): three circles, one moves to the empty slot
p = carrier_shot(B(61, 62, 63, 64, 65), "P_young", [], "three flat circles (Young's three kinds) on the black, one slides into the empty slot (Howtown flat colour on dark)", shotType="MEC")
for i_, col in enumerate([L_COL, M_COL, S_COL]):
    shapes(p).append({"d": circ(760 + i_ * 200, 520, 80), "atSec": round(word("last", 151.5) + 0.25 * i_ - p["start"], 2), "sec": 0.5, "fill": col})
say(p, "Right about three", word("three", 156.5), 960, 760, size=64, align="center", until=word("wrong", 157.5) + 1.2)
say(p, "Wrong about which", word("wrong", 157.5) + 1.25, 960, 760, size=64, align="center", until=word("three", 160.5) - 0.2)
say(p, "Three kinds of cone", word("three", 160.5), 960, 760, size=72, align="center")
cue("SFX-026", word("last", 151.5), -26.0); cue("SFX-020", word("idea"), -24.0); cue("SFX-026", word("three", 160.5), -26.0)

# ================================================================ Q1 · A FAIR MISS (163.16-171.52): Dalton's own p. 34, the red sealing-wax line lit
Q1 = A.photo_full(B(66, 67, 68), "Q1_dalton", "SRC-002", SRC + "dalton1798_p34.jpg", [1920, 2934], "DOC",
                  "Dalton's own 1798 page full frame, the line that pointed Young at red lit (Howtown lit phrase)", zoom=2.05, focus=(0.66, 0.47), push=0.03, theme=ROSE,
                  ground_class="FTG", groundClassWhy="the page itself, full frame",
                  callback={"of": "act 1 (Dalton 1798 p. 34)", "why": "his own laurel-leaf and sealing-wax line is the reason Young's guess was fair"})
A.pen(Q1, "path", [0, 0], word("pointed"), d="M 260 520 L 1660 520", width=8, color=SIGNAL, drawSec=1.2)
cue("SFX-006", Q1["start"] + 0.1, -20.0)

# ================================================================ Q2 · AT LEAST AS WELL (171.52-176.01): two flat pans of a balance on black
q2 = carrier_shot(B(69, 70), "Q2_scales", [], "a flat balance drawn on black, the new answer as heavy as the old (Phil Edwards flat object on dark)", shotType="OBJ")
for d_ in ("M 960 220 L 960 640", "M 560 330 L 1360 330", "M 760 700 L 1160 700"):
    shapes(q2).append({"d": d_, "atSec": round(word("fit") - q2["start"], 2), "sec": 0.5, "stroke": CREAM, "width": 8})
shapes(q2).append({"d": "M 440 470 Q 560 560 680 470 Z", "atSec": round(word("fit") - q2["start"] + 0.2, 2), "sec": 0.5, "fill": L_COL})
shapes(q2).append({"d": "M 1240 470 Q 1360 560 1480 470 Z", "atSec": round(word("fit") - q2["start"] + 0.2, 2), "sec": 0.5, "fill": M_COL})
say(q2, "Green missing fits as well", word("least") - 0.3, 960, 900, size=60, align="center")
cue("SFX-026", word("fit"), -26.0)

# ================================================================ R · A LONG TRADITION (176.01-189.68): a closed book for the tradition, then the brain for later
r_ = carrier_shot(B(71, 72, 73, 74, 75), "R_next", ["SRC-161"], "the tradition as one closed book big on black, then the brain set down for the next episode (Phil Edwards objects on dark)", shotType="OBJ")
sticker(r_, "1f4d5", (960, 440), 860, word("tradition"), until=word("later") - 0.3)
sticker(r_, "1f9e0", (960, 440), 860, word("later"))
say(r_, "Contradicted by a missing gene", word("contradicted"), 960, 900, size=60, align="center", until=word("later") - 0.4)
say(r_, "Next episode", word("next", 187.0), 960, 900, size=64, align="center")
cue("SFX-026", word("tradition"), -26.0); cue("SFX-006", word("later"), -22.0)

# ================================================================ S · NOW YOU (189.68-196.01): the viewer's own eye, three cones; the task's slot fills with 3
s_ = carrier_shot(B(76, 77, 78), "S_you", [], "the viewer's own eye (flat) with three cone circles beside it; the slot from the start fills with 3 (the task paid off)", shotType="OBJ")
shapes(s_).append({"d": "M 260 520 Q 640 180 1020 520 Q 640 860 260 520 Z", "atSec": round(word("now", 189.5) - s_["start"], 2), "sec": 0.6, "stroke": CREAM, "width": 8})
shapes(s_).append({"d": circ(640, 520, 150), "atSec": round(word("now", 189.5) - s_["start"] + 0.2, 2), "sec": 0.5, "stroke": CREAM, "width": 6})
for i_, (col, lab) in enumerate([(L_COL, "L"), (M_COL, "M"), (S_COL, "S")]):
    shapes(s_).append({"d": circ(1260 + i_ * 170, 500, 62), "atSec": round(word(lab.lower(), 191.5 if lab != "S" else 193.5) - s_["start"], 2), "sec": 0.4, "fill": col})
shapes(s_).append({"d": circ(1620, 840, 70), "atSec": 0.0, "sec": 0.4, "stroke": SAFFRON, "width": 6, "dash": [16, 10]})
say(s_, "3", word("s", 193.5) + 0.2, 1620, 870, size=96, align="center", ink=SAFFRON)
cue("SFX-015", word("s", 193.5) + 0.2, -24.0)
s_["callbackTask"] = {"of": "C_task", "why": "the empty slot the viewer was asked to keep is filled: the task planted at the start is paid"}

# ================================================================ T1 · YOUR X (196.01-201.71): a real male karyotype, the X ringed
KAR = ("SRC-163", SRC + "karyotype_male_nhgri_pd.jpg", [3084, 2417])
t1 = A.photo_stage(B(79, 80), "T1_karyotype", *KAR[:2], KAR[2], "a real human male karyotype (NHGRI), pushed toward the X: the chromosome the L and M genes sit on", zoom=1.4, focus=(0.84, 0.82), push=0.03,
                   theme=FOREST, shotType="FTM", shotTypeWhy="a real karyotype photograph pushed to the X (PolyMatter: the real thing full frame)", groundClass="FTG", groundClassWhy="the shot's own real photograph, full frame")
A.pen(t1, "ring", [1265, 690], word("x", 198.0), r=120, ry=170)
say(t1, "X chromosome", word("x", 198.0) + 0.2, 1265, 900, size=64, align="center", ink="#1A1A1B", halo=False, calm=True)
cue("SFX-006", t1["start"] + 0.1, -22.0)

# ================================================================ T2 · ONE X, TWO X (201.71-209.50): a man and a woman set down big, one X and two
T20 = 201.71
t2 = A.objects_on_black(B(81, 82, 83), "T2_xx", [
        {"srcId": "SRC-161", "file": TW + "1f468.png", "size": TWSZ, "at": [560, 450], "w": 820, "atSec": round(word("men", 201.5) - T20, 2), "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False},
        {"srcId": "SRC-161", "file": TW + "1f469.png", "size": TWSZ, "at": [1360, 450], "w": 820, "atSec": round(word("women", 203.0) - T20, 2), "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False}],
        uses=["SRC-161"], themeId=GRAPHITE, ground=BLACK, groundClass="BLK", groundClassWhy=BLKW, callback=GCB, shotType="OBJ",
        shotTypeWhy="a man and a woman set down big on black, one X and two beside them (Phil Edwards flat figures)")
say(t2, "1 X", word("men", 201.5) + 0.5, 560, 920, size=80, align="center")
say(t2, "2 X", word("two", 203.5), 1360, 920, size=80, align="center")
cue("SFX-026", word("men", 201.5) + 0.7, -26.0); cue("SFX-006", word("women", 203.0) + 0.7, -22.0)

# ================================================================ U · THE NUMBERS (209.50-220.38): 100 men, 8 lit, then 1
u = A.shot(B(84, 85, 86, 87), "U_numbers", "ZoomNest", lambda r: {"unit": "figure", "startSec": -0.5, "levels": [
                {"count": 100, "label": "100 men", "atSec": -0.5, "color": "ink"},
                {"count": 8, "label": "About 8", "atSec": r(word("eight")), "color": "accent"},
                {"count": 1, "label": "About 1, Dalton's kind", "atSec": r(word("still")), "color": "M"}]},
           uses=["VIS-057", "SRC-160"], themeId=GRAPHITE, shotType="DAT", shotTypeWhy="a crowd of 100 men, 8 lit, then the one like Dalton (Johnny Harris zoom nest; numbers built up)",
           groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
say(u, "Men of European descent · Birch 2012", word("eight") + 0.3, 960, 900, size=48, align="center", until=word("rarer") - 0.2)
say(u, "Women: about 0.4%", word("rarer"), 960, 900, size=56, align="center", until=word("exact") - 0.2)
cue("SFX-026", word("eight"), -26.0); cue("SFX-026", word("still"), -26.0)

# ================================================================ V · A DOZEN (220.38-233.94): twelve men, one lit; then maybe you
v = A.shot(B(88, 89, 90, 91, 92), "V_dozen", "ScaleField", lambda r: {"phases": [{"atSec": r(word("know")), "total": 12, "cols": 12, "lit": 1, "litAtSec": r(word("differently")), "seed": 9}],
            "lines": [{"text": "Pick a dozen", "atSec": r(word("dozen")), "size": "large"},
                      {"text": "Maybe it's you", "atSec": r(word("you", 232.5)), "size": "large", "accent": True}], "source": "8% · 1-0.92^12 ≈ 63%", "startSec": -1},
           uses=["VIS-024", "SRC-160"], themeId=GRAPHITE, shotType="DAT", shotTypeWhy="twelve units, one lit: the odds made personal (Anton unit grid)", groundClass="BLK", groundClassWhy=BLKW, ground=BLACK, clean=True, callback=GCB)
cue("SFX-026", word("dozen"), -26.0); cue("SFX-026", word("differently"), -26.0); cue("SFX-005", word("you", 232.5) + 0.3, -22.0)

# ================================================================ W1 · DALTON'S FLOWER (233.94-236.38): his p. 30, 'sky-blue by day' lit
W1 = A.page_full(B(93), "W1_page", "SRC-029", SRC + "dalton1798_p30.jpg", [1920, 2934], [700, 1800], [(0, 640)],
                 highlights=[([745, 598, 372, 50], word("flower") - 0.2)], ground=DESK, themeId=ROSE, groundInTheme=True,
                 shotTypeWhy="Dalton's own page, the flower's colour lit (Howtown lit phrase)",
                 callback={"of": "act 1 (Dalton 1798 p. 30)", "why": "the page where he wrote the flower looked sky-blue by day: the question this act ends on"})
W1["props"]["markColor"] = HL
cue("SFX-006", W1["start"] + 0.1, -22.0)

# ================================================================ W2 · THE GERANIUM (236.38-242.52): a real pink zonal geranium, a sky-blue swatch beside it
GER = ("SRC-013", SRC + "geranium_stang.jpg")
from PIL import Image as _I
_gs = list(_I.open(os.path.join(LIB, GER[1])).size)
w2 = A.photo_full(B(94, 95), "W2_geranium", GER[0], GER[1], _gs, "FTM", "a real pink zonal geranium full frame, the sky-blue Dalton saw beside it (PolyMatter: the real thing)",
                  zoom=1.1, focus=(0.5, 0.45), push=0.03, theme=FOREST, ground_class="FTG",
                  callback={"of": "episode 1 / act 1 geranium", "why": "Dalton's own flower returns as the question this act ends on; it is the one flower of the story"})
shapes(w2).append({"d": rect(1560, 380, 260, 260, 18), "atSec": round(word("sky", 238.5) - w2["start"], 2), "sec": 0.5, "fill": "#8EC5EA"})
cue("SFX-026", word("sky", 238.5), -26.0)

# ================================================================ W3 · BLUE? (242.52-244.78): act 1's engraved geranium, the question held
w3 = A.shot(B(96), "W3_question", "EngravingPlate", {"scene": "geranium", "caption": False, "labels": False, "startSec": -6}, uses=["VIS-078", "VIS-080"], themeId=ROSE,
            shotType="MEC", shotTypeWhy="the engraved geranium from act 1, held as the question", clean=True,
            callback={"of": "act 1 geranium plate", "why": "the drawn flower of act 1 holds the question for the next act: the same flower, still unanswered"})

# ---------------------------------------------------------------- joins: hard cuts; one dissolve (E2), one designed turn (the book), one colour flood (W2)
A.finish({"E2_lab": ("dissolve", False, {"durSec": 1.2}), "L_book": ("push", True, {"focus": [960, 540]}), "W2_geranium": ("dissolve", False, {"durSec": 1.0})}, len(ROWS), ACT_END)
audio = A.audio()
music = [{"id": "MUS-023", "at": 0.0, "until": ACT_END, "shots": "A-W3", "underVoiceDb": "pocket"},
         {"id": "MUS-010", "at": word("not", 144.5) - 0.3, "shots": "O", "note": "the act's turn: 'Not red. Green.'"}]
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act04", "themeId": GRAPHITE,
       "lift": {"id": "LOK-038", "mode": "soft on the near-black, full on photos, warm on Rose Clay pages"},
       "note": "Act 4 of WCL-E02 'The speck'. Gate 1 approved 7 Dec 2026; narration NAR-013 04_page (Sam's takes, assembled at Gate 1).",
       "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_page.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2) if ACT_END > VOICE_SEC else 0.0, "fadeOutSec": 0.03},
       "music": music, "audio": audio, "beats": A.shots}
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(A.shots), "shots,", sum(len(x["beats"]) for x in A.shots), "beats,", A.shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
