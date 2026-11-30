"""WCL-E01 act 5 rework to the energy rules (library/rules/ENERGY.md), colour harmony and the art look
(Sam, 29 Nov 2026: "Start act5 rework"; art plan agreed 29 Nov 23:09-23:14: "Use screenprint, abstract brush, period
painting and linocut for act 5,6 and 7.", "Do not put per act limit ... do not mix too many different art styles").
Takes the locked act 5 file (src/episodes/ep01-act05.json; voice NAR-005 and every word time kept) and lays the rework
over it on LOK-033 Studio Cream, writing src/episodes/ep01-act05-v2.json.
Art: D screenprint bloom (VIS-063) under "What's in sunlight ... isn't pink"; F abstract brush rise (VIS-064) opening
"colour isn't really in the flower", lifting onto the paper desk; a new shot I0 on the linocut candle (VIS-068) for
"That also explains the candle." before the candle layer shot; K the Rubens Rainbow Landscape (SRC-066) as a lifted card
on "the rainbow we learn at school", before the seven divisions draw.
Run from library/: python3 ../episodes_src/WCL-E01/rework_act5/rework_act5.py [OUT.json]
"""
import copy, json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "library")
SRC = os.path.join(LIB, "src", "episodes", "ep01-act05.json")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep01-act05-v2.json")
a = json.load(open(SRC))
K = "public/sfx/kit/"
INDIGO = "#4B3A9E"
a["themeId"] = "LOK-033"
a["note"] = a.get("note", "") + " | v2 (29 Nov 2026): energy + harmony + art rework on LOK-033 Studio Cream: rework_act5.py."
a["runningHead"]["untilSec"] = 156.0  # the last shot carries no running head: it is the next act's first frame (LESSONS, Gate 3 lesson g)
for b in a["beats"]:
    if b["id"] == "A0_band_title":
        b["themeId"] = "LOK-009"  # the title band stays dark: it is matched from act 4's last frame (the dark room)
        continue
    b["assets"] = [x for x in b["assets"] if x != "LOK-009"]
    if "LOK-033" not in b["assets"]:
        b["assets"].append("LOK-033")
B = {b["id"]: b for b in a["beats"]}
pops = []


def add(b, *ids):
    for x in ids:
        if x not in b["assets"]:
            b["assets"].append(x)


# grounds: the dark paper desk becomes the cream desk (acts 2-4 v2)
for b in a["beats"]:
    g = b.get("ground")
    if g and g.get("kind") == "paper" and g.get("tone") == "dark":
        b["ground"] = {"kind": "paper"}

# ---- word times of Sam's take (NAR-005, paced) in act seconds (2.4 s slate)
LEAD = 2.4
WORDS = [(t.strip(".,;?!\"'").lower(), x + LEAD, y + LEAD) for t, x, y in json.load(open(os.path.join(HERE, "..", "gate1_act5", "05_rays_paced_words.json")))]


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


def chips(sid, size, cs, until=None):
    """cs: [(text, act_sec, x, y, extra)]; times in act seconds; until: act sec the panel un-wipes."""
    b = B[sid]
    ov = b.setdefault("overlay", {})
    panel = {"size": size, "chips": [{"text": t, "atSec": round(at - b["start"], 2), "x": x, "y": y, **ex} for t, at, x, y, ex in cs]}
    if until is not None:
        panel["untilSec"] = round(until - b["start"], 2)
        panel["exitSec"] = 0.25
    ov.setdefault("chips", []).append(panel)
    pops.extend(at for _, at, _, _, _ in cs)
    add(b, "TXT-024")


ACC = {"accent": True}
DESK = {"kind": "paper", "seed": 41, "tex": {"file": "public/assets/textures/texturelabs/Texturelabs_Paper_373M.jpg", "strength": 0.25}}
SA, SB, SC, SD, SE, SF, SG, SH, SI = "A_opticks_title", "B_p90_not_coloured", "C_power_quote", "D_sunlight", "E_whoever_looks", "F_newtons_view", "G_p3084_reflect", "H_choosing", "I_by_candle"
SJ, SK, SL, SM, SN, SO, SP = "J_most_people", "K_seven", "L_p92_chord", "M_seven_notes", "N_p29_acquainted", "O_eye_jelly", "P_open_it"

