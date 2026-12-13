# Six-channel playbook (read FIRST, before planning any shot)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

Sam, 3 Dec 2026: "I feel like I have been repeating the same thing regarding us following the 6 channels but it seems like this instruction keep on getting missed." And: "It's better to write the rules which imitates the channel structure which we are trying to achieve. Check your rules again and make them full proof."

Our frames are built the way Vox, Johnny Harris, PolyMatter, Search Party, Phil Edwards and Howtown build theirs. **The reference is `CHANNEL_GRAMMAR.md`**: for every shot type it gives what the channels put in the ground, the middle and the front, with measured shares and their own examples (channel, video, time), and the act-level mix our act must match within a band. This page is only the entry point. (Rewritten 3 Dec 2026; the earlier nine-point list is replaced by the grammar, see RULES_AUDIT_2026-12-03.md.)

## Read in this order
1. `CHANNEL_GRAMMAR.md` (the measured grammar: sections 1-3).
2. `TOOLBOX.md` (the few hard rules, then the toolbox of devices).
3. `WORKFLOW_GUARDS.md`, then your role file (DIRECTOR / DESIGNER / EDITOR) and `DIRECTOR_NOTES.md`.

## When the grammar is applied (three times per act)
1. **Director plan:** every shot names its shot type, copies that type's ground / middle / front from CHANNEL_GRAMMAR section 1, and names the channel example it follows (its *reference pair*). Our own real sources fill it.
2. **Stills / look sheet:** `scripts/preflight.sh` measures the act against the grammar (ground mix and attested grounds, shot-type mix, colour) and the Designer writes `six_channel_check.md` with the reference pair per shot; PASS only if our frame would sit in that channel's video.
3. **The render:** the same reference pairs on the moving cut, plus the channels' joins and motion (CHANNEL_GRAMMAR "Joins and motion": hard cuts by default, slow dissolves to change worlds, designed transitions only at act turns; held grounds that build every 2-5 s, camera travel up to ~2% of the frame width a second, marks that pop in 3-6 frames or draw over 2-9 s; marks leave before the cut, TOOLBOX hard rule 5). *(Rewritten (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md); was "one move per shot, entrances 0.6-0.9 s".)*

## The eleven grammar rules (full text and numbers in CHANNEL_GRAMMAR section 3)
1. A document sits as the channels place it: the page fills the frame or lies on a real sheet or desk, crisp, one phrase marked.
2. A place is its own footage or photo, full frame.
3. Data is built on footage, cream paper, or a saturated field with a grid, one value per beat.
4. Words stand on a near-black panel or on the page they come from.
5. A mechanism is drawn in its world, one diagram held and built a piece per sentence.
6. An object is a thing in the hand or under light: on a real tabletop or paper, or in a window on black.
7. Pictures carry the act: 51-81% picture grounds, paper 5-35%, a colour field at most 19% and one shot at a time.
8. The act's shot types sit inside the channels' bands; at least 5 types.
9. Colour as the vivid channels use it: real darks and lights, a strong accent in at least a quarter of frames, at most 15% dull frames.
10. Every shot has a reference pair (the closest channel frame) and passes only if it would sit in that channel's video.
11. A picture is used once per episode: a repeat only when the story returns to that very document, person, object or place, declared with its reason; stock never repeats (Sam, 4 Dec 2026; TOOLBOX hard rule 7, episode-repeat-check.py).

Text stays crisp, never textured; honest tags; no on-screen credits; real sources first (TOOLBOX hard rules).

## Specific, named, placed (gap study, 6 Dec 2026)
The channels' frames are this story's own things: the named person with a name chip, the year on a date stamp, the place on a satellite ground, archive before stock. Ours fell short most on generic stock (act 1 43%, act 2 27% against their ~10%). Rules and checks: TOOLBOX "Names, dates, maps, stock"; preflight runs specificity-check, footage-res-check and devices-check. Acts 1-2 of WCL-E02 are locked and get the retrofit after act 3 (Sam: "Later, after act 3").
