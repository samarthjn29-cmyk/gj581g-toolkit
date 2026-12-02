"""WCL-E02 act 1 'The opened eye': the Gate 2 act file (src/episodes/ep02-act01.json) from the approved Gate 1 beat
sheet (gate1_act1/act1_rows.json, 81 beats, 0-200.60 s; generator beats_act1.py; Sam, 2 Dec 2026: NEW-1..5 registered
as VIS-079, VIS-080, VIS-081, SRC-074, SRC-075; NEW-6 Monocle Egg retired), the Director's plan
(director/ep02-act01_plan.md, 22 shots A-V) and the on-screen fact-check (gate1_act1/gate1_act1_onscreen_factcheck.md,
every FIX applied: NO BIGGER THAN ABOUT 1 MM, the rice drawn 6.5 x 2.2 mm against the 1 mm speck so TO SCALE holds,
ALMOST SKY-BLUE, FLUIDS CLEAR, FELL TO DNA FROM A SPECK, the LW quote whole under a LATER slip with the PART COVERED tag,
the retina an arc round the back only (VIS-081), no figure numbers on any plate (captions off), A POCKET WATCH · 1820–21).
Narration NAR-008 (01_fragments_paced160, 198.06 s) from 0.00 s, then 2.54 s of music alone.
Theme LOK-036 Rose Clay; LOK-037 Forest on B and J (the science shots), each entered through a designed transition.

Gate 2 changes from the plan (components only, every one a registered piece; see the brief for the reasons):
  - D and N: CutoutRig (VIS-034) with the SRC-004 print on its own blur (LOK-028) in place of ParallaxCutout (VIS-004):
    ParallaxCutout fixes the card at the right with a 112 px headline and has no marks, so neither the left-third landing
    nor the ring on the spectacles can be built with it;
  - L and U are two shots each (a cut between two identical frames): L1 the question (KineticLine on the blank laid
    plate) and L2 the geranium plate drawing in; U1 the question (KineticLine on the softened geranium plate) and U2 the
    plate with its roundel;
  - P: ObjectEntrance (VIS-058) on the watch-glass plate as its ground (the plate slides to the left half, view "left");
    the drawn glass lifting off the watch (VIS-034) needs a drawn-glass cut-out that is not registered, so the watch's
    own crystal takes a glint (VIS-058 action) on 'pocket watch's face' instead; no GLASS DRAWN tag (nothing drawn);
  - T is two shots: T1 the speck (A's framing), T2 SplitComparisonCard (VIS-008) with two drawn plate panels (the new
    `plate` panel); a hard cut on 'Two famous guesses' stands in for the pull-back (CinemaFX dollies run the whole shot);
  - E: the coats' vermilion drains on 'filtering out the red' (one wash per part: VIS-081 cannot darken a wash in place);
  - A's dateline reads 1995 · LONDON · CAMBRIDGE (TXT-011 adds parts after the first);
  - LOK-016 (CandleFlicker, FootagePlate's) is not used: the candle on the geranium plate is the plate's own glaze (VIS-080).
Component additions for this act (library, 2 Dec 2026): ShotOverlay `labels` (TXT-010) and `tag` (TXT-011);
ScaleCompare layout "beside" + `tag`; LabBench glass label `at`; SplitComparisonCard `plate` panels; EngravingPlate view
"left" for single plates.
Music beds (MUS-016/017/018, MUS-011 sweeps) are listed per shot and in `music` (Gate 3 mixes them: mix-act-bed.py);
SFX cues are in `audio` with their registered files (Drive-only on this box: staged at Gate 3).
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act1/make_act1.py [OUT.json]"""
import json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
G1 = os.path.join(HERE, "..", "gate1_act1")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act01.json")
ROWS = {r[0]: r for r in json.load(open(os.path.join(G1, "act1_rows.json")))}
CUTS = {c[0]: c[4] for c in json.load(open(os.path.join(G1, "act1_cuts.json")))}
BEAT = {k: (float(r[2]), float(r[3])) for k, r in ROWS.items()}
ACT_END = BEAT["E02-A1-81"][1]
assert len(ROWS) == 81 and abs(ACT_END - 200.60) < 0.01
VOICE_SEC = 198.06  # ffprobe of public/episodes/wcl-e02/01_fragments_paced160.mp3 (198.060 s)
WORDS = [(t.strip(".,;?!\"'").lower(), x, y) for t, x, y in json.load(open(os.path.join(HERE, "..", "voice", "01_fragments_paced160_words.json")))]


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


def ids(beats):
    out = []
    for b in beats:
        for col in list(range(8, 16)) + [18]:
            for x in str(ROWS[b][col] or "").split(","):
                x = x.strip()
                if re.fullmatch(r"[A-Z]{3}-\d{3}", x) and x not in out:
                    out.append(x)
    return out


TRN = {"match": "TRN-015", "flood": "TRN-021", "morph": "TRN-009", "ink": "TRN-005", "lens": "TRN-017", "draft": "TRN-002",
       "prism": "TRN-019", "band": "TRN-011", "pageturn": "TRN-020", "block": "TRN-012", "iris": "TRN-023", "slide": "TRN-007",
       "dive": "TRN-022", "tear": "TRN-026", "cut": "TRN-001"}
B = lambda *n: [f"E02-A1-{k:02d}" for k in n]
SRC = "public/assets/sources/"
ROSE, FOREST = "LOK-036", "LOK-037"
PIG = {"prussian": "#1550A8", "vermilion": "#E5432B", "rose": "#E77B86", "amber": "#E8A93A", "laid": "#F4EAD5"}
SKY, RED = "#86B5E8", "#C8402F"  # Dalton's reported colours (1798 pp. 29-30), as in WCL-E01 (data colours, never the accent)
YOUNG_LABEL = "YOUNG: NO “RED” FIBRES"
shots = []
cues = []  # (id, atSec, volumeDb, extra)


