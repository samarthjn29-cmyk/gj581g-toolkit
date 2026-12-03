# Workflow guards (Sam, 3 Dec 2026: "We need to seriously look at our workflow and make sure these mistakes go away.")

## Why mistakes kept coming back
1. Rules were scattered (skills, rules/*.md, memory, 12 study docs) and added one at a time after Sam spotted a problem.
2. Every Director / builder / Designer is a fresh agent. It read what its prompt named; the prompts were rewritten by hand each time and drifted, so new rules were missed.
3. Checks came at the end and were judged by eye at small size ("looks fine"), and Claude sent sheets to Sam before verifying. Sam became the quality check.

## The fix
- **One reading list for every agent:** SIX_CHANNEL_PLAYBOOK.md, TOOLBOX.md, this file, then its role file (DIRECTOR / DESIGNER / EDITOR). Agent prompts are built from AGENT_BRIEFS.md, never from memory.
- **Measured gates, not eyes:** `scripts/preflight.sh ACT.json QA_DIR` must print PREFLIGHT PASS before any look sheet or cut reaches Sam. Claude runs it himself and reads the sheet against the playbook before sending.
- **Every correction becomes a guard in the same turn:** when Sam flags a mistake, (1) fix it, (2) add a line below, (3) add or extend an automated check where possible, (4) add it to the playbook/toolbox if it is about the look, (5) note it in LESSONS.md. A correction that needs Sam twice is a process failure, logged here.

## Mistake → guard
| Mistake (Sam found it) | Guard | Where |
|---|---|---|
| Plain / solid colour grounds | ground-flat-check.py (FAIL) | preflight, gate2-qa |
| Small items floating on empty ground | frame-fill-check.py (WARN) + Designer judgement + six-channel table | preflight |
| Pictures and layouts repeating | repeat-check.mjs (WARN→must be 0) + fresh source hunt every act | gate2-qa, preflight, Gate 1 |
| Marks lingering into the next shot / off their subject | marks-check.py (FAIL) + mark QC stills | preflight |
| Morph outline box hanging | Director: no outline-only morphs; Designer frame check | DIRECTOR_NOTES |
| Not looking like the six channels | playbook read first; each shot names its device; six_channel_check.md with no FIX | Director plan, preflight |
| Render killed at 2 h | render-parts.sh; parts ≤2000 frames | Gate 3 |
| Splice off by one frame / OOM | per-segment re-encode, (frame-0.5)/30 seek, frame-count + alignment check | Gate 3 |
| Typed values into registry H/I (broke #REF!) | write A:G, J:K, W separately; never a range spanning H:I | registry writes |
| Non-commercial licence image chosen | licence checked on the record page; NC never used | Gate 1 sources |
| Look sheet sent before checks | preflight PASS required; Claude reviews against the playbook | producer |
