# WCL-E02 acts 4-7: rewrite brief on the storytelling rules R1-R7 (7 Dec 2026)

Sam, 7 Dec 2026: "Is there scope of improving our story telling? ... make our script extremely fun and easy to
understand." He approved rules R1-R7, T1 and T2 (study `styles/STORYTELLING_SIX_CHANNELS_2026-12-07.md` section 5,
copied below). Acts 1-3 are recorded and LOCKED; acts 4-7 are rewritten now, before Sam records them.

Read first, in this folder: `E02_bible.md` (voice, tags, claims, objects, plants, language rules: all binding),
`act4_brief.md` .. `act7_brief.md` (each act's outline, hinge, peak, budget), `prev_acts.md` (acts 1-3 text),
and the current v5 texts `act4_final.md` .. `act7_final.md` (fact-checked twice; your starting point).

## The diagnosis (why rewrite)

The v5 acts are honest and well built, but they use too many devices, each too briefly. Measured against ten videos
from Vox, Search Party, Phil Edwards, Howtown, Johnny Harris and PolyMatter, our acts ask several times as many
questions, turn (BUT) far more often, name more people and hold each one for 8-30 s where the channels hold one
person about a minute. Every line is doing a job, so no line gets to land. The fix is fewer, longer moves: let a
strange specific fact carry the curiosity instead of a question; hold one person with their want, cost and own words.

Baseline (`python3 toolkit/story/story_metrics.py WCL-E02_script_v5.json --acts 4,5,6,7`, 160 wpm):

| act | min | q/min | rev/min | joke/min | questions in last 3 lines | verdict |
|---|---|---|---|---|---|---|
| a4 | 4.2 | 2.12 | 0.71 | 0.47 | 2 | R1 FAIL, R2 WARN, END FAIL |
| a5 | 4.1 | 0.99 | 0.49 | 0.49 | 3 | R1 WARN, R2 WARN, END FAIL |
| a6 | 1.9 | 1.05 | 1.05 | 1.05 | 0 | R1 WARN, R2 FAIL, R3 FAIL |
| a7 | 2.9 | 2.09 | 0.35 | 0.00 | 1 | R1 FAIL |

Named people spoken in narration, v5: act 4 seven (Hunt, Dulai, Bowmaker, Mollon, Young, Dalton, plus "Hunt's team");
act 5 three (Dalton, Darwin, Hunt); act 6 two (Barbur, Roorda); act 7 three (Ransome, Newton, Dalton).
The questions it counts, v5: a4-11 (2), a4-17, a4-22 (2), a4-27, a4-32, a4-42, a4-43; a5-13, a5-40 (2), a5-41;
a6-04, a6-13; a7-01, a7-09, a7-16, a7-20, a7-25, a7-30. Reversals: a4-14, a4-41, a4-42; a5-16, a5-20a; a6-11, a6-18;
a7-18. Jokes (deadpan/amused tags): a4-13a, a4-16a; a5-04, a5-15; a6-06, a6-09.

## The rules (approved; binding for this rewrite)

- **R1 Questions.** At most 0.6 a minute (2 or 3 in a 4-minute act, 1 in act 6). One question at the end of an act,
  never two (the script counts every "?" in the act's last 3 lines: at most 1). At most one viewer-confusion question
  per explanation block, spoken before the answer. "right?" tags count as questions: avoid them. Turn other questions
  into statements; let the strange fact carry the curiosity.
- **R2 Reversals.** At most 0.4 a minute (1, at most 2, per 4-minute act; 0 or 1 in act 6). A sentence that STARTS
  with But / Except / Then came / Yet / Until counts. A turn that is not a real reversal is written as a plain
  statement ("And", "So", "Here's the thing", or just the fact).
- **R3 Jokes and tagged asides.** At most 0.5 a minute (2 per 4-minute act, at most 1 in act 6). Lines tagged
  [deadpan] or [amused] count. Keep jokes that come from the source (a concrete absurd detail, like Maxwell's "I hope
  not in fear of the top" in act 2); cut the narrator's judgment tags that follow an explanation ("Very tidy",
  "That's scientist for... wow", "Careful people"). Never a joke on the aha line or the input-walk line before it.
- **R4 People.** At most 3 named people spoken per 4-minute act (Dalton counts). Each main person is HELD 30-60 s:
  their want, their cost and their own words (a quote from the claims). Everyone else goes on a name chip on screen
  (write it in the picture note) and out of the narration ("the team", "a vision scientist").
- **R5 Explanation blocks.** At most 2.5 minutes between returns to a person, a scene or the viewer's own
  screen/eyes. Each mechanism block (act 4: how you read a gene from a crumb, and the pop-up page; act 5: why the
  flower flips) has ONE viewer-confusion question and ONE analogy or demonstration, planted early and called back
  once later (same words; never switch analogies mid-mechanism). The aha line is 8 words or fewer with a pause before.
- **R6 Endings.** An act ends on what is now known, or a caveat. The single closing question is used only where the
  next act's first line answers or voices it within ten words. (Act 7's episode cliffhanger question is required by
  its brief and stays.)
- **R7 Check.** Before returning, assemble your four acts into the script and run
  `python3 toolkit/story/story_metrics.py <script.json> --acts 4,5,6,7 --lines` (see "How to self-check" below).
  Every act must be PASS on R1, R2, R3 and END. WARN is allowed only in act 6 or 7 with a one-line reason in your
  notes. Put the table at the top of your notes. Also count named people per act by hand and list them.

**T1 (approved): one quote in act 4 in a second voice.** Thomas Young's own words (E2-04, the exact quote in the
bible) are read by a second voice, as a sampler for Sam's ear. Write that line with `(voice 2)` at the very start of
the say field, the quote only (no narrator words in that line); the narrator introduces it on the line before.
This is how we hold Young as a person: his want (explain Dalton's eyes), his guess, his own words, the clue that led
him (Dalton's own phrase, E2-35), and the cost (a long tradition wrong for about a hundred and fifty years).

**T2 (approved, optional): one flagged digression in act 5 or 6, at most 90 s (about 240 words), only if it returns
to the act's question.** Flag it aloud on the way in ("Quick detour." / "Indulge me for a second.") and say plainly
how it returns. Claims only (no new facts); if no allowed claim makes a digression worth it, skip it and say why
in your notes. Do not force one.

## Per act, what must survive and what to change

General: keep the v5 wording of a line wherever it already works and obeys the rules (it is fact-checked; unchanged
lines keep their id and need no re-check). Change or add only what the rules need. Same budgets as the act briefs,
±10% (act 4 about 670 words, act 5 about 650, act 6 about 300, act 7 about 460); the episode must not grow much.

- **Join 3 -> 4 (LOCKED act 3 ends):** "If three numbers can fake a rainbow's yellow... what happens to a world built
  from only two? / [short pause] And how on earth could anyone be sure of that, from a speck?" Act 4's first line
  must meet that within ten words (v5 a4-01 does: keep or tighten).
- **Act 4 (peak of the episode, "Not red. Green."):** one team, one held person. Name "Hunt's team" (Hunt only; the
  other three on chips). PCR block: one analogy (the photocopier for one line of a long book) planted, called back
  once; one sceptic's question (contamination), then the absence answer. Pop-up page block: the page is the
  demonstration; peak line unchanged. Then hold Young 30-60 s (T1 quote in voice 2) and pay off E01's "Hold that
  thought" by name. The viewer anchor (your own cones, the X chromosome, odds among men you know) stays, with one key
  number. End with ONE question that act 5's first line answers within ten words (v5 failed this join).
- **Act 5 (tenderness, "For one second, this is as close as we can get to his flower."):** hold Dalton: a man
  testing his own eyes with thread for decades, his own words ("what I called red", the laurel leaf and sealing-wax).
  Darwin goes to a picture chip or stays only if it earns its place (it is not a person held). The mechanism block:
  one confusion question ("So, a filter?" style, the tempting wrong answer named and dropped), one demonstration
  (the fold-onto-one-line scale and the relit geranium), aha short. Keep the limit (we can compute which colours fold,
  not how they felt) within about 10 s of the peak. End: one question (v5 a5-41 "What colour would that even be?" is
  good: a6-01 "Somebody actually tried it." answers it). v5 ends with three questions in the last 3 lines: cut to one.
- **Act 6 (vertigo and wonder, "Your screen can't make it."):** short. One reversal at most, one joke at most, one
  question at most. Hold the two lead scientists looking into their own laser as the human moment (Roorda's own words
  E2-31 are the quote; Barbur's dispute may go to a chip, but the disputed-new-colour caveat must stay spoken in
  some form: "at least one outside vision scientist disputes calling it a new colour"). Keep the partial-success
  caveat spoken. The olo name pays off "three numbers" (0-1-0, as the aim).
- **Act 7 (intimacy, "That colour was made by you."):** one question in the body at most, plus the required final
  cliffhanger. The season question may be said as a statement ("the question this whole series is about: whether
  your red is the same as mine"). The dare stays (it needs no question: "Try this." works). Keep the recap tight
  (it is a list of callbacks: make it one breath, not six "Proof" lines). Keep the watch-glass, the yellowed-lens
  caveat, Newton's line, and the sign-off exactly "And don't forget to live well."

Honesty and voice: everything in the bible still applies (claims at their hedge; banned tags; no "jar"; cones by band
before nicknames; "of European descent"; SIMULATED label; olo caveats; afterimage wording "your own tired cones and
visual system"). Sam's voice: short spoken sentences (median 8-11 words, none over about 20), warm, dry, candid.

## What to return

1. `act4_v6.md` .. `act7_v6.md` in this folder, each in exactly the v5 final format:
   `# Act N final: <title>` / `## Lines` / then one line per spoken line: `id | say (with [tags]) | claim IDs or reflection | picture note`.
   Keep a v5 id for any line whose wording you keep (even if moved). New lines: a new id not used in v5 for that act
   (e.g. a4-50, a4-51 ...). The T1 line's say starts with `(voice 2)`.
2. `acts4-7_v6_notes.md`: the R7 table (pasted from the script), named people per act, where each main person is
   held (line ids and seconds at 160 wpm), the analogy/demonstration and confusion question per mechanism block
   (plant id, callback id), whether you used T2 and why, words per act vs v5, and a "Requests" list (facts you
   wished you had; never in the script).

## How to self-check (R7)

From `toolkit/episodes_src/WCL-E02/story/`: copy your four files over a scratch copy, e.g.
`mkdir -p /tmp/st/storyteller && cp storyteller/act[123]_final.md /tmp/st/storyteller/ && for n in 4 5 6 7; do cp storyteller/act${n}_v6.md /tmp/st/storyteller/act${n}_final.md; done`,
then build with `SCRIPT_DIR=/tmp/st python3 make_script.py check` (it reads /tmp/st/storyteller/act*_final.md and writes /tmp/st/WCL-E02_script_vcheck.json; so put the acts in /tmp/st/storyteller/),
and run `python3 ../../../story/story_metrics.py /tmp/st/WCL-E02_script_vcheck.json --acts 4,5,6,7 --lines`.
Do not overwrite `act<N>_final.md` or any `WCL-E02_script_v*.json` in the real folder.
