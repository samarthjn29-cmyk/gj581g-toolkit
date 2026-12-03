"""WCL-E02 act 2 'The shelf that waits': the Gate 2 act file (src/episodes/ep02-act02.json) from the approved Gate 1 beat
sheet (gate1_act2/act2_rows.json, 77 beats, 0-197.95 s; Sam approved Gate 1 on 3 Dec 2026), the Director's plan
(director/ep02-act02_plan.md, 30 shots A-ZB, briefs in director/ep02-act02_brief.md) and the on-screen fact-check
(gate1_act2/gate1_act2_onscreen_factcheck.md; every FIX applied: the page's own words "has never been observed by
anatomists", `blue, green, and red pigments` lit in the 1986 title, `BOTH DIED`, the colour-top sectors unlabelled).
Gate 1 decisions carried: the Blitz beats (rows 6-7) are a drawn ILLUSTRATION (LinocutPlate `searchlights`, no IWM
picture: SRC-101 deleted); act 2 opens on act 1's last frame (V_wait, held at its drifted 1.02 scale); act 2 ends at
197.95 s on "First, then, we need Young's idea." (Sam cut the last sentence; act 3 opens on the screen).
Narration: Sam's take 02_shelf.mp3 (public/episodes/wcl-e02, 197.98 s, take v3 with the re-recorded line 29) from
0.00 s. The registry has no NAR row for it yet (NAR-008 is act 1): the voice block is written under `voicePending`
until NAR-009 is registered; the Episode composition throws on an unregistered ID, so it cannot be `voice` yet.
Theme LOK-036 Rose Clay for the period story (1855-1875); LOK-037 Forest for the bridge, 2012, 1986 and today, each
entered through a designed transition.
Component additions for this act (3 Dec 2026, smallest that serve): ObjectEntrance `exit` (an object slides off an edge)
and `hold` (a fixed camera scale, so A opens on V_wait's drifted frame); LinocutPlate scene `searchlights`.
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act2/make_act2.py [OUT.json]"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
G1 = os.path.join(HERE, "..", "gate1_act2")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act02.json")
ROWS = {r[0]: r for r in json.load(open(os.path.join(G1, "act2_rows.json")))}
CUTS = {c[0]: c[4] for c in json.load(open(os.path.join(G1, "act2_cuts.json")))}
BEAT = {k: (float(r[2]), float(r[3])) for k, r in ROWS.items()}
ACT_END = BEAT["E02-A2-77"][1]
assert len(ROWS) == 77 and abs(ACT_END - 197.95) < 0.01
VOICE_SEC = 197.98  # ffprobe of public/episodes/wcl-e02/02_shelf.mp3 (197.982 s)
WORDS = [(t.strip(".,;?!\"'“”…").lower(), x, y) for t, x, y in json.load(open(os.path.join(G1, "act2_words_trimmed.json")))]


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w.lower() and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


TRN = {"match": "TRN-015", "flood": "TRN-021", "morph": "TRN-009", "lens": "TRN-017", "draft": "TRN-002", "band": "TRN-011",
       "block": "TRN-012", "slide": "TRN-007", "tear": "TRN-026", "cut": "TRN-001", "rgb": "TRN-027", "leak": "TRN-024", "push": "TRN-006"}
B = lambda *n: [f"E02-A2-{k:02d}" for k in n]
SRC = "public/assets/sources/"
TEX = "public/assets/textures/texturelabs/"
ROSE, FOREST = "LOK-036", "LOK-037"
KEEP = ["LOK-010", "MOT-013"]
shots, cues = [], []


def shot(beats, sid, letter, component, props, transitionIn, uses=(), **kw):
    assert all(CUTS[b] == letter for b in beats), (sid, beats, [CUTS[b] for b in beats])
    s, e = BEAT[beats[0]][0], BEAT[beats[-1]][1]
    r = lambda x: round(x - s, 2)
    assets = []
    for x in [TRN[transitionIn]] + (["TRN-001"] if len(beats) > 1 else []) + KEEP + list(uses):
        if x not in assets:
            assets.append(x)
    d = {"id": sid, "beats": beats, "start": s, "end": e, "component": component, "assets": assets,
         "props": props(r) if callable(props) else props, "beatTimes": [[b, BEAT[b][0], BEAT[b][1]] for b in beats],
         "transitionIn": transitionIn}
    for k, v in kw.items():
        d[k] = v(r) if callable(v) else v
    if d.get("themeId"):
        need(d, d["themeId"])
    if "ground" in d:
        g_ = d["ground"]
        gid = {"blur": "LOK-028", "paper": "LOK-027", "collage": "VIS-050"}.get(g_["kind"], "VIS-078")
        need(d, *[x for x in [gid, g_.get("srcId"), (g_.get("source") or {}).get("srcId")] + [it["srcId"] for it in g_.get("items", [])] + (["TEX-009"] if isinstance(g_.get("tex"), dict) else []) if x])
    shots.append(d)
    return d


def need(d, *xs):
    for x in xs:
        if x not in d["assets"]:
            d["assets"].append(x)


def ov(d):
    return d.setdefault("overlay", {})


# Act 2's own chip and tag look (Sam, 3 Dec 2026, anti-repetition pass 3): letterpress small caps on aged paper for the
# 1855-1875 story, a clean modern chip for 1986 and today; A keeps act 1's chips (its first frame is act 1's last frame);
# tags over footage stay on the dark chip (STYLE finish 7)
MODERN_SHOTS = {"D_record", "P_2012", "R_red", "T_1986", "U_genes", "ZB_screen"}
PLAIN_TAG_SHOTS = {"A_shelf", "R_red", "ZB_screen"}
look = lambda d: None if d["id"] == "A_shelf" else ("modern" if d["id"] in MODERN_SHOTS else "letterpress")


def labels(d, *ls):
    """mono tags (TXT-010) in act seconds: (text, at, x, y, opts)"""
    s = d["start"]
    for text, at, x, y, o in ls:
        assert d["start"] - 6 <= at <= d["end"], f"{d['id']}: label '{text}' at {at} outside the shot"
        spec = {"text": text, "atSec": round(at - s, 2), "x": x, "y": y, **{k: (round(v - s, 2) if k == "untilSec" else v) for k, v in o.items()}}
        if d["id"] not in PLAIN_TAG_SHOTS and not o.get("plain"):
            spec["look"] = look(d)
        ov(d).setdefault("labels", []).append(spec)
    need(d, "TXT-010")


def honesty(d, text, at=None, y=84, x=1800):
    labels(d, (text, d["start"] + 0.4 if at is None else at, x, y, {"align": "right", "size": 22}))


def dateline(d, parts, until=None):
    s = d["start"]
    t = {"parts": [{"text": p, "atSec": round(a - s, 2)} for p, a in parts], "at": "corner"}
    if until is not None:
        t["untilSec"] = round(until - s, 2)
    ov(d)["tag"] = t
    need(d, "TXT-011")


def chips(d, size, cs, until=None, maxw=None, sound=True, arrows=None):
    s = d["start"]
    for t, at, x, y, ex in cs:
        room = maxw or (1800 - x)
        size = min(size, int(room / (0.53 * len(t) + 0.8)))
        assert d["start"] - 6 <= at <= d["end"], f"{d['id']}: chip '{t}' at {at} outside the shot"
    assert sum(1 for *_, ex in cs if ex.get("accent")) <= 1, f"{d['id']}: one accent chip per panel"
    panel = {"size": size, **({"look": look(d)} if look(d) else {}), "chips": [{"text": t, "atSec": round(at - s, 2), "x": x, "y": y, **{k: (round(v - s, 2) if k in ("strikeSec", "dimSec") else v) for k, v in ex.items()}} for t, at, x, y, ex in cs]}
    if arrows:
        panel["arrows"] = [{"atSec": round(a - s, 2), "from": f, "to": t} for a, f, t in arrows]
    if until is not None:
        assert d["start"] < until <= d["end"] + 0.01, f"{d['id']}: until {until} outside the shot"
        panel["untilSec"] = round(until - s, 2)
        panel["exitSec"] = 0.3
    ov(d).setdefault("chips", []).append(panel)
    need(d, "TXT-024")
    if sound:
        for _, at, *_ in cs:
            if at > d["start"]:
                cue("SFX-026", at, -25.0)
    return panel


def quote(d, lines, src, src_xy, size=56, until=None):
    """a verbatim quote (TXT-025): lines of (x, y, [(word, atSec act)]), its source chip under it"""
    s = d["start"]
    last = max(a for _, _, ws in lines for _, a in ws)
    q = {"lines": [{"x": x, "y": y, "words": [{"text": w, "atSec": round(a - s, 2)} for w, a in ws]} for x, y, ws in lines],
         "source": {"text": src, "atSec": round(min(last, lines[0][2][0][1] + 1.2) - s + 0.3, 2), "x": src_xy[0], "y": src_xy[1]}, "size": size, **({"look": look(d)} if look(d) else {})}
    if until is not None:
        q["untilSec"] = round(until - s, 2)
        q["source"]["untilSec"] = round(until - s, 2)
    ov(d).setdefault("quotes", []).append(q)
    need(d, "TXT-025")
    return q


def spoken(text, after, step=None):
    """the words of `text` on their spoken times (from `after`), for a quote that builds as it is read"""
    out, t = [], after
    for w in text.split():
        k = w.strip(".,;?!\"'“”…").lower()
        try:
            a = word(k, t)
            t = a
        except KeyError:
            a = round(t + 0.12, 2)
            t = a
        out.append((w, a))
    return out


def mark(sh, kind, at, at_sec, **kw):
    ov(sh).setdefault("marks", []).append({"kind": kind, "at": at, "atSec": round(at_sec - sh["start"], 2), **kw})


def PEN(sh, kind, at, at_sec, **kw):
    mark(sh, kind, at, at_sec, pen=True, **kw)


STAMP = lambda d, year, x, y: labels(d, ("/" + str(year), d["start"] + 0.1, x, y, {"size": 30}))  # A: the year stamp inside the real item
PLATE = lambda d, lines, at, x, y, ink, size=22: labels(d, (lines[0], at, x, y, {"size": size, "lines": lines[1:], "plain": True, "rule": True, "ink": ink}))  # N: plate data
SERIF = lambda d, text, at, x, y, ink, size=50, **o: labels(d, (text, at, x, y, {"size": size, "plain": True, "face": "serif", "ink": ink, **o}))  # O: serif label in the picture's own space
CALLOUT = lambda d, at, to, text, at_sec: mark(d, "callout", at, at_sec, to=to, text=text)  # J


def cue(sid, at, db, **extra):
    if "dur" in extra:
        extra["endSec"] = round(at + extra.pop("dur"), 2)
    cues.append((sid, round(at, 2), db, extra))


def drifted(pt, t, d, amount=0.025):
    """where a page point sits at act time t under a component's slow drift (scale about the frame centre)"""
    p = min(1, max(0, (t - d["start"]) / (d["end"] - d["start"])))
    z = 1 + amount * (1 - math.cos(math.pi * p)) / 2
    return [round(960 + (pt[0] - 960) * z), round(540 + (pt[1] - 540) * z)]


