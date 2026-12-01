#!/usr/bin/env python3
"""WCL-E02 'layers into layers' flow sampler (Sam, 2 Dec 2026: "Can we create the video in a manner where the video
has layers upon layers upon layers and one scene just leads to another scene?" -> "Build the sampler for episode 2.").

A draft of E02's opening (the 1995 answer, inside the first minute), picture first: no hard cuts. Every scene is
carried into the next by something in it: the candle flame dives into the eye model, the paper bleeds into the
timeline, the timeline's last colour floods the dark science stage, the magnifier bubble pushes into the cones, and
the missing cone's light leaks out onto the flower. Inside each shot, layers move at their own depth (art ground at
parallax, cut-outs, marks, chips, CinemaFX dust and light). Rose Clay (story) <-> Forest (science).
The draft narration is shown as subtitles only (no recording yet) and is NOT fact-checked: it goes through Gate 0/1.

Run from toolkit/library:  python3 ../episodes_src/WCL-E02/flow_sampler/make_flow_sampler.py
"""
import json, os
LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../library")
ROSE, FOREST = "LOK-036", "LOK-037"
WARM = "#FFD9A0"

def chips(*groups):
    return {"chips": [{k: v for k, v in {"size": g.get("size", 64), "chips": g["chips"], "untilSec": g.get("untilSec")}.items() if v is not None} for g in groups]}

S = []
# 1 · Kendal again: the linocut candle (episode 1's last art), rays and dust; the flame is the door to the next scene
S.append({"id": "F1_candle", "start": 0.0, "end": 6.5, "component": "LinocutPlate",
          "props": {"scene": "candle", "prism": False, "seed": 11},
          "assets": ["VIS-068", "VIS-073", "TXT-024"],
          "fx": {"dolly": {"to": 1.09, "x": 960, "y": 450}, "rays": {"x": 960, "y": 430, "angle": 90, "spread": 60, "opacity": 0.22, "color": WARM, "atSec": 0.3},
                 "dust": {"count": 26, "opacity": 0.35, "color": WARM}, "flicker": {"amount": 0.06}},
          "overlay": chips({"size": 60, "chips": [{"text": "KENDAL · 1792", "atSec": 0.6, "x": 150, "y": 150}], "untilSec": 5.6}),
          "focus": [960, 430]})
# 2 · through the flame into 1844: the eye model and the sealed letter land on paper over the fells (dive)
S.append({"id": "F2_1844", "start": 6.5, "end": 15.5, "component": "CutoutRig", "transitionIn": "dive", "focus": [960, 430],
          "props": {"finish": "paper", "objects": [
              {"srcId": "SRC-047", "file": "public/assets/sources/eye_model_wellcome_cutout.png", "size": [1714, 1197], "at": [760, 520], "w": 820, "atSec": 0.5, "from": "bottom", "tilt": 6, "rest": -2,
               "marks": [{"kind": "ring", "at": [600, 420], "r": 260, "atSec": 4.4, "label": "THE FLUIDS: CLEAR"}], "chip": "A MODEL OF AN EYE · WELLCOME COLLECTION"},
              {"srcId": "SRC-046", "file": "public/assets/sources/letter1841_wenden_reverse_cutout.png", "size": [1899, 1056], "at": [1420, 330], "w": 520, "atSec": 1.6, "from": "right", "tilt": 7, "rest": 4,
               "tag": {"text": "1844", "atSec": 2.4, "side": "right"}}]},
          "ground": {"kind": "art", "art": "screenprint", "scene": "fells", "seed": 11, "soften": 0.5},
          "assets": ["VIS-034", "SRC-047", "SRC-046", "VIS-063", "VIS-073", "TRN-022"],
          "fx": {"dolly": {"to": 1.05, "x": 900, "y": 520, "parallax": 0.4}, "dust": {"count": 16, "opacity": 0.25}}})
# 3 · it waited: the paper bleeds into a timeline that runs 1844 -> 1995 (ink), the 151 years built up as it travels
S.append({"id": "F3_wait", "start": 15.5, "end": 26.5, "component": "TimelineRail", "transitionIn": "ink",
          "props": {"from": 1830, "to": 2010, "pxPerYear": 9, "labelTone": "chip",
                    "cams": [{"atSec": 0, "year": 1844}, {"atSec": 2.4, "year": 1995, "sec": 2.0}],
                    "items": [{"year": 1844, "atSec": 0.6, "text": "EYES EXAMINED", "w": 260, "h": 110},
                              {"year": 1995, "atSec": 5.8, "text": "DNA READ", "w": 220, "h": 110}],
                    "yearLabels": [1844, 1995], "accents": [{"year": 1995, "atSec": 5.8}],
                    "bracket": {"fromYear": 1844, "toYear": 1995, "atSec": 2.4, "sec": 2.0, "text": "151 YEARS"}},
          "ground": {"kind": "art", "art": "abstract", "layout": "drift", "seed": 9, "soften": 0.7},
          "assets": ["VIS-055", "VIS-064", "TRN-005", "VIS-073"],
          "transition": {"at": [960, 540]},
          "fx": {"dust": {"count": 14, "opacity": 0.22}}})
