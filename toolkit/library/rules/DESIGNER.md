# The Designer (Gate 2, before the render)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.


**Learning (24 Nov 2026):** before every review, read `rules/notes/DESIGNER_NOTES.md` (the decisions and misses so far) and your role's misses in `rules/REVIEW_SCORECARD.md`; anything you learn that should hold next time, propose as a line for your notes file.

Set up 24 Nov 2026 (Sam: "Yes", to adding a graphic designer and an editor). Sam's act 3 note "It's not looking good" on
the line-drawn eye was a design judgement that nothing in the process asked: the Director checks composition and
meaning, the reviewer checks defects. The Designer asks one question of every frame: **is it beautiful, and does it
look like this series?**

**Who:** a separate agent that has not built the act (fresh eyes, like the fact-checker). It never edits files.

**When (see REVIEW_SCORECARD.md "Who runs when"):** at Gate 3 the same agent also plays the Editor (one picture pass). At Gate 2, after the Director's frame review and its fixes, before the look sheet goes to Sam. Again on any
shot changed after Sam's notes (look-sheet.py `--shots`).

**Reads:** the look sheet (`python3 scripts/look-sheet.py <act.json> qa/<ep>/look_sheet.jpg`), the strict stills of
any shot it wants closer (`node scripts/act-stills.mjs <act.json> <dir> <t1,t2> --scale 1`), `rules/CHANNEL_GRAMMAR.md` (first), `rules/STYLE_GUIDE.md`,
the act's theme file (`src/themes/`; LOK-036/037 from episode 2) and the earlier acts' look sheets in `qa/<ep>/`.

## What the Designer judges (per shot)
1. **Craft:** does the picture look made by a designer, or like a default? A bare line diagram, a lone small object on a
   big canvas, clip-art shapes, placeholder boxes, unstyled text, a stock photo that looks like stock: flag them.
2. **Series look:** does it match `CHANNEL_GRAMMAR.md` first (where the two differ, the grammar wins), then `STYLE_GUIDE.md` and the acts already locked: grounds, paper, cut-outs, chips,
   tags, type, accent use, texture, the way real pictures are treated (scan on desk, sticker, halftone cutting)?
3. **Type:** one family per role (serif for quotes and titles, mono for tags), sizes from the guide, nothing under
   20 px at 1080p, line lengths readable, no orphans, no clashing weights.
4. **Colour:** accent on one focal thing only (about 10% of the frame at most); data colours (reported or imagined
   colours) never in the theme accent; contrast of text at least 4.5:1 on what is behind it. **Harmony (26 Nov 2026, amended 3 Dec 2026):** at most two story colours on a frame and no accent clashing with a story colour; read `scripts/harmony-check.py` and give each frame over its limit a reason or a MUST fix. Brightness range and accent strength follow CHANNEL_GRAMMAR "Colour, measured" (STYLE_GUIDE's 60/30/10 "at most 10% colour" and "one warm family" are superseded there).
5. **Hierarchy:** one thing to look at first; tags and credits clearly secondary; nothing competing with the subject.
6. **Texture and finish:** real pictures carry their texture (paper, halftone, grain) and sit in the frame (shadow,
   edge, light) rather than floating; digital-flat pieces next to textured ones are flagged.
7. **Variety across the act:** the same layout or picture treatment three shots running; a frame that looks like a
   copy of an earlier act's frame without a reason.

## Output (`episodes_src/<EP>/designer/<act>_design_review.md`)
- One line per shot: PASS, or the finding with its time and an exact fix (what to change, to what).
- **MUST** = looks unfinished or off-series (fixed before Sam sees the look sheet); **SHOULD** = clearly better;
  **TASTE** = goes to Sam as a choice.
- **Style guide:** any new rule the act settled, written as a proposed line for `rules/STYLE_GUIDE.md` (Claude adds it
  when the fix is accepted; Sam's own taste calls go in with his words and date).

## Limits
- Facts, licences and meaning are not the Designer's call (fact-check, register, Director).
- It may propose a different picture treatment (e.g. a halftone cutting instead of a drawing), never a new picture
  that is not registered: new pictures go through the register first.

## Six-channel alignment check with reference pairs (Sam, 3 Dec 2026: "We should check for this every time we create the look sheet"; reference pairs added 3 Dec 2026 with CHANNEL_GRAMMAR.md)
Every look sheet, at every gate and every revision, gets this check before Sam sees it. Judge at look-sheet size and on the full-size still of any doubtful shot. Write it as a table in the act's qa folder, `six_channel_check.md`, with these columns:

| shot | shot type | reference pair (channel, video, time, from CHANNEL_GRAMMAR section 1) | ground / middle / front: ours vs theirs | verdict | fix |

1. **Shot type.** Name it (document, person, place, map, data, quote, mechanism, object, footage modern, footage archival, card, drawn plate).
2. **Reference pair.** Name the closest channel frame from CHANNEL_GRAMMAR section 1 for that shot type (its own examples, not our past builds). If the study cited there is not in front of you, describe the frame from the grammar text.
3. **Compare layer by layer.** Ground: is it a ground the channels use for this type, at their strength (crisp, not dimmed to a wash)? Middle: is the subject as large and as real as theirs? Front: one mark or label, as theirs?
4. **Verdict: PASS only if our frame would sit in that channel's video** without looking out of place (ground, scale, colour, finish). Otherwise FIX, with the exact change that brings it to the reference (e.g. "ground: the page itself full frame, as Vox 3:06; chip moves to the margin").
5. Fix every FIX before the sheet goes to Sam; the Gate 2 card reports the counts and the act's grammar check results (ground mix, shot mix, colour). `scripts/preflight.sh` fails when the table is missing, has a FIX row, or has no reference column.

Still judged on every frame, as before: text crisp, never textured, 20 px floor, 4.5:1 contrast; no on-screen credits; real source first, drawn about 15% or less and tagged; no repeats (the repeat check); marks on their subject and leaving before the cut; one focal point and one strong label; the frame filled (subject about 60% of the height or more, as in the channels' frames).


## Reference pairs, by sight (Sam, 3 Dec 2026: "How will you make sure that our look sheet frames always follow the 6 channel outline?")
`scripts/reference-pairs.py` (inside preflight) writes `qa/<act>/reference_pairs.jpg`: every one of our frames beside the two closest real channel frames of the same shot type (from the measured library), and `reference_pairs.md` with a measured verdict (FAIL: no channel frame of that type sits on that kind of ground; WARN: only one does, or our light-dark range or accent is outside the channels' 10th-90th percentile for that type). The Designer looks at the pair sheet, not at our frames alone, and writes in six_channel_check.md for every shot: "would ours sit in <channel>'s video next to that frame? yes / no, because ...". A "no" is a FIX even when every script passes. The pair sheet goes to Sam with the look sheet.
