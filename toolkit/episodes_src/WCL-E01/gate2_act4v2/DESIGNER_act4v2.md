# Gate 2 frame review, WCL-E01 act 4 v2: Designer + Director

Read: look_sheet_v2, c1 sheets 0-2, c2, and 8 fresh stills in `qa/WCL-E01-act04/review/`. The c2 L frame predates the act file; the KINDS OF RAY / MIXED TOGETHER labels are already gone.

## MUST
1. **All 8 rooms (e.g. D1 35.5):** the ILLUSTRATION tag keeps LOK-009's **teal** left rule, a second accent in the act. Draw it in #FF4F2E or neutral paper (#E8E0D0).
2. **Mono labels repeat chips:** D2 RED / VIOLET / EVERYTHING IN BETWEEN (0.54-6.84), I1 BLUE (3.13), I2 ITS OWN FIXED AMOUNT (9.68). Delete these five label objects, as in L.
3. **I2 102.9-107.3:** "something else" (640, 700) and "It doesn't." (560, 700) cover the board's bottom (board 400-850 × 360-750). Move both to **x 900, y 760** (It doesn't. then about 900-1630 × 760-960, clear of the board, the second prism and the ray).
4. **I1/I2 board face:** it reads as an out-of-focus photo (grey square, green blob, diagonal), which looks unfinished for the hero prop of 21 s. Give it the shutter's plaster/wood texture and an edge thickness (STYLE_GUIDE props rule).
5. **Left safe edge:** G, J, N, O and P chips sit at x 110 (about 104 with the tilt). Set them to **x 140**. To keep clear of the page after the move: G "crucial experiment" to **72 px** (it now runs to x 940, over the page edge at 900 and the starts of the lines); N "perfectly white" to **92 px**; P "reflections" x **470**.
6. **C 28.6:** "darkens his room" ends at x 1840. Use **72 px** or x 1040.
7. **R 184.8:** "Philosophical Transactions" ends at about x 1886. Use **60 px** (about 1720).
8. **Q 166.5-171.1:** four chips (y 300/440/540) sit on the riso prism (975-1450 × 356-660) and its beam. Move them to the left wall: **x 140, y 300/400/540/660**.
9. **Q:** "doesn't create colour" struck reads as the opposite of the line. Chip "create colour" instead and strike it, matching "create it".
10. **Q label** at y 980 (22 px) runs to y 1022, past the safe edge of 996. Set **y 940**.
11. **S1 196.5-199.4:** "not impressed" and "says so" are both accent and on screen together. Make "says so" ink.
12. **O 152.1-154.1:** the tomato "the first half" touches the red tip of the rainbow (harmony rule 5). Make it a paper/ink chip.

## SHOULD
1. **C, R:** `quote: ""` leaves the accent rule floating over the tag. Hide the rule when there is no quote, or give C "having darkened my chamber". R's tag breaks "P. / 3075": widen the box.
2. **Q riso plate:** the left 35% is a flat grey slab, and the fan shows no colour in a line about colour. Set soften to 0.25 and print the fan in two inks. While the plate is up, tag it ILLUSTRATION (it is not the letter); afterwards use PLAIN VERSION · NEWTON'S LETTER · P. 3081.
3. **Q "fixed":** the punch word at 64 px is the size of its neighbours. Use 96 px, slammed (ENERGY 2).
4. **O:** PHOTO TODAY lies across the rainbow bands. Move it to bottom right over dark wood (about 1480, 880).
5. **S1 ground:** "MINUTE BODIES" still reads in red and fights the tomato chip. Set blurPx to 24 and desaturate about 40%.
6. **D2 "red" #D6342C** sits next to the accent hue. Use the deep red #B3261E so it reads as the story colour.
7. **Chip exits (B 21.3, C 31.3, D1 37.2):** the wipe-out leaves a fragment ("m", "s room", "in beam") on screen. Shorten the exit to 4-6 frames or use a scale/fade.
8. **B highlights:** "Triangu-lar glass-Prisme, to try…" has two overlapping boxes (a darker band and a notch at "Prifme,|to"). Use one box per line.

## NICE
- The running head over the rooms is about 2.7:1: faint but harmless. 3.5:1 would make it readable.
- A_rail: the portrait is small on a lot of cream. Scale it up about 1.4x.
- F: seven 64 px chips read as a list. Consider 80 px for the nouns.

## Verdict
The rework reads as the series: cream desk, the drawn dark rooms and big chips sit well together, and L, M and T have one clear focus. It is not ready for Sam. The teal tag rule breaks the one-accent rule in eight shots, five shots break the left safe edge and two the right, the peak's chips cover the board, the Q chips cover the riso plate, and repeated labels split the eye in D2, I1 and I2. Each fix is a coordinate, size or flag edit, plus one prop texture. Afterwards, re-render 28.6, 46, 95, 105, 116, 144, 152, 163, 167, 186 and 198 s for a fresh look sheet.

## Applied (Claude, 29 Nov 2026; checked on stills c3 and look_sheet_v5)
- M1 themed shots keep the act's accent (ThemeProvider `accent`, Episode.tsx): the room tag rule is the act's orange, not teal.
- M2 the five repeated labels are removed (D2 RED / VIOLET / EVERYTHING IN BETWEEN, I1 BLUE, I2 ITS OWN FIXED AMOUNT).
- M3 I2 "something else" and "It doesn't." at x 900, y 760, clear of the board.
- M4 the board's plaster (TEX-009, Drive-only) was missing on this machine; with the kit in place the face is plaster with its side thickness. No new art.
- M5 G, J, N, O, P chips at x 140; G 72 px; N 92 px; P "reflections" at x 470. M6 C "darkens his room" at 72 px. M7 R "Philosophical Transactions" at 60 px.
- M8-M10 Q: chips moved to the left wall, "create colour" struck, label at y 940. M11 S1 "says so" in ink. M12 O "the first half" in ink at (1240, 700).
- S1 C quotes "having darkened my chamber", R quotes "from Cambridge, Febr. 6." (both the pages' own highlighted words); R's dateline note removed (the chip says it); C chips moved down to y 680/800 below the tag.
- S2 riso soften 0.3 (the asset's lower limit; 0.25 is outside it); no ILLUSTRATION tag (VIS-066's limit asks for none; it is plainly a print). S3 "fixed" 96 px in the accent. S5 S1 blur 24 px. S6 red chip #B3261E. S7 chip exits 0.25 s in act 4 (new panel `exitSec`), D1's first chip leaves at 36.7.
- Not done: S4 (PHOTO TODAY tag position is a preset, left as locked), S8 (the two boxes are sequential highlights on two spoken phrases, as locked).
