#!/usr/bin/env python3
"""Harmony check for WCL-FILM frame sheets (rules: library/rules/WCL_FILM_HARMONY.md; Sam, 8 Dec 2026: rules, not one-frame
fixes). Reads the "harmony" block the generator writes in still_<shot>_<pct>.json (the 92% still of each shot).
  python3 scripts/lino-harmony-check.py STILLS_DIR
Exit 1 on any FAIL; an empty input FAILs."""
import glob, json, os, re, sys

D = sys.argv[1]
MAKERS = {"sketch", "carved", "figure", "reink", "words", "caption", "painting", "page", "ground", "photo", "sheet", "ringv42", "own", "clone"}
MARKS = re.compile(r"^(\w*_?flame|flame|pin|breath|thread|ring|rg|rgm|ring_[a-z]|hl|band|dark|tint|pane|inner|rule|blade|brayer|night|peel|key$|plan|map|tag_|cl\d|sub$|bt_|w_|w\d)")
GROUNDS = {"cream", "buff", "greygreen", "dusk", "cork", "lino", "night", "map"}       # v4.3 (A): quiet walls only
CANDLE_SHOTS = re.compile(r"candle")
TURNS = {"F1-A_kendal"}
fails, warns, n = [], [], 0
seq = []
for jp in sorted(glob.glob(os.path.join(D, "still_*_92.json"))):
    J = json.load(open(jp)); H = J.get("harmony")
    if not H: continue
    n += 1; sid = H["shot"]; ps = H["pieces"]; names = {p["name"] for p in ps}
    for p in ps:                                                                     # H1 one cut language
        if p["maker"] not in MAKERS and not MARKS.match(p["name"]):
            fails.append(f"H1 {sid}: {p['name']} made as '{p['maker']}', not through the cut language")
    if H["kind"] == "mat":
        st = H.get("ground_stock")                                                   # H2 fixed palette
        if st not in GROUNDS: fails.append(f"H2 {sid}: ground '{st}' is not on the palette")
        for p in ps:                                                                 # H3 pictures are objects
            if p["maker"] == "painting" and not p["framed"]: fails.append(f"H3 {sid}: picture {p['name']} is not framed")
        if not H.get("overgrain"): fails.append(f"H4 {sid}: no paper grain over the frame")
        if H["mat"] == "dark" and not any(CANDLE_SHOTS.search(x) for x in names): fails.append(f"H4 {sid}: dark mat without a candle scene")
        if H["mat"] == "sage" and sid not in TURNS: fails.append(f"H4 {sid}: sage mat outside a chapter turn")
        seq.append((sid, st))
    for p in ps:                                                                     # H5 one light
        if re.match(r"^candle$", p["name"]) and p["x"] is not None and p["x"] > 960:
            fails.append(f"H5 {sid}: the candle stands right of centre (x {p['x']}); light comes from the left")
    story = {tuple(c) for c in H.get("story_inks", [])}                              # H2b colour means meaning
    for p in ps:
        ink = p.get("ink")
        if ink and story:
            r_, g_, b_ = ink; chroma = max(ink) - min(ink)
            if chroma > 45 and tuple(ink) not in story:
                fails.append(f"H2 {sid}: {p['name']} printed in a saturated ink {tuple(ink)} that is not a story colour")
    for hd in H.get("held", []):                                                     # H9 held things meet the hand
        if hd["gap_px"] > 14: fails.append(f"H9 {sid}: {hd['item']} is {hd['gap_px']} px from {hd['holder']}'s fingertips (held things must touch the hand)")
    bt = [p for p in ps if p["name"].startswith("bt_")]                              # H6 type voices
    if len(bt) > 1: fails.append(f"H6 {sid}: {len(bt)} big-type moments in one shot")
    H["_bt"] = len(bt); seq_bt = H["_bt"]
    if H["kind"] == "mat" and not H.get("chart") and not H.get("ground_line") and not any(k in " ".join(names) for k in ("shelf", "sheet", "frame", "card", "page", "shade", "dalton", "john", "pot", "candle", "c0")):
        fails.append(f"H7 {sid}: nothing stands on a ground line (table, shelf, sill, the window's edge) and the shot is not a chart, page or picture")
    globals().setdefault("TOTAL_BT", 0); globals()["TOTAL_BT"] += len(bt)
if globals().get("TOTAL_BT", 0) > 4: fails.append(f"H6 film: {TOTAL_BT} big-type moments (at most 4)")
run = 1                                                                              # H8 pacing of grounds
for i in range(1, len(seq)):
    run = run + 1 if seq[i][1] == seq[i - 1][1] else 1
    if run > 3: fails.append(f"H8 {seq[i][0]}: fourth made shot in a row on '{seq[i][1]}'")
if n == 0: print("FAIL: no harmony blocks found (a gate with nothing to check never passes)"); sys.exit(1)
for f in fails: print("FAIL " + f)
for w in warns: print("WARN " + w)
print(f"\n{n} shots checked, {len(fails)} FAIL, {len(warns)} WARN" + ("" if fails else ": PASS"))
sys.exit(1 if fails else 0)
