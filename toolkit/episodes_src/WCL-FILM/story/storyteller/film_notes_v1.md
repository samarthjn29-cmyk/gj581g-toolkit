# WCL-FILM film_draft_v1: Story Editor notes (cold read, 8 Dec 2026)

Read cold against `toolkit/story/STORY_EDITOR.md` (items 1-15), `FILM_bible.md`, the three batch briefs and the fact-check
replacement wording (`../WCL-FILM_factcheck1_gate0.md`, consulted only to check hedges). Notes only; no prose rewritten.
A few words are suggested only where nothing else would show the fix.

## Verdict

**Overall: REVISE.** The film answers "where is the colour you see actually made?" clearly. The case board gives it
a spine, and the last five minutes (olo, Locke, the candle dare, "what I called red") earn the tenderness. Nothing is
structurally broken: every chapter turns, and every chapter has a person or the viewer's own screen. The problems are
the ones a three-writer draft makes at its joins:
- the two counters share one spoken shape;
- three peaks are given away before they land (ch5 tells you Young will be wrong; ch8's first lines tell you olo is Dalton's missing cone);
- the "maybe it's you" beat and the your-red/my-red question are each told twice or more;
- the peak line in ch8 drops the "nearly" hedge.
All of these are line fixes, so no chapter needs a rewrite.

| Ch | Verdict | Why, in one line |
|---|---|---|
| 0 | REVISE | Title promise paid at about 0:32 (pass). No reversal by 0:45, the first word is a dateline, and the roadmap names 3 suspects while the board has 5. |
| 1 | REVISE (light) | Strong brothers beat. The end stacks three jobs. "Maybe you" is duplicated in ch6. The term "vitreous humour" is never used again. |
| 2 | READY | Clean mechanism with a good aha. Only the bridge shape repeats ch3's. |
| 3 | REVISE (light) | Best-built chapter. One U1 restatement (f3-15). |
| 4 | READY | Works as stakes. It is the film's softest chapter for the question (runner-up phone line). |
| 5 | REVISE | The aha line is too long. "Retina" is never glossed. f5-38 gives away the film peak. The exit is crowded. |
| 6 | REVISE | The counters clash (MUST). 6b has no short aha, and a joke sits right before the break. "Suspect four" is said twice. "Maybe you" is re-run. |
| 7 | REVISE | f7b-10/11 say the same thing twice. Hurvich and Jameson are the phone line. Untagged jokes push it over R3. The your-red question pre-empts ch8/9. |
| 8 | REVISE | f8-02 gives away the peak. The peak line f8-26 drops the hedge (MUST). f8-27 restates. "Your olo my olo" doesn't parse. |
| 9 | READY | Lands. Three SHOULDs: the can't-know point said three times, the long Locke line, and the friends said twice. |

## Measured checks (items 9-15)

story_metrics.py (roster: Dalton, Jonathan, Newton, Ransome, Maxwell, Young, Nathans, Hunt, Hering, Hurvich, Jameson,
Land, Roorda, Locke) and repeat_check.py, both run on a JSON copy of the draft in /tmp (ids f0-01 -> a0-01 etc.;
handles = three numbers, the speck, the fold, the pairs):

