# Colour-science visuals: Captain Disillusion, Be Smart, Technology Connections (study 2, 9 Dec 2026)

Sam, 9 Dec 2026, picking "Study 2, then chapter 1 (Recommended)" after study 1. Study 2 of the film's two picture studies (`claude/WCL_FILM_STUDY1_CH1_HANDOFF.md`): how science channels show colour (light, cones, mixing, context), so chapters 2-9 of *Where Colour Lives* can show the science as clearly as they tell it.

## How it was studied
- **Films** (none in an earlier study; Howtown *Dog vision* was studied before):

  | Film | Video ID | Length | What it explains |
  |---|---|---|---|
  | Captain Disillusion, *CD / Color* | FTKP0Y9MVus | 7:00 | spectrum, cones, mixing, colour spaces |
  | Be Smart (PBS), *Why Some of the Rainbow is Missing* | gVZwdYZqCUI | 12:12 | spectral lines, Fraunhofer, Bunsen and Kirchhoff |
  | Technology Connections, *Brown; color is weird* | wh4aWZRtTwU | 21:15 | brown as context, colour pickers, colour names |

  Be Smart's "What Color Is A Banana?" (named in the hand-off) did not come up on his channel; *Rainbow* was taken instead, because its history (Fraunhofer's plate, Bunsen and Kirchhoff) sits closest to our film.