def shot(beats, sid, component, props, transitionIn, drop=(), extra=(), **kw):
    assert all(CUTS[b] == sid[0] for b in beats), (sid, beats)
    s, e = BEAT[beats[0]][0], BEAT[beats[-1]][1]
    r = lambda x: round(x - s, 2)
    assets = [x for x in ids(beats) if x not in drop and not x.startswith("TRN-")]
    for x in [TRN[transitionIn]] + (["TRN-001"] if len(beats) > 1 else []) + list(extra):
        if x not in assets:
            assets.append(x)
    d = {"id": sid, "beats": beats, "start": s, "end": e, "component": component, "assets": assets,
         "props": props(r) if callable(props) else props, "beatTimes": [[b, BEAT[b][0], BEAT[b][1]] for b in beats],
         "transitionIn": transitionIn}
    for k, v in kw.items():
        d[k] = v(r) if callable(v) else v
    if d.get("themeId") and d["themeId"] not in assets:
        assets.append(d["themeId"])
    if "ground" in d:
        gid = {"blur": "LOK-028", "paper": "LOK-027", "inset": "LOK-029"}.get(d["ground"]["kind"], "VIS-078")
        if gid not in assets:
            assets.append(gid)
    if "fx" in d and "VIS-073" not in assets:
        assets.append("VIS-073")
    shots.append(d)
    return d


def ov(d):
    return d.setdefault("overlay", {})


def need(d, *xs):
    for x in xs:
        if x not in d["assets"]:
            d["assets"].append(x)


def labels(d, *ls):
    """mono tags (TXT-010) in act seconds: (text, at, x, y, opts)"""
    s = d["start"]
    for text, at, x, y, o in ls:
        assert d["start"] - 0.5 <= at <= d["end"], f"{d['id']}: label '{text}' at {at} outside the shot"
        spec = {"text": text, "atSec": round(at - s, 2), "x": x, "y": y, **{k: (round(v - s, 2) if k == "untilSec" else v) for k, v in o.items()}}
        ov(d).setdefault("labels", []).append(spec)
    need(d, "TXT-010")


def honesty(d, text, at=None, y=84, x=1800):
    """the shot's honesty tag, top right (the dateline owns the top left), mono 22 on the chip"""
    labels(d, (text, d["start"] + 0.4 if at is None else at, x, y, {"align": "right", "size": 22}))


def dateline(d, parts, until=None):
    s = d["start"]
    t = {"parts": [{"text": p, "atSec": round(a - s, 2)} for p, a in parts], "at": "corner"}
    if until is not None:
        t["untilSec"] = round(until - s, 2)
    ov(d)["tag"] = t
    need(d, "TXT-011")


def chips(d, size, cs, until=None, maxw=None, strike_before=False):
    s = d["start"]
    for t, at, x, y, ex in cs:
        room = maxw or (1800 - x)
        size = min(size, int(room / (0.53 * len(t) + 0.8)))
        assert d["start"] - 0.3 <= at <= d["end"], f"{d['id']}: chip '{t}' at {at} outside the shot"
    assert sum(1 for *_, ex in cs if ex.get("accent")) <= 1, f"{d['id']}: one accent chip per panel"
    panel = {"size": size, "chips": [{"text": t, "atSec": round(at - s, 2), "x": x, "y": y, **{k: (round(v - s, 2) if k == "strikeSec" else v) for k, v in ex.items()}} for t, at, x, y, ex in cs]}
    if until is not None:
        assert d["start"] < until <= d["end"] + 0.01, f"{d['id']}: until {until} outside the shot"
        panel["untilSec"] = round(until - s, 2)
        panel["exitSec"] = 0.3
    ov(d).setdefault("chips", []).append(panel)
    need(d, "TXT-024")
    for _, at, *_ in cs:
        cue("SFX-026", at, -25.0)


def quote(d, words, at, x, y, src, size=56, until=None, step=0.12, src_xy=None):
    """a verbatim quote (TXT-025), word by word from `at`, its source on a mono chip under it"""
    s = d["start"]
    ws = words.split()
    q = {"lines": [{"x": x, "y": y, "words": [{"text": w, "atSec": round(at - s + i * step, 2)} for i, w in enumerate(ws)]}],
         "source": {"text": src, "atSec": round(at - s + len(ws) * step + 0.2, 2), "x": (src_xy or (x, y + size + 40))[0], "y": (src_xy or (x, y + size + 40))[1]},
         "size": size}
    if until is not None:
        q["untilSec"] = round(until - s, 2)
    ov(d).setdefault("quotes", []).append(q)
    need(d, "TXT-025")


def cue(sid, at, db, **extra):
    """a sound cue in act seconds; `dur` becomes the Cue's endSec (an act time, as Episode's Sound reads it)"""
    if "dur" in extra:
        extra["endSec"] = round(at + extra.pop("dur"), 2)
    cues.append((sid, round(at, 2), db, extra))


def END(d, k=0.45):
    return round(d["end"] - k, 2)


TOP_LEFT = (120, 130)
NAME_Y = (830, 888, 946)

