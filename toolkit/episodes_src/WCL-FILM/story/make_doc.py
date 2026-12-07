#!/usr/bin/env python3
"""Claude Doc sections for Sam (Voice | On screen per recording file + one ElevenLabs paste block). Writes doc_sections/<rec>.md"""
import json, os, re, sys
H = os.path.dirname(os.path.abspath(__file__)); v = sys.argv[1]
S = json.load(open(os.path.join(H, f'WCL-FILM_script_v{v}.json')))
os.makedirs(os.path.join(H, 'doc_sections'), exist_ok=True)
recs = []
for l in S['lines']:
    if not recs or recs[-1][0] != l['rec']: recs.append((l['rec'], []))
    recs[-1][1].append(l)
def cell(t):
    t = re.sub(r"\s*energy:\s*\w+\.?", "", t); t = re.sub(r"\s*\((U\d+|pause_before)\)", "", t)
    t = re.sub(r"\s*\((?:[Pp]lant|[Pp]ays off)[^)]*\)", "", t); t = re.sub(r"\s*\([^)]*\bf\d[ab]?-\d+[^)]*\)", "", t)
    t = re.sub(r"^\s*(Bridge|Hinge \((?:BUT|THEREFORE)\))\.?\s*", "", t)
    return t.replace('|', '/').replace('\n', ' ').strip()
prev_last = None; out = []
for k, (rec, ls) in enumerate(recs):
    ch = ls[0]['scene']; title = S['acts'][str(ch)]
    part = {'06a_speck': ' (part 1)', '06b_fold': ' (part 2)', '07a_afterimage': ' (part 1)', '07b_land_dress': ' (part 2)'}.get(rec, '')
    words = sum(len(re.sub(r'\[[^\]]*\]', '', l['text']).split()) for l in ls)
    md = [f"## {k + 1:02d}. Chapter {ch}: {title}{part}", "",
          f"File: `{rec}.mp3` · {words} words · about {words / 160:.1f} min at 160 wpm", ""]
    if prev_last: md += [f"*Carry-over (read it, then delete it from the MP3):* *{prev_last}*", ""]
    md += ["| Voice | On screen |", "| --- | --- |"]
    for l in ls:
        voice = (l['tag'] + ' ' if l['tag'] and not l['text'].startswith('[') else '') + l['text']
        md.append(f"| {cell(voice)} | {cell(l['pic'])} |")
    block = ' '.join((l['tag'] + ' ' if l['tag'] and not l['text'].startswith('[') else '') + l['text'] for l in ls)
    md += ["", "**Paste into ElevenLabs:**", "", "```text", block, "```", ""]
    prev_last = ls[-1]['text']
    open(os.path.join(H, 'doc_sections', f'{k + 1:02d}_{rec}.md'), 'w').write('\n'.join(md))
    out.append((rec, words, len('\n'.join(md))))
for o in out: print(o)
