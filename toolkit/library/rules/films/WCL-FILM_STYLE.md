# Style sheet: Where Colour Lives (WCL-FILM)

**Style sheet version:** v1-2026-12-13 · **Film id (meta "film"):** WCL-FILM · **Channel rulebook:** read
`../CHANNEL_RULEBOOK.md` first; this sheet adds the film's own look and overrides the rulebook only in the table below.

Detail and how-to stay in `../WCL_FILM_HARMONY.md` (helpers, measured limits, history); where it differs from this
sheet or the rulebook, these win. Moves ledger: `../MOVES_LEDGER.json`. Approved cuts (never reopened): 0:00-11:15 v10,
chapter 4 v8.

## Overrides of the channel rulebook

| Rule | Override | Sam's words / date |
|---|---|---|
| T4 | One signature sweep is allowed: the Dalton-vision line (a cream line wipes once over ~1.1 s, the deuteranope simulation behind it), about one every 30-40 s, on real pictures and footage only, never on our reconstructions or where it contradicts what Dalton said he saw | 9 Dec 2026: "Let's do 1,3,4,5,6,7,8, and 10" (v6 devices) |

Machine overrides read by `doc-gate.sh` (marking colour for the underline check):

```gate
marking_rgb: 38,70,160
```

## The look

W1. **Period printmaking.** Ink on one paper; colour only from our riso drums (black key, fluorescent pink, aqua,
yellow; red = pink + yellow, green = aqua + yellow, blue = aqua + a little pink) or the archive's own colours; one
paper grain, light animated film grain and a soft vignette over everything. *(8-13 Dec; harmony)*

W2. **Real material in its own colours:** period paintings and prints never desaturated; archive levelled to black 16,
white 240, paper white (242, 234, 216); footage one gentle warm grade (saturation 0.82). *(8 Dec, Sam: "Paintings should
stay in their colors"; harmony)*

W3. **Shot types:** place, document, portrait/painting, object, reconstruction, diagram, quote card, chapter card.
Documents at most 20% of shots and of time, never two in a row, one page shown once per sequence. *(8 Dec, Sam: "we are
using pages of books for frames a little too much"; checks: D1, D10-D12)*

W4. **Reconstructions:** one full, lit riso print built from a real period plate (its engraved line is the key drum),
night or day as a field of ink, captioned with what it shows (D13), RECONSTRUCTION tab on first use per chapter. AI plates
(last resort) are printed through the drums, tabbed "AI RECONSTRUCTION", at most 3 per 2 minutes, never a named person's
likeness shown close. *(8-9 Dec)*

W5. **Perception on the real thing:** what Dalton reports is the real picture recoloured (`seen_as`, `dyed`); blue glass
is a real multiply; the story's flower keeps its colour in every picture. *(9 Dec)*

W6. **Print styles, each tied to a story world:** cyanotype = Newton's optics; cut-paper collage = people and places (at
most one every 60 s); hand-colouring = engraved portraits; halftone, colour separation, Swiss grid where a beat fits.
Suspects board, chapter cards and the opening's prints stay riso. Pool for later chapters: memory
`wcl-film-style-pool.md`. Never: pixel, vaporwave, glitch, flat vector, Memphis, pop art, toy theatre, Hockney joiner.
*(10-11 Dec, Sam)*

W7. **Harmony inside reconstructions:** one cut language (H1), fixed palette (H2), one light from the left with one
shadow offset down-right (H5), two scales and a ground line (H7), printed grounds, no more than 3 shots in a row on the
same ground stock (H8); props may be rough sketches if they don't look different. *(8 Dec; check:
`lino-harmony-check.py`)*

W8. **Riso prints move on twos;** archive, photos and camera moves stay smooth; misregistration stays inside the shape.
*(9 Dec)*

W9. **Marking colour is cobalt** (38, 70, 160): underlines, map routes, rings. No yellow marker. *(9 Dec, Sam: "Pick b")*

W10. **Type:** Fraunces (our words, captions, big type), IBM Plex Mono (tags, mono caps on a quiet dark tab top-right), IM
Fell English italic only for words quoted from period sources. *(8-9 Dec)*

W11. **Chapter card is the print run:** cream paper; aqua numeral, the chapter's subject plate in pink + key, then the key
with the type; paper sounds; title readable 4 s+; music under it from frame 1. *(8 Dec; 11 Dec ch4 v7b)*

W12. **Through-lines:** the period map (cobalt route, rings and portrait chips), the suspects board, Dalton's eye jar;
each return adds one piece (R4). *(8-9 Dec)*

W13. **Signature devices:** Dalton vision (override above); animated engravings that bend or breathe (at most one a
minute); the probe demo (ch5) and the surround test (ch7b, `patch-hold-check.py`). *(9 Dec)*

W14. **Music:** Sam's own E02 Suno beds, one per section (`doc_cues.py`: CUE-A..H = MUS-020..026); new Suno only where the
library runs thin. Sound world per place (`doc_amb6.py`). *(9 Dec, Sam)*

W15. **Sources specific to this film:** no Science Museum Group images (non-commercial), no photo of Dalton's preserved
eye, no photo of the dress. *(8 Dec)*

## Superseded for this film (do not follow)

| Superseded | Replaced by | When |
|---|---|---|
| Pictures in carved saffron frames on a wall (H3), mats (H4), muted paintings (v4.3 A), four shot types (v4.3 D) | W2, W3 | 8 Dec documentary pass |
| Linocut as the one style (7 Dec) | W1, W6 | 10 Dec, Sam |
| Yellow highlighter | W9 cobalt | 9 Dec, Sam |
| Desk/table ground with tilted cream prints (ch5 v3) | rulebook P7; prints full-frame, night prints as in ch4 | 13 Dec, Sam |

## Change log
- v1-2026-12-13: first edition, split out of the merged rulebook (Sam, 13 Dec: one channel rulebook plus a style sheet per
  film).