# ================================================================ A · SPECK (0.00-9.62): the hook, a speck, a team, a year
a = shot(B(1, 2, 3, 4), "A_speck", "EngravingPlate", lambda r: {
    "scene": "speck", "view": "speck", "startSec": -2, "inkOnly": True,
    "washes": {"tweezers": {"inSec": r(2.32)}, "slide": {"inSec": r(2.5)}, "slideLabel": {"inSec": r(2.7)}, "speck": {"inSec": r(7.12)}},
    "speck": {"lens": {"atSec": r(7.12), "at": [700, 380], "r": 150}}},
    "cut", focus=[640, 470], fx={"dust": {"count": 18, "opacity": 0.22, "color": "#7A4526"}})
a["transitionIn"] = "cut"
dateline(a, [("1995", 0.0), ("LONDON · CAMBRIDGE", 2.32)])
honesty(a, "ILLUSTRATION")
labels(a, ("DAVID HUNT", 4.30, 1800, NAME_Y[0], {"align": "right", "size": 26, "settle": True}),
       ("JOHN MOLLON", 5.26, 1800, NAME_Y[1], {"align": "right", "size": 26, "settle": True}),
       ("PUBLISHED 1995", 6.26, 1800, NAME_Y[2], {"align": "right", "size": 26}))
cue("SFX-017", 0.05, -24.0, file="public/sfx/kit/tactile/pencil_stroke.wav")
for t_ in (2.32, 4.30, 5.26, 6.26):
    cue("SFX-026", t_, -25.0)

# ================================================================ B · SCALE (9.62-17.56): a millimetre made visible (Forest)
b = shot(B(5, 6, 7), "B_scale", "ScaleCompare", lambda r: {
    "layout": "beside", "pxPerMm": 130, "head": True,
    "ladder": [{"name": "A GRAIN OF RICE", "sizeUm": 6500, "widthUm": 2200, "shape": "grain", "at": [1330, 500], "atSec": r(12.76)},
               {"name": "THE SPECK", "sizeUm": 1000, "shape": "speck", "at": [600, 470], "atSec": -1}],
    "names": False, "ruler": {"y": 700, "x0": 300, "mm": 10},
    "subjectColor": PIG["amber"], "subjectTo": {"color": PIG["rose"], "atSec": r(15.50)},
    "tag": "TO SCALE · ILLUSTRATION"},
    "match", focus=[640, 470], themeId=FOREST)
chips(b, 56, [("no bigger than about a millimetre", 11.20, 150, 150, {})])
chips(b, 64, [("a grain of rice", 12.76, 1060, 230, {})])
chips(b, 56, [("part of a man's eye", 15.50, 240, 570, {"accent": True})])
cue("SFX-020", 9.47, -22.0, file="public/sfx/kit/whoosh/low_whoosh_v1.wav")

# ================================================================ C · MARGIN (17.56-31.85): 1844 to 1995, the guess about to fall, the screen
c = shot(B(8, 9, 10, 11, 12, 13), "C_margin", "EngravingPlate", lambda r: {
    "scene": "speck", "view": "wide",
    "speck": {"dates": {"atSec": 0.5, "countSec": r(20.6), "lockSec": r(21.94)}},
    "drainSec": r(26.64), "roundel": {"srcId": "SRC-017", "file": SRC + "rgb_pixels_mixkit258.mp4", "openSec": r(29.33)}},
    "flood", transition={"color": PIG["rose"], "at": [640, 470], "r0": 60}, extra=["SRC-017"])
chips(c, 72, [("kept dried, in air", 19.98, 120, 130, {})], until=23.66)
labels(c, ("TODAY · A SCREEN, CLOSE UP", 29.60, 1150, 335, {"align": "right", "size": 24}))
honesty(c, "ILLUSTRATION")
cue("SFX-015", 21.94, -24.0)
cue("SFX-005", 21.96, -22.0)
cue("SFX-016", 26.90, -24.0, file="public/sfx/kit/tactile/paper_move.wav")
cue("SFX-026", 29.33, -25.0)

