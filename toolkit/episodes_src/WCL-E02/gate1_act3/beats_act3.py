"""WCL-E02 act 3 'Three numbers': Gate 1 beat sheet rows (Beat_Sheet rows 161-239) from act3_cuts.json, six-channel way
(CHANNEL_GRAMMAR; Sam's 6 Dec 2026 blind-panel rules): real sources first (Werner 1821, Young 1807, Maxwell 1860, Sabesan 2015),
stock <= 20% of the act (one clip, K, 15 s = 7%) and never under a caption, no honesty tags, <= 1 sentence caption per 30 s,
presence by three screen recordings of the real sources (D, H, P), name chip on every person, date stamp on every era.
Drawn / diagram share: F (10.2 s) + S (16.4 s) + O (5.0 s) = 31.6 s = 15.5% (all data- or word-driven; the numbers in S are computed from SRC-028).
Row = [Beat, Act, Start, End] + [None x3] + [Spoken .. Notes] (H-V). NEW-1..3 are new sources (proposed SRC-141..143).
Act 3 opens on act 2's last frame (SRC-087, join), ends on the speck plate in LOK-009 = act 4's first frame."""
import json, os, re
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open("act3_cuts.json"))
W = json.load(open("../voice/03_numbers_words.json"))


def w(word, after=0.0, end=False):
    for t, a, b in W:
        if re.sub(r"[^a-z0-9']", "", t.lower()) == re.sub(r"[^a-z0-9']", "", word.lower()) and a >= after - 1e-6:
            return f"{(b if end else a):.2f}"
    raise KeyError(word)


def spoken(t):
    for a, b in [(r"light -sensitive", "light-sensitive"), (r"Young went", "Young went"), (r"^Then where", "Then where")]:
        t = re.sub(a, b, t)
    return t


ROSE, FOREST, GRAPH, CREAM = "LOK-036, LOK-010", "LOK-037, LOK-010", "LOK-009, LOK-010", "LOK-033, LOK-010"
BLUR = ", LOK-028"
P = "public/assets/sources/"
MUS = "MUS-022"
MUS_EXTRA = {"E02-A3-24": "MUS-011", "E02-A3-52": "MUS-011"}
NEW = {"NEW-1": "SRC-141 screen recording: Werner 1821 on archive.org (BookReader, 1080p, turning to Yellows)",
       "NEW-2": "SRC-142 screen recording: Young 1807 Lectures v1 on archive.org (BookReader zoom to p. 440)",
       "NEW-3": "SRC-143 screen recording: Sabesan 2015 PLOS ONE figure page (Fig. 2)"}