# ---- A: the years and the date land big; the 32 YEARS note goes (the voice says "more than 30 years")
B[SA]["props"]["notes"] = []
chips(SA, 72, [("more than 30 years", word("more"), 1110, 640, {})], until=4.45)
chips(SA, 120, [("1704", word("1704"), 1110, 620, ACC)], until=6.6)
chips(SA, 72, [("a book called Optics", word("book", 7.0), 1110, 660, {})], until=8.6)

# ---- B: the page turns in from the title page (same book, TRN-020); the plain-words notes become spoken chips
B[SB]["transitionIn"] = "pageturn"
B[SB]["transition"] = {"durSec": 0.8}
B[SB]["assets"] = [x for x in B[SB]["assets"] if x != "TRN-004"]
add(B[SB], "TRN-020")
B[SB]["props"]["notes"] = [n for n in B[SB]["props"]["notes"] if n["text"] == "P. 90"]
chips(SB, 72, [("easy to read past", word("easy", 13.0), 1110, 700, {})], until=15.9)
chips(SB, 72, [("strictly speaking", word("strictly", 20.0), 1110, 640, {})], until=21.85)
chips(SB, 100, [("no colour", word("no", 21.9), 1110, 640, ACC)], until=23.3)

# ---- C: the p.90 blur comes up to the cream family (it was nearly black), blur raised so no line reads behind the quote
B[SC]["ground"].update(brightness=1.0, blurPx=22, wash=0.45)
B[SC]["transition"]["tone"] = "paper"

# ---- D: "It doesn't." lands big; the sunlight and the geranium become the screenprint bloom (VIS-063) under the rays
pd = B[SD]["props"]
pd["panel"]["chips"] = [c for c in pd["panel"]["chips"] if c["text"] != "It doesn't."]
chips(SD, 110, [("It doesn't.", word("doesn't", 35.5), 940, 690, ACC)], until=37.0)
pd["labels"] = [l for l in pd["labels"] if l["text"].startswith("ILLUSTRATION")]
B[SD]["overlay"]["stickers"] = []  # the plate draws the geranium; a photo on top of it would be a second flower
B[SD]["assets"] = [x for x in B[SD]["assets"] if x not in ("VIS-060", "SRC-013")]
B[SD]["ground"] = {"kind": "art", "art": "screenprint", "scene": "bloom", "seed": 11, "soften": 0.3, "bloomX": 760, "bloomY": 560, "bloomSize": 420,
                   "fromSec": round(word("what's", 37.0) - B[SD]["start"] - 0.3, 2), "builtSec": 2.6, "under": {"kind": "inset", "act": 5}}
add(B[SD], "VIS-063")
rays = B[SD]["overlay"]["rays"]
rays[0]["path"] = [[-40, 40], [640, 500]]
rays[1]["path"] = [[880, 540], [1980, 470]]
for r in rays:  # Gate 3 picture pass: white dots vanish on the cream screenprint; an ink edge makes them read
    r.update(stroke="#2B2522", strokeWidth=2)
chips(SD, 80, [("many kinds of ray", word("many", 38.0), 1040, 150, {})], until=40.3)
chips(SD, 110, [("isn't pink", word("isn't", 41.5), 1100, 760, ACC)], until=42.95)

# ---- E: the push and the person
B[SE]["props"]["labels"] = [l for l in B[SE]["props"]["labels"] if l["text"] != "A KIND OF PUSH"]
chips(SE, 72, [("a kind of push", word("kind", 44.5), 140, 380, ACC)], until=46.4)
chips(SE, 72, [("whoever is looking", word("whoever", 48.0), 140, 380, {})], until=49.95)

# ---- F: opens on the abstract brush rise (VIS-064, 4 s), then lifts onto the paper desk (the Opticks title blur goes)
B[SF]["ground"] = {"kind": "art", "art": "abstract", "layout": "rise", "seed": 5, "soften": 0.4, "endSec": 4.2, "under": dict(DESK)}
B[SF]["assets"] = [x for x in B[SF]["assets"] if x not in ("LOK-028", "SRC-064")]
add(B[SF], "VIS-064", "LOK-027", "TEX-009")
B[SF]["transition"]["tone"] = "paper"

