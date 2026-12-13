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
doc.add_heading('The three taxes: script draft v2', 0)
doc.add_paragraph("Draft v2 for Sam, 11 Dec 2026. This is v1 after a pass against our LEMMiNO, hands and six-channel script studies. Sentences now flow at LEMMiNO's pace: a mean of 16.5 words, against 12.4 before, and only 4% are very short. The opening lands faster, and the joins between chapters no longer repeat themselves. Every fact, number, quote and hedge is unchanged, which a script check confirmed.")
doc.add_paragraph(f"Length: {total:,} words, about {total/160:.0f} minutes at 160 words a minute. That's shorter than the outline's 24 minutes, because repeated lines were cut. Your story will add some back. Lines marked [New, your OK?] were added in this pass.")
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
doc.add_heading('Changes in v2 (study pass)', 1)
for x in ["Rhythm: short comments after each fact are now folded into flowing spoken sentences (LEMMiNO study).",
          "Opening: 'picked out of a hat' is now in the first line, and the promise lands at about 1:10 instead of 1:24 (openings study).",
          "Chapter 2: the Irish figures and the quote come earlier, so a human voice arrives sooner. The Hungary study is now one sentence.",
          "Joins: removed the doubled 'But', the guess mentioned twice, and the end announced twice.",
          "Three new lines need your OK: a second roadmap hook (what Ireland did next), 'this isn't a productivity guide', and 'what does a patent have to do with making things?'."]:
    doc.add_paragraph(x, style='List Bullet')
doc.add_heading('Changes after the Story Editor (v1)', 1)
for x in ["Cut 19 lines that repeated others or claimed more than the facts allow (e.g. 'nobody in that draw needed convincing', 'singing doesn't need a lab', a double recap).",
          "Softened: the 11 hours is now 'on average', and 'it looks as though the money bought time'. The patent-gap line and the 'first thing survival eats' line are now marked [Sam?], as your views.",
          "Woolf: 'in the book, that money frees the narrator', so it never sounds like Woolf's own life.",
          "Gulzar now pays off: he went on to write songs for films, starting with Bandini in 1963 (checked).",
          "Chapter 4 reordered: Ireland's permanent scheme and the honest limits now come before the hope beat. Ethiopia, your story and the Waugh quote now close the chapter.",
          "Ray's job is explained as 'designing ads' (checked against satyajitray.org)."]:
    doc.add_paragraph(x, style='List Bullet')
doc.add_heading('Still needs you', 1)
for x in ["Keep, change or cut each [Sam?] line.",
          "Your story: when it was, what the job was, the first thing you made, and whether someone like you helped bring the wanting back. That last part would tie your story to the keeper.",
          "The human lesson and keeper lines in the Ending."]:
    doc.add_paragraph(x, style='List Number')
doc.save(out)
print('saved', out, total)
