# Standard agent briefs (use these; don't write agent prompts from memory)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

Every brief starts with this block, word for word:

> Read first, in this order: library/rules/SIX_CHANNEL_PLAYBOOK.md, library/rules/CHANNEL_GRAMMAR.md, library/rules/TOOLBOX.md, library/rules/WORKFLOW_GUARDS.md, then your role file (DIRECTOR.md / DESIGNER.md / EDITOR.md) and DIRECTOR_NOTES.md. Hard rules in TOOLBOX are not optional. Every shot copies the ground / middle / front of its shot type from CHANNEL_GRAMMAR section 1 and names its reference pair (the channel example it follows). You are done only when `scripts/preflight.sh <act.json> <qa dir>` prints PREFLIGHT PASS (stills stages) and you have looked at the look sheet yourself at its real size. Do not ask Sam anything; report decisions for him.

## How briefs give examples (3 Dec 2026, WORKFLOW_GUARDS meta-rule)
- A brief quotes the grammar, not ad-hoc examples: "a document sits as the channels place it: the page fills the frame or lies on a sheet or desk (CHANNEL_GRAMMAR 1, e.g. Vox 3:06)". It never gives a loose suggestion ("bold coloured paper", "a navy ground") or an example from our own past builds, because the cheapest compliant build copies it literally.
- A brief that needs a new look rule cites the measured line and the check that enforces it; if none exists, the rule is written in WORKFLOW_GUARDS form first.

## Downloads (Sam, 3 Dec 2026: "Save the files directly to downloads without asking me.")
Files that need downloading (approved sources, study captures) are saved straight into Sam's Downloads folder (C:\Users\samar\Downloads) without asking him: fetch in the workspace and write with mcp__remote-devices__device_commit_files, or stage from Downloads after a browser download. Licences and source approval rules still apply; never download from untrusted sources or anything that runs.

## Models
Opus: Director, Designer, Storyteller, Story Editor, fact-check, studies. Sonnet: registration, sheet writes, renders, splices, sound builds, captions, Drive copies. (WORKFLOW_GUARDS time and token rule 2.)

## Order inside a stills stage
grammar plan (per shot: shot type, ground / middle / front copied from CHANNEL_GRAMMAR section 1, reference pair) + colour plan (TOOLBOX 7c: brightness band, hue, accent per shot) -> plan JSON (`shotType` / `groundClass` on a beat only where the component's default would mislabel it, each with its reason in `shotTypeWhy` / `groundClassWhy`, beat-routing.md; a picture ground names its registered source and file; `"turn": true` only on the act's 1-2 real turns) -> `ground-mix-check.py` + `shot-mix-check.py` + `motion-check.py` + marks-check.py + repeat-check.mjs on the JSON -> stills once -> preflight.sh -> look at the sheet -> report.

## Gate 1 (beat sheet + sources)
Block above + the act's script lines and word times; the list of every source file the episode's other acts already use (from `scripts/episode-repeat-check.py`): none of them may be planned again except as a declared `callback {of, why}` for the same document, person, object or place (never stock) or a `join` frame (TOOLBOX hard rule 7, Sam 4 Dec 2026); this act's list from the episode's source hunt (video sources searched in TOOLBOX "Video sources, in search order"), topped up for its gaps (Sam, 3 Dec 2026: one hunt per episode + top-up): new real pictures, footage, pages and objects AND the grounds the grammar needs for the act's shot types (maps of the act's places, footage and photos of its places and settings, objects to shoot in the hand or under light); licences checked on the record page, commercial use only; every shot idea names its shot type and reference pair; fact-check 2; Gate 1 checks; beat sheet rows; new-assets list (not registered until Sam approves).

## Gate 2 Director + builder
Block above + approved rows; plan per shot with shot type, grounds from the grammar, reference pair; frames filled; no repeats within the episode (episode-repeat-check.py on the plan JSON before any still; stock never twice); `scripts/plan-check.sh` PLAN PASS before any still, `still-beats.mjs` to verify a one-shot fix; act's own label style; drawn ≤15% tagged; marks with offSec; stills, mark QC, six_channel_check.md with reference pairs, preflight PASS.

## Gate 2 producer gap review (Sam, 3 Dec 2026)
After preflight PASS: Claude writes the unfiltered gap review against the channels' real frames (WORKFLOW_GUARDS "Gap review with every look sheet") and sends it with the look sheet and reference_pairs.jpg.

## Gate 2 Designer
Block above + the look sheet; DESIGNER "Six-channel alignment check with reference pairs" (one row per shot: shot type, reference pair, ground / middle / front compared, PASS only if ours would sit in that channel's video); fix every FIX; preflight PASS; up to 3 taste questions.

## Gate 3 render
Block above + render-parts.sh (parts ≤2000 frames, each its own background job); sound built with ffmpeg from cues; mix-act-bed.py; -16 LUFS ±0.5, TP ≤ -1.5; frame count + splice alignment; 720p review copy. Re-run the marks check and the reference pairs on the moving cut.
