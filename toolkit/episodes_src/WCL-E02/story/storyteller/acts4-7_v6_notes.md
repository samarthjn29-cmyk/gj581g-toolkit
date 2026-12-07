# WCL-E02 acts 4-7 v6: notes (Storyteller, 7 Dec 2026)

## R7 check (pasted from the script)
Built with `SCRIPT_DIR=/tmp/st python3 make_script.py check` (acts 1-3 final + acts 4-7 v6), then
`python3 ../../../story/story_metrics.py /tmp/st/WCL-E02_script_vcheck.json --acts 4,5,6,7 --lines`:

```
  act   min  q/min  rev/min  joke/min  tag/min  end?  run  verdict
   a4   4.6   0.44     0.22      0.00     0.65     1    6  R1:PASS R2:PASS R3:PASS
        ?   a4-11: How do you know that DNA is Dalton's, and not from someone who handled it?
        ?   a4-43: [short pause] How does losing the so-called green one turn a pink flower blue?
        BUT a4-14: But the best answer is sneakier. It's about what they didn't find.
   a5   3.9   0.51     0.26      0.26     0.77     1    5  R1:PASS R2:PASS R3:PASS
        ?   a5-53: So, a filter? That's the tempting answer. Take the green light out, leave everything else the same.
        ?   a5-41: [short pause] What colour would that even be?
        BUT a5-54: But nothing is filtering out the green. One of his three numbers was simply never there.
   a6   1.9   0.54     0.00      0.00     1.61     0    2  R1:PASS R2:PASS R3:PASS
        ?   a6-04: Why lasers?
   a7   2.7   0.37     0.37      0.00     1.86     1    1  R1:PASS R2:PASS R3:PASS
        ?   a7-30: [thoughtful] And if your own visual system can paint a colour that isn't in the light... what else is it painting?
        BUT a7-18: But we know where it starts. For most of you, red starts as three numbers in your eye. Dalton's started as two.
  all  13.0   0.46     0.23      0.08     1.07
0 FAIL.
```
Every act PASS on R1, R2, R3 and END (the END column is at most 1 in every act). No WARN anywhere.
v5 baseline for comparison: 6 FAIL (a4 R1/END, a5 END, a6 R2/R3, a7 R1).

## Words per act (spoken text, tags removed; make_script count)
| act | v5 | v6 | budget (±10%) |
|---|---|---|---|
| 4 | 646 | 704 | 670 (603-737) |
| 5 | 624 | 601 | 650 (585-715) |
| 6 | 286 | 282 | 300 (270-330) |
| 7 | 448 | 418 | 460 (414-506) |
| 4-7 | 2004 | 2005 | |
The episode does not grow: act 4 gains the Young hold (+58), acts 5 and 7 give it back.

## Named people spoken in narration (hand count)
- Act 4: **3**: Hunt ("Hunt's team", a4-50, a4-30), Young (a4-23, a4-56, a4-57), Dalton. Dulai, Bowmaker, Mollon on name chips only (a4-50).
- Act 5: **2**: Dalton, Hunt ("Hunt's team", a5-29). Darwin moved to a picture chip (a5-52). "Werner's Nomenclature of Colours" is spoken as a book title.
- Act 6: **2**: Roorda (a6-16, his own words), Dalton (a6-19). Barbur on a chip (a6-51); the dispute stays spoken.
- Act 7: **3**: Ransome, Newton, Dalton.

## Held people (160 wpm)
- **Young, act 4**: a4-57 to a4-31, 141 words, about 53 s (70 s counting the "hold that thought" payoff a4-56 to a4-28a).
  Want: a better explanation than a blue fluid nobody had seen (a4-57, E2-04). His own words: the 1807 quote in a second
  voice (a4-59, T1, quote exactly as the bible gives it, introduced by the narrator on a4-58). The clue: Dalton's own
  phrase (a4-60, E2-35) and why it was a real clue (a4-29a, kept verbatim). Cost: "A long tradition. Contradicted by a
  gene that wasn't there." (a4-31). I did NOT say "wrong for about a hundred and fifty years": the 150 is 1844-1995
  (E2-05); Young's note is 1807, so the tradition ran longer. Hunt's team is held as the team only (a4-50 to a4-52).
