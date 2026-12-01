#!/usr/bin/env python3
"""WCL-E01 First-Time Viewer fix pass (Sam, 1 Dec 2026: "Fix bugs + chapter cards (Recommended)"; narration untouched).
Picture-only changes on the locked act files; every act keeps its locked mix (no timing, word or cue changes).
Scope: claude/E01_JOIN_HANDOFF.md "The fix pass". Writes new act files beside the locked ones:
  act 1  ep01-act01-v3.json -> ep01-act01-v4.json
         shot 14-19 SwatchRows: the FRIENDS swatches land with the row (were empty 2.3 s, 0:38)
         shot 01 EarthFlyIn: the "1 · THE FLOWER" chapter card (there was no chapter 1)
  act 2  ep01-act02-v3.json -> ep01-act02-v4.json
         shot 01: chapter card in the one style ("2 · THE ODD ONE OUT")
         shot 25-38 SourcePageStory: the wrap closes as a kraft parcel with a string, not a blank cream card (3:14)
         shot 39-44 SplitComparisonCard: the period pair recoloured with its mask, as in the story (washed out, 3:34)
  act 3  ep01-act03-v2.json -> ep01-act03-v3.json
         shot 01: chapter card ("3 · THE TALK")
         shot S_prism_world: no empty cream strip; Dalton's track and its label arrive with his words (6:14)
  act 7  ep01-act07.json -> ep01-act07-v2.json
         shot A_title_manchester: chapter card in the one style (was a boxed mono label)
Acts 4-6 keep their cards (the chosen style). Component changes: layers/ChapterCue.tsx (new), ChapterSlate variant
"cue", EarthFlyIn/KeywordPanel titleCue, SpectrumStrip tracks.lowerPanel, SourcePageStory wrap.parcel.
"""
import json, os

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../library")
def load(n): return json.load(open(os.path.join(LIB, "src/episodes", n)))
def save(a, n): json.dump(a, open(os.path.join(LIB, "src/episodes", n), "w"), indent=1, ensure_ascii=False)
def beat(a, bid): return next(x for x in a["beats"] if x["id"] == bid)
NOTE = " | fix pass (1 Dec 2026, First-Time Viewer): "

# ---- act 1
a1 = load("ep01-act01-v3.json")
rows = beat(a1, "14+15+16+17+18+19")["props"]["rows"]
friends = next(r for r in rows if r["name"] == "FRIENDS")
row_in = friends["atSec"]  # 3.98, on "friends"
for i, c in enumerate(friends["cells"]):
    c["fillSec"] = round(row_in + 0.37 + 0.3 * i, 2)  # land as the row settles; the tag still lands on "candle"
beat(a1, "01")["props"]["titleCue"] = {"text": "1 · THE FLOWER", "atSec": 0.2, "untilSec": 1.85, "x": 120, "y": 1000, "halo": True, "color": "#FFF8EC"}
a1["note"] += NOTE + "FRIENDS swatches land with the row; '1 · THE FLOWER' card over the fly-in."
save(a1, "ep01-act01-v4.json")

# ---- act 2
a2 = load("ep01-act02-v3.json")
beat(a2, "01")["props"].update({"index": "2", "title": "The odd one out", "variant": "cue"})
sps = beat(a2, "25+26+27+28+29+30+31+32+33+34+35+36+37+38")["props"]
sps["wrap"]["parcel"] = True
panel = next(p for p in beat(a2, "39+40+41+42+43+44")["props"]["panels"] if p["srcId"] == "SRC-037")
panel["multiply"] = "#B3262E"  # the mother's 'as red as a cherry' (the story's red state, SourcePageStory)
panel["mask"] = "public/assets/sources/period_stockings_flat_mask.png"
panel["label"] = "THE STOCKINGS · RECOLOURED"
a2["note"] += NOTE + "one chapter-card style; the wrap is a parcel; the comparison's stockings recoloured cherry red."
save(a2, "ep01-act02-v4.json")

# ---- act 3
a3 = load("ep01-act03-v2.json")
beat(a3, "01")["props"].update({"index": "3", "title": "The talk", "variant": "cue"})
sp = beat(a3, "S_prism_world")["props"]["overlay"]["spectrum"]
words_at = 11.19  # "little more than a shade" (the quote's first word)
sp["tracks"]["lowerPanel"] = False
sp["tracks"]["lowerAtSec"] = words_at
for f in sp["tracks"]["fills"]:
    if f["band"] == "red":
        f["atSec"] = words_at
for l in sp["labels"]:
    if l["text"] == "DALTON'S WORDS":
        l["atSec"] = words_at
a3["note"] += NOTE + "one chapter-card style; Dalton's track arrives with his words (no blank strip)."
save(a3, "ep01-act03-v3.json")

# ---- act 7
a7 = load("ep01-act07.json")
kp = beat(a7, "A_title_manchester")["props"]
old = kp.pop("labels")
assert len(old) == 1 and old[0]["text"].startswith("7"), old
kp["titleCue"] = {"text": old[0]["text"], "atSec": old[0]["atSec"], "untilSec": old[0]["untilSec"], "x": 210, "y": 440}
a7["note"] = (a7.get("note", "") + NOTE + "chapter card in the one style.").strip(" |")
save(a7, "ep01-act07-v2.json")
print("written: act01-v4, act02-v4, act03-v3, act07-v2")
