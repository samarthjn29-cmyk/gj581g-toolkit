"""The six-channel kit (first-attempt system, WORKFLOW_GUARDS "First-attempt quality" items 1-2; Sam approved "Yes, all
three", 3 Dec 2026). One tested recipe per CHANNEL_GRAMMAR shot type, each built to a named channel reference frame, with
defaults that ARE the grammar: no running head, no stamps / boxed chips / source tags by default, words plain on the
picture at reading size (cap height >= 2.0% of the frame: 40 px headline serif and up; one 24 px mono credit line),
pictures full frame, cards >= 26% of the frame, plain quotes with one marked phrase, hard-cut joins.
Lifted from WCL-E02 act 2's approved generator (gate2_act2/make_act2.py, Gate 3 approved 4 Dec 2026), so a builder
assembles an act from recipes instead of improvising devices per shot.

Usage (in an act generator):
    from six_channel_kit import Act
    A = Act(rows_json, words_json, prefix="E02-A1")
    a = A.photo_full(A.B(1, 2), "A_lab", src, ...)   # place / modern photo, full frame (Search Party, Olympics, 8:02)
    A.say(a, "1995", t, x, y, size=120)
    A.write(out_json, header)

Every recipe returns the shot dict, so act-specific props can still be set on it. Recipes never add text on top by
themselves; the builder adds at most 2 things per shot (maps / data 4), most shots 0-1 (overlay-check)."""
import json, math

SRC = "public/assets/sources/"
TEX = "public/assets/textures/texturelabs/"
CREAM, INKD, SAFFRON, SIGNAL = "#F4EBDC", "#1E1712", "#F2B233", "#E3241B"
HIGHLIGHTER = "rgba(255,210,0,0.62)"  # Vox's highlighter yellow on real pages
PAPER_TEX_L = {"file": TEX + "Texturelabs_Paper_373M.jpg", "strength": 0.22, "blend": "overlay"}
ROSE, FOREST = "LOK-036", "LOK-037"
KEEP = ["LOK-010", "MOT-013"]
TRN = {"cut": "TRN-001", "dissolve": "TRN-030", "match": "TRN-015", "block": "TRN-012", "rgb": "TRN-027", "band": "TRN-011",
       "push": "TRN-006", "lens": "TRN-017", "slide": "TRN-007", "leak": "TRN-024", "tear": "TRN-026", "flood": "TRN-021", "dive": "TRN-022"}

# ---- grounds the grammar attests (CHANNEL_GRAMMAR section 1)
INK_PANEL = lambda at, **kw: {"kind": "paper", "tone": "dark", "stock": "ink", "light": {"at": at, "size": 1100, "strength": 0.2}, "grain": 0.05, "falloff": "rgba(0,0,0,0.6)", **kw}  # BLK: words on near-black (Search Party, Serbian fans, 17:37)
INK_HELD = lambda at=(1000, 440): {"kind": "paper", "tone": "dark", "stock": "ink", "light": {"at": list(at), "size": 1300, "strength": 0.35}, "grain": 0.07, "falloff": "rgba(0,0,0,0.6)", "tex": PAPER_TEX_L, "grid": {"step": 24, "opacity": 0.2, "major": 5}}
CREAM_SHEET = {"kind": "paper", "tone": "dark", "stock": "cream", "tex": PAPER_TEX_L, "light": {"at": [960, 500], "size": 1250, "strength": 0.3}, "grain": 0.05, "falloff": "rgba(60,38,20,0.7)"}
FOREST_CARD = lambda at: {"kind": "paper", "tone": "dark", "tex": "theme", "light": {"at": list(at), "size": 1000, "strength": 0.13}}