- **Dalton, act 5**: a5-50 to a5-12, 183 words, about 69 s, then he returns at a5-31, a5-33, a5-37. Want: his eyes
  tested, even after death (a5-51, callback to act 1's E2-37 lines). Cost: a grown man quizzing himself with thread
  (a5-11); the failed blue fluid (a5-15). Own words: the laurel leaf and red sealing-wax (a5-06), "what I called red"
  (a5-12). "For decades" was not used: the booklet's date is disputed (FC2 item 9).
- **The two lead scientists, act 6**: a6-07 to a6-16, 123 words, about 46 s. Want: M alone, 0-1-0 as the aim (a6-10).
  Cost: partial success and a dispute (a6-50, a6-51). Own words: "of unprecedented saturation" (a6-08) and Roorda's
  "absolutely pales by comparison" (a6-16). Not said: that Roorda was one of the five (not in the claims).

## Mechanism blocks (R5)
| block | confusion question | analogy / demonstration: plant -> callback | aha (pause before, <= 8 words) |
|---|---|---|---|
| Act 4, reading a gene from a crumb | a4-11 (contamination, the sceptic's question) | "a photocopier for one line of a very, very long book" a4-09 (mapped aloud a4-51) -> "the photocopier for one line" a4-52 | "An absence is hard to fake." a4-16 (kept) |
| Act 4, the pop-up page | none (act budget); act 3's question answered as a statement, a4-55 | the same long book opened "at one page" a4-54 -> pop-up page a4-18 to a4-21 (one analogy for the act: book, line, page) | "Not red. Green." a4-24 (unchanged) |
| Act 5, why the flower flips | "So, a filter?" a5-53, wrong answer dropped a5-15/a5-54 | "it folds colours together" a5-50 (paper fan) -> demonstrated a5-18 -> "It folds colours together." a5-39 (same words); relit geranium a5-24 to a5-34 | "The flower doesn't change. The light does." a5-56 |

Joins: 3->4 a4-01 meets act 3's question in 8 words (kept). 4->5 a4-43's question is answered by a5-50 in 6 words
("Short answer: it folds colours together."): this fixes the v5 failure. 5->6 a5-41 -> a6-01 "Somebody actually tried
it." (kept). 6->7 a7-50 restates the hinge as a statement, and echoes the series title ("where the colour actually lives").

## T2 (flagged digression)
Not used. The only candidate was Werner's book and Darwin on the Beagle (E2-25): two facts, about 40 words of
material, and a detour there would push Dalton's held minute later in act 5. Act 6 has no spare claims and a
tight budget. Forcing one would have meant padding.

## Ids: kept, changed, new, cut
- Kept verbatim (no re-check needed): all other ids in the four files.
- Punctuation or tag only: a4-11 (two questions joined into one sentence, words unchanged), a6-06 ([deadpan] tag removed).
- New, for fact-check: a4-50 to a4-62 (a4-60 merges v5 a4-29 with the act 1 quote of E2-35); a5-50 to a5-59;
  a6-50 to a6-53; a7-50 to a7-56.
- Cut: a4-02, a4-03, a4-13a, a4-16a, a4-16b, a4-17, a4-22, a4-27, a4-29, a4-32, a4-41, a4-42; a5-01, a5-02, a5-04,
  a5-13, a5-14, a5-16, a5-17, a5-20a, a5-23, a5-40; a6-09, a6-11, a6-12, a6-13, a6-18; a7-01, a7-09, a7-10, a7-11,
  a7-12, a7-12a, a7-13, a7-13a, a7-16, a7-20, a7-25.
- Jokes cut per R3: "Careful people" (a4-13a), "Evidence by nothing" (a4-16a), "Colour, sorted. Very tidy" (a5-04),
  "That's scientist for... wow" (a6-09). Kept: a5-15 "That went well" (callback to the source's own failed guess).
- Claim note: a5-51 and a6-19 cite E2-37 (Dalton's blue-fluid guess and his request), which is not in the bible's
  list but was stated in act 1 (a1-06, a1-21, a1-21a); used as a callback at the same strength.

## Requests (facts I wished I had; none are in the script)
1. Something Hunt or Mollon said about handling Dalton's tissue (a quote), to hold Hunt's team as people, not a chip row.
2. The booklet's date settled (SMG 1798-1799 vs Bridgeman c.1825-1844): "for decades" would make act 5's thread line land harder.
3. Whether Roorda (or Ng) was one of the five who saw olo, from the paper or an interview, so a6-16 can say "one of the two".
4. A line from Young's 1807 note or Lectures showing why he cared about Dalton's case (beyond the quote), for his want.
5. Any record of Dalton's own reaction to Young's red-blindness diagnosis.
