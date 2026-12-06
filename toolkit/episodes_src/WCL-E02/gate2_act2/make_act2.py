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
Gap fixes v2 (Sam, 3 Dec 2026, "Fix the gaps" 1-6 from qa/WCL-E02-act02/gap_review_v2.md): maps with procedural relief
on the land shape and one bold haloed label per beat (B, D, E, K, M, N); X1+X2 merged into one held page with the phrase
lit, Y moved off the page run onto the RI print (Y1, SRC-108) and Young's own Bakerian title page (Y2, SRC-006 p. 12);
U on the gel footage held from T (no face behind the diagram); D from the air -> the clean map (Manchester today);
the disc demo shows red + green + blue = grey; A's question and M's date at reading size and contrast.
Run from library/: python3 ../episodes_src/WCL-E02/gate2_act2/make_act2.py [OUT.json]"""
import json, math, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
G1 = os.path.join(HERE, "..", "gate1_act2")
LIB = os.path.join(HERE, "..", "..", "..", "library")
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act02.json")
# Sam re-recorded act 2 on 6 Dec 2026 (02_shelf_v2.mp3, NAR-011, trimmed 7.88-197.85 s of the take, used as recorded):
# beats re-cut on the new words (gate1_act2/cut_beats.py); this shot list keeps its old beat numbers and time hints,
# mapped through T (old trimmed take -> new, matched word by word; kit/retime.py).
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from retime import build
CUTS_L = json.load(open(os.path.join(G1, "act2_cuts.json")))
ROWS = {c[0]: [c[0], "2", c[1], c[2]] for c in CUTS_L}
CUTS = {c[0]: c[4] for c in CUTS_L}
BEAT = {k: (float(r[2]), float(r[3])) for k, r in ROWS.items()}
ACT_END = max(v[1] for v in BEAT.values())
VOICE_SEC = 190.01  # ffprobe of public/episodes/wcl-e02/02_shelf_v2.mp3
W_NEW = json.load(open(os.path.join(G1, "act2_words_trimmed.json")))
T = build(json.load(open(os.path.join(G1, "act2_words_trimmed_v1.json"))), W_NEW)
OLD_BEAT = {r[0]: (float(r[2]), float(r[3])) for r in json.load(open(os.path.join(G1, "act2_rows_v1.json")))}
_BOUNDS = sorted({v[0] for v in BEAT.values()} | {v[1] for v in BEAT.values()})
WORDS = [(t.strip(".,;?!\"'“”…").lower(), x, y) for t, x, y in W_NEW]


def _b_remap(*n):
    s0, e0 = OLD_BEAT[f"E02-A2-{n[0]:02d}"][0], OLD_BEAT[f"E02-A2-{n[-1]:02d}"][1]
    snap = lambda t: min(_BOUNDS, key=lambda b: abs(b - t))
    s1, e1 = snap(T(s0)), snap(T(e0))
    ids = sorted((k for k, (a, b) in BEAT.items() if s1 - 1e-6 <= a < e1 - 1e-6), key=lambda k: BEAT[k][0])
    assert ids, f"old beats {n} map to no new beat"
    return ids


def BT(n, k):
    """an old beat's start (k=0) or end (k=1), on the new take, snapped to the nearest new beat boundary"""
    return min(_BOUNDS, key=lambda b: abs(b - T(OLD_BEAT[f"E02-A2-{n:02d}"][k])))


def word(w, after=0.0, end=False):
    for t, x, y in WORDS:
        if t == w.lower() and x >= after - 1e-6:
            return round(y if end else x, 2)
    raise KeyError(f"{w} after {after}")


TRN = {"match": "TRN-015", "flood": "TRN-021", "morph": "TRN-009", "lens": "TRN-017", "draft": "TRN-002", "band": "TRN-011",
       "block": "TRN-012", "slide": "TRN-007", "tear": "TRN-026", "cut": "TRN-001", "rgb": "TRN-027", "leak": "TRN-024", "push": "TRN-006"}
B = _b_remap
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
        gid = {"blur": "LOK-028", "paper": "LOK-027", "collage": "VIS-050", "map": "MAP-011", "photo": "VIS-016", "footage": "VIS-016"}.get(g_["kind"], "VIS-078")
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
DATA_GRID = {"step": 24, "opacity": 0.2, "major": 5}  # ground-flat-check (3 Dec 2026): the grid must register at look-sheet size
FIBRE_TEX = {"file": TEX + "Texturelabs_Paper_363M.jpg", "strength": 0.3, "blend": "overlay"}
CARD_ZOOM = 1.4  # six-channel check (Sam 3 Dec 2026, fill the frame): P and T's citation cards about 55% of the height
ZC = lambda pt, z=CARD_ZOOM: [round(960 + (pt[0] - 960) * z), round(540 + (pt[1] - 540) * z)]  # a mark measured on the unzoomed card
OFFWHITE_SHEET = {"kind": "paper", "tone": "light", "stock": "offwhite"}
# ---- colour pass (Sam, 3 Dec 2026: "They look really dull and have almost same kind of color background which i don't
# want"; "I don't think none of the 6 channels use dull colors"; plan director/ep02-act02_colour_plan.md, TOOLBOX 7c):
# bold and dark papers, real pages crisp and lit on them, cream ink on dark grounds via the beat `colors` override
PAPER_TEX_L = {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.22, "blend": "overlay"}
def BOLD_PAPER(stock, at, strength=0.28, size=1100, falloff="rgba(4,6,12,0.72)", **kw):
    """a coloured or dark paper ground: scanned paper texture, a light pool on the subject, dark fall-off, card grain"""
    return {"kind": "paper", "tone": "dark", "stock": stock, "tex": PAPER_TEX_L, "light": {"at": at, "size": size, "strength": strength}, "grain": 0.06, "falloff": falloff, **kw}
CREAM_INK = {"ink": "#F4EBDC", "secondary": "#D8CCBA", "hairline": "rgba(244,235,220,0.22)", "chip": "rgba(12,10,8,0.78)"}
HIGHLIGHTER = "rgba(255,210,0,0.62)"  # highlighter yellow on real pages (Vox)
GENE = {"L": "#E8372C", "M": "#2DB34E", "S": "#2F6BFF"}  # the cones' / pigment genes' own colours (data colours, never the accent)

# ---- grammar pass (3 Dec 2026; director/ep02-act02_ground_plan.md, CHANNEL_GRAMMAR.md): grounds the channels use for
# each shot type: maps for places, the page filling the frame, footage and photos full frame, near-black for words
COPLEY = {"srcId": "SRC-103", "file": SRC + "copley1861_britain_railway_map_loc.jpg", "size": [7400, 6380]}
BRADSHAW = {"srcId": "SRC-104", "file": SRC + "bradshaw1854_manchester_salford_map_commons.jpg", "size": [3840, 3460]}
SCOTT = {"srcId": "SRC-105", "file": SRC + "hilladamson_scott_monument_met268405.jpg", "size": [2957, 3915]}
PLATE6 = {"srcId": "SRC-106", "file": SRC + "maxwell1855_transrse_plate6_ia.jpg", "size": [2566, 3743]}
JOHNSTON = {"srcId": "SRC-107", "file": SRC + "johnston_sweden_norway_1872_stanford.jpg", "size": [6032, 7616]}
RI1809 = {"srcId": "SRC-108", "file": SRC + "royalinstitution_rowlandson_pugin1809_met744854.jpg", "size": [3211, 2737]}
GEL = {"srcId": "SRC-109", "file": SRC + "gel_pipette_pexels31767898.mp4", "size": [1920, 1080]}
CATHEDRAL = {"srcId": "SRC-053", "file": SRC + "manchestercathedral_pexels27893739.mp4", "size": [1920, 1080]}
LIBRARY = {"srcId": "SRC-055", "file": SRC + "manchestercentrallibrary_pexels12163709.mp4", "size": [1920, 1080]}
# places read off the maps themselves (map px; act2_onscreen_factcheck_addendum.md)
C_MANCHESTER, C_BELFAST, C_EDINBURGH = (4963, 2775), (2960, 1750), (4290, 395)
C_ABERDEEN = (4818, -800)  # off the top of Copley's sheet (it stops north of the Forth): the line runs off the frame toward it
J_UPSALA, J_LINKOPING, J_STOCKHOLM = (3175, 4955), (2823, 5490), (3232, 5207)
B_CENTRE = (1900, 1700)
def MAP_G(src, zoom, place, at, tone=None):
    """a map ground in the scan's own colour (MAP-011 grade paper), framed so map point `place` sits at screen `at`"""
    W_, H_ = src["size"]; s0 = max(1920 / W_, 1080 / H_) * zoom
    w_, h_ = W_ * s0, H_ * s0
    left, top = at[0] - place[0] * s0, at[1] - place[1] * s0
    assert 1920 - w_ <= left <= 0 and 1080 - h_ <= top <= 0, ("map framing clamps", src["srcId"], left, top)
    fx, fy = (960 - left) / w_, (540 - top) / h_
    return {"kind": "map", "srcId": src["srcId"], "file": src["file"], "size": src["size"], "zoom": zoom, "focus": [round(fx, 5), round(fy, 5)], "grade": "paper", "drift": 0, **({"tone": tone} if tone else {})}
def map_xy(g, pt, frac=0.5):
    """screen px of map point `pt` on map ground `g` at fraction `frac` of the shot (the ground zooms 3.5% about its focus)"""
    W_, H_ = g["size"]; z = g["zoom"] * (1 + 0.035 * frac); s0 = max(1920 / W_, 1080 / H_) * z
    w_, h_ = W_ * s0, H_ * s0
    left = min(0, max(1920 - w_, 960 - g["focus"][0] * w_)); top = min(0, max(1080 - h_, 540 - g["focus"][1] * h_))
    return [round(left + pt[0] * s0), round(top + pt[1] * s0)]
def tm_xy(cam, pt, frac=0.5):
    """screen px of map point `pt` under a TravellingMap camera {center, zoom} (no tilt; 2% creep over the shot)"""
    z = cam["zoom"] * (1 + 0.02 * frac)
    return [round(960 + (pt[0] - cam["center"][0]) * z), round(540 + (pt[1] - cam["center"][1]) * z)]
