"""act4_lines_timed.md: each script line of act 4 (story/WCL-E02_script_v6.json, scene 4) with start/end from Sam's word
times. Source take 04_page.mp3 (../voice/04_page_words.json copy of /tmp/a4/words.json['04_page']) holds the cut line a4-51
(after a4-09); four insert clips (a4-50b, a4-12b, a4-13b, a4-31b) are separate takes. Prints raw take times; assembly in assemble.py."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open("../story/WCL-E02_script_v6.json"))
L = [l for l in S["lines"] if l["scene"] == 4]
ALL = json.load(open("/tmp/a4/words.json"))
W = ALL["04_page"]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("colour", "color").replace("neighbour", "neighbor").replace("sceptic","skeptic").replace("speck","spec"))
INS = {"a4-50b", "a4-12b", "a4-13b", "a4-31b"}
seq = []
for l in L:
    if l["id"] in INS: continue
    seq.append(l)
    if l["id"] == "a4-09": seq.append({"id": "a4-51", "text": "The book is the DNA. The line is one short stretch of a gene.", "say": "The book is the DNA. The line is one short stretch of a gene.", "src": "", "pic": "CUT"})
import difflib
sim = lambda a, b: difflib.SequenceMatcher(None, a, b).ratio()
i = 0; res = {}
for l in seq:
    toks = [norm(t) for t in re.sub(r"\[[^\]]*\]", "", l["text"]).split() if norm(t)]
    tail = toks[-3:]
    e = i + len(toks) - 1
    best = None
    for j in range(max(e - 5, i), min(e + 6, len(W))):
        sc = sum(sim(norm(W[j - len(tail) + 1 + k][0]), tail[k]) for k in range(len(tail)) if j - len(tail) + 1 + k >= 0)
        sc -= 0.02 * abs(j - e)
        if best is None or sc > best[0]: best = (sc, j)
    j = best[1]
    res[l["id"]] = (W[i][1], W[j][2], i, j)
    print(f"{l['id']:7} {W[i][1]:7.2f} {W[j][2]:7.2f} sc{best[0]:.2f} w{i}-{j} n{len(toks)} {W[j][0]!r} | {l['say'][:50]}")
    i = j + 1
print("words used", i, "of", len(W))
json.dump(res, open("act4_take_times.json", "w"), indent=1)
