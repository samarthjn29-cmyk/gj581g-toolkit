"""WCL-E02 act 1 'The opened eye', made afresh (v6, 4 Dec 2026; Sam: "Make act 1"). The test of the first-attempt
system (WORKFLOW_GUARDS "First-attempt quality"): built only from the six-channel kit (episodes_src/kit/six_channel_kit.py,
recipes lifted from act 2's approved generator), so every shot copies its CHANNEL_GRAMMAR type before any still is made.

Kept from the approved act: Gate 1 beat sheet (gate1_act1/act1_rows.json, 81 beats, 0-200.60 s), Sam's narration NAR-008
(01_fragments_paced160, 198.06 s + 2.54 s music tail), the bed MUS-020, the on-screen fact-check (gate1_act1/
gate1_act1_onscreen_factcheck.md): only words it passed are set (DALTON · 1798 for "little more than a shade...",
"perfectly pellucid", "1844–1995", the Hunt result in plain words with no quote marks, its fallback ruling 1).
Changed (the 3 Dec gap review of v4: clutter, grounds, colour): no running head, no stamps, chips, plate captions or
blurred-print cards; pictures full frame; words plain at reading size, at most 2 things on top; hard cuts, one dissolve
(1995 -> 1844), one turn card; the last frame is act 2's first frame (A_shelf: the four cards on Forest, held at 1.02,
the TODAY · NOT THE 1995 LAB line), drawn from the same V_CARDS.
Sources: only Active rows. Not used any more: SRC-083/084/085 (Mixkit): SRC-084's own page reads "Mixkit Restricted
License ... personal use only" (checked 4 Dec 2026), so the old Mixkit lab clips are out until each is re-checked.
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act1/make_act1.py [OUT.json]"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import (Act, SRC, CREAM, INKD, SAFFRON, SIGNAL, ROSE, FOREST, GB, P, tm_xy, INK_PANEL, INK_HELD,
                             FOREST_CARD, CREAM_SHEET, PAPER_TEX_L)

G1 = os.path.join(HERE, "..", "gate1_act1")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act01.json")
# Sam re-recorded act 1 on 6 Dec 2026 (01_fragments_v2.mp3, used as recorded, NAR-010): beats re-cut on the new words
# (gate1_act1/cut_beats.py -> act1_cuts.json); the shot list below keeps its old beat numbers and time hints, mapped
# through T (old paced take -> new take, matched word by word; kit/retime.py).
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from retime import build
W_OLD = json.load(open(os.path.join(HERE, "..", "voice", "01_fragments_paced160_words.json")))
W_NEW = json.load(open(os.path.join(HERE, "..", "voice", "01_fragments_v2_words.json")))
T = build(W_OLD, W_NEW)
ROWS = [[b[0], "1", b[1], b[2]] for b in json.load(open(os.path.join(G1, "act1_cuts.json")))]
A = Act(ROWS, W_NEW, "E02-A1")
A.retake(json.load(open(os.path.join(G1, "act1_rows_paced160.json"))), T)
B, word, say, credit, pquote, cue = A.B, A.word, A.say, A.credit, A.pquote, A.cue
A.reserved = {}  # (ObjectEntrance and KineticLine are no longer carriers)
ACT_END = max(v[1] for v in A.BEAT.values())
VOICE_SEC = 191.22  # 01_fragments_v2.mp3 length (last word ends 191.02)
SKY, RED = "#86B5E8", "#E5432B"  # Dalton's reported colours (1798), data colours

def photo_xy(size, zoom, focus, pt):
    """screen px of picture point `pt` on a full-frame photo ground (Ground.tsx cover), before the 2% push"""
    s = max(1920 / size[0], 1080 / size[1]) * zoom
    w, h = size[0] * s, size[1] * s
    left = min(0, max(1920 - w, 960 - focus[0] * w)); top = min(0, max(1080 - h, 540 - focus[1] * h))
    return [round(left + pt[0] * s), round(top + pt[1] * s)]

def page_xy(cols, y_at, pt):
    """screen px of page point `pt` under PageStage (cols fill 1920 px; page y `y_at` at screen 540)"""
    k = 1920 / (cols[1] - cols[0])
    return [round((pt[0] - cols[0]) * k), round(540 + (pt[1] - y_at) * k)]

# ---------------------------------------------------------------- sources (all Active in the registry)
TWEEZERS = ("SRC-080", SRC + "lab_tweezers_petri_nci_unsplash.jpg", [2560, 1668])
RICE = ("SRC-086", SRC + "rice_white_closeup_alchapar_unsplash.jpg", [2400, 1802])
EYES = ("SRC-048", SRC + "eyes_kimbarovsky.jpg", [4096, 2730])
DALTON = ("SRC-004", SRC + "dalton_turner1834.jpg", [996, 1230])
YOUNG = ("SRC-068", SRC + "young1807_v2_p315.jpg", [2262, 3074])
HOOPER = ("SRC-076", SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", [2338, 3050])
PRISM = ("SRC-043", SRC + "prism_evies.jpg", [1920, 1282])
LIBRARY = ("SRC-055", SRC + "manchestercentrallibrary_pexels12163709.mp4")
PLAN1794 = ("SRC-009", SRC + "manchester_plan_1794.jpg", [1920, 1280])
GER_C = ("SRC-072", SRC + "geranium_cockley_unsplash.jpg", [2600, 1733])
GER_S = ("SRC-013", SRC + "geranium_stang.jpg", [1920, 1280])
DALTON42 = ("SRC-077", SRC + "dalton_stephenson1842_litphil_wellcome.jpg", [1250, 1950])
HENRY25 = ("SRC-007", SRC + "henry1854_p25.jpg", [2288, 4010])
WGLASS = ("SRC-079", SRC + "watchglass_lab_nested_navpreet_ccbysa.jpg", [1084, 1123])
WATCH = {"srcId": "SRC-075", "file": SRC + "pocketwatch_roskell1820_met199408_cutout.png", "size": [1007, 1371]}
HENRY202 = ("SRC-067", SRC + "henry1854_p202.jpg", [1600, 2804])
# Sam 4 Dec ("Flatten map texture"): the clean base without the satellite-like grain; a faint coastal rise kept
GB_FLAT = dict(GB, relief=dict(GB["relief"], grain=0.0, height=6, octaves=2))
# fresh clips, one use each in the episode (hunt of 4 Dec 2026, Pexels License): no picture here appears in act 2
MANC = ("SRC-120", SRC + "manchester_aerial_pexels10883708.mp4")
PIPETTE = ("SRC-121", SRC + "lab_pipette_hand_pexels8863360.mp4")
LED = ("SRC-123", SRC + "led_matrix_closeup_pexels36305575.mp4")
ROBOT = ("SRC-124", SRC + "machine_pipetting_vials_pexels8940765.mp4")
TRAY = ("SRC-125", SRC + "tubes_tray_pexels8940760.mp4")
JARS = ("SRC-126", SRC + "preserved_jars_pexels10643350.mp4")  # Sam 4 Dec (Gate 2): kept; tighter crops on the lids went soft and sparse and still showed labels, so the caption changed instead
PHONE = ("SRC-127", SRC + "phone_screen_hands_pexels6611950.mp4")
GER_V = ("SRC-128", SRC + "pink_geranium_pexels29703775.mp4")
# act 2's first frame (make_act2.py V_CARDS): drawn identically here so the join is exact
V_CARDS = [  # Sam 4 Dec ("Scale up both"): cards 640 px tall (was 500), centred on the frame, overlapping a little like a desk spread
    {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [310, 540], "w": 518, "rot": -1},
    {"srcId": "SRC-076", "file": SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", "size": [2338, 3050], "at": [712, 540], "w": 491, "rot": 1},
    {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804], "at": [1040, 540], "w": 365, "rot": -1},
    {"srcId": "SRC-082", "file": SRC + "lab_pipetting_robot_nci_unsplash.jpg", "size": [2560, 1707], "at": [1492, 540], "w": 740, "rot": 1}]
EYE_PLATE = lambda r, wash_in, wash_out=None: {"scene": "eye", "caption": False, "inkOnly": True, "labels": False, "startSec": -1,
    "paper": {"stain": 0.12, "edge": 0.3, "light": {"at": [990, 520], "size": 1000, "strength": 0.15}},
    "washes": {"coats": {"inSec": -1}, "lens": {"inSec": -1},
               "vitreous": {"inSec": wash_in, "color": "prussian", "opacity": 0.8, **({"outSec": wash_out} if wash_out is not None else {})}}}
# the beat-sheet column W reads these per shot; the Director's reference pair for each shot is in director/ep02-act01_plan_v6.md

# ================================================================ A1 · 1995, LONDON AND CAMBRIDGE (0.00-5.26): the clean map (map; Search Party, Olympics, 0:40)
LON, CAM = P(GB, "london"), P(GB, "cambridge")
A_CAM = {"center": [round((LON[0] + CAM[0]) / 2 - 40, 1), round((LON[1] + CAM[1]) / 2 + 30, 1)], "zoom": 2.0}
A_WIDE = {"center": [1500, 1720], "zoom": 0.95}  # Sam 6 Dec ("Can we improve the map in the first frame?"): open on Britain whole, so the place reads, then push in
a1 = A.map_shot(B(1, 2, 3), "A1_map", [{"atSec": -1, **A_WIDE}, {"atSec": word("team") - 0.1, **A_CAM, "sec": 1.8}], base=GB_FLAT, themeId=FOREST, groundInTheme=True, pins=[
    {"at": LON, "atSec": word("london"), "accent": True, "drop": True},
    {"at": CAM, "atSec": word("cambridge"), "accent": True, "drop": True},
    A.flat([LON[0] + 80, LON[1] + 2], "London", word("london") + 0.1, px=78),
    A.flat([CAM[0] + 112, CAM[1] + 2], "Cambridge", word("cambridge") + 0.1, px=78)])
say(a1, "1995", 0.05, 120, 110, size=120, until=word("among") - 0.9)  # leaves before the names land (overlay band); Designer 6 Dec: 0.15 s earlier so the names get 2.5 s
say(a1, "David Hunt, John Mollon", word("among") - 0.35, 120, 860, size=72, lines=["and their team"])  # Sam 6 Dec: in earlier, held about 3.8 s (was 1 s)
cue("SFX-026", word("london"), -26.0)
cue("SFX-026", word("david"), -26.0)

# ================================================================ A2 · THE SPECK (5.26-9.62): tweezers over a dish today, the speck ringed (modern photo; PolyMatter, New Car, 0:46)
A2_Z, A2_F = 1.25, (0.42, 0.62)
a2 = A.photo_full(B(4), "A2_speck", *TWEEZERS, "FTM", "a present-day lab photo full frame (tweezers over a dish), the speck ringed once (PolyMatter, New Car, 9:50: one marker on the thing)",
                  zoom=A2_Z, focus=A2_F, theme=FOREST)
A.pen(a2, "ring", [1010, 300], word("speck") - 0.05, r=190, ry=95)  # Designer 6 Dec: on "speck" (the re-time had it on "publishes", 0.85 s early)
#  # on "dried tissue" (A1 now holds the names to 7.48, Sam 6 Dec); on the specks under the tweezers (checked on the 7.88 s still)
credit(a2, "TODAY · NOT THE 1995 LAB")

# ================================================================ B1 · A MILLIMETRE (9.62-14.64): the speck drawn to scale on real rice (object on its tabletop; Phil Edwards, Street View, 0:04)
B_Z = 1.3
b1 = A.photo_full(B(5, 6), "B1_rice", *RICE, "FTM", "a present-day photo of rice full frame (the thing itself, as footage: PolyMatter, New Car, 0:46), the speck drawn at true scale beside a grain",
                  zoom=B_Z, focus=(0.5, 0.5), push=0.0, theme=FOREST)
MM = round(230 * max(1920 / 2400, 1080 / 1802) * B_Z / 6.5, 1)  # a grain is ~230 px long in the photo = 6.5 mm (fact-check: rice 6.5 x 2.2 mm)
SPECK = [1220, 470]
dot = lambda c, rr: f"M {c[0] - rr} {c[1]} a {rr} {rr} 0 1 0 {2 * rr} 0 a {rr} {rr} 0 1 0 {-2 * rr} 0"
A.mark(b1, "path", [0, 0], word("bigger") - 0.1, d=dot(SPECK, 1), width=MM, color="#5A2E1C")
say(b1, "about 1 mm", word("millimeter") - 0.2, SPECK[0] + 50, SPECK[1] - 30, size=60, ink=SIGNAL, halo=False, lines=["(drawn to scale)"])  # accent: channels 11-63 (Sam 6 Dec)

# ================================================================ B2 · A MAN'S EYE (14.64-17.56): an eye today, close (modern photo)
B2_Z, B2_F = 2.0, (0.30, 0.36)
b2 = A.footage_plate(B(7), "B2_eye", EYES[0], EYES[1], kind="image", size=EYES[2], crop=[205, 407, 2048, 1152])
credit(b2, "TODAY · NOT DALTON'S EYE")

# ================================================================ C · KEPT 150 YEARS (17.56-23.36): Manchester today, the years over it (data on footage; PolyMatter, New Car, 0:02)
c = A.shot(B(8, 9), "C_years", "YearCounter", lambda r: {"from": 1844, "to": 1995, "unit": "", "countFromSec": r(word("kept")), "lockSec": r(word("150")) + 0.4, "startSec": -1},
           uses=["VIS-018", MANC[0]], themeId=FOREST, groundInTheme=True, clean=True, colors={"ink": SAFFRON},
           ground={"kind": "footage", "srcId": MANC[0], "file": MANC[1], "size": [1920, 1080], "clipStartSec": 3.0, "shade": {"side": "all", "amount": 0.18}, "push": 0.02})
credit(c, "MANCHESTER · TODAY")
cue("SFX-026", word("kept") - 0.1, -25.0)

# ================================================================ D · A VERY OLD GUESS (23.36-27.69): a microscope today (footage)
d = A.footage_plate(B(10, 11), "D_guess", *PIPETTE, clip_start=1.0, zoom=1.35, focus=0.3, focus_x=0.62)  # Designer 4 Dec: FootagePlate here frees a carrier for L_copies (same clip, same framing)
credit(d, "TODAY", None, 1800, 84, ink=INKD)  # Designer 4 Dec: dark ink on the white lab (cream read under 2:1)

# ================================================================ E · THE SCREEN (27.69-31.85): the real sub-pixels full frame
e = A.footage_full(B(12, 13), "E_screen", *LED, clip_start=1.0, why="a glowing display today, its lights close up, full frame (PolyMatter, New Car, 0:46: the thing itself as footage)")
credit(e, "TODAY · LIGHTS OF A DISPLAY, CLOSE UP", word("screen", T(29.0)), 1800, 84)

# ================================================================ F1 · JOHN DALTON (31.85-38.79): the man, his 1834 print full frame (person; Phil Edwards, 90s, 8:54)
F_Z, F_F = 1.0, (0.5, 0.30)
f1 = A.photo_stage(B(14, 15, 16), "F1_dalton", *DALTON, "the man himself, his 1834 print full frame", zoom=F_Z, focus=F_F, pan=0, push=0.03,
                   shotType="PER", shotTypeWhy="the man himself, his 1834 print full frame (Phil Edwards, 90s, 8:54-8:58: a period picture of one person)")
say(f1, "John Dalton", word("john"), 120, 860, size=88, ink=SAFFRON, until=word("knew") - 0.3)  # Designer 6 Dec: leaves on "they knew" (the face alone, name held 2.9 s), so the 6.1 s hold changes inside 5 s  # accent: channels 15-73 (Sam 6 Dec)

# ================================================================ F2 · THE PROMISE (38.79-43.33): the turn card, words on near-black (Search Party, Serbian fans, 17:37)
f2 = A.words_on_black(B(17, 18), "F2_promise", ground=INK_HELD((820, 420)), shotType="CRD",  # Sam 4 Dec (Gate 2): the promise on the plain near-black panel
                      why="the act's turn: a card of words on near-black (Search Party, Serbian fans, 17:37)")
T_REAL, T_COL = word("today"), word("color", T(40.0))
# Sam 6 Dec (Gate 3, "Hold it longer"): the whole second line up on "the", the next card on "colour"
q1 = pquote(f2, [(150, 330, [("Today:", T_REAL)]), (150, 500, [("the", word("the", T_REAL)), ("real", word("the", T_REAL), True), ("answer.", word("the", T_REAL), True)])], size=150, until=T_COL - 0.35)
TC = T_COL  # Sam 6 Dec (Gate 3): "Hold it longer": the second card lands on "colour"  # the whole line up at once, read as it is said (Vox shows the full quote)
q2 = pquote(f2, [(150, 260, [("A", TC), ("colour", TC)]), (150, 440, [("your", TC), ("screen", TC)]), (150, 640, [("can't", TC, True), ("show", TC, True), ("you.", TC, True)])], size=170, mark=SIGNAL)
for q_ in (q1, q2):
    for ln_ in q_["lines"]:
        for w_ in ln_["words"]:
            if w_.get("accent"):
                w_["markSec"] = round(T_COL - f2["start"], 2) if q_ is q2 else round(word(w_["text"].strip(".").lower(), T_REAL) - f2["start"], 2)  # Designer 6 Dec: "real", "answer" marked on their own words (were marked at "the", before they showed)
q2["markInk"] = "#1E1712"; q2["mark"] = SKY  # Sam 6 Dec: a full highlighter over the words (the half band read as a mistake); sky blue keeps it off the warm panel

# ================================================================ G · DALTON'S GUESS (43.33-49.98): the blue fluid, simulated on the engraved eye (mechanism on paper; Howtown, Horses' toes, 6:20)
g = A.shot(B(19, 20, 21), "G_blue", "EngravingPlate", lambda r: EYE_PLATE(r, r(word("tinted"))), uses=["VIS-078", "VIS-079", "VIS-081"], shotType="MEC",
           shotTypeWhy="one diagram held, built a piece per sentence: the eye, then the blue fluid (Howtown, Horses' toes, 6:20 on parchment)")
say(g, "Dalton's guess:", word("dalton's"), 170, 175, size=56, ink=INKD, halo=False, lines=["a blue fluid", "(simulated)"])
cue("SFX-016", word("tinted"), -24.0, file="public/sfx/kit/tactile/pages_move.wav")

# ================================================================ H · YOUNG'S PAGE (49.98-55.40): his 1807 page fills the frame, the phrase lit (document; Vox, History Can't Hide, 3:06)
Y_COLS = [1040, 1960]
h = A.page_full(B(22, 23), "H_young", *YOUNG, Y_COLS, [(0, 2560)], highlights=[([1093, 2598, 805, 44], word("much"))],
                spot=([1080, 2595, 830, 52], word("much") - 0.3, 0.7))
say(h, "Thomas Young, 1807", word("thomas"), 120, 980, size=72)  # on the dimmed page under the lit line

# ================================================================ I · THE RETINA (55.40-65.65): Hooper's 1803 plate held, the back of the eye ringed, Young's words (mechanism in its world, on its page)
I_COLS = [180, 2160]
I_Y0, I_Y1 = 1500, 2000
I_Z, I_F = 1.0, (0.5, 0.74)
i_ = A.photo_full(B(24, 25, 26, 27), "I_retina", *HOOPER, "DOC", "the real 1803 plate of the eye fills the frame, pushed in to the back of the eye, the one part ringed (Howtown, Brain rot, 1:14: the page fills the frame, one thing marked)",
                  zoom=I_Z, focus=I_F, push=0.0, travel=[0, 10], ground_class="PAGE", groundClassWhy="the plate's own page fills the frame (CHANNEL_GRAMMAR document: page fills the frame 49%)")
A.pen(i_, "ring", photo_xy(HOOPER[2], I_Z, I_F, (1170, 2330)), word("retina"), r=230, ry=120, offSec=round(word("perceive") - 0.3 - i_["start"], 2))
say(i_, "the retina", word("retina"), 1060, 900, size=72, ink=INKD, halo=False, until=word("perceive") - 0.3)
pquote(i_, [(1060, 858, [("“…to", word("perceive") - 0.2), ("perceive", word("perceive"), True), ("red”", word("red", T(61.0)), True)])], "THOMAS YOUNG · 1807", (1060, 975), size=80, ink=INKD, until=word("fair") - 0.3)
say(i_, "Fair guess.", word("fair"), 1060, 900, size=88, ink=INKD, halo=False)
cue("SFX-026", word("retina"), -26.0)

# ================================================================ J · THE PRISM (65.65-72.93): a prism's colours full frame, Dalton's words over it (quote over the photo it belongs to; PolyMatter, New Car, 10:32)
j = A.photo_full(B(28, 29, 30, 31), "J_prism", *PRISM, "FTM", "a present-day photo of a prism throwing its colours, full frame; Dalton's words over the picture they belong to (PolyMatter, New Car, 10:32)",
                 zoom=1.35, focus=(0.5, 0.42), push=0.03, theme=ROSE)
JQ = word("little")
pquote(j, [(140, 130, [("“…little", JQ), ("more", JQ), ("than", JQ), ("a", JQ), ("shade,", word("shade"), True)]), (140, 250, [("or", word("or", T(70.5))), ("defect", word("defect")), ("of", word("of", T(71.3))), ("light”", word("light"))])],
       "JOHN DALTON · 1798", (140, 960), size=88)


# ================================================================ L · THE COPIES (75.67-86.37): gel work at a bench today, the question, then the copying (footage; Search Party, Serbian fans, 0:08)
l = A.footage_full(B(32, 33, 34, 35), "L_copies", *ROBOT, clip_start=2.0, rate=0.9, shade={"side": "bottom", "amount": 0.62, "reach": 0.5},  # Designer 4 Dec: the caption sat on the white plate
                   why="a pipetting machine at work today, full frame, the caption on a darkened lower edge (Search Party, Serbian fans, 0:08)")
say(l, "So what did the speck say?", word("so", T(75.5)), 120, 860, size=72, until=word("team", T(78.5)) - 0.2)
say(l, "copied, over and over", word("over", T(82.0)), 120, 860, size=72, until=word("enough") - 0.2, ink=SAFFRON)  # accent (Sam 6 Dec)
say(l, "until there was enough to read", word("enough"), 120, 860, size=72)
credit(l, "TODAY · NOT THE 1995 LAB", None, 1800, 84, ink=INKD)

# ================================================================ M · WHAT THE SPECK SAID (86.37-99.28): one near-black panel held, the result in plain words (text; Search Party, Serbian fans, 17:37)
m = A.footage_full(B(36, 37, 38, 39, 40), "M_result", *TRAY, clip_start=0.0, rate=0.44, shade={"side": "left", "amount": 0.62}, uses=["SRC-074", "SRC-070"], shotType="DAT",
                   why="the result as one value landing over its own darkened footage, sample tubes racked at a bench today (PolyMatter, New Car, 0:02-0:16)")
M_RED = word("red", T(91.5))
mq = pquote(m, [(150, 200, [("The", word("found")), ("“red”", word("found"), True)]), (150, 430, [("pigment", word("found")), ("gene:", word("found"))]),
                (150, 670, [("present.", M_RED, True)])], "HUNT ET AL. · SCIENCE · 1995 · P. 985", (150, 978), size=210, mark=SIGNAL, until=word("what", T(95.4)) - 0.3)
for w_ in mq["lines"][2]["words"]:
    w_["markSec"] = round(M_RED - m["start"], 2)
mq["lines"][0]["words"][1]["markSec"] = round(word("found") - m["start"], 2)
mq["markInk"] = "#FFF6EA"
mq2 = pquote(m, [(150, 330, [("So", word("what", T(95.4))), ("what", word("what", T(95.4))), ("was", word("was", T(96.0)))]), (150, 560, [("missing?", word("was", T(96.0)), True)])], size=200, mark=SIGNAL)
mq2["markInk"] = "#FFF6EA"
# Gate 3: the sub impact under "present." dropped (hit-check: no picture hit over the moving tray; SOUND.md fewer effects)

# ================================================================ N · WRONG (99.28-104.78): Young's page again, the line struck in red (document; callback of H, a new crop)
N_Y = 2590
n = A.page_full(B(41, 42), "N_wrong", *YOUNG, Y_COLS, [(0, N_Y)], callback={"of": "H_young", "why": "the guess is struck on the very page that printed it: only Young's own line can be crossed out"}, spot=([1080, 2690, 830, 50], 99.4, 0.5))
pa, pb = page_xy(Y_COLS, N_Y, (1090, 2716)), page_xy(Y_COLS, N_Y, (1275, 2716))
A.mark(n, "path", [0, 0], word("wrong", T(100.0)) - 0.1, d=f"M {pa[0]} {pa[1]} L {pb[0]} {pb[1]}", width=8, color=SIGNAL)

# ================================================================ O · HOW DID IT GET TO 1995? (104.78-109.79): dissolve to Manchester in 1794, his town (archival map, full frame)
MAN = P(GB, "manchester")
O_CAM0, O_CAM1 = {"center": [MAN[0] + 160, MAN[1] + 40], "zoom": 3.4}, {"center": [MAN[0] + 60, MAN[1] + 10], "zoom": 4.4}
o = A.map_shot(B(43, 44), "O_question", [{"atSec": -1, **O_CAM0}, {"atSec": T(105.6), **O_CAM1, "sec": 2.0}], base=GB_FLAT, themeId=ROSE, groundInTheme=True, pins=[
    {"at": MAN, "atSec": T(105.2), "accent": True, "drop": True}, A.flat([MAN[0], MAN[1] - 14], "Manchester", T(105.4), px=72)])
say(o, "How did it", word("how"), 1150, 760, size=96, lines=["reach 1995?"])

# ================================================================ P · THE GERANIUM, HELD (109.79-126.04): the flower today held 16 s, built by its lines (modern photo; PolyMatter, New Car, 0:46 one long hold)
p = A.photo_full(B(45, 46, 47, 48, 49, 50, 51), "P_flower", *GER_C, "FTM", "the flower today, a present-day photo full frame, held while its colours are told (PolyMatter, New Car, 0:46; colour as data)",
                 zoom=1.2, focus=(0.42, 0.4), travel=[-12, 0], theme=ROSE)
say(p, "a pink geranium", word("pink"), 120, 860, size=88, until=word("by", T(117.0)) - 0.3)
say(p, "by day: almost sky-blue", word("day", T(117.0)), 120, 160, size=80, until=word("candlelight") - 0.3, ink=SKY)
pquote(p, [(120, 160, [("by", word("candlelight") - 0.2), ("candlelight:", word("candlelight"))]), (120, 280, [("“what", word("what", T(123.5))), ("I", word("i", T(124.0))), ("called", word("called")), ("red”", word("red", T(124.5)), True)])],
       "JOHN DALTON · 1798", (120, 380), size=80, mark=RED)

# ================================================================ R · HE WANTED IT TESTED (126.04-130.44): Dalton in 1842, full frame (person)
r_ = A.photo_stage(B(52, 53), "R_tested", *DALTON42, "the man himself in old age, his own 1842 engraving", zoom=1.0, focus=(0.5, 0.25), push=0.03,
                   shotType="PER", shotTypeWhy="the man himself in old age, his 1842 engraving full frame (Phil Edwards, 90s, 8:54)")
say(r_, "a blue fluid?", word("blue", T(126.5)), 120, 170, size=120, ink="#2F6BFF", halo=False, until=word("wanted") - 0.4)
say(r_, "He wanted", word("wanted") - 0.1, 120, 200, size=110, ink=SIGNAL, halo=False, lines=["it tested."])

# ================================================================ S · THE WISH, AND RANSOME (130.44-139.86): Henry's 1854 page held, the wish lit, then the doctor (document)
S_COLS = [0, 2060]
s_ = A.page_full(B(54, 55, 56, 57), "S_ransome", *HENRY25, S_COLS, [(0, 1180), (word("doctor") - 0.5, 1240)],
                 highlights=[([104, 1215, 1820, 66], word("asked")), ([104, 1300, 1000, 62], word("ransom", T(137.0)))],  # his wish, then the doctor
                 spot=([100, 1128, 1830, 230], word("asked") - 0.2, 0.5))

# ================================================================ U · WATCH-GLASSES (139.86-150.38): the glasses big under light on black, then a pocket watch of the 1820s beside them (objects; Howtown, Horses' toes, 11:42)
U_WATCH = word("like", T(147.5)) - 0.2
u = A.objects_on_black(B(58, 59, 60, 61), "U_glasses", [
    {"srcId": WGLASS[0], "file": WGLASS[1], "size": WGLASS[2], "at": [700, 540], "w": 760, "rot": 0, "atSec": -1, "enter": {"kind": "setDown", "from": "bottom", "sec": 0.8}, "shape": "flat", "edge": 0,
     "move": {"at": [560, 560], "w": 760, "rot": -1.5, "sec": 1.0, "atSec": None}},
    dict(WATCH, at=[1380, 560], w=620, rot=2, atSec=None, enter={"kind": "setDown", "from": "right", "sec": 0.8}, shape="flat", edge=0)], uses=["SRC-079", "SRC-075"])
u["props"]["objects"][0]["move"]["atSec"] = round(U_WATCH - 1.1 - u["start"], 2)
u["props"]["objects"][1]["atSec"] = round(U_WATCH - u["start"], 2)
say(u, "watch-glasses", word("watch", T(142.0)), 1150, 300, size=88, until=word("small") - 0.3)
say(u, "small, shallow,", word("small"), 1150, 300, size=80, until=U_WATCH - 1.2, lines=["curved glass"])
A.pen(u, "ring", [1380, 650], word("pocket"), r=220, ry=220)
cue("SFX-016", U_WATCH + 0.6, -26.0, file="public/sfx/kit/tactile/paper_move.wav")
cue("SFX-028", word("pocket") + 0.1, -26.0, file="public/sfx/kit/pixabay/glass_clink_wine.wav")

# ================================================================ W1 · PELLUCID (150.38-154.79): the report's page fills the frame, the words lit (document)
W_COLS = [190, 1660]
# Gate 3 stillness (5.1 s hold): the page moves up on "no blue"
w1 = A.page_full(B(62, 63, 64), "W1_pellucid", *HENRY202, W_COLS, [(0, 1310), (word("blue", T(156.0)), 1262)], ground={"kind": "paper", "tone": "dark", "stock": "desk", "light": {"at": [960, 540], "size": 1150, "strength": 0.3}, "grain": 0.05}, highlights=[([271, 1286, 1155, 56], word("perfectly"))],
                 spot=([267, 1284, 1159, 60], word("perfectly") - 0.3, 0.5))
w1["props"]["covers"] = [{"box": [255, 255, 1340, 250]}]  # fact-check: the phrenology lines stay out of the frame
w1["props"]["coverColor"] = "#E4D6AC"

cue("SFX-006", word("perfectly") - 0.2, -24.0)


# ================================================================ X · THERE GOES THE GUESS (157.83-160.59): the simulated blue drains (callback of G)
x_ = A.shot(B(65), "X_drain", "EngravingPlate", lambda r: EYE_PLATE(r, -1, r(word("goes"))), uses=["VIS-078", "VIS-079", "VIS-081"], shotType="MEC",
            shotTypeWhy="G's diagram again, the one part changing (the blue drains): one diagram held, built per sentence (Howtown, Horses' toes, 6:20)",
            callback={"of": "G_blue", "why": "the same simulated eye returns so its blue can drain: only G's own drawing shows Dalton's guess failing"})
credit(x_, "SIMULATION", None, 1790, 955, ink=INKD)

# ================================================================ Y · KEPT (160.59-170.78): a museum hall in Manchester today, held, the camera rising (place)
y_ = A.footage_full(B(66, 67, 68, 69, 70), "Y_kept", *JARS, clip_start=5.4, rate=0.45, theme=FOREST, shade={"side": "bottom", "amount": 0.6, "reach": 0.5},
                   why="specimens kept in jars on a shelf today, present-day footage held 10 s while the camera travels along them (Howtown, Brain rot, 0:40; Search Party, Serbian fans, 0:08)")  # Designer 4 Dec: not a place (no Manchester museum), modern footage
credit(y_, "TODAY · NOT DALTON'S EYES", None, 1800, 84, ink=INKD)  # Designer 4 Dec: held the whole shot (hard rule 2: stock jars under "the speck came from these")
say(y_, "kept dried, in air", word("kept", T(164.0)), 120, 900, size=80, until=word("fragments", T(168.5)) - 0.8)  # leaves before the next line lands on its spot
say(y_, "fragments survived", word("fragments", T(168.5)), 120, 900, size=80)  # Sam 4 Dec: not "came from these" over stock jars

# ================================================================ AA · TWO GUESSES (174.02-181.25): the two guesses on near-black, each struck in turn (text; held layout with strikes)

aa = A.words_on_black(B(71, 72, 73), "AA_guesses", ground=INK_PANEL([820, 420], tex=PAPER_TEX_L, grain=0.07))  # Designer 4 Dec: the near-black panel carries its paper (ground-flat read it PLAIN once the words left the edge)
TWO = word("two", T(174.0)); DG = word("dalton's", T(176.0)); YG = word("young's", T(178.0))
pquote(aa, [(150, 400, [("Two", TWO), ("famous", TWO)]), (150, 640, [("guesses.", TWO)])], size=190, until=DG - 0.3)
gq = pquote(aa, [(100, 330, [("Dalton's:", DG), ("a", DG, True), ("blue", DG, True), ("fluid", DG, True)]),
                 (100, 620, [("Young's:", DG + 0.5), ("no", DG + 0.5, True), ("red", DG + 0.5, True), ("fibres", DG + 0.5, True)])], size=162, mark=SIGNAL)  # Designer 4 Dec: 165 px ran "fibres" to x 1880, past title-safe; 162 px from x 100 ends ~1800, the words still fill the panel as Search Party's headline does
for i_l, ln_ in enumerate(gq["lines"]):  # each guess marked out as it falls
    for w_ in ln_["words"]:
        if w_.get("accent"):
            w_["markSec"] = round((DG + 0.4 if i_l == 0 else YG + 0.4) - aa["start"], 2)
gq["markInk"] = "#FFF6EA"  # AA keeps the box: as an underline its frame read NO-ACCENT (dull gate); the box sits above the black-card band (WARN only)
cue("SFX-016", word("dalton's", T(176.0)) + 0.6, -26.0, file="public/sfx/kit/tactile/paper_move.wav")
cue("SFX-016", word("young's", T(178.0)) + 0.6, -26.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ AB · THE REAL QUESTION (181.25-186.31): the geranium again, wide (callback of P)
ab = A.footage_full(B(74, 75), "AB_question", *GER_V, clip_start=0.0, rate=0.95, theme=ROSE,
                     why="a pink geranium today moving in the air, the question over the thing itself (PolyMatter, New Car, 0:46)")
say(ab, "What was", word("what", T(183.0)), 120, 120, size=88, lines=["different about", "his eyes?"])  # Designer 4 Dec: three lines, clear of the flower

# ================================================================ AC · YOUR SCREEN (186.31-190.53): the sub-pixels again, closer (callback of E)
ac = A.footage_plate(B(76, 77), "AC_screen", *PHONE, clip_start=3.0, zoom=1.15, focus=0.5, focus_x=0.5)
acq = pquote(ac, [(120, 110, [("the", word("the", T(188.0))), ("screen", word("screen", T(188.0)), True)]), (120, 250, [("you're", word("you're", T(188.4))), ("watching", word("watching", T(188.6)))])], size=115, mark=SAFFRON)  # Designer 4 Dec: "watching" ran into the hand
acq["markInk"] = "#1A1410"

# ================================================================ V · THE WAIT (190.53-200.60): the four cards set down one by one; ends on act 2's first frame (objects on Forest)
V_ENTRY = [word("catch"), word("answer", T(192.0)), word("fragments", T(193.3)), word("waiting")]
objs = []
for i_c, (o_, at_) in enumerate(zip(V_CARDS, V_ENTRY)):
    ob = dict(o_, atSec=None, enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=10)
    objs.append((ob, at_))
v = A.objects_on_black(B(78, 79, 80, 81), "V_wait", [], hold=1.02, ground=FOREST_CARD([960, 400]), themeId=FOREST, groundInTheme=True, join="ep02-act02:A_shelf",
                       callback={"of": "F1_dalton, I_retina", "why": "the act's recap: the evidence set down together on the shelf, the exact frame act 2 opens on"},
                       shotType="OBJ", shotTypeWhy="the four things the act has shown, set down as objects on the dark card (Phil Edwards, 90s, 8:34; Howtown, Horses' toes, 11:42)")
v_s = v["start"]
first = dict(objs[0][0], at=[960, 520], w=760, rot=0, atSec=round(objs[0][1] - v_s, 2), move={"at": V_CARDS[0]["at"], "w": V_CARDS[0]["w"], "rot": V_CARDS[0]["rot"], "sec": 1.0, "atSec": round(objs[1][1] - v_s - 0.9, 2)})
v["props"]["objects"] = [first] + [dict(ob, atSec=round(at_ - v_s, 2)) for ob, at_ in objs[1:]]
A.need(v, "SRC-004", "SRC-076", "SRC-067", "SRC-082")
credit(v, "TODAY · NOT THE 1995 LAB", V_ENTRY[3] + 0.4, 1492, 825, align="center")  # act 2's A carries this line from its first frame
for at_ in V_ENTRY:
    cue("SFX-016", at_ + 0.7, -28.0, file="public/sfx/kit/tactile/paper_move.wav")

for x in A.shots:
    if x["component"] == "PageStage" or x["id"] in ("I_retina", "R_tested"):
        x["edge"] = 0.72
        if x["component"] == "PageStage":
            x["props"]["markColor"] = "rgba(255,196,0,0.4)"  # Sam 6 Dec: softer highlighter (pages 43-63 vs channels 6-33)

# ---------------------------------------------------------------- joins: hard cuts; one dissolve (to 1794); one turn card (the promise)
A.finish({"F2_promise": ("cut", True), "O_question": ("dissolve", False, {"durSec": 1.2})}, len(ROWS), ACT_END)
audio = A.audio()
music = [{"id": "MUS-020", "at": 0.0, "until": ACT_END, "shots": "A1-V", "underVoiceDb": "pocket",
          "note": "Quiet Wonder (Sam's pick, 2 Dec 2026) under the whole act; extended with scripts/extend-bed.py as in v4 so it runs past 200.6 s; music alone after the last word (198.06-200.60)"},
         {"dip": [T(91.6), T(94.0)], "db": -10, "why": "'The red one was there': near silence"},
         {"dip": [T(123.6), T(125.0)], "db": -6, "why": "'what I called red'"},
         {"dip": [T(151.9), T(154.0)], "db": -6, "why": "'perfectly pellucid'"},
         {"id": "MUS-011", "at": T(104.78), "shots": "N->O dissolve", "note": "bed filter sweep into 1794"}]
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act01", "themeId": ROSE,
       "lift": {"id": "LOK-038", "mode": "warm on Rose Clay, full on plates, soft on Forest (Gate 3, toolkit/media/lift_finish.sh)"},
       "note": "Act 1 of WCL-E02, made afresh (v6, 4 Dec 2026) from the six-channel kit. Gate 1 approved 2 Dec 2026; narration NAR-010 01_fragments_v2 (Sam re-recorded 6 Dec 2026, used as recorded) + music tail.",
       "voice": {"id": "NAR-010", "file": "public/episodes/wcl-e02/01_fragments_v2.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2), "fadeOutSec": 0.03},
       "music": music, "audio": audio, "beats": A.shots}
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(A.shots), "shots,", sum(len(x["beats"]) for x in A.shots), "beats,", A.shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
