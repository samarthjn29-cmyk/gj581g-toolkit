import sys; sys.path.insert(0, "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2")
import json
sys.argv = ["x", "/home/claude/cut3", "", "", ""]
src = open("/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2/doc_cut.py").read()
__file__ = "/home/claude/toolkit/toolkit/episodes_src/WCL-FILM/gate2/doc_cut.py"
exec(compile(src[:src.index("def build():")], "pre", "exec"))
m = json.load(open("/home/claude/cut3/doc_cut_meta.json"))
first = lambda i: sum(int(round(s["dur"] * FPS)) for s in m["shots"][:i])
blank = A(T.QUOTE([]))
T.BAKE = True
cards = {3: T.QUOTE(["Does the scarlet", "still look scarlet to him?"], kicker="MAKE YOUR GUESS"),
         9: T.QUOTE(["Where is the colour you see", "actually made?"], kicker="THE QUESTION"),
         12: T.CHAPTER("CHAPTER 1", "The flower that changed colour", "KENDAL · 1792"),
         24: T.QUOTE(["So who's right", "about this flower?"]),
         26: T.QUOTE(["“… except my brother who saw it", "in the same light as myself.”"], "JOHN DALTON · 1798", size=76, italic=True)}
T.BAKE = False
for i, card in cards.items():
    c = A(card); sh = m["shots"][i]; tx = [t for t in sh["text"] if t["kind"] in ("quote_card", "chapter_card")][0]
    a_, b_ = tx["t_in"], tx["t_out"]; n = int(round(sh["dur"] * FPS)); NF[0] = first(i)
    for k in range(n):
        emit(blend(blank, c, fade(k / FPS, a_, b_)))
    print("card", i, a_, b_, flush=True)
