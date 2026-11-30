# Gate 3 picture pass (Designer + Editor), WCL-E01 act 5 v2, final

Clip `library/out/WCL-E01_act5_v2_final_1080p.mp4` (166.3 s). Act file `ep01-act05-v2.json`, generator `rework_act5/rework_act5.py`.
Method: a 2 fps contact pass of the whole act (333 frames). Frame steps (1/30 s) at the A->B page turn, the I0->I MacroDive (85.50-86.67), J->K, K->L, G->H, M->N and N->O. Full-size stills and crops at every new piece (D screenprint 39.0 / 41.8, E 45.3, F 53.2, I0 84.6, I 86.4 / 90.3 / 93.8, J 102.9, K 104.6 / 106.0 / 108.7, M 128.5, G 71.8, N 132.6-143.5, L 119.6). Accent chip right edges were measured on the pixels.
Not flagged, because they are approved or measured already: the dark A0 band and its match from act 4, the dark linocut and the real candle, the +74 L* return to cream at J, harmony 0 frames over.

**Verdict:** close. The new art reads well, the dive into the real flame is clean (all four edges dark by 86.45), and the Rubens card is clear of the strip and gone before the divisions draw. Five MUSTs. The D rays cannot be seen, which is the point of the shot. The real flame licks the geranium cut-out. "FAR LESS BLUE" is ink on black. Four chips run past the 1800 px edge. The act's punch chip covers a source tag. Every fix is a prop or a coordinate in `rework_act5.py`.

## MUST

**M1. 37.4-43.2, D: the rays cannot be seen.** The two ray paths are `#FFF6DD` dots on the screenprint's cream sky and pink petals. At 39.0 and 41.8 (full size) they show only as a few faint specks. The tag says ILLUSTRATION · RAYS DRAWN WITHOUT COLOUR, but no ray is visible on the plate, so "many kinds of ray" has nothing to point at.
Fix (D block, after `rays = B[SD]["overlay"]["rays"]`): `for r in rays: r.update(stroke="#2B2522", strokeWidth=2)` (OverlayRays has `stroke` "so white dots read on cream paper"). Check on stills at 38.0 and 41.5 that the dots read against the sky, the petals and the sun.

**M2. 86.2-94.7, I: the real flame touches the geranium cut-out.** The flame sways right and its tip reaches the flower's lower-left petals (90.3, and at 86.57 and 90.0-90.5). The flower looks as if it is burning.
Fix (I block): `p["carry"][0]["at"] = [1340, 400]` -> **[1500, 320]**, and `p["carry"][0]["w"] = 520` -> **440** (the flower then spans about x 1280-1720, y 180-460; the flame reaches about x 1150, y 450). Check at 86.6 and 90.3.

**M3. 88.6-94.7, I: "FAR LESS BLUE" (the mark and its bracket) is drawn in the theme ink, which on LOK-033 is dark: dark grey on a black frame.** At 90.3 and 93.8 it is close to invisible, and it is the spoken point of the line.
Fix (I block): after the label/row time loop, drop the mark with `for r in p["overlay"]["spectrum"]["rows"]: r.pop("mark", None)`. Land the line as spoken chips instead (ENERGY 9 word stack):
`chips(SI, 72, [("much yellower", word("much", 86.0), 760, 130, {}), ("far less blue", word("far", 87.5), 760, 250, ACC)], until=90.3)`.
Check that both chips end left of x 1260, clear of the moved flower.

**M4. Chips past the 1800 px safe edge (measured right edges):**
- D "many kinds of ray" (38.5-40.5): right edge 1835. Fix: x 1100 -> **1040**.
- L "a musical scale" (118.9-120.3): right edge 1852. Fix: `chips(SL, 96, ... 1110, 640 ...)` -> **size 88, x 1080** (right edge about 1760).
- N "he knows this science" (134.1-136.1): right edge about 1867. N "makes good sense" (142.6-144.2): right edge 1888. All four N chips also sit flush under the JOHN DALTON · 1798 · P. 29 tag (gap 0-5 px).
  Fix (N block): every N chip x 1080 -> **1000** and y 640 -> **670**. Also set `("makes good sense", ...)` size 88 -> **80** (right edge about 1735).

