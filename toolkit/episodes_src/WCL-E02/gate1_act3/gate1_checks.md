# WCL-E02 act 3 "Three numbers": Gate 1 checks (6 Dec 2026)

**Sheet:** Beat_Sheet rows 160-238 (79 beats).
- A160:D238 and H160:V238 are written; E-G are the template's per-row formulas.
- W160:W238 (Registry_Check) is written from `beatsheet-check.mjs`.

**Built from:** `cut_beats.py` -> `act3_cuts.json`; `beats_act3.py` -> `act3_rows.json`; `lines_timed.py` -> `act3_lines_timed.md`.

**Audio:** Sam's take `03_numbers` is 204.12 s. Word times come from `../voice/03_numbers_words.json`.

## 1. Beats and pacing
- **79 beats in 22 shots:** A 3, B 4, D 2, E 1, F 4, G 3, H 3, I 2, J 1, K 6, L 2, M 4, N 3, O 2, P 3, Q 8, S 7, T 3, U 5, V 5, W 6, X 2.
- **All 79 beats are between 2.0 and 3.5 s** (shortest 2.01 s at A3-12 and A3-32, longest 3.48 s at A3-10).
- **No gaps:** beats run 0.00 to 204.12 s and **sum to 204.12 s**, the voice length.
- Each shot starts in the pause before its first word (cue times checked inside their beats).

## 2. Registry_Check
**Method:** `node scripts/registry-build.mjs` on a fresh dump of `Master_Asset_Registry!A1:Y`, then `node scripts/beatsheet-check.mjs gate1_act3/beat_sheet_dump.json --runtime 1320`, then the column written with `update_values`.

**Result (whole sheet, 237 beats): VALID 216 / FIX 21. Every FIX in act 3 is a not-yet-approved new asset:**
- SRC-131..134 (Werner plates), SRC-135 (Young p. 440), SRC-136 (Plate XXIX), SRC-137 (Maxwell Plate I), SRC-139 (Sabesan Fig. 2), SRC-140 (Noto emoji): **Spec Ready**, go Active with Drive copies on Sam's approval.
- SRC-141..143 (the three screen recordings): **not registered**, proposed; recorded at Gate 2.
- **Two limit overruns, both on Spec Ready assets, to be settled by the register's own limit:** SRC-136 uses 5 beats (limit 4) and SRC-140 uses 4 beats (limit 3). Proposed caps 5 and 4 (decision for Sam), or I drop one beat from each.
- After approval and registration the act should read VALID on every row; I re-run the check then.

**Limits kept on Active assets** (counted with acts 1-2 by the checker): VIS-020 7 beats; VIS-017 14; VIS-008 2; TXT-011 10 (first beat of each dated or named shot); SFX-005 4 (beats 29, 54, 58, 77); SRC-017 5 of 9; SRC-100 3.

**Per-act limits the checker does not read** (I counted them by hand from the register text):
- **SRC-108 (Royal Institution print): max 2 beats an act.** First planned on 3 beats; now beats 15-16 only, beat 17 is a plain Rose Clay field. The register says the plate shows the library room, so the print is a ground with the label `THE ROYAL INSTITUTION · LONDON · 1809`, never "Young's lecture room".
- **VIS-060 (sticker cutout): max 12 beats an act, real photos and portraits only.** 12 used: Young's portrait (1-3), the emoji stickers (4, 5, 7, 67, 70) and Dalton's card (72, 74-76). **The emoji are not photos**, so B and V stretch the rule: decision for Sam (allow emoji stickers, or I build a PhoneScreenLayout component).
- **TXT-025 (quote chip): max 3 an act, verbatim quotes only.** 2 used (beats 30-31, `yellow, consisting of red and green`). The plate-data captions are source tags, not quote chips.
- **TXT-024 (keyword chip): the register says max 8 an act and 1 per 15 s.** Act 3 lists it on 45 beats (acts 1 and 2 were approved at 36 and 33). I removed it from the 18 beats that show no chip. **Decision for Sam: raise TXT-024 to the per-act level acts 1-2 were approved at, or I cut chips.**
- LOK-028 (blur) 3 shots of 5 (A, G, W); VIS-074 1 of 1; VIS-075 3 beats of 2 per act is one shot held 6 s (P, 103.85-110.52 = 6.7 s; the register counts the callout, once); TRN-022 1 of 2; TRN-030 3 of 3; LOK-027 desk on 13 beats (about 17% of the act, at most 2 shots in a row).

## 3. Calm after every peak
- **Peak 29** (`YELLOW` struck, SFX-005 thump after "yellow") -> **30** calm: a hard cut to Young's page. PASS.
- **Peak 52-58** (S, the whole trick, held 16.4 s, one input swapped, the frame never moves) -> **59** calm: a hard cut to Young's plate (T). PASS.
- **Peak 72** (the turn back to Dalton, FocusMatchCut) -> **73-77** calm builds; **78-79** the speck holds with no text. PASS.
- MUS-010, MUS-015 and SFX-025 are not used. Frenzy beats: none. White flash: none. Rhythmic burst: none.

