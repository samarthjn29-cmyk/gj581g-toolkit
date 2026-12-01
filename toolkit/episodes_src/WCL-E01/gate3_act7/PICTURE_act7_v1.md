# PICTURE pass, WCL-E01 act 7 v1 (Gate 3)

Clip: out/WCL-E01_act7_final_1080p.mp4 (234.17 s). 2 fps stills, 27 full-size frames, 12-frame strips at 4 cuts, a luma scan of all 24 cuts, and hit-check, stillness-check and harmony-check.
**Verdict: not ready for Sam. 9 MUSTs.** Most are timing bugs in `make_act7.py`. `word()` takes the first match after `after`, so four chips pick up a word from another shot. On top of that, a dozen key chips are up for under 1 s.

## MUST

**M1 E2, 61.25-65.14: two chips overlap.** At 64.0 'NEXT EPISODE' lands on top of 'the eye gave an answer' (same x 120, y 880), and the half-hidden accent chip rides into F1.
- Cause: `word("that's", 63.0)` skips the "That's" at 62.87 and finds the one at 169.29, so the until resolves to 169.09.
- Fix: in that panel, `until=word("that's", 62.5) - 0.2` (62.67). The chip is then up 1.42 s.

**M2 K2, 136.39-143.5: three chips stack.** 'each of us measures it' and 'with our own instrument' never leave. At 140.7 'most of our instruments agree' lands between them, and at 142.7 'the same words' covers them.
- Cause: `word("most", 138.0)` finds 190.69 (N2's "most"). The words file has K2's "Most" at 137.94.
- Panel 1: `until=word("of", 139.5) - 0.2` (139.61).
- Panel 2: land on `word("of", 139.5)` (139.81) with `until=word("share") - 0.2` (141.51). It is now up only 0.54 s.
- Panel 3: land on `word("same", 142.0)` (142.13) with `until=None`, so it rides the ink into L1. It is now up 0.68 s.

**M3 C, 30.09: 'the back of the eye' arrives early.** It is up from the shot's first frame, 1.3 s before "back" (31.38), because `word("back")` finds B2's "Back" (23.04).
- Fix: `word("back", 31.0)`.

**M4 P1, 207.75: 'the person next to you' arrives early.** It is up under the band transition, 2.2 s before "person" (209.96), because `word("person")` finds L1's "person" (154.87). The chip also renders at 60 px (maxw 760).
- Fix: `word("person", 209.0)` and `maxw=1500` (renders at 110 px).
- Also set 'you both call the sky' / 'blue' (up 0.78 s) to `until=word("almost") - 0.2` (214.62).

**M5 O, 206.06-207.75: the colour chips point at the wrong places.** When the spectrum draws (400-700 nm, measured x 200-1715), 'red' sits over violet, 'green' over blue-cyan and 'blue' over yellow, and the '?' sits over red (frame 207.2).
- Fix: place the chips at their own wavelengths and keep their landing times:
  - red: x 1285
  - green: x 660
  - blue: x 295
  - '?': x 1525 → 1620
- 'the whole rainbow?' is up 0.64 s. Land it on `word("whole", 206.0)` (206.44) and set `until=None`.

**M6 N2, 198.6-202.71: the footage loses its red sub-pixels.** At playbackRate 0.6 the clip moves past its even RGB stretch (clip 0-5.5 s). From about 198.6 the left goes dark and the field turns blue-green. When 'red' lands at 200.48 there is no red on screen (frame 200.6).
- Fix: `playbackRate` 0.6 → 0.4, which uses clip 0-5.3 s. Re-check 200.5 and 201.8.

**M7 M, 170.85-180.08: the spoken stops get no picture.** The narration names the stops one by one ("the light, ... the object, ... the eye, ... the brain, ... the words", 173.75-178.61), but the ColourPathMap does not change. For 9.2 s the only things on screen are a chip that is already up and the drift.
- Best fix: add a timed pulse per stop to ColourPathMap (component prop, e.g. `pulses: [{stop, atSec}]`, 1.0 → 1.15 → 1.0 with the soft pop) and pass the five word times.
- Generator-only fix: a chip panel under the stops at y 680, `until=END(m)`, size 64, centred on the dots (x 346, 653, 960, 1266, 1573), one chip landing on each word:
  - 'light': `word("light", 173.0)`
  - 'object': `word("object")`
  - 'eye': `word("eye", 175.0)`, accent
  - 'brain': `word("brain")`
  - 'words': `word("words", 178.0)`

**M8 G, 94.22-95.83: a chip covers the DALTONISM card.** 'the thing he couldn't see' (y 160) covers the top 50 px of the card as it comes to the front (frame 95.4). The '1 Da · A UNIT OF ATOMIC MASS' label also stays up after THE DALTON tile has gone to the back.
- Fix: set the label's `untilSec` to `r(word("thing", 93.0)) - 0.2` and move the chip to x 120, y 900.

**M9 Key chips up under 1 s before they leave or the cut comes** (act seconds; EDITOR_NOTES act 4 / act 6 rule):
- B1 'wasn't new', 21.46-21.94 (0.48 s): land it on `word("wasn't")` (20.78) and set the panel's `until=None`, so it rides the band.
- B2 'Thomas Young', 26.86-27.80 (0.94 s), with its right edge at about 1855, past 1800:
  - Make one panel: 'Thomas Young' (accent) at (1040, 780) and 'a different guess' at (1040, 900), with `until=END(b2)`.
  - The size settles at about 77.
- H 'a candle', 100.68-101.14 (0.46 s):
  - Make one stacked panel: 'a pink flower' y 560, 'a candle' y 680, 'two brothers' (accent) y 800.
  - Set `until=END(h)`.
- I2 'different answers', 116.90-117.98 (1.08 s): `until=None`.
- K1 'something real is out there', 134.31-135.04 (0.73 s). At y 820 it also hides the bracket tag 'A WEATHER DIARY · 57 YEARS' (frame 134.7). Set y 820 → 900 and `until=None`.
- P2 'a harder question', 227.62-228.52 (0.90 s): `until=None`, so it rides the band into Q.

## SHOULD

- **S1 A2, 10.48-13.84:** `firstSec=r(word("remains")) - 0.2` picks up A's "remains" (3.92), so every row is up from the first frame. The card stays still for 3.4 s.
  - Use `word("remains", 14.0)`, so the rows build under "Remains of John Dalton's Eyes".
- **S2 B1, 20.32-22.39:** the accent outlines on aqueous and vitreous stay up while the accent '?' and the accent chip 'in the sensing' land, which makes three accents.
  - Add `"untilSec": r(word("sensing"))` to `outlines`.
- **S3 G, 88.20-90.72:** the centre 'NAMED AFTER HIM' is tomato on peach tiles (about 2:1 contrast) and crosses the tile edges. It also lands on the same frame as 'a whole list', which already says it.
  - Drop `centre`, or set it in ink.
- **S4 J, 119.94-123.24:** 'the question this whole series is about' leaves 'about' alone on line 2. Narrow the line so it breaks after "series", or split it into two lines.
- **S5 Small chips** (under the 64 px chip size):
  - L2 'the instruments can differ' is 48 px. Stack it as 'the instruments' / 'can differ' at x 1110, y 780 and 900.
  - E1 'what was left of that eye' is 54 px.
  - A 'the same society' / 'where he read his paper' are 61 px.
  - N1 'something to look at' is 61 px.
  - I1 'in whoever is looking' is 63 px.
  - Fix: raise `maxw` (x < 1000 has room for 1500), or stack them.
- **S6 Short reads (1.0-1.4 s):**
  - N2 'the white on most screens' (1.06 s): move the next chip to y 880 and set this one's until to `word("front") - 0.2`.
  - N1 'white sunlight' (1.34 s).
  - N2 'blue' (0.46 s; O repeats it): `until=None`.
  - E1 'what was left of that eye' (1.0 s).
- **S7 Harmony:** harmony-check puts K2 (7 frames) and P1 (9 frames, loud up to 44%) over the limit. Their colour is not evidence, so grade them part-way: FootagePlate `warmth` and less saturation.
  - I1 and N2 are over too, but their colour is the evidence, so they are fine.
- **S8 C, 30.09-34.0:** about 4 s of bare cream with chips only. The dots arrive at 'three'. Start the ConeTrio on `word("few")` so the dots appear unlit under "a few kinds".
- **S9 L1→L2, 156.52:** the lens transition cuts from a sharp L1 to a blurred L2 (L1 never defocuses), so it reads as a cut plus a focus pull. Blur L1 out over its last 0.35 s.
- **S10 Generator guard:** in `chips()`, assert that every chip's act time and `until` fall inside `[d["start"], d["end"]]`. This would have caught M1-M4 and S1.

## Checked fine

- **Picture hits:** hit-check passes. SFX-005 lands at 41.60 on the red cone dimming, with 72% of edges moving.
- **Stillness:** stillness-check's longest gap is 2.3 s. M is my judgement against the spoken list, not the check's.
- **Cuts:** the luma scan of all 24 cuts found no blinks or black frames. The flash into O is the designed 4-frame streak. Block, band, whip, dive, prism and canvas all read, with no slivers at the ends.
- **Highlights:**
  - B2 (Young p. 315): the boxes sit on "Dalton on some facts relating to the vision of colours" and "it is much more simple ... perceive red".
  - L2 (Newton p. 90): the box runs from "the" to "coloured." The quote's lower-case "rays" is correct.
- **N1 spotlight:** it sits on Fig. 18, and the tag reads PLATE IV, FIG. 18.
- **On-screen spelling and facts:**
  - Ransome's, KENDAL · AUTUMN 1792, daltonisme · French, daltonismo · Spanish, LONDON · 1807, 1844, 1995.
  - The SMG record: Y1997.6.38, made 1844, Manchester Lit & Phil.
  - The Science citation: 17 Feb 1995, Hunt, Dulai, Bowmaker & Mollon, 267: 984-988.
  - 151 YEARS, and the diary's 57 YEARS (1787-1844).
  - 1 Da, PHOTO TODAY / TODAY tags, ILLUSTRATION on B1, I2, L1 and P2.
  - No art-style tags and no credits.
- **Frame edges:** the running head runs from 10.48 to 228.97. Every chip measured stays inside x 1800 except 'Thomas Young' (M9).
- **Opening and ending:** the act 6 plate carries under the title. The last frame (234.13) is clean: the abstract pool and WHERE COLOUR LIVES · EPISODE 1, with 'live well.' gone.

**Proposed EDITOR_NOTES line:** a `word(w, after)` lookup with `after` set just past an earlier copy of the word jumps to the next shot's copy. Check every chip's resolved act time and `until` against its shot's start and end in the act JSON (four chips in act 7: E2, K2, C, P1).