INK_PANEL = lambda at, **kw: {"kind": "paper", "tone": "dark", "stock": "ink", "light": {"at": at, "size": 1100, "strength": 0.2}, "grain": 0.05, "falloff": "rgba(0,0,0,0.6)", **kw}  # near-black panel (BLK)
INK_HELD = {"kind": "paper", "tone": "dark", "stock": "ink", "light": {"at": [1000, 440], "size": 1300, "strength": 0.35}, "grain": 0.07, "falloff": "rgba(0,0,0,0.6)", "tex": PAPER_TEX_L, "grid": {"step": 24, "opacity": 0.2, "major": 5}}  # hold pass: one near-black panel held under O, P, Q
GEL_RATE = 0.5
GEL_G = lambda clip, shade: {"kind": "footage", **GEL, "clipStartSec": clip, "playbackRate": GEL_RATE, "shade": {"side": "all", "amount": shade}, "push": 0}  # T -> U held (the 10.6 s clip at half speed covers both)
DESK_SHEET = lambda at, **kw: DESK({"at": at, "size": 1150, "strength": 0.3}, **kw)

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
YOUNG_P12_W, YOUNG_P12_H = 1400, 1823
Y21 = SRC + "young1802_p21.jpg"
STOP = SRC + "stoplight_timelapse_mixkit127.mp4"
SUBPX = SRC + "screen_subpixels_maltsev_unsplash.jpg"
CREAM, DARK_INK = "#F3E9DC", "#2A1F14"
YOUNG_LABEL = "Young: no “red” fibres"

# ================================================================ declutter + full frame (Sam, 3 Dec 2026, after the gap review: "Fix the gaps first")
# CHANNEL_GRAMMAR "What sits on top": the channels put nothing on top of 67% of frames and 0-1 things on 83%; words sit
# plain on the picture or are marked on the page itself; the smallest reading text is 2.0% of the frame height; the
# picture fills the frame (76%); a card, when used, is the subject at 26%+ of the frame. So, per shot: at most 2 things on
# top (maps 4), most shots 0-1; one plain credit / honesty line (TODAY, ILLUSTRATION, SIMULATION, source-date) of 24 px
# mono; reading words in the headline serif at 40 px and up; no chips, no boxed tags, no running head; two type styles
# (headline serif for words, mono for credits and map names).
CREAM = "#F4EBDC"
INKD = "#1E1712"
SAFFRON = "#F2B233"
SIGNAL = "#E3241B"


def say(d, text, at, x, y, size=60, until=None, ink=CREAM, align="left", **o):
    """words plain on the picture (headline serif; a soft shadow keeps them 4.5:1)"""
    spec = {"size": size, "plain": True, "face": "headline", "ink": ink, "align": align, **o}
    if until is not None:
        spec["untilSec"] = until
    labels(d, (text, at, x, y, spec))


def credit(d, text, at=None, x=1800, y=950, until=None, align="right", ink=CREAM, size=24):
    """the shot's one plain credit / honesty line (mono, 24 px: the channels' credit line, 1.2-1.5% caps)"""
    spec = {"size": size, "plain": True, "ink": ink, "align": align}
    if until is not None:
        spec["untilSec"] = until
    labels(d, (text, d["start"] + 0.3 if at is None else at, x, y, spec))


def pquote(d, lines, src=None, src_xy=(150, 900), size=80, ink=CREAM, mark=SAFFRON, until=None):
    """a quote in large clean type, one phrase marked (accent words); its source a plain mono line"""
    s = d["start"]
    last = max(a for _, _, ws in lines for _, a, *_ in ws)
    q = {"plain": True, "ink": ink, "mark": mark, "size": size, "sourceSize": 26,
         "lines": [{"x": x, "y": y, "words": [{"text": w[0], "atSec": round(w[1] - s, 2), **({"accent": True} if len(w) > 2 and w[2] else {})} for w in ws]} for x, y, ws in lines]}
    if src:
        q["source"] = {"text": src, "atSec": round(min(last, lines[0][2][0][1] + 1.2) - s + 0.3, 2), "x": src_xy[0], "y": src_xy[1]}
    if until is not None:
        q["untilSec"] = round(until - s, 2)
    ov(d).setdefault("quotes", []).append(q)
    need(d, "TXT-025")
    return q


def mapsay(d, text, at, x, y, size=60, until=None, align="left", **o):
    """gap fix 1: the beat's one bold label on a map, plain, with a dark halo round the letters (no box), reading size"""
    say(d, text, at, x, y, size=size, until=until, align=align, halo=True, **o)


# ---- clean base maps (Sam, 3 Dec 2026: "Clean base maps"): SRC-110 Natural Earth 1:10m, flat land and sea toned in the
# act's colours with restraint, a fine coastline, no labels or borders of its own; the story drawn on it (a pin pops, a
# line draws on, one big label). The period maps appear only as a short reveal for the era, laid at their place over the
# clean map (aligned on three towns each: fit_sheet) and lifted away. Johnny Harris strips his base map and adds one big
# label; Search Party's flat land and sea with bold pills (CHANNEL_GRAMMAR map: flat designed map 64%).
NE = {"srcId": "SRC-110", "file": "public/assets/maps/naturalearth/ne_10m_land.geojson"}
RAD = math.pi / 180
mercY = lambda lat: math.log(math.tan(math.pi / 4 + lat * RAD / 2))
def base_size(b): return [round(b["k"] * (b["bbox"][2] - b["bbox"][0]) * RAD), round(b["k"] * (mercY(b["bbox"][3]) - mercY(b["bbox"][1])))]
def proj(b, lon, lat): return [round(b["k"] * (lon - b["bbox"][0]) * RAD, 1), round(b["k"] * (mercY(b["bbox"][3]) - mercY(lat)), 1)]
def fit_sheet(b, pts, size):
    """axis-aligned scale + offset from period-map px to canvas px, least squares on three towns read off the scan"""
    out = []
    for ax in (0, 1):
        xs = [p[ax] for p in pts]; ys = [proj(b, p[2], p[3])[ax] for p in pts]
        n = len(xs); mx, my = sum(xs) / n, sum(ys) / n
        a_ = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        out.append((a_, my - a_ * mx))
    (sx, bx), (sy, by) = out
    return [round(bx, 1), round(by, 1), round(sx * size[0], 1), round(sy * size[1], 1)]
# Britain and Ireland: slate sea, warm clay land (Rose Clay's own clay, quieter), cream coast; saturation kept for the story
RELIEF = {"blur": 26, "grain": 0.0, "freq": 0.0038, "octaves": 2, "height": 6,  # Sam 4 Dec ("Flatten map texture"), applied to act 2 on its 6 Dec re-render
           "soften": 2.4, "azimuth": 225, "elevation": 50, "seed": 11, "shelfWidth": 30}  # gap fix 1: shading of the land shape (no elevation data, no imagery)
GB = {"bbox": [-16, 47, 10, 62], "k": 6000, "land": "#B98B73", "sea": "#1E3A44", "coast": "#F1E2D0", "coastWidth": 1.2, "lake": "#1E3A44", "relief": {**RELIEF, "shelf": "#3F6E78"}}
GB_SIZE = base_size(GB)
# Sweden at night (M, N): deep navy sea, dark rust land (the night of the crash, toned down from the full rust)
SE = {"bbox": [6, 53, 28, 65], "k": 6000, "land": "#B0654A", "sea": "#0C1622", "coast": "#E3C4AC", "coastWidth": 1.2, "lake": "#0C1622", "relief": {**RELIEF, "seed": 5, "shelf": "#24405A"}}  # colour gate: the rust land against a night sea keeps a real light-to-dark range
SE_SIZE = base_size(SE)
LL = {"manchester": (-2.244, 53.481), "edinburgh": (-3.188, 55.953), "aberdeen": (-2.094, 57.149), "belfast": (-5.930, 54.597),
      "uppsala": (17.639, 59.858), "linkoping": (15.621, 58.411), "stockholm": (18.068, 59.329)}
P = lambda b, k: proj(b, *LL[k])
COPLEY_AT = fit_sheet(GB, [(4963, 2775, *LL["manchester"]), (2960, 1750, *LL["belfast"]), (4290, 395, *LL["edinburgh"])], COPLEY["size"])
JOHNSTON_AT = fit_sheet(SE, [(3175, 4955, *LL["uppsala"]), (2823, 5490, *LL["linkoping"]), (3232, 5207, *LL["stockholm"])], JOHNSTON["size"])
def tmap(cams, pins=(), routes=(), sheet=None, base=GB, size=None):
    d = {**NE, "size": size or GB_SIZE, "base": base, "startSec": -0.6, "cams": cams, "pins": list(pins), "routes": list(routes), "lag": 0.25}
    if sheet:
        d["sheet"] = sheet
    return d
def flat(at, text, at_sec, px=64, ink=CREAM, until=None, font="headline"):
    p_ = {"at": at, "label": text, "atSec": at_sec, "flat": True, "flatPx": px, "flatInk": ink, "flatFont": font, "flatHalo": True}
    if until is not None:
        p_["untilSec"] = until
    return p_

