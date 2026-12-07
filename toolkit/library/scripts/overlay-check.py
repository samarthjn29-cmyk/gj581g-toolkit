#!/usr/bin/env python3
"""What sits on top of the picture, against the six channels (CHANNEL_GRAMMAR "What sits on top", measured 3 Dec 2026).
Sam, 3 Dec 2026 gap review: our frames carry 3-6 things on top (date stamps, source tags, chips, honesty tags, cards)
where the channels carry one at most, our small tags are unreadable on a phone, and we float cards in the middle of
pictures. He chose "Declutter + full frame".

The channels (156 frames, 26 per channel, talking heads out; scripts/data/overlay_bands_2026-12-03.json):
  overlays per frame median 0, 90th percentile 2 (data and map shots: median 3, 90th pct 4.6);
  67% of frames carry nothing on top; boxed chips/pills on 1% of frames;
  smallest designed text: cap height 2.0% of frame height (median); 1.2% only for chart axes and one credit line;
  the picture fills the frame (FULL) on 76% of frames (Howtown 50 ... PolyMatter 92); a boxed card on 7% (0-19),
  and a card, when used, is big: median 45% of the frame, never under 26%.

Counted from the act JSON, at each shot's busiest moment (0.1 s steps), everything laid over the picture: episode
overlay labels, chips (each chip), quote panels (the quote = 1, its source = 1), stickers (+ their tags), marks
(+ callout pills), datelines, the running head, AND what the shot's component draws by default (FootageMontage clip
tags, CutoutRig chips / hanging tags / mark labels, PageStage source tags and highlights, EngravingPlate part
labels, TravellingMap pins / routes / captions / sheet tags, EvidenceChain badges / links / labels, CleanUICard
rows, ObjectEntrance labels / ILLUSTRATION tags, SourceWall labels, TimelineRail years / labels / cards, ...).
Not counted: the shot's subject itself (the page, the photo card, the chart on its own ground, drawn `shapes`).

Gates (per shot):  FAIL overlays above the channels' 90th percentile (2; data/map shots 4.6)
                   WARN overlays above the channels' median (0; data/map shots 3)
                   FAIL any text with cap height under 1.2% of 1080 (13 px: font under 19 px, small caps under 27 px)
                   FAIL more than one text item under 2.0% (21.6 px caps: font under 31 px, small caps under 45 px);
                        one small plain credit line is a WARN (Howtown micrograph credits, Vox photo credits)
                   FAIL a card used as the subject under 26% of the frame (the channels' smallest card)
         (per act): FAIL median overlays per shot above 1; FAIL full-bleed share under 50% (Howtown, lowest channel),
                   WARN under 61% (pooled 76 - 15); FAIL card share above 22% (pooled 7 + 15); WARN boxed chips on more
                   than 10% of shots (channels 1% of frames).
usage: overlay-check.py ACT.json [--frames DIR]   (DIR: look-sheet stills for the pixel helper, advisory)"""
import json, math, os, re, subprocess, sys, statistics as st, glob

HERE = os.path.dirname(os.path.abspath(__file__))
B = json.load(open(os.path.join(HERE, "data", "overlay_bands_2026-12-03.json")))
H = 1080
CAP, SC = 0.70, 0.49                 # cap height / em for our faces (Fraunces 0.70, Plex Mono 0.70, JetBrains 0.73); small caps ~0.49 em
READ_PX = 0.020 * H                  # 21.6 px: the channels' median smallest designed text
FLOOR_PX = 0.012 * H                 # 13 px: the channels' 10th percentile (chart axes, credit lines)
OV_MED, OV_P90 = B["overlays_per_shot"]["median"], B["overlays_per_shot"]["p90"]
DM_MED, DM_P90 = 3.0, 4.6            # data and map frames (n=25): median 3, 90th pct 4.6
CARD_MIN = B["card_share"]["min_seen"]  # 26
HEAD_ON = {"KineticLine", "ScaleField", "SwatchRows", "SplitComparisonCard", "ConeTrio", "ConeCurveChart", "SpectrumStrip",
           "EyeDiagram", "EyeDissection", "PerspectiveGrid", "YearCounter", "ColourPathMap", "LedgerCard", "MinimalDataChart"}
