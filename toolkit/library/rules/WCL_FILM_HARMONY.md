# WCL-FILM harmony rules (the one colour film)

> **Read first: `CHANNEL_RULEBOOK.md`, then the film's style sheet in `films/` (13 Dec 2026).** They are the only rules: this file keeps detail and history, a line here that is not in them is not a rule, and where it differs, they win (section Z of the rulebook lists what is superseded).

**Read first (11 Dec 2026):** `PICTURE_STORY_FIRST.md` (project `styles/PICTURE_RULES_STORY_FIRST.md`) comes before every rule in this file: beat sheet approved by Sam before any build, every shot has a stated job, one key image plus a payoff per chapter, pictures match the line's date, no placeholders, never tweak a picture only to pass a check, review every frame before sending, no new style rendered before Sam approves its stills. Where a rule below would add a shot only to meet a pace or idle target, that file wins.

Sam, 8 Dec 2026: "whatever problem gets solved at individual frame level should be solved by considering the overall look of
the video. Whatever we introduce in the frame shouldn't be a temporary fix which impacts the harmony of the video. We need to
bring in rules in place which maintains the overall harmony of the video."

So a frame is never fixed on its own. A fix is either an application of a rule below, or a change to a rule (here, in the
toolkit, and in `lino-harmony-check.py`) that then applies to every frame. A one-off look that no rule covers is not allowed.
Checked by `library/scripts/lino-harmony-check.py STILLS_DIR` (exit 1 on any FAIL), run with the legibility and clean checks
before every frame sheet goes to Sam.

