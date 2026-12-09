#!/usr/bin/env python3
"""Sentence rhythm check for a narration script (LEMMiNO script study, 9 Dec 2026; Sam: "review the script writing
of Lemmino ... people appreciate the script too much in the comments").

Measured: LEMMiNO mean sentence 15.6-18.1 words, median 16-17, sentences of <=6 words 7-10%.
WCL-FILM v4 scored mean 7.5, median 6, <=6 words 50%: plain words had turned into fragments.

Usage: script-rhythm.py SCRIPT.json [--scene N ...] [--mode new|fix]
  new (default, for every script from the next video on):  mean 12-18, <=6-word share <= 25%, no run of 3+ fragments
                                                            (<=4 words) in a row outside a line tagged turn/task/handle
  fix (an already-recorded script being patched):          report only, exit 0
Quotes ("...") are excluded from the counts; lines whose notes or `kind` contain turn, task or handle may be short.
Exit 1 when a new-mode band fails.
"""
import sys, json, re, statistics as S

a = sys.argv[1:]
if not a:
    sys.exit(__doc__)
path = a[0]
mode = a[a.index("--mode") + 1] if "--mode" in a else "new"
scenes = [int(a[i + 1]) for i, x in enumerate(a) if x == "--scene"]
d = json.load(open(path))
L = d["lines"] if isinstance(d, dict) else d
if scenes:
    L = [l for l in L if l.get("scene") in scenes]

def exempt(l):
    t = " ".join(map(str, l.get("notes", []))) + " " + str(l.get("kind", ""))
    return bool(re.search(r"\b(turn|task|handle)\b", t, re.I))

sents = []  # (line id, words, exempt)
for l in L:
    txt = re.sub(r'"[^"]*"', " ", l.get("text", ""))
    txt = re.sub(r"\[[^\]]*\]", " ", txt)
    for s in re.split(r"(?<=[.?!])\s+", txt.strip()):
        n = len(s.split())
        if n:
            sents.append((l.get("id"), n, exempt(l)))
if not sents:
    sys.exit("no sentences")
N = [n for _, n, _ in sents]
mean, med = S.mean(N), S.median(N)
short = sum(n <= 6 for n in N) / len(N)
runs, cur = [], []
for lid, n, ex in sents:
    if n <= 4 and not ex:
        cur.append(lid)
    else:
        if len(cur) >= 3:
            runs.append(cur)
        cur = []
if len(cur) >= 3:
    runs.append(cur)
print(f"{path}: {len(N)} sentences, mean {mean:.1f}, median {med}, <=6 words {short:.0%}, >20 words {sum(n > 20 for n in N) / len(N):.0%}")
print(f"  fragment runs (3+ sentences of <=4 words): {len(runs)}")
for r in runs[:15]:
    print("   ", " ".join(dict.fromkeys(r)))
print("  reference: LEMMiNO mean 15.6-18.1, <=6 words 7-10%")
bad = []
if not 12 <= mean <= 18:
    bad.append(f"mean {mean:.1f} outside 12-18")
if short > 0.25:
    bad.append(f"<=6-word share {short:.0%} over 25%")
if runs:
    bad.append(f"{len(runs)} fragment runs")
if mode == "new" and bad:
    print("FAIL:", "; ".join(bad))
    sys.exit(1)
print("PASS" if not bad else "REPORT (fix mode): " + "; ".join(bad))