# ---- clean base maps (SRC-110 Natural Earth; Sam, 3 Dec 2026: "Clean base maps")
NE = {"srcId": "SRC-110", "file": "public/assets/maps/naturalearth/ne_10m_land.geojson"}
RAD = math.pi / 180
mercY = lambda lat: math.log(math.tan(math.pi / 4 + lat * RAD / 2))
RELIEF = {"blur": 26, "grain": 0.5, "freq": 0.0038, "octaves": 5, "height": 24, "soften": 2.4, "azimuth": 225, "elevation": 50, "seed": 11, "shelfWidth": 30}
GB = {"bbox": [-16, 47, 10, 62], "k": 6000, "land": "#B98B73", "sea": "#1E3A44", "coast": "#F1E2D0", "coastWidth": 1.2, "lake": "#1E3A44", "relief": {**RELIEF, "shelf": "#3F6E78"}}
LL = {"manchester": (-2.244, 53.481), "london": (-0.128, 51.507), "cambridge": (0.119, 52.205), "edinburgh": (-3.188, 55.953)}
def base_size(b): return [round(b["k"] * (b["bbox"][2] - b["bbox"][0]) * RAD), round(b["k"] * (mercY(b["bbox"][3]) - mercY(b["bbox"][1])))]
def proj(b, lon, lat): return [round(b["k"] * (lon - b["bbox"][0]) * RAD, 1), round(b["k"] * (mercY(b["bbox"][3]) - mercY(lat)), 1)]
P = lambda b, k: proj(b, *LL[k])
def tm_xy(cam, pt, frac=0.5):
    """screen px of map point `pt` under a TravellingMap camera {center, zoom} (2% creep over the shot)"""
    z = cam["zoom"] * (1 + 0.02 * frac)
    return [round(960 + (pt[0] - cam["center"][0]) * z), round(540 + (pt[1] - cam["center"][1]) * z)]


def _limits(sid, push=0.0, stage_zoom=None):
    """the gate2-qa limits, enforced when the shot is made (WCL-E02 act 3 Gate 2, 6 Dec 2026: push 0.05 and a LayerStage
    zoom of 1.8 were found only by a 6-minute still run): calm push <= 0.03, LayerStage world zoom <= 1.5"""
    assert push <= 0.03, f"{sid}: push {push} > 0.03 (calm push, CHANNEL_GRAMMAR motion)"
    assert stage_zoom is None or stage_zoom <= 1.5, f"{sid}: LayerStage zoom {stage_zoom} > 1.5"