| # | Rule | How the build follows it | Checked by |
|---|------|--------------------------|------------|
| H1 | **One cut language.** Everything we draw is carved: objects, cards, notes, frames, shelves, silhouettes, swatches, spectrum bands. No smooth vector object, no soft digital shape. | `carved_obj()` (drawing -> lino press carve -> optional object ink, key lines kept); figures via `S.figure` carve/ink; words via `S.words` (pressed). Small marks allowed as flat prints: flame, pin, thread, ring marks, highlight bars, the glass and jelly overprints, card rules. Solid shapes under ~120 px (a grid of shades, small glyphs) print through the press's fine mode (`fine_print()`: ink edge and grain, no gouges), or the cuts eat them. | maker of every piece: carved / figure / reink / words / caption / painting / page / ground, or a listed mark |
| H2 | **Fixed palette.** Grounds use only: cream, blue, buff, grey-green, umber, museum green, oxblood, plus the cork board, the lino block and the night plate. Objects use only the key, saffron, subject inks (pink, sky, red), object inks (scarlet, leaf, wood, blue, jelly), drab, cherry, terracotta, iris. | `stock()` / `GROUND_PALETTE`; `carved_obj(ink=...)` with named inks | ground stock is on the list |
| H3 | **Pictures are objects.** Every painting, print or portrait sits in the carved saffron frame on a wall or ground, never full-bleed. Documents (pages, title pages, the map) are sheets of paper; the period map may fill the window. | `painting()` always calls `framed()`; `ink_page()` lays a sheet | every painting / portrait is framed |
| H4 | **One paper.** Every made shot is a print on its mat; one paper grain lies over the whole frame, pictures included. Mats: cream; dark only for candle scenes; sage only at the chapter turn. | `S.mat()`, `S.overgrain` | overgrain on; mat colour allowed for the shot |
| H5 | **One light.** Light comes from the left: candles and glows sit left of centre; every cast shadow has the same offset (down-right). | `glow()` / `glow_piece()` are rolled blends that enter from the left (a stepped linear ramp, never a radial blob); candles left of centre; one shadow offset in `lino_motion.frame` | candle pieces left of the window centre |
| H6 | **Two type voices.** Captions and big type in the serif (Fraunces), tags in the mono. Big type is pressed (wood-type grain), at most one per shot and four in the film. | `big_type()` via `S.words` | count of `bt_` pieces |
| H7 | **Two scales and a ground line.** A shot is close or wide; things stand on something (shelf, sill, table, the window's bottom edge) unless the shot is a page, a picture or a card. | `table()` / shelves / the window's bottom edge; shots marked `chart=True` (the split flower, the 8-in-100 grid, the map) are exempt | FAIL when a made shot has no ground line and is not a chart, page or picture |
| H8 | **Grounds are printed and pace the film.** Every ground is a printed block: rolled steps (no smooth gradient), brayer streaks, missed-ink specks. No more than three shots in a row on the same ground. | `ground_in()` -> `printed()`; `glow()` / `wash()` -> `rolled()` | ground stock sequence |

Making a new kind of object, ground or device: add it to the build kit (not inside one shot), name its maker and palette entry
here, and let the check see it. If the check needs a new allowance, add it to the table first and to the check second.

Labels on things (a portrait's name, a jar's year) are the same small brass plate (`plate_g`, saffron, mono text), never a one-off tag.

## v4.3 (8 Dec 2026, Sam approved A-D for a sample)
- **A. Colour means meaning.** The world is paper, key ink and two quiet wall tints (buff, grey-green; dusk for store rooms; the night plate). Frames, plates, shelves, eyes, pots and stalks print in key ink. Saturated ink only for story colours: pink, sky, red, scarlet, cherry, the blue-green, the spectrum, saffron marks, the leaf/wax/sky of Dalton's colour names, drab. Paintings are muted (saturation x0.42) so they never outshine a story colour. Checked: H2 (ground palette) and H2b (no saturated ink outside the story set).
- **B. Objects from period plates.** No drawn object where a period engraving of it exists (`engraved()`, printed in the press's ink mode so the plate's own lines carry it): the candlestick (Wellcome V0039265), the woodcut pot (V0044265). Drawn objects remain only where no plate fits (cards, labels, candle in the stick).
- **C. Dalton from his own images.** `dalton_pose()`: 'stand' (1834 print, Wellcome V0006734, Moll's hands painted out) and 'seat' (Worthington after Allen, 1814, V0006489, head to waist, behind a table), in ink mode. The carved bust is retired from new shots.
- **D. Four shot types.** SCENE (a wall, a ground line, depth: something large in front), SPECIMEN (one thing large on a table, cut by the window), DOCUMENT (a page close, running off the window's edge), CHART (diagram on cream).

## How every frame is checked before Sam sees it (Sam, 8 Dec 2026: "How will you ... make sure you pay attention to them?")
1. **Asset gate.** Every new cut-out (a person, an object, a plant) is looked at alone on a flat green at full size before it enters any frame: whole hands, arms, feet and head; no fringe, holes or blocks; it reads at a glance as what it is. A person's mask is hand-checked once and saved beside the source (`*_mask.png`), so every size and every mirror uses the same mask (the 1834 Dalton lost an arm at one size from an automatic mask).
2. **One of each thing.** An object that recurs is one helper used everywhere (`real_candle()`, `plate()`), so a fix lands in every frame at once.
3. **Measured contact, not guessed.** Hands are measured from the cut-out (`hand_tip()`); a held thing hangs from that point. **H9** (in `lino-harmony-check.py`) fails a frame when a held thing is more than 14 px from the fingertips. Candles sit in the socket measured from the candlestick's own pixels.
4. **Every frame at 100%,** zoomed on hands, contacts and labels, not only on the contact sheet.
5. **The gate: `library/scripts/doc-gate.sh RENDER_DIR FILM_SO_FAR.mp4`** runs D1-D23 (lino-doc-check, then doc-picture-check on the real frames against the whole film so far) and stops on any FAIL. No reviewer or Sam sees a cut that has not passed it; every hand-off pastes its output. Every FAIL is replaced with a new picture, move or idea; every WARN is answered.
6. **An independent reviewer** (a fresh agent with the checklist: bodies and hands, contact, objects read, overlaps, colour rule, consistency, text; and since 10 Dec 2026: "does anything sit idle?", "is the camera doing the same thing again?") reviews the stills before Sam; every defect it lists is fixed or answered before the sheet goes out.

## Sketch, don't render (Sam, 8 Dec 2026: "we don't need to nail down the details of the objects. A rough sketch or outline can also be good as long as it doesn't look too different.")
- Props (candle, pot, shelf, jar, plant, book) may be a rough cut outline with a few interior cuts: the gesture of the object, not its detail. Detail is spent only on what the story is about (the flower, Dalton's face, the page that is read).
- "Not too different" is the test: a sketched prop uses the same key ink, the same line weight band and the same paper as the frame's figures, so it reads as cut on the same block. A prop more detailed than the figure beside it is the error, not one that is rougher.
- So: when a period plate or photo of an object is hard to cut cleanly, cut a simple outline instead of fighting the mask; never mix a photo-detailed prop with sketched ones in one frame.

## Documentary: picture (8 Dec 2026, test of 0:00-2:15; Sam: "turn this into something like a documentary"; "Paintings should stay in their colors"; "i can't shoot any stuff myself")
- **This supersedes** H3 (pictures framed on a wall: archive now fills the frame or lies on the archive black), H4 (mats: only reconstructions are prints on paper), v4.3 A's painting muting (paintings keep their colours) and v4.3 D (the seven shot types replace the four). H1, H2, H5-H9 and the sketch rule still hold inside reconstructions.
- **Real material first** (about 70-80% of screen time): period paintings and prints in their own colours (never desaturated), real documents, real objects, period maps. Inserts we cannot film come from free stock footage or the archive, never from Sam.
- **Seven shot types, every shot one of them:** place, document, portrait/painting, object, reconstruction, diagram, quote card (+ chapter card). Builder: `episodes_src/WCL-FILM/gate2/doc_test.py` (stills), `doc_motion.py` (motion).
- **Our linocut-riso prints only for what no picture shows**, labelled RECONSTRUCTION. Drums: black key, fluorescent pink, aqua, yellow; overprint, 2-3 px misregistration, grain. Pink and aqua appear nowhere else.
- **A reconstruction is one full, lit print built from a real period plate** (its engraved line is the key drum), framed close, with night or day as a field of ink; never an icon floating on empty paper (Sam, 8 Dec: the ring and the clip-art candle "look weak").
- **One finish over everything:** light animated film grain and a soft vignette.

## Documentary: camera and text (checked by `library/scripts/lino-doc-check.py` on the builder's *_meta.json)
- D1 every shot has one of the shot types. D2 shots hold 2.4-9 s (a short cutaway on a short line is fine) (cards by reading time, up to 12 s); cuts fall on the narrator's phrase breaks; hard cuts, dissolves only for time passing, match cuts between related material.
- D3 a **source label** top-right on every shot for its whole length (mono caps on a quiet dark tab): what it is and its date, or PERIOD SCENE, or RECONSTRUCTION.
- D4 any other text is fully visible for at least max(3 s, words/3 + 1 s); a name or place lower third max(2 s, words/3 + 0.8 s).
- D5 lower thirds (place + date; a person's name on first appearance) start >= 0.4 s after the cut and end >= 0.3 s before it.
- D6 all text inside the 5% safe area. D7 text only fades (8 frames) or is printed into a reconstruction; no slides, bounces or typewriters.
- D8 never two of: lower third, quote card, chapter card, pull quote, big number at once.
- D9 one camera move per shot (push, pull, drift, reveal or locked); scale change <= 10%, shift <= 15% of the frame, never a rotation; aim for >= 20% locked shots across the film.
- Quoted words: a highlighter wipes on the real page as the narrator reads them; a pull quote in serif italic only when the old type is hard to read.
- Narration is not burned in: it goes in the YouTube captions file. Fonts: Fraunces and IBM Plex Mono only.

## Documentary: the 8 Dec improvement pass (Sam: "Let's go with working on points 1 to 8")
- **D10-D12 rhythm (checked):** no more than two documents in a row; two shots of one type in a row change scale (wide / medium / close); **documents at most 20% of shots and of screen time, and one page shown once per sequence** (Sam, 8 Dec: "we are using pages of books for frames a little too much"). A page earns its place only when its exact words are the point; otherwise the same idea goes to an object, a painting, a reconstruction or a quote card (his own words set as type, with "JOHN DALTON · 1798").
- **Archive grade (`doc_test.grade`):** every archive picture is levelled to one black point (16), one white point (240) and one paper white (242, 234, 216); colours stay the picture's own.
- **Reconstruction templates:** OBJECT IN THE DARK (window, jar, candle), COMPARE (split flower; day/candle), CARDS (the suspects), SWATCH (olo). Each is the night field with the subject left as lit paper; build new ones from these, not from scratch.
- **Through-line:** the Bowen 1760 map is the film's map (`MAPSHOT`): each move of Dalton's pushes in and rings the place in the highlighter's yellow; earlier rings stay. A map may travel (zoom up to 1.8x, D9 exception).
- **Motion:** a push settles on its stressed word (`land`); the highlighter wipes on as the words are read; match cut where two shots share a shape (the 1803 eye's pupil becomes the window); one layered parallax at most a sequence on a hero engraving; light moves only inside reconstructions (candle flicker).
- **Sound:** Sam's narration; period room tone far under; foley only on a picture's arrival, in the first pause after the cut (paper for documents and maps, glass for the eye, the candle for candlelight); MUS-020 in the pocket; one drop at the turn ("Tonight, by the candle..."); music alone for 3 s after the last word; -16 LUFS, TP -1.5.
- **D13 (Sam, 8 Dec: "tell the viewers that the jar contains Dalton's eyes otherwise they will never know what they are looking at"):** every reconstruction prints a caption naming what it shows, cut out of the ink field, inside the safe area. Checked.
- **Cards (Sam, 8 Dec: the rules' "timing and transition just feels off"):** a card's two short rules belong to its words: they arrive and leave together with the text on the bare ground; never rules first, never a second set of rules from a blank card crossfading under the real one.
- Padding a plate for a camera move uses reflect, never edge (edge smeared the night field into vertical stripes); figure letters and labels of a period plate (Fig. 4, A, B) are cropped out before it becomes a reconstruction.

## Documentary v3 (8 Dec 2026, Sam: "Sure go ahead with all these": footage, depth, AI reconstructions)
- **Real footage, free only:** Mixkit clips whose page carries the **Stock Video Free License** (commercial and monetised YouTube allowed, no attribution); never one marked "Mixkit Restricted License" (personal use only). The licence string is read from the clip page's schema data and kept with the clip. Footage shows what is timeless or today (a candle flame, rain on water, geraniums today, a lab today, an eye); never passed off as 1792. Source label "FOOTAGE" (or "FOOTAGE · ... TODAY"). Vertical clips are cropped to 16:9 around the subject. One gentle grade (saturation 0.82, warm) so footage sits with the archive. About one shot in six.
- **Depth parallax:** hero plates (engravings, paintings, AI scenes) get a depth map from Depth Anything V2 small (ONNX, CPU) and a 2.5D slide: near things move up to ~1.6x the far ones, one slide or push per shot. Never on documents, cards or diagrams.
- **AI reconstructions (Recraft v4.1, Sam's account):** only for scenes no archive shows (the surgeon at the window, Dalton and the geranium, Dalton asking his friends); always a period steel-engraving look in black and white; always labelled **"AI RECONSTRUCTION"** top-right and captioned on their own paper; never a portrait standing in for a real likeness of a named person shown close; never mistaken for a real archive print. Credited in the description ("AI reconstructions made with Recraft"). Free plan: 30 credits; v4.1 raster = 2 credits an image.

## AI images: last resort, printed as riso (Sam, 8 Dec 2026)
- "AI images will always be the last resort." Order of preference for any shot: real archive (scans, engravings, paintings, documents) > free footage (Mixkit Free licence) > our own sketched or built reconstruction (templates, depth parallax) > AI image. An AI image is used only when none of the first three can show the beat, and the reason is written in ai/CREDITS.md.
- Every AI image is printed through the riso drums (key from luminance, misregistered, grain), never shown as a clean "engraving": it must not pass for a real archive print. Pink and yellow go only on the story's subjects (flower, candle); the rest stays black key on paper.
- It keeps its "AI RECONSTRUCTION" tab and its D13 caption. At most 3 AI shots per 2-minute sequence.

## Animated diagrams for the science (Sam, 8 Dec 2026: "Bring in these improvements", point 3)
- A science beat that names parts or a process is an **animated diagram**, not a row of still cards. Pattern: `doc_test.R_path` (the path of colour): everything is lit paper cut out of the night ink; light travels as drawn rays (yellow from the candle, then the flower's pink); each part prints in on the word that names it, numbered in spoken order, with a mono label under it.
- Sketch rule applies: parts are rough cut outlines (the eye is a circle, cornea, lens and nerve), detail only on the story's subject (the period flower). Never reveal an answer early: unknown parts stay "?" until the film reaches them.
- Labels sit on one line below the subjects, at least 280 px apart, inside the safe area; checked by D6 and D13 like any reconstruction.

## Detail inserts and the chapter print run (Sam, 8 Dec 2026, points 6 and 7)
- **D2b detail inserts:** right after a wide or medium shot of a picture, a 1.2-3 s close-up of the same picture (a face, the hats, the eyepiece) on the word it shows. Marked `scale: "detail"`, `detail_of` the parent's `src_file`; the checker fails an insert that does not follow its own picture. About one per 30-40 s; never on documents or cards.
- **The chapter card is a print run** (`doc_test.CHAPTER_PRINT`): cream paper; the drums print in one at a time, the sheet sliding the last few px into register: aqua numeral, then the chapter's subject (its own period plate) in pink + key, then the black key with the type (CHAPTER ONE, the title in two serif lines, place · date). Each pass has a paper sound (paper_handle, paper_sheet x2, -14 dB). Every chapter uses it, changing only the number, the subject and the words; the title is readable for at least 4 s.

## Perception reconstructions on real pictures (9 Dec 2026, the first 5 minutes)
- What Dalton *reports seeing* is shown on the real thing, never redrawn: the real photo or plate on the archive ground, then recoloured to his report (`doc_test.seen_as`: the object's own light and shade carried in one colour, DRAB or CHERRY). Used for the stockings, the laurel leaf and the sealing wax.
- Optics are simulated as optics: blue glass is a real multiply (`BLUE_GLASS` = 0.30, 0.30, 1.0) slid over the 1812 cherries plate (`R_blueglass`), never a tint painted on.
- These are reconstructions: RECONSTRUCTION tab plus a caption on a paper tab. A changing caption is never crossfaded (the two tabs double up); keep one caption and fade in one extra line of serif words.
- Diagrams (8-in-100 grid, colour names, the prism's band, the eye's fluids) stay riso prints, from the four drums only: red = pink + yellow, green = aqua + yellow, blue = aqua + a little pink.
- The through-line map continues on Kitchin's 1794 map: the route draws in a deeper saffron (the pale highlighter vanishes on yellowed paper), earlier rings stay, and the new place is ringed on its word.
- Long builds resume: `SKIP_UNTIL=<t>` skips shots already rendered, and `ONLY=i,j` re-renders only those shots (doc_cut5.py).

## v6 devices (Sam, 9 Dec 2026: "Let's do 1,3,4,5,6,7,8, and 10")
- **Dalton vision** (`doc_test.dalton_vision`, `dv_wipe`): the deuteranopia simulation (Machado, Oliveira & Fernandes 2009, severity 1.0, linear RGB), because Dalton's DNA showed he was a deuteranope (Hunt et al., Science 1995). A cream line wipes left to right over ~1.1 s; behind it the world as he saw it; a tab "DALTON VISION · A SIMULATION" rides on the line and stays. A soft air swoosh under each wipe. Never on a picture whose simulated colour would contradict what the narration reports he saw (the salmon geranium goes cream, but he said his pink one looked sky blue: no wipe there). About one every 30-40 s, on real pictures and footage only, never on our reconstructions.
- **Animated engravings**: a part of a real plate bends or breathes, never performs. `anim_bend` (a soft rotation that fades to nothing at a fixed line: a wrist bends, the sleeve stays; no holes, no seams), `anim_beam` (light shimmers, dust drifts), `candle_flicker` (two slow waves, never a strobe). At most one per minute.
- **Sound world** (`doc_amb6.py`): each place has its own quiet atmosphere (Mixkit Sound Effects Free License), levelled to one reference, faded in and out at the cuts, and 5 dB lower while Sam speaks; one-off sounds (horse, pen, glass) sit in the pauses.
- **Music silences**: short drops of the bed (<= 0.8 s) in the pause before a reveal, besides the act's main turn.
- **Pace**: story sections aim at about 3.5 s a shot with detail inserts (D2b) on their words; explanations and diagrams may hold longer.
- **Moving words** (`QUOTE_WORDS`): a card's words arrive one by one as Sam says them (anim "words"); the rules come with the first word, the attribution after the last. Words quoted from period sources (Dalton, Henry) are set in IM Fell English italic (OFL; the third and last type voice); our own words stay in Fraunces.
- **Camera**: tilts (vertical only, within the 15% shift), lights-up reveals from black, and match cuts where a shape carries across the cut (the eye engraving's eyeball lands exactly on the diagram's eye: same centre and size at the cut).
- **Review**: every cut gets the independent reviewer (a fresh agent that has seen nothing of the build) before Sam sees it; findings are fixed or answered.

## v6 review rules (9 Dec 2026, from the independent reviewer's findings, fixed before Sam saw v6)
- **The source tab never sits on type.** Document and object shots of pages get a dark top band (`TOPDARK`, about 38% at the tab); a title page is shown small enough that its title sits below the tab (Lonsdale: line_w 430).
- **A page shows the answer only when the narration gives it.** `doc_shot(..., isolate=True)` blurs and dims everything but the highlighted line (Henry p25 at 0:10 had told the ending).
- **Highlights wipe line by line in reading order** (doc_shot groups the highlighted rows into lines).
- **Every picture matches its words and place.** No modern footage with legible text (a 2020 love letter played under "careful work"); no footage from another continent for a European point (Tokyo -> London 4263); a stand-in print is labelled as one ("A LECTURE OF THE PERIOD · SURREY INSTITUTION, LONDON, 1809"), never given another place's lower third; a family portrait must fit the people (no aristocratic Zoffany for Quakers).
- **The story's flower keeps its colour in every picture,** AI plates included (candle-yellow is kept off the pink flower box in `ai_riso`).
- **Captions say what is on screen now:** a caption that changes meaning switches when the picture does (eye: "THE CLEAR JELLY" -> "HIS GUESS: THE JELLY IS TINTED BLUE"; stockings: cherry red -> as John saw them); labels fade in with what they label.
- **Cut-outs are whole:** no flat crop edges, stems or shards (flower_cov rounds the cropped petal and drops the stem); a leaf that is not the named species is captioned generically ("A GREEN LEAF").
- **Lower thirds sit on a soft dark scrim.** Plate numbers and margins are cleaned or cropped out (pelargonium _nonum copy; tighter crops on the shop and Newton plates).
- **Science pictures are right:** a prism band ends in violet, not magenta; a blue glass passes little green (0.30) as well as little red.
- **No black waits:** a card's words start within about 0.3 s of the cut (CUT[31] moved to 136.1; Jonathan gets his own flower on his name).
- **Speed:** riso grain is made once per seed and layer (`_grain`), so per-frame riso shots render about 10x faster with the same look.

## v7: closer to the documentary channels (Sam, 9 Dec 2026: "Do 4,5,6,8 and 9 too in addition to the above")
- **Held builds** (channels hold one ground 10-35 s and add a thing every 2-5 s): a shot marked `build` (its build times) may run to 35 s if no gap between builds passes 5.5 s (checker D2c). First: the stockings (34-37 as one shot): John's view, the wipe back to red on "opens", the 1812 cherry on "cherry", the sons' view again, then the pair split down the middle.
- **Recolouring keeps the object's own texture** (`dyed`: its knit and folds carried in the dye); what Dalton saw is shown with the Dalton-vision simulation, never a hand-picked colour.
- **Name a device once.** A riso print's RECONSTRUCTION tab shows on its first use per chapter, then only its printed caption (`tab_once`, checker D3 allowance); photo composites keep their tab (`keep_tab`); AI RECONSTRUCTION always. The Dalton-vision tab stays only on its first, full use (the stockings); later it rides the wipe line.
- **Specific pictures over generic footage:** the 2025 experiment's own figure (Fong et al., Sci. Adv., CC BY) for the stock lab; his own 1791 weather table for rain; Manchester's King Street in 1823 (Ralston, a founder's house) for the London lecture print. Kept as generic on purpose: the eye (0:49), the candle, geraniums today, a London street.
- **Maps carry more:** a portrait chip (Dalton, 1814) pinned to each of his places with a year stamp, small place chips as the route passes (`_pin`, `_chip`).
- **The suspects board returns** at each step of the argument, the suspect in question ringed and tagged (4:06: "DALTON'S SUSPECT, 1794", the fluid).
- **A burst** (type `burst`, 0.6-2 s, ~8 cuts at ~0.14 s) at most once per few minutes, on a line about many things ("one by one": Werner's four plates).
- **Source, then rebuild:** a page is shown, then its words rebuilt clean on the same ground in one held shot (p31 -> the prism band).
- **Finish:** stills arrive over 8 frames (34 px rise, 3.5% settle, out of a soft blur), never detail inserts, reveals or footage; photographic frames get a lens-soft far corner (overlays laid on after it). No arrival sound (Sam's "fewer effects").
- **`cam` never crops past a picture's edge** (the v6 black strips on the stockings close-ups).
- **Music cue timeline** (`doc_cues.py`): one cue per section entering on its turn line, music alone and +3 dB under the chapter card; Sam's Suno files CUE-A..H replace their stand-ins automatically.
- **Riso prints move on twos** (a new drawing every other frame); archive, photo composites, AI plates and camera moves stay smooth.
- **Sound when things land, inside held builds only** (cherry, map chips, the board's ring), about 3-5 a minute, within the "fewer effects" rule.
- **Evidence as an object:** title pages and figures sit as sheets on the dark ground with a shadow; pages read closely stay full frame.
- **Cobalt pencil marks** (Sam, 9 Dec 2026: "Pick b"): every page mark is a hand-pulled cobalt underline along each highlighted line's own baseline, drawn as the words are said; map routes and rings are cobalt too (`T.COBALT`). No yellow marker anywhere.
- **Music:** Sam's own E02 Suno beds, one per section (doc_cues.py); new Suno only where the library runs thin (12 downloads a month; suites built with Extend, one download per chapter).
- **Cut-out edges are checked by machine** (`cutout-edge-check.py`, Sam 9 Dec: the geranium's ragged edge "should have been picked up earlier"): every cut-out passes before it enters a frame; a fix goes into the cut-out's maker, so every shot that uses it changes at once.
- **Riso misregistration stays inside the shape** (Sam, 9 Dec: "colour spilling outside the border"): colour drums are clipped to their own footprint and fill it, so a subject outline never shows spill or a paper sliver; the key drum keeps its offset.

## Long-documentary pacing (Sam, 9 Dec 2026: "A, B, D now (Recommended)", after `styles/LONGDOC_STUDY_2026-12-09.md`)
Measured on LEMMiNO *Bygone Visions*, Fern *McDonald's Darkest Secret*, Johnny Harris *The Dark Truth of the Panama Canal* and our v7.1; checked by `lino-doc-check.py` per chapter meta.
- **D14 held builds in the science chapters (A).** LEMMiNO spends 83-85% of measured time in shots of 10 s+ (built on one ground), Johnny Harris 11-38%, Fern 0-21%, our first 5 minutes 13%. Chapters 2-9 (`"science": true`) put 25-40% of their time in held builds of 10-35 s (D2c still asks for a new thing at least every 5.5 s); story passages stay at about 3.5 s a shot. WARN outside the band.
- **D15 a through-line returns every 3-6 minutes (B).** Fern's evidence object returns every 3-6 min and his diagram board 12 times; Johnny Harris's map 6 times, growing each time. One of our three through-lines (the map, the suspects board, Dalton's eye jar; shot field `"returns"`) comes back at least every 6 min of film, each time with one new piece (`"adds"`). FAIL on a gap over 360 s (`"returns_carry"` carries the time since the last return into the next chapter); WARN on a return that adds nothing.
- **D16 one pace across the film (D).** All three keep their change rate flat for 30-40 minutes. Story shots (not builds, bursts, detail inserts or cards) average 3-5 s in every chapter (ours: 3.7 s in the opening, 4.7 s after it), WARN outside; FAIL when a chapter's average is more than 1.5x chapter 1's (`"ref_mean_shot"`).
- Not adopted for now: C (one diagram ground at 10-20%), E (the ending ties back to the first picture: revisit at chapter 9).

## Colour-science demonstrations (Sam, 9 Dec 2026: "Yes", to A and C of `styles/COLOUR_SCIENCE_VISUALS_STUDY_2026-12-09.md`)
Both are built only from what the film already prints (the riso diagram on cream, the cone inks, the night ink and cream grounds), so they add understanding without adding a look.
- **D17 the probe (A), chapter 05_three.** Captain Disillusion draws the three cone curves one at a time, then a probe reads them into one colour dot (*CD / Color* 1:11-1:21). Ours: one riso diagram on cream, the L, M, S curves in the cone inks (lettered), each printing on the word that names it; then a probe line slides along the wavelength axis, marks where it crosses each curve, and prints the mixed colour as one dot. Shot `demo: "probe"`, type diagram, a held build of 15-30 s (D2c), printed caption (D13); at most 1 a chapter.
- **D18 the surround test (C), chapter 07b_land_dress.** Technology Connections holds one square while only its surround changes (*Brown; color is weird* 8:01-9:09, about 70 s). Ours: one patch on the night ink, then only the surround changes to cream paper; the caption says the patch has not changed. Shot `demo: "surround"`, 20-40 s, `patch_box` and `patch_rgb` in the meta, a caption; at most 1 a chapter. `patch-hold-check.py` must PASS on the render and on the encode that goes to YouTube (every frame's patch within 2 levels of `patch_rgb`, no grain or gradient on it: grain, vignette and the soft corner stay off the patch). The caption's wording goes through the fact-check gate.
- **Not adopted:** B (two lights on a card: overlapping ink darkens where light brightens, so the riso look would show the wrong physics), E (eyepiece mask: a one-off look). D (real light, then its spectrum) stays in reserve for one use where a chapter's words are about a real light, since the prism band already exists.

## New pictures, never dull (Sam, 9 Dec 2026: "don't use dull pictures and don't repeat frames. Always bring new things and new ideas to show something. I hope you make proper rules around this.")
Checked by `library/scripts/doc-picture-check.py META.json FRAMES_DIR --film <the film so far>.mp4` on every chapter, after `lino-doc-check.py`, before any reviewer or Sam sees it. Each shot is judged on its settled frame (85% in).
- **D19 No repeated frame.** A shot must look different from every earlier shot of the chapter and from every second of the film already made. "The same" = 96x54 L* thumbnails correlate at 0.88+ with a mean difference under 5 L* (calibrated on chapters 2-3: the opening's jar, board, window and eye prints read 0.88-1.00 / 0.8-4.7; two different pages or dark diagrams read 0.92 or less with 5.4+). The one exception is a through-line return (map, suspects board, jar) whose new piece changes 2.5%+ of the picture: a cleared suspect fades back, the last two are ringed, the jar gets its museum label. A callback to an earlier picture is a new crop or a new framing (the surgeon's face, then his hand; the window print seen through an eye-cup), never the old frame. A detail insert is not judged against its own wide shot; chapter cards share one template by design.
- **D20 Never dull.** The colour-range measure (FLAT / ONE-TONE / NO-ACCENT, colour-range-check.py, calibrated on the vivid channels): at most 15% of a chapter's made frames (reconstructions, diagrams). Diagrams are solid sheets of colour (filled fans, thick bands, filled slots, a glow), not thin lines on the night ink. A dull real picture is a WARN: first look for a richer real one (the Hollos/Exstrom rainbow over a pale one, a colour lithograph over a grey engraving, a colour micrograph over a black-and-white photo); a period engraving or page that is the source itself may stay.
- **D21 Few text cards.** Plain text cards are at most 15% of a chapter's time and at least 20 s apart, and carry words the picture can't (a source's own words, or the film's one key line). Otherwise the words go onto the picture: Ransome's words printed under his watch-glasses, the museum's label on the jar.
- **Every shot brings something new:** a new picture, a new crop, or a new idea drawn for this line (chapters 2-3 added: the push into a glowing eye, the blue jelly stopping the red rays, the three watch-glasses, the crowd where a handful know, the museum label). Planning a shot starts with "what has the viewer not seen yet?"

## Motion: never idle, never the same move (Sam, 10 Dec 2026: "the objects on some frames just sit idle which looks weird"; "showing something on screen and then zooming in more on that ... reduce that and have some different types of effects"; "How will you make sure that this doesn't get repeated?")
Measured on chapters 2-3 v1: 48% of the time nothing visibly moved for 0.5 s or more (held diagram builds still for up to 9.5 s; a slow 4-5% push is too gentle to register), and 66% of picture shots were push-ins or zoom-in inserts (31 pushes + 8 details of 59). The channels' still share is 22-43% (MOTION_TRANSITIONS_SIX_CHANNELS).
- **D22 never idle** (`doc-picture-check.py`, on the real frames): no picture shot with more than 2.5 s in which nothing moves (cards 4 s); a chapter idle at most 35% of its time.
- **D23 move variety** (`lino-doc-check.py`): push-ins + detail inserts at most 30% of a chapter's picture shots; never two in a row; detail inserts at most 1 a minute; at least 4 kinds of move a chapter.
- **The move kit** (`doc_ch23.py`, one helper each): `panc` (pan or tilt across a picture; `tall()` makes a tall plate for a tilt down a page or a print), `pull_` (start close, pull back to reveal the whole), `rack` (the plane of focus travels through the depth map), `slide` (things arrive and settle while the camera rests), `doc_shot(mode="pan"|"pull")` (the camera reads along the underlined line, or pulls back from it). A map may still fly in.
- **Things move while the camera rests** (`doc_life.py`): light pulses travel along every ray a diagram has drawn; dust turns in a beam; a glint sweeps across glass and metal; a held object sways in the hand; a crowd files past. Drawn in the film's own light (cream, the riso drums), never a new look.
- D16 (story pace) no longer counts shots whose camera travels (pan, tilt, pull, rack): like builds, they are paced by their motion and checked by D22.

## Three print styles beside the linocut (Sam, 10 Dec 2026: "apply new art style of cyanotype, cut paper collage and hand colouring")
Each style treats material the film already uses, on the same paper, grain and type. The style follows the story's world, never decoration. The code is in `gate2/doc_style.py`.
- **Cyanotype = Newton's optics.** Use it for the chapter-2 optics diagrams, Newton's plates, and Dalton's idea "in Newton's terms" (D19).
  - The ground is Prussian blue, and lit lines are left as white paper.
  - The story colours (spectrum, flower pink, sunlight) overprint in their own colour.
  - The picture sits inset inside a coated sheet with a brushed edge.
  - A printed plate prints as a negative (`negative=True`): white lines on blue.
  - Tags and captions sit on top in the film's mono.
- **Cut-paper collage = people and places.** Use it for Newton's words (D07), the funeral (D38), and where the fragments went (D41).
  - Real archive pieces are cut with a paper margin, one torn edge and a real drop shadow.
  - They arrive one by one on the spoken word (each arrival is a build, D2c) and keep drifting.
  - At most one collage every 60 s.
  - A collage may hold a cyanotype or a hand-coloured piece.
- **Hand colouring = engraved portraits.** It is on Dalton's profile (D27), Brewster (D35), and Newton in the D07 collage.
  - Period watercolour washes are laid by hand-drawn regions: skin, coat, sky.
  - The wash pools at its edges, and the engraved line stays on top.
  - Never wash a whole frame as a filter. Paintings keep their own colours.
- **Untouched:** the suspects board, the chapter cards and the opening's linocut prints stay in the film's own riso style. They are the through-line.

## No light sweeps (Sam, 10 Dec 2026: "I don't like where you are doing that diagonal flashing of light on the images. It doesn't look good. Don't do it going forward.")
- `doc_life.glint` is retired. It is never used on any picture, diagram or object. Motion comes from moves, drifts, sways, dust, travelling light along drawn rays, and things arriving.
- Checked: `doc-gate.sh` fails (D24) when any WCL-FILM builder still calls `glint(`.

## Attention without asking for it (Sam, 10 Dec 2026: "the attention should come without them even realising that they are paying attention"; no quizzes, nothing cheap)
1. **Picture first.** A strange or new picture arrives 0.5-1.5 s before the words that explain it (the jar at 0:31). Planned per shot in the shot list (`"lead"`).
2. **Open questions with a payoff.** Every chapter opens at least one question the picture raises and pays it off later in the film. Each open question is written in the chapter's plan with the time it is paid off. No chapter ends with every question closed.
3. **The viewer's own eyes as evidence.** About once a chapter there is a demonstration that works on the viewer while they watch (the surround test, an afterimage, a colour that changes with its surround). There is no instruction to do anything.
4. **Eye trace across cuts.** The next shot's point of interest lands within about 15% of the frame of where the last one's was, or a shape carries across the cut (match cut).
5. **Sound pulls forward.** At least one J-cut a minute: the next scene's sound starts 0.5-1.5 s before its picture. Add a short silence (at least 0.4 s, music dipped) before each reveal.
6. **Rhythm changes.** Story runs (about 3.5 s a shot) alternate with held builds (10-35 s); no more than 90 s at one pace (D14, D16).
7. **Specific human things before general claims.** An object, a document or a person's own words carries each claim (watch-glasses, the mourning card, his words cut from the page).
8. **Devices that grow.** Each return of a through-line adds one new thing (D15).
9. **Juxtaposition with an argument.** Two pictures side by side or across a cut differ in exactly the one thing the narrator says.
