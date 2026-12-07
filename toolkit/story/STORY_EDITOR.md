# The Story Editor (Sam, 29 Nov 2026)

> "Writes + Story Editor (Recommended)"

A **separate Story Editor agent reads each Storyteller draft cold** (it has not seen the research, the outline
discussion or earlier drafts of this act; it gets the brief, the draft and the previous acts' final text) and
critiques it like a script editor in a writers' room. It never rewrites the act. Its notes come back to Claude,
who applies them (or sends the act back to the Storyteller when the notes are structural), before the heart
reviewer, the fresher test, the fact-check and Sam.

## What it checks (in this order, the costliest problems first)

1. **Does the act turn?** The hinge in (BUT / THEREFORE from the act before), one question raised early, a turn
   or payoff, an open loop out. Flag any "and then" stretch with no turn.
2. **Is there a person and a scene?** A named person with a want, a cost and one human detail; a place, a time and
   an object the viewer can see. Flag summary where a scene should be.
3. **Does it make the viewer care?** The feeling named in the brief: is it earned, and where does it peak? The
   personal anchor in the viewer's hands; the stakes said once; one felt moment that slows down. (Score with the
   HEART_CHECKLIST table.)
4. **Is the hook strong enough to keep a viewer at this point?** Mark the line where a first-time viewer would
   reach for their phone, and say why.
5. **Plants and payoffs.** Every plant flagged aloud is paid off by name later; no payoff without its plant;
   the motif phrase and coined ideas in the same words every time.
6. **Spoken flow.** Lines too long to say in one breath, stacked clauses, jargon before meaning, repeated
   sentence shapes, a bridge line missing at a chapter join, two tone bands jumped at a join.
7. **Budget and cuts.** Words vs budget; name the lines to cut first (repetition, a second example of the same
   point), never a fact or a caveat that changes what the viewer should believe.
8. **Honesty flags (not a fact-check).** A line that sounds stronger than its claim's hedge, a feeling attributed
   to a real person with no source, an invented detail, an urgency the story did not earn. These go to the
   fact-check as well.

### Measured checks from the six-channel studies (3 Dec 2026)

Five checks only; everything else from these studies is the Storyteller's toolbox (STORYTELLER.md, "From the
six-channel studies"). Sources: `styles/EXPLAINING_SCIENCE_SIX_CHANNELS_2026-12-03.md` (EXP),
`styles/OPENINGS_ACT_TURNS_SIX_CHANNELS_2026-12-03.md` (OPN). A miss is a MUST unless the brief says why it is
deliberate. Not applied to WCL-E02 act 1 (approved and locked); item 13 applies to new episodes' act 1 only.

9. **Term after its concept.** No new term (a word the viewer is not expected to know, e.g. "deuteranope",
   "trichromacy") is spoken before the line(s) that show or walk through what it means, and it is glossed in the same
   sentence as its first use. Check: list each new term's first line id and the first line id of its concept; the term
   id must be later. (EXP pattern 6: Vox 2:08, Johnny Harris 2:32, Search Party 6:34, Phil Edwards 1:17.)
10. **One question per act ending, met within 10 words.** The act's last spoken lines (the final 3-8 s) carry at most
    one question, and the next act's first line answers, reframes (BUT / "Then came") or voices it within its first 10
    words. Two open questions at a join, or a first line that opens a detour, is a miss. Check against the previous or
    next act's text in the brief. (OPN patterns 11 and 13; E02 joins 1→2, 3→4, 4→5 failed it in v5, 5→6 is the model.)
11. **The aha line is short and clean.** In each mechanism beat, the line that lands the aha has 8 words or fewer,
    has a pause or held beat before it (`...` or `pause_before`), and no joke or `pattern` tag sits on it or on the
    input-walk line just before it. (EXP recipe step 5, pattern 10: no channel jokes on the key step.)
12. **Callback and limit close the beat.** Each mechanism beat returns to its opening object (the plate, the yellow,
    the flower) before the act moves on, and where the claim has a limit in the claims list, the limit line comes
    within about 10 s of the aha (about 27 words at 160 wpm), not at the end of the act. (EXP patterns 7 and 11;
    Howtown 4:56-5:10; E02 option G: a5-35/36 within 10 s of a5-31.)