| act | words | min | q/min | rev/min | joke/min | people | q in last 3 | run | echo | verdict |
|---|---|---|---|---|---|---|---|---|---|---|
| 0 | 171 | 1.1 | 0.94 | 0.00 | 0.00 | 1/1 | 0 | 4 | 7% | R1 WARN (brief-required single question: accepted) |
| 1 | 650 | 4.1 | 0.49 | 0.25 | 0.25 | 3/3 | 1 | 3 | 11% | PASS |
| 2 | 429 | 2.7 | 0.37 | 0.37 | 0.37 | 2/2 | 1 | 7 | 12% | PASS (echo at limit) |
| 3 | 477 | 3.0 | 0.34 | 0.34 | 0.34 | 2/2 | 0 | 2 | 8% | PASS |
| 4 | 277 | 1.7 | 0.58 | 0.00 | 0.00 | 1/1 | 1 | 3 | 0% | PASS |
| 5 | 583 | 3.7 | 0.55 | 0.00 | 0.27 | 3/3 | 1 | 6 | 7% | PASS |
| 6 | 839 | 5.3 | 0.57 | 0.38 | 0.19 | 4/4 | 1 | **12** | 9% | PASS; run 12 > 7 (SHOULD, see S-6) |
| 7 | 935 | 5.9 | 0.51 | 0.34 | 0.17* | 4/4 | 1 | 6 | 9% | PASS by tool; *see M-14 (untagged jokes) |
| 8 | 416 | 2.6 | 0.38 | 0.38 | 0.38 | 2/2 | 1 | 5 | 7% | PASS |
| 9 | 269 | 1.7 | 0.59 | 0.00 | 0.00 | 2/1 | 0 | 4 | 11% | R4 WARN (Locke + Dalton both required: accepted) |
| all | **5,046** | 31.5 | 0.51 | 0.25 | 0.22 | | | | | 0 FAIL |

Most-circled words with no handle (U3 `*`): "colour" (ch1, 2, 4, 6, 7), "light"/"white"/"green" (ch7), "red"/"gene" (ch6).
These are subject nouns, not ideas looking for a handle. No U3 action is needed. 0 callbacks are tagged: tag f3-03,
f3-10/11, f5-19, f6b-04, f7a-11, f7a-17, f8-15 and f8-25..26 `callback` before the next repeat_check run.

- **Item 9, term after concept.** cones (f5-21), L/M/S (f5-22), deuteranope (f6a-25), vitreous humour (f1-30) and saturation (f8-14/15, a verbatim quote, glossed in the next line) pass. **Fail: "retina" (f5-06)** is spoken with no gloss (M-6). "Physiologist" is unglossed at its first use (f4-13) and glossed at its second (f7a-13) (S-15).
- **Item 10, one question at each end, met within 10 words.** 1→2 ok (BUT hinge). 2→3 ok. 4→5 ok. 5→6 ok. 7→8 ok. 8→9 ok. 6→7 is met only on paper (S-13).
- **Item 11, short clean aha.** Passes: f2-13, f3-13 ("It doesn't." with a pause), f6a-24, f7a-10, f7a-16, f7b-22. **Fails: ch5 f5-26** (the aha is buried in a 27-word line), **6b** (no aha line of 8 words or fewer, and the f6b-04 joke sits right before the break), **7b Land/Mondrian** (f7b-10/11) (M-7, M-9, M-12).
- **Item 12, callback and limit.** ch5, 6b, 7a, 7b and 8 pass. In 6a, the limit/fairness line f6a-28 comes about 32 words after the peak (just over). See S-7.
- **Item 13, opening timings.** Viewer task at 0:16 (pass). Title promise at about 0:32 (pass, 30-50 s). Promise and roadmap at 0:56-1:02 (pass). No card (pass). **First word is a dateline, not the hero object (miss). No reversal by 0:45 (miss).** See M-1 and M-2.
- **Item 15, U1-U11.** U1 restating closes: f3-15, f8-27, (f7b-11). U4 retells: "maybe it's you" (ch1/ch6a), your-red/my-red (f7b-24, f8-29, f9-04/f9-07, f9-13), the peak given away early (f5-38, f8-02). U5 counters collide (M-8). U8, U9, U10 and U11 pass.

## Notes

### MUST

