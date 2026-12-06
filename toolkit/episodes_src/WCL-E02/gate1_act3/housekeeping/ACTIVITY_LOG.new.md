# GJ 581g activity log

**Rules (Sam, 4 Nov 2026: one chat at a time)**
- **Append only.** Add a new dated line at the top of "Entries". Never edit or delete another line. Corrections go in a new line.
- **When to write:** whenever a chat finishes something, such as a file delivered, an approval, a decision, a toolkit change or a scheduled task. Each line says what was done, where it is, and what's next.
- **Where:** the project copy (`claude/ACTIVITY_LOG.md`) is the master (Sam, 11 Nov 2026); G: (`ACTIVITY_LOG.md`) is a mirror, overwritten from it after every write.
- **Kept short (Sam, 24 Nov 2026, to save usage):** this file holds the last two days only. Older entries move, word for word, to `ACTIVITY_LOG_ARCHIVE.md` (project `claude/` and G: root), newest first; move them at the first log write of each day. Read the archive only when an older detail is needed (search it, never read it whole).
- **Catch-up at the start of every chat:**
  1. Read this log and `PRODUCTION.md`.
  2. In the toolkit, run `git pull`, then `git log --since=<time of the last entry>`.
  3. Tell Sam in 3-5 lines where things stand before starting work.
- **Before telling Sam a step is done,** re-read the top of this log. If another chat has written since, merge its changes first.
- **Board:** the board (`PRODUCTION.md`) holds the current state and the decisions; this log holds the history. When writing the board, stage the G: copy, merge it with the project copy, write the result, then check its size.

**Format:** `- YYYY-MM-DD HH:MM IST | chat | what was done | where | next`

## Entries (newest first)
- 2026-12-06 18:55 IST | chat | Sam: "Start gate 1 for act 3." **WCL-E02 act 3 "Three numbers", Gate 1 built and waiting for Sam's verdict.** Beat_Sheet rows 160-238, 79 beats (2.01-3.48 s, 204.12 s = the voice), generator episodes_src/WCL-E02/gate1_act3/beats_act3.py, plan director/ep02-act03_plan.md, on-screen list act3_onscreen.md, checks gate1_checks.md. Checks: hard cuts 94%, 3 dissolves, 2 designed joins (K 63.36 s, W 184.15 s), drawn share 15.5% (guide 15%), stock 7.3%; Registry_Check 216 VALID / 21 FIX (FIX only on the new or Spec Ready sources). Fact-check 2 (independent agent, gate1_act3_onscreen_factcheck.md): 92 items, 79 PASS, 7 FIX, 5 CHECK, 1 WRONG; fixes applied in the generator and 14 sheet cells (H233, H238, V175-V238); the 1809 library print is a ground only, Young's page date only, M at 580 nm 0.65, mix label 1.14/0.58, K chip "A SCREEN, CLOSE UP", V bars carry an ILLUSTRATION tag. New sources, unused until Sam approves: SRC-131..134 Werner, SRC-135 Young p. 440, SRC-136 Young Plate XXIX, SRC-137 Maxwell Plate I, SRC-139 Sabesan Fig. 2, SRC-140 Noto emoji (all Spec Ready); SRC-141..143 screen recordings to make at Gate 2 (unregistered). Decisions put to Sam: limit raises (SRC-136 to 5, SRC-140 to 4), emoji stickers vs the real-photo rule, TXT-024 limit, SRC-017 (R, G, B dots, no yellow; licence and 1080p re-check), the 1802 red-yellow-blue source, MUS-022 extension and tail. This log had no entries for 5-6 Dec before this one (the act 1 v6 and act 2 hand-offs are in project claude/E02_ACT1_V6_HANDOFF.md and E02_ACT2_HANDOFF.md). Log rotated: entries of 30 Nov-4 Dec moved word for word to the archive. | toolkit gate1_act3/, Beat_Sheet rows 160-238 | Next: Sam's Gate 1 verdict; on approval record it on the board, register or activate the new sources, then Gate 2 in a new session
