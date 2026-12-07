**Verdicts (43 rows): OK 29 · NO CLAIM 9 · FIX 5 · OVERSTATED 0 · WRONG 0**

# WCL-E02 script v6, fact-check 4 (independent checker, 7 Dec 2026)

Method: toolkit/story/FACTCHECK_CHECKLIST.md, Pass 1 on the 43 rows in `WCL-E02_factcheck.csv.todo.md` (spoken line and on-screen note), Pass 2 on acts 4-7 of `WCL-E02_script_v6.json`. Sources checked again for this round:
- **Young 1807**, *A Course of Lectures on Natural Philosophy*, vol. 2, pp. 315-316 (catalogue entry "Dalton on some facts relating to the vision of colours. Manch. M. V. 28"), Wellcome copy, OCR at https://archive.org/details/b33519882_0002. Exact text: "He thinks it probable that the vitreous humour is of a deep blue tinge: but this has never been observed by anatomists, and it is much more simple to suppose the absence or paralysis of those fibres of the retina, which are calculated to perceive red; this supposition explains all the phenomena, except that greens appear to become bluish when viewed by candlelight".
- **Hunt, Dulai, Bowmaker, Mollon 1995**, *Science* 267:984-988. I OCR'd the full text again from http://vision.psychol.cam.ac.uk/jdmollon/papers/DaltonsEye.pdf.
- **Fong et al. 2025**, *Science Advances* 11:eadu1052, full text via PMC12007580 (https://www.ncbi.nlm.nih.gov/pmc/articles/PMC12007580/).
- Arithmetic (python): 1 - 0.92^12 = 0.632 (at least one of 12 men); 12 x 0.08 x 0.92^11 = 0.384 (exactly one).

## Table

| line | verdict | evidence (source, URL) | exact replacement wording for FIX |
|---|---|---|---|
| a2-29 | OK | Young 1807 vol. 2 p.315: "but this has never been observed by anatomists" (archive.org/details/b33519882_0002). The script matches the 1807 text word for word. The bible's E2-04 context paraphrase ("has not been observed") is the one that's off: correct the bible, not the script. | |
| a4-01 | no claim | Bridge line. | |
| a4-50 | OK | Hunt p.984 byline and affiliations: Hunt, Dulai, Bowmaker (Institute of Ophthalmology, London), Mollon (Cambridge). Hunt is first author. The PIC chips match. | |
| a4-63 | OK | Hunt p.985 and note 24: PCR on opsin-gene fragments (about 1.7 kb, and shorter exon fragments), two rounds. "Millions" understates, which is safe (FC2). It calls back a1-12. | |
| a4-51 | OK | Analogy for E2-19. | |
| a4-11 | no claim | Sceptic's question. Hunt p.986 gives the same worry ("Analyses of old DNA by PCR are bedeviled by contamination"). | |
| a4-64 | OK | Young 1807 vol. 2 pp.315-316 is a short catalogue note under Dalton's paper. Act 1 (a1-07, a1-08) gave the guess. PIC "Young, 1807", vol. 2 OK. | |
| a4-59 | OK | Matches Young 1807 p.315 word for word ("much more simple to suppose the absence or paralysis of those fibres of the retina, which are calculated to perceive red"). The only difference is the comma after "retina", which isn't spoken. In the 1807 sentence these words begin "and it is…". The bible's E2-04 quote is also correct. On screen, keep the comma if the real page is shown. | |
| a4-53 | no claim | Transition. | |
| a4-54 | no claim | Analogy cue. | |
| a4-18 | OK | E2-13 (Nathans 1986). Hunt p.985: the LW and MW genes are on the X chromosome. | |
| a4-52 | OK | Hunt p.986: "Our result depends on the absence, rather than the presence, of a gene—a gene whose LW fellow is present." Hunt p.986 is stronger still: non-specific primer pairs "that do not differentiate between MW and LW genes" gave "Only a single LW opsin sequence" (27 clones). "So the DNA was readable" is a fair inference, and it is the argument Hunt makes. "Right next door": the L and M genes sit side by side on the X (E2-13). | |
| a4-55 | OK | E2-02, E2-18. PIC "drawn simply" OK. | |
| a4-66 | OK | Hunt p.984: "the three-receptor theory of von Gentilly and of Young is today generally accepted"; the abstract says it "contradicts Thomas Young's belief that Dalton was a protanope". The E01 callback card matches E01 A7-17/18. | |
| a4-61 | OK | E2-17, hedged with "Probably". | |
| a4-68 | FIX (scope) | "Odds are" is fair: with 8% of men of European descent, P(at least one of 12) = 0.632. Two problems. (1) The population is wrong: the 8% applies to the men counted, not to the viewer's family. A viewer of European descent who lives in India or Hong Kong mostly knows men from lower-rate groups. (2) "One of them" can be heard as "exactly one", and that has only a 0.384 chance. | So say the men you know are of European descent. Pick a dozen. Odds are at least one of them sees some colours differently from most people. |
| a4-62 | OK | E2-26 (Dalton 1798; Hunt p.984 "sky-blue"). | |
| a5-50 | OK | E2-36 ("colours fold onto a simpler scale"). | |
| a5-60 | FIX (framing/listener) | Hunt p.984: Dalton "instructed that after his death his eyes should be dissected to confirm his hypothesis". He died 27 July 1844, so "He never found out" is right. But "sat in them" pictures whole eyes. In fact one eye's humours were poured into watch-glasses, the other was sliced, and what survived are fragments "stored only in air" (Hunt p.984). The bible requires "what was left of his eyes". Also, the answer was "in" his eyes for his whole life, so "about 150 years" only works counted from his death. The PIC "1844 → 1995" is OK (E2-05). | He wanted to know what was wrong with his own eyes. He never found out. The answer waited in what was left of them, for about a hundred and fifty years. |
| a5-52 | OK | E2-25: 1814 and 1821, both within Dalton's life (1766-1844). The PIC chip (Darwin had the 1821 edition on the Beagle) is OK. | |
| a5-53 | no claim | Sets up a wrong idea. The PIC carries the WRONG IDEA tag. | |
| a5-54 | FIX (consistency) | FC3 already flagged "one of his three numbers" in a5-16: it clashes with a4-55 ("gave him two, not three") and a5-57 ("only two numbers"). v6 brings the phrase back. The first sentence is OK: a yellowed lens absorbs short-wave light, not green (Hunt p.984). | But nothing is filtering out the green. His middle number was simply never there. |
| a5-55 | OK | Hunt p.988: their deuteranope saw P. zonale in daylight as "similar to that of the sky, but slightly desaturated". Hunt p.987: pinks lie "on the blue side" of the deuteranope's neutral line. | |
| a5-56 | OK | E2-26 and E2-36. The petal's reflectance doesn't change; the light does. | |
| a5-57 | OK | E2-36. This is our simplification (FC2): it is drawn simply, and Hunt is never credited for it on screen. | |
| a5-62 | OK | Machado 2009 run (FC2): typical geranium pinks come out almost neutral grey, so "pale and washed out" fits. The PIC ("exactly as the render outputs it", SIMULATED) is OK. | |
| a5-35 | OK | E2-27. It matches FC2 pass 2 item 1 ("what he'd confuse, not what he'd call it"). a5-36 adds the bible's "how they felt", so the two lines together meet the SIMULATED rule. | |
| a5-58 | OK | E2-02. It is a fair plain-words version of "lacking the middlewave photopigment". | |
| a6-55 | no claim | Bridge. | |
| a6-50 | OK | Fong 2025 abstract: "In practice, we confirm a partial expansion of colorspace toward that theoretical ideal" (PMC12007580). "Partial success" is a fair paraphrase and, if anything, undersells. If a quote goes on screen, use the paper's words, "a partial expansion of colorspace". | |
| a6-51 | OK | E2-31 (Barbur, FC1). The PIC chip names him. | |
| a6-52 | OK | E2-15. | |
| a6-17 | no claim | Promise, logged in FC2 item 10. | |
| a6-53 | OK | Fong 2025: when the same microdoses are "jittered" by a few microns, "subjects perceive the stimulating laser's natural color". The light stays the same; only the targeting changes. | |
| a6-54 | OK | E2-18. "Made from the numbers your cones send on" doesn't say "only", and the surround and after-effects also act through cone signals, so it stays inside E2-18's caveat (said at a3-30, paid at a7-19a). "Three, for most of you" follows FC3. Bookkeeping: src should be E2-18, E2-28, not "reflection". | |
| a7-57 | FIX (fair framing) | E2-37 / Hunt p.984: Dalton *supposed* the vitreous humour was tinted blue. He never looked inside his own eyes; Ransome did, after Dalton's death (a7-58). "He looked in the fluid" can be heard as Dalton examining it himself. | Which is the opposite of where Dalton looked for the answer. He blamed the fluid inside his eyes. |
| a7-58 | OK | Hunt p.984: Ransome "collected the humors of one eye into watch glasses and found them to be 'perfectly pellucid'". Singular "watch-glass" is a fair simplification. a7-06 covers the yellow lens. | |
| a7-59 | FIX (contradiction) | Four of the five items match earlier claims: fragments (E2-07, act 1/2), the screen with no yellow dot (E2-15, act 3), the page where one gene never rose (E2-02/E2-19, act 4), and the colour no screen can show (E2-31, act 6). But "The flower that changed with the candle" contradicts a5-56 ("The flower doesn't change. The light does."). FC2 kept "not the petal" in a7-13 for this reason. PIC OK (geranium tagged SIMULATED). | Slide that glass over every clue in this story. The fragments. The screen with no yellow dot. The page where one gene never rose. The flower that looked different by candlelight. The colour no screen can show. |
| a7-51 | OK | E2-32 (Opticks 1704). The gloss passed in FC2 (a7-09). | |
| a7-60 | OK | E2-18, E2-32, E2-30. "Made from" isn't "only from". The caveat (a7-19a) follows within about 30 s, and the afterimage (a7-27, "your own tired cones and visual system") agrees with it. | |
| a7-54 | no claim | Series question. | |
| a7-55 | no claim | Dare setup. | |
| a7-56 | OK | E2-33. "Most people" is hedged enough (FC2 a7-25). | |

## Pass 2 (acts 4-7, doubtful first-time viewer)

1. **Contradiction: a7-59 vs a5-56.** Act 5's "aha" is that the flower doesn't change and the light does. Act 7's recap then says the flower "changed with the candle". Fixed above.
2. **Two vs three numbers (a4-55, a5-54, a5-57, a7-18).** The episode says Dalton had two numbers, then "one of his three numbers was never there". A careful viewer asks whether he had two or three. Fixed in a5-54. a3-35 ("one of his three was simply never there") has the same wording. It passed in FC2 and comes before the two-numbers idea, but "the middle one of the three" would be cleaner if it is ever reopened.
3. **Hidden assumption (a4-68).** The 8% applies to the men you count, not to your family. Fixed above, which also removes the "exactly one" reading.
4. **Bible vs source, E2-04 context.** Young's 1807 text says "has **never** been observed by anatomists". The script (a2-29) is right and the bible's paraphrase is wrong. Correct the bible so a later rewrite doesn't "fix" the script back.
5. **Who looked (a7-57, a5-60).** Dalton guessed and asked; Ransome looked; the fragments were dried. Both lines now say so without implying Dalton examined anything or that whole eyes survived.
6. **The absence argument (a4-11..a4-52).** It now holds up. The contamination answer (a4-12..16) and the readable-DNA line (a4-52) together answer "maybe the copying just failed". Optional, not needed: Hunt's strongest point is that primers which copy *both* genes still found only L (27 clones). A PIC chip could carry that.
7. **Causal reach of the candle (a5-22, a5-57).** The candle crossing the grey point is our simplification (E2-36), not Hunt's stated mechanism. It is drawn simply. Keep "Hunt 1995" off those frames.
8. **The "made from your cones" claim (a6-54, a7-60).** Neither line says "only". The caveat is said at a3-30 and paid off at a7-19a before the dare, and the afterimage line credits "cones and visual system". This is consistent, and no change is needed.
9. **Olo framing (a6-50).** The paper says "partial expansion of colorspace". The script's "partial success" is fair. Use the paper's words if a quote goes on screen. Minor point: three of the five subjects were coauthors (Fong 2025 Methods). "Two of them were the lead scientists" (a6-07) is still true.
10. **Production note, not fact.** The a4-54 and a4-18 PICs both have the book "fall open at one spread". Let one line do it.
11. **Cold viewers.** a4-66 ("Last episode left one thing to hold") explains itself in the same line. No other row in acts 4-7 needs E01.

OK ids: a2-29, a4-50, a4-63, a4-51, a4-64, a4-59, a4-18, a4-52, a4-55, a4-66, a4-61, a4-62, a5-50, a5-52, a5-55, a5-56, a5-57, a5-62, a5-35, a5-58, a6-50, a6-51, a6-52, a6-53, a6-54, a7-58, a7-51, a7-60, a7-56

NO CLAIM ids: a4-01, a4-11, a4-53, a4-54, a5-53, a6-55, a6-17, a7-54, a7-55
