# Variety rules: something new in every frame (Sam, 13 Dec 2026)

> **CHANNEL_RULEBOOK.md and films/WCL-FILM_STYLE.md win.** This file is background for gate D25. Where it and those differ, follow them (13 Dec 2026).

Sam: "It has started to feel a bit monotonous... How do we become creative with every frame? How do we enforce it?"

1. **Beat sheet: every shot has a "what changes" line.** One verb for what moves or transforms on screen (falls, tears, shuffles, stamps, pours, plots), plus how the shot arrives (its transition in). A shot that is only "an image with a label" is not approvable.
2. **Gate D25 (library/scripts/variety-check.py, run by doc-gate.sh) blocks the cut when:**
   - V1 two neighbouring shots' key frames look alike (similarity >= 0.90);
   - V2 a layout comes back within three shots (>= 0.93);
   - V3 more than four shots in a row sit on the same ground (dark / paper / cyan / photo);
   - V4 more than a third of the shots have nothing moving (measured from frames);
   - V5 more than 1 in 4 cuts have a transition, any sweep is used, a transition is not a motivated carry, or one kind comes twice in a row (replaced 13 Dec 2026; the old V5 asked for transitions on half the cuts and is retired);
   - V6 the chapter adds fewer than 2 moves new to the film.
3. **Moves ledger (library/rules/MOVES_LEDGER.json):** every move, transition, animation and look, by the chapter that first used it. Each chapter brings 2+ new ones and does not reuse the previous chapter's signature move. Update it when a chapter is approved.
4. **Independent review adds a boredom pass:** watch a 1 frame/second strip and mark any 10 s stretch that feels samey.
5. Still checks can't show motion: when a chapter adds new moves, send Sam a short moves reel (each move in motion, with voice) alongside the stills.

Transition kit (doc_ch5.py `tmix`): ink, halftone, iris (match cuts from a spot) are allowed as motivated carries. **Retired 13 Dec 2026 (sweeps):** tear, whip, register/lay, lift. All print-family; no glitch, no digital wipes.

## Every shot is a hero (Sam, 13 Dec 2026: "Apply this going forward.")
- The hero treatment is the default, not a one-off: every shot is assembled from layers with the layered-scene kit (episodes_src/WCL-FILM/gate2/doc_layers.py): foreground / subject / background planes, parallax when the camera moves, a lamp with real falloff, soft cast shadows, subtle depth of field. **No air, dust, motes or particles** (Sam, 13 Dec 2026, on the v3 draft).
- Vary the intensity, not the quality: every frame is layered, lit and has something moving; the peaks still get the biggest moves.
- Diagrams are drawn, not coded-looking: varied line weight, hand wobble, ink texture.
- Put the viewer somewhere: real places and people from free archival sources, not only ideas on a ground.

## The film's own style comes first (Sam, 13 Dec 2026)

> "Every video can have its unique style but always make sure that that unique style doesn't go away when we introduce new creative ways."

- Every new move, transition or effect is made in the film's own look (for WCL-FILM: riso drum inks only, print grain and misregistration, cream paper or night grounds, period type). A move that needs an outside look (photographic depth of field, glossy light, emoji, flat vector, glitch) is redrawn in house style or dropped.
- Gate D26 `harmony-check.py` runs beside D25 and compares every chapter against the approved chapters: at most 3 colour families per frame (4 where colour is the subject), at most 25% loud pixels.
- At the still check, each new move is shown beside a frame from an approved chapter. If it looks like a different film, it is not ready.

## Transitions: hard cuts by default (Sam, 13 Dec 2026, on the ch5 v3 draft)

> "We are using only one type of transition which is going from left to right and it doesn't look good. We need better transitions."

This restores the rule Sam adopted on 8 Dec (linocut animation study F): hard cuts on the beat by default. A transition is only allowed
where a shape carries across the cut (a circle opening into a circle, dots becoming dots, a motif changing into the next one), or as a black breath
before a big turn. No sideways sweeps (tear, whip, lift, slide, laid print). Gate D25 V5 fails when more than 1 in 4 cuts have a transition, or
when any sweep is used. (This replaces the earlier V5, which wrongly asked for transitions on half the cuts.)

Also from the same notes: no floating dust or particles; prints stay full-frame and straight (no tilted "card on a table"); a quote on screen is
underlined word by word as the voice reads it; when the narration names colours, the colours are on screen; pauses between sentences no longer
than about 0.6 s. Before any draft goes to Sam: watch it in motion (a frame every 0.5 s, every cut, every underline against the word times).