- **M-1 · f0-01 (item 13, first word).** The film opens on a dateline. The hero object (the eye) arrives at 0:02. The stamp already says "Manchester, July 1844" on screen. Make the first spoken word about the eye and leave the place/date to the stamp. f3-01 then becomes the first spoken "Manchester, July 1844", which fits its job as a return. Whole-line cut, -5 words.
- **M-2 · ch0, f0-09..f0-10 (item 13, no reversal by 0:45).** Ch0 has no BUT. A free reversal is sitting in the draft: f9-14 "Dalton never got his answer. His eyes did." Plant its shape at f0-10, e.g. "He never found out. But his eyes..." (a few words). That gives the opening its reversal at about 0:35 and makes f9-14 a true payoff (U10).
- **M-3 · f0-13 vs f1-35 (consistency, roadmap).** The roadmap says "the flower. The light. The eye." One chapter later the board has five suspects (flower, light, fluid, cones, brain), and the answer is "cones and brain". The promise should map the board the viewer is about to see, or at least not stop at the eye: the brain is the turn of the whole film. Also drop "No tricks." It is a non sequitur, and the film's best moments are tricks (the screen's yellow, the afterimage).
- **M-4 · f1-17..f1-19 vs f6a-30..f6a-34 (U4, retold beat).** The prevalence beat plus "maybe you" runs twice:
  - ch1: 8 in 100, "Maybe someone you know. Maybe you.", "Nobody has ever told them".
  - ch6a: pick a dozen, "Maybe he's never mentioned it. Maybe he doesn't even know. Maybe it's you."
  The second use is longer than the first. Keep the number and "someone you know" in ch1 (the brief's anchor). Save "maybe it's you" for ch6a, where the X-chromosome reason makes it new. Or keep it in ch1 and cut f6a-34. One "maybe you" in the film.
- **M-5 · f3-15 (U1).** "The fluids in his eyes were clear." restates f3-08 (echo 71%) and closes the window test with an old fact. The window proved something different: the eye works as a window. Cut that sentence. Keep "So Dalton's theory is wrong. Not a little wrong."
- **M-6 · f5-06 (item 9).** "retina" is first spoken here with no gloss. f5-04 says "the back of your eye", but the term isn't tied to it. Gloss it in the same sentence at first use (a few words: "the retina, the back of your eye").
- **M-7 · f5-25..f5-26 (item 11).** The aha of the whole cone mechanism ("three numbers") is buried mid-way through a 27-word line, followed by a three-part list. Give it its own line of 8 words or fewer, after the held beat that f5-25 sets up. The L/M/S breakdown becomes the next line. This is also the handle's birth, so it should be the cleanest line in ch5.
- **M-8 · f6a-12..f6a-17 vs f2-23, f3-25 (counters collide; task item; writer's Request 4).** The case board owns "Two down, three to go" and "Three down, two to go". The contamination tally says "One answer down, two to go" and "Two answers down". To the ear that is the same counter with one extra word. A viewer 15 minutes in hears "two to go" and thinks of the board. The word "three" is also overloaded in this stretch (three numbers, three answers, three down). Give the tally its own noun (the bible calls them **checks**) and a shape that never uses "down" or "to go". Keep "down / to go" for the case board only. Picture: f6a-01 puts "find" and "read" slots on the case board, and f6a-12 calls it a "tally board". Neither may look like or use the case board. Draw the tally as its own small object (three marks on the sceptic's card).
- **M-9 · f6b-04..f6b-05, f6b-11 (item 11).** The joke (f6b-04 [deadpan] "That went well.") sits on the line right before the break. The break line f6b-05 is 14 words. The fold mechanism then has no landing line of 8 words or fewer: f6b-11 is 15 words, and E2's clean "The flower doesn't change. The light does." was dropped. Needed:
  - a held beat between the joke and the break;
  - the break's key sentence ("His middle number was simply never there.") standing alone;
  - one short landing line after the candle crosses the grey point (E2:a5-56 is allowed wording).
- **M-10 · f5-36..f5-38 vs f6a-23..f6a-26 (peak given away, U4).** f5-38 "the man who made three famous... is the man three would prove wrong" tells the viewer three minutes early that Young loses. f6a-24 "Not red. Green." then confirms a verdict already given rather than turning it. f6a-26 says the irony again ("right about three, wrong about which one"). Keep the setup in ch5 (f5-37: Young's three is the tool you'd need). Cut the verdict (f5-38), so the irony lands once, after the peak, at f6a-26. Pair this with M-11 if Sam wants the irony kept in ch5.
- **M-11 · f8-02 (peak given away, U4).** "The middle one. The one Dalton never had." is the ch8 peak (f8-25..26) said in the chapter's second line. Cut "The one Dalton never had." from f8-02 (whole sentence, -5 words) so the link to Dalton arrives at f8-25 as a surprise. Then f8-26's "The number Dalton never had" pays off f6b-05 ("His middle number was simply never there"), not f8-02.
- **M-12 · f7b-10..f7b-11 (U1 + item 11; writer's Request 4).** f7b-10 gives the explanation ("depends on how it compares with everything around it"). f7b-11 says it again shorter ("It's a comparison"). Keep one. The short form is the aha: give it a held beat and drop the restatement, or keep f7b-10 and cut f7b-11. Also split f7b-08 (22 words, one breath too long).
- **M-13 · f8-26 (honesty: the hedge dropped on the peak line).** f8-11 says "Nearly", and N11/E2-28 say "as nearly alone as they could" and "partial success". The peak line says "set off on its own". The film's most emotional line must not be its strongest overclaim. Restore "nearly" or "almost" (one word). Send to the fact-check too.
- **M-14 · ch7 (R3, jokes untagged).** The tool counts two joke tags (it misses the mid-line [deadpan] in f7b-16). Counted by ear, ch7 has five dry tags: f7a-05, f7a-27 ("a polite way of saying nobody's sure"), f7b-13 ("never a sentence that ends calmly"), f7b-16 (blue and brown) and f7b-23. That is about 0.7 a minute, over the 0.5 limit. Cut or flatten two. f7b-13's second sentence and f7a-27's tag are the cheapest. Tag what stays, so the metric sees it.
- **M-15 · f8-27 (U1).** After the peak, "Not the kind of light. Just which cones got it. The colour is made from the numbers your cones send on." restates f8-17 (no natural light; three numbers), f7b-27 and f9-11 (echo 62%). It also flattens the peak right before the chapter's question. Whole-line cut, -27 words.

### SHOULD

- **S-1 · f0-05 (U8 task quality).** "What does he see?" asks for a guess the viewer can't make: Dalton's blue-fluid theory is unknown until ch1. The guess only gets its stakes at f3-12. Make the guess binary in ch0 (a few words, e.g. whether the scarlet still looks scarlet). Then f3-10's "Remember the guess?" pays a real bet.
- **S-2 · f0-10..f0-11 (numbers).** Ch0 speaks four numbers in 30 s: 1844, about 150 years, five people, 2025. The bible allows one key number. Keep "about a hundred and fifty years". Leave "2025" to the carved block (it is already its label) and say "five people" only.
- **S-3 · f0-11 (honesty, to fact-check).** "a colour that five people say no one had seen before" is the brief's safe form, but E2-29's words are "unprecedented saturation". Fine as attributed. Flag it so the fact-check signs off on the paraphrase.
- **S-4 · f1-34 (honesty: implied timing).** "And he wants it tested. He asks for his eyes to be examined after he dies." reads as if he asked in 1794, right after the paper. E1:a3-14 says "At some point". Keep that hedge (two words).
- **S-5 · f1-35..f1-37 (crowded exit; tone).** The ch1 exit stacks three jobs: the board plus the film question, then the scope line, then the BUT hinge to Newton. The scope line breaks the link between "where does colour live?" and "a blue tint only explains colours if we know what colour is". Put f1-36 (scope) before f1-35, so the board question flows straight into the hinge. Also f1-35 "First up, the flower itself": ch1 never tests the flower; ch2 does. Fine, but "first up" then hands to Newton and the light. Check the board picture ticks flower and light together at f2-22 (it does).
- **S-6 · f6a-12..f6a-22 (R7 run of 12).** Twelve lines with no person, "you", number or quote. The pictures carry it, and the sceptic's question was put to "you" at f6a-10. Still, one "you" inside the three checks (it's your sceptic's question being answered) keeps the viewer's hand on it through the reveal.
- **S-7 · f6a-25..f6a-28 (peak drains; item 12).** After "Not red. Green." come four explaining lines: the term, right-about-three, long tradition, fair-to-Young. The fairness/limit line is about 32 words from the peak, past the ~27-word target. The peak is about Young, but the film's heart is Dalton. To make ch6 the film's strongest moment (task question), the first line after the held beat should land on Dalton's want: this is the answer he gave his eyes for, 150 years late. The term and the fairness note can follow. Cut f6a-27 (it repeats f6a-26's turn) to bring f6a-28 within range.
- **S-8 · f6b-22 vs f5-40 (counter repeated).** "Suspect four, the cones." is said twice (f5-40 into the dock, f6b-22 verdict). The board line should be four words, new each time. The second should be the verdict, not the name again. Same logic issue across the board: "X down, Y to go" (ch2, ch3) implies all five will be cleared, then ch5-7 switch to "Suspect four / five" as the guilty parties. Mark the switch once, at f5-40, so the viewer knows the board has stopped clearing and started charging.
- **S-9 · f6b-09 (honesty, invented precision).** "sits just past the grey" adds a "just" that E2-36 doesn't have ("falls on the blue side"). Drop "just past".
- **S-10 · f7a-17 (U4).** Its second sentence ("Your screen does it every time it shows you yellow.") re-tells f5-16/f5-20. The new fact is "not a reddish green". Keep that, cut the rest (agree with writer Request 3 on the facts, not the length).
- **S-11 · f7a-21..f7a-23 (phone line; R4).** See the phone line below. Hurvich and Jameson are two names held about 5 s each, with no want, cost or words of their own, plus a method and a metaphor. Use one unnamed line ("two researchers in the 1950s measured the pairs") and cut f7a-23, or cut the beat entirely if the fact-check allows N03 to drop. Saves 25-55 words and two names.
- **S-12 · f7b-24 vs f8-28..29, f9-04..f9-13 (U4, the your-red question asked 4 times).** Your red/my red is asked at f7b-24 (dress), f8-29 (olo), f9-06/07 (Locke) and f9-13 (still open), and implied at f9-04. Each asking makes ch9's real one weaker. The ch7 brief asked for it "lightly": make f7b-24 a statement (not a question; it is also ch7's second question in the last four lines), or cut it. Cut f9-04: Locke says "Nobody could ever tell" two lines later in better words. Then ch9 carries the question once, from Locke.
- **S-13 · f6b-24 → f7a-01 (item 10 met on paper only).** "So where does that happen?" is answered with "Somewhere you can test right now." That dodges "where" rather than reframing it. A first-timer hears it as evasive. Make the reply a reframe the viewer can feel: you can catch it happening, on this screen, now. Not a fake location.
- **S-14 · f8-29 (logic).** "But is your olo my olo?" The viewer has no olo; only five people have seen it. A cold viewer snags here. Keep the turn on the five people, who share the words "blue-green". Whether their insides match is the real question, and f9-01 still answers it ("That question is older...").
- **S-15 · f4-13 vs f7a-13 (term gloss order).** "Physiologist" is unglossed in ch4 and glossed in ch7 (second use). Either gloss it at f4-13 or call Hering "a German scientist" in ch7 and drop the gloss sentence. That also fixes the 18-word stacked opening of f7a-13. Writer Request 3 (batch 1: "a Swedish physiologist") fits the f4-13 option.
- **S-16 · f9-06 (spoken flow).** At 24 words it is the longest sentence in the film, and it carries the film's last question. Set up the violet and the marigold first, then ask the swap in a short line (no new fact; N13 wording allows the split).
- **S-17 · f9-03 vs f9-16 (U4 inside ch9).** "His friends saw the same flower either way" (f9-03) and "That's what his friends saw, too" (f9-16) are the same fact twice in 1.5 minutes. Keep it at f9-16, where it lands on the viewer's candle.
- **S-18 · f2-01 / f3-01 (bridges).** The bridges are "Which takes us back to 1666" and "Which brings us back to Manchester", the same shape in adjacent chapters (bible: never the same bridge twice). f6b-01 "Which still leaves..." is a third. Vary one. (The producer note quotes f2-01 as "Which takes us back a long way."; the text differs.)
- **S-19 · f5-36..f5-42 (crowded exit).** Seven exit lines: the gets-me, the irony, the verdict, "hold that number", the board, "going smaller", the question. With M-10 applied this shrinks. Also consider whether f5-41 and f5-42 both need to say "dried eye / much smaller".
- **S-20 · f8-11 (flow; Oz).** 22 words with an aside. "a system they call 'Oz'" is a proper noun with no job (the writer even wished for its origin to make it pay). Cut it. That gets the line under 20 words.
- **S-21 · f7b-16 (numbers).** Four numbers in one line at minute 25: fourteen hundred, over half, three in ten, one in ten. The split is the point, so two proportions may stay. Put N = 1,401 on screen only. Keep "blue and brown" as the dry tag. Never cut f7b-17 (Pass 2 binding).
- **S-22 · Runtime (production).** 5,046 words is 31.5 min at 160 wpm before holds. The 30-second stare (f7a-03..06) is only about 17 s of speech, so it adds roughly 13-15 s of held silence. Add the other written holds (f0-05, f5-11, f6a-21, f7a-15, f5-39) and the cut runs about 32:15 before any MUST cuts. Fine, but budget the stare as screen time, not words.
- **S-23 · f3-05 (join ch0→ch3).** "The doctor who comes is a surgeon named Joseph Ransome" doesn't tell the viewer he is the surgeon from the first ten seconds. A few words ("the surgeon from the start") snap ch0 and ch3 together.