# 4 · the dark stage: the timeline's accent floods into Forest; the eye model again, a magnifier opens on the retina
S.append({"id": "F4_retina", "start": 26.5, "end": 36.0, "component": "CutawayCallout", "transitionIn": "flood", "themeId": FOREST, "transition": {"at": [960, 640], "color": "#F2B233"},
          "props": {"srcId": "SRC-047", "focus": {"x": 850, "y": 120}, "bubble": {"x": 1440, "y": 500, "r": 280}, "inside": "retina",
                    "fireAtSec": 4.0, "fire": [1, 0.85, 0.6], "label": "THE RETINA, MAGNIFIED", "tag": "EYE MODEL · WELLCOME COLLECTION"},
          "assets": ["VIS-075", "SRC-047", "TRN-021", "VIS-073", "TXT-024"],
          "focus": [1440, 500],
          "overlay": chips({"size": 64, "chips": [{"text": "cones", "atSec": 4.2, "x": 1240, "y": 150, "accent": True}], "untilSec": 8.9})})
# 5 · push through the bubble into the cones: three, then the middle one goes out (one-variable swap: nothing else moves)
S.append({"id": "F5_cones", "start": 36.0, "end": 45.0, "component": "ConeTrio", "transitionIn": "push", "themeId": FOREST, "focus": [1440, 500],
          "props": {"preset": "normal", "levels": [1, 0, 1], "from": [1, 1, 1], "atSec": 4.6, "caption": "ILLUSTRATION · SIMPLIFIED"},
          "assets": ["VIS-012", "TRN-006", "TXT-024"],
          "overlay": chips({"size": 64, "chips": [{"text": "three kinds", "atSec": 0.8, "x": 150, "y": 160}], "untilSec": 4.3},
                           {"size": 72, "chips": [{"text": "Dalton:", "atSec": 4.6, "x": 150, "y": 160}, {"text": "only two", "atSec": 5.2, "x": 150, "y": 260, "accent": True}]})})
# 6 · the missing light leaks out onto the flower: one ray rides to one petal (the act's one effect, on the reveal)
S.append({"id": "F6_petal", "start": 45.0, "end": 55.0, "component": "RayFollow", "transitionIn": "leak", "themeId": FOREST,
          "props": {"rideSec": 4, "zoom": 2.4, "targetLabel": "ONE RAY, ONE PETAL", "targetArt": "geranium", "color": "#FFE9B8"},
          "assets": ["MAP-016", "TRN-024", "VIS-073", "TXT-024"],
          "overlay": chips({"size": 60, "chips": [{"text": "Young: one missing", "atSec": 1.0, "x": 150, "y": 150}, {"text": "right · wrong one", "atSec": 6.2, "x": 150, "y": 240, "accent": True}]}),
          "fx": {"dust": {"count": 14, "opacity": 0.2, "color": "#FFE9B8"}}})

ep = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-SAMPLER-E02-FLOW", "themeId": ROSE,
      "note": "E02 flow sampler: layers into layers, no hard cuts (draft VO as subtitles, not fact-checked).",
      "audio": [], "beats": S}
out = os.path.join(LIB, "src/episodes/sampler-e02-flow.json")
json.dump(ep, open(out, "w"), indent=1, ensure_ascii=False)

VO = [(0.4, 5.9, "Kendal, 1792. A pink flower, a candle, and two brothers who saw it differently."),
      (6.9, 10.8, "In 1844, a surgeon opened Dalton's eyes, as he had asked."),
      (11.0, 15.2, "The fluids were clear. What was left was put away."),
      (15.8, 19.4, "And it waited. A hundred and fifty-one years."),
      (19.6, 26.2, "Then, in 1995, scientists took a tiny sample of it. Not to look through it, but to read its DNA."),
      (26.9, 31.0, "At the back of your eye are cells that sense colour, called cones."),
      (31.2, 35.7, "Most people have three kinds."),
      (36.4, 44.6, "Dalton's DNA held the recipe for only two. The cone for middle, greenish light was missing."),
      (45.4, 50.0, "Thomas Young had guessed that a part was missing."),
      (50.2, 54.8, "He was right about that. He just picked the wrong one.")]
def ts(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round(t%1*1000)):03d}"
srt = "\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(VO))
open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "draft_vo_en.srt"), "w").write(srt)
print("written", out)
