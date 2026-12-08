"""Re-render the three AI shots of the v3 cut with the riso print, in place (frames in /home/claude/cut4/f)."""
import sys; G = "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2"; sys.path.insert(0, G)
import json
sys.argv = ["x", "/home/claude/cut4", "", "", ""]
src = open(G + "/doc_cut3.py").read(); __file__ = G + "/doc_cut3.py"
exec(compile(src[:src.index("def build():")], "pre", "exec"))
m = json.load(open("/home/claude/cut4/doc_cut_meta.json"))
first = lambda i: sum(int(round((CUT[j + 1] - CUT[j]) * FPS)) for j in range(i))   # as the build counted them
def redo(i, render, src_lab):
    dur = CUT[i + 1] - CUT[i]; n = int(round(dur * FPS)); NF[0] = first(i); sl = src_label(src_lab)
    for k in range(n): emit(over(render(k / FPS, dur), sl, 1.0))
    print("redid", i, first(i), first(i) + n, flush=True)
for i, name, cap_, dx, s1 in [(1, "surgeon_v41.png", "THE SURGEON LOOKS THROUGH THE EYE", 30, 1.05),
                               (18, "dalton_candle_v41.png", "DALTON AND THE GERANIUM, 1792", -34, 1.06),
                               (28, "friends_v41.png", "HE ASKS HIS FRIENDS", 30, 1.05)]:
    pl = ai_plate(name, cap_); dp = depth_of(pl)
    redo(i, lambda t, d, pl=pl, dp=dp, dx=dx, s1=s1: parallax(pl, dp, t, d, dx, 0, s1), "AI RECONSTRUCTION")
