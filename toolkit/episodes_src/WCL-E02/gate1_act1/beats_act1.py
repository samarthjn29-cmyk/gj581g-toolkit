"""WCL-E02 act 1 'The opened eye': Gate 1 beat sheet rows (Beat_Sheet rows 2-82) from act1_cuts.json and the
Director's plan (../director/ep02-act01_plan.md, 22 shots A..V). Row = [Beat, Act, Start, End] + [None x3: E-G are the
sheet's formulas] + [Spoken .. Notes] (H-V). Theme LOK-036 Rose Clay with LOK-010 on every beat, LOK-037 Forest in B and
J only; LOK-038 finish and LOK-030 are episode/act level (not per beat). NEW-1..NEW-6 are written literally (not yet
registered) so the register check reads FIX until Sam registers them. SFX sit only on the beat where they fire."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open("act1_cuts.json"))


def spoken(t):
    for a, b in [(r"^1995\.", "Nineteen ninety-five."), (r"\b1995\?", "nineteen ninety-five?"), (r"\b150\b", "a hundred and fifty"),
                 (r"\bMoland\b", "Mollon"), (r"\bRansom\b", "Ransome"), (r"millimeter", "millimetre"), (r"\bcolor\b", "colour"),
                 (r"\bfibers\b", "fibres"), (r"\bspec\b", "speck"), (r"see -through", "see-through"),
                 (r"watch glasses", "watch-glasses"), (r"watch glass", "watch-glass"), (r"sky blue", "sky-blue"),
                 (r"much more simple", '"much more simple"'), (r"perceive red\.", '"perceive red".'),
                 (r"little more than a shade$", '"little more than a shade,'), (r"or defect of light\.", 'or defect of light."'),
                 (r"what I called red\.", '"what I called red."'), (r"clear, perfectly$", 'clear. "Perfectly'),
                 (r"^pellucid,", 'pellucid,"'), (r"he wanted that$", "he wanted that tested.")]:
        t = re.sub(a, b, t)
    return t


ROSE, FOREST = "LOK-036, LOK-010", "LOK-037, LOK-010"
# music map (plan section 2)
MUS = [(0, 43.33, "MUS-016"), (43.33, 75.67, "MUS-017"), (75.67, 104.78, "MUS-018"), (104.78, 160.59, "MUS-017"), (160.59, 999, "MUS-016")]
MUS_EXTRA = {"E02-A1-36": "MUS-015", "E02-A1-37": "MUS-015", "E02-A1-41": "MUS-011", "E02-A1-78": "MUS-011"}
P = "public/assets/sources/"

# shot: (vis, txt, mot, trn-in, look, tex, src, proof, new flag, shot note, [(beat note, sfx, overrides)])
S = {
"A": ("VIS-078, NEW-1, NEW-3, VIS-073", "TXT-011, TXT-010", "MOT-001, MOT-009, MOT-014, MOT-013", "", ROSE, "TEX-005", "", "",
      "NEW-1: VIS-078 scene `speck` (own drawing); NEW-3: washes timed by part (bleed in)",
      "Calm (hook). A SPECK: VIS-078 `speck` plate, no transition-in (the act opens on the draw; lines on from frame 0, startSec -1). Tweezers from the right edge hold a ~1 mm brown speck at [640, 470], left third with lead room right; one push 1.00 -> 1.03 over the shot; VIS-073 dust. Tag ILLUSTRATION. Eye [640, 470].",
      [("Frame 0: `1995` on screen; on 'London' 2.32 it becomes `LONDON · CAMBRIDGE · 1995` (dateline) and the steel wash bleeds into the tweezers. SFX-017 under the draw; SFX-026 on the dateline.", "SFX-017, SFX-026", {}),
       ("`DAVID HUNT` lands lower right on 'David' 4.30 (MOT-014). SFX-026.", "SFX-026", {}),
       ("`JOHN MOLLON` on 'John' 5.26; `PUBLISHED 1995` on 'publishes' 6.26; amber wash blooms in the speck on 'speck' 7.12. SFX-026 on each tag.", "SFX-026", {}),
       ("Hold: the push reaches 1.03, dust drifts; out on a match cut on the speck [640, 470].", "", {})]),
"B": ("VIS-076", "TXT-013, TXT-024, TXT-009, TXT-010", "MOT-013", "TRN-015", FOREST, "", "", "", "",
      "Calm (diagram). B SCALE: TRN-015 FocusMatchCut on [640, 470] into the Forest stage (theme switch). ScaleCompare (VIS-076), 2 rungs: the speck (circle, 1 mm) at the left third, amber. Running head `1 · THE OPENED EYE`. Tag TO SCALE · ILLUSTRATION. Eye [640, 470].",
      [("Match cut (SFX-020 starts 0.15 s before the cut, 9.47); speck circle at the left third; `ABOUT 1 MM` on 'millimetre' 11.20.", "SFX-020", {}),
       ("A grain of rice (rod) is set down beside the speck on 'grain' 12.76 with label `A GRAIN OF RICE`. SFX-026 on the rice.", "SFX-026", {}),
       ("The speck turns rose on 'part' 15.50; caption `PART OF A MAN'S EYE` 15.50; out: the rose floods the frame.", "", {})]),
"C": ("VIS-078, NEW-1, NEW-3", "TXT-024, TXT-010", "MOT-013", "TRN-021", ROSE, "TEX-005", "", "", "NEW-3: wash drain + engraved roundel holding a registered clip",
      "Building to a peak, then calm. C MARGIN: TRN-021 ColourFlood (B's rose at [640, 470]) back to Rose Clay; the `speck` plate wider, engraved `1844` (left) and `1995` (right) in the margin; one change at a time; the speck stays clear. Tag ILLUSTRATION.",
      [("Flood lands on the wider plate; margin dates `1844` / `1995` engraved; chip `KEPT DRIED, IN AIR` on 'dried' 19.98.", "", {}),
       ("Peak. The engraved count between the dates builds and locks on `151 YEARS` on 'a hundred and fifty' 21.94 (count centre-low). SFX-015 + SFX-005 on the lock.", "SFX-015, SFX-005", {}),
       ("Calm. On 'And' 23.66 the chip un-wipes (MOT-013); `151 YEARS` and the margin dates hold, washes still on.", "", {}),
       ("On 'wrong' 26.64 every wash drains (NEW-3), leaving bare line; SFX-016 (soft, wet) in the pause 26.7-27.9.", "SFX-016", {}),
       ("Bare plate holds through 'And the key' 27.99; on 'glowing' 29.33 an engraved roundel in the right third [1330, 420] opens on SRC-017 (live, no zoom; NEW-3 inset); `TODAY · A SCREEN, CLOSE UP` 29.6 with tag TODAY. SFX-026 on the roundel.", "SFX-026",
        {"src": "SRC-017", "proof": P + "rgb_pixels_mixkit258.mp4"}),
       ("Hold on the live roundel [1330, 420] (the clip gets no texture, rule 25); out: the roundel morphs.", "", {"src": "SRC-017"})]),
"D": ("VIS-004", "TXT-024, TXT-009, TXT-010", "MOT-014, MOT-013", "TRN-009", ROSE + ", LOK-028", "", "SRC-004", P + "dalton_turner1834.jpg", "",
      "Calm. D DALTON: TRN-009 ShapeMorph (roundel [1330, 420, 300, 300, 150] -> portrait card). VIS-004 cut-out of SRC-004 (Turner mezzotint 1834, a real period print, never recoloured) at the left third [620, 520] over LOK-028 of the same print; lead room right. Eye [600, 400].",
      [("Morph lands on the portrait; `JOHN DALTON · 1834` on 'John' 32.89 (MOT-014). SFX-026 on the name.", "SFX-026", {}),
       ("Held portrait; nothing new (parallax only).", "", {}),
       ("Saffron ring lands on his spectacles on 'his eyes' 37.14; on 'Today' 38.33 the paper's title types in under the portrait: `\"THE CHEMISTRY OF JOHN DALTON'S COLOR BLINDNESS\" · SCIENCE · 1995`.", "", {"src": "SRC-004, SRC-070"}),
       ("Chip `A COLOUR YOUR SCREEN CAN'T SHOW` on 'colour' 40.53. SFX-026 on the chip.", "SFX-026", {"src": "SRC-004, SRC-070"}),
       ("Hold; out: an ink drop falls from his eyes [600, 400].", "", {"src": "SRC-004, SRC-070"})]),
"E": ("VIS-078, NEW-3, VIS-073", "TXT-010", "MOT-009, MOT-013", "TRN-005", ROSE, "TEX-005", "", "", "NEW-3: washes timed by part (vitreous)",
      "Calm (explanation). E BLUE GUESS: TRN-005 InkBleed, Prussian tint, from [600, 400] into VIS-078 `eye` in ink, caption off, the plate's own labels; VIS-073 dolly 3%. Tag DALTON'S GUESS · ILLUSTRATION · SIMPLIFIED. Subject the vitreous [1000, 520]; eye [1000, 450].",
      [("Ink bleed lands; the eye draws (SFX-017); label `DALTON'S GUESS` on 'guess' 44.25.", "SFX-017", {}),
       ("Prussian floods the VITREOUS on 'tinted' 46.94 (SFX-016 on the bloom).", "SFX-016", {}),
       ("On 'filtering' 48.00 the red coats darken under the blue (the multiply is the mechanism); out: lens settle.", "", {})]),
"F": ("VIS-072", "TXT-010", "MOT-014, MOT-013", "TRN-017", ROSE + ", LOK-028", "", "SRC-068", P + "young1807_v2_p315.jpg", "",
      "Calm (evidence page 1 of 3). F YOUNG'S PAGE: TRN-017 LensSettle onto PageStage (VIS-072) `lift` of SRC-068 (Young 1807, vol. 2, p. 315) over its own blur (LOK-028; no plate behind evidence). Source tag `YOUNG · 1807 · VOL. 2 · P. 315`.",
      [("Page lands (SFX-003 on the cut, SFX-006 as it settles); `THOMAS YOUNG` on 'Thomas' 50.90 (MOT-014); \"much more simple\" highlighted on 'much' 52.28.", "SFX-003, SFX-006", {}),
       ("Hold on the highlighted phrase [1060, 480]; out: drafting wipe.", "", {})]),
"G": ("VIS-078, NEW-3", "TXT-025, TXT-024, TXT-009, TXT-010", "MOT-013", "TRN-002", ROSE, "TEX-005", "", "", "",
      "Calm. G RETINA: TRN-002 DraftingWipe (J-cut: the ink line's sound leads by 0.5 s); VIS-078 `eye` framed as in E, the blue stays. Tag YOUNG'S GUESS · ILLUSTRATION · SIMPLIFIED. Subject the retina [1200, 600]; eye [1200, 520].",
      [("Wipe lands on the eye as in E (SFX-017 under the wipe); blue vitreous still on.", "SFX-017", {}),
       ("The RETINA band takes a vermilion wash on 'retina' 58.74.", "", {}),
       ("Quote `\"…calculated to perceive red\"` + `YOUNG · 1807` lands top left (clear of the labels) on 'perceive' 61.16.", "", {}),
       ("Chip `FAIR GUESS` on 'fair' 64.72 (SFX-026); out: a white beam leaves the retina.", "SFX-026", {})]),
"H": ("VIS-014", "TXT-025, TXT-013, TXT-009, TXT-010", "MOT-013", "TRN-019", ROSE, "TEX-009", "", "", "",
      "Calm (data). H PRISM: TRN-019 PrismSplit (the act's one prism) from G's white beam; SpectrumStrip (VIS-014) on the Rose Clay canvas, canvas only. Running head on. Subject the red end [1500, 540].",
      [("Prism split (SFX-024) opens the strip; the full band is on by 'a rainbow from a prism' 67.79-68.79.", "SFX-024", {}),
       ("Quote `\"little more than a shade, or defect of light\"` + `DALTON · 1798 · P. 31` (page per fact-check E2-35) on 'little' 69.49; the red end dims (not to black) on 'shade' 70.51.", "", {}),
       ("Hold on the dimmed red end [1500, 540]; out: a paper band.", "", {})]),
"I": ("VIS-078, NEW-3", "TXT-010", "MOT-013", "TRN-011", ROSE, "TEX-005", "", "", "NEW-3: `study` with books, no jars",
      "Calm. I BOOKS: TRN-011 PaperBandWipe (up; SFX-024 on the band); VIS-078 `study` tight on the shelf (NEW-3: books, no jars). Tag ILLUSTRATION. Texture ensemble (one spine badge).",
      [("Band wipes up; spine labels `YOUNG: NO \"RED\" FIBRES` appear left to right along the row from 'Most' 73.23; the last lands at [1400, 560] on 'it' 74.63 (SFX-026).", "SFX-024, SFX-026", {})]),
"J": ("VIS-078, NEW-1, NEW-3, VIS-073", "TXT-011, TXT-024, TXT-010", "MOT-016, MOT-013", "TRN-020", FOREST, "TEX-005", "", "", "NEW-1: `speck` margin (strand, copies, slots); NEW-3: flap 1",
      "The turn (peak at the hit). J THE SPECK SPEAKS: TRN-020 PageTurn (the next plate of one atlas) carries the eye from [1400, 560] to [640, 470]; VIS-078 `speck` in A's framing on the Forest theme. One change at a time. Tags ILLUSTRATION · SIMPLIFIED. MUS-018 enters.",
      [("Page turn lands on the speck; `1995` on 'So' 75.97.", "", {}),
       ("One slow pan right to the margin on 'The team copied' 78.85; an engraved strand draws; chip `THE PIGMENT GENES` on 'genes' 80.61.", "", {"txt": "TXT-024, TXT-010"}),
       ("Printed copies stack beside the strand like a print run on 'over and over' 82.83 (NEW-1); SFX-018 low under the stacking.", "SFX-018", {"txt": "TXT-010"}),
       ("The stack completes on 'enough to read'; hold.", "", {"txt": "TXT-010"}),
       ("Flap 1 opens on 'They found' 86.67 (MOT-016 hinge, SFX-016): the top copy lifts on a left hinge; its underside is a Forest card with ruled citation `HUNT ET AL. · SCIENCE · 1995 · P. 985` (TXT-022) and typed `\"a LW … opsin gene is present\"` from 86.83 (TXT-021, one SFX-027 run); tag `QUOTED FROM THE PAPER`. MUS-015 riser starts 88.35.", "SFX-016, SFX-027",
        {"txt": "TXT-022, TXT-021, TXT-010", "tex": "TEX-005, TEX-007", "src": "SRC-070, NEW-4", "new": "NEW-4: Hunt et al. 1995 short typed quotation (text only)"}),
       ("Saffron underline lands on `LW` on 'the one' 88.73 with the gloss `LW = THE LONG-WAVE (\"RED\") PIGMENT GENE` below; the riser runs on.", "",
        {"txt": "TXT-022, TXT-021, TXT-024, TXT-010", "tex": "TEX-005, TEX-007", "src": "SRC-070, NEW-4"}),
       ("Peak. In the pause MUS-015 ends and SFX-025 hits at 90.85; `LW` fills vermilion with a soft glow (TXT-015, the act's one effect). Then nothing moves under 'The red one was there' (music near silent).", "SFX-025",
        {"txt": "TXT-022, TXT-021, TXT-015, TXT-010", "tex": "TEX-005, TEX-007", "src": "SRC-070, NEW-4"}),
       ("Calm. On 'So if the red one' 94.11 the card slides left; two slots rise: a vermilion strip `LW` and a dashed empty slot with no label.", "",
        {"txt": "TXT-022, TXT-010", "tex": "TEX-005, TEX-007", "src": "SRC-070, NEW-4"}),
       ("The empty slot breathes once on 'We'll get there' 97.84 [1450, 560]; out: a vermilion block from the strip.", "",
        {"txt": "TXT-022, TXT-010", "tex": "TEX-005, TEX-007", "src": "SRC-070, NEW-4"})]),
"K": ("VIS-078, NEW-3", "TXT-020, TXT-010", "MOT-013", "TRN-012", ROSE, "TEX-005", "", "", "NEW-3: books that topple",
      "Peak, then the fall. K WRONG: TRN-012 ColourBlockWipe, vermilion (the red that was there; back to Rose Clay; MUS-011 sweep); VIS-078 `study` in I's framing; the label [1400, 560] within 25% of J's slot. Tag ILLUSTRATION.",
      [("Block wipe (SFX-024); a red-ink strike crosses the front label `YOUNG: NO \"RED\" FIBRES` on 'wrong' 100.36 (TXT-020).", "SFX-024", {}),
       ("The books topple left to right on 'was wrong' 103.02 (one SFX-028 book thud); the falling books carry the page turn.", "SFX-028", {})]),
"L": ("VIS-078, NEW-2, NEW-3", "TXT-024, TXT-025, TXT-009, TXT-010", "MOT-009, MOT-013", "TRN-020", ROSE, "TEX-005", "", "", "NEW-2: VIS-078 scene `geranium` (own freehand drawing, flap 2)",
      "Calm (the hinge, then the flower by day and by candle). L NEW PLATE: TRN-020 PageTurn (the script's turn; SFX-016) to a blank plate; KineticLine (VIS-020, `ink`, TXT-016) asks the question; then VIS-078 `geranium` (NEW-2) draws. One wash per word. Tags ILLUSTRATION; REPORTED COLOURS from 117.0. Subject the flower [700, 480].",
      [("Page turn to a blank plate (SFX-016); KineticLine `HOW DOES IT REACH 1995?` builds on 'how' 106.25.", "SFX-016",
        {"vis": "VIS-020", "txt": "TXT-016, TXT-013, TXT-010", "mot": "MOT-013", "tex": "", "new": ""}),
       ("The question holds to its end on 'nineteen ninety-five'.", "", {"vis": "VIS-020", "txt": "TXT-016, TXT-013, TXT-010", "mot": "MOT-013", "tex": ""}),
       ("On 'That story' 110.09 the line un-wipes and the geranium plate draws (SFX-017 under the draw); pink wash and label `A PINK GERANIUM` on 'pink' 112.15.", "SFX-017", {"new": "NEW-2: VIS-078 scene `geranium` (own freehand drawing, flap 2)"}),
       ("Sap green washes the leaves on 'geranium' 112.35.", "", {}),
       ("Hold on the coloured flower [700, 480] (line boil only).", "", {}),
       ("Flap 2 opens on 'By day' 117.01 (SFX-016); tag REPORTED COLOURS on from 117.0.", "SFX-016", {}),
       ("The under-plate shows his reported day colour, sky-blue, with chip `TO HIM, BY DAY: SKY-BLUE` on 'sky' 119.79.", "", {}),
       ("On 'By candlelight' 121.16 a candle wash comes over it (LOK-016; VIS-073 rays from lower left) and the petals turn his reported red.", "",
        {"vis": "VIS-078, NEW-2, NEW-3, VIS-073", "look": ROSE + ", LOK-016"}),
       ("Quote `\"what I called red\"` + `DALTON · 1798` on 'what' 123.76 (music dips); out: focus match to the real flower.", "",
        {"vis": "VIS-078, NEW-2, NEW-3, VIS-073", "look": ROSE + ", LOK-016"})]),
"M": ("VIS-077, VIS-078, NEW-3", "TXT-010", "MOT-016, MOT-013", "TRN-015", ROSE, "TEX-005", "SRC-013, SRC-014",
      P + "geranium_stang_flowerhead_cutout.png; " + P + "laurel_runicearth_leaf_cutout.png", "NEW-3: the framed Fig. 1's vitreous state",
      "Calm (demonstration beat 1). M BENCH: THE GUESS: TRN-015 FocusMatchCut (drawn flower -> real flower, rack 7 -> 0 px); LabBench (VIS-077, `style: \"engraving\"`, `wall: \"ground\"`) in front of VIS-078 `study` (soften 0.3; the framed Fig. 1 keeps E's blue). SRC-013 geranium at [700, 600] (where L's flower was), SRC-014 laurel leaf at [1150, 610]. Tag RE-STAGED · SIMULATED. Eye [900, 560].",
      [("Rack lands on the real flower; a Prussian-tinted watch-glass slides in from the left on 'blue fluid' 127.10; label `DALTON'S GUESS: A BLUE FLUID` 127.32; SFX-028 glass set-down ~128.0.", "SFX-028", {}),
       ("Hold: the blue glass over the flower; out: iris blink.", "", {})]),
"N": ("VIS-004", "TXT-011, TXT-010", "MOT-013", "TRN-023", ROSE + ", LOK-028", "", "SRC-004", P + "dalton_turner1834.jpg", "",
      "Calm. N THE REQUEST: TRN-023 IrisBlink (into an examination); VIS-004 on SRC-004 in D's place [620, 520], LOK-028 behind, held. Tag `JOHN DALTON · 1834`. Eye [620, 450].",
      [("Blink opens on the held portrait with `JOHN DALTON · 1834`.", "", {}),
       ("Dateline `MANCHESTER · 1844` on 'after he died' 133.54 (SFX-026); out: a dark band.", "SFX-026", {})]),
"O": ("VIS-078, VIS-077, NEW-3", "TXT-011, TXT-010", "MOT-014, MOT-016, MOT-013", "TRN-011", ROSE, "TEX-005", "", "", "",
      "Calm. O RANSOME: TRN-011 PaperBandWipe (down, dark); VIS-078 `study` wide (no jars, NEW-3) with the empty VIS-077 bench in front; no likeness of Ransome (none registered; VIS-078 never draws a real person). Tag ILLUSTRATION. Subject the bench [960, 620].",
      [("Band wipes down (SFX-024); `MANCHESTER · 1844` holds; `JOSEPH RANSOME · HIS DOCTOR` lands at the right third, off the window, on 'Joseph' 137.10 (MOT-014, SFX-026).", "SFX-024, SFX-026", {}),
       ("Hold on the empty bench; out: focus match at the bench.", "", {})]),
"P": ("VIS-078", "TXT-024, TXT-010", "MOT-013", "TRN-015", ROSE, "TEX-005", "", "", "",
      "Calm (the hero object). P WATCH-GLASS: TRN-015 FocusMatchCut (bench centre -> dish); VIS-078 `glass` drawn large, caption off. Tag ILLUSTRATION (plate). Eye [1100, 560].",
      [("Match lands on the drawn dish; `ONE EYE → WATCH-GLASSES` on 'one eye' 141.44.", "", {}),
       ("Hold on the dish (the line ends 'into watch-glasses').", "", {}),
       ("On 'A watch-glass is' 144.18 the plate slides to the left half and a real pocket watch (NEW-5, VIS-058, MOT-015 `slide`) slides in to the right third [1400, 520] (SFX-026 on the landing); chips `SMALL · SHALLOW · CURVED` word by word 145.16-146.10; label `A POCKET WATCH · c. [record date]`.", "SFX-026",
        {"vis": "VIS-078, VIS-058, NEW-5", "mot": "MOT-015, MOT-013", "new": "NEW-5: period pocket watch cut-out (Met Open Access CC0 or Commons PD, c. 1830-1850; check PD)"}),
       ("On 'pocket watch's face' 148.88 a drawn glass lifts off the watch face and settles beside the dish (VIS-034), tag `GLASS DRAWN`; SFX-028 clink as it settles; out: slide.", "SFX-028",
        {"vis": "VIS-078, VIS-058, VIS-034, NEW-5", "mot": "MOT-015, MOT-013"})]),
"Q": ("VIS-072", "TXT-010", "MOT-013", "TRN-007", ROSE, "", "SRC-067", P + "henry1854_p202.jpg", "",
      "Calm (evidence page 2 of 3). Q PELLUCID: TRN-007 SlideAcross (SFX-024) to PageStage (VIS-072) `spotlight` on SRC-067 p. 202; the phrenology passage stays under `covers` from frame 0. Source tag `HENRY · 1854 · P. 202`. Music dips.",
      [("Page slides in (SFX-024, SFX-006 as it settles); \"perfectly pellucid\" highlighted on 'perfectly' 152.22.", "SFX-024, SFX-006", {}),
       ("Hold on the phrase [960, 540]; out: drafting wipe.", "", {})]),
"R": ("VIS-077, VIS-078, NEW-3", "TXT-020, TXT-010", "MOT-016, MOT-013", "TRN-002", ROSE, "", "SRC-013, SRC-014",
      P + "geranium_stang_flowerhead_cutout.png; " + P + "laurel_runicearth_leaf_cutout.png", "",
      "Calm, then the comic peak. R BENCH: CLEAR: TRN-002 DraftingWipe (the lit line becomes the stroke); VIS-077 set up exactly as in M (callback), the blue glass resting at left. Tag RE-STAGED · SIMULATED while the blue glass is on screen. Eye [940, 330].",
      [("A clear watch-glass slides in from the right over the geranium on 'see-through' 155.83: nothing changes; label `RANSOME, 1844: CLEAR`; SFX-028 at 156.6. The pause holds on the clear glass (no mascot: Sam, 2 Dec 2026, the Monocle Egg is retired).", "SFX-028",
        {"vis": "VIS-077, VIS-078, NEW-3"}),
       ("Peak. On 'there goes' 158.73 the blue label is struck (`DALTON'S GUESS: A BLUE FLUID`, TXT-020), the blue glass leaves to the left and the framed Fig. 1's blue drains (NEW-3); hold; out: focus match into the framed Fig. 1 [940, 330].", "",
        {"vis": "VIS-077, VIS-078, NEW-3", "new": "NEW-3: the framed Fig. 1's vitreous drain"})]),
"S": ("VIS-078, NEW-3, VIS-073", "TXT-024, TXT-010", "MOT-009, MOT-016, MOT-013", "TRN-015", ROSE, "TEX-005", "", "", "NEW-3: `eye` flap 3 over drawn fragments",
      "Calm (MUS-016 reprise). S FLAP 3: TRN-015 FocusMatchCut from [940, 330] to VIS-078 `eye` full frame, its blue drained. The 1982 photograph (copyright) is neither shown nor mentioned. Tag ILLUSTRATION · DRAWN. Subject the fragments [960, 560].",
      [("Match lands on the drained eye, full frame.", "", {}),
       ("Flap 3 lifts on a top hinge on 'He kept' 163.71 (SFX-016): dried fragments drawn on a paper card (no jar, no fluid); chip `KEPT DRIED, IN AIR` on 'dried' 165.71.", "SFX-016", {}),
       ("The chip extends `· NOT IN ANY FLUID` on 'not' 167.21.", "", {}),
       ("`THE FRAGMENTS` on 'fragments' 169.02 (SFX-026); out: a dive into one fragment.", "SFX-026", {})]),
"T": ("VIS-078, NEW-1", "TXT-010", "MOT-013", "TRN-022", ROSE, "TEX-005", "", "", "",
      "Calm. T TWO GUESSES: TRN-022 MacroDive (fragment -> speck; SFX-020 on the dive) onto the `speck` plate in A's framing; then one pull-back reveals SplitComparisonCard (VIS-008) with two VIS-078 panels: Fig. 2 left, the speck right; both labels already struck (no new strike). Tag ILLUSTRATION. Eye [1440, 540].",
      [("Dive lands on the speck; `THE SPECK` on 'speck' 172.22 (SFX-026).", "SFX-020, SFX-026", {}),
       ("One pull-back on 'Two famous guesses' 174.32 reveals the split card; left: `DALTON: A BLUE FLUID` (struck) / `FELL TO A WATCH-GLASS · 1844` on 'Dalton's' 176.34 (SFX-026).", "SFX-026",
        {"vis": "VIS-008, VIS-078, NEW-1", "txt": "TXT-013, TXT-010"}),
       ("Right: `YOUNG: NO \"RED\" FIBRES` (struck) / `FELL TO A SPECK OF DNA · 1995` on 'Young's' 178.69 (SFX-026).", "SFX-026",
        {"vis": "VIS-008, VIS-078, NEW-1", "txt": "TXT-013, TXT-010"}),
       ("Hold on the right panel [1440, 540]; out: torn paper.", "", {"vis": "VIS-008, VIS-078, NEW-1", "txt": "TXT-013, TXT-010"})]),
"U": ("VIS-078, NEW-2, VIS-020", "TXT-016, TXT-013, TXT-010", "MOT-013", "TRN-026", ROSE, "TEX-005", "", "", "",
      "Calm (the questions). U WAITING: TRN-026 TornPaper onto VIS-078 `geranium` in L's framing, true pink; KineticLine (VIS-020) asks; then the plate's roundel (C's place) opens on SRC-017, held, no zoom (the bookend of C). Tags ILLUSTRATION; TODAY on the roundel.",
      [("Torn paper lands on the flower; KineticLine `WHAT WAS DIFFERENT ABOUT HIS EYES?` builds on 'what' 183.31.", "", {}),
       ("The question holds to 'eyes'.", "", {}),
       ("On 'And why' 186.61 the line un-wipes and the plate's roundel [1330, 420] opens on SRC-017 (live, no zoom; NEW-3 roundel); `TODAY · A SCREEN, CLOSE UP` on 'screen' 188.29 (SFX-026).", "SFX-026",
        {"vis": "VIS-078, NEW-2, NEW-3", "txt": "TXT-010", "src": "SRC-017", "proof": P + "rgb_pixels_mixkit258.mp4"}),
       ("Hold on the roundel; out: a dark band.", "", {"vis": "VIS-078, NEW-2, NEW-3", "txt": "TXT-010", "src": "SRC-017"})]),
"V": ("VIS-078, NEW-3, VIS-073", "TXT-011, TXT-010", "MOT-013", "TRN-011", ROSE, "TEX-005", "", "", "NEW-3: `study` night state + fragments card",
      "Calm (the act's end). V SHELF: TRN-011 PaperBandWipe (down, dark; MUS-011 sweep); VIS-078 `study` at night (NEW-3), tight on the shelf: the fragments on their card beside the books [820, 560]. One band of window light crosses left to right (VIS-073), time passing. Tag ILLUSTRATION. Act 2 opens on this framing.",
      [("Band wipes down to the night shelf; the window-light band starts its crossing; one low SFX-018 run under the light.", "SFX-018", {}),
       ("`1844 → 1995` on 'a hundred and fifty' 194.50.", "", {}),
       ("The light band crosses the fragments card.", "", {}),
       ("MUS-016 alone after 197.64 to 200.60 (2.5 s tail); the light band completes; hold for act 2.", "", {})]),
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
        music = next(m for a, b_, m in MUS if a - 0.01 <= s < b_)
        if bid in MUS_EXTRA:
            music += ", " + MUS_EXTRA[bid]
        n = (note + " " if k == 0 else "") + bn
        rows.append([bid, "1", f"{s:.2f}", f"{e:.2f}", None, None, None,
                     spoken(line), ov.get("vis", vis), ov.get("txt", txt), ov.get("mot", mot), (trn if k == 0 else "TRN-001"),
                     ov.get("look", look), sfx, music, ov.get("tex", tex), "", "", ov.get("src", src),
                     ov.get("proof", proof if k == 0 else ""), ov.get("new", new if k == 0 else ""), n])

# Names spoken with nothing on screen (Gate 1 check): a name chip on its word (TXT-024).
NAME_CHIPS = {"E02-A1-24": "Chip 'Thomas Young' on 'Young'.", "E02-A1-37": "Chip 'Thomas Young' (small, top-left) on 'Young'.",
              "E02-A1-58": "Chip 'Joseph Ransome · Dalton's doctor' on 'Ransome'.", "E02-A1-66": "Chip 'Ransome' on 'Ransome'."}
for r in rows:
    if r[0] in NAME_CHIPS:
        r[21] += " " + NAME_CHIPS[r[0]]
        if "TXT-024" not in r[9]: r[9] = (r[9] + ", TXT-024").strip(", ")

# Fact-check 2 (gate1_act1_onscreen_factcheck.md) applied to the on-screen text.
FC2 = [("`ABOUT 1 MM`", "`NO BIGGER THAN ABOUT 1 MM`"), ("'ABOUT 1 MM'", "'NO BIGGER THAN ABOUT 1 MM'"), ("ABOUT 1 MM", "NO BIGGER THAN ABOUT 1 MM"),
       ("TO HIM, BY DAY: SKY-BLUE", "TO HIM, BY DAY: ALMOST SKY-BLUE"), ("RANSOME, 1844: CLEAR", "RANSOME, 1844: FLUIDS CLEAR"),
       ("FELL TO A SPECK OF DNA · 1995", "FELL TO DNA FROM A SPECK · 1995"),
       ("QUOTED FROM THE PAPER", "QUOTED FROM THE PAPER · PART COVERED")]
for r in rows:
    for a, b in FC2:
        if b not in r[21]: r[21] = r[21].replace(a, b)
    if r[0] == "E02-A1-36":
        r[21] = r[21].replace('`"a LW … opsin gene is present"`', '`"a LW but no MW opsin gene is present"` with "but no MW" printed in place under a visible paper slip marked `LATER` (FC2: no ellipsis)')
    if r[0] == "E02-A1-05":
        r[21] += " FC2: TO SCALE only if the rice is drawn 6.5x the speck's length and about 2x its width; otherwise ILLUSTRATION alone."
    if r[0] == "E02-A1-19":
        r[21] += " FC2: the retina wash is an arc round the back of the eye only, never a ring in front of the lens. No FIG. numbers on any plate (captions off)."
    if r[0] == "E02-A1-60":
        r[21] = r[21].replace("label `A POCKET WATCH · c. [record date]`.", "label `A POCKET WATCH · 1820–21` (SRC-075, the Met 199408, Robert Roskell, Liverpool, public domain; never 'Ransome's').")

# Sam, 2 Dec 2026, Gate 1: new assets approved and registered (NEW-1..5 -> IDs); NEW-6 (Monocle Egg) dropped.
IDMAP = {"NEW-1": "VIS-079", "NEW-2": "VIS-080", "NEW-3": "VIS-081", "NEW-4": "SRC-074", "NEW-5": "SRC-075"}
import re as _re
for r in rows:
    for c in range(8, 22):
        if isinstance(r[c], str):
            r[c] = _re.sub(r"NEW-[1-5]", lambda m: IDMAP[m.group(0)], r[c])
assert len(rows) == len(C)
json.dump(rows, open("act1_rows.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows")
for r in rows: print(r[0], r[2], r[3], "|", r[7])