## 4. No back-to-back layout clones
- Component order: A card + chip -> B phone layout of stickers -> D recording/PageStage -> E 2x2 plates -> F ScaleField (drawn) -> G print card -> H PageStage plate -> I KineticLine + swatches -> J full-frame swatch -> K footage -> L PageStage page -> M SplitComparisonCard -> N PageStage plate -> O eye diagram -> P recording + cards -> Q ConeTrio / Strip / Curves -> S MechanismStage -> T PageStage plate -> U cream swatch squares -> V phone layout -> W portrait card -> X speck plate.
- **I -> J:** both are swatch fields on the same ground; I has three small swatches with a line, J one square filling the frame. Different framing and count. Director to confirm.
- **L and N** are page shots with an M between. **T** follows S's graphite with a paper desk: the ground changes.

## 5. Shares and bands
| Measure | Act 3 | Band / rule |
|---|---|---|
| Real sources (plates, pages, figures, recordings of real pages, print, mezzotint) | H, D, E, G, L, N, P, T, W, X, A | first |
| Drawn share | **15.5%** (F 10.2 s + S 16.4 s + O 5.0 s of 204.12 s) | at most about 15%; **0.5 point over**, see decisions |
| Generic stock | **7.3%** (K only, 15.0 s) | at most 20%, never under a caption; K carries chips only on the real pixels |
| Modern footage | 7.3% | 11-41% is the measured band for footage-led acts; this act is page-led, so it sits under; no flag |
| Grounds | graphite, Rose Clay desk, Forest, cream, footage, the speck | 4+ grounds; colour fields at most 19% of the act (U cream 14.1 s = 6.9%) |
| Held grounds | S 16.4 s graphite; Q 21.8 s graphite (builds every 2-3 s) | at least one 10-25 s hold |
| Dissolves (TRN-030) | **3** (A, D, P) | 1-3, 0.8-2.2 s, change of world only |
| Designed joins | **2** (K MacroDive at 63.36; W FocusMatchCut at 184.15) | at most 1 per 30 s, turns only |
| Kinds of join | **4** (hard cut, dissolve, MacroDive, FocusMatchCut) | at most 4 |
| Hard cuts | 73 of 78 joins (94%): 3 dissolves, 2 designed | at least 75% (`motion-check.py` runs on the plan JSON at Gate 2) |

- **Joins changed during the checks:** H, L, N and T were first planned as SlideAcross / FocusMatchCut. That was 6 designed joins and 5 kinds, over the band (designed joins only on act turns, at most 4 kinds). They are now hard cuts with the page sound SFX-006; the dive (K) and the turn (W) are kept and marked `"turn": true` at Gate 2.
- **Callbacks declared:** L (of H, the same page, the end of the same sentence), V (of B, the yellow the viewer was told to keep), X (of act 1 G_blue, the speck). A uses SRC-100 as a callback of act 2 W / ZA (the same man, a new problem) and SRC-087 as the join frame; both are noted in the rows and declared in the JSON at Gate 2. No stock repeats.
- **Colour plan (dark / mid / light):** dark: E, F, O, Q, S, X (graphite); mid: A, G, H, L, N, T, W (Rose Clay), B, I, J, M, V (Forest); light: D (paper desk), U (cream). Accents: the swatch yellow, the cone red / green / blue, the rose red-pen. No more than three shots in a row in one family.

## 6. Open points that need Sam or Gate 2
1. SRC-017 must really show R, G and B dots with no yellow dots; Mixkit licence and 1080p to be re-checked.
2. The two yellows in M are both screen-made; the narration carries "to a typical eye".
3. 1802 "red, yellow and blue" is typed swatch chips only (SRC-006 is used up); source line or a raise.
4. MUS-022 (180 s) is extended to 204.12 s; the act ends on the take end with no music-alone tail.
5. Act 4's first frame must equal this act's last frame (the speck plate in LOK-009).
6. The U footnote plant (grey square on two surrounds, after-image) is a simulation on a screen.

## 7. Fact-check 2 (independent agent)
92 items: 79 PASS, 7 FIX applied, 5 CHECK kept with conditions, 1 WRONG fixed (the print is the library, not a lecture room). Rows changed: 175, 178, 185, 189, 193, 211, 213, 215-217, 226, 228, 233, 238 (notes and "speck" captions only; no asset ID changed, so Registry_Check stays 216 VALID / 21 FIX, FIX only on new or Spec Ready assets). Report: `gate1_act3_onscreen_factcheck.md`.
