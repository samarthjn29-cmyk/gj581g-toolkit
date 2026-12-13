# Motion watch: TT_style_gouache.mp4 (0.0-14.7s)

Machine findings (D27). FAIL blocks the cut; every WARN gets an answer in the hand-off.

- WARN W3 B: a long straight edge -2.0 degrees off square at 7.2s (prints stay full-frame and straight, 13 Dec 2026); confirm it is not a tilted print
- W7 picture changes: 2 hard cuts, 0 sweeps, 1 dissolves, 0 other moving changes (camera moves, arrivals, carries)
- W5 C: ink starts +0.25s from the first word, ends -0.43s from the last (max mismatch 10% of the line)

## Watch it in motion (D28)

Play the whole cut at full speed with sound, then step through `sheets/` (a frame every 0.5 s) and `cuts/` (every cut). For each shot write a verdict: OK, or FIX plus what is wrong. Look for: anything floating or sweeping, crooked prints, words or underlines out of step with the voice, named colours missing, waits, repeated layouts, a frame that adds nothing. `motion-watch.py --signoff WATCH.md` fails until every row has a verdict and none says FIX.

| Shot | Time | Verdict |
|---|---|---|
| A | 0.0-3.6s | OK: one push, light leaves the stone (jacket: sun sinks; sketch: pencil draws it in); window frame holds as foreground; no specks |
| B | 3.6-7.8s | OK: lamp comes on at 4.5 s with the guitar shadow; the 1 "dissolve" counted is that light rising, not a transition; W3 edge is the skirting in perspective, not a print |
| C | 7.8-14.7s | OK: underline leads the voice by 0.25 s, ends with the last word; key parallax; type straight |