FULL_COMPONENTS = {"FootagePlate", "FootageMontage", "EngravingPlate", "LinocutPlate", "TravellingMap", "BuildUpMap",
                   "EarthFlyIn", "ColourPathMap", "MacroDive", "LensDive", "ScreenprintLandscape", "Photo25D", "LayerStage"}
CARD_COMPONENTS = {"CutoutRig", "ObjectEntrance", "SourceWall", "PageSpread", "CleanUICard", "SplitComparisonCard",
                   "WhatWeKnow", "ScaleCompare", "ArchivalScanCard", "PhotoToCard", "LedgerCard", "CardCarousel", "StillsMontage"}
DATA_TYPES = {"DAT", "MAP"}


def glyph(size, small_caps=False, text=""):
    if size is None: return None
    if small_caps and not (text and text.upper() == text): return size * SC
    return size * CAP


class Shot:
    def __init__(s, b, act):
        s.b, s.act, s.id = b, act, b["id"]
        s.dur = b["end"] - b["start"]
        s.els = []  # (kind, glyph_px or None, boxed, on, off, what, role)

    def add(s, kind, what, px=None, boxed=False, on=-99.0, off=None, role="read"):
        s.els.append((kind, px, boxed, on if on is not None else -99.0, s.dur + 1 if off is None else off, what, role))

    def text(s, what, size, boxed=False, on=None, off=None, role="read", sc=False):
        s.add("text", what, glyph(size, sc, what), boxed, on, off, role)

    def mark(s, what, on=None, off=None):
        s.add("mark", what, None, False, on, off)

    def busiest(s):
        best, at = -1, 0.0
        t = 0.05
        while t < s.dur:
            n = sum(1 for e in s.els if e[3] <= t < e[4])
            if n > best: best, at = n, t
            t += 0.1
        return max(best, 0), at


def label_spec(s, l, role="read"):
    plain = bool(l.get("plain"))
    look = l.get("look")
    sc = (look == "letterpress") and not (plain or l.get("settle") or l.get("accent"))
    s.text(l.get("text", "") + (" / " + " / ".join(l["lines"]) if l.get("lines") else ""), l.get("size", 32), boxed=not plain,
           on=l.get("atSec"), off=l.get("untilSec"), role=role, sc=sc)


def dateline(s, tag):
    parts = tag.get("parts", [])
    if parts:
        s.text(" · ".join(p["text"] for p in parts), 28 if tag.get("at", "corner") == "corner" else 32, boxed=True,
               on=min(p.get("atSec", 0) for p in parts), off=tag.get("untilSec"))


def overlay(s, ov):
    for l in ov.get("labels", []): label_spec(s, l)
    for panel in ov.get("chips", []):
        size = panel.get("size", 76) * (0.86 if panel.get("look") == "modern" else 1)
        for c in panel.get("chips", []):
            s.text(c["text"], size, boxed=True, on=c.get("atSec"), off=panel.get("untilSec"), sc=panel.get("look") == "letterpress")
    for q in ov.get("quotes", []):
        words = [w for ln in q.get("lines", []) for w in ln.get("words", [])]
        if words:
            # a plain quote (3 Dec 2026): large clean type, its one marked phrase part of it (Search Party's headline with
            # one phrase in colour = one thing); a chip-per-word quote is boxed
            s.text(" ".join(w["text"] for w in words), q.get("size", 44), boxed=not q.get("plain"), on=min(w.get("atSec", 0) for w in words),
                   off=q.get("untilSec"), sc=q.get("look") == "letterpress" and not q.get("plain"))
        if q.get("source"):
            src = q["source"]; s.text(src["text"], q.get("sourceSize", 24) if q.get("plain") else 20, boxed=not q.get("plain"), on=src.get("atSec"), off=src.get("untilSec") or q.get("untilSec"),
                                      role="credit", sc=q.get("look") == "letterpress" and not q.get("plain"))
    for k in ov.get("stickers", []):
        s.mark("sticker card " + k.get("srcId", "") + (" (portrait badge)" if k.get("badge") else ""), on=k.get("atSec"), off=k.get("untilSec"))
        if k.get("tag"): s.text(k["tag"]["text"].replace("\n", " / "), 20, boxed=True, on=k.get("atSec"), off=k["tag"].get("untilSec") or k.get("untilSec"))
    for m in ov.get("marks", []):
        s.mark(m.get("kind", "mark"), on=m.get("atSec"), off=m.get("offSec"))
        if m.get("kind") == "callout" and m.get("text"): s.text(m["text"], 22, boxed=True, on=m.get("atSec"), off=m.get("offSec"))
    for r in ov.get("spectrum", []): s.mark("spectrum strip", on=r.get("atSec"))
    for r in ov.get("rays", []): s.mark("ray", on=r.get("atSec"))
    if ov.get("tag"): dateline(s, ov["tag"])
    # `shapes` are the drawn diagram itself (ShotOverlay: "a shape is part of the picture"): not counted