**M5. 101.7-103.4, J: "Dalton's eyes don't." covers the bottom right of the REPORTED COLOURS · DALTON 1798, PP. 29-30 tag** (at 102.9 the chip top, y 868, overlaps the tag, which runs y 838-880, x 628-1290).
Fix (J block): `chips(SJ, 120, [("Dalton's eyes don't.", ..., 140, 880, ACC)])` -> **y 100** (the chip is about 185 px tall). That puts it above the table, clear of BY DAY / BY CANDLE at y 305. Check the gap is at least 15 px. The prism split at y 540 is unaffected.

## SHOULD

**S1. 32.16-37.1, D: 5 s of near-empty cream.** The frame has only a faint violet blob, then one 64 px chip ("clashes with the prism"), until the screenprint fades in at 37.1. This is the stretch where a viewer reaches for the phone (ENERGY 8).
Fix: start the plate with the shot: `"fromSec": 0.3`. Move the panel chip "clashes with the prism" (`pd["panel"]["chips"][0]`) to **x 1100, y 640** and "It doesn't." to **x 1100, y 760** (both right of the flower, which ends near x 1180 above y 630 and near x 1065 below it). "isn't pink" at (1100, 760) comes later, so they do not meet.

**S2. 104.0-105.26, K: the prism split opens onto an empty cream frame for about 1.2 s.** Only the ILLUSTRATION tag is up (104.6), and the tag names an illustration that is not there yet.
Fix: `t_card = word("rainbow", 105.0) - k["start"] - 0.2` -> **`word("newton", 104.0) - k["start"]`** (the card lifts on "Newton", 104.26, and stays about 3.3 s). Keep `untilSec` on "splits".

**S3. 108.7, K: "into seven" overlaps the bottom of "the rainbow we learn at school" by about 10 px.**
Fix: `chips(SK, 110, [("into seven", ..., 210, 230, ACC)])` -> **y 255**.

**S4. 45.0-46.6, E: "a kind of push" runs about 70 px onto the eye card's left edge** (chip x 136-749, card edge x 680).
Fix: size 84 -> **72** (right edge about 665).

**S5. 84.3-85.4, I0: "the candle" covers the base of the linocut prism and sits on the lower edge of the plate's red beam.** The accent chip is right next to the plate's own red.
Fix: (1100, 720) -> **(1200, 180)**, size 110 -> **100** (dark sky above the beam; right edge about 1750, clear of the ray tips near (1150, 320)).

**S6. Frozen-transition margins under the 0.15 s rule (EDITOR_NOTES 29 Nov).** All three finish their un-wipe, but by only 0.04-0.09 s:
- G "more than others", `until` 73.15 -> **73.05**.
- M "arguing about indigo", `until` 130.2 -> **130.05** (a purple sliver is still there at 130.40).
- N "makes good sense", `until` 143.9 -> **143.75** (a fragment is still there at 144.13).

**S7. The running head is unreadable on the art plates.** On the D screenprint it sits over the wavy sky lines (39.0). On F it sits over the hatched corner (53.2).
Fix: `pd["head"] = False` on D. On F, drop the head while the plate is up, or set the running head off for F.

**S8. 51.5-54.4, F: the stacked chips "on Newton's view" and "isn't really in the flower" cover the top third of the rising sun disc** (the disc is the plate's one subject). The rise layout's disc is fixed at (760, 470) r 330.
Fix (taste-adjacent): shift the F panel chip stack to y >= 860 while the plate is up. Or accept it: the chips are paper and readable.

## NOTES
- D: the screenprint flower is a notched five-petal blossom and reads more like cherry blossom than a geranium. The real geranium in I is a cluster. This is for the Director/Expert, not a picture defect.
- I: the third strip ("THE GERANIUM'S MIX, BY CANDLE") looks almost identical to CANDLELIGHT at this size. The strips are 560 px on a full dark frame (ENERGY 3 asks for big colour). This is for the Expert.
- B page turn (9.02), C band, G lens, L match, K->L, O->P cut, and A0->A slide: clean on the frames either side.
- P end hold of 3.5 s after "open it." is kept, because P is act 6's first frame (brief).
- Proposed note line (EDITOR/DESIGNER): "On a theme change (LOK-009 -> LOK-033), every label drawn in `t.colors.ink` over a photo or footage ground turns dark; check each one on its real ground (act 5 v2: FAR LESS BLUE on the candle)." Also: "Measure every chip's right edge on pixels; chips at x 1080-1110 with 72-96 px type and 16+ characters overran 1800 in three shots."
