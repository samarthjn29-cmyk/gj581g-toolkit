# Picture pass (Designer + Editor), WCL-E02 act 3 "Three numbers", v10 (1080p, 207.1 s)

Gate 3, one agent for both checklists (REVIEW_SCORECARD "Who runs when"). Gate 2 look (v8) not reopened.
Method: 9 contact sheets at 2 fps; act JSON overlays read against `voice/03_numbers_words.json`; every MUST
checked on a full-size extracted frame (ffmpeg) or by frame brightness. S_numbers / U_footnote judged without
their pending red-pen rings. Times are act seconds; `atSec`/`untilSec` are shot-relative, as in the JSON.

**Verdict: 5 MUST, 6 SHOULD.** All are local edits in `make_act3.py` / `ep02-act03.json`; re-render the changed shots only.

## 1. MUST-FIX
1. **88.0 s (80.50-91.67), M_identical: the right disc is never labelled.** Label "Pure yellow light" has
   `atSec 6.6`, `untilSec 5.48`. The label ends before it starts, so it never renders (checked at 81-91 s). The viewer is
   told which disc is red + green, but not which is the pure yellow. Fix: "Pure yellow light" `atSec 0.89`,
   `untilSec 5.13`, the same as "Red + green light" (both at y 870, x 640 / 1280; they leave before "Identical." lands
   at 5.68, so nothing clashes).
2. **114.8-115.3 s, Q2_waves: "Long waves" is on screen for 0.38 s** (`atSec 4.3`, `untilSec 4.68`). On the full-size
   frames it is still fading in at 114.9 and gone by 116.0, which is under the reading floor (EDITOR_NOTES 25 Nov: a key label
   under 1 s is a MUST). Fix: remove `untilSec` from "Long waves". It then rides to the cut with "Short waves", at opposite
   ends of the strip (x 1620 right, x 300 left), with no clash.
3. **43.28-43.98 s, G1_room: "Just three." is up 0.7 s before the hard cut to H_mind** (`atSec 5.82` and a shot end of
   6.52; it is still fading in at 43.5). It is the act's key number. Fix, preferred: move the G1/H cut to 44.55 (after
   "At first" and before "red" at 45.02), and take 0.57 s off every H_mind overlay and shape `atSec`/`untilSec`. Or:
   `atSec 5.2` (on "retina"), which gives 1.3 s.
4. **78.0-80.5 s, L_yellow: the highlighter misses its phrase.** At full size the band starts in "yellow," (on "w,"),
   stops short of the "en;" of "green", and sits about 20 px high, over the top half of the letters. The spot's left
   bracket cuts "yellow" in two. This is the same miss Sam flagged on 6 Dec ("doesn't cover the words fully"). Fix in
   `props`: `highlights[0].box` about `[771, 1760, 612, 55]` (cap height to baseline of "consisting ... green"), and
   `spot.box` about `[575, 1738, 830, 75]` so the bracket clears the whole of "yellow,". Then run
   `snap_highlights.py` and check a 1:1 still.
5. **6.71-8.98 s, B_yellow: 2.3 s of empty dark ground after a hard cut**, while the voice says "Find something yellow
   on your screen". The frame at 7.5 is a bare gradient. DIRECTOR_NOTES 24 Nov: a hard cut shows its picture on the cut
   frame. 25 Nov: a flat panel shows its thing within about 1.5 s. Fix: banana `atSec 0.75` (on "yellow" at 7.46);
   notebook and sign stay on their words.
   **Same shot, 9.0-17.6 s: the three emoji run past the title-safe edge and pile on each other.** The banana tip is at
   x 20 and the warning sign at x 1915; the notebook's rings sit on the banana and the sign touches the notebook
   (frame 14.0). Fix: `w 740 -> 520`, `at` x `370/960/1550 -> 450/960/1470`, so the outer edges land at about 190 and
   1730 with a gap between each pair.

## 2. SHOULD
1. **132.33 s, Q3_curves -> S_numbers: the cut is on the same chart at the same scale.** The ground jumps from plain
   near-black to a gridded near-black, and S / M / L vanish on the cut, so it reads as a flicker (EDITOR_NOTES 25 Nov:
   a same-scene cut changes scale by 1.3x or becomes a push). Fix: give S_numbers Q3's ground and keep the three
   letters to about 134.5, or make the join a continuation and add a slow push.
