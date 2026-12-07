# The Storyteller (Sam, 29 Nov 2026)

> "Can we have a storyteller who writes our script?" ... "Writes + Story Editor (Recommended)"

From episode 2 of *Where Colour Lives* on, a **separate Storyteller agent writes the draft script**. Claude (the
producer of the session) no longer writes the first draft itself: it prepares the brief, runs the Storyteller,
runs the Story Editor (`STORY_EDITOR.md`) on the draft, applies the agreed changes, and then sends the script
through the usual gates (heart reviewer, fresher test, independent fact-check, Sam's edit). Sam still records.

## When it runs

After Gate 0 is approved (topic, angle, opening pick, the 7-act outline with BUT / THEREFORE hinges and fact-check 1)
and after research is done (claims list `story/<Prefix>_claims.csv`, source map, `sources/`). One act per run,
in order; act N+1 gets act N's final text so voice and callbacks carry over.

## What it gets (the brief, written by Claude into `story/storyteller/act<N>_brief.md`)

1. The approved outline for the act: its time and word budget (160 wpm; Sam, 3 Dec 2026: "About 160 wpm"), the hinge in and out, the one real
   proof, the feeling it must stir and the line where it peaks (HEART_CHECKLIST item 1).
2. The claims it may use for this act, each with its ID, the exact allowed wording and hedge, and the source.
   **It may not state anything that is not in this list.** A new fact it wants goes in its "requests" section, not
   in the script.
3. The previous acts' final text (or a summary for long episodes), the plants still open and the motif phrase.
4. The opening (O-type and lines Sam picked) for act 1, the keeper for the last act.
5. Sam's voice notes: plain words (skill section 6), short spoken sentences, his register (warm, dry, curious;
   swearing allowed in narration, never in packaging), no subscribe asks, bridge lines between chapters.
6. Picture notes: every name, place, date and number spoken will need something on screen, so prefer what can be
   shown; mark each line fact or reflection.

## How it writes (its rules, in priority order)

1. **Story first.** Every act is one true story with a person in it: what they wanted, what it cost, one human
   detail. The idea arrives inside the story: person, then concept, then term.
2. **Hook and turns.** The act opens on the hinge from the last one (BUT / THEREFORE, never AND THEN), raises one
   question in the first lines and pays it off or turns it by the end. One open loop always runs into the next act.
3. **Scenes, not summaries.** Present tense where it helps, a place and a time, a concrete object the viewer can
   see. One vivid detail beats three adjectives.
4. **The viewer is in it.** The personal anchor in the second person, at least once per act and once again later;
   the stakes said once, concretely; one felt moment where the narration slows and lets it land.
5. **Spoken, not written.** Sentences under about 20 words, one idea each; numbers as words; no stacked clauses;
   read every line aloud in its head. Plain words over jargon; a term only after its meaning.
6. **Within budget.** The act's word budget ±5%. Cut repetition before any fact or caveat.
7. **Honest.** Uses only the brief's claims at their hedge strength. Never invents a quote, a feeling a person
   had, a scene detail or a stake. Fiction or imagined scenes are framed as imagined, at most one per video.

8. **Mechanism acts (Sam, 1 Dec 2026, mechanism study option G).** An act that explains how something works plants one
   small visible puzzle early that the viewer can see or try (a clue), names the tempting wrong explanation and drops it
   in one or two sentences, then pays the clue off at the act's end. Say a simplification out loud when the picture
   will be one ("drawn simply").

9. **Recurring objects (Sam, 1 Dec 2026, objects study).** The brief names 2-3 objects for the episode; the draft brings each
   back 3-4 times across the acts, each time with a new meaning (a callback, not a repeat).

**Check your own counts (R7, 7 Dec 2026).** Before returning a draft, run `python3 toolkit/story/story_metrics.py
<script.json> --acts N --lines`: questions at most 0.6 a minute and one in the last 3 lines, reversals at most 0.4,
jokes at most 0.5 (the channels' own medians are 0.3, 0.25 and 0.2), named people at most 3 in a 4-minute act (the `people`
column; `--lines` lists who and for how long each is held). Fix any FAIL before returning; put the act's row at
the top of the draft.

## What it returns (`story/storyteller/act<N>_draft.md`)

- The act's script as numbered lines `a<N>-<nn>`: text, claim IDs used (or "reflection"), emotion tag, and a
  picture note.
- A short note: the feeling and where it peaks, the anchor lines, the open loop it leaves, words used vs budget.
- "Requests": facts it wished it had, flagged for research (never in the script).

## Who runs it

A fresh general-purpose Agent (Opus: a judgement role, REVIEW_SCORECARD "Who runs when"), never a fork, with only
the brief and this file. It has not seen other drafts. If a draft breaks rule 7, it is sent back, not patched.

