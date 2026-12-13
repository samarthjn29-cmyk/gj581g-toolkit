# Linocut + real evidence: the channel's one style (Sam, 7 Dec 2026)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

Sam, 7 Dec 2026: "What I am trying to create is one signature style of storytelling for our videos ... which only our
channel do ... scalable from one video to another"; "I like the linocut"; "as the retina is red shouldn't we be using red";
"Start the linocut from here itself and start building the necessary resources to push it for future videos."
Starts at WCL-E02 act 4 (acts 1-3 stay locked in the old look; act 4 opens on act 3's last frame, the speck plate, as the
join). Every later act and video is built in this style. Samplers: projects\WCL_E02\clips\WCL_E02_linocut_evidence_sampler_720p.mp4.

## 1. The world
- **One paper:** cream paper, `linocut.py paper` (#EFE6D2 with fibre and sizing). It is the ground of every shot.
  No near-black graphic ground, no desk, no other paper.
- **Inks:** key ink #1E1712 (every picture); saffron #E8A92A only for our marks (rings, underlines, highlights,
  the one number that matters); the subject's own colour as a second block only where colour is the point (the
  retina's red, the geranium's pink, the L / M / S cone colours, taken from the evidence).
- **Locked inks (Sam, 7 Dec 2026, colour study palette B; `styles/LINOCUT_COLOUR_STUDY_2026-12-07.md`):** paper #EFE6D2,
  key #1E1712, saffron #E8A92A; cone L #9D240B (dark), M #539164 (mid), S #154DAE; geranium #EB7FAC (sampled). The cones
  are stepped in value so colour-blind viewers (about 1 in 12 men) still tell L from M (ΔE 19+ in every vision; the old
  #C8392B / #4E8F4A merged at ΔE 7), and **every cone carries its letter**. **One subject-ink set a frame** (the cone
  trio is one set). **Marks on the geranium are key ink**, not saffron. **Olo is never an ink:** an empty carved block
  labelled OLO, the paper's own figure as the nearest guess (its own colours), and the cone trio with only M printed.
  Brain, maps, data, people: key ink, with the named part in saffron; cone curves and gene strips wear the cone inks.
- **How each object's colour is decided** (Sam, 7 Dec 2026: "How will you decide on the colors of the various objects?"),
  in this order, never more than three inks in a frame (key ink + saffron + one subject-ink set):
  1. **Key ink by default.** Every object is printed in key ink; its shape, not its colour, says what it is.
  2. **Saffron for the one thing the narration points at now** (the strand that matters, the line being copied, the
     ring on "cones"). One saffron thing per moment; it moves as the words move. Never decoration.
  3. **The subject's own colour only where colour is the point** (the retina's red, the cone colours, the geranium's
     pink), sampled from the real evidence and printed as a second block. The same thing wears the same ink in every
     act and episode (`linocut_kit.INKS` / `ink_of()`; a new subject ink is added there once).
  4. **Real photos and footage keep their own colours**, printed as their own blocks; never recoloured to match.
  5. Nothing else: no colour for mood, no colour-coding that the narration does not name.
- **Type:** headline serif in key ink for words; mono caps for exhibit labels and sources. No halos on paper.
  **Titles, turn cards and big numbers are printed** (Sam, 7 Dec 2026, recommendation 4): drawn into a plate with
  `linocut_kit.print_words` or as a motion piece with `S.words(...)` (Fraunces 600 through the press, `--calm`: ink
  edge and grain, no cuts). Captions and exhibit labels stay clean text.
- **Value, as printmakers build it** (Sam, 7 Dec 2026, recommendations 2-3; 28 prints: paper ~53%, mid ~31%, solid
  ~16%): a drawn picture carries **10%+ solid key ink** (big dark shapes, not only outlines), and its **mid-tones are
  carved tints**: paint an area neutral grey in the drawing and the press prints it as key ink cut with straight
  parallel lines along the shape (lighter grey, wider cuts). No flat tint panels.
- **Colour is an event** (recommendation 5): the first time a subject ink appears in an act it rolls in on the word
  that names it (`S.colour_in`, roller sound); later appearances may land or move. lino_motion refuses a first
  appearance by any other move. Accent share is reported per act against the channels' 36% (22-68%).