# ================================================================ A · THE SHELF (0.00-6.62): act 1's four cards, then the 1854 account alone, big (Forest)
# declutter: frame 0 keeps act 1's four cards (the subject) without their stamps and struck chips (act 1's V_wait needs
# the same declutter for an exact join); the 1854 account glides to full height (a card at 30% of the frame)
V_CARDS = [  # Sam 4 Dec ("Scale up both"): cards 640 px tall (was 500), centred on the frame, overlapping a little like a desk spread
    {"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230], "at": [310, 540], "w": 518, "rot": -1},
    {"srcId": "SRC-076", "file": SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", "size": [2338, 3050], "at": [712, 540], "w": 491, "rot": 1},
    {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804], "at": [1040, 540], "w": 365, "rot": -1},
    {"srcId": "SRC-082", "file": SRC + "lab_pipetting_robot_nci_unsplash.jpg", "size": [2560, 1707], "at": [1492, 540], "w": 740, "rot": 1}]
A_OFF = 2.55
A_EXIT = {"SRC-004": ("left", 0.0), "SRC-076": ("left", 0.12), "SRC-082": ("right", 0.06)}
A_MOVE = A_OFF + 0.5
A_TO = {"at": [620, 540], "w": 600, "rot": -1.5, "sec": 1.2}
a = shot(B(1, 2, 3), "A_shelf", "A", "ObjectEntrance", lambda r: {"startSec": -1, "hold": 1.02, "objects": [
    dict(o, atSec=-6 + i * 0.1, enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=10,
         **({"exit": {"atSec": r(A_OFF + A_EXIT[o["srcId"]][1]), "to": A_EXIT[o["srcId"]][0], "sec": 0.9}} if o["srcId"] in A_EXIT else {"move": {**A_TO, "atSec": r(A_MOVE)}})) for i, o in enumerate(V_CARDS)]},
    "cut", uses=["VIS-058", "MOT-015", "SRC-004", "SRC-076", "SRC-067", "SRC-082"], themeId=FOREST, groundInTheme=True, join="ep02-act01:V_wait",  # metadata only (4 Dec 2026, TOOLBOX 7): the frame shared across the act join
    ground={**FOREST_CARD([960, 400]), "dusk": {"atSec": round(A_OFF + 0.1, 2), "sec": 1.0, "color": "rgba(2,8,5,0.93)", "light": {"at": [620, 540], "size": 900, "strength": 0.3}}})
credit(a, "TODAY · NOT THE 1995 LAB", -1.0, 1492, 825, until=A_OFF + 0.06, align="center")  # the stock lab photo's honesty line, while it is on screen
say(a, "What would it take", word("question", T(2.8)), 1010, 410, size=84, lines=["to read them?"], halo=True)  # gap fix 6: in on "question", so it is whole by the look-sheet still; 84 px, haloed
cue("SFX-016", A_OFF + 0.1, -28.0, file="public/sfx/kit/tactile/paper_move.wav")

# ================================================================ B · THE KEEPERS (6.62-12.31): Manchester on the clean map (map)
# the town on its map, one big label, the keepers named in turn (Search Party, Olympics, 0:40: one build per beat)
B_MAN = P(GB, "manchester")
B_Z0, B_Z1 = 2.4, 2.75
b = shot(B(4, 5), "B_keepers", "B", "TravellingMap", lambda r: tmap(
    [{"atSec": -1, "center": [B_MAN[0] + 60, B_MAN[1] - 20], "zoom": B_Z0}, {"atSec": 0.4, "center": [B_MAN[0] + 40, B_MAN[1] - 10], "zoom": B_Z1, "sec": 2.0}],
    pins=[{"at": B_MAN, "atSec": 0.1, "accent": True, "drop": True}]),
    "cut", uses=["MAP-012", "SRC-110"])
# gap fix 1: one bold label per beat, beside the pin (the pin sits at screen ~[920, 530] once the camera lands)
mapsay(b, "Dalton Hall,", word("manchester", T(7.5)) - 0.1, 1000, 420, size=72, until=word("then", T(9.0)) - 0.45, lines=["a student hall"])  # Sam 6 Dec (clash): fully gone before the next name lands
mapsay(b, "Manchester Literary", word("then", T(9.0)) - 0.4, 1000, 640, size=72, lines=["& Philosophical Society"])  # Designer 6 Dec: its own spot below, in on "them. Then", so the name holds 2.5 s (Sam 6 Dec: names stay longer)
cue("SFX-026", b["start"] + 0.2, -26.0)
cue("SFX-026", word("then", T(9.0)), -26.0)

# ================================================================ C · AIR RAIDS (12.31-17.73): drawn, tagged ILLUSTRATION (no licensed raid photo)
c = shot(B(6, 7), "C_raids", "C", "LinocutPlate", {"scene": "searchlights", "seed": 7, "startSec": -1, "night": True}, "cut", uses=["VIS-068"], shotType="TXT")
say(c, "wartime", word("wartime", T(13.0)), 110, 200, size=92, lines=["air raids"])  # Designer 6 Dec: two lines in the dark sky left of the beams ("air raids" sat on the cream beam)  # the words are the front, plain over the drawn plate (Howtown, Brain rot, 0:30)
credit(c, "ILLUSTRATION")

# ================================================================ D · THE RECORD (17.73-21.13): the Science and Industry Museum, Manchester, today (place, full frame)
# Gate 2 (Sam, 3 Dec 2026: "Fix shot 4 first"): D was the clean map pushed in on Manchester; a place is its own photo,
# full frame (CHANNEL_GRAMMAR, place: own footage or photo 100%). SRC-119 (Unsplash, Georg Eiermann): a cast-iron column
# capital in the museum's Air and Space Hall. The camera travels slowly up the column (30 px/s, under 2% of the frame
# width a second) from the capital to the arches; the framing keeps the aircraft's RAF lettering (bottom 11% of the
# photo) and the hall's signs out of frame. One label at reading size, its second line carrying TODAY (the museum is part of the
# Science Museum Group, and Dalton's eyes were given to it in 1997: act2_onscreen_factcheck_addendum.md)
SIM = {"srcId": "SRC-119", "file": SRC + "sim_museum_column_train_unsplash.jpg", "size": [3840, 2560]}
d = shot(B(8), "D_record", "D", "KeywordPanel", {"panel": {"chips": []}}, "cut", uses=["TXT-024", "SRC-119"], themeId=FOREST, groundInTheme=True, clean=True,
         shotType="PLC", shotTypeWhy="a place shown as itself: the museum's own photo, full frame, with one place label",
         groundClass="FTG", groundClassWhy="the shot's own present-day photo of the place, full frame (not a period photo)",
         ground={"kind": "photo", **SIM, "zoom": 1.15, "focus": [0.5, 0.45], "push": 0.02, "travel": [0, 30]})
# one thing on top (act median at most 1): the TODAY line is folded into the label's second line
say(d, "Science and Industry Museum", word("science", T(18.0)) - 0.1, 120, 800, size=64, lines=["Manchester, today"], halo=True)
cue("SFX-026", word("science", T(18.0)), -26.0)

# ================================================================ E · OUT IN THE WORLD (21.13-25.56): Copley's 1861 Britain for the era, then the clean map; Manchester -> Edinburgh
E_CAM1 = {"center": [round((B_MAN[0] + P(GB, "edinburgh")[0]) / 2 + 40, 1), round((B_MAN[1] + P(GB, "edinburgh")[1]) / 2 + 10, 1)], "zoom": 1.45}
E_EDI = P(GB, "edinburgh")
# Gate 2 (D now a photo): E opens on its own Britain framing, at E's zoom with Manchester nearer the centre, under
# Copley's 1861 sheet, then travels north to the Manchester-Edinburgh framing on "world" (B is 2.4-2.75, 1.66x closer)
E_CAM0 = [round(E_CAM1["center"][0] - 200, 1), round(E_CAM1["center"][1] + 120, 1)]  # west enough that Copley's sheet covers the frame
e = shot(B(9, 10), "E_world", "E", "TravellingMap", lambda r: tmap(
    [{"atSec": -1, "center": E_CAM0, "zoom": E_CAM1["zoom"]}, {"atSec": r(word("world")) - 0.5, **E_CAM1, "sec": 1.8}],
    pins=[{"at": B_MAN, "atSec": -1, "accent": True}, {"at": E_EDI, "atSec": r(word("problem")) - 0.2, "accent": True, "drop": True},
          flat([round(E_EDI[0] + 190 / 1.45, 1), round(E_EDI[1] - 40 / 1.45, 1)], "EDINBURGH", r(word("problem")) + 0.2, px=60)],
    routes=[{"points": [B_MAN, E_EDI], "atSec": r(word("turning", T(23.0))) - 0.2, "sec": 1.6}],
    sheet={"srcId": "SRC-103", "file": COPLEY["file"], "at": COPLEY_AT, "atSec": -1, "untilSec": r(word("world")) - 0.7, "opacity": 1, "lift": 0}),
    "cut", uses=["MAP-012", "MAP-015", "SRC-110", "SRC-103"])
credit(e, "COPLEY'S RAILWAY MAP · 1861", e["start"] - 0.5, until=word("world") - 0.7)
cue("SFX-026", word("problem"), -26.0)

# ================================================================ F · WILSON'S TITLE (25.56-38.95): the page fills the frame; the place and year, then the subtitle lit
FK = 1920 / 2510
F_Y0, F_Y1 = 1350, 1950
F_MOVE = word("look", T(31.5)) - 0.2
f = shot(B(11, 12, 13, 14, 15, 16), "F_wilson", "F", "PageStage", lambda r: {
    "srcId": "SRC-088", "file": WILSON_T["file"], "imgSize": [2510, 4348], "mode": "spotlight",
    "cols": [0, 2510], "width": 1920, "frames": [{"atSec": 0, "y": F_Y0}, {"atSec": r(F_MOVE), "y": F_Y1}],
    "spot": {"box": [250, 1968, 1900, 182], "atSec": r(word("subtitle", T(32.0))), "dim": 0.3}, "fade": "none", "markColor": HIGHLIGHTER,
    "highlights": [{"box": [270, 1978, 1866, 72], "atSec": r(word("danger", T(33.0)))}, {"box": [420, 2072, 1545, 72], "atSec": r(word("railway", T(36.0)))}],
    "source": ""}, "cut", uses=["VIS-072", "SRC-088"])
say(f, "Edinburgh, 1855", word("edinburgh", T(25.5)), 120, 520, size=72, ink="#B8321E",  # accent on the one-tone page (colour gate, 6 Dec)
    until=word("george", T(27.5)) - 0.65)  # in the page's own blank space left of "WITH"; Designer 6 Dec: leaves for the author's name
say(f, "George Wilson", word("george", T(27.5)), 120, 520, size=72, ink="#B8321E", until=F_MOVE - 0.1)  # Designer 6 Dec: the author named on his word; the held title page changed nothing for 6.4 s after the re-time
cue("SFX-006", T(25.9), -24.0)

# ================================================================ G · TALKING IN COLOUR (38.95-43.30): trains, then ships, today (footage pass, Sam's clips)
# final Gate 2 pass: "Trains and" on the night level crossing's two red lamps flashing in turn (SRC-115: a railway
# talking in light), then a cut inside the shot (R's ground + cutIn pattern) to the cruise ship at night on "ships"
# (SRC-117), held 2 s, no push (its funnel logo is never pushed in on; a held 23.976 fps clip, not cut against 30 fps).
# SRC-111 moves to R's red light (one red lamp idea per stretch, never two running)
G_SHIPS = word("ships", T(40.5)) - 0.05  # Designer 6 Dec: on "ships" (BT(18, 0) snapped to the shot's end after the re-time, so the ship never showed)
g = shot(B(17, 18), "G_lamps", "G", "FootagePlate",
         lambda r: {"srcId": "SRC-117", "file": SRC + "cruise_night_pixabay224161.mp4", "kind": "video", "size": [1920, 1080], "clipStartSec": 4.0,
                    "push": 0, "warmth": [0, 0], "startSec": r(G_SHIPS), "cutIn": True},
         "cut", uses=["VIS-016", "SRC-117", "SRC-115"], themeId=FOREST, groundInTheme=True, clean=True,
         ground={"kind": "footage", "srcId": "SRC-115", "file": SRC + "crossing_night_pixabay132507.mp4", "size": [1920, 1080], "clipStartSec": 1.0, "push": 0.02})
credit(g, "TODAY", None, until=word("trains", T(38.0)) - 0.6)  # leaves as the line lands (one thing on top)
say(g, "trains and ships, talking in colour", word("trains", T(38.0)), 120, 150, size=72)  # frame fill (6 Dec): the line itself over the night lamps

# ================================================================ H1 · THE WARNING (43.30-46.43): a signal today, small in its landscape, punched in (SRC-116)
# final Gate 2 pass: "Wilson's warning was that not everyone heard the same thing": a railway signal as such (its lamps
# amber only, so no red or green claim), Palatinate at sunset: the signal and the low sun together (LayerStage world 1.15, covering
# the frame); R takes the same clip punched in tight on the lamp head (a different crop)
hw = shot(B(19), "H_warning", "H", "LayerStage", lambda r: {"worlds": [{"atSec": -1, "srcId": "SRC-116", "file": SRC + "signal_sunset_pixabay365063.mp4", "size": [1920, 1080],
    "kind": "video", "clipStartSec": 3.0, "zoom": 1.15, "focus": [0.56, 0.45], "light": "none",
    "why": "the thing Wilson warned about: a railway signal by the line, today"}], "camera": {"pan": -20, "push": 0.02}, "startSec": -1},
    "cut", uses=["VIS-059", "MOT-016", "SRC-116"], themeId=FOREST, clean=True, shotType="FTM", groundClass="FTG")
credit(hw, "TODAY")

# ================================================================ H · THE LETTER IN THE BOOK (46.43-50.67): Wilson's pages on the 1855 cream sheet; Maxwell's name lit
CREAM_SHEET = {"kind": "paper", "tone": "dark", "stock": "cream", "tex": PAPER_TEX_L, "light": {"at": [960, 500], "size": 1250, "strength": 0.3}, "grain": 0.05, "falloff": "rgba(60,38,20,0.7)"}
H_LET = T(48.05) - 0.15
P153_CROP = [400, 650, 1680, 2160]
h = shot(B(20, 21), "H_letter", "H", "PageSpread", lambda r: {"startSec": -1, "pages": [
    {"srcId": "SRC-088", "file": WILSON_T["file"], "imgSize": WILSON_T["size"], "crop": [0, 300, 2510, 3700]},
    {"srcId": "SRC-089", "file": WILSON_L["file"], "imgSize": WILSON_L["size"], "crop": P153_CROP},
    {"srcId": "SRC-089", "file": SRC + "wilson1855_p159_maxwell_signed.jpg", "imgSize": [2478, 4333], "crop": [0, 300, 2478, 3700]}],
    "spreadSec": -1, "focus": {"index": 1, "atSec": r(H_LET), "scale": 1.4},
    "highlights": [{"page": 1, "box": [470, 1340, 1340, 75], "atSec": r(word("james", T(48.5)))}], "source": ""},
    "cut", uses=["VIS-045", "SRC-088", "SRC-089"], shotType="DOC", ground=CREAM_SHEET, colors={"ink": DARK_INK})
cue("SFX-028", word("book", T(47.2)) - 0.1, -24.0, file="public/sfx/kit/pixabay/paper_sheet_v1.wav")

# ================================================================ I · THE TOP (50.67-58.51): the physical disc demo, near grey, then the mix held big
# Sam, 3 Dec 2026: "Physical disc demo", "Near grey": the top lies lit on its 1855 sheet at an angle, a soft shadow and its
# spindle's foot under it, Maxwell's own Plate VI (figs. 4-5) beside it; the slit discs slide to shares that mix, in
# linear light, to a neutral grey (vermilion 0.23, emerald green 0.48, ultramarine 0.29: rgb 120,120,120 on screen, as
# Maxwell matched his mixes to a grey of black and white); it spins up with true motion blur (ColourTop: each frame the
# shutter's average), then the camera pushes in and holds the mixed grey big. SIMULATION (screen colours of the pigments).
TOP_SECT = [{"color": "#E0442E", "share": 0.23, "from": 0.42}, {"color": "#1F9C6A", "share": 0.48, "from": 0.22}, {"color": "#2B3FA6", "share": 0.29, "from": 0.36}]
I_DISC, I_R = (1230, 500), 300
I_PLATE = {**PLATE6, "crop": [843, 1063, 1430, 697], "at": [430, 330], "w": 540, "rot": -1.5}
I_PUSH = word("spin", T(54.3)) + 0.95  # the camera pushes in once the disc has mixed (0.8 s spin-up)
i_ = shot(B(22, 23, 24), "I_top", "I", "SwatchRows", lambda r: {"columns": [], "rows": [], "startSec": -1, "disc": {
    "at": list(I_DISC), "r": I_R, "sectors": TOP_SECT, "inSec": r(word("discs", T(53.0))) - 1.6, "adjustSec": r(word("on", T(53.8))),
    "spin": {"atSec": r(word("spin", T(54.3))) - 0.05, "upSec": 0.8, "rps": 60}, "tilt": 38, "sheen": True,
    "push": {"atSec": r(I_PUSH), "scale": 1.55, "sec": 1.4},
    "loose": [{"at": [200 + 250 * k_, 770], "r": 125, "color": sc_["color"], "atSec": r(word("discs", T(53.0))) - 1.6 + 0.1 * k_} for k_, sc_ in enumerate(TOP_SECT)]}},
    "cut", uses=["VIS-017", "SRC-106"], shotType="MEC", colors={"ink": DARK_INK},
    ground={**CREAM_SHEET, "sheets": [{**I_PLATE, "inSec": round(word("paper", T(52.8)) - T(50.67), 2)}]})
credit(i_, "SIMULATION · DISCS AFTER MAXWELL'S PLATE VI, 1855", None, 120, 960, align="left", ink=INKD)
# gap fix 5 (Sam 3 Dec 2026): the surprise made visible: as the mix lands, the three colours and "= grey" side by side under
# the spinning disc (red + green + blue = the grey on the disc). Drawn shapes, part of the demonstration (the same SIMULATION)
EQ_Y, EQ_R = 578, 42  # in the clear band between the plate and the loose discs, left of the pushed-in disc
circ = lambda cx, cy, r_: f"M {cx - r_} {cy} A {r_} {r_} 0 1 0 {cx + r_} {cy} A {r_} {r_} 0 1 0 {cx - r_} {cy} Z"
plus = lambda cx, cy, a_=20, t_=6: f"M {cx - a_} {cy - t_ / 2} h {2 * a_} v {t_} h {-2 * a_} Z M {cx - t_ / 2} {cy - a_} h {t_} v {2 * a_} h {-t_} Z"
equals = lambda cx, cy, a_=22, t_=6: f"M {cx - a_} {cy - 12} h {2 * a_} v {t_} h {-2 * a_} Z M {cx - a_} {cy + 6} h {2 * a_} v {t_} h {-2 * a_} Z"
EQ_T0 = word("spin", T(54.3)) + 0.1  # the three colours as it spins up; "= grey" as the disc lands on grey (0.8 s spin-up)
s_i = i_["start"]
eq = []
for k_, sc_ in enumerate(TOP_SECT):
    cx_ = 110 + 150 * k_
    eq.append({"d": circ(cx_, EQ_Y, EQ_R), "atSec": round(EQ_T0 + 0.18 * k_ - s_i, 2), "sec": 0.3, "fill": sc_["color"], "stroke": "#FFF8EC", "width": 4})
    if k_ < 2:
        eq.append({"d": plus(cx_ + 75, EQ_Y), "atSec": round(EQ_T0 + 0.18 * k_ + 0.1 - s_i, 2), "sec": 0.2, "fill": INKD})
eq.append({"d": equals(492, EQ_Y), "atSec": round(word("spin", T(54.3)) + 0.65 - s_i, 2), "sec": 0.2, "fill": INKD})
eq.append({"d": circ(590, EQ_Y, EQ_R), "atSec": round(word("spin", T(54.3)) + 0.72 - s_i, 2), "sec": 0.3, "fill": "#787878", "stroke": "#FFF8EC", "width": 4})  # rgb 120: the disc's own mixed grey
ov(i_)["shapes"] = eq
# (no word label: the act's median of things on top stays at 1; the equation is the drawn demonstration itself, and the
# grey circle is the disc's own grey, rgb 120)
cue("SFX-028", word("paper", T(52.8)) + 0.1, -26.0, file="public/sfx/kit/pixabay/paper_handle_v1.wav")

# ================================================================ J · THE LIMIT (58.51-62.95): a model eye, big under light on the sheet; one line
j = shot(B(25, 26), "J_limit", "J", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    dict(EYE_MODEL, at=[960, 470], w=1200, rot=-1, atSec=-1, enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=0)]},
    "cut", uses=["VIS-058", "MOT-015", "SRC-047"], ground=BOLD_PAPER("prussian", [960, 470]))  # the object big on a bold blue paper (Howtown, Brain rot, 0:14: an object on a plain field)
