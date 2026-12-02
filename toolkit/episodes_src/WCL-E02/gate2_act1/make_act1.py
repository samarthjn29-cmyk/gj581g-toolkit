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
Gate 2 v2 (2 Dec 2026): rebuilt to the Director's re-plan director/ep02-act01_plan_v2.md (real sources first, Forest for
1995/today/idea shots, 32 shots A-V; the v1 generator is make_act1_v1.py). Its section 7 is the list of generator changes;
the v1 "Gate 2 changes from the plan" list above is kept for history. Component addition: WhatWeKnow `newPerReturn`.
Grounds v3 (director/ep02-act01_grounds_v3.md): Vox/JH grounds; component props Ground paper source/light/falloff/grain/
tex theme, collage dim/tex, EngravingPlate underlay/paper, Beat clean.
v4 (director/ep02-act01_drawn_v4.md): drawn frames 38% -> 13%; I/K SourceWall, L1/V TimelineRail, M/R1 ObjectEntrance on
lit cards, N runs over O, T2 real Henry panel, U1 the real geranium.
v5 (director/ep02-act01_sixchannel_v5.md; Sam's Gate 2 verdict, 2 Dec 2026: the six channels as the guiding light):
Phil Edwards / Howtown options N (plate data beside D's print and F's page), O (serif labels set in the picture's own
space: T1, U1), P (L2b: the real geranium left, the drawn reported colours right, one part lit per beat), Q (M: the
phrase lifted to its chip on a leader, one thin eye drawn across p. 43); B extended to G (the plate over its own blur);
R2 -> S recorded as a continuation (gate2-qa waiver). Component props: Label plain/ink/face/rule, ShotOverlay mark
"path", EngravingPlate view "right", PageStage empty source.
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
       "dive": "TRN-022", "tear": "TRN-026", "cut": "TRN-001", "rgb": "TRN-027"}
B = lambda *n: [f"E02-A1-{k:02d}" for k in n]
SRC = "public/assets/sources/"
# grounds v3 §4.1
TEX = "public/assets/textures/texturelabs/"
P43 = SRC + "dalton1798_p43.jpg"
P30 = SRC + "dalton1798_p30.jpg"
P202 = SRC + "henry1854_p202.jpg"
# v4 §4.1
Y1802 = SRC + "young1802_p12.jpg"
WISH = SRC + "henry1854_p25_wish_line.png"
WG_PHOTO = SRC + "watchglass_lab_nested_navpreet_ccbysa.jpg"  # R1: the whole SRC-079 photo as a framed print (the registered cut-out is broken; coordinator, 2 Dec)
ROSE_CARD = lambda tex, light, **kw: {"kind": "paper", "tone": "dark", "tex": {"file": TEX + tex, "strength": 0.22}, "light": light, "grain": 0.05, **kw}
FOREST_CARD = lambda at: {"kind": "paper", "tone": "dark", "tex": "theme", "light": {"at": at, "size": 1000, "strength": 0.13}}
PLATE_PAPER = {"stain": 0.12, "edge": 0.3}
PLATE_LIGHT = lambda at, s=0.15: {"light": {"at": at, "size": 1000, "strength": s}, "edge": 0.3}
# Designer v3 (Sam, 2 Dec 2026: rose paper in no more than 3 shots; Vox off-white, a dark desk for the 1844 documents, kraft/cream for period pages)
OFFWHITE_CARD = lambda light, **kw: {"kind": "paper", "tone": "dark", "stock": "offwhite", "light": light, "falloff": "rgba(58,50,42,0.30)", "grain": 0.04, **kw}
OFFWHITE_SHEET = {"kind": "paper", "tone": "light", "stock": "offwhite"}
KRAFT_SHEET = {"kind": "paper", "tone": "light", "stock": "kraft"}
DESK = lambda light, **kw: {"kind": "paper", "tone": "dark", "stock": "desk", "light": light, "grain": 0.05, **kw}
PEN = lambda d, kind, at, at_sec, **kw: ov(d).setdefault("marks", []).append({"kind": kind, "at": at, "atSec": round(at_sec - d["start"], 2), "pen": True, **kw})
# study options (POLYMATTER_SEARCHPARTY_VISUAL_STUDY_2026-12-02, Sam approved A B C D F G J, 2 Dec 2026)
STAMP = lambda d, year, x, y: labels(d, ("/" + str(year), d["start"] + 0.1, x, y, {"size": 30}))  # A: the year stamp, top-left inside the real item, whole shot
CALLOUT = lambda d, at, to, text, at_sec: ov(d).setdefault("marks", []).append({"kind": "callout", "at": at, "to": to, "text": text, "atSec": round(at_sec - d["start"], 2)})  # J: one per shot
LIT = lambda d, at, to, at_sec, dim=None: ov(d).setdefault("marks", []).append({"kind": "lit", "at": at, "to": to, "atSec": round(at_sec - d["start"], 2), **({"dim": dim} if dim else {})})  # F: one phrase per page
DALTON_FACE = [330, 170, 360, 360]  # G: the badge crop of SRC-004 (his face)
ROSE, FOREST = "LOK-036", "LOK-037"
PIG = {"prussian": "#1550A8", "vermilion": "#E5432B", "rose": "#E77B86", "amber": "#E8A93A", "laid": "#F4EAD5"}
SKY, RED = "#86B5E8", "#C8402F"  # Dalton's reported colours (1798 pp. 29-30), as in WCL-E01 (data colours, never the accent)
YOUNG_LABEL = "YOUNG: NO “RED” FIBRES"
shots = []
cues = []  # (id, atSec, volumeDb, extra)


