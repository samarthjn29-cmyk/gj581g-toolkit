# Gate 3 picture pass (Designer + Editor), WCL-E01 act 4 v2, mix1

Clip `library/out/WCL-E01_act4_v2_mix1.mp4` (215.7 s). Act file `ep01-act04-v2.json`, generator `rework_act4/rework_act4.py`.
Method: 2 fps contact pass of the whole act (431 frames); 8 frames from -0.3 to +0.9 s around each of the 22 shot joins; frame-accurate steps at 112.0-112.34, 141.0-141.8 and 3.0-3.5; full-size crops of every chip/mark that names a thing (D2 violet/red, I1 blue, I2 peak, L making/sorting, Q riso chips, B highlights, C push target, S1 ground). The approved choices (dark rooms, LOK-033 theme, the RisoPrint ground on Q, the 140 px "It doesn't.") are not flagged.

**Verdict:** close. The peak, the prism split and the energy curve work. Five MUSTs: one half-erased chip rides a slide (the lesson from last time), one key result is up under 1 s, two sets of chips sit on the wrong thing, and one ground has a dark bar down its right edge. Every fix is a coordinate, a time or one ground prop.

## MUST

**M1. 111.85-112.25, I2 -> J slide: half-erased chip rides the transition.** "the other colours too" starts its un-wipe at 112.00. On the cut frame (112.19) and the first slide frame (112.21) only "s too" is left, and that fragment slides off with the room. The rule: no half-erased chip on a frozen-frame transition.
Fix (generator, I2 block): `chips(SI2, 72, [("the other colours too", ...)], until=112.0)` -> **drop `until`** (`until=None`). The chip then rides the slide whole, as the F and Q panel chips do, and stays up 1.4 s instead of 1.2 s. If you want it gone first, use `until=111.80` instead (that leaves only 1.0 s up, so it is the worse option).

**M2. 139.57-140.45, M "white again": the act's result is up 0.88 s before the draft wipe.** This is the same miss as act 4 v1 (EDITOR_NOTES 25 Nov: "a key label or result shown under 1 s before a cut or transition (× 5, WHITE AGAIN …) is a MUST"). The fragment "in" is still there at 140.62.
Fix (M block): `chips(SM, 120, [("white again", ...)], until=140.45)` -> **`until=None`**. The chip holds to the end of the shot and the N draft wipe (dir left) erases it with the room at about 141.0, so it reads for about 1.4 s and has no un-wipe of its own.

**M3. 45.44-51.6, D2: "violet" and "red" are not under the ends they name** (checked at full size, 47.5 s). On this wall the band is white from x 0 to 530 (the incoming beam), violet/blue from about 530 to 650 and red from about 1100 to 1265. "violet" (x 195-520, centre 357) sits under the **white beam**, about 230 px left of the violet. "red" (1250-1465, centre 1357) sits on empty wall, about 170 px right of the red end. Since the voice says "Red at one end, violet at the other", a chip under a white strip reads as wrong.
Fix (D2 block): `("violet", ..., 200, 700, …)` -> **x 420**; `("red", ..., 1250, 700, …)` -> **x 1080**. "everything in between" (520, 870) stays; check that it keeps about 30 px under the violet chip on a still.

**M4. 166.5-171.1, Q: the struck "create colour" chip covers the hole in the shutter, and "light bouncing off things" crosses the shutter post.** At 169.5 (full size), "create colour" spans x 330-765, y 300-385. The riso's hole (the white dot at about 715, 320) and the start of the beam are behind it, so the beam appears to come out of a chip. "light bouncing off things" (140-930 × 420-510) runs over the dark post (x 680-750) and ends about 30 px under the beam. This is the hole the act is named for.
Fix (Q block, the M8-M10 lines): `c.update(text="create colour", x=330, y=300)` -> **x 140, y 410**. `qd["light bouncing off things"].update(x=140, y=420)` -> **y 520**. `qd["create it"].update(x=140, y=540)` -> **y 630**. Ground `"endSec": 6.2` -> **3.8**: the plate is then gone (168.68) before "light bouncing off things" lands at 169.08, and its hold of 3.8 s stays inside the 3-6 s limit. Check on a still at 168.0 that "glass" and "create colour" both end left of x 670.

**M5. 189.6-199.8, S1 Hooke: a dark bar runs down the right edge of the blur ground for the whole shot** (10 s). Measured at 195.0: luminance drops from about 100 to 22 between x 1760 and x 1830 and stays flat-dark to x 1920 at every height. That is the edge of the 1800 px source image, not a vignette, and it reads as an unfinished frame. The ground also sits at L* 48, not in the cream family the brief asked for (brightness 0.92 is not reaching it).
Fix (S1 block, `B[SH]["ground"]`): make the blur cover the full 1920 px width. Scale it up about 1.1x (or set `focus` x to 0.47 if the component crops by focus), and keep blurPx 24. Check the right 150 px on a still at 195 s. Then check that the cream chips keep 4.5:1 against the lighter ground.

## SHOULD

**S1. 120.85-130.8, L "making -> sorting": the act's thesis lands at 64 px, and "sorting" is only about 50 px under the running head** (rule: 60 px). This is the line the TRN-019 prism was chosen for, and ENERGY 2 asks for 90-150 px on the word a turn hangs on.
Fix: the L making/sorting overlay panel (inherited from the locked act). Set `size` 64 -> **100** and both chips' `y` 165 -> **200**. Keep "making" at x 1000 and set "sorting" x 1340 -> **1320** (right edge about 1720; check it is at or under 1800).

