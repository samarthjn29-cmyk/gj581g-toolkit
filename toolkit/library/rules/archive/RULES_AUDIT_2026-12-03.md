# Rules audit, 3 Dec 2026 (channel grammar)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

Sam, 3 Dec 2026: "It's better to write the rules which imitates the channel structure which we are trying to achieve. Check your rules again and make them full proof."

Every rule file and the look scripts were read against `CHANNEL_GRAMMAR.md` (the six channels, measured on 688 frames). Line numbers are those of the files **before** this audit (git HEAD of 3 Dec 2026). Kinds: **ok** checked, no problem; **gap** something the rules did not cover; **C** contradiction (two rules, or a rule and the channels, disagree), **L** loophole (a cheap build passes the rule while missing its point), **S** stale (refers to an old theme, number or practice).
Resolutions: **KEEP**; **REWRITE** (now points at the grammar); **SUPERSEDED** (kept as history with date and reason; STYLE_GUIDE and the notes log are never deleted from).

| # | File | Line | Kind | Problem | Resolution |
|---|---|---|---|---|---|
| 1 | SIX_CHANNEL_PLAYBOOK.md | 14 | C | "Grounds are pictures ... >=60%" and "plain colour only for data, with a grid": right direction but a counted prohibition, not the channels' grammar; "real paper with grain" listed as material. | REWRITE: playbook is now the short entry page; grounds per shot type and act bands in CHANNEL_GRAMMAR (picture 51-81%, paper 5-35%, field 0-19%). |
| 2 | SIX_CHANNEL_PLAYBOOK.md | 14 | L | "real paper with grain and light fall-off" counted as material, so empty textured paper passed. | REWRITE: texture never changes a ground's class (paper is paper). Checked by ground-mix-check. |
| 3 | SIX_CHANNEL_PLAYBOOK.md | 19 | L | "one lit phrase on a dimmed page" kept the page-dimming habit that produced beige mud. | REWRITE: the page stays crisp; the phrase gets a highlighter or colour box (grammar 1, document). |
| 4 | SIX_CHANNEL_PLAYBOOK.md | 21 | C | "No frame is one beige ... tint" and "the test is would this sit in a Vox video" without numbers; measured channels show 16-51% of their own frames would fail a zero-dull rule. | REWRITE: colour measured on the channels; gate = vivid end (dull <= 15%, accent >= 25%). |
| 5 | TOOLBOX.md | 13 (7b) | L | "every ground built from the shot's own material (the document pale behind its card, ... real paper with grain)" let pale pages and textured stock pass as material. | SUPERSEDED (7b): replaced by the grammar's per-shot-type grounds. |
| 6 | TOOLBOX.md | 14 (7d) | C | "Johnny Harris and Search Party put a map behind most shots": measured, map or satellite is 14% of Search Party's and 43% of Johnny Harris's frames (most of it his simulation), 13% pooled. Also counted shots, not screen time. | REWRITE (7d -> Grounds): bands by screen time from the measured families; map is the stage for map shots and returns when the act names places. |
| 7 | TOOLBOX.md | 14 (7d) | L | "paper desks only under documents" while Vox puts every chart on cream paper (34% of data frames) and Howtown/Phil Edwards put drawings and objects on paper. | REWRITE: paper is a channel ground for documents, data, mechanisms and objects (grammar F); not for footage, places or people. |
| 8 | TOOLBOX.md | 15 (7c) | C | "no more than 3 shots in a row in one family" and "accent in a quarter of frames": numbers not tied to the channels. | KEEP the numbers, now justified: channels' family runs 16-26 s (our 3 tiles ~15 s); accent >= 30 in 39% of channel frames (PE 12%, SP 68%). REWRITE text to cite the grammar; dull frames <= 15% added. |
| 9 | TOOLBOX.md | 12, 16 | S | Hard rules numbered 7a, 7b, 7d, 7c, 7 out of order. | REWRITE: hard rules 1-8 unchanged in substance (7a -> 8); look rules moved under "The look, by the grammar". |
| 10 | TOOLBOX.md | 19-20 | L | Toolbox item "page/plate pale behind its diagram, the photo's own blur, lit desk with real paper" (cheapest route: pale page + paper). | REWRITE: toolbox lists channel devices; grounds come from the grammar. |
| 11 | DESIGNER.md | 49-51 (1, 1a, 1b) | L | Six-channel check judged "picture behind the subject" and "vivid" by prohibition; no comparison with an actual channel frame. | REWRITE: reference-pair check: shot type, closest channel frame (grammar 1), ground/middle/front compared, PASS only if ours would sit in that video; preflight requires the column. |
| 12 | DESIGNER.md | 28 | C | Harmony "60/30/10, colour fields in one family" vs playbook vivid. | REWRITE: keeps the two-story-colours and clash rules; brightness and accent follow the grammar. |
| 13 | DESIGNER.md | 18 | S | Reads `src/themes/warmGraphite.ts` for LOK-009 (episode 1 theme). | REWRITE: the act's theme file; CHANNEL_GRAMMAR first. |
| 14 | STYLE_GUIDE.md | 10 | S/C | "Default: warm graphite ... at most 40% of an act" (theme canvas as default ground) vs channels' colour fields at 4% (0-11). | SUPERSEDED: no default ground; theme canvas is a colour field, band 0-19%. |
| 15 | STYLE_GUIDE.md | 11-12 | C | "places on lit period maps; a person as a blur ground" vs channels: places on their own footage (100%), people on own footage/photo (86-100%). | SUPERSEDED (pointer to grammar 1). |
| 16 | STYLE_GUIDE.md | 13 | ok | No ground three shots running; 4+ grounds an act. | KEEP; consistent with channels' ground holds (median 10 s) and 1.4-7.6 changes a minute. |
| 17 | STYLE_GUIDE.md | 40 | C | 60/30/10, "at most 10% colour", ground "cream or graphite". | SUPERSEDED: grounds are pictures 66%; colour measured as accent share and L* range. |
| 18 | STYLE_GUIDE.md | 44-46 | C | "Colour fields are one warm family" (the "one warm family" that made frames one colour). | SUPERSEDED: channels' fields are saturated house colours with a grid, behind data only. |
| 19 | STYLE_GUIDE.md | 50 | C | Footage and photos graded part-way to the palette, lower saturation. | SUPERSEDED: channels leave archive in its own colour and grade footage naturally (study; look lift B already replaced it). |
| 20 | STYLE_GUIDE.md | 59 | S | "warm grade" on every act. | REWRITE (amended): the finish is LiftFinish; no grade greys an accent or tints a frame one colour. |
| 21 | STYLE_GUIDE.md | 78 | C | Page grounds rotate through "a colour field from the act's family, the blurred page itself, a dimmed period picture". | SUPERSEDED: documents sit on their page (49%), a sheet or desk (24%), footage (12%), black (7%); colour field = WARN (Howtown only); blurred page and dimmed picture not attested (FAIL). |
| 22 | STYLE_GUIDE.md | 81 | C | Art plate under a page, "softened 0.4-0.5" (a dimmed plate). | REWRITE (amended): attested once (Howtown, Brain rot 1:08) at full strength; WARN in the check. |
| 23 | STYLE_GUIDE.md | 86 | C | "Art plates are the default ground"; under evidence softened art; under data "the theme's textured canvas only". | SUPERSEDED: art is 1% of channel grounds; data takes footage, cream paper or a gridded field. |
| 24 | STYLE_GUIDE.md | 95 | L | "Texture on every frame: grounds carry Texturelabs paper or grunge" made textured empty stock count as a rich ground. | SUPERSEDED: texture never changes a ground's class. |
| 25 | STYLE_GUIDE.md | 116 | C | Forest dark green canvas "about a third of each act" as the science stage vs colour field band 0-19%. | REWRITE (amended): the dark stage is a near-black panel (0-24%) or the mechanism's own world. |
| 26 | STYLE_GUIDE.md | 121 | C | "3-6 plates an act" vs TOOLBOX hard rule 4 (drawn about 15%). | KEEP with note: plates count in the drawn share; shot-mix-check reports it. |
| 27 | STYLE_GUIDE.md | 129 | C | Dim/night/veil states "stay in the act's warm family". | SUPERSEDED: dim states keep real darks (near-black). Light-source half kept. |
| 28 | STYLE_GUIDE.md | 141 (F) | C | "One phrase lit; the rest dims about 40%" vs "pages crisp, never dimmed" (STYLE_GUIDE line 3). | SUPERSEDED: page crisp; highlighter or colour box on the phrase. |
| 29 | STYLE_GUIDE.md | 151 | C/L | Blur grounds up to 5 an act; the channels had none in 571 sampled frames. | KEEP the cap, amended: blur copy attested only for a person/archival card (Search Party) and an object (PolyMatter): WARN each, FAIL under a document. |
| 30 | STYLE_GUIDE.md | 3 | ok | Dimming rules superseded where they make a frame dull. | KEEP and extended: order of authority, grammar first. |
| 31 | DIRECTOR.md | 3-4 | L | Header named "device" only; colour plan "No dull frames" as prohibition. | REWRITE: shot type + reference pair + grammar ground/middle/front; colour plan imitates the vivid channels with numbers. |
| 32 | DIRECTOR.md | 88 | L | Texture placement "ground: ... the subject's own document pale and large". | REWRITE (amended): texture never changes ground class; documents crisp on their page/sheet/desk. |
| 33 | DIRECTOR.md | 102 | C | Ensemble colours "in one warm, low-contrast range". | SUPERSEDED in part: pieces keep their colours and the frame its full light-to-dark range; badge-shape rule kept. |
| 34 | DIRECTOR.md | 151 (27) | gap | "Each shot names its channel element" without a measured target. | REWRITE: names shot type, reference pair and element. |
| 35 | DIRECTOR.md | 79 | ok | Cut-out graded part-way to its world (compositing, not palette grading). | KEEP: integration of a cut-out, not a palette tint. |
| 36 | DIRECTOR_NOTES.md | 42 | L | "lies on its own source, pale and large (opacity 0.06-0.2)". | SUPERSEDED (note added; history kept). |
| 37 | DIRECTOR_NOTES.md | 44 | L | "a lit card or desk: a coloured ground always carries texture" (textured colour card passes as material). | SUPERSEDED (same note). |
| 38 | DIRECTOR_NOTES.md | 47 | S | "graphite <= 40%". | SUPERSEDED (same note): colour field band from the grammar. |
| 39 | ENERGY.md | 27 (7) | C | Studio Cream canvas for diagram, chip and data shots. | SUPERSEDED: those shot types take the grammar's grounds. |
| 40 | WORKFLOW_GUARDS.md | 21, 27 | L | Guards listed prohibitions (TOOLBOX 7d 60%/20%). | REWRITE: guards point at grammar bands and checks; new meta-rule (rules written as "channels do X (measured), we do X within band Y, checked by Z"). |
| 41 | WORKFLOW_GUARDS.md | 33 | L | Kit pieces "material grounds, pale-page ground". | REWRITE: grammar grounds per shot type, page filling the frame. |
| 42 | AGENT_BRIEFS.md | 17 | L | "grounds from material (no plain colour)"; briefs carried ad-hoc examples ("bold coloured paper") that builds copied. | REWRITE: briefs quote the grammar and its channel examples only; reading list adds CHANNEL_GRAMMAR. |
| 43 | scripts/ground-mix-check.py | all | L | Classified shots as PICTURE/DESK/COLOUR by count of shots; any `srcId` on a ground counted as picture; no link from shot type to ground. | REWRITE: shot type + ground class per shot, family shares by screen time vs measured bands, attested (type, ground) pairs, field never twice running, ground changes a minute. |
| 44 | scripts/ground-check.mjs | 8, 25, 40 | L/S | A dark paper of any colour counted as "desk", so coloured stock passed as a varied ground; graphite cap 40%. | REWRITE: colour stocks count as "field:<stock>"; the 40% cap is now a note, the share judged by ground-mix-check (field <= 19%). Run and blur caps kept. |
| 45 | scripts/colour-range-check.py | 41 | C | FLAT flagged every saturated colour field (PolyMatter red chart field: 18/18 frames); zero dull frames allowed while the vivid channels run 6-22%. | KEEP thresholds; a field with accent >= 30 is not FLAT; act gate dull <= 15% (justified on the channels). |
| 46 | scripts/preflight.sh | - | L | No shot-type check; six_channel_check.md could pass with no comparison to a channel frame. | REWRITE: adds shot-mix-check.py; requires the reference-pair column. |
| 47 | beat-routing.md | - | gap | Components had no channel shot type. | REWRITE: "Shot types" section and `shotType` / `groundClass` overrides. |
| 48 | SOUND.md, EDITOR.md, EXPERT.md, FIRST_VIEWER.md, REVIEW_SCORECARD.md, CREATIVE_DIRECTOR.md | - | ok | No look rule that conflicts with the grammar. | KEEP. |