class Act:
    def __init__(self, rows, words, prefix, beats_total=None):
        self.ROWS = {r[0]: r for r in rows}
        self.BEAT = {k: (float(r[2]), float(r[3])) for k, r in self.ROWS.items()}
        self.prefix = prefix
        self.WORDS = [(t.strip(".,;?!\"'“”…").lower(), x, y) for t, x, y in words]
        self.shots, self.cues = [], []
        self.cursor = 0.0
        self.reserved = {}  # component -> uses still to come in explicit shots later in the act (counted against the cap)  # word() searches from the latest shot's start unless `after` is given

    def B(self, *n):
        if getattr(self, "remap", None):
            return self._b_remap(n)
        return [f"{self.prefix}-{k:02d}" for k in n]

    def retake(self, old_rows, T):
        """Sam re-recorded the narration (6 Dec 2026): the generator keeps its old beat numbers and word-search hints;
        B() maps an old beat span through T (old take s -> new take s) to the new beats whose start lies inside it,
        each boundary snapped to the nearest new beat boundary; word(w, after) maps `after` through T."""
        self.remap = ({r[0]: (float(r[2]), float(r[3])) for r in old_rows}, T)
        self._bounds = sorted({v[0] for v in self.BEAT.values()} | {v[1] for v in self.BEAT.values()})

    def _b_remap(self, n):
        old, T = self.remap
        s0, e0 = old[f"{self.prefix}-{n[0]:02d}"][0], old[f"{self.prefix}-{n[-1]:02d}"][1]
        snap = lambda t: min(self._bounds, key=lambda b: abs(b - t))
        s1, e1 = snap(T(s0)), snap(T(e0))
        ids = sorted((k for k, (a, b) in self.BEAT.items() if s1 - 1e-6 <= a < e1 - 1e-6), key=lambda k: self.BEAT[k][0])
        assert ids, f"old beats {n} ({s0}-{e0}) map to no new beat ({s1}-{e1}); merge this shot with a neighbour"
        return ids

    def word(self, w, after=None, end=False):
        if after is None:
            after = max(0.0, self.cursor - 0.5)
        for t, x, y in self.WORDS:
            if t == w.lower() and x >= after - 1e-6:
                return round(y if end else x, 2)
        raise KeyError(f"{w} after {after}")

    # ------------------------------------------------------------------ the core shot
    def shot(self, beats, sid, component, props, uses=(), transitionIn="cut", **kw):
        s, e = self.BEAT[beats[0]][0], self.BEAT[beats[-1]][1]
        self.cursor = s
        r = lambda x: round(x - s, 2)
        assets = []
        for x in [TRN[transitionIn]] + (["TRN-001"] if len(beats) > 1 else []) + KEEP + list(uses):
            if x not in assets:
                assets.append(x)
        d = {"id": sid, "beats": beats, "start": s, "end": e, "component": component, "assets": assets,
             "props": props(r) if callable(props) else props, "beatTimes": [[b, self.BEAT[b][0], self.BEAT[b][1]] for b in beats],
             "transitionIn": transitionIn}
        for k, v in kw.items():
            d[k] = v(r) if callable(v) else v
        # TOOLBOX hard rule 7 (Sam, 4 Dec 2026): a repeat names the shot it returns to and the purpose only this asset serves
        if "callback" in d:
            cb = d["callback"]
            assert isinstance(cb, dict) and cb.get("of") and len(cb.get("why", "")) >= 25, f"{sid}: callback needs {{of, why}} (why >= 25 chars); stock never repeats"
        if d.get("themeId"):
            self.need(d, d["themeId"])
        if "ground" in d:
            g_ = d["ground"]
            gid = {"blur": "LOK-028", "paper": "LOK-027", "collage": "VIS-050", "map": "MAP-011", "photo": "VIS-016", "footage": "VIS-016"}.get(g_["kind"], "VIS-078")
            self.need(d, *[x for x in [gid, g_.get("srcId"), (g_.get("source") or {}).get("srcId")] + [it["srcId"] for it in g_.get("items", [])] + (["TEX-009"] if isinstance(g_.get("tex"), dict) else []) if x])
        self.shots.append(d)
        return d

    @staticmethod
    def need(d, *xs):
        for x in xs:
            if x not in d["assets"]:
                d["assets"].append(x)

    @staticmethod
    def ov(d):
        return d.setdefault("overlay", {})

    def cue(self, sid, at, db, **extra):
        if "dur" in extra:
            extra["endSec"] = round(at + extra.pop("dur"), 2)
        self.cues.append((sid, round(at, 2), db, extra))

    # ------------------------------------------------------------------ what sits on top (CHANNEL_GRAMMAR "What sits on top")
    def _label(self, d, text, at, x, y, spec):
        s = d["start"]
        assert d["start"] - 6 <= at <= d["end"], f"{d['id']}: '{text}' at {at} outside the shot"
        out = {"text": text, "atSec": round(at - s, 2), "x": x, "y": y, **spec}
        if "untilSec" in out:
            out["untilSec"] = round(out["untilSec"] - s, 2)
            # Gate 3 7 Dec 2026 (act 3 M "Pure yellow light" ended before it began; Q2 "Long waves" up 0.38 s): a label holds >= 1.0 s
            assert out["untilSec"] - out["atSec"] >= 1.0, f"{d['id']}: '{text}' is on screen {out['untilSec'] - out['atSec']:.2f} s (atSec {out['atSec']}, untilSec {out['untilSec']}); a label needs 1.0 s to read"
        self.ov(d).setdefault("labels", []).append(out)
        self.need(d, "TXT-010")

    def say(self, d, text, at, x, y, size=60, until=None, ink=CREAM, align="left", halo=True, **o):
        """words plain on the picture (headline serif, >= 40 px; a soft halo keeps them 4.5:1). One thing on top."""
        assert size >= 40, f"{d['id']}: '{text}' {size} px is under reading size (2.0% caps)"
        calm = o.pop("calm", False)  # plain words with no halo only where the picture behind them is calm (graph paper, a clear wall):
        assert halo or calm or not o.get("plain", True), f"{d['id']}: '{text}' plain with halo=False needs calm=True (a clear area behind it) or a chip (plain=False); WCL-E02 act 3 S_numbers was lost in lithograph lines"
        spec = {"size": size, "plain": True, "face": "headline", "ink": ink, "align": align, **({"halo": True} if halo else {}), **o}
        if until is not None:
            spec["untilSec"] = until
        self._label(d, text, at, x, y, spec)

    # ---- the channels' fixed devices (Sam, 6 Dec 2026, gap study: "Names, dates, maps") -------------------------
    # CHANNEL_GRAMMAR person row: "a name in a slash chip or pill at the lower left"; place/date: "a date stamp, a big
    # place name". One look per kind, used every time that kind of information appears (devices-check in preflight).
    def name_chip(self, d, name, role=None, at=None, until=None, x=120, y=880, look="modern"):
        """a person's name (and one role/date line) in a pill at the lower left: every named person on screen"""
        spec = {"size": 46, "plain": False, "look": look, "device": "name", **({"lines": [role]} if role else {})}
        if until is not None:
            spec["untilSec"] = until
        self._label(d, name, at if at is not None else d["start"] + 0.3, x, y, spec)

    def date_stamp(self, d, text, at=None, until=None, x=120, y=96, look="modern", size=30):
        """a date / place stamp (e.g. "MANCHESTER · 1844") in a small chip at the top left: every era or place change"""
        spec = {"size": size, "plain": False, "look": look, "device": "date"}
        if until is not None:
            spec["untilSec"] = until
        self._label(d, text.upper(), at if at is not None else d["start"] + 0.2, x, y, spec)

    def credit(self, d, text, at=None, x=1800, y=950, until=None, align="right", ink=CREAM, size=24):
        """the shot's one plain credit / honesty line (mono 24 px): TODAY, ILLUSTRATION, SIMULATION, a source-date"""
        spec = {"size": size, "plain": True, "ink": ink, "align": align}
        if until is not None:
            spec["untilSec"] = until
        self._label(d, text, d["start"] + 0.3 if at is None else at, x, y, spec)

    def pquote(self, d, lines, src=None, src_xy=(150, 900), size=80, ink=CREAM, mark=SAFFRON, until=None):
        """a quote in large clean type, one phrase marked (word tuples with a third True); its source one plain line"""
        s = d["start"]
        last = max(w[1] for _, _, ws in lines for w in ws)
        q = {"plain": True, "ink": ink, "mark": mark, "size": size, "sourceSize": 26,
             "lines": [{"x": x, "y": y, "words": [{"text": w[0], "atSec": round(w[1] - s, 2), **({"accent": True} if len(w) > 2 and w[2] else {})} for w in ws]} for x, y, ws in lines]}
        if src:
            q["source"] = {"text": src, "atSec": round(min(last, lines[0][2][0][1] + 1.2) - s + 0.3, 2), "x": src_xy[0], "y": src_xy[1]}
        if until is not None:
            q["untilSec"] = round(until - s, 2)
        self.ov(d).setdefault("quotes", []).append(q)
        self.need(d, "TXT-025")
        return q

    def mark(self, sh, kind, at, at_sec, **kw):
        self.ov(sh).setdefault("marks", []).append({"kind": kind, "at": at, "atSec": round(at_sec - sh["start"], 2), **kw})

    def pen(self, sh, kind, at, at_sec, **kw):
        self.mark(sh, kind, at, at_sec, pen=True, **kw)

    # ------------------------------------------------------------------ recipes, one per grammar shot type
    CARRIERS = [("KeywordPanel", {"panel": {"chips": []}}, ["TXT-024"]), ("CutoutRig", {"finish": "paper", "objects": []}, ["VIS-034"]),
                ("SwatchRows", {"columns": [], "rows": [], "startSec": -1}, ["VIS-017"]),
                ("KineticLine", {"lines": [], "align": "left"}, ["VIS-020"])]
    # (ObjectEntrance is not a carrier: it throws on 0 objects, 4 Dec 2026)
    MAX_PER_COMPONENT = 3  # TOOLBOX hard rule 7 / repeat-check: no component more than 3 times an act, never twice in a row

    def _carrier(self, avoid=()):
        """the component that carries a full-frame ground with words over it. These four draw nothing of their own when
        empty, so the kit rotates them: never the previous shot's component, never more than 3 times an act (repeat-check)"""
        prev = self.shots[-1]["component"] if self.shots else None
        used = {}
        for x in self.shots:
            used[x["component"]] = used.get(x["component"], 0) + 1
        for name, props, ids in sorted(self.CARRIERS, key=lambda c: used.get(c[0], 0)):
            if name != prev and name not in avoid and used.get(name, 0) + self.reserved.get(name, 0) < self.MAX_PER_COMPONENT:
                return name, json.loads(json.dumps(props)), list(ids)
        raise AssertionError("no carrier left: merge shots or use a component that draws its own picture (FootagePlate, LayerStage)")

    def footage_plate(self, beats, sid, src, file, kind="video", size=(1920, 1080), clip_start=0.0, rate=1.0, zoom=1.0, focus=0.5, focus_x=0.5, crop=None, push=0.02, uses=(), theme=FOREST, **kw):
        """FootagePlate draws its own clip or photo full frame (modern footage: Search Party, Serbian fans, 0:08)"""
        _limits(sid, push=push)
        p = {"srcId": src, "file": file, "kind": kind, "size": list(size), "push": push, "warmth": [0, 0], "startSec": -1}
        if kind == "video":
            p.update({"clipStartSec": clip_start, **({"playbackRate": rate} if rate != 1.0 else {}), **({"zoom": zoom, "focus": focus, "focusX": focus_x} if zoom != 1.0 else {})})
        elif crop:
            p["crop"] = list(crop)
        return self.shot(beats, sid, "FootagePlate", p, uses=["VIS-016", src] + list(uses), **({"themeId": theme, "groundInTheme": True} if theme else {}), clean=True, **kw)

    def photo_stage(self, beats, sid, src, file, size, why, zoom=1.15, focus=(0.5, 0.5), pan=0, push=0.02, uses=(), theme=None, **kw):
        """LayerStage draws one real picture full frame with a slow camera (a person's own print: Phil Edwards, 90s, 8:54)"""
        _limits(sid, push=push, stage_zoom=zoom)
        p = {"worlds": [{"atSec": -1, "srcId": src, "file": file, "size": list(size), "kind": "image", "zoom": zoom, "focus": list(focus), "light": "none", "why": why}],
             "camera": {"pan": pan, "push": push}, "startSec": -1}
        g = {"kind": "photo", "srcId": src, "file": file, "size": list(size), "zoom": zoom, "focus": list(focus), "push": 0.02}  # the same picture under it (act 2 W_young): the ground the checks read
        return self.shot(beats, sid, "LayerStage", p, uses=["VIS-059", "MOT-016", src] + list(uses), clean=True, ground=g, **({"themeId": theme, "groundInTheme": True} if theme else {}), **kw)

    def photo_full(self, beats, sid, src, file, size, shotType, why, zoom=1.0, focus=(0.5, 0.5), push=0.02, travel=None, uses=(), theme=None, ground_class="FTG", **kw):
        """a real photo full frame, nothing on it by default. shotType PLC (place, Search Party Olympics 8:02), PER (a
        person's own picture, Phil Edwards 90s 8:54), FTM (a modern photo of the thing, PolyMatter New Car 0:46), FTA
        (archive full frame, Phil Edwards 90s 15:57), OBJ (an object on its real tabletop, Phil Edwards Street View 0:04)"""
        _limits(sid, push=push)
        g = {"kind": "photo", "srcId": src, "file": file, "size": size, "zoom": zoom, "focus": list(focus), "push": push}
        if travel:
            g["travel"] = travel
        comp, props, ids = self._carrier()
        return self.shot(beats, sid, comp, props, uses=ids + [src] + list(uses), clean=True,
                         shotType=shotType, shotTypeWhy=why, groundClass=ground_class, groundClassWhy=kw.pop("groundClassWhy", "the shot's own real picture, full frame"),
                         ground=g, **({"themeId": theme, "groundInTheme": True} if theme else {}), **kw)

    def footage_full(self, beats, sid, src, file, clip_start=0.0, rate=1.0, zoom=1.0, focus=(0.5, 0.5), shade=None, push=0.02, uses=(), theme=FOREST, shotType="FTM", why="present-day footage full frame (Search Party, Serbian fans, 0:08; PolyMatter, New Car, 0:46)", **kw):
        """present-day footage full frame (FTM: 26% pooled, band 11-41). Words, when needed, plain over it."""
        _limits(sid, push=push)
        g = {"kind": "footage", "srcId": src, "file": file, "size": [1920, 1080], "clipStartSec": clip_start, "push": push}
        if rate != 1.0:
            g["playbackRate"] = rate
        if zoom != 1.0:
            g["zoom"], g["focus"] = zoom, list(focus)
        if shade:
            g["shade"] = shade
        comp, props, ids = self._carrier()
        return self.shot(beats, sid, comp, props, uses=ids + [src] + list(uses), clean=True,
                         shotType=shotType, shotTypeWhy=why, groundClass=kw.pop("groundClass", "FTG"),
                         groundClassWhy=kw.pop("groundClassWhy", "the shot's own footage, full frame"),   # a made graphic plate may name its own ground (7 Dec 2026)
                         ground=g, themeId=theme, groundInTheme=True, **kw)

    def words_on_black(self, beats, sid, at=(820, 420), uses=(), shotType="TXT", why="words set large on a near-black panel, one phrase marked (Search Party, Serbian fans, 17:37)", **kw):
        """quote / text on a near-black panel (TXT: black 60% of the channels' text frames)"""
        comp, props, ids = self._carrier()
        return self.shot(beats, sid, comp, props, uses=ids + list(uses), shotType=shotType, shotTypeWhy=why,
                         ground=kw.pop("ground", INK_PANEL(list(at))), **kw)

    def page_full(self, beats, sid, src, file, img_size, cols, frames, highlights=(), spot=None, uses=(), ground=None, **kw):
        """a document whose page fills the frame, pushed in to the spoken line, one phrase marked (Howtown, Brain rot,
        1:14; Vox, History Can't Hide, 3:06). cols [x0, x1] of page px fill 1920 px; frames [(atSec, page y)]."""
        props = lambda r: {"srcId": src, "file": file, "imgSize": img_size, "mode": "spotlight" if spot else "pan", "cols": list(cols), "width": 1920,
                           "frames": [{"atSec": r(t) if t > 0 else 0, "y": y} for t, y in frames],
                           **({"spot": {"box": spot[0], "atSec": r(spot[1]), "dim": spot[2] if len(spot) > 2 else 0.45}} if spot else {}),
                           "fade": "none", "markColor": HIGHLIGHTER,
                           "highlights": [{"box": b, "atSec": r(t)} for b, t in highlights], "source": ""}
        return self.shot(beats, sid, "PageStage", props, uses=["VIS-072", src] + list(uses), **{"shotType": "DOC", **kw}, **({"ground": ground} if ground else {}))

    def map_shot(self, beats, sid, cams, pins=(), routes=(), base=GB, uses=(), sheet=None, **kw):
        """a place on the clean base map: pins pop, a line draws, one bold label per beat (Search Party, Olympics,
        0:40; Johnny Harris, Switzerland, 11:06). cams: [{atSec (act s), center, zoom, sec}]"""
        s = self.BEAT[beats[0]][0]
        cams2 = [{**c, "atSec": round(c["atSec"] - s, 2) if c["atSec"] > 0 else c["atSec"]} for c in cams]
        pins2 = [{**p, "atSec": round(p["atSec"] - s, 2)} for p in pins]
        for p in pins2:
            if "untilSec" in p:
                p["untilSec"] = round(p["untilSec"] - s, 2)
        routes2 = [{**r_, "atSec": round(r_["atSec"] - s, 2)} for r_ in routes]
        props = {**NE, "size": base_size(base), "base": base, "startSec": -0.6, "cams": cams2, "pins": pins2, "routes": routes2, "lag": 0.25}
        if kw.pop("satellite", False):  # Sam 6 Dec 2026 (gap study, "Names, dates, maps"): NASA Blue Marble reprojected onto the GB base's space
            assert base is GB or base.get("bbox") == GB["bbox"], "the satellite ground is cut for the GB base only"
            props.pop("base"); props.update({"srcId": "SRC-050", "file": "public/assets/maps/gb_bluemarble_mercator_k6000_x2.jpg"})
            uses = ["SRC-050"] + [u for u in uses if u != "SRC-110"]
            sat = True
        else:
            sat = False
        if sheet:
            props["sheet"] = sheet
        d = self.shot(beats, sid, "TravellingMap", props, uses=["MAP-012"] + ([] if sat else ["SRC-110"]) + list(uses), **kw)
        if sat and d["end"] - d["start"] > 3:
            self.credit(d, "SATELLITE COMPOSITE")
        return d

    @staticmethod
    def flat(at, text, at_sec, px=64, ink=CREAM, until=None):
        p_ = {"at": at, "label": text, "atSec": at_sec, "flat": True, "flatPx": px, "flatInk": ink, "flatFont": "headline", "flatHalo": True}
        if until is not None:
            p_["untilSec"] = until
        return p_

    def objects_on_black(self, beats, sid, objects, uses=(), ground=None, hold=None, **kw):
        """objects big in windows / under light on black (Howtown, Horses' toes, 11:42; Phil Edwards, 90s, 8:34)"""
        p = {"startSec": -1, "objects": objects}
        if hold:
            p["hold"] = hold
        return self.shot(beats, sid, "ObjectEntrance", p, uses=["VIS-058", "MOT-015"] + list(uses), ground=ground or INK_HELD(), **kw)

    # ------------------------------------------------------------------ assemble
    def finish(self, turns, total_beats, act_end, fix_marks=True):
        for x in self.shots:
            if x["id"] in turns:
                x["transitionIn"] = turns[x["id"]][0]
                if turns[x["id"]][1]:
                    x["turn"] = True
                if len(turns[x["id"]]) > 2:
                    x["transition"] = turns[x["id"]][2]
            trn = TRN[x["transitionIn"]]
            for t_id in list(TRN.values()):
                if t_id in x["assets"] and t_id != trn and t_id != "TRN-001":
                    x["assets"].remove(t_id)
            self.need(x, trn)
        for i, x in enumerate(self.shots):
            if i:
                assert abs(x["start"] - self.shots[i - 1]["end"]) < 1e-6, ("gap/overlap", x["id"])
        assert abs(self.shots[-1]["end"] - act_end) < 1e-6 and sum(len(x["beats"]) for x in self.shots) == total_beats, (self.shots[-1]["end"], sum(len(x["beats"]) for x in self.shots))
        for x in self.shots:
            for mk_ in (x.get("overlay") or {}).get("marks", []):
                if mk_["kind"] == "ring":
                    mk_.setdefault("pop", 4)
                mk_.setdefault("offSec", round(x["end"] - x["start"] - 0.35, 2))
            for o in (x.get("props") or {}).get("objects", []):
                for mk_ in o.get("marks", []):
                    mk_.setdefault("offSec", round(x["end"] - x["start"] - 0.35, 2))
        self._handover()

    def _handover(self, exit_sec=0.5, gap=0.05, min_read=1.0):
        """Sam, 6 Dec 2026 ("the characters clash with each other ... Make sure this doesn't happen again"): a text that
        lands where an earlier text sits waits until that one has fully un-wiped. The earlier text's untilSec is pulled to
        (later atSec - exit - gap); if that leaves it under min_read on screen, the build stops so the layout is changed.
        Same estimate as library/scripts/text-clash-check.py (run in preflight)."""
        import importlib.util, os
        spec = importlib.util.spec_from_file_location("tcc", os.path.join(os.path.dirname(__file__), "../../library/scripts/text_clash.py"))
        tcc = importlib.util.module_from_spec(spec); spec.loader.exec_module(tcc)
        for x in self.shots:
            for _ in range(6):
                pairs = tcc.clashes(x, exit_sec)
                if not pairs:
                    break
                for a_, b_ in pairs:
                    first, later = (a_, b_) if a_["at"] <= b_["at"] else (b_, a_)
                    new_until = round(later["at"] - exit_sec - gap, 2)
                    assert new_until - first["at"] >= min_read, f"{x['id']}: '{first['name']}' would be on screen under {min_read} s before '{later['name']}' lands on its spot; move one of them"
                    first["owner"]["untilSec"] = min(first["owner"].get("untilSec", 1e9), new_until)

    def audio(self):
        POP = "public/sfx/kit/tactile/soft_pop_v{}.wav"
        out, last = [], []
        for sid, at, db, ex in sorted(self.cues, key=lambda c_: c_[1]):
            if sid == "SFX-026" and any(a_["id"] == "SFX-026" and abs(a_["atSec"] - at) < 2.6 for a_ in out):
                continue  # SOUND.md: one soft pop per build, at least 2.6 s apart
            c_ = {"id": sid, "atSec": at, "volumeDb": db}
            if sid == "SFX-026":
                vn = next(n_ for n_ in (1, 2, 3) if n_ not in last[-2:])
                last.append(vn)
                c_["file"] = POP.format(vn)
            c_.update(ex)
            out.append(c_)
        for c_ in out:
            for x in self.shots:
                if x["start"] - 0.2 <= c_["atSec"] < x["end"]:
                    self.need(x, c_["id"])
                    break
        return out