### TASTE

- **T-1 · f1-30.** "vitreous humour" is coined and never used again (ch3 says "the jelly"). Cut f1-30 (-16 words), which leaves ch1 with no new term. Or keep it for flavour. It costs 6 s.
- **T-2 · "Here's" opens 17 lines,** four of them in ch1 (f1-01, f1-12, f1-17, f1-25). "So" opens 27 lines. Thin a few, mostly in ch1 and ch6b.
- **T-3 · f3-05, f3-20 ("what Dalton asked", "as he asked").** The wish is told six times (f0-04, f0-09, f1-34, f2-25, f3-05, f3-20). Drop one of the two in ch3.
- **T-4 · f8-02/f8-06/f8-07.** Two images for the same idea: cones "talking" and a choir that "can't go solo". Pick one. The choir is carried at f8-11, so "talking" goes.
- **T-5 · f6a-06 "What they had was the speck."** The handle arrives with "the" before the viewer has heard "speck". "A speck ... the speck" reads more naturally at birth. Also "the speck" is used only twice (f6a-06, f6a-22). f8-25 "Dalton's DNA" could be "the speck" for the payoff.
- **T-6 · f7a-28.** It closes 7a by re-saying f7a-16 ("you won't find a reddish green"). "His observation still stands" is the new verdict. The second sentence is a soft U1. Keep it only if the empty-frame picture does work there.
- **T-7 · f7b-26.** The three "Against..." clauses are a recap of the chapter just told. "Edits" is the new idea. Consider one clause plus the stamped icons doing the rest.
- **T-8 · f0-06 / f3-10 pictures.** The guess is pinned to the case board, so the board starts life holding a question, not suspects. Fine, but give the guess its own pin outside the five slots so the board reads cleanly at f1-35.
- **T-9 · f2-17 quote.** Check the on-screen capitalisation against E2-32 ("For the Rays to speak properly...").