def component(s):
    c, p = s.b["component"], s.b.get("props", {}) or {}
    known = True
    if c == "FootageMontage":
        if any(cl.get("label") for cl in p.get("clips", [])): s.text(next(cl["label"] for cl in p["clips"] if cl.get("label")), 20, True, role="credit")
    elif c == "FootagePlate" or c == "KeywordPanel" or c == "LinocutPlate":
        for l in p.get("labels", []): label_spec(s, l)
        if p.get("tag"): dateline(s, p["tag"])
        if c == "KeywordPanel" and p.get("panel"):
            overlay(s, {"chips": [p["panel"]]})
        if c == "KeywordPanel" and p.get("titleCue"): s.text(p["titleCue"].get("text", "title"), p["titleCue"].get("size", 76))
    elif c == "CutoutRig":
        for o in p.get("objects", []):
            if o.get("chip"): s.text(o["chip"], 18, False, on=o.get("atSec"), role="credit")
            if o.get("tag"): s.text(o["tag"]["text"], 22, True, on=o["tag"].get("atSec"))
            for m in o.get("marks", []):
                s.mark("rig " + m.get("kind", "mark"), on=m.get("atSec"), off=m.get("offSec"))
                if m.get("label"): s.text(m["label"], 24, True, on=m.get("atSec"), off=m.get("offSec"))
    elif c == "PageStage":
        if p.get("source"): s.text(p["source"], 22, True, on=p.get("startSec"), role="credit")
        for h in p.get("highlights", []): s.mark("highlight", on=h.get("atSec") if isinstance(h, dict) else None)
    elif c == "PageSpread":
        for pg in p.get("pages", []):
            if pg.get("label"): s.text(pg["label"], 24, True, role="credit")
        for h in p.get("highlights", []): s.mark("highlight", on=h.get("atSec"))
        if p.get("source"): s.text(p["source"], 22, True, role="credit")
        for n in p.get("notes", []): s.text(n["text"], 30, True, on=n.get("atSec"), off=n.get("untilSec"))
        if p.get("tag"): dateline(s, p["tag"])
    elif c == "EngravingPlate":
        if p.get("scene", "eye") == "eye" and p.get("labels", True):
            for w in ("AQUEOUS", "CRYSTALLINE LENS", "VITREOUS", "RETINA"): s.text(w, 30)
        if p.get("caption"): s.text(p["caption"] if isinstance(p["caption"], str) else "plate caption", 30, role="credit")
        if p.get("inscription"): s.text(p["inscription"].get("left", ""), 60); s.text(p["inscription"].get("right", ""), 60)
    elif c == "TravellingMap":
        pins = p.get("pins", [])
        if pins: s.mark("pin set", on=min(x.get("atSec", 0) for x in pins))
        for x in pins:
            if x.get("label"):
                s.text(x["label"] + (" / " + x["sub"] if x.get("sub") else ""), (x.get("flatPx") or x.get("flatSize") or 30) if x.get("flat") else (20 if x.get("sub") else 30),
                       boxed=not x.get("flat"), on=x.get("atSec"), off=x.get("untilSec"))
        for r in p.get("routes", []): s.mark("route", on=r.get("atSec"))
        for r in p.get("regions", []): s.mark("region fill", on=r.get("atSec"))
        if p.get("caption"): s.text(p["caption"], 20, True, role="credit")
        for l in p.get("labels", []): label_spec(s, l)
        if p.get("tag"): dateline(s, p["tag"])
        for sh in p.get("sheets", []) + ([p["sheet"]] if p.get("sheet") else []):
            s.mark("map sheet card", on=sh.get("atSec"), off=sh.get("untilSec"))
            if sh.get("label"): s.text(sh["label"], 20, True, on=sh.get("atSec"), off=sh.get("untilSec"), role="credit")
    elif c == "EvidenceChain":
        for n in p.get("nodes", []):
            s.mark("node badge " + n.get("id", ""), on=n.get("atSec"))
            s.text(n.get("label", "") + (" / " + n["sub"] if n.get("sub") else ""), 18 if n.get("sub") else 22, True, on=n.get("atSec"))
            if n.get("word"): s.text(n["word"], (n.get("size") or 150) * 0.3, on=n.get("atSec"))
        for l in p.get("links", []):
            s.mark("link line", on=l.get("atSec"))
            if l.get("label"): s.text(l["label"], 20, on=l.get("atSec"))
            if l.get("token"): s.text(l["token"]["text"], 18, True, on=l["token"].get("atSec"))
        if p.get("caption"): s.text(p["caption"], 20, True, role="credit")
    elif c == "CleanUICard":
        first, step = p.get("firstSec", 0), p.get("stepSec", 1)
        if p.get("beside"):
            s.mark("beside print card")
            if p["beside"].get("label"): s.text(p["beside"]["label"], 22, True, role="credit")
        z = p.get("zoom", 1)
        s.text(p.get("kicker", ""), 22 * z, role="credit")
        s.text(p.get("title", ""), 54 * z)
        if p.get("nodes"): s.text(" / ".join(n.get("label", "") + ": " + n.get("detail", "") for n in p["nodes"]), 24 * z, on=first)
    elif c == "ObjectEntrance":
        for o in p.get("objects", []):
            if o.get("label"): s.text(o["label"]["text"], 24, True, on=o.get("atSec"), off=(o.get("exit") or {}).get("atSec"))
            if o.get("illustrative"): s.text("ILLUSTRATION", 18, False, on=o.get("atSec"), off=(o.get("exit") or {}).get("atSec"), role="credit")
        if p.get("caption"): s.text(p["caption"], 20, True, role="credit")
    elif c == "SourceWall":
        for it in p.get("items", []):
            if it.get("label"): s.text(it["label"], 26, True, on=it.get("atSec"), role="credit")
        if p.get("source"): s.text(p["source"], 22, True, role="credit")
        if p.get("tag"): dateline(s, p["tag"])
    elif c == "TimelineRail":
        s.text("rail years", 40, role="axis")
        for y in p.get("yearLabels", []) or []: pass  # the year axis labels are the rail's axis (counted once above)
        for it in p.get("items", []):
            card = it.get("card")
            if card: s.text(card.get("title", "card"), 20, on=it.get("atSec")); s.mark("rail card", on=it.get("atSec"))
            elif it.get("text"): s.text(it["text"], 30, on=it.get("atSec")); s.mark("rail card", on=it.get("atSec"))
            else: s.mark("rail picture", on=it.get("atSec"))
            if it.get("label"): s.text(it["label"], 22 if p.get("labelTone") == "chip" else 24, True, on=it.get("atSec"))
        if p.get("bracket"): s.mark("bracket", on=p["bracket"].get("atSec")); (s.text(p["bracket"]["text"], 24, True, on=p["bracket"].get("atSec")) if p["bracket"].get("text") else None)
        if p.get("caption"): s.text(p["caption"], 20, True, role="credit")
    elif c == "SplitComparisonCard":
        for pn in p.get("panels", []):
            if pn.get("label"): s.text(pn["label"], 24, on=pn.get("atSec"), role="credit")
            if pn.get("stamp"): s.text(pn["stamp"]["text"], 54, True, on=pn["stamp"].get("atSec"), off=pn["stamp"].get("untilSec"))
        for ln in p.get("lines", []) or []: s.text(ln.get("text", ""), 72, on=ln.get("atSec"))
        for nm in p.get("names", []) or []: s.text(nm.get("text", ""), 52, True, on=nm.get("atSec"))
    elif c == "WhatWeKnow":
        if p.get("title"): s.text(p["title"], 30)
        if p.get("lines"): s.text("list: " + " / ".join(l["text"] for l in p["lines"]), max(34, p.get("numSize", 24)) if p.get("numSize", 24) >= 31 else 24)  # the list is written at 34 px; its smallest text is the numerals (numSize, default 24)
        if p.get("beside"):
            s.mark("beside picture card")
            if p["beside"].get("label"): s.text(p["beside"]["label"], 18, True, role="credit")
    elif c == "ScaleCompare":
        for r in p.get("ladder", []):
            if (r.get("photo") or {}).get("tag"): s.text(r["photo"]["tag"], 22, True, on=r.get("atSec"), role="credit")
            if p.get("names", True) is not False: s.text(r.get("name", ""), 28, True, on=r.get("atSec"))
        if p.get("ruler"): s.text("ruler mm", 20, role="axis")
        if p.get("caption"): s.text(p["caption"], 22)
        if p.get("tag"): s.text(p["tag"], 20, role="credit")
    elif c == "YearCounter":
        s.text(f"{p.get('to', '')} {p.get('unit', '')}", 64, on=p.get("countFromSec"))
        if p.get("caption"): s.text(p["caption"], 26, on=p.get("lockSec"))
    elif c == "SpectrumStrip":
        s.text("nm ticks", 20, role="axis")
        for k in ("title", "caption"):
            if p.get(k): s.text(str(p[k]) if not isinstance(p[k], dict) else p[k].get("text", k), 40)
    elif c == "SwatchRows":
        for col in p.get("columns", []): s.text(col, 26)
        for r in p.get("rows", []):
            if r.get("name"): s.text(r["name"], 28, on=r.get("nameAtSec") or r.get("atSec"))
            if r.get("tag"): s.text(r["tag"]["text"], 26, True, on=r["tag"].get("atSec"))
            if r.get("sub"): s.text(r["sub"]["text"], 26, on=r["sub"].get("atSec"))
        if p.get("caption"): s.text(p["caption"]["text"], 28, on=p["caption"].get("atSec"), off=p["caption"].get("untilSec"))
        for l in p.get("labels", []): label_spec(s, l)
    elif c == "LayerStage":  # a world (photo or footage) full frame; its own words (3 Dec 2026)
        if p.get("caption"): s.text(p["caption"], 20, True, role="credit", off=p.get("captionUntilSec"))
        for w in p.get("worlds", []):
            if w.get("label"): s.text(w["label"], 20, True, on=w.get("atSec"), off=w.get("outSec"), role="credit")
            for rg in w.get("rings", []): s.mark("world ring", on=rg.get("atSec"), off=rg.get("untilSec"))
            for h in w.get("highlights", []): s.mark("highlight", on=h.get("atSec"))
        for cr in p.get("carry", []):
            s.mark("carried thing " + cr.get("srcId", ""), on=cr.get("atSec"), off=cr.get("untilSec"))
            if cr.get("caption"): s.text(cr["caption"], cr.get("captionSize", 16), True, on=cr.get("atSec"), off=cr.get("captionUntilSec") or cr.get("untilSec"), role="credit")
        for l in p.get("labels", []): label_spec(s, l)
        if p.get("tag"): dateline(s, p["tag"])
    elif c == "KineticLine":
        place = p.get("place") or {}
        for ln in p.get("lines", []):
            words = ln.get("words") or []
            txt = ln.get("text") or " ".join(w.get("text", "") for w in words)
            on = ln.get("atSec", min([w.get("atSec", 0) for w in words] or [0]))
            s.text(txt, 32 if ln.get("mono") else place.get("size", 96), boxed=bool(ln.get("chip") or ln.get("box")), on=on, off=ln.get("untilSec"))
        if p.get("tag"): dateline(s, p["tag"])
    else:
        known = False
        def scan(v, path=""):
            if isinstance(v, dict):
                for k, x in v.items():
                    if k in ("label", "caption", "tag", "source", "title", "kicker", "chip") and isinstance(x, str) and x: s.text(x, None, role="unknown")
                    else: scan(x, path + "." + k)
            elif isinstance(v, list):
                for x in v: scan(x, path)
        scan(p)
    return known


