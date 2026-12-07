#!/usr/bin/env python3
"""Repeat check: how much of an act re-says what the viewer already heard (Sam, 7 Dec 2026: "we go back and
forth a lot in our script. It feels like we are regurgitating information").
story_metrics.py counts questions, reversals and jokes; it cannot see a fact told twice. This does, crudely:
  echo line  = a line (4+ content words) whose content words are at least 50% already used in the 8 lines
               before it (the same fact again, in new clothes);
  repeated   = content words that fill 7+ lines of one act (the idea the act keeps circling);
  telling    = lines that carry the same fact as an earlier line AND are not a flagged callback (id/tags 'callback').
U2 (7 Dec 2026, long-form study): a line tagged 'callback' must carry one new fact: at least one content word that is not in the
  earlier line it returns to (the earlier line with the most shared content words, anywhere in the script). A callback that adds
  nothing is 'stale'; it fails the run (exit 1) and the line is rewritten or cut.
U3: words that fill 7+ lines are listed; a word in the script's optional "handles" list (a short name coined once, e.g. ["the jar"])
  is shown as ok, any other is marked '*' = no handle yet: name the idea once, then use only the handle.
Usage: python3 repeat_check.py SCRIPT.json [--acts 4,5,6,7] [--window 8] [--lines]
Limits (guide, from our v6 acts and the way the six channels return to a fact once, as a payoff): echo lines at most
12% of an act's lines. PASS / WARN (to 2x) / FAIL beyond. Exit 1 on FAIL. It flags; the Story Editor decides."""
import sys, re, json, argparse, collections
STOP = set("""a an the and or but so if then than that this these those it its it's is are was were be been being am do does did
doing have has had having i you he she we they me him her us them my your his our their of in on at to for from with by as
about into over under up down out off not no nor too very just only still even also can could will would shall should may
might must what which who whom whose when where why how all any each every some more most other such own same there here
now one two three again once ever never always like get got gets make made says said say""".split())
def stem(w):
    w = w.lower().replace("'", "")
    for s in ("ing", "ed", "es", "s"):
        if len(w) > len(s) + 3 and w.endswith(s): return w[:-len(s)]
    return w
def content(t):
    t = re.sub(r"\[[^\]]*\]", "", t)
    return [stem(w) for w in re.findall(r"[A-Za-z][A-Za-z']+", t) if w.lower() not in STOP and len(w) > 2]
def say(l): return (l.get('say') or l.get('text') or '')
def main():
    ap = argparse.ArgumentParser(); ap.add_argument('script'); ap.add_argument('--acts', default='')
    ap.add_argument('--window', type=int, default=8); ap.add_argument('--lines', action='store_true')
    a = ap.parse_args()
    S = json.load(open(a.script)); L = S['lines'] if isinstance(S, dict) else S
    acts = sorted({l.get('scene') for l in L}, key=str)
    if a.acts: acts = [x for x in acts if str(x) in a.acts.split(',')]
    fail = False
    handles = {stem(w) for h in (S.get('handles', []) if isinstance(S, dict) else []) for w in re.findall(r"[A-Za-z']+", h)}
    print(f"{'act':>5} {'lines':>5} {'echo':>5} {'echo%':>6}  verdict   most-circled words")
    for act in acts:
        ls = [l for l in L if l.get('scene') == act]
        sets = [set(content(say(l))) for l in ls]
        echoes = []
        for i, s in enumerate(sets):
            if len(s) < 4: continue
            prev = set().union(*sets[max(0, i - a.window):i]) if i else set()
            share = len(s & prev) / len(s)
            if share >= 0.5 and 'callback' not in (str(ls[i].get('tags', '')) + say(ls[i])).lower(): echoes.append((ls[i]['id'], share, say(ls[i])))
        cnt = collections.Counter(w for s in sets for w in s)
        top = [f"{w}({n}){'' if w in handles else '*'}" for w, n in cnt.most_common(40) if n >= 7][:5]
        pct = 100 * len(echoes) / max(1, len(ls))
        v = 'PASS' if pct <= 12 else ('WARN' if pct <= 24 else 'FAIL'); fail |= v == 'FAIL'
        print(f"{'a%s' % act:>5} {len(ls):5d} {len(echoes):5d} {pct:5.0f}%  {v:7}   {' '.join(top)}")
        if a.lines:
            for i, sh, t in echoes: print(f"        echo {i} ({sh:.0%}): {t[:105]}")
    # U2: a callback line must add a content word its original lacks
    allsets = [(l, set(content(say(l)))) for l in L]
    stale, ncb = [], 0
    for i, (l, s_) in enumerate(allsets):
        tg = l.get('tags', []); tg = [tg] if isinstance(tg, str) else list(tg)
        if 'callback' not in [str(x).lower() for x in tg + [l.get('tag', '')]]: continue
        if a.acts and str(l.get('scene')) not in a.acts.split(','): continue
        ncb += 1
        prev = [(len(s_ & p), pl) for pl, p in allsets[:i] if len(s_ & p) >= 2]
        if not prev: continue
        orig = max(prev, key=lambda x: x[0])[1]
        if not (s_ - set(content(say(orig)))): stale.append((l['id'], orig['id'], say(l)))
    print(f"callbacks tagged: {ncb}; stale (add nothing new): {len(stale)}   (* after a circled word = no handle in the script's 'handles' yet)")
    for i, o, t in stale: print(f"        stale callback {i} (returns to {o}): {t[:100]}")
    fail |= bool(stale)
    sys.exit(1 if fail else 0)
main()