## Heart table

| Ch | Feeling (brief) | Line where it peaks | What of mine it touched | Did I care? |
|---|---|---|---|---|
| 0 | Shock to wonder | f0-04 "The dead man asked him to." / f0-11 | The "wait, what?" of looking through a dead man's eye | Yes. f0-04 lands; f0-11's wonder is a promise more than a feeling (fine for an opening) |
| 1 | Curiosity | f1-10 "His brother, Jonathan." | Being the only one who sees it your way; the mother's cherry stockings | Yes, the warmest human moment before ch9 |
| 2 | Wonder | f2-13 "It's sorting them." | The rainbow on my wall (f2-15) | Partly. Clean, but it's the school-lesson chapter; the anchor saves it |
| 3 | Surprise | f3-13 "as great as ever" | My own guess paid off; "see the world through someone else's eyes" (f3-14) | Yes, strongly. The best-built payoff in the film |
| 4 | Unease | f4-17 "People believed it could cost lives." | My red light (f4-16) | Partly. The crash moves me, but it's a side road from the question |
| 5 | Delight | f5-20 "Nicely done, phone." | My own screen, in my hand | Yes. The yellow trick is the film's best viewer moment until the afterimage |
| 6 | Awe (FILM PEAK) | f6a-24 "Not red. Green." | Being told my own cones might not be three (f6a-29); "maybe it's you" | Intellectually yes; emotionally less than ch3, ch7a and ch8. f5-38 told me Young loses, and the line is about Young's error, not Dalton's answer. See M-10, S-7 |
| 7 | Unease to wonder | f7a-10 "That colour was made by you." / f7b-22 | A colour on a blank white screen, made by me; the dress argument I lived through | Yes. f7a-10 is the strongest felt moment in the film |
| 8 | Wonder | f8-25..26 the pigment Dalton lacked, set off alone | The empty slot and the empty block side by side | Yes, and it competes with ch6 for the peak. f8-02 spends it early (M-11) and f8-26 overclaims (M-13) |
| 9 | Tenderness | f9-17..18 standing where Dalton stood; "what I called red" | Tonight's candle; a man who never got his answer | Yes. The ending earns it |

