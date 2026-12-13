"""Build the script .docx (Voice | On screen per chapter + ElevenLabs block) from draft.json."""
import json, re, sys
from docx import Document
from docx.shared import RGBColor

d = json.load(open(sys.argv[2] if len(sys.argv)>2 else 'draft.json'))
out = sys.argv[1] if len(sys.argv) > 1 else '/mnt/project-files/next_film/three_taxes_script_v1.docx'
names = {0: "Opening", 1: "Chapter 1: Time", 2: "Chapter 2: Headroom", 3: "Chapter 3: Permission",
         4: "Chapter 4: The wanting", 5: "Ending"}
files = {0: "00_opening", 1: "01_time", 2: "02_headroom", 3: "03_permission", 4: "04_wanting", 5: "05_ending"}
ones = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
tens = "_ _ twenty thirty forty fifty sixty seventy eighty ninety".split()


def w(n):
    n = int(n)
    if n < 20: return ones[n]
    if n < 100: return tens[n // 10] + ('-' + ones[n % 10] if n % 10 else '')
    if n < 1000: return ones[n // 100] + ' hundred' + (' and ' + w(n % 100) if n % 100 else '')
    return w(n // 1000) + ' thousand' + (((' and ' if n % 1000 < 100 else ' ') + w(n % 1000)) if n % 1000 else '')


def yr(n):
    n = int(n)
    if 2000 <= n < 2010: return 'two thousand' + (' and ' + w(n - 2000) if n > 2000 else '')
    return w(n // 100) + ' ' + (w(n % 100) if n % 100 >= 10 else ('oh ' + w(n % 100) if n % 100 else 'hundred'))


def words(t):
    t = t.replace('€325', 'three hundred and twenty-five euros').replace('$1,000', 'a thousand dollars').replace('35th', 'thirty-fifth')
    t = re.sub(r'(\d+)%', lambda m: w(m.group(1)) + ' percent', t)
    t = re.sub(r'\b(19\d\d|20\d\d)\b', lambda m: yr(m.group(1)), t)
    t = re.sub(r'\d[\d,]*', lambda m: w(m.group(0).replace(',', '')), t)
    return t


def voice(l):
    mark = ('[Sam?] ' if 'sam?' in l['notes'] else '') + ('[Your story] ' if 'sam-story' in l['notes'] else '')+('[New, your OK?] ' if 'new' in l['notes'] else '')
    return mark + l['tag'] + ' ' + words(l['text'])


total = sum(len(l['text'].split()) for l in d['lines'])
doc = Document()
doc.add_heading('The three taxes: script draft v3 (book voice)', 0)
doc.add_paragraph("Draft v3 for Sam, 13 Dec 2026, with the final fact-check and cold-read fixes applied. Written to read like a book aloud: one unhurried journey, each chapter opening on an image and closing on a door into the next. It folds in the deeper research (checked by an independent fact-checker) and the Story Editor's fixes. Your [Sam?] lines, your story passage and the keeper are exactly as before.")
doc.add_paragraph(f"Length: {total:,} words, about {total/160:.0f} minutes at 160 words a minute. That's a little longer than before, because of the new research. Nothing is final until you've read the additions at the bottom.")
doc.add_paragraph("Lines marked [Sam?] are my drafts of your opinion: keep, change or cut each one. Lines marked [Your story] use only what you've told me. Numbers are written as words for ElevenLabs.")
prev = None
for s in range(6):
    L = [l for l in d['lines'] if l['scene'] == s]
    wc = sum(len(l['text'].split()) for l in L)
    doc.add_heading(f"{names[s]}  ·  file {files[s]}  ·  {wc} words", 1)
    if prev:
        p = doc.add_paragraph()
        r = p.add_run("Carry-over, read it then delete it from the MP3: " + prev)
        r.font.color.rgb = RGBColor(0x99, 0x99, 0x99)
    tb = doc.add_table(rows=1, cols=2)
    tb.style = 'Table Grid'
    tb.rows[0].cells[0].text = 'Voice'
    tb.rows[0].cells[1].text = 'On screen'
    for l in L:
        c = tb.add_row().cells
        c[0].text = voice(l)
        c[1].text = l['picture']
    doc.add_paragraph('Whole chapter, to paste into ElevenLabs:').runs[0].bold = True
    doc.add_paragraph(' '.join(l['tag'] + ' ' + words(l['text']) for l in L))
    prev = L[-1]['tag'] + ' ' + words(L[-1]['text'])

doc.add_heading('What was added or changed in v3', 1)
def rend(md):
    lines=md.split('\n'); i=0
    while i<len(lines):
        ln=lines[i]
        if ln.startswith('|'):
            rows=[]
            while i<len(lines) and lines[i].startswith('|'):
                if not re.match(r'^\|[-| ]+\|$',lines[i]): rows.append([c.strip() for c in lines[i].strip('|').split('|')])
                i+=1
            t=doc.add_table(rows=len(rows),cols=len(rows[0])); t.style='Table Grid'
            for r,row in enumerate(rows):
                for c,val in enumerate(row[:len(rows[0])]): t.rows[r].cells[c].text=val
            continue
        if ln.startswith('## '): doc.add_heading(ln[3:],2)
        elif ln.startswith('# '): pass
        elif ln.startswith('- '): doc.add_paragraph(ln[2:],style='List Bullet')
        elif ln.strip(): doc.add_paragraph(ln)
        i+=1
rend(open('additions_v3.md').read())
doc.add_heading('Still needs you', 1)
for x in ["Read the additions above and strike any you don't want.","Your view on the human lesson line.","On the recording day: re-check the Irish payments line."]:
    doc.add_paragraph(x, style='List Number')
doc.save(out)
print('saved', out, total)
