# Motion watch: TT_style_collage.mp4 (0.0-21.1s)

Machine findings (D27). FAIL blocks the cut; every WARN gets an answer in the hand-off.

- W7 picture changes: 3 hard cuts, 0 sweeps, 1 dissolves, 0 other moving changes (camera moves, arrivals, carries)
- W5 C: ink starts +0.25s from the first word, ends -0.33s from the last (max mismatch 10% of the line)

## Watch it in motion (D28)

Play the whole cut at full speed with sound, then step through `sheets/` (a frame every 0.5 s) and `cuts/` (every cut). For each shot write a verdict: OK, or FIX plus what is wrong. Look for: anything floating or sweeping, crooked prints, words or underlines out of step with the voice, named colours missing, waits, repeated layouts, a frame that adds nothing. `motion-watch.py --signoff WATCH.md` fails until every row has a verdict and none says FIX.

| Shot | Time | Verdict |
|---|---|---|
| A | 0.0-3.6s | OK: sun sinks behind the spires, stone ink cools, push in; prints straight, no particles |
| B | 3.6-7.8s | OK: lamp on at 0.9 s, room warms, guitar shadow appears; the one 'dissolve' is the light rising, not a transition |
| C | 7.8-16.1s | OK: underline leads each word by 0.25 s, last word fully heard before the cut; typewriter parallax |
| D | 16.1-21.1s | OK: heading on 'three', each tag laid on its word; first 2 s only the push in (voice-led, note for the real cut) |