# grounds (grounds v3; Designer v3 stocks)
FOREST_CARD = lambda at: {"kind": "paper", "tone": "dark", "tex": "theme", "light": {"at": at, "size": 1000, "strength": 0.13}}
DESK = lambda light, **kw: {"kind": "paper", "tone": "dark", "stock": "desk", "light": light, "grain": 0.05, **kw}
KRAFT_CARD = lambda light, **kw: {"kind": "paper", "tone": "dark", "stock": "kraft", "tex": {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.22}, "light": light, "grain": 0.05, **kw}
KRAFT_SHEET = {"kind": "paper", "tone": "light", "stock": "kraft"}
# no plain colour grounds (Sam, 3 Dec 2026, TOOLBOX 7b): real paper with grain, light fall-off and dark edges; a fine grid
# (PolyMatter) under data; a faint period diaper (art study J) under the rails; pages and photos pale or blurred behind words
PAPER_TEX = {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.3, "blend": "overlay"}
FOREST_PAPER = lambda at, **kw: {"kind": "paper", "tone": "dark", "tex": PAPER_TEX, "light": {"at": at, "size": 950, "strength": 0.3}, "grain": 0.07, "falloff": "rgba(6,18,12,0.82)", **kw}
KRAFT_LIT = lambda light, **kw: {"kind": "paper", "tone": "dark", "stock": "kraft", "tex": {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.3}, "light": light, "grain": 0.07, "falloff": "rgba(52,30,16,0.72)", **kw}
KRAFT_LIT_SHEET = lambda at, **kw: {"kind": "paper", "tone": "light", "stock": "kraft", "tex": {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.3}, "light": {"at": at, "size": 1000, "strength": 0.3}, "pattern": {"kind": "diaper", "opacity": 0.09}, **kw}
DATA_GRID = {"step": 36, "opacity": 0.09}
CARD_ZOOM = 1.3  # six-channel check (Sam 3 Dec 2026, fill the frame): P and T's citation cards about 55% of the height
ZC = lambda pt, z=CARD_ZOOM: [round(960 + (pt[0] - 960) * z), round(540 + (pt[1] - 540) * z)]  # a mark measured on the unzoomed card
OFFWHITE_SHEET = {"kind": "paper", "tone": "light", "stock": "offwhite"}

# sources
WILSON_T = {"srcId": "SRC-088", "file": SRC + "wilson1855_title.jpg", "size": [2510, 4348]}
WILSON_151 = {"srcId": "SRC-088", "file": SRC + "wilson1855_p151_top.jpg", "size": [2478, 4333]}
WILSON_L = {"srcId": "SRC-089", "file": SRC + "wilson1855_p153_maxwell_letter.jpg", "size": [2478, 4333]}
MAXWELL = {"srcId": "SRC-090", "file": SRC + "maxwell_stodart1881_wellcome.jpg", "size": [1600, 2335]}
TOP = {"srcId": "SRC-091", "file": SRC + "maxwell_with_top_commons.jpg", "size": [300, 388]}
TAIT = {"srcId": "SRC-092", "file": SRC + "tait_hole1884_wellcome.jpg", "size": [1600, 2140]}
WRECK = {"srcId": "SRC-094", "file": SRC + "lagerlunda1875_wreck.jpg", "size": [800, 386]}
HOLMGREN = {"srcId": "SRC-095", "file": SRC + "holmgren_photo_wellcome.jpg", "size": [1600, 2398]}
HOLM_T = {"srcId": "SRC-096", "file": SRC + "holmgren1877_title.jpg", "size": [2042, 3386]}
HOLM_P = {"srcId": "SRC-096", "file": SRC + "holmgren1877_wool_plate.jpg", "size": [2050, 3340]}
WOOLS = {"srcId": "SRC-097", "file": SRC + "berlin_wools_table1884.jpg", "size": [1914, 2887]}
YOUNG = {"srcId": "SRC-100", "file": SRC + "young_thomson1840_lawrence_wellcome.jpg", "size": [1600, 2214]}
EYE_MODEL = {"srcId": "SRC-047", "file": SRC + "eye_model_wellcome_L0058734.jpg", "size": [1920, 1278]}
Y315 = SRC + "young1807_v2_p315.jpg"
Y21 = SRC + "young1802_p21.jpg"
STOP = SRC + "stoplight_timelapse_mixkit127.mp4"
SUBPX = SRC + "screen_subpixels_maltsev_unsplash.jpg"
CREAM, DARK_INK = "#F3E9DC", "#2A1F14"
YOUNG_LABEL = "Young: no “red” fibres"

# ================================================================ A · THE SHELF (0.00-6.62): act 1's last frame, then one card is left (Forest)
# V_wait (act 1) ends with four cards at rest, drifted to 1.02, its year stamps and the struck list: A opens on that frame
V_CARDS = [
    {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [300, 380], "w": 405, "rot": -1, "label": {"text": "JOHN DALTON · 1834"}},
    {"srcId": "SRC-076", "file": SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", "size": [2338, 3050], "at": [715, 380], "w": 383, "rot": 1},
    {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804], "at": [1070, 380], "w": 285, "rot": -1},
    {"srcId": "SRC-082", "file": SRC + "lab_pipetting_robot_nci_unsplash.jpg", "size": [2560, 1707], "at": [1525, 380], "w": 600, "rot": 1, "label": {"text": "TODAY · NOT THE 1995 LAB"}}]
