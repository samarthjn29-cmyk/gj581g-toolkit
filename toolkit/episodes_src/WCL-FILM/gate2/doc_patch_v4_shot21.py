import sys, json; G = "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2"; sys.path.insert(0, G)
sys.argv = ["x", "/home/claude/cut5", "", "", ""]
src = open(G + "/doc_cut4.py").read(); __file__ = G + "/doc_cut4.py"
exec(compile(src[:src.index("def build():")], "pre", "exec"))
NF[0] = sum(int(round((CUT[j + 1] - CUT[j]) * FPS)) for j in range(21))
E = T.SRC + "engr/"; qm = T.cover(E + "met744469_quakers_meeting_1809.jpg", (60, 60, 2340, 1720)); qmd = depth_of(qm)
SPL21 = CUT[21] + 2.4
run_seg(21, CUT[21], SPL21, "painting", lambda t, d: parallax(qm, qmd, t, d, 30, 0, 1.03), move={"kind": "drift", "scale": [1, 1.03], "shift_px": [30, 0], "rot": 0}, src="QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809", scale="wide", extra={"src_file": "quakers"})
run_seg(21, SPL21, CUT[22], "painting", lambda t, d: cam(qm, 2.3 + 0.1 * ease(t / d), 1450, 860), move=PUSH(1.04), src="QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809", scale="detail", extra={"detail_of": "quakers"})
m = json.load(open("/home/claude/cut5/doc_cut_meta.json")); new = META["shots"]
idx = [i for i, s in enumerate(m["shots"]) if s["id"] in ("D21", "D21b")]; m["shots"][idx[0]:idx[-1] + 1] = new
for s in m["shots"]:
    for tx in s.get("text", []):
        if s["id"] == "D13" and tx["text"] == "caption": tx["box"] = [160, 730, 1760, 812]
json.dump(m, open("/home/claude/cut5/doc_cut_meta.json", "w"), indent=1); print("frames to", NF[0])
