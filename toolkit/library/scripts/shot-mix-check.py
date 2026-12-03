#!/usr/bin/env python3
"""Shot-type mix, measured against the six channels (rules/CHANNEL_GRAMMAR.md table B, 3 Dec 2026).
Each shot gets a type from its component (scripts/grammar.py; beat-routing.md "Shot types"; a beat may set "shotType").
Share of the act's screen time per type, against the channels' pooled share (talking heads removed, since we have no
presenter): PASS inside pooled +/-15 points; WARN outside it but inside one channel's own range (name the channel);
FAIL outside both. Drawn plates (ILL) are reported against TOOLBOX hard rule 4 (about 15% at most).
usage: shot-mix-check.py ACT.json     exit 1 on any FAIL"""
import json, sys
from collections import defaultdict
from grammar import BANDS, shots, band_verdict, SHOT_NAMES

act = json.load(open(sys.argv[1])); S = shots(act); total = sum(s[4] for s in S) or 1
t = defaultdict(float)
for s in S: t[s[2]] += s[4]
fails, warns = [], []
for st, band in BANDS["shot"].items():
    share = 100 * t[st] / total; v = band_verdict(share, band)
    line = f"{SHOT_NAMES[st]:24} {share:5.1f}%  (channels pooled {band['pooled']:.0f}%, band {band['lo']:.0f}-{band['hi']:.0f}, one channel {band['ch_min']:.0f}-{band['ch_max']:.0f}) {v}"
    print(line)
    if v == "FAIL": fails.append(line)
    elif v == "WARN": warns.append(line)
ill = 100 * t["ILL"] / total
print(f"{SHOT_NAMES['ILL']:24} {ill:5.1f}%  (TOOLBOX hard rule 4: drawn art about 15% at most) {'FAIL' if ill > 17.5 else 'PASS'}")
if ill > 17.5: fails.append(f"drawn plates {ill:.0f}% of the act")
kinds = sum(1 for k in t if t[k] > 0)
print(f"shot types used: {kinds} (channels use 6-10 of the 11 in a 2-video sample)")
if kinds < 5: fails.append(f"only {kinds} shot types; the channels use 6-10")
for w in warns: print("WARN:", w)
for f in fails: print("FAIL:", f)
print(f"shot mix: {'FAIL' if fails else 'ok'}")
sys.exit(1 if fails else 0)
