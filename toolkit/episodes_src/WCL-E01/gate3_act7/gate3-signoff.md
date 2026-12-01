# WCL-E01 act 7: Gate 3 sign-off (1 Dec 2026)

**v3 (after Sam's v2 notes, 1 Dec 2026: "This carousel feels redundant ... The colors also feel very dim"; "In some places it felt like the pauses were a little too long."; picks "Replace with a real list (Recommended)", "Tighter, about 160 wpm (Recommended)"):** WCL-E01_act7_v3_final_720p/_1080p.mp4, 219.15 s, -16.04 LUFS, TP -1.84; NAR-007 now 07_left_paced_160wpm_even (sentence gaps 0.95 s); all act times warped onto it (gate1_act7/warp160.py: beat sheet C:D, generator word() lookups, cue sheet); G_list a KeywordPanel list on the AbstractBrushPlate 'rise' plate (VIS-064, needs its limit raised 10 -> 15). Stillness 1.6 s, hit PASS. The v2 notes below still describe the picture fixes.


Clip: out/WCL-E01_act7_v2_final_1080p.mp4 (1920x1080, 30 fps, 234.17 s) + 720p copy; on G: projects\WCL_E01\clips. Captions WCL-E01_act7_en.srt (93 cues, from Sam's word times; Ransome, Kendal, daltonisme/daltonismo, colour spelled to the script). Act file src/episodes/ep01-act07.json from gate2_act7/make_act7.py (Gate 2 approved by Sam 1 Dec: "Approve", look sheet v4).

## Sound
- Music in places (gate3_act7/make_cues.py): MUS-016 story 0-47 (alone over the title), MUS-018 the 1995 answer 46.2-65.4 (dips under "A hundred and fifty-one years" and "the eye gave an answer"), MUS-016 65.1-104.4 (the name, the list, Kendal), MUS-017 near-silent 104-180.4 (quiet under "is your red my red?"), MUS-018 the screen cliffhanger 180.1-208 (dips under "Red, green, and blue." and the question), MUS-016 reprise 207.75-234.16, alone after "live well.". No riser or sub (SFX-025 at cap); SFX-005 thump on Young's red cone going dark.
- Mix -16.03 LUFS, TP -1.86 (bed --lufs -33.70).
- Phone: 3 of 562 words flagged, all recogniser misses on the same tokens before and after a dip under them ('151' spoken as words; the French and Spanish words).

## Checks
Stillness: longest gap 1.9 s. Hit-check: PASS. Harmony: K2, P1 sky/grass and the I1 geranium / N2 sub-pixels over (footage; I1 and N2 colour is the evidence). Colour: jumps by design (footage between cream shots). Sound-pass: every shot has its sound.

## Picture agent (Designer+Editor, PICTURE_act7_v1.md)
9 MUST, all fixed in make_act7.py: E2/K2/C/P1 chips that resolved to another shot's word (word() lookups); O colour chips moved to their wavelengths (blue 295, green 660, red 1285, ? 1620); N2 playbackRate 0.6 -> 0.4 (red stays on screen); M the five stops named as chips on their words; G chip off the DALTONISM card, '1 Da' label leaves; short chips stacked or riding the transition (B1, B2, H, I2, K1, P2). SHOULD applied: A2 rows build on "Remains", B1 outlines leave on "sensing", G centre label dropped, C cones start on "few", L2 chip stacked, bigger I1/E1/N1/P1 chips, N2 'blue' rides. Not done: J line break (KineticLine has no break), K2/P1 grading, L1->L2 defocus.
Guards: chips() asserts each chip time and until lie in its shot and at most one accent per panel (LESSONS, EDITOR_NOTES). Full re-render (two halves).
