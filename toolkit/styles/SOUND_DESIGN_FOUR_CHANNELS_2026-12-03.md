# Sound design, measured: PolyMatter, Search Party, Phil Edwards, Howtown (3 Dec 2026)

## Request
Sam: "Folder is connected. Start the study." This is the measured sound study for Mild Astonishment's series "Where Colour Lives". It covers music level under the voice, music drop-outs at turns, sound effects per minute, breaths and gaps, endings and loudness, and compares all of these with our act 1 mix (`library/out/WCL-E02-act01_v3_1080.mp4`).

Earlier work, not repeated here:
- Johnny Harris sound (project `styles/JOHNNY_HARRIS_SOUND_STUDY_2026-11-23.md`).
- Music sources and credits for these four channels (`FOUR_CHANNELS_MUSIC_STUDY_2026-12-02.md`: PolyMatter = Epidemic Sound; Search Party = Tom Fox originals; Phil Edwards = Tom Fox via Chromatic plus Epidemic; Howtown = no credit found).
- The picture studies of 2 Dec, which used some of the same videos for picture only.

## Method
- **Capture.** I used `toolkit/study/sound/capture_youtube.js` in my own tab of the built-in browser. The video element was routed into a recorder only, so nothing played on Sam's speakers. Passages were recorded at 2x with pitch not preserved and slowed back with `asetrate=24000`. Every file's decoded length was checked against (end - start) / 2, and all kept files are within 0.3 s.
- **Ads.** Two pre-rolls were skipped with a real click on Skip. No mid-roll fell inside a passage.
- **Passages per video.** Cold open 0-90 s; one chapter turn (10 s before to 40 s after the chapter nearest 30 % of the running time); mid-explanation at 55 % (45 s); the last 60 s. In total: 8 videos, 32 passages, 33 min of video time.
- **Analysis.** `run_queue.sh` -> `sound_map.py` (demucs htdemucs voice / rest split, faster-whisper word times, 4 s blocks, events, spectrograms). Then `/home/claude/sdstudy/extra.py` added LUFS, music-under-voice over blocks with speech, the share of music-absent blocks (rest < voice - 38 dB), transients per minute, and what the rest stem does in voice gaps of 0.6 s or more. Spectrograms were read in three montages.
- **Caveats.**
  - **The "rest" stem is music + sound effects + location sound (crowds, rooms, archive clips) together.** "Music under voice" therefore means "everything that is not the voice".
  - Demucs leaks some sibilance into the rest stem. Bright 4-8 kHz streaks can be voice leakage, not effects.
  - The transient detector cannot tell a sound effect from a musical hit, and it misses quiet cues. On our own act it found 10.4 transients/min, while our timeline has 28.4 cues/min.
  - Loudness comes from the browser capture with the player volume forced to 1. That is before YouTube's playback normalisation and after Opus decoding, so true-peak values are approximate.
  - Tempo values are rough guesses.
- **Selection artefact.** Five of the "turns" and "endings" landed on sponsor reads or sign-offs (PolyMatter Nebula, Search Party Surfshark/ZocDoc, Phil Edwards Warby Parker, Howtown sponsor). I kept them, because they show how each channel hands over at a break. They are excluded from the "editorial" numbers below.
- **Kept.** All captures stay in Sam's Downloads as `JHsound_<code>_<start>_2x.webm` plus `_frames.jpg`. Some files there are failed takes:
  - `PM1_*`, `PM2_0` and `PM2_210` are silent or partly silent, because the YouTube player volume was 0. See the toolkit note at the end.
  - `i.webm` is SP1_754, saved by the browser under the wrong name. `e.jpg` is probably a frame sheet.
  - Nothing was deleted. Maps and stems are in `/home/claude/sdstudy/`.