nf = lambda *k: "; ".join(f"{x}: {NEW[x]}" for x in k)
CB = lambda *a, **k: ""
S = {
# ---- A: join + Young
"A": ("VIS-016, VIS-060", "TXT-011, TXT-010", "MOT-001, MOT-014, MOT-013", "TRN-001", ROSE + BLUR, "", "SRC-087, SRC-100", P + "screen_subpixels_maltsev_unsplash.jpg", "",
      "Calm (the join + the man). A THE PROBLEM: opens on act 2's last frame exactly (SRC-087 screen sub-pixels, full frame, `join`), then the act's first dissolve (TRN-030, 0.8 s, a change of world: a screen today -> 1802) into Young's stipple portrait (SRC-100, callback of act 2 W/ZA: same man, new problem) on a card over its own blur (LOK-028, blur 1 of 5), name chip `THOMAS YOUNG` + date stamp `/1802`.",
      [(f"Frame 0 = act 2's last frame (sub-pixels, tag `TODAY · A SCREEN, CLOSE UP` already left in act 2). The dissolve starts on 'Young' {w('Young')} and finishes before 'had'.", "SFX-024", {"trn": "TRN-001, TRN-030"}),
       (f"Portrait settles; name chip `THOMAS YOUNG` (MOT-014) on 'Thomas' ... held; `/1802` stamp on 'strange part' {w('strange')}.", "", {"trn": "TRN-001"}),
       (f"Chip `RIGHT NOW` (TXT-024) beside the portrait on 'right now' {w('right', 4.0)}; the card drifts 1.00 -> 1.02 (MOT-001).", "SFX-026", {})]),
# ---- B: the viewer's yellow
"B": ("VIS-060, VIS-017, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "SRC-140", P + "noto_emoji_2026/emoji_u1f34c.png", "",
      "Calm, the hands-on ask (modern, clean: Forest). B YOUR YELLOW: three real emoji (Noto, Apache 2: banana, sticky-note pad, warning sign) as stickers on a phone-screen layout (a rounded screen on the Forest field); one flat yellow swatch (VIS-017) forms from them. One at a time; the three keyword chips are single spoken words.",
      [(f"Banana sticker drops in on 'banana' {w('banana')}; chip `YELLOW` on 'yellow' {w('yellow', 7.0)}.", "SFX-026", {}),
       (f"Sticky-note pad on 'sticky' {w('sticky')}; warning sign on 'warning' {w('warning')} (stagger 0.15 s).", "SFX-026", {}),
       (f"All three ring in one yellow; the swatch grows from the ring on 'Yellow, right?' {w('Yellow,', 12.0)}; KineticLine `KEEP THAT YELLOW` on 'Keep' {w('Keep', 13.0)}.", "", {"vis": "VIS-020, VIS-017"}),
       (f"The swatch shrinks to the corner on 'about to get strange' {w('strange', 15.0)} and holds there into the next shot.", "", {})]),
# ---- D: Werner
"D": ("VIS-072, VIS-016", "TXT-011, TXT-025, TXT-010", "MOT-014, MOT-013", "TRN-030", ROSE + ", LOK-027", "TEX-009", "SRC-141, SRC-131", P + "werner1821_yellows_getty_ia.jpg", nf("NEW-1"),
      "Calm, then the first proof (presence + real plate). D WHAT YOUNG WAS UP AGAINST: dissolve (TRN-030, the act's 2nd: 1802 -> the plates of 1821 on a desk) into a screen recording of *Werner's Nomenclature of Colours* on archive.org, flipping to YELLOWS (NEW-1); the recording's last frame IS the plate, which PageStage (VIS-072) holds full on the paper desk (LOK-027). Date stamp `/1821`; plate data `WERNER · NOMENCLATURE OF COLOURS`.",
      [(f"Recording: the book opens; pages turn to `YELLOWS.` on 'Here's what' {w('Here\'s', 17.0)}; `/1821` stamp on 'countless' {w('countless')}.", "SFX-006", {"proof": P + "werner1821_yellows_getty_ia.jpg", "src": "SRC-141"}),
       (f"Recording settles into the plate; three names lit one by one (flat highlighter): `Sulphur Yellow`, `Primrose Yellow`, `Gamboge Yellow` on 'every shade' {w('shade')} (real names on the plate, nos. 62, 63, 66).", "SFX-017", {"src": "SRC-131"})]),
"E": ("VIS-072, VIS-029", "TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-001", GRAPH, "TEX-009", "SRC-131, SRC-132, SRC-133, SRC-134", "", "",
      "Calm (the question). E ONE TINY SPOT: the four Werner plates (yellows, blues, greens, reds) as a held 2x2 build, each page whole, on graphite; as the line asks, the build dims and a dot-and-leader marks one small swatch with chip `ONE TINY SPOT` (the leader draws, no question mark on screen).",
      [(f"Four plates tile in (stagger 0.15 s); dot-and-leader on one swatch at 'one tiny spot' {w('tiny')}; chip `ONE TINY SPOT` (TXT-024); the plates drift 1.00 -> 1.02 (MOT-001). SFX-026 on the chip.", "SFX-026", {})]),
# ---- F: a detector for every colour (diagram)
"F": ("VIS-017, VIS-024, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", GRAPH, "", "", "", "",
      "Calm, the obvious answer made visible (drawn diagram, data of its own words). F A DETECTOR FOR EVERY COLOUR: on graphite a row of swatches, each with a tiny detector mark (a small circle with a pin): yellow, orange, teal; then the row multiplies into a field of hundreds (VIS-024 ScaleField) squeezed into one spot. Single spoken words as chips.",
      [(f"Swatch row builds; first detector mark on 'detector' {w('detector')}.", "SFX-026", {}),
       (f"`YELLOW` swatch + detector on 'yellow' {w('yellow', 30.0)}; `ORANGE` on 'orange' {w('orange')}.", "SFX-026", {}),
       (f"`TEAL` swatch + detector on 'teal' {w('teal')}; the row starts to multiply on 'That's a lot of'.", "", {}),
       (f"The field fills, all detectors pressed into one small circle `ONE SPOT` on 'one spot' {w('spot', 35.0)}; hold (calm).", "SFX-020", {})]),
# ---- G: Young's idea
"G": ("VIS-016, VIS-060", "TXT-011, TXT-024, TXT-010", "MOT-001, MOT-014, MOT-013", "TRN-001", ROSE + BLUR, "", "SRC-108, SRC-100", P + "royalinstitution_rowlandson_pugin1809_met744854.jpg", "",
      "Calm, the idea. G JUST THREE: the Royal Institution print as a ground (Rowlandson & Pugin 1809, Met open access; toned Rose Clay, SRC-108, 2 beats of its 2-an-act limit; the plate shows the library room, so it is a ground and never evidence of Young's lecture theatre), plate label `THE ROYAL INSTITUTION · LONDON · 1809`, name chip `THOMAS YOUNG` (text, no second portrait: SRC-100 is used in A and W), then beat 3 on a plain Rose Clay field with chip `JUST THREE`. Hard cut from the detectors: the answer is the opposite of F's crowd.",
      [(f"Ground in; name chip pops (3-6 frames) on 'Young went' {w('Young', 37.0)}; name chip `THOMAS YOUNG`; plate label `THE ROYAL INSTITUTION · LONDON · 1809`.", "SFX-026", {"src": "SRC-108, SRC-100"}),
       (f"Three small plain dots (graphite or cream, uncoloured: colour arrives only in H) drawn in a ring beside the name chip on 'three' later: here only the thin leader draws on 'kinds of sensitive particle' {w('kinds')}.", "SFX-017", {}),
       (f"The print clears to a plain Rose Clay field (the limit is 2 beats of the print); chip `JUST THREE` on 'Just three' {w('Just')}; the dots hold, no more added.", "SFX-026", {})]),
# ---- H: red yellow blue / red green violet
"H": ("VIS-072, VIS-017, VIS-029", "TXT-011, TXT-025, TXT-010", "MOT-001, MOT-013", "TRN-007", ROSE + ", LOK-027", "TEX-009", "SRC-136, SRC-142, SRC-135", P + "young1807_v1_plate29_ia.jpg", nf("NEW-2"),
      "Calm, then the change of mind (evidence, one page per beat). H HE CHANGED HIS MIND: SlideAcross (TRN-007; SFX-024, SFX-006) to Young's own Plate XXIX on the paper desk (SRC-136, VIS-072 `spotlight`), swatch chips for 1802 (`RED · YELLOW · BLUE`, Young 1802 as quoted in the act-1 plant); beat 2 is a screen recording of Young's 1807 Lectures zooming to p. 440 (NEW-2) lit on `red, green, and violet`; beat 3 lifts Fig. 427 (the red-green-violet triangle) from the plate.",
      [(f"Plate lands; `/1802` stamp then three flat swatches `RED · YELLOW · BLUE` on 'red, yellow and blue' {w('red,', 44.0)}.", "SFX-024, SFX-006", {}),
       (f"Recording: BookReader zooms to p. 440; the second `red, green, and violet` on the page (in the sentence 'three simple sensations ...') lit (flat highlighter, 2 s to read) on 'red, green and violet' {w('green', 47.0)}; stamp `/1807`.", "SFX-017", {"proof": P + "young1807_v1_p440_ia.jpg", "src": "SRC-142, SRC-135", "vis": "VIS-072, VIS-029"}),
       (f"The page dissolves back to the plate; Fig. 427 (the colour triangle) lifts as a card on 'changed his mind' {w('changed')}; swatches swap to `RED · GREEN · VIOLET`; plate data `YOUNG · LECTURES · 1807`.", "SFX-026", {"src": "SRC-136", "proof": ""})]),
"I": ("VIS-020, VIS-017", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "", "", "",
      "Calm (the doubt, then the plan). I CHECK IT: Forest field, the three swatches (red, green, violet) hold; KineticLine `THREE FOR EVERYTHING` on 'everything' then `CHECK IT` on 'Check it'. No question mark on screen.",
      [(f"KineticLine `THREE FOR EVERYTHING` builds on 'For everything' {w('everything', 51.0)}.", "SFX-026", {}),
       (f"The line wipes (MOT-013); `CHECK IT` lands on 'Check' {w('Check', 54.0)}; swatches fade out under it.", "SFX-024", {})]),
# ---- J: remember the yellow
"J": ("VIS-017, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "", "", "",
      "Calm (the callback to B's swatch, the act's hinge). J YOUR YELLOW: the yellow swatch from B (drawn square, not the emoji) returns centre, grows to fill the frame (the move into K), chip `YOUR YELLOW` on 'yellow'.",
      [(f"Swatch grows from the corner to full frame on 'Remember' {w('Remember')}; chip `YOUR YELLOW` on 'yellow' {w('yellow', 57.0)}; hold, then the dive begins before the next beat.", "SFX-020", {})]),
# ---- K: pixels (the one stock clip, no caption)
"K": ("VIS-016, VIS-020", "TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-022", "LOK-010", "", "SRC-017", P + "rgb_pixels_mixkit258.mp4", "",
      "Calm, the macro (TODAY footage, 15 s = 7% of the act, the act's only stock, never under a caption). K UNDER A MAGNIFIER: MacroDive (TRN-022, SFX-020) from the yellow swatch into Mixkit 258, a screen's red, green and blue sub-pixels, full frame; one slow push (MOT-001); date stamp `TODAY`; single-word chips `RED` `GREEN` `BLUE` with leaders to three dots on the words; then a yellow swatch chip struck out.",
      [(f"MacroDive lands in the pixels on 'getting closer' {w('closer')}; stamp `TODAY`.", "SFX-020", {}),
       (f"Pixels hold; one slow push (MOT-001); no label (no caption under stock).", "", {"vis": "VIS-016"}),
       (f"Push continues; chip `A SCREEN, CLOSE UP` on 'Your phone screen' {w('phone', 66.0)}.", "SFX-026", {}),
       (f"Three thin leaders point at one red, one green, one blue dot on 'three colors' {w('three', 68.0)}.", "SFX-026", {}),
       (f"Labels `RED` on 'Red' {w('Red,', 71.0)}, `GREEN` on 'green' {w('green,', 71.0)}, `BLUE` on 'blue' {w('blue.', 71.0)} (UnwipeExit, MOT-013).", "SFX-026", {}),
       (f"Chip `YELLOW` appears among the dots and is struck (TXT-020) on 'Not one of them is yellow' {w('yellow.', 73.0)}; SFX-005 thump in the pause after 'yellow'.", "SFX-005", {"txt": "TXT-024, TXT-020, TXT-010"})]),
}
S.update({
"L": ("VIS-072, VIS-029", "TXT-011, TXT-025, TXT-010", "MOT-001, MOT-013", "TRN-007", ROSE + ", LOK-027", "TEX-009", "SRC-135", P + "young1807_v1_p440_ia.jpg", "",
      "Calm (evidence, the page again from a different crop: callback of H beat 2, the very page, the very same sentence read on). L RED PLUS GREEN: SlideAcross (SFX-024, SFX-006) from the pixels to Young's p. 440, PageStage `clip` on the end of the same sentence; the phrase `yellow, consisting of red and green` lit and lifted to a chip `YOUNG · 1807 · P. 440` (TXT-025).",
      [(f"Page lands on the same sentence, read on; `/1807` stamp; the phrase lights on 'It's red' {w('red', 77.0)}.", "SFX-024, SFX-006", {"callback": {"of": "H", "why": "the page that names red, green and violet also says in one line that yellow is red plus green: the very same page and sentence, read on"}}),
       (f"Chip `\"yellow, consisting of red and green\"` + `YOUNG · 1807 · P. 440` lifts on 'plus green light' {w('plus')}; the page dims 40% under it.", "SFX-026", {"txt": "TXT-025, TXT-011, TXT-010", "src": "SRC-135", "vis": "VIS-072"})]),
"M": ("VIS-008, VIS-014", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "", "", "",
      "Calm, then the point (the two yellows). M IDENTICAL: SplitComparisonCard on Forest: left square `RED + GREEN LIGHT` (a flat mix), right square `PURE YELLOW LIGHT` (one band cut from the SpectrumStrip). Both made on the viewer's own screen (we cannot show the true rainbow yellow on a screen; the narration says 'to a typical eye').",
      [(f"Split lands on 'And get this' {w('And', 80.0)}; left square builds from a red and a green bar.", "SFX-020", {}),
       (f"Right square rises from the spectrum strip on 'right mix of red and green light can look identical' {w('mix', 82.0)}.", "SFX-026", {}),
       (f"Chip `IDENTICAL` between them on 'Identical'; small tag `BOTH MADE BY YOUR SCREEN` under the pair {w('Identical', 85.0)}.", "SFX-026", {}),
       (f"The seam between them softens; nothing separates the two on 'which is which' {w('which', 88.0)}; hold.", "", {})]),
"N": ("VIS-072, VIS-060", "TXT-011, TXT-025, TXT-010", "MOT-001, MOT-014, MOT-013", "TRN-015", ROSE + ", LOK-027", "TEX-009", "SRC-137, SRC-091", P + "maxwell1860_philtrans_plate1_ia.jpg", "",
      "Calm (the prism). N THE ONE DIFFERENCE: FocusMatchCut (TRN-015, 0.6 s, SFX-024 in the pause) from the squares to Maxwell's 1860 Plate I on the desk (SRC-137); Fig. 3 (the two prisms and a lens) lifts as a card with plate data; name chip `JAMES CLERK MAXWELL` (text only: SRC-091, his photo, is at its 5-beat limit), stamp `/1860`.",
      [(f"Plate lands; name chip `JAMES CLERK MAXWELL` and stamp `/1860` on 'Maxwell' {w('Maxwell,')}.", "SFX-024, SFX-006", {}),
       (f"Fig. 3 lifts from the plate on 'A prism' {w('prism')}; leader to `PRISMS`.", "SFX-026", {"src": "SRC-137", "txt": "TXT-024, TXT-011, TXT-010"}),
       (f"Plate data `MAXWELL · PHIL. TRANS. · 1860` sets; a thin line draws through the prisms on 'split the mix' {w('mix', 96.5)}.", "SFX-017", {})]),
"O": ("VIS-019, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", GRAPH, "", "", "", "",
      "Calm (the idea, a breath). O NOT A LABEL: graphite, the eye's side view (VIS-019, drawn, 5 s) with two lines of KineticLine: `NOT A LABEL` then `CHEAPER · CLEVERER`.",
      [(f"Eye diagram builds; `NOT A LABEL` on 'label' {w('label')}.", "SFX-026", {}),
       (f"`CHEAPER · CLEVERER` on 'cheaper' {w('cheaper')} / 'cleverer' {w('cleverer')}.", "", {})]),
"P": ("VIS-072, VIS-016, VIS-075", "TXT-011, TXT-024, TXT-010", "MOT-014, MOT-013", "TRN-030", FOREST, "", "SRC-143, SRC-139", P + "sabesan2015_plosone_fig2_conemosaics.jpg", nf("NEW-3"),
      "Calm, the real cones (presence + real figure; modern look, no paper). P TODAY WE KNOW: dissolve (TRN-030, the act's 3rd: back to today) into a screen recording of the PLOS ONE figure page (NEW-3), Fig. 2 whole; then the first normal-eye mosaic (bottom-left panel only; never the fourth, protanope, panel) lifts as a card, ~2x. Name chip `SABESAN ET AL. · PLOS ONE · 2015`; chip `CONES`.",
      [(f"Recording: figure page loads; stamp `TODAY`; chip `YOUNG'S THREE` on 'Young's three' {w('three', 104.0)}.", "SFX-006", {"src": "SRC-143"}),
       (f"Mosaic panel lifts as a card (red, green and blue dots are the cones, false-coloured) on 'Three kinds' {w('Three', 106.0)}; name chip.", "SFX-026", {"src": "SRC-139", "proof": ""}),
       (f"Chip `CONES` on 'cones' {w('cones.')}; one dot of each colour gets a thin leader (SFX-017 not used: a screen figure).", "", {})]),
"Q": ("VIS-012, VIS-014, VIS-013", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", GRAPH, "", "SRC-028", "", "",
      "Calm, the names and the curves (data, graphite, held 21 s, a build every 2-3 s). Q THE CONES: ConeTrio (names) -> SpectrumStrip (long to short waves) -> ConeCurveChart (SRC-028 data, 4 beats).",
      [(f"ConeTrio: three cone icons on graphite; chip `NAMED BY THE LIGHT` on 'named' {w('named')}.", "SFX-026", {"vis": "VIS-012"}),
       (f"SpectrumStrip builds; bracket `LONGER <-> SHORTER` along it on 'longer and shorter' {w('longer')}.", "", {"vis": "VIS-014"}),
       (f"The bracket stretches across the whole strip on 'right across the rainbow' {w('rainbow', 115.0)}.", "", {"vis": "VIS-014"}),
       (f"Strip returns to ConeTrio; chips `LONG-WAVE` `MIDDLE-WAVE` `SHORT-WAVE` land on the words {w('long')} / {w('middle')} / {w('shortwave')}.", "SFX-026", {"vis": "VIS-012", "txt": "TXT-024, TXT-010"}),
       (f"ConeCurveChart: the three curves draw in (L, then M, then S) on 'L, M and S' {w('L,', 120.0)}; axis `WAVELENGTH · NM`.", "SFX-017", {"vis": "VIS-013"}),
       (f"L curve's band width highlighted on 'broad band' {w('broad', 124.0)}; the overlap regions (L over M, M over S) shade on 'overlapping its neighbors' {w('overlapping', 124.0)}.", "", {"vis": "VIS-013"}),
       (f"The three fills lose their red, green and blue on 'Not one color each' {w('Not', 126.0)}; curves go to neutral tones.", "SFX-026", {"vis": "VIS-013"}),
       (f"Chips `\"RED\"` `\"GREEN\"` `\"BLUE\"` (in quotes) arrive greyed on 'red, green and blue' {w('red,', 129.0)}; `NICKNAMES` on 'Nicknames' {w('Nicknames.', 129.0)}.", "SFX-026", {"vis": "VIS-013"})]),
})
S.update({
"S": ("VIS-074, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", GRAPH, "", "SRC-028", "", "",
      "Peak (the whole trick), held 24 s with S+T; the frame never moves; ONE input swapped. S THREE NUMBERS: MechanismStage (VIS-074) on graphite: a light enters from the left, three cone bars L / M / S fill, three numbers appear; the real values from the SRC-028 data for a 580 nm yellow light: L 0.97, M 0.65, S 0.00 (Stockman & Sharpe 2000 2-degree cone fundamentals, CVRL linss2_10e_1, linear energy, each curve scaled to its own peak; computed, see onscreen). A small source line `STOCKMAN & SHARPE 2000 · 2° CONE FUNDAMENTALS` sits in the frame's corner.",
      [(f"Stage on graphite; label `ONE SPOT OF RETINA`; no motion yet. Hinge chip `THE WHOLE TRICK` on 'trick' {w('trick')}.", "SFX-024", {}),
       (f"A single beam of yellow light (`580 NM`) enters on 'light lands' {w('lands')}.", "SFX-020", {}),
       (f"Three bars fill and the numbers `0.97 · 0.65 · 0.00` appear unlabelled; source line `STOCKMAN & SHARPE 2000 · 2° CONE FUNDAMENTALS · CVRL` draws in on 'three numbers' {w('numbers.', 137.0)}.", "SFX-005", {}),
       (f"`L 0.97` lights on 'L cones' {w('L', 139.0)}.", "SFX-015", {}),
       (f"`M 0.65` on 'M cones' {w('M', 142.0)}; `S 0.00` on 'S cones' {w('S', 143.0)}.", "SFX-026", {}),
       (f"The one swap: the beam is replaced by a mix of two beams (label `630 NM x 1.14 + 540 NM x 0.58`) on 'Two lights' {w('Two')}.", "SFX-020", {}),
       (f"The bars refill: `0.97 · 0.65 · 0.00` again; the two readouts sit side by side on 'identical' {w('identical', 146.0)}; chip `IDENTICAL`.", "SFX-005", {})]),
"T": ("VIS-072, VIS-029", "TXT-011, TXT-025, TXT-010", "MOT-001, MOT-013", "TRN-007", ROSE + ", LOK-027", "TEX-009", "SRC-136", P + "young1807_v1_plate29_ia.jpg", "",
      "Calm (evidence: the same trick, two centuries earlier). T YOUNG DID IT WITH DISCS: SlideAcross (SFX-024, SFX-006) to Plate XXIX's Figs 423-426 (spinning discs of coloured sectors; each small circle B is the single tint they blur to), lifted as a held build; the sentence on p. 440 says 'the appearance of a single tint'. Chip `YOUNG · 1807 · PLATE XXIX`.",
      [(f"Plate on desk; Figs 423-426 lift as four cards on 'That's the trick' {w('trick', 148.0)}.", "SFX-024, SFX-006", {}),
       (f"Each disc's B circle brightens (the tint it spins to) on 'Different light mixed just right' {w('mixed')}; chip `1807`.", "SFX-026", {}),
       (f"Chip `SAME TINT` -> `SAME THREE NUMBERS` on 'same three numbers' {w('same', 153.0)}; hold on 'Your eye can't tell'.", "", {"txt": "TXT-024, TXT-011, TXT-010"})]),
"U": ("VIS-008, VIS-017, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", CREAM, "", "", "", "",
      "Calm (the honest footnote; a plant for acts 6-7, light cream field = the act's light band). U FOOTNOTE: LOK-033 cream; one small grey square sits in two surrounds (VIS-008: a warm surround and a cool surround); no claim made on screen beyond the spoken words.",
      [(f"Chip `ONE HONEST FOOTNOTE` on 'footnote' {w('footnote.')}.", "SFX-026", {}),
       (f"Two surrounds: the same grey square twice, `SAME GREY` on 'around it' {w('around', 159.0)}.", "", {}),
       (f"The grey square flips to its pale after-image on 'what you just looked at' {w('looked')}.", "SFX-026", {}),
       (f"Chip `NEAR THE END` on 'near the end' {w('end', 164.0)}; the surrounds clear.", "", {}),
       (f"KineticLine `ONE SPOT · ONE MOMENT · THREE NUMBERS` on 'one spot' {w('spot', 166.0)}.", "SFX-005", {})]),
"V": ("VIS-060, VIS-017, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", FOREST, "", "SRC-140", P + "noto_emoji_2026/emoji_u1f34c.png", "",
      "Calm (the callback to B, the payoff of 'keep that yellow in mind'). V YOUR PHONE'S YELLOW: B's phone-screen layout returns (SRC-140 callback of B: the same yellow the viewer was asked to keep); the swatch splits into a red and a green bar; three unlabelled bars L / M / S stand beside it with no values (the 580 nm numbers are not the phone's yellow); tag `ILLUSTRATION` on the bars.",
      [(f"B's layout returns: banana sticker + yellow swatch on 'Look at your screen' {w('Look', 170.0)}.", "SFX-024", {"callback": {"of": "B", "why": "the yellow the viewer was told to keep in mind: this is its payoff"}}),
       (f"The swatch splits into two bars, `RED` and `GREEN`, on 'red and green dots' {w('red', 174.0)}.", "SFX-026", {}),
       (f"Three bars (L, M, S, no values; tag `ILLUSTRATION`) rise beside the swatch on 'three numbers' {w('numbers.', 177.0)}.", "SFX-015", {}),
       (f"Sticker row of the phone's other yellows (sticky note, warning) ticks in on 'all day' {w('all', 179.0)}.", "SFX-026", {}),
       (f"Chip `NICELY DONE` on 'Nicely done' {w('Nicely')}; hold.", "SFX-026", {})]),
"W": ("VIS-060, VIS-012, VIS-020", "TXT-011, TXT-024, TXT-010", "MOT-014, MOT-013", "TRN-015", ROSE + BLUR, "", "SRC-004, SRC-100", P + "dalton_turner1834.jpg", "",
      "Peak, the turn (the hinge question). W BACK TO DALTON: FocusMatchCut (TRN-015, 0.6 s, SFX-024 in the pause) from the phone to Dalton's mezzotint (SRC-004; name chip `JOHN DALTON · 1834`) on a card over its blur; three plain circles (unlabelled) hold beside him; one fades; Young's badge returns small (SRC-100) with `NOT YOUNG'S PICK`.",
      [(f"Dalton's card over its blur; name chip `JOHN DALTON · 1834` on 'Dalton' {w('Dalton.')}.", "SFX-024", {}),
       (f"Three plain grey circles settle beside him; chip `3 CONES · 3 NUMBERS` on 'three numbers' {w('numbers.', 186.0)}.", "SFX-026", {"vis": "VIS-012"}),
       (f"One of the three circles fades out on 'never' {w('never')}; nothing is named.", "SFX-005", {}),
       (f"Young's small badge + chip `NOT YOUNG'S PICK` on 'Not the one Young picked' {w('Not', 192.0)}.", "SFX-026", {"src": "SRC-004, SRC-100"}),
       (f"Dalton's card shrinks; the yellow swatch returns beside it on 'a rainbow's yellow' {w('yellow', 195.0)}.", "", {"vis": "VIS-017, VIS-060"}),
       (f"Two circles remain; KineticLine `A WORLD OF TWO` on 'only two' {w('two?', 197.0)}.", "SFX-005", {"vis": "VIS-020"})]),
"X": ("VIS-079, VIS-020", "TXT-010", "MOT-001, MOT-013", "TRN-001", "LOK-009, LOK-010", "", "", "", "",
      "Calm after the peak (the question held; the join: this last frame = act 4's first frame). X SPECK: the act 1 speck plate (VIS-079, callback of act 1 G_blue: the speck is the answer to 'be sure from a spec') in LOK-009; one slow push; no text on screen (the question is spoken). The act ends here, on Sam's take end 204.12 s, no music-alone tail (option offered).",
      [(f"Speck plate in LOK-009; no text; push 1.00 -> 1.02 on 'how on earth' {w('how', 199.0)}.", "SFX-024", {"callback": {"of": "G_blue (act 1)", "why": "the speck is the one thing Dalton left behind: it is the answer the question asks about"}}),
       (f"Hold on 'a speck' {w('spec', 201.0)}; push continues; join.", "", {})]),
})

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
        if "callback" in ov:
            n += " CALLBACK " + json.dumps(ov["callback"], ensure_ascii=False)
        rows.append([bid, "3", f"{s:.2f}", f"{e:.2f}", None, None, None,
                     spoken(line), ov.get("vis", vis), ov.get("txt", txt), ov.get("mot", mot), ov.get("trn", trn if k == 0 else "TRN-001"),
                     ov.get("look", look), sfx, music, ov.get("tex", tex), "", "", ov.get("src", src),
                     ov.get("proof", proof if k == 0 else ""), ov.get("new", new if k == 0 else ""), n])