say(j, "It can't open up an eye.", word("open", T(61.0)) - 0.4, 960, 900, size=60, align="center")

# ================================================================ K · MAXWELL TO TAIT (62.95-68.86): Aberdeen and Belfast on the clean map, the two portraits (Sam's taste call)
K_ABD, K_BEL = P(GB, "aberdeen"), P(GB, "belfast")
K_CAM = {"center": [round((K_ABD[0] + K_BEL[0]) / 2 - 55, 1), round((K_ABD[1] + K_BEL[1]) / 2 - 63, 1)], "zoom": 0.88}  # wider than E (1.45/0.88 = 1.65) and north-west of it
K_WROTE = word("wrote", T(63.5))
K_TAIT = word("p", T(65.3)) - 0.1  # Designer 6 Dec: in on "P. G." (was "Tate" - 0.3), so the name holds 2.5 s
K_MAX = word("maxwell", T(63.0)) - 0.35  # Designer 6 Dec: Maxwell named on his own word, held 2.5 s
k = shot(B(27, 28), "K_tait", "K", "TravellingMap", lambda r: tmap([{"atSec": -1, **K_CAM}],
    routes=[{"points": [K_ABD, K_BEL], "atSec": r(K_WROTE) + 0.4, "sec": 1.4, "dashed": True}]),
    "cut", uses=["MAP-012", "SRC-110", "SRC-090", "SRC-092", "VIS-060"])
