# Editor notes (taste log)

Read before every review, with `../REVIEW_SCORECARD.md`.

- 2026-11-24 (act 3, Sam): keep the 2.9 s dark breath before 'what is' (do not flag it).
- 2026-11-24 (act 3, Sam): an act's end hold is short (act 3 ends 1.7 s after its last word) unless the next act uses it.
- 2026-11-24 (act 3, Sam): a name tag may come in just before the narration points at the person, so it can be read
  (Newton's tag 1.9 s before 'one man').
- 2026-11-24 (act 3 v5): a label that is still erasing when a glide freezes the frame rides the glide half-erased:
  every exit finishes before a frozen-frame transition starts.
- 2026-11-24 (act 3 v5): swishes peak on the transition's fastest frame, not before it.
- 2026-11-25 (act 4 v1): a key label or result shown under 1 s before a cut or transition (× 5, WHITE AGAIN, the red bend) is a MUST.
- 2026-11-25 (act 4 v1): check each swish peak against the first moving frame, not the shot boundary; bands start about 4 frames after the cut.
- 2026-11-25 (act 4 v1): stillness-check counts crisp changes only; slow fades and thin dashed rings do not register. Give a long diagram hold a large change (a fill, a re-lit band, a chip) at least every 4 s.
- 2026-11-25 (act 5 Gate 3): a morph shape landing in a data cell takes the colour of what it becomes (ShapeMorph `color`), never the accent.
- 2026-11-25 (act 5 Gate 3): a same-scene hard cut changes scale by at least 1.3x (or becomes a push), and carries over the chips still being read.
- 2026-11-25 (act 5 Gate 3): an exit label finishes before a frozen-frame transition starts (again, as in act 3).
- 2026-11-25 (act 5 Gate 3): not taken: 'seven heads at the segment centres' on Newton's chord. The Expert's rule stands (notes on the stops, colours are the intervals); Sam approved the chord as drawn.
- 2026-11-26 (act 2 v2 Gate 3): a chip that names a number leaves before the data under it changes; check chip `untilSec` against the next phase's `atSec`.
- 2026-11-26 (act 2 v2 Gate 3): on the closed frames of a blink or wipe, check the left and right edges as well as the last frames (IrisBlink left two slits open).
- 2026-11-26 (act 2 v2 Gate 3): hit-check measures edges over the whole frame, so a chip slam of a sixth of the frame reads 17% and fails by the number; make the object under it change on the same frame (the stockings snap red with the chip).
- WCL-E01 act 4 v2 Gate 3, 29 Nov 2026: the last chip before a slide or wipe either rides it whole (`until` unset) or finishes its un-wipe at least 0.15 s before the shot ends; check the cut frame and the first frame after it ("the other colours too" at 112.0; "white again" was up only 0.88 s).
- WCL-E01 act 5 v2 Gate 3, 30 Nov 2026: a cut-out beside moving footage (a flame) is checked on 3 stills across the shot for the footage's whole motion range.
- 2026-11-30 (WCL-E01 act 6 Gate 3): check every `covers` veil at full size on a sharp frame of each push (book and pan pages), not only on the 0.35 s still; a 0.82 cream veil let the 1837 stroke account and Bally's lines read. Every last chip of a shot is up at least 1 s before the cut (move the cut, not the word).
- 2026-12-01 (act 7 Gate 3): check every chip's resolved act time and `until` against its shot's start and end in the act JSON; a `word(w, after)` lookup can return the same word from another shot (E2, K2, C, P1 in act 7). Key chips stay up 1 s or more; the last chip of a shot may ride the transition (`until` None).