**Counts (48 rows):** contradictions 20, loopholes 17, stale 5, gaps 2, checked and fine 4 (a row with two kinds is counted by its first). Resolutions: REWRITE 24 (now points at the grammar), SUPERSEDED 16 (kept as history with date and reason), KEEP 8 (4 with an amendment or note).

## What changed in the checks
- `ground-mix-check.py`: rewritten against the grammar (bands, attested pairs, field runs, ground changes a minute).
- `shot-mix-check.py` (new): shot-type shares against the grammar; drawn-plate share; at least 5 types.
- `grammar.py` (new): shared component -> shot type and ground -> ground class maps; bands in `data/channel_grammar_bands.json`.
- `colour-range-check.py`: thresholds kept and justified on the channels; saturated field not FLAT; dull <= 15% act gate.
- `ground-check.mjs`: colour stocks counted as fields; graphite cap now a note.
- `preflight.sh`: runs shot-mix-check; requires the reference-pair column; broken-pipe noise removed.
- Unchanged and justified on channel frames: `ground-flat-check.py` (channels 5% PLAIN), `frame-fill-check.py` (channels 7% SPARSE), `marks-check.py`, `repeat-check.mjs`.

## Follow-up: alignment audit (3 Dec 2026, later)
An independent alignment audit read every rule file, check, skill, scheduled task and memory preference against this rulebook, red-teamed the JSON checks with five synthetic acts (all five passed every JSON-stage check before the fixes), and closed the loopholes it found. Its table, red-team results, proposed skill edits, task prompts and Sam's open decisions are in `ALIGNMENT_AUDIT_2026-12-03.md`.