**S2. 210.25, T "colour out of the glass" lands on "the", 1.0 s after "colour" (209.29).** Rule: each chip lands on its spoken word.
Fix (T block): `chips(ST, 84, [("colour out of the glass", B[ST]["start"] + ov[0]["atSec"], …)])` -> at **`word("colour", 209.0)`**.

**S3. 85.13-86.4, G "crucial experiment": 1.27 s up, then 0.4 s of nothing before the lens transition.**
Fix: `until=86.4` -> **`until=None`**. The chip then holds to 86.8 and the lens blur takes it, which gives 1.7 s up.

**S4. 97.5-98.75, I1 "second prism": 1.0 s up, and the fragment "prism" is still on screen at 98.63, two frames before the hard cut.**
Fix: set `until=98.5` -> **98.3** so the un-wipe has finished before the cut. Better: carry the chip across the same-scene cut (EDITOR_NOTES 25 Nov: "carries over the chips still being read"). Add `chips(SI2, 72, [("second prism", 98.73, 1180, 760, {})], until=99.9)` with no pop added at 98.73.

**S5. 51.9-55.3, D2: the band's orange-red end shows vertical steps about 30 px wide** (clear at 53.0 at full size, faint at 47.5). This is on screen for 3.4 s with nothing else to look at. STYLE_GUIDE says drawn spectra are smooth gradients. This is pre-existing (locked D2 object).
Fix: set `smooth: true` on D2's band/fan object (as in the PerspectiveGrid fan rule) and re-render D2.

**S6. 185.3-189.4, R: 4.1 s with no change** (the page is static and "Philosophical Transactions" is already up) while the voice says "the journal run by the Royal Society's secretary".
Fix: add `chips(SR, 60, [("the Royal Society", word("royal", 187.0), 900, 900, {})], until=188.9)`. Check that its right edge is at or under 1800.

**S7. 78.96, F "the other way round": the act's first turn lands at 64 px inside a list of seven small chips** in the upper left of an otherwise empty cream frame.
Fix: remove it from F's panel and add `chips("F_common_view", 110, [("the other way round", word("other", 78.5), 560, 900, ACC)])` (check that it clears "Newton" at y 830). Optional: panel size 64 -> 72.

## TASTE (for Sam)

- **T1. 102.5-105.3, I2:** the "if the glass makes the colours" swatch is a tiny rainbow (about 60 px) at the top right, next to the mono label. The set-up for the act's peak could show its "something else" bigger, so that "It doesn't." has something to deny.
- **T2. 212.6-215.7, T end hold: 3.1 s after "it?"** This is unchanged from the locked act. The Editor rule is under 2 s unless act 5 uses the room. Keep it if act 5 opens from it.
- **T3. 28.62, C:** the quote "having darkened my chamber" and the chip "darkens his room" land on the same word and say the same thing twice. You could drop the chip, or keep it and let the quote carry the page.
- **T4. 2.4-9.6, A rail:** the portrait is still small on a lot of cream (Gate 2 NICE, still open). Scaling it 1.4x would help.

## Checked and passing

- **Sweeping lines:** the N draft wipe (140.9-141.4) clears all four edges by 141.41. The A dark band clears the bottom by 3.14. The Q paper band (165.0-165.6), the S1 band (189.6-190.3) and the F band (66.2-66.8) leave no slivers. The L prism split opens cleanly by 120.1.
- **Marks:** the B highlights (Febr. 6., 16 71/72, 1666, "in the beginning of the Year") start and end on their words. The C push disc lands on "small hole". The I1 "blue" chip sits under the board where the blue ray leaves (95.0, full size). The I2 "It doesn't." is clear of the board, the prisms and the ray (105.6). The P strikes land on their words.
- **Exits before transitions:** B, C, D1, D2, E, J, L (making/sorting is gone by 131.3; cut at 131.63), N (145.63), O, P (164.78), R (189.28) and S2 (205.44) all finish before the next transition starts. Whole panel chips riding the F, Q and S1 slides are fine: they are whole, and they slide off the left edge.
- **Accent:** every room tag rule is tomato, and there is no teal anywhere. There is one accent chip per moment.
- **Harmony:** O 146-153 is over the limit (44% loud). The reason: the photo's rainbow is the evidence, and colour is the subject, so the shot's limit is 4. PASS.
- **Hit:** the sub at 104.93 lands on the "It doesn't." slam and the room pop (hit-check PASS). Dark-room cuts in and out (33.1, 44.9, 60.8, 91.3, 112.2, 119.2, 140.7, 205.4) all read, with no flash frames.

## Proposed lines for the notes files

- EDITOR_NOTES: the last chip before a slide or wipe either rides it whole (`until` unset) or finishes its un-wipe at least 0.15 s before the shot ends; check the cut frame and the first frame after it.
- DESIGNER_NOTES: a chip that names one end of a band (violet/red) is centred under that end, measured on the full-size still; a chip under the incoming white beam reads as wrong.
- DESIGNER_NOTES: a blur ground's source must cover 1920 px. Check the right 150 px of the still for a straight dark edge.
