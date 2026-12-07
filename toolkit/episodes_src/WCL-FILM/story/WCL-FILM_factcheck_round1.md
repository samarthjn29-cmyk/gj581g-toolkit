# WCL-FILM "Where Colour Lives": fact-check round 1 (script v1)

Checker: independent agent (did not write the script; did not edit script or CSV). Date: 8 Dec 2026.
Method: toolkit/story/FACTCHECK_CHECKLIST.md. Pass 1 on all 291 rows in `WCL-FILM_factcheck.csv.todo.md` (the 26 verbatim-reuse rows already passed were not re-checked), including each line's pic note. Pass 2 on the whole script.
Rows that restate an already-checked fact (E1 locked line, E2-xx claim / E2 v6 line, or N-xx gate0 replacement wording) at the same or weaker hedge pass on that evidence; the row relied on is named.
Arithmetic (python): 1995-1844 = 151; 1 - 0.92^12 = 0.632; Dalton's age at death 77; 1704-1666 = 38; Land "25 years ago" from 1977 = 1952; 57+30+11+2 = 100.

New sources read this round:
- Fong et al. 2025, Sci Adv 11:eadu1052, full text via PubMed Central PMC12007580 (doi 10.1126/sciadv.adu1052).
- Deeb SS 2005, Clin Genet 67:369, "The molecular basis of variation in human color vision" (doi 10.1111/j.1399-0004.2004.00343.x): "deuteranopes, approximately 1% of males"; 8% among Caucasian males. It cites Sharpe et al. 1999 and Motulsky & Deeb 2001.
- Land 1977, Sci Am 237(6) (CMU copy): the 1959 projection, "peppers are green ... the lemon and bananas are pale yellow ... the design on the plate is blue"; the experiments "started 25 years ago".
- Crane & Piantanida 1983, Science 221:1078 (PubMed 17736657, doi 10.1126/science.221.4615.1078); Hsieh & Tse 2006, Vision Res 46:2251 (doi 10.1016/j.visres.2005.11.030).
- Mollon & Cavonius 2012 abstract (Chalmers research record 156379).
- Not reached: Sharpe et al. 1999 Table, Birch 2012 Table 1 (subtype rows). Deeb 2005 is a peer-reviewed review that summarises them.

**Counts (291 rows):** OK 243 · NO CLAIM 35 · FIX 9 · OVERSTATED 4 · WRONG 0. In addition, 6 rows have a picture-note fix where the spoken line is OK: f3-01, f6a-06, f1-23, f5-30, f6a-28, f9-14. The f0-13 pic note goes with its spoken fix.

## Pass 1

