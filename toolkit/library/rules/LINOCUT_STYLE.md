# Linocut + real evidence: the channel's one style (Sam, 7 Dec 2026)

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
- **Type:** headline serif in key ink for words; mono caps for exhibit labels and sources. No halos on paper.

## 2. Evidence stays evidence (honesty rule)
- Real photos, footage, maps and scans go through `linocut.py ink` (with `--colour` where colour is the point): the
  tone order and the place of every pixel are the photo's own; nothing is added, removed or redrawn.
- Real pages and documents keep their own paper and text; they are only toned to sit on ours.
- `linocut.py carve` is never presented as evidence: a carving is our explanation, and is shown after or beside the
  real picture it comes from.
- Exhibit labels (mono caps) name what a real picture is and its source.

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
- "What we know" is set on the paper (WhatWeKnow `style: board`, `field: #EFE6D2`).

## 5. Sound (to build)
A small kit, our sound signature: gouge cut (a mark), ink roller (a print appears), paper lift / set down (a print lands
or leaves), press thump (a turn). Recorded or synthesised once, registered as SFX, used under about 1 in 3 cuts.

## 6. Checks
The colour and fill checks were calibrated on dark, colourful frames. On cream paper they misfire ("dull", "plain").
Until they are re-measured for paper (planned), a linocut act is judged by: look-system (paper ground everywhere, inks
only), look-repeat, overlay, title-safe, footage-res, and a Designer pass against this sheet. Real pages and photos are
exempt from the dull share (Sam, 7 Dec 2026).

## 7. Tools
- `library/scripts/assets/linocut.py`: paper | ink [--colour] | carve [--colour] | flat [--cuts] | sweep.
- Samplers: `episodes_src/WCL-E02/lino_sampler/` (assets and act file pattern).
