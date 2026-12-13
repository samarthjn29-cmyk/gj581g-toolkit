# Channel rulebook: the rules every film shares

**Rulebook version:** v9-2026-12-13

**Read this first, every thread, every film, every chapter. Then read the film's style sheet** in `rules/films/`
(`WCL-FILM_STYLE.md`, `THREE-TAXES_STYLE.md`, ...). Together they are the only rules. Each rule here carries its date,
where it came from and what checks it. Where sources disagreed, Sam's newest words won and the loser is listed in
section Z so nobody follows it by accident.

**Two layers** (Sam, 13 Dec 2026, "Yes." to one channel rulebook plus a short style sheet per film):
- **This file** holds what every film shares: process and gates, motion and cuts, pacing, sound, script voice, sourcing
  and credits, the watch in motion, and the rule-change protocol. A fix learned once (hard cuts by default) reaches
  every film.
- **A film's style sheet** holds that film's own look: palette, print styles, grounds, light, type, signature moves,
  through-lines, music. It may override a rule here **only in its "Overrides" table**, naming the rule ID, the new value
  and Sam's words. Anything not overridden there follows this file.

Why it exists (Sam, 13 Dec 2026: "Why are we breaking rules in our process? ... It has started to feel like we are going
backwards"): the rules lived in about 130 files, skills, board decisions and memory. Sam's 8 Dec "hard cuts by default"
was missed, a new variety check then demanded transitions on half the cuts, and the WCL chapter 5 v3 draft came back
with dust, sideways wipes, tilted cards, late underlines and long pauses. Two layers, a change protocol (section 0) and
a watch in motion (section G) are the fix.

**Order of authority.** (1) What Sam says in the current thread. (2) The film's style sheet, only where its Overrides
table says so. (3) This rulebook. (4) The film's style sheet for everything this file leaves to it.

**If a rule is not in this rulebook or the film's style sheet, it is not a rule** (Sam, 13 Dec 2026: "Yes."). Skills,
older rule files (`WCL_FILM_HARMONY.md`, `PICTURE_STORY_FIRST.md`, `VARIETY.md`, `SCRIPT.md`, `CHANNEL_GRAMMAR.md`,
`STYLE_GUIDE.md`, `TOOLBOX.md`, `ENERGY.md`, `LINOCUT_STYLE.md`, the role briefs), studies, the board's standing
decisions and memory are how-to, measurements and history. Use them for how to do something; never follow a line from
them that these two files don't carry. If one looks like a rule worth keeping, bring it in through protocol 0.

**Recorded in every build.** A builder's chapter meta carries `"film": "<FILM>"`, `"rulebook": "<this version>"` and
`"style_sheet": "<the style sheet's version>"`. `doc-gate.sh` D0 fails a chapter built against older versions.

**Copies.** Master: toolkit `library/rules/CHANNEL_RULEBOOK.md` and `library/rules/films/*_STYLE.md`. Project copies in
`/mnt/project-files/knowledge/styles/` with the same names; refresh them whenever the master changes.

Rule format: **ID. Rule.** *(date, source; check)*. "Sam" means his own words; "board" means `claude/PRODUCTION.md`
standing decisions or `BOARD_DECISIONS_ARCHIVE.md`. Many rules were first written for Where Colour Lives (WCL); they
are channel rules because Sam's words were about how our videos should look, not about that film's look.

---

## 0. Changing a rule (the protocol)

0.1 **No rule is adopted outside the two layers.** A new ask from Sam, a study finding, a review note or a gate idea
becomes a rule only when it is written here or in a style sheet, with its date and source, and that file's version line
is bumped. *(13 Dec 2026, Sam's "Yes." to the coordinator's fix)*

0.2 **Which layer?** If it is about how our videos work (process, motion, cuts, pacing, sound, script, sources), it goes
here. If it is about one film's look, it goes in that film's style sheet. If unsure, ask Sam in the same card as 0.3.

0.3 **Check before adopting.** Search this file and the film's style sheet for every rule the new one touches (same
subject, same check, same shot type). For each: compatible, narrows it, or contradicts it.

0.4 **A contradiction goes to Sam, never silently overrides.** Put the choice to Sam in one decision card that quotes both
rules (with dates) and recommends one. Until he answers, the standing rule holds. Passing an ask on to another thread
counts as adopting it: the same check applies. *(13 Dec 2026; the 13 Dec variety check overrode the 8 Dec hard-cut rule
this way)*

0.5 **Write the loser down.** When a rule replaces another, move the old one to section Z (or the style sheet's
Superseded list) with the date and reason, and change the check that enforced it in the same commit. A check that still
enforces a superseded rule is a bug.

0.6 **One commit, all places.** The rule, its check, the project copy and any skill text that repeats it change together.
Skills and studies point to these files; they do not restate a rule in other words.