def fill_of(b):
    c, p = b["component"], b.get("props", {}) or {}
    if c in FULL_COMPONENTS: f = "FULL"
    elif c == "PageStage":  # a page pushed in fills the frame; a page at card size, or a clipping lifted off a page held small, is a card
        w = p.get("width", 0)
        f = "FULL" if (w >= 1900 or (p.get("mode") != "lift" and w >= 1400)) else "CARD"
    elif c == "WhatWeKnow" and p.get("style") == "board": f = "FULL"   # the board style has no card: the list sits on the shot's own ground (7 Dec 2026)
    elif c in CARD_COMPONENTS and not (c in ("CutoutRig", "ObjectEntrance") and not p.get("objects")): f = "CARD"
    elif c == "TimelineRail" and any(it.get("card") or it.get("text") for it in p.get("items", [])): f = "CARD"
    else: f = "OPEN"
    # words, a chart or a diagram laid over a real map, photo or footage that fills the frame: the picture is full bleed
    if f == "OPEN" and (b.get("ground") or {}).get("kind") in ("map", "photo", "footage"): f = "FULL"
    ov = b.get("overlay", {}) or {}
    # a card laid over a full picture turns the frame into a card-on-ground frame (gap review D, M, T, V)
    # (a portrait badge, a cut-out object and a split panel - edgeless, half the frame wide - are not cards)
    if f == "FULL" and any(card_sticker(k) for k in ov.get("stickers", [])): f = "CARD"
    return f


