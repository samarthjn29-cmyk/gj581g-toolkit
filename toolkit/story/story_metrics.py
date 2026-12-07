#!/usr/bin/env python3
"""Story metrics (7 Dec 2026, Sam: "Do the streamlining suggestion here"), the automatic check for rule R7 of
styles/STORYTELLING_SIX_CHANNELS_2026-12-07.md. Prints, per act and for the episode, at 160 wpm:
  questions per minute      R1  channels median 0.3 (0.08-0.57)  limit 0.6, at most ONE question in the act's last 3 lines
  reversals per minute      R2  channels median 0.25 (0.10-0.45) limit 0.4   (But / Except / Then came / Yet / Until at a sentence start)
  jokes per minute          R3  channels median 0.2 (0-0.45)     limit 0.5   (lines whose emotion tag is a joke tag, see JOKE_TAGS)
  tagged lines per minute   info only (any emotion tag; the older studies counted these)
  longest run of lines with no person, "you", number, quote or question   info (heuristic; the first-pass study found 11 in act 6)
Verdict per measure: PASS up to the limit, WARN up to twice the limit, FAIL beyond (exit 1 on any FAIL).
Input: a script JSON (title, acts, lines[{id, text|say, tag, tags}]); the act number is the id prefix (a4-01 -> 4).
Usage: story_metrics.py SCRIPT.json [--acts 4,5,6,7] [--wpm 160] [--lines]   (--lines lists the question and reversal lines)"""
import json, re, sys
LIMITS = {'q': 0.6, 'rev': 0.4, 'joke': 0.5}
WPM = 160.0
REV = re.compile(r"(^|[.!?\]]\s+)(But|Except|Then came|Yet|Until)\b")
JOKE_TAGS = {'deadpan', 'amused', 'laughs', 'laughing', 'chuckles', 'sarcastic', 'wry', 'smirks', 'playful', 'teasing', 'mock', 'dry'}
HOOK = re.compile(r"\b(you|your|you're|we|our|let's|i|i'm)\b|\d|[\"“”]|\?", re.I)
PROPER = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}\b")   # a capitalised word not at a sentence start: a name, place or title

def words(t): return len(re.findall(r"[A-Za-z0-9']+", t))
def say(l): return (l.get('say') or l.get('text') or '').strip()
def tags_of(l):
    t = [x.strip('[] ').lower() for x in (l.get('tags') or [])] + ([l['tag'].strip('[] ').lower()] if l.get('tag') else [])
    return [x for x in t if x and 'pause' not in x]
def verdict(v, lim): return 'PASS' if v <= lim else ('WARN' if v <= 2 * lim else 'FAIL')
def has_hook(t): return bool(HOOK.search(t) or PROPER.search(t))

def main(argv):
    if len(argv) < 2: print(__doc__); return 2
    path, acts_arg, wpm, show = argv[1], None, WPM, False
    for i, a in enumerate(argv):
        if a == '--acts': acts_arg = {int(x) for x in argv[i + 1].split(',')}
        if a == '--wpm': wpm = float(argv[i + 1])
        if a == '--lines': show = True
    S = json.load(open(path)); L = S['lines'] if isinstance(S, dict) else S
    by = {}
    for l in L:
        m = re.match(r"a(\d+)-", l['id']); by.setdefault(int(m.group(1)) if m else 0, []).append(l)
    rows, fails, tot = [], 0, {'w': 0, 'q': 0, 'r': 0, 'j': 0, 't': 0}
    print(f"{'act':>5} {'min':>5} {'q/min':>6} {'rev/min':>8} {'joke/min':>9} {'tag/min':>8} {'end?':>5} {'run':>4}  verdict")
    for a in sorted(by):
        if acts_arg and a not in acts_arg: continue
        ls = by[a]; w = sum(words(say(l)) for l in ls); mins = w / wpm
        qs = [l for l in ls if '?' in say(l)]
        qn = sum(say(l).count('?') for l in ls)
        rv = [l for l in ls if REV.search(say(l))]
        jk = [l for l in ls if set(tags_of(l)) & JOKE_TAGS]
        tg = [l for l in ls if tags_of(l)]
        endq = sum(say(l).count('?') for l in ls[-3:])
        run = best = 0
        for l in ls:
            run = 0 if has_hook(say(l)) else run + 1; best = max(best, run)
        q, r, j, t = qn / mins, len(rv) / mins, len(jk) / mins, len(tg) / mins
        vs = {'R1': verdict(q, LIMITS['q']), 'R2': verdict(r, LIMITS['rev']), 'R3': verdict(j, LIMITS['joke'])}
        if endq > 1: vs['END'] = 'FAIL'
        bad = [k for k, v in vs.items() if v == 'FAIL']; warn = [k for k, v in vs.items() if v == 'WARN']
        fails += len(bad)
        print(f"{'a%d' % a:>5} {mins:5.1f} {q:6.2f} {r:8.2f} {j:9.2f} {t:8.2f} {endq:5d} {best:4d}  " +
              ' '.join(f"{k}:{v}" for k, v in vs.items()))
        tot['w'] += w; tot['q'] += qn; tot['r'] += len(rv); tot['j'] += len(jk); tot['t'] += len(tg)
        if show:
            for l in qs: print(f"        ?   {l['id']}: {say(l)[:110]}")
            for l in rv: print(f"        BUT {l['id']}: {say(l)[:110]}")
    m = tot['w'] / wpm
    if m:
        print(f"{'all':>5} {m:5.1f} {tot['q']/m:6.2f} {tot['r']/m:8.2f} {tot['j']/m:9.2f} {tot['t']/m:8.2f}")
    print(f"limits: questions {LIMITS['q']}/min, reversals {LIMITS['rev']}/min, jokes {LIMITS['joke']}/min, at most 1 question in an act's last 3 lines "
          f"(PASS <= limit, WARN <= 2x, FAIL beyond). {fails} FAIL.")
    return 1 if fails else 0

if __name__ == '__main__': sys.exit(main(sys.argv))