| line | verdict | evidence / prior row relied on | exact replacement |
|---|---|---|---|
| f0-02 | OK | Restates E1:a6-05, E1:a6-09, E2-06 at the same or weaker hedge. |  |
| f0-03 | OK | Restates E1:a6-09 at the same or weaker hedge. |  |
| f0-04 | OK | E1:a6-04 ("All he can do now is what Dalton asked"); Hunt 1995 abstract "He instructed that his eyes should be examined after his death". Same strength as E1. |  |
| f0-05 | NO CLAIM | No factual claim (src: task (U8)). |  |
| f0-06 | NO CLAIM | No factual claim (src: reflection). |  |
| f0-07 | OK | Restates E1:a6-03, E1:a6-04 at the same or weaker hedge. |  |
| f0-08 | OK | Restates E2-26, E1:a1-03, E1:a2-14 at the same or weaker hedge. |  |
| f0-09 | OK | P01 (gate0): Henry 1854 "strongly expressed wish"; Hunt 1995. Fair idiom. |  |
| f0-10 | OK | E2-05 / E1:a1-07; python 1995-1844 = 151, said "about a hundred and fifty" per language rule. Pic "1844 to 1995 (151)" matches. |  |
| f0-11 | OVERSTATED | Fong et al. 2025 Sci Adv 11:eadu1052 (PMC12007580, read): "Subjects report that olo ... appears blue-green of unprecedented saturation, when viewed relative to a neutral gray background." The subjects reported unprecedented saturation (to them); the claim that the colour lies beyond the natural gamut is the team's, and is disputed (E2-31, f8-19). "Five people say no one had seen before" puts a universal novelty claim in the subjects' mouths, and the opening states as fact what ch8 later says is disputed. | And that answer leads somewhere he could never have pictured. To a blue-green so saturated that the five people who saw it called it unprecedented. |
| f0-12 | NO CLAIM | No factual claim (src: reflection (film question)). |  |
| f0-13 | FIX | Consistency, not source: the case board (f1-35 pic, f3-25, f5-40) names the five as flower, light, FLUID, cones, brain. Saying "The eye" as suspect three, then "two more you carry around with you", is muddled: the eye is also carried around, and the cones are in the eye. Pic note (flower, beam, eye) must match. | We'll test five suspects. The flower. The light. The fluid inside the eye. And two more, further in. Then we'll get to the answer.  PIC: icons flower, beam, eye-with-fluid hatching; saffron arrow to a blank space. |
| f0-14 | OK | Restates E2:a1-18a at the same or weaker hedge. |  |
| f1-01 | OK | Restates E1:a1-01 at the same or weaker hedge. |  |
| f1-02 | OK | Restates E1:a1-02 at the same or weaker hedge. |  |
| f1-03 | OK | Restates E1:a2-01, E1:a2-02 at the same or weaker hedge. |  |
| f1-04 | OK | E1:a2-02. Note: Dalton's journal began in 1787, before this 1792 scene; "he'll keep" is still true (1792-1844 is over fifty years). Optional: "He keeps a diary of the weather, every single day, for more than fifty years." |  |
| f1-05 | OK | Restates E1:a1-03, E2-26 at the same or weaker hedge. |  |
| f1-06 | OK | Restates E1:a1-03, E2-26 at the same or weaker hedge. |  |
| f1-07 | OK | Restates E1:a2-04 at the same or weaker hedge. |  |
| f1-08 | NO CLAIM | No factual claim (src: reflection). |  |
| f1-09 | FIX | E1:a1-04 / Dalton 1798 (S14): the friends "all agreed ... except my brother". Listener test: "Only one person sees what Dalton sees" can be heard as one person in the world. | His friends say it looks much the same by candle as by day. Only one of them sees what Dalton sees. |
| f1-10 | OK | Restates E1:a1-04 at the same or weaker hedge. |  |
| f1-11 | OK | Restates E1:a2-05 at the same or weaker hedge. |  |
| f1-12 | OK | Restates E1:a2-06 at the same or weaker hedge. |  |
| f1-13 | OK | Restates E1:a2-07 at the same or weaker hedge. |  |
| f1-14 | OK | Restates E1:a2-08 at the same or weaker hedge. |  |
| f1-15 | OK | Restates E1:a2-08 at the same or weaker hedge. |  |
| f1-16 | OK | Restates E1:a2-09 at the same or weaker hedge. |  |
| f1-17 | OK | Restates E1:a2-11, E2-20 at the same or weaker hedge. |  |
| f1-18 | NO CLAIM | No factual claim (src: reflection). |  |
| f1-19 | OVERSTATED | E1:a2-13 put this inside "Picture it from the inside ... you". Stated about all eight in a hundred men it is false: many are tested and told. E2:a4-40 hedges ("Maybe he doesn't even know"). | Some of them have never been told their red is different. They use the same colour names as everyone else. Grass, cherries, sky. |
| f1-20 | OK | Restates E1:a2-14 at the same or weaker hedge. |  |
| f1-21 | OK | Restates E1:a1-06, E1:a3-01 at the same or weaker hedge. |  |
| f1-22 | OK | Restates E1:a3-03, E2-08 at the same or weaker hedge. |  |
| f1-23 | OK | E1:a3-03 ("his first paper to the Society"). Pic note: the title page is from the printed Memoirs (vol. 5, 1798), not 1794; label "read 1794, printed 1798" if a date shows. |  |
| f1-24 | OK | Restates E1:a3-04 at the same or weaker hedge. |  |
| f1-25 | OK | Restates E1:a3-05, E2-23 at the same or weaker hedge. |  |
| f1-26 | OK | Restates E1:a3-06 at the same or weaker hedge. |  |
| f1-27 | OK | Restates E1:a3-07 at the same or weaker hedge. |  |
| f1-28 | OK | Restates E1:a3-07, E2-35 at the same or weaker hedge. |  |
| f1-29 | OK | Restates E1:a3-08, E1:a3-09 at the same or weaker hedge. |  |
| f1-31 | OK | Restates E1:a3-10 at the same or weaker hedge. |  |
| f1-32 | OK | Restates E1:a3-11 at the same or weaker hedge. |  |
| f1-33 | OK | Restates E1:a3-11 at the same or weaker hedge. |  |
| f1-34 | OK | Restates E1:a3-14 at the same or weaker hedge. |  |
| f1-36 | NO CLAIM | No factual claim (src: reflection (scope line, U9)). |  |
| f1-35 | NO CLAIM | No factual claim (src: reflection (case board, U5)). |  |
| f1-37 | OK | Restates E1:a3-15 at the same or weaker hedge. |  |
| f2-01 | OK | Restates E1:a4-01 at the same or weaker hedge. |  |
| f2-02 | OK | Restates E1:a4-02 at the same or weaker hedge. |  |
| f2-03 | OK | Restates E1:a4-03 at the same or weaker hedge. |  |
| f2-04 | OK | Restates E1:a4-04, E1:a4-05 at the same or weaker hedge. |  |
| f2-05 | FIX | E1:a4-06 says "most people who thought about it believed". Dropping the qualifier widens the claim to all people in 1666. | At the time, most people who thought about it believed something simple. White light is pure. The glass changes it, and that makes the colours. |
| f2-06 | OK | Restates E1:a4-07 at the same or weaker hedge. |  |
| f2-07 | OK | Restates E1:a4-08 at the same or weaker hedge. |  |
| f2-08 | OK | Restates E1:a4-09 at the same or weaker hedge. |  |
| f2-09 | OK | Restates E1:a4-09 at the same or weaker hedge. |  |
| f2-10 | NO CLAIM | No factual claim (src: reflection). |  |
| f2-11 | OK | Restates E1:a4-11 at the same or weaker hedge. |  |
| f2-12 | OK | Restates E1:a4-10 at the same or weaker hedge. |  |
| f2-13 | OK | Restates E1:a4-10 at the same or weaker hedge. |  |
| f2-14 | OK | Restates E1:a4-10 at the same or weaker hedge. |  |
| f2-15 | OK | Restates E1:a4-12 at the same or weaker hedge. |  |
| f2-16 | OK | Restates E1:a5-01, E1:a5-02 at the same or weaker hedge. |  |
| f2-17 | OK | Restates E1:a5-02, E2-32 at the same or weaker hedge. |  |
| f2-18 | OK | Restates E1:a5-03, E1:a5-04 at the same or weaker hedge. |  |
| f2-19 | OK | Restates E1:a5-06 at the same or weaker hedge. |  |
| f2-20 | OK | Restates E1:a5-06 at the same or weaker hedge. |  |
| f2-21 | OK | Restates E1:a5-07, E2-26 at the same or weaker hedge. |  |
| f2-22 | FIX | E1:a5-05 is hedged "on Newton's view". The bible bars strengthening a hedge; here the film states it as its own finding in chapter 2, before cones and brain are tested. | So, on Newton's view, the colour isn't in the flower. Or in the light. It happens where the light meets whoever is looking. |
| f2-23 | NO CLAIM | No factual claim (src: reflection (case board, U5)). |  |
| f2-24 | OK | Restates E1:a5-11, E1:a5-12 at the same or weaker hedge. |  |
| f2-25 | OK | Restates E1:a5-13, E1:a3-13 at the same or weaker hedge. |  |
| f3-01 | OK | E1:a6-01. PIC FIX: the note says "the same stamp as f0-01", but the script has no f0-01 line (it starts at f0-02). Point to f1-21's "Manchester, 31 Oct 1794" stamp, or add f0-01. |  |
| f3-02 | OK | Restates E1:a6-02 at the same or weaker hedge. |  |
| f3-03 | OK | Restates E1:a6-03 at the same or weaker hedge. |  |
| f3-04 | OK | Restates E1:a6-03 at the same or weaker hedge. |  |
| f3-05 | OK | Restates E1:a6-04 at the same or weaker hedge. |  |
| f3-06 | OK | Restates E1:a6-05 at the same or weaker hedge. |  |
| f3-07 | OK | Restates E2-06, E2:a1-23, E2:a1-24 at the same or weaker hedge. |  |
| f3-08 | OK | Restates E1:a6-06, E2-06 at the same or weaker hedge. |  |
| f3-09 | OK | Restates E1:a6-07, E1:a6-08, E2-06 at the same or weaker hedge. |  |
| f3-10 | NO CLAIM | No factual claim (src: callback to f0-05). |  |
| f3-11 | OK | Restates E1:a6-09 at the same or weaker hedge. |  |
| f3-12 | OK | Restates E1:a6-10 at the same or weaker hedge. |  |
| f3-13 | OK | Restates E1:a6-11 at the same or weaker hedge. |  |
| f3-14 | OK | Restates E1:a6-12 at the same or weaker hedge. |  |
| f3-15 | OK | Restates E1:a6-13 at the same or weaker hedge. |  |
| f3-16 | OK | Restates E1:a6-14 at the same or weaker hedge. |  |
| f3-17 | OK | Restates E1:a6-14 at the same or weaker hedge. |  |
| f3-18 | OK | Restates E1:a6-15 at the same or weaker hedge. |  |
| f3-19 | OK | Restates E1:a6-17 at the same or weaker hedge. |  |
| f3-20 | OK | Restates E1:a6-17 at the same or weaker hedge. |  |
| f3-21 | OK | Restates E2-07 at the same or weaker hedge. |  |
| f3-22 | OK | E2-08 (Dalton Hall, then Lit & Phil); E1:a3-03 for the first paper to the Society. "Where he read his first paper" is fine because the Lit and Phil is the place named. |  |
| f3-23 | OK | Restates E2-08 at the same or weaker hedge. |  |
| f3-24 | OK | Restates E2-08, E1:a7-01 at the same or weaker hedge. |  |
| f3-25 | NO CLAIM | No factual claim (src: reflection (case board, U5)). |  |
| f3-26 | OK | Restates E1:a6-16 at the same or weaker hedge. |  |
| f4-01 | OK | Restates E2:a2-05 at the same or weaker hedge. |  |
| f4-02 | OK | Restates E2-09 at the same or weaker hedge. |  |
| f4-03 | OK | Restates E2-09, E2:a2-07 at the same or weaker hedge. |  |
| f4-04 | OK | Restates E2:a2-08 at the same or weaker hedge. |  |
| f4-05 | OK | Restates E2-09 at the same or weaker hedge. |  |
| f4-06 | OK | Restates E2-10, E2:a2-11b at the same or weaker hedge. |  |
| f4-07 | OK | Restates E2-11, E2:a2-12 at the same or weaker hedge. |  |
| f4-08 | OK | Restates E2-11 at the same or weaker hedge. |  |
| f4-10 | OK | Restates E2:a2-15 at the same or weaker hedge. |  |
| f4-11 | OK | Restates E2-12 at the same or weaker hedge. |  |
| f4-12 | OK | Restates E2-12 at the same or weaker hedge. |  |
| f4-13 | OK | E2-12 / E2:a2-18 (FC3 OK). Holmgren (1831-1897), born Linkoping, first professor of physiology at Uppsala: "Swedish physiologist" is right (Wikipedia/encyclopedia.com as leads; Uppsala kyrkogardar biography). Mollon & Cavonius 2012 (Surv Ophthalmol 57:178; Chalmers record) call him "the ophthalmologist Frithiof Holmgren", so both labels are in use; "physiologist" matches his chair. The gloss "someone who studies how the body works" is fine. |  |
| f4-14 | OK | Restates E2-12, E2:a2-20 at the same or weaker hedge. |  |
| f4-15 | OK | E2-12: Mollon & Cavonius 2012 abstract (Chalmers research record): "the accident cannot be attributed to color blindness alone". Year 2012 correct. |  |
| f4-16 | OK | Restates E2:a2-09 at the same or weaker hedge. |  |
| f4-17 | OK | Restates E2:a2-23 at the same or weaker hedge. |  |
| f4-18 | OK | E1:a6-13..16: opening the eye (Ransome) found nothing; the sensing part could not be checked in 1844. |  |
| f4-19 | FIX | E2-14: Young's lecture was 1801/1802. "Decades before" undersells it: 73 years before the 1875 crash and 184 years before the 1986 genes (python). | Someone needed a way in. And the way in was an idea one man had made famous long before. |
| f5-01 | NO CLAIM | No factual claim (src: reflection (bridge from ch4)). |  |
| f5-02 | OK | Restates E1:a7-02 at the same or weaker hedge. |  |
| f5-04 | OK | Restates E2:a3-06 at the same or weaker hedge. |  |
| f5-05 | OK | Restates E2:a3-07 at the same or weaker hedge. |  |
| f5-06 | OK | Restates E2-14 at the same or weaker hedge. |  |
| f5-08 | OK | Restates E2-14 at the same or weaker hedge. |  |
| f5-09 | NO CLAIM | No factual claim (src: reflection). |  |
| f5-10 | NO CLAIM | No factual claim (src: reflection (viewer task U8)). |  |
| f5-12 | NO CLAIM | No factual claim (src: reflection). |  |
| f5-13 | OK | Restates E2:a3-13 at the same or weaker hedge. |  |
| f5-16 | OK | Restates E2-15 at the same or weaker hedge. |  |
| f5-19 | OK | Restates E2-16 at the same or weaker hedge. |  |
| f5-20 | NO CLAIM | No factual claim (src: reflection (delight peak)). |  |
| f5-21 | OK | Restates E2:a3-21; E2-17 at the same or weaker hedge. |  |
| f5-22 | OK | Restates E2-17; E2:a3-22 at the same or weaker hedge. |  |
| f5-24 | OK | Restates E2:a3-24 at the same or weaker hedge. |  |
| f5-25 | NO CLAIM | No factual claim (src: reflection). |  |
| f5-26 | OK | Restates E2-18 at the same or weaker hedge. |  |
| f5-26b | OK | Restates E2-18 at the same or weaker hedge. |  |
| f5-28 | OK | Restates E2-15; E2-18; E2:a3-29 at the same or weaker hedge. |  |
| f5-29 | OK | Restates E2-18 (footnote, planted for ch7) at the same or weaker hedge. |  |
| f5-30 | OK | E2-04; E1:a3-05. PIC: "Dalton's 1794 paper page" - the printed page is 1798 (read 1794). Label accordingly. |  |
| f5-31 | OK | Restates E2-04 at the same or weaker hedge. |  |
| f5-32 | OK | Restates E2-04 at the same or weaker hedge. |  |
| f5-34 | OK | Restates E2-03 at the same or weaker hedge. |  |
| f5-35 | OK | Restates E2-03 ("long tradition"); language rule at the same or weaker hedge. |  |
| f5-36 | NO CLAIM | No factual claim (src: reflection). |  |
| f5-37 | OK | Restates E2:a2-33 at the same or weaker hedge. |  |
| f5-39 | NO CLAIM | No factual claim (src: reflection). |  |
| f5-40 | NO CLAIM | No factual claim (src: case board (device)). |  |
| f5-41 | OK | Restates E1:a6-09..13 (callback); reflection at the same or weaker hedge. |  |
| f5-42 | NO CLAIM | No factual claim (src: reflection (hinge THEREFORE)). |  |
| f6a-01 | OK | E2-13 (genes 1986) and E2-19 (PCR from specks): the two steps are those. |  |
| f6a-02 | OK | Restates E2-13 at the same or weaker hedge. |  |
| f6a-03 | OK | Restates E2-13 at the same or weaker hedge. |  |
| f6a-04 | OK | Restates E2-13 at the same or weaker hedge. |  |
| f6a-05 | OK | Restates E2-01; E2:a4-50 at the same or weaker hedge. |  |
| f6a-06 | OK | E2-19. PIC FIX: Hunt's photo shows the preserved fragments (the museum object is about 25 mm); a "millimetre scale bar" on that photo would mislabel it. Show the photo captioned "the dried fragments (photo 1982)", then a separate carved speck with the 1 mm bar and rice grain. |  |
| f6a-07 | OK | Restates E2-19; E2:a4-06 at the same or weaker hedge. |  |
| f6a-08 | OK | Restates E2-19 at the same or weaker hedge. |  |
| f6a-10 | NO CLAIM | No factual claim (src: reflection). |  |
| f6a-12 | OK | Restates E2-19 at the same or weaker hedge. |  |
| f6a-13 | NO CLAIM | No factual claim (src: counter (U5)). |  |
| f6a-14 | OK | Restates E2-19 at the same or weaker hedge. |  |
| f6a-15 | NO CLAIM | No factual claim (src: counter (U5)). |  |
| f6a-16 | OK | Restates E2-19; E2:a4-15..16 at the same or weaker hedge. |  |
| f6a-17 | OK | Restates E2-19 at the same or weaker hedge. |  |
| f6a-18 | OK | Restates E2-13; E2-19 (analogy carried) at the same or weaker hedge. |  |
| f6a-19 | OK | Restates E2:a4-19 (drawn simply) at the same or weaker hedge. |  |
| f6a-21 | OK | Restates E2-19; E2-02 at the same or weaker hedge. |  |
| f6a-22 | OK | Restates E2-19; E2:a4-52 at the same or weaker hedge. |  |
| f6a-23 | OK | Restates E2-03 at the same or weaker hedge. |  |
| f6a-24b | OK | E2-02, E2-05, E1:a3-14, P01. Dalton asked for the examination to find out why he saw colours as he did; the 1995 DNA result answers that, 151 years late. "Gave his eyes for" is the P01 idiom already passed. Consistent with f0-10 "He never found out". |  |
| f6a-25 | OK | Restates E2-02; E2:a4-26 at the same or weaker hedge. |  |
| f6a-26 | OK | Restates E2-03; E2:a4-66 at the same or weaker hedge. |  |
| f6a-28 | OK | E2-35, E2-22 (Hunt p.987). PIC: "Dalton's 1794 page" - printed 1798; label "read 1794". |  |
| f6a-29 | OK | Restates E2-17; E2:a4-61 (task, pays "Hold that number") at the same or weaker hedge. |  |
| f6a-30 | OK | Restates E2-20 at the same or weaker hedge. |  |
| f6a-31 | OK | Restates E2-20 at the same or weaker hedge. |  |
| f6a-32 | OK | N14 now sourced. Judd 1944, J Res NBS 33:407 (primary, S13): deuteranopia "occurring in about one percent of otherwise normal human males". Deeb 2005, Clin Genet 67:369 (doi 10.1111/j.1399-0004.2004.00343.x, read): "no functional green cones (deuteranopes, approximately 1% of males)", 8% total among Caucasian males, citing Sharpe et al. 1999 and Motulsky & Deeb 2001. Sharpe 1999 table and Birch 2012 Table 1 still not reached directly; Wikipedia's uncited subtype table (1.1%) agrees. "About one man in a hundred" is safe at this hedge. Keep "about". |  |
| f6a-33 | OK | E2-20, E2:a4-68 (FC2 OK); python 1 - 0.92^12 = 0.632, so "odds are" holds. |  |
| f6b-01 | OK | Restates E2-26 (compressed, U4) at the same or weaker hedge. |  |
| f6b-03 | OK | Restates E2:a5-53 (obvious answer) at the same or weaker hedge. |  |
| f6b-04 | OK | Restates E1:a3-10; E1:a6-13 (callback) at the same or weaker hedge. |  |
| f6b-05 | OK | Restates E2-02; E2:a5-54 (break) at the same or weaker hedge. |  |
| f6b-05b | OK | Restates E2-02,E2:a5-54 at the same or weaker hedge. |  |
| f6b-06 | OK | Restates E2-36 at the same or weaker hedge. |  |
| f6b-07 | OK | Restates E2-36 (handle) at the same or weaker hedge. |  |
| f6b-08 | OK | Restates E2-36; E2:a5-19 at the same or weaker hedge. |  |
| f6b-09 | FIX | E2 FC2 row a5-20 already fixed this exact wording. Hunt 1995 p.987: the pink of a Pelargonium zonale they measured, and other flowers, "lie on the blue side" of the deuteranope neutral line. That was a modern specimen, not Dalton's flower. | In daylight, a pink geranium like his lands on the blue side of the grey. |
| f6b-10 | OK | Restates E2-26 at the same or weaker hedge. |  |
| f6b-12 | OK | Restates E2-27 at the same or weaker hedge. |  |
| f6b-13 | OK | Restates E2-27; E2:a5-25..62 at the same or weaker hedge. |  |
| f6b-14 | OK | Restates E2-27; E2:a5-28 at the same or weaker hedge. |  |
| f6b-15 | OK | Restates E2-27; E2:a5-34 at the same or weaker hedge. |  |
| f6b-16 | OK | Restates E2-26 at the same or weaker hedge. |  |
| f6b-18 | OK | Restates E2-26; E1:a1-03 (callback) at the same or weaker hedge. |  |
| f6b-19 | OK | Restates E2-27 at the same or weaker hedge. |  |
| f6b-20 | OK | Restates E2-27; E2:a5-37 at the same or weaker hedge. |  |
| f6b-22 | OK | E2-02, E2-22, E2-36: the missing M pigment accounts for Dalton's confusions. Case-board device. |  |
| f6b-23 | OK | Restates E2:a4-31b (hinge BUT) at the same or weaker hedge. |  |
| f6b-24 | NO CLAIM | No factual claim (src: reflection (end question, to ch7)). |  |
| f7a-01 | NO CLAIM | No factual claim (src: reflection (bridge; answers f6b-24 "So where does that happen?")). |  |
| f7a-02 | OK | Restates E2-18 (footnote planted f5-29); E2:a7-19a at the same or weaker hedge. |  |
| f7a-03 | OK | Restates N01; E2-33; E2:a7-21 (task, U8) at the same or weaker hedge. |  |
| f7a-04 | OK | Restates N01; E2:a7-22 at the same or weaker hedge. |  |
| f7a-07 | OK | Restates N01; E2-33; reflection at the same or weaker hedge. |  |
| f7a-08 | OK | Restates N01; E2-33 at the same or weaker hedge. |  |
| f7a-11 | OK | Restates E1:a6-06; E2-06; E2:a7-29 (callback) at the same or weaker hedge. |  |
| f7a-12 | OK | Restates N01; E2-33 at the same or weaker hedge. |  |
| f7a-13 | OK | Restates N02 (plus a plain gloss) at the same or weaker hedge. |  |
| f7a-14 | OK | Restates N02 at the same or weaker hedge. |  |
| f7a-15 | OK | Restates N02 (mini task) at the same or weaker hedge. |  |
| f7a-16 | OVERSTATED | Crane & Piantanida 1983, Science 221:1078 (PubMed 17736657, doi 10.1126/science.221.4615.1078): reddish green and yellowish blue "are not normally realizable", but with stabilised retinal images subjects reported seeing them. Hsieh & Tse 2006, Vision Res 46:2251 (doi 10.1016/j.visres.2005.11.030) dispute that. "Not anyone" is too absolute; "normally" covers it. | In ordinary seeing, nobody sees those. Not you, not me. |
| f7a-17 | OK | Restates E2-15; E2-16 (callback to ch5) at the same or weaker hedge. |  |
| f7a-18 | OK | Restates N02 at the same or weaker hedge. |  |
| f7a-19 | OK | Restates N02 (handle) at the same or weaker hedge. |  |
| f7a-20 | OK | Hedged "On Hering's idea". Hering's theory accounts for complementary afterimages through opposed processes (S01 talks; standard textbook account). Works because the line attributes the mechanism to Hering, not to modern science. See pass 2 item 2 on matching it with f7a-09. |  |
| f7a-21 | OK | N03 (gate0 FIX wording): hue cancellation, Jameson & Hurvich 1955 JOSA 45:546; Hurvich & Jameson 1955, 1957. Leaving the names to the on-screen citation is fine; nothing is lost factually. "each colour's opposite" = the opponent hue, matching N03. |  |
| f7a-24 | FIX | N04 / S04: the opponent wiring was found in retina and brain (De Valois 1966 was in monkey LGN; S04 Godat 2024 puts colour-appearance opponency in cortex). "In the eye" is too narrow and contradicts f7a-25 ("retina and brain"). | So, was Hering right? Partly. His pairs sent people looking for that wiring in the eye and the brain. |
| f7a-25 | OK | Restates N04 at the same or weaker hedge. |  |
| f7a-26 | OK | Restates N04; Pass 2 item 3 at the same or weaker hedge. |  |
| f7a-27 | OK | Restates N04 at the same or weaker hedge. |  |
| f7a-28 | OK | N02 (Hering p.109). Under ordinary viewing this holds; see f7a-16 for the lab exception. "Try as you like" addresses the viewer's ordinary seeing. |  |
| f7b-01 | OK | Restates reflection (bridge, 7b); N05 ("the same scene") at the same or weaker hedge. |  |
| f7b-02 | FIX | Land 1977 Sci Am 237(6) (CMU copy, read): "In 1959 I described in these pages a series of experiments"; the same article says the train of experiments "started 25 years ago" (1977-25 = 1952); Wikipedia (lead) dates the two-colour work from 1955. 1959 is the year of publication (PNAS 45:115 and 45:636; Sci Am May 1959), not when the photos were taken. | Nineteen fifty-nine. Edwin Land, the man behind Polaroid's instant camera, describes an experiment. Two black-and-white photos of the same scene. One taken through a red filter. One through a green filter. |
| f7b-03 | OK | Restates N05 at the same or weaker hedge. |  |
| f7b-04 | OK | Restates N05 at the same or weaker hedge. |  |
| f7b-05 | OK | Restates N05 at the same or weaker hedge. |  |
| f7b-06 | OK | Land 1977 (read): "peppers are green", "the lemon and bananas are pale yellow", "the design on the plate is blue". Optional: "a pale yellow lemon". |  |
| f7b-07 | OK | Restates N06 at the same or weaker hedge. |  |
| f7b-08 | OK | Restates N06 at the same or weaker hedge. |  |
| f7b-09 | OK | Restates N06 at the same or weaker hedge. |  |
| f7b-10 | OK | Restates N06 at the same or weaker hedge. |  |
| f7b-12 | OK | Restates E2-18 (footnote f5-29 paid in full) at the same or weaker hedge. |  |
| f7b-13 | OK | N05/N06: Land's projections and Mondrian boards were lab demonstrations (Land 1977). |  |
| f7b-14 | OK | Restates N07 at the same or weaker hedge. |  |
| f7b-15 | OK | Restates N07 at the same or weaker hedge. |  |
| f7b-16 | OK | Restates N08 (Pass 2 item 1: one survey, named as such); N08 at the same or weaker hedge. |  |
| f7b-17 | OK | Gate0 pass 2 item 1: Wallisch 2017 (S08) online sample about 59% white/gold vs 27% black/blue; Lafer-Sousa: W/G rose with image size. |  |
| f7b-18 | OK | Restates N09 (hedge spoken); N09 at the same or weaker hedge. |  |
| f7b-19 | OK | Restates N09 at the same or weaker hedge. |  |
| f7b-20 | OK | Restates N09 at the same or weaker hedge. |  |
| f7b-21 | OK | Restates N09 (hedge spoken, Pass 2 item 8) at the same or weaker hedge. |  |
| f7b-22 | OK | Restates N10 at the same or weaker hedge. |  |
| f7b-23 | OK | Restates N10 (Pass 2 item 2) at the same or weaker hedge. |  |
| f7b-25 | NO CLAIM | No factual claim (src: case board (device)). |  |
| f7b-26 | OVERSTATED | Synthesis line. The film says the afterimage is "made by your own tired cones and visual system" (E2-33, f7a-09), so crediting "what you just looked at" wholly to the brain contradicts it. Retinex is "retina-and-cortex" (N06). The adjusting starts in the cones. | From the cones onward, your visual system keeps adjusting those three numbers. For what you just looked at. For what's around it. For its guess about the light. |
| f7b-27 | OK | Synthesis of E2-18, N11 (Oz sends an M-only signal "that never occurs in natural vision", Fong 2025). Reflection at film-thesis strength. |  |
| f8-01 | NO CLAIM | No factual claim (src: reflection (bridge; answers f7b-27 in under 10 words)). |  |
| f8-02 | OK | Restates E2:a5-58; E2-02 at the same or weaker hedge. |  |
| f8-03 | OK | Restates E2:a5-42 (U7 obvious answer) at the same or weaker hedge. |  |
| f8-04 | OK | Restates E2-30 (U7 break) at the same or weaker hedge. |  |
| f8-05 | OK | Restates E2-30; E2-17 at the same or weaker hedge. |  |
| f8-06 | OK | Restates E2-30; E2:a6-06 at the same or weaker hedge. |  |
| f8-07 | OK | Restates E2-30 (analogy, labelled "drawn simply"; kept for the whole beat) at the same or weaker hedge. |  |
| f8-08 | NO CLAIM | No factual claim (src: reflection (turn to the real answer)). |  |
| f8-09 | OK | Restates N11; E2-28 at the same or weaker hedge. |  |
| f8-10 | OK | Restates N11 at the same or weaker hedge. |  |
| f8-11 | OK | Restates N11; E2-28; analogy from f8-07 carried at the same or weaker hedge. |  |
| f8-12 | OK | N11 (gate0): Fong 2025: "Subjects 10001R, 10003L, and 20205R are coauthors"; Berkeley News 22 Apr 2025 "including Roorda and Ng". |  |
| f8-13 | OK | Restates reflection; E2:a6-07 at the same or weaker hedge. |  |
| f8-14 | OK | Restates N11; E2-29 at the same or weaker hedge. |  |
| f8-15 | OK | Restates reflection (plain gloss); E2-26; E2-27 (callback to the simulation and the modern deuteranope's "a little washed out") at the same or weaker hedge. |  |
| f8-16 | OK | Restates N11 (wording kept: "usually explained") at the same or weaker hedge. |  |
| f8-17 | OK | Restates E2-18; E2-30 (handle "three numbers", callback) at the same or weaker hedge. |  |
| f8-18 | OK | Restates N11; E2-28 at the same or weaker hedge. |  |
| f8-19 | OK | Restates N11; E2-31 at the same or weaker hedge. |  |
| f8-20 | OK | Restates E2-31; E2:a6-52; E2:a6-14 at the same or weaker hedge. |  |
| f8-21 | OK | Restates E2-31; E2:a6-16 at the same or weaker hedge. |  |
| f8-22 | NO CLAIM | No factual claim (src: reflection (picture rule)). |  |
| f8-23 | OK | Restates N12 at the same or weaker hedge. |  |
| f8-24 | OK | Restates N12 at the same or weaker hedge. |  |
| f8-25 | OK | Restates N12; E2-02 at the same or weaker hedge. |  |
| f8-26 | OK | N12, E2-02, E2-28, E2:a5-54. "The number" follows f6b-05b and f8-25 (pigment, as Hunt says). "Nearly on its own" keeps E2-28's "as nearly alone as they could" and the partial success. Same hedge. |  |
| f8-28 | OK | Fong 2025 (read): "Subjects report that olo ... appears blue-green"; "all subjects found it necessary to desaturate olo". Five subjects (N11). |  |
| f8-29 | NO CLAIM | No factual claim (src: reflection (hinge BUT, end question, to ch9)). |  |
| f9-01 | OK | Restates reflection (bridge; N13 date precedes 1792) at the same or weaker hedge. |  |
| f9-02 | OK | Restates E2-26; E1:a1-03 (U4: one line) at the same or weaker hedge. |  |
| f9-05 | OK | Restates N13 at the same or weaker hedge. |  |
| f9-06 | OK | Restates N13 at the same or weaker hedge. |  |
| f9-07 | OK | Restates N13 at the same or weaker hedge. |  |
| f9-08 | OK | Restates N13 (Pass 2 item 6) at the same or weaker hedge. |  |
| f9-09 | NO CLAIM | No factual claim (src: reflection). |  |
| f9-10 | OK | Restates E1:a5-05; E1:a6-13; E2:a7-60 at the same or weaker hedge. |  |
| f9-11 | OK | Restates E2-18; E2:a7-60; E1:a7-09 at the same or weaker hedge. |  |
| f9-12 | NO CLAIM | No factual claim (src: case board (device)). |  |
| f9-13 | OK | Restates E2-27 ("We can never be certain of another's sensations"); reflection at the same or weaker hedge. |  |
| f9-14 | FIX | "His eyes did [get his answer]" is muddled. And "He left us those eyes" says Dalton bequeathed them; he asked only for an examination (E1:a3-14, Hunt abstract). Keeping them dried was Ransome's doing (E2-07, f3-21). Pic: "his 1794 page" is printed 1798. | Dalton never got his answer. His eyes gave it, just not the way he guessed. And we still have what's left of them, and his own words. |
| f9-15 | NO CLAIM | No factual claim (src: task (U8 keeper)). |  |
| f9-16 | OK | E1:a5-08 ("to most people, that change hardly matters. Their eyes still call it pink"); E1:a1-04 / Dalton 1798 on the friends. |  |
| f9-17 | NO CLAIM | No factual claim (src: reflection). |  |
| f9-18 | OK | Restates E2-26 (U10: his own colour word) at the same or weaker hedge. |  |
## Story Editor's flagged items (summary)
- **f0-11:** OVERSTATED. The subjects reported "unprecedented saturation". The "beyond the natural gamut" claim is the team's own, and it is disputed. See the row for the replacement.
- **f6a-32 (N14):** OK. Judd 1944 (primary) and Deeb 2005 (peer-reviewed review, citing Sharpe 1999) both give about 1% of males. Birch 2012 and Sharpe 1999 tables were not reached directly.
- **f4-13 Holmgren, "Swedish physiologist":** OK. He was Uppsala's professor of physiology. Mollon & Cavonius 2012 call him an ophthalmologist, so either label is in use.
- **f6a-24b:** OK.
- **f8-26:** OK.
- **f9-14:** FIX. "He left us those eyes" overstates his intent: Ransome kept them.
- **f0-13:** FIX. The suspects named here don't match the case board (fluid, not eye).
- **f7a-20:** OK, because the line keeps "On Hering's idea" (see pass 2 item 2).
- **f7a-21:** OK. Leaving the researchers unnamed loses nothing, and the citation is on screen.
- **f6b-09:** FIX. The same correction as E2 FC2 a5-20: "a pink geranium like his".

## Pass 2 (whole script, doubtful first-time viewer)

1. **The five suspects aren't named the same way everywhere.** f0-13 says flower, light, eye, plus "two more you carry around with you". The board says flower, light, fluid, cones, brain (f1-35 pic, f3-25 "fluid ticked", f5-40 "Suspect four. The cones", f7b-25 "Suspect five"). A viewer who heard "the eye" as suspect three will think it was ticked off in chapter 3, yet the eye's cones are the chapter 6 verdict. Fixed by the f0-13 replacement.
2. **Who makes the afterimage?** Three lines answer it differently. f7a-09 says "your own tired cones and visual system" (the E2 rule). f7a-20 says one side of a Hering pair is worn out (hedged). f7b-26 puts "what you just looked at" on the brain card, with the afterimage icon. They don't strictly contradict each other, but the brain card claims too much. The f7b-26 replacement ("from the cones onward, your visual system") reconciles them. Keep "On Hering's idea" in f7a-20.
3. **The opening promises novelty as fact, and ch8 then disputes it.** f0-11 ("a colour ... no one had seen before") against f8-18/f8-19 (partial success; an outside scientist disputes it). With the f0-11 replacement, the opening quotes the subjects' "unprecedented" and ch8 adds the caveat. No contradiction.
4. **The hedge on the thesis.** f2-22 drops E1's "on Newton's view" in chapter 2, then f9-10/f9-11 conclude the same. Restoring the hedge in f2-22 lets the film earn the conclusion in chapter 9, not assert it in chapter 2.
5. **Hering vindicated?** f7a-24..28 follow gate0 pass 2 item 3 (partly right; the wiring doesn't line up neatly). f7a-16 "Not anyone" is the one absolute line left; see the fix and Crane & Piantanida 1983.
6. **The dress.** f7b-15 (the real dress is blue and black), f7b-22/23 ("nobody ... was broken", "one guess happens to match") and f7b-16/17 (one survey, others differ) are consistent and follow gate0 pass 2 items 1 and 2. The f7b-23 pic ticks the "warm" guess, which matches f7b-20.
7. **Dalton's motive and his eyes.** f0-09, f0-10, f6a-24b and f9-14 hang together once f9-14 drops "He left us those eyes". Dalton asked for an examination. Ransome chose to keep the eyes dried (f3-21). Keep that order of credit.
8. **Pigment vs cone vs "number".** f6a-25/f8-24/f8-25 say pigment (Hunt's wording). f6b-05b and f8-26 say "number", which is consistent with the three-numbers handle. Nowhere does the script say Dalton had no M *cones*, which is good: Hunt speaks of the pigment and gene.
9. **Cold viewers.** Each term is defined before it is used: Lit and Phil (f1-22, before f3-22), L/M/S (f5-22, before ch6-8), deuteranope (f6a-25), Hunt's team (f6a-05, before f6b-16), Roorda ("from the team", f8-21). The "Hold that number. Three" payoff (f5-39 to f6a-29) lands. No line needs E1 or E2 to make sense.
10. **Causal claims.** f6a-04 ("changes in that pair turned out to cause red-green colour blindness") is supported by Nathans 1986 (E2-13). f6b-11 (the candle nudges the flower across the grey) is our simplification (E2 FC2: Hunt gives the observation, not the mechanism). It is drawn simply, so keep "Hunt 1995" off that frame. f7b-19/20 sit under "leading explanation" (f7b-18) and "isn't the whole story" (f7b-21), which is the right strength.
11. **Jokes read with their neighbours.** f4-09 ("not in fear of the top"), then f4-10 "Then it stopped being funny", then nine deaths. The turn is explicit, so the tone is fine. f6b-04 "That went well" is fair to Dalton because it follows the checked failure. f3-23 (air raids) is fine. f5-20 "Nicely done, phone" is fine.
12. **Picture notes, film-wide.** Several notes call Dalton's paper "1794 page" (f5-30, f6a-28, f9-14, f1-23). Any printed page shown is from the 1798 Memoirs, so label it "read 1794, printed 1798". f3-01 cites a non-existent f0-01 stamp. The f6a-06 scale bar must sit on the speck, not on the 25 mm fragments photo. The olo block stays empty throughout (f0-11, f8-14, f8-22), which is consistent with E2-31.
13. **Numbers on screen vs spoken.** f0-10: 151 on screen, "about a hundred and fifty" spoken, which follows the rule. f7b-16: the on-screen 57/30/11/2 match the spoken "little over half / three in ten / one in ten". f1-17/f6a-32/f6a-33: "of European descent" appears each time, on screen and spoken.