def card_sticker(k):
    return not k.get("badge") and not k.get("object") and k.get("w", 0) >= 300 and not (k.get("edge", 6) == 0 and k.get("w", 0) >= 900)


def card_share(b):
    c, p = b["component"], b.get("props", {}) or {}
    areas = []
    def box(w, size):
        if w and size and size[0]: areas.append(100 * w * (w * size[1] / size[0]) / (1920 * 1080))
    for o in p.get("objects", []) or []:
        mv = o.get("move") or {}
        box(max(o.get("w", 0), mv.get("w", 0)), o.get("size"))
    for k in (b.get("overlay", {}) or {}).get("stickers", []):
        if card_sticker(k): box(k.get("w"), k.get("size"))
    if c == "PageStage" and p.get("imgSize"):
        if p.get("mode") == "lift" and p.get("lift"):
            bx = p["lift"]["box"]; box(p["lift"].get("w", 1500), (bx[2], bx[3]))
        else: box(p.get("width", 0), p["imgSize"])
    if c == "CleanUICard":
        z = p.get("zoom", 1); areas.append(100 * (p.get("cardW", 760) * z) * (200 + 90 * len(p.get("nodes", []))) * z / (1920 * 1080))
    if c == "WhatWeKnow": areas.append(100 * 700 * 760 / (1920 * 1080))
    if c == "SourceWall":
        for it in p.get("items", []):
            h = it.get("h", 520); sz = it.get("imgSize")
            if sz: areas.append(100 * h * (h * sz[0] / sz[1]) / (1920 * 1080))
    if c == "PageSpread":
        n = max(1, len(p.get("pages", []))); areas.append(100 * (1700 / n) * 900 / (1920 * 1080) * (p.get("focus") or {}).get("scale", 1) ** 2)
    if c == "SplitComparisonCard": areas.append(100 * 780 * 520 / (1920 * 1080))
    if c == "ScaleCompare": areas.append(100 * 1000 * 700 / (1920 * 1080))
    return min(100.0, round(max(areas), 0)) if areas else None


