# PICTURE pass, WCL-E01 act 6 v1 (Gate 3)

Clip: out/WCL-E01_act6_final_1080p.mp4. 69 stills plus 1:1 crops. **Not ready for Sam: 6 MUSTs, and FIX 3 and FIX 6 do not hold.**

FIX status:
- Held: 2, 4, 5, 7 (brackets on the pupil, within about 5 px) and 8.
- Weak: 1 (M5) and 9 (S7).
- Not held: 3 (M1), and 6 in N (M2). FIX 6 holds in E2, F, G and I1.

'Make your guess.' holds still from 104.7 to 106.6 (only grain moves). The last frame is clean.

## MUST

**M1 C2 31.0-37.29 and D 37.29-38.46 (FIX 3).** The 1837 account reads through the cover at 33.5 and 37.6 ("I found him pale, speechless, and paralyzed").
- Fix: set the `covers` (C2 [30,1508,1330,1296] p1, D [30,1508,1330,840]) to opacity ≥0.95 in the page's paper tone, or add a 12 px blur under them, from frame 0.

**M2 N 128.71-145.19 (FIX 6).** The p.202 cover [255,262,1350,246] is a white box, and Bally's lines read through it at 129.6 and at the left edge at 140.0 ("Mr. Bally adopted this as the true explanation ... 'phrenology,'").
- Fix: same as M1, in the paper tone, not white. Check at 1:1 at 128.9, 129.6 and 140.0.

**M3 G 83.82-84.48.** 'No blue.' (the first punch) is up 0.66 s before the lens settle.
- Fix: move the G/I1 cut from 84.93 to 85.45 ('Then' is at 85.58), and shift I1's cues by -0.52.
- Set the chip's `untilSec` 9.85 → 10.40. It is then up 1.21 s, and its exit ends 0.17 s before the cut.

**M4 F2 69.73-74.63 and K 127.66-128.71.** 'VITREOUS HUMOUR' sits on the optic-nerve stub (x 1500-1800, y 545), and the stub's outline cuts through 'HUMOUR'. 'CLEAR' sits on the outer shell (about 1550,550). Both point at the nerve, not the jelly (EDITOR 13, FC 47).
- Fix: anchor both on the cut face of the back half (about 1260,530; the face spans x 1170-1350).
- Put the text at (1260,900) with a leader to (1260,700).

**M5 A 6.94-9.23 (FIX 1).** '1844' lands on the plan under a 0.8 veil, and 'STREET' and 'St Peter's Church' still read at 7.8.
- Fix: veil opacity 0.8 → 1.0 (atSec 4.34).
- Optional: add FC #2's `MANCHESTER · 31 OCT 1794` from 0 to 2.6.

**M6 Chips up under 1 s before a cut** (act seconds):
- B 'his eyes' (0.6 s): move the B/C1 cut 21.47 → 21.80 and shift C1's cues by -0.33. Set the pair's untilSec to 11.97.
- C1 'his weather diary' (0.6 s): land it on 'his' (atSec 3.93) and set untilSec to 4.95.
- E1 'the eyes, where they are' (0.65 s): move the cut 49.86 → 50.10 and shift E2's cues by -0.24. Set untilSec to 5.31.
- I2 'just as it always did' (0.94 s): land it on 'just' (atSec 28.09).
- P 'as he asked' (0.8 s): move the P/Q cut 176.23 → 176.60 and shift Q's cues and the end of the running head by -0.37 / to 176.60. Set untilSec to 13.53.

## SHOULD

- **S1 I2:** "was as great as ever" is whole for only 1.42 s. Set untilSec 21.93 → 22.65 (act 113.84).
- **S2 Motion blur steps:** about 8 ghost copies show at 121.47 (slide into K) and on the edge of the push disc at 91.4. Raise the blur samples to 24-32.
- **S3 D:** the SRC-007 sticker's `untilSec` 43.85 is read relative to the shot, so it rides the page turn. Set it to 6.56.
- **S4 E2:** the clip's bottom edge (y 1056) cuts the next line in half. Set the box height 552 → 530.
- **S5 Small chips:** 37-43 px ('lenses yellow as they get older', 'before a doctor can get there', 'the clear liquid at the front', 'the part' / 'that does the sensing'). Split them into stacked pairs at 60 px or more, with the right edge at 1800 or less.
- **S6 N 136.02-145.19:** the conclusion runs 9.2 s with no chip. Add 'sensorial or perceptive' (accent, 139.20-141.20) and 'the eye itself' (143.68-144.79).
- **S7 O (FIX 9):** the '?' floats about 75 px past the end of the nerve stub (1695,645), and the nerve stops inside the card. Extend the nerve to x 1740 and seat the '?' on it at about (1600,615).
- **S8 P:** the screenprint plate (sheep, walker, zigzag sky) is crisp behind the funeral lines. Soften it 0.45 (STYLE "Page variety" 5).

## Shots

- **A0_title:** PASS.
- **A_manchester:** M5.
- **B_famous:** M6. Orphan accent rule over the empty quote column (taste).
- **C1_evening:** M6.
- **C2_last_line:** M1. p.198 clipped at the left edge (taste).
- **D_ransome:** M1, S3. The p.25 strip is clean (FIX 4).
- **E1_next_day:** M6. FIX 5 held.
- **E2_in_situ:** S4. The clip starts below Bally's lines.
- **F_pellucid:** PASS.
- **F2_jelly:** M4. The dive is clean, and the blue clears on 'colourless'.
- **G_lens:** M3. The L* 29 dip is deliberate (iris in, lens out).
- **I1_second_eye:** PASS.
- **I2_window:** M6, S1, S2. There are 4 colour families at 105-106, which is allowed on a colour subject.
- **K_wrong:** M4, S2.
- **N_brewster_book:** M2, S6.
- **O_window:** S7.
- **P_funeral:** M6, S8.
- **Q_waits:** PASS.

Proposed EDITOR_NOTES line: check each `covers` veil at 1:1 on a sharp frame of every push, not only on the 0.35 s still.
