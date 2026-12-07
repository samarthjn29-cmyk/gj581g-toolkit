#!/usr/bin/env python3
"""Build WCL-E02_script_v<N>.json from the act finals (storyteller/act<N>_final.md).

Each line: id, scene (act number), text (spoken words, tags removed), say (text with ElevenLabs tags),
tags, src (claim IDs or 'reflection'), pic (picture note). Rebuild after any edit:
  python3 make_script.py [version]
"""
import re, json, sys, os

HERE = os.environ.get('SCRIPT_DIR') or os.path.dirname(os.path.abspath(__file__))  # SCRIPT_DIR: build from a scratch copy
TITLES = {}
lines = []
for n in range(1, 8):
    p = os.path.join(HERE, 'storyteller', f'act{n}_final.md')
    if not os.path.exists(p):
        continue
    for raw in open(p, encoding='utf-8'):
        if raw.startswith('# Act'):
            TITLES[n] = raw.split(':', 1)[1].strip()
        m = re.match(r'^(a\d-\d+[a-z]?)\s*\|(.*?)\|(.*?)\|(.*)$', raw.rstrip('\n'))
        if not m:
            continue
        lid, say, src, pic = (x.strip() for x in m.groups())
        who = 'narrator'
        if say.lower().startswith('(voice 2)'):  # T1 (7 Dec 2026): a historical quote read by a second voice
            who, say = 'voice2', say[len('(voice 2)'):].strip()
        tags = re.findall(r'\[([^\]]+)\]', say)
        text = re.sub(r'\s+', ' ', re.sub(r'\[[^\]]*\]', '', say)).strip()
        row = dict(id=lid, scene=n, who=who, text=text, say=say, tags=tags,
                   tag=f'[{tags[0]}]' if tags and 'pause' not in tags[0] else '', src=src, pic=pic)
        if n > 1 and not any(l['scene'] == n for l in lines):
            row['bridge'] = True  # each act's first line is its hand-off; checked by the Story Editor at each join
        lines.append(row)

ver = sys.argv[1] if len(sys.argv) > 1 else '1'
out = dict(title="What Was Really Wrong With Dalton's Eyes", episode='WCL-E02', motif='three numbers',
           acts=TITLES, lines=lines)
dst = os.path.join(HERE, f'WCL-E02_script_v{ver}.json')
json.dump(out, open(dst, 'w', encoding='utf-8'), indent=1, ensure_ascii=False)
words = sum(len(l['text'].split()) for l in lines)
print(f'{dst}: {len(lines)} lines, {words} words, ~{words/148:.1f} min at 148 wpm, ~{words/160:.1f} min at 160 wpm')
for n in sorted(TITLES):
    w = sum(len(l['text'].split()) for l in lines if l['scene'] == n)
    print(f'  act {n} {TITLES[n]}: {w} words')