K_A, K_B = tm_xy(K_CAM, K_ABD, 0.5), tm_xy(K_CAM, K_BEL, 0.5)
say(k, "1859", k["start"] + 0.1, 140, 120, size=110, until=K_WROTE + 0.4)
ov(k)["stickers"] = [{**MAXWELL, "crop": [480, 680, 520, 520], "at": K_A, "w": 210, "atSec": round(K_MAX - k["start"], 2), "badge": True, "edge": 0},
                     {**TAIT, "crop": [740, 400, 380, 380], "at": K_B, "w": 210, "atSec": round(K_TAIT - k["start"], 2), "badge": True, "edge": 0}]
mapsay(k, "Maxwell, Aberdeen", K_MAX, K_A[0] + 130, K_A[1] - 38, size=60, until=K_TAIT, ink="#F2B33D")  # Designer 6 Dec: held 2.5 s (was 2.4); hands over to Tait (5 things on top failed the overlay check)  # accent (colour gate, 6 Dec)
mapsay(k, "P. G. Tait, Belfast", K_TAIT, K_B[0] - 130, K_B[1] - 38, size=60, align="right")
cue("SFX-026", K_WROTE, -26.0)
cue("SFX-026", K_TAIT + 0.1, -25.0)

# ================================================================ L · THE LETTER'S WORDS (68.86-79.10): the quote large and clean on near-black, one phrase marked
l = shot(B(29, 30, 31, 32), "L_quote", "L", "KeywordPanel", {"panel": {"chips": []}}, "cut", uses=["TXT-024"], ground=INK_PANEL([820, 420]))
Q1 = spoken("“I have got a good specimen", T(69.0))
Q2 = spoken("of colour blindness in my class.", Q1[-1][1])
Q3 = spoken("I experimented on him yesterday.", Q2[-1][1])
Q4 = spoken("He is absent today", T(74.6))
Q5 = spoken("I hope not in fear of the top.”", Q4[-1][1])
# the letter up whole (Vox shows the full quote and reads it), "good specimen of colour blindness" lit as it is said
L_UP = l["start"] + 0.3
mk = lambda ws, keys: [(w_, L_UP, w_.strip("“.,").lower() in keys) for w_, t_ in ws]
# Designer 6 Dec: the last two sentences land on "He is absent" (the 7 s hold had no change after 1.9 s)
lq = pquote(l, [(150, 110, mk(Q1, {"good", "specimen"})), (150, 225, mk(Q2, {"of", "colour", "blindness"})), (150, 340, mk(Q3, set())),
           (150, 520, [(w_, Q4[0][1], False) for w_, t_ in Q4]), (150, 635, [(w_, Q4[0][1], False) for w_, t_ in Q5])], "MAXWELL TO P. G. TAIT · 1859", (150, 820), size=88)
for ln_, ws_ in zip(lq["lines"][:2], (Q1, Q2)):
    for w_, (_, t_) in zip(ln_["words"], ws_):
        if w_.get("accent"):
            w_["markSec"] = round(t_ - l["start"], 2)
# Gate 3 prep 6 Dec (Designer): no drawn mark under it any more after the re-time; dropped
# cue("SFX-017", word("in", T(77.4)) + 0.05, -26.0, file="public/sfx/kit/tactile/pencil_stroke.wav")

# ================================================================ M · LAGERLUNDA (79.10-90.23): Johnston's 1870s Sweden for the era, the clean night map, the place, then the 1875 photo big
M_IN = word("stopped", T(79.5))
SW_T0, SW_T1 = BT(33, 0), BT(40, 1)
sw_frac = lambda t: (t - SW_T0) / (SW_T1 - SW_T0)
SW_SPLIT = round(sw_frac(BT(37, 0)), 4)
SW_C = [round((P(SE, "uppsala")[0] + P(SE, "linkoping")[0]) / 2 - 40, 1), round((P(SE, "uppsala")[1] + P(SE, "linkoping")[1]) / 2 + 30, 1)]
SW_Z = 1.7
SW_G = {"kind": "map", **NE, "size": SE_SIZE, "base": SE, "center": SW_C, "zoom": SW_Z}
def sw_xy(k_, t):
    z_ = SW_Z * (1 + 0.035 * sw_frac(t)); c_ = P(SE, k_)
    return [round(960 + (c_[0] - SW_C[0]) * z_), round(540 + (c_[1] - SW_C[1]) * z_)]
M_PHOTO = word("collide", T(86.5)) - 0.3  # Designer 6 Dec: the photo on "collide" (was "Two" - 0.4), so the place name reads 2.5 s
M_NEAR = word("near", T(83.0)) - 0.05
M_SWEDEN = word("sweden", T(82.0))
M_REVEAL_OFF = round(M_SWEDEN - 0.5 - BT(33, 0), 2)
m = shot(B(33, 34, 35, 36), "M_wreck", "M", "CutoutRig", lambda r: {"finish": "paper", "lightFrom": "top-left", "round": 10,
    "objects": [dict(WRECK, at=[960, 470], w=1500, atSec=r(M_PHOTO), rest=0, **{"from": "bottom"})]},
    "block", transition={"color": "#16110E", "side": "left"}, uses=["VIS-034", "SRC-094", "SRC-110", "SRC-107"], shotType="MAP",
    ground={**SW_G, "span": [0, SW_SPLIT], "reveal": {"srcId": "SRC-107", "file": JOHNSTON["file"], "at": JOHNSTON_AT, "untilSec": M_REVEAL_OFF, "sec": 0.8},
            "dimAtSec": round(M_PHOTO - 0.3 - BT(33, 0), 2)})
credit(m, "JOHNSTON'S MAP OF SWEDEN · 1870s", m["start"] + 0.3, until=M_SWEDEN - 0.5)
M_LK = sw_xy("linkoping", T(85.0))
mapsay(m, "14–15 November 1875", M_SWEDEN, 140, 110, size=80, until=M_NEAR - 0.1)  # gap fix 6: in on "Sweden", 80 px haloed; leaves for the place label (one label per beat)
mark(m, "ring", M_LK, M_NEAR, r=40, color=SIGNAL, offSec=round(M_PHOTO - 0.2 - m["start"], 2))
mapsay(m, "Lagerlunda, near Linköping", M_NEAR, M_LK[0] + 70, M_LK[1] - 42, size=64, until=M_PHOTO - 0.2)
credit(m, "LAGERLUNDA · 1875", M_PHOTO + 0.8, 1710, 905, size=34)
say(m, "Nine killed", word("nine", T(88.0)), 960, 880, size=72, align="center")
cue("SFX-024", T(79.02), -22.0, file="public/sfx/kit/whoosh/air_swish_v3.wav")  # the act's turn (block wipe): its one designed join keeps its sound
cue("SFX-026", word("lagerlunda", T(84.0)), -26.0)
cue("SFX-003", M_PHOTO + 0.3, -22.0)

# ================================================================ N · HOLMGREN'S CLAIM (90.23-100.33): the claim on the same night map, held (map)
# Holmgren's own photo as a badge at Uppsala; a dashed line (a claim, never tested) to the ring at Lagerlunda; the words in turn
N_G = {**SW_G, "span": [SW_SPLIT, 1]}
N_UP, N_LK = sw_xy("uppsala", T(92.0)), sw_xy("linkoping", T(95.0))
n = shot(B(37, 38, 39, 40), "N_holmgren", "N", "SwatchRows", {"columns": [], "rows": [], "startSec": -1},
    "cut", uses=["VIS-017", "SRC-095", "SRC-110", "VIS-060"], shotType="MAP", ground=N_G)
ov(n)["stickers"] = [{**HOLMGREN, "crop": [430, 320, 760, 760], "at": N_UP, "w": 200, "atSec": 0.05, "badge": True, "edge": 0}]
mapsay(n, "Frithiof Holmgren, Uppsala", n["start"] + 0.2, N_UP[0] - 125, N_UP[1] - 40, size=60, until=word("blamed", T(91.0)) + 0.7, align="right")  # Designer 6 Dec: held 2.5 s+ (was 2.0); its own spot, clear of the Lagerlunda labels
dash = lambda p0, p1, nseg=9: " ".join(f"M {p0[0] + (p1[0] - p0[0]) * k / nseg:.0f} {p0[1] + (p1[1] - p0[1]) * k / nseg:.0f} L {p0[0] + (p1[0] - p0[0]) * (k + 0.55) / nseg:.0f} {p0[1] + (p1[1] - p0[1]) * (k + 0.55) / nseg:.0f}" for k in range(nseg))
PEN(n, "path", [0, 0], word("blamed", T(91.0)) + 0.2, d=dash([N_UP[0] - 40, N_UP[1] + 90], [N_LK[0] + 30, N_LK[1] - 40]), width=6, color=SIGNAL)
mark(n, "ring", N_LK, word("blamed", T(91.0)) + 1.0, r=40, color=SIGNAL)
mapsay(n, "blamed: colour blindness", word("blamed", T(91.0)) + 0.1, N_LK[0] + 84, N_LK[1] - 44, size=64, until=word("driver", T(93.0)) - 0.8)  # each label is gone (0.75 s un-wipe) before the next lands
mapsay(n, "the driver, or his oiler", word("driver", T(93.0)), N_LK[0] + 84, N_LK[1] - 44, size=64, until=word("both", T(96.5)) - 0.8)
mapsay(n, "both had died", word("both", T(96.5)), N_LK[0] + 84, N_LK[1] - 44, size=64, until=word("neither", T(97.5)) - 0.1)
mapsay(n, "Neither was ever tested.", word("neither", T(97.5)), 140, 860, size=76)
cue("SFX-026", word("blamed", T(91.0)) + 0.2, -26.0)
cue("SFX-026", word("neither", T(97.5)), -26.0)

# ================================================================ O · THE WOOLS (100.33-105.74): his book, his wool plate, a wool table, big in windows on black
O_BOOK = word("testing", T(100.0)) - 0.1
O_PLATE = word("holmgren's", T(102.5)) - 0.7
O_WOOL = word("coloured", T(104.0)) - 0.35
o_ = shot(B(41, 42), "O_wools", "O", "ObjectEntrance", lambda r: {"startSec": -1, "objects": [
    dict(HOLM_T, at=[330, 540], w=500, rot=-1.5, atSec=r(O_BOOK), enter={"kind": "setDown", "from": "bottom", "sec": 0.8}, shape="flat", edge=0),
    dict(HOLM_P, at=[960, 530], w=590, rot=1.0, atSec=r(O_PLATE), enter={"kind": "slide", "from": "bottom", "sec": 0.8}, shape="flat", edge=0),
    dict(WOOLS, at=[1590, 520], w=520, rot=-1, atSec=r(O_WOOL), enter={"kind": "slide", "from": "right", "sec": 0.7}, shape="flat", edge=0)]},
    "cut", uses=["VIS-058", "MOT-015", "SRC-096", "SRC-097"], ground=INK_HELD)
