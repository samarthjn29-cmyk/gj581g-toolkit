"""WCL-E01 act 3 rework to the energy rules (library/rules/ENERGY.md), colour harmony (STYLE_GUIDE) and the art look
(Sam, 29 Nov 2026: "Do act 3."; board: acts 3-5 follow the act 1-2 art styles, period paintings Claude's pick per act).
Takes the locked act 3 file (src/episodes/ep01-act03.json, picture of v7/v8; voice NAR-003 and every word time kept) and
lays the rework over it on LOK-033 Studio Cream, writing src/episodes/ep01-act03-v2.json.
Run from library/: python3 ../episodes_src/WCL-E01/rework_act3/rework_act3.py [OUT.json]
"""
import json, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "library")
SRC = os.path.join(LIB, "src", "episodes", "ep01-act03.json")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep01-act03-v2.json")
a = json.load(open(SRC))
K = "public/sfx/kit/"
ACCENT, INK = "#FF4F2E", "#1E1A17"
BLUE = "#3D6BD6"
a["themeId"] = "LOK-033"
a["note"] = a.get("note", "") + " | v2 (29 Nov 2026): energy + harmony + art rework on LOK-033 Studio Cream: rework_act3.py."
for b in a["beats"]:
    b["assets"] = [x for x in b["assets"] if x != "LOK-009"]
    if "LOK-033" not in b["assets"]:
        b["assets"].append("LOK-033")
B = {b["id"]: b for b in a["beats"]}
pops, ticks = [], []


def add(b, *ids):
    for x in ids:
        if x not in b["assets"]:
            b["assets"].append(x)


# grounds: the dark paper desk becomes the cream desk (act 2 v2); blurs of a portrait or the chapel stay
for b in a["beats"]:
    g = b.get("ground")
    if g and g.get("kind") == "paper" and g.get("tone") == "dark":
        b["ground"] = {"kind": "paper"}

# ---- word times of Sam's take (NAR-003) in act seconds (2.4 s slate)
LEAD = 2.4
WORDS = [(t.strip(".,;?!\"'").lower(), x + LEAD, y + LEAD) for t, x, y in json.load(open(os.path.join(HERE, "..", "gate1_act3", "03_talk_final_words.json")))]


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
    ov.setdefault("chips", []).append(panel)
    (ticks if tick else pops).extend(at for _, at, _, _, _ in cs)
    add(b, "TXT-024")


ACC = {"accent": True}
SA = "A_manchester_talk"; SL = "17+18+19+20"; SB = "B_leaf_and_wax"; SS = "S_prism_world"; SD = "D_into_the_eye"
SP = "49+50+51"; SC = "C_carry_into_eye"; SQ = "61+62+63+64+65+66"; SK = "67+68"; SH = "H_wish_over_portrait"

# ---- BURST A (40-51): "He lists them, one by one" stacks on the page the list is on
t = word("one", 46.4)
chips(SL, 80, [("one by one", t, 1150, 760, {})], until=50.7)  # Gate 3 picture pass M1: its exit ends before the frozen-frame dive into B (51.2)
# p.34 had 5.4 s with no change (picture pass M5): two keyword chips on their spoken words
chips(SL, 72, [("careful", word("careful", 40.0), 1150, 640, {})], until=43.0)
chips(SL, 72, [("oddly", word("oddly", 44.0), 1150, 700, ACC)], until=46.3)
for n in B[SL]["props"]["notes"]:
    n.pop("accent", None)  # GREEN in small mono accent on cream is 2.8:1 (picture pass S1): ink

# ---- BURST B (51-74): set-up "to him" then the punch "a match." (thump)
t_him = word("him", 71.5)
chips(SB, 84, [("to him,", t_him, 1160, 640, {})], until=73.95)
chips(SB, 130, [("a match.", word("match", t_him), 1160, 760, ACC)], until=73.95)  # exits end by 74.4, before the push into the prism (picture pass M2)
for l in B[SB]["props"]["labels"]:
    if l.get("untilSec") == 22.62: l["untilSec"] = 22.2

# the picture hits with the thump (Gate 3 hit-check: the chip alone is 17% of the frame): the stage pops 1 -> 1.05 -> 1 on "match"
B[SB]["props"]["hitSec"] = round(word("match", t_him) - B[SB]["start"], 2)