## Videos and passages
| Code | Video | Why | Passages (video s) |
|---|---|---|---|
| PM1 | PolyMatter, How College Broke the Labor Market (ITwNiZ_j_24, 28:59) | top outlier 3.86x | 0-90, 215-265, 960-1005, 1678-1738 |
| PM2 | PolyMatter, Why the Average New Car Costs $50,000 (QEVTeJtzJFo, 16:28) | recent | 0-90, 210-260, 560-605, 927-987 |
| SP1 | Search Party, Why no one wants to host the Olympics (VpMgn0S3QOE, 13:35) | top outlier 6.98x | 0-90, 216-266, 448-493, 754-814 |
| SP2 | Search Party, The surreal power of Serbian football fans (tQq1UN0x9ao, 31:12) | recent (18 Nov) | 0-90, 551-601, 1029-1074, 1810-1870 |
| PE1 | Phil Edwards, The secret economics of Google Street View (Jp2Qgw44MsA, 22:34) | top outlier 6.43x | 0-90, 383-433, 745-791, 1292-1354 |
| PE2 | Phil Edwards, Why the 90s looked like that (kV42fuPGaXk, 29:01) | recent (29 Nov), colour | 0-90, 496-546, 957-1002, 1679-1739 |
| HT1 | Howtown, What the actual science says about "brain rot" (tdIUMkXxtHg, 25:31) | top outlier 6.30x | 0-90, 506-556, 842-887, 1469-1529 |
| HT2 | Howtown, Why horses lost their toes (uGabaaJ2r7k, 21:16) | recent (20 Nov) | 0-90, 366-416, 702-747, 1215-1275 |

## Per-channel numbers
Editorial passages only. "Under voice" is the rest stem minus the voice, in 4 s blocks that contain speech: median, with the interquartile range in brackets. Brightness is the median spectral centroid of the rest stem.

| | PolyMatter | Search Party | Phil Edwards | Howtown | **Our act 1** |
|---|---|---|---|---|---|
| Rest under voice, median (IQR) | -24.3 dB (-27.7..-21.4) | -29.6 (-36.0..-21.1) | -24.1 (-37.1..-18.4) | -23.4 (-31.0..-19.4) | **-24.4 (-27.1..-21.6)** |
| Blocks with music absent | 5 % | 20 % (33 % incl. sponsor/outro) | 24 % (44 %) | 15 % (19 %) | **14 % (all in the last 24 s)** |
| Brightness of rest stem | 870 Hz | 1780 Hz | 1015 Hz | 1205 Hz | **523 Hz** |
| Low end (<60 Hz) vs passage median | +0.6 | -1.7 | -2.7 | -0.3 | **+15.4 (much heavier)** |
| Percussive share | 0.06 | 0.23 | 0.15 | 0.13 | **0.07** |
| Transients/min (detector) | 19.0 | 9.4 | 9.7 | 15.6 | **10.4** (timeline: **28.4 cues/min**) |
| Bright transients (>3.5 kHz)/min | 9.7 | 3.4 | 2.2 | 2.7 | **1.5** |
| Voice gaps of 0.6 s or more, per min | 6-11 | 0-10 | 2-9 | 2-6 | **13.2** |
| Music swell into those gaps (median) | ~0 dB | -2 to +10 (crowds) | -1 to +3 | -3 to +4 | **+0.4** |
| Loudness of the passages | -15.6 LUFS, LRA 4.8 | -17.2, LRA 6.9 | -18.2, LRA 3.9 | -15.0, LRA 5.0 | **-16.0, LRA 4.1, TP -1.9** |
| Tempo guess / pulse | 108-129 BPM, clear pulse | 117-136, weak pulse | 117-172 (unreliable) | 103-123, clear pulse | 112, medium |
| Key, where readable | C#m held for 90 s (PM1); Cm/C/G (PM2); new key at turns | D#m drone (SP2 mid) | D#m (PE1 open) | G (HT1 open), E (HT2 open) | F / Am / G / C (Suno bed) |

## Patterns, with timed examples
1. **The bed sits about 24 dB under the voice on three of the four channels, and ours already does.**
   - PolyMatter -24.3, Phil Edwards -24.1 and Howtown -23.4 dB, against our -24.4.
   - Search Party sits lower (-29.6) for most of the time, but its score comes up hard in dramatic explanation. In SP2 1037-1074 a D#m sub-heavy drone runs only -10 to -16 dB under the voice, with a riser at 1061.
2. **PolyMatter is a flat wallpaper bed; the others come and go.** PolyMatter's IQR is about 6 dB and music is absent in 5 % of blocks. One cue can hold a key for the full 90 s (PM1 0-90, C#m, with a slow climb from -33 to -21 dB). Phil Edwards, Howtown and Search Party switch the music off for host-to-camera talk, location bites and sponsor reads:
   - PE2 40-80: a dry talk section at -46 to -50 dB, then the music comes back at 80 on "In December 1949" for the story.
   - HT2 72-88: music out for the series-credit talk.
   - PE1 383-395: a dry location bite, then a new cue enters at 396 on "look down".
