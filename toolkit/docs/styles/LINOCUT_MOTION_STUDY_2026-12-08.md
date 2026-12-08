# Linocut motion study (8 Dec 2026)

Sam, 7 Dec 2026, 23:40 IST ("Sure put that in the handoff too") and 8 Dec 10:43 ("Go ahead"): before the one colour
film is built, check our in-house motion grammar (land, lift, ink_in, carve_on, colour_in, boil, one camera push) against
real animated linocut / woodcut work, and editorial linocut illustration for layout.

## How it was studied (and what was kept)
- Built-in browser, muted throughout, nothing played aloud. New capture `toolkit/study/motion_burst.js`: a frame every
  0.75-3 s for the timeline, plus 3-4 bursts of 4 s where EVERY presented frame is grabbed (played muted at 0.25x,
  requestVideoFrameCallback). `toolkit/study/motion_burst_analyse.py` measures, per burst: drawings per second (how many
  frames each drawing is held), the share of the picture that changes between drawings (how much moves at once), big
  jumps; per timeline: big changes per minute, ink / paper share, colour count. `motion_burst_local.py` runs the same
  measures on our own mp4s.
- Kept: the capture JSONs (Sam's Downloads, `LMS_0*.json`) and contact sheets / burst strips (cloud workspace) for
  private study only. Nothing of theirs is used, traced or shown in our videos.
- Earlier studies not repeated: `LINOCUT_PINTEREST_STUDY_2026-12-07.md` (techniques: overprint, proof states, block beside
  print, contour cuts, directional cuts, carved border), `LINOCUT_STYLE_2026-12-07.md`, `LINOCUT_COLOUR_STUDY_2026-12-07.md`.

## The pieces (one line each; drawings/s measured from the bursts)
| # | Piece | Kind | Drawings/s | Changes per drawing | Big changes/min |
|---|---|---|---|---|---|
| 1 | Mark A Webber, "Dehisce Linomation Print" (2009, 1:14) | hand-carved linomation, white line on black | **12** (holds of 2-3 frames at 30 fps) | 8-15% | 14.6 |
| 2 | Keitlyn Kruus, "Cycle" (2025, 3:12) | real two-colour pulls, signed edition margin, a fish loop | **8** (on threes at 24 fps) | ~10% (whole print re-registers) | 0 (one composition) |
| 3 | Cartoon Saloon / Clara de Frutos, "Secret of Kells linocut" (1:00) | live process film (carve, ink, press, peel) | live (on ones) | 7-29% | 50 (fast montage) |
| 4 | Lisa Decker, "American Notsee against Monsanto" (2:33) | hand-cut relief, a few carved states | **10** (on threes at 30 fps) | **47%** (whole-face strobe) | 40 |
| 5 | Dave Wittekind, "Va'u: simulated woodcut" (1:09) | digital; one composition carved on piece by piece | held (no boil) | <1% (one element at a time) | 0 |
| 6 | TED-Ed, "Gyotaku" (3:37) | narrated explainer (3D, with a printed-title and a print-reveal sequence) | on ones | 2-13% | 15.8 |
| 7 | The Reckless Boneless, "The Sacrifice: a woodcut animated short" (2026, 3:58) | digital woodcut, cream paper margin, key ink + ONE red | camera pans on ones; figures **on twos** | 12% in a pan, 1-4% when only a figure moves | 8.3 |
| 8 | Joseph Madisia, "Linocut Animation Experimental Project" (6:14) | prints shot as paper objects on a table, then a talk recording | held | <1% | 2.9 |
| **us** | WCL-E02 linocut story test (7 Dec) | lino_motion | **irregular: holds of 1, 3 and 4 frames mixed** | **1-4%** | - |

## Patterns (numbered; timed examples)
1. **Drawings are held an even number of frames.** Every hand-made piece steps on one clock: Webber holds 2-3-2-3 at
   30 fps (12/s; burst 37.1 s: seed 37.07 -> sprout 38.27 -> leaves 39.64, each drawing held 2-3 frames), Decker holds 3
   (10/s, every burst), Kruus holds 3 at 24 fps (8/s, all three bursts). Ours mixes 1-, 3- and 4-frame holds (boil at 8/s
   on a 30 fps grid + eased travel on every frame), which reads as digital, not printed.
2. **The camera glides; the drawings step.** The Sacrifice pans its forest on ones (47.6-50.0 s: 12% change every frame),
   then the deer walks on twos while the ground holds (50.1-51.6 s: 1-4%). Two clocks: camera smooth, prints stepped.
3. **The whole print breathes a little, never strobes.** Each new pull re-registers the whole sheet slightly: Webber
   8-15% of the picture per drawing (the black ground's speckle changes every drawing; 39.54 s a heavier-inked pull),
   Kruus ~10%. Decker swaps whole carved states (47% per drawing, 2.5 min): striking for 10 s, tiring after. Ours: 1-4%.
4. **One thing moves at a time.** Wittekind builds one composition element by element (0:01-0:36, a new carved element
   every ~0.7 s, the rest dead still); Kruus moves only the fish (0:02-1:11) over a held bowl; Webber grows one plant
   (0:12-0:20) on an empty ground.
5. **Print to print: hard cut, match, or the real peel.** Webber matches shapes across cuts (0:07-0:11 a hand opens into
   scattered seeds); The Sacrifice cuts hard and rests on black between scenes (0:00-0:02, 0:32); Kells shows the real peel
   of the paper off the block (0:33-0:35) as the reveal. None uses a designed wipe.
6. **Colour is one ink and it arrives as an event.** The Sacrifice is key ink on cream with ONE red: the fire (0:04-0:24)
   and later a pool that spreads and drips (1:14-1:20). Kruus: two inks. Webber: one. Matches our three-ink limit and
   colour_in.
7. **Words sit on the paper, not on the cuts.** The Sacrifice sets one short line of small serif type, centred on the cream
   margin under the picture, for the whole scene (0:12-0:16 "He had no home except the land...", 1:02, 1:25). Gyotaku
   stamps its title on a block (0:38-0:40) and builds characters stroke by stroke on the narration (0:50-0:54).
8. **Long holds carry slow pieces; narrated explainers change ~16 times a minute.** Sacrifice 8.3 big changes/min,
   Webber 14.6, Gyotaku (narrated) 15.8, Kells (music montage) 50.
9. **The print as an object.** Kruus keeps the pencil edition number and signature on the margin; Madisia (0:12-0:57)
   and Kells (0:33) show prints as paper with a real edge and shadow.

## Pinterest: present-day editorial linocut (Sam's sign-in, analysis only)
Four searches ("linocut editorial illustration", "linocut typography poster", "linocut map illustration", "linocut
portrait scientist two colour"), about 130 pins on contact sheets. Pin captions rarely name the artist, so these are
counted as prints, not named illustrators (the brief asked for 10-15 illustrators; the pins come from far more than 15
hands, unnamed).
- **Colour count:** most editorial prints are key ink + one accent (red, orange or blue) on cream or white; three inks
  at most. Full-bleed single accent for a poster moment (an eye in red, editorial #4).
- **Text and pictures:** two ways only. (a) Words carved into the block, chunky and uneven, often in a carved border or a
  banner at the foot (ROMERO, FRANKLIN, THE SECRET GARDEN, HOWLING BLACK SOUL). (b) Clean small type OUTSIDE the block, on
  the paper margin: a title line above or below, or a narrow text column beside one big image (Putthalika, Solitude,
  Sarrant festival). Never clean type over busy cuts.
- **Portraits:** the person plus their own work as attributes in the same print (a chemist with her molecule, a scientist
  with apparatus and element numbers, Mendeleev over his table); name carved at the foot; contour cuts follow the face.
- **Maps:** a linocut printed OVER a real old map (a sun, a cyclist, a crow over an Ordnance Survey sheet); place names cut
  into the streets; towns as white-line street grids.
- **Grids:** compartments of small prints with one label each (Marseille sheet, travel set) - an index card for a list.

## What this means for us (options: the channels do X, we do X within band Y, checked by Z)
A. **One drawing clock (built).** References hold every drawing 2-3 frames (8-12 drawings/s); we step every piece's
   position, boil and reveal on one clock of **10 drawings/s (a new drawing every 3rd frame at 30 fps)**, band 8-12;
   the camera alone glides on every frame. Checked by `motion_burst_local.py` (hold runs must be all 3s outside camera
   moves). `lino_motion.Scene(clock=10)` default; `clock=0` restores the old behaviour.
B. **Print breath (built).** References change 8-15% of the picture per drawing, never 40%+; we re-pull: paper grain
   swaps each drawing and boiling blocks shift up to 1 px, band 3-15% measured at 160 px, never above 20%. `breath=True`
   default; real photos and captions never breathe (evidence stays still).
C. **One thing moves at a time.** Within a shot at most one piece travels at a time; others hold (Wittekind, Kruus,
   Sacrifice). Director rule; checked by eye on the beat sheet (a mechanical check can come later).
D. **Words on the paper (built: `S.caption`).** Labels and quotes as one short line of clean serif on the paper margin
   (lower band, centred) or beside the picture; titles and turn cards carved (`S.words`, frame=True). Never clean type
   over cuts. Already matches LINOCUT_STYLE s1 (captions clean, titles printed).
E. **Shot changes ~10-16 a minute** for narrated linocut chapters (Sacrifice 8, Webber 15, Gyotaku 16), with motion
   inside the shot carrying the rhythm.
F. **Portrait with attributes (look change, Sam's call).** Carved people carry their own objects and name in the same
   print (Dalton with his geranium and his diary; name carved at the foot).
G. **Map overprint (look change, Sam's call).** Places as a linocut printed over the real old map (the map keeps its own
   paper; our print sits on it) - the "linocut map recipe" in the film's visual upgrades.
H. **Peel reveal at chapter turns (planned, Sam's call).** The sheet lifts off the block to show the next chapter card,
   instead of a hard cut, at chapter turns only (Kells 0:33).

## Sources
- Webber, Dehisce: https://www.youtube.com/watch?v=F8dJFPE0StE
- Kruus, Cycle: https://www.youtube.com/watch?v=yM7fzznDBS0
- Cartoon Saloon, Secret of Kells linocut: https://www.youtube.com/watch?v=sbB11FMfsHc
- Decker, American "Notsee": https://www.youtube.com/watch?v=HxFEZBLfDJA
- Wittekind, Va'u: https://www.youtube.com/watch?v=8L6DfnT2n2I
- TED-Ed, Gyotaku: https://www.youtube.com/watch?v=k_mG-Ka4mv8
- The Reckless Boneless, The Sacrifice: https://www.youtube.com/watch?v=UMKAHs_nhPE
- Madisia, Linocut Animation Experimental Project: https://www.youtube.com/watch?v=5V9ouyrondQ
- Pinterest searches as listed (pins seen, not saved).
