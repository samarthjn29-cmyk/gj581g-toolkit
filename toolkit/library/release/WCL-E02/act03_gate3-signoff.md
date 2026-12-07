# WCL-E02 act 3 "Three numbers" — Gate 3 sign-off

- Verdict: **awaiting Sam** (sent 7 Dec 2026) on WCL-E02-act03_v12.
- Picture: 1920x1080, 30 fps constant, 6,124 frames + 3 s last-frame hold for the music-only tail (207.13 s, 6,214 frames). Rendered in four parts (one render at a time), then three changed-shot passes (render-changed.py); every splice checked (frame differences 0.2-1.6, codec noise).
- Sound: narration NAR-012 (03_numbers.mp3, Sam's take as recorded; digital-zero scan clean), bed MUS-022 "Curious Circuitry" extended to 207.6 s (extend-bed.py, loop 111.85-139.50 s), 300-4000 Hz pocket, one MUS-011 sweep at 61.74 s, four short dips where the phone check heard the bed over the voice, +6 dB lift on the music-only tail. **Integrated -16.08 LUFS, true peak -1.68 dBTP.** Audio and video lengths equal (207.13 s).
- Checks on the cut: hit-check PASS (3 of 3 impacts on a picture event); stillness PASS (longest hold 5.0 s); sound pass clean apart from the B_yellow restraint note (three stickers, three sounds: rule R needs one per landing); phone check 6 of 541 words missed, fewer than the no-bed baseline (15: transcription noise); colour and harmony reports read by the picture agent (brightness alternation is the approved Gate 2 look).
- Fixed at Gate 3:
  - Sound: SFX-006 raised to -20 dB (it measured -28.4); D_werner takes SFX-016 paper_move (no slide repeat); thumps moved into pauses (S after "three numbers.", W after "there.") and given hitSec pops.
  - Stillness: builds on the spoken words in S (ring on the 580 nm point), U (pen rings on each grey square), V (ring on the yellow patch, the numbers line 0.97 · 0.65 · 0.00), W (empty outline where the missing cone was, a pen arc joining the two that are left).
  - Picture agent (Designer + Editor, v10): M "Pure yellow light" now shows; Q2 "Long waves" holds to the cut; G1 "Just three." lands on "retina"; L highlight on "consisting of red and green" with the bracket clear of "yellow,"; B banana lands on "yellow" (no empty ground); D swatch bands trimmed; F first ring holds 0.94 s.
  - Not changed (noted): emoji kept at 740 px (smaller fails the channels' 26% card floor); M left disc's red/green rim (in the made plate SRC-159); Q3 -> S same-chart cut; V fade-up.
- Captions: episodes_src/WCL-E02/WCL-E02_act03_en.srt (82 cues, British spelling), made by gate3_act3/make_release.py.
- Credits: release/WCL-E02/act03_publish.md (31 IDs).
- Stems: out/WCL-E02-act03_v12_stem_voice.wav, _stem_sfx.wav, _stem_music.wav.
- After "LOCKED FOR UPLOAD": beat IDs into Episode_Usage_Log.