2. **170.84-171.9 s, V_phone opens on a fade up from black** (luma 91 -> 21 -> 86 over about 1 s). After a hard cut
   it reads as a dip, and it is not marked as a turn. Fix: start the pixel plate lit. If the "screen wakes" idea is
   wanted, it is a taste call (see below).
3. **84-91 s, M_identical: the left disc keeps a 10 px red rim on the left and a green rim on the right** after
   "Identical.", and through the swap at 89.5-90.5. So the picture tells you which disc is which while the voice says
   "couldn't tell which is which". Fix: bring the two light circles together by about 5.0 s.
4. **104.6-110.5 s, P_cones: the paper figure is cropped through its own type.** The y-axis title is cut to "Number o"
   at the left edge, and the third panel is half off on the right, so it looks like a screenshot. Fix: crop to the two
   whole left panels with a margin, or set the figure whole as a card of at least 26% of the frame.
5. **22.0-23.8 s, D_werner: the "Sulphur Yellow" band runs about 25 px into the swatch cell.** Fix: both highlight
   boxes `w 215 -> 182`.
6. **30.96-31.72 s, F_detectors: the yellow ring is up 0.76 s.** Fix: ring 1 `offSec 4.46 -> 4.52` and ring 2
   `atSec 4.56 -> 4.6`, or start ring 1 at `3.55`, so it holds about 1 s. All three rings are centred on their swatches
   at full size.
- Recheck after the ring re-render: stillness flags S_numbers 132.3-139.4 (7.1 s) and U_footnote 164.8-169.9
  (5.1 s). The enlarged rings should break both. If they do not, add one build to each (S: the dashed line draws at
  "one spot", about 136.5).

## 3. Taste notes for Sam (max 3)
1. **X_speck (200-207 s):** the act ends on the tweezers' brown speck, which is about 20 px on a mostly empty plate.
   A slow push to the tip (about 2% a second) would make "from a speck?" land on the speck itself.
2. **Two long macro-pixel holds** (K_pixels 15 s, V_phone 13 s, plus the act's opening frame). The second could be
   shorter, or framed tighter on the yellow patch, so the callback reads as a new picture.
3. **V_phone fade-up:** keep it as "the screen wakes" for "Look at your screen again", or make it a plain cut (SHOULD 2).

## 4. PASS
- Joins: hard cuts throughout. Two slow dissolves change worlds (A at 0.34 s for 0.8 s, B->D at 17.6, O->P at 103.9),
  one dive on the marked turn (K at 60.8), and a match into W on the marked turn. No flash, no burst, no bare frames
  either side of the dive (checked 60.8-61.5).
- hit_check PASS (3 of 3 impact sounds land on picture events: 75.8, 139.35, 192.57).
- Name chips: "Thomas Young" lands on "Young" (0.44) and holds 6 s. "John Dalton" lands on "Dalton" (185.66), holds
  7 s, and un-wipes cleanly at 192.8. Both are inside the safe area.
- Marks leave before the cut: F rings, W's red arc (gone by 199.6, cut 199.95), the W green disc on "never there", the
  V ring, the U rings (by `offSec`). None carries into the next shot.
- Builds land on their words: H colour chips (red/yellow/blue, then red/green/violet), I circles, J disc blur, Q3 curve
  draws with L / M / S on their words, the S numbers 0.97 / 0.65 / 0.00 on "L / M / S cones", V label, W discs.
- Type: every designed word is serif, 56-84 px with a halo, at or above 4.5:1 on its ground. No boxed chips, no
  on-screen credits, no honesty tags.
- Eye trace: subjects stay centred or within about 25% across the cuts (eye -> swatches -> room -> plate -> circles
  -> disc -> pixels -> page -> discs).
- Eases: setDown entrances, curve draws and the W disc fades ease out. No linear stops or overshoots seen.
- Text clashes: none (M labels leave 0.55 s before "Identical."; the Q2 labels are at opposite ends).
- End: last word at 203.5, act end at 204.12, then the 3 s music hold on the plate, as briefed.
- Brightness alternates between dark graphics and real pages, as approved at v8.

## Proposed notes lines
- EDITOR_NOTES: read every label's `untilSec` against its `atSec` in the JSON. A label that ends before it starts never
  renders (M_identical, v10).
- DESIGNER_NOTES: a PageStage `spot` bracket must clear whole words at both ends. Check it on the 1:1 still with the
  highlight (L_yellow, v10).
