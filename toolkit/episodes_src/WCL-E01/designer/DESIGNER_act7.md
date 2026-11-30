# WCL-E01 act 7 "What was left" · Designer review, Gate 2 (look_sheet_v2)

Reviewed 30 Nov 2026 against rules/DESIGNER.md, STYLE_GUIDE.md, DESIGNER_NOTES.md and DIRECTOR.md section 3. Every flag
was checked on the full-size frame in look_sheet_v2_frames/. Changes are written for make_act7.py.
Shots not listed pass: A_title, C1, C2, E1, E2, F1, F2, H, I1, J, N1, N2, P1, Q.

## MUST (a viewer would notice)

1. **I2_two_answers (t116.21): labels fall off the frame.** With `zoom: 1.15`, ILLUSTRATION lands at x of about -6 and is
   cut at the left edge. "REPORTED COLOURS · DALTON 1798" lands at y of about 1069, below the frame. Place them by the
   zoom (DESIGNER_NOTES 26 Nov: x = 960 + (target - 960) / 1.15): ILL x 120 -> **230**, y 960 -> **940**; the REPORTED
   label y 1000 -> **940**. The chip "different answers" at y 200 lands on the ONE FLOWER header (top about 270):
   y 200 -> **96**.
2. **P2_your_blue (t221.01, t226.52): a chip covers the column header and labels fall off the frame.** The chip
   "whether their blue looks like yours" (y 200) covers THE SKY. All three chips: y 200 -> **96**, size 110/80 ->
   **80** for all three, so the bottom edge stays above about 210. ILL(0.6, 960) -> x **230**, y **940**.
   "NEXT · THREE NUMBERS" y 1000 -> **940**, because at y 1000 it lands at about 1069, off the frame.
3. **M_path (t168.67, t176.57): a chip covers the kicker and the caption repeats the chip.** The chip at (120, 160) sits on
   the ColourPathMap kicker "WHERE COLOUR LIVES": its tomato "W" shows at x of about 100, outside the safe area. The
   caption "one stop at a time" repeats the chip of the same words. Props: `kicker: ""` (the running head already names
   the act) and `caption: ""`.
4. **K1_diary (t132.74): the lift crops the title.** The lifted block cuts the "O" of OBSERVATIONS at its left edge.
   lift `box` [380, 300, 840, 720] -> **[330, 300, 900, 720]**, `w` 900 -> **960**, so the scale stays the same.
5. **B2_young (t27.01): the highlight misses part of the phrase.** The first highlight stops at "relating" and leaves
   "to the vision" bare. Its box is also tall enough to run into the "of colours" box below, so the two merge into one
   blob. Add `hl(Y7, "to the vision", r(word("thomas")))`, or re-run snap_highlights.py on Y7, and trim both boxes to
   the line height (no vertical overlap).
6. **O_three_lights (t205.73): the "?" is too small and the spacing is uneven.** The "?" is shrunk to about 60 px by the
   room rule (x 1720 leaves 80 px), about half the size of red/green/blue. The gaps are uneven too: 188 px between red
   and green, 68 px between green and blue. New x: red **265**, green **621**, blue **1113** (y 300, size 120); "?" x
   1720 -> **1525**, which keeps size 140 and leaves a 100 px gap before it.
7. **K2_instruments (t138.29, t141.90): two chips alone on bare desk paper.** The right 60% of the frame is empty, and
   the Gate 1 plan put this shot on the washed 1793 page. Ground DESK -> `{"kind": "blur", "srcId": "SRC-035", "file":
   SRC + D93 + ".jpg", "size": [1575, 2588], "focus": [0.5, 0.75], "blurPx": 30, "brightness": 1.0, "wash": 0.55}`.
   The focus is different from K1's, so the page reads as the same diary moved on. Chips x 260 -> **480** so the stack
   sits on the centre third.
8. **G_list (t87.52, t93.27): the tiles read as placeholders.** Four tiles say "AND MORE", and "1 Da" is forced to caps
   as "1 DA", which is the wrong unit symbol. Set the four AND MORE tags to `""` (plain colour tiles, as planned:
   "only the two said are named"). Change the first tag to **"THE DALTON"**, the spoken words; the "1 Da · A UNIT OF
   ATOMIC MASS" label below already gives the symbol in the right case.

## SHOULD (polish)

9. **L1_made_fresh (t148.06, t153.92): the chips are small.** They render at about 48 px, half the act's chip size,
   because the room rule shrinks them for "inside each person who looks" at x 140. Pass `maxw=1100` to all three L1
   chips() calls (gives about 69 px).
10. **L2_lean (t160.12): "90" wraps onto a line of its own.** The source tag wraps "P. / 90". Set `source` to
    **"NEWTON · OPTICKS · 1704 · P. 90"** (or anything that keeps it on one line).
11. **A2_record (t14.70): two accents compete.** The accent chip "listed simply as" competes with the tomato Collection
    row and value inside the card. Change the chip to `{}` (paper) so the record title is the one focal thing.
12. **B1_sensing (t20.44): the clip shows a cut line.** The 160 px clip takes in the tops of a third, cut line under
    "power,". Clip `box` [40, 250, 1300, 160] -> **[40, 250, 1300, 128]**.

## Continuity, checked and passing
- The A_title plate carries on from act 6; C1 spotlight -> C2 dive; H candle -> I1 page; N1 plate -> N2 screen
  (centre to centre).
- Page variety: clip, card, spotlight, pan, lift, card on washed page, spotlight (6 ways, never the same twice in a row).

## Proposed line for DESIGNER_NOTES
- WCL-E01 act 7 Gate 2, 30 Nov 2026: on any zoomed SwatchRows, place chips above the column header (y <= 96 with size
  <= 80, or measure the bottom edge against the header). Labels follow the zoom formula, both x and y.