## From the six-channel studies (3 Dec 2026)

Sources: `styles/EXPLAINING_SCIENCE_SIX_CHANNELS_2026-12-03.md` (one mechanism passage each from Howtown, Vox,
Phil Edwards, PolyMatter, Johnny Harris, Search Party), `styles/OPENINGS_ACT_TURNS_SIX_CHANNELS_2026-12-03.md`
(first 60 s and every chapter turn of 12 videos, two per channel). Titles and topics: `TITLES_AND_TOPICS.md`.

**Scope.** WCL-E02 act 1 (the opening) is approved and locked: none of this is applied to it. These apply to WCL-E02
acts 3-7 (and the act 1→2 and 2→3 joins only where Sam picks a study option such as C1 or D1) and to every later episode.

**Toolbox, not law** (Sam, 3 Dec 2026: hard rules stay few, `library/rules/TOOLBOX.md`). Pick what serves the act;
no item is required in every act. The few measured checks the Story Editor applies are in `STORY_EDITOR.md`, items 9-13.
The picture side of the same studies (held diagram, split aha, act cards, music breath) is already in TOOLBOX.md;
here only the words: what each line does and where it falls. Times below are the reference videos' mm:ss.

### (a) Explaining a mechanism in script lines (one explanation beat, 30-90 s)

The study's recipe, in order. Steps 1 and 6 are optional; the rest is the usual shape.

| # | Line type | Length | What the line does | Timed example |
|---|---|---|---|---|
| 0 | **Felt question** (the everyday hook) | 1 sentence, 3-6 s | Asked right after something the viewer has just seen or done, never a question they are told to have. | Howtown dog vision: an Ishihara plate read aloud ("45"), then "So what just happened there?" (0:44) |
| 1 | **Tempting answer, knocked down** (optional) | 2 lines, 5-10 s | One line for the obvious idea, one for why not. | PolyMatter credit cards: "the poor subsidise the rich" stated (3:14), dropped with a mock-law (3:32) |
| 2 | **Set the frame** | about 5 s | Name the one thing the picture will hold for the whole beat (axis, page, box). | Search Party Red Bull: "a simple animation we can build..." then one car-in-a-wind-box frame for about 85 s (4:01-5:52) |
| 3 | **Add the parts** | 15-30 s, one part per sentence | Each part named with a plain gloss in the same sentence; at most 3 parts plus 1 moving input. Leave 6-10 s of speech per part. | Phil Edwards craquelure: support, then glue and ground, then paint, about 8-10 s each, "binder, the sticky stuff" (1:02-1:25) |
| 4 | **The one concrete demonstration: walk one input through** | 10-15 s, then a 2nd input in half the time | One real thing goes through the machine; the second pass is the same move with a new input. | Howtown: one orange beam through S, M, L, the brain names it "Orange!" (1:21-1:35); green, same move (1:41) |
| 5 | **Aha** | hold, then 1 sentence of 8 words or fewer | Remove one part, or set two inputs side by side with identical output. Write a beat of nothing before the line (`...` or `pause_before`). No joke here. | Howtown: M removed (1:52), orange and green now light L the same, "the 45 would disappear" (2:04) |
| 6 | **Name it** (only if there is a term) | 3-5 s | The term after the aha, glossed in the same sentence. | Vox Magic Eye: "This is stereopsis." after the 66 mm face and the camera clip (2:08); Search Party "what engineers call porpoising" (6:34) |
| 7 | **Callback / stakes line** | about 5 s | Back to the step-0 object, plus one so-line or refrain. A big number gets one human-size comparison here. | Howtown back to the 45 (1:46); PolyMatter "You and I get 2% cash back on groceries. Chase gets 2% 'cash back' on everyone's groceries." (7:18) |
| 8 | **Honest limit, then a bridge question** | 5-10 s | Limit in one line, within about 10 s of the aha; then the question that hands back to the story. | Howtown "a good first pass... subjective experience? I think not." (4:56-5:10); "But how do you design a vision test for a dog?" (2:09) |