def running_head(act, b):
    rh = act.get("runningHead")
    if not rh: return None
    p = b.get("props", {}) or {}
    on = p.get("head") is True or (p.get("head") is not False and b["component"] in HEAD_ON and not ((p.get("backdrop") or {}).get("layout") == "full"))
    if not on: return None
    if b["end"] <= rh.get("fromSec", 0) or b["start"] >= rh.get("untilSec", 1e9): return None
    return rh["text"]


def pixel_helper(frames_dir):
    """Advisory: the smallest ALL-CAPS word tesseract reads on each look-sheet still (a cap-height estimate; picture
    lettering such as period map names can show up here too)."""
    out = []
    for f in sorted(glob.glob(os.path.join(frames_dir, "*.jpg"))):
        try:
            tsv = subprocess.run(["tesseract", f, "-", "--psm", "11", "tsv"], capture_output=True, text=True, timeout=60).stdout
        except Exception as e:
            return [("tesseract unavailable", str(e))]
        hs = []
        for ln in tsv.splitlines()[1:]:
            c = ln.split("\t")
            if len(c) < 12: continue
            w, conf, h = c[11].strip(), float(c[10]), int(c[9])
            if conf >= 85 and len(re.sub(r"[^A-Z]", "", w)) >= 3 and w.upper() == w and not re.search(r"[a-z]", w):
                hs.append((h, w))
        if hs:
            h, w = min(hs)
            out.append((os.path.basename(f), h, w))
    return out


