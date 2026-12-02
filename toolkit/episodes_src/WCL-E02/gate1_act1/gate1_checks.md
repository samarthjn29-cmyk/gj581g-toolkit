# WCL-E02 act 1 "The opened eye": Gate 1 checks (2 Dec 2026)

Sheet: Beat_Sheet rows 2-82 (A2:D82, H2:V82 written; E-G left to the template's formulas, which compute Duration, Frames and Pacing_Check = OK on all 81 rows; W2:W82 Registry_Check written last).
Built from: `cut_beats.py` -> `act1_cuts.json`; `beats_act1.py` -> `act1_rows.json`; plan `../director/ep02-act01_plan.md`; audio `../voice/01_fragments_paced160_words.json`.

## 1. Beats
- **81 beats**, 22 shots (A 4, B 3, C 6, D 5, E 3, F 2, G 4, H 3, I 1, J 9, K 2, L 9, M 2, N 2, O 2, P 4, Q 2, R 2, S 4, T 4, U 4, V 4).
- Forced cuts: all 21 shot starts at the plan's exact times (section 4), plus the 14 in-shot changes fixed to words (0.30 s before the word, the plan's own convention; the 90.85 hit exactly; P's "A watch-glass is" at 144.08, 0.10 s before the word, the only layout that keeps 139.86-144.08 inside 2.0-3.5 s).

## 2. Beat lengths
- **All 81 beats are 2.0-3.5 s** (shortest 2.00: E02-A1-12, E02-A1-77; longest 3.46: E02-A1-33). None outside the range.
- The last beat (E02-A1-81, 197.64-200.60, 2.96 s) runs into the music-alone tail.

## 3. Act length
- Beats are contiguous from 0.00 to 200.60 and **sum to 200.60 s** = plan's last shot end 198.10 + the plan's 2.5 s of MUS-016 alone ("if the join allows"; the take itself is 198.1 s, so the tail is music only).

## 4. Registry_Check (register dumped live, Master_Asset_Registry!A1:Y360, 343 assets; manifest rebuilt)
- **VALID 19 / FIX 62.**
- VALID beats: 05-07 (B), 14-18 (D), 22-23 (F), 28-30 (H), 43-44 (L's KineticLine), 54-55 (N), 62-63 (Q).
- Distinct FIX reasons (beats carrying each):
  - `NEW-3 not registered` (52) - VIS-078 options (washes, flaps, roundel, no-jar study, night state, Fig. 1 state)
  - `TEX-005 EngravingHatch over its limit (10 beats per episode)` (50) - the plan already flags this for Sam (raise to match VIS-078)
  - `NEW-1 not registered` (23) - `speck` scene
  - `NEW-2 not registered` (11) - `geranium` scene
  - `NEW-4 not registered` (5) - Hunt 1995 quotation row
  - `SRC-070 Hunt1995_Science_citation over its limit (4 beats per episode)` (4: E02-A1-37..40) - the citation is on screen in D (3 beats) and on J's card (5 beats) = 8 beats; the plan's "3 of its 4 episode beats" counted shots. Sam to raise the limit or the card to shrink.
  - `NEW-5 not registered` (2) - pocket watch
  - `NEW-6 not registered` (2) - Monocle Egg
  - `MOT-009 LineBoil over its limit (16 beats per episode)` (2: E02-A1-68, 69) - A 4 + E 3 + L 7 + S 4 = 18 beats in act 1 alone.
- No ID other than NEW-1..NEW-6 is unregistered or non-Active (VIS-034 CutoutRig is Active in the live register).

## 5. Calm after every peak
- Peak E02-A1-09 (`151 YEARS` lock) -> 10 calm (hold, chip un-wipes). PASS
- Peak E02-A1-38 (SFX-025 hit, LW fill) -> 39-40 calm (slots rise, slot breathes). PASS
- Peak E02-A1-41 (K: colour block + red-ink strike) -> 42 is still action (books topple, one thud), then 43 calm (blank plate, a question). PASS, but note the K pair is two actions back to back.
- Peak E02-A1-65 (egg + strike + drain) -> 66 calm (drained eye, full frame). PASS

## 6. No back-to-back layout clones
- PASS: no two adjacent shots share a component and framing. Consecutive VIS-078 shots are different plates (J speck -> K study -> L geranium; S eye -> T speck/split -> U geranium -> V night study).
- Callback repeats are non-adjacent and intended: K reuses I's framing (J between), M/R bench set-up, N reuses D's portrait placement (M between). NOTE: VIS-004's Best_Use_&_Limit says "Not for: repeating a portrait already shown"; N repeats D's portrait. Director/Sam to confirm.

## 7. Every name, place, date and number spoken has something on screen
- PASS: 1995 (01), London, Cambridge (01), David Hunt (02), John Mollon (03), a millimetre (05), a grain of rice (06), a hundred and fifty years (09: `151 YEARS`; 79: `1844 → 1995`), John Dalton (14), Thomas Young (22), Dalton himself (29: `DALTON · 1798 · P. 31`), Young (31, 41, 72), nineteen ninety-five (44), Dalton's guess (19, 52, 65, 71), Manchester (55, after "after he died"), Joseph Ransome (56), one eye / watch-glasses (58), Henry report (62), two guesses (71), DNA (73).
- GAPS (spoken with no matching text in that shot; not redesigned, for the Director):
  - "Ransome collected the fluids..." (E02-A1-58, P): no Ransome name on screen (`ONE EYE → WATCH-GLASSES` only).
  - "Ransome didn't throw the eyes away" (E02-A1-66, S): no Ransome name on screen (R's `RANSOME, 1844: CLEAR` leaves at 160.59).
  - "Dalton, Young thought..." (E02-A1-24, G): Dalton not named on screen (tag YOUNG'S GUESS; Dalton was named in D and E).
  - "the one Young said was missing" (E02-A1-37, J): Young not on screen (the LW gloss is).
  - "For a long time" / "this week" / "Today": not dates; no text needed.

## Other notes
- Spoken_Line spelling fixed to the script (Mollon, Ransome, millimetre, colour, fibres, speck, watch-glass(es), sky-blue, see-through; numbers as words; the script's quotation marks).
- E02-A1-53: the word list has no "tested" (it ends "he wanted that" at 130.18; next word 130.74). The script line has "tested.", so Spoken_Line carries it. Check by ear whether it is in the take.
- E02-A1-01 Transition_ID is blank: the plan says the act opens on the draw (no transition-in).
- H's quote page P. 31 comes from fact-check E2-35 (Dalton 1798 p. 31); that page is not a registered SRC (SRC-002 is p. 34), and the plan lists no SRC for H, so Source_ID is blank there.
- P's label `A POCKET WATCH · c. [record date]` stays a placeholder until NEW-5's record is chosen.
- The plan's open items for Sam stand: B's rice length needs a claim row; the fact-check must rule on the "…" in NEW-4; J's card on the plate's flap vs VIS-078's "not behind evidence pages".
- The Beat_Sheet dump for the check was built from `act1_rows.json` (same values as written; `beat_sheet_dump.json`), after a live read-back of A1:W82 confirmed the write.
