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

1. The approved outline for the act: its time and word budget (148 wpm), the hinge in and out, the one real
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

## What it returns (`story/storyteller/act<N>_draft.md`)

- The act's script as numbered lines `a<N>-<nn>`: text, claim IDs used (or "reflection"), emotion tag, and a
  picture note.
- A short note: the feeling and where it peaks, the anchor lines, the open loop it leaves, words used vs budget.
- "Requests": facts it wished it had, flagged for research (never in the script).

## Who runs it

A fresh general-purpose Agent (Opus: a judgement role, REVIEW_SCORECARD "Who runs when"), never a fork, with only
the brief and this file. It has not seen other drafts. If a draft breaks rule 7, it is sent back, not patched.
