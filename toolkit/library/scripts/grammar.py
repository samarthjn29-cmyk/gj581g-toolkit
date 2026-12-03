"""Shared classifier for the channel-grammar checks (ground-mix-check.py, shot-mix-check.py).
Maps each shot of an act JSON to the shot type and ground class used in rules/CHANNEL_GRAMMAR.md, where the six
channels were measured frame by frame (3 Dec 2026). Bands live in scripts/data/channel_grammar_bands.json.

A beat may name its own class: "shotType": "DOC" and/or "groundClass": "PAGE" (beat-routing.md); otherwise the
component and ground spec decide, as below.

Ground claims are verified (alignment audit, 3 Dec 2026; the red-team acts in ALIGNMENT_AUDIT_2026-12-03.md passed by
naming a picture they did not have): a ground counts as a PICTURE class (map, satellite, footage, photo, blur, collage,
art) only when it points at a registered, Active real source (registry folder 11_Sources or 9_Maps), the file named is one
of that source's registered files, the file is not a texture, and, when the file is on disk, the picture is not a flat
image. A collage counts as a picture only when its registered pieces cover at least half the frame (the channels' frames
were classed by what fills the frame; a collage that shows mostly its paper stock is that stock). Our own paper and
colour stocks never count as pictures. An override ("shotType" / "groundClass") needs a reason ("shotTypeWhy" /
"groundClassWhy", 12+ characters); a groundClass override cannot claim a picture class the ground spec cannot back.
Drawn plates count toward the drawn share (TOOLBOX hard rule 4) whatever shotType says."""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
BANDS = json.load(open(os.path.join(HERE, "data", "channel_grammar_bands.json")))

SHOT_NAMES = dict(DOC="document/page", PER="person/portrait", PLC="place", MAP="map", DAT="data/chart", TXT="quote/text",
                  MEC="mechanism/diagram", OBJ="object", FTM="footage, modern", FTA="footage/photo, archival",
                  CRD="title/turn card", ILL="drawn scene (art plate)")
GROUND_NAMES = dict(MAP="map", SAT="satellite/terrain", FTG="the shot's own footage/photo, full frame", PHO="place/period photo",
                    BLR="blurred copy of the shot's own photo", COL="collage of real sources", ART="art scene",
                    PAPER="paper sheet or desk", PAGE="the page itself fills the frame", GRID="colour field with grid/pattern",
                    FLAT="flat colour field (incl. the theme canvas)", BLK="black/near-black panel")
FAMILY = dict(MAP="PICTURE", SAT="PICTURE", FTG="PICTURE", PHO="PICTURE", BLR="PICTURE", COL="PICTURE", ART="PICTURE",
              PAPER="PAPER", PAGE="PAPER", GRID="FIELD", FLAT="FIELD", BLK="BLACK")

# component -> shot type (beat-routing.md, "Shot types")
SHOT_OF = {
    "PageStage": "DOC", "ArchivalScanCard": "DOC", "PageSpread": "DOC", "SourcePageStory": "DOC", "LedgerCard": "DOC",
    "CleanUICard": "DOC", "SpotlightIsolator": "DOC", "HeadlineMatchCut": "DOC", "SourceWall": "DOC", "ArchiveGate": "DOC",
    "PageTurn": "DOC", "SplitComparisonCard": "DOC",
    "CutoutRig": "OBJ", "ObjectEntrance": "OBJ", "ObjectStory": "OBJ", "ParallaxCutout": "OBJ", "Photo25D": "OBJ",
    "LabBench": "OBJ", "PhotoToCard": "OBJ",
    "FootagePlate": "FTM", "FootageMontage": "FTM", "StillsMontage": "FTM", "CardCarousel": "FTM",
    "TravellingMap": "MAP", "PeriodMapPlate": "MAP", "BuildUpMap": "MAP", "ColourPathMap": "MAP", "EarthFlyIn": "MAP",
    "MinimalDataChart": "DAT", "ConeCurveChart": "DAT", "YearCounter": "DAT", "TimelineRail": "DAT", "SwatchRows": "DAT",
    "ScaleCompare": "DAT", "ScaleField": "DAT", "ReportedColour": "DAT",
    "KineticLine": "TXT", "KeywordPanel": "TXT", "WhatWeKnow": "TXT", "LetterDrop": "TXT",
    "MechanismStage": "MEC", "CutawayCallout": "MEC", "EyeDissection": "MEC", "EyeDiagram": "MEC", "ConeTrio": "MEC",
    "SpectrumStrip": "MEC", "RayFollow": "MEC", "PrismSplit": "MEC", "LensDive": "MEC", "MacroDive": "MEC",
    "EngravingPlate": "MEC", "EvidenceChain": "MEC", "PerspectiveGrid": "MEC", "HalftoneMoire": "MEC",
    "ChapterSlate": "CRD", "SeriesTitleCard": "CRD", "EpisodeCard": "CRD",
    "LinocutPlate": "ILL", "ScreenprintLandscape": "ILL", "RisoPlate": "ILL", "RisoPrint": "ILL", "CyanotypePrint": "ILL",
    "AbstractBrushPlate": "ILL", "BotanicalPlate": "ILL", "SwissPoster": "ILL", "PaperCutCollage": "ILL",
    "ModernistFigure": "ILL", "LayerStage": "PLC", "DuotoneCollage": "FTA",
}
# component that brings its own ground when the beat has none
OWN_GROUND = {
    "FootagePlate": "FTG", "FootageMontage": "FTG", "StillsMontage": "FTG", "CardCarousel": "FTG", "EarthFlyIn": "SAT",
    "TravellingMap": "MAP", "PeriodMapPlate": "MAP", "BuildUpMap": "MAP", "ColourPathMap": "MAP",
    "LayerStage": "PHO", "Photo25D": "PHO", "ObjectStory": "PHO", "DuotoneCollage": "COL",
    "PageStage": "PAGE", "PageSpread": "PAPER", "ArchivalScanCard": "PAPER", "EngravingPlate": "PAPER",
    "LinocutPlate": "ART", "ScreenprintLandscape": "ART", "RisoPlate": "ART", "RisoPrint": "ART", "CyanotypePrint": "ART",
    "AbstractBrushPlate": "ART", "BotanicalPlate": "ART", "SwissPoster": "ART", "PaperCutCollage": "ART", "ModernistFigure": "ART",
}
PAPER_STOCKS = {"offwhite", "cream", "kraft", "desk"}
COLOUR_STOCKS = {"navy", "prussian", "teal", "oxblood", "signal", "mustard"}