# ---- G: sending back
chips(SG, 96, [("sending back", word("sending", 70.0), 1110, 900, ACC)], until=72.05)
chips(SG, 72, [("more than others", word("more", 72.0), 1110, 900, {})], until=73.05)

# ---- H ends earlier so the linocut card has its 3 s; I0: the linocut candle (VIS-068) on "That also explains the candle."
H_END = 82.4
B[SH]["end"] = H_END
B[SH]["beatTimes"][-1][2] = H_END
i = B[SI]
I_START = round(word("candlelight", 85.0) - 0.1, 2)  # 85.6
i0 = {"id": "I0_candle_print", "beats": [i["beats"][0]], "start": H_END, "end": I_START, "component": "KeywordPanel",
      "assets": ["TXT-024", "TXT-010", "MOT-002", "TRN-006", "LOK-033", "LOK-010", "VIS-068", "MUS-012", "TRN-001", "SFX-020"],
      "props": {"panel": {"chips": []}, "labels": []},  # no tag naming the art style (Sam, 30 Nov 2026: "we don't have to say that an illustration is a Linocut")
      "beatTimes": [[i["beats"][0], H_END, I_START]],
      "transitionIn": "push", "focus": i.get("focus", [560, 430]),
      "ground": {"kind": "art", "art": "linocut", "scene": "candle", "seed": 11, "soften": 0.2}}
a["beats"].insert(a["beats"].index(i), i0)
B[i0["id"]] = i0
chips("I0_candle_print", 100, [("the candle", word("the", 84.0), 1200, 180, ACC)], until=I_START - 0.45)
d = I_START - i["start"]
i["start"] = I_START
i["beats"] = i["beats"][1:]  # beat 33 ("That also explains the candle.") is I0's; beat 34 starts on "Candlelight"
i["beatTimes"] = i["beatTimes"][1:]
i["beatTimes"][0][1] = I_START
i["transitionIn"] = "dive"
i["transition"] = {"focus": [620, 430], "r0": 40, "durSec": 0.85}
i["assets"] = [x for x in i["assets"] if x not in ("TRN-006", "SRC-040")]
add(i, "TRN-022")
p = i["props"]
p["worlds"] = [w for w in p["worlds"] if w["srcId"] == "SRC-011"]  # the drawn candle dives into the real flame; the daylight world goes (the strip still shows daylight)
w = p["worlds"][0]
w["atSec"] = 0
for k in ("change", "sec"):
    w.pop(k, None)
p["carry"][0]["at"] = [1500, 320]  # clear of the flame's sway (Gate 3 picture pass)
p["carry"][0]["w"] = 440
p["carry"][0].pop("moves", None)
for l in p["labels"]:
    l["atSec"] = round(max(0.3, l["atSec"] - d), 2)
for r in p["overlay"]["spectrum"]["rows"]:
    for k in ("atSec", "labelAtSec"):
        if k in r:
            r[k] = round(max(0.3, r[k] - d), 2)
    r.pop("mark", None)  # theme ink is dark on LOK-033: the mark vanished on the candle frame (Gate 3 picture pass); spoken chips below
chips(SI, 72, [("much yellower", word("much", 86.0), 760, 130, {}), ("far less blue", word("far", 87.5), 760, 250, ACC)], until=90.3)

# ---- J: the turn of the act: most people, then the punch on Dalton
chips(SJ, 72, [("hardly matters", word("hardly", 96.0), 140, 900, {})], until=99.3)
chips(SJ, 120, [("Dalton's eyes don't.", word("dalton's", 101.0), 140, 100, ACC)], until=103.15)

