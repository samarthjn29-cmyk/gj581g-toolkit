#!/usr/bin/env python3
"""Tally specificity codes (study/SPECIFICITY_CODING.md) per channel and for our acts; agreement on shared sheets."""
import glob, collections, sys, os, json
D = sys.argv[1] if len(sys.argv) > 1 else '/home/claude/codes'
CH = {'HT': 'Howtown', 'PE': 'Phil Edwards', 'PM': 'PolyMatter', 'SP': 'Search Party', 'VX': 'Vox', 'OA': 'OURS (WCL-E02 acts 1-2)'}
by_coder = {}; rows = {}
for f in sorted(glob.glob(f'{D}/[A-Z].txt')):
    g = os.path.basename(f)[0]; by_coder[g] = {}
    for line in open(f):
        p = line.split()
        if len(p) < 2: continue
        key, spec, dev = p[0], p[1], (p[2] if len(p) > 2 else '-')
        by_coder[g][key] = (spec, dev); rows.setdefault(key, []).append((g, spec, dev))
# agreement on keys coded by more than one coder
multi = {k: v for k, v in rows.items() if len(v) > 1}
agree = sum(1 for v in multi.values() if len({s for _, s, _ in v}) == 1)
print(f"shared frames {len(multi)}, all coders agree on SPEC for {agree} ({100*agree/max(1,len(multi)):.0f}%)")
# final code: majority, ties -> first
final = {}
for k, v in rows.items():
    c = collections.Counter(s for _, s, _ in v).most_common(1)[0][0]
    devs = set(); [devs.update(d.split(',')) for _, s, d in v if s == c]; devs.discard('-')
    final[k] = (c, devs)
json.dump({k: [s, sorted(d)] for k, (s, d) in final.items()}, open(f'{D}/final.json', 'w'))
def tally(keys):
    n = len(keys); sc = collections.Counter(final[k][0] for k in keys)
    pic = [k for k in keys if final[k][0] in 'SGD']; np_ = max(1, len(pic))
    dv = collections.Counter(d for k in keys for d in final[k][1])
    return n, {c: round(100 * sc[c] / n) for c in 'SGDHTX'}, round(100 * sum(final[k][0] == 'S' for k in pic) / np_), round(100 * sum(final[k][0] == 'G' for k in pic) / np_), {d: round(100 * dv[d] / n) for d in 'ndmak'}
print("\n| who | frames | S | G | D | H | T | X | S of pictures | G of pictures | name dev | date dev | map | archival | marks |\n|---|" + "---|" * 14)
groups = collections.defaultdict(list)
for k in final: groups[k[:2]].append(k)
vids = collections.defaultdict(list)
for k in final: vids[k.split('_')[0]].append(k)
allch = [k for k in final if not k.startswith('OA')]
for code in ['HT', 'PE', 'PM', 'SP', 'VX', None, 'OA']:
    keys = allch if code is None else groups[code]; name = 'SIX-CHANNEL SAMPLE (5 channels coded)' if code is None else CH[code]
    n, s, sp, gp, dv = tally(keys)
    print(f"| {name} | {n} | {s['S']}% | {s['G']}% | {s['D']}% | {s['H']}% | {s['T']}% | {s['X']}% | **{sp}%** | **{gp}%** | {dv['n']}% | {dv['d']}% | {dv['m']}% | {dv['a']}% | {dv['k']}% |")
print("\nper video, S and G share of picture frames (S/G/D):")
for v in sorted(vids):
    n, s, sp, gp, dv = tally(vids[v]); print(f"  {v}: {n} frames, S {sp}% G {gp}% of pictures")
