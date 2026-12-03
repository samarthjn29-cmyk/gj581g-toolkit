# WCL-E02 act 2 "The shelf that waits": Gate 1 checks (3 Dec 2026)

**Sheet:** Beat_Sheet rows 83-160.
- A83:D160 and H83:V160 are written.
- E-G are left to the template's per-row formulas (Duration, Frames, Pacing_Check).
- W83:W160 (Registry_Check) is written last.

**Built from:**
- `cut_beats.py` → `act2_cuts.json` (and `act2_words_trimmed.json`).
- `beats_act2.py` → `act2_rows.json`.
- `lines_timed.py` → `act2_lines_timed.md`.

**Audio:**
- Sam's trimmed take `library/public/episodes/wcl-e02/02_shelf.mp3` is 200.281 s (ffprobe).
- Word times come from `../voice/02_shelf_words.json`, which is the untrimmed take: words before 7.45 s were dropped and 7.45 s was taken off every other word. 517 words. The last word ends at 200.13 s.

## 1. Beats
- **78 beats in 28 shots:** A 3, B 2, C 2, D 1, E 2, F 6, G 2, H 3, I 3, J 2, K 2, L 4, M 4, N 4, O 2, P 2, Q 3, R 3, S 3, T 2, U 5, V 3, W 2, X 3, Y 3, Z 2, ZA 3, ZB 2.
- **Forced cuts:** each shot starts in the middle of the pause before its first word.
- **Two cuts were nudged, both still inside their pause:**
  - E at 21.13, 0.07 s early.
  - K at 62.95, 0.17 s late.
  - Without these, 21.13-25.56 and 58.51-62.95 cannot split into 2.0-3.5 s beats.
- **Three shot starts were moved to the nearest sentence for the same reason:**
  - H starts at "And Wilson's warning".
  - X starts at "He noted".
  - Y starts at "Young's big idea".

## 2. Beat lengths
- **All 78 beats are between 2.0 and 3.5 s.**
  - Shortest: 2.01 s (E02-A2-18, E02-A2-67).
  - Longest: 3.50 s (E02-A2-37, E02-A2-49).
- None is outside the range. The sheet's Pacing_Check should read OK on every row.

## 3. Act length
- Beats run with no gaps from 0.00 to 200.28 s and **sum to 200.28 s**, the voice length.
- There is no music-only tail: act 3 opens on this act's last frame (ZB).

## 4. Registry_Check
**Method:**
- `node scripts/beatsheet-check.mjs gate1_act2/beat_sheet_dump.json --runtime 1320`.
- The dump holds the sheet's act 1 rows (same as `gate1_act1/act1_rows.json`) plus these act 2 rows.
- The manifest is `src/registry/registry.json`, built from the 2 Dec dump. I re-read the live register rows 340-371: nothing was added after SRC-087, so new IDs start at SRC-088.
- NEW-n results are rewritten as "NEW-n (SRC-0xx) Planned (build at Gate 2)".

