#!/usr/bin/env python3
"""Build WCL-FILM_script_v<N>.json from the Storyteller drafts + revision passes (edits live here, never by hand in JSON).
v1 = film_draft_v1 (3 Storytellers) + Story Editor round 1 (storyteller/film_notes_v1.md): all MUSTs, agreed SHOULDs/TASTEs."""
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__))
CH = {0: "The man who gave his eyes", 1: "The flower that changed colour", 2: "A hole in the shutter", 3: "The eye at the window",
      4: "Signals", 5: "Three numbers", 6: "The speck", 7: "The colour you make", 8: "Olo", 9: "What I called red"}
REC = lambda i: {'f6a': '06a_speck', 'f6b': '06b_fold', 'f7a': '07a_afterimage', 'f7b': '07b_land_dress'}.get(i.split('-')[0],
      f"{int(i[1]):02d}_" + ['eyes', 'flower', 'shutter', 'window', 'signals', 'three', '', '', 'olo', 'red'][int(i[1])])

def load():
    L = []
    for ln in open(os.path.join(H, 'storyteller', 'film_draft_v1.md')):
        if re.match(r'^f\d', ln):
            i, t, tag, src, pic = [x.strip() for x in ln.rstrip('\n').split('|')]
            L.append(dict(id=i, text=t, tag=tag, src=src, pic=pic, notes=[]))
    return L

