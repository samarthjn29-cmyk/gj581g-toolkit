#!/usr/bin/env python3
"""WCL-E02 demonstration sampler D1 'the bench' (demonstration study, 2 Dec 2026; Sam: "unfortunately i can't shoot and
you will have to design the demonstrations here." -> "Sure." to building the bench sampler first).

Re-stages Ransome's 1844 test (Henry 1854 p. 202) on one drawn bench, with real cut-outs: the scarlet sealing wax and
the laurel leaf from episode 1 (Dalton 1798: the leaf matched red sealing wax). Order = demonstration study pattern 3
(real, then model, then real) and pattern 2 (the wrong idea first):
  1. the bench: scarlet and green placed together ("I did not omit to place scarlet and green together");
     a blue glass slides over them (Dalton's guess, a blue humour; SIMULATED filter): both go dark and alike;
     the guess is struck through; the blue glass leaves; a clear glass slides in: nothing changes (RE-STAGED);
  2. the real page: Henry 1854 p. 202, "perfectly pellucid and free from colour" and "as great as ever" marked;
  3. back to the bench: the clear watch-glass rests there, the episode's hero object.
Draft narration as subtitles only, NOT fact-checked (goes through Gate 0/1). Renders in build mode (VIS-077 is Planned).

Run from toolkit/library:  python3 ../episodes_src/WCL-E02/demo_bench/make_demo_bench.py
"""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "../../../library")
ROSE = "LOK-036"
WAX = {"srcId": "SRC-015", "file": "public/assets/sources/sealingwax_petrik_cutout.png", "size": [438, 497], "at": [835, 705], "w": 300, "rest": -6}
LEAF = {"srcId": "SRC-014", "file": "public/assets/sources/laurel_runicearth_leaf_cutout.png", "size": [800, 700], "at": [1110, 700], "w": 390, "rest": 4}
BLUE = [0.22, 0.42, 0.95]  # a blue filter's transmission (approximate: tagged SIMULATED)
GLASS = {"at": [968, 712], "rx": 380}

def chips(*groups):
    return {"chips": [{k: v for k, v in {"size": g.get("size", 60), "chips": g["chips"], "untilSec": g.get("untilSec"), "exitSec": 0.3}.items() if v is not None} for g in groups]}

BASE = ["VIS-077", "SRC-014", "SRC-015", "TXT-020", "MOT-001", "TXT-024", "VIS-078"]
S = []
# Episode 2 act 1's home style (Sam, 2 Dec 2026: "Go with the hand coloured engraving."): a hand-coloured medical-atlas
# engraving used as a world through the act: the eye in section opens it, the study wall stands behind the bench, the
# page lies on the engraved plate, the watch-glass closes it as Fig. 2. Vivid pigment washes (Sam: "not dull colors").
ENG = {"kind": "art", "art": "engraving"}
S.append({"id": "D0_eye", "start": 0.0, "end": 7.0, "component": "EngravingPlate", "assets": ["VIS-078", "TEX-005", "TXT-024"],
          "props": {"scene": "eye"},
          "overlay": chips({"size": 56, "chips": [{"text": "MANCHESTER · 1844", "atSec": 0.6, "x": 150, "y": 140}], "untilSec": 6.2},
                           {"size": 40, "chips": [{"text": "ILLUSTRATION", "atSec": 1.4, "x": 1500, "y": 140}], "untilSec": 6.2}),
          "focus": [980, 520]})