credit(o_, "A WOOL TEST TABLE · LONDON · 1884", O_WOOL + 0.75, 1590, 935, align="center")
cue("SFX-016", T(100.3), -24.0, file="public/sfx/kit/tactile/pages_move.wav")
cue("SFX-028", round(O_WOOL + 0.6, 2), -26.0, file="public/sfx/kit/pixabay/paper_handle_v1.wav")

# ================================================================ P · A MUCH LATER LOOK (105.74-111.14): the 2012 words large on near-black, "alone" marked
p_ = shot(B(43, 44), "P_2012", "P", "CutoutRig", {"finish": "paper", "objects": []}, "cut", uses=["VIS-034", "SRC-098"], shotType="TXT", ground=INK_HELD)
P_ALONE = word("alone", T(109.5))
PQ = [(w_, p_["start"] + 0.3) for w_ in "“…cannot be attributed to color blindness alone.”".split()]  # the quote up whole, read as it is said; "alone" lit when said
pq = pquote(p_, [(150, 220, PQ[:3]), (150, 370, [(w_, t_, w_ in ("color", "blindness")) for w_, t_ in PQ[3:6]]), (150, 520, [(PQ[6][0], PQ[6][1], True)])],
            "MOLLON & CAVONIUS · SURVEY OF OPHTHALMOLOGY · 2012", (150, 720), size=120, mark=SIGNAL)
for ln_ in pq["lines"]:
    for w_ in ln_["words"]:
        if w_.get("accent"):
            w_["markSec"] = round(word("cannot", T(104.0)) - 0.1 - p_["start"], 2)  # Designer 6 Dec: lit as the quoted words begin ("cannot"; was 0.9 s in, before the voice reached the quote)
pq["markInk"] = "#FFF6EA"
cue("SFX-026", P_ALONE + 0.1, -25.0)

# ================================================================ Q · COULD COST LIVES (111.14-117.86): a cab's view down the line today, the words as one caption
# final Gate 2 pass (footage toward the channels' 26%): the two lines now sit as one two-line caption over present-day
# footage (Vox, History Can't Hide, 1:08: one two-line caption over the footage; PolyMatter, New Car, 0:46: one long held
# clip), the phrase still marked; the driver's view down the track carries "it could cost lives" into R's signals
q = shot(B(45, 46, 47), "Q_stakes", "Q", "KineticLine", {"lines": [], "align": "left"}, "cut", uses=["VIS-020", "SRC-112"], colors=CREAM_INK,
         themeId=FOREST, groundInTheme=True, clean=True, shotType="FTM",
         ground={"kind": "footage", "srcId": "SRC-112", "file": SRC + "train_cabin_front_pexels36777744.mp4", "size": [1920, 1080], "clipStartSec": 14.0,
                 "shade": {"side": "bottom", "amount": 0.6, "reach": 58}, "push": 0.02})
Q_PEOPLE = word("people", T(115.0))
Q2_AT = word("people", T(115.0)) - 0.1  # Designer 6 Dec: the second caption on "People" (was before it, so the first left before "anymore" was said)
q1 = pquote(q, [(140, 700, [("Colour blindness", T(111.6))]), (140, 860, [("wasn't", T(111.6)), ("a", T(111.6), True), ("curiosity", T(111.6), True), ("anymore.", T(111.6), True)])], size=120, until=Q2_AT - 0.55)
for ln_ in q1["lines"][1:]:
    for w_ in ln_["words"]:
        if w_.get("accent"):
            w_["markSec"] = round(word("curiosity", T(113.0)) - 0.3 - q["start"], 2)
q2 = pquote(q, [(140, 700, [("People believed", Q2_AT)]), (140, 860, [("it", Q2_AT, True), ("could", Q2_AT, True), ("cost", Q2_AT, True), ("lives.", Q2_AT, True)])], size=120, mark=SIGNAL)
q2["markInk"] = "#FFF6EA"
for ln_ in q2["lines"][1:]:
    for w_ in ln_["words"]:
        w_["markSec"] = round(word("could", T(115.5)) - 0.1 - q["start"], 2)  # Designer 6 Dec: lit on "could cost lives"
credit(q, "TODAY", None, 1800, 84)
cue("SFX-026", word("cost", T(116.0)), -25.0)

# ================================================================ R · A RED LIGHT (117.86-126.83): a red signal today, then a signal by the line on "every train driver" (Forest, clean)
# final Gate 2 pass: the KL red signal (SRC-111, from G) for "a red light", pushed toward the lamp; on "every train driver
# reading those signal lamps" a cut inside the shot to the signal at sunset (SRC-116, amber only: a signal as such),
# tighter than H1's framing (the cab's view moved to Q)
R_EVERY = word("every", T(123.0)) - 0.05
r_ = shot(B(48, 49, 50), "R_red", "R", "FootagePlate", {"srcId": "SRC-111", "file": SRC + "klmonorail_signal_pexels38272667.mp4", "kind": "video", "size": [1920, 1080], "clipStartSec": 2.0, "push": 0.03, "warmth": [0, 0], "zoom": 1.35, "focusX": 0.22, "focus": 0.5, "startSec": -1},  # Sam 6 Dec (one use per episode): the in-shot cut to SRC-116 (H_warning's clip) removed; the KL red signal holds the shot
          "cut", uses=["SRC-111"], shotType="FTM", shotTypeWhy="a red signal today, full frame (PolyMatter, New Car, 0:46: the thing itself as footage)", themeId=FOREST, groundInTheme=True, clean=True,
          ground={"kind": "footage", "srcId": "SRC-111", "file": SRC + "klmonorail_signal_pexels38272667.mp4", "size": [1920, 1080], "clipStartSec": 2.0, "zoom": 1.35, "focus": [0.22, 0.5], "push": 0.03})
credit(r_, "TODAY")

# ================================================================ S · STILL SITTING THERE (126.83-134.23): Manchester today from the air (Forest)
s_ = shot(B(51, 52, 53), "S_rail", "S", "CutoutRig", {"finish": "paper", "objects": []},
    "cut", uses=["SRC-055"], shotType="PLC", themeId=FOREST, groundInTheme=True, clean=True,
    ground={"kind": "footage", **LIBRARY, "clipStartSec": 7.8, "push": 0.02})
credit(s_, "MANCHESTER · TODAY")

# ================================================================ T · 1986 (134.23-139.91): the years run on to 1986 over gene work at a bench today (data on footage)
T_1986 = word("1986", T(134.3))
t_ = shot(B(54, 55), "T_1986", "T", "YearCounter", lambda r: {"from": 1875, "to": 1986, "unit": "", "countFromSec": 0.05, "lockSec": r(T_1986) + 0.5, "startSec": -1},
    "cut", uses=["VIS-018", "SRC-109"], themeId=FOREST, groundInTheme=True, clean=True, ground=GEL_G(1.0, 0.45))
credit(t_, "NATHANS ET AL. · SCIENCE · 1986  ·  LAB FOOTAGE: TODAY", t_["start"] + 0.6)
cue("SFX-026", T_1986 + 0.5, -26.0)

# ================================================================ U · THREE PIGMENTS (139.91-152.24): the chromosomes drawn over gloved hands at a microscope today (SRC-118), one label at a time
CH_TOP, CH_BOT, CH_W, CH_GAP = 170, 900, 116, 14
def chromatid(x0, cen):
    w, r = CH_W, CH_W / 2
    pinch = 22
    return (f"M {x0 + r} {CH_TOP} A {r} {r} 0 0 1 {x0 + w} {CH_TOP + r} L {x0 + w} {cen - 46} "
            f"Q {x0 + w - pinch} {cen} {x0 + w} {cen + 46} L {x0 + w} {CH_BOT - r} A {r} {r} 0 0 1 {x0} {CH_BOT - r} "
            f"L {x0} {cen + 46} Q {x0 + pinch} {cen} {x0} {cen - 46} L {x0} {CH_TOP + r} A {r} {r} 0 0 1 {x0 + r} {CH_TOP} Z")
def band(cx, y0, y1, inset=0):
    out = []
    for x0 in (cx - CH_GAP / 2 - CH_W, cx + CH_GAP / 2):
        out.append(f"M {x0 + inset} {y0} h {CH_W - 2 * inset} v {y1 - y0} h {-(CH_W - 2 * inset)} Z")
    return " ".join(out)
X_CX, C7_CX = 640, 1560
X_CEN = round(CH_TOP + 0.39 * (CH_BOT - CH_TOP))
C7_CEN = round(CH_TOP + 0.38 * (CH_BOT - CH_TOP))
CHROM, BANDS_G = "#E9E3D6", "#9A9286"
U_SIDE = word("side", T(143.5))
U_CH = word("changes", T(148.5))
U_THREE = word("three", T(146.0))
# gap fix 3 (Sam 3 Dec 2026): no face behind the diagram: the gel bench from T held on under U (one ground across T-U,
# the clip running on at half speed), darker so the chromosomes own the frame (SRC-114 no longer used)
U_CLIP = round(1.0 + (BT(56, 0) - BT(54, 0)) * GEL_RATE, 2)
u = shot(B(56, 57, 58, 59, 60), "U_genes", "U", "KeywordPanel", {"panel": {"chips": []}},
         "cut", uses=["TXT-024", "SRC-099"], shotType="MEC", themeId=FOREST, groundInTheme=True, clean=True,
         ground={"kind": "footage", "srcId": "SRC-118", "file": SRC + "microscope_lab_pixabay262189.mp4", "size": [1920, 1080], "clipStartSec": 2.0, "playbackRate": 0.6,
                 "shade": {"side": "all", "amount": 0.7}, "push": 0})  # final Gate 2 pass: gloved hands at a microscope today (SRC-118, no face), darkened under the chromosomes
