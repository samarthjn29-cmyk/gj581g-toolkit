"""WCL-E01 act 7 'What was left': Gate 1 beat sheet rows (Beat_Sheet rows 409-494) from act7_cuts.json.
House style of the reworked acts (LOK-033 Studio Cream, spoken-word chips, the episode's art set: screenprint, abstract
brush, linocut, period paintings; riso as in act 4). Shot plan: ../director/ep01-act07_plan.md. Row = [Beat, Act, Start,
End] + [None x3: E-G are the sheet's formulas] + [Spoken .. Notes] (H-V)."""
import json
C = json.load(open("act7_cuts.json"))


def spoken(t):
    for a, b in [("Ransom's", "Ransome's"), ("Kendall", "Kendal"), ("Deltonisme", "daltonisme"), ("Deltonismo", "daltonismo"),
                 ("colour -sensing", "colour-sensing"), ("fifty -one", "fifty-one"), ("color vision", "colour-vision"),
                 ("colors", "colours"), ("1807", "eighteen oh-seven"), ("1995", "nineteen ninety-five"),
                 ("Remains", '"Remains'), ("Dalton's Eyes.", 'Dalton\'s eyes".'), ("the Dalton,", "the dalton,"),
                 ("something else too", "something else, too"), ("Ransome's idea that", "Ransome's idea, that"),
                 ("the sensing wasn't", "the sensing, wasn't"), ("Today, they", "Today they")]:
        t = t.replace(a, b)
    return t


L = "LOK-033, LOK-010"
DESK = "LOK-033, LOK-010, LOK-027"
BLUR = "LOK-033, LOK-010, LOK-028"
INS = "LOK-033, LOK-010, LOK-029"
CARD = "MOT-001, MOT-003"
DIAG = "MOT-002, MOT-013"
# music map (the Gate 3 cue sheet follows it): story / the turn / story / near-silent explanation / turn / reprise
MUS = [(0, 46.60, "MUS-016"), (46.60, 65.14, "MUS-018"), (65.14, 103.96, "MUS-016"), (103.96, 180.08, "MUS-017"),
       (180.08, 207.75, "MUS-018"), (207.75, 999, "MUS-016")]

