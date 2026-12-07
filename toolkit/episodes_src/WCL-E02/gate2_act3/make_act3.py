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
B, word, credit, pquote, cue = A.B, A.word, A.credit, A.pquote, A.cue
# Sam, 7 Dec 2026: "Use serif." One face for the whole episode (look system, project styles/E02_LOOK_SYSTEM_2026-12-07.md):
# every caption in the headline serif, as acts 1-2 (was the Archivo sans from the 6 Dec Gate 2 notes).
say = lambda d, text, at, x, y, size=52, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", **o})
SAFFRON = "#F2B233"
# a person's name: the name device (CHANNEL_GRAMMAR person row; devices-check) as Search Party's "/ Name" strip, in the
# episode's headline serif (Label deviceStyle "slash"); acts 1-2 set names as plain saffron serif and lack the device (pre-existing)
def name(d, text, at, until=None):
    A.name_chip(d, text, None, at, look="period", **({"until": until} if until else {})); A.ov(d)["labels"][-1]["deviceStyle"] = "slash"; A.ov(d)["labels"][-1]["size"] = 56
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
LIGHT3 = ("SRC-158", SRC + "made_flat_lights_three.mp4")   # flat diagram circles on the charcoal (Sam, 7 Dec 2026: "Yes"); was SRC-141 glows on a wall
LIGHTY = ("SRC-142", SRC + "made_light_yellow_wall.mp4")
LIGHTM = ("SRC-159", SRC + "made_flat_lights_match.mp4")   # flat circles: red+green overlap vs one yellow; was SRC-143 glows
DISC = ("SRC-144", SRC + "made_disc_spin_desk.mp4")
SURROUND = ("SRC-145", SRC + "made_surround_cards.mp4")
CONES = ("SRC-146", SRC + "made_cone_curves_graph_paper.mp4")
IRIS = ("SRC-153", SRC + "eye_iris_macro_mattming_ccby.jpg", [3840, 2078])   # real macro photo, CC BY 2.0 Matt Ming (blind panel 6 Dec 2026: fewer engravings)
CHART = ("SRC-154", SRC + "colour_chart_setpaper_kouji_ccby.jpg", [3840, 2880])   # a real paper colour chart, CC BY 2.0 kouji OOTA
READ580 = ("SRC-155", SRC + "made_cone_curves_read580.png", [1920, 1080])   # the cone curves read at 580 nm (made from CVRL data)
PRISM = ("SRC-156", SRC + "prism_light_on_wall_aligatorigiganti_cc0_graded.jpg", [1920, 1848])   # a real prism spectrum on a wall, CC0; white-balanced on the plaster (colour-family run, 6 Dec 2026)
SPECT = ("SRC-147", SRC + "made_solar_spectrum_wall.png", [1920, 1080])   # the spectrum cast on the light plates' wall (Gate 2 6 Dec 2026)
EYESEC = ("SRC-148", SRC + "foedisch1875_eye_section_wellcome.jpg", [1749, 2400])
RETINA = ("SRC-149", SRC + "foedisch1875_retina_structure_wellcome.jpg", [2400, 1909])
EMOJI = SRC + "twemoji_flat_2026/"   # flat Twemoji (SRC-157, CC BY 4.0), was Noto's shaded set: the same-topic panel named the glossy 3D emoji (Sam, 7 Dec 2026: point 2)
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
name(a, "Thomas Young", A0 + 0.2)   # the episode's name device (acts 1-2), 7 Dec 2026
cue("SFX-026", A0 + 0.2, -26.0)

# ================================================================ B · YOUR YELLOW (6.71-17.64): three real emoji on a phone screen, one yellow forms from them
Y_AT = word("yellow", 6.5)
BAN, NOTE_, WARN_ = Y_AT, word("sticky", 9.0), word("warning")   # Gate 3 7 Dec 2026: the banana lands on "yellow" (0.75 s after the cut), not on "banana" 2.3 s in, so the ground is never empty
KEEP_AT = word("keep", 13.0)
objs = []
for k_, (f_, at_, x_) in enumerate([("emoji_u1f34c.png", BAN, 370), ("emoji_u1f4d2.png", NOTE_, 960), ("emoji_u26a0.png", WARN_, 1550)]):
    objs.append({"srcId": "SRC-157", "file": EMOJI + f_, "size": emoji_size(f_), "at": [x_, 540], "w": 740,   # Gate 3 7 Dec 2026: kept at 740 (Gate 2 look); at 520 each emoji is a 13% card, under the channels' 26% floor (overlay-check) "rot": [-3, 2, -2][k_], "atSec": None,
                 "enter": {"kind": "setDown", "from": "top", "sec": 0.7}, "shape": "solid", "illustrative": False})