# ---- Story Editor round 1 (8 Dec 2026). note id -> what changed, one line each ----
SET = {  # id: (new text or None to keep, new tag or None, note)
 'f0-05': ("Make your guess. Does the scarlet still look scarlet to him?", None, "S-1 binary guess"),
 'f0-10': ("He never found out. But his eyes held the real answer all along, in what was left of them, for about a hundred and fifty years.", None, "M-2 reversal by 0:45 planted for f9-14"),
 'f0-11': ("And that answer leads somewhere he could never have pictured. To a colour that five people say no one had seen before.", None, "S-2 year moved to the carved block"),
 'f0-13': ("We'll test five suspects. The flower. The light. The eye. And two more you carry around with you. Then we'll get to the answer.", None, "M-3 roadmap maps the five-suspect board; 'No tricks' cut"),
 'f1-18': ("Maybe someone you know.", None, "M-4 'maybe you' kept for ch6a only"),
 'f1-34': ("And at some point, he asks for exactly that: for his eyes to be examined after he dies. His biographer called it his \"strongly expressed wish\".", None, "S-4 'at some point' restored"),
 'f3-01': ("Now, back to Manchester. July, eighteen forty-four. Someone is about to do exactly that.", None, "S-18 bridge varied"),
 'f3-05': ("The doctor who comes is a surgeon named Joseph Ransome. The surgeon from the start of this film. All he can do now is what Dalton asked.", None, "S-23 ties ch0 to ch3"),
 'f3-15': ("So Dalton's theory is wrong. Not a little wrong.", None, "M-5 restating sentence cut"),
 'f3-20': ("Very few of them know his eyes have already been taken out.", None, "T-3 sixth telling of the wish cut"),
 'f4-13': ("A Swedish physiologist, someone who studies how the body works, blamed colour blindness in the driver, or his oiler. Both had died, so neither was ever tested.", None, "S-15 + batch1 request 3: Swedish, term glossed at first use (fact-check: Swedish)"),
 'f5-06': ("Young went the other way. Each point of the retina, the back of your eye, he said, has only a small number of kinds of sensitive particle. Just three.", None, "M-6 retina glossed"),
 'f5-26': ("One spot. Any light. Three numbers.", '[short pause]', "M-7 aha on its own line (handle birth)"),
 'f5-40': ("Suspect four. The cones. And this one might be guilty.", None, "S-8 board switches from clearing to charging"),
 'f6a-01': (None, None, "M-8 picture: the two steps are their own small cards, not the case board"),
 'f6a-06': ("What they had was a speck. Dried tissue, no bigger than about a millimetre, taken from what they judged to be the retina.", None, "T-5 'a speck' at birth"),
 'f6a-12': ("Fair. Check one: they took samples from inside the eye. Sterile gloves. A fresh room.", None, "M-8 tally gets its own noun"),
 'f6a-13': ("That's one check.", None, "M-8 no 'down / to go'"),
 'f6a-14': ("Check two: every copying run used a different piece. Same result, every time.", None, "M-8"),
 'f6a-15': ("That's two.", None, "M-8"),
 'f6a-16': ("Check three is the sneaky one, and it answers your question best. Stray DNA tends to add things. It can't easily make a gene vanish.", None, "M-8 + S-6 'you' inside the checks"),
 'f6a-31': ("That's a big part of why red-green colour blindness is far more common in men.", None, "honesty flag: E2 wording 'a big part of why'"),
 'f6a-32': ("Dalton's exact kind, no working M pigment at all, turns up in about one man in a hundred of European descent.", None, "N14 FC1 replacement wording (UNVERIFIED: re-try modern source before upload)"),
 'f6b-01': ("Still, there's the geranium from Kendal.", None, "S-18 bridge varied"),
 'f6b-05': ("But nothing is filtering out the green.", '[short pause]', "M-9 held beat after the joke; break split"),
 'f6b-09': ("In daylight, his pink geranium lands on the blue side of the grey.", None, "S-9 'just past' cut"),
 'f6b-22': ("Verdict on the cones: they explain Dalton.", None, "S-8 board line new, not the name again"),
 'f7a-01': ("And you can catch it happening. On this screen. Right now.", None, "S-13 reframe, not a dodge"),
 'f7a-13': ("In the eighteen-seventies, a German physiologist named Ewald Hering, working in Prague, pointed out something odd.", None, "S-15 gloss moved to ch4"),
 'f7a-17': ("Mix red light and green light, and you don't get a reddish green. You get yellow.", None, "S-10 retold half cut"),
 'f7a-21': ("In the nineteen-fifties, two researchers put numbers on the pairs, by measuring how much of each colour's opposite it took to cancel it out.", None, "S-11 phone line: one unnamed line"),
 'f7a-27': ("And how the brain gets from them to the colours we name is still argued over.", None, "M-14 joke tag cut"),
 'f7b-08': ("He could change the lights on them. Until a white patch and a green patch sent exactly the same light to the eye.", None, "M-12 long line split"),
 'f7b-13': ("All of that was lab work. Then the internet got involved.", None, "M-14 joke tag cut"),
 'f7b-16': ("In one online survey, a little over half said blue and black. About three in ten said white and gold. [deadpan] And about one in ten went for something else again. Blue and brown.", None, "S-21 survey size on screen only (N = 1,401)"),
 'f8-02': ("Picture one kind of cone talking, all on its own. The middle one.", None, "M-11 Dalton link saved for f8-25"),
 'f8-11': ("Then, with tiny laser doses, they set off the M cones as nearly alone as they could. The middle singer, solo. Nearly.", None, "S-20 'Oz' cut"),
 'f8-26': ("The number Dalton never had... set off nearly on its own.", None, "M-13 hedge restored on the peak line"),
 'f8-29': ("But does their blue-green look the same inside each of them?", None, "S-14 question that parses"),
 'f9-06': ("Take a violet, which looks blue to you, and a yellow marigold. What if the violet gave me the sight the marigold gives you, and the other way round?", None, "S-16 split"),
}
CUT = {'f0-01': "M-1 dateline left to the stamp", 'f1-30': "T-1 unused term", 'f5-38': "M-10 verdict saved for ch6",
       'f6a-27': "S-7 repeats f6a-26", 'f7a-22': "S-11", 'f7a-23': "S-11", 'f7b-11': "M-12 restatement",
       'f7b-24': "S-12 your-red asked once, in ch9", 'f8-27': "M-15 restatement", 'f9-03': "S-17 kept at f9-16", 'f9-04': "S-12"}
INSERT_AFTER = {  # after id: (new id, text, tag, src, pic, note)
 'f5-26': ('f5-26b', "Whatever light lands there gets boiled down to how strongly it excites your L cones. Your M cones. Your S cones.", '', 'E2-18', 'the three cone bars filling to three heights under one spot', "M-7 breakdown follows the aha"),
 'f6a-24': ('f6a-24b', "The answer Dalton gave his eyes for. Just very, very late.", '[thoughtful]', 'E2-02,E2-05,E1:a3-14', 'the window-eye carving beside the empty M slot', "S-7 first post-peak line lands on Dalton's want"),
 'f6b-05': ('f6b-05b', "His middle number was simply never there.", '', 'E2-02,E2:a5-54', 'the M cone slot in the carved eye, empty', "M-9 break stands alone"),
 'f6b-11': ('f6b-11b', "The flower doesn't change. The light does.", '', 'E2:a5-56', 'the geranium unchanged, only the light shifting', "M-9 short landing line (E2 wording)"),
}