# ---- limit fixes (Gate 1 register check, 6 Dec 2026): every cap in the register is respected; only Spec Ready / unregistered new assets read FIX
VIS, TXT, TRN, LOOK, SFX, MUSC, SRC = 8, 9, 11, 12, 13, 14, 18
byid = {r[0]: r for r in rows}
N = lambda *a: [f"E02-A3-{i:02d}" for i in a]
def setv(ids, col, val):
    for b in ids: byid[b][col] = val
def rm(col, tok, ids=None):
    for b, r in byid.items():
        if ids is not None and b not in ids: continue
        r[col] = ", ".join(x for x in [t.strip() for t in r[col].split(",")] if x and x != tok)
for r in rows: r[SFX] = ", ".join(x for x in [t.strip() for t in r[SFX].split(",")] if x and x != "SFX-017")
# VIS-020 KineticLine only where a kinetic line is shown (B3, I, O, U5, W6)
keep020 = set(N(6, 21, 22, 39, 40, 66, 77))
for b in byid:
    if b not in keep020: rm(VIS, "VIS-020", [b])
# VIS-017 SwatchRows
keep017 = set(N(6, 18, 20, 21, 22, 23, 32, 63, 62, 64, 65, 68, 76))
for b in byid:
    if b not in keep017: rm(VIS, "VIS-017", [b])
