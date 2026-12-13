# Motion watch: TT_family_L.mp4 (0.0-4.4s)

Machine findings (D27). FAIL blocks the cut; every WARN gets an answer in the hand-off.

- WARN W4/W5/W6 skipped: no --words file (voice word times)
- WARN W5 underline timing skipped: no --meta (pass the builder's chNN_meta.json)
- W7 picture changes: 0 hard cuts, 0 sweeps, 1 dissolves, 1 other moving changes (camera moves, arrivals, carries)

## Watch it in motion (D28)

Play the whole cut at full speed with sound, then step through `sheets/` (a frame every 0.5 s) and `cuts/` (every cut). For each shot write a verdict: OK, or FIX plus what is wrong. Look for: anything floating or sweeping, crooked prints, words or underlines out of step with the voice, named colours missing, waits, repeated layouts, a frame that adds nothing. `motion-watch.py --signoff WATCH.md` fails until every row has a verdict and none says FIX.

| Shot | Time | Verdict |
|---|---|---|
| S01 | 0.0-4.4s | OK: colour block prints at 0.5 s, key block at 1.5 s (the 'dissolve' is the print landing); push in |
