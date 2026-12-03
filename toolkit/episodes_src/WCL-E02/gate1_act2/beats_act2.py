"""WCL-E02 act 2 'The shelf that waits': Gate 1 beat sheet rows (Beat_Sheet rows 83-160) from act2_cuts.json, built
the six-channel way from the start (Sam, 2 Dec 2026; STYLE_GUIDE 'The six channels as the guiding light'; DIRECTOR
rules 20-30): real sources first (period pages, plates, prints, photos), drawn art only for what cannot be shown
(tagged ILLUSTRATION / SIMULATION, ~9% of the act), period look (Rose Clay, paper/desk/blur grounds) for 1855-1875,
modern look (Forest, clean panels) for 1986/2012/today, grounds built from the shot's own material.
Row = [Beat, Act, Start, End] + [None x3: E-G are the sheet's formulas] + [Spoken .. Notes] (H-V).
NEW-1..NEW-15 are the new sources (act2_new_assets in act2_onscreen.md, proposed SRC-088..SRC-102); written literally
so the register check reads FIX 'Planned (build at Gate 2)' until Sam approves and they are registered.
SFX sit only on the beat where they fire. Bed MUS-021 Uneasy Silence under the whole act; MUS-011 on the two sweeps.
Act 2 opens on act 1's last frame (V_wait: ObjectEntrance of the period cards on the Forest card with the struck list)."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open("act2_cuts.json"))
W = json.load(open("act2_words_trimmed.json"))


def w(word, after=0.0, end=False):
    for t, a, b in W:
        if t.strip('.,?!"').lower() == word.strip('.,?!"').lower() and a >= after - 1e-6:
            return f"{(b if end else a):.2f}"
    raise KeyError(word)


def spoken(t):
    for a, b in [(r"\b1855\b", "eighteen fifty-five"), (r"\b1986\b", "Nineteen eighty-six"), (r"Frithjof", "Frithiof"),
                 (r"P \.G\. Tate", "P. G. Tait"), (r"Science Society", "science society"), (r"Science Museum group in", "Science Museum Group, in"),
                 (r"First, a Manchester", "First a Manchester"), (r"Today, they're", "Today they're"),
                 (r"long -wave", "long-wave"), (r"middle -wave", "middle-wave"), (r"so -called", "so-called"),
                 (r"red -green", "red-green"), (r"light -sensitive", "light-sensitive"), (r"the eyes three", "the eye's three"),
                 (r"head on", "head-on"), (r"subtitle, The$", 'subtitle. "The'),
                 (r"^The$", '"The'), (r"^Danger Attending the Present System of$", 'danger attending the present system of'),
                 (r"Railway and Marine Coloured Signals\.", 'railway and marine coloured signals."'),
                 (r"In plain words, trains", "In plain words? Trains"), (r"spin and", "spin, and"), (r"driver or", "driver, or"),
                 (r"engine, both had died,", "engine. Both had died."), (r"so neither", "So neither"),
                 (r"crash cannot be", 'crash "cannot be'), (r"blindness alone\.", 'blindness alone."'), (r"colour blindness alone", "color blindness alone"),
                 (r"thinking\.", "thinking..."), (r"what exactly\?", "what, exactly?"), (r"He noted, Dalton's blue fluid has not", 'He noted Dalton\'s blue fluid "has not'),
                 (r"by anatomists\.", 'by anatomists."'), (r"idea is exactly", "idea is exactly"), (r"fragments is the man", "fragments... is the man"),
                 (r"First then,", "First, then,"), (r"I have got", '"I have got'), (r"yesterday\.", 'yesterday."'),
                 (r"^He is absent today\.$", '"He is absent today'), (r"^I hope not in fear of the top\.$", 'I hope not in fear of the top."'),
                 (r"in my class\.", "in my class.")]:
        t = re.sub(a, b, t)
    return t


ROSE, FOREST = "LOK-036, LOK-010", "LOK-037, LOK-010"
BLUR = ", LOK-028"
P = "public/assets/sources/"
MUS = "MUS-021"
MUS_EXTRA = {"E02-A2-09": "MUS-011", "E02-A2-33": "MUS-011"}
# NEW sources (act2_onscreen.md, NEW-ASSETS): proposed IDs
NEW = {"NEW-1": "SRC-088 Wilson 1855 title page", "NEW-2": "SRC-089 Wilson 1855 pp. 153/159 Maxwell's letter as printed",
       "NEW-3": "SRC-090 Maxwell, Stodart engraving 1881", "NEW-4": "SRC-091 Maxwell holding his colour top (photo)",
       "NEW-5": "SRC-092 Tait, Hole etching 1884", "NEW-6": "SRC-093 Maxwell to Tait 1859 quotation (text only)",
       "NEW-7": "SRC-094 Lagerlunda wreck photo, Nov 1875", "NEW-8": "SRC-095 Holmgren photo 1892",
       "NEW-9": "SRC-096 Holmgren colour plate + title (French ed.)", "NEW-10": "SRC-097 Roberts 1884 Berlin wools table",
       "NEW-11": "SRC-098 Mollon & Cavonius 2012 quotation (text only)", "NEW-12": "SRC-099 Nathans 1986 Science citations (text only)",
       "NEW-13": "SRC-100 Young, Thomson stipple 1840 after Lawrence", "NEW-14": "SRC-101 Manchester Blitz photo H 6318, 23 Dec 1940",
       "NEW-15": "SRC-102 Stoplight time-lapse, Mixkit 127 (TODAY)"}
nf = lambda *k: "; ".join(f"{x}: {NEW[x]}" for x in k)

# shot: (vis, txt, mot, trn-in, look, tex, src, proof, new, shot note, [(beat note, sfx, overrides)])
S = {
"A": ("VIS-058", "TXT-024, TXT-011, TXT-010", "MOT-001, MOT-013", "", FOREST, "TEX-007", "SRC-004, SRC-076, SRC-067, SRC-082", "", "",
      "Calm (bridge; act 1's last frame). A THE CARDS: ObjectEntrance (VIS-058) held exactly as act 1 V_wait ends (Forest card, the period cards SRC-004 1834 / SRC-076 1803 / SRC-067 1854 with their year stamps, the lab card SRC-082, and the struck list at the right); no transition-in (act 1 -> act 2 is one frame). Channel: PolyMatter held layout with builds + Search Party year stamps. One slow drift 1.00 -> 1.02. Eye [960, 520].",
      [(f"The period cards hold; on 'shelf' {w('shelf.')} the Henry 1854 card (SRC-067) lifts slightly forward (the others stay only this beat: SRC-076 and SRC-082 are at their episode limits) and a small serif label sets in the card's empty margin `WHAT WAS LEFT, KEPT DRY` (option O; Howtown).", "", {}),
       (f"The other cards slide off left (SFX-024 soft); the Henry 1854 card holds alone with the struck list (`Dalton: a blue fluid`, `Young: no “red” fibres`, both struck in act 1) dimmed to 50%.", "SFX-024", {"src": "SRC-067"}),
       (f"Keyword chip `READ THEM?` lands under the list on 'read' {w('read', 4.0)} (TXT-024, SFX-026). Out: slide.", "SFX-026", {"src": "SRC-067"})]),
"B": ("VIS-053", "TXT-024, TXT-011, TXT-010", "MOT-002, MOT-013", "TRN-007", ROSE, "TEX-009", "", "", "",
      "Calm (who kept them). B THE KEEPERS: TRN-007 SlideAcross (SFX-024). EvidenceChain (VIS-053), a chain of hands on a kraft paper ground (TEX-009 placement ground): node 1 the fragments (text node), node 2 `DALTON HALL · A STUDENT HALL, MANCHESTER`, node 3 `MANCHESTER LIT & PHIL` (text node; SRC-077, Dalton lettered as the society's President, would fit here but is at its 6-beat limit after act 1: Sam may raise it to 7), node 4 (dashed until D) `SCIENCE MUSEUM GROUP`. Channel: Search Party network of boxed mono nodes + white connectors; PolyMatter build one node per beat. Eye [960, 540].",
      [(f"Node 2 `DALTON HALL` builds on 'student hall' {w('student')}; connector draws from the fragments node (SFX-026 on the node).", "SFX-024, SFX-026", {}),
       (f"Node 3 lands on 'Then' {w('Then')}: `MANCHESTER LITERARY & PHILOSOPHICAL SOCIETY` completes on 'Society' {w('Society.')} (SFX-026).", "SFX-026", {})]),
"C": ("VIS-016", "TXT-011, TXT-010", "MOT-001, MOT-013", "TRN-017", ROSE + BLUR, "", "NEW-14", P + "blitz_manchester1940_h6318.jpg", nf("NEW-14"),
      "Calm (a real night). C AIR RAIDS: TRN-017 LensSettle onto the real photo (War Office photographer Lockeyear, Manchester, night of 23 Dec 1940) at its own square shape on a rounded card over its own blur (option B; LOK-028 blur 1 of 5). Year stamp `/1940` top-left inside the print (A); place pill `MANCHESTER` bottom-left. Drift 1.00 -> 1.02. No SFX-003 (keep the shutter for M). Channel: Search Party archival-on-card + stamp. Eye [960, 500].",
      [(f"Card settles; `/1940` and `MANCHESTER` in; plate line `AIR RAID · DECEMBER 1940` lands on 'air raids' {w('air')} (MOT-014 settle).", "", {"mot": "MOT-001, MOT-014, MOT-013"}),
       (f"Deadpan hold: nothing new under 'Not a sentence you expect to say about an eye' (the joke lands on stillness); the plate line un-wipes 0.4 s before the cut.", "", {})]),
"D": ("VIS-006", "TXT-011, TXT-010", "MOT-002, MOT-013", "TRN-011", FOREST, "", "SRC-069", "", "",
      "Calm (today). D THE RECORD: TRN-011 PaperBandWipe (up, light; SFX-024) to Forest. CleanUICard (VIS-006) rebuilt museum record in a rounded outlined panel (Search Party article rebuild): outlet line `SCIENCE MUSEUM GROUP COLLECTION` small in red, title `Remains of John Dalton's eyes`, `OBJECT Y1997.6.38`; the B chain's dashed node 4 is echoed as a chip `SINCE 1997 · MANCHESTER`. No photo (none licensed). Channel: Search Party UI rebuild. Eye [960, 480].",
      [(f"Panel lands; `Science Museum Group` lit on 'Science Museum' {w('Science', 18.0)}; `MANCHESTER` pill on 'Manchester' {w('Manchester.', 20.0)} (SFX-026).", "SFX-024, SFX-026", {})]),
"E": ("VIS-050", "TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-012", ROSE, "TEX-007", "NEW-1, NEW-7, NEW-9, NEW-14", "", nf("NEW-1", "NEW-7", "NEW-9"),
      "Calm (the turn outward). E OUT IN THE WORLD: TRN-012 ColourBlockWipe (Prussian, the colour of Dalton's wrong guess; MUS-011 sweep, SFX-024). CollageGround (VIS-050, 1 of 2) of the act's own real sources, dimmed 0.55: Wilson's title page, Holmgren's plate, the Lagerlunda photo, the Blitz print; one keyword chip. Channel: Johnny Harris collage of the act's sources; Vox keyword. Eye [960, 540].",
      [(f"Block wipes on 'But' {w('But', 21.0)}; the collage pieces settle one by one.", "SFX-024", {}),
       (f"Keyword chip `A PROBLEM` lands centre-low on 'problem' {w('problem.')} (TXT-024, SFX-026); the Wilson piece brightens (it is where the next cut goes).", "SFX-026", {})]),
"F": ("VIS-072", "TXT-011, TXT-024, TXT-010", "MOT-014, MOT-013", "TRN-015", ROSE + ", LOK-027", "", "NEW-1", P + "wilson1855_title.jpg", nf("NEW-1"),
      "Calm (evidence page 1 of 2). F WILSON'S TITLE: TRN-015 FocusMatchCut from the collage's Wilson piece into PageStage (VIS-072) `spotlight` of the real title page (Wellcome b33780791, Public Domain Mark), held 13.4 s (>= 4 s before the lit phrase). Year stamp `/1855` top-left inside the page (A); plate data beside the page (option N): `RESEARCHES ON COLOUR-BLINDNESS / GEORGE WILSON, M.D. / EDINBURGH · 1855`. Then the subtitle lit (option F, rest dims 40%). Channel: Search Party lit phrase + Phil Edwards plate data. Ground: a lit kraft desk under the page (LOK-027; the act's blur grounds are kept for photos and prints). Eye [900, 560].",
      [(f"Page lands (SFX-006 as it settles); dateline `EDINBURGH · 1855` on 'Edinburgh' {w('Edinburgh,')} (TXT-011, MOT-014); `/1855` stamp in.", "SFX-006", {}),
       (f"Plate data builds line by line from 'George Wilson' {w('George')} (N, no chip).", "", {}),
       (f"Chip `CALLED THE FIRST BOOK ON COLOUR BLINDNESS` on 'first book' {w('first', 29.0)} (TXT-024).", "", {}),
       (f"Spotlight slides down to the subtitle block on 'look at the subtitle' {w('look')}; plate data un-wipes.", "", {}),
       (f"Subtitle lit word by word from 'The danger' {w('Danger')}: `THE DANGER ATTENDING THE PRESENT SYSTEM OF` (rest of page dims 40%); one red-pen underline lands under it (SFX-017, the act's first ink line).", "SFX-017", {}),
       (f"`RAILWAY AND MARINE COLOURED SIGNALS` lit on 'Railway' {w('Railway')}; the red-pen underline leaves 0.35 s before the cut. Out: drafting wipe from the underline.", "", {})]),
"G": ("VIS-017", "TXT-010", "MOT-002, MOT-013", "TRN-002", ROSE, "TEX-009", "", "", "",
      "Calm (plain words; ILLUSTRATION). G TALKING IN COLOUR: TRN-002 DraftingWipe (J-cut; the underline becomes the rail). SwatchRows (VIS-017) as two lamp rows on a dark kraft ground, the rows named only with the subtitle's own words: `RAILWAY SIGNALS` with a red and a green lamp disc, `MARINE SIGNALS` with a red and a green lamp disc; the discs blink once each, slow. Tag ILLUSTRATION (no claim about which colour meant what). Channel: PolyMatter flat icons on a ground; Vox simple diagram. Eye [960, 520].",
      [(f"Row 1 builds on 'trains' {w('trains')}: `RAILWAY SIGNALS` + two discs (one soft blink).", "", {}),
       (f"Row 2 builds on 'ships' {w('ships')}: `MARINE SIGNALS` + two discs; both rows blink once together on 'colour' {w('colour.', 42.0)}.", "", {})]),
"H": ("VIS-058", "TXT-010", "MOT-015, MOT-013", "TRN-007", ROSE, "TEX-009", "NEW-1, NEW-2, NEW-3", P + "wilson1855_p153_maxwell_letter.jpg; " + P + "wilson1855_p159_maxwell_signed.jpg", nf("NEW-2", "NEW-3"),
      "Calm. H THE LETTER IN THE BOOK: TRN-007 SlideAcross (SFX-024). ObjectEntrance (VIS-058) on a lit desk (kraft, TEX-009 ground): the Wilson title page lies left as the book; on 'reprinted' the printed letter page (p. 153, heading `ON THE THEORY OF COLOURS IN RELATION TO COLOUR-BLINDNESS · BY JAMES CLERK MAXWELL · IN A LETTER TO DR G. WILSON`) slides out from under it (MOT-015, landing sound SFX-028 paper). Not read (object only; no lit phrase). Channel: Phil Edwards real object + Search Party portrait badge. Eye [1150, 520].",
      [(f"The two lamp rows of G leave; the title page sits left; chip-free serif label `WILSON'S WARNING` in the desk's empty space on 'warning' {w('warning')} (option O).", "SFX-024", {}),
       (f"On 'reprinted' {w('reprinted')} the letter page slides out (SFX-028 on the landing); plate data `PRINTED IN THE BOOK · PP. 153-159 · DATED 4 JAN. 1855`.", "SFX-028", {}),
       (f"Portrait badge (G) of Maxwell (NEW-3, Stodart 1881, round, accent ring) lands top-right of the letter with mono chip `JAMES CLERK MAXWELL` on 'James' {w('James')} (VIS-060 badge, SFX-026).", "SFX-026", {"vis": "VIS-058, VIS-060"})]),
"I": ("VIS-016, VIS-017", "TXT-010", "MOT-001, MOT-013", "TRN-017", ROSE + BLUR, "", "NEW-4", P + "maxwell_with_top_commons.jpg", nf("NEW-4"),
      "Calm (the instrument). I THE TOP: TRN-017 LensSettle onto the real photograph of the young Maxwell holding his colour top (NEW-4, Commons PD-old) at its own shape on a rounded card over its own blur (B; LOK-028 blur 2 of 5). One dot-and-leader callout (J) on the top. Then a small SIMULATION inset in the card's empty side: three sector swatches that spin into one flat swatch (SwatchRows VIS-017, data colours). Fallback if NEW-4 cannot be licensed: the Stodart engraving (NEW-3) on its blur + Wilson p. 151's description of the top as plate data. Channel: Search Party callout on a real photo; Vox simulation beside the real thing (Howtown P). Eye [820, 600].",
      [(f"Card settles; callout ring + leader + pill `HIS COLOUR TOP` on 'spinning top' {w('spinning')} (SFX-026); inset appears on 'paper discs' {w('paper')}: three unlabelled coloured sectors (FC2: no pigment names on screen; they are not in the claims list).", "SFX-026", {}),
       (f"Inset spins on 'spin' {w('spin')} (SFX-020 low, one run) and the sectors blur into one even swatch on 'blur' {w('blur')}; tag SIMULATION.", "SFX-020", {}),
       (f"Label `ONE COLOUR YOU CAN MEASURE` under the swatch on 'measure' {w('measure.')}; 'Clever.' holds; the callout leaves 0.35 s before the cut.", "", {})]),
"J": ("VIS-008", "TXT-010", "MOT-002, MOT-013", "TRN-009", ROSE, "", "NEW-4, SRC-047", P + "eye_model_wellcome_cutout.png", "",
      "Calm (the limit). J TOP vs EYE: TRN-009 ShapeMorphCut (the round top -> the round eye of the model). SplitComparisonCard (VIS-008): left the Maxwell photo (small, as in I), right the real ivory-and-glass demonstration eye that comes apart (SRC-047, Wellcome L0058734, 2 of its 3 episode beats; label `A MODEL OF AN EYE` only, no date: the record says possibly 19th century). Two plain labels under the panels. Channel: Vox/Howtown side by side, real both sides. Eye [1340, 520].",
      [(f"Left label `MEASURES WHAT YOU SEE` on 'measure' {w('measure', 59.0)}.", "", {}),
       (f"Right label `CAN'T OPEN AN EYE` on 'open' {w('open')}; the model dims slightly. Out: paper band.", "", {})]),
"K": ("VIS-060", "TXT-011, TXT-010", "MOT-014, MOT-013", "TRN-011", ROSE, "TEX-009", "NEW-3, NEW-5", P + "maxwell_stodart1881_wellcome.jpg; " + P + "tait_hole1884_wellcome.jpg", nf("NEW-5"),
      "Calm (two men). K MAXWELL TO TAIT: TRN-011 PaperBandWipe (down, dark; SFX-024). Two round portrait badges (G) on a kraft letter-paper ground (TEX-009): Maxwell (Stodart 1881) left, Tait (Hole 1884, face crop) right, a thin white connector between them with a letter icon. Dateline `1859`. Channel: Search Party portrait badges + connector. Eye [960, 500].",
      [(f"Maxwell badge in; dateline `1859` on 'A few years later' {w('A', 63.0)} (TXT-011); connector starts to draw on 'wrote' {w('wrote')}.", "SFX-024", {}),
       (f"Tait badge lands on 'Tait' {w('Tate,')} with chip `P. G. TAIT · PHYSICIST · HIS OLD FRIEND` (SFX-026).", "SFX-026", {})]),
"L": ("VIS-001", "TXT-021, TXT-010", "MOT-002, MOT-013", "TRN-001", ROSE, "TEX-007", "NEW-6", "", nf("NEW-6"),
      "Calm, then the comic peak. L THE LETTER'S WORDS: hard cut in the scene (TRN-001; the badges shrink to the panel's top edge). A quotation card (ArchivalScanCard VIS-001 as a typed quotation panel, no page image: the letter is not shown; NO fake handwriting): the act's one TypewriterLine (TXT-021) types the quote as said, source line under it `MAXWELL TO P. G. TAIT · 1859` and tag `QUOTED`. Channel: Search Party quote panel with source line; PolyMatter held layout, one line per beat. Eye [960, 560].",
      [(f"Line 1 types on 'I have got' {w('I', 69.0)}: `\"I have got a good specimen of colour blindness in my class.` (one SFX-027 run).", "SFX-027", {}),
       (f"Line 2 types on 'I experimented' {w('experimented')}: `I experimented on him yesterday.`", "", {}),
       (f"Line 3 on 'He is absent' {w('He', 74.0)}: `He is absent today I hope not in fear of the top.\"` types to 'today'.", "", {}),
       (f"Peak (comic). The rest types on 'I hope' {w('hope')}; the words `in fear of the top` take one red-pen underline on 'fear' {w('fear')} (SFX-017); hold. The underline leaves before the cut.", "SFX-017", {})]),
"M": ("VIS-016", "TXT-011, TXT-010", "MOT-001, MOT-014, MOT-013", "TRN-012", ROSE + BLUR, "", "NEW-7", P + "lagerlunda1875_wreck.jpg", nf("NEW-7"),
      "Calm after the joke, then grave. M LAGERLUNDA: TRN-012 ColourBlockWipe (near-black; MUS-011 sweep; the bed thins) on 'But then'. The real photograph of the wreck (NEW-7, taken days after; PD-Sweden-photo) on a rounded card over its own blur (B; LOK-028 blur 3 of 5), archival at its own shape. Year stamp `/1875` (A), place pill `LAGERLUNDA · SWEDEN`. SFX-003 shutter as the photo lands. Channel: Search Party stamp + place pill; Vox one number. Eye [960, 520].",
      [(f"Block wipes to near-black on 'But' {w('But', 79.0)}; the photo rises out of the dark slowly (no text) under 'it stopped being funny'.", "SFX-024", {}),
       (f"Photo lands (SFX-003); `/1875` + pill `SWEDEN` on 'Sweden' {w('Sweden.')}; dateline `NIGHT OF 14–15 NOVEMBER 1875` on 'November' {w('November')}.", "SFX-003", {}),
       (f"Pill extends `LAGERLUNDA · SWEDEN` on 'Lagerlunda' {w('Lagerlunda.')}; one callout (J) on the wreck `TWO EXPRESS TRAINS` on 'Two express' {w('Two')}.", "", {}),
       (f"Peak (grave, quiet): `9 KILLED` in plain mono under the photo on 'Nine' {w('Nine')} (no count-up, no hit; music near silent); hold.", "", {})]),
"N": ("VIS-054, VIS-060", "TXT-010", "MOT-002, MOT-013", "TRN-001", ROSE + BLUR, "", "NEW-7, NEW-8", P + "holmgren_photo_wellcome.jpg", nf("NEW-8"),
      "Calm. N HOLMGREN'S CLAIM: cut in the scene (TRN-001): the wreck photo goes to its own blur (LOK-028 blur 4 of 5; M and N are the only two in a row). Portrait badge (G) of Holmgren (NEW-8, real photograph, 1892) top-left with chip; WhatWeKnow (VIS-054) list builds at the right, one line per beat (PolyMatter held list). No faces drawn for the two men. Channel: Search Party badge + PolyMatter list. Eye [1200, 520].",
      [(f"Badge in on 'Frithiof' {w('Frithjof')} with chip `FRITHIOF HOLMGREN · PHYSIOLOGIST` (SFX-026); list line 1 `BLAMED: COLOUR BLINDNESS` on 'blamed' {w('blamed')}.", "SFX-026", {}),
       (f"Line 2 `IN THE DRIVER?` on 'driver' {w('driver')}.", "", {}),
       (f"Line 3 `OR HIS OILER?` on 'oiled' {w('oiled')}; on 'both had died' {w('both')} both lines take a small tag `BOTH DIED` (FC2: the source says neither survived; it does not say how).", "", {}),
       (f"Line 4 `NEITHER WAS EVER TESTED` on 'neither' {w('neither')}.", "", {})]),
"O": ("VIS-058", "TXT-011, TXT-010", "MOT-015, MOT-013", "TRN-026", ROSE, "TEX-009", "NEW-9, NEW-10", P + "holmgren1877_title.jpg; " + P + "holmgren1877_wool_plate.jpg; " + P + "berlin_wools_table1884.jpg", nf("NEW-9", "NEW-10"),
      "Calm (the test). O THE WOOLS: TRN-026 TornPaper (one document to the next). ObjectEntrance (VIS-058) on a lit desk: Holmgren's own book (French edition, title `DE LA CÉCITÉ DES COULEURS ... CHEMINS DE FER ET LA MARINE`) and his colour plate set down; then the real table of coloured Berlin wools (Roberts, London 1884) slides in. Each lands with its sound. Channel: Phil Edwards real objects on a desk; Search Party stamp on the dated item. Eye [1100, 540].",
      [(f"The book lands on 'Testing of railway staff' {w('Testing')} with plate data `HOLMGREN · ON COLOUR BLINDNESS, RAILWAYS AND THE SEA` (no year: the record says [1877?]); SFX-028 on the landing.", "SFX-028", {}),
       (f"His colour plate lands beside it on 'Holmgren's own test' {w('own')}; the wool table slides in on 'wool' {w('wool.')} with `/1884` stamp and plain label `A WOOL TEST TABLE · LONDON · 1884` (SFX-026).", "SFX-026", {})]),
"P": ("VIS-006", "TXT-025, TXT-017, TXT-010", "MOT-002, MOT-013", "TRN-007", FOREST, "", "NEW-11", "", nf("NEW-11"),
      "Calm (the modern look). P A MUCH LATER LOOK: TRN-007 SlideAcross (SFX-024) to Forest. CleanUICard (VIS-006) as a Search Party article rebuild: rounded outlined panel, source line directly under the title in mono `MOLLON & CAVONIUS · SURVEY OF OPHTHALMOLOGY · 2012`, the quote (TXT-025) as printed (US spelling): `\"cannot be attributed to color blindness alone\"`, with `alone` in a red box (TXT-017). Channel: Search Party article panel + one phrase in red. Eye [960, 560].",
      [(f"Panel lands; source line types; the quote sets on 'cannot' {w('cannot')}.", "SFX-024", {}),
       (f"Red box on `alone` on 'alone' {w('alone.')} (one SFX-026).", "SFX-026", {})]),
"Q": ("VIS-050", "TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-011", ROSE, "TEX-007", "NEW-1, NEW-7, NEW-9, NEW-10", "", "",
      "Calm (the stakes). Q COULD COST LIVES: TRN-011 PaperBandWipe (up, light). CollageGround (VIS-050, 2 of 2) callback of E, now with the wools and the wreck in front; two keyword chips (Vox). Channel: Johnny Harris collage; Vox keyword pair. Eye [960, 540].",
      [(f"Collage settles; the wreck piece comes forward on 'colour blindness' {w('colour', 112.0)}.", "SFX-024", {}),
       (f"Chip `NOT A CURIOSITY` on 'curiosity' {w('curiosity')} (TXT-024); it un-wipes on 'People' {w('People', 115.0)}.", "", {}),
       (f"Chip `COULD COST LIVES` on 'cost' {w('cost')} (SFX-026).", "SFX-026", {})]),
"R": ("VIS-016", "TXT-010", "MOT-013", "TRN-017", FOREST, "", "NEW-15", P + "stoplight_timelapse_mixkit127.mp4", nf("NEW-15"),
      "Calm (you). R A RED LIGHT: TRN-017 LensSettle onto TODAY footage (NEW-15, a traffic light over a road; the clip cycles red/green, offset so it shows red on 'red light'); FootagePlate (VIS-016), full frame, its own surface (no grain, no paper; DIRECTOR rule 25). Tag `TODAY`. One serif label in the empty road (option O). Channel: Vox TODAY footage; Howtown in-picture label. Eye [1000, 300].",
      [(f"Footage settles; the lamp is red by 'red light' {w('red')}; tag `TODAY`.", "", {}),
       (f"Serif label `you trusted a colour` sets in the road's empty space on 'trusted' {w('trusted')} (option O); it un-wipes on 'Every train driver' {w('Every')}.", "", {}),
       (f"The label has left; the lamp stays red under 'signal lamps' {w('signal')}; out: colour flood from the red lamp.", "", {})]),
"S": ("VIS-055", "TXT-011, TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-021", ROSE, "TEX-009", "SRC-067, NEW-1, NEW-7", "", "",
      "Calm (still waiting). S THE RAIL: TRN-021 ColourFlood (the red lamp's red, 1 of 2) to TimelineRail (VIS-055, 1 of 2 an act): a held rail 1844-1986 with the act's real cards so far at their years (1844 `DRIED FRAGMENTS · KEPT`, 1855 Wilson title, 1875 the wreck), the camera on the 1844 card. Channel: Vox/JH timeline rail with real pictures; PolyMatter held build. Eye [700, 520].",
      [(f"Flood lands on the rail; `MANCHESTER` dateline on 'Manchester' {w('Manchester,', 127.0)} at the 1844 card.", "", {}),
       (f"Chip `STILL SITTING THERE` on 'still' {w('still')} under the 1844 card; the rail pans slowly toward 1986 (one move, spoken years only follow).", "", {}),
       (f"Chip `NOBODY COULD READ IT YET` replaces it on 'Nobody' {w('Nobody')}. Out: light leak.", "", {})]),
"T": ("VIS-006", "TXT-011, TXT-010", "MOT-002, MOT-013", "TRN-024", FOREST, "", "NEW-12", "", nf("NEW-12"),
      "Calm (a new era, modern look). T 1986: TRN-024 LightLeak (a jump in time) to Forest, clean. CleanUICard (VIS-006) citation panel: `NATHANS, THOMAS & HOGNESS · SCIENCE · 1986` (text only; the paper is not shown). Dateline `1986`. No portrait of Nathans (none licensed; never invented). Channel: Search Party source panel; PolyMatter mono. Eye [960, 480].",
      [(f"Dateline `1986` on 'Nineteen eighty-six' {w('1986.')} (TXT-011); name line `JEREMY NATHANS AND COLLEAGUES` on 'Jeremy' {w('Jeremy')} (SFX-026).", "SFX-026", {}),
       (f"Citation panel lands under it on 'genes' {w('genes')} with the paper's title `Molecular genetics of human color vision: the genes encoding blue, green, and red pigments`; `blue, green, and red pigments` highlighted on 'three' {w('three', 137.0)} (FC2: the title does not say 'three').", "", {})]),
"U": ("VIS-062", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "NEW-12", "", "",
      "Calm, explanation (type, not drawing). U THREE GENES: cut in scene (TRN-001). CardCarousel (VIS-062): three clean gene cards in mono on Forest: `L · LONG-WAVE · “RED” · X CHROMOSOME`, `M · MIDDLE-WAVE · “GREEN” · X CHROMOSOME`, `S · SHORT-WAVE · “BLUE” · CHROMOSOME 7`; L and M butt together as a pair under one bracket `X`. Channel: PolyMatter held layout with builds; Vox cards. Eye [960, 540].",
      [(f"L card forward on 'long-wave' {w('long')}; M card on 'middle-wave' {w('middle')}.", "", {}),
       (f"Nicknames `“RED”` / `“GREEN”` set on 'so-called red and green' {w('red', 142.0)}.", "", {}),
       (f"L and M slide together under bracket `X CHROMOSOME · SIDE BY SIDE` on 'side by side' {w('side')}; the S card drifts aside to `CHROMOSOME 7` (SFX-026).", "SFX-026", {}),
       (f"Chip `3 PIGMENTS` on 'Three pigments' {w('Three', 146.0)} (TXT-024); hold on 'Hold that number'.", "", {}),
       (f"The L-M pair glows, S dims; label `CHANGES HERE → RED-GREEN COLOUR BLINDNESS` on 'Changes' {w('Changes')}; second citation line `NATHANS ET AL. · SCIENCE · 1986` under it.", "", {})]),
"V": ("VIS-055, VIS-020", "TXT-016, TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-011", FOREST, "", "NEW-1, NEW-7", "", "",
      "Calm (the hinge question). V A WAY IN: TRN-011 PaperBandWipe (down; SFX-024). S's TimelineRail (VIS-055, 2 of 2) returns, now at its right end: the 1855 and 1875 cards behind, the U gene-pair card set at 1986; one pan right on the spoken words only; then KineticLine (VIS-020) asks over the softened rail. Channel: Vox/JH rail; Vox kinetic question. Eye [1300, 540].",
      [(f"Rail lands at 1986; the gene-pair card sets at its year on 'at last' {w('at', 153.0)}.", "SFX-024", {}),
       (f"Chip `A WAY IN` on 'a way in' {w('way', 150.0)} (TXT-024); then the rail softens (blur 4 px) for the question.", "", {}),
       (f"KineticLine `TO TEST WHAT, EXACTLY?` builds on 'test' {w('test', 157.0)}.", "", {})]),
"W": ("VIS-016, VIS-060", "TXT-010", "MOT-001, MOT-013", "TRN-015", ROSE + BLUR, "", "NEW-13", P + "young_thomson1840_lawrence_wellcome.jpg", nf("NEW-13"),
      "Calm (the man). W THOMAS YOUNG: TRN-015 FocusMatchCut from the question's last word to Young's face. The real stipple portrait (NEW-13, J. Thomson 1840 after Lawrence; Public Domain Mark) on a rounded card over its own blur (B; LOK-028 blur 5 of 5), plate data beside it (N): `THOMAS YOUNG · 1773–1829 / STIPPLE ENGRAVING, 1840 / AFTER SIR T. LAWRENCE`. Year stamp `/1840`. Channel: Search Party card over blur + Phil Edwards plate data. Eye [760, 460].",
      [(f"Card settles; plate data builds on 'Thomas' {w('Thomas', 160.0)} (SFX-026 on the name line).", "SFX-026", {}),
       (f"Small serif label `careful` sets in the print's empty dark margin on 'careful' {w('careful.')} (option O).", "", {})]),
"X": ("VIS-072", "TXT-025, TXT-010", "MOT-013", "TRN-007", ROSE + ", LOK-027", "", "SRC-068", P + "young1807_v2_p315.jpg", "",
      "Calm (evidence page 2 of 2). X YOUNG'S NOTE: TRN-007 SlideAcross (SFX-024, SFX-006 as it settles). PageStage (VIS-072) `lift` of SRC-068 (Young 1807, vol. 2, p. 315: his catalogue note on Dalton) on the paper desk (LOK-027), held >= 4 s; one phrase lit in place (F) and lifted to its chip on a leader (Q). The lit words are the PAGE'S words: `but this has never been observed by anatomists` (fact-check 2: the take says 'has not'). Year stamp `/1807`. Channel: Search Party lit phrase; Howtown phrase on a leader. Eye [1000, 640].",
      [(f"Page lands; `/1807` stamp; the Dalton entry (`Dalton on some facts relating to the vision of colours`) brightens on 'noted' {w('noted,')}.", "SFX-024, SFX-006", {}),
       (f"Phrase lit on 'observed' {w('observed')}; leader to chip `\"…never been observed by anatomists\"` + `YOUNG · 1807 · P. 315`.", "", {}),
       (f"'Here's the part that gets me': the page itself fades out, the lifted chip holds alone on the dark desk; nothing else moves (the stillness is the beat). Out: torn paper.", "", {})]),
"Y": ("VIS-072", "TXT-025, TXT-010", "MOT-013", "TRN-026", ROSE + ", LOK-027", "", "SRC-006", P + "young1802_p21.jpg", "",
      "Calm, the act's stillest beat, then the idea (evidence page 3 of 3, the act's cap). Y THREE PORTIONS: after one held beat, TRN-026 TornPaper (one Young document to another; TRN-020 is for leaves of one source) to PageStage (VIS-072) `spotlight` of SRC-006 p. 21 (Young's Bakerian lecture, Phil. Trans. 1802; 3 of its remaining 3 episode beats), held 8.8 s. Option Q (Howtown HT2): the phrase `three portions, one for each principal colour` lit in place and lifted to its chip on a leader, plus one thin pen drawing across the margin: one dot with three small marks round it (the idea, 3 px, 0.7 s; tag ILLUSTRATION on the drawing only). Year stamp `/1802`. Channel: Search Party lit phrase; Howtown thin drawing on a real page. Eye [1000, 520].",
      [       (f"The torn edge clears (SFX-024; SFX-006 as the page settles); `/1802` stamp; the spotlight finds the lines on 'each spot' {w('spot')}.", "SFX-024, SFX-006", {}),
       (f"`three portions, one for each principal colour` lit on 'three kinds' {w('three', 176.0)} (the rest dims 40%), lifted to its chip on a leader with `YOUNG · 1802 · P. 21`; the thin three-mark drawing draws in the margin (SFX-017 is not used: at its limit).", "", {}),
       (f"Chip `YOUNG MADE IT FAMOUS` on 'famous' {w('famous.')} (TXT-024).", "", {"txt": "TXT-025, TXT-024, TXT-010"})]),
"Z": ("VIS-008", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-006", FOREST, "", "SRC-069", "", "",
      "Calm. Z THE KEY: TRN-006 PushThrough out of the lit phrase. SplitComparisonCard (VIS-008, Forest, clean): left a plain label panel `YOUNG'S IDEA · THREE KINDS AT EVERY SPOT` (our words; the quote stays on p. 21: SRC-006 is at its 6-beat limit), right D's museum record panel `Remains of John Dalton's eyes · Y1997.6.38` (SRC-069, 3 of its 4 beats) standing for the fragments (no picture of them is licensed); one arrow from left to right. Channel: Vox side by side; Search Party panels. Eye [1300, 540].",
      [(f"Split lands; arrow draws left to right on 'exactly what you need' {w('exactly', 182.0)}.", "SFX-020", {}),
       (f"Chip `TO READ THE FRAGMENTS` on 'read' {w('read', 184.0)} (SFX-026).", "SFX-026", {})]),
"ZA": ("VIS-060, VIS-054", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-015", ROSE, "TEX-009", "NEW-13", P + "young_thomson1840_lawrence_wellcome.jpg", "",
       "The turn (peak on 'wrong'). ZA THE IRONY: TRN-015 FocusMatchCut (the museum record panel -> Young's badge, the long pause 185.9-187.4 carries it). Kraft ground; Young's portrait badge (G) centre-left; on the right the act 1 strike list returns with only `Young: no “red” fibres` (already struck in act 1; no new strike: TXT-020 is used up). One thin red-pen line draws from the badge to the struck label. Channel: PolyMatter strike list held; Johnny Harris red-pen line. Eye [960, 520].",
       [(f"Badge lands in the long pause before 'Which' {w('Which', 186.0)} (SFX-026 on the landing); hold on the badge under 'Which means the man whose idea'.", "SFX-026", {}),
        (f"Chip `HIS IDEA UNLOCKS THEM` on 'unlocks' {w('unlocks')}; the struck label rises at the right on 'the man those' {w('man', 192.0)}.", "", {}),
        (f"Peak. The red-pen line draws from the badge to the struck label on 'prove' {w('prove')}; SFX-005 thump in the pause after 'wrong' {w('wrong.', end=True)}; the badge pops 1.0 -> 1.05 -> 1.0 on the thump (hit rule). The pen line draws silent (SFX-017 at its episode limit).", "SFX-005", {})]),
"ZB": ("VIS-016", "TXT-010", "MOT-001, MOT-013", "TRN-027", FOREST, "", "SRC-087", P + "screen_subpixels_maltsev_unsplash.jpg", "",
       "Calm (the hand-off to act 3). ZB THE SCREEN: TRN-027 RGBSplit (the act's one effect; act 1 used one of the episode's 3) into SRC-087, a real screen's red, green and blue sub-pixels, full frame, no zoom yet; tag `TODAY · A SCREEN, CLOSE UP`. One slow drift 1.00 -> 1.02. The last frame is act 3's first. Channel: Vox real macro. Eye [960, 540].",
       [(f"RGB split lands on the sub-pixels; tag in; serif label `Young's idea` sets on 'Young's idea' {w('Young\'s', 196.0)} (option O).", "SFX-020", {}),
        (f"Label un-wipes on 'screen' {w('screen')}; hold to the end (no zoom).", "", {})]),
}

rows = []
by_shot = {}
for b in C:
    by_shot.setdefault(b[4], []).append(b)
for shot, beats in by_shot.items():
    vis, txt, mot, trn, look, tex, src, proof, new, note, notes = S[shot]
    assert len(notes) == len(beats), (shot, len(notes), len(beats))
    for k, (bid, s, e, line, _) in enumerate(beats):
        bn, sfx, ov = notes[k]
        music = MUS + (", " + MUS_EXTRA[bid] if bid in MUS_EXTRA else "")
        n = (note + " " if k == 0 else "") + bn
        rows.append([bid, "2", f"{s:.2f}", f"{e:.2f}", None, None, None,
                     spoken(line), ov.get("vis", vis), ov.get("txt", txt), ov.get("mot", mot), (trn if k == 0 else "TRN-001"),
                     ov.get("look", look), sfx, music, ov.get("tex", tex), "", "", ov.get("src", src),
                     ov.get("proof", proof if k == 0 else ""), ov.get("new", new if k == 0 else ""), n])
assert len(rows) == len(C)
json.dump(rows, open("act2_rows.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows")
for r in rows: print(r[0], r[2], r[3], "|", r[7])