# (first beat, last beat, visual, text, motion, transition-in, look, texture, source, map, proof file, new flag, shot note, [per-beat notes])
S = [
 (1, 1, "VIS-064", "TXT-009", "MOT-002", "TRN-015", L, "", "", "", "", "",
  "Calm. A0_title: TRN-015 focus match from a still of act 6 v2's real last frame (Q_waits: the AbstractBrushPlate 'drift', no running head); the same plate keeps drifting and the title band rises.",
  ["Title 7 · WHAT WAS LEFT rises 0.75-1.45. Singularity alone (cue 1). SFX-024 swish at 0.02."]),
 (2, 4, "VIS-064", "TXT-024", "MOT-002", "TRN-001", L, "", "", "", "", "",
  "Calm. A1_manchester: the act 6 plate held (a breath after the funeral), chips only, right third.",
  ["Chip 'for a long time' on 'long'; chip 'Manchester' (accent) on 'Manchester'.",
   "Chip 'the same society' on 'same'.",
   "Chip 'where he read his paper' on 'read'; both un-wipe 0.45 s before the cut."]),
 (5, 7, "VIS-006", "TXT-009, TXT-010, TXT-024", CARD, "TRN-012", DESK, "TEX-009", "SRC-069", "", "", "Yes: SRC-069 Science Museum Group record (text only, no photo)",
  "Calm. A2_record: TRN-012 colour block wipe; CleanUICard (VIS-006) as a museum catalogue record typed on the paper desk: REMAINS OF JOHN DALTON'S EYES · SCIENCE MUSEUM GROUP · OBJECT NO. Y1997.6.38 (fact-check 2 FIX 1; record co8410957, made 1844, Manchester Lit & Phil collection). No image on the SMG record; any Science & Society Picture Library photo needs a paid licence, so text only.",
  ["Record card slides in; field 'Science Museum Group' highlights on 'Science'.",
   "Title field 'Remains of John Dalton's eyes' types on on 'Remains'.",
   "Chip 'listed simply as' (accent) on 'simply'; soft pop."]),
 (8, 9, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-025", CARD, "TRN-011", DESK, "TEX-009", "SRC-067", "", "public/assets/sources/henry1854_p203.jpg", "",
  "Calm. B1_sensing: TRN-011 band wipe; act 6's p.203 line (SRC-067), the sensorial sentence highlighted again as a callback: 'some deficient sensorial or perceptive power'.",
  ["H \"some deficient sensorial or perceptive power\" on 'difference'; chip 'in the sensing' (accent) on 'sensing'.",
   "Chip 'wasn't new' on 'new'."]),
 (10, 12, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-025, TXT-011", CARD, "TRN-026", DESK, "TEX-009", "SRC-068", "", "public/assets/sources/young1807_v2_p315.jpg", "Yes: SRC-068 Young 1807 Lectures vol. 2 p. 315 (new source)",
  "Calm. B2_young: TRN-026 torn paper into Young's 1807 Lectures, vol. 2, p. 315 (SRC-068, Internet Archive, not in copyright): the catalogue entry 'Dalton on some facts relating to the vision of colours' with Young's comment. Source tag THOMAS YOUNG · 1807 · VOL. 2 · P. 315; dateline LONDON · 1807.",
  ["Dateline LONDON · 1807 on 'eighteen'; chip 'while Dalton was still alive' on 'alive'.",
   "Chip 'Thomas Young' (accent) on 'Thomas'; H \"Dalton on some facts relating to the vision of colours\".",
   "H \"it is much more simple to suppose\" on 'different'; chip 'a different guess'."]),
 (13, 15, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-004", DESK, "TEX-009", "SRC-006", "", "public/assets/sources/young1802_p21.jpg", "",
  "Calm. C1_three: TRN-004 canvas pan to Young's 1802 Bakerian lecture p. 21 (SRC-006, new page scan from Wellcome Collection b21037449; fact-check 2 WRONG: p.12 held none of the words). Tag THOMAS YOUNG · 1802 · P. 21.",
  ["H \"the number limited, for instance, to the three principal colours, red, yellow, and blue\" builds from 'only'; chip 'only a few kinds' on 'few'.",
   "Chip 'colour-sensing parts' on 'sensing'.",
   "Chip 'Three.' (140 px, accent) on 'Three'; picture pop."]),
 (16, 18, "VIS-012", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-022", INS, "", "", "", "", "",
  "Peak, then a held breath. C2_young_guess: TRN-022 macro dive from the page into three small lights (ConeTrio VIS-012); the red one goes dark on 'red', labelled YOUNG'S GUESS · ILLUSTRATION, held the whole time the red light is dark (fact-check 2 NOTE: the 1995 answer differs; no yellow light, three plain lights).",
  ["Three lights glow; chip 'simply missing' on 'missing'.",
   "Red light goes dark on 'red' (SFX-005 thump, picture pop); label YOUNG'S GUESS; chip 'Was Young right?' (accent) on 'Was'.",
   "The dark one flickers; chip 'Hold that thought.' on 'Hold'; hold still 1 s."]),
 (19, 21, "VIS-055", "TXT-009, TXT-010, TXT-024", "MOT-002", "TRN-024", L, "", "", "", "", "",
  "Calm, building. E1_151_years: TRN-024 light leak (a jump in time); TimelineRail (VIS-055): the camera pans from 1844 (EXAMINATION) to 1995 (PUBLISHED), years pale until reached.",
  ["Tick 1844 · RANSOME'S EXAMINATION solid; chip '151 years' (120 px, accent) on 'hundred'.",
   "Pan to 1995 on 'nineteen'; tick 1995 · PUBLISHED lands on 'published'.",
   "Chip 'what was left of that eye' on 'left'."]),
 (22, 24, "VIS-006", "TXT-009, TXT-010, TXT-024", CARD, "TRN-013", DESK, "TEX-009", "SRC-070", "", "", "Yes: SRC-070 Hunt et al. 1995 (citation only, no page image)",
  "Peak (the act's turn). E2_answer: TRN-013 flash; CleanUICard citation typed on the desk: Hunt, Dulai, Bowmaker & Mollon · \"The chemistry of John Dalton's color blindness\" · Science 267: 984-988 · 1995 (fact-check 2 FIX 3); a crack of light opens behind it. Tag NEXT EPISODE.",
  ["Citation types on on 'tool'; chip 'a tool Dalton couldn't have imagined' on 'imagined'.",
   "Light cracks open on 'answer'; chip 'the eye gave an answer' (accent); no sub (SFX-025 at its cap).",
   "Tag NEXT EPISODE on 'next'; chip un-wipes 0.45 s before the cut."]),
 (25, 27, "VIS-028", "TXT-009, TXT-024", "MOT-002", "TRN-006", L, "", "SRC-004, SRC-013", "", "", "",
  "Calm. F1_name: TRN-006 push; DuotoneCollage (VIS-028) of the 1834 mezzotint and the geranium (the flower that started it): his life in two pieces, the words land beside.",
  ["Chip 'something else, too' on 'else'.",
   "Chip 'a name' (accent) on 'name'.",
   "Chip 'continental Europe' on 'continental'."]),
 (28, 30, "TXT-023", "TXT-024", "MOT-002", "TRN-021", L, "", "", "", "", "",
  "Peak. F2_daltonism: TRN-021 colour flood; LetterDrop (TXT-023) DALTONISM drops letter by letter on 'Daltonism'; then daltonisme (FRENCH) and daltonismo (SPANISH) as labels below, each on its word.",
  ["DALTONISM drops on 'Daltonism' (ticks); soft pop at lock.",
   "Label 'daltonisme · FRENCH' on 'French'.",
   "Label 'daltonismo · SPANISH' on 'Spanish'."]),
 (31, 35, "VIS-062", "TXT-009, TXT-010, TXT-024", "MOT-002", "TRN-028", L, "", "", "", "", "",
  "Calm (deadpan). G_list: TRN-028 whip pan; CardCarousel (VIS-062): a ring of cards for things named after Dalton; the ring turns to each named one: '1 Da · A UNIT OF ATOMIC MASS' (text card), DALTONISM, then 'AND MORE' cards (fact-check 2 names only the two said).",
  ["Ring turns in; chip 'one thing named after them' on 'one'.",
   "Chip 'a whole list' (accent) on 'whole'.",
   "Ring turns to the next card on 'Among'.",
   "Card '1 Da · A UNIT OF ATOMIC MASS' forward on 'unit'; chip 'the dalton' on 'dalton'.",
   "Card DALTONISM forward on 'thing'; chip 'the thing he couldn't see' (accent)."]),
 (36, 38, "VIS-059", "TXT-009, TXT-010, TXT-024", "MOT-002", "TRN-024", L, "", "SRC-011, SRC-013", "", "public/assets/sources/candle_lighting_mixkit3458.mp4", "",
  "Calm (callback). H_kendal: TRN-024 light leak into candlelight; LayerStage (VIS-059) as act 1's 05-07: the candle world (SRC-011) with the geranium cut-out (SRC-013); dateline KENDAL · AUTUMN 1792 and act 1's reconstruction tag on the modern candle and flower (fact-check 2 NOTE).",
  ["Dateline KENDAL · AUTUMN 1792 on 'Kendal'; chip 'that evening'.",
   "Chips 'a pink flower' and 'a candle' on their words.",
   "Chip 'two brothers' (accent) on 'brothers'."]),
 (39, 41, "VIS-001", "TXT-009, TXT-010, TXT-024, TXT-025", CARD, "TRN-002", DESK, "TEX-009", "SRC-005", "", "public/assets/sources/newton_opticks1704_p90.jpg", "",
  "Calm. I1_newton: TRN-002 drafting wipe onto Opticks 1704 p. 90 (SRC-005), 'the rays to speak properly are not coloured' highlighted on 'never' (lower-case rays as printed; fact-check 2 FIX 4).",
  ["H \"the rays to speak properly are not coloured\" on 'never'.",
   "Chip 'not in the flower, or in the light' on 'flower'.",
   "Chip 'in whoever is looking' (accent) on 'whoever'."]),
 (42, 43, "VIS-017", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-012", INS, "", "", "", "", "",
  "Calm. I2_two_answers: TRN-012 colour block; SwatchRows (VIS-017) as act 1: ONE FLOWER, two rows, PINK and 'Dalton · by day' SKY-BLUE (pp. 29-30), the act 1 swatches returning; tag ILLUSTRATION (fact-check 2 FIX 5).",
  ["Row 1 'most people' PINK on 'two'.",
   "Row 2 'Dalton · by day' SKY-BLUE on 'different'; chip 'different answers' (accent)."]),
 (44, 47, "VIS-020", "TXT-024", "MOT-002", "TRN-025", L, "", "", "", "", "",
  "Peak (the series question). J_your_red: TRN-025 spectrum sweep onto a flat cream field; KineticLine (VIS-020) IS YOUR RED MY RED? built word by word on the words; text alone (the series' hinge).",
  ["Chip 'the question this whole series is about' small on 'question'.",
   "Held; chip un-wipes on 'about'.",
   "KineticLine 'IF DALTON'S PINK WASN'T YOUR PINK' on 'pink'.",
   "KineticLine IS YOUR RED MY RED? lands on 'red' (accent RED); music near-silent; held 1 s past the line."]),
 (48, 50, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-026", DESK, "TEX-009", "SRC-035", "", "public/assets/sources/dalton1793_meteorological_title.jpg", "",
  "Calm. K1_diary: TRN-026 torn paper; Dalton's 1793 Meteorological Observations title page (SRC-035; act 2's weather diary), tag JOHN DALTON · 1793.",
  ["Chip 'the comforting answer' on 'comforting'.",
   "H 'Meteorological Observations' on 'weather'; chip 'the weather in Dalton's diary'.",
   "Chip 'something real is out there' (accent) on 'real'."]),
 (51, 53, "VIS-002", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-004", INS, "", "", "", "", "",
  "Calm. K2_instruments: TRN-004 canvas pan; MinimalDataChart (VIS-002) as eight small thermometer bars reading the same, one a little off (ILLUSTRATION, no numbers on screen).",
  ["Bars rise one by one on 'measures'; chip 'our own instrument' on 'instrument'.",
   "Seven bars level, chip 'most of our instruments agree' on 'agree'; one bar off.",
   "Chip 'the same words' (accent) on 'words'."]),
 (54, 58, "VIS-063", "TXT-009, TXT-024", "MOT-002", "TRN-005", L, "", "", "", "", "",
  "Calm, then strange. L1_made_fresh: TRN-005 ink bleed; ScreenprintLandscape (VIS-063) bloom: the geranium drawn colourless (ink line on cream), and pink blooms only where a drawn eye (from act 5's EyeDiagram line) looks at it, on 'made fresh'. Tag ILLUSTRATION (fact-check 2 FIX 6).",
  ["Chip 'stranger than that' on 'stranger'.",
   "Chip 'no pink out there' on 'no'.",
   "Chip 'only light' (accent) on 'light'.",
   "The eye looks; pink spreads inside its gaze on 'fresh'.",
   "Chip 'inside each person who looks' on 'inside'."]),
 (59, 60, "VIS-001", "TXT-009, TXT-010, TXT-025", CARD, "TRN-017", BLUR, "", "SRC-005", "", "public/assets/sources/newton_opticks1704_p90.jpg", "",
  "Calm. L2_lean: LensSettle (TRN-017) onto p. 90 again, faint (washed blur of the page) with the quote chip; then chip 'the instruments can differ'.",
  ["Quote chip '\"the rays to speak properly are not coloured\" · NEWTON, OPTICKS, 1704' on 'Newton's' (fact-check 2 FIX 7).",
   "Chip 'the instruments can differ' (accent) on 'differ'."]),
 (61, 67, "VIS-011", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-012", INS, "", "", "", "", "",
  "Calm. M_path: TRN-012 colour block; ColourPathMap (VIS-011), the return near the end (its best use): LIGHT lit, OBJECT lit, EYE half-lit, BRAIN and WORDS dim; each stop pulses on its word.",
  ["Map in, all stops dim; chip 'we can't settle that yet' on 'settle'.",
   "Chip 'a lot closer' (accent) on 'closer'.",
   "Chip 'one stop at a time' on 'stop'.",
   "LIGHT pulses on 'light'.",
   "OBJECT pulses on 'object'.",
   "EYE (half-lit) on 'eye'; BRAIN dim on 'brain'.",
   "WORDS dim on 'words'; the map holds."]),
 (68, 71, "VIS-001", "TXT-009, TXT-010, TXT-024", CARD, "TRN-019", DESK, "TEX-009", "SRC-059", "", "public/assets/sources/newton_opticks1704_plate4_part1.jpg", "",
  "Calm. N1_sunlight: TRN-019 prism split (a turn about light); Newton's own Opticks 1704 plate (SRC-059: the prism experiment), tagged ISAAC NEWTON · OPTICKS · 1704; chips on 'every kind of ray'.",
  ["Chip 'something to look at' on 'look'.",
   "Plate settles; the beam's path highlights on 'Newton'.",
   "Chip 'white sunlight' on 'white'.",
   "The spread of colours highlights on 'every'; chip 'every kind of ray' (accent)."]),
 (72, 76, "VIS-016", "TXT-009, TXT-010, TXT-024", "MOT-001", "TRN-022", L, "", "SRC-017", "", "public/assets/sources/rgb_pixels_mixkit258.mp4", "",
  "Calm, then the reveal. N2_screen: TRN-022 macro dive into a white screen; FootagePlate (VIS-016) SRC-017 slow push until the sub-pixels show (act 1's planted line paid off). Tag A SCREEN, UP CLOSE · TODAY.",
  ["Chip 'the white on most screens' on 'white'.",
   "Chip 'like the one in front of you' (accent) on 'front'.",
   "Push in on 'closely'.",
   "Chip 'three kinds of tiny light' on 'three'.",
   "Chips 'red', 'green', 'blue' in their colours on their words."]),
 (77, 78, "VIS-014", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-013", INS, "", "", "", "", "",
  "Peak (the cliffhanger question). O_three_lights: TRN-013 flash; SpectrumStrip (VIS-014) beside three dots (red, green, blue) with a question mark between them.",
  ["Three dots land on 'three'; question mark on 'white'.",
   "Spectrum strip fills on 'rainbow'; chip 'the whole rainbow?' (accent)."]),
 (79, 81, "VIS-008", "TXT-009, TXT-010, TXT-024", CARD, "TRN-011", L, "", "", "", "", "",
  "Calm, personal. P1_next_to_you: TRN-011 band wipe; SplitComparisonCard (VIS-008): one sky (the same), two people (drawn, featureless), YOU and THE PERSON NEXT TO YOU; tag ILLUSTRATION.",
  ["Labels YOU and THE PERSON NEXT TO YOU on 'person'.",
   "One sky above both on 'sky'; chip 'blue' on 'blue'.",
   "Chip 'almost the same thing' on 'almost'."]),
 (82, 85, "VIS-017", "TXT-009, TXT-010, TXT-024", DIAG, "TRN-004", INS, "", "", "", "", "",
  "Calm. P2_your_blue: TRN-004 canvas pan; SwatchRows (VIS-017): YOUR BLUE and THEIR BLUE, very slightly different; tag ILLUSTRATION (fact-check 2 FIX 8); NEXT · THREE NUMBERS on the last line (episode 2 title to confirm before lock).",
  ["Two swatches, the second a shade off, on 'differently'.",
   "Chip 'a colour-vision test' on 'test'.",
   "Chip 'sort colours the same way' on 'sort'; chip 'whether their blue looks like yours' on 'blue'.",
   "Chip 'a harder question' (accent) on 'harder'; tag NEXT · THREE NUMBERS."]),
 (86, 86, "VIS-064", "TXT-024", "MOT-002", "TRN-011", L, "", "", "", "", "",
  "Calm, the episode's last frame. Q_live_well: TRN-011 band; AbstractBrushPlate (VIS-064) 'pool'; plain end card (channel name and logo not decided): chip 'live well.' then WHERE COLOUR LIVES · EPISODE 1; Singularity reprise alone to 234.16.",
  ["Chip 'live well.' (accent) on 'live'; series line fades in after; music alone to the end."]),
]

