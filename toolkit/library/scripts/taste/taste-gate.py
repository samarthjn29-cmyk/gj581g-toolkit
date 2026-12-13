#!/usr/bin/env python3
"""Taste gate (rulebook A5a, D40; 13 Dec 2026, Sam: "My taste defines the quality which i want to see").

  taste-gate.py plan  STILLS_DIR --plan plan.json   free text pass: plan rows that match a never line -> STILLS_DIR/taste_plan_flags.json
  taste-gate.py check STILLS_DIR [--board TASTE_BOARD.json]
      passes only if STILLS_DIR/taste_review.json exists, is newer than every still image in STILLS_DIR,
      was made against the current board version, and every REJECT / FLAG is fixed (re-reviewed) or answered.
Exit 1 on FAIL. Costs no tokens; the agent review itself is described in library/rules/taste/SAM_REVIEWER.md.
"""
import sys, os, json, re, glob, argparse

HERE = os.path.dirname(os.path.abspath(__file__))
BOARD = os.path.join(HERE, '..', '..', 'rules', 'taste', 'TASTE_BOARD.json')

# never lines as words that show up in plan rows (job / changes / layers / text / recipe / params)
NEVER_WORDS = {
    'N01': r'\b(particle|dust|mote|spark(le)?s?)\b',
    'N02': r'\b(wipe|sweep|slide[- ]?in|push transition|whip)\b',
    'N03': r'\b(glint|light ?sweep|shine pass)\b',
    'N04': r'\b(tilt(ed)?|skew(ed)?|angled card|card on (a )?table)\b',
    'N05': r'\b(trac(ed|ing)|sketch(ed)? (over|on)|rotoscope|line[- ]?art over)\b',
    'N06': r'\b(cut[- ]?out over|silhouette over|cover(s|ed)? (him|her|the man|the woman|a person)|white shape)\b',
    'N07': r'\b(chase|type tray|composing stick|bench|wood(en)? (ground|table|bench)|cardboard|paper room|drawn room|toy theatre|diorama of (a )?room)\b',
    'N13': r'\b(pixel|vaporwave|glitch|flat vector|memphis|pop art|hockney|joiner)\b',
}
TEXT_KEYS = ('job', 'changes', 'layers', 'text', 'recipe', 'params', 'label', 'notes', 'picture')

def rows(plan):
    p = json.load(open(plan)); return p.get('shots') or p.get('rows') or p if isinstance(p, (dict, list)) else []

def cmd_plan(a):
    out = []
    for r in rows(a.plan):
        blob = ' '.join(json.dumps(r.get(k, '')) for k in TEXT_KEYS).lower()
        for nid, rx in NEVER_WORDS.items():
            m = re.search(rx, blob)
            if m: out.append({'id': r.get('id'), 'never': nid, 'word': m.group(0)})
    os.makedirs(a.stills, exist_ok=True)
    json.dump(out, open(os.path.join(a.stills, 'taste_plan_flags.json'), 'w'), indent=1)
    for f in out: print(f"FLAG D40 {f['id']}: plan says '{f['word']}' ({f['never']} in TASTE_BOARD never list): fix the row or answer it")
    print(f"  {len(out)} plan flag(s)" if out else '  ok (no plan row matches a never line)')
    return 0

def cmd_check(a):
    board = json.load(open(a.board)); ver = board['version']
    rp = os.path.join(a.stills, 'taste_review.json')
    if not os.path.exists(rp):
        print(f'FAIL D40 no {rp}: run the Sam reviewer (library/rules/taste/SAM_REVIEWER.md) before stills go to Sam'); return 1
    rv = json.load(open(rp)); rc = 0
    if rv.get('board') != ver:
        print(f"FAIL D40 review made against board {rv.get('board')}, current is {ver}: re-run the reviewer"); rc = 1
    imgs = [p for p in glob.glob(os.path.join(a.stills, '*')) if p.lower().endswith(('.jpg', '.jpeg', '.png'))]
    newer = [os.path.basename(p) for p in imgs if os.path.getmtime(p) > os.path.getmtime(rp) + 1]
    if newer:
        print(f"FAIL D40 stills changed after the review: {', '.join(sorted(newer)[:6])}: re-review those shots"); rc = 1
    n = {'PASS': 0, 'FLAG': 0, 'REJECT': 0}
    for s in rv.get('shots', []):
        v = s.get('verdict', '').upper(); n[v] = n.get(v, 0) + 1
        if v in ('REJECT', 'FLAG') and not (s.get('answer') or s.get('fixed')):
            print(f"FAIL D40 {s.get('id')} {v} near {s.get('near')}: {s.get('why')}  (fix and re-review, or add \"answer\")"); rc = 1
    print(f"  taste review: {n['PASS']} pass, {n['FLAG']} flag, {n['REJECT']} reject (board {ver})" + ('' if rc else '  ok'))
    return rc

ap = argparse.ArgumentParser(); ap.add_argument('mode', choices=['plan', 'check']); ap.add_argument('stills')
ap.add_argument('--plan'); ap.add_argument('--board', default=BOARD)
a = ap.parse_args()
if a.mode == 'plan' and not a.plan: ap.error('plan mode needs --plan plan.json')
sys.exit(cmd_plan(a) if a.mode == 'plan' else cmd_check(a))
