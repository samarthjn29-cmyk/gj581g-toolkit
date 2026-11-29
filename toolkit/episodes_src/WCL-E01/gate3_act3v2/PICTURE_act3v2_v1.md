# Picture pass (Designer + Editor): WCL-E01 act 3 v2, clip out/WCL-E01_act3_v3.mp4

Times are act seconds (clip time, slate included). Reviewed all 14 shots, frame-stepped every cut and transition. Verdict: **6 MUST, all small fixes**; the house look, the prism transition, the 73.0 pop and the A2 dark ground work.

Note on the numbers: `g3/stillness.txt` and `g3/hit.txt` were made on the older `act3_v2.mp4` (15:26), not on v3. Re-run on v3: hit-check **PASS** (SFX-005 at 72.86, edges moved 67.4%), stillness longest gap **2.9 s**. Refresh those two files. Stillness counts only crisp changes and still missed the 5.4 s static stretch in MUST 5 (it is zero pixel change, so check why).

## MUST

1. **51.20-51.47, "one by one" chip frozen half-erased into the dive (shot 17+18+19+20 -> B).** The chip wipes out from the left ("e by one", "y one") and then stays frozen as "y one" for about 9 frames while the zoom into the highlighted line runs; it is gone only at 51.5. This is the 24 Nov and 25 Nov Editor rule (exit finishes before a frozen-frame transition). Fix: set the chip `untilSec` so the exit ends by 51.10 (chip off at about 50.95; "one," ends at 48.53, so it still stays 2.4 s after its word).

2. **74.20-75.20, "to him," and "a match." chips and the MODERN SIMULATION tag frozen half-erased through the push (B -> S_prism).** From 74.2 the chips wipe ("im," / "tch.") and the tag ("N SIMULATION") and then hold frozen at "im," and "tch." from 74.45 until the push carries them off at about 75.2, so a red half-word rides over the prism photo's entry. Same rule as MUST 1. Fix: end the two chips and the simulation tag (`untilSec`) about 0.3 s earlier, so every exit is finished by 74.40 (chip `untilSec` about 73.95-74.0). "a match." is still up 73.03-74.0 (about 1 s), fine.

3. **101.55-102.70, chip "should" covers the end of "what a scientist" and sits outside the safe area (prism shot S, set-up chips).** The accent chip "should" is placed over the right end of the "what a scientist" chip, so the viewer reads "what a scient|should" (letters "ist" hidden). Its right edge is at about x 1875, past the 1800 safe limit (120 px). Fix: put "should" on its own line under "what a scientist" and right-aligned to x 1780 (about y +105), or move "what a scientist" left by about 200 px (left edge 1000 -> 800) and start "should" at the end of it. Keep the pop sounds at 100.81 and 101.49.

4. **203.6-208.1, E_dark_room is not dark and does not match act 4's first frame.** The shot renders as a washed grey-brown room (colour check L* 52.7) with an orange glow and a bright white shutter rectangle that reads like a placeholder, plus a ghost "3 · THE TALK" running head at the top right. Act 4's first beat (A0_title_room, LOK-009) is the same room and framing but near black (the shutter a dim grey). So the act join goes from mid-beige to near black in one cut, and the brief's claim "act 4 opens on this exact framing" is only true for the geometry. I rendered act 4 frame 0.1 and compared it side by side. Fix: render E on the act 4 look (LOK-009 graphite plaster, `dark: 0.7`, shutter at the act 4 grey, no glow blob), so that frame 208.05 equals act 4 frame 0 without the title; remove the running head on this shot (`runningHead` off from 203.6). The last frames of act 3 are then the first frames of act 4 and the match cut into it is real.

5. **41.50-46.87, 5.4 s with no change at all (shot 17+18+19+20, p.34 page).** The page, tags and orange line are frozen from 41.5 (end of the slide-in) until the ORANGE & YELLOW highlight at 46.87 (measured: zero changed pixels). The voice does "And it's a careful paper. He doesn't just say that he sees colours oddly." Over the 4 s limit (EDITOR rule 3, ENERGY rule 1: where would a viewer reach for the phone). Fix: add two keyword chips on their words: "careful" (ink, at 41.62) and "oddly" (accent or ink, at 44.9), each about 1.5 s; or start the ORANGE & YELLOW highlight at about 44.9. A slow drift on the page would also do.

6. **100.55-102.45, "I see only two or at most three distinctions" is left as an almost invisible ghost line (shot S).** When the ground dissolves from dark to cream (100.3-100.8) the cream quote text stays and fades to cream on cream, so for about 1.7 s there is a pale, unreadable line under the strip, which looks unfinished. Fix: fade the quote out in 0.25 s ending at 100.3 (before the ground starts to lighten), or switch its colour to ink with the ground. The DALTON tag already leaves in time.

