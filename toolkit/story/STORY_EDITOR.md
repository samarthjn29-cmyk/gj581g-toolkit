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