rows = []
for first, last, vis, txt, mot, trn, look, tex, src, mp, proof, new, note, notes in S:
    for k, bi in enumerate(range(first, last + 1)):
        bid, s, e, line = C[bi - 1]
        music = next(m for a, b, m in MUS if a - 0.01 <= s < b)
        sfx = []
        if bi == first and trn != "TRN-001":
            sfx.append({"TRN-020": "SFX-016", "TRN-026": "SFX-016", "TRN-022": "SFX-024", "TRN-015": "SFX-024", "TRN-006": "SFX-024",
                        "TRN-028": "SFX-024", "TRN-024": "SFX-024", "TRN-011": "SFX-024", "TRN-004": "SFX-024", "TRN-012": "SFX-024",
                        "TRN-013": "SFX-024", "TRN-019": "SFX-024", "TRN-025": "SFX-024", "TRN-002": "SFX-024", "TRN-005": "SFX-024"}.get(trn, "SFX-024"))
        nl = notes[k].lower()
        if "chip" in nl or "label" in nl or "card" in nl:
            sfx.append("SFX-026")
        if "thump" in nl:
            sfx.append("SFX-005")
        if "(ticks)" in nl:
            sfx.append("SFX-015")
        if "low whoosh" in nl:
            sfx.append("SFX-020")
        sfx = ", ".join(dict.fromkeys(x for s_ in sfx for x in s_.split(", ")))
        n = (note + " " if k == 0 else "") + notes[k]
        rows.append([bid, "7", f"{s:.2f}", f"{e:.2f}"] + [None, None, None] +
                    [spoken(line), vis, txt, mot, trn if k == 0 else "TRN-001", look, sfx, music, tex, mp, "", src, proof if k == 0 else "",
                     new if k == 0 else "", n])
assert len(rows) == len(C), (len(rows), len(C))
json.dump(rows, open("act7_rows.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows")
