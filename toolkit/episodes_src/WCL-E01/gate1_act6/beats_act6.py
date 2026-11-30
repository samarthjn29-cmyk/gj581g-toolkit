"""WCL-E01 act 6 'The eyes are opened': Gate 1 beat sheet rows (Beat_Sheet rows 334-404) from act6_cuts.json.
Built straight in the house style of the reworked acts (LOK-033 Studio Cream, spoken-word chips, the episode's art set:
linocut, abstract brush; period pages first). Shot plan: ../director/ep01-act06_plan.md. Each shot's IDs and note are set
once; every beat gets its own note line. Row = [Beat, Act, Start, End] + [Spoken .. Notes] (H-V); E-G are the sheet's."""
import json, sys
C = json.load(open("act6_cuts.json"))


def spoken(t):
    for a, b in [("50 years", "Fifty years"), ("77", "seventy-seven"), ("July 1844.", "July eighteen forty-four."),
                 ("26th", "twenty-sixth"), ("27th", "twenty-seventh"), ("Ransom", "Ransome"), ("Little rain this day.", '"Little rain this day."'),
                 ("is perfectly pellucid and free from colour.", 'is "perfectly pellucid and free from colour".'),
                 ("see -through", "see-through"), ("also perfectly colourless.", '"also perfectly colourless".'),
                 ("yellowish, but", "yellowish. But"), ("holds it up and", "holds it up, and"),
                 ("was as great as ever.", '"was as great as ever".'), ("from some deficient", 'from "some deficient'),
                 ("eye itself.", 'eye itself".'), ("in 1844,", "in eighteen forty-four,")]:
        t = t.replace(a, b)
    return t


L = "LOK-033, LOK-010"
DESK = "LOK-033, LOK-010, LOK-027"
BLUR = "LOK-033, LOK-010, LOK-028"
INS = "LOK-033, LOK-010, LOK-029"
CARD = "MOT-001, MOT-003"
DIAG = "MOT-002, MOT-013"
H = "SRC-067"
# music map (Gate 3 cue sheet follows it): story / quiet / explanation / the turn / verdict / reprise
MUS = [(0, 21.47, "MUS-016"), (21.47, 84.93, "MUS-017"), (84.93, 121.37, "MUS-018"), (121.37, 162.67, "MUS-017"), (162.67, 999, "MUS-016")]

