# Style guide: Where Colour Lives (LOK-009 Warm Graphite)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

> **Order of authority (3 Dec 2026):** `CHANNEL_GRAMMAR.md` (the six channels, measured) comes first; where a line below disagrees with it, the grammar wins and the line is marked SUPERSEDED with its reason. History is kept, not deleted.
>
> **Superseded (Sam, 3 Dec 2026, motion study: "Follow the channels"):** any line here asking for a designed or sounded transition at every scene change, or for scenes to lead into each other instead of hard cuts. Joins follow CHANNEL_GRAMMAR.md "Joins and motion": hard cuts by default, slow dissolves to change worlds, designed transitions only at act turns.

> **Superseded in part (Sam, 3 Dec 2026, dull act 2 frames):** wherever this guide says to dim, soften, pale or tint a page, art plate or ground (lit phrase on a page dimmed ~40%, softened art 0.45-0.55, dim states in the warm family, theme tint over grounds), the result must still pass SIX_CHANNEL_PLAYBOOK point 9 and colour-range-check.py: real darks, clean brights, one saturated accent, no one-colour frame. The theme's cream tint never greys out an accent. When the two conflict, point 9 wins.


The Designer's reference (rules/DESIGNER.md). Seeded 24 Nov 2026 from the theme file, the standing decisions on the
board and the locked acts 1-2 and act 3 v5. Each later line carries its date and who settled it.