shapes = []
for cx, cen, decor in ((X_CX, X_CEN, (0.12, 0.22, 0.3, 0.52, 0.62, 0.72)), (C7_CX, C7_CEN, (0.1, 0.2, 0.28, 0.5, 0.6, 0.7, 0.9))):
    for x0 in (cx - CH_GAP / 2 - CH_W, cx + CH_GAP / 2):
        shapes.append({"d": chromatid(x0, cen), "atSec": -1.0, "fill": CHROM, "stroke": "#FFFFFF", "width": 2})
    for f_ in decor:
        y_ = round(CH_TOP + f_ * (CH_BOT - CH_TOP))
        shapes.append({"d": band(cx, y_, y_ + 18, inset=3), "atSec": -1.0, "fill": BANDS_G})
XL = (744, 784); XM = (788, 828); C7S = (744, 784)
s0 = u["start"]
shapes.append({"d": band(X_CX, *XL), "atSec": round(word("long", T(139.9)) - s0, 2), "sec": 0.4, "fill": GENE["L"], "glow": True})
shapes.append({"d": band(X_CX, *XM), "atSec": round(word("middle", T(140.5)) - s0, 2), "sec": 0.4, "fill": GENE["M"], "glow": True})
shapes.append({"d": band(C7_CX, *C7S), "atSec": round(U_THREE - s0, 2), "sec": 0.4, "fill": GENE["S"], "glow": True})
ov(u)["shapes"] = shapes
UX = X_CX + CH_GAP / 2 + CH_W + 30
say(u, "long- and middle-wave:", word("long", T(139.9)), UX, 726, size=46, until=U_SIDE - 0.6, lines=["“red” and “green”"])  # Designer 6 Dec: one label for the pair (the red one was 0.35 s on screen; two labels + the tag made 3 on top); the bands carry the colours
say(u, "side by side on the X", U_SIDE, UX, 750, size=46, until=U_THREE - 0.45)
say(u, "three pigments", U_THREE, C7_CX, 92, size=56, until=U_CH - 0.45, align="center")
say(u, "changes in this pair: red-green colour blindness", U_CH, 150, 950, size=46)
credit(u, "ILLUSTRATION · LAB FOOTAGE: TODAY", None, 1800, 1030)  # Sam 6 Dec (clash): off the "three pigments" line
cue("SFX-026", word("long", T(139.9)), -26.0)
cue("SFX-026", U_CH, -26.0)

# ================================================================ V · A WAY IN (152.24-159.16): an eye test today (SRC-113), the question
v = shot(B(61, 62, 63), "V_question", "V", "FootagePlate", {"srcId": "SRC-113", "file": SRC + "optometrist_phoropter_pexels39995341.mp4", "kind": "video", "size": [1920, 1080],
    "clipStartSec": 0.0, "playbackRate": 0.8, "push": 0.02, "warmth": [0, 0], "dim": 0.18, "startSec": -1}, "cut", uses=["VIS-016", "SRC-113"], themeId=FOREST, clean=True)
credit(v, "TODAY")
say(v, "To test what, exactly?", word("test", T(157.0)) - 0.1, 140, 860, size=76)

# ================================================================ W · THOMAS YOUNG (159.16-165.37): his 1840 print fills the frame; his name in its dark drapery
# (component swap, gap fixes v2: W's print as a LayerStage world, so KineticLine is free for Y1 within the repeat check's 3 uses)
w_ = shot(B(64, 65), "W_young", "W", "LayerStage", lambda r: {"worlds": [{"atSec": -1, **{k_: YOUNG[k_] for k_ in ("srcId", "file", "size")}, "kind": "image", "zoom": 1.15, "focus": [0.5, 0.31], "light": "none",
    "why": "the man himself: Young's 1840 print, full frame, as he is named"}], "camera": {"pan": -24, "push": 0.02}, "startSec": -1},
          "cut", uses=["VIS-059", "MOT-016", "SRC-100"], shotType="PER",
          ground={"kind": "photo", **YOUNG, "zoom": 1.15, "focus": [0.5, 0.31], "push": 0.02})
say(w_, "Thomas Young", word("thomas", T(161.5)) - 0.1, 1120, 150, size=64, until=word("careful", T(164.0)) - 0.15, lines=["engraving, 1840"])  # Designer 6 Dec: in 0.1 s earlier, held 2.5 s (was 2.4); one thing on top at a time (act median)
say(w_, "careful", word("careful", T(164.0)), 1120, 420,  # Designer 6 Dec: both 70 px left: "1840" crossed the print's right edge onto the dark band
    size=84, ink=SAFFRON)
cue("SFX-026", word("thomas", T(161.5)), -25.0)

# ================================================================ X · YOUNG'S NOTE (165.37-172.59): one held page, the phrase lit, then everything else dims to it
# gap fix 2 (Sam 3 Dec 2026): X1 and X2 merged into one held page (the channels' documents are ~8% of frames): the page
# fills the frame, the phrase is highlighted as it is read; on "Here's the part that gets me" the rest of the page dims
# and the lit phrase holds (Vox, History Can't Hide, 3:06: one line marked on the page that fills the frame)
x_ = shot(B(66, 67, 68), "X_note", "X", "PageStage", lambda r: {
    "srcId": "SRC-068", "file": Y315, "imgSize": [2262, 3074], "mode": "spotlight",
    "cols": [1040, 2000], "width": 1920, "frames": [{"atSec": 0, "y": 2450}, {"atSec": r(word("here's", T(170.5))) - 0.2, "y": 2575}],
    "spot": {"box": [1245, 2546, 670, 64], "atSec": r(word("here's", T(170.5))) - 0.1, "dim": 0.62},
    "highlights": [{"box": [1255, 2552, 650, 52], "atSec": r(word("has", T(167.0)))}],
    "source": "", "fade": "none", "markColor": HIGHLIGHTER}, "cut", uses=["VIS-072", "SRC-068"],
    callback={"of": "ep02-act01:H_young", "why": "the story returns to Young's own note for a different line (never observed by anatomists); only his page says it"})  # metadata only (4 Dec 2026)
cue("SFX-006", T(165.6), -24.0)

# ================================================================ Y1 · THREE KINDS (172.59-178.46): the Royal Institution, 1809, full frame; the idea in words
# gap fix 2: Young's line on a picture, not another page: Rowlandson & Pugin's Royal Institution (SRC-108, where Young was
# professor 1801-03; the plate shows its library, so it is labelled only as the Royal Institution); the words build as said,
# "three kinds" boxed (Search Party, Serbian fans, 17:37: one phrase in a colour box). SRC-108 is limited to 2 beats an act:
# Y1 takes beats 69-70; beat 71 goes to Young's own lecture page (Y2)
RI_G = {"kind": "photo", **RI1809, "zoom": 1.14, "focus": [0.5, 0.42], "shade": {"side": "top", "amount": 0.78, "reach": 0.55}, "push": 0.02, "travel": [-14, 0]}
y1 = shot(B(69, 70), "Y1_three", "Y", "KineticLine", {"lines": [], "align": "left"}, "cut", uses=["VIS-020", "SRC-108"], shotType="FTA", groundClass="FTG", ground=RI_G)
YQ1 = spoken("each spot of your eye has", T(174.4))
YQ2 = [(w_, t_, w_ in ("three", "kinds")) for w_, t_ in spoken("just three kinds", YQ1[-1][1])]
YQ3 = spoken("of light-sensitive particle.", YQ2[-1][1])
yq = pquote(y1, [(130, 80, YQ1), (130, 200, YQ2), (130, 320, YQ3)], size=92)
for ln_ in yq["lines"]:
    for w_ in ln_["words"]:
        if w_.get("accent"):
            w_["markSec"] = round(word("three", T(176.0)) - y1["start"], 2)
credit(y1, "THE ROYAL INSTITUTION · LONDON · 1809", y1["start"] + 0.3, 1800, 990)
cue("SFX-026", word("three", T(176.0)), -25.0)

# ================================================================ Y2 · THE MAN (178.46-181.39): Young's own 1801 lecture, its title page; his name lit
# "He's the man who made that idea famous": the Bakerian Lecture's head, "By Thomas Young" lit (SRC-006 p. 12, the paper
# whose p. 21 holds the three-particle idea)
y2 = shot(B(71), "Y2_man", "Y", "PageStage", lambda r: {
    "srcId": "SRC-006", "file": SRC + "young1802_p12.jpg", "imgSize": [1400, 1823], "mode": "spotlight", "cols": [330, 1230], "width": 1920, "frames": [{"atSec": 0, "y": 430}],
    "highlights": [{"box": [455, 388, 195, 34], "atSec": r(word("man", T(179.0))) - 0.1}],
    "source": "", "fade": "none", "markColor": HIGHLIGHTER}, "cut", uses=["VIS-072", "SRC-006"])

# ================================================================ Z · THE KEY (181.39-186.67): Manchester today, where the fragments are (Forest)
z = shot(B(72, 73), "Z_key", "Z", "LayerStage", lambda r: {"worlds": [{"atSec": -1, **{k_: CATHEDRAL[k_] for k_ in ("srcId", "file", "size")}, "kind": "video", "clipStartSec": 12.0, "light": "none",
    "why": "same place: Manchester today, where Dalton's fragments wait to be read"}], "camera": {"pan": -40, "push": 0.02}, "startSec": -1},
    "cut", uses=["VIS-059", "MOT-016", "SRC-053"], themeId=FOREST, clean=True, groundClass="FTG")
credit(z, "MANCHESTER · TODAY")

# ================================================================ ZA · THE IRONY (186.67-194.95): the man himself, his print; one line at a time; the turn
ZA_G = {"kind": "photo", **YOUNG, "zoom": 1.6, "focus": [0.395, 0.314], "shade": {"side": "left", "amount": 0.82, "reach": 0.72}, "push": 0.02}
ZA_PROVE = word("prove", T(193.0)) - 0.3
za = shot(B(74, 75, 76), "ZA_irony", "ZA", "KineticLine", lambda r: {"place": {"x": 140, "y": 380, "w": 900, "size": 72, "gap": 40}, "lines": [
    {"text": YOUNG_LABEL, "atSec": r(T(187.1)), "untilSec": r(word("man", T(188.5))) - 0.15, "strike": {"atSec": r(T(187.1)) + 0.05, "sec": 0.3, "greyTo": "#BBA999"}}]},
    "cut", uses=["VIS-020"], shotType="PER", colors=CREAM_INK, ground=ZA_G)
ZA_MAN = word("man", T(188.5))
ZA_THE = T(192.01)  # "...is the man those fragments would prove wrong": the second panel on "the"
za1 = pquote(za, [(120, 360, [("his", ZA_MAN, True), ("idea", ZA_MAN, True)]), (120, 490, [("unlocks", ZA_MAN, True), ("them", ZA_MAN, True)])], size=112, until=ZA_THE - 0.6)
for ln_ in za1["lines"]:
    for w_ in ln_["words"]:
        w_["markSec"] = round(ZA_MAN - za["start"], 2)