# ---- the prism world: wash toward the cream ground (the dark prism photo stays a photo, not art; the strips are data)
w0 = B[SS]["props"]["worlds"][0]
w0["_"] = None; del w0["_"]
B[SS]["props"]["overlay"]["spectrum"]["tracks"]["count"]["color"] = "#FFF8EC"  # the count is typed over the dark photo: cream, not the cream theme's ink
# (the prism shot stays on its dark photo: colour is its subject, and Sam kept the dark Dalton shot dark in act 2; a taste call for Gate 2)
# the named colours slam in with ticks as the fills land; set-up before the turn
ticks.extend([round(B[SS]["start"] + x, 2) for x in (20.93, 21.55, 24.03)])
chips(SS, 72, [("what a scientist", word("what", 100.0), 1130, 170, {}), ("should", word("should", 100.0), 1130, 275, ACC)], until=102.05)  # its own line: it covered "ist" and ran past the safe area (picture pass M3)
B[SS]["props"]["overlay"]["spectrum"]["tracks"]["count"]["untilSec"] = 25.5  # the cream line leaves before the ground lightens at 100.3 (M6)

# ---- the turn: the prism opens the next shot (TRN-019 PrismSplit, 1 per act)
B[SD]["transitionIn"] = "prism"
B[SD]["transition"] = {"y": 540, "splitX": 760}
add(B[SD], "TRN-019")

# ---- BURST C (128-137): "some kind of blue", in its own colour (a story colour on a calm ground)
t = word("some", 132.5)
chips(SP, 96, [("some kind", t, 1130, 640, {}), ("of blue", word("kind", t, True), 1130, 770, {"color": BLUE})], until=word("blue", t, True) + 0.8)

# ---- C eye: the two verdicts land as chips
t = word("duller", 153.0)
chips(SC, 72, [("duller", t, 110, 900, ACC), ("more alike", word("more", t), 430, 900, {})], until=word("other", t, True) + 0.5)

# ---- 67+68 (a keyword breath): open an eye -> only two; the abstract plate behind (VIS-064, 1 per act)
t = word("open", 178.0)
chips(SK, 80, [("open an eye", t, 270, 700, {})], until=word("eye", t, True) + 0.5)
B[SK]["ground"] = {"kind": "art", "art": "abstract", "layout": "drift", "seed": 5, "soften": 0.5}
add(B[SK], "VIS-064")

# ---- H: his wish
t = word("dies", 188.0)
chips(SH, 64, [("after he dies", word("after", 187.5), 1340, 280, ACC)], until=word("dies", t, True) + 0.6)

# ---- period painting (Sam, 29 Nov 2026: "the ones you think are best for the video and goes with the story, style and mood")
# Wright of Derby, A Philosopher Lecturing on the Orrery (c. 1766, Derby Museum and Art Gallery; public domain, Wikimedia
# Commons File:Wright of Derby, The Orrery.jpg): a lecture evening by lamplight, the mood of "he stands up in front of
# the town's Society and reads out a paper". It shows the era, never evidence about Dalton, and says so on the tag.
sa = B[SA]
tp = word("stands", 22.0) - sa["start"]
sa["props"]["carry"].append({"srcId": "SRC-065", "file": "public/assets/sources/wright_orrery_1766.jpg", "size": [2400, 1684], "at": [1480, 470], "w": 640,
                              "atSec": round(tp, 2), "enter": "rise", "tilt": 2, "untilSec": 26.4, "exit": "sink",
                              "caption": "PAINTING · WRIGHT OF DERBY · c. 1766 · NOT DALTON'S TALK", "captionSize": 18})
add(sa, "SRC-065")
# the same painting, dimmed and lightly blurred, becomes the room behind the p.28 page (Sam, 29 Nov 2026: "Go with your
# recommendation"): replaces the blurred chapel ground of A2; the card sinks before the focus match, so the room carries on
a2 = B["A2_title_match"]
a2["ground"] = {"kind": "blur", "srcId": "SRC-065", "file": "public/assets/sources/wright_orrery_1766.jpg", "size": [2400, 1684], "focus": [0.5, 0.45], "blurPx": 16, "brightness": 0.55, "zoom": 1.12}
a2["props"]["quoteColor"] = "#FFF8EC"  # cream on the dimmed painting
a2["assets"] = [x for x in a2["assets"] if x != "SRC-044"]
add(a2, "SRC-065", "LOK-028")