## 2. Evidence stays evidence (honesty rule)
- Real photos, footage, maps and scans go through `linocut.py ink` (with `--colour` where colour is the point): the
  tone order and the place of every pixel are the photo's own; nothing is added, removed or redrawn.
- Real pages and documents keep their own paper and text; they are only toned to sit on ours.
- `linocut.py carve` is never presented as evidence: a carving is our explanation, and is shown after or beside the
  real picture it comes from.
- Exhibit labels (mono caps, lower left) name what a real picture is (and its date), never a credit or an honesty tag:
  credits go in the description (Sam: no credits on screen; "Drop most honesty tags"). `LinoAct.exhibit` refuses both.

## 3. Where pictures come from, in order
1. Real evidence (archives, museums, Commons, Pexels, Unsplash) -> `ink`.
2. Public-domain engravings, portraits and maps -> `carve` (people, places, period scenes).
3. Our own drawings (diagrams, objects, icons, charts) drawn as ink / saffron / white shapes -> `flat`.
4. Last resort, a scene with no source: Adobe Firefly (Firefly Boards via the Adobe connector) -> `carve`. Never evidence.
   (Recraft is not used: no credits, Sam 7 Dec 2026.)

## 4. The moves
- **Carve sweep** (`linocut.py sweep A B OUT.mp4`): a real photo is cut into its linocut twin along a gouged edge.
  The signature move: proof, then explanation. At most once an act, on the line that explains the photo.
- Prints land and lift like paper (slide, set down); slow push on photos; hard cuts between shots; the carve sweep
  replaces designed transitions at act turns.
- Marks are carved: rings and underlines in saffron with rough edges.
- **Reverse (white-line) prints for turns and big moments** (Sam, 7 Dec 2026, recommendation 1): the block is solid key
  ink and the drawing is cut into it (`linocut.py reverse`; `LinoAct.plate(mode="reverse")` or
  `LinoAct.motion(..., reverse=True)`, where pieces print as cut paper lines). Gives the dark stage of Vox / Johnny
  Harris inside the style, with true darks. **At most 3 an act** (the kit refuses a fourth); saffron and subject inks
  print in colour inside the cuts. Their black carries long cuts that sweep one way (Pinterest study, 7 Dec 2026).
- **From the Pinterest study (7 Dec 2026; project `styles/LINOCUT_PINTEREST_STUDY_2026-12-07.md`):** titles may sit
  in a carved border (`frame=True`); an overprint (`S.piece(..., blend="multiply")`) shows two inks making a third
  where they cross, for colour-mixing beats. Planned: proof states, the block beside its print, contour cuts.
- **From the motion study (8 Dec 2026; project `styles/LINOCUT_MOTION_STUDY_2026-12-08.md`, 8 pieces + ~130 pins):**
  every print steps on ONE drawing clock, 10 drawings a second (band 8-12; Webber 12, Decker 10, Kruus 8); only the
  camera glides on every frame (The Sacrifice). Each new drawing the print breathes (paper grain swaps, boiling blocks
  shift up to 1 px; 3-15% of the picture changes, never a whole-picture strobe). One piece travels at a time; the rest
  hold. Print to print: hard cut or a shape match; no designed wipes. Labels and quotes: one short clean line on the paper
  (lower band or beside the picture), never over cuts; titles carved. Narrated chapters change shot about 10-16 times a
  minute. **Adopted by Sam (8 Dec 2026, 12:00: "yes to all"):** the 10/s clock and print breath for the whole film;
  carved people carry their own objects and their name carved at the foot (Dalton with his geranium and diary); places
  are printed over the real old map (the map keeps its own paper; our saffron ring / pins / names on it); chapter turns
  reveal the next chapter card by peeling the sheet off the block (to build: `S.peel`, chapter turns only).
- "What we know" is set on the paper (`LinoAct.know`: WhatWeKnow `style: board`, `field: "paper"`, no field of its own).

## 5. Sound (built 7 Dec 2026: SFX-030 LinoPress)
Our sound signature, own synthesis (`scripts/lino-sfx.py`, levelled -20 LUFS): gouge_cut v1-v3 (a carved mark drawing on;
under the carve sweep), ink_roller v1-v2 (a print appears), paper_lift v1-v2 (a print leaves), paper_set v1-v2 (a print
lands), press_thump v1 (a turn; the sweep's end). Files in `public/sfx/kit/linocut/` (Drive: Video Reference Library
6_Sounds). Under about 1 in 3 cuts; never two within 0.4 s; press thump at most 2 an act. `LinoAct.sound()` rotates variants.