# (first beat, last beat, visual, text, motion, transition-in, look, texture, source, map, proof file, new flag, shot note, [per-beat notes])
S = [
 (1, 1, "VIS-014", "TXT-009", "MOT-002", "TRN-015", "LOK-009, LOK-010", "", "", "", "", "",
  "Calm. A0_title: TRN-015 focus match from a still of act 5 v2c's last frame (P_open_it: the eye plate, zoomed, dashed line); the eye's dark pupil becomes the title band. Theme LOK-009 for this shot only (dark, as act 5's A0), the act's cream from the slide into A.",
  ["Title 6 · THE EYES ARE OPENED rises 0.75-1.45. Singularity alone (cue 1). SFX-001 at 0.02; SFX-006 at 2.30 for the slide."]),
 (2, 4, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-011", CARD, "TRN-007", DESK, "TEX-009", "SRC-009", "", "public/assets/sources/manchester_plan_1794.jpg", "",
  "Calm. A_manchester: TRN-007 slide; ArchivalScanCard on SRC-009 (Manchester plan 1794: the town of act 3's talk), side left, on the cream paper desk (TEX-009), tagged MANCHESTER · 31 OCT 1794 (the plan carries no 1844 claim; fact-check 2 FIX 1). The 1844 dateline sits on the bare desk, not on the plan. Chips right of the card at x 1110.",
  ["Chip 'fifty years' on 'Fifty' (2.40), then 'that talk in Manchester' on 'talk'.",
   "Chip 'someone does.' accent on 'someone'; soft pop.",
   "Dateline MANCHESTER · JULY 1844 on the desk on 'July'; chip '1844' (120 px, accent) on 'eighteen'."]),
 (5, 9, "VIS-001, VIS-060", "TXT-009, TXT-010, TXT-024", CARD, "TRN-006", DESK, "TEX-009", "SRC-004, SRC-031", "", "public/assets/sources/dalton_turner1834.jpg", "",
  "Calm. B_famous: TRN-006 push; the Turner mezzotint of Dalton (SRC-004, 1834) as a portrait card, side left; a sticker of his 1808 atomic symbols (SRC-031, VIS-060) lands on 'atom'. Tag JOHN DALTON · MEZZOTINT · 1834 (fact-check 2 FIX 2). Chips on the spoken words only.",
  ["Chip 'seventy-seven' (110 px, accent) on 'seventy'.",
   "Chip 'famous' on 'famous'.",
   "Sticker SRC-031 symbols on 'atom' (paper sound SFX-016); chip 'the atom' on 'atom'.",
   "Chip 'president' (accent) on 'president'.",
   "Chip 'where he first described his eyes' on 'described'; it un-wipes 0.45 s before the cut."]),
 (10, 11, "VIS-068", "TXT-024", "MOT-002", "TRN-011", L, "", "", "", "", "",
  "Calm. C1_evening: TRN-011 paper band wipe; LinocutPlate (VIS-068) candle scene, the night of 26 July (no picture exists; the print is honest as a drawing; no style tag, Sam 30 Nov). Chips right of the flame (x 1150).",
  ["Chip 'the twenty-sixth' on 'twenty'.",
   "Chip 'one last entry' on 'last', then 'his weather diary' on 'weather'; both un-wipe 0.45 s before the cut."]),
 (12, 15, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-025, TXT-011", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p199.jpg", "Yes: SRC-067 Henry 1854 pp.198-203 (new source)",
  "Calm. C2_last_line: TRN-020 page turn out of the linocut onto Henry 1854 p.199 (SRC-067), side left, source tag WILLIAM HENRY · 1854 · P. 199. The account of the last entry and of his death, highlighted as said.",
  ["H1 \"little rain this\" and H2 \"day\" (the word he added last) on 'Little'; quote chip 'Little rain this day.' beside.",
   "Dateline 27 JULY 1844 on 'twenty-seventh'; H3 \"his housekeeper found him in a state of insensibility\" on 'next'.",
   "Chip 'found collapsed' on 'found'.",
   "H4 \"before medical attendance could be procured\" on 'before'; the callout dims the rest of the page."]),
 (16, 17, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-017", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p199.jpg", "",
  "Calm. D_ransome: LensSettle (TRN-017) inside the scene, the same page lower on the line 'My highly valued friend, Mr. Joseph A. Ransome, Dalton's medical attendant'; the callout dim keeps the 1837 stroke account below it unreadable (fact-check 2 FIX 3).",
  ["H5 \"Mr. Joseph A. Ransome\" on 'Joseph'; chip 'a surgeon' on 'surgeon'.",
   "Chip 'Joseph Ransome' (accent) on 'Joseph'; chip 'all he can do' on 'All'."]),
 (18, 18, "VIS-001", "TXT-010, TXT-024", CARD, "TRN-007", BLUR, "", "SRC-007", "", "public/assets/sources/henry1854_p25_wish_line.png", "",
  "Calm. D2_the_wish: TRN-007 slide; act 3's wish-line strip (SRC-007 p.25, 'his strongly expressed wish'), on its own page blurred (24 px+), washed light and cropped so the 'vitreous humour was of a pale yellow colour' line is never readable (fact-check 2 FIX 4); highlight on 'wish'. Callback, so 'what Dalton asked' has its proof on screen.",
  ["Highlight \"his strongly expressed wish\" on 'asked'; chip 'what Dalton asked' (accent)."]),
 (19, 19, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p201.jpg", "",
  "Calm. E1_next_day: TRN-020 page turn to Henry p.201 (Ransome's own account), source tag WILLIAM HENRY · 1854 · P. 201; crop ends above 'The weight of the brain' (the Bally / 'organ of colour' passage is never shown; fact-check 2 FIX 5).",
  ["H \"On the following day, an examination of the head\" on 'next'; chip 'the next day'."]),
 (20, 22, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p202.jpg", "",
  "Calm. E2_in_situ: TRN-020 page turn to p.202, source tag WILLIAM HENRY · 1854 · P. 202; every p.202 crop starts below the page's first four lines (Bally's phrenology 'explanation'), or the callout dims them (fact-check 2 FIX 6).",
  ["H \"The eyes, in situ, presented no peculiarity\" on 'looks'; chip 'where they are'.",
   "Chip 'they look normal' (accent) on 'normal'; H \"I removed them\" on 'removes'.",
   "H \"at my leisure\" on 'carefully'; chip 'more carefully later'."]),
 (23, 26, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-025", CARD, "TRN-017", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p202.jpg", "",
  "Calm. F_pellucid: LensSettle (TRN-017) inside the scene, p.202 closer on the humours paragraph.",
  ["H \"I sacrificed one to the determination of the colour of the three humours\" on 'first'; chip 'the first eye'.",
   "H \"perfectly pellucid and free from colour\" begins on 'clear'.",
   "Quote chip 'perfectly pellucid and free from colour' on 'perfectly'.",
   "Chip 'pellucid = see-through' (accent) on 'see'."]),
 (27, 29, "VIS-022", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-022", INS, "", "", "", "", "",
  "Calm. F2_jelly: TRN-022 macro dive into the eye; EyeDissection (VIS-022): cut line traces, the front cap lifts on 'behind', the jelly shows Dalton's guessed blue tint, then clears on 'colourless'. Tag ILLUSTRATION. Line art only.",
  ["Cut line on 'jelly'; cap lifts on 'behind'; part label 'vitreous humour' on 'vitreous'.",
   "Jelly tint blue (DALTON'S GUESS) on 'suspected'; chip 'the one Dalton suspected'.",
   "Tint clears on 'colourless'; chip 'also perfectly colourless' (accent)."]),
 (30, 33, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-022", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p202.jpg", "",
  "Peak at the end. G_lens: macro dive out to p.202 (the lens line); then the act's first punch 'No blue.' alone, big, with a picture pop (hitSec) and SFX-005 thump.",
  ["H \"The crystalline lens was slightly amber-coloured\" on 'lens'; chip 'a little yellowish'.",
   "H \"as usual in persons of advanced age\" on 'normal'; chip 'normal at Dalton's age' (accent).",
   "Chip 'lenses yellow as they get older' on 'yellow'.",
   "Page dims; chip 'No blue.' (160 px, accent) on 'No', picture pop + SFX-005 thump (1 of 4)."]),
 (34, 35, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-001", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p202.jpg", "",
  "Calm. I1_second_eye: the same page, lower paragraph: 'In the other eye, the posterior part being removed ...'.",
  ["H \"In the other eye\" on 'second'; chip 'something stranger' on 'stranger'.",
   "H \"the posterior part being removed\" on 'cuts'; chip 'cuts away the back'."]),
 (36, 38, "VIS-032", "TXT-009, TXT-010, TXT-024", "MOT-002", "TRN-006", L, "", "SRC-004", "", "public/assets/sources/dalton_turner1834.jpg", "",
  "Peak (the act's one designed flashy move). I2_window: LensDive (VIS-032) on Dalton's 1834 portrait; brackets on his eye (the pupil behind the spectacle glass) on 'window', the dive into it; ILLUSTRATION on screen from here to the end of L (fact-check 2 FIX 7); inside, a scarlet and a green paper scrap (ILLUSTRATION). Calm push after the dive.",
  ["Brackets lock on his eye on 'window'; chip 'a little window'.",
   "The push into the lens on 'holds'; the stage circle opens.",
   "Scarlet and green scraps land on 'scarlet' / 'green'; chips 'scarlet' and 'green' in their own colours."]),
 (39, 44, "VIS-032", "TXT-009, TXT-010, TXT-024, TXT-025", "MOT-002", "TRN-001", L, "", "SRC-004, " + H, "", "", "",
  "Calm, then the turn. J_guess: the stage held (startSec); Dalton's guessed blue tint over the scraps (tagged IF DALTON WAS RIGHT) dulls the scarlet; a still beat for 'Make your guess.'; on 'doesn't' the tint drains and the scarlet is bright; Ransome's p.202 quote chip.",
  ["Tint (blue, 0.55) brushes in on 'right'; tag IF DALTON WAS RIGHT.",
   "Chip 'dull and dark' on 'dull'.",
   "Chip 'Make your guess.' (accent) on 'Make'; the picture holds still 1.2 s (the viewer's moment).",
   "Tint clears on 'doesn't'; chip 'It doesn't.' (140 px, accent), picture pop; soft pop.",
   "Quote chip '\"was as great as ever\"' builds on 'difference'; tag RANSOME · IN HENRY 1854 · P. 202 (fact-check 2 FIX 8).",
   "Quote chip lands on 'great'; scarlet and green full."]),
 (45, 47, "VIS-032", "TXT-009, TXT-024", "MOT-002", "TRN-001", L, "", "SRC-004", "", "", "",
  "Calm (deadpan). L_literal: the lens ring brightens and opens out to fill the frame (mode 'open', the pay-off of act 1's dive); chips stay small.",
  ["Chip 'the most literal attempt in history' on 'literal'.",
   "Chip 'through someone else's eyes' on 'through'.",
   "Ring opens on 'world'; chip 'just as it always did' on 'always'."]),
 (48, 50, "VIS-022", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-007", INS, "", "", "", "", "",
  "Peak (verdict). K_wrong: TRN-007 slide; EyeDissection open, the jelly clear (no tint). Chips 'Dalton's theory' and 'wrong' (accent, 140 px) on their words; tag ILLUSTRATION.",
  ["Chip 'Dalton's theory' on 'theory'; chip 'wrong' (140 px, accent) on 'wrong'.",
   "Chip 'Not a little wrong.' on 'Not'.",
   "Part label 'clear' on the jelly on 'clear'; chip 'the fluids were clear'."]),
 (51, 53, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p202.jpg", "",
  "Calm. N1_brewster: page turn back to p.202's last lines: 'Sir David Brewster visited me shortly after this examination ... he agreed with me'.",
  ["H \"Sir David Brewster visited me\" on 'Brewster'; chip 'Sir David Brewster'.",
   "Chip 'a Scottish scientist who studied light' on 'Scottish'.",
   "H \"he agreed with me\" on 'agree'; chip 'They agree.'"]),
 (54, 56, "VIS-001", "TXT-009, TXT-010, TXT-025", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p203.jpg", "",
  "Calm. N2_sensorial: page turn to p.203's first lines, the sentence highlighted as said; the quote chip carries it (quiet music span).",
  ["H \"vision arose from some deficient sensorial or perceptive\" on 'some'.",
   "H \"power, rather than from any peculiarity in the eye itself\" on 'power'.",
   "Quote chip on 'peculiarity'; held 2 s."]),
 (57, 63, "VIS-019", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-007", INS, "", "", "", "", "",
  "Calm. O_window: TRN-007 slide; EyeDiagram (VIS-019) section: the front (cornea, lens, jelly) glows clear, a question mark settles at the optic nerve behind the eye, not on the retina (p.202: the retina 'presented no peculiarity'; fact-check 2 FIX 9), and dims on 'check'. Tag ILLUSTRATION.",
  ["Front glow on 'plain'; chip 'fine as a window' on 'fine'.",
   "Chip 'fine as a window' (accent) lands; front stays clear.",
   "Question mark at the optic nerve on 'part'.",
   "Chip 'the part that does the sensing' on 'sensing'.",
   "Chip 'a good one' on 'good'.",
   "Chip '1844' on 'eighteen'; chip 'nobody can look' on 'nobody'.",
   "Question mark dims on 'check'."]),
 (64, 68, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-011", CARD, "TRN-020", DESK, "TEX-009", H, "", "public/assets/sources/henry1854_p203.jpg", "",
  "Calm. P_funeral: page turn to p.203 (PUBLIC FUNERAL): 'visited by upwards of forty thousand spectators', 'The public funeral took place on Monday, August 12'. Dateline MANCHESTER · 12 AUGUST 1844.",
  ["Dateline MANCHESTER · 12 AUGUST 1844 on 'couple'.",
   "H \"The public funeral took place on Monday, August 12\" on 'public'; chip 'a public funeral'.",
   "H \"visited by upwards of forty thousand spectators\" on 'Tens'; chip 'tens of thousands' (accent).",
   "Chip 'very few of them know' on 'Very'.",
   "Chip 'as he asked' on 'asked'; un-wipes 0.45 s before the slide."]),
 (69, 71, "VIS-064", "TXT-024", "MOT-002", "TRN-011", L, "", "", "", "", "",
  "Calm, the act's close. Q_waits: TRN-011 band wipe; AbstractBrushPlate (VIS-064) 'drift', quiet; two chips only. Singularity reprise alone for the last 2 s; the last frame (plate, no running head) is act 7's first.",
  ["Chip 'put away' on 'put'.",
   "Chip 'And it waits.' (accent) on 'waits'.",
   "Hold; music alone to 184.40."]),
]

