"""Shared classifier for the channel-grammar checks (ground-mix-check.py, shot-mix-check.py).
Maps each shot of an act JSON to the shot type and ground class used in rules/CHANNEL_GRAMMAR.md, where the six
channels were measured frame by frame (3 Dec 2026). Bands live in scripts/data/channel_grammar_bands.json.

A beat may name its own class: "shotType": "DOC" and/or "groundClass": "PAGE" (beat-routing.md); otherwise the
component and ground spec decide, as below."""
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


def ground_class(b):
    if b.get("groundClass"): return b["groundClass"]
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