3. **Turns are marked by a full drop, then a new cue.** Nobody uses a dip alone.
   - PM2 215.2-219: music falls to -66 dB, about 1 s of near silence, then a new cue enters in A/Am at 219.
   - PM1 245-252: before "Sponsored by Nebula" the bed falls to digital silence (-94 dB) for about 1 s; a new cue enters at 251-258.
   - HT1 516-531: a short swoosh at 517, then about 13 s of dry voice, and the new cue enters at 531 on "Here's a fun fact".
   - SP2 1031-1035: the music drops to -88 dB, then a new pluck cue rises from -85 to -23 over 3 s.
   - Risers are rare: 3 detected in 33 min.
4. **Distinct sound effects are sparse.** Bright transients run at 2.2-3.4 per min on Phil Edwards, Howtown and Search Party. PolyMatter's 9.7 per min is mostly bright ticks inside its music, plus some sibilance leakage.
   - The clearest effects sit in voice gaps, not under words. HT1 61-65 has a pitch-bend swoop in a pause. SP1 62-69 and 88-90 have broadband bursts (archive, crowd or whoosh) where the voice stops.
5. **Music does not swell into breaths.** In every channel the median change in a voice gap is within about ±3 dB. The exceptions are location sound (SP2 cold open: Serbian crowd chants fill the gaps, +9.7 dB).
6. **Endings: the music either gets a short moment alone or stops dead before a dry sign-off.**
   - PE1 1292-1300: last line, then a 4 s music-only swell (riser 1295, -49 -> -19 dB), a hard stop at 1298-1300, then a dry talk-to-camera outro with no music.
   - HT2 1255-1268: the music rises to -14 dB under the last words and plays alone for about 10 s.
   - HT1 1525: the music stops under the closing call to action.
   - PE2 1715 and SP1 770: dry sign-offs.
   - PM1 ends on the Nebula read with its bed at -18 dB.
7. **Dry does not mean silent.** Their music-off stretches still carry room tone or location noise at roughly 45-50 dB under the voice. The only near-digital silence is PolyMatter's 1 s cut at 250 s.
8. **Loudness.** The passages measure -15.0 to -18.2 LUFS, with LRA 3.9-6.9. Our -16 LUFS target sits in the middle.

## Our act 1, measured the same way
Measured on `library/out/WCL-E02-act01_v3_1080.mp4`, 200.6 s.
- **Loudness:** -16.0 LUFS, LRA 4.1, TP -1.9 dBTP. On target.
- **Music under voice:** median -24.4 dB, IQR -27.1..-21.6. This matches PolyMatter, Phil Edwards and Howtown, and moves like PolyMatter's flat bed.
- **The planned dips are there:**
  - "The red one was there" (92 s): about 4 dB.
  - "what I called red" (112-127 s): 8-12 dB. About 5 dB of that is the Suno track itself being quieter there.
  - "pellucid" (152 s): about 8 dB.
- **The act's main turn, "That story starts with a flower" (108 s), is only a dip of about 8 dB.** It has no drop and no new cue.
- **The bed falls out for the last ~24 s, which needs fixing.** `public/music/E02_act1_bed_suno.wav` is 180.0 s long, but the act runs 200.6 s.
  - The bed fades from about 176 s, so from "Two famous guesses. Dalton's fell to a watch glass..." to the end the rest stem is 44-50 dB under the voice (music effectively absent).
  - So the planned "alone after the last word" moment does not happen: there is nothing there.
  - The MUS-011 filter sweeps at 99.3 and 190.5 s don't change this.
- **Colour of the bed:** median brightness 523 Hz, with a low end about 15 dB heavier than its own median. It is darker and more bass-heavy than all four references (870-1780 Hz).
- **Sound effects:** the timeline has 95 cues in 200.6 s, which is **28.4 per min**: 58 soft pops at -25 dB, 10 air swishes, 8 page moves, 7 SFX-028 and others. The detector hears only about 10 per min of them, and 1.5 per min bright ones.
  - The references' audible distinct effects run 2-10 per min.
  - If their quiet cues are hidden as well as ours, PolyMatter could be near us. Phil Edwards, Howtown and Search Party are clearly far sparser.
