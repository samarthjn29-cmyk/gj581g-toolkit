# WCL-FILM chapter 4 (Signals), v3 rebuild: handoff (11 Dec 2026)

**Start a new session with:** "Read claude/WCL_FILM_CH4_V3_HANDOFF.md and styles/PICTURE_RULES_STORY_FIRST.md, then do step 1."

## Why v3
Sam's verdict on v2: the frames are weak and were put in without much thought, some are unnecessary, and the chapter lacks impact. Corners were cut. v1 and v2 were built shot by shot to pass the gate: 24 shots in 117 s, placeholders, an 1877 plate under an 1855 line, repeated shots, a scattered crash, no sound. v3 rebuilds the picture from the story. **The new rules doc `styles/PICTURE_RULES_STORY_FIRST.md` comes before every other picture rule.**

## Order of work (each step waits for Sam)
1. **Beat sheet (a Claude Doc).** One row per script line (f4-01 to f4-32): the line, what the viewer must feel or understand, the one picture, its sound, and its source with date. Built on the four movements below. Mark the key image and the payoff. List every gap honestly, with options; no placeholders. → Sam approves.
2. **Source hunt for the gaps only** (wool test set, signal lamps of the 1870s, a richer Maxwell top picture). Use free sources only (see preferences). Also find the SFX folder: ask Sam for `Video Reference Library\6_Sounds` on the Drive (the device bridge was down on 10-11 Dec).
3. **Frame sheet.** Before sending it, review it myself: a one-line verdict per shot (rule 9). → Sam approves.
4. **Render in parts → gate (a floor, not the goal) → independent review, with taste notes answered → sound mix → -16 LUFS 720p.**
5. **Save to the Drive and the project docs** (rule 13).

## The four movements (agreed with Sam, 11 Dec), about 14 shots
1. **Signals (0-22 s).**
   - Turner's *Rain, Steam and Speed* on "out in the world".
   - Wilson's title page, then the subtitle, "danger attending" marked.
   - **KEY IMAGE:** on "Trains and ships were talking in colour / not everyone heard the same thing", a red signal lamp hidden in a colour-dot plate. The colour-blind wipe crosses it and the lamp vanishes.
   - Cut the Holmgren 1877 plate here (wrong date).
2. **Maxwell (22-48 s).**
   - A collage of Maxwell and his letter page (p.153).
   - ONE held shot of the colour top spinning until its colours blur to one tone (f4-08 to f4-10).
   - The quote card as a comic beat, with the empty chair arriving on "He is absent today."
   - Cut the signed-letter page (p.159).
3. **The crash (48-74 s), one continuous set piece.**
   - A hard cut to black and silence on "Then it stopped being funny".
   - The night line: two lamps grow towards each other until "collide head on".
   - A smash cut to the real Lagerlunda wreck photo, with a sound hit.
   - Nine lanterns go out together on "Nine people are killed".
   - Holmgren's portrait (f4-20).
   - Two empty cab seats on "neither was ever tested".
   - The wool test on f4-22 (find a real wool set; the yarn photo is a stand-in only).
4. **You (74-108 s).**
   - The 2012 quote.
   - The real traffic light on "red light".
   - **PAYOFF:** the light turns back into the opening dot plate, and the red disappears again under the wipe (f4-24 to f4-26).
   - "Cost lives": hold, then silence.
   - The sealed eye on f4-30.
   - The door ajar with a light spill on "a way in".
   - Cut the second eye shot and the dot-plate eye.

Sound plan (needs the SFX kit): a train under the black, a silence beat after the crash, a low hum on the lamps, room tone. Music follows the film's bed rules (light bass, music-only endings).

## What exists (reuse)
- **Builder:** project docs `claude/tools/doc_ch4.py` and `claude/tools/newstyles_ch4.py` (the colour-dot plate). Copy both into `toolkit/episodes_src/WCL-FILM/gate2/` of the repo `samarthjn29-cmyk/gj581g-toolkit`. Helpers worth keeping:
  - `NS.dot_plate(mask, t, ...)`, with spin, build-in and breathing dots;
  - `night_rails`, `nine_lamps`, `cab`, `eye_scene`, `chair_top`, `top_scene`, `disc_img`, `burst`, `glow`.
  - The railway blueprint (`bp_line`, `bp_cab`) was REJECTED by Sam. Do not use it.
- **Timeline:** `timeline_ch4.json` (Drive, `WCL_FILM/ch4/`). Voice: `voice/eleven/04_signals_paced_160wpm.wav`. The chapter card is offset 5 s.
- **Sources:** `claude/WCL_FILM_CH4_SOURCES.md` and Drive `ch4/src/`: Turner, Lagerlunda 1875, Holmgren photo (Wellcome), Maxwell stipple (Wellcome), Wilson pages, Unsplash traffic light (Drew Beamer) and yarn (K8). Credits go in the description.
- **Gate:** `library/scripts/doc-gate.sh RENDER_DIR "<Drive>/WCL_FILM/WCL_FILM_0-11_v10_720p.mp4"`.
- **Not yet on the Drive** (the bridge was down): the v1 and v2 720p cuts. Both are superseded, so this is fine; nothing else depends on them.

## Facts to keep straight
- Maxwell's quote is from his letter to P. G. Tait, 1859 (NMS source).
- Do not date the Maxwell-with-top photo.
- "Both drivers dead": the script says "both had died". Captions must say no more than the script does.
- The 2012 review: "cannot be attributed to colour blindness alone".