# ---- Round 2 (8 Dec 2026): cold first-time-viewer read (WCL-FILM_fresher_hooks_heart_v1.md) ----
SET2 = {
 'f0-03': ("Now it's a little window. He holds it up, and looks through it, at something scarlet.", None, "FR how you look through an eye (E1:a6-09 wording)"),
 'f0-12': ("So here's what this film is really about. Where the colour you see, right now, on this screen, is actually made.", None, "HEART ch0 personal anchor"),
 'f1-03': ("Quick picture of him. He's a Quaker, and Quakers keep things plain. Plain clothes, plain words. And he writes everything down.", None, "FR 'Quaker' glossed (E1:a2-02)"),
 'f1-35': ("So, where does colour actually live? First suspect: the flower itself.", None, "FR suspects not announced twice"),
 'f1-36': ("So you know: this film is about where colour is made. Not colour names. Not paint.", None, "FR stop-watching line shortened (U9 kept)"),
 'f2-23': ("Flower and light. Two down, three to go.", None, "HOOKS 8 countdown names what it ticks"),
 'f3-09': ("The lens is a little yellowish. Normal at his age. Most people's lenses yellow a bit as they get older. Probably yours, one day. No blue.", None, "HEART ch3 personal anchor"),
 'f4-05': ("The book even reprinted a letter from a young physicist, James Clerk Maxwell.", None, "FR Maxwell introduced"),
 'f4-13': ("A Swedish physiologist, someone who studies how the body works, blamed colour blindness in the driver, or in the man who oiled his engine. Both had died, so neither was ever tested.", None, "FR 'oiler' in plain words (E2:a2-18)"),
 'f5-06': ("Young went the other way. Each point of the retina, the back of your eye, he said, has only a small number of kinds of sensitive particle. Tiny detectors. Just three.", None, "FR 'sensitive particle' glossed"),
 'f6a-02': ("The first came in nineteen eighty-six. Jeremy Nathans and colleagues found the genes for the three cone pigments, the light-catching chemicals inside the cones.", None, "FR 'cone pigments' glossed"),
 'f6a-22': ("The copier ran fine on L, right next door. So the speck was readable. M just never came out.", None, "FR one metaphor, 'tray' cut"),
 'f7a-26': ("That echoes Hering's pairs. But those signals don't line up neatly with red-green and blue-yellow.", None, "FR 'channels' -> plain word"),
 'f7b-01': ("Now, here's where it gets properly odd. Hering's pairs are about one patch of colour. The next man went after a whole scene.", None, "FR Land not named before he is introduced"),
 'f8-22': ("So we're not even trying. On this screen, olo stays an empty space.", None, "FR 'that block' needs no picture"),
}


# ---- Round 3 (8 Dec 2026): script fact-check round 1 (WCL-FILM_factcheck_round1.md), replacements applied verbatim ----
SET3 = {
 'f0-11': "And that answer leads somewhere he could never have pictured. To a blue-green so saturated that the five people who saw it called it unprecedented.",
 'f0-13': "We'll test five suspects. The flower. The light. The fluid inside the eye. And two more, further in. Then we'll get to the answer.",
 'f1-09': "His friends say it looks much the same by candle as by day. Only one of them sees what Dalton sees.",
 'f1-19': "Some of them have never been told their red is different. They use the same colour names as everyone else. Grass, cherries, sky.",
 'f2-05': "At the time, most people who thought about it believed something simple. White light is pure. The glass changes it, and that makes the colours.",
 'f2-22': "So, on Newton's view, the colour isn't in the flower. Or in the light. It happens where the light meets whoever is looking.",
 'f4-19': "Someone needed a way in. And the way in was an idea one man had made famous long before.",
 'f6b-09': "In daylight, a pink geranium like his lands on the blue side of the grey.",
 'f7a-16': "In ordinary seeing, nobody sees those. Not you, not me.",
 'f7a-24': "So, was Hering right? Partly. His pairs sent people looking for that wiring in the eye and the brain.",
 'f7b-02': "Nineteen fifty-nine. Edwin Land, the man behind Polaroid's instant camera, describes an experiment. Two black-and-white photos of the same scene. One taken through a red filter. One through a green filter.",
 'f7b-26': "From the cones onward, your visual system keeps adjusting those three numbers. For what you just looked at. For what's around it. For its guess about the light.",
 'f4-13': "A Swedish physiologist, someone who studies how the body works, suspected colour blindness, in the driver, or in the man who oiled his engine. Both had died, so neither was ever tested.",
 'f3-09': "The lens is a little yellowish. Normal at his age. Most people's lenses yellow a bit as they get older. Probably yours too, one day. But in his eye, no blue.",
 'f1-34': "And he wants it tested. At some point, he asks for his eyes to be examined after he dies. His biographer called it his \"strongly expressed wish\".",
 'f9-14': "Dalton never got his answer. His eyes gave it, just not the way he guessed. And we still have what's left of them, and his own words.",
}
PIC3 = {'f0-13': "icons flower, beam, eye-with-fluid hatching; saffron arrow to a blank space"}