- **Capture and analysis** as in study 1 (`styles/LONGDOC_STUDY_2026-12-09.md`): built-in browser, muted, frames every 2-4 s, 0.25 s differences in an opening and a middle window, `longdoc_analyse.py` with the strict cut count. Captures and sheets are on Drive: `Decked out Data\studies\captures\2026-12-09_colsci\`. Nothing of theirs is used in our videos.

## Measured

| | Captain Disillusion | Be Smart | Technology Connections |
|---|---|---|---|
| Mean shot, opening / middle | 3.6 / 3.8 s | 4.9 / 4.4 s | 4.0 / 6.4 s |
| Share of window time in shots of 10 s+ | 0% / 40% | 24% / 27% | 23% / 64% |
| Longest shot measured | 17 s | 14 s | 19 s (whole sequences held far longer: see 4) |

Science passages hold longer than story passages in all three, at about a quarter of the time or more. That matches D14 (25-40% in our science chapters), so the band stays as adopted.

## Patterns (with times)
1. **The instrument is built in front of you, one part per sentence.** Captain Disillusion draws the three cone sensitivity curves one at a time (1:11-1:17), then moves a probe along the wavelength axis that reads all three into one colour dot (1:19). The spectrum bar zooms from the full electromagnetic range into the visible band inside a frame (0:33-0:41). The 3D cone space folds down to the chromaticity triangle and then the CIE diagram (1:55-2:31).
2. **Cones as three named figures.** The three cones stand side by side, colour comes in, and each is labelled L, M, S in its own colour (0:49-0:59). Our cone inks (L, M, S with a letter on every cone) already do this; the curves-plus-probe step is the part we don't have.
3. **Mixing shown on a real card, with a track underneath.** Two coloured lights fall on a white card in the studio while a spectrum track with a slider runs along the bottom of the frame: red plus green reads as yellow, and moving the slider changes the mix (Captain Disillusion 1:27-1:53). Technology Connections does the same with real RGB LEDs stepping through hues (3:53-4:17).
4. **The viewer's own screen as the instrument, held long.** Technology Connections puts one orange square on black, then turns only the background white, and the square reads brown: "The square's color does not change at all. Only the background is changing." (8:01-9:09, about 70 s on one square). He also holds a colour-picker screen for about 2 minutes (5:25-7:29), moving one control at a time.
5. **Real source, then its spectrum.** Be Smart cuts from a real light (a bulb, a street lamp, a neon sign) straight to its spectrum (7:31-7:46), and shows spectral lines through a round eyepiece mask, naming one element at a time (1:37-2:04).
6. **Period evidence for the history.** Be Smart moves along Fraunhofer's own engraved plate with its dark lines (0:22-0:34), shows a period engraving of the spectroscope (1:19-1:34), and an engraved portrait pair with names (0:55-0:58). Captain Disillusion sets Newton's engraved portrait beside the host (3:13-3:53), then a timeline of names (1704, 1855, present: 3:55-4:07).
7. **The demonstration object comes back at the end.** Be Smart closes with the host raising the cardboard spectroscope he built to his eye (11:58).

## One line per film
- **Captain Disillusion, *CD / Color*:** the fastest and most diagrammatic; every idea gets a built diagram (curves, probe, triangle) and one real demonstration (two lights on a card).
- **Be Smart, *Rainbow*:** history told through period plates and engravings, with real light sources cut to their spectra and an eyepiece view for what the instrument sees.
- **Technology Connections, *Brown*:** few, long, held demonstrations on real objects and the viewer's own screen; the context square is the strongest single demonstration in the three.

## What this means for us (options for Sam; none is a rule until he picks it)
Each in the meta-rule form: the channels do X (measured), we do X within band Y, checked by Z. All are picture only, no re-records.

- **A. A probe on the curves (05_three).** Captain Disillusion draws three curves one at a time, then a probe reads them into one colour dot (1:11-1:21). *We do:* in the three-numbers chapter, one riso diagram of the L, M, S curves (cone inks, lettered), drawn in spoken order, then a probe that prints the mixed colour as a dot; one held build of 15-30 s (D14, D2c). *Checked by:* `lino-doc-check.py` (D2c, D13 caption) and the harmony check (cone inks only).
- **B. Two lights on one card (05_three, metamers).** Captain Disillusion 1:27-1:53; Technology Connections' LEDs 3:53-4:17. *We do:* a reconstruction of two coloured lights on a cream card, pink + aqua + yellow drums only, the mix printing where they overlap, with a spectrum strip and marker along the bottom; at most one in the film. *Checked by:* the riso drum rule (H2, "Diagrams stay riso prints") and D13.
- **C. The viewer's screen as the test (07b_land_dress).** Technology Connections' held square (8:01-9:09). *We do:* one held test of 20-40 s in the brain chapter: one patch, only its surround changes, with a caption saying the patch has not changed; the patch's printed value is stated in the meta and checked unchanged frame to frame. *Checked by:* a new check that samples the patch's pixels on every frame (FAIL on any change), plus the fact-check gate for the wording.
- **D. Real light, then its spectrum (03_window, 04_signals).** Be Smart 7:31-7:46. *We do:* a free footage clip of a real source (a candle, daylight through a window), then a hard cut to that source's band as a riso print, at most 2 pairs a chapter. *Checked by:* the footage licence rule (Mixkit free licence) and D11 (scale changes on same-type cuts).
- **E. An eyepiece view for what an instrument sees (Newton, Young).** Be Smart 1:37-2:04. *We do:* a round mask on the night ink for a period instrument's view (the prism, Young's slits), at most 1 a chapter, captioned. *Checked by:* D13 and a count in the meta.
- **Already ours:** period plates walked by the camera (Be Smart 0:22-0:34) is our document + push; the returning demonstration object (Be Smart 11:58) is D15's through-line.
- **Not open to us:** all three lean on a host on camera; we have none, so the demonstration itself carries the shot (TC 8:01-9:09 works without him).

**My recommendation:** A and C first (they carry the two hardest ideas: three numbers, and colour made by the brain), then B, D and E as each chapter needs them.

## Limits
- One film per channel; two windows of 0.25 s data each, frames every 2-4 s over the whole runtime.
- The ends of Technology Connections (after 12:45) were read only from the 4 s frames.

## Sources
- Captain Disillusion, *CD / Color*: https://www.youtube.com/watch?v=FTKP0Y9MVus
- Be Smart, *Why Some of the Rainbow is Missing*: https://www.youtube.com/watch?v=gVZwdYZqCUI
- Technology Connections, *Brown; color is weird*: https://www.youtube.com/watch?v=wh4aWZRtTwU
- Study 1: `styles/LONGDOC_STUDY_2026-12-09.md`; earlier: `styles/MECHANISM_EXPLAINERS_STUDY_2026-12-01.md`, `styles/EXPLAINING_SCIENCE_SIX_CHANNELS_2026-12-03.md`