## SHOULD

1. **17+18+19+20, 47.5-51.2:** the tag line "GREEN" is set in the accent (#FF4F2E) in small mono text on cream: about 2.8:1 contrast, under the 4.5:1 rule. Make it ink (the page highlight already carries the accent).
2. **Cut into H at 184.07 (shot 67+68 -> H):** the "push down" is in practice a one-frame hard cut from the peach plate to a black portrait (-47 L*), with "only two" fading in the last 2 frames. ENERGY rule 4 says every scene change moves. Use the dark band (as at 195.0) or a real push of 0.4 s, and let "only two" stay whole until the cut (it has been up 1.1 s, fine).
3. **83.5-89.7, Dalton's strip is a blank cream bar for 6 s** under the six-colour strip, with only the small label DALTON'S WORDS. It reads as an empty placeholder until the dark end starts to grow at 89.7. Add a short chip or label on the bar at 84.0 (the words "he writes" are at 84.0-85.1; for example "his strip" in ink) or start the fill earlier. The fill itself looks good.
4. **101.5-102.1, "should" is seen whole for only about 0.5 s before the fan crosses it (102.1-102.7).** Accepting the fixed shot boundary, land "what a scientist" 0.3 s earlier (about 100.55) so the pair has about 1.5 s before the fan.
5. **E_dark_room 204.1-208.1:** 4 s of only a 2 per cent dolly. If MUST 4 is taken the dark room works as the act 4 entry; give the shutter a faint light change on "born" (206.4) so the last second is not a still.

## TASTE

1. **A2 ground (29.7-40.2):** at dim 0.55 and blur 16 px the painting is only a dark brown blur with one orange lamp glow; it does not read as the painting card of 24.9-29.2, so the "one picture carries the first minute" idea is felt, not seen. Less blur (8-10 px) would show the figures round the lamp. Contrast of the cream text and the page is fine. The luminance jump flagged by the colour check is soft in the picture: the way in falls 184 -> 100 (Y) over 8 frames with a blur, and the way out rises 97 -> 125 -> 153 over 20 frames, so I do not call it a defect.
2. Chips "what is | colour?" (198.5): the narrator says "what colour is"; the chip reads "what is colour?". Spoken words, different order (TXT-024 says only spoken words).
3. "more alike" chip (156.3-158.8) crosses the lower-left corner of the eye plate by about 150 px at 1080p; nothing is covered, but the chips would sit tidier under the stickers.
4. The "to you" / "to him," / "a match." chips cover body lines of p.34 (the highlighted sentence stays clear). Fine as a cut-out style; mentioned only because three lines are hidden for 2-3 s.
5. The Kitchin map scrap (11.8-18.6) has soft feathered edges with no shadow, softer than every other plate in the act. Locked from earlier versions; only if Sam wants it.
6. 162.4-165.7 (p.43 page with an empty left half for 3.3 s before the quote): under the limit.

## Looks good

- The new burst chips land on their words (47.68, 73.03, 133.3, 180.31, 182.88, 189.39 measured against the word times) and read as one house style: paper chips with one accent chip, ink on tomato at about 5.6:1.
- The pop at 73.0 now has a picture event (page stage pop and motion blur from 72.87, "a match." slams in at 73.03), and the leaf and seal turn the same olive on "To him". Frames 72.9-73.1 read as one hit.
- The prism transition 102.1-102.9 (TRN-019): the line crosses the bars, fans open and clears the eye plate with clean edges and no leftover sliver at 102.9; the fan starts on the pause, not on speech. The dark prism shot keeps its dark through 100.3.
- A -> A2 match (29.9-30.1) and A2 -> 17+18+19+20 slide (40.3-40.9) both land cleanly; the chapel, painting card and page never meet (painting sinks 29.0-29.3 as the page rises); the blue colour flood into C (137.45-138.4) resolves to the cream ground in 1 s.
- Eye plate and blue vitreous (D and C) look designed (paper plate with captions, strike-through in ink, one accent chip "tinted"); no default-looking drawing left in act 3.

## Listen/watch list for Sam

1. The dimmed painting behind the p.28 page (29.9-40.2): is it worth keeping as a ground or should it be a plain dark? (TASTE 1)
2. The prism shot now lightens to cream for its last 1.8 s (100.3-102.1) for the "what a scientist should" burst; you asked to keep it dark. Keep as is, or hold dark until the fan at 102.1?
3. The last frame of act 3 and the first of act 4: after MUST 4 they are the same dark room; watch 203-209 of the joined cut.