za2 = pquote(za, [(120, 330, [("the man those", ZA_THE)]), (120, 460, [("fragments", ZA_THE)]), (120, 590, [("would", ZA_THE, True), ("prove", ZA_THE, True), ("wrong", ZA_THE, True)])], size=112, mark=SIGNAL)
za2["markInk"] = "#FFF6EA"
for w_ in za2["lines"][2]["words"]:
    if w_.get("accent"):
        w_["markSec"] = round(T(192.8) - za["start"], 2)
need(za, "SRC-100", "TXT-020")
ZA_HIT = word("wrong", T(193.5), end=True) + 0.15
za["hitSec"] = round(ZA_HIT - za["start"], 2)
cue("SFX-026", word("unlocks", T(189.5)), -25.0)
cue("SFX-005", ZA_HIT, -22.0)

# ================================================================ ZB · THE SCREEN (194.95-197.95): the real sub-pixels full frame; act 3 opens here (Forest, clean)
zb = shot(B(77), "ZB_screen", "ZB", "SwatchRows", {"columns": [], "rows": [], "startSec": -1},
          "rgb", uses=["VIS-017", "SRC-087"], themeId=FOREST, groundInTheme=True, clean=True, shotType="FTM", groundClass="FTG",
          ground={"kind": "photo", "srcId": "SRC-087", "file": SUBPX, "size": [2560, 2560], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.02})
credit(zb, "TODAY · A SCREEN, CLOSE UP", T(195.3))
cue("SFX-020", T(194.9), -24.0, file="public/sfx/kit/whoosh/low_whoosh_v2.wav")  # the closing hand-off's designed join (rgb)

# ---- colour gate (TOOLBOX 7c): real darks at the frame's edge on the pale pages and city footage; the overlay stays crisp above it
# Sam 6 Dec 2026 (one use per episode): the two returns inside act 2 name their purpose
h["callback"] = {"of": "F_wilson", "why": "Maxwell's letter is printed inside Wilson's own 1855 book; its title page shows whose book the letter is in"}
za["callback"] = {"of": "W_young", "why": "the irony line is about Young himself, the man whose idea unlocks the fragments; only his own portrait says who"}
EDGE = {"F_wilson": 0.72, "Y2_man": 0.72, "ZA_irony": 0.6, "X_note": 0.6}
for x in shots:
    if x["id"] in EDGE:
        x["edge"] = EDGE[x["id"]]

# ---- joins (motion study 3 Dec 2026, CHANNEL_GRAMMAR "Joins and motion"; Sam: "Follow the channels"): a hard cut by
# default; a designed transition only on an act turn, marked "turn"; 3 kinds (cut, block, rgb)
TURNS = {"A_shelf": "cut", "M_wreck": "block", "ZB_screen": "rgb"}
for x in shots:
    x["transitionIn"] = TURNS.get(x["id"], "cut")
    if x["id"] in TURNS:
        x["turn"] = True
    trn = TRN[x["transitionIn"]]
    for t_id in list(TRN.values()):
        if t_id in x["assets"] and t_id != trn and t_id != "TRN-001":
            x["assets"].remove(t_id)
    need(x, trn)
    if x["transitionIn"] == "cut":
        x.pop("transition", None)
# camera travel you can see (rule 3): slow pans on held photo grounds, <= 2% of the width a second
TRAVEL = {"W_young": [-12, 0]}
for x in shots:
    if x["id"] in TRAVEL:
        x["ground"]["travel"] = TRAVEL[x["id"]]
for x in shots:
    for mk_ in (x.get("overlay") or {}).get("marks", []):
        if mk_["kind"] == "ring":
            mk_["pop"] = 4
        elif mk_["kind"] == "path" and x["end"] - x["start"] - 0.35 - mk_["atSec"] >= 2.3:
            mk_["drawSec"] = 2.0

# ---- the reasons for every shot-type / ground-class override (grammar.py; the Designer checks each on the still)
WHY = {
    "Z_key": ("groundClassWhy", "the LayerStage world is SRC-053's own footage of Manchester today, full frame (Search Party, Olympics, 8:02)"),
    "H_letter": ("shotTypeWhy", "Wilson's 1855 book, its pages on the cream sheet, Maxwell's name lit (Vox, History Can't Hide, 0:02: the document on paper)"),
    "I_top": ("shotTypeWhy", "Maxwell's colour top as a working mechanism on the 1855 sheet beside his own plate: discs, shares, spin, the mix held (Howtown, Horses' toes, 6:20 on paper)"),
    "C_raids": ("shotTypeWhy", "the words 'wartime air raids' set large over the drawn plate (Howtown, Brain rot, 0:30); the plate is drawn and counts in the drawn share"),
    "M_wreck": ("shotTypeWhy", "the clean night map of Sweden carries the place (a ring near Linköping) before the 1875 photo comes up big over the darkened map (PolyMatter, College, 1:08)"),
    "N_holmgren": ("shotTypeWhy", "the claim as who-where on the same night map: Holmgren's badge at Uppsala, a dashed line to Lagerlunda (Search Party, Olympics, 0:40)"),
    "S_rail": ("shotTypeWhy", "Manchester today from the air, where the fragments still sit: the place itself full frame (Search Party, Olympics, 8:02)"),
    "P_2012": ("shotTypeWhy", "the 2012 paper's words set large on the near-black panel, 'alone' marked (Search Party, Serbian fans, 17:37)"),
    "U_genes": ("shotTypeWhy", "one diagram held and built a piece per sentence (the chromosomes, genes lit) over a scientist at work today, darkened: a mechanism drawn over its own footage"),
    "W_young": ("shotTypeWhy", "the man himself, his 1840 print full frame (Phil Edwards, 90s, 8:54-8:58: a period picture of one person)"),
    "D_record": ("shotTypeWhy", "today's clean map pushed in to city scale on Manchester, ringed, one bold label: B's map returning closer when the story comes back to the place (Search Party, Olympics, 0:38 and 8:06; Johnny Harris, Switzerland, 11:06 push-in)"),
    "Y1_three": ("shotTypeWhy", "Rowlandson & Pugin's 1809 print of the Royal Institution full frame, Young's idea set over its ceiling (Phil Edwards, 90s, 8:54: a period picture full frame; Search Party, Olympics, 0:32: archive full frame)"),
    "ZA_irony": ("shotTypeWhy", "the man himself full frame, his 1840 print, the struck guess beside him (Phil Edwards, 90s, 8:54)"),
    "ZB_screen": ("shotTypeWhy", "today's screen, its real sub-pixels full frame (a photo of the thing itself, as modern footage: PolyMatter, New Car, 0:46)"),
}
WHY["Q_stakes"] = ("shotTypeWhy", "present-day footage full frame (a cab's view down the line) with one two-line caption, the phrase marked (Vox, History Can't Hide, 1:08); KineticLine only carries the words")
WHY["H_warning"] = ("shotTypeWhy", "present-day footage of a railway signal full frame, one TODAY line (PolyMatter, New Car, 0:46: one long held clip); LayerStage only carries the clip")
WHY2 = {"H_warning": ("groundClassWhy", "the LayerStage world is SRC-116's own footage, full frame (as Z)"),
        "ZB_screen": ("groundClassWhy", "SRC-087 is the shot's own photo of a screen, full frame: the picture itself, as footage (FTG covers footage and photo)"),
        "Y1_three": ("groundClassWhy", "SRC-108 is the shot's own archival picture (the 1809 print) full frame, as archive runs full frame (CHANNEL_GRAMMAR archival: own footage/photo full frame 61%; Phil Edwards, 90s, 15:57)")}
for x in shots:
    if x["id"] in WHY:
        x[WHY[x["id"]][0]] = WHY[x["id"]][1]
    if x["id"] in WHY2:
        x[WHY2[x["id"]][0]] = WHY2[x["id"]][1]
# ---- checks: contiguous shots
for i, x in enumerate(shots):
    if i:
        assert abs(x["start"] - shots[i - 1]["end"]) < 1e-6, x["id"]
assert abs(shots[-1]["end"] - ACT_END) < 1e-6 and sum(len(x["beats"]) for x in shots) == len(ROWS)

# ---- sounds (act 1's rules: pops never twice on one frame, the three variants rotate)
POP = "public/sfx/kit/tactile/soft_pop_v{}.wav"
audio, last = [], []
for sid, at, db, ex in sorted(cues, key=lambda c_: c_[1]):
    if sid == "SFX-026" and any(a_["id"] == "SFX-026" and abs(a_["atSec"] - at) < 2.6 for a_ in audio):
        continue  # hold pass (SOUND.md: 10-15 effects a minute): one soft pop per build, at least 2.6 s apart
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
         {"dip": [T(32.2), T(38.9)], "db": -6, "why": "Wilson's subtitle read as a quote"},
         {"dip": [T(68.9), T(79.0)], "db": -6, "why": "Maxwell's letter, read word for word (the comic peak needs the room)"},
         {"dip": [T(87.0), T(90.2)], "db": -10, "why": "'Nine people are killed': near silence"},
         {"dip": [T(107.9), T(111.0)], "db": -6, "why": "the 2012 quote"},
         {"dip": [T(166.6), T(172.6)], "db": -8, "why": "Young's note, then 'Here's the part that gets me' on stillness (the held page, X)"},
         {"id": "MUS-011", "at": T(21.13), "shots": "D->E block", "note": "bed filter sweep"},
         {"id": "MUS-011", "at": T(79.10), "shots": "L->M block", "note": "bed filter sweep; the bed thins into M"}]

act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-act02", "themeId": ROSE,
       "lift": {"id": "LOK-038", "mode": "warm on Rose Clay, full on plates, soft on Forest (Gate 3, toolkit/media/lift_finish.sh)"},
       "note": "Act 2 of WCL-E02 'Where Colour Lives' episode 2. Gate 1 approved by Sam 3 Dec 2026. Built by episodes_src/WCL-E02/gate2_act2/make_act2.py from act2_rows.json + director/ep02-act02_plan.md + the on-screen fact-check. Narration 02_shelf.mp3 (take v3, 197.98 s); NAR-009 registered 3 Dec 2026.",
       "voice": {"id": "NAR-011", "file": "public/episodes/wcl-e02/02_shelf_v2.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2), "fadeOutSec": 0.03,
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