# ---- Sam's Gate 3 notes (29 Nov 2026)
# the ring that lands on the eye covers the iris: measured on the full-size frame, iris centre (1129, 430), radius ~46
B[SK]["transition"]["toShape"] = [1081, 382, 96, 96, 48]
# Dalton's purple band is drawn as "blue much darkened" (p.31, fact-check 8b); the viewer hears "purple", so the band says so
B[SS]["props"]["overlay"]["spectrum"]["labels"].append({"text": "PURPLE · “BLUE MUCH DARKENED”", "atSec": 24.03, "x": 1245, "y": 714, "size": 22})

# ---- E_dark_room is act 4's first frame (picture pass M4): LOK-009 graphite room, no running head, so the join is one picture
B["E_dark_room"]["themeId"] = "LOK-009"
B["E_dark_room"]["props"]["plaster"] = 0
add(B["E_dark_room"], "LOK-009")
a["runningHead"]["untilSec"] = B["E_dark_room"]["start"]

# ---- sound plan (ENERGY 6; kit files from G: 6_Sounds, checked at Gate 3): pops under chips, ticks under the named colours,
# the one thump on "a match.", paper under the painting, a swish into the prism. The act's one sub and riser stay in the cue sheet.
seen = sorted(set(round(t, 2) for t in pops))
_pv, _last = [], []
for t in seen:  # a pop file never repeats within the last two pops (sound-pass rule V)
    v = next(x for x in (1, 2, 3) if x not in _last[-2:])
    _last.append(v)
    _pv.append({"id": "SFX-026", "file": f"{K}tactile/soft_pop_v{v}.wav", "atSec": t, "volumeDb": -25.0})
a["audio"] += _pv
a["audio"] += [{"id": "SFX-018", "file": f"{K}mechanical/stopwatch_tick_v{1 + i % 2}.wav", "atSec": t, "volumeDb": -27.0} for i, t in enumerate(sorted(set(ticks)))]
a["audio"] += [
    {"id": "SFX-005", "file": "public/sfx/muted-thump.wav", "atSec": round(word("match", 71.5) - 0.16, 2), "volumeDb": -22.0},  # the file peaks 0.16 s in
    {"id": "SFX-016", "file": K + "tactile/paper_move.wav", "atSec": round(sa["start"] + tp, 2), "volumeDb": -26.0},  # the painting lifts in
    {"id": "SFX-024", "file": K + "whoosh/air_swish_v3.wav", "atSec": round(B[SD]["start"] - 0.05, 2), "volumeDb": -22.0},  # the prism fan
]
# ---- Gate 3 sound-pass fixes (29 Nov 2026, scripts/sound-pass.py): same-file repeats get another variant, quiet textures that
# the pass says may be lost are raised to the texture band, and the 161.85 swish leads its cut by 0.2 s
def fix(t, **kw):
    hit = [c for c in a["audio"] if abs(c["atSec"] - t) < 0.015]
    assert len(hit) == 1, (t, hit)
    c = hit[0]
    if "file" in kw: c["file"] = kw.pop("file")
    c.update(kw)
fix(20.77, volumeDb=-24.0)                                    # pencil, was -29.4 dB vs the voice
fix(29.40, file=K + "tactile/page_turn.wav", volumeDb=-14.0)  # was the same paper_move 4.6 s after the painting's, and -35.6 dB (page_turn is a quiet file: -11 dB vs the voice at 0 dB)
fix(40.31, volumeDb=-20.0)                                    # pages_move, was -31.6 dB
fix(95.43, volumeDb=-24.0); fix(96.05, volumeDb=-24.0)
fix(98.53, file=f"{K}mechanical/stopwatch_tick_v3.wav", volumeDb=-24.0)
fix(156.25, file=f"{K}tactile/soft_pop_v3.wav")
fix(180.28, file=f"{K}tactile/soft_pop_v1.wav")
fix(189.41, file=f"{K}tactile/soft_pop_v2.wav")
fix(161.85, atSec=161.60)
a["audio"].sort(key=lambda c: c["atSec"])
for c in a["audio"]:
    for b in a["beats"]:
        if b["start"] <= c["atSec"] < b["end"] and c["id"] in ("SFX-026", "SFX-018", "SFX-005", "SFX-016", "SFX-024"):
            add(b, c["id"])

json.dump(a, open(OUT, "w"), indent=1, ensure_ascii=False)
print("ok", OUT, len(a["beats"]), "shots;", len(pops), "pops;", len(ticks), "ticks")