0.7 **Approved videos stay as they are.** A new rule applies from the next build and never reopens an approved cut unless
Sam reopens it. *(11 Dec 2026, Sam on WCL ch4 v8: "It's approved.")*

0.8 **A new film's style sheet, in three steps** (Sam, 13 Dec 2026: "Yes."):
  1. **When the script is final:** open a skeleton sheet from `films/_TEMPLATE_STYLE.md` with the film's mood, the period
     it covers and the kinds of picture it will need (the script says what the film has to show).
  2. **Before the first beat sheet:** a style test of 4-6 frames in motion, shown beside frames from our other films so
     Sam can see it is distinct. Sam's pick locks the palette, print styles, grounds, type and signature moves into the
     sheet (version v1). No beat sheet before this.
  3. **When the first chapter is approved:** the sheet is frozen. Any later change goes through this protocol (0.3-0.5),
     so it reaches Sam as a choice and can't drift.

0.9 **Who keeps the rules** (Sam, 13 Dec 2026: "Yes."). The thread that hears Sam's decision writes it in, through this
protocol, in the same session. Every Monday the **rulebook keeper** step of the Creative Director sweep checks that
nothing slipped:
  1. Sam's decisions from the past week (board standing decisions, activity log, toolkit commits) are each in the rulebook
     or a style sheet; a missing one is listed with the words and date.
  2. The project copies in `knowledge/styles/` match the toolkit's main branch; a stale copy is re-copied from main (the
     only change the keeper makes itself).
  3. Rule pull requests left unmerged, and chapter METAs built on an older rulebook or style-sheet version, are listed.
  4. Two rules that now contradict each other are listed as a clash.
The keeper never writes or changes a rule. Its findings go to Sam in the sweep's summary; each fix he picks goes through
0.3-0.6.

---

## A. Process: the order of work for every chapter

A1. **Delivery brief before Gate 0** (one question, the answer and its limit, what the viewer learns in order, why they
care, length, scope); Sam approves it. *(8 Dec 2026, board)*

A2. **Beat sheet before any code.** One row per script line: the line, what the viewer must feel or understand, the ONE
picture, its job, its **"what changes" verb** (falls, tears, pours, plots...), how it arrives (cut, or a motivated carry
from section T), the layers it is built from (P5), and the sound beside it. Lines grouped into 3-5 movements. Sam
approves it before any build. The beat sheet is also saved as data (`plan.json`: one row per shot with id, type,
planned length, job, changes, layers, label, files, real_share) and passes `rules-check.py plan.json --plan` (D30-D33)
before Sam sees it, so a plan that breaks a rule never reaches him. After the render, `plan-merge.py` copies the plan into
META, so the plan is the one source. From chapter 7 the plan is also the edit: each row gains how it is drawn (`recipe`,
`params`, optional `at` anchor, `transition_in`, `sfx`), shots start at their lines rather than at typed times, and
`film_engine.py` builds from it (D1). *(11 Dec,
PICTURE_STORY_FIRST A1; 13 Dec, Sam via VARIETY 1; check: D33)*

A3. **Every shot has a stated job;** a shot that repeats the job before it is cut (check: D33). Shot count comes from the beats, not
from pace targets. *(11 Dec, PICTURE_STORY_FIRST A2-A3)*

A4. **One key image and one payoff per chapter;** the emotional peak is one continuous set piece. *(11 Dec, A4)*

A5. **Stills before render.** No render before Sam has seen the frame sheet. No new style or new move is rendered before
Sam approves its stills, each shown beside a frame from an approved chapter of the same film. New moves also get a short
moves reel (in motion, with voice). *(8 Dec, Sam: "Do not render a video before showing me the frame sheet"; 11 Dec A11;
13 Dec)*

