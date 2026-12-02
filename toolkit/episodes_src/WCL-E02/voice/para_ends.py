"""Heard tokens that end each script line of an act (for pace_even --para). usage: para_ends.py ACT WORDS.json"""
import sys, json, re, difflib
sys.argv += []
act, wj = int(sys.argv[1]), sys.argv[2]
S = json.load(open('/home/claude/toolkit/toolkit/episodes_src/WCL-E02/story/WCL-E02_script_v5.json'))
W = json.load(open(wj)); n = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
sw, ends = [], []
for l in S['lines']:
    if l['scene'] != act: continue
    ws = [n(w) for w in re.sub(r'\[[^\]]*\]', ' ', l['text']).replace('-', ' ').split() if n(w)]
    sw += ws; ends.append(len(sw) - 1)
hw = [n(w[0]) for w in W]
m = {}
for a, b, size in difflib.SequenceMatcher(None, sw, hw, autojunk=False).get_matching_blocks():
    for k in range(size): m[a + k] = b + k
out = []
for e in ends:
    k = e
    while k not in m and k > 0: k -= 1
    out.append(W[m[k]][0].strip())
print('|'.join(o for o in out if o.rstrip('"”').endswith(('.', '?', '!'))))