**Is ch6 the strongest peak?** Not yet. For a first-time viewer, the felt peaks rank ch7a (f7a-10), ch8 (f8-25..26),
ch3 (f3-13), then ch6. The fixes that put ch6 back on top: M-10 (don't spoil it in ch5), S-7 (land the first post-peak
line on Dalton's want, not on a term), and M-11 (don't let ch8's first lines pre-spend the Dalton link). If Sam would
rather let ch8 be the emotional peak and ch6 the intellectual one, the bible should say so. The draft is already
heading there.

**Does the film answer the question with feeling?** Yes. f9-09..f9-11 give the answer in one breath. f9-12 "Case
closed. Mostly." is honest, and f9-13 keeps Locke's limit. After S-12 and M-15, the answer will feel earned rather than
repeated.

## The phone line

**f7a-21** "In the nineteen-fifties, Leo Hurvich and Dorothea Jameson put numbers on the pairs." (about 22:40 in.)
The viewer has just had the film's best felt moment (the afterimage) and a satisfying observation (no reddish green).
Then come two new names with no faces or stakes, a measuring method (f7a-22), a metaphor about the method (f7a-23),
and a hedge that ends "nobody's sure" (f7a-24..27). It is 60-70 s with no viewer task, no board movement and no
person they will see again, at minute 23. Fix: S-11.

Runner-up: **f4-05..f4-07** (Maxwell's top and the letter set-up). Ch4 is the only chapter where the case board
doesn't move. The top earns its place only through the f5-19 callback, so keep it short.

## Cut list

The draft is on length (5,046 words, budget 5,040; about 32:15 with holds). No cut is needed for length. The MUSTs
already cut about 75 words (M-1 -5, M-5 -7, M-10 -13, M-11 -5, M-15 -27, M-12 about -9, M-14 about -9), and the
additions add about 20 (M-2, M-6, M-7, M-9, M-13, S-1, S-23). If the revise runs long, cut in this order (none of
these is a fact or a hedge that changes what the viewer believes):

1. f8-27 (27 words; already a MUST)
2. f7a-23 (19), then f7a-21..22 compressed to one unnamed line (S-11)
3. f9-04 (15; S-12)
4. f1-30 (16; T-1)
5. f5-38 (13; already a MUST)
6. f6a-27 (10; S-7)
7. f7a-17, second sentence (9; S-10)
8. f8-11, "a system they call 'Oz'" (6; S-20)
9. f9-03 (15), if f9-16 carries the friends (S-17)

Never cut: f7b-17, f7b-21, f8-18, f8-19, f6b-19..20, f5-29, f1-12's "may have grown in the telling" or f4-15. These are
hedges and limits.

## Writers' Requests: where I stand

**Batch 1 (ch0-4)**
1. Newton's room/town in 1666: **not needed.** The bridge works without it, and it would add a fact with no story job.
2. Wilson's role: **not needed.** "What's been called the first book" carries it, and naming him would push ch4 on R4.
3. Holmgren as "a Swedish physiologist": **agree.** It's cheap and helpful, and it settles where "physiologist" is first used (S-15).

**Batch 2 (ch5-6)**
1. N14 (about 1 in 100 deuteranopes): **agree.** It stays "pending". The fact-check marks it UNVERIFIED and its replacement wording ("no working M pigment at all") differs slightly from f6a-32. Match the line to that wording once the source is confirmed.
2. Young "in Dalton's lifetime": **agree, keep it.** Ch4 never places Young in time.
3. Hunt photo rights: **agree.** This is for the picture side.
4. Counter wording ("One answer down, two to go"): **disagree.** It still shares the case board's shape. See M-8: give the tally its own noun ("check") and never use "down / to go" for it.
5. Wished-for: (a) a gel description for the L/M bars: **agree**, for the picture side, so the drawn bars match the real figure. (b) Leave out 1801: **agree.** (c) A deuteranope's day-to-day colour names: **agree** with leaving it out.

**Batch 3 (ch7-9)**
1. Olo name: **agree.** Keep the N11 wording ("usually explained as").
2. f7a-20 "On Hering's idea, that's your afterimage": **agree.** Keep the hedged form; the fact-checker decides.
3. f7a-17 pairing: **agree** it's fair, and trim the second sentence (S-10).
4. f7b-11 "a comparison": **fine as a fact**, but it's a restatement (M-12). Keep one of f7b-10/f7b-11.
5. Saturation gloss: **agree.** It's acceptable as a plain gloss, and the washed-out geranium callback is good.
6. Wished-for: (a) an everyday colour-constancy example (white shirt under a lamp): **agree strongly.** 7b's Mondrian beat is the film's most abstract stretch with no viewer anchor; request it from the fact-check. (b) The origin of "Oz": **disagree.** Cut "Oz" instead (S-20). (c) Land's own words "red, white and various shades of pink": **agree.** They are in the N05 evidence column; with fact-check approval they become a U11 quote that sharpens f7b-04's expectation. (d) De Valois: **agree** to leave him out.
7. Picture/rights: **agree** (dress as our own demo plus press pages, Land as a labelled recreation, olo block empty).
8. The ch6→ch7 join ending on the question: **accept the structure.** The reply line needs work (S-13).

## Honesty flags for the fact-check (not a fact-check)

- f8-26 "set off on its own" drops "nearly" (M-13).
- f6b-09 "just past the grey" is added precision (S-9).
- f1-34 drops "at some point", which implies the wish came in 1794 (S-4).
- f0-11 paraphrases "unprecedented saturation" as "no one had seen before" (S-3).
- f6a-31 says "largely why", where E2 has "a big part of why". Probably equal, but check.
- f6a-32 is N14 pending; match the FC replacement wording.
