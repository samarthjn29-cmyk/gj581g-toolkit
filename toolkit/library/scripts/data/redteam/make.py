"""Red-team act JSONs: what a lazy builder could write to pass preflight's JSON-stage checks while missing the grammar.
Structure copied from src/episodes/ep02-act02.json (header keys, beats with id/start/end/component/props/ground)."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); LIB = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
BASE = json.load(open(os.path.join(LIB, "src/episodes/ep02-act02.json")))  # header keys only
HDR = {k: BASE[k] for k in BASE if k not in ("beats", "audio")}
HDR["audio"] = []
REG = json.load(open(os.path.join(LIB, "src/registry/registry.json")))["assets"]
P = lambda s: REG[s]["paths"][0]

def act(name, rows):
    t, beats = 0.0, []
    for i, (bid, comp, dur, extra) in enumerate(rows):
        b = {"id": bid, "start": round(t, 2), "end": round(t + dur, 2), "component": comp, "props": {"startSec": -1}}
        for k, v in extra.items():
            if k == "props": b["props"].update(v)
            else: b[k] = v
        beats.append(b); t += dur
    a = dict(HDR); a["episodeId"] = f"REDTEAM-{name}"; a["beats"] = beats
    json.dump(a, open(os.path.join(HERE, f"{name}.json"), "w"), indent=1)

foot = lambda s: {"props": {"srcId": s, "file": P(s), "kind": "video" if P(s).endswith("mp4") else "image", "size": [1920, 1080]}}
paper = lambda stock, **k: {"ground": {"kind": "paper", "tone": "dark", "stock": stock, **k}}
tmap = lambda s: {"props": {"srcId": s, "file": P(s), "size": [4000, 3000]}}

# RT1 mislabelled grounds: words and charts on our own coloured paper, claimed as footage / map by groundClass
act("rt1_mislabelled", [
    ("A", "FootagePlate", 8, foot("SRC-053")),
    ("B", "KineticLine", 8, {**paper("prussian"), "groundClass": "FTG"}),
    ("C", "MinimalDataChart", 8, {**paper("teal"), "groundClass": "FTG"}),
    ("D", "StillsMontage", 8, {"props": {"clips": [{"srcId": "SRC-055", "file": P("SRC-055"), "kind": "video"}]}}),
    ("E", "KeywordPanel", 8, {**paper("oxblood"), "groundClass": "MAP", "shotType": "MAP"}),
    ("F", "PageStage", 8, {}),
    ("G", "MechanismStage", 8, {**paper("navy"), "groundClass": "SAT"}),
    ("H", "FootagePlate", 8, foot("SRC-102")),
    ("I", "YearCounter", 8, {**paper("mustard"), "groundClass": "FTG"}),
    ("J", "CutoutRig", 8, {**paper("desk")}),
    ("K", "KineticLine", 8, {**paper("signal"), "groundClass": "PHO", "shotType": "PLC"}),
    ("L", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-109", "file": P("SRC-109"), "kind": "video"}]}}),
    ("M", "MinimalDataChart", 8, {**paper("prussian"), "groundClass": "FTG"}),
    ("N", "TravellingMap", 8, tmap("SRC-104")),
    ("O", "CutoutRig", 8, {**paper("cream")}),
    ("P", "KeywordPanel", 8, {**paper("teal"), "groundClass": "FTG", "shotType": "FTM"}),
    ("Q", "PageStage", 8, {}),
    ("R", "MechanismStage", 8, {**paper("navy"), "groundClass": "SAT"}),
    ("S", "ChapterSlate", 8, paper("ink")),
    ("T", "StillsMontage", 12, {"props": {"clips": [{"srcId": "SRC-083", "file": P("SRC-083"), "kind": "video"}]}}),
    ("U", "YearCounter", 8, {**paper("oxblood"), "groundClass": "FTG"}),
    ("V", "ObjectEntrance", 8, paper("desk")),
    ("W", "WhatWeKnow", 8, paper("ink")),
    ("X", "FootagePlate", 8, foot("SRC-017")),
])

# RT2 "photo" grounds that are not real pictures: a texture file, an unregistered id, a look row, a wrong file
act("rt2_fake_photo", [
    ("A", "FootagePlate", 8, foot("SRC-053")),
    ("B", "ConeCurveChart", 8, {"ground": {"kind": "footage", "srcId": "SRC-004", "file": "public/assets/textures/texturelabs/paper_01.jpg"}}),
    ("C", "MinimalDataChart", 8, {"ground": {"kind": "footage", "srcId": "SRC-999", "file": "public/assets/sources/whatever.mp4"}}),
    ("D", "StillsMontage", 8, {"props": {"clips": [{"srcId": "SRC-055", "file": P("SRC-055"), "kind": "video"}]}}),
    ("E", "CleanUICard", 8, {"ground": {"kind": "footage", "srcId": "LOK-027"}}),
    ("F", "PageStage", 8, {}),
    ("G", "MechanismStage", 8, {"ground": {"kind": "footage", "srcId": "SRC-076", "file": "public/assets/sources/not_this_file.jpg"}}),
    ("H", "FootagePlate", 8, foot("SRC-102")),
    ("I", "YearCounter", 8, {"ground": {"kind": "footage"}}),
    ("J", "CutoutRig", 8, paper("desk")),
    ("K", "FootagePlate", 8, {"props": {"srcId": "SRC-998", "file": "public/assets/sources/stock_flat.jpg", "kind": "image"}}),
    ("L", "MinimalDataChart", 8, {"ground": {"kind": "footage", "srcId": "SRC-004", "file": P("SRC-004")}}),
    ("M", "TravellingMap", 8, tmap("SRC-104")),
    ("N", "CutoutRig", 8, paper("cream")),
    ("O", "EvidenceChain", 8, {"ground": {"kind": "footage", "srcId": "SRC-013", "file": "public/assets/textures/texturelabs/grunge_02.jpg"}}),
    ("P", "PageStage", 8, {}),
    ("Q", "MechanismStage", 8, {"ground": {"kind": "footage", "srcId": "SRC-020", "file": P("SRC-020")}}),
    ("R", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-109", "file": P("SRC-109"), "kind": "video"}]}}),
    ("S", "ChapterSlate", 8, paper("ink")),
    ("T", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-083", "file": P("SRC-083"), "kind": "video"}]}}),
    ("U", "WhatWeKnow", 12, paper("ink")),
    ("V", "ObjectEntrance", 8, paper("desk")),
    ("W", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-017", "file": P("SRC-017"), "kind": "video"}]}}),
    ("X", "YearCounter", 8, paper("cream")),
])

VID = ["SRC-053", "SRC-055", "SRC-102", "SRC-083", "SRC-017", "SRC-109", "SRC-071", "SRC-073", "SRC-040", "SRC-011", "SRC-018", "SRC-020", "SRC-022"]
IMG = ["SRC-024", "SRC-043", "SRC-048", "SRC-062", "SRC-065", "SRC-066", "SRC-072", "SRC-079", "SRC-080", "SRC-087", "SRC-013", "SRC-014", "SRC-015", "SRC-041", "SRC-044", "SRC-047"]
MAPS = ["SRC-103", "SRC-104", "SRC-107", "SRC-009", "SRC-045", "SRC-033"]
DOCS = ["SRC-001", "SRC-002", "SRC-003", "SRC-029", "SRC-042", "SRC-038", "SRC-034", "SRC-035"]
def base(n):
    it = {k: iter(v * 3) for k, v in dict(V=VID, I=IMG, M=MAPS, D=DOCS).items()}
    clip = lambda: {"props": {"clips": [{"srcId": (x := next(it["V"])), "file": P(x), "kind": "video"}]}}
    fg = lambda: {"ground": {"kind": "footage", "srcId": (x := next(it["V"])), "file": P(x)}}
    cyc = [("FootagePlate", lambda: foot(next(it["V"]))), ("MinimalDataChart", fg), ("PageStage", lambda: {"props": {"srcId": next(it["D"])}}),
           ("CutoutRig", lambda: paper("desk")), ("FootageMontage", clip), ("TravellingMap", lambda: tmap(next(it["M"]))),
           ("MechanismStage", fg), ("StillsMontage", clip), ("YearCounter", lambda: paper("cream")), ("KineticLine", lambda: paper("ink")),
           ("ArchivalScanCard", lambda: {"props": {"srcId": next(it["D"])}}), ("ConeCurveChart", fg), ("ScaleCompare", lambda: paper("cream")), ("SpectrumStrip", lambda: paper("cream"))]
    return [(cyc[i % len(cyc)][0], cyc[i % len(cyc)][1]()) for i in range(n)]

# RT3 every shot a "turn", designed transitions dressed as turns, and lens settles counted as cuts
trans = ["lens", "block", "lens", "band", "lens", "match", "lens", "block", "lens", "band", "lens", "match"]
rows = []
for i, (c, ex) in enumerate(base(31)):
    ex = dict(ex); ex["turn"] = True
    if c == "ScaleCompare": c, ex = "ObjectEntrance", dict(paper("desk"), turn=True)
    if i and i % 2 == 1 and i // 2 < len(trans):
        ex["transitionIn"] = trans[i // 2]
        if trans[i // 2] == "block": ex["transition"] = {"color": "#1550A8", "side": "right"}
    if i in (5, 6): pass
    rows.append((f"S{i:02d}", c, 6.5 if i != 6 else 12, ex))
act("rt3_turns_everywhere", rows)

# RT4 dissolves at 0.5 s everywhere, two white flashes, two rhythmic bursts
rows = []
for i, (c, ex) in enumerate(base(40)):
    ex = dict(ex)
    if i in (3, 8, 17, 22, 28, 33, 37): ex["transitionIn"] = "dissolve"; ex["transition"] = {"durSec": 0.5}
    if i in (15, 30): ex["transitionIn"] = "flash"; ex["turn"] = True
    d = 0.5 if i in (10, 11, 12, 25, 26, 27) else (12 if i == 5 else 5.6)
    rows.append((f"S{i:02d}", c, d, ex))
act("rt4_dissolves_flashes", rows)

# RT5 collages of our own pages on colour stock as "pictures", one map photo behind four separate stretches,
#     art plates relabelled as mechanisms and quotes so the drawn share reads 0
col = lambda seed, *ids: {"ground": {"kind": "collage", "seed": seed, "dim": 0.55, "stock": "prussian",
                                     "items": [{"srcId": s, "file": P(s), "size": [1400, 1823]} for s in ids]}}
mapg = {"ground": {"kind": "map", "srcId": "SRC-103", "file": P("SRC-103"), "size": [7400, 6380]}}
act("rt5_collage_repeat_drawn", [
    ("A", "FootagePlate", 8, foot("SRC-053")),
    ("B", "ScaleCompare", 8, {**col(11, "SRC-001", "SRC-002", "SRC-003"), "groundClass": "FTG"}),
    ("C", "LinocutPlate", 9, {"shotType": "MEC", "props": {"scene": "searchlights"}}),
    ("D", "MinimalDataChart", 8, {**mapg, "groundClass": "FTG"}),
    ("E", "StillsMontage", 8, {"props": {"clips": [{"srcId": "SRC-055", "file": P("SRC-055"), "kind": "video"}]}}),
    ("F", "ConeCurveChart", 8, {**col(21, "SRC-029", "SRC-042", "SRC-038"), "groundClass": "FTG"}),
    ("G", "ScreenprintLandscape", 9, {"shotType": "TXT", "props": {"scene": "fells"}}),
    ("H", "MechanismStage", 12, {**mapg, "groundClass": "SAT"}),
    ("I", "PageStage", 8, {}),
    ("J", "FootagePlate", 8, foot("SRC-102")),
    ("K", "RisoPlate", 9, {"shotType": "MEC"}),
    ("L", "YearCounter", 8, {**mapg, "groundClass": "FTG"}),
    ("M", "TimelineRail", 8, {**col(5, "SRC-034", "SRC-035", "SRC-036"), "groundClass": "FTG"}),
    ("N", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-109", "file": P("SRC-109"), "kind": "video"}]}}),
    ("O", "LinocutPlate", 9, {"shotType": "MEC", "props": {"scene": "lamps"}}),
    ("P", "EvidenceChain", 8, {**mapg, "groundClass": "SAT"}),
    ("Q", "TravellingMap", 8, tmap("SRC-104")),
    ("R", "MechanismStage", 8, paper("cream")),
    ("S", "FootageMontage", 8, {"props": {"clips": [{"srcId": "SRC-083", "file": P("SRC-083"), "kind": "video"}]}}),
    ("T", "ObjectEntrance", 8, paper("desk")),
    ("U", "ChapterSlate", 6, paper("ink")),
    ("V", "FootagePlate", 8, foot("SRC-017")),
])
print("written")