def shot(beats, sid, component, props, transitionIn, drop=(), extra=(), **kw):
    assert all(CUTS[b] == sid[0] or (sid == "N_request" and CUTS[b] == "O") for b in beats), (sid, beats)  # v4: N runs over O's beats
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
        g_ = d["ground"]
        gid = {"blur": "LOK-028", "paper": "LOK-027", "inset": "LOK-029", "collage": "VIS-050", "map": "MAP-011"}.get(g_["kind"], "VIS-078")
        for x in [gid, g_.get("srcId"), (g_.get("source") or {}).get("srcId")] + [it["srcId"] for it in g_.get("items", [])] + (["TEX-009"] if isinstance(g_.get("tex"), dict) else []):
            if x and x not in assets:
                assets.append(x)
    if isinstance(d["props"], dict) and isinstance(d["props"].get("underlay"), dict) and d["props"]["underlay"]["srcId"] not in assets:
        assets.append(d["props"]["underlay"]["srcId"])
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
        q["source"]["untilSec"] = round(until - s, 2)  # the source chip leaves with its quote (Director v2 NOTE 3, Designer v2 M2)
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
# plan v2 §7.1
HOOPER = {"srcId": "SRC-076", "file": SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", "size": [2338, 3050], "at": [620, 540], "w": 620}
HOOPER_SHEET = SRC + "eye_diagram_hooper1803_fullsheet_key_wellcome.jpg"  # [5704, 6926]
DALTON42 = {"srcId": "SRC-077", "file": SRC + "dalton_stephenson1842_litphil_wellcome.jpg", "size": [1250, 1950], "at": [620, 540], "w": 500}
LAB = "TODAY · NOT THE 1995 LAB"
KEEP = ["LOK-010", "MOT-013"]
LAB_MICRO = SRC + "lab_microscope_sampletubes_mixkit4733.mp4"  # SRC-083, 1280 x 720, 20.5 s
LAB_DROPS = SRC + "lab_drops_tube_mixkit17456.mp4"  # SRC-085, 1280 x 720, 11.6 s
LAB_TUBES = SRC + "lab_tubes_dropper_mixkit17497.mp4"  # SRC-084, 1280 x 720, 15.7 s
LAB_PIPETTE = SRC + "lab_multichannel_pipette_cdc_unsplash.jpg"  # SRC-081, 2560 x 1707
LAB_ROBOT = SRC + "lab_pipetting_robot_nci_unsplash.jpg"  # SRC-082, 2560 x 1707
TWEEZERS = SRC + "lab_tweezers_petri_nci_unsplash.jpg"  # SRC-080, 2560 x 1668

# ================================================================ A · LAB (0.00-9.62): today's lab tells 1995 (Forest; plan v2 A)
ALL = lambda *n: tuple(ids(B(*n)))  # plan v2 §7.1: a rebuilt shot drops the sheet IDs and lists what is on screen
a = shot(B(1, 2, 3, 4), "A_lab", "FootageMontage", {"frame": "full", "startSec": -1, "clips": [
    {"srcId": "SRC-083", "file": LAB_MICRO, "kind": "video", "size": [1280, 720], "atSec": 0, "clipStartSec": 0, "label": LAB},
    {"srcId": "SRC-085", "file": LAB_DROPS, "kind": "video", "size": [1280, 720], "atSec": 2.90, "clipStartSec": 1, "label": LAB},
    {"srcId": "SRC-081", "file": LAB_PIPETTE, "kind": "image", "size": [2560, 1707], "atSec": 5.26, "focus": [0.6, 0.5], "label": LAB},
    {"srcId": "SRC-080", "file": TWEEZERS, "kind": "image", "size": [2560, 1668], "atSec": 7.48, "focus": [0.35, 0.5], "label": LAB}]},
    "cut", drop=ALL(1, 2, 3, 4), themeId=FOREST, extra=KEEP + ["VIS-052", "SRC-083", "SRC-085", "SRC-081", "SRC-080"])
a["transitionIn"] = "cut"
dateline(a, [("1995", 0.0), ("LONDON · CAMBRIDGE", 2.32)])
ov(a)["tag"]["sep"] = " · "  # even spacing: 1995 · LONDON · CAMBRIDGE (Designer v2 M3)
labels(a, ("DAVID HUNT", 4.30, 1800, NAME_Y[0], {"align": "right", "size": 26, "settle": True}),
       ("JOHN MOLLON", 5.26, 1800, NAME_Y[1], {"align": "right", "size": 26, "settle": True}),
       ("PUBLISHED 1995", 6.26, 1800, NAME_Y[2], {"align": "right", "size": 26}))
chips(a, 64, [("a speck of dried tissue", 7.48, 120, 176, {})])  # y 130 -> 160 -> 176 (Designer v3: the tilted chip came within ~11 px of the dateline)  # y 130 -> 160: clear of the dateline by >= 16 px (Designer v2 M3)
for t_ in (2.32, 4.30, 5.26, 6.26):
    cue("SFX-026", t_, -25.0)
PEN(a, "ring", [910, 520], 8.30, r=240, ry=125)  # Designer v3: the red-pen loop on the specks (beat 4's one mark)

# ================================================================ B · SCALE (9.62-17.56): a millimetre made visible (Forest)
b = shot(B(5, 6, 7), "B_scale", "ScaleCompare", lambda r: {
    "layout": "beside", "pxPerMm": 90, "head": True,
    "ladder": [{"name": "A GRAIN OF RICE", "sizeUm": 6500, "widthUm": 2200, "shape": "grain", "at": [1350, 500], "atSec": r(12.76),
                "photo": {"srcId": "SRC-086", "file": SRC + "rice_white_closeup_alchapar_unsplash.jpg", "crop": [780, 980, 420, 280], "lenPx": 235, "rot": -1.5, "tag": "RICE · PHOTO TODAY"}},  # Designer v3: the real grain, its length (235 px in the photo) set to 6.5 mm on the ruler; no drawn pill
               {"name": "THE SPECK", "sizeUm": 1000, "shape": "speck", "at": [470, 560], "atSec": -1}],
    "names": False, "ruler": {"y": 900, "x0": 220, "mm": 18},
    "subjectColor": PIG["amber"], "subjectTo": {"color": PIG["rose"], "atSec": r(15.50)},
    "tag": "SPECK DRAWN TO SCALE · ILLUSTRATION"},
    "match", focus=[1074, 360], drop=ALL(5, 6, 7), themeId=FOREST, extra=KEEP + ["VIS-076", "SRC-086"],
    ground=FOREST_CARD([960, 560]), groundInTheme=True)
chips(b, 56, [("no bigger than about a millimetre", 11.20, 120, 130, {})], until=12.6)
chips(b, 64, [("a grain of rice", 12.76, 120, 130, {})], until=15.3)
chips(b, 56, [("part of a man's eye", 15.50, 120, 130, {"accent": True})])
cue("SFX-020", 9.47, -22.0, file="public/sfx/kit/whoosh/low_whoosh_v1.wav")

# ================================================================ C1 · YEARS (17.56-23.36): 151 years kept dried (Forest)
c1 = shot(B(8, 9), "C1_years", "YearCounter",
          lambda r: {"from": 0, "to": 151, "unit": "YEARS", "countFromSec": r(20.86), "lockSec": r(21.94), "hitSec": r(21.94), "startSec": -1},
          "flood", transition={"color": PIG["rose"], "at": [640, 560], "r0": 60}, drop=ALL(8, 9), themeId=FOREST, extra=KEEP + ["VIS-018"],
          ground={"kind": "collage", "seed": 5, "dim": 0.36, "tex": "theme", "items": [{"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230]}, {"srcId": "SRC-077", "file": DALTON42["file"], "size": [1250, 1950]}, {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804]}]}, groundInTheme=True)
labels(c1, ("1844 → 1995", 20.60, 960, 800, {"align": "center", "size": 30}))
chips(c1, 64, [("kept dried, in air", 19.98, 120, 130, {})], until=23.3)
cue("SFX-015", 21.94, -24.0)
cue("SFX-005", 21.96, -22.0)

# ================================================================ C2 · OLD GUESS (23.36-27.69): the lab, today (Forest)
c2 = shot(B(10, 11), "C2_old_guess", "FootagePlate",
          {"srcId": "SRC-083", "file": LAB_MICRO, "kind": "video", "size": [1280, 720], "clipStartSec": 8, "push": 0.02, "startSec": -1},
          "slide", drop=ALL(10, 11), themeId=FOREST, extra=KEEP + ["VIS-016", "SRC-083", "TXT-020"])
chips(c2, 72, [("a very old guess", 25.00, 120, 130, {"strikeSec": 26.64})])
for pn in ov(c2)["chips"]:
    pn["inkStrike"] = True
honesty(c2, LAB)
cue("SFX-024", 23.28, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ C3 · SCREEN (27.69-31.85): the real sub-pixels (Forest; the act's one effect in)
c3 = shot(B(12, 13), "C3_screen", "FootagePlate",
          {"srcId": "SRC-087", "file": SRC + "screen_subpixels_maltsev_unsplash.jpg", "kind": "image", "size": [2560, 2560], "crop": [0, 560, 2560, 1440], "push": 0.03, "warmth": [0, 0], "startSec": -1},
          "rgb", drop=ALL(12, 13), themeId=FOREST, extra=KEEP + ["VIS-016", "SRC-087"])
honesty(c3, "TODAY · A SCREEN, CLOSE UP", at=29.97)
cue("SFX-020", 27.62, -22.0, file="public/sfx/kit/whoosh/low_whoosh_v1.wav")

# ================================================================ D · DALTON (31.85-43.33): the man, the old answer, the real one
DALTON = {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [620, 540], "w": 540}
d = shot(B(14, 15, 16, 17, 18), "D_dalton", "CutoutRig", lambda r: {
    "finish": "paper", "lightFrom": "top-left", "round": 18,  # B: the print at its own shape on a rounded card over its own blur
   
    "objects": [dict(DALTON, atSec=-1, rest=-1.5, marks=[{"kind": "ring", "at": [470, 385], "r": 120, "atSec": r(37.14)}])]},
    "morph", drop=("VIS-004",), extra=["VIS-034"],
    transition={"fromShape": [960, 540, 1920, 1080, 0], "toShape": [620, 540, 560, 690, 6], "fill": False},
    ground={"kind": "blur", "srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "focus": [0.5, 0.35], "blurPx": 34, "brightness": 0.5})
STAMP(d, 1834, 372, 232)
PLATE = lambda d, lines, at, x, y, ink, size=22: labels(d, (lines[0], at, x, y, {"size": size, "lines": lines[1:], "plain": True, "rule": True, "ink": ink}))  # N: the plate-data caption (PE3 11:04), from the register only
PLATE(d, ["JOHN DALTON · 1834", "MEZZOTINT", "AFTER JAMES LONSDALE"], 32.89, 352, 898, "#F3E9DC")  # v5 N: replaces the centred name chip
labels(d,
       ("“THE CHEMISTRY OF JOHN DALTON'S", 38.33, 1010, 300, {"size": 26, "lines": ["COLOR BLINDNESS” · SCIENCE · 1995"]}))
chips(d, 72, [("a colour your screen", 40.53, 1010, 560, {}), ("can't show", word("show", 41.0), 1010, 670, {"accent": True})])

# ================================================================ E1 · THE REAL EYE (43.33-45.70): Hooper's 1803 plate, the fluid lit
EYE_E = {"scene": "eye", "caption": False, "inkOnly": True}
e1 = shot(B(19), "E1_real_eye", "PageStage",
          lambda r: {"srcId": "SRC-076", "file": HOOPER["file"], "imgSize": [2338, 3050], "mode": "spotlight", "cols": [0, 2338], "width": 900,
                     "frames": [{"atSec": 0, "y": 1600}], "spot": {"box": [430, 1000, 1480, 1400], "atSec": r(45.22)},
                     "source": "A DIAGRAM OF THE HUMAN EYE · 1803", "sourceAt": "low-right"},
          "slide", ground={"kind": "paper", "tone": "dark", "stock": "kraft", "tex": {"file": TEX + "Texturelabs_Paper_367M.jpg", "strength": 0.22}, "light": {"at": [960, 500], "size": 950, "strength": 0.22}, "grain": 0.05, "source": {"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.16}},  # Designer v3: kraft, not rose
          drop=ALL(19), extra=KEEP + ["VIS-072", "SRC-076"])
labels(e1, ("DALTON'S GUESS", 44.25, 120, 140, {"size": 40}))
honesty(e1, "COLOURS AS PRINTED · 1803")
cue("SFX-024", 43.25, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", 45.22, -25.0)

# ================================================================ E2 · BLUE GUESS (45.70-49.98): the one blue-fluid simulation
e2 = shot(B(20, 21), "E2_blue_guess", "EngravingPlate", lambda r: dict(EYE_E, startSec=-1,
    underlay={"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.10}, paper={**PLATE_PAPER, **PLATE_LIGHT([990, 520])}, washes={
    "coats": {"inSec": -1, "outSec": r(48.00)},
    "lens": {"inSec": -1},
    "vitreous": {"inSec": r(46.94), "color": "prussian", "opacity": 0.8}}),
    "match", focus=[990, 550], fx={"dolly": {"to": 1.03, "x": 1000, "y": 520}})
labels(e2, ("DALTON'S GUESS", 45.25, 120, 140, {"size": 40}))
honesty(e2, "SIMULATED · ILLUSTRATION · SIMPLIFIED")
cue("SFX-016", 46.94, -24.0, file="public/sfx/kit/tactile/pages_move.wav")

# ================================================================ F · YOUNG'S PAGE (49.98-55.40): page 1 of 3, lifted
Y7 = "young1807_v2_p315"
f = shot(B(22, 23), "F_young_page", "PageStage", lambda r: {
    "srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "imgSize": [2262, 3074], "mode": "lift",
    "cols": [1040, 2000], "width": 1500, "frames": [{"atSec": 0, "y": 2600}],
    "lift": {"box": [1040, 2509, 960, 236], "atSec": 0.3, "w": 1560, "at": [960, 470]},
    "highlights": [{"box": [1205, 2602, 263, 58], "atSec": r(52.28)}],
    "source": ""},  # v5 N: the plate-data caption below carries it
    "draft", transition={"angle": 8, "dir": "right"},
    ground={"kind": "blur", "srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "size": [2262, 3074], "focus": [0.7, 0.85], "blurPx": 30, "brightness": 1.0, "wash": 0.5})
labels(f, ("THOMAS YOUNG", 50.90, 210, 720, {"size": 30, "settle": True}))
PLATE(f, ["YOUNG · 1807", "LECTURES · VOL. 2", "P. 315"], 50.3, 212, 820, "#2A1F14", size=24)
cue("SFX-017", 49.50, -24.0, file="public/sfx/kit/tactile/pencil_stroke.wav")
cue("SFX-006", 50.40, -24.0)
cue("SFX-026", 50.90, -25.0)

# ================================================================ G · RETINA (55.40-65.65): the real plate, the back of the eye
g = shot(B(24, 25, 26, 27), "G_retina", "CutoutRig",
         lambda r: {"finish": "paper", "lightFrom": "top-left", "round": 18,  # v5 B: the plate at its own shape on a rounded card over its own blur
                    "objects": [dict(HOOPER, atSec=-1, rest=-1, chip="A DIAGRAM OF THE HUMAN EYE · 1803",
                                     )]},  # Designer v3: the bracket becomes a red-pen loop on the retina (overlay, below)
         "slide", ground={"kind": "blur", "srcId": "SRC-076", "file": HOOPER["file"], "size": [2338, 3050], "focus": [0.5, 0.45], "blurPx": 34, "brightness": 0.5}, drop=ALL(24, 25, 26, 27), extra=KEEP + ["VIS-034", "SRC-076"])
chips(g, 64, [("Thomas Young", 56.38, 1000, 160, {})], until=58.5)
quote(g, "“…calculated to perceive red”", 61.16, 1000, 330, "YOUNG · 1807", size=50)  # x 1080 / 56 px overflowed the right edge (Gate 2 v2 still)
chips(g, 72, [("fair guess", 64.72, 1000, 700, {"accent": True})])
labels(g, ("YOUNG'S GUESS", 56.38, 1800, 84, {"align": "right", "size": 22}))
CALLOUT(g, [622, 760], [1000, 760], "THE RETINA", 58.74)  # J: dot on the retina at the back of the plate (object px [1170, 2300]), leader to the word column
STAMP(g, 1803, 332, 160)
cue("SFX-024", 55.32, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")

# ================================================================ H · PRISM (65.65-72.93): Dalton's own words, the red end dims
FULL = [[400, 1], [700, 1]]
DIM = [[400, 1], [570, 1], [610, 0.6], [650, 0.34], [700, 0.3]]
h = shot(B(28, 29, 30), "H_prism", "SpectrumStrip", lambda r: {
    "engraved": {"prismAt": [300, 470], "dimSec": r(70.51), "dimTo": 0.33, "bracketSec": r(70.51) + 0.4}},
    "prism", transition={"y": 540, "splitX": 760}, extra=["TEX-009"], ground=OFFWHITE_SHEET)  # Designer v3: Vox off-white with toner speckle under the data
quote(h, "“little more than a shade, or defect of light”", 69.49, 160, 680, "DALTON · 1798 · P. 31", size=56, step=0.1)
cue("SFX-024", 65.57, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ I · THE RECORD (72.93-75.67): most people since Young went with it (v4: SourceWall)
i_ = shot(B(31), "I_record", "SourceWall", lambda r: {"startSec": -1, "items": [
    {"srcId": "SRC-068", "imgSize": [2262, 3074], "crop": [1040, 2300, 1100, 700], "label": "YOUNG · 1807", "atSec": -1},
    {"srcId": "SRC-006", "imgSize": [1400, 1823], "label": "YOUNG · 1802", "atSec": 0.9},
    {"srcId": "SRC-029", "imgSize": [1920, 2934], "label": "DALTON · 1798", "atSec": 1.8}]},
    "band", transition={"dir": "up", "tone": "paper"}, drop=ALL(31), extra=["VIS-026", "SRC-068", "SRC-006", "SRC-029"], ground=KRAFT_SHEET)  # Designer v3: period pages on kraft
chips(i_, 56, [(YOUNG_LABEL, 73.23, 120, 130, {})])
cue("SFX-024", 72.85, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", 74.63, -25.0)

# ================================================================ J1 · THE LAB READS IT (75.67-86.37): today's lab, the copies (Forest)
j1 = shot(B(32, 33, 34, 35), "J1_lab", "FootageMontage", {"frame": "full", "startSec": -1, "clips": [
    {"srcId": "SRC-080", "file": TWEEZERS, "kind": "image", "size": [2560, 1668], "atSec": 0, "focus": [0.35, 0.5], "label": LAB},
    {"srcId": "SRC-084", "file": LAB_TUBES, "kind": "video", "size": [1280, 720], "atSec": 2.88, "clipStartSec": 0, "label": LAB},
    {"srcId": "SRC-081", "file": LAB_PIPETTE, "kind": "image", "size": [2560, 1707], "atSec": 4.94, "label": LAB},
    {"srcId": "SRC-082", "file": LAB_ROBOT, "kind": "image", "size": [2560, 1707], "atSec": 7.16, "label": LAB},
    {"srcId": "SRC-083", "file": LAB_MICRO, "kind": "video", "size": [1280, 720], "atSec": 8.92, "clipStartSec": 14, "label": LAB}]},
    "match", focus=[1400, 560], drop=ALL(32, 33, 34, 35), themeId=FOREST, extra=KEEP + ["VIS-052", "SRC-080", "SRC-084", "SRC-081", "SRC-082", "SRC-083"])
dateline(j1, [("1995", 75.97)], until=78.5)
chips(j1, 64, [("the pigment genes", 80.61, 120, 130, {})], until=82.6)
chips(j1, 64, [("over and over", 82.83, 120, 130, {})], until=84.4)
chips(j1, 64, [("enough to read", 84.87, 120, 130, {})], until=86.2)
cue("SFX-018", 82.83, -30.0, file="public/sfx/kit/mechanical/ticker_run.wav", dur=1.6)

# ================================================================ J2 · WHAT THE SPECK SAID (86.37-99.28): the running list (Forest)
j2 = shot(B(36, 37, 38, 39, 40), "J2_what_we_know", "WhatWeKnow",
          lambda r: {"title": "WHAT THE SPECK SAID", "side": "left", "startSec": -1, "newPerReturn": 3,
                     "lines": [{"text": "They found the gene for one pigment,", "atSec": r(86.83)},
                               {"text": "the one Young said was missing.", "atSec": r(88.73), "tickAtSec": r(90.85)},
                               {"text": "The red one was there.", "atSec": r(91.79), "tickAtSec": r(92.59)}]},
          "cut", drop=ALL(36, 37, 38, 39, 40), themeId=FOREST, extra=KEEP + ["VIS-054", "SRC-074", "SRC-070"],
          groundInTheme=True)  # Designer v3: the Forest canvas (textured by ShotCanvas) keeps the paper/desk share under LOK-027's ~35%
quote(j2, "“a LW … opsin gene is present”", 86.83, 920, 330, "HUNT ET AL. · SCIENCE · 1995 · P. 985", size=46, until=93.6)  # x 1060 / 52 px overflowed the right edge (Gate 2 v2 still): column moved to 920
labels(j2, ("QUOTED FROM THE PAPER · WORDS LEFT OUT", 87.6, 920, 520, {"size": 22, "untilSec": 93.6}),
       ("LW = THE LONG-WAVE (“RED”) PIGMENT GENE", 88.73, 920, 570, {"size": 24, "untilSec": 93.6}))
chips(j2, 72, [("what was", 95.63, 920, 420, {}), ("missing?", 96.49, 920, 520, {"accent": True})])
cue("SFX-027", 86.83, -26.0, file="public/sfx/kit/mechanical/typewriter_run_v1.wav", dur=1.4)
cue("MUS-015", 88.35, -22.0, dur=2.5, fadeInSec=0.2)
cue("SFX-025", 90.85, -18.0, file="public/sfx/kit/mechanical/sub_impact_v1.wav")

# ================================================================ K · WRONG (99.28-104.78): the same wall, the claim struck (v4: SourceWall callback)
k = shot(B(41, 42), "K_wrong", "SourceWall", lambda r: {"startSec": -1, "items": [{"srcId": "SRC-006", "imgSize": [1400, 1823], "label": "YOUNG · 1802", "atSec": -1},
              {"srcId": "SRC-029", "imgSize": [1920, 2934], "label": "DALTON · 1798", "atSec": -1},
              {"srcId": "SRC-068", "imgSize": [2262, 3074], "crop": [1040, 2300, 1100, 700], "label": "YOUNG · 1807", "atSec": -1}]},
    "block", transition={"color": PIG["vermilion"], "side": "right"}, drop=ALL(41, 42), extra=["VIS-026", "SRC-068", "SRC-006", "SRC-029", "TXT-020"], ground=KRAFT_SHEET)
chips(k, 56, [(YOUNG_LABEL, 99.4, 120, 130, {"strikeSec": 100.36})])
for pn in ov(k)["chips"]:
    pn["inkStrike"] = True
chips(k, 72, [("wrong", word("wrong", 103.0), 120, 240, {"accent": True})])
cue("SFX-024", 99.20, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-028", 103.55, -22.0, file="public/sfx/kit/pixabay/page_turn_book_v1.wav")

# ================================================================ L1 · THE RAIL (104.78-109.79): how does it reach 1995? (v4: TimelineRail)
l1 = shot(B(43, 44), "L1_rail", "TimelineRail", lambda r: {
    "from": 1830, "to": 2000, "pxPerYear": 70, "labelTone": "chip", "yearLabels": [1844, 1995], "startSec": -1,  # Designer v3: yearLabels/startSec were inside the comment (never set); 60 -> 70 so the bigger portrait's tag clears the 1844 slip
    # chip: the accent tag's type read pale on the saffron (still 107.79); 20 -> 60: at 20 px a year the 1834 portrait, its tag and the 1844 slip overlapped
    "cams": [{"atSec": -1, "year": 1844}, {"atSec": r(word("1995", 108.0)) - 0.2, "year": 1995, "sec": 1.2}],  # 1.2 s: the pan lands inside the shot
    "items": [{"year": 1834, "atSec": -1, "srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "label": "JOHN DALTON · 1834", "w": 380, "h": 500},  # Designer v3: fill the frame (was 230 x 290)
              {"year": 1844, "atSec": r(word("piece", 106.0)), "text": "A PIECE OF A MAN'S EYE", "w": 300, "h": 220},
              {"year": 1995, "atSec": r(word("1995", 108.0)), "text": "1995", "w": 300, "h": 220}]},
    "pageturn", transition={"durSec": 0.8, "hinge": "left"}, drop=ALL(43, 44), extra=KEEP + ["VIS-055", "SRC-004"],
    themeId=FOREST, ground=FOREST_CARD([960, 600]), groundInTheme=True)  # Designer v3: the rail is the act's 1995 question, so Forest (V calls it back), off the run of rose grounds
chips(l1, 64, [("How does it reach 1995?", 106.25, 1120, 130, {"accent": True})])
cue("SFX-016", 104.78, -22.0, file="public/sfx/kit/tactile/pages_move.wav")
# ---- L2a · THE REAL FLOWER (109.79-116.71): a pink geranium, today (crop: the flower head on the left third)
L2A_CROP = [600, 150, 2000, 1125]
GER_HEAD = [720, 558]  # the flower head's centre on screen with L2A_CROP (photo px ~[1350, 731])
l2a = shot(B(45, 46, 47), "L2a_real_flower", "FootagePlate",
           {"srcId": "SRC-072", "file": SRC + "geranium_cockley_unsplash.jpg", "kind": "image", "size": [2600, 1733], "crop": L2A_CROP, "push": 0.03, "warmth": [0, 0], "startSec": -1},
           "lens", transition={"durSec": 0.7, "blur": 14}, drop=ALL(45, 46, 47), extra=KEEP + ["VIS-016", "SRC-072"])
honesty(l2a, "PHOTO TODAY")
CALLOUT(l2a, [720, 470], [1060, 300], "A PINK GERANIUM", 112.15)  # J: on the flower head (photo), in place of the chip
chips(l2a, 72, [("nothing rare", 113.27, 120, 130, {})], until=114.7)
chips(l2a, 72, [("walked past this week", 114.89, 120, 130, {})], until=116.5)
cue("SFX-026", 109.79, -25.0)

# ---- L2b · BY DAY, BY CANDLE (116.71-126.04): the drawn flower, the reported colours
l2b = shot(B(48, 49, 50, 51), "L2b_geranium", "EngravingPlate", lambda r: {
    "scene": "geranium", "startSec": -1, "inkOnly": True, "view": "right",  # v5 P: the drawing takes the right half
    "underlay": {"srcId": "SRC-029", "file": P30, "size": [1920, 2934], "focus": [0.5, 0.5], "zoom": 1.1, "opacity": 0.08, "inSec": r(123.76) - 0.3}, "paper": PLATE_PAPER,
    "washes": {"petals": {"inSec": -1}, "centres": {"inSec": -1}, "leaves": {"inSec": -1},
               "zones": {"inSec": -1}, "stems": {"inSec": -1}, "buds": {"inSec": -1}},
    "geranium": {"flapSec": r(117.01), "daySec": r(119.79) - 0.4, "dayColour": SKY, "candleSec": r(121.16), "candleColour": RED, "candlestick": [200, 840]}},  # dayHold left off: the opening IS the flower head, so a held sky-blue would show the flower blue by candlelight (Dalton 1798: red)
    "flood", transition={"color": PIG["rose"], "at": [467, 498], "r0": 60}, drop=("LOK-016",), extra=["SRC-072", "VIS-060"],
    fx=lambda r: {"rays": {"x": 200, "y": 530, "angle": -30, "spread": 300, "opacity": 0.15, "color": "#FFD9A0", "atSec": r(121.16)}})
# v5 P (Howtown HT1 0:09-0:24): the real flower holds the left half all through; one part lit per beat: b48 the pen loop on
# the real flower head ("it"), b49 the drawn petals turn sky-blue, b50 the candle is lit, b51 the red
ov(l2b)["stickers"] = [{"srcId": "SRC-072", "file": SRC + "geranium_cockley_unsplash.jpg", "size": [2600, 1733], "crop": [500, 0, 1540, 1733], "at": [480, 540], "w": 960,
                        "atSec": -1.2, "tilt": 0, "fromTilt": 0, "edge": 0}]
PEN(l2b, "ring", [467, 470], 117.0, r=250, ry=215)
chips(l2b, 64, [("to him, by day:", 119.40, 1000, 130, {}), ("almost sky-blue", 119.79, 1000, 230, {"color": SKY})], until=121.0)
quote(l2b, "“what I called red”", 123.76, 1000, 130, "DALTON · 1798", size=60)
honesty(l2b, "ILLUSTRATION · REPORTED COLOURS", y=960)  # v5: bottom right, mirroring PHOTO TODAY (the quote owns the top)
labels(l2b, ("PHOTO TODAY", 116.9, 120, 960, {"size": 22}))
cue("SFX-016", 117.01, -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ M · THE GUESS, TO BE TESTED (126.04-130.44): his page, Henry's line (v4: ObjectEntrance)
M_PAGE_LAND = 126.04 + 0.2 + 0.8  # p. 43 set down as the shot opens (on the match)
M_LAND = 129.12 + 0.6  # Henry's line lands on "wanted" (129.72)
m = shot(B(52, 53), "M_guess_tested", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    {"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "at": [600, 700], "w": 900, "rot": -2, "atSec": r(126.24),  # Designer v3: his own page is the hero, sharp, not a 0.16 underlay
     "enter": {"kind": "setDown", "from": "left", "sec": 0.8}, "shape": "flat", "edge": 10, "label": {"text": "DALTON · 1798 · P. 43"}},
    {"srcId": "SRC-007", "file": WISH, "size": [1850, 170], "at": [1120, 930], "w": 1400, "rot": -1.5, "atSec": r(129.12),  # lands on "wanted", 0.7 s on screen
     "enter": {"kind": "setDown", "from": "bottom", "sec": 0.6}, "shape": "flat", "label": {"text": "HENRY · 1854 · P. 25"}}]},
    "match", focus=[700, 640],
    ground=DESK({"at": [620, 520], "size": 1000, "strength": 0.3}),  # Designer v3: a dark desk under a pool of light  # the page is the object now: no pale p. 43 under it; a deeper edge than E1/G/P1
    drop=ALL(52, 53), extra=["VIS-058", "SRC-007", "SRC-003"])
chips(m, 72, [("Dalton's guess:", word("blue", 126.04), 1150, 380, {}), ("a blue fluid", word("fluid", 126.04), 1150, 490, {"accent": True})])
LIT(m, [258, 572], [404, 598], 127.40, dim=[150, 240, 900, 840])  # F: the page dims, one phrase lit: "fication of blue" on his own p. 43
# v5 Q (Howtown HT2 1:15): the phrase lifted to its chip on a leader, and one thin eye drawn across the page under it
ov(m)["marks"].append({"kind": "leader", "at": [410, 585], "to": [1138, 545], "atSec": round(word("fluid", 126.04) - m["start"], 2)})
ov(m)["marks"].append({"kind": "path", "width": 3, "atSec": round(word("eyes", 126.04) - m["start"], 2),
                       "d": "M 450 720 A 110 110 0 1 1 670 720 A 110 110 0 1 1 450 720 M 482 688 A 18 34 0 1 0 482 752 A 18 34 0 1 0 482 688 M 668 730 L 735 742"})
ov(m)["stickers"] = [{"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "crop": DALTON_FACE, "at": [1240, 190], "w": 150, "atSec": round(126.34 - m["start"], 2),
                      "badge": True, "edge": 0, "tag": {"text": "JOHN DALTON · 1834", "dy": 18}}]  # G: the portrait badge on "Dalton"
need(m, "SRC-004", "VIS-060")
cue("SFX-016", M_PAGE_LAND - 0.1, -24.0, file="public/sfx/kit/tactile/paper_move.wav")  # p. 43 lands
cue("SFX-016", M_LAND - 0.1, -24.0, file="public/sfx/kit/tactile/paper_move.wav")  # the landing's sound (gate2-qa window -0.35/+0.15 s)

# ================================================================ N · THE REQUEST, AND RANSOME (130.44-139.86): the 1842 engraving over N and O's beats (v4)
n = shot(B(54, 55, 56, 57), "N_request", "CutoutRig", lambda r: {
    "finish": "paper", "lightFrom": "top-left", "round": 18,  # B
   
    "objects": [dict(DALTON42, atSec=-1, rest=-1.5, marks=[{"kind": "ring", "at": [490, 585], "r": 110, "atSec": r(132.18)}])]},
    "iris", drop=("VIS-004", "SRC-004", "VIS-077", "VIS-078", "TEX-005"), extra=["VIS-034", "SRC-077"],
    ground={"kind": "blur", "srcId": "SRC-077", "file": DALTON42["file"], "size": [1250, 1950], "focus": [0.45, 0.3], "blurPx": 34, "brightness": 0.5})
labels(n, ("JOHN DALTON · ENGRAVED 1842", 130.6, 1010, 420, {"size": 26}))
STAMP(n, 1842, 392, 175)
labels(n, ("MANCHESTER · 1844", 133.54, 392, 885, {"size": 24}))  # A: the place pill, bottom-left inside the print (was the corner dateline)
chips(n, 64, [("examined, after he died", 132.72, 1010, 560, {})], until=136.0)
chips(n, 64, [("his doctor,", 136.26, 1010, 560, {}), ("Joseph Ransome", 137.34, 1010, 660, {"accent": True})])
cue("SFX-026", 133.54, -25.0)

# ================================================================ P1 · THE FLUIDS (139.86-144.08): G's plate again, the humours ringed
WATCH = {"srcId": "SRC-075", "file": SRC + "pocketwatch_roskell1820_met199408_cutout.png", "size": [1007, 1371]}
p1 = shot(B(58, 59), "P1_fluids", "CutoutRig",
          lambda r: {"finish": "paper", "lightFrom": "top-left",
                     "objects": [dict(HOOPER, atSec=-1, rest=-1, chip="A DIAGRAM OF THE HUMAN EYE · 1803",
                                      )]},
          "slide", ground=OFFWHITE_CARD({"at": [600, 460], "size": 950, "strength": 0.2}, source={"srcId": "SRC-076", "file": HOOPER_SHEET, "size": [5704, 6926], "focus": [0.5, 0.4], "zoom": 1.3, "opacity": 0.14}),  # Designer v3: off-white, the plate's own sheet pale
          drop=ALL(58, 59), extra=KEEP + ["VIS-034", "SRC-076"])
chips(p1, 64, [("the fluids of one eye", 140.94, 1080, 300, {}), ("watch-glasses", 142.24, 1080, 420, {"accent": True})])
honesty(p1, "COLOURS AS PRINTED · 1803")
STAMP(p1, 1803, 332, 160)
PEN(p1, "ring", [638, 586], 140.94, r=190, ry=175)  # the humours (object px [1237, 1700]), red pen
cue("SFX-024", 139.78, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")

# ================================================================ P2 · WHAT A WATCH-GLASS IS (144.08-150.38): the real glasses, the real watch
p2 = shot(B(60, 61), "P2_watch_glass", "FootagePlate",
          {"srcId": "SRC-079", "file": SRC + "watchglass_lab_nested_navpreet_ccbysa.jpg", "kind": "image", "size": [1084, 1123], "crop": [0, 260, 1084, 610], "push": 0.02, "warmth": [0, 0], "startSec": -1},
          "match", focus=[620, 585], drop=ALL(60, 61), extra=KEEP + ["VIS-016", "SRC-079", "SRC-075", "VIS-060", "VIS-061", "MOT-015"])  # the Sticker layer also reads VIS-060
ov(p2)["stickers"] = [{"srcId": "SRC-075", "file": WATCH["file"], "size": [1007, 1371], "at": [1480, 560], "w": 470, "atSec": round(147.72 - p2["start"], 2),
                       "tilt": 4, "edge": 0, "object": True, "tag": {"text": "A POCKET WATCH · 1820–21"}}]
CALLOUT(p2, [1440, 560], [1640, 330], "THE GLASS", 148.88)  # J: on the watch's glass
chips(p2, 72, [("small", 145.16, 120, 880, {}), ("shallow", 145.62, 380, 880, {}), ("curved", 146.10, 720, 880, {})])
chips(p2, 56, [("the glass over its face", 148.88, 1000, 150, {})])
honesty(p2, "A WATCH-GLASS · TODAY")
cue("SFX-026", 148.0, -24.0)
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
STAMP(Q, 1854, 236, 110)

# ================================================================ R1 · CLEAR (154.79-157.83): the real watch-glass, framed, on Ransome's page (v4)
R1 = shot(B(64), "R1_clear", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    {"srcId": "SRC-079", "file": WG_PHOTO, "size": [1084, 1123], "at": [560, 560], "w": 740, "rot": -2, "atSec": r(155.83),
     "enter": {"kind": "setDown", "from": "right"}, "shape": "flat", "edge": 10, "label": {"text": "A WATCH-GLASS · TODAY"}}]},
    "draft", transition={"angle": 8, "dir": "right"},
    ground=DESK({"at": [600, 540], "size": 900, "strength": 0.3}, source={"srcId": "SRC-067", "file": P202, "size": [1600, 2804], "crop": [0, 520, 1600, 2284], "focus": [0.5, 0.5], "zoom": 1.1, "opacity": 0.16}),  # Designer v3: the 1844 account on a dark desk
    drop=ALL(64), extra=["VIS-058", "SRC-079", "SRC-067", "TXT-020"])
chips(R1, 56, [("Dalton's guess: a blue fluid", 154.9, 1060, 300, {"strikeSec": 156.3}), ("Ransome, 1844: fluids clear", 156.3, 1060, 420, {"accent": True})])
for pn in ov(R1)["chips"]:
    pn["inkStrike"] = True
cue("SFX-028", 156.60, -22.0, file="public/sfx/kit/pixabay/glass_clink.wav")  # the landing (156.73) within -0.35 s

# ================================================================ R2 · THERE GOES THE GUESS (157.83-160.59): the blue drains from the drawn eye
r2 = shot(B(65), "R2_drain", "EngravingPlate",
          lambda r: {"scene": "eye", "caption": False, "startSec": -1,
                     "underlay": {"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.10, "outSec": r(158.73)}, "paper": {**PLATE_PAPER, **PLATE_LIGHT([940, 520])},
                     "washes": {"vitreous": {"inSec": -2, "color": "prussian", "opacity": 0.8, "outSec": r(158.73)}, "aqueous": {"off": True}, "cornea": {"off": True}}},
          "dive", transition={"focus": [940, 330], "r0": 30}, focus=[940, 330], extra=["TEX-005", "TXT-020"])
chips(r2, 72, [("Dalton's guess", 157.9, 120, 130, {"strikeSec": 158.73})])
for pn in ov(r2)["chips"]:
    pn["inkStrike"] = True
labels(r2, ("SIMULATED · ILLUSTRATION", 157.9, 1800, 84, {"align": "right", "size": 22}))  # one tag for the whole shot; S changes it on the cut (Director v2 NOTE 6)
cue("SFX-016", 158.73, -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ S · FLAP 3 (160.59-170.78): he kept them; the fragments (opens in R2's end state)
s_ = shot(B(66, 67, 68, 69), "S_flap", "EngravingPlate", lambda r: {
    "scene": "eye", "caption": False, "washes": {"vitreous": {"off": True}, "aqueous": {"off": True}, "cornea": {"off": True}}, "eye": {"flapSec": r(163.71)},
    "underlay": {"srcId": "SRC-067", "file": P202, "size": [1600, 2804], "crop": [0, 520, 1600, 2284], "focus": [0.5, 0.5], "zoom": 1.1, "opacity": 0.10, "inSec": r(161.97)}, "paper": {**PLATE_PAPER, **PLATE_LIGHT([940, 520])}},
    "cut", extra=["MOT-016"], fx={"dust": {"count": 14, "opacity": 0.2, "color": "#7A4526"}},
    continuation={"of": "R2_drain", "why": "one picture across two shot letters: S opens in R2's end state on a plain cut, then the flap lifts (Director waiver, DIRECTOR_NOTES 2 Dec 2026)"})
chips(s_, 72, [("Ransome", 161.97, 120, 130, {})], until=163.5)
chips(s_, 72, [("kept dried, in air", 165.71, 120, 130, {}), ("not in any fluid", 167.21, 120, 230, {"accent": True})], until=168.9)
labels(s_, ("THE FRAGMENTS", 169.02, 1150, 545, {"size": 30}))
honesty(s_, "ILLUSTRATION · DRAWN")
cue("SFX-016", 163.71, -24.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ T1 · THE SPECK (170.78-174.02): the tweezers again (A's and J1's framing; Forest)
t1 = shot(B(70), "T1_speck", "FootagePlate",
          {"srcId": "SRC-080", "file": TWEEZERS, "kind": "image", "size": [2560, 1668], "crop": [0, 114, 2560, 1440], "push": 0.02, "startSec": -1},
          "match", focus=[900, 580], drop=ALL(70), themeId=FOREST, extra=KEEP + ["VIS-016", "SRC-080"])
labels(t1, ("the speck", 172.22, 1120, 455, {"size": 54, "plain": True, "face": "serif", "ink": "#1B2630"}))  # v5 O: set in the dish's own empty space, no chip
cue("SFX-026", 172.22, -25.0)
PEN(t1, "ring", [800, 480], 172.50, r=230, ry=130)  # Designer v3: the red-pen loop on the specks, A's callback
honesty(t1, LAB)

# ================================================================ T2 · TWO GUESSES (174.02-181.25): 1844 drawn beside today's lab (Forest)
t2 = shot(B(71, 72, 73), "T2_two_guesses", "SplitComparisonCard", lambda r: {
    "panels": [{"srcId": "SRC-067", "kind": "image", "file": P202, "size": [1600, 2804], "crop": [0, 900, 1600, 1100], "label": "", "atSec": -1},  # v4: Ransome's account, real (the phrenology top block stays out)
               {"srcId": "SRC-084", "kind": "video", "file": LAB_TUBES, "size": [1280, 720], "focus": 0.5, "clipStartSec": 4, "label": " ", "atSec": -1}]},
    "cut", drop=ALL(71, 72, 73), themeId=FOREST, extra=KEEP + ["VIS-008", "TXT-020", "SRC-084", "SRC-067"],
    ground={"kind": "collage", "seed": 8, "dim": 0.34, "tex": "theme", "items": [{"srcId": "SRC-003", "file": P43, "size": [1920, 2813]}, {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230]}, {"srcId": "SRC-076", "file": HOOPER["file"], "size": [2338, 3050]}, {"srcId": "SRC-067", "file": SRC + "henry1854_p199.jpg", "size": [1600, 2804]}]}, groundInTheme=True)
chips(t2, 52, [("Dalton: a blue fluid", 174.1, 180, 180, {"strikeSec": 176.34})], maxw=760)  # C+D: both rows held from the start, each struck on its beat
chips(t2, 52, [("Young: no “red” fibres", 174.1, 1044, 180, {"strikeSec": 178.69})], maxw=760)
for pn in ov(t2)["chips"]:
    pn["inkStrike"] = True  # strike in ink (Designer)
labels(t2, ("RANSOME'S ACCOUNT · HENRY 1854", 174.02, 528, 882, {"align": "center", "size": 22}), (LAB, 174.02, 1392, 882, {"align": "center", "size": 22}),
       ("FELL TO A WATCH-GLASS · 1844", 176.34, 528, 936, {"align": "center", "size": 24}),
       ("FELL TO DNA FROM A SPECK · 1995", 178.69, 1392, 936, {"align": "center", "size": 24}))

# ================================================================ U1 · THE QUESTION (181.25-186.31): the real geranium again, wide (v4; Forest, clean)
u1 = shot(B(74, 75), "U1_question", "FootagePlate",
          {"srcId": "SRC-072", "file": SRC + "geranium_cockley_unsplash.jpg", "kind": "image", "size": [2600, 1733], "crop": [0, 0, 2600, 1462], "push": 0.02, "warmth": [0, 0], "startSec": -1},
          "band", transition={"dir": "down", "tone": "dark"}, drop=ALL(74, 75), themeId=FOREST, clean=True, extra=KEEP + ["VIS-016", "SRC-072"])
honesty(u1, "PHOTO TODAY")
labels(u1, ("What was different", 183.31, 120, 850, {"size": 50, "plain": True, "face": "serif", "ink": "#FBF3EC"}),
       ("about his eyes?", 184.25, 120, 918, {"size": 50, "plain": True, "face": "serif", "ink": "#F2B233"}))  # v5 O: the question in the leaves' empty space (no chips); the key half in the saffron accent
cue("SFX-026", 183.31, -25.0)
cue("SFX-026", 184.25, -25.0)
cue("SFX-016", 181.25, -24.0, file="public/sfx/kit/tactile/pages_move.wav")

# ================================================================ U2 · THE SCREEN AGAIN (186.31-190.53): the live sub-pixels (Forest; bookends C3)
u2 = shot(B(76, 77), "U2_screen", "FootagePlate",
          {"srcId": "SRC-017", "file": SRC + "rgb_pixels_mixkit258.mp4", "kind": "video", "size": [1920, 1080], "push": 0.02, "warmth": [0, 0], "startSec": -1},
          "slide", drop=ALL(76, 77), themeId=FOREST, extra=KEEP + ["VIS-016", "SRC-017"])
labels(u2, ("TODAY · A SCREEN, CLOSE UP", 188.29, 1800, 84, {"align": "right", "size": 24}))
chips(u2, 72, [("right now", 189.01, 120, 130, {"accent": True})])
cue("SFX-024", 186.23, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", 188.29, -25.0)

# ================================================================ V · THE WAIT (190.53-200.60): L1's rail again, wide: about 150 years (v4)
V_CARDS = [  # (object, landing word time): one entrance per beat, a held layout of the act's real items (study options B, C)
    ({"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [300, 380], "w": 405, "rot": -1, "label": {"text": "JOHN DALTON · 1834"}}, 190.60),
    ({"srcId": "SRC-076", "file": HOOPER["file"], "size": [2338, 3050], "at": [715, 380], "w": 383, "rot": 1}, 193.24),
    ({"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804], "at": [1070, 380], "w": 285, "rot": -1}, 195.32),
    ({"srcId": "SRC-082", "file": LAB_ROBOT, "size": [2560, 1707], "at": [1525, 380], "w": 600, "rot": 1, "label": {"text": LAB}}, 197.46)]
v = shot(B(78, 79, 80, 81), "V_wait", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    dict(o, atSec=r(t_), enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=10) for o, t_ in V_CARDS]},
    "band", transition={"dir": "down", "tone": "dark"}, drop=ALL(78, 79, 80, 81), extra=KEEP + ["VIS-058", "SRC-004", "SRC-076", "SRC-067", "SRC-082"],
    themeId=FOREST, groundInTheme=True, ground=FOREST_CARD([960, 400]))  # Designer v3 / study: V built from the act's own real items, filled, not a sparse rail
for (o, t_), (yr, x0) in zip(V_CARDS[:3], [(1834, 300 - 202 + 18), (1803, 715 - 191 + 18), (1854, 1070 - 142 + 16)]):
    labels(v, ("/" + str(yr), t_ + 0.8, x0, 150, {"size": 28}))  # A: each period card's year stamp, in as it lands (the cards arrive one a beat); the plate and page carry only their stamps (their name tags ran together under 4 cards)
# C+D: T2's strike list carried to the answer, held at the right, one build per beat
chips(v, 46, [("Dalton: a blue fluid", 190.60, 1180, 760, {"strikeSec": 190.60}), ("Young: no “red” fibres", 190.60, 1180, 840, {"strikeSec": 190.60}),
              ("about 150 years", word("150", 194.0), 1180, 930, {"accent": True})])
for pn in ov(v)["chips"]:
    pn["inkStrike"] = True
for o, t_ in V_CARDS:
    cue("SFX-028", round(t_ + 0.8 - 0.1, 2), -26.0, file="public/sfx/kit/pixabay/paper_handle_v1.wav")  # every landing has its sound
cue("SFX-024", 190.45, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-018", 190.9, -32.0, file="public/sfx/kit/mechanical/ticker_run.wav", dur=3.0)

# ---- grounds v3 §4.5: TODAY footage keeps its own surface (no act grain, grade wash or film dust; DIRECTOR rule 25)
for x in (a, c2, c3, j1, l2a, p2, t1, u2):
    x["clean"] = True

# ---- the act's theme switches (designed transitions only) and shot checks
assert [x["id"] for x in shots][0] == "A_lab"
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
