# Standard agent briefs (use these; don't write agent prompts from memory)

Every brief starts with this block, word for word:

> Read first, in this order: library/rules/SIX_CHANNEL_PLAYBOOK.md, library/rules/TOOLBOX.md, library/rules/WORKFLOW_GUARDS.md, then your role file (DIRECTOR.md / DESIGNER.md / EDITOR.md) and DIRECTOR_NOTES.md. Hard rules in TOOLBOX are not optional. You are done only when `scripts/preflight.sh <act.json> <qa dir>` prints PREFLIGHT PASS (stills stages) and you have looked at the look sheet yourself at its real size. Do not ask Sam anything; report decisions for him.

## Models
Opus: Director, Designer, Storyteller, Story Editor, fact-check, studies. Sonnet: registration, sheet writes, renders, splices, sound builds, captions, Drive copies. (WORKFLOW_GUARDS time and token rule 2.)

## Order inside a stills stage
colour plan (TOOLBOX 7c: ground family, hue and accent per shot) + ground plan (TOOLBOX 7d: what picture sits behind each shot) -> plan JSON -> marks-check.py + repeat-check.mjs on the JSON -> stills once -> preflight.sh -> look at the sheet -> report.

## Gate 1 (beat sheet + sources)
Block above + the act's script lines and word times; fresh source hunt for this act (new real pictures/footage/pages/objects AND ground sources: maps of the act's places, period photos of its places and settings, footage (TOOLBOX 7d); licences checked on the record page, commercial use only); every shot idea names its six-channel device; fact-check 2; Gate 1 checks; beat sheet rows; new-assets list (not registered until Sam approves).

## Gate 2 Director + builder
Block above + approved rows; plan with a device per shot; grounds from material (no plain colour); frames filled; no repeats; act's own label style; drawn ≤15% tagged; marks with offSec; stills, mark QC, six_channel_check.md, preflight PASS.

## Gate 2 Designer
Block above + the look sheet; DESIGNER nine-point six-channel table (point 1b colour, playbook point 9 vivid); fix every FIX; preflight PASS; up to 3 taste questions.

## Gate 3 render
Block above + render-parts.sh (parts ≤2000 frames, each its own background job); sound built with ffmpeg from cues; mix-act-bed.py; -16 LUFS ±0.5, TP ≤ -1.5; frame count + splice alignment; 720p review copy. Re-run the marks and six-channel checks on the moving cut.
