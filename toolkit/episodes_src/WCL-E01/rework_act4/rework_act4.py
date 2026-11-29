"""WCL-E01 act 4 rework to the energy rules (library/rules/ENERGY.md), colour harmony and the art look
(Sam, 29 Nov 2026: "Start act 4 here."; board hand-off of 29 Nov 18:55).
Takes the locked act 4 file (src/episodes/ep01-act04.json; voice NAR-004 and every word time kept) and lays the rework
over it on LOK-033 Studio Cream, writing src/episodes/ep01-act04-v2.json.
The eight dark-room shots keep the drawn dark room (LOK-009) through a per-shot theme; A0 equals act 3's last frame.
Run from library/: python3 ../episodes_src/WCL-E01/rework_act4/rework_act4.py [OUT.json]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "library")
SRC = os.path.join(LIB, "src", "episodes", "ep01-act04.json")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep01-act04-v2.json")
a = json.load(open(SRC))
K = "public/sfx/kit/"
ACCENT, INK = "#FF4F2E", "#1E1A17"
BLUE = "#3D6BD6"
a["themeId"] = "LOK-033"
a["note"] = a.get("note", "") + " | v2 (29 Nov 2026): energy + harmony + art rework on LOK-033 Studio Cream: rework_act4.py."
ROOMS = {"A0_title_room", "D1_shutter_room", "D2_far_wall", "I1_board_room", "I2_second_prism", "L_sorting_room", "M_lens", "T_where_is_it"}
for b in a["beats"]:
    if b["id"] in ROOMS:
        b["themeId"] = "LOK-009"  # the drawn dark room is its own ground (Sam, 25 Nov 2026), not graphite
        continue
    b["assets"] = [x for x in b["assets"] if x != "LOK-009"]
    if "LOK-033" not in b["assets"]:
        b["assets"].append("LOK-033")
B = {b["id"]: b for b in a["beats"]}
pops, ticks = [], []


def add(b, *ids):
    for x in ids:
        if x not in b["assets"]:
            b["assets"].append(x)


# grounds: the dark paper desk becomes the cream desk (act 2 v2, act 3 v2)
for b in a["beats"]:
    g = b.get("ground")
    if g and g.get("kind") == "paper" and g.get("tone") == "dark":
        b["ground"] = {"kind": "paper"}

# ---- word times of Sam's take (NAR-004, paced) in act seconds (2.4 s slate)
LEAD = 2.4
WORDS = [(t.strip(".,;?!\"'").lower(), x + LEAD, y + LEAD) for t, x, y in json.load(open(os.path.join(HERE, "..", "gate1_act4", "04_shutter_paced_words.json")))]


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


def chips(sid, size, cs, until=None, tick=False):
    """cs: [(text, act_sec, x, y, extra)]; times in act seconds; until: act sec the panel un-wipes."""
    b = B[sid]
    ov = b.setdefault("overlay", {})
    panel = {"size": size, "chips": [{"text": t, "atSec": round(at - b["start"], 2), "x": x, "y": y, **ex} for t, at, x, y, ex in cs]}
    if until is not None:
        panel["untilSec"] = round(until - b["start"], 2)
        panel["exitSec"] = 0.25  # a quick un-wipe: no word fragment hangs on screen (Designer S7)
    ov.setdefault("chips", []).append(panel)
    (ticks if tick else pops).extend(at for _, at, _, _, _ in cs)
    add(b, "TXT-024")


ACC = {"accent": True}

SB = "B_p3075_date"; SC = "C_p3076_chamber"; S1 = "D1_shutter_room"; S2 = "D2_far_wall"; SG = "G_p3078_crucis"
SI1 = "I1_board_room"; SI2 = "I2_second_prism"; SJ = "J_p3082_obstinately"; SL = "L_sorting_room"; SM = "M_lens"; SN = "N_p3083_white"
SO = "O_glass_today"; SP = "P_p3081_quote"; SQ = "Q_plain_version"; SR = "R_p3075_masthead"; SH = "S1_hooke"; SA = "S2_p5084_answer"; ST = "T_where_is_it"
RED, VIOLET = "#B3261E", "#6B3FA8"  # the spectrum's deep red, apart from the accent (Designer S6)

# ---- B: "He's 23." lands big in the accent (the small AGE 23 note is replaced); then the glass prism
B[SB]["props"]["notes"] = [n for n in B[SB]["props"]["notes"] if n["text"] != "AGE 23"]
t = word("23", 15.0)
chips(SB, 120, [("He's 23.", word("he's", 15.0), 1110, 690, ACC)], until=18.2)
chips(SB, 76, [("glass prism", word("glass", 18.0), 1110, 700, {})], until=21.0)

# ---- C: where from -> darkens his room -> a small hole (the page turns in from p.3075: same source, TRN-020)
B[SC]["transitionIn"] = "pageturn"
B[SC]["transition"] = {"durSec": 0.8}
B[SC]["assets"] = [x for x in B[SC]["assets"] if x != "TRN-004"]
add(B[SC], "TRN-020")
chips(SC, 80, [("come from", word("come", 24.5), 1120, 680, {})], until=28.3)
chips(SC, 72, [("darkens his room", word("darkens", 28.0), 1120, 680, {})], until=31.0)
chips(SC, 96, [("a small hole", word("small", 30.5), 1120, 800, ACC)], until=32.7)

# ---- D1: one thin beam, bends the light (chips on the dark floor)
chips(S1, 84, [("one thin beam", word("one", 33.5), 140, 760, {})], until=36.7)
chips(S1, 84, [("bends the light", word("bends", 39.5), 140, 760, {})], until=43.8)

# ---- D2: red / violet slam in, in their own colours; everything in between; the band is five times longer
chips(S2, 100, [("violet", word("violet", 45.0), 420, 700, {"color": VIOLET})], until=51.6)
chips(S2, 100, [("red", word("red", 44.9), 1080, 700, {"color": RED})], until=51.6)
chips(S2, 72, [("everything in between", word("everything", 47.0), 520, 870, {})], until=51.6)
chips(S2, 100, [("five times longer", word("five", 58.0), 150, 770, ACC)], until=60.5)

# ---- G: the crucial experiment
chips(SG, 72, [("crucial experiment", word("crucial", 85.0), 140, 690, ACC)])  # Gate 3 S: rides the cut whole

# ---- I1: only one colour -> just the blue -> second prism
chips(SI1, 84, [("only one colour", word("only", 91.5), 140, 760, {})], until=94.0)
chips(SI1, 130, [("blue", word("blue", 94.0), 820, 740, {"color": BLUE})], until=96.2)
chips(SI1, 72, [("second prism", word("second", 97.0), 1180, 760, {})])  # Gate 3 S: rides the hard cut whole

# ---- I2: the act's one impact: set-up "something else", then the punch "It doesn't." (130 px, sub + the picture hits)
t_it = word("doesn't", 104.0)
chips(SI2, 90, [("something else", word("something", 102.0), 900, 760, {})], until=104.6)
chips(SI2, 140, [("It doesn't.", t_it, 900, 760, ACC)], until=107.3)
B[SI2]["hitSec"] = round(t_it - B[SI2]["start"], 2)
chips(SI2, 72, [("its own fixed amount", word("own", 107.0), 760, 770, {})], until=110.0)
chips(SI2, 72, [("the other colours too", word("other", 110.0), 760, 770, {})])  # Gate 3 M1: rides the slide whole

# ---- J: obstinately
chips(SJ, 88, [("obstinately", word("obstinately", 114.0), 140, 860, ACC)], until=118.4)

# ---- L: the prism opens it (TRN-019, 1 per act); making -> sorting exist; every kind of ray ... mixed together
B[SL]["transitionIn"] = "prism"
B[SL]["transition"] = {"y": 540, "splitX": 760}
B[SL]["assets"] = [x for x in B[SL]["assets"] if x != "TRN-012"]
add(B[SL], "TRN-019")
B[SL]["props"]["objects"] = [o for o in B[SL]["props"]["objects"] if not (o.get("kind") == "label" and o.get("text") in ("KINDS OF RAY", "MIXED TOGETHER"))]  # the chips say it
chips(SL, 72, [("every kind of ray", word("every", 124.0), 1000, 820, {})], until=126.9)
chips(SL, 72, [("mixed together", word("mixed", 126.9), 1000, 820, {})], until=129.3)

# ---- M: back together -> white again (the room's own WHITE AGAIN label is replaced by the chip)
B[SM]["props"]["objects"] = [o for o in B[SM]["props"]["objects"] if not (o.get("kind") == "label" and o.get("text") == "WHITE AGAIN")]
chips(SM, 80, [("back together", word("back", 135.5), 880, 800, {})], until=138.3)
chips(SM, 120, [("white again", word("white", 139.0), 1000, 760, ACC)])  # Gate 3 M2: leaves with the room in the N wipe

# ---- N: page on the cream desk (the grey blur ground was the old look); perfectly white
B[SN]["ground"] = {"kind": "paper"}
B[SN]["assets"] = [x for x in B[SN]["assets"] if x != "LOK-028"]
add(B[SN], "LOK-027")
chips(SN, 92, [("perfectly white", word("perfectly", 143.5), 140, 700, ACC)], until=145.45)

# ---- O: the rainbow on the wall; a glass of water
chips(SO, 96, [("a little rainbow", word("rainbow", 146.0), 140, 150, {})], until=149.3)
chips(SO, 80, [("a glass of water", word("glass", 149.0), 140, 150, {})], until=151.6)

# ---- P: the two things colour is NOT derived from, struck in ink as they are named
chips(SP, 56, [("refractions", word("refractions", 161.0), 140, 850, {"strikeSec": round(word("or", 162.0) - B[SP]["start"], 2)}),
               ("reflections", word("reflections", 162.0), 470, 850, {"strikeSec": round(word("natural", 163.0) - B[SP]["start"], 2)})], until=164.5)
B[SP]["overlay"]["chips"][-1]["inkStrike"] = True

# ---- Q: the plain version on a risograph print of the beam (VIS-066, soften 0.5) in place of the dark blur
B[SQ]["ground"] = {"kind": "art", "art": "riso", "scene": "beam", "seed": 7, "soften": 0.3, "endSec": 3.8}  # 6.2 s into the shot: the plate stays inside its 3-6 s limit; the cream colour fields carry the rest
B[SQ]["assets"] = [x for x in B[SQ]["assets"] if x not in ("LOK-028", "SRC-058")]
add(B[SQ], "VIS-066")

# ---- R: February 1672 lands big; the journal
chips(SR, 100, [("February 1672", word("february", 180.5), 900, 650, ACC)], until=184.0)
chips(SR, 60, [("Philosophical Transactions", word("philosophical", 184.0), 900, 810, {})], until=188.9)
chips(SR, 72, [("the Royal Society", word("royal", 186.5), 900, 900, {})], until=188.9)  # Gate 3 S: 4 s with no change

# ---- S1: the Hooke ground comes up to the cream; "not impressed" in the accent
B[SH]["ground"]["brightness"] = 0.92
B[SH]["ground"]["zoom"] = 1.34  # Gate 3 M5: the scan's dark right margin (x 1760+) pushed off the frame
B[SH]["ground"]["focus"] = [0.36, 0.4]
chips(SH, 90, [("not impressed", word("not", 196.0), 140, 440, ACC)], until=199.4)

# ---- S2: six years
B[SA]["props"]["notes"] = [n for n in B[SA]["props"]["notes"] if n["text"] != "ABOUT 6 YEARS"]  # the chip says it
chips(SA, 110, [("six years", word("six", 203.5), 1110, 830, ACC)], until=205.2)

# ---- T: the closing question, bigger: two panels
ov = B[ST]["overlay"]["chips"][0]["chips"]
B[ST]["overlay"] = {"chips": []}
chips(ST, 84, [("colour out of the glass", word("colour", 209.0), 900, 620, {})])  # Gate 3 S: on its word
chips(ST, 110, [("so where is it?", B[ST]["start"] + ov[1]["atSec"], 900, 780, ACC)])

# ---- the band wipes between cream shots are paper, not dark (A leaves the dark room, so keeps its dark band)
for sid in ("F_common_view", "Q_plain_version", "S1_hooke"):
    B[sid]["transition"]["tone"] = "paper"

# ---- Gate 2 Designer + Director frame review (gate2_act4v2/DESIGNER_act4v2.md), 29 Nov 2026
def drop_labels(sid, texts):
    B[sid]["props"]["objects"] = [o for o in B[sid]["props"]["objects"] if not (o.get("kind") == "label" and o.get("text") in texts)]
drop_labels(S2, ("RED", "VIOLET", "EVERYTHING IN BETWEEN"))  # M2: the chips say it
drop_labels(SI1, ("BLUE",))
drop_labels(SI2, ("ITS OWN FIXED AMOUNT",))
# M8-M10, S3: Q chips off the riso prism onto its left wall; "create colour" struck (not "doesn't create colour"); label in the safe area; "fixed" big
qp = B[SQ]["props"]["panel"]["chips"]
qd = {c["text"]: c for c in qp}
qd["glass"].update(x=140, y=300)
c = qd.pop("doesn't create colour"); c.update(text="create colour", x=140, y=410)  # Gate 3 M4: off the riso shutter hole
qd["light bouncing off things"].update(x=140, y=520)
qd["create it"].update(x=140, y=630)
fx = qd["fixed"]
B[SQ]["props"]["panel"]["chips"] = [x for x in qp if x["text"] != "fixed"]
chips(SQ, 96, [("fixed", B[SQ]["start"] + fx["atSec"], 1430, 640, ACC)])
B[SQ]["props"]["labels"][0]["y"] = 940
# M11: one accent in S1 ("not impressed"); "says so" in ink
for x in B[SH]["props"]["panel"]["chips"]:
    if x["text"] == "says so": x.pop("accent", None)
B[SH]["ground"]["blurPx"] = 24  # S5: MINUTE BODIES no longer readable behind the chips
# M12: "the first half" in ink, over the dark wood, off the rainbow's red tip
for x in B[SO]["overlay"]["chips"][0]["chips"]:
    if x["text"] == "the first half": x.pop("accent", None); x.update(x=1240, y=700)
# S1: no rule floating over an empty quote: C and R quote the page's own highlighted words
B[SC]["props"]["quote"] = "having darkened my chamber"; B[SC]["props"]["quoteAtSec"] = 4.37
B[SR]["props"]["quote"] = "from Cambridge, Febr. 6."; B[SR]["props"]["quoteAtSec"] = 2.17
B[SR]["props"]["notes"] = []  # the dateline note repeated the February 1672 chip

# ---- sound plan (ENERGY 6): a soft pop under every chip; the page turn; the one sub on "It doesn't." goes in the cue sheet (Gate 3)
seen = sorted(set(round(t, 2) for t in pops))
_pv, _last = [], []
for t in seen:  # a pop file never repeats within the last two pops (sound-pass rule V)
    v = next(x for x in (1, 2, 3) if x not in _last[-2:])
    _last.append(v)
    _pv.append({"id": "SFX-026", "file": f"{K}tactile/soft_pop_v{v}.wav", "atSec": t, "volumeDb": -25.0})
a["audio"] += _pv
for c in a["audio"]:  # the glide into p.3076 is now a page turn
    if abs(c["atSec"] - 24.57) < 0.01 and c["id"] == "SFX-020":
        c.update(id="SFX-016", file=K + "tactile/page_turn.wav", volumeDb=-14.0, atSec=round(B[SC]["start"] - 0.1, 2))
for c in a["audio"]:
    for b in a["beats"]:
        if b["start"] <= c["atSec"] < b["end"] and c["id"] in ("SFX-026", "SFX-016"):
            add(b, c["id"])

# Gate 3 sound pass (29 Nov 2026, rule L): the wine-glass clink (98.35) and the shutter click on the TODAY glass (145.8) sat at
# -31.5 / -29.2 dB under the voice, below the texture band (-24..-16): +5 dB each
for c in a["audio"]:
    if c["file"].endswith("glass_clink_wine.wav") and abs(c["atSec"] - 98.35) < 0.05: c["volumeDb"] = -21.0
    if c["file"].endswith("shutter_click.wav") and abs(c["atSec"] - 145.8) < 0.05: c["volumeDb"] = -19.0
# Gate 3 (Sam, 29 Nov 2026: "The background of the attached two pictures can be improved."): F and Q sat on the bare colour
# fields. F opens on the LinocutPlate darkened room
# (VIS-068, its best use: Newton's chamber; 3.0 s, inside its 3-6 s limit) and Q on its riso; both lift off to the textured paper desk
# (LOK-027 + TEX-009) for the rest of the shot (washed blurs of the letter pages and the dark desk were tried first: grey, or flat)
SF = "F_common_view"
DESK = {"kind": "paper", "seed": 41, "tex": {"file": "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", "strength": 0.25}}
B[SF]["ground"] = {"kind": "art", "art": "linocut", "scene": "shutter", "seed": 5, "soften": 0.45, "endSec": 3.0, "under": dict(DESK)}  # the opening image under "At the time"; lifts as the chips land, off the beam
B[SQ]["ground"]["under"] = dict(DESK, seed=43)
for sid in (SF, SQ):
    add(B[sid], "LOK-027"); add(B[sid], "TEX-009")
add(B[SF], "VIS-068")
a["audio"].sort(key=lambda c: c["atSec"])
json.dump(a, open(OUT, "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(a["beats"]), "shots;", len(pops), "pops;", len(ticks), "ticks")