## Grounds
- Default: warm graphite `#2F2D2C` with the soft corner light; at most 40% of an act on graphite (ground rule, 23 Nov). **[SUPERSEDED 3 Dec 2026: a theme canvas is a flat colour field; the channels put a colour field behind 4% of frames (band 0-19%, one shot at a time) and there is no default ground: each shot type has its own grounds. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
- Documents lie on the paper desk (LOK-027, light or dark desk); places on lit period maps (MAP-011); a person or the
  person a line points to as a blur ground (LOK-028), dark and soft, never sharp enough to compete with what is on it. **[SUPERSEDED 3 Dec 2026: documents: the page fills the frame (49%) or lies on a sheet/desk (24%); places: their own footage or photo (100%); a map for map shots; a person: own footage or photo, a blur copy only as Search Party's archival card (attested once). See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
- No ground three shots running; four or more grounds an act. *(kept; the act's ground changes are also measured against the channels' 1.4-7.6 a minute by ground-mix-check.py)* *(Amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): "no ground three shots running" is superseded by CHANNEL_GRAMMAR "Joins and motion" rule 2, which holds one ground 10-25 s across shots and changes it by builds; ground-check.mjs prints it as a note only. Four or more grounds an act stands.)*

## Real pictures (always real first; never a photo alone on screen)
- Pages and scans: on the desk with a shadow, a highlight in accentSoft on the words being read, the source tag below.
- Objects and people from photos: cut-out stickers (white edge 6 px, soft shadow, 2-3 degree tilt) or, for a modern
  stand-in, a newspaper halftone cutting on newsprint (24 Nov, Sam: "a newpaper cutting or a picture cut"), tagged
  PHOTO TODAY with the photographer.
- Period portraits keep their engraving texture; never colourised, flipped or retouched.
- **Drawn diagrams only where a drawing explains what a picture cannot** (a cross-section, light paths, a tint filling
  the eye); a plain line drawing of something a real picture can show is replaced by the picture (24 Nov, Sam on the
  simple eye: "It's not looking good and i would like to drop it").

## Type
- Quotes and titles: Fraunces (serif), italic for quoted words; chapter titles at the slate size.
- Tags, sources and datelines: JetBrains Mono caps, letter-spaced, on the dark chip, 20-24 px at 1080p.
- **No credits on screen** (Sam, 25 Nov 2026: "Can we remove the onscreen credits from the videos? We will put them in the description."; "Credits only", all acts): no photographer, uploader, archive, museum, library or licence names (CC BY, Unsplash, Wellcome, NASA, Rijksmuseum ...) on screen; every one goes in the description's credits (Sources_&_Rights). What stays: what the viewer is looking at and when: book/page and map source tags (JOHN DALTON · 1798 · P. 29, KITCHIN · 1794), a likeness's maker (AFTER ENOCH SEEMAN), and the honesty tags TODAY, PHOTO TODAY, ILLUSTRATION, SIMULATION, RECOLOURED.
- Keyword chips (TXT-024): Fraunces bold on paper chips, the one key word on the accent chip, 64 px; only spoken words.
- Running head top right (`3 · THE TALK`) on diagram and text shots only.

## Colour
- Accent: the theme's one accent (LOK-033 Studio Cream: tomato `#FF4F2E`; LOK-009 graphite acts: teal `#00E0BE`) on one
  focal thing: a highlight, the key chip, a lit outline; about 10% of the frame at most.
- Data colours (reported, imagined or simulated colours) are their own hex, never the accent.
- Text 4.5:1 or better on what is behind it.

## Colour harmony (Sam, 26 Nov 2026: "colors on our videos should not feel too much"; background option A)
Every frame is built from a small palette that belongs together:
1. **60 / 30 / 10.** About 60% ground (cream or graphite), 30% neutrals (ink, paper, greyscale scans), at most 10% colour. **[SUPERSEDED 3 Dec 2026: the channels' grounds are pictures (66%), not cream or graphite; colour is measured as a strong accent in 25-68% of frames and a full light-to-dark range (CHANNEL_GRAMMAR "Colour, measured"). See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
2. **One accent per act.** The theme's accent is the only invented colour. No second highlight colour, ever.
3. **Story colours only when they are the story.** A data colour (the geranium's pink, Dalton's sky-blue, a swatch)
   appears when the line is about it, at most two story colours on a frame; anything else on screen goes neutral.
4. **Colour fields are one family.** Moving background colour fields (OpticalStack blobs) are shades of one warm
   family around the accent (LOK-033: `#FF9A7A #FFC9A8 #F2B48C #FFD9C2`), or a tint of the shot's story colour; never
   unrelated hues side by side. **[SUPERSEDED 3 Dec 2026: "one warm family" made frames one colour from edge to edge; the channels' colour fields are saturated house colours with a grid (PolyMatter red, Search Party black panel) and appear behind data only. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
5. **The accent never fights a story colour.** No accent chip or highlight sitting on, or right beside, a photo or swatch
   whose own colour clashes with it (tomato on a pink petal): that chip goes paper/ink. A chip that names a story
   colour may take that colour instead of the accent.
6. **Footage and photos are graded part-way to the palette** (warmth, slightly lower saturation) unless their colour is
   the evidence (the geranium, the screen's sub-pixels, a spectrum). **[SUPERSEDED 3 Dec 2026: the channels leave archive in its own colour and grade modern footage lightly and naturally (POLYMATTER_SEARCHPARTY study 2); look lift B already replaced the desaturation. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
7. **Checked:** `scripts/harmony-check.py CLIP ACT.json` at Gate 3 (and on the look-sheet frames at Gate 2): at most 3
   colour families on a frame (4 on a shot whose subject is colour itself), loud (very saturated) area at most 25%.
   It reports; the Designer reads it, and a frame over the limit needs a reason in the review or a fix.

## Motion and finish
- Calm motion: slow drift on held frames, eased moves, no overshoot except sticker pops; designed transitions between
  scenes (push, slide, band, match, morph, cut on action), hard cuts inside a scene. **[SUPERSEDED 3 Dec 2026 (marked (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md)): joins follow CHANNEL_GRAMMAR "Joins and motion": hard cuts by default, slow dissolves to change worlds, designed transitions only at act turns.]**
- Cinematic finish on every act (LOK-030): light grain, warm grade, soft vignette. *(amended 3 Dec 2026: the finish is LiftFinish, look lift A below; "warm grade" never greys an accent or tints a whole frame one colour; TODAY footage and archival scans get nothing added)*
- Drawn spectra and light patches are smooth gradients with feathered edges and fading ends, never stepped bands (PerspectiveGrid fan `smooth`; Designer, act 4, 25 Nov 2026).
- Props in a drawn room (boards, screens, tables) are shaded objects with texture, thickness and a contact shadow, never flat panel rectangles; name and credit tags are dark chips, also on the rail (TimelineRail `labelTone: "chip"`; Designer, act 4, 25 Nov 2026).
- Strike-throughs on keyword chips should be ink, keeping the accent for the one replacement chip (Designer SHOULD, act 4; not yet built).
- Spectrum rows and divisions sit straight on the ground, no black backing; a dimmed division is the same gradient at lower opacity, never a dark box over it (Designer, act 5, 25 Nov 2026).

## Art styles per video (Sam, 29 Nov 2026)
"Do not put per act limit. Use the art styles where they can be used and are good for the story but do not mix too many different art styles in a particular video."
- No per-act cap on any art plate or painting; each keeps its per-episode limit and best use in register K.
- Each video picks its art set once (at Gate 0 or its first rework): at most 4-5 styles. WCL-E01: screenprint (VIS-063), abstract brush (VIS-064), period paintings, linocut (VIS-068), plus the riso already locked in act 4 (VIS-066). Other plates stay out of this video.
- Place art only where it serves the line; never two print-style plates in a row; never behind evidence, quotes, maps or numbers.

## No tag naming the art style (Sam, 30 Nov 2026)
"We don't need to give information box about the illustration type in the bottom of the frame. Like we don't have to say that an illustration is a Linocut." Art plates (screenprint, abstract brush, linocut, riso, paper-cut, Swiss poster, botanical, cyanotype) carry no tag that names their style. Tags that say what a picture shows or where it comes from stay: ILLUSTRATION on a drawing that stands for a real thing or room, RAYS DRAWN WITHOUT COLOUR, AFTER NEWTON, NOT MEASURED, TODAY, PAINTING · ARTIST · year, source and page tags.

## Page variety (Sam, 30 Nov 2026)
Sam, at WCL-E01 act 6 Gate 2: "We need to bring in a lot more variety in our backgrounds as we are using a similar kind of background everywhere. Specifically the background where we are reading the excerpts from the studies can use frequent changes or different types of presentation." Plan chosen: "Act 6 now + standing rule (Recommended)"; acts 1-5 stay as locked.
1. A page is never shown the same way twice in a row. The ways: ArchivalScanCard (card + quote column), PageStage VIS-072 `pan` (full width, the camera glides line to line), `spotlight` (page dark but one lit line), `clip` (key lines torn out on a colour field), `lift` (lines lift off a blurred page), `book` (two facing pages open on a desk), PageSpread VIS-045.
2. An act with 5 or more page shots uses at least 4 of those ways.
**[Amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): `spotlight` (a darkened page), `clip` on a colour field and `lift` off a blurred page put a document on grounds no channel uses (CHANNEL_GRAMMAR 1: the page itself, a sheet or desk, footage, black); use them only where the ground is one of those. Point 2 cannot trigger since "Fewer pages" caps read pages at 3 an act; it is kept as history. gate2-qa.mjs still enforces both and needs changing by its owner.]**
3. The ground under pages rotates: cream desk, dark desk, a colour field from the act's family, the blurred page itself, a dimmed period picture, an art plate; no one ground over about a third of the act (ground-check shares). **[SUPERSEDED 3 Dec 2026: the channels put a document on its own page filling the frame (49%), a sheet or desk (24%), footage (12%) or a black panel (7%); a colour field (Howtown only) is a WARN, a blurred page and a dimmed picture are not attested. The ways of showing a page (point 1) still rotate. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
4. Fact-check veils still rule: lines that must never read get PageStage `covers` (or ArchivalScanCard `callout.cover`) from frame 0, checked on the 0.35 s still.
Checked by `scripts/gate2-qa.mjs` (same layout twice in a row and fewer than 4 layouts are critical).
5. *(amended 3 Dec 2026: an art plate behind a page is attested once (Howtown, Brain rot, 1:08: a book page over a painting), at full strength, not softened; ground-mix-check WARNs it)* Art plates are page grounds too (Sam, 30 Nov 2026: "What can also be done is to use art types as backgrounds."; "Rule + act 6 at Gate 3"): a PageStage clip or lift may lie on a softened art plate (soften 0.4-0.5) from the video's art set, within each plate's per-episode limit, never behind data, maps or numbers; the page itself stays the evidence. WCL-E01 act 6: E2 on the abstract brush pool, P on the screenprint fells.

## Two themes, art first (Sam, 30 Nov 2026, from episode 2; sampler approved: "Approve")
1. Each episode has a theme pair that plays against each other: episode 2 = LOK-036 Rose Clay (story: people, pages, places, the past) and LOK-037 Forest (science: the eye, light, data, today), sharing the saffron accent #F2B233. The act theme is the story theme; a science shot takes `themeId` (with `groundInTheme` when it has an art ground).
2. A theme switch happens only on a story turn (3-6 times an act) and only through a designed transition (colour flood, ink bleed, light leak, match cut), never a plain cut. Neither theme takes more than 70% of an episode. **[SUPERSEDED in part 3 Dec 2026 (marked (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md)): a theme switch rides a hard cut or a slow dissolve (a change of world, 0.8-2.2 s, 1-3 an act); a designed transition only on one of the act's 1-2 turns (CHANNEL_GRAMMAR "Joins and motion"; motion-check). The 70% cap stands.]**
3. Art plates are the default ground; the two themes are two colour moods of the same art (artPalette follows theme.art). Under evidence: softened art (0.45-0.5) or textured paper; behind a quote: softened art; under data: no art, the theme's textured canvas only; a flat colour field only for a brief beat. **[SUPERSEDED 3 Dec 2026: art is 1% of the channels' grounds; evidence sits on its page or a desk, quotes on a near-black panel or their page, data on footage, cream paper or a gridded field (CHANNEL_GRAMMAR 1). Art plates stay a toolbox item inside the drawn ~15%. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
4. CinemaFX (VIS-073) makes art and footage cinematic: a dolly with the art ground at parallax 0.35-0.45 under a page; candle shots get radial rays from the flame (spread ~300, opacity 0.15), warm dust and flicker 0.05-0.07; an art-to-real join lands with a rack focus (7 -> 0 px); one flare on a reveal at most once a minute. Never over text that must be read, never on data.
5. Art and real meet at least twice an act: art dives into the real picture (MacroDive) and real match-cuts back into art (FocusMatchCut at the same point, e.g. the real flame into the linocut flame). **[SUPERSEDED in part 3 Dec 2026 (marked (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md)): MacroDive and FocusMatchCut are designed transitions, allowed only on an act turn; elsewhere art and real meet side by side in one frame (option P, real beside drawn) or across a hard cut.]**
6. Render cost: art plates ~3 s a frame and moving transitions with motion blur up to ~15 s a frame on the 2-CPU box; an act over a WebGL globe uses `motionBlur: 6` (12 crashed Chrome); split long renders into two frame ranges, each its own 2 h job.
Reference: sampler_ep2 (G: clips WCL_sampler_ep2_look_v1_1080p.mp4; episodes_src/WCL-E01/sampler_ep2/make_sampler.py).

## Fewer pages, more visuals (Sam, 30 Nov 2026, act 7 Gate 2: "In Episode 1 we had used a lot of text book notes which I feel is way too much. We need to reduce our usage of that and bring in different visuals and ideas to convey our script."; "Act 7 now + rule (Recommended)", "Max 3 page shots/act")
1. From episode 2, an act shows at most 3 page shots (a scanned page, card, strip or title page; a period drawing or plate counts as a picture, not a page). **Amended 2 Dec 2026 (six-channel rule change, below):** the cap counts read pages only (a page the camera reads: PageStage, ArchivalScanCard, PageSpread, SourcePageStory, LedgerCard); a page shown as a piece of a wall, timeline or comparison panel (SourceWall, TimelineRail, SplitComparisonCard, ObjectEntrance cards) is a picture in an arrangement and does not count. gate2-qa enforces the 3. Pick the strongest proof the line rests on; every other line gets a visual: a drawn diagram, an art plate, an object, a map, a timeline, real footage or a photo.
2. A quote that matters can live as a quote chip over a visual instead of on its page.
3. Texture on every frame: grounds carry Texturelabs paper or grunge, art plates move with CinemaFX (dolly with parallax, dust, light) where it helps; bare cream with only chips is a breath of one shot at most. **[SUPERSEDED 3 Dec 2026: texture does not change a ground's class: textured paper is still paper and a textured colour stock is still a colour field ("real paper with grain" no longer counts as material or picture). See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
4. Page variety (above) still applies to the pages that remain. WCL-E01 act 7 was reworked to 2 text pages (Young 1807, Newton p. 90) and Newton's plate.

## From the Vox and Johnny Harris studies, standing from episode 2 (Sam, 1 Dec 2026, after act 7 Gate 3: "Series sound motif, Sound under 1 in 3 cuts, Pace 160 wpm + one demo/act, Numbers built up")
1. **Pace about 160 wpm.** Sam's take is paced with `tts/pace_even.py` at 160 wpm by default (sentence gaps about 0.95 s, paragraph ends 1.1 s); a longer silence only on a turn, a question or a punch, placed on purpose. Act 7 of episode 1 is the reference (149 wpm read as "pauses a little too long").
2. **A series sound motif.** One short figure (about four notes, one instrument) returns at each episode's turns: the series title, the act's hinge line and the episode's last frame, never under words. Built in-house or chosen with Sam by ear from a sampler; registered (MUS row, best use and limit) before use.
3. **A small sound under about 1 in 3 cuts.** A hit, whoosh, tick or note within 2 frames of the cut (both channels: 34-41% of cuts), at least 20 dB under the voice peaks, never on a question or thesis line; counted at Gate 3 (sound-pass reports "Shots with a sound: N of M"; inside a shot, count the cue list against the chip and picture changes).
4. **One real demonstration per act.** Each act shows its idea happening once, for real: present-day footage, a filmed object, or a 10 s phone clip from Sam (asked for at Gate 1 with a one-line shot list), tagged TODAY. A drawing never stands in for a demo that could be filmed.
5. **Numbers built up.** A count, share or comparison the voice says is built in front of the viewer piece by piece (bars grow, a count ticks, a tally fills), with the music rising under the build and a sound on the final number; never a finished chart that just appears.

## From the mechanism-explainers study, standing from episode 2 (Sam, 1 Dec 2026: picked all of A-H; `styles/MECHANISM_EXPLAINERS_STUDY_2026-12-01.md`)
1. **Real, then model, then real proof (F).** A mechanism act shows the effect for real first, then the model, then the act's real demonstration straight after the model as its proof (the rule-4 demo above, placed there). Candidate demo for episode 2: a phone macro of the viewer's kind of screen showing its red, green and blue sub-pixels.
2. **Colour only as signal (E).** Mechanism diagrams are drawn in the theme's ink only (cream line on Forest LOK-037); colour goes only on what carries the mechanism: the light in its true colour, a cone that fires, the signal, the result swatch. Saffron only for arrows and marks.
3. **One-variable swap (D).** A shot that compares two cases keeps the frame fixed and changes exactly one thing, named by a chip ("RED + GREEN" / "YELLOW"); no camera move during the swap. Applies to MechanismStage VIS-074, ConeCurveChart VIS-013, SpectrumStrip VIS-014.
4. **Say the simplification (H).** When a drawing stands in for something messier, the narration says so ("drawn simply") or the tag reads ILLUSTRATION · SIMPLIFIED.
5. **Open it where it matters.** The inside is shown only at the one place the mechanism happens (CutawayCallout VIS-075); the rest stays outside and real.

## The look lift, standing from episode 2 (Sam, 1 Dec 2026, on the look-lift sampler: "A: Finish on every act, B: Accents at full strength, C: Dark stage for the science, D: One effect per act"; study `styles/COLOUR_EFFECTS_GAP_STUDY_2026-12-01.md`)
Measured targets (median frame, `toolkit/study/frame_metrics.py` on the act's 720p): contrast 0.17-0.23 (episode 1: 0.10-0.14); true darks (under 12% brightness) 2-10% of pixels; accent strength (95th-percentile saturation) 0.6 or more on at least half the frames; colourfulness at most 55. Checked at Gate 3 beside the stillness and harmony checks.
1. **A. The finish on every act** (LOK-038 LiftFinish): full mode on cream grounds and footage (contrast S-curve with true darks, accent vibrance, soft bloom, edge vignette, fine grain), warm mode on Rose Clay (gentler curve, vibrance 0.15, lighter vignette; Sam, 1 Dec 2026: "Lighter on Rose Clay"), soft mode on dark grounds (no curve). Grades run in RGB (LESSONS). A page being read gets nothing beyond the vignette.
2. **B. Accents at full strength.** Still one accent per act and one or two story colours on a frame (Colour harmony stays), but the accent at full saturation, with glow on the thing being pointed at; footage graded into the episode's palette, not part-way to neutral. This replaces Colour harmony's "pale accent" practice, not its 60/30/10 rule.
3. *(amended 3 Dec 2026: a deep-green theme canvas is a colour field (band 0-19%); the channels' dark stage is a near-black panel (BLACK band 0-24%: PE3 black grid, Johnny Harris space) or the mechanism's own world (satellite, parchment, its footage).)* **C. The dark stage for the science.** Forest (LOK-037) as a lit dark stage for mechanism, eye and light shots, about a third of each act: ink lines on the deep green, colour only on the signal, glowing (MechanismStage VIS-074, CutawayCallout VIS-075, RayFollow). Switches to and from it follow "Two themes, art first".
4. **D. One effect per act at the big moment**, on a sound: a light leak, an RGB split or a glow burst (existing transitions TRN-024 LightLeak, TRN-027 RGBSplit, CinemaFX VIS-073). Never two in an act; never on a question or thesis line. *(Amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): when the effect is a join it is a designed transition and sits on a marked act turn; it shares the act's one-flash allowance, CHANNEL_GRAMMAR "Joins and motion" rule 6.)*

## Art as a world, in vivid colour (Sam, 2 Dec 2026)
"We need to use art styles in a better and impactful manner. Like if we are using Linocut style, then we should use that more to have more synergy in our style. For a single act, we don't need to show just one linocut image and we can do more. Also one linocut image, may or may not come back later in the acts depending upon how useful that is." / "Align the demonstration with art style if we can. Use a lot more colors in the art." / "I want to make the video feel more lively and more richer and vibrant ... using better colors and not dull colors."
1. *(note 3 Dec 2026: plates count toward the drawn share, TOOLBOX hard rule 4, about 15%; shot-mix-check reports it)* Each act has a home style used richly: 3-6 plates an act (opening plate, the ground behind the demonstration, a page ground, a closing plate). A plate may return in a later act as a callback when it is useful. This replaces the per-episode plate caps of 29 Nov; the 4-5 styles per video rule stays.
2. The act's demonstration is drawn inside its style (episode 2 act 1: the bench on a cyanotype wall, the leaf and seal as cyanotype prints, the watch-glass print as the hero object).
3. Art uses true, saturated pigment colours (`PIGMENTS` in `src/layers/artPalette.ts`) instead of being pulled into the theme's muted family; the theme's saffron stays the one accent. The themes (Rose Clay, Forest) keep cards and text (Sam: "Art carries the colour (Recommended)"). Evidence stays on calm grounds.

## Finish checks (Designer, WCL-E02 act 1 Gate 2 v2, 2 Dec 2026)
1. A shot that borrows one theme's type over another theme's ground (`themeId` + `groundInTheme`) has its text colour checked against the rendered ground, not the theme token; under 4.5:1 is a MUST (U1: Forest cream ink on a cream plate was invisible).
2. Chips and tags never touch or overlap: at least 16 px between stacked chips, and a source tag never sits under or behind a keyword chip; measured on the full-size still.
3. Text on small repeated objects (slips, spines, labels on props) obeys the 20 px floor or carries no text; only the subject object carries the words.
4. Dim, night and veil states stay in the act's warm family (Rose Clay dark `#4A2E2A`, Forest dark `#1F3A2E`), never a cold blue-grey; any light band starts from a source inside the frame. **[SUPERSEDED 3 Dec 2026: dim states keep real darks (near-black; L* < 12 covers 3-23% of the channels' pixels); a one-hue "warm family" veil made frames one colour. The light-source half stands. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]**
5. Anything that opens, folds or lifts (a flap, a cover, a slip) shows a finished back: paper texture, hatching, an ink edge, a fold shadow, opaque; never a flat panel with the drawing ghosting through.
6. Everyday objects drawn for scale (a rice grain, a glass, a dish) take their real silhouette and asymmetry (tapered ends, rim highlight, meniscus); a symmetric capsule or a glowing ring reads as a default shape.
7. One tag tone per frame: over footage and photos every mono tag is on the dark chip.

## The six channels as the guiding light (Sam, 2 Dec 2026, WCL-E02 act 1 Gate 2)
"Redo the look sheet by also incorporating the elements from Phil Edwards and Howtown videos. Basically we need to make sure that our video has the same visuals from these 6 channels. Consider the visuals of these channels as your guiding light which you shall follow always and create the look sheet which resembles the elements from these channels." / "Change the rules to allow for changes required as per the channel study."
The six: Vox, Johnny Harris, PolyMatter, Search Party, Phil Edwards, Howtown (`styles/VOX_*`, `styles/JOHNNY_HARRIS_*`, `styles/POLYMATTER_SEARCHPARTY_VISUAL_STUDY_2026-12-02.md`, `styles/PHILEDWARDS_HOWTOWN_VISUAL_STUDY_2026-12-02.md`). Every shot names the channel element it uses (the act's six-channel table, `director/<act>_sixchannel_*.md`); where a series habit and a channel element disagree, the channel element wins unless it breaks honesty (real sources first, honest tags, no on-screen credits, text never textured, only Active assets).
Elements in use (Sam approved A B C D F G J on 2 Dec 2026 and N O P Q the same day):
- **A year stamp** `/1834` top-left inside each real period item, in on its first beat, held. **One per real item**, not one per shot (a held arrangement of three period cards carries three, each in with its card).
- **B archival at its own shape** on a rounded card over its own blur (LOK-028), or pillarboxed; never cropped to fill 16:9.
- **C/D one held layout with builds**, strikes in ink, a list that slides.
- **F one phrase lit** on a real page (the rest dims about 40%). **[SUPERSEDED 3 Dec 2026: the page stays crisp and lit; the phrase gets a flat highlighter (Phil Edwards) or a colour box (Search Party, Serbian fans 17:37), as the channels do; nothing dims the page. See CHANNEL_GRAMMAR.md, RULES_AUDIT_2026-12-03.md.]** **J** a red-ringed dot, leader and pill on a real photo or print, one per shot.
- **G** the portrait badge (round, accent ring, mono name chip); no invented portraits.
- **N plate data** (Phil Edwards PE3): 2-4 short lines of light mono caps beside a hero print or page, no chip, a thin pen-red rule at the left (Label `plain` + `rule`), taken from the register only (what it is, year, medium or edition, page); a label, not a credit (a likeness's maker is allowed, archives and licences are not). Once or twice an act.
- **O labels set in the picture's own space** (Howtown): small Fraunces italic (the theme serif; no new face), no chip, in the photo's empty area (sky, wall, leaves, a dish's rim), never over a face or page text, one per beat, 4.5:1 with its soft shadow (Label `plain` + `face: "serif"`). Used where it reads better than a chip; keyword chips stay for story turns.
- **P real beside drawn** (Howtown HT1): a 50/50 split, the real thing left and the drawing right (EngravingPlate `view: "right"` + a full-height photo sticker), one part lit per beat, the drawn half keeps its ILLUSTRATION tag; once an act.
- **Q a thin drawing across a real page** (Howtown HT2): the spoken phrase lit in place and lifted to its chip on a leader, plus one thin pen line drawing of the idea (ShotOverlay mark `path`, 3 px, 0.7 s); the page is never covered by type.
Caps changed for these elements (each still checked):
1. **Footage share:** present-day footage and photos (VIS-016 FootagePlate + VIS-052 FootageMontage) up to **30%** of an act and of an episode (was 15% of an episode; act 1 sits at 27%). gate2-qa and beatsheet-check (register K) enforce it. **[SUPERSEDED 3 Dec 2026 (marked (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md)): the channels give modern footage 26% of screen time pooled, band 11-41% (CHANNEL_GRAMMAR table B), plus place footage 0-25%; shot-mix-check enforces the band. gate2-qa's 30% cap and the VIS-016/052 register limits still say 30%: Sam to confirm the register change.]**
2. **Read pages:** max 3 an act, walls, rails and panels not counted (above). gate2-qa enforces it.
3. **Year stamps:** one per real item (was one per shot).
4. **Blur grounds (LOK-028):** max **5** an act, never 3 in a row (was 3). ground-check enforces both. *(3 Dec 2026: no blur-copy ground in 571 sampled channel frames; attested only for a person or archival photo on a card over its own blur (Search Party) and an object over a blurred photo (PolyMatter); ground-mix-check WARNs each use and FAILs it under a document)*
5. **SRC-072** (the geranium photo): max 10 beats an episode (was 8), for P.
6. **Continuations:** one picture split across two shot letters on a plain cut (WCL-E02 act 1 R2 -> S) is recorded on the second shot as `continuation: {of, why}`; gate2-qa logs the waiver instead of the clone failure. Never a dummy prop to dodge the check.

## Channel grammar (3 Dec 2026)
Sam, 3 Dec 2026: "It's better to write the rules which imitates the channel structure which we are trying to achieve." The six channels' frame structure is now measured in `CHANNEL_GRAMMAR.md` (688 frames, 12 videos) and enforced by `ground-mix-check.py`, `shot-mix-check.py` and `colour-range-check.py` in preflight. Lines above marked SUPERSEDED are kept as history; the audit is `RULES_AUDIT_2026-12-03.md`.