MOVE_BEFORE = {'f1-36': 'f1-35'}  # S-5 scope line before the board question
PIC = {'f0-03': "The eye held to the light like a lens; through it, a carved shape marked in saffron with the word 'scarlet' (never colour alone).",
       'f1-36': "Two small carved items crossed out: a name tag, a paint tin.",
       'f3-01': "chapter card in a carved frame; date stamp Manchester, July 1844; Henry 1854 page printed in ink",
       'f6a-06': "a DRAWN speck beside a grain of rice and a millimetre scale bar (our own carving; the 1982 fragments photo in Hunt's paper is the journal's and is not used)",
       'f1-23': "real title page in ink: 'Extraordinary facts relating to the vision of colours' (read 1794, printed 1798)",'f6a-01': "two small carved step cards, FIND and READ (not the case board)",
       'f6a-12': "the sceptic's card: three tally marks, the first carved in (not the case board)"}
CALLBACK = {'f3-03', 'f3-10', 'f3-11', 'f5-19', 'f6b-04', 'f7a-11', 'f7a-17', 'f8-15', 'f8-25', 'f8-26'}

def build():
    L = load(); out = []
    for l in L:
        i = l['id']
        if i in CUT: continue
        if i in SET:
            t, tg, n = SET[i]
            if t: l['text'] = t
            if tg is not None: l['tag'] = tg
            l['notes'].append('SE1 ' + n)
        if i in SET2:
            t, tg, n = SET2[i]
            l['text'] = t; l['notes'].append('R2 ' + n)
        if i in SET3:
            l['text'] = SET3[i]; l['notes'].append('FC1 replacement applied verbatim')
        if i in PIC3: l['pic'] = PIC3[i]
        if i in ('f1-23', 'f5-30', 'f6a-28', 'f9-14'): l['pic'] = re.sub(r"1794 page", "1794 paper page (read 1794, printed 1798)", l['pic'])
        if i == 'f3-01': l['pic'] = re.sub(r"\s*\(?[^.;]*f0-01[^.;)]*\)?", "", l['pic']) + "; date stamp Manchester, July 1844"
        if i == 'f6a-06': l['pic'] += "; millimetre scale bar on a DRAWN speck only, never on the 1982 fragments photo (object about 25 mm)"
        if i in PIC: l['pic'] = PIC[i]
        out.append(l)
        if i in INSERT_AFTER:
            ni, t, tg, src, pic, n = INSERT_AFTER[i]
            out.append(dict(id=ni, text=t, tag=tg, src=src, pic=pic, notes=['SE1 ' + n]))
    for a, b in MOVE_BEFORE.items():
        ia = next(k for k, x in enumerate(out) if x['id'] == a); x = out.pop(ia)
        ib = next(k for k, y in enumerate(out) if y['id'] == b); out.insert(ib, x); x['notes'].append('SE1 S-5 moved before ' + b)
    lines = []
    for l in out:
        ch = int(l['id'][1]); tags = [l['tag']] if l['tag'] else []
        if l['id'] in CALLBACK: tags.append('callback')
        lines.append(dict(id=l['id'], scene=ch, rec=REC(l['id']), who='narrator', text=l['text'], say=l['text'], tag=l['tag'],
                          tags=tags, src=l['src'], pic=l['pic'], notes=l['notes']))
    return dict(title="He Gave His Eyes to Science to Find Out Why Pink Looked Blue", episode='WCL-FILM', motif='three numbers',
                acts={str(k): v for k, v in CH.items()}, handles=['three numbers', 'the speck', 'the fold', 'the pairs'], lines=lines)

if __name__ == '__main__':
    v = sys.argv[1] if len(sys.argv) > 1 else '1'
    S = build(); p = os.path.join(H, f'WCL-FILM_script_v{v}.json'); json.dump(S, open(p, 'w'), indent=1, ensure_ascii=False)
    w = sum(len(re.sub(r'\[[^\]]*\]', '', l['text']).split()) for l in S['lines'])
    print(p, len(S['lines']), 'lines', w, 'words', round(w / 160, 1), 'min at 160 wpm')