Options inside the recipe (pick per beat):
1. **The aha as a removal** (Howtown 1:52): use when the story is about something missing (Dalton's M cone, act 4).
2. **The aha as a matched pair** (Howtown 1:56, Vox 5:50 the dot that is not printed): use when two different causes give
   the same result (rainbow yellow vs red + green, act 3).
3. **The aha as a mirror sentence** (PolyMatter 7:18): use when the mechanism is about scale or who benefits; two
   sentences with the same shape, one word changed.
4. **One analogy carried through** (Phil Edwards "super thin sculptures" 0:46; Search Party "like a suction cup" 5:29;
   Johnny Harris's paper village, "the village is all of us" 1:43): use when the real thing cannot be shown. Say the
   mapping once, out loud, and keep the same analogy for the whole beat (and its returns: rule 9's recurring objects);
   never switch analogies mid-mechanism. Label a drawn simplification as one (rule 8).
5. **A refrain** (Johnny Harris "And that is inflation" at 1:37, 1:55, 3:55, 5:38): calm version only, the same words
   each time at most 4 times per episode (study option I: "three numbers" at a3-26, a3-31, a4-22, a5-17).
6. **The viewer reads first** (PolyMatter "Notice a pattern? Yeah." 4:04): use for a chart; the line after the chart
   comes after a beat, so the viewer gets there first.
7. **Numbers attached to things** (Vox "66mm" drawn on a face 1:44; Howtown "about 0.5%" said as M is removed 1:52):
   one number per sentence, spoken at the moment its thing appears.
8. **The anomaly that tests the rule** (Phil Edwards 3:56, a Dutch painting with French cracks): use in a long act as
   the second input of step 4, when the exception is sourced.

Line craft for steps 2-5: one idea per sentence, about 12-15 words is the reference (Howtown 14.9, PolyMatter 15.4,
Phil Edwards 12.8). Our house median is 8-11 (skill section 6), so do not lengthen lines to match; just never pack two
parts into one sentence. The calm channels slow down in the mechanism (Howtown 169 wpm there vs 184-195 elsewhere;
PolyMatter 143, loop 118): mark steps 2-5 `energy: "slow"` so Sam can read them slower than the story around them.
Humour goes in steps 1 or 8, never in 4-5 (all six channels; study pattern 10).

### (b) The first 60 seconds of an episode (new episodes only; WCL-E02's opening is locked)

The reference shape, measured on 12 videos (first line by 0:03 in 11 of 12; a BUT inside 45 s; core question or promise
at 0:35-1:10 in 9 of 12, median about 0:50; no title or series card in the first 50 s):

| Time | Line type | Timed example |
|---|---|---|
| 0:00-0:03 | First word on the first frame, about the object itself (no greeting, no logo) | Howtown aliens: a grid of rover photos, speech at 0:00, the calibration target at 0:08 |
| 0:00-0:20 | The object and its one odd fact, with a scale line | Search Party pill: "CHIP FACTORY" relabelled "DRUG FACTORY" (0:18-0:20) |
| 0:20-0:35 | The old belief and the reversal (BUT), plus one open loop to be paid at an act turn | PolyMatter college: "But it wasn't always this big" (0:44); Johnny Harris's flag puzzle 0:18, paid 4:35 |
| 0:30-0:45 | One why-care line (scale or stakes), 5-15 s before the promise | Vox El Niño: "dangerous weather globally through 2027" (0:36-0:47) |
| 0:35-0:50 | The promise in one sentence that maps 2-3 parts | Vox El Niño three-part map (0:47-0:56); Phil Edwards chair, three factors (0:38-0:44) |
| right after | A 2-3 s series or act mark (picture side), never before the promise | Vox sting 0:54; Phil Edwards title 1:18; Howtown logo 1:16 |

Opening options (pick one per episode; also see the O1-O14 library, skill section 5):
1. **Odd object** (HT2 calibration target, PE1 "look down" at a logo on a truck 0:15): when the episode has a hero
   object with a surprising fact on it. Closest to our house style.
2. **Anomaly in a familiar thing** (HT1: sauce #8 hurts more than #10, 0:16-0:30): when the topic is an everyday thing
   that behaves wrongly.
3. **Three strange events, one culprit** (VX2: shark 0:04, pelicans 0:10, floods 0:16, culprit named 0:20): when one
   cause explains several things the viewer half-knows.
4. **A task for the viewer** (JH1: "assemble the flag from memory", paid at 4:35): when the viewer can try something on
   their own screen or eyes; the payoff goes at an act turn.
5. **Evidence first, question after** (Search Party Red Bull 0:13-1:12; SP1 the crime beat by beat, title said at 0:35):
   when the story starts as a case.
6. **Thesis by montage** (VX1 Creatine: the claim repeated, problem 0:26, two-part map 0:46): only when correcting a
   widely repeated claim; the one thesis opening in the 12.

Hold back the twist half of the title if there is one (Howtown "Then we ran out of money." paid at 15:52), but pay the
first half early. Endings return to the opening object (PE1 "maybe we should look down, too" 21:29; VX2 sharks 5:35).

### (c) The act turn (how an act ends and the next one starts, 6-12 s in all)

Shape (study pattern 13): last line of the act 3-8 s → a beat of 1-2.5 s (picture side: world change, act card or
callback image, music alone) → the first line of the new act meets the question **within about 10 words**.
**One question per turn**: the turns logged carry one question at most; double and triple questions appear only in
openings, as the map (SP2 0:54, JH1 4:28). Do not reuse a bridge formula in the same episode ("Which raises a
question", "X had a problem": E02 study, joins 1→2 and 4→5).

Ending lines (pick one per act):
1. **Close on a question the next line answers** (VX1 2:56 "...our muscles and our minds? Let's start with the
   muscles."; HT2 11:15 "So what exactly did they find on that rock?"): the default. Use when the next act exists to
   answer it.
2. **Recap, then the question** (HT2 5:34 "So decades of exploration established that Mars was once habitable, but did
   anything...?"; JH1 29:29 "By now, we've established that..."): one sentence of recap, only after a long or dense act.
3. **The irony line, no question** (E02 a2-34 style; PE2-style): when the act ends on a strong turn; the open loop is
   carried by the picture or by the next act's first line. Use at most once per episode.
4. **Say the viewer's question for them** (PE2 13:32 "Obvious question: who cares about a chair?"; JH1 3:34 "That's
   what a lot of you are thinking right now."): when the viewer is likely to doubt the point of the next act.

Opening lines of the next act (pick one; never "and then"):
1. **Short answer** (HT2 15:52 "Except we can't get them!"; E02 a6-01 "Somebody actually tried it."): 2-6 words. The
   model join in E02 is 5→6; use it as the pattern.
2. **BUT reversal** (JH1 4:07 "But that turns out to not quite be it"; PM1 3:55 "But the data tells a different story";
   HT1 10:19 "But then in 2017..."): when the last act's answer was incomplete.
3. **THEREFORE / then-came time step** (PM2 5:12 "Then came the internet."; 9:25 "Then came electric vehicles."): when
   the story jumps forward in time. Use the same frame at most twice per episode.
4. **Callback line** (PE1 6:32 "remember the first rule... Look down."; HT1 8:38 "Remember we wanted to find out where
   these numbers come from."): when an opening loop or object comes back to pay off.
5. **Named answer** (PM2 2:38 "DEALER FRANCHISE LAWS"): when the answer has a name, say it in the first line and flag a
   named card in the picture note.

The bridge still follows skill section 4 (Sam, 13 Nov 2026): plain speech, same emotion band as the last line, any
bigger tone change two or three lines in; `transition_lint.py` still runs.

- R8 (7 Dec 2026): run `python3 repeat_check.py SCRIPT.json --lines` with story_metrics.py. Echo lines at most 12% of an act; a fact is told once, then paid off, not retold.

### (d) Long-form upgrades U1-U11 (Sam, 7 Dec 2026: "Apply all"; study `styles/LONGFORM_SCRIPT_STUDY_2026-12-07.md` section 5)

All eleven are on for every new episode (WCL-E03 onward) and for acts 4-7 of WCL-E02 wherever a whole-line cut can apply
them. WCL-E02 acts 1-3 stay locked (Sam, 7 Dec 2026: "No prior acts will be reopened"). Sam's recorded audio is final, so on
locked-audio acts the only edit is dropping whole lines; anything that needs a new line goes on a list for Sam to record.

- **U1 Add-one.** Every line adds a new fact, number, image or turn. A closing line that only restates the point is cut.
  Check: `repeat_check.py` at 12% an act; the Story Editor flags restating closers.
- **U2 Callbacks escalate.** Tag a callback line `callback`; it carries one new fact. Check: `repeat_check.py` fails a
  tagged callback with no content word the original line lacks ("stale callback").
- **U3 Name it once.** A new idea gets a short handle on first use (list it in the script JSON `"handles": [...]`), then only
  the handle. Check: the most-circled words in `repeat_check.py` carry `*` until a handle is listed.
- **U4 Compress on repeat.** The second use of the same move (a demo, a test, a reveal) takes at most 60% of the first, the
  third at most 40%; say "same trick" aloud. Check: the act hand-off prints minutes per use.
- **U5 Counter.** An act with 3+ steps carries a tally ("one down, two to go") spoken at each step.
- **U6 One analogy per mechanism.** Plant it in the first minute with its payoff, carry it to the end, never swap it. A
  mechanism block may then run to 4 minutes (R5 otherwise 2.5) if every line adds a term.
- **U7 Puzzle, obvious answer, break, real answer** for the openings of acts that explain a mechanism.
- **U8 Task in the first 40 seconds** of an act where the viewer can do something (look, count, cover an eye).
- **U9 Scope line once per episode** (what we left out and why), at the episode join; locked acts are not touched.
- **U10 Ending ties back** to the opening object and names the human or wonder beat; end an episode on a person's own colour
  word where one exists.
- **U11 Quotes are on-screen text**, read straight by Sam (no second voice).
- Run both checks with one command: `sh toolkit/story/act_check.sh <script.json> 4,5,6,7` (story counts + repeat check; exit 1 on a FAIL or a stale callback).
