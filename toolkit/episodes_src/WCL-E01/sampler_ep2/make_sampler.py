"""Episode-2 look sampler (Sam, 30 Nov 2026: "Build the sampler here").

Act 1 of WCL-E01 (0-70.75 s, Sam's locked voice) re-dressed in the two textured themes:
  LOK-036 Rose Clay (story, pages, the past)  <->  LOK-037 Forest (science, the eye, data)
with art plates as the default ground, VIS-073 CinemaFX (dolly/parallax, rack, rays, dust, flare, flicker),
art-as-transition (TornPaper, InkBleed, LightLeak) and art<->real joins (screenprint bloom dives into the
real geranium photo; the real candle match-cuts into the linocut candle for the tail).

Run from toolkit/library:  python3 ../episodes_src/WCL-E01/sampler_ep2/make_sampler.py
"""
import copy, json, os

LIB = os.path.join(os.path.dirname(__file__), "..", "..", "..", "library")
SRC = os.path.join(LIB, "src/episodes/ep01-act01-v3.json")
OUT = os.path.join(LIB, "src/episodes/sampler-ep2.json")
CUT = 70.75   # end of shot 23 (candle, "a silly question?")
TAIL = 3.5    # art tail after the cut

a = json.load(open(SRC))
beats = {b["id"]: copy.deepcopy(b) for b in a["beats"]}
ROSE, FOREST = "LOK-036", "LOK-037"
WARM = "#FFD9A0"


def add(b, *ids):
    for i in ids:
        if i not in b["assets"]:
            b["assets"].append(i)


def fx(b, **spec):
    b["fx"] = spec
    add(b, "VIS-073")


out = []

# 01 globe fly-in: a few motes only, the map must read
b = beats["01"]
fx(b, dust={"count": 14, "opacity": 0.22})
out.append(b)

# 02-04 the candle-lit room in Kendal: rays from the flame, dust in the light, a breathing flicker
b = beats["02+03+04"]
fx(b, rays={"x": 950, "y": 290, "angle": 90, "spread": 300, "opacity": 0.15, "color": WARM, "atSec": 0.4},
   dust={"count": 26, "opacity": 0.4, "color": WARM}, flicker={"amount": 0.06})
out.append(b)

# 05-07 the geranium: a slow dolly in, motes
b = beats["05+06+07"]
fx(b, dolly={"to": 1.05, "x": 1100, "y": 520}, dust={"count": 18, "opacity": 0.3})
out.append(b)

# 08-10 the 1794 page by day: the pink-geranium screenprint softened under the page, the page dollies, the art
# moves at 0.4 of it (a world behind the paper)
b = beats["08+09+10"]
b["ground"] = {"kind": "art", "art": "screenprint", "scene": "bloom", "seed": 11, "soften": 0.5, "veil": "none",
               "bloomX": 1560, "bloomY": 760, "bloomSize": 300}
add(b, "VIS-063")
fx(b, dolly={"to": 1.04, "x": 700, "y": 520, "parallax": 0.4}, dust={"count": 16, "opacity": 0.28})
out.append(b)

# 11-13 "tonight, by the candle": the linocut candle under the page, torn-paper join from the day page
b = beats["11+12+13"]
b["transitionIn"] = "tear"
b.pop("transition", None)
add(b, "TRN-026")
b["ground"] = {"kind": "art", "art": "linocut", "scene": "candle", "prism": False, "seed": 11, "soften": 0.45}
add(b, "VIS-068")
fx(b, dolly={"to": 1.035, "x": 760, "y": 560, "parallax": 0.45},
   rays={"x": 1500, "y": 300, "angle": 110, "spread": 50, "opacity": 0.18, "color": WARM, "atSec": 0.6},
   flicker={"amount": 0.05})
out.append(b)

# 14-19 the swatch rows: the theme turns to Forest through the red flood (science, data). No art behind data.
b = beats["14+15+16+17+18+19"]
b["themeId"] = FOREST
add(b, FOREST)
out.append(b)

