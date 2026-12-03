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
| Colour fix replaced dull grounds with empty coloured paper (20/30 shots paper, no maps) | TOOLBOX 7d picture grounds >=60%, colour field <=20%; ground sources in every Gate 1 hunt; ground-mix-check.py in preflight | Gate 1, Director plan, preflight |
| Dull one-colour frames passed the texture-only ground check (3 Dec) | colour plan per act (TOOLBOX 7c) + colour-range-check.py in preflight; frame-fill SPARSE is now a FAIL | Director plan, preflight |

## Time and token rules (Sam, 3 Dec 2026: "Do all 8")
1. **One session per gate.** Start each gate in a fresh session from the hand-off doc; write the hand-off before closing. Never run a session for days.
2. **Model per job.** Opus: Director, Designer, Storyteller/Story Editor, studies, fact-checks. Sonnet: mechanical work — registering sources, sheet writes, renders, splicing, sound-track builds, captions, Drive copies, usage log.
3. **Six-channel kit.** Directors pick ready-made, pre-checked kit pieces (material grounds, data-grid ground, pale-page ground, plate-data caption, callout, badge, lit phrase, year stamp, strike list, real-beside-drawn) instead of improvising devices per shot. Kit lives in library/src/kit/ (built once; see KIT.md when present).
4. **Check the plan before rendering anything.** Order: plan JSON → `scripts/marks-check.py` + `scripts/repeat-check.mjs` on the JSON → stills once → `scripts/preflight.sh` → producer review → Sam. One stills round, not several.
5. **One source hunt per episode.** Hunt all remaining acts' sources in one session (asset pack per episode), so acts don't repeat each other and the browser isn't reopened per act.
6. **Don't pay while waiting.** For a render, schedule one check-in at the expected finish (send_later) instead of polling every 10 min. View a look sheet once; rely on the measured checks.
7. **One decision card per gate.** Verdict first, then taste calls and the fixes Claude proposes, on one card; Sam batches notes in one message. **Small fixes Claude may make without asking (list them in the report):** a mark nudged onto its subject or its exit time moved; a cropped, clipped or overlapping label moved; a typo or caption spelling; a sound level or timing nudge under 0.5 s; a still re-render; registry housekeeping (Drive copies, K wording that keeps the same limit). **Always Sam's call:** anything about the look or style, story or words, which sources or pictures, a limit raised, a rule changed, a gate verdict.
8. **Studies are frozen.** 14 six-channel studies are enough; agents read SIX_CHANNEL_PLAYBOOK.md only. A new study only for a real gap (next: motion and transitions; measured sound is running).
