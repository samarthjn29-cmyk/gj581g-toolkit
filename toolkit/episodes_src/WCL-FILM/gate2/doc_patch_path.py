"""Replace shot 13 (the suspects) of the v3 cut with the animated path-of-colour diagram, in place, on 2 workers."""
import sys; G = "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2"; sys.path.insert(0, G)
from multiprocessing import Pool
sys.argv = ["x", "/home/claude/cut4", "", "", ""]
src = open(G + "/doc_cut3.py").read(); __file__ = G + "/doc_cut3.py"
exec(compile(src[:src.index("def build():")], "pre", "exec"))
I = 13; th = [wt("flower", 60.0), wt("light", 61.0), wt("fluid", 61.5), wt("two", 63.0), wt("more", 63.5)]; SPAN = (0.5, 1.4, 0.5, 0.9, 0.9)
F0 = sum(int(round((CUT[j + 1] - CUT[j]) * FPS)) for j in range(I)); N = int(round((CUT[I + 1] - CUT[I]) * FPS)); SL = src_label("RECONSTRUCTION · THE SUSPECTS")
def one(k):
    tt = CUT[I] + k / FPS
    fr = T.R_path({n: ease((tt - a) / s_) for n, a, s_ in zip(("flower", "light", "fluid", "q4", "q5"), th, SPAN)})
    NF[0] = F0 + k; emit(over(fr, SL, 1.0)); return k
if __name__ == "__main__":
    with Pool(2) as p:
        for k in p.imap_unordered(one, range(N)):
            if k % 30 == 0: print("frame", k, "/", N, flush=True)
    print("done", F0, F0 + N, flush=True)