## 6. Checks (built 7 Dec 2026)
The colour and fill checks were calibrated on dark, colourful frames; on cream paper they misfire ("dull", "plain").
A LOK-039 act switches automatically (plan-check.sh, preflight.sh): ground-mix and shot-mix bands are skipped, and
`scripts/lino-check.py` replaces the dull / plain / sparse gates, per look-sheet frame: INKS (made frames 97%+ in paper /
key ink / saffron, or the shot's own colour block), PAPER (made frames' border is the paper), INKED (6%+ printed),
VALUE (luma spread 0.45+), SAFFRON (12% at most), SUBJECT (colour study, 7 Dec 2026: the locked subject inks count
as inks; one subject-ink set a frame; no saffron mark on the geranium pink), DARK (soft: 10%+ solid key ink on made
picture frames; text, reverse and linoSparse shots exempt), ACCENT (act report, WARN outside 20-68%); reverse shots skip
PAPER. A frame whose point is smallness carries `linoSparse` with its reason.
Thresholds are provisional: re-measure on the first approved linocut act. Everything else still runs (marks, motion,
overlay, repeats, look-repeat, text clash, title-safe, footage-res, devices), plus a Designer pass against this sheet.
Real pages and photos are exempt from the dull share (Sam, 7 Dec 2026).

## 7. Tools (session A, 7 Dec 2026)
- **Press** `library/scripts/assets/linocut.py` (VIS-084): paper | ink [--colour] | inkclip (real footage printed) |
  carve [--colour] [--cuts] | flat [--cuts] | sweep [--lead --hold]. v3 cuts: single tapered gouge strokes along the
  forms (flick cuts at block edges, clearing cuts inside, chatter ridges in cleared paper), firm chipped edges.
- **Theme** LOK-039 Linocut Press (`src/themes/linocutPress.ts`): paper canvas, ink type, saffron pen, print-ink cone
  colours, no grain / vignette. Act header `linocut_kit.ACT_HEADER` (no LiftFinish).
- **Kit** `episodes_src/kit/linocut_kit.py`, `LinoAct(Act)`: evidence (photo printed), evidence_clip (footage printed),
  sweep (MOT-017, once an act), plate (our drawing, flat or carved, on rotating carriers), know (list on the paper),
  say (ink, no halo), exhibit (what it is; refuses credits and honesty-tag words), mark (saffron, carved, with the gouge
  sound), sound (SFX-030). Prints land hash-named in `public/assets/sources/linocut/press/` under SRC-167; the real
  source rides in each shot's ground, so checks and credits trace it.
- Carved marks: `carved: true` on a pen mark (ShotOverlay): chipped edge, 10 px, no glow. WhatWeKnow `field: "paper"`.
- **Animation told on the words** (Sam, 7 Dec 2026: "use linocut with animations to tell a story as i am narrating it"):
  `library/scripts/assets/lino_motion.py` (MOT-018) and `LinoAct.motion(beats, sid, build, why)`. Blocks are printed once
  (a few variants each) and moved per frame; every move sits on a narration word: land (pressed on), carve_on (cut in),
  ink_in (rolled on), move (puppetry), lift, one camera push. Blocks boil through their variants on twos so stills look
  hand-printed; real photos enter only as their own colour + key blocks (photo_blocks), never boiled. Render such acts
  in parts of about 320 frames (memory).
  Motion study (8 Dec 2026): `Scene(clock=10, breath=True)` are the defaults (every piece's position, boil and reveal on
  one 10-a-second clock; the camera on every frame; paper grain + 1 px re-registration per drawing). `clock=0,
  breath=False` gives the 7 Dec behaviour. `S.caption(name, text)`: clean words on the paper (never pressed or boiled).
  Measure a render with `study/motion_burst_local.py CLIP.mp4 t0 t1 ...` (hold runs of 3 outside camera moves).
- Test: `episodes_src/WCL-E02/lino_sampler/make_lino_story_test.py` (word-cued); `make_lino_kit_test.py` (act 4 window 17.41-48.86 s, built only from the kit).