setv(N(66), VIS, "VIS-020")
# VIS-008 SplitComparisonCard only on M2, M3
for b in N(32, 35): rm(VIS, "VIS-008", [b])
for b in N(62, 63, 64, 65, 66): rm(VIS, "VIS-008", [b])
setv(N(32), VIS, "VIS-017, VIS-014"); setv(N(35), VIS, "VIS-014")
# VIS-029 ContrastCallout
for b in N(10, 18, 20, 60, 61): rm(VIS, "VIS-029", [b])
# any empty visual
for b, r in byid.items():
    if not r[VIS]: r[VIS] = "VIS-016"
# TXT-011 DatelineTag only on the first beat of each dated / named shot
first = set(N(1, 8, 15, 18, 30, 36, 41, 59, 72, 25))
for b in byid:
    if b not in first: rm(TXT, "TXT-011", [b])
    if not byid[b][TXT].strip(): byid[b][TXT] = "TXT-024, TXT-010"
byid["E02-A3-25"][TXT] = "TXT-011, TXT-024, TXT-010"
# SFX-005 (cap 6, 2 used in acts 1-2): K29, S3, S7, W6 only
for b in N(66, 74): setv([b], SFX, "SFX-026")
# sources
setv(N(1), SRC, "SRC-087"); setv(N(15, 16, 17), SRC, "SRC-108")
setv(N(18), SRC, "SRC-136"); setv(N(36, 37, 38), SRC, "SRC-137")
setv(N(6, 7), SRC, ""); setv(N(68, 69, 71), SRC, "")
setv(N(72, 73, 74, 76, 77), SRC, "SRC-004"); setv(N(75), SRC, "SRC-004, SRC-100")
# K: beat 24 stays on the yellow swatch; the MacroDive lands on beat 25 and SRC-017 runs beats 25-29 (cap 9, 4 used)
k24, k25 = byid["E02-A3-24"], byid["E02-A3-25"]
k25[19], k24[19] = k24[19], ""
k24[SRC] = ""; k24[TRN] = "TRN-001"; k24[MUSC] = "MUS-022"; k24[LOOK] = FOREST; k24[VIS] = "VIS-017"
k25[TRN] = "TRN-022"; k25[MUSC] = "MUS-022, MUS-011"; k25[SFX] = "SFX-020"; k25[LOOK] = "LOK-010"
k24[21] = k24[21].replace("MacroDive lands in the pixels on 'getting closer'", "The yellow swatch pushes in on 'getting closer'") + " The MacroDive (TRN-022, SFX-020) lands in the pixels at the start of the next beat."
# Per-act limits the checker does not read (register text): VIS-060 max 12 beats an act, real photos / portraits only; TXT-025 max 3 an act, verbatim quotes only; TXT-024 only where a chip is shown
for b in N(15, 16, 17, 36, 37, 38, 68, 69, 71): rm(VIS, "VIS-060", [b])
setv(N(7), VIS, "VIS-060"); setv(N(69, 71), VIS, "VIS-016"); setv(N(15, 16, 17), VIS, "VIS-016")
setv(N(36, 37, 38), VIS, "VIS-072")
setv(N(68), VIS, "VIS-017")
for b in byid:
    if b not in N(30, 31): rm(TXT, "TXT-025", [b])
    if not byid[b][TXT].strip(): byid[b][TXT] = "TXT-010"