# 20 "who's right?": the geranium as a Forest-mood screenprint (art), the light breathing on it
b = beats["20"]
b["component"] = "ScreenprintLandscape"
b["props"] = {"scene": "bloom", "seed": 7, "soften": 0, "veil": "none", "bloomX": 1033, "bloomY": 552, "bloomSize": 330}
b["themeId"] = FOREST
b["groundInTheme"] = True
b["transitionIn"] = "ink"
b["transition"] = {"at": [1240, 860]}
b["assets"] = [x for x in b["assets"] if x not in ("VIS-016", "SRC-013", "TRN-006")] + ["VIS-063", "TRN-005", FOREST]
fx(b, dolly={"to": 1.06, "x": 1033, "y": 552}, dust={"count": 20, "opacity": 0.35},
   rays={"x": 1033, "y": 300, "angle": 95, "spread": 40, "opacity": 0.16, "atSec": 0.2})
out.append(b)

# 21 art -> real: the dive lands in the real photograph, the lens racks from soft to sharp
b = beats["21"]
b["themeId"] = FOREST
add(b, FOREST)
fx(b, rack={"atSec": 0.15, "from": 7, "to": 0, "sec": 0.9})
out.append(b)

# 22 halftone moire, 22b your screen: Forest, a flare when "not one of them is pink" lands
for k in ("22", "22b"):
    b = beats[k]
    b["themeId"] = FOREST
    add(b, FOREST)
    out.append(b)
fx(beats["22b"], flare={"atSec": 9.55, "y": 520, "sec": 1.3}, dust={"count": 12, "opacity": 0.2})

# 23 back to Rose Clay and to candlelight through a light leak
b = beats["23"]
b["transitionIn"] = "leak"
b.pop("transition", None)
b["assets"] = [x for x in b["assets"] if x != "TRN-013"] + ["TRN-024"]
fx(b, rays={"x": 955, "y": 300, "angle": 90, "spread": 300, "opacity": 0.15, "color": WARM},
   dust={"count": 22, "opacity": 0.38, "color": WARM}, flicker={"amount": 0.07})
out.append(b)

# tail: real -> art. The real flame match-cuts into the linocut candle; the camera keeps moving in
tail = {"id": "tail", "beats": [], "start": CUT, "end": round(CUT + TAIL, 2), "component": "LinocutPlate",
        "props": {"scene": "candle", "prism": False, "seed": 11}, "transitionIn": "match", "focus": [960, 470],
        "assets": ["VIS-068", "TRN-015", "LOK-010", "MOT-002"]}
fx(tail, dolly={"to": 1.07, "x": 960, "y": 470},
   rays={"x": 960, "y": 430, "angle": 90, "spread": 60, "opacity": 0.22, "color": WARM, "atSec": 0.3},
   dust={"count": 22, "opacity": 0.35, "color": WARM}, flicker={"amount": 0.06})
out.append(tail)

s = copy.deepcopy(a)
s["episodeId"] = "WCL-SAMPLER-EP2"
s["themeId"] = ROSE
s["motionBlur"] = 6  # 12 samples over the WebGL globe crashed Chrome at the 01->02 match cut
s["note"] = ("Episode-2 look sampler (Sam, 30 Nov 2026: 'Build the sampler here'): act 1 0-70.75 s in LOK-036 Rose "
             "Clay / LOK-037 Forest, art-first grounds, VIS-073 CinemaFX. Generated by sampler_ep2/make_sampler.py. "
             "Not for upload.")
s["beats"] = out
# the voice stops after "...a silly question?"; the tail is picture and music only
s["voice"] = dict(s["voice"], endSec=CUT + 0.1, fadeOutSec=0.15)
audio = [c for c in a["audio"] if c["atSec"] < CUT - 0.1]
# sounds for the new joins: the tear, the ink, the leak, the match into the tail
audio += [
    {"id": "SFX-024", "file": "public/sfx/kit/whoosh/air_swish_v1.wav", "atSec": CUT - 0.05, "volumeDb": -22.0},
]
s["audio"] = sorted(audio, key=lambda c: c["atSec"])
json.dump(s, open(OUT, "w"), indent=1, ensure_ascii=False)
print("wrote", OUT, len(out), "shots,", s["beats"][-1]["end"], "s,", len(s["audio"]), "cues")