PICTURE_CLASSES = {"MAP", "SAT", "FTG", "PHO", "BLR", "COL", "ART"}
SRC_FOLDERS = {"11_Sources", "9_Maps"}
VIDEO_EXT = (".mp4", ".webm", ".mov", ".m4v")
LIB = os.path.dirname(HERE)
_REG = None


def registry():
    global _REG
    if _REG is None:
        try: _REG = json.load(open(os.path.join(LIB, "src", "registry", "registry.json")))["assets"]
        except Exception: _REG = {}
    return _REG


def flat_image(path):
    """True when a picture file is one flat tone (std of a 64x36 grey copy under 6 of 255: no picture in it)."""
    full = os.path.join(LIB, path)
    if not os.path.isfile(full) or path.lower().endswith(VIDEO_EXT): return False
    try:
        from PIL import Image
        import numpy as np
        return float(np.asarray(Image.open(full).convert("L").resize((64, 36)), float).std()) < 6.0
    except Exception:
        return False


def source_problem(src_id, file=None):
    """None if src_id is a registered, Active real source and file (if given) is one of its files; else the reason."""
    if not src_id: return "no srcId (a picture ground must name its registered source)"
    r = registry().get(src_id)
    if not r: return f"{src_id} is not in the registry"
    if r.get("status") != "Active": return f"{src_id} is {r.get('status')}, not Active"
    if r.get("folder") not in SRC_FOLDERS: return f"{src_id} is a {r.get('folder')} row, not a real source (11_Sources / 9_Maps)"
    if file:
        if "/textures/" in file: return f"{file} is a texture, not a picture"
        if file not in (r.get("paths") or []): return f"{file} is not a registered file of {src_id}"
        if flat_image(file): return f"{file} is a flat image (no picture in it)"
    return None


SLOTS = [[180, 160], [760, 90], [1380, 200], [330, 620], [1050, 560], [1600, 700]]  # Ground.tsx CollageGround slots


def collage_cover(g):
    """share of the 1920x1080 frame covered by the collage's pieces (Ground.tsx layout, mean piece height 600 px,
    rotation ignored), less the clear pool's solid core"""
    import numpy as np
    seed = g.get("seed", 5); m = np.zeros((108, 192), bool)
    for i, it in enumerate(g.get("items") or []):
        sz = it.get("size") or [1, 1]; h = 600; w = h * sz[0] / max(sz[1], 1)
        x, y = SLOTS[(i * 2 + seed) % len(SLOTS)]
        x0, x1, y0, y1 = (x - w / 2) / 10, (x + w / 2) / 10, (y - h / 3) / 10, (y + 2 * h / 3) / 10
        m[max(0, int(y0)):max(0, int(y1)), max(0, int(x0)):max(0, int(x1))] = True
    c = g.get("clear")
    if c:
        yy, xx = np.mgrid[0:108, 0:192]
        m &= ~(((xx * 10 - c["at"][0]) / (c["w"] / 2 * 0.6)) ** 2 + ((yy * 10 - c["at"][1]) / (c["h"] / 2 * 0.6)) ** 2 < 1)
    return float(m.mean())


def stock_class(g):
    stock = (g.get("stock") or "").lower()
    if stock == "ink": return "BLK"
    if stock in PAPER_STOCKS: return "PAPER"
    return "GRID" if (g.get("grid") or g.get("pattern")) else "FLAT"