# ================================================================ D · DALTON (31.85-43.33): the man, the old answer, the real one
DALTON = {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [620, 540], "w": 540}
d = shot(B(14, 15, 16, 17, 18), "D_dalton", "CutoutRig", lambda r: {
    "finish": "paper", "lightFrom": "top-left",
    "objects": [dict(DALTON, atSec=-1, rest=-1.5, marks=[{"kind": "ring", "at": [470, 385], "r": 120, "atSec": r(37.14)}])]},
    "morph", drop=("VIS-004",), extra=["VIS-034"],
    transition={"fromShape": [1350, 351, 340, 340, 170], "toShape": [620, 540, 560, 690, 6], "fill": False},
    ground={"kind": "blur", "srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "focus": [0.5, 0.35], "blurPx": 34, "brightness": 0.5})
labels(d, ("JOHN DALTON · 1834", 32.89, 620, 916, {"align": "center", "size": 26, "settle": True}),
       ("“THE CHEMISTRY OF JOHN DALTON'S", 38.33, 1010, 300, {"size": 26, "lines": ["COLOR BLINDNESS” · SCIENCE · 1995"]}))
chips(d, 72, [("a colour your screen", 40.53, 1010, 560, {}), ("can't show", word("show", 41.0), 1010, 670, {"accent": True})])

# ================================================================ E · BLUE GUESS (43.33-49.98): Dalton's guess as a wash
EYE_E = {"scene": "eye", "caption": False, "inkOnly": True}
e = shot(B(19, 20, 21), "E_blue_guess", "EngravingPlate", lambda r: dict(EYE_E, washes={
    "coats": {"inSec": 0.2, "outSec": r(48.00)},
    "lens": {"inSec": 0.3},
    "vitreous": {"inSec": r(46.94), "color": "prussian", "opacity": 0.8}}),
    "ink", transition={"at": [600, 400], "tint": PIG["prussian"]}, fx={"dolly": {"to": 1.03, "x": 1000, "y": 520}})
labels(e, ("DALTON'S GUESS", 44.25, 120, 140, {"size": 40}))
honesty(e, "ILLUSTRATION · SIMPLIFIED")
cue("SFX-017", 43.40, -24.0, file="public/sfx/kit/tactile/marker_stroke.wav")
cue("SFX-016", 46.94, -24.0, file="public/sfx/kit/tactile/pages_move.wav")

# ================================================================ F · YOUNG'S PAGE (49.98-55.40): page 1 of 3, lifted
Y7 = "young1807_v2_p315"
f = shot(B(22, 23), "F_young_page", "PageStage", lambda r: {
    "srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "imgSize": [2262, 3074], "mode": "lift",
    "cols": [1040, 2000], "width": 1500, "frames": [{"atSec": 0, "y": 2600}],
    "lift": {"box": [1040, 2509, 960, 236], "atSec": 0.3, "w": 1560, "at": [960, 470]},
    "highlights": [{"box": [1205, 2602, 263, 58], "atSec": r(52.28)}],
    "source": "YOUNG · 1807 · VOL. 2 · P. 315"},
    "lens", transition={"durSec": 0.7, "blur": 14},
    ground={"kind": "blur", "srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "size": [2262, 3074], "focus": [0.7, 0.85], "blurPx": 30, "brightness": 1.0, "wash": 0.5})
labels(f, ("THOMAS YOUNG", 50.90, 210, 720, {"size": 30, "settle": True}))
cue("SFX-003", 49.98, -24.0, file="public/sfx/kit/mechanical/shutter_click.wav")
cue("SFX-006", 50.40, -24.0)
cue("SFX-026", 50.90, -25.0)

# ================================================================ G · RETINA (55.40-65.65): what Young thought was missing
g = shot(B(24, 25, 26, 27), "G_retina", "EngravingPlate", lambda r: dict(EYE_E, washes={
    "lens": {"inSec": -1},
    "vitreous": {"inSec": -2, "color": "prussian", "opacity": 0.8},
    "retina": {"inSec": r(58.74), "color": "vermilion", "opacity": 0.95}}),
    "draft", transition={"angle": 8, "dir": "right"})
chips(g, 64, [("Thomas Young", word("young", 56.0), 120, 340, {})], until=word("retina") - 0.2)
quote(g, "“…calculated to perceive red”", 61.16, 120, 150, "YOUNG · 1807", size=56)
chips(g, 72, [("fair guess", 64.72, 120, 340, {"accent": True})])
honesty(g, "YOUNG'S GUESS · ILLUSTRATION · SIMPLIFIED")
cue("SFX-017", 54.90, -24.0, file="public/sfx/kit/tactile/pencil_stroke.wav")

# ================================================================ H · PRISM (65.65-72.93): Dalton's own words, the red end dims
FULL = [[400, 1], [700, 1]]
DIM = [[400, 1], [570, 1], [610, 0.6], [650, 0.34], [700, 0.3]]
h = shot(B(28, 29, 30), "H_prism", "SpectrumStrip", lambda r: {
    "engraved": {"prismAt": [300, 470], "dimSec": r(70.51), "dimTo": 0.33, "bracketSec": r(70.51) + 0.4}},
    "prism", transition={"y": 540, "splitX": 760}, extra=["TEX-009"])
quote(h, "“little more than a shade, or defect of light”", 69.49, 160, 680, "DALTON · 1798 · P. 31", size=56, step=0.1)
cue("SFX-024", 65.57, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ I · BOOKS (72.93-75.67): most people went with it
STUDY_BOOKS = {"label": YOUNG_LABEL, "front": True}  # Director/Designer: one full label (the front book), the rest period-plain with slips
i_ = shot(B(31), "I_books", "EngravingPlate", lambda r: {
    "scene": "study", "view": "shelf", "study": {"books": dict(STUDY_BOOKS, labelSec=r(73.23), slipSec=r(word("went", 74.0))), "props": True}},
    "band", transition={"dir": "up", "tone": "paper"})
honesty(i_, "ILLUSTRATION")
cue("SFX-024", 72.85, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", 74.63, -25.0)

# ================================================================ J · THE SPECK SPEAKS (75.67-99.28): the turn (Forest)
J0 = BEAT["E02-A1-32"][0]
HUNT = {"cite": "HUNT ET AL. · SCIENCE · 1995 · P. 985", "quote": "a LW but no MW opsin gene is present", "cover": "but no MW", "slip": "LATER",
        "underline": "LW", "gloss": "LW = THE LONG-WAVE (“RED”) PIGMENT GENE"}
j = shot(B(32, 33, 34, 35, 36, 37, 38, 39, 40), "J_speck_speaks", "EngravingPlate", lambda r: {
    "scene": "speck", "view": "speck", "panTo": "margin", "panSec": r(78.85), "panDur": 2.4,
    "speck": {"strandSec": r(79.6), "copiesSec": r(82.83), "copies": 6, "flapSec": r(86.67),
              "card": dict(HUNT, typeSec=r(86.83), underlineSec=r(88.73), glowSec=r(90.85)),
              "slots": {"riseSec": r(94.11), "label": "LW", "breatheSec": r(97.84)}}},
    "pageturn", transition={"durSec": 0.8, "hinge": "left"}, themeId=FOREST, extra=["SRC-074", "SRC-070"])
dateline(j, [("1995", 75.97)], until=78.6)
chips(j, 64, [("the pigment genes", 80.61, 480, 110, {})], until=86.3)
chips(j, 48, [("Thomas Young", word("young", 89.0), 480, 110, {})], until=90.5)
labels(j, ("QUOTED FROM THE PAPER · PART COVERED", 86.83, 760, 900, {"size": 22, "untilSec": 93.9}),
       ("QUOTED FROM THE PAPER · PART COVERED", 95.1, 200, 900, {"size": 22}))
honesty(j, "ILLUSTRATION · SIMPLIFIED")
cue("SFX-016", 75.67, -22.0, file="public/sfx/kit/tactile/page_turn.wav")
cue("SFX-018", 82.83, -30.0, file="public/sfx/kit/mechanical/ticker_run.wav", dur=2.4)
cue("SFX-016", 86.67, -24.0, file="public/sfx/kit/tactile/paper_move.wav")
cue("SFX-027", 86.83, -26.0, file="public/sfx/kit/mechanical/typewriter_run_v1.wav", dur=1.4)
cue("MUS-015", 88.35, -22.0, dur=2.5, fadeInSec=0.2)
cue("SFX-025", 90.85, -18.0, file="public/sfx/kit/mechanical/sub_impact_v1.wav")

# ================================================================ K · WRONG (99.28-104.78): Young's guess falls
k = shot(B(41, 42), "K_wrong", "EngravingPlate", lambda r: {
    "scene": "study", "view": "shelf", "study": {"books": dict(STUDY_BOOKS, slipSec=-5, strikeSec=r(100.36), toppleSec=r(103.02)), "props": True}},
    "block", transition={"color": PIG["vermilion"], "side": "right"}, extra=["TXT-020"])
honesty(k, "ILLUSTRATION")
cue("SFX-024", 99.20, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-028", 103.55, -22.0, file="public/sfx/kit/pixabay/page_turn_book_v1.wav")

# ================================================================ L · NEW PLATE (104.78-126.04): the hinge question, then the flower
BLANK = {"kind": "art", "art": "engraving", "scene": "geranium", "builtSec": -1000, "plate": {"inscription": {"left": "1844", "right": "1995", "opacity": 0.4}}}  # the plate before a line is cut: laid paper and its plate mark
l1 = shot(B(43, 44), "L1_question", "KineticLine", lambda r: {
    "ink": True, "lines": [{"text": "How does it reach 1995?", "atSec": r(106.25), "untilSec": r(109.79) - 0.75}]},
    "pageturn", transition={"durSec": 0.8, "hinge": "left"}, ground=BLANK, extra=["VIS-078"])
cue("SFX-016", 104.78, -22.0, file="public/sfx/kit/tactile/pages_move.wav")

l2 = shot(B(45, 46, 47, 48, 49, 50, 51), "L2_geranium", "EngravingPlate", lambda r: {
    "scene": "geranium", "startSec": 0.31, "inkOnly": True,
    "washes": {"petals": {"inSec": r(112.15)}, "centres": {"inSec": r(112.15) + 0.2}, "leaves": {"inSec": r(112.35)},
               "zones": {"inSec": r(112.35) + 0.3}, "stems": {"inSec": r(112.35) + 0.1}, "buds": {"inSec": r(112.35) + 0.2}},
    "geranium": {"flapSec": r(117.01), "daySec": r(119.79) - 0.4, "dayColour": SKY, "candleSec": r(121.16), "candleColour": RED, "candlestick": [200, 840]}},  # dayHold left off: the opening IS the flower head, so a held sky-blue would show the flower blue by candlelight (Dalton 1798: red)
    "cut", drop=("LOK-016",),
    fx=lambda r: {"rays": {"x": 200, "y": 530, "angle": -30, "spread": 300, "opacity": 0.15, "color": "#FFD9A0", "atSec": r(121.16)}})
chips(l2, 72, [("a pink geranium", 112.15, 1100, 200, {})], until=116.6)
chips(l2, 64, [("to him, by day:", 119.40, 1200, 700, {}), ("almost sky-blue", 119.79, 1200, 800, {"color": SKY})], until=121.0)
quote(l2, "“what I called red”", 123.76, 1200, 700, "DALTON · 1798", size=60)
honesty(l2, "ILLUSTRATION")
labels(l2, ("REPORTED COLOURS", 117.0, 1800, 130, {"align": "right", "size": 22}))
cue("SFX-017", 110.09, -24.0, file="public/sfx/kit/tactile/marker_stroke.wav")
cue("SFX-016", 117.01, -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ M · BENCH: THE GUESS (126.04-130.44): demonstration beat 1
GER = {"srcId": "SRC-013", "file": SRC + "geranium_stang_flowerhead_cutout.png", "size": [1185, 769], "at": [700, 620], "w": 440}
LEAF = {"srcId": "SRC-014", "file": SRC + "laurel_runicearth_leaf_cutout.png", "size": [800, 700], "at": [1180, 640], "w": 330}
BENCH_LABEL = [(180, 800), (180, 900)]  # Director/Designer: labels on the bench front, never on the wall's pictures
BLUE = [0.22, 0.42, 0.95]  # a blue filter's transmission (approximate: tagged SIMULATED)
STUDY_GROUND = lambda r, drain=None: {"kind": "art", "art": "engraving", "scene": "study", "soften": 0.3,
                                      "plate": {"view": "wide", **({"washes": {"framedVitreous": {"outSec": drain}}} if drain is not None else {})}}
m = shot(B(52, 53), "M_bench_guess", "LabBench", lambda r: {
    "style": "engraving", "wall": "ground", "tag": "RE-STAGED · SIMULATED", "tagAtSec": 0.6,
    "objects": [dict(GER, atSec=-1, rest=-3), dict(LEAF, atSec=-1, rest=4)],
    "glasses": [{"at": [700, 650], "rx": 150, "tint": BLUE, "fluid": 0.6, "inSec": r(127.10), "from": "left",
                 "label": {"text": "DALTON'S GUESS: A BLUE FLUID", "atSec": r(127.32), "at": BENCH_LABEL[0]}}]},
    "match", focus=[700, 640], ground=lambda r: STUDY_GROUND(r), extra=["TEX-005"],
    fx={"rack": {"atSec": 0, "from": 7, "to": 0, "sec": 0.8}})
cue("SFX-028", 128.00, -22.0, file="public/sfx/kit/pixabay/glass_clink.wav")

# ================================================================ N · THE REQUEST (130.44-135.04)
n = shot(B(54, 55), "N_request", "CutoutRig", lambda r: {
    "finish": "paper", "lightFrom": "top-left",
    "objects": [dict(DALTON, atSec=-1, rest=-1.5, marks=[{"kind": "ring", "at": [470, 385], "r": 120, "atSec": r(word("eyes", 132.0))}])]},
    "iris", drop=("VIS-004",), extra=["VIS-034"],
    ground={"kind": "blur", "srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "focus": [0.5, 0.35], "blurPx": 34, "brightness": 0.5})
labels(n, ("JOHN DALTON · 1834", 130.6, 620, 916, {"align": "center", "size": 26}))
dateline(n, [("MANCHESTER · 1844", 133.54)])
chips(n, 64, [("examined, after he died", word("examined", 132.5), 1010, 560, {})])
cue("SFX-026", 133.54, -25.0)

# ================================================================ O · RANSOME (135.04-139.86): his doctor; the empty bench in his study
o = shot(B(56, 57), "O_ransome", "LabBench", lambda r: {
    "style": "engraving", "wall": "ground", "tag": "ILLUSTRATION", "tagAtSec": 0.5, "objects": [],
    "props": [{"kind": "watchglass", "at": [560, 700], "w": 220}, {"kind": "watchglass", "at": [830, 730], "w": 170},
              {"kind": "scalpel", "at": [1090, 700], "w": 260, "rot": -8}, {"kind": "casebook", "at": [1360, 690], "w": 230, "rot": 4}]},
    "band", transition={"dir": "down", "tone": "dark"}, extra=["TEX-005"],
    ground={"kind": "art", "art": "engraving", "scene": "study", "plate": {"view": "wide"}})
dateline(o, [("MANCHESTER · 1844", 135.04)])
chips(o, 64, [("his doctor,", word("doctor", 135.5), 1180, 800, {}), ("Joseph Ransome", 137.10, 1180, 890, {"accent": True})])
cue("SFX-024", 134.96, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ P · WATCH-GLASS (139.86-150.38): the hero object, then what it is
CLEAR_GLASS = {"glass": {"color": "cyanWhite", "opacity": 0.6}}  # a clear glass's faint tint (never blue: it must not read as the blue fluid)
WATCH = {"srcId": "SRC-075", "file": SRC + "pocketwatch_roskell1820_met199408_cutout.png", "size": [1007, 1371]}
p = shot(B(58, 59, 60, 61), "P_watch_glass", "ObjectEntrance", lambda r: {
    "objects": [dict(WATCH, at=[1610, 540], w=340, rot=4, atSec=r(144.18), enter={"kind": "slide", "from": "right", "sec": 0.9},
                     action={"kind": "glint", "atSec": r(148.88)}, label={"text": "A POCKET WATCH · 1820–21", "atSec": r(145.4)}, shape="solid")]},
    "match", focus=[960, 560], drop=("VIS-034",), extra=["SRC-075", "MOT-015"],
    ground=lambda r: {"kind": "art", "art": "engraving", "scene": "glass", "plate": {"view": "plate", "panTo": "left", "panSec": r(144.18), "panDur": 0.9, "washes": CLEAR_GLASS}})
chips(p, 72, [("Joseph Ransome", word("ransom", 140.0), 120, 150, {}), ("Dalton's doctor", word("ransom", 140.0) + 0.35, 120, 250, {})], until=141.3)
chips(p, 80, [("one eye", 141.44, 120, 150, {}), ("watch-glasses", word("watch", 142.0), 560, 150, {"accent": True})], until=144.0)
chips(p, 72, [("small", 145.16, 120, 860, {}), ("shallow", word("shallow", 145.0), 380, 860, {}), ("curved", word("curved", 145.0), 720, 860, {})])
honesty(p, "ILLUSTRATION")
chips(p, 56, [("the glass over its face", 148.88, 1000, 180, {})])
ov(p)["marks"] = [{"kind": "ring", "atSec": round(148.88 - p["start"], 2), "at": [1624, 592], "r": 140},
                  {"kind": "leader", "atSec": round(149.2 - p["start"], 2), "at": [1482, 592], "to": [905, 560]}]
cue("SFX-026", round(144.18 + 0.9, 2), -24.0)
cue("SFX-028", 148.95, -26.0, file="public/sfx/kit/pixabay/glass_clink_wine.wav")

# ================================================================ Q · PELLUCID (150.38-154.79): page 2 of 3, the one lit line
Q = shot(B(62, 63), "Q_pellucid", "PageStage", lambda r: {
    "srcId": "SRC-067", "file": SRC + "henry1854_p202.jpg", "imgSize": [1600, 2804], "mode": "spotlight",
    "cols": [255, 1590], "width": 1500, "frames": [{"atSec": 0, "y": 1300}],
    "spot": {"box": [267, 1284, 1159, 60], "atSec": r(152.22) - 0.3},
    "highlights": [{"box": [560, 1284, 370, 60], "atSec": r(152.22)}],
    "covers": [{"box": [255, 255, 1340, 250]}], "coverColor": "#E4D6AC",
    "source": "HENRY · 1854 · P. 202"},
    "slide")
cue("SFX-024", 150.30, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-006", 150.95, -24.0)

# ================================================================ R · BENCH: CLEAR (154.79-160.59): demonstration beat 2
R_ = shot(B(64, 65), "R_bench_clear", "LabBench", lambda r: {
    "style": "engraving", "wall": "ground", "tag": "RE-STAGED · SIMULATED", "tagAtSec": -1,
    "objects": [dict(GER, atSec=-1, rest=-3), dict(LEAF, atSec=-1, rest=4)],
    "glasses": [{"at": [300, 680], "rx": 130, "tint": BLUE, "fluid": 0.6, "inSec": -2, "outSec": r(159.6), "to": "left",
                 "label": {"text": "DALTON'S GUESS: A BLUE FLUID", "atSec": -1, "strikeSec": r(158.73), "inkStrike": True, "at": BENCH_LABEL[0]}},
                {"at": [700, 650], "rx": 150, "inSec": r(155.83), "from": "right",
                 "label": {"text": "RANSOME, 1844: FLUIDS CLEAR", "atSec": r(156.3), "at": BENCH_LABEL[1]}}]},
    "draft", transition={"angle": 8, "dir": "right"}, ground=lambda r: STUDY_GROUND(r, drain=r(158.73)), extra=["TEX-005"])
cue("SFX-028", 156.60, -22.0, file="public/sfx/kit/pixabay/glass_clink.wav")
cue("SFX-026", 158.73, -26.0)

# ================================================================ S · FLAP 3 (160.59-170.78): he kept them; the fragments
s_ = shot(B(66, 67, 68, 69), "S_flap", "EngravingPlate", lambda r: {
    "scene": "eye", "caption": False, "washes": {"vitreous": {"off": True}, "aqueous": {"off": True}, "cornea": {"off": True}}, "eye": {"flapSec": r(163.71)}},
    "match", focus=[980, 545], extra=["MOT-016"], fx={"dust": {"count": 14, "opacity": 0.2, "color": "#7A4526"}})
chips(s_, 72, [("Ransome", word("ransom", 161.0), 120, 130, {})], until=163.5)
chips(s_, 72, [("kept dried, in air", 165.71, 120, 130, {}), ("not in any fluid", 167.21, 120, 230, {"accent": True})], until=168.9)
labels(s_, ("THE FRAGMENTS", 169.02, 1150, 545, {"size": 30}))
honesty(s_, "ILLUSTRATION · DRAWN")
cue("SFX-016", 163.71, -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ T · TWO GUESSES (170.78-181.25)
t1 = shot(B(70), "T1_speck", "EngravingPlate", lambda r: {"scene": "speck", "view": "speck", "startSec": -2, "speck": {"lens": {"atSec": -2, "at": [700, 380], "r": 150}}},
          "dive", transition={"focus": [980, 545], "r0": 30}, focus=[980, 545])
chips(t1, 64, [("the speck", 172.22, 150, 780, {})])
ov(t1)["marks"] = [{"kind": "leader", "atSec": round(172.4 - t1["start"], 2), "at": [330, 780], "to": [585, 470]}]
honesty(t1, "ILLUSTRATION")
cue("SFX-020", 170.70, -22.0, file="public/sfx/kit/whoosh/low_whoosh_v2.wav")

t2 = shot(B(71, 72, 73), "T2_two_guesses", "SplitComparisonCard", lambda r: {
    "panels": [{"srcId": "VIS-078", "kind": "image", "size": [1920, 1080], "label": "", "atSec": -1, "plate": {"scene": "glass", "startSec": -2, "washes": CLEAR_GLASS}},
               {"srcId": "VIS-078", "kind": "image", "size": [1920, 1080], "label": " ", "atSec": -1, "plate": {"scene": "speck", "view": "speck", "startSec": -2}}]},
    "cut", extra=["VIS-078", "VIS-079", "TEX-005", "TXT-020"])
chips(t2, 52, [("Dalton: a blue fluid", 176.34, 180, 180, {"strikeSec": 175.9})], maxw=760)
chips(t2, 52, [("Young: no “red” fibres", 178.69, 1044, 180, {"strikeSec": 178.2})], maxw=760)
for pn in ov(t2)["chips"]:
    pn["inkStrike"] = True  # strike in ink (Designer)
labels(t2, ("THE WATCH-GLASS", 174.02, 528, 882, {"align": "center", "size": 22}), ("THE SPECK", 174.02, 1392, 882, {"align": "center", "size": 22}),
       ("FELL TO A WATCH-GLASS · 1844", 176.34, 528, 936, {"align": "center", "size": 24}),
       ("FELL TO DNA FROM A SPECK · 1995", 178.69, 1392, 936, {"align": "center", "size": 24}))
labels(t2, ("ILLUSTRATION", 174.4, 120, 84, {"size": 22}))

# ================================================================ U · WAITING (181.25-190.53): the questions; the screen again
GER_TRUE = {"kind": "art", "art": "engraving", "scene": "geranium", "soften": 0.4}
u1 = shot(B(74, 75), "U1_question", "KineticLine", lambda r: {
    "ink": True, "place": {"x": 1050, "y": 400, "w": 710, "size": 72},
    "lines": [{"text": "What was different", "atSec": r(183.31), "untilSec": r(186.31) - 0.75},
              {"text": "about his eyes?", "atSec": r(184.25), "untilSec": r(186.31) - 0.7}]},
    "tear", ground=GER_TRUE, extra=["VIS-078", "VIS-080"])
cue("SFX-016", 181.25, -24.0, file="public/sfx/kit/tactile/pages_move.wav")
u2 = shot(B(76, 77), "U2_screen", "EngravingPlate", lambda r: {
    "scene": "geranium", "roundel": {"srcId": "SRC-017", "file": SRC + "rgb_pixels_mixkit258.mp4", "openSec": r(186.61)}},
    "cut", drop=("VIS-020", "TXT-016"), extra=["SRC-017", "VIS-081"])
labels(u2, ("TODAY · A SCREEN, CLOSE UP", 188.29, 1330, 180, {"align": "center", "size": 24}))
honesty(u2, "ILLUSTRATION")
cue("SFX-026", 188.29, -25.0)

# ================================================================ V · SHELF (190.53-200.60): the fragments wait
v = shot(B(78, 79, 80, 81), "V_shelf", "EngravingPlate", lambda r: {
    "scene": "study", "view": "shelf", "study": {"night": True, "lightBand": {"fromSec": 0.4, "toSec": r(199.6)}, "fragments": True, "props": "inkpot",
              "books": dict(STUDY_BOOKS, slipSec=-5, strikeSec=-5, toppleSec=-5)}},  # K's end state (continuity): fallen, struck
    "band", transition={"dir": "down", "tone": "dark"}, fx={"dust": {"count": 12, "opacity": 0.18, "color": "#FFE9B8"}})
dateline(v, [("1844 → 1995", 194.50)])
honesty(v, "ILLUSTRATION")
cue("SFX-024", 190.45, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-018", 190.9, -32.0, file="public/sfx/kit/mechanical/ticker_run.wav", dur=3.0)

# ---- the act's theme switches (designed transitions only) and shot checks
assert [x["id"] for x in shots][0] == "A_speck"
for i, x in enumerate(shots):
    if i:
        assert abs(x["start"] - shots[i - 1]["end"]) < 1e-6
        if x.get("themeId") != shots[i - 1].get("themeId"):
            assert x["transitionIn"] not in ("cut",), f"{x['id']}: a theme switch on a plain cut"
assert abs(shots[-1]["end"] - ACT_END) < 1e-6

# ---- sounds: SFX-026 pops never twice on one frame; the three pop variants rotate (rule V is counted at Gate 3)
POP = "public/sfx/kit/tactile/soft_pop_v{}.wav"
audio, last = [], {}
for sid, at, db, ex in sorted(cues, key=lambda c: c[1]):
    if sid == "SFX-026" and any(a_["id"] == "SFX-026" and abs(a_["atSec"] - at) < 0.1 for a_ in audio):
        continue
    c_ = {"id": sid, "atSec": at, "volumeDb": db}
    if sid == "SFX-026":
        vn = next(n_ for n_ in (1, 2, 3) if n_ not in last.get("pop", [])[-2:])  # as WCL-E01 act 7: never the same variant within two pops
        last.setdefault("pop", []).append(vn)
        c_["file"] = POP.format(vn)
    for k_, v_ in ex.items():
        c_[k_ if k_ != "file" else "file"] = v_
    audio.append(c_)
for c_ in audio:
    for x in shots:
        if x["start"] - 0.2 <= c_["atSec"] < x["end"]:
            need(x, c_["id"])
            break
for x in shots:  # sound IDs stay only on a shot that has a cue of them (the sheet listed them per beat)
    have = {c_["id"] for c_ in audio if x["start"] - 0.2 <= c_["atSec"] < x["end"]}
    x["assets"] = [y for y in x["assets"] if not y.startswith("SFX-") or y in have]

# ---- music map (plan section 2), mixed at Gate 3 by scripts/mix-act-bed.py (files Drive-only on this box)
music = [{"id": "MUS-016", "at": 0.0, "until": 43.33, "shots": "A-D", "underVoiceDb": "14-18"},
         {"id": "MUS-017", "at": 43.33, "until": 75.67, "shots": "E-I", "underVoiceDb": "35-40"},
         {"id": "MUS-018", "at": 75.67, "until": 104.78, "shots": "J-K", "note": "MUS-015 riser 88.35-90.85 into SFX-025 at 90.85; near silent under 'The red one was there'"},
         {"id": "MUS-017", "at": 104.78, "until": 160.59, "shots": "L-R", "note": "dips under 'what I called red' and 'perfectly pellucid'"},
         {"id": "MUS-016", "at": 160.59, "until": ACT_END, "shots": "S-V", "note": "reprise; alone after 197.64"},
         {"id": "MUS-011", "at": 99.28, "shots": "J->K block", "note": "bed filter sweep"},
         {"id": "MUS-011", "at": 190.53, "shots": "U->V band", "note": "bed filter sweep"}]

act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act01", "themeId": ROSE,
       "runningHead": {"text": "1 · THE OPENED EYE", "fromSec": BEAT["E02-A1-05"][0], "untilSec": ACT_END},
       "lift": {"id": "LOK-038", "mode": "warm on Rose Clay, full on plates, soft on Forest (Gate 3, toolkit/media/lift_finish.sh)"},
       "note": "Act 1 of WCL-E02 'Where Colour Lives' episode 2. Gate 1 approved by Sam 2 Dec 2026 (NEW-1..5 registered, NEW-6 retired). Built by episodes_src/WCL-E02/gate2_act1/make_act1.py from act1_rows.json + director/ep02-act01_plan.md + the on-screen fact-check. Narration NAR-008 01_fragments_paced160 (198.06 s) + 2.54 s music tail.",
       "voice": {"id": "NAR-008", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2), "fadeOutSec": 0.03},
       "music": music, "audio": audio, "beats": shots}
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(shots), "shots,", sum(len(x["beats"]) for x in shots), "beats,", shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