import re as _re
for b in N(5, 7, 11, 16, 25, 27, 33, 35, 42, 46, 49, 50, 57, 64, 67, 70, 74, 76):
    rm(TXT, "TXT-024", [b])
    if not byid[b][TXT].strip(): byid[b][TXT] = "TXT-010"
# SRC-108 limit is 2 beats an act: the print stays on G1-G2; G3 is a plain Rose Clay field
setv(N(17), SRC, ""); setv(N(17), LOOK, ROSE)
# Joins follow the six channels (CHANNEL_GRAMMAR "Joins and motion"): designed joins only on act turns, <= 1 per 30 s, <= 4 kinds.
# Turns kept: K (the dive into the pixels, beat 25) and W (back to Dalton, beat 72). H, L, N, T become hard cuts (TRN-001, focal point kept).
HC = {18: ("SlideAcross (TRN-007; SFX-024, SFX-006) to", "A hard cut (TRN-001, the page keeps the focal point; SFX-006 as the page arrives) to"),
      30: ("SlideAcross (SFX-024, SFX-006) from the pixels to", "A hard cut (TRN-001; SFX-006 as the page arrives) from the pixels to"),
      36: ("FocusMatchCut (TRN-015, 0.6 s, SFX-024 in the pause) from the squares to", "A hard cut (TRN-001; SFX-006 as the plate arrives) from the squares to"),
      59: ("SlideAcross (SFX-024, SFX-006) to", "A hard cut (TRN-001; SFX-006 as the plate arrives) to")}
for i, (old, new) in HC.items():
    r = byid[f"E02-A3-{i:02d}"]
    assert old in r[21], (i, r[21][:200])
    r[21] = r[21].replace(old, new)
    r[TRN] = "TRN-001"
    r[SFX] = ", ".join(x for x in [t.strip() for t in r[SFX].split(",")] if x and x != "SFX-024") or "SFX-006"
    if "SFX-006" not in r[SFX]: r[SFX] += ", SFX-006"
for r in rows:
    for a_, b_ in (("a spec?","a speck?"),("the spec says","the speck says"),("a spec","a speck")):
        if a_ in r[7] and "speck" not in r[7]: r[7]=r[7].replace(a_,b_)
assert len(rows) == len(C)
json.dump(rows, open("act3_rows.json", "w"), indent=1, ensure_ascii=False)
print(len(rows), "rows")
for r in rows: print(r[0], r[2], r[3], "|", r[7][:60])