# ---- K: the prism opens the strip (TRN-019, 1 per act); the Rubens rainbow as a lifted card, then the seven divisions
k = B[SK]
k["transitionIn"] = "prism"
k["transition"] = {"y": 540, "splitX": 760}
k["assets"] = [x for x in k["assets"] if x != "TRN-012"]
add(k, "TRN-019", "SRC-066", "VIS-060", "SFX-016")
k["props"]["divisions"]["drawAtSec"] = round(word("splits", 107.0) - k["start"], 2)
t_card = word("newton", 103.6) - k["start"]  # on "Newton", so the prism opens onto the painting (Gate 3 picture pass)
k["overlay"]["stickers"] = [{"srcId": "SRC-066", "file": "public/assets/sources/rubens_rainbow_landscape_1636.jpg", "size": [1361, 770],
                             "at": [1150, 590], "w": 1040, "atSec": round(t_card, 2), "tilt": 1.5, "untilSec": round(word("splits", 107.0) - k["start"] - 0.05, 2), "exit": "sink",
                             "tag": {"text": "PAINTING · RUBENS · c. 1636 · BEFORE NEWTON"}}]
kc = k["overlay"]["chips"][0]["chips"]
kc[0].update(y=150)
kc[:] = [c for c in kc if c["text"] != "into seven"]
chips(SK, 110, [("into seven", word("into", 108.0), 210, 255, ACC)], until=110.3)

# ---- L: the musical scale
chips(SL, 88, [("a musical scale", word("musical", 118.5), 1080, 640, ACC)], until=120.0)

# ---- M: the p.92 blur comes up to the cream family; indigo in its own colour
B[SM]["ground"].update(brightness=1.0, blurPx=22, wash=0.45)
chips(SM, 84, [("arguing about indigo", word("arguing", 127.0), 210, 640, {"color": INDIGO})], until=130.05)

# ---- N: the notes become spoken chips
B[SN]["props"]["notes"] = []
chips(SN, 66, [("matters for Dalton", word("matters", 131.0), 1060, 670, {})], until=133.6)
chips(SN, 66, [("he knows this science", word("knows", 133.5), 1060, 670, {})], until=135.85)
chips(SN, 66, [("on Newton's terms", word("on", 140.5), 1060, 670, {})], until=142.4)
chips(SN, 80, [("makes good sense", word("makes", 142.0), 1060, 670, ACC)], until=143.75)

# ---- O: the tinted jelly
chips(SO, 72, [("a tinted jelly", word("tinted", 149.0), 120, 640, {})], until=152.4)

# ---- P: the act's last line lands
chips(SP, 100, [("open it.", word("open", 162.0), 120, 600, ACC)])

# ---- sound plan (ENERGY 6): a soft pop under every chip (variants never repeating within two); page turn into p.90;
# the painting's paper lift; the dive swish into the flame; the push whoosh moves with the H/I0 cut
seen = sorted(set(round(t, 2) for t in pops))
_last = []
for t in seen:
    v = next(x for x in (1, 2, 3) if x not in _last[-2:])
    _last.append(v)
    a["audio"].append({"id": "SFX-026", "file": f"{K}tactile/soft_pop_v{v}.wav", "atSec": t, "volumeDb": -25.0})
a["audio"].append({"id": "SFX-016", "file": K + "tactile/page_turn.wav", "atSec": round(B[SB]["start"] - 0.1, 2), "volumeDb": -14.0})
a["audio"].append({"id": "SFX-016", "file": K + "tactile/paper_move.wav", "atSec": round(k["start"] + t_card, 2), "volumeDb": -26.0})
a["audio"].append({"id": "SFX-024", "file": K + "whoosh/air_swish_v2.wav", "atSec": round(I_START - 0.05, 2), "volumeDb": -21.0})
for c in a["audio"]:
    if c["id"] == "SFX-020" and abs(c["atSec"] - 82.65) < 0.05:
        c["atSec"] = round(H_END - 0.15, 2)  # the push now goes into I0
a["audio"] = [c for c in a["audio"] if not (c["id"] == "SFX-026" and abs(c["atSec"] - 9.02) < 0.01)]  # the page turn carries B's entrance
for c in a["audio"]:
    for b in a["beats"]:
        if b["start"] <= c["atSec"] < b["end"] and c["id"] in ("SFX-026", "SFX-016", "SFX-024", "SFX-020"):
            add(b, c["id"])
a["audio"].sort(key=lambda c: c["atSec"])
json.dump(a, open(OUT, "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(a["beats"]), "shots;", len(seen), "pops")