A5a. **The Sam reviewer before Sam sees stills.** After your own frame review (A6), a fresh, light reviewer (Sonnet, no
build context) judges each still only against Sam's taste board (`rules/taste/TASTE_BOARD.json`, sheets in
`/mnt/project-files/taste/board/`): PASS, FLAG (weaker than a kept frame) or REJECT (looks like a rejected frame or breaks
a never line). Run the free text pass on the plan first. Every REJECT and FLAG is fixed or answered before the card; the
card says how many passed, flagged and were thrown out. The reviewer never approves for Sam. How-to and the brief:
`rules/taste/SAM_REVIEWER.md`. *(13 Dec 2026, Sam: "How will you get my taste? A lot of the things that you do i have to
change it. My taste defines the quality which i want to see." and "build it."; check: D40 taste-gate.py)*

A5b. **Sam's verdicts go on the board.** Each frame Sam approves or rejects, and each mark on the reference page, becomes
a `TASTE_BOARD.json` entry with his words verbatim, in the same session; the board version is bumped and the sheets
rebuilt. Reference frames shown to Sam are only frames we can make with our tools and real material. *(13 Dec 2026,
Sam: "Just because i like something doesn't mean you can create it.")*

A6. **Review every frame yourself before sending,** at full size, one verdict line per shot. *(11 Dec, C9)*

A7. **The gate is a floor, not the goal.** Never change a picture only to pass a measure; fix the cause or cut the shot.
*(11 Dec, B7)*

A8. **Gate, then watch, then reviewer, then Sam.** `doc-gate.sh` D0-D33 must pass (section G). Then an independent
reviewer (a fresh agent that has seen nothing of the build) watches the cut; every finding, taste notes included, is
fixed or answered. Only then does anything go to Sam. *(8-13 Dec; 11 Dec C10)*

A9. **A voice-only cut is labelled "picture draft, no sound"**, never sent as near-final. *(11 Dec, D12)*

A10. **Never fix a frame on its own.** A fix applies a rule or changes one (protocol 0) so it lands in every frame.
*(8 Dec, Sam: "whatever problem gets solved at individual frame level should be solved by considering the overall look
of the video")*

A11. **Long threads:** write the hand-off and continue in a fresh thread rather than rushing. *(11 Dec, D14)*

A12. **Improvement never stops:** each chapter is built with the latest rules; the weekly documentary watch, the Monday
creative sweep and the monthly film measure feed ideas in, through protocol 0. *(9 Dec, Sam)*

---

## P. Picture: what goes on screen

P1. **Real material first, about 70-80% of screen time:** real paintings, prints, photos, documents, objects, maps and
free footage. Order for any shot: real archive > free footage > licensed or commissioned illustration (people and
places with no archive picture; credited in the description, registry row) > our own built reconstruction (objects,
mechanisms and diagrams only) > AI image (last resort, reason written in `ai/CREDITS.md`, always labelled and printed
in the film's own look). A diagram drawn over a real plate counts by its META `real_share`.
Science chapters (META `"science": true`), where mechanisms need diagrams, have a 50% floor. *(8 Dec 2026, Sam: "AI
images will always be the last resort"; 13 Dec 2026, Sam picked "Science chapters 50%"; check: D30, floors from the
style sheet's `real_min` / `real_min_science`, defaults 70% / 50%)*

P2. **Every shot is one shot type** from the style sheet's list (WCL: place, document, portrait/painting, object,
reconstruction, diagram, quote card, chapter card). *(8 Dec; check: D1)*

P3. **The picture matches the line:** date, place and subject. A later picture only with a label that says so. Every
real picture carries a dated source label (or TODAY). *(11 Dec, A5; 9 Dec v6 review rules; check: D31)*

P4. **No placeholders; unverified facts never on screen;** a removed claim is reported to Sam. Every number on screen
(cards, captions, chart and diagram text) is said near its shot or stands in the fact-check rows. *(11 Dec, B6, B8;
13 Dec 2026, Sam: "If something can improve our workflow then use it"; check: D36)*

P5. **Every shot is hero quality.** Built in layers (foreground / subject / background), lit with real falloff, soft cast
shadows, subtle depth of field, parallax when the camera moves, and something acting in it. Vary the intensity, not the
quality; peaks get the biggest moves. *(13 Dec 2026, Sam: "Apply this going forward."; kit: `gate2/doc_layers.py`;
check: D33 reads the layers the beat sheet planned; the watch-through D28 confirms them by eye)*

P6. **Put the viewer somewhere:** real places and people, sourced assets for rooms, streets and hands, instead of
ideas floating on a ground. **Code does the moving, marking and laying out, and draws only diagrams, mechanisms and
type; it never draws people, places or other living or organic things.** Those come from real archive scans, or,
where none exists, licensed or commissioned illustration *(13 Dec 2026, Sam picked "Yes, as proposed": code is good at
geometry, type and motion, weak at drawing living things, which is why built frames like the type tray looked cheap)*. Diagrams look drawn (varied line weight, hand wobble, ink texture), not coded. Fewer repeated
portraits. *(13 Dec, Sam via the picture bar)*

P7. **Prints, pages and screens stay full-frame and straight.** No tilted "card on a table". A sheet may lie on a ground
with a shadow, square to the frame. *(13 Dec, Sam on WCL ch5 v3; check: D27 W3)*

P8. **Every shot brings something new:** a new picture, crop or idea. No repeated frame; a callback is a new crop or
framing; a through-line return adds one new piece. *(9 Dec, Sam: "don't use dull pictures and don't repeat frames";
checks: D19, D25 V1-V2)*

P9. **Never dull:** at most 15% of a chapter's made frames FLAT / ONE-TONE / NO-ACCENT; diagrams are solid sheets of
colour; a dull real picture is replaced by a richer real one where one exists. Few text cards (at most 15% of time, 20 s
apart). *(3 and 9 Dec; checks: D20, D21)*

P10. **Named colours are shown.** When the narration names a colour, that colour is on screen at its word. *(13 Dec,
Sam on WCL ch5 v3; check: D27 W6)*

P11. **Ideas that name parts or a process are animated diagrams,** parts arriving on the word that names them; unknown
parts stay hidden until the film reaches them. About once a chapter, a demonstration works on the viewer while they
watch, with no instruction to do anything. *(8-10 Dec)*

P12. **Cut-outs are whole and checked by machine** (`cutout-edge-check.py`); a person's mask is hand-checked once and
saved. *(8-9 Dec)*

P13. **Never a photo of a place, book, person or article alone** on screen: pair it with words, narration or motion
beside it. *(preferences)*

---

## S. Look, variety and harmony (shared limits; the look itself is in the style sheet)

S1. **Each film keeps its own style.** Every new move, transition or effect is made in that film's look (its style sheet);
one that needs an outside look is redrawn in house style or dropped. *(13 Dec 2026, Sam: "Every video can have its unique
style but always make sure that that unique style doesn't go away when we introduce new creative ways."; check: D26 +
side-by-side at the still check)*

S2. **Each chapter adds 2+ moves new to the film** and does not reuse the previous chapter's signature move; logged in the
film's moves ledger when the chapter is approved. *(13 Dec 2026, Sam; check: D25 V6)*

S3. **Grounds vary:** no more than 4 shots in a row on the same ground class (dark / paper / cyan / photo). *(23 Nov,
13 Dec; check: D25 V3)*

S4. **Calm colour:** at most 3 colour families per frame (4 where colour is the subject), loud pixels at most 25%.
*(26 Nov 2026, Sam: "colors on our videos should not feel too much"; check: D26)*

S5. **One label per shot.** The source/date tag is the label; credits and licence names go to the description, except
where a licence requires a tab (CC BY). Honesty tags (TODAY, RECONSTRUCTION, AI RECONSTRUCTION) stay. No tag naming an
art style. *(30 Nov; preferences; 11 Dec WCL ch4 v8: "one label per shot"; check: D3)*

---

## M. Motion and camera

M1. **Never idle:** no picture shot with more than 2.5 s where nothing moves (cards 4 s); a chapter idle at most 35%; at
most a third of shots with nothing moving. Motion comes from moves, drifts, sways, arrivals and things acting.
*(10 Dec, Sam: "the objects on some frames just sit idle which looks weird"; checks: D22, D25 V4)*

M2. **Never the same move:** push-ins plus detail inserts at most 30% of picture shots, never two in a row, detail
inserts at most 1 a minute, at least 4 kinds of move a chapter. *(10 Dec, Sam; check: D23)*

M3. **One camera move per shot,** scale change within 10%, shift within 15%, never a rotation; tilts vertical only; maps
may fly (up to 1.8x); aim for 20%+ locked shots; the camera never crops past a picture's edge. *(8-9 Dec; check: D9)*

M4. **No flying particles:** no dust, motes, floating fibres or specks drifting across a frame. *(13 Dec 2026, Sam on WCL
ch5 v3; check: D27 W2)*

M5. **No light sweeps** (diagonal glints across pictures): never. *(10 Dec, Sam: "Don't do it going forward."; checks:
D24, D27 W1)*

M6. **A push settles on its stressed word;** a strange picture arrives 0.5-1.5 s before the words that explain it.
*(8-10 Dec)*

---

## T. Cuts and transitions

T1. **Hard cuts by default,** on the narrator's phrase breaks, with the eye trace held (the next shot's point of interest
within about 15% of the last one's, or a shape carried across the cut). *(3 Dec preference: "hard cuts by default"; 8 Dec,
Sam adopted study F; checks: D2, D25 V5)*

T2. **A non-cut join must be motivated:** a match cut or metamorphosis where a shape carries across, a black breath before
a new place or a big turn, or a dissolve only for time passing. Print-family moves (iris, halftone, ink) only as such a
carry. *(8 Dec; 13 Dec, Sam: "We need better transitions"; check: D25 V5)*

T3. **At most 1 in 4 cuts is a transition, and never the same kind twice in a row.** *(13 Dec 2026, Sam chose "Hard cuts, few better carries"; check: D25 V5)*

T4. **Nothing sweeps.** No wipe, slide, push, tear, whip, lift or laid-print move across the frame, at a cut or inside a
shot. A style sheet may name one signature exception (WCL: the Dalton-vision line). *(13 Dec 2026, Sam: "We are using only
one type of transition which is going from left to right and it doesn't look good."; checks: D25 V5, D27 W1)*

T5. **Bursts** (~8 cuts at ~0.14 s) at most once every few minutes, on a line about many things. *(9 Dec)*

---

## X. Text, quotes and underlines

X1. **Reading time:** text visible at least max(3 s, words/3 + 1 s); lower thirds max(2 s, words/3 + 0.8 s), start
0.4 s after the cut, end 0.3 s before it; inside the 5% safe area; never two of lower third / quote card / chapter card /
pull quote / big number at once; text only fades or is printed in, no slides, bounces or typewriters. *(8 Dec D4-D8)*

X2. **Quotes are underlined word by word as the voice reads them,** in the film's marking colour (style sheet `marking_rgb`), along each line's own
baseline, in reading order: start within 0.35 s of the first word, end within 0.5 s of the last. Card words arrive one by
one as said. Each synced item is recorded in the meta (`"kind": "underline"` or `"anim": "words"`, `"box"`, `"spoken"`).
*(9 Dec; 13 Dec, Sam on WCL ch5 v3; check: D27 W5)*

X3. **A page shows the answer only when the narration gives it;** the source tab never sits on type; captions say what is
on screen now. *(9 Dec v6 review rules)*

X4. **Narration is not burned in:** English subtitles for every video, in the captions file. *(preferences)*

---

## R. Pacing, rhythm and attention

R1. **Pauses about 0.6 s at most** between sentences; longer only for a planned breath (meta `"breath": true`) or a
chapter card. *(13 Dec 2026, Sam on WCL ch5 v3: long pauses trimmed; check: D27 W4, cap 0.65 s so the 160 wpm pacer's
0.63 s sentence gap passes)*

R2. **No black waits:** a card's words start within about 0.3 s of the cut. *(9 Dec)*

R3. **Story shots average 3-5 s;** explanation chapters put 25-40% of time in held builds of 10-35 s with a new thing at
least every 5.5 s; no more than 90 s at one pace; no chapter's average over 1.5x chapter 1's. *(9 Dec, Sam: "A, B, D
now"; checks: D2c, D14, D16)*

R4. **A through-line returns at least every 6 minutes,** each time with one new piece (the style sheet names them).
*(9 Dec; check: D15)*

R5. **Attention without asking for it:** picture first, open questions with a payoff, demonstrations on the viewer's own
eyes, eye trace across cuts, J-cuts (one a minute) and a short silence before reveals, rhythm changes, specific human
things before claims, devices that grow, juxtaposition with an argument. No quizzes or pop-ups. *(10 Dec 2026, Sam: "the
attention should come without them even realising that they are paying attention")*

---

## N. Sound, voice and music

N1. **Sam's voice only,** recorded in ElevenLabs (his Samarth voice, stability 50%), paced to 160 wpm with
`tts/pace_even.py`; his audio is final; fix passages replace whole lines. *(7 Dec, 3 Dec, 9 Dec)*

N1a. **Every join in the voice is checked:** no join inside a word, no word said on both sides of a join; the voice in
the cut sits where the word file says (within about a frame). The mix script writes the voice stem as laid and its join
times. *(13 Dec 2026, Sam: "see what is actually helpful"; checks: D35, D37)*

N2. **Room tone under everything:** no digital silence anywhere in the mix. *(11 Dec WCL ch4 v6 review; check: D27 W4)*

N3. **Fewer effects:** foley on a picture's arrival in the first pause, or when something lands inside a held build (3-5
a minute); lighter bass; a brief silence at each main turn; music alone for about 3 s after the last word. *(3 Dec, 8-9 Dec)*

N4. **Music beds about 20 dB under the voice,** entering on turn lines, lifted under lines written for the ear; the beds
themselves are in the style sheet. *(9-11 Dec)*

N5. **Loudness -16 LUFS, true peak -1.5 dB.** *(check: D29)*

---

## W. Script

W1. **Plain words with rhythm:** about 20 words at most, one idea a sentence; mean 12-18 words, at most 25% of sentences
at 6 words or fewer, no run of three 4-word fragments. Flow over choppy lines. *(9 Dec 2026, Sam on LEMMiNO; 13 Dec, Sam:
a book-like, pleasant journey; check: `script-rhythm.py`)*

W2. **Per act:** one set-up-then-undercut, one primary quote read straight, 1-2 lines written for the ear. **Per film:** one
plainly stated human lesson, a braided mystery, a quotable last line, source numbers [n] on screen. *(9 Dec, SCRIPT.md)*

W3. **Storytelling counts and no retelling** (`story_metrics.py`, `repeat_check.py`). *(7 Dec, board)*

W4. **The independent fact-check passes before voicing.** *(board)*

W5. **Don't ask Sam about his own life for scripts;** write the human voice without it. *(11 Dec, Sam)*

---

## L. Sources, licences and credits

L1. **Free sources only, in order:** Pexels, Pixabay, Coverr, Mixkit (Free License clips only, licence string kept),
Videvo/Videezy last; period material from Internet Archive, Wikimedia Commons, US archives, Europeana, Wellcome. Never
paid or non-commercial archives. *(3 Dec, 8 Dec)*

L2. **Every asset has a registry row** before use; credits go in the description. *(preferences; v6 13 Dec 2026, Sam: "All of it"
to the Drive audit; check: D32, every media file the builder and the mix script open)*
  1. **Who and when:** the thread that brings an asset in adds its row in the same step it saves the file: ID, source and
     licence, path, Drive_Copy link, date. The file is named `<ID>_<slug>.<ext>` and saved in its type folder in
     `Video Reference Library` (11_Sources, 6_Sounds, 7_Music, ...). IDs are never reused or shared: the next free number
     comes from the dump, and a file named with one ID never sits on another ID's row (registry-build fails on it).
  2. **Beat sheet:** each shot's files are listed in `plan.json`, and `rules-check.py --plan` (D32) passes before Sam sees it.
  3. **Gate:** at gate start the thread dumps `Master_Asset_Registry!A1:Y` with the Sheets connector to a file
     (`REGISTRY_DUMP=`); the gate refuses a dump over 12 hours old, rebuilds `registry.json` from it, and checks the
     builder (`BUILDER=`) and the mix script (`MIX=`) against it.
  4. **After approval:** the thread appends the chapter's assets to `Episode_Usage_Log` (one row per shot, or one row
     for the chapter), and D2 applies.

L3. **Footage is never passed off as another time or place;** no modern legible text in it; a stand-in is labelled as one.
*(8-9 Dec)*

L4. **Nothing of other channels ever appears in our videos;** studies keep their clips private. *(22 Nov)*

L5. **Sam can't shoot or record assets:** never ask him to; make or gather them. *(6 Dec)*

---

## D. Delivery and housekeeping

D1. **Renders run in the cloud, in parts;** long builds resume (`SKIP_UNTIL`, `ONLY`). *(2-3 Dec, Sam)* From chapter 7
(13 Dec 2026, Sam: "If something can improve our workflow then use it"): chapters build with `scripts/film_engine.py`
from the plan (A2): each shot renders to its own cached clip, only shots whose drawing, files, length or words changed
render again, a stopped render resumes where it stopped, renders run in foreground chunks (`--budget`), at most two
render processes at once, and sound effects are placed from the plan's cues (`cues.json`), so they move with the edit.
How-to: `scripts/FILM_ENGINE.md`.

D2. **Every cut and the build files it depends on go to Drive** (the film's folder), the builder to project
`claude/tools/` and the toolkit; say up front if the device bridge is down. *(10 Dec, Sam; 11 Dec D13)* From v6 (13 Dec
2026): cuts go to `projects/<FILM>/cuts/`, the build files (builder, mix, timeline, plan.json, meta, WATCH.md) to
`projects/<FILM>/chNN/`. A file over about 7 MB can't go through the Drive connector: hand it to Sam as a project file
with the folder to drop it in, or copy it from a session on his laptop.

D3. **Where data lives.** Drive: media (Video Reference Library, the only place library files live), Sam's narration,
cuts, study captures, the registry sheet. Toolkit: code, rules, scripts, beat sheets, `registry.json`. Project files:
board, activity log, hand-offs, working drafts. Nothing else is mirrored: the Drive copies of the board and log stopped
in v6. Other channels' clips live only in `Decked out Data/studies/refs_private/` (L4). *(13 Dec 2026, Sam: "All of it")*

D4. **Weekly Drive check.** The Monday Creative Director sweep reports, and does not move: library files without an ID,
Active rows with a blank Drive_Copy, IDs or file names used twice, cuts missing from `cuts/`, approved chapters missing
from `Episode_Usage_Log`, and anything from another channel outside `refs_private`. *(13 Dec 2026, Sam: "All of it")*

---

## G. The gate and the watch in motion (nothing reaches Sam without both)

Run `CUT=<chapter cut.mp4> WORDS=<voice words.json> library/scripts/doc-gate.sh RENDER_DIR FILM_SO_FAR.mp4`. It reads
this rulebook and the film's style sheet (from the meta's `"film"`), applies the style sheet's machine overrides, and
fails on any FAIL. Paste its output in the hand-off. Every FAIL is fixed with a new picture, move or idea (A7); every
WARN is answered.

| Check | What it enforces | Script |
|---|---|---|
| D0 | built against the current rulebook and style sheet versions | doc-gate.sh |
| D1-D18, D23 | shot types, holds, labels, text timing, camera, rhythm, through-lines, pace, move variety (P2, S5, X1, M2, M3, R3, R4) | lino-doc-check.py |
| D19-D22 | no repeated frame, never dull, few cards, never idle (P8, P9, M1) | doc-picture-check.py |
| D24 | no light sweeps (M5) | doc-gate.sh |
| D25 | lookalikes, layout repeats, ground runs, stillness, hard cuts by default, new moves (P8, S2, S3, M1, T1-T4) | variety-check.py |
| D26 | colour families and loudness vs the film (S1, S4) | harmony-check.py (report) |
| **D27** | **motion watch:** sweeps (T4), particles (M4), tilted prints (P7), pauses and digital silence (R1, N2), underline sync (X2), named colours (P10); writes a frame every 0.5 s and every cut at full frame rate | motion-watch.py |
| **D28** | **every shot watched in motion and signed** in `watch/WATCH.md` (OK, or FIX + what) | motion-watch.py --signoff |
| D29 | loudness -16 LUFS (±1) and true peak at or under -1.5 dB on a mixed cut (N5); skipped for a picture draft (`DRAFT=1`) | doc-gate.sh |
| D30 | real material share of picture time at or over the floor (P1) | rules-check.py |
| D31 | every real picture has a dated label; a label far later than the spoken year is flagged (P3) | rules-check.py |
| D32 | every media file the chapter builder and mix script open has a registry row (L2); needs `BUILDER=`, `MIX=` and a fresh `REGISTRY_DUMP=`; an ID-named file must match its row | rules-check.py, registry-build.mjs |
| D33 | every shot carries its beat-sheet job, what changes and 2+ layers; no two shots in a row with one job (A2, A3, P5) | rules-check.py |
| D34 | cut scan, one ffmpeg pass: picture and sound lengths, sound present, unplanned black (FAIL); held picture, quiet, loud jumps (WARN); writes a frame per sentence and dense frames only around flags | cut-scan.py |
| D35 | the voice in the cut sits where the word file says, window by window, within 40 ms (N1a); needs `VOICE=` | av-sync-check.py |
| D36 | every number on screen is said near its shot or in the fact-check rows; drawn numbers read off made frames (P4); needs `FACTCHECK=` | onscreen-facts.py |
| D37 | voice joins: none inside a word, no doubled word (N1a); needs `VOICE=` and `JOINS=` (or `none`); writes `scan/splices.wav` to listen in one go | splice-check.py |
| D40 | the stills Sam saw passed the Sam reviewer against the current taste board; no REJECT or FLAG left unfixed or unanswered (A5a); needs `STILLS_DIR=` | taste/taste-gate.py |

D34-D37 and D40 are required from chapter 7 and run on earlier chapters when their inputs are set. Run `cut-scan.py` straight
after every render too: it takes about 30 s and its sentence sheets are the first thing to look at.

**The watch (D28), by whoever builds the chapter, before the reviewer:** play the whole cut at full speed with sound; then
step through `watch/sheets/` (every 0.5 s) and `watch/cuts/` (every cut, -3 to +12 frames); check each underline against
the voice. Per shot write OK or FIX. Look for: anything floating or sweeping, crooked prints, words or lines out of step
with the voice, named colours missing, waits, layouts that repeat, a frame that adds nothing. Stills are not a substitute:
the WCL ch5 v3 draft passed its stills and failed in motion.

---

## Z. Superseded: do not follow, even if a skill, study, board line or old file says so

The old rule files named below now live in `rules/archive/` (13 Dec 2026, Sam: "Yes."). Agents don't read them when building.

| Superseded rule | Replaced by | When, why |
|---|---|---|
| A designed, sounded transition at every scene change (22 Nov); "reduce the use of hard cuts" with PrismSplit, PageTurn, ColourFlood, MacroDive, TornPaper, WhipPan etc. (24-25 Nov) | T1-T4 | 3 Dec (joins follow the six channels), 8 Dec (study F) |
| "No dissolves" (8 Dec study F) | T2 dissolve only for time passing | 8 Dec documentary pass, later the same day |
| VARIETY V5 (13 Dec morning): transitions on half the cuts, 3+ kinds, no kind over 40% | T3-T4, D25 V5 rewritten | 13 Dec, Sam on WCL ch5 v3 ("extremely bad work") |
| Transition kit tear, whip, register/lay, lift (13 Dec) | T2, T4 | 13 Dec (sweeps) |
| "A little air (dust, paper fibre)" in hero shots (13 Dec); dust in beams, `anim_beam` dust (9-10 Dec) | M4 | 13 Dec, Sam on WCL ch5 v3 |
| Tilted "card on a table" frames (WCL ch5 v3) | P7 | 13 Dec, Sam |
| "Drawn or sourced assets for rooms, streets and hands" (P6, 13 Dec morning), read as drawing people and places in code | P6 (code never draws people or places), P1 order | 13 Dec, Sam: "Yes, as proposed" |
| `doc_life.glint` light sweeps | M5 | 10 Dec, Sam |
| Clean AI "engravings"; Recraft/Firefly/Nano Banana first | P1 AI last resort | 8 Dec, Sam |
| Second voice for quotes; Chatterbox clone | N1 | 7 Dec; 3 Dec |
| 140-150 wpm | 160 wpm (N1) | 3 Dec, Sam |
| Renders on the Mac | D1 | 3 Dec, Sam |
| Gag passes; stills/vector formats | (dropped) | 19 and 24 Nov |
| Several labels per shot | S5 | 11 Dec, WCL ch4 v8 (approved) |
| One rulebook per film | This file + a style sheet per film | 13 Dec, Sam: "Yes." |
| "Keep hard rules few; everything else is a toolbox the Director picks from" (TOOLBOX, 3 Dec) | The two layers: rules here; free choices live in each film's style sheet | 13 Dec, Sam: "Yes." |
| Older rule files and board decisions as binding rules (CHANNEL_GRAMMAR "is the rulebook", STYLE_GUIDE themes, ENERGY 2-3 bursts an act, LINOCUT_STYLE, WORKFLOW_GUARDS) | This file + style sheets; they are how-to only | 13 Dec, Sam: "Yes." |

## Open questions for Sam

- None. Q1 (what "better transitions" means) was answered 13 Dec 2026: Sam chose "Hard cuts, few better carries", so
  T1-T4 stand as written.

## Change log

- **v9-2026-12-13** (Sam: "build it.", on capturing his taste): A5a the Sam reviewer judges every still against his
  taste board before he sees it (light: one Sonnet agent, board sheets plus stills only, after a free text pass on the
  plan); A5b his verdicts and reference marks feed the board, and reference frames are only ones we can make; check
  D40 `taste-gate.py`. Protocol 0.3: narrows A5 (adds a step before the frame sheet), compatible with A6, A8, P6, P7;
  no rule replaced. Required from chapter 7; chapter 6 may use it for its v2 stills.

- **v8-2026-12-13** (Sam: "If something can improve our workflow then use it", on the Reddit workflow notes): chapters
  from 7 build from the plan with `film_engine.py` (A2, D1: edit as data, per-shot cached clips, resume, foreground
  chunks, cue sheet); new N1a and checks D34 cut scan, D35 sound sync, D36 on-screen numbers (P4 extended), D37 voice
  joins. Art direction (Sam picked "Yes, as proposed"): P6 code never draws people, places or living things; P1 order
  adds licensed or commissioned illustration before our own reconstruction. Chapter 6 and earlier keep their builders.

- **v7-2026-12-13** (Sam: "Yes."): 0.9 names who keeps the rules: the deciding thread writes them in; a weekly rulebook
  keeper (Monday sweep) checks for missed decisions, stale copies, unmerged rule PRs and clashes, and reports to Sam.

- **v6-2026-12-13** (Sam: "All of it" to the Drive audit): L2 spells out who adds a registry row, when, the `<ID>_<slug>`
  name and the never-reuse rule; D32 also reads the mix script (`MIX=`) and registry-build fails on a file that carries
  another asset's ID (the SFX-031 room tone / train clash); D2 names the `cuts/` and `chNN/` folders; new D3 (where data
  lives, no board/log mirror on Drive) and D4 (weekly Drive check in the Monday sweep). No earlier rule's meaning changed.
- **v5-2026-12-13** (Sam: "Yes." to three workflow improvements): the beat sheet is saved as `plan.json` and checked
  (D30-D33, `--plan`) before Sam approves it; `plan-merge.py` fills META from it. The gate rebuilds the registry from a
  dump under 12 hours old (`REGISTRY_DUMP=`). 19 old rule files moved to `rules/archive/` (CREATIVE_DIRECTOR.md stays
  as the weekly sweep's role brief).

- **v4-2026-12-13** (Sam: "Fill the gaps"): four new machine checks, D30 real material share (P1), D31 dated pictures (P3),
  D32 registry (L2), D33 shot plan in META (A2, A3, P5), in `rules-check.py`. P1: science chapters have a 50% real floor
  (Sam picked "Science chapters 50%"). A chapter whose beat sheet was approved
  before this version may set META `legacy_plan: true` (D33 warns only). No rule's meaning changed.
- v1-2026-12-13: first edition. Merged PICTURE_STORY_FIRST (11 Dec), WCL_FILM_HARMONY (8-10 Dec), VARIETY (13 Dec, V5
  corrected), SCRIPT (9 Dec), board standing decisions, preferences and project memory; split into channel rules and
  film style sheets (Sam, 13 Dec). Added protocol 0, D0, D27-D28.
- v1-2026-12-13 (same day, no rule change): Q1 closed by Sam's card, "Hard cuts, few better carries".
- v2-2026-12-13: 0.8 now sets when a film's style sheet is made: skeleton at final script, style test before the first beat sheet, frozen at the first approved chapter (Sam, "Yes.").
- v3-2026-12-13: a rule not in the two layers is not a rule (Sam, "Yes."); TOOLBOX and older rule files listed as superseded as rules; D29 loudness; marking colour read from the style sheet.