# the emoji are stickers on the same kind of wall the lights later fall on (reference pairs: the channels never set objects on a grid field)
b = A.objects_on_black(B(4, 5, 6, 7), "B_yellow", objs, uses=["SRC-157", "VIS-017", "VIS-020"], themeId=GRAPHITE,
                       ground={"kind": "photo", "srcId": "SRC-160", "file": SRC + "made_ground_nearblack.png", "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.0},   # neutral near-black, as Vox Color names (Sam, 7 Dec 2026)
                       groundClass="BLK", groundClassWhy="the emoji big on near-black (Phil Edwards, 90s, 8:34; blind panel 6 Dec 2026: the grey wall read as ours)",
                       shotType="OBJ", shotTypeWhy="three real emoji set down on a phone screen, one at a time (Phil Edwards, Street View, 0:04; Howtown objects)")
for o_, at_ in zip(b["props"]["objects"], [BAN, NOTE_, WARN_]):
    o_["atSec"] = round(at_ - b["start"], 2)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
# soft pops are 2.6 s apart (SOUND.md): the middle object lands 1.3 s after the first, so it takes the card slide
cue("SFX-026", BAN + 0.62, -26.0); cue("SFX-006", NOTE_ + 0.62, -20.0); cue("SFX-026", WARN_ + 0.62, -26.0)   # Gate 3 7 Dec 2026: every sticker landing keeps its sound (rule R); slide at -20 (it measured -28.4 at -24)

# ================================================================ D · WHAT YOUNG WAS UP AGAINST (17.64-23.78): Werner's plate of yellows on a paper desk, three names lit
D_COLS = [180, 1800]
WN = {"sulphur": [335, 905, 182, 130], "primrose": [335, 1175, 182, 130], "gamboge": [335, 1995, 182, 130]}   # Gate 3 7 Dec 2026: w 215 -> 182, the band stopped short of the swatch cell
d = A.page_full(B(8, 9), "D_werner", WERN["y"][0], WERN["y"][1], WSIZE, D_COLS, [(0, 1150)],
                highlights=[(WN["sulphur"], word("every")), (WN["gamboge"], word("every") + 0.6)],
                spot=([300, 880, 1420, 1330], word("every") - 0.3, 0.45), ground=DESK, themeId=ROSE, groundInTheme=True,
                shotTypeWhy="Werner's own plate of yellows fills the frame on a paper desk, three names lit (Phil Edwards plate; Howtown lit phrase)")
d["props"]["markColor"] = HL
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-016", d["start"] + 0.1, -20.0, file="public/sfx/kit/tactile/paper_move.wav")   # Gate 3 7 Dec 2026: a different paper sound for the page arriving, so the card slide does not repeat 6.8 s after B (sound pass V)

# ================================================================ E · ONE TINY SPOT (23.78-27.26): one Werner plate pushed in until a single swatch fills the view, ringed
E_AT = word("one", 24.0)
e = A.photo_full(B(10), "E_spot", *IRIS, "FTM", "a real macro photograph of an eye, pushed in on the pupil: the one spot (PolyMatter, New Car, 0:46: the real thing full frame)", zoom=1.25, focus=(0.4, 0.48), push=0.03, theme=FOREST, ground_class="FTG")
cue("SFX-026", E_AT, -26.0)

# ================================================================ F · A DETECTOR FOR EVERY COLOUR (27.26-37.46): the real 1875 lithograph of the retina's layers, pushed in on the receptor layer
F0 = word("detector", 27.0)
f = A.photo_full(B(11, 12, 13, 14), "F_detectors", *CHART, "OBJ", "a real paper colour chart on its own desk, the chips the line names ringed in turn (Phil Edwards, Street View, 0:04: the object itself; Vox, History Can't Hide, 3:06: one ring)", zoom=1.83, focus=(0.612, 0.267), push=0.03, theme=FOREST, ground_class="PAPER", groundClassWhy="the chart lying on its own desk, the sheet filling the frame (Phil Edwards, Street View, 0:04)")
A.pen(f, "ring", [1522, 614], word("for", 30.0), r=150, ry=135, offSec=round(word("orange") - 0.1 - f["start"], 2))
A.pen(f, "ring", [262, 411], word("orange"), r=150, ry=135, offSec=round(word("teal") - 0.1 - f["start"], 2))
A.pen(f, "ring", [735, 719], word("teal"), r=150, ry=135, offSec=round(word("lot", 33.0) - f["start"], 2))
cue("SFX-026", word("detector", 27.0), -26.0)

# ================================================================ G1 · JUST THREE, THE ROOM (37.46-41.78): the Royal Institution print as a ground, Young's name
G1_ = A.photo_full(B(15, 16, 17), "G1_room", *RIPRINT, "FTA", "an archival print of the room where Young lectured, full frame (Phil Edwards, 90s, 15:57; Howtown ground)", zoom=1.0, focus=(0.5, 0.5), theme=ROSE,
                   ground_class="FTG", callback={"of": "act 2 Y1_three", "why": "the story returns to the very room where Young said three; act 2 only set his idea over its ceiling, here the room is the ground under his name"})
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
say(G1_, "Just three.", word("retina", 41.0), 960, 850, size=84, align="center")   # Gate 3 7 Dec 2026: lands on "retina" so it reads 1.3 s before the cut (was 0.7 s on "just")   # sentence case, larger (Vox; Sam 6 Dec 2026 late)
cue("SFX-026", word("young", 37.0), -26.0)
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
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-006", h["start"] + 0.1, -20.0)

# ================================================================ I · CHECK IT (51.44-57.48): the three lights held on the wall, one line
I_ = A.footage_full(B(21, 22), "I_check", LIGHT3[0], LIGHT3[1], clip_start=1.5, theme=GRAPHITE, push=0.0, shotType="MEC", groundClass="BLK",
                     groundClassWhy="the episode's one made-graphic ground (LOK-009 charcoal #2F2D2C, a near-black panel by the same measure that puts Howtown Dog vision's #282028 and Vox Color names' #181818 grounds there; 7 Dec 2026), as Howtown, Dog vision, draws colour on one dark ground",
                     why="three flat circles of red, green and violet light pop in and slide into the additive overlap while the line asks for proof (Howtown, Dog vision, about 0:55-2:20: flat colour on dark)")
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-026", word("everything", 51.0), -26.0)

# ================================================================ J · YOUR YELLOW (57.48-60.78): red and green light add to the yellow on the wall (made plate, SRC-142)
J = A.footage_full(B(23), "J_yellow", *DISC, clip_start=0.9, theme=GRAPHITE, push=0.02, shotType="MEC", groundClass="BLK", groundClassWhy="the spinning disc on the act's neutral near-black graphic ground (Vox Color names; 7 Dec 2026)",
                   why="a red and green disc spun up on a desk until its colours blend to yellow, the move into the macro (made plate, frames averaged in linear light; Phil Edwards, 90s, 15:57)")
cue("SFX-024", J["end"] - 0.6, -24.0)

# ================================================================ K · UNDER A MAGNIFIER (60.78-75.79): the real red, green and blue sub-pixels full frame
K = A.footage_full(B(24, 25, 26, 27, 28, 29), "K_pixels", *MIXKIT, clip_start=0.0, rate=0.6, theme=FOREST, shade={"side": "bottom", "amount": 0.4, "reach": 0.4}, push=0.03,
                   why="the real red, green and blue dots of a screen under a magnifier, full frame (Vox macro; PolyMatter, New Car, 0:46)")
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
A.mark(K, "path", [0, 0], word("yellow", 74.0) + 0.45, d="M 640 750 L 1280 700", width=10, color=SIGNAL, pen=True)
cue("SFX-020", K["start"] - 0.2, -22.0)
cue("SFX-005", word("yellow", 74.0) + 0.5, -22.0)

# ================================================================ L · RED PLUS GREEN (75.79-80.50): the same page of p. 440, the sentence read on
L_COLS = [330, 1960]
L = A.page_full(B(30, 31), "L_yellow", *P440, L_COLS, [(0, 1745)], ground=DESK, themeId=ROSE, groundInTheme=True,
                highlights=[([771, 1760, 612, 55], word("red", 76.0))], spot=([575, 1738, 830, 75], word("red", 76.0) - 0.3, 0.5),   # Gate 3 picture review 7 Dec 2026: the highlight now covers "consisting of red and green" whole, the bracket clears "yellow," (measured on the scan)
                callback={"of": "H_mind", "why": "the page that names red, green and violet also says in one line that yellow is red plus green: the very same page, read on"},
                shotTypeWhy="the same p. 440, a different crop, the sentence read on (Howtown lit phrase)")
L["props"]["markColor"] = HL
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
A.pquote(L, [(150, 150, [("“yellow,", word("plus", 77.5)), ("consisting", word("plus", 77.5)), ("of", word("plus", 77.5)), ("red", word("plus", 77.5), True), ("and", word("plus", 77.5)), ("green”", word("plus", 77.5), True)])],
         "YOUNG · 1807 · P. 440", (150, 260), size=72, ink=CREAM, mark=SAFFRON) if False else None
cue("SFX-006", L["start"] + 0.1, -20.0)

# ================================================================ M · IDENTICAL (80.50-91.67): two lit pools on a wall, one made of red and green light, one a single yellow (made plate, SRC-143)
M = A.footage_plate(B(32, 33, 34, 35), "M_identical", LIGHTM[0], LIGHTM[1], clip_start=0.0, theme=GRAPHITE, push=0.0, shotType="MEC", groundClass="BLK",
                    groundClassWhy="the episode's one made-graphic ground (LOK-009 charcoal #2F2D2C, a near-black panel by the same measure that puts Howtown Dog vision's #282028 and Vox Color names' #181818 grounds there; 7 Dec 2026)",
                    shotTypeWhy="red and green circles overlapped into yellow beside one yellow circle of the same value, then the sides swap (Vox side by side; flat colour as Howtown, Dog vision)")
M_AT = word("get", 80.0)
say(M, "Red + green light", M_AT + 0.4, 640, 870, size=56, align="center", until=word("identical", 85.0) - 0.2)
say(M, "Pure yellow light", M_AT + 0.75, 1280, 870, size=56, align="center", until=word("identical", 85.0) - 0.2)   # Gate 3 7 Dec 2026: it ended before it began ("pure" comes after "identical"); now staggered 0.35 s after its pair
say(M, "Identical.", word("identical", 85.0), 960, 850, size=84, align="center")
cue("SFX-026", M_AT + 0.2, -26.0)

# ================================================================ N · THE ONE DIFFERENCE (91.67-98.84): Maxwell's 1860 Plate I, the prisms lifted
N_COLS = [0, 2205]
N = A.photo_full(B(36, 37, 38), "N_maxwell", *PRISM, "FTM", "a real prism's spectrum on a wall, full frame: what a prism does that the eye cannot (Search Party / PolyMatter: the real thing full frame)", zoom=1.0, focus=(0.5, 0.5), theme=ROSE, push=0.03,
                 ground_class="FTG")
cue("SFX-026", N["start"] + 0.3, -26.0)

# ================================================================ O · NOT A LABEL (98.84-103.85): the real 1875 eye in section, two lines
O = A.photo_stage(B(39, 40), "O_label", *EYESEC[:2], EYESEC[2], "a real 1875 colour lithograph of the eye in section, full frame (Phil Edwards, 90s, 15:57)", zoom=1.0, focus=(0.5, 0.66), push=0.03, theme=ROSE, shotType="MEC", groundClass="FTG", groundClassWhy="the shot's own real picture, full frame", shotTypeWhy="the eye drawn in section on a real 1875 lithograph, two lines over it (Vox eye diagram)")

# ================================================================ P · TODAY WE KNOW (103.85-110.52): the real figure of cones
P_COLS = [0, 2250]
P_ = A.photo_full(B(41, 42, 43), "P_cones", *SABESAN, "FTM", "the real figure of a normal eye's cone mosaic, full frame (Howtown figure; PolyMatter, New Car, 0:46)", zoom=1.55, focus=(0.28, 0.72), theme=FOREST, push=0.03,
                  ground_class="FTG")
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-026", P_["start"] + 0.3, -26.0)

# ================================================================ Q1-3 · THE CONES (110.52-132.33): names, then the spectrum, then the curves (data, graphite, one ground held)
Q2 = A.photo_stage(B(44, 45, 46, 47), "Q2_waves", *SPECT[:2], SPECT[2], "a solar spectrum cast by a prism on the cracked wall with its dark Fraunhofer lines, long waves to short, full frame (made plate; PolyMatter diagram)", zoom=1.0, focus=(0.5, 0.5), push=0.02, theme=GRAPHITE, shotType="DAT", groundClass="FTG", groundClassWhy="the shot's own picture, full frame", shotTypeWhy="the rainbow as a spectrum, long waves to short (PolyMatter diagram)")
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
# the plate runs 390 nm (left, violet) to 700 nm (right, red): long waves sit under the red, short under the violet (the first build had them the wrong way round)
say(Q2, "Long waves", word("longer"), 1620, 870, size=60, align="right")   # Gate 3 7 Dec 2026: held to the cut with "Short waves" (it was up 0.38 s)
say(Q2, "Short waves", word("shorter"), 300, 870, size=60)
Q3 = A.footage_plate(B(48, 49, 50, 51), "Q3_curves", CONES[0], CONES[1], clip_start=0.0, rate=0.9, theme=GRAPHITE, push=0.0, shotType="DAT", groundClass="BLK", groundClassWhy="the episode's one made-graphic ground (LOK-009 charcoal #2F2D2C, a near-black panel by the same measure that puts Howtown Dog vision's #282028 and Vox Color names' #181818 grounds there; 7 Dec 2026): data on a grid field is 27% of the channels' chart frames (CHANNEL_GRAMMAR table F); Howtown Dog vision and Vox Color names hold one dark ground for their colour graphics",
                     shotTypeWhy="the three cone curves drawn in turn from the real Stockman and Sharpe table on a dark chart (made plate; PolyMatter chart)")
say(Q3, "S", Q3["start"] + 8.6, 456, 130, size=64, align="center", ink="#5A82FF")
say(Q3, "M", Q3["start"] + 6.25, 880, 130, size=64, align="center", ink="#3CD26E")
say(Q3, "L", Q3["start"] + 2.97, 1100, 130, size=64, align="center", ink="#FF5446")

# ================================================================ S · THREE NUMBERS (132.33-148.68): the whole trick, one spot of the real retina lithograph
S_ = A.photo_full(B(52, 53, 54, 55, 56, 57, 58), "S_numbers", *READ580, "DAT", "the same three cone curves read at one wavelength (580 nm): where the line crosses each curve is one of the three numbers (PolyMatter held build: one chart, the number lands on it)", zoom=1.0, focus=(0.5, 0.5), push=0.02, theme=GRAPHITE,
                 ground_class="BLK", groundClassWhy="the episode's one made-graphic ground, charcoal with a faint grid, held from Q3 as Vox holds charcoal for every graphic (Color names, about 1:00-2:00; look system 7 Dec 2026)", callback={"of": "Q3_curves", "why": "the curves the viewer just met, now read at one light: only these curves give the three numbers"})
say(S_, "0.97", word("l", 141.0), 1430, 220, size=84, ink="#FF604E")   # numbers 5-16% of frame height (PolyMatter, College, 0:02), stacked in the clear top right, each in its curve's colour; each label lands as its curve reaches its peak (Q3)
say(S_, "0.65", word("m", 142.0), 1430, 340, size=84, ink="#46D678")
say(S_, "0.00", word("s", 143.0), 1430, 460, size=84, ink="#628CFF")
cue("SFX-005", word("numbers", 137.0) + 0.55, -22.0)   # Gate 3 7 Dec 2026: in the pause after "three numbers." (sound pass W)
A.mark(S_, "ring", [1104, 840], word("lands", 135.0), r=90, ry=60, pen=True, offSec=round(word("three", 138.0) - S_["start"], 2))   # Gate 3 stillness 7 Dec 2026 (132.3-139.4 held): the pen rings the one light on the axis (580 nm) on "lands on one spot"
S_["hitSec"] = round(word("numbers", 137.0) + 0.55 - S_["start"], 2)   # Gate 3 hit-check 7 Dec 2026: the chart pops 1 -> 1.05 -> 1 on the thump (Episode HitPop)

# ================================================================ T · YOUNG DID IT WITH DISCS (148.68-156.78): Plate XXIX's spinning discs, two centuries earlier
T_ = A.photo_full(B(59, 60, 61), "T_discs", *P29, "FTA", "Young's own Plate XXIX full frame, pushed to the spinning-disc figures (Phil Edwards, 90s, 15:57)", zoom=1.6, focus=(0.5, 0.78), theme=ROSE, push=0.03,
                  ground_class="FTG", callback={"of": "H_mind", "why": "the same Plate XXIX the viewer saw him read, now pushed to the spinning-disc figures on it: only this plate shows his own disc test"})
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-026", T_["start"] + 0.3, -26.0)

# ================================================================ U · ONE HONEST FOOTNOTE (156.78-170.84): one grey square on an orange card and on a blue card (made plate, SRC-145)
U = A.footage_plate(B(62, 63, 64, 65, 66), "U_footnote", SURROUND[0], SURROUND[1], clip_start=0.0, rate=0.85, theme=GRAPHITE, push=0.0, shotType="DAT", groundClass="BLK", groundClassWhy="the two cards on the act's neutral near-black graphic ground (Vox Color names; 7 Dec 2026)",
                    shotTypeWhy="one identical grey square in a warm and a cool surround, true grey values (made plate; Vox)")
A.mark(U, "ring", [542, 541], word("around", 161.0), r=150, pen=True, offSec=round(word("end", 166.0) - U["start"], 2))   # Gate 3 stillness 7 Dec 2026: the red pen rings the square in its warm surround on "what's around it" (Johnny Harris pen on the material), held through the bridge, leaves on "end"
A.mark(U, "ring", [1368, 541], word("one", 167.0), r=150, pen=True, offSec=round(U["end"] - 0.35 - U["start"], 2))   # Gate 3 stillness 7 Dec 2026 (164.8-169.9 held; exits do not count as a change): the pen rings the cool-surround square on "for one spot", so each square has had its look

# ================================================================ V · YOUR PHONE'S YELLOW (170.84-184.15): the real screen sub-pixels again, its yellow is red and green dots
SUBYEL = ("SRC-151", SRC + "made_subpixel_yellow_screen.mp4")
V = A.footage_full(B(67, 68, 69, 70, 71), "V_phone", *SUBYEL, clip_start=0.0, theme=FOREST, shade={"side": "bottom", "amount": 0.55, "reach": 0.4}, push=0.02,
                   why="a phone screen under a macro lens, made in linear light: white is all three sub-pixels; in the yellow patch the blue ones go dark (physically correct simulation; replaces the Unsplash macro, which may not repeat: stock never repeats, plan-check 6 Dec 2026)")
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
cue("SFX-026", word("look", 171.0) + 0.62, -26.0)
A.mark(V, "ring", [970, 560], word("yellow", 172.5), r=430, ry=330, pen=True, offSec=round(word("land", 176.0) - V["start"], 2))   # Gate 3 stillness 7 Dec 2026: the pen rings the yellow patch as it is named; leaves on "land"
say(V, "0.97 · 0.65 · 0.00", word("numbers", 177.0), 1560, 860, size=72, align="right", until=word("nicely", 182.0))   # the same three numbers as S (580 nm, fact-checked there) on "three numbers"; one line, so at most two things on top (overlay-check)

# ================================================================ W · BACK TO DALTON (184.15-199.95): Dalton's mezzotint card over its blur; one of his three circles fades
W_ = A.shot(B(72, 73, 74, 75, 76, 77), "W_dalton", "KineticLine", {"lines": [], "align": "left"}, uses=["VIS-020", "VIS-060", "SRC-004", "SRC-100", "VIS-012"], themeId=ROSE, groundInTheme=True, shotType="PER",
            shotTypeWhy="the man himself as a card over his own blurred print (Search Party badge; Phil Edwards portrait)", clean=True, groundClass="FTG", groundClassWhy="his print blurred behind the card",
            ground={"kind": "photo", "srcId": "SRC-004", "file": DALTON[1], "size": DALTON[2], "zoom": 2.0, "focus": [0.5, 0.3], "push": 0.02},
            callback={"of": "act 1 F1_dalton", "why": "the question returns to the man himself; only his own print says whose eyes the speck came from"})
A.ov(W_)["stickers"] = [{"srcId": "SRC-004", "file": DALTON[1], "size": DALTON[2], "at": [560, 540], "w": 860, "atSec": 0.1, "tilt": 1.0, "edge": 6}]
name(W_, "John Dalton", word("dalton", 184.0) + 0.1, until=word("not", 192.0) - 0.15)
shW = A.ov(W_).setdefault("shapes", [])
for k_, (cx_, col_) in enumerate([(1240, RED), (1440, GREEN), (1640, BLUE)]):   # clear of the card (Sam, Gate 2 6 Dec 2026: "Red dot is also coming on Dalton's photo"; card-overlap-check)
    shW.append({"d": circ(cx_, 640, 80), "atSec": round(word("three", 186.5) - W_["start"] + 0.25 * k_, 2), "sec": 0.5, "fill": col_, "untilSec": round(word("never") + 1.0 - W_["start"], 2) if k_ == 1 else None})
for s_ in shW:
    if s_.get("untilSec") is None:
        s_.pop("untilSec", None)
pass  # blind panel 6 Dec 2026 (24/24 found): words plain and rare, as the channels (28% of frames carry text, 1% boxed)
say(W_, "TWO?", word("two", 197.0), 1200, 860, size=120, align="center") if False else None
cue("SFX-024", W_["start"] + 0.2, -24.0)
cue("SFX-005", word("never") + 0.85, -22.0)   # Gate 3 7 Dec 2026: in the pause after "there." and on the green dot leaving (never + 1.0), not on the word (sound pass W)
W_["hitSec"] = round(word("never") + 0.85 - W_["start"], 2)   # Gate 3 hit-check 7 Dec 2026: the stage pops as the green dot leaves
shW.append({"d": circ(1440, 640, 80), "atSec": round(word("if", 194.0) - W_["start"], 2), "sec": 0.6, "stroke": CREAM, "width": 4})   # the empty place where his missing cone would be, an outline only (plan a3-35: "empties to a dashed outline")
A.mark(W_, "path", [0, 0], word("what", 197.0), d="M 1240 740 Q 1440 840 1640 740", width=8, color=SIGNAL, pen=True, drawSec=2.0, offSec=round(W_["end"] - 0.35 - W_["start"], 2))   # "a world built from only two": the pen joins the two that are left, under the gap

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
# print-contrast copies of the pale scans (scripts/assets/grade_scan.py; colour gate, Gate 2 6 Dec 2026), same SRC ids
GRADED = {"E_spot", "F_detectors", "G1_room", "L_yellow", "N_maxwell", "S_numbers", "T_discs"}
SCANS = ("werner1821_greens_getty_ia", "foedisch1875_retina_structure_wellcome", "royalinstitution_rowlandson_pugin1809_met744854",
         "young1807_v1_p440_ia", "maxwell1860_philtrans_plate1_ia", "young1807_v1_plate29_ia")
def _grade(o):
    if isinstance(o, dict):
        return {k: (v.replace(".jpg", "_graded.jpg") if k == "file" and isinstance(v, str) and any(SRC + n + ".jpg" == v for n in SCANS) else _grade(v)) for k, v in o.items()}
    return [_grade(v) for v in o] if isinstance(o, list) else o
act["beats"] = [_grade(b_) if b_["id"] in GRADED else b_ for b_ in act["beats"]]
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(A.shots), "shots,", sum(len(x["beats"]) for x in A.shots), "beats,", A.shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