**Act 2 result: VALID 18 / FIX 60.**
- **Every FIX is a new source (NEW-1..NEW-15) waiting for Sam's approval and registration.** No beat fails on an Active asset's limit.
- After registration, all 78 rows should read VALID. Re-run the check then.
- **To get there, the plan was changed so nothing exceeds its limit:**
  - SFX-016 and SFX-018 are not used.
  - SFX-017 is used twice (F, L).
  - SRC-006 is used 3 beats (6 a cap, with act 1's 3).
  - SRC-047 is used 2 of 3.
  - SRC-069 is used 3 of 4.
  - SRC-087 is used 2 (4 with act 1).
  - VIS-062 is used 5 of 5.
  - VIS-006 is used 5 of 6.
  - VIS-008 is used 4 (7 of 9 with act 1).
  - VIS-016 reaches 30 of 30 counted against act 1 as built. Act 2 adds 16 beats: C 2, I 3, M 4, R 3, W 2, ZB 2.

**Sheet vs build:** the sheet's act 1 rows are still the Gate 1 v1 rows, not act 1 as built (`gate2_act1/make_act1.py` v5). Counted against act 1 as built (`src/episodes/ep02-act01.json`), four sources go over their caps.

| Source | Act 1 as built | Act 2 | Cap | Where in act 2 |
|---|---|---|---|---|
| SRC-076 Hooper 1803 plate | 14 | +1 | 14 | Bridge beat A-01 only |
| SRC-082 lab robot | 8 | +1 | 3 | Bridge beat A-01 only |
| SRC-068 Young p. 315 | 5 | +3 | 6 | X, the only page with the anatomists line |
| SRC-077 | 6 | 0 | 6 | Taken out of B; a 7th beat would be a raise |

- **Decision for Sam:** raise SRC-076 to 15, SRC-082 to 9 and SRC-068 to 8, or refresh the act 1 rows in the sheet from the v5 build and re-check.

## 5. Calm after every peak
- **Peak 32** (comic: "in fear of the top", a red-pen underline) → **33** calm. A near-black block wipe, nothing on screen. PASS.
- **Peak 36** (grave: `9 KILLED`, no hit, music near silent) → **37** calm. A portrait badge settles. PASS.
- **Peak 76** (the turn: a red-pen line to the struck label, SFX-005 in the pause after "wrong", the badge pops) → **77** calm. A screen macro holds. PASS.
- There are no other high-energy beats. MUS-010, MUS-015 and SFX-025 are not used in this act.

## 6. No back-to-back layout clones
- No two adjacent shots share a component and its framing. The component order is: A ObjectEntrance → B EvidenceChain → C photo card → D UI card → E collage → F page → G swatch rows → H desk objects → I photo card + inset → J split → K badges → L quote panel → M photo card → N list on blur → O desk objects → P article panel → Q collage → R footage → S rail → T citation panel → U cards → V rail + question → W portrait card → X page → Y page → Z split → ZA badge + list → ZB screen macro.
- **X → Y** are two PageStage shots in a row. They are different works (Young 1807 p. 315, Young 1802 p. 21) in different modes (lift, then spotlight), joined by torn paper (TRN-026). VIS-072's own rule ("a run of page shots never repeats one layout") is met. Director to confirm.
- **Non-adjacent callbacks, all intended:**
  - M → N use the same wreck blur. N is the scene continuing, a cut in scene.
  - E / Q collage.
  - S / V rail.
  - D / Z museum record.

## 7. Pace (calm version)
- **A change on every beat:** every row names its in-shot change on a word.
- **A new layout every 2-4 beats:** 23 of 28 shots are 1-4 beats.
- **Long held layouts:**
  - F is 6 beats, 13.4 s. The page is held at least 4 s before the lit phrase, and the spotlight moves to the subtitle at beat 14.
  - U is 5 beats, 12.3 s: cards building.
  - Both are held-layout builds (PolyMatter C), each changing on every beat.

## 8. Ground and look checks
- **Blur grounds (LOK-028):** 5 (C, I, M, N, W), the cap. Never 3 in a row; only M-N are adjacent.
- **Read pages:** 3 (F Wilson title, X Young 1807, Y Young 1802), the cap. H's letter page and O's Holmgren title are objects, not read.
- **Drawn share:** about 6% (about 12 s), under 15%.
  - G lamps: 4.35 s.
  - I simulation inset: about 6.5 s.
  - Y thin drawing on the page: under 1 s to draw.
  - Every drawn element is tagged ILLUSTRATION or SIMULATION.
- **Present-day footage share:** 14.3 s, 7% (R 8.97 s + ZB 5.33 s), under 30%.
- **Themes:**
  - Forest (modern: A, D, P, R, T, U, V, Z, ZB): 59.9 s, 30%.
  - Rose Clay (1855-1875 and the period pages): 70%.
  - Each switch goes through a designed transition.
- **Transitions:** 24 designed scene changes plus 3 cuts inside a scene (L, N, U); A opens on act 1's last frame. Limits:
  - TRN-015 used 3 times (F, W, ZA), never two in a row.
  - TRN-017 used 3 times (C, I, R), at most 1 in 4.
  - TRN-011 used 4 times, never two in a row.
  - TRN-012 used 2 times, the per-act cap.
  - TRN-007 used 4 times.
  - TRN-026 used 2 times, the per-act cap.
  - Used once each: TRN-002, TRN-006, TRN-009, TRN-021, TRN-024, TRN-027 (act 1 used 1 of the episode's 3).
- **No on-screen credits.** Wellcome, Commons and Mixkit are credited in the description only.
- **The Monocle Egg is not used.**

## 9. Every name, place, date and number spoken has something on screen
PASS:
- Manchester (B, D, S)
- Dalton Hall (B)
- the science society (B)
- wartime air raids (C)
- Science Museum Group (D)
- Edinburgh, 1855 (F)
- George Wilson (F)
- the subtitle (F)
- James Clerk Maxwell (H)
- the top (I)
- P. G. Tait (K)
- Sweden, November, Lagerlunda (M)
- nine (M)
- Frithiof Holmgren (N)
- the driver, his oiler (N)
- railway staff, wool (O)
- the later look (P)
- red light (R)
- 1986, Jeremy Nathans (T)
- long-wave, middle-wave, red, green, X chromosome, three (U)
- Thomas Young (W)
- anatomists (X)
- three kinds (Y)
- Dalton's fragments (Z)

"A few years later" (K) shows `1859`. "Today" (D) shows the record.

## 10. Script pictures not followed (honesty)
- **a2-01 / a2-22, "drawn shelf":** no source shows a shelf (FC2 a1-33). The shelf is never drawn. The fragments are carried by real cards, a rail and the museum record.
- **a2-03, "searchlights (ILLUSTRATION)":** replaced by a real photograph of a Manchester raid (pending Sam's licence call). Fallback: a drawn ILLUSTRATION.
- **a2-13/14, "the letter's lines appear in handwriting":** not drawn, because it would fake a document. The quote is typed, with the source line and `QUOTED`.
- **a2-18, "two figure outlines, faceless":** replaced by a list (a PolyMatter held build). No invented figures.
- **a2-25, "a cyanotype chromosome":** replaced by clean type cards (modern look for 1986). No drawn chromosome.