- **Gaps:** 13.2 voice gaps per min of 0.6 s or more, the most of any channel here (references 0-11). The bed stays steady through them (+0.4 dB), as the references do.

## What this means for us
These are options for Sam. Nothing has been changed.

- **A. Keep the level.** Keep the pocket at about -24 dB under the voice, as now.
  - Calm limit: keep it between -22 and -27 dB under speech. Go above -18 dB only when the music is alone.
- **B. Fix the act 1 tail.** Loop, extend or re-cut MUS-020 so the bed covers 176-200.6 s and plays alone for 2-4 s after "waiting for a way to read it".
  - Calm limit: let the music rise about 6 dB above its pocket for no more than 4 s, then fade over 1-1.5 s (Phil Edwards 1295-1300 style). Check that every later act bed is at least as long as its act.
- **C. One real drop at the act's main turn.** At "That story starts with a flower" (about 108 s), take the bed to silence for 1-1.5 s, then bring in a new phrase, a new section of the Suno track, or a key change (PolyMatter 219, Search Party 1031-1035).
  - Calm limit: one full drop per act, 2 s at most. Keep the room tone or a faint air layer under it so the drop doesn't sound like a dropout. No riser before it.
- **D. Thin the sound effects.** Our 28 cues/min is roughly 3-10 times the distinct effects the references let you hear.
  - Option: keep pops only where an object arrives or is named, and put effects in voice gaps rather than under words (Howtown 61-65).
  - Calm limit: 10-15 cues/min, no more than one cue per 2 s, and soft pops stay at -25 dB or lower.
- **E. Lift the bed's colour slightly.** Our bed is about 350-1250 Hz darker than all four references and much heavier below 60 Hz.
  - Option: a high-pass at about 60-80 Hz, a gentle low shelf of -3 dB, or prefer Suno takes with more mid content for later acts.
  - Calm limit: keep the "Quiet Wonder" mood. Make no change that pushes the bed's brightness above about 1 kHz under the voice.
- **F. Breaths at joins.** Sam's narration has the most pauses (13/min), and that is part of its calm. Leave his audio as recorded, which the voice rules already require.
  - The only option is on our side: keep the bed flat through the gaps, as now and as all four channels do, and use the gaps to hold any effect instead of placing it under words.
  - Calm limit: no music swells into breaths.
- **G. Endings.**
  - Act ends inside an episode: the short version, 2-4 s of music alone, then a fade (Phil Edwards).
  - The episode end: up to about 10 s of music alone under the end card (Howtown, HT2 1255-1268).
  - Calm limit: no stinger or hit on the last word.
- **H. Moving the bed between story and talk (optional, later).** Phil Edwards and Howtown take the music out for host-to-camera talk and bring it back for story. We have no such talk sections now. If an episode adds one (a "how we know" aside), it could run dry with room tone.
  - Calm limit: dry stretches of 15 s at most, with room tone always under them.

## Toolkit note
`capture_youtube.js` SETUP does not set the player volume. When the YouTube player volume is 0 (for example after a muted channel-page preview), the routed element feeds silence to the recorder, giving files of about 6-11 KB. That is what happened to PM1_* and PM2_0 here, and it probably explains the 7 KB JHsound_fascism files of 23 Nov.
- Fix: in `__cap`, call `P.unMute(); P.setVolume(100); v.volume = 1` before recording. It stays safe because the element is routed only into the recorder.
- Twice the browser also saved a file late or under a wrong name (`i.webm`), so stage by exact name and recheck before re-capturing.

## Sources
- YouTube videos as listed above (`https://www.youtube.com/watch?v=<id>`), captured silently on 3 Dec 2026.
- `library/out/WCL-E02-act01_v3_1080.mp4`; `library/src/episodes/ep02-act01.json` (music and audio cues); `library/public/music/E02_act1_bed_suno.wav`.
- Analysis files: `/home/claude/sdstudy/maps/*.txt|png`, `/home/claude/sdstudy/extra.jsonl`, `/home/claude/sdstudy/ours/maps/`.