def main():
    a = sys.argv[1:]
    if not a: print(__doc__); sys.exit(2)
    act = json.load(open(a[0])); frames = a[a.index("--frames") + 1] if "--frames" in a else None
    fails, warns, counts, fills, boxed_shots, unknown = [], [], [], [], 0, []
    rows = []
    for b in act["beats"]:
        s = Shot(b, act)
        if not component(s): unknown.append(b["component"])
        overlay(s, b.get("overlay", {}) or {})
        rh = running_head(act, b)
        if rh: s.text(rh, 22, role="read")
        n, at = s.busiest()
        st_ = b.get("shotType", "")
        med, p90 = (DM_MED, DM_P90) if st_ in DATA_TYPES or b["component"] in ("TravellingMap", "BuildUpMap", "MinimalDataChart", "ConeCurveChart") else (OV_MED, OV_P90)
        live = [e for e in s.els if e[3] <= at < e[4]]
        what = "; ".join(("[" + e[5][:38] + "]" if e[2] else e[5][:38]) for e in live)
        verdict = "ok"
        if n > p90: fails.append(f"FAIL {b['id']}: {n} things on top at {at:.1f} s (channels' 90th pct {p90:g}; median {med:g}): {what}"); verdict = "FAIL"
        elif n > med: warns.append(f"WARN {b['id']}: {n} on top at {at:.1f} s (channels' median {med:g}, 90th pct {p90:g}): {what}"); verdict = "WARN"
        texts = [e for e in s.els if e[0] == "text" and e[1] is not None and e[6] != "unknown"]
        tiny = [e for e in texts if e[1] < FLOOR_PX - 0.05]
        small = [e for e in texts if FLOOR_PX - 0.05 <= e[1] < READ_PX - 0.05 and e[6] != "axis"]
        for e in tiny: fails.append(f"FAIL {b['id']}: text '{e[5][:40]}' {e[1]:.0f} px caps = {100 * e[1] / H:.1f}% of the frame (floor 1.2% = 13 px; channels' smallest designed words 2.0%)")
        if len(small) > 1: fails.append(f"FAIL {b['id']}: {len(small)} text items under 2.0% (21.6 px caps): " + ", ".join(f"'{e[5][:28]}' {e[1]:.0f}px" for e in small) + " (one plain credit line at most)")
        elif len(small) == 1: warns.append(f"WARN {b['id']}: one small line '{small[0][5][:40]}' {small[0][1]:.0f} px caps ({100 * small[0][1] / H:.1f}%): keep it the frame's only credit, plain, no chip")
        if any(e[2] for e in s.els): boxed_shots += 1
        f = fill_of(b); cs = card_share(b) if f == "CARD" else None
        if f == "CARD" and cs is not None and cs < CARD_MIN:
            fails.append(f"FAIL {b['id']}: the subject sits as a card of {cs:.0f}% of the frame (channels' cards: median {B['card_share']['median_when_used']:.0f}%, never under {CARD_MIN:.0f}%): fill the frame with it")
        if any(m.startswith(f"FAIL {b['id']}:") for m in fails): verdict = "FAIL"
        elif verdict == "ok" and any(m.startswith(f"WARN {b['id']}:") for m in warns): verdict = "WARN"
        counts.append(n); fills.append((f, b["end"] - b["start"]))
        smin = min([e[1] for e in texts], default=None)
        rows.append((b["id"], b["component"], st_, n, sum(1 for e in s.els if e[0] == "text"), sum(1 for e in s.els if e[0] == "mark"), f, cs, smin, verdict))
    T = sum(d for _, d in fills)
    full = 100 * sum(d for f, d in fills if f == "FULL") / T
    card = 100 * sum(d for f, d in fills if f == "CARD") / T
    med_n = st.median(counts)
    print(f"What sits on top, {act.get('episodeId', a[0])}: {len(counts)} shots")
    print("shot             component             type  on-top  texts marks fill  card%  smallest-text")
    for r in rows:
        print(f"{r[0]:<16} {r[1]:<21} {r[2]:<5} {r[3]:>5}  {r[4]:>5} {r[5]:>5}  {r[6]:<5} {'' if r[7] is None else f'{r[7]:.0f}':>5}  {'' if r[8] is None else f'{r[8]:.0f}px ({100 * r[8] / H:.1f}%)'}  {r[9]}")
    print(f"act: median {med_n:g} on top per shot (channels {OV_MED:g}; FAIL above 1) | full bleed {full:.0f}% of time (channels 76%, band 61+, FAIL under 50) | "
          f"card {card:.0f}% (channels 7%, FAIL above 22) | boxed chips on {100 * boxed_shots / len(counts):.0f}% of shots (channels 1% of frames)")
    if med_n > 1: fails.append(f"ACT FAIL: median {med_n:g} things on top per shot (channels: median 0; 83% of their frames carry 0-1)")
    if full < 50: fails.append(f"ACT FAIL: full bleed {full:.0f}% of screen time (channels 76%; lowest Howtown 50%)")
    elif full < 61: warns.append(f"ACT WARN: full bleed {full:.0f}% (channels 76% pooled, band 61+; only Howtown 50% sits below): name the channel you imitate")
    if card > 22: fails.append(f"ACT FAIL: card-on-ground {card:.0f}% of screen time (channels 7%, Howtown 19% the most; band 0-22)")
    if 100 * boxed_shots / len(counts) > 10: warns.append(f"ACT WARN: boxed chips/tags on {100 * boxed_shots / len(counts):.0f}% of shots (channels box text on 1% of frames: set words plain on the picture, or highlight them on the page)")
    if unknown: warns.append("WARN components not modelled (their own text counted from prop names only, sizes unknown): " + ", ".join(sorted(set(unknown))))
    if frames:
        ph = pixel_helper(frames)
        if ph:
            small = [x for x in ph if isinstance(x[1], int) and x[1] < READ_PX]
            print(f"pixel helper (tesseract, advisory): smallest caps word per still under 21.6 px on {len(small)} of {len(ph)} stills; " +
                  ", ".join(f"{x[0]} {x[1]}px '{x[2]}'" for x in sorted(small, key=lambda x: x[1])[:8]))
    for m in warns: print(m)
    for m in fails: print(m)
    nf = sum(1 for m in fails)
    print(f"overlay check: {nf} FAIL, {len(warns)} WARN")
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()