A_OFF = 2.55  # the three other cards slide off in the pause after 'Which' (beat 2 opens 2.49)
A_EXIT = {"SRC-004": ("left", 0.0), "SRC-076": ("left", 0.12), "SRC-082": ("right", 0.06)}
A_MOVE = A_OFF + 0.5  # Gate 2 (Sam 3 Dec 2026, fill the frame): the 1854 account, left alone, glides left and grows to 84% of the frame height
A_TO = {"at": [640, 540], "w": 520, "rot": -1.5, "sec": 1.2}
a = shot(B(1, 2, 3), "A_shelf", "A", "ObjectEntrance", lambda r: {"startSec": -1, "hold": 1.02, "objects": [
    dict(o, atSec=-6 + i * 0.1, enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=10,
         **({"exit": {"atSec": r(A_OFF + A_EXIT[o["srcId"]][1]), "to": A_EXIT[o["srcId"]][0], "sec": 0.9}} if o["srcId"] in A_EXIT else {"move": {**A_TO, "atSec": r(A_MOVE)}})) for i, o in enumerate(V_CARDS)]},
    "cut", uses=["VIS-058", "MOT-015", "SRC-004", "SRC-076", "SRC-067", "SRC-082"], themeId=FOREST, groundInTheme=True,
    ground={**FOREST_CARD([960, 400]), "source": {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804], "focus": [0.5, 0.6], "zoom": 1.0, "opacity": 0.12, "inSec": round(A_MOVE + 0.6, 2)}})  # TOOLBOX 7b: the account pale behind once the card is alone; frame 0 unchanged (the join)
for yr, x0, src in [(1834, 116, "SRC-004"), (1803, 542, "SRC-076"), (1854, 944, "SRC-067")]:
    labels(a, ("/" + str(yr), -1.0, x0, 150, {"size": 28, "untilSec": A_OFF - 0.05 if src in A_EXIT else A_MOVE - 0.4}))
labels(a, ("/1854", A_MOVE + A_TO["sec"] + 0.1, 402, 110, {"size": 30}))  # its stamp again, inside the moved card's top-left
chips(a, 46, [("Dalton: a blue fluid", -1.0, 1180, 760, {"strikeSec": -1.0}), (YOUNG_LABEL, -1.0, 1180, 840, {"strikeSec": -1.0})], sound=False)
chips(a, 46, [("about 150 years", -1.0, 1180, 930, {"accent": True})], until=A_OFF, sound=False)
for pn in ov(a)["chips"]:
    pn["inkStrike"] = True
