#!/usr/bin/env python3
"""ch6 v2 voice (Sam, 13-14 Dec 2026): Sam's two takes UNTRIMMED, with his 8 re-recorded lines (06_fix_A..H) spliced in.
Every splice point sits in the middle of a silence measured on the audio (<= -45 dB for >= 0.25 s), never at word-file
times (v1's mistake: the word file has no real gaps, so its cuts clipped words). Word times are rebuilt by warping the
word file onto the measured silences (source parts) or spreading words over the measured speech (fix lines).
usage: splice_ch6.py TAKE_A.mp3 TAKE_B.mp3 FIX_DIR WORDS_A.json WORDS_B.json OLD_TIMELINE.json OUT_DIR"""
import json, subprocess, sys, re
import numpy as np
VA, VB, FIX, WA, WB, OLDTL, OUT = sys.argv[1:8]
SR = 48000
def load(p):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True)
    return np.frombuffer(r.stdout, np.float32).reshape(-1, 2).copy()
def silences(x, floor=-45, mn=0.25):
    m = x.mean(1); fr = int(0.03 * SR); db = 20 * np.log10(np.sqrt(np.convolve(m * m, np.ones(fr) / fr, "same")) + 1e-9)
    hop = int(0.01 * SR); q = db[::hop] <= floor; out = []; st = None
    for i, v in enumerate(q):
        if v and st is None: st = i
        if not v and st is not None:
            if (i - st) * 0.01 >= mn: out.append((st * 0.01, i * 0.01))
            st = None
    if st is not None: out.append((st * 0.01, len(q) * 0.01))
    return out
def words_of(p): w = json.load(open(p)); return w["words"] if isinstance(w, dict) else w
def warp_words(w, sil):
    """monotone piecewise-linear warp: word-file gaps are pinned to the nearest measured silence"""
    src, dst = [0.0], [0.0]
    for i in range(len(w) - 1):
        if w[i + 1][1] - w[i][2] > 0.1:
            g = min(sil, key=lambda s: abs((s[0] + s[1]) / 2 - (w[i][2] + w[i + 1][1]) / 2))
            if abs((g[0] + g[1]) / 2 - (w[i][2] + w[i + 1][1]) / 2) < 0.8 and g[0] > dst[-1] and w[i][2] > src[-1]:
                src += [w[i][2], w[i + 1][1]]; dst += [g[0] + 0.02, g[1] - 0.02]
    f = lambda t: float(np.interp(t, src, dst, right=None)) if t <= src[-1] else dst[-1] + (t - src[-1])
    return [[x[0], f(x[1]), f(x[2])] for x in w]
def spread(text, x):
    """fix line: words spread over the measured speech by length, skipping the measured pauses"""
    sil = [s for s in silences(x) if s[0] > 0.05 and s[1] < len(x) / SR - 0.05]
    m = x.mean(1); fr = int(0.03 * SR); db = 20 * np.log10(np.sqrt(np.convolve(m * m, np.ones(fr) / fr, "same")) + 1e-9)
    sp = np.where(db > -45)[0]; s0, s1 = sp[0] / SR, sp[-1] / SR
    segs, t = [], s0
    for a, b in sil: segs.append((t, a)); t = b
    segs.append((t, s1))
    toks = text.split(); L = [len(re.sub(r"\W", "", k)) + 1 for k in toks]
    # assign tokens to segments at sentence/comma breaks when counts match, else spread over all speech
    groups = re.split(r"(?<=[.,?!])\s+", text.strip())
    out = []
    if len(groups) == len(segs):
        for (a, b), g in zip(segs, groups):
            gt = g.split(); gl = [len(re.sub(r"\W", "", k)) + 1 for k in gt]; c = a
            for k, l in zip(gt, gl): d = (b - a) * l / sum(gl); out.append([k, c, c + d]); c += d
    else:
        tot = sum(b - a for a, b in segs); c_len = 0; Ls = sum(L)
        def at(frac):
            r = frac * tot
            for a, b in segs:
                if r <= b - a: return a + r
                r -= b - a
            return segs[-1][1]
        for k, l in zip(toks, L): out.append([k, at(c_len / Ls), at((c_len + l) / Ls)]); c_len += l
    return out
FIXTEXT = {
 "A": "Young guessed Dalton had lost his red-catching cone, the long-wave one. The DNA says no. Not red. Green.",
 "B": "The second came in 1995, from a team in London and Cambridge. David Hunt's name is first on their paper.",
 "C": "So open the long book at the L and M page. In a normal sample, both genes show up. L, then M.",
 "D": "Dalton's sample. L shows up. And M? Nothing.",
 "E": "To be fair to Young, Dalton himself said reds looked odd to him, so red was a fair guess. And Dalton's own descriptions fit \"missing green\" at least as well.",
 "F": "With two numbers instead of three, colours that look different to you can give him the same pair of numbers. To him they're one colour. They fold onto one simpler scale. Call it the fold.",
 "G": "Verdict on the cones? They explain Dalton's colours.",
 "H": "Stray DNA can add a gene. It can't easily delete one."}