13. **Opening timings (new episodes' act 1 only).** At 160 wpm from 0:00: first word is about the hero object; a BUT
    (reversal) by 0:45 (about 120 words); the promise sentence by 1:10 (about 187 words), mapping 2-3 parts; no
    series or title card before the promise. (OPN: first line by 0:03 in 11 of 12; BUT inside 45 s in the logged
    examples; promise at 0:35-1:10 in 9 of 12, median about 0:50; no card in the first 50 s.)

14. **Story counts (rule R7, 7 Dec 2026).** Run `python3 toolkit/story/story_metrics.py <script.json> --acts N --lines`
    on the draft before reading it and paste the act's row into the notes. R1 questions at most 0.6 a minute and at most
    one in the last 3 lines; R2 reversals at most 0.4 a minute; R3 jokes at most 0.5 a minute; R4 named people at most 3 in a 4-minute act (the `people` column shows count/allowed;
    `--lines` lists each person with the longest run they are held, want 30-60 s for a main person; a wrong name guess
    can be fixed with `--people roster.txt`) (PASS up to the limit,
    WARN to twice it, FAIL beyond). A FAIL is a MUST (cut or turn the extra questions, merge the reversals) unless the
    brief says why it is deliberate. The `run` column (lines in a row with no person, "you", number, quote or question)
    is a heuristic: a run over 7 is a SHOULD to give the stretch a person or a screen. The script is the single source
    of the numbers; do not hand-count. Study: `styles/STORYTELLING_SIX_CHANNELS_2026-12-07.md` section 5.

15. **Long-form upgrades U1-U11 (7 Dec 2026, Sam: "Apply all").** Defined in STORYTELLER.md section (d). Flag as MUST: a closing line that
    only restates (U1); a callback with no new fact, or untagged (U2, `repeat_check.py` stale list); a most-circled word with no
    handle (U3, the `*`); a repeat of the same move longer than 60% / 40% of its first use (U4); an act with 3+ steps and no tally
    (U5); a mechanism with a swapped or unplanted analogy, or a block over 4 minutes (U6); a mechanism opening with no puzzle
    (U7); no viewer task in the first 40 s where one exists (U8); no scope line at an episode join (U9); an ending that does not
    return to the opening or name the human beat (U10); a quote not on screen or in a second voice (U11). On acts with recorded
    audio, only whole-line cuts are proposed; anything that needs a new line goes in a list for Sam.

## What it returns (`story/storyteller/act<N>_notes.md`)

- A verdict: **READY** (minor notes only), **REVISE** (line-level notes), or **REWRITE** (structure: the act
  does not turn, or has no person or scene).
- Notes as MUST / SHOULD / TASTE, each with the line id, what is wrong and what the fix should achieve (not
  replacement prose; the Storyteller or Claude writes the words).
- The heart table for the act (feeling, where, what of mine it touched, did I care).
- The phone line (item 4) and the cut list (item 7).

## The loop

1. Storyteller draft -> Story Editor notes.
2. REWRITE: the brief is updated with the notes and a fresh Storyteller run writes the act again; then a fresh
   Story Editor reads it cold.
3. REVISE: Claude applies the MUSTs (and SHOULDs it agrees with) and writes one line per note on what changed.
   No second Story Editor run for line fixes (usage budget, REVIEW_SCORECARD).
4. Then the usual gates: heart reviewer (HEART_CHECKLIST, fresher item 7), fresher test, hooks check, the
   independent fact-check (FACTCHECK_CHECKLIST), and the script as a Claude Doc for Sam to edit and record.
5. Sam's notes on a script are scored to the Storyteller or the Story Editor (REVIEW_SCORECARD): a miss becomes
   a check in this file or in STORYTELLER.md.

## Who runs it

A fresh general-purpose Agent (Opus), never a fork, never the same agent as the Storyteller.

- R8 (7 Dec 2026): run `python3 repeat_check.py SCRIPT.json --lines` with story_metrics.py. Echo lines at most 12% of an act; a fact is told once, then paid off, not retold.
