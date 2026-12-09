#!/usr/bin/env python3
"""Splice re-recorded passages into a chapter take at line boundaries (WCL-FILM v5 flow pass, 9 Dec 2026).

usage: splice_fix.py ORIG.wav ORIG_words.json FIX.wav FIX_words.json SCRIPT.json SCENE PLAN OUT_PREFIX
  PLAN: comma list of steps, applied in script order:
    f3-07:f3-09      replace the original's lines f3-07..f3-09 with the same lines from FIX
    +f3-15n@f3-15    insert FIX's line f3-15n after the original's line f3-15
Each script line is located in a take by aligning the take's word list to the script text (difflib on normalised
tokens), and every cut falls in the middle of the silence between two lines. Each FIX passage is level-matched to the
original (speech RMS over frames above -45 dBFS) and peak-limited at the original's peak, with 10 ms fades at the
seams. Writes OUT_PREFIX.wav and OUT_PREFIX_words.json (word times shifted to the joined file) and prints a seam table.
Re-check the result with medium.en against the script (precheck_voice.py or audit_clip.py) before use."""
import sys, json, re, difflib
import numpy as np, soundfile as sf
from num2words import num2words


def norm_tokens(text):
    out = []
    for w in re.findall(r"[A-Za-z0-9']+", text.replace("-", " ")):
        w = w.lower().strip("'")
        if w.isdigit(): out += re.findall(r"[a-z]+", num2words(int(w)).replace("-", " "))
        elif w: out.append(w)
    return out


def load_words(p):
    d = json.load(open(p)); d = d["words"] if isinstance(d, dict) else d
    return [(w[0].strip(), float(w[1]), float(w[2])) for w in d]


def line_spans(words, lines):
    """Return {line_id: (first_word_index, last_word_index)} for the lines found in this take."""
    wt = []; wi = []
    for k, (w, a, b) in enumerate(words):
        for t in norm_tokens(w): wt.append(t); wi.append(k)
    st = []; sl = []
    for lid, text in lines:
        for t in norm_tokens(text): st.append(t); sl.append(lid)
    sm = difflib.SequenceMatcher(None, st, wt, autojunk=False)
    hit = {}
    for blk in sm.get_matching_blocks():
        for j in range(blk.size):
            lid = sl[blk.a + j]; k = wi[blk.b + j]
            lo, hi = hit.get(lid, (k, k)); hit[lid] = (min(lo, k), max(hi, k))
    return hit


def cut_between(words, i_last, i_next, end_t):
    """Time in the middle of the silence after word i_last (before word i_next, or the take's end)."""
    a = words[i_last][2]; b = words[i_next][1] if i_next is not None and i_next < len(words) else end_t
    return (a + b) / 2


def rms_speech(x, sr):
    f = int(0.02 * sr); n = len(x) // f
    if n == 0: return 1e-9
    fr = x[:n * f].reshape(n, f); r = np.sqrt((fr ** 2).mean(1) + 1e-12)
    keep = r[r > 10 ** (-45 / 20)]
    return float(np.sqrt((keep ** 2).mean())) if len(keep) else float(r.mean())


def main(a):
    orig_w, orig_j, fix_w, fix_j, script, scene, plan, out = a
    xo, sr = sf.read(orig_w, dtype="float64"); xf, sr2 = sf.read(fix_w, dtype="float64")
    assert sr == sr2, "sample rates differ"
    if xo.ndim > 1: xo = xo.mean(1)
    if xf.ndim > 1: xf = xf.mean(1)
    wo, wf = load_words(orig_j), load_words(fix_j)
    S = json.load(open(script)); lines = [(l["id"], l.get("say") or l["text"]) for l in S["lines"] if str(l.get("scene")) == str(scene)]
    order = [lid for lid, _ in lines]
    so, sfx = line_spans(wo, lines), line_spans(wf, [(i, t) for i, t in lines])
    peak = float(np.abs(xo).max()); g = rms_speech(xo, sr)
    to_s = lambda t: int(round(t * sr))

    def orig_cut_before(lid):
        i = so[lid][0]; return cut_between(wo, i - 1, i, len(xo) / sr) if i > 0 else 0.0

    def orig_cut_after(lid):
        i = so[lid][1]; return cut_between(wo, i, i + 1, len(xo) / sr)

    def fix_piece(l0, l1):
        i0, i1 = sfx[l0][0], sfx[l1][1]
        t0 = cut_between(wf, i0 - 1, i0, len(xf) / sr) if i0 > 0 else 0.0
        t1 = cut_between(wf, i1, i1 + 1, len(xf) / sr)
        seg = xf[to_s(t0):to_s(t1)].copy()
        seg *= g / max(rms_speech(seg, sr), 1e-9)
        lim = 0.98 * peak; over = np.abs(seg) > lim
        if over.any(): seg = np.sign(seg) * np.minimum(np.abs(seg), lim)   # hard ceiling at the original's peak
        ws = [(w, a - t0, b - t0) for w, a, b in wf[i0:i1 + 1]]
        return seg, ws

    steps = []
    for s in plan.split(","):
        if s.startswith("+"):
            lid, after = s[1:].split("@"); steps.append(("ins", lid, after))
        else:
            l0, l1 = s.split(":"); steps.append(("rep", l0, l1))
    for st in steps:
        for lid in ([st[1], st[2]] if st[0] == "rep" else [st[1]]):
            if lid not in sfx: sys.exit(f"line {lid} not found in the fix take")
        for lid in ([st[1], st[2]] if st[0] == "rep" else [st[2]]):
            if lid not in so: sys.exit(f"line {lid} not found in the original take")
    # original timeline cut points
    events = []
    for st in steps:
        if st[0] == "rep": events.append((orig_cut_before(st[1]), orig_cut_after(st[2]), fix_piece(st[1], st[2]), st))
        else:
            t = orig_cut_after(st[2]); events.append((t, t, fix_piece(st[1], st[1]), st))
    events.sort(key=lambda e: e[0])
    fade = int(0.01 * sr); ramp = np.linspace(0, 1, fade)
    parts, words, t_out, pos, seams = [], [], 0.0, 0.0, []

    def add(seg, ws, src_t0):
        nonlocal t_out
        seg = seg.copy()
        if len(seg) > 2 * fade: seg[:fade] *= ramp; seg[-fade:] *= ramp[::-1]
        parts.append(seg)
        for w, a, b in ws: words.append([w, round(a - src_t0 + t_out, 3), round(b - src_t0 + t_out, 3)])
        t_out += len(seg) / sr

    for a, b, (seg, ws), st in events:
        add(xo[to_s(pos):to_s(a)], [w for w in wo if pos <= w[1] < a], pos)
        seams.append((st, round(t_out, 2))); add(seg, ws, 0.0); pos = b
    add(xo[to_s(pos):], [w for w in wo if w[1] >= pos], pos)
    y = np.concatenate(parts)
    sf.write(out + ".wav", y, sr, subtype="PCM_16"); json.dump(words, open(out + "_words.json", "w"))
    print(f"orig {len(xo)/sr:.2f}s -> {len(y)/sr:.2f}s, peak orig {20*np.log10(peak):.1f} dBFS, out {20*np.log10(np.abs(y).max()):.1f} dBFS")
    for st, t in seams: print("seam", st, "at", t, "s")


if __name__ == "__main__":
    if len(sys.argv) != 9: sys.exit(__doc__)
    main(sys.argv[1:])