S.append({"id": "D1_bench", "start": 7.0, "end": 32.0, "component": "LabBench", "transitionIn": "ink", "transition": {"at": [980, 520]},
          "assets": BASE + ["TRN-005", "TEX-005"], "ground": dict(ENG, scene="study"),
          "props": {"tag": "RE-STAGED · DRAWN", "tagAtSec": 1.6, "wall": "ground", "style": "engraving",
                    "objects": [dict(WAX, atSec=0.4), dict(LEAF, atSec=1.0)],
                    "glasses": [dict(GLASS, tint=BLUE, inSec=4.2, outSec=11.6, frm="right",
                                     label={"text": "DALTON'S GUESS", "atSec": 4.9, "strikeSec": 10.2, "sub": "A BLUE HUMOUR · SIMULATED"}),
                                dict(GLASS, inSec=12.8, label={"text": "WHAT RANSOME FOUND", "atSec": 13.6, "sub": "1844 · RE-STAGED"})]},
          "overlay": chips({"size": 56, "chips": [{"text": "scarlet", "atSec": 1.2, "x": 640, "y": 900}, {"text": "green", "atSec": 1.8, "x": 1180, "y": 900}], "untilSec": 4.0},
                           {"size": 60, "chips": [{"text": "both go dark", "atSec": 6.6, "x": 1240, "y": 900, "accent": True}], "untilSec": 9.8},
                           {"size": 60, "chips": [{"text": "nothing changes", "atSec": 16.2, "x": 1200, "y": 900, "accent": True}], "untilSec": 23.8}),
          "focus": [968, 712]})
S.append({"id": "D1_page", "start": 32.0, "end": 43.0, "component": "PageStage", "transitionIn": "slide", "assets": ["VIS-072", "SRC-067", "TRN-007", "VIS-078", "TEX-005"],
          "ground": dict(ENG, scene="eye", caption=False, soften=0.35),
          "props": {"srcId": "SRC-067", "file": "public/assets/sources/henry1854_p202.jpg", "imgSize": [1600, 2804], "mode": "pan",
                    "cols": [180, 1600], "width": 1500, "frames": [{"atSec": 0, "y": 1313}, {"atSec": 5.0, "y": 2265}],
                    "highlights": [{"box": [555, 1282, 880, 62], "atSec": 1.0}, {"box": [1195, 2234, 372, 62], "atSec": 6.4}],
                    "source": "RANSOME · IN W. C. HENRY · 1854 · P. 202"},
          "focus": [960, 540]})
S.append({"id": "D1_kept", "start": 43.0, "end": 51.0, "component": "EngravingPlate", "transitionIn": "push", "assets": ["VIS-078", "TEX-005", "TXT-024", "TRN-006"],
          "props": {"scene": "glass"},
          "overlay": chips({"size": 60, "chips": [{"text": "the watch-glass", "atSec": 0.8, "x": 150, "y": 140}, {"text": "kept", "atSec": 3.2, "x": 150, "y": 230, "accent": True}]}),
          "focus": [960, 560]})

# the generator keeps "frm" readable in Python; the component's prop is "from"
for b in S:
    for g in b["props"].get("glasses", []):
        if "frm" in g:
            g["from"] = g.pop("frm")

ep = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-SAMPLER-E02-DEMO-BENCH-V3", "themeId": ROSE, "previewMode": True,
      "note": "E02 demonstration D1 (the bench), build preview: VIS-077 LabBench is Planned. Draft VO as subtitles, not fact-checked.",
      "audio": [], "beats": S}
out = os.path.join(LIB, "src/episodes/sampler-e02-demo-bench.json")
json.dump(ep, open(out, "w"), indent=1, ensure_ascii=False)

VO = [(0.4, 6.6, "Manchester, 1844. Dalton had asked for something no one had done before: open my eyes, and look."),
      (7.5, 10.9, "Ransome did something Dalton could never have done for himself."),
      (11.2, 16.8, "If Dalton was right, the fluid in his eye was tinted blue, and through blue, scarlet and green both turn dark."),
      (17.2, 19.4, "That was the guess."),
      (19.8, 24.0, "What Ransome found was clear."),
      (24.2, 31.6, "Through Dalton's own eye, scarlet and green looked as different as ever."),
      (32.4, 37.2, "In his words: perfectly pellucid and free from colour."),
      (37.6, 42.6, "The contrast of the colours was as great as ever."),
      (43.4, 50.4, "Whatever made Dalton see the world differently, it wasn't in the glass.")]
def ts(t): return f"{int(t//3600):02d}:{int(t%3600//60):02d}:{int(t%60):02d},{int(round(t%1*1000)):03d}"
open(os.path.join(HERE, "draft_vo_en.srt"), "w").write("\n".join(f"{i+1}\n{ts(a)} --> {ts(b)}\n{t}\n" for i, (a, b, t) in enumerate(VO)))
print("written", out)
