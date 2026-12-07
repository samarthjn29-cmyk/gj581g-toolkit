#!/usr/bin/env python3
"""Look and subject repeat check (Sam, 7 Dec 2026, WCL-E02 act 4 Gate 2: "In B1, why are we using the same map as we did
previously? In E2 lab, why are we not searching for new lab clips instead of using old ones? In G_know, why our note
writing style is same as previously used? Why are we not changing all these things?").

episode-repeat-check.py stops the same FILE coming back. This stops the same SUBJECT or LOOK coming back under a new file:
  1  map: a TravellingMap on a base map the episode has already shown (same bbox) in an earlier act. FAIL.
     The channels change the map itself when they return (satellite, a new region, a new style), not only the camera.
  2  subject: a stock source (Pexels, Pixabay, Unsplash, Mixkit, Coverr, Videvo) whose registry name shares a subject word
     with a picture already shown in an earlier act (LabPipetteHand vs LabMultichannelPipette: "lab", "pipette"). FAIL:
     search for a fresh subject or angle first.
  3  card style: a card component whose look the viewer has already met in an earlier act of this or the previous
     episode (WhatWeKnow, KeywordPanel, TimelineRail, SourceWall, ...) without a new "style" prop. WARN.
A shot may pass 1-3 only with "lookRepeat": {"of": "<earlier shot>", "why": "<what only the same look can do>", "sam": "<Sam's words>"}:
a repeat needs Sam's say-so, not Claude's callback reason.
usage: python3 scripts/look-repeat-check.py src/episodes/epXX-actYY.json      exit 1 on FAIL. Run by preflight.sh."""
import glob, json, os, re, sys

STOCK = re.compile(r"pexels|pixabay|unsplash|mixkit|coverr|videvo|videezy", re.I)
STOP = {"cdc", "nci", "unsplash", "pexels", "pixabay", "mixkit", "commons", "wellcome", "met", "loc", "ia", "getty", "v", "the", "of",
        "and", "a", "on", "in", "lab", "laboratory", "scientist", "scientists", "sample", "samples", "modern", "flat", "act", "photo", "image", "clip", "closeup", "close", "up", "full", "cutout"}
def is_card(b):   # a KeywordPanel with no chips is only a carrier ground, not a card the viewer sees
    return b.get("component") in CARDS and not (b.get("component") == "KeywordPanel" and not ((b.get("props") or {}).get("panel") or {}).get("chips"))


CARDS = {"WhatWeKnow", "KeywordPanel", "TimelineRail", "SourceWall", "PageSpread", "CleanUICard", "SplitComparisonCard"}

act_path = sys.argv[1]
base = os.path.basename(act_path)
m = re.match(r"ep(\d+)-act(\d+)\.json$", base)
if not m:
    sys.exit(f"look-repeat-check: {base} is not an epXX-actYY.json act file")
ep, me = int(m.group(1)), int(m.group(2))
d = os.path.dirname(act_path)
earlier = [p for p in sorted(glob.glob(os.path.join(d, f"ep{ep:02d}-act[0-9][0-9].json"))) if int(p[-7:-5]) < me]
prev_ep = sorted(glob.glob(os.path.join(d, f"ep{ep - 1:02d}-act[0-9][0-9].json")))
reg = json.load(open(os.path.join(os.path.dirname(__file__), "..", "src", "registry", "registry.json")))["assets"]
reg = {e["id"]: e for e in (reg.values() if isinstance(reg, dict) else reg)}


def words(name):
    parts = re.findall(r"[A-Z]?[a-z]+|[A-Z]+(?![a-z])", name or "")
    return {w.lower() for w in parts if len(w) > 2 and w.lower() not in STOP}


def srcs(b):
    return set(re.findall(r'"(SRC-\d{3})"', json.dumps(b)))


def load(p):
    try:
        return json.load(open(p))["beats"]
    except Exception:
        return []


seen_maps, seen_subj, seen_cards = {}, {}, {}
for p in earlier + prev_ep:
    tag = os.path.basename(p)[:-5]
    for b in load(p):
        props = b.get("props") or {}
        if b.get("component") == "TravellingMap" and p in earlier:
            seen_maps.setdefault(json.dumps((props.get("base") or {}).get("bbox") or props.get("file")), f"{tag}:{b['id']}")
        if p in earlier:
            for s in srcs(b):
                for w in words(reg.get(s, {}).get("name")):
                    seen_subj.setdefault(w, f"{tag}:{b['id']} ({s} {reg.get(s, {}).get('name')})")
        if is_card(b):
            seen_cards.setdefault((b["component"], props.get("style")), f"{tag}:{b['id']}")

fails = warns = 0
for b in load(act_path):
    ok = isinstance(b.get("lookRepeat"), dict) and len(b["lookRepeat"].get("sam", "")) > 3
    props = b.get("props") or {}
    if b.get("component") == "TravellingMap":
        k = json.dumps((props.get("base") or {}).get("bbox") or props.get("file"))
        if k in seen_maps and not ok:
            print(f"FAIL {b['id']}: the same base map as {seen_maps[k]}; change the map itself (satellite, new region, new style) or replace it with real pictures")
            fails += 1
    for s in srcs(b):
        e = reg.get(s, {})
        if not STOCK.search(e.get("name", "") + " " + json.dumps(e.get("paths", []))):
            continue
        hit = sorted(w for w in words(e.get("name")) if w in seen_subj)
        if hit and not ok:
            print(f"FAIL {b['id']}: stock {s} {e.get('name')} shows a subject already shown ({', '.join(hit)}: {seen_subj[hit[0]]}); search for a fresh subject or angle")
            fails += 1
    if is_card(b) and (b["component"], props.get("style")) in seen_cards and not ok:
        print(f"WARN {b['id']}: {b['component']} in the same style as {seen_cards[(b['component'], props.get('style'))]}; give it a new look (props.style)")
        warns += 1
print(f"look-repeat-check {base}: {fails} FAIL, {warns} WARN (against {len(earlier)} earlier acts and {len(prev_ep)} acts of the previous episode)")
sys.exit(1 if fails else 0)
