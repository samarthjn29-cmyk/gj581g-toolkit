# THREE-TAXES: Story Editor notes on draft.md (11 Dec 2026)

Read cold against STORY_EDITOR.md, HEART_CHECKLIST.md, outline.md (the contract) and draft.md / draft.json. No web research.
Lines marked [Sam?] and [Sam's story] are judged only on fit and placement.

## Verdict: REVISE

The film turns. Every chapter has its hinge, the three plants are set and paid by name, the peak (c3-26) lands at about 15:03
(67%), right where the outline wants it, and the ending returns to the drawer. Nothing needs rebuilding. What's wrong is at line
level: five lines say more than the outline's facts allow, the reversal and question counts fail in four parts, the opening
reaches its promise late, and three parts restate themselves.

## Measured counts (tools, not hand-counted)

`story_metrics.py`, per part (ids remapped to a0-a5 in a temp copy so the tool splits the parts; `--people` is unreliable here, so R4 is read by hand below):

| part | min | q/min | rev/min | joke/min | verdict |
|---|---|---|---|---|---|
| Opening | 2.5 | 1.19 | 0.00 | 0.00 | R1 WARN |
| Ch1 Time | 4.6 | 0.22 | 0.66 | 0.00 | R2 WARN |
| Ch2 Headroom | 4.7 | 0.00 | 0.86 | 0.64 | **R2 FAIL**, R3 WARN |
| Ch3 Permission | 4.6 | 0.44 | 0.88 | 0.44 | **R2 FAIL** |
| Ch4 The wanting | 4.7 | 0.43 | 0.86 | 0.43 | **R2 FAIL** |
| Ending | 1.4 | 1.38 | 0.00 | 0.00 | **R1 FAIL** |

`repeat_check.py`: echo 14% in Ch1, 13% in Ch2 and 13% in the Ending, all over the 12% limit. Ch3 is 7%, Ch4 10%.
`script-rhythm.py`: PASS (mean 12.3 words, 11% of sentences 6 words or fewer).
R4 by hand: Ch3 names Woolf, Vincent, Theo, Gulzar, Bimal Roy and Ray (the callback), so 6 people against about 3. The outline
asks for all of them, so this one is deliberate. Keep each to its one line.

## MUST

1. **c1-17 overreaches (honesty).** C02 is a between-group average, self-reported, after two years: about 11 more hours a week
   than the comparison group. The line turns that into "more than a long working day" (11 hours is a long day, not more than
   one), "every single week" (it's an average, not a weekly guarantee) and "handed back" (that implies each person got back
   hours they used to have, but the figure compares two groups). It also drops the "by their own account" hedge just as it
   makes the number vivid. Fix: keep the picture but stay inside the claim. Use "roughly a long working day", drop "every
   single week" and "handed back", and keep the self-report hedge.
2. **c3-14 overreaches (honesty).** C22 is a correlation between parents' income and holding a patent. The outline has no fact
   about talent or ability by income. "A very big gap to put down to talent alone" asks the viewer to conclude that something
   other than talent explains it, so the narrator voice states the film's thesis as proved. That pre-empts the [Sam?] line c3-30
   ("Talent is spread evenly"), which is the opinion Sam hasn't yet signed off. Fix: cut c3-14, or recast it as an open
   question or as Sam's reading.
3. **c3-17b and c3-17c overreach (honesty).** (a) C23's 37% vs 64% is for art "of any kind". The outline gives no singing or
   photography figures by education, so "Even singing and taking photos split along the same line" is a new claim. (b) "The
   same line" joins two different measures: parents' income for patents (C22) and the adult's own schooling for art (C23).
   (c) "Whatever is holding people back there" assumes the gap is a barrier. The data only show a difference, and age, income,
   time or how people answer surveys could all play a part. (d) "It isn't only the cost of materials" rests on no claim at all.
   Fix: cut c3-17b. Either cut c3-17c or recast it as Sam's question ("If singing costs nothing, what's in the way?"), with no
   conclusion stated as fact.
4. **c4-12b overreaches, and c4-12's second sentence goes past the outline (honesty, logic).** "Nobody in that draw needed
   convincing that their work was worth doing" reads the minds of 8,206 people. Applying for money isn't the same as believing
   in your work. The line also contradicts the film's own quotes: the composer (c3-28) and Natasha Waugh (c4-27) both say the
   money gave them permission, so some of them plainly did need it. That undercuts Ch3. "They were in the draw because they
   were already trying" adds eligibility rules the outline doesn't give, and the pool also held "arts workers". Fix: cut
   c4-12b. Keep c4-12 to the outline's wording ("the Irish artists already wanted to make things").
5. **c4-21 adds a fact.** "No money at all, just a story" isn't in the outline or C28. It also carries the logic that leads into
   the keeper ("find someone like you"). Fix: send it to the fact-check, or cut "No money at all" and say only what the
   outline says (they were shown short films).
6. **R2 reversal FAIL in Ch2, Ch3 and Ch4 (rule 14).** Too many "But" turns flatten the real ones. Keep the hinges (c2-37, c3-34)
   and the true turns (c3-10, c4-05, c4-17). Merge or de-"But" the soft ones: c2-22 and c2-22b (cut c2-22, and c2-22b can lose
   its "But"), c3-03b, c3-20b, c4-21, and c4-37 (a [Sam?] line, so leave it to Sam if the rest bring Ch4 under).
7. **R1 question FAIL in the Ending.** e07 ("So, is it your fault?") is the outline's question and stays. Make e09b a statement
   or cut it.
8. **Opening timings (item 13).** The first reversal ("I don't think that's the whole story", o14b) comes at about 1:42 and the
   promise ("three taxes", o16) at about 1:54. The targets are a BUT by 0:45 and the promise by 1:10. The guess task (o06,
   about 0:40) is on time. Fix: trim about 100 words before o16. Candidates are o05b (it restates o05), o08's second clause,
   o11, o13 and o14b, so that the turn "and it's easy to decide the problem was you, but..." and the roadmap land by about
   1:15.
9. **Echo over 12% in Ch1, Ch2 and the Ending (R8, U1).** Restating closers: c1-05b, c1-18b, c1-22b, c2-05, c2-22, c2-31b,
   e05b, e06b. The cut list below clears this.
10. **draft.json needs a mechanical fix so the checks read it.** `repeat_check.py` reads `tags`, but the draft stores them in
    `notes`, so it reports "callbacks tagged: 0" (6 are tagged). There's also no `handles` list (U3), so "money", "hour" and
    "think" show as unhandled. Fix: mirror `notes` into `tags`, and add `"handles": ["the three taxes", "the wanting",
    "headroom", "permission"]`.

## SHOULD

- **c1-10** gives Ray an inner state with no source ("didn't run short of ideas"). The outline only says the money ran out. Keep
  to "he ran short of hours, and of the money that buys hours", or frame it as our reading.
- **c1-18 / c1-18b.** "The money bought time, and the time went into the art" is flat causal wording on a self-reported
  measure. Add a light hedge. "Which is the whole point of the experiment" states the scheme's purpose, which isn't in the
  outline, so cut it (c1-18b is on the cut list anyway).
- **c1-03.** Gloss "junior visualiser" in the same breath (item 9). The Storyteller asked for this too (request 6). It needs a
  fact-checked gloss.
- **c3-13.** Gloss "below-median families" for a global ear, e.g. "the poorer half of families".
- **c2-08.** "It spread fast" (and the picture note "headlines stack up") has no claim behind it. Cut it or hedge it.
- **c2-16b.** "That idea does real harm" is an unsourced claim. Make it Sam's view or cut it.
- **c3-05 / c3-06.** The ear hears "her" as Woolf, since c3-02/03 just said "Virginia Woolf... Her point". The binding rule is
  that the legacy is the narrator's. Say "the narrator" again in c3-05 or c3-06.
- **c3-20.** "You're allowed to do more than this" can be heard as Bimal Roy's words. Mark it as our paraphrase ("as if to
  say") so it isn't taken for a quote.
- **c3-18-c3-20, Gulzar has no payoff.** We meet a man painting cars, someone tells him he's wasting his talent, and then
  nothing. A global viewer doesn't know who Gulzar became. C24 in claims.md has his first film song (Bandini, 1963), but the
  outline doesn't. Ask for it to be fact-checked into the outline. Otherwise the beat is a setup with no turn.
- **c4-16 (ear line).** "The first thing survival eats, and the last thing it gives back" sounds like a finding, but it rests on
  a theory (C29). It's in the outline as a draft ear line. Mark it [Sam?] so Sam owns it as a view.
- **e05b.** "None of that is really about how gifted they were" is the same talent claim as c3-14, said as fact. Cut it (it's on
  the cut list) or leave the point to c3-30 [Sam?].
- **Ch4 order, and Sam's story placement.** Sam's story (c4-22-c4-26) sits well right after the Ethiopia "people like them"
  beat. It's the human answer to it. But it's then followed by the Waugh quote, the policy news (c4-29-c4-31) and the limits
  (c4-32-c4-36), so the film's hope beat is buried under admin. Consider moving c4-29-c4-36 to before c4-17. Ch4 would then
  run twist, limits, hope, Ethiopia, Sam, [Sam?] c4-37. This changes the outline's order, so it needs Claude's or Sam's OK.
  For Sam only: the keeper says "find someone like you who did it anyway", and his story as drafted doesn't yet show that
  step. If someone like him is part of what restarted the wanting, that's the detail that would tie it to the keeper.
- **c4-38 and e03.** Two recaps about 30 s apart. Cut c4-38 (the ending's e03 is the outline's recap).
- **c4-39 and e01.** Both set up skholē ("one last thing hiding in that old Greek word" / "there's that word I asked you to
  keep"). Keep one setup.
- **Ch2 has no person held for any length.** The farmers, Amabile and the factory workers are all anonymous or just names.
  Within the outline's facts, the Irish recipient's quote (c2-23) is the nearest thing to a human. Consider bringing it
  forward, next to the farmers, so the chapter has a voice early.

## TASTE

- "Think about..." opens or turns 10 lines (o05, c1-08, c1-22, c1-29, c2-06b, c2-24, c3-23b, c3-25, c3-31, c4-21). Keep it for
  the anchors (c1-29, c3-31) and vary the rest.
- **c2-35, "they lose the quiet".** "The quiet" is competing with the handle "headroom" (o17 also says "the quiet in your
  head"). Fine if Sam keeps it, but don't add more.
- **c2-05, "a lot less got solved".** The fact is "about a fifth". Let the number do the work.
- **c3-29b, "it's the permission they remembered".** It's a guess at memory. "It's the permission they named" is truer.
- **c1-06b, "they went into the film".** The insurance was borrowed against, not spent. The line is fine as a feeling, but
  keep the picture honest.
- **o14b and o18 ("the one that worried me most") are Sam's views but not marked [Sam?].** The outline's roadmap has the second
  one. Have Sam confirm both.
- **e08 "Mostly, no."** Good. It's the outline's answer and it doesn't preach.

## Heart table

| Chapter | What I felt | Where (line id) | What of mine it touched | Did I care? | Fix |
|---|---|---|---|---|---|
| Opening | curiosity, then recognition | o07, o12 | the thing I used to make, in a drawer | yes | promise too late (MUST 8) |
| 1. Time | tenderness | c1-24, c1-30b | my evening, the guitar I don't pick up | yes | cut the restating closers so c1-26 breathes |
| 2. Headroom | unease, then relief | c2-33, c2-18 | the bill I do sums about at night | yes | the science stretch c2-07-c2-14b runs long with no person |
| 3. Permission | indignation, then loss | c3-13, c3-26/c3-27b | whoever told me to be sensible (c3-31) | yes | matches the plan; keep the stats honest (MUST 2-3) so the indignation is earned |
| 4. The wanting | hope, but faint | c4-16, c4-21 | "I'm just not creative" (c4-15b) | a bit | the hope is buried under policy news and limits; Sam's story still to come |
| Ending | warmth | e08b, e11 | the sketchbook still in the drawer | yes | cut e06b so the keeper is the one thing |

The feelings match the outline's plan in every chapter. Ch4 is the weak one.

## Phone line

**c2-10**, "Then, in 2025, a study of 4,280 people in Hungary looked at it again." (about 8:30). The replication reveal (c2-09,
4 of 20) has just paid off. This is a second debunk of an idea already debunked, it opens with a date, a number and a country,
and c2-11 follows with a jargon sentence ("money-worry cues... poorer people's attention"). There's no person and no "you" from
c2-07 to c2-14b. Fix: fold C15 into one short clause after c2-09, rather than giving it its own beat.
Second risk: **c4-32**, "Now, before we finish..." (about 20:05). It announces the end with two minutes left, straight after
three lines of policy news.

## Cut list (first to go; no fact or caveat is lost)

The draft is 3,570 words against about 3,840, already 7% under. Cut in this order. The first eight remove about 190 words and
clear the echo checks. Sam's story will add some back.

1. c1-05b (repeats o20 and c1-05)
2. c1-18b (restates c1-18)
3. c2-05 (restates c2-03b and c2-04)
4. c2-22 (restates c2-20/21; also fixes an R2 "But")
5. c2-31b (restates c2-31)
6. c4-09 or c4-09b (the same point twice; keep c4-09b's scope, which carries the outline's hedge)
7. c4-12b (MUST 4)
8. e06b (a second "one thing to take" right before the keeper)
9. c3-17b (MUST 3)
10. c4-38 (a double recap with e03)
11. e05b (restates e05; overreach)
12. c1-22b (restates c1-22)
13. c3-05a or c3-05b (two lines on the same envelopes)
14. c3-29b (restates c3-29)
15. c4-08b (restates c4-08)
16. c4-28 (c4-28b says it better)