need(a, "TXT-020")  # act 1's two struck lines, carried (no new strike)
SERIF(a, "what was left, kept dry", word("shelf"), 930, 668, CREAM, size=38)  # O: in the space beside the 1854 account
chips(a, 64, [("read them?", word("read", 4.0), 1180, 930, {"accent": True})])
cue("SFX-024", A_OFF - 0.05, -22.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")
cue("SFX-016", A_OFF + 0.1, -28.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ B · THE KEEPERS (6.62-12.31): a chain of hands (kraft)
b = shot(B(4, 5), "B_keepers", "B", "EvidenceChain", lambda r: {"startSec": -0.6, "nodes": [
    {"id": "frag", "at": [400, 600], "atSec": 0.1, "label": "THE FRAGMENTS", "sub": "KEPT DRY · 1844", "icon": "jar", "size": 300},
    {"id": "hall", "at": [960, 290], "atSec": r(word("student", 7.0)), "label": "DALTON HALL", "sub": "A STUDENT HALL, MANCHESTER", "icon": "house", "size": 250},
    {"id": "soc", "at": [1510, 600], "atSec": r(word("then", 9.0)), "label": "MANCHESTER LITERARY &", "sub": "PHILOSOPHICAL SOCIETY", "icon": "bank", "accent": True, "size": 290}],  # Gate 2 (Sam 3 Dec 2026): nodes 250-300 px, the chain spans 140-830
    "links": [{"from": "frag", "to": "hall", "atSec": r(word("student", 7.0)) + 0.3, "sec": 0.8},
              {"from": "hall", "to": "soc", "atSec": r(word("then", 9.0)) + 0.3, "sec": 0.8}]},
    "slide", uses=["VIS-053"], ground=KRAFT_LIT({"at": [960, 480], "size": 1000, "strength": 0.32}))
SERIF(b, "kept them", word("kept", 8.0), 960, 640, DARK_INK, size=64, align="center")  # the one strong label, in the chain's open middle
cue("SFX-024", 6.55, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", word("student", 7.0) + 0.6, -25.0)
cue("SFX-026", word("society", 10.0), -25.0)

# ================================================================ C · AIR RAIDS (12.31-17.73): drawn, tagged ILLUSTRATION (no licensed raid photo)
c = shot(B(6, 7), "C_raids", "C", "LinocutPlate", {"scene": "searchlights", "seed": 7, "startSec": -1},
         "lens", uses=["VIS-068"], transition={"durSec": 0.7, "blur": 14})
honesty(c, "ILLUSTRATION")
STAMP(c, 1940, 120, 140)
labels(c, ("MANCHESTER", word("raids", 13.0) - 0.2, 120, 960, {"size": 24}))
SERIF(c, "wartime air raids", word("wartime", 13.0), 120, 220, CREAM, size=46, untilSec=word("not", 14.5) - 0.1)
cue("SFX-020", 12.25, -24.0, file="public/sfx/kit/whoosh/low_whoosh_v1.wav")

# ================================================================ D · THE RECORD (17.73-21.13): the museum record, rebuilt (Forest)
d = shot(B(8), "D_record", "D", "CleanUICard", lambda r: {"kicker": "SCIENCE MUSEUM GROUP COLLECTION", "title": "Remains of John Dalton's eyes",
    "nodes": [{"label": "Object number", "detail": "Y1997.6.38"}, {"label": "Held", "detail": "Manchester · since 1997"}],
    "firstSec": r(word("science", 18.0)), "stepSec": 1.1,
    "beside": {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "imgSize": [996, 1230], "h": 720, "label": "JOHN DALTON · 1834"}},  # Gate 2: real material large
    "band", transition={"dir": "up", "tone": "paper"}, uses=["VIS-006", "SRC-069", "SRC-004"], themeId=FOREST, groundInTheme=True, ground=FOREST_PAPER([900, 460]))
cue("SFX-024", 17.65, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-026", word("science", 18.0), -25.0)
cue("SFX-026", word("manchester", 19.5), -25.0)

# ================================================================ E · OUT IN THE WORLD (21.13-25.56): the act's own sources, a collage (Rose)
# anti-repetition (Sam 3 Dec 2026): one picture in at most 2 shots; E and Q no longer carry the wreck/title page twice more
COLLAGE_E = [WILSON_151, HOLM_T, HOLM_P]
e = shot(B(9, 10), "E_world", "E", "KineticLine", lambda r: {"lines": [{"text": "OUT IN THE WORLD", "atSec": r(word("world")), "style": "mono"}, {"text": "a problem", "atSec": r(word("problem"))}], "align": "centre"},
         "block", transition={"color": "#1550A8", "side": "right"}, uses=["VIS-020"],
         ground={"kind": "collage", "seed": 11, "dim": 0.55, "tex": "theme", "bold": True, "clear": {"at": [960, 560], "w": 1250, "h": 560}, "items": [{"srcId": x["srcId"], "file": x["file"], "size": x["size"]} for x in COLLAGE_E]})
cue("SFX-026", word("problem"), -25.0)
cue("SFX-024", 21.05, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ F · WILSON'S TITLE (25.56-38.95): page 1 of 3 (spotlight), plate data beside
FK, FX0, FY0 = 760 / 2510, 1000, None  # the page 760 px wide, its left edge at x 1000
F_Y = 2174  # page y held at screen 540
FOY = 540 - F_Y * FK
fpt = lambda X, Y: [round(FX0 + X * FK), round(FOY + Y * FK)]
f = shot(B(11, 12, 13, 14, 15, 16), "F_wilson", "F", "PageStage", lambda r: {
    "srcId": "SRC-088", "file": WILSON_T["file"], "imgSize": [2510, 4348], "mode": "spotlight",
    "cols": [round(-(FX0 - (960 - 380)) / FK), round(-(FX0 - (960 - 380)) / FK) + 2510], "width": 760, "frames": [{"atSec": 0, "y": F_Y}],
    "spot": {"box": [250, 1968, 1900, 182], "atSec": r(word("subtitle", 32.0))},
    "highlights": [{"box": [270, 1978, 1866, 72], "atSec": r(word("danger", 33.0))}, {"box": [420, 2072, 1545, 72], "atSec": r(word("railway", 36.0))}],
    "source": ""},
    "match", focus=[700, 520], uses=["VIS-072", "SRC-088"],
    ground=KRAFT_CARD({"at": [1380, 540], "size": 950, "strength": 0.24}))
dateline(f, [("EDINBURGH · 1855", word("edinburgh", 25.5))])
STAMP(f, 1855, 1018, 120)
PLATE(f, ["RESEARCHES ON COLOUR-BLINDNESS", "GEORGE WILSON, M.D.", "EDINBURGH · 1855"], word("george", 27.5), 150, 330, CREAM, size=26)
chips(f, 52, [("called the first book on colour blindness", word("first", 29.5), 150, 560, {})], until=word("look", 31.5) - 0.2, maxw=780)
L2 = fpt(420 + 1545, 2136)
PEN(f, "underline", drifted([fpt(420, 2148)[0], fpt(420, 2148)[1]], 36.8, f), word("railway", 36.0) + 0.3, to=drifted([L2[0], fpt(0, 2148)[1]], 36.8, f))
cue("SFX-024", 25.48, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-006", 25.9, -24.0)
cue("SFX-017", word("railway", 36.0) + 0.3, -26.0, file="public/sfx/kit/tactile/pencil_stroke.wav")

# ================================================================ G · TALKING IN COLOUR (38.95-43.30): two lamp rows, drawn (ILLUSTRATION)
LAMP_R, LAMP_G = "#C8402F", "#3E9B5A"  # data colours (a red and a green lamp; no claim about which meant what)
# Gate 2 (Sam 3 Dec 2026): round period lamps drawn in the act's linocut (a signal post's lamp case; a ship's two side lights), tagged ILLUSTRATION
g = shot(B(17, 18), "G_lamps", "G", "LinocutPlate", lambda r: {"scene": "lamps", "seed": 17, "startSec": -1,
    "lamps": {"railAtSec": r(word("trains", 40.0)), "marineAtSec": r(word("ships", 40.5)), "red": LAMP_R, "green": LAMP_G}},
    "draft", transition={"angle": 8, "dir": "right"}, uses=["VIS-068"])
honesty(g, "ILLUSTRATION")
labels(g, ("RAILWAY SIGNALS", word("trains", 40.0), 540, 990, {"size": 26, "align": "center"}), ("MARINE SIGNALS", word("ships", 40.5), 1470, 990, {"size": 26, "align": "center"}))
SERIF(g, "talking in colour", word("colour", 42.0) - 0.1, 1470, 150, CREAM, size=50, align="center")
cue("SFX-026", word("trains", 40.0) + 0.05, -27.0)
cue("SFX-026", word("ships", 40.5) + 0.05, -27.0)

# ================================================================ H · THE LETTER IN THE BOOK (43.30-50.67): the book, the letter slides out, Maxwell's badge
H_LET = 48.05 - 0.15  # 'reprinted'
h = shot(B(19, 20, 21), "H_letter", "H", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    dict(WILSON_L, at=[1150, 540], w=500, rot=1.5, atSec=r(H_LET), enter={"kind": "path", "path": [[600, 560], [900, 548]], "sec": 0.9}, shape="flat", edge=0),
    dict(WILSON_T, at=[560, 560], w=500, rot=-2, atSec=-0.9, enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=0)]},
    "slide", uses=["VIS-058", "MOT-015", "SRC-088", "SRC-089"], ground=DESK({"at": [860, 520], "size": 1100, "strength": 0.3}))
SERIF(h, "Wilson's warning", word("warning", 43.5), 1000, 260, CREAM, size=46, untilSec=H_LET - 0.2)
PLATE(h, ["PRINTED IN THE BOOK", "PP. 153-159", "DATED 4 JAN. 1855"], H_LET + 1.1, 1450, 640, CREAM, size=24)
ov(h)["stickers"] = [{**{k: v for k, v in MAXWELL.items()}, "crop": [470, 620, 560, 560], "at": [1620, 300], "w": 190, "atSec": round(word("james", 48.5) - h["start"], 2),
                      "badge": True, "edge": 0, "tag": {"text": "JAMES CLERK MAXWELL", "dy": 18, "align": "centre"}}]
need(h, "SRC-090", "VIS-060")
cue("SFX-024", 43.22, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-028", H_LET + 0.8, -24.0, file="public/sfx/kit/pixabay/paper_sheet_v1.wav")
cue("SFX-026", word("james", 48.5) + 0.3, -25.0)

# ================================================================ I1 · THE TOP (50.67-54.07): the real photo, at its own shape over its own blur
i1 = shot(B(22), "I1_top", "I", "CutoutRig", lambda r: {"finish": "paper", "lightFrom": "top-left", "round": 18,
    "objects": [dict(TOP, at=[640, 540], w=560, atSec=-1, rest=-1.5)]},
    "lens", uses=["VIS-034", "SRC-091"], transition={"durSec": 0.7, "blur": 14},
    ground={"kind": "blur", "srcId": "SRC-091", "file": TOP["file"], "size": TOP["size"], "focus": [0.5, 0.5], "blurPx": 30, "brightness": 0.5})
labels(i1, ("JAMES CLERK MAXWELL", 50.8, 1010, 300, {"size": 26}))
CALLOUT(i1, [425, 800], [1010, 640], "HIS COLOUR TOP", word("spinning", 51.0) + 0.3)
SERIF(i1, "paper discs of colour", word("paper", 52.0), 1010, 470, CREAM, size=44)

# ================================================================ I2 · SPIN (54.07-58.51): the discs blur into one (SIMULATION), the photo kept beside
SECT = ["#C8402F", "#3E9B5A", "#2F5FA8"]
MIX = "#" + "".join(f"{round(sum(int(c[k:k + 2], 16) for c in SECT) / 3):02X}" for k in (1, 3, 5))
i2 = shot(B(23, 24), "I2_spin", "I", "SwatchRows", lambda r: {"columns": [" ", "  ", "   "], "startSec": -1, "zoom": 1.3, "zoomAtX": 1060, "head": False, "rows": [
    {"name": "PAPER DISCS", "atSec": -1, "cells": [{"color": c_, "atSec": -1, "fillSec": -0.6} for c_ in SECT]},
    {"name": "SPUN", "nameAtSec": r(word("spin", 54.0)), "atSec": r(word("spin", 54.0)) - 0.2, "cells": [{"color": MIX, "atSec": r(word("spin", 54.0)), "fillSec": r(word("blur", 55.0))}]}]},
    "slide", uses=["VIS-017"],
    ground={"kind": "paper", "tone": "light", "stock": "cream", "light": {"at": [1100, 460], "size": 1000, "strength": 0.3},
            "source": {**TOP, "focus": [0.5, 0.5], "zoom": 1.0, "opacity": 0.24, "blurPx": 16}})  # TOOLBOX 7b: the top's own photo, blurred and darkened behind the discs; anti-repetition: the top's photo stays in I1 and J only
honesty(i2, "SIMULATION")
labels(i2, ("ONE COLOUR YOU CAN MEASURE", word("measure", 56.5), 1240, 900, {"size": 28, "align": "center"}))
cue("SFX-020", word("spin", 54.0) - 0.1, -24.0, file="public/sfx/kit/whoosh/low_whoosh_v2.wav")
cue("SFX-026", word("measure", 56.5), -25.0)

J_C, J_LY = (526, 1394), 880  # panel centres and label y, measured on the Gate 2 still (t61.17)
# ================================================================ J · TOP vs EYE (58.51-62.95): the limit, real both sides
j = shot(B(25, 26), "J_limit", "J", "SplitComparisonCard", lambda r: {"startSec": -1, "panels": [
    {**TOP, "kind": "image", "crop": [0, 184, 300, 204], "label": "", "atSec": -1},
    {**EYE_MODEL, "kind": "image", "crop": [0, 0, 1920, 1278], "label": "", "atSec": -0.6}]},
    "slide", uses=["VIS-008", "SRC-091", "SRC-047"], ground=KRAFT_SHEET)  # light kraft: the panel labels read in the theme ink
# Designer G2: the component's own labels (secondary ink, ~2:1 on kraft) read faint; set as TXT-010 chips under the panels
labels(j, ("MEASURES WHAT YOU SEE", j["start"] + 0.2, J_C[0], J_LY, {"size": 26, "align": "center"}), ("A MODEL OF AN EYE", j["start"] + 0.5, J_C[1], J_LY, {"size": 26, "align": "center"}))
chips(j, 64, [("can't open an eye", word("open", 61.0), 1010, 130, {"accent": True})])
cue("SFX-024", 58.43, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ K · MAXWELL TO TAIT (62.95-68.86): two badges and a letter between them (kraft)
k = shot(B(27, 28), "K_tait", "K", "EvidenceChain", lambda r: {"startSec": -0.6, "nodes": [
    {"id": "mx", "at": [500, 440], "atSec": 0.1, "label": "JAMES CLERK MAXWELL", "icon": "person", "size": 400},
    {"id": "tait", "at": [1420, 440], "atSec": r(word("tate", 66.0)) - 0.3, "label": "P. G. TAIT", "sub": "PHYSICIST · HIS OLD FRIEND", "icon": "person", "size": 400},
    {"id": "stu", "at": [960, 850], "atSec": r(word("students", 67.0)), "label": "ONE OF HIS STUDENTS", "icon": "question", "size": 150}],  # Gate 2: badges 430 (40% of the height), the chain spans 225-990
    "links": [{"from": "mx", "to": "tait", "atSec": r(word("wrote", 63.5)), "sec": 0.9, "token": {"text": "LETTER", "atSec": r(word("wrote", 63.5)) + 0.4, "sec": 1.1}},
              {"from": "mx", "to": "stu", "atSec": r(word("students", 67.0)) + 0.2, "sec": 0.7, "label": "ABOUT"}]},
    "band", transition={"dir": "down", "tone": "dark"}, uses=["VIS-053", "SRC-090", "SRC-092"],
    ground=KRAFT_LIT({"at": [960, 460], "size": 1000, "strength": 0.3}, source={**WILSON_L, "focus": [0.5, 0.3], "zoom": 1.0, "opacity": 0.2}))  # TOOLBOX 7b: Maxwell's printed letter, pale and large
dateline(k, [("1859", word("few", 62.9))])
ov(k)["stickers"] = [{**MAXWELL, "crop": [480, 680, 520, 520], "at": [500, 440], "w": 430, "atSec": 0.05, "badge": True, "edge": 0},
                     {**TAIT, "crop": [740, 400, 380, 380], "at": [1420, 440], "w": 430, "atSec": round(word("tate", 66.0) - 0.3 - k["start"], 2), "badge": True, "edge": 0}]
SERIF(k, "to his old friend", word("old", 64.0), 960, 330, DARK_INK, size=44, align="center")  # the one strong label, over the letter's path
need(k, "VIS-060")  # Designer G2: badges 262 wide cover the 240 node octagon (its corners showed past a 236 circle)
cue("SFX-024", 62.87, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
cue("SFX-026", word("tate", 66.0), -25.0)

# ================================================================ L · THE LETTER'S WORDS (68.86-79.10): the quote as said, word by word (kraft; QUOTED)
l = shot(B(29, 30, 31, 32), "L_quote", "L", "KeywordPanel", {"panel": {"chips": []}},
         "cut", uses=["TXT-024"], ground=KRAFT_LIT({"at": [760, 460], "size": 1100, "strength": 0.3}, source={**WILSON_L, "focus": [0.5, 0.55], "zoom": 1.0, "opacity": 0.2}))  # TOOLBOX 7b
Q1 = spoken("“I have got a good specimen of colour blindness", 69.0)
Q2 = spoken("in my class. I experimented on him yesterday.", Q1[-1][1])
Q3 = spoken("He is absent today", 74.6)
Q4 = spoken("I hope not in fear of the top.”", Q3[-1][1])
quote(l, [(180, 250, Q1), (180, 340, Q2), (180, 500, Q3), (180, 590, Q4)], "MAXWELL TO P. G. TAIT · 1859", (180, 720), size=58)
honesty(l, "QUOTED")
L_FEAR = word("fear", 77.0)
cue("SFX-017", word("in", 77.4) + 0.05, -26.0, file="public/sfx/kit/tactile/pencil_stroke.wav")

# ================================================================ M · LAGERLUNDA (79.10-90.23): near-black, then the real wreck photo
M_IN = word("stopped", 79.5)
m = shot(B(33, 34, 35, 36), "M_wreck", "M", "CutoutRig", lambda r: {"finish": "paper", "lightFrom": "top-left", "round": 14,
    "objects": [dict(WRECK, at=[960, 470], w=1200, atSec=r(M_IN), from_="bottom", rest=0)]},
    "block", transition={"color": "#16110E", "side": "left"}, uses=["VIS-034", "SRC-094"],
    ground={"kind": "blur", "srcId": "SRC-094", "file": WRECK["file"], "size": WRECK["size"], "focus": [0.5, 0.5], "blurPx": 34, "brightness": 0.38})
for o in m["props"]["objects"]:
    o["from"] = o.pop("from_")
STAMP(m, 1875, 392, 250)
labels(m, ("LAGERLUNDA · SWEDEN", word("lagerlunda", 84.0), 392, 640, {"size": 24}))
dateline(m, [("SWEDEN", word("sweden", 82.0)), ("NIGHT OF 14–15 NOVEMBER 1875", word("november", 82.5))])
CALLOUT(m, [1180, 395], [1480, 840], "TWO EXPRESS TRAINS", word("two", 86.0))
labels(m, ("9 KILLED", word("nine", 88.0), 960, 900, {"size": 44, "align": "center"}))
cue("SFX-024", 79.02, -22.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-003", M_IN + 1.0, -22.0)

# ================================================================ N · HOLMGREN'S CLAIM (90.23-100.33): his photo beside the case, over the wreck's blur
n = shot(B(37, 38, 39, 40), "N_holmgren", "N", "WhatWeKnow", lambda r: {"title": "LAGERLUNDA · 1875", "side": "right", "startSec": -0.6, "newPerReturn": 3,
    "beside": {"srcId": "SRC-095", "file": HOLMGREN["file"], "imgSize": HOLMGREN["size"], "focus": [0.5, 0.32], "label": "FRITHIOF HOLMGREN · PHYSIOLOGIST"},
    "lines": [{"text": "Blamed: colour blindness", "atSec": r(word("blamed", 91.0))},
              {"text": "In the driver, or his oiler?", "atSec": r(word("driver", 93.0))},
              {"text": "Neither was ever tested", "atSec": r(word("neither", 97.5))}]},
    "cut", uses=["VIS-054", "SRC-095"],
    ground={"kind": "blur", "srcId": "SRC-095", "file": HOLMGREN["file"], "size": HOLMGREN["size"], "focus": [0.5, 0.32], "blurPx": 40, "brightness": 0.34})  # anti-repetition: his own blur, not the wreck's
labels(n, ("BOTH DIED", word("both", 96.5), 1800, 960, {"size": 26, "align": "right"}))
cue("SFX-026", word("frithjof", 90.0), -25.0)
cue("SFX-026", word("blamed", 91.0) + 0.2, -26.0)

# ================================================================ O · THE WOOLS (100.33-105.74): his book, his plate, a wool table (desk; the act's most colourful frame)
O_BOOK = word("testing", 100.0) - 0.1
O_PLATE = word("holmgren's", 102.5) - 0.7
O_WOOL = word("coloured", 104.0) - 0.35
o_ = shot(B(41, 42), "O_wools", "O", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    dict(HOLM_T, at=[420, 560], w=440, rot=-2, atSec=r(O_BOOK), enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=0),
    dict(HOLM_P, at=[900, 540], w=440, rot=1.5, atSec=r(O_PLATE), enter={"kind": "slide", "from": "bottom", "sec": 0.8}, shape="flat", edge=0),
    dict(WOOLS, at=[1440, 545], w=500, rot=-1, atSec=r(O_WOOL), enter={"kind": "slide", "from": "right", "sec": 0.7}, shape="flat", edge=0)]},
    "tear", uses=["VIS-058", "MOT-015", "SRC-096", "SRC-097"], ground=DESK({"at": [960, 520], "size": 1150, "strength": 0.32}))
labels(o_, ("HOLMGREN · ON COLOUR BLINDNESS, RAILWAYS AND THE SEA", O_BOOK + 0.9, 120, 980, {"size": 22}))
labels(o_, ("/1884", O_WOOL + 0.75, 1215, 225, {"size": 28}), ("A WOOL TEST TABLE · LONDON · 1884", O_WOOL + 0.75, 1440, 924, {"size": 22, "align": "center"}))
cue("SFX-016", 100.3, -24.0, file="public/sfx/kit/tactile/pages_move.wav")
for t_ in (O_BOOK + 0.8, O_PLATE + 0.8, O_WOOL + 0.7):
    cue("SFX-028", round(t_ - 0.1, 2), -26.0, file="public/sfx/kit/pixabay/paper_handle_v1.wav")

# ================================================================ P · A MUCH LATER LOOK (105.74-111.14): the 2012 paper's words (Forest)
p_ = shot(B(43, 44), "P_2012", "P", "CleanUICard", lambda r: {"kicker": "A MUCH LATER LOOK · 2012", "title": "“…cannot be attributed to color blindness alone”",
    "nodes": [{"label": "Authors", "detail": "Mollon & Cavonius"}, {"label": "Journal", "detail": "Survey of Ophthalmology · 2012"}],
    "firstSec": r(word("cannot", 107.0)) + 0.4, "stepSec": 0.8, "zoom": CARD_ZOOM},
    "slide", uses=["VIS-006", "SRC-098"], themeId=FOREST, groundInTheme=True, ground=FOREST_PAPER([960, 480], grid={"step": 40, "opacity": 0.1}))  # no image of the 2012 page held
cue("SFX-024", 105.66, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")
P_ALONE = word("alone", 109.5)
cue("SFX-026", P_ALONE + 0.1, -25.0)

# ================================================================ Q · COULD COST LIVES (111.14-117.86): the collage again, the stakes (Rose)
q = shot(B(45, 46, 47), "Q_stakes", "Q", "KineticLine", lambda r: {"lines": [
    {"text": "not a curiosity", "atSec": r(word("curiosity", 113.0)), "untilSec": r(word("people", 114.5) - 0.1)},
    {"text": "PEOPLE BELIEVED", "atSec": r(word("believed", 114.5)), "style": "mono"},
    {"text": "could cost lives", "atSec": r(word("cost", 116.0))}], "align": "centre"},
         "band", transition={"dir": "up", "tone": "paper"}, uses=["VIS-020"],
         ground={"kind": "collage", "seed": 12, "dim": 0.55, "tex": "theme", "bold": True, "clear": {"at": [960, 540], "w": 1300, "h": 640}, "items": [{"srcId": x["srcId"], "file": x["file"], "size": x["size"]} for x in [WRECK, WOOLS, WILSON_151]]})
cue("SFX-026", word("curiosity", 113.0), -25.0)
cue("SFX-026", word("cost", 116.0), -25.0)
cue("SFX-024", 111.06, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")

# ================================================================ R · A RED LIGHT (117.86-126.83): today's footage, the lamp red on 'red light' (Forest, clean)
R_RATE, R_CLIP = 0.5, 8.1  # the clip's red phase runs 8.9-10.3 s; at half speed it is red from ~1.6 to ~4.4 s into the shot
r_ = shot(B(48, 49, 50), "R_red", "R", "FootagePlate",
          {"srcId": "SRC-102", "file": STOP, "kind": "video", "size": [1280, 720], "clipStartSec": R_CLIP, "playbackRate": R_RATE, "push": 0.02, "warmth": [0, 0], "startSec": -1},
          "lens", uses=["VIS-016", "SRC-102"], themeId=FOREST, clean=True, transition={"durSec": 0.7, "blur": 14})
honesty(r_, "TODAY")
SERIF(r_, "you trusted a colour", word("trusted", 121.0) - 0.1, 140, 860, "#FBF3EC", size=58, untilSec=word("every", 122.5) - 0.1)
cue("SFX-020", 117.8, -24.0, file="public/sfx/kit/whoosh/low_whoosh_v3.wav")

FRAG_CARD = {"kicker": "MANCHESTER · 1844", "title": "Dried fragments", "detail": "KEPT"}  # Gate 2 (Sam 3 Dec 2026): no licensed photo of Y1997.6.38 (the SMG record has no image), so a designed record card
# ================================================================ S · STILL SITTING THERE (126.83-134.23): a rail with the act's real cards (Rose, kraft)
s_ = shot(B(51, 52, 53), "S_rail", "S", "TimelineRail", lambda r: {
    "from": 1835, "to": 1900, "pxPerYear": 40, "labelTone": "chip", "yearLabels": [1844, 1855, 1875], "startSec": -1,
    "cams": [{"atSec": -1, "year": 1859}],
    "items": [{"year": 1844, "atSec": -1, "card": FRAG_CARD, "w": 520, "h": 410},
              {"year": 1855, "atSec": -0.7, "text": "Wilson's warning", "w": 280, "h": 200},
              {"year": 1875, "atSec": -0.4, "text": "Lagerlunda", "w": 320, "h": 200}]},  # six-channel check: the record card 520x410
    "slide", uses=["VIS-055", "TEX-009"], ground=KRAFT_LIT_SHEET([520, 440]))  # Gate 2: the fragments are the hero card; the wreck and the title page are not shown a 3rd time
chips(s_, 64, [("still sitting there", word("still", 130.0), 120, 130, {})], until=word("nobody", 132.0) - 0.1)
chips(s_, 64, [("nobody could read it yet", word("nobody", 132.0), 120, 130, {"accent": True})])
cue("SFX-024", 126.75, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")

# ================================================================ T · 1986 (134.23-139.91): the paper's title, rebuilt (Forest, clean)
t_ = shot(B(54, 55), "T_1986", "T", "CleanUICard", lambda r: {"kicker": "SCIENCE · 1986", "title": "Molecular genetics of human color vision: the genes encoding blue, green, and red pigments",
    "nodes": [{"label": "Authors", "detail": "Nathans, Thomas & Hogness"}, {"label": "Journal", "detail": "Science · 1986"}],
    "firstSec": r(word("genes", 137.0)), "stepSec": 0.7, "zoom": CARD_ZOOM},
    "leak", uses=["VIS-006", "SRC-099"], themeId=FOREST, groundInTheme=True, ground=FOREST_PAPER([960, 480], grid={"step": 40, "opacity": 0.1}))  # no image of the 1986 page held
dateline(t_, [("1986", word("1986", 134.3))])
labels(t_, ("JEREMY NATHANS AND COLLEAGUES", word("jeremy", 135.0), 1800, 960, {"size": 24, "align": "right"}))
T_THREE = word("three", 138.0)
cue("SFX-026", word("jeremy", 135.0), -25.0)
cue("SFX-026", T_THREE - 0.25, -27.0)

# ================================================================ U · THREE PIGMENTS (139.91-152.24): type cards, the pair side by side (Forest)
u = shot(B(56, 57, 58, 59, 60), "U_genes", "U", "KeywordPanel", {"panel": {"chips": []}},
         "cut", uses=["TXT-024", "SRC-099"], themeId=FOREST, groundInTheme=True, ground=FOREST_PAPER([700, 520], grid=DATA_GRID))  # PolyMatter data ground
U_SIDE = word("side", 143.5)
U_CH = word("changes", 148.5)
chips(u, 56, [("L · long-wave", word("long", 139.9), 180, 250, {}), ("M · middle-wave", word("middle", 140.5), 180, 360, {}),
              ("S · short-wave", 139.3, 180, 600, {"dimSec": U_CH})], maxw=640)
labels(u, ("“RED”", word("red", 142.0), 700, 262, {"size": 30}), ("“GREEN”", word("green", 142.0), 700, 372, {"size": 30}),
       ("X CHROMOSOME · SIDE BY SIDE", U_SIDE, 1010, 318, {"size": 30}),
       ("CHROMOSOME 7", U_SIDE + 0.4, 700, 612, {"size": 30}),
       ("CHANGES HERE → RED-GREEN COLOUR BLINDNESS", U_CH, 180, 900, {"size": 26}),
       ("NATHANS ET AL. · SCIENCE · 1986", U_CH + 0.9, 180, 960, {"size": 20}))
PEN(u, "path", [0, 0], U_SIDE, d="M 940 236 L 966 236 L 966 446 L 940 446", width=4)
chips(u, 72, [("3 pigments", word("pigments", 146.0), 1010, 700, {"accent": True})])
cue("SFX-026", word("long", 139.9), -26.0)
cue("SFX-026", U_SIDE, -25.0)
cue("SFX-026", U_CH, -26.0)

# ================================================================ V · A WAY IN (152.24-159.16): the rail again, out to 1986; the question (Rose)
v = shot(B(61, 62, 63), "V_question", "V", "TimelineRail", lambda r: {
    "from": 1835, "to": 1995, "pxPerYear": 9, "labelTone": "chip", "yearLabels": [1844, 1986], "startSec": -1,
    "cams": [{"atSec": -1, "year": 1915}],
    "items": [{"year": 1844, "atSec": -1, "card": FRAG_CARD, "w": 500, "h": 440},
              {"year": 1986, "atSec": r(word("last", 153.0)), "card": {"kicker": "SCIENCE · 1986", "title": "The genes for three pigments", "detail": "NATHANS ET AL."}, "w": 500, "h": 440}]},
    "band", transition={"dir": "down", "tone": "dark"}, uses=["VIS-055", "SRC-099", "TEX-009"], ground=KRAFT_LIT_SHEET([960, 420]))  # S's rail, same sheet; Gate 2: two large record cards, 1844 to 1986
chips(v, 64, [("a way in", word("way", 155.0), 800, 400, {})], until=word("test", 157.0) - 0.3)
chips(v, 76, [("to test what, exactly?", word("test", 157.0), 480, 860, {"accent": True})])
cue("SFX-024", 152.16, -21.0, file="public/sfx/kit/whoosh/air_swish_v2.wav")

# ================================================================ W · THOMAS YOUNG (159.16-165.37): the real print over its own blur, plate data beside
w_ = shot(B(64, 65), "W_young", "W", "CutoutRig", lambda r: {"finish": "paper", "lightFrom": "top-left", "round": 18,
    "objects": [dict(YOUNG, at=[620, 540], w=600, atSec=-1, rest=-1)]},
    "match", focus=[960, 860], uses=["VIS-034", "SRC-100"],
    ground={"kind": "blur", "srcId": "SRC-100", "file": YOUNG["file"], "size": YOUNG["size"], "focus": [0.5, 0.4], "blurPx": 34, "brightness": 0.5})
STAMP(w_, 1840, 350, 150)
PLATE(w_, ["THOMAS YOUNG · 1773–1829", "STIPPLE ENGRAVING, 1840", "AFTER SIR T. LAWRENCE"], word("thomas", 161.5), 1010, 420, CREAM, size=26)
SERIF(w_, "careful", word("careful", 164.0), 1010, 640, "#F2B233", size=64)
cue("SFX-024", 159.08, -21.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")
cue("SFX-026", word("thomas", 161.5), -25.0)
cue("SFX-026", word("careful", 164.0), -26.0)

# ================================================================ X1 · YOUNG'S NOTE (165.37-170.32): page 2 of 3 (lift), the page's own words lit and lifted
x1 = shot(B(66, 67), "X1_note", "X", "PageStage", lambda r: {
    "srcId": "SRC-068", "file": Y315, "imgSize": [2262, 3074], "mode": "lift",
    "cols": [1040, 2000], "width": 1400, "frames": [{"atSec": 0, "y": 2450}],
    "lift": {"box": [1080, 2500, 840, 110], "atSec": 0.35, "w": 1560, "at": [960, 440]},
    "highlights": [{"box": [1255, 2552, 650, 52], "atSec": r(word("observed", 168.0))}],
    "source": ""},
    "slide", uses=["VIS-072", "SRC-068"], ground=DESK({"at": [960, 460], "size": 1100, "strength": 0.3}))
STAMP(x1, 1807, 120, 140)
X_Q = [("“…never", word("observed", 168.0) + 0.2), ("been", word("observed", 168.0) + 0.3), ("observed", word("observed", 168.0) + 0.4), ("by", word("observed", 168.0) + 0.5), ("anatomists”", word("anatomists", 168.5) + 0.2)]
quote(x1, [(400, 720, X_Q)], "YOUNG · 1807 · P. 315", (400, 820), size=60)
mark(x1, "leader", [1100, 560], word("observed", 168.0) + 0.2, to=[1100, 700])
cue("SFX-024", 165.29, -21.0, file="public/sfx/kit/whoosh/air_swish_v1.wav")
cue("SFX-006", 165.6, -24.0)

# ================================================================ X2 · THE PART THAT GETS ME (170.32-172.59): the page gone, the words held alone
x2 = shot(B(68), "X2_still", "X", "KeywordPanel", {"panel": {"chips": []}}, "cut", uses=["TXT-024"],
          ground=DESK({"at": [960, 700], "size": 1000, "strength": 0.3}, source={"srcId": "SRC-068", "file": Y315, "size": [2262, 3074], "focus": [0.62, 0.8], "zoom": 1.0, "opacity": 0.18, "blurPx": 7, "blend": "screen"}),  # TOOLBOX 7b: Young's own page, dark and soft
          continuation={"of": "X1_note", "why": "the page drops away on the cut and the lifted words stay where they were: the stillness is the beat ('Here's the part that gets me')"})
quote(x2, [(400, 720, [(w_t, x2["start"] - 1.0) for w_t, _ in X_Q])], "YOUNG · 1807 · P. 315", (400, 820), size=60)
ov(x2)["quotes"][0]["source"]["atSec"] = -1.0

# ================================================================ Y · THREE PORTIONS (172.59-181.39): page 3 of 3 (spotlight), the phrase, one thin drawing
YK = 1300 / 1815
YY = 820
ypt = lambda X, Y: [round(960 - 650 + X * YK), round(540 + (Y - YY) * YK)]
y_ = shot(B(69, 70, 71), "Y_three", "Y", "PageStage", lambda r: {
    "srcId": "SRC-006", "file": Y21, "imgSize": [1815, 2363], "mode": "spotlight", "cols": [0, 1815], "width": 1300, "frames": [{"atSec": 0, "y": YY}],
    "spot": {"box": [280, 748, 1070, 112], "atSec": r(word("spot", 174.0))},
    "highlights": [{"box": [1225, 757, 100, 50], "atSec": r(word("three", 175.5))}, {"box": [285, 814, 620, 50], "atSec": r(word("three", 175.5)) + 0.3}],
    "source": "YOUNG · 1802 · P. 21", "sourceAt": "low-right"},
    "tear", uses=["VIS-072", "SRC-006", "TEX-009"], ground=KRAFT_SHEET)
STAMP(y_, 1802, 330, 120)
Y_DRAW = word("particle", 177.0) - 0.2
PEN(y_, "path", [0, 0], Y_DRAW, d="M 414 560 m -12 0 a 12 12 0 1 0 24 0 a 12 12 0 1 0 -24 0 M 366 504 l 22 26 M 414 484 l 0 34 M 462 504 l -22 26", width=4)
labels(y_, ("ILLUSTRATION", Y_DRAW + 0.1, 414, 620, {"size": 18, "align": "center", "untilSec": y_["end"] - 0.7}))  # leaves with its drawing
chips(y_, 64, [("Young made it famous", word("famous", 180.0), 640, 760, {"accent": True})])
cue("SFX-016", 172.5, -24.0, file="public/sfx/kit/tactile/page_turn.wav")
cue("SFX-006", 173.0, -24.0)

# ================================================================ Z · THE KEY (181.39-186.67): his idea, the record of the fragments (Forest)
# Gate 2 + anti-repetition (Sam 3 Dec 2026): a held list (Johnny Harris) beside the 1844 account of the eyes themselves
P202 = {"srcId": "SRC-067", "file": SRC + "henry1854_p202.jpg", "size": [1600, 2804]}
z = shot(B(72, 73), "Z_key", "Z", "WhatWeKnow", lambda r: {"title": "WHAT YOU NEED", "side": "left", "startSec": -0.6, "newPerReturn": 2,
    "beside": {"srcId": "SRC-067", "file": P202["file"], "imgSize": P202["size"], "focus": [0.5, 0.56], "label": "RANSOME'S ACCOUNT · HENRY 1854 · P. 202"},
    "lines": [{"text": "Young's idea", "atSec": r(word("idea", 181.5))},
              {"text": "to read Dalton's fragments", "atSec": r(word("read", 184.5))}]},
         "push", uses=["VIS-054", "SRC-067"], themeId=FOREST, groundInTheme=True, ground=FOREST_CARD([960, 480]), focus=[800, 470])
cue("SFX-026", word("idea", 181.5), -26.0)
cue("SFX-026", word("read", 184.5), -26.0)
cue("SFX-020", 181.3, -24.0, file="public/sfx/kit/whoosh/low_whoosh_v1.wav")

# ================================================================ ZA · THE IRONY (186.67-194.95): Young's badge, a pen line to his struck guess; the turn
za = shot(B(74, 75, 76), "ZA_irony", "ZA", "KineticLine", lambda r: {"place": {"x": 140, "y": 330, "w": 1000, "size": 72, "gap": 40}, "lines": [
    {"text": YOUNG_LABEL, "atSec": r(187.1), "strike": {"atSec": r(187.1) + 0.05, "sec": 0.3, "greyTo": "#BBA999"}},
    {"text": "his idea unlocks them", "atSec": r(word("unlocks", 189.5))},
    {"text": "THE MAN THOSE FRAGMENTS WOULD PROVE WRONG", "atSec": r(word("prove", 193.0)) - 0.3, "style": "mono"}],
    "backdrop": {"srcId": "SRC-100", "imgSize": YOUNG["size"], "crop": [0, 60, 1600, 2048], "layout": "card-right"}},
          "match", focus=[560, 640], uses=["VIS-020"],
          ground={"kind": "blur", "srcId": "SRC-100", "file": YOUNG["file"], "size": YOUNG["size"], "focus": [0.45, 0.3], "blurPx": 26, "brightness": 0.42})  # LOK-028: the man the line points to, behind the panel (blur 5 of 5)
need(za, "SRC-100", "TXT-020")
labels(za, ("THOMAS YOUNG · 1840", 187.2, 1450, 950, {"size": 24, "align": "center"}))
ZA_PEN = word("prove", 193.0)
PEN(za, "arrow", [940, 400], ZA_PEN, to=[1120, 470], offSec=round(za["end"] - za["start"] - 0.12, 2))  # the struck guess -> the man
ZA_HIT = word("wrong", 193.5, end=True) + 0.15
za["hitSec"] = round(ZA_HIT - za["start"], 2)
cue("SFX-026", 187.2, -25.0)
cue("SFX-026", word("unlocks", 189.5), -25.0)
cue("SFX-005", ZA_HIT, -22.0)

# ================================================================ ZB · THE SCREEN (194.95-197.95): the real sub-pixels; act 3 opens here (Forest, clean)
zb = shot(B(77), "ZB_screen", "ZB", "FootagePlate",
          {"srcId": "SRC-087", "file": SUBPX, "kind": "image", "size": [2560, 2560], "crop": [0, 560, 2560, 1440], "push": 0.02, "warmth": [0, 0], "startSec": -1},
          "rgb", uses=["VIS-016", "SRC-087"], themeId=FOREST, clean=True)
honesty(zb, "TODAY · A SCREEN, CLOSE UP", at=195.3)
chips(zb, 64, [("Young's idea", word("young's", 196.0), 140, 860, {})], sound=False)  # Designer G2: a paper chip, not bare serif on the busy sub-pixels
cue("SFX-020", 194.9, -24.0, file="public/sfx/kit/whoosh/low_whoosh_v2.wav")

# ---- the pen marks whose places come from the built stills (measured on Gate 2 stills, 3 Dec 2026)
L_UNDER = ([555, 686], [1165, 686])  # under 'in fear of the top' (Q4 line, y 590 + size)
PEN(l, "underline", L_UNDER[0], word("in", 77.4), to=L_UNDER[1])  # drawn on "in fear", gone before the cut
P_BOX = ([818, 497], 64, 30)  # 'alone' in the card's title
PEN(p_, "ring", ZC(P_BOX[0]), P_ALONE - 0.4, r=round(P_BOX[1] * CARD_ZOOM), ry=round(P_BOX[2] * CARD_ZOOM), offSec=round(p_["end"] - p_["start"] - 0.12, 2))  # lands as "alone" is said; fully gone 0.12 s before the cut
PEN(t_, "underline", [1196, 472], T_THREE - 0.3, to=[1600, 472])  # measured on the zoomed card (138.8 still): "blue, green,"  # 'blue, green,' (end of title line 2)
PEN(t_, "underline", ZC([442, 554]), T_THREE, to=ZC([905, 554]))  # 'and red pigments' (line 3)

# ---- checks: contiguous shots, theme switches on designed transitions only
for i, x in enumerate(shots):
    if i:
        assert abs(x["start"] - shots[i - 1]["end"]) < 1e-6, x["id"]
        if x.get("themeId") != shots[i - 1].get("themeId"):
            assert x["transitionIn"] != "cut", f"{x['id']}: a theme switch on a plain cut"
assert abs(shots[-1]["end"] - ACT_END) < 1e-6 and sum(len(x["beats"]) for x in shots) == 77

# ---- sounds (act 1's rules: pops never twice on one frame, the three variants rotate)
POP = "public/sfx/kit/tactile/soft_pop_v{}.wav"
audio, last = [], []
for sid, at, db, ex in sorted(cues, key=lambda c_: c_[1]):
    if sid == "SFX-026" and any(a_["id"] == "SFX-026" and abs(a_["atSec"] - at) < 0.1 for a_ in audio):
        continue
    c_ = {"id": sid, "atSec": at, "volumeDb": db}
    if sid == "SFX-026":
        vn = next(n_ for n_ in (1, 2, 3) if n_ not in last[-2:])
        last.append(vn)
        c_["file"] = POP.format(vn)
    c_.update(ex)
    audio.append(c_)
for c_ in audio:
    for x in shots:
        if x["start"] - 0.2 <= c_["atSec"] < x["end"]:
            need(x, c_["id"])
            break

# ---- music (mixed at Gate 3 by scripts/mix-act-bed.py)
music = [{"id": "MUS-021", "at": 0.0, "until": ACT_END, "shots": "A-ZB", "underVoiceDb": "pocket", "fadeInSec": 1.2,
          "note": "Uneasy Silence under the whole act, in the pocket under the voice. The join breath is act 1's 2.54 s music-alone tail (198.06-200.60 of act 1, MUS-020) handing to this bed, which fades in over 1.2 s under act 1's last frame; the voice starts at 0.17 s."},
         {"dip": [32.2, 38.9], "db": -6, "why": "Wilson's subtitle read as a quote"},
         {"dip": [68.9, 79.0], "db": -6, "why": "Maxwell's letter, read word for word (the comic peak needs the room)"},
         {"dip": [87.0, 90.2], "db": -10, "why": "'Nine people are killed': near silence"},
         {"dip": [107.9, 111.0], "db": -6, "why": "the 2012 quote"},
         {"dip": [166.6, 172.6], "db": -8, "why": "Young's note, then 'Here's the part that gets me' on stillness"},
         {"id": "MUS-011", "at": 21.13, "shots": "D->E block", "note": "bed filter sweep"},
         {"id": "MUS-011", "at": 79.10, "shots": "L->M block", "note": "bed filter sweep; the bed thins into M"}]

act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act02", "themeId": ROSE,
       "runningHead": {"text": "2 · THE SHELF THAT WAITS", "fromSec": BEAT["E02-A2-04"][0], "untilSec": ACT_END},
       "lift": {"id": "LOK-038", "mode": "warm on Rose Clay, full on plates, soft on Forest (Gate 3, toolkit/media/lift_finish.sh)"},
       "note": "Act 2 of WCL-E02 'Where Colour Lives' episode 2. Gate 1 approved by Sam 3 Dec 2026. Built by episodes_src/WCL-E02/gate2_act2/make_act2.py from act2_rows.json + director/ep02-act02_plan.md + the on-screen fact-check. Narration 02_shelf.mp3 (take v3, 197.98 s); NAR-009 registered 3 Dec 2026.",
       "voice": {"id": "NAR-009", "file": "public/episodes/wcl-e02/02_shelf.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2), "fadeOutSec": 0.03,
                        "note": "Register NAR-009 (12_Narration, WCL-E02_Act2_Narration, public/episodes/wcl-e02/02_shelf.mp3, act 2 only), then move this block to `voice`. The act ends 0.03 s before the file does."},
       "music": music, "audio": audio, "beats": shots}
# Sam 3 Dec 2026: every overlay mark leaves before its shot ends
for _b in act["beats"]:
    for _m in (_b.get("overlay") or {}).get("marks", []):
        _m.setdefault("offSec", round(_b["end"] - _b["start"] - 0.35, 2))
    for _o in (_b.get("props") or {}).get("objects", []):
        for _m in _o.get("marks", []):
            _m.setdefault("offSec", round(_b["end"] - _b["start"] - 0.35, 2))
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(shots), "shots,", sum(len(x["beats"]) for x in shots), "beats,", shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