# breaths added inside Sam's own measured pauses (adding silence never clips): line A's turn
BREATH = {"A": {1: 0.9, 2: 0.7}}            # pause index inside the fix take -> new length (s)
TAIL = {"A": 0.8}                           # silence after the line
def find(w, seq, after=0):
    for i in range(after, len(w) - len(seq) + 1):
        if [x[0] for x in w[i:i + len(seq)]] == seq: return i
    raise SystemExit(f"not found {seq}")
WAw, WBw = words_of(WA), words_of(WB)
SPANS = {"06a": [("B", find(WAw, ["The", "second", "came"]), "paper."), ("H", find(WAw, ["Stray", "DNA"]), "vanish."),
                 ("C", find(WAw, ["So", "open", "that"]), "M."), ("D", find(WAw, ["Dalton's", "page."]), "Nothing."),
                 ("A", find(WAw, ["Young", "bet"]), "Green."), ("E", find(WAw, ["To", "be", "fair,"]), "old.")],
         "06b": [("F", find(WBw, ["With", "only", "two"]), "fold."), ("G", find(WBw, ["Verdict"]), "Dalton.")]}
LINES_OF = {"A": ["f6a-23", "f6a-24"], "B": ["f6a-05"], "C": ["f6a-18", "f6a-19"], "D": ["f6a-20"], "E": ["f6a-28"],
            "F": ["f6b-06", "f6b-07"], "G": ["f6b-22"], "H": []}
log = {}
for key, path, w in (("06a", VA, WAw), ("06b", VB, WBw)):
    x = load(path); sil = silences(x); ww = warp_words(w, sil)
    pieces, words, pos, t_out = [], [], 0.0, 0.0
    for L, i, last in SPANS[key]:
        j = next(k for k in range(i, len(w)) if w[k][0] == last)
        ws, we = ww[i][1], ww[j][2]
        pre = min([s for s in sil if s[1] <= ws + 0.15], key=lambda s: abs(s[1] - ws))
        post = min([s for s in sil if s[0] >= we - 0.15], key=lambda s: abs(s[0] - we))
        c0, c1 = (pre[0] + pre[1]) / 2, (post[0] + post[1]) / 2
        seg = x[int(pos * SR):int(c0 * SR)]; pieces.append(seg)
        words += [[a, b - pos + t_out, c - pos + t_out] for a, b, c in ww if b >= pos - 0.01 and c <= c0 + 0.01]
        t_out += len(seg) / SR
        fx = load(f"{FIX}/06_fix_{L}.mp3"); fs = silences(fx); fwords = spread(FIXTEXT[L], fx)
        m = fx.mean(1); sp = np.where(np.abs(m) > 10 ** (-45 / 20))[0]; a0, a1 = sp[0] / SR, sp[-1] / SR
        inner = [s for s in fs if s[0] > a0 and s[1] < a1]; parts, ft, shift = [], [], []
        cur = a0; add = 0.0
        for k, (s_a, s_b) in enumerate(inner):
            parts.append(fx[int(cur * SR):int(((s_a + s_b) / 2) * SR)])
            newlen = BREATH.get(L, {}).get(k)
            if newlen and newlen > s_b - s_a: z = newlen - (s_b - s_a); parts.append(np.zeros((int(z * SR), 2), np.float32)); shift.append(((s_a + s_b) / 2, z))
            cur = (s_a + s_b) / 2
        parts.append(fx[int(cur * SR):int((a1 + 0.05) * SR)])
        lead = np.zeros((int(0.2 * SR), 2), np.float32); tail = np.zeros((int(TAIL.get(L, 0.2) * SR), 2), np.float32)
        body = np.concatenate([lead] + parts + [tail])
        def fmap(t): return t - a0 + 0.2 + sum(z for c, z in shift if t > c)
        words += [[a, fmap(b) + t_out, fmap(c) + t_out] for a, b, c in fwords]
        log[L] = dict(take=key, cut=[round(c0, 3), round(c1, 3)], pre_sil=pre, post_sil=post, fix_len=round(len(body) / SR, 2), at_out=round(t_out, 3))
        pieces.append(body); t_out += len(body) / SR; pos = c1
    seg = x[int(pos * SR):]; pieces.append(seg)
    words += [[a, b - pos + t_out, c - pos + t_out] for a, b, c in ww if b >= pos - 0.01]
    y = np.concatenate(pieces)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", f"{OUT}/{key}_v2.wav"], input=y.astype(np.float32).tobytes())
    json.dump(words, open(f"{OUT}/{key}_v2_words.json", "w"))
    log[key] = round(len(y) / SR, 2)
json.dump(log, open(f"{OUT}/splice_log.json", "w"), indent=1)
print(json.dumps(log, indent=1))