def ground_check(b):
    """(class, problems): the ground class after verifying every picture claim (see module doc)."""
    probs = []
    g = b.get("ground") or (b.get("props") or {}).get("ground")
    claimed = raw_ground_class(b)
    if b.get("groundClass") and b["groundClass"] != _spec_class(b) and len(str(b.get("groundClassWhy") or "")) < 12:
        probs.append(f"groundClass {b['groundClass']} set without a reason (groundClassWhy)")
    if claimed not in PICTURE_CLASSES: return claimed, probs
    if not g:  # the component's own picture (FootagePlate, TravellingMap ...): its props name the source
        pr = b.get("props") or {}
        pics = [pr] if pr.get("srcId") else [c for c in (pr.get("clips") or []) if isinstance(c, dict) and c.get("srcId")]
        for c in pics:
            p = source_problem(c.get("srcId"), c.get("file"))
            if p: probs.append(f"{claimed} claimed from the component's own picture, but {p}"); return "FLAT", probs
        return claimed, probs
    k = (g.get("kind") or "").lower()
    if k in ("paper", "inset", ""):  # a groundClass override claiming a picture on our own stock
        probs.append(f"groundClass {claimed} claimed on a {k or 'bare'} ground (our own stock is never a picture)")
        return stock_class(g) if k == "paper" else "FLAT", probs
    if k == "collage":
        items = g.get("items") or []
        good = {it.get("srcId") for it in items if not source_problem(it.get("srcId"), it.get("file"))}
        bad = [source_problem(it.get("srcId"), it.get("file")) for it in items]
        bad = [x for x in bad if x]
        cov = collage_cover(g)
        if bad: probs.append("collage piece(s): " + "; ".join(bad))
        if len(good) < 3 or cov < 0.5:
            probs.append(f"collage shows mostly its stock ({len(good)} registered sources, pieces cover {cov:.0%} of the frame; "
                         f"a collage counts as a picture only with 3+ sources covering half the frame or more)")
            return stock_class(g), probs
        return claimed, probs
    p = source_problem(g.get("srcId"), g.get("file"))
    if p:
        probs.append(f"{claimed} ground not backed by a real picture: {p}")
        return stock_class(g) if g.get("stock") else "FLAT", probs
    f = (g.get("file") or "").lower()
    if k in ("footage", "video") and f and not f.endswith(VIDEO_EXT):
        pass  # a still photo used as footage is still the shot's own photo (FTG covers footage and photo)
    return claimed, probs


def ground_class(b):
    return ground_check(b)[0]


def raw_ground_class(b):
    return b.get("groundClass") or _spec_class(b)


def _spec_class(b):
    g = b.get("ground") or (b.get("props") or {}).get("ground")
    comp = b.get("component")
    if not g:
        return OWN_GROUND.get(comp, "FLAT")  # a bare component sits on the theme canvas: a flat colour field
    k = (g.get("kind") or "").lower(); stock = (g.get("stock") or "").lower()
    if k == "map": return "MAP"
    if k == "blur": return "BLR"
    if k == "collage": return "COL"
    if k == "art": return "ART"
    if k in ("footage", "video"): return "FTG"
    if k in ("photo", "image"): return "PHO"
    if k == "inset": return "FLAT"
    if k == "paper":
        if stock == "ink": return "BLK"
        if stock in PAPER_STOCKS: return "PAPER"
        return "GRID" if (g.get("grid") or g.get("pattern")) else "FLAT"  # a colour stock, or no stock = the theme canvas
    return "FLAT"


def shot_type(b):
    return b.get("shotType") or SHOT_OF.get(b.get("component"), "OBJ")


def is_drawn(b):
    """a drawn art plate, whatever shotType says (TOOLBOX hard rule 4 counts the plate, not its label)"""
    g = b.get("ground") or {}
    return SHOT_OF.get(b.get("component")) == "ILL" or (g.get("kind") == "art" and not g.get("srcId"))


def override_problems(b):
    out = []
    if b.get("shotType") and b["shotType"] != SHOT_OF.get(b.get("component")) and len(str(b.get("shotTypeWhy") or "")) < 12:
        out.append(f"shotType {b['shotType']} set without a reason (shotTypeWhy)")
    return out


def overridden(b):
    """the beat's overrides that change what the component / ground spec would say"""
    o = []
    if b.get("shotType") and b["shotType"] != SHOT_OF.get(b.get("component")): o.append(f"shotType {SHOT_OF.get(b.get('component'), '?')}->{b['shotType']}")
    if b.get("groundClass") and b["groundClass"] != _spec_class(b): o.append(f"groundClass {_spec_class(b)}->{b['groundClass']}")
    return o


def shots(act):
    """one entry per shot: (id, component, shot type, ground class, seconds)"""
    out, seen = [], set()
    for b in act["beats"]:
        sid = b.get("shot") or b.get("id")
        if sid in seen: continue
        seen.add(sid)
        out.append((sid, b.get("component"), shot_type(b), ground_class(b), float(b.get("end", 0)) - float(b.get("start", 0))))
    return out


def band_verdict(share, band):
    """PASS inside pooled +/-15; WARN outside it but inside one channel's own range; FAIL outside both."""
    if band["lo"] <= share <= band["hi"]: return "PASS"
    if band["ch_min"] <= share <= band["ch_max"]: return "WARN"
    return "FAIL"
