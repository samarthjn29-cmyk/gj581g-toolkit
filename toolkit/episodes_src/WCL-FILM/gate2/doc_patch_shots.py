import sys; sys.path.insert(0, "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2")
import json
sys.argv = ["x", "/home/claude/cut3", "", "", ""]
src = open("/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2/doc_cut.py").read()
__file__ = "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2/doc_cut.py"
exec(compile(src[:src.index("def build():")], "pre", "exec"))
m = json.load(open("/home/claude/cut3/doc_cut_meta.json"))
first = lambda i: sum(int(round(s["dur"] * FPS)) for s in m["shots"][:i])
def redo(i, render, src_lab, texts=()):
    dur = CUT[i + 1] - CUT[i]; n = int(round(dur * FPS)); NF[0] = first(i); sl = src_label(src_lab)
    assert n == int(round(m["shots"][i]["dur"] * FPS))
    for k in range(n):
        t = k / FPS; fr = over(render(t, dur), sl, 1.0); emit(fr)
    print("redid", i, first(i), first(i) + n, flush=True)
PUP = (960, 380)
w0, w1 = A(T.R_window2(False)), A(T.R_window2(True)); pad = np.pad(w0, ((200, 200), (0, 0), (0, 0)), mode="reflect"); pad1 = np.pad(w1, ((200, 200), (0, 0), (0, 0)), mode="reflect")
ts = wt("scarlet", 7.0) - CUT[1]
def win(t, d):
    dy = (540 - PUP[1]) * (1 - ease(t / 1.4)); a = pad + (pad1 - pad) * ease((t - ts) / 0.5); y0 = int(200 + dy)
    return Image.fromarray(a[y0:y0 + H].clip(0, 255).astype(np.uint8))
redo(1, win, "RECONSTRUCTION")
cands = [A(T.R_candle3(f)) for f in (0.96, 1.0, 1.04)]
def candf(t, d):
    v = 0.5 + 0.35 * np.sin(t * 7.1) + 0.15 * np.sin(t * 13.7 + 1); k = min(2, max(0, v * 2)); i0 = int(k); u = k - i0
    return blend(cands[i0], cands[min(2, i0 + 1)], u)
redo(16, candf, "RECONSTRUCTION")
d0, d1 = A(T.R_day3(False)), A(T.R_day3(True)); tsky = wt("sky", 105.0 + SHIFT) - CUT[20]
redo(20, lambda t, d: blend(d0, d1, ease((t - tsky) / 0.6)), "RECONSTRUCTION")
r0, r1 = A(T.R_red(False)), A(T.R_red(True)); trd = wt("red", 115.0 + SHIFT) - CUT[22]
redo(22, lambda t, d: blend(r0, r1, ease((t - trd) / 0.5)), "RECONSTRUCTION")
BOX = {1: [600, 975, 1320, 1015], 7: [560, 900, 1360, 1012], 16: [700, 965, 1220, 1005], 20: [560, 975, 1360, 1015], 22: [700, 975, 1220, 1015],
       8: [520, 810, 1400, 930], 10: [250, 660, 1650, 700], 25: [600, 830, 1320, 975]}
for i, b in BOX.items():
    m["shots"][i]["text"] = [t for t in m["shots"][i]["text"] if t["text"] != "caption"]
    m["shots"][i]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": m["shots"][i]["dur"], "box": b, "anim": "print"})
json.dump(m, open("/home/claude/cut3/doc_cut_meta.json", "w"), indent=1)
