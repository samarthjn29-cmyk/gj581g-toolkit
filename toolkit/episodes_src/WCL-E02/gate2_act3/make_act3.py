"""WCL-E02 act 3 'Three numbers', Gate 2 act file (src/episodes/ep02-act03.json), from the approved Gate 1 beat sheet
(gate1_act3/act3_rows.json, 79 beats, 0-204.12 s; Sam approved Gate 1 on 6 Dec 2026) and the Director's plan
(director/ep02-act03_plan.md). Built only from the six-channel kit (episodes_src/kit/six_channel_kit.py).
Sam's narration NAR-012 03_numbers.mp3 (204.1 s); word times: voice/03_numbers_words.json.
Carried from Gate 1: yellows are screen-made in M (said "to a typical eye"); emoji stickers allowed (SRC-140);
limit raises SRC-136 5 / SRC-140 4. Honesty tags are dropped (yardstick-check, 6 Dec): TODAY / ILLUSTRATION are not on screen.
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act3/make_act3.py [OUT.json]"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import (Act, SRC, CREAM, INKD, SAFFRON, SIGNAL, ROSE, FOREST, INK_PANEL, INK_HELD as _INK_HELD, CREAM_SHEET,
                             FOREST_CARD as _FOREST_CARD, PAPER_TEX_L)
GRUNGE = {"file": "public/assets/textures/texturelabs/Texturelabs_Grunge_352M.jpg", "strength": 0.3, "blend": "overlay"}
# held data grounds with real material: a gridded near-black sheet and a grunge-textured forest card (CHANNEL_GRAMMAR: data on a gridded colour field)
INK_HELD = lambda at=(1000, 440): {**_INK_HELD(at), "tex": GRUNGE, "grain": 0.08, "grid": {"step": 24, "opacity": 0.24, "major": 4}}
FOREST_CARD = lambda at: {**_FOREST_CARD(at), "light": {"at": list(at), "size": 1100, "strength": 0.3}, "tex": GRUNGE, "grain": 0.08, "grid": {"step": 24, "opacity": 0.24, "major": 4}}

G1 = os.path.join(HERE, "..", "gate1_act3")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act03.json")
GRAPHITE, CREAMT = "LOK-009", "LOK-033"
W_NEW = json.load(open(os.path.join(HERE, "..", "voice", "03_numbers_words.json")))
ROWS = [[r[0], "3", r[2], r[3]] for r in json.load(open(os.path.join(G1, "act3_rows.json")))]
A = Act(ROWS, W_NEW, "E02-A3")
B, word, say, credit, pquote, cue = A.B, A.word, A.say, A.credit, A.pquote, A.cue
A.reserved = {}
ACT_END = max(v[1] for v in A.BEAT.values())
VOICE_SEC = 204.10
RED, GREEN, VIOLET, BLUE, YELLOW = "#E5432B", "#3E9A45", "#7A4FD0", "#2B5FD0", "#F2D21B"
DESK = {"kind": "paper", "tone": "dark", "stock": "desk", "light": {"at": [960, 540], "size": 1150, "strength": 0.3}, "grain": 0.05}
HL = "rgba(255,196,0,0.4)"
rect = lambda x, y, w, h, rr=14: f"M {x + rr} {y} H {x + w - rr} Q {x + w} {y} {x + w} {y + rr} V {y + h - rr} Q {x + w} {y + h} {x + w - rr} {y + h} H {x + rr} Q {x} {y + h} {x} {y + h - rr} V {y + rr} Q {x} {y} {x + rr} {y} Z"
circ = lambda cx, cy, r_: f"M {cx - r_} {cy} A {r_} {r_} 0 1 0 {cx + r_} {cy} A {r_} {r_} 0 1 0 {cx - r_} {cy} Z"

# ---------------------------------------------------------------- sources (all Active)
SUBPX = SRC + "screen_subpixels_maltsev_unsplash.jpg"
YOUNG_P = ("SRC-100", SRC + "young_thomson1840_lawrence_wellcome.jpg", [1600, 2214])
WERN = {"y": ("SRC-131", SRC + "werner1821_yellows_getty_ia.jpg"), "b": ("SRC-132", SRC + "werner1821_blues_getty_ia.jpg"),
        "g": ("SRC-133", SRC + "werner1821_greens_getty_ia.jpg"), "r": ("SRC-134", SRC + "werner1821_reds_getty_ia.jpg")}
WSIZE = [2725, 4426]
RIPRINT = ("SRC-108", SRC + "royalinstitution_rowlandson_pugin1809_met744854.jpg", [3211, 2737])
P29 = ("SRC-136", SRC + "young1807_v1_plate29_ia.jpg", [2340, 3086])
P440 = ("SRC-135", SRC + "young1807_v1_p440_ia.jpg", [2248, 3080])
MAXP1 = ("SRC-137", SRC + "maxwell1860_philtrans_plate1_ia.jpg", [2205, 3200])
SABESAN = ("SRC-139", SRC + "sabesan2015_plosone_fig2_conemosaics.jpg", [2250, 1537])
MIXKIT = ("SRC-017", SRC + "rgb_pixels_mixkit258.mp4")
DALTON = ("SRC-004", SRC + "dalton_turner1834.jpg", [996, 1230])
EMOJI = SRC + "noto_emoji_2026/"
NOTO = {"banana": ("emoji_u1f34c.png", "banana"), "note": ("emoji_u1f4d2.png", "note"), "warn": ("emoji_u26a0.png", "warn")}

def emoji_size(f):
    from PIL import Image
    return list(Image.open(os.path.join(HERE, "..", "..", "..", "library", EMOJI, f)).size)

# ================================================================ A · THE PROBLEM (0.00-6.71): act 2's last frame (sub-pixels), then Young's stipple portrait
A0 = word("young")
a = A.shot(B(1, 2, 3), "A_problem", "LayerStage", lambda r: {"worlds": [
    {"atSec": -2.5, "srcId": "SRC-087", "file": SUBPX, "size": [2560, 2560], "kind": "image", "zoom": 1.0, "focus": [0.5, 0.5], "light": "none",
     "why": "act 2's last frame, held for an instant: the screen the viewer is looking at"},
    {"atSec": r(A0) - 0.1, "srcId": "SRC-100", "file": YOUNG_P[1], "size": YOUNG_P[2], "kind": "image", "zoom": 1.5, "focus": [0.5, 0.3], "light": "none", "change": "dissolve", "sec": 0.8,
     "blur": 4, "dim": 0.3, "why": "the man himself: the world changes from a screen today to 1802 (a change of world, one slow dissolve)"}],
    "camera": {"pan": 0, "push": 0.02}, "startSec": -2.5}, uses=["VIS-059", "MOT-016", "SRC-087", "SRC-100", "VIS-060"], themeId=FOREST, groundInTheme=True, clean=True,
    shotType="PER", shotTypeWhy="Young's own stipple portrait as a card over its blur (Phil Edwards, 90s, 8:54; Search Party portrait badge)", groundClass="FTG",
    groundClassWhy="the portrait's own blurred picture behind the card",
    ground={"kind": "photo", "srcId": "SRC-100", "file": YOUNG_P[1], "size": YOUNG_P[2], "zoom": 1.9, "focus": [0.5, 0.3], "push": 0.02},
    join="ep02-act02:ZB_screen",
    callback={"of": "act 2 W_young / ZA_irony", "why": "the same man, new problem: Young's own portrait is the one picture that says whose problem this is"})
A.ov(a)["stickers"] = [{"srcId": "SRC-100", "file": YOUNG_P[1], "size": YOUNG_P[2], "at": [1330, 540], "w": 640, "atSec": round(A0 - a["start"], 2), "tilt": 1.5, "crop": [150, 150, 1300, 1800]}]
A.name_chip(a, "THOMAS YOUNG", None, A0 + 0.2, look="period")
A.date_stamp(a, "1802", A0 + 0.5, look="period")
cue("SFX-026", A0 + 0.2, -26.0)

# ================================================================ B · YOUR YELLOW (6.71-17.64): three real emoji on a phone screen, one yellow forms from them
Y_AT = word("yellow", 6.5)
BAN, NOTE_, WARN_ = word("banana"), word("sticky", 9.0), word("warning")
KEEP_AT = word("keep", 13.0)
objs = []
for k_, (f_, at_, x_) in enumerate([("emoji_u1f34c.png", BAN, 600), ("emoji_u1f4d2.png", NOTE_, 960), ("emoji_u26a0.png", WARN_, 1320)]):
    objs.append({"srcId": "SRC-140", "file": EMOJI + f_, "size": emoji_size(f_), "at": [x_, 540], "w": 300, "rot": [-3, 2, -2][k_], "atSec": None,
                 "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False})
b = A.objects_on_black(B(4, 5, 6, 7), "B_yellow", objs, uses=["SRC-140", "VIS-017", "VIS-020"], ground=FOREST_CARD([960, 460]), themeId=FOREST, groundInTheme=True,
                       shotType="OBJ", shotTypeWhy="three real emoji set down on a phone screen, one at a time (Phil Edwards, Street View, 0:04; Howtown objects)")
for o_, at_ in zip(b["props"]["objects"], [BAN, NOTE_, WARN_]):
    o_["atSec"] = round(at_ - b["start"], 2)
sh_ = A.ov(b).setdefault("shapes", [])
sh_.append({"d": rect(300, 150, 1320, 780, 60), "atSec": 0.1, "sec": 1.0, "stroke": "#CFE6D6", "width": 5})  # the phone screen
sh_.append({"d": rect(1500, 190, 90, 90, 14), "atSec": round(KEEP_AT - b["start"] - 0.5, 2), "sec": 0.6, "fill": YELLOW})  # the one flat yellow, in the screen's corner
say(b, "YELLOW", Y_AT, 960, 840, size=72, align="center", until=word("banana") + 0.6)
say(b, "KEEP THAT YELLOW", KEEP_AT, 960, 860, size=84, align="center")
# soft pops are 2.6 s apart (SOUND.md): the middle object lands 1.3 s after the first, so it takes the card slide
cue("SFX-026", BAN + 0.62, -26.0); cue("SFX-006", NOTE_ + 0.62, -24.0); cue("SFX-026", WARN_ + 0.62, -26.0)

# ================================================================ D · WHAT YOUNG WAS UP AGAINST (17.64-23.78): Werner's plate of yellows on a paper desk, three names lit
D_COLS = [180, 1800]
WN = {"sulphur": [335, 905, 215, 130], "primrose": [335, 1175, 215, 130], "gamboge": [335, 1995, 215, 130]}
d = A.page_full(B(8, 9), "D_werner", WERN["y"][0], WERN["y"][1], WSIZE, D_COLS, [(0, 1150)],
                highlights=[(WN["sulphur"], word("every")), (WN["primrose"], word("every") + 0.45), (WN["gamboge"], word("every") + 0.9)],
                spot=([300, 880, 1420, 1330], word("every") - 0.3, 0.45), ground=DESK, themeId=ROSE, groundInTheme=True,
                shotTypeWhy="Werner's own plate of yellows fills the frame on a paper desk, three names lit (Phil Edwards plate; Howtown lit phrase)")
d["props"]["markColor"] = HL
A.date_stamp(d, "1821", word("countless"), look="period")
A.credit(d, "WERNER · NOMENCLATURE OF COLOURS", d["start"] + 0.4, 1800, 1000, align="right", ink=INKD)
cue("SFX-006", d["start"] + 0.1, -24.0)

# ================================================================ E · ONE TINY SPOT (23.78-27.26): the four Werner plates held 2x2, one tiny swatch marked
E_AT = word("one", 24.0)
e = A.words_on_black(B(10), "E_spot", ground=INK_HELD((960, 520)), shotType="DOC",
                     why="the four plates held as one collage, each page whole (Johnny Harris collage)", uses=["SRC-131", "SRC-132", "SRC-133", "SRC-134", "VIS-060"])
CR = [215, 640, 1320, 1560]
pos = {"y": (700, 300), "b": (1220, 300), "g": (700, 820), "r": (1220, 820)}
A.ov(e)["stickers"] = [{"srcId": WERN[k_][0], "file": WERN[k_][1], "size": WSIZE, "at": list(pos[k_]), "w": 440, "atSec": round(0.1 + 0.65 * i_, 2), "tilt": 0, "edge": 4, "crop": CR}
                       for i_, k_ in enumerate("ybgr")]
A.pen(e, "ring", [700 - 100, 300 - 150], E_AT, r=46, ry=36)
say(e, "ONE TINY SPOT", E_AT + 0.1, 1480, 560, size=64, until=e["end"] - 0.4)
cue("SFX-026", E_AT, -26.0)

# ================================================================ F · A DETECTOR FOR EVERY COLOUR (27.26-37.46): a row of detectors becomes a field of hundreds (drawn diagram)
F0 = word("detector", 27.0)
f = A.shot(B(11, 12, 13, 14), "F_detectors", "ScaleField", lambda r: {"phases": [
    {"atSec": -1, "total": 12, "cols": 12, "lit": 3, "litAtSec": r(word("yellow", 30.0)), "seed": 3},
    {"atSec": r(word("lot", 33.0)) - 0.4, "total": 600, "cols": 40, "lit": 600, "litAtSec": r(word("lot", 33.0)), "seed": 5}],
    "lines": [], "source": "ONE DETECTOR FOR EVERY COLOUR", "startSec": -1}, uses=["VIS-024"], ground=INK_HELD((960, 520)), shotType="MEC",
    shotTypeWhy="a diagram held and built in steps: a few detectors, then the crowd (PolyMatter diagram)", clean=True)
say(f, "YELLOW", word("yellow", 30.0), 380, 820, size=64, ink=YELLOW)
say(f, "ORANGE", word("orange"), 760, 820, size=64, ink="#F08A24")
say(f, "TEAL", word("teal"), 1140, 820, size=64, ink="#2FB6A8")
say(f, "A LOT", word("lot", 33.0) + 0.1, 1500, 820, size=64)
cue("SFX-026", word("detector", 27.0), -26.0)

# ================================================================ G1 · JUST THREE, THE ROOM (37.46-41.78): the Royal Institution print as a ground, Young's name
G1_ = A.photo_full(B(15, 16), "G1_room", *RIPRINT, "FTA", "an archival print of the room where Young lectured, full frame (Phil Edwards, 90s, 15:57; Howtown ground)", zoom=1.0, focus=(0.5, 0.5), theme=ROSE,
                   ground_class="FTG", callback={"of": "act 2 Y1_three", "why": "the story returns to the very room where Young said three; act 2 only set his idea over its ceiling, here the room is the ground under his name"})
A.name_chip(G1_, "THOMAS YOUNG", None, word("young", 37.0), look="period")
A.credit(G1_, "THE ROYAL INSTITUTION · LONDON · 1809", G1_["start"] + 0.5, 1800, 1000, align="right")
cue("SFX-026", word("young", 37.0), -26.0)

# ================================================================ G2 · JUST THREE (41.78-43.98): three plain dots on a Rose field
G2 = A.shot(B(17), "G2_three", "KineticLine", {"lines": [], "align": "left"}, uses=["VIS-020", "VIS-060"], themeId=ROSE, groundInTheme=True, ground=FOREST_CARD([960, 540]), shotType="CRD",
            shotTypeWhy="a card of words with three marks, the act's idea at a glance (Vox kinetic line)", clean=True)
for k_, (cx_, col_) in enumerate([(640, RED), (960, GREEN), (1280, VIOLET)]):
    A.ov(G2).setdefault("shapes", []).append({"d": circ(cx_, 360, 90), "atSec": round(0.2 + 0.25 * k_, 2), "sec": 0.5, "fill": col_, "glow": True})
say(G2, "JUST THREE", word("just", 41.0), 960, 700, size=130, align="center")
cue("SFX-026", word("just", 41.0), -26.0)

# ================================================================ H · HE CHANGED HIS MIND (43.98-51.44): Young's Plate XXIX, then his p. 440, then the triangle
H_COLS = [0, 2340]
h = A.page_full(B(18, 19, 20), "H_mind", *P29, H_COLS, [(0, 1150)], ground=DESK, themeId=ROSE, groundInTheme=True,
                shotTypeWhy="Young's own Plate XXIX fills the frame on a paper desk; his p. 440 and Fig. 427 lift as cards (Phil Edwards plate data; Howtown lit phrase)")
A.need(h, "SRC-135", "VIS-060")
T440 = word("green", 46.0)
A.ov(h)["stickers"] = [{"srcId": "SRC-135", "file": P440[1], "size": P440[2], "at": [960, 540], "w": 800, "atSec": round(word("later", 46.0) - h["start"], 2), "tilt": 0.8, "crop": [260, 1560, 1760, 640],
                        "untilSec": round(word("changed") - 0.2 - h["start"], 2),
                        "highlights": [{"box": [800, 120, 600, 66], "atSec": round(T440 - h["start"], 2)}]},
                       {"srcId": "SRC-136", "file": P29[1], "size": P29[2], "at": [960, 540], "w": 900, "atSec": round(word("changed") - h["start"], 2), "tilt": -0.5, "crop": [150, 1300, 2040, 1500], "edge": 4}]
sh2 = A.ov(h).setdefault("shapes", [])
for k_, c_ in enumerate([RED, "#E8C21B", BLUE]):
    sh2.append({"d": rect(120 + 130 * k_, 880, 110, 70, 10), "atSec": round(word("red", 44.0) - h["start"] + 0.25 * k_, 2), "sec": 0.5, "fill": c_, "untilSec": round(word("later", 46.0) - h["start"] - 0.1, 2)})
for k_, c_ in enumerate([RED, GREEN, VIOLET]):
    sh2.append({"d": rect(120 + 130 * k_, 880, 110, 70, 10), "atSec": round(word("changed") - h["start"] + 0.2 * k_, 2), "sec": 0.5, "fill": c_})
A.date_stamp(h, "1802", word("red", 44.0), until=word("later", 46.0) - 0.1, look="period")
A.date_stamp(h, "1807", word("later", 46.0), look="period")
cue("SFX-006", h["start"] + 0.1, -24.0)

# ================================================================ I · CHECK IT (51.44-57.48): three swatches hold, one line
I_ = A.shot(B(21, 22), "I_check", "SwatchRows", lambda r: {"columns": ["RED", "GREEN", "VIOLET"], "startSec": -1, "rows": [
    {"atSec": -1, "cells": [{"color": RED, "atSec": -1, "fillSec": -1}, {"color": GREEN, "atSec": -1, "fillSec": -1}, {"color": VIOLET, "atSec": -1, "fillSec": -1}]}]},
    uses=["VIS-017", "VIS-020"], themeId=FOREST, groundInTheme=True, ground=FOREST_CARD([960, 420]), shotType="TXT", shotTypeWhy="Young's three swatches held while the line asks for proof (Vox kinetic line)", clean=True)
say(I_, "THREE FOR EVERYTHING", word("everything", 51.0), 960, 220, size=96, align="center", until=word("check", 54.0) - 0.3)
say(I_, "CHECK IT", word("check", 54.0), 960, 220, size=120, align="center")
cue("SFX-026", word("everything", 51.0), -26.0)

# ================================================================ J · YOUR YELLOW (57.48-60.78): the yellow swatch from B returns and grows
J = A.shot(B(23), "J_yellow", "KineticLine", {"lines": [], "align": "left"}, uses=["VIS-020"], themeId=FOREST, groundInTheme=True, ground=FOREST_CARD([960, 540]), shotType="CRD",
           shotTypeWhy="one yellow swatch growing to fill the frame, the move into the macro (PolyMatter)", clean=True,
           callback={"of": "B_yellow", "why": "the yellow the viewer was told to keep in mind returns: only that swatch is the payoff"})
REM = word("remember")
A.ov(J)["shapes"] = [{"d": rect(1500, 190, 90, 90, 14), "atSec": 0.0, "sec": 0.3, "fill": YELLOW},
                     {"d": rect(0, 0, 1920, 1080, 0), "atSec": round(REM - J["start"] + 0.2, 2), "sec": 2.0, "fill": YELLOW}]
say(J, "YOUR YELLOW", word("yellow", 58.0), 960, 700, size=120, align="center", ink=INKD, halo=False)
cue("SFX-024", J["end"] - 0.6, -24.0)

# ================================================================ K · UNDER A MAGNIFIER (60.78-75.79): the real red, green and blue sub-pixels full frame
K = A.footage_full(B(24, 25, 26, 27, 28, 29), "K_pixels", *MIXKIT, clip_start=0.0, rate=0.6, theme=FOREST, shade={"side": "bottom", "amount": 0.4, "reach": 0.4}, push=0.03,
                   why="the real red, green and blue dots of a screen under a magnifier, full frame (Vox macro; PolyMatter, New Car, 0:46)")
for k_, (w_, col_, x_) in enumerate([("red", RED, 560), ("green", GREEN, 960), ("blue", BLUE, 1360)]):
    t_ = word(w_, 71.0)
    A.pen(K, "ring", [x_, 540], t_, r=70, ry=70, color=col_)
say(K, "RED", word("red", 71.0), 560, 760, size=72, until=word("green", 71.0) - 0.15, ink=CREAM)
say(K, "GREEN", word("green", 71.0), 960, 760, size=72, until=word("blue", 72.0) - 0.15, ink=CREAM)
say(K, "BLUE", word("blue", 72.0), 1360, 760, size=72, until=word("one", 74.0) - 0.2, ink=CREAM)
say(K, "YELLOW", word("yellow", 74.0), 960, 760, size=100, align="center", ink=YELLOW)
A.mark(K, "path", [0, 0], word("yellow", 74.0) + 0.45, d="M 640 750 L 1280 700", width=10, color=SIGNAL, pen=True)
cue("SFX-020", K["start"] - 0.2, -22.0)
cue("SFX-005", word("yellow", 74.0) + 0.5, -22.0)

# ================================================================ L · RED PLUS GREEN (75.79-80.50): the same page of p. 440, the sentence read on
L_COLS = [330, 1960]
L = A.page_full(B(30, 31), "L_yellow", *P440, L_COLS, [(0, 1745)], ground=DESK, themeId=ROSE, groundInTheme=True,
                highlights=[([707, 1748, 644, 55], word("red", 76.0))], spot=([700, 1740, 700, 70], word("red", 76.0) - 0.3, 0.5),
                callback={"of": "H_mind", "why": "the page that names red, green and violet also says in one line that yellow is red plus green: the very same page, read on"},
                shotTypeWhy="the same p. 440, a different crop, the sentence read on (Howtown lit phrase)")
L["props"]["markColor"] = HL
A.date_stamp(L, "1807", word("red", 76.0), look="period")
A.pquote(L, [(150, 150, [("“yellow,", word("plus", 77.5)), ("consisting", word("plus", 77.5)), ("of", word("plus", 77.5)), ("red", word("plus", 77.5), True), ("and", word("plus", 77.5)), ("green”", word("plus", 77.5), True)])],
         "YOUNG · 1807 · P. 440", (150, 260), size=72, ink=CREAM, mark=SAFFRON) if False else None
cue("SFX-006", L["start"] + 0.1, -24.0)

# ================================================================ M · IDENTICAL (80.50-91.67): two squares, one made of red and green light, one a single band of yellow
M = A.shot(B(32, 33, 34, 35), "M_identical", "SpectrumStrip", lambda r: {"fromNm": 540, "toNm": 640, "startSec": -1, "title": "", "markers": []}, uses=["VIS-014", "VIS-008"], themeId=FOREST, groundInTheme=True,
           ground=FOREST_CARD([960, 460]), shotType="DAT", shotTypeWhy="two squares side by side on a held layout, the pair that match (Vox side by side)", clean=True)
M_AT = word("get", 80.0)
shM = A.ov(M).setdefault("shapes", [])
shM.append({"d": rect(300, 260, 520, 520, 24), "atSec": round(M_AT - M["start"] + 0.2, 2), "sec": 0.6, "fill": RED})
shM.append({"d": rect(300 + 260, 260, 260, 520, 0), "atSec": round(M_AT - M["start"] + 0.5, 2), "sec": 0.6, "fill": GREEN})
shM.append({"d": rect(1100, 260, 520, 520, 24), "atSec": round(word("pure", 83.0) - M["start"], 2), "sec": 0.6, "fill": "#F6D81D"})
say(M, "RED + GREEN LIGHT", M_AT + 0.4, 560, 850, size=52, align="center", until=word("identical", 85.0) - 0.2)
say(M, "PURE YELLOW LIGHT", word("pure", 83.0) + 0.2, 1360, 850, size=52, align="center", until=word("identical", 85.0) - 0.2)
say(M, "IDENTICAL", word("identical", 85.0), 960, 940, size=100, align="center")
cue("SFX-026", M_AT + 0.2, -26.0)

# ================================================================ N · THE ONE DIFFERENCE (91.67-98.84): Maxwell's 1860 Plate I, the prisms lifted
N_COLS = [0, 2205]
N = A.photo_full(B(36, 37, 38), "N_maxwell", *MAXP1, "FTA", "Maxwell's own Plate I full frame, the prisms and the box (Phil Edwards, 90s, 15:57; Howtown)", zoom=1.0, focus=(0.5, 0.45), theme=ROSE, push=0.03,
                 ground_class="FTG")
A.name_chip(N, "JAMES CLERK MAXWELL", None, word("maxwell"), look="period")
A.date_stamp(N, "1860", word("maxwell") + 0.3, look="period")
cue("SFX-026", N["start"] + 0.3, -26.0)

# ================================================================ O · NOT A LABEL (98.84-103.85): the eye from the side, two lines
O = A.shot(B(39, 40), "O_label", "EyeDiagram", lambda r: {"mode": "section", "startSec": -1, "labels": []}, uses=["VIS-019", "VIS-020"], ground=INK_HELD((960, 520)), shotType="MEC",
           shotTypeWhy="the eye drawn from the side, the line over it (Vox)", clean=True)
say(O, "CHEAPER · CLEVERER", word("cheaper"), 960, 900, size=84, align="center")

# ================================================================ P · TODAY WE KNOW (103.85-110.52): the real figure of cones
P_COLS = [0, 2250]
P_ = A.photo_full(B(41, 42, 43), "P_cones", *SABESAN, "FTM", "the real figure of a normal eye's cone mosaic, full frame (Howtown figure; PolyMatter, New Car, 0:46)", zoom=1.55, focus=(0.28, 0.72), theme=FOREST, push=0.03,
                  ground_class="FTG")
A.name_chip(P_, "SABESAN ET AL. · PLOS ONE · 2015", None, P_["start"] + 0.4, look="modern")
say(P_, "CONES", word("cones"), 1500, 900, size=72, align="center")
cue("SFX-026", P_["start"] + 0.3, -26.0)

# ================================================================ Q1-3 · THE CONES (110.52-132.33): names, then the spectrum, then the curves (data, graphite, one ground held)
Q1 = A.shot(B(44), "Q1_names", "ConeTrio", {"preset": "normal", "startSec": -1}, uses=["VIS-012"], ground=INK_HELD((960, 520)), shotType="DAT",
            shotTypeWhy="three round lights, the three kinds of cone (PolyMatter diagram)", clean=True)
say(Q1, "NAMED BY THE LIGHT", word("named"), 960, 180, size=80, align="center")
Q2 = A.shot(B(45, 46, 47), "Q2_waves", "SpectrumStrip", lambda r: {"fromNm": 390, "toNm": 700, "startSec": -1, "title": "", "markers": []}, uses=["VIS-014"], ground=INK_HELD((960, 520)), shotType="DAT",
            shotTypeWhy="the rainbow as a strip, long waves to short (PolyMatter diagram)", clean=True)
say(Q2, "LONG", word("longer"), 300, 720, size=64, until=word("shorter") - 0.2)
say(Q2, "SHORT", word("shorter"), 1500, 720, size=64, align="right")
Q3 = A.shot(B(48, 49, 50, 51), "Q3_curves", "ConeCurveChart", {"title": "", "startSec": -1}, uses=["VIS-013", "SRC-028"], ground=INK_HELD((960, 520)), shotType="DAT",
            shotTypeWhy="the three cone curves drawn in turn, each a broad overlapping band (PolyMatter chart)", clean=True)
say(Q3, "L · M · S", word("l"), 960, 1000, size=60, align="center", until=word("nicknames") - 0.3)
say(Q3, "NICKNAMES", word("nicknames"), 960, 1000, size=72, align="center")

# ================================================================ S · THREE NUMBERS (132.33-148.68): the whole trick, one spot of retina boiled down
S_ = A.shot(B(52, 53, 54, 55, 56, 57, 58), "S_numbers", "MechanismStage", lambda r: {"runs": [{"atSec": r(word("whatever", 135.0)), "inputs": [{"color": "#E8B020", "wavelength": 78}], "fire": [0.97, 0.65, 0.0], "result": "#F2D21B", "resultLabel": ""}],
            "runSec": 6.0, "title": "ONE SPOT OF RETINA", "startSec": -1}, uses=["VIS-074", "SRC-028"], ground=INK_HELD((960, 520)), shotType="MEC",
            shotTypeWhy="one drawn stage held while the light comes in and three numbers appear (PolyMatter held build)", clean=True)
say(S_, "THE WHOLE TRICK", word("trick"), 960, 90, size=72, align="center", until=word("three", 137.0) - 0.3)
say(S_, "0.97 · 0.65 · 0.00", word("numbers", 137.0), 1170, 830, size=72, align="center")
credit(S_, "STOCKMAN & SHARPE 2000 · 2° CONE FUNDAMENTALS", word("numbers", 137.0) + 0.3, 1800, 1030)
cue("SFX-005", word("numbers", 137.0) + 0.1, -22.0)

# ================================================================ T · YOUNG DID IT WITH DISCS (148.68-156.78): Plate XXIX's spinning discs, two centuries earlier
T_ = A.photo_full(B(59, 60, 61), "T_discs", *P29, "FTA", "Young's own Plate XXIX full frame, pushed to the spinning-disc figures (Phil Edwards, 90s, 15:57)", zoom=1.6, focus=(0.5, 0.78), theme=ROSE, push=0.03,
                  ground_class="FTG", callback={"of": "H_mind", "why": "the same Plate XXIX the viewer saw him read, now pushed to the spinning-disc figures on it: only this plate shows his own disc test"})
A.name_chip(T_, "YOUNG · 1807 · PLATE XXIX", None, T_["start"] + 0.4, look="period")
cue("SFX-026", T_["start"] + 0.3, -26.0)

# ================================================================ U · ONE HONEST FOOTNOTE (156.78-170.84): one grey square in two surrounds
U = A.shot(B(62, 63, 64, 65, 66), "U_footnote", "KineticLine", {"lines": [], "align": "left"}, uses=["VIS-020", "VIS-008"], ground={**CREAM_SHEET, "tex": {"file": "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", "strength": 0.3, "blend": "multiply"}, "grain": 0.08, "grid": {"step": 24, "opacity": 0.2, "major": 5}}, shotType="DAT",
           shotTypeWhy="one grey square in a warm and a cool surround (Vox)", clean=True)
shU = A.ov(U).setdefault("shapes", [])
shU.append({"d": rect(300, 260, 500, 500, 20), "atSec": round(word("around", 160.0) - U["start"], 2), "sec": 0.6, "fill": "#D8B888"})
shU.append({"d": rect(1120, 260, 500, 500, 20), "atSec": round(word("around", 160.0) - U["start"] + 0.2, 2), "sec": 0.6, "fill": "#A9C4D8"})
shU.append({"d": rect(450, 410, 200, 200, 8), "atSec": round(word("around", 160.0) - U["start"] + 0.5, 2), "sec": 0.5, "fill": "#8A8A8A"})
shU.append({"d": rect(1270, 410, 200, 200, 8), "atSec": round(word("around", 160.0) - U["start"] + 0.7, 2), "sec": 0.5, "fill": "#8A8A8A"})
say(U, "ONE HONEST FOOTNOTE", word("footnote"), 960, 900, size=76, align="center", ink=INKD, halo=False)

# ================================================================ V · YOUR PHONE'S YELLOW (170.84-184.15): the phone's layout again, its yellow split into red and green
objsV = [{"srcId": "SRC-140", "file": EMOJI + "emoji_u1f34c.png", "size": emoji_size("emoji_u1f34c.png"), "at": [700, 540], "w": 360, "rot": -3, "atSec": None, "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid"}]
V = A.objects_on_black(B(67, 68, 69, 70, 71), "V_phone", objsV, uses=["SRC-140", "VIS-017"], ground=FOREST_CARD([960, 460]), themeId=FOREST, groundInTheme=True, shotType="OBJ",
                       shotTypeWhy="the phone layout again, its yellow splitting into red and green (Phil Edwards objects)",
                       callback={"of": "B_yellow", "why": "the same banana and yellow the viewer was told to keep in mind: this is its payoff"})
V["props"]["objects"][0]["atSec"] = round(word("look", 171.0) - V["start"], 2)
shV = A.ov(V).setdefault("shapes", [])
shV.append({"d": rect(300, 150, 1320, 780, 60), "atSec": 0.1, "sec": 1.0, "stroke": "#CFE6D6", "width": 5})
shV.append({"d": rect(1150, 330, 180, 360, 14), "atSec": round(word("red", 174.0) - V["start"], 2), "sec": 0.6, "fill": RED})
shV.append({"d": rect(1350, 330, 180, 360, 14), "atSec": round(word("red", 174.0) - V["start"] + 0.3, 2), "sec": 0.6, "fill": GREEN})
say(V, "LOOK AT YOUR SCREEN", word("look", 171.0), 960, 830, size=80, align="center", until=word("red", 174.0) - 0.3)
say(V, "NICELY DONE, PHONE", word("nicely"), 960, 830, size=80, align="center")
cue("SFX-026", word("look", 171.0) + 0.62, -26.0)

# ================================================================ W · BACK TO DALTON (184.15-199.95): Dalton's mezzotint card over its blur; one of his three circles fades
W_ = A.shot(B(72, 73, 74, 75, 76, 77), "W_dalton", "KineticLine", {"lines": [], "align": "left"}, uses=["VIS-020", "VIS-060", "SRC-004", "SRC-100", "VIS-012"], themeId=ROSE, groundInTheme=True, shotType="PER",
            shotTypeWhy="the man himself as a card over his own blurred print (Search Party badge; Phil Edwards portrait)", clean=True, groundClass="FTG", groundClassWhy="his print blurred behind the card",
            ground={"kind": "photo", "srcId": "SRC-004", "file": DALTON[1], "size": DALTON[2], "zoom": 2.0, "focus": [0.5, 0.3], "push": 0.02},
            callback={"of": "act 1 F1_dalton", "why": "the question returns to the man himself; only his own print says whose eyes the speck came from"})
A.ov(W_)["stickers"] = [{"srcId": "SRC-004", "file": DALTON[1], "size": DALTON[2], "at": [560, 540], "w": 600, "atSec": 0.1, "tilt": 1.0, "edge": 6},
                        {"srcId": "SRC-100", "file": YOUNG_P[1], "size": YOUNG_P[2], "at": [1500, 250], "w": 220, "atSec": round(word("not", 192.0) - W_["start"], 2), "badge": True, "crop": [250, 150, 1100, 1100]}]
A.name_chip(W_, "JOHN DALTON · 1834", None, word("dalton", 184.0) + 0.1, look="period")
shW = A.ov(W_).setdefault("shapes", [])
for k_, (cx_, col_) in enumerate([(1020, RED), (1260, GREEN), (1500, BLUE)]):
    shW.append({"d": circ(cx_, 640, 80), "atSec": round(word("three", 186.5) - W_["start"] + 0.25 * k_, 2), "sec": 0.5, "fill": col_, "untilSec": round(word("never") + 1.0 - W_["start"], 2) if k_ == 1 else None})
for s_ in shW:
    if s_.get("untilSec") is None:
        s_.pop("untilSec", None)
say(W_, "NOT YOUNG'S PICK", word("not", 192.0), 1500, 420, size=48, align="center")
say(W_, "TWO?", word("two", 197.0), 1200, 860, size=120, align="center") if False else None
cue("SFX-024", W_["start"] + 0.2, -24.0)
cue("SFX-005", word("never") + 0.1, -22.0)

# ================================================================ X · THE SPECK (199.95-204.12): act 1's speck plate in graphite; its last frame is act 4's first
X = A.shot(B(78, 79), "X_speck", "EngravingPlate", {"scene": "speck", "caption": False, "labels": False, "startSec": -1}, uses=["VIS-078", "VIS-079"], themeId=GRAPHITE, shotType="MEC",
           shotTypeWhy="the speck plate, one slow push (Howtown)", clean=True,
           callback={"of": "act 1 G_blue", "why": "the speck is the one thing Dalton left behind: it is the answer the question asks about"})

# ---------------------------------------------------------------- joins: hard cuts; three dissolves; two designed turns
A.finish({"D_werner": ("dissolve", False, {"durSec": 1.2}), "P_cones": ("dissolve", False, {"durSec": 1.2}),
          "K_pixels": ("dive", True, {"focus": [960, 540], "r0": 40}), "W_dalton": ("match", True)}, len(ROWS), ACT_END)
audio = A.audio()
music = [{"id": "MUS-022", "at": 0.0, "until": ACT_END, "shots": "A-X", "underVoiceDb": "pocket", "note": "extended to 204.12 s with scripts/extend-bed.py"},
         {"id": "MUS-011", "at": word("closer", 60.0), "shots": "K", "note": "filter sweep into the macro"}]
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act03", "themeId": ROSE,
       "lift": {"id": "LOK-038", "mode": "warm on Rose Clay, full on plates, soft on Forest"},
       "note": "Act 3 of WCL-E02 'Three numbers'. Gate 1 approved 6 Dec 2026; narration NAR-012 03_numbers.",
       "voice": {"id": "NAR-012", "file": "public/episodes/wcl-e02/03_numbers.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2), "fadeOutSec": 0.03},
       "music": music, "audio": audio, "beats": A.shots}
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(A.shots), "shots,", sum(len(x["beats"]) for x in A.shots), "beats,", A.shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
