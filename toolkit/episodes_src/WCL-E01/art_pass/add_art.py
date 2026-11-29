#!/usr/bin/env python3
"""Art pass on WCL-E01 acts 1-2 (Sam, 29 Nov 2026: "Update act 1 and act 2 for this new art.").
Writes src/episodes/ep01-act01-v3.json and ep01-act02-v3.json from the locked v2 files; only grounds change, so the
locked mixes are re-used as they are (no sound, timing or word changes).
  act 1, shot 39  EpisodeCard "The Man Who Saw Pink"  -> screenprint bloom (pink geranium), flower right, title on a left veil
  act 2, shot 10+11 KineticLine "A diary of the weather" -> screenprint fells (the wave sky reads as weather), softened
  act 2, shot 55+56 KineticLine "Picture it from the inside." (iris in) -> abstract plate "pool" (nested discs), softened
"""
import json, os
LIB = os.path.join(os.path.dirname(__file__), "../../../library")
def load(n): return json.load(open(os.path.join(LIB, "src/episodes", n)))
def save(a, n): json.dump(a, open(os.path.join(LIB, "src/episodes", n), "w"), indent=1, ensure_ascii=False)

def put(beat, ground, aid, drop=None):
    beat["ground"] = ground
    if drop and drop in beat["assets"]: beat["assets"].remove(drop)
    if aid not in beat["assets"]: beat["assets"].append(aid)

a1 = load("ep01-act01-v2.json")
b = next(x for x in a1["beats"] if x["id"] == "39")
put(b, {"kind": "art", "art": "screenprint", "scene": "bloom", "seed": 11, "veil": "left", "bloomX": 1520, "bloomY": 820, "bloomSize": 270}, "VIS-063")
a1["note"] = (a1.get("note", "") + " | v3 (29 Nov 2026): art pass, episode card on the pink-geranium screenprint.").strip(" |")
save(a1, "ep01-act01-v3.json")

a2 = load("ep01-act02-v2.json")
b = next(x for x in a2["beats"] if x["id"] == "10+11")
put(b, {"kind": "art", "art": "screenprint", "scene": "fells", "seed": 11, "soften": 0.3, "veil": "left"}, "VIS-063", drop="LOK-029")
b = next(x for x in a2["beats"] if x["id"] == "55+56")
put(b, {"kind": "art", "art": "abstract", "layout": "pool", "seed": 5, "soften": 0.42}, "VIS-064", drop="LOK-029")
a2["note"] = (a2.get("note", "") + " | v3 (29 Nov 2026): art pass, weather diary on the fells screenprint, 'Picture it from the inside' on the pool plate.").strip(" |")
save(a2, "ep01-act02-v3.json")
print("written")