rows = []
for first, last, vis, txt, mot, trn, look, tex, src, mp, proof, new, note, notes in S:
    for k, bi in enumerate(range(first, last + 1)):
        bid, s, e, line = C[bi - 1]
        music = next(m for a, b, m in MUS if a - 0.01 <= s < b)
        sfx = []
        if bi == first and trn not in ("TRN-001",):
            sfx.append({"TRN-020": "SFX-016", "TRN-022": "SFX-024", "TRN-015": "SFX-001, SFX-006"}.get(trn, "SFX-020" if trn == "TRN-006" else "SFX-006"))
        if "chip" in notes[k].lower() or "Chip" in notes[k]:
            sfx.append("SFX-026")
        if "thump" in notes[k]:
            sfx.append("SFX-005")
        if "Sticker" in notes[k]:
            sfx.append("SFX-016")
        sfx = ", ".join(dict.fromkeys(x for s_ in sfx for x in s_.split(", ")))
        n = (note + " " if k == 0 else "") + notes[k]
        v_, src_ = vis, src
        if first == 5 and bi < 7:  # the atomic-symbols sticker lands on 'atom' (beat 7): not on screen before it
            v_, src_ = "VIS-001", "SRC-004"
        rows.append([bid, "6", f"{s:.2f}", f"{e:.2f}"] + [None, None, None] +
                    [spoken(line), v_, txt, mot, trn if k == 0 else "TRN-001", look, sfx, music, tex, mp, "", src_, proof if k == 0 else "", new if k == 0 else "", n])
assert len(rows) == len(C), (len(rows), len(C))
json.dump(rows, open("act6_rows.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows")
