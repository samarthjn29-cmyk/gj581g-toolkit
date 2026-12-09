# WCL-FILM documentary v6 hand-off (9 Dec 2026)

Sam asked for improvements 1, 3, 4, 5, 6, 7, 8 and 10 on the first 5 minutes (0:00-5:13, ending on "Isaac Newton").

All eight are built. An independent reviewer watched v6 before Sam did. Its top-ten problems and most of its smaller ones are fixed. The checker passes all 73 shots. The final mix measures -16.0 LUFS integrated, TP -2.8.

## Files
- Workspace: `/home/claude/cut7/`
  - `WCL_FILM_documentary_first5min_v6.mp4` (1080p)
  - `_720.mp4` (sent to Sam)
  - `_360.mp4` (Drive copy)
  - `doc_cut_meta.json`
  - `REVIEW_v6.md` (the reviewer's report)
- Builders:
  - `episodes_src/WCL-FILM/gate2/doc_cut5.py` (shots 0-31, the sound)
  - `doc_ext5.py` (shots 32-64)
  - `doc_amb6.py` (sound world)
  - `doc_test.py` (devices)
- Run: `cut7/run.sh`. Use `ONLY=i,j` to re-render only those shots; frame-exact splits keep everything else aligned.
- Mix:

  ```
  mix-act-bed.py act.mp4 voice.wav OUT --bed bed_ext.wav --voice-at 0 --lufs -33 \
    --break 110.07:111.02,154.0:154.45,229.2:229.6,259.25:259.68,309.05:309.68 \
    --lift 310.27:6
  ```

## What the review changed
1. **Henry p25 (0:10) gave away the ending.** Only the highlighted line now reads; the rest of the page is blurred and dimmed (`isolate=True`).
2. **A modern love letter (MMXX) at 3:30.** Replaced by Werner's 1821 colour list (greens).
3. **"The Lit & Phil" lower third sat on a London print.** The lower third is gone, and the print is labelled "A LECTURE OF THE PERIOD · SURREY INSTITUTION, LONDON, 1809".
4. **An aristocratic Zoffany family for Quakers.** Replaced by close-ups of the two stocking pairs: drab, then cherry on "a mother".
5. **The street footage was Tokyo, jumped mid-clip, and its wipe missed the red.** It is now London (Mixkit 4263) with red buses and no jump. Dalton-vision wipes are re-spaced: shop wipe dropped, Werner kept, one added on the prism band.
6. **About 2.5 s of black at 2:14.** CUT[31] moved to 136.1. The compare now has a third flower, "Jonathan, by candle", which prints in on his name.
7. **Source tabs sat on page text.** Every page now has a dark top band, and the Lonsdale title page is shown smaller.
8. **Broken cut-outs.**
   - The geranium's flat-cropped petal is rounded and its stem shard removed.
   - The leaf is a clean photo (Unsplash 1591495746097), captioned "A GREEN LEAF".
   - The wax is captioned as "red sealing wax".
9. **4:38-5:00 was slow.**
   - The portrait is shorter, and the jar returns on "asks for his eyes".
   - "Not colour names. Not paint." is now a word card.
   - The suspects shot no longer pushes; only the others dim.
10. **Captions now match the picture.**
    - The eye shot reads "THE CLEAR JELLY", then "HIS GUESS: THE JELLY IS TINTED BLUE".
    - The blue-glass labels fade in with the glass.
    - The stockings start cherry red, then turn drab.
    - The leaf is on screen from the start of its shot.

Smaller fixes:
- Lower thirds sit on a soft dark scrim.
- The AI candle flower stays pink.
- The Quakers detail is reframed.
- Plate numbers are cleaned off the pelargonium plate.
- Plate margins are cropped off the shop and Newton plates.
- Highlights wipe line by line.
- The p28 highlight is now just "Vision of Colours".
- The spectrum ends in violet.
- The blue glass passes less green.
- Dalton's 1793 *Meteorological Observations* title replaces the page about his death.
- Tab wording: "DALTON'S BIOGRAPHY · W. HENRY, 1854" and "DALTON'S FIRST PAPER · MANCHESTER, 1798".
- The jar close-up is captioned in print.

Left as they are:
- The AI friends' merged heads at 2:00.
- Card 12's words differ from the spoken line.
- The geranium motif repeats.

## Next
- Sam's Suno cues (he makes them): build a sampler under his narration, then cut in the picked cues.
- The rest of chapter 1 after 5:13.
- Credits and licence log (add Mixkit 4263 and Unsplash 1591495746097).
