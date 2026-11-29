# WCL-E01 act 4 v2 (rework): Director's brief, changes only

Act file `library/src/episodes/ep01-act04-v2.json`, written by `rework_act4/rework_act4.py` from the locked act 4 (v3 picture, v4 mix). Written 29 Nov 2026 (Sam: "Start act 4 here."). Every directed shot keeps its brief in `ep01-act04_brief.md` (world, why, entry, path, exit); this file lists only what the rework changes. Voice (NAR-004, paced), word times and shot times are untouched. The act's theme moves from LOK-009 to LOK-033 Studio Cream and the dark paper desk to the cream desk.

## The eight dark rooms keep the drawn dark room (A0, D1, D2, I1, I2, L, M, T)
| Field | What it says |
|---|---|
| Subject | Newton's darkened chamber, the PerspectiveGrid room (ILLUSTRATION tag unchanged). |
| World and why | Same place and time as the locked brief: a shuttered room in 1666, light only through one hole. It stays graphite because the dark **is** the subject here (the room is dark, the beam is the only light); Sam counted the drawn room as its own ground, not graphite (25 Nov 2026). 82.8 s of 215.7 = 38%. |
| How | Beat `themeId: LOK-009`: the picture is drawn in the room's theme; chips, tags and quotes stay in the act's theme (LOK-033), so one accent runs through the act (a first pass drew room chips in LOK-009's teal: fixed). |
| Join | A0 is act 3's last frame (E_dark_room, same room): measured mean difference 0.98 of 255 between act 3 v2 at 208.0 s and act 4 v2 at 0.0 s. |

## Chips (ENERGY 2, 9, 10, 11): 35 spoken words land big, each on its word, each exits before the next transition
- **B** "He's 23." in the accent (120 px) replaces the small AGE 23 note; "glass prism".
- **C** "come from", "darkens his room", "a small hole" (accent): the question, then the act of darkening, then the hole.
- **D1** "one thin beam", "bends the light" on the floor of the room, left, clear of the beam and the fan.
- **D2** the named items slam in, each in its own colour: "violet" (#6B3FA8) left, "red" (#D6342C) right, "everything in between" below; then "five times longer" in the accent on its word. Harmony: three colours, but one is the act's ink and the two story colours are the ends of the band they name.
- **G** "crucial experiment" (accent), left under the page's title.
- **I1** "only one colour", "blue" in blue (130 px, the one colour that gets through), "second prism".
- **I2 the act's peak (set-up then punch):** "something else" (90 px, ink) on the music break, then **"It doesn't."** (140 px, accent) with the act's one sub (SFX-025) and a picture hit on the same frame (the whole shot pops 1.0 -> 1.05 -> 1.0, `hitSec`); "its own fixed amount", "the other colours too" follow as quiet ink chips.
- **J** "obstinately" (accent) under the quote. **L** "every kind of ray", "mixed together" replace the two small room labels. **M** "back together", "white again" (accent) replaces the WHITE AGAIN label. **N** "perfectly white" (accent). **O** "a little rainbow", "a glass of water". **P** "refractions" and "reflections", both struck in ink as they are named (the things colour is *not* derived from), left of the page, never over its highlights. **R** "February 1672" (accent), "Philosophical Transactions". **S1** "not impressed" (accent). **S2** "six years" (accent) replaces the small ABOUT 6 YEARS note. **T** "colour out of the glass" (84 px) then "so where is it?" (110 px, accent).
- Rule kept: chips are only spoken words, never a new claim, never over a document's own highlighted text.

## Transitions
- **C:** TRN-020 PageTurn from p.3075 (same source, same paper), replacing the canvas glide; page-turn sound instead of the low whoosh.
- **L:** TRN-019 PrismSplit (1 per act) from the p.3082 quote page into the sorting room, on "So the prism isn't making the colours, it's sorting them": the prism turns the beam into the spectrum, the line it opens is the same idea.
- **F, Q, S1:** the paper band between cream shots is now paper, not dark; A keeps its dark band (it leaves the dark room).
- All other transitions as locked (match 1666, push from the hole, slides into pages, lens settles into the photo and the plate, draft wipe into p.3083).

## Grounds
- **N** p.3083: the grey blur of its own page is replaced by the cream desk (the grey was the old look).
- **Q** the plain version: a **risograph print of the beam** (VIS-066 RisoPrint, scene beam, soften 0.5) in place of the dark blur of p.3081; it lifts away at 6.2 s into the shot so the plate stays inside its 3-6 s limit, and the cream colour fields carry the last 6.8 s. **Same idea, not the same place:** the sentence is about light and its colours, not a room. It sits behind keyword chips only, never behind a quote or evidence (p.3081 was the shot before). One print-style plate in the act; the neighbours are a page (P) and a page (R).
- **S1** Hooke: the blur of the Micrographia title comes up from 0.42 to 0.92 brightness so it sits on the cream family (it was nearly black).
- Ground order and shares pass `scripts/ground-check.mjs` (room 38%, paper 35%, art 6%).

## Sound plan (ENERGY 6)
- A soft pop (SFX-026, -25 dB, variants v1-v3 rotated) under every chip: 35 pops; sound-pass fixes at Gate 3.
- The one sub (SFX-025) on "It doesn't." (104.93) and the riser (MUS-015) into it go in the Gate 3 cue sheet with the music in places (`soundbed_test/cues/act4_mid_cues.json`, adapted to the registered MUS-016/017/018 files).
- Page-turn sound (SFX-016, page_turn.wav, -14 dB) into p.3076.

## What the Director checks on the stills
Running head readable over the dark rooms; chips inside the safe area (120 x 84); every chip clear of the beam, the fan, the board and the page; no chip over a highlighted passage; the riso plate readable behind its chips and gone cleanly at 6.2 s; one accent colour in every shot; the prism opens the sorting room cleanly.

## Directed shots with a carry-in transition (changes only; each keeps its entry, path and landing from `ep01-act04_brief.md`)

## B_p3075_date (match from the 1666 tick into the printed 1666)
Unchanged entry (TRN-015, focus 188,812) and landing. Changed: the page's own AGE 23 note becomes the accent chip "He's 23." (120 px, right of the page, x 1110 y 690, clear of the quote chip and the source tag), on "He's" (15.45) and gone at 18.2; then "glass prism" (76 px) on "glass" at the same place. Eye: the match lands the eye on the printed 1666 at the page's lower left; the chip sits where the eye goes next, to the right. Sound: soft pop under each chip.

## D1_shutter_room (push from the word "hole" on p.3076)
Unchanged world, push and landing; now drawn in the room's theme (LOK-009) with chips in the act's theme. Chips "one thin beam" (33.85, left on the floor, 84 px) and "bends the light" (40.29) sit below the beam, never on the shutter, the beam or the fan. Gone before the next hard cut.

## H_fig18 (lens settle into Opticks Plate IV)
Unchanged. Theme and picture as locked; the cream ground is the plate's own paper. No chip (Newton's own drawing and its tag are the content).

## I1_board_room (match from Fig. 18 into the board)
Unchanged entry and landing (TRN-015, focus 740,594). Chips: "only one colour" (91.87, left floor), "blue" in blue at 130 px (94.45, under the board where the eye follows the blue), "second prism" (97.5, right floor), gone by 98.5, before the hard cut into I2.

## O_glass_today (lens settle onto the photo of the glass of water, tag PHOTO TODAY)
Unchanged. Chips top left over the dark wood: "a little rainbow" (147.04) then "a glass of water" (149.62), clear of the rainbow arc (which fills centre and right); "the first half" stays top right at 152.1.

## T_where_is_it (match from p.5084 into the dark room)
Unchanged entry and landing. Chips are bigger and stacked: "colour out of the glass" (84 px, 210.25) then "so where is it?" (110 px, accent, 212.06), bottom right, on the floor of the room; At Rest alone after "it?".
