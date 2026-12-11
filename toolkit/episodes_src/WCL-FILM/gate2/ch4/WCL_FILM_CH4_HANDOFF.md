# WCL-FILM: chapter 4 hand-off (start here in the new chat), 10 Dec 2026, 22:10 IST

Sam: "Move to chapter 4 now in a new chat."

## Where the film stands
- **0:00-11:15 cut is accepted for now:** `WCL_FILM_0-11_v10_720p.mp4`, sent in chat on 10 Dec. It covers the opening plus chapters 2-3, and `doc-gate.sh` passes in all three parts.
- **History and details:** `claude/WCL_FILM_CH23_V2_HANDOFF.md` (v2 to v10).
- **Toolkit:** commit d0dd0ce. Builders are in `episodes_src/WCL-FILM/gate2/`:
  - `doc_cut5.py` + `doc_ext5.py`: the opening.
  - `doc_ch23.py`: chapters 2-3. This is the model for chapter 4.
  - `ch23_diagrams.py`: diagrams.
  - `doc_life.py`: motion kit. `glint` is retired.
  - `doc_style.py`: the print styles.

## Chapter 4 = script file `04_signals`
- **Script:** Claude Doc "Where Colour Lives (one film): script v4 for recording", https://claude.ai/artifact/NeFoK9hopxP17YZuS1bXmV, section 04_signals. The Voice | On screen table is the picture brief.
- **Voice:** G: `Decked out Data\projects\WCL_FILM\voice\eleven\04_signals_paced_160wpm.wav` plus `04_signals_paced_words.json`. There is no fix passage for 04.
  - Stage both with the device tools if the laptop is on.
  - If it is off, ask Sam to turn it on. The audio is not in the workspace.
- **Timeline:** add 04 to the joined timeline the same way 02/03 were done (`timeline.json` in the workspace, with ch2-3 ending at 361.7 s).
  - Chapter 4 can be built as its own chapter file, starting at its chapter card.
  - Join it later.

## Rules to build with (all in project `styles/WCL_FILM_HARMONY_RULES.md`)
- **The gate:** `library/scripts/doc-gate.sh RENDER_DIR FILM_SO_FAR.mp4` runs D1-D24 and must pass before Sam sees anything. The film so far is the 0-11 cut.
- **Motion:**
  - never idle (D22);
  - push-ins at most 30% (D23);
  - no light sweeps (D24; Sam doesn't like them).
- **Styles:**
  - cyanotype for Newton's optics;
  - cut-paper collage for people and places;
  - hand-colouring for engraved portraits;
  - magic lantern, colour separation, phenakistoscope and halftone, each tied to one line;
  - the riso/linocut board, chapter cards and the opening's prints stay as they are.
- **Not used:** toy theatre and the Hockney joiner. The joiner is kept for future videos. See `styles/JOINER_AND_MODERN_STYLES_2026-12-10.md`.
- **New this session: "Attention without asking for it" (9 rules).** Plan these into the shot list from the start:
  - picture before words;
  - open questions with a payoff;
  - demos that work on the viewer's own eyes;
  - eye trace across cuts;
  - J-cuts and silence before reveals;
  - rhythm changes;
  - specific human details;
  - devices that grow;
  - juxtaposition with an argument (the two pictures differ in only the one thing the narrator says).
- **Standing rules:**
  - never pay for assets;
  - nothing shot;
  - AI images last;
  - paintings keep their own colours;
  - never play audio aloud;
  - render at most one render process at a time (two run out of memory);
  - memory writes go under the project subtree;
  - Suno: 12 downloads a month.

## Order of work
1. Read the 04_signals section and its On screen column.
2. Plan the shots (PLAN=1 meta), with juxtaposition and attention beats marked. Run `lino-doc-check.py` on the plan.
3. Send Sam a frame sheet before rendering, because he wants to see frames before any render.
4. Render in chunks (resumable), gate, independent review, mix to -16 LUFS, and send a 720p.

## Known lessons from this session
- **Comments:** never put a comment in the middle of a call line. It swallowed arguments twice.
- **Variable names:** never name a variable `L_` (that is the doc_life module).
- **Cyanotype:** `negative=True` only for line plates; tonal engravings print as positives.
- **Light sweeps hid stillness:** when they were removed, real motion (drift, dust, slide) had to replace them.
