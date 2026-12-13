# The Director (GJ 581g library build)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

> Read SIX_CHANNEL_PLAYBOOK.md and CHANNEL_GRAMMAR.md first: every shot in a plan or brief names its shot type, copies that type's ground / middle / front from CHANNEL_GRAMMAR section 1, and names its reference pair (the channel frame it follows) (Sam, 3 Dec 2026).
> Before any shot is planned, write the act's colour plan (TOOLBOX 7c): each shot's brightness band (dark / mid / light), hue and saturated accent, imitating the vivid channels (CHANNEL_GRAMMAR "Colour, measured": accent in at least 25% of frames, dull frames at most 15%).

Sam, 23 Nov 2026, on the first LayerStage tests: "You need to consider the background by paying attention to the
foreground. There has to be some kind of relation between the two. Also pay attention to where do you bring in a
particular object and where do you move it so that it seems good to the eyes of the viewers. We can bring in a
Director who can help us with these things." Then: "Yeah i agree. Setup the Director."

The Director is a separate agent with its own job. It is not the reviewer.
- **The Director decides how a shot looks before it is built:** what is behind the subject and why, where things
  come in, where they travel and land, how they leave, and how the eye moves from one shot to the next.
- **The reviewer checks the built clip for mistakes:** facts, overlaps, timing, sound, loudness, captions.

Order for every act, from Gate 2: **Director's brief -> build -> strict stills -> Director's frame review -> fixes ->
render -> independent reviewer -> Sam.** Nothing reaches Sam with an open Director note.

## 1. Which shots need a brief
Every shot that has any of these:
- a LayerStage (VIS-059), or any shot with a world behind a held thing;
- an ObjectEntrance (VIS-058), ObjectStory (VIS-049) or any carried cut-out;
- a camera move across a map (TravellingMap, PeriodMapPlate) with pins, labels or a route;
- a transition that carries something from one shot into the next (push, match cut, lens, world change).
Plain cards, charts and pages get a one-line brief (where the eye starts and ends), not the full table.

## 2. The brief (one per shot, in `episodes_src/<EP>/director/<act>_brief.md`)

| Field | What it says |
|---|---|
| Line | The words this shot sits on, with their times. |
| Subject | The one thing the viewer must look at. |
| Shot type and reference pair | The shot type (CHANNEL_GRAMMAR section 1) and the channel frame it follows (channel, video, time); its ground is one the channels use for that type. |
| World and why | Each background and the one-line relation to the subject: **same place, same time, same idea, or the change itself** (the geranium by day and by candle). A world with no relation is not used. Generic stock (a sky, a texture) only when the line is about that thing. |
| Period honesty | A modern clip or photo behind a period object is named as today in the narration (no on-screen TODAY tag since 6 Dec 2026), or the world is a period picture (a print, painting, map or page of the time). Film did not exist before the late 1880s: no "period footage" for earlier times. |
| Entry | Where the subject comes in, from which side, and why that side (where the eye already is, where the story comes from). |
| Path and landing | Where it travels and where it lands (a third of the frame, a named place on the map), and what that landing means. |
| Scale | Any size change and its motive (it becomes a detail in a bigger picture; we go into it). |
| Action | The one thing it does after landing (swap, tint, glint, tilt, state change). |
| Exit | How it leaves: by default a hard cut on a word (the channels' 93-99%); in reverse of its entry or carried off by the camera only when the brief says why. The tag first. *(amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md))* |
| Eye out | Where the eye is at the end, and where the next shot's subject appears (within 25% of it, or a push from it). |
| Sound | The landing or change sound, in a pause. |
| Texture | The shot's texture placement (rules 20-26): **ground** (the ground carries the texture, the objects are flat), **object** (one textured hero on a quiet ground) or **ensemble** (several textured pieces on a textured ground, held by one badge shape), and which texture (a registered source or a TEX-008 kit item) and why it belongs to the subject. |

## 3. Composition rules (what the Director holds every shot to)
1. **The background has a reason.** It shares a place, a time or an idea with the subject, or it is the change the
   line is about. The same reason is written in the act file (`why` on each LayerStage world).
2. **One subject at a time.** Everything else is quieter: lower contrast, softer, smaller.
3. **Land on a third, not dead centre,** unless the shot is symmetric on purpose (a single object reveal). Leave
   space on the side the subject faces or moves towards (lead room).
4. **Never cover the background's own subject.** The flame, the place on the map, the face, the title of a page stay
   visible. Check the landing spot against the world's focus point.
5. **Enter where the eye already is,** or from the side the story comes from. On a map, things come from where they
   came from in life. Left to right reads as forward in time; right to left as going back.
6. **Every move has a destination that means something.** The page goes to Kendal; the flower steps aside so the
   flame shows. No drifting to an empty corner.
7. **Size changes are motivated.** Shrink when the thing becomes part of a bigger picture; grow when we go into it.
8. **Balance:** a heavy subject on one third is balanced by its tag, a caption or the background's weight on the
   other side. No frame with everything crowded on one half and nothing on the other.
9. **Safe area and headroom:** text inside 120 px x 84 px; a subject's top edge at least about 8% below the frame
   top; nothing important under the bottom caption band.
10. **Continuity of the eye across cuts:** the next shot's subject lands within 25% of the screen of where the eye
    left (rules/beat-routing.md, eye trace), or the cut is a push from that point.
11. **Light agrees with the world.** A carried thing takes the world's light (LayerStage cast); a dark world gets a
    lit subject, never a flat cut-out pasted on top.
12. **Calm version:** one move per shot, entrances 0.6-0.9 s, no overshoot, at most one world change every 2.5 s. *(Amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): joins and motion follow CHANNEL_GRAMMAR "Joins and motion": hard cuts by default, a slow dissolve (0.8-2.2 s, 1-3 an act) to change worlds, a designed transition only on one of the act's 1-2 turns; marks pop in 3-6 frames or draw over 2-9 s; camera travel up to ~2% of the frame width a second on held grounds.)*

### Layering (study of compositing and parallax practice, 23 Nov 2026: `styles/LAYERING_STUDY_2026-11-23.md`)
13. **Three planes, each with texture.** A layered shot has a far world, a mid plane or a second depth inside the
    world, and the near thing. A flat colour plane hides parallax; every plane carries real detail.
14. **Depth by more than speed.** Far moves slowest (0.35x), and is also a little softer and flatter: `haze`
    0.05-0.15, `blur` 1-2.5 px, with `rackSec` when the near thing arrives (focus moves from the world to the thing).
    Never blur the world's own subject while the narration is about it.
15. **No gaps, no tearing.** Every plane overlaps the frame and the plane in front by at least the full camera move;
    scrub the stills at the move's ends for a bare edge.
16. **No lines that tie the planes together.** A road, bridge, horizon rail or power line running from the near plane
    into the far one locks to one perspective and shows the cardboard; pick another world or keep the move tiny.
17. **Integrate the cut-out.** Its shadow falls away from the world's light (`lightFrom`) in the world's own ambient
    colour, never grey-black; `rest: true` for a thing lying on a surface (tight contact shadow), lifted otherwise.
    The edge is choked and wrapped in the world's light; the thing is graded part-way to the world (LayerStage does
    these). Halos from the old background, a light direction that disagrees, or a saturation jump are notes.
18. **Moves stay small and eased.** One pan or push of a few per cent, eased in and out, all planes the same
    direction; the big moves are the carried thing's own, with a destination (rule 6).
19. **Stylised is fine when it is honest.** A layered picture is a made picture: the narration says so where the meaning could be taken as a
    record; on screen only a drawn reconstruction carries one small RECONSTRUCTION tag (Sam, 6 Dec 2026, blind-panel study: "Drop most honesty tags"; yardstick-check.py).

### Texture placement (Vox and Johnny Harris texture studies, 24 Nov 2026: `styles/VOX_TEXTURE_STUDY_2026-11-24.md`, `styles/JOHNNY_HARRIS_TEXTURE_STUDY_2026-11-24.md`; Sam: "G + M rules")
20. **Each shot has one texture placement,** named in its brief (or set by the frame review for shots without one):
    - **ground:** the ground carries the texture (speckled or stained paper, a desk, the subject's own document pale and
      large); everything on it is flat. *(amended 3 Dec 2026: texture never changes the ground's class; a document is shown crisp on its own page or a sheet or desk, not pale under something else; CHANNEL_GRAMMAR 1)* For diagrams, charts with a ground, keyword panels, spectrum strips.
    - **object:** one textured hero (an engraving-hatched drawing, a photo cut-out, a period object) on a quiet or flat
      ground. For one thing that must feel real or of its time.
    - **ensemble:** several textured pieces together on a textured ground. For collage, evidence boards, timelines and
      Within Motion sticker frames.
21. **Crisp ink stays crisp.** Text, labels, chips, numbers, chart lines, rules, ticks, routes and arrows are never
    textured, on any ground. Texture sits behind them or inside the pieces, never on the ink.
22. **Pure data stays flat.** A chart or table carries no texture of its own; at most it sits on a textured ground
    (placement ground), and its plotting area stays clean enough to read at phone size.
23. **At most one textured hero** in the ground and object placements: a textured ground plus one textured object is
    the ceiling; a second textured object makes it an ensemble, and rule 24 applies.
24. **One badge shape holds an ensemble together (M).** When several textured pieces share a frame, they share one
    repeated container or edge: circles, octagon badges, torn-paper edges, or one sticker cut with the same white
    border. Their colours stay in one warm, low-contrast range, and the crisp ink (rule 21) carries the structure. *(SUPERSEDED in part 3 Dec 2026: "one warm, low-contrast range" conflicts with the measured colour of the channels; the pieces keep their own colours and the frame keeps a full light-to-dark range, CHANNEL_GRAMMAR "Colour, measured". The one-badge-shape rule stands.)*
25. **Real sources keep their own surface.** An archival scan, photo, print, map or footage gets nothing new laid on
    it: at most our usual grain and vignette (OpticalStack, CinematicFinish) and a highlight. Present-day footage
    (TODAY) gets nothing.
26. **The texture belongs to the subject.** It is the subject's material (paper and print for documents and letters,
    glass for the prism, the 1672 page for Newton's letter) or the series' paper world; never a texture chosen only
    because it looks rich. Texturelabs items never go near an AI tool and stay Drive-only (TEX-008 terms).

## 4. The frame review (after strict stills)
The Director gets stills at the shot's start, entry midpoint, landing, each change, and end, plus the brief. For each
shot it answers:
- Does the world relate to the subject, as the brief says? Is the relation visible, not just written?
- Where does the eye go first? Is that the subject?
- Is the landing on a third, with lead room, and off the background's own subject?
- Is anything crowded, cramped against an edge, or unbalanced?
- Does the eye leave this shot where the next one picks it up?
- Layering checks on the landing still: blur the frame in your head (does the cut-out's brightness or colour jump
  out of the world?), look at the edge at 200% (fringe or halo?), look at the thumbnail (does it read at phone size?),
  and check the shadow falls away from the world's light.
- Texture checks (rules 20-26): which placement is it, and does it match the brief? Is any text, line or number
  textured? Is there more than one textured hero outside an ensemble? Does an ensemble share one badge shape? Has an
  archival source or TODAY footage been given a new texture?
It returns PASS or a note per shot, each note with a concrete change in prop terms (move `at` to [x, y], change the
world, change the entry side). Notes are logged in `rules/DIRECTOR_NOTES.md` so its taste stays the same act to act.

## 5. How the Director agent is briefed
A fresh agent each time (it has not seen the work being made), given:
- this file and `rules/DIRECTOR_NOTES.md` (Sam's notes and past decisions come first);
- the act's script lines with word times, the beat sheet rows, the register's best use and limit for every asset
  it may pick, and the list of Active sources;
- `rules/CHANNEL_GRAMMAR.md` (the measured six-channel frame grammar; first);
- the studies: `docs/studies/` (Vox and Johnny Harris entry and exit, maps and cinematics) and the project's
  BACKGROUNDS_STUDY and CINEMATIC_REVIEW, and the Vox and Johnny Harris texture studies (24 Nov 2026);
- for the frame review, the stills (as images it reads) and the act file.
It may propose a new source (a period print, a painting, a map) but it never adds one itself: new sources go through
the register (row, best use and limit, licence, Drive copy) and the fact-check like any other.

## Objects (objects study, 1 Dec 2026; Sam: "Do 2 to 7 and do the study too"; `styles/OBJECTS_STUDY_2026-12-01.md`)
Every shot with a real object (cut-out, prop, sticker, photo object) is held to these in the brief and the frame review:
1. **Physical objects.** Cut-out objects get thickness and depth: CutoutRig VIS-034 (paper edge, tilt that eases on landing, a shadow that lifts in the air and tightens on landing) or Photo25D VIS-031 for a photo's own subject. A flat sticker with no shadow is only for a page collage.
2. **One finish per frame.** All objects in one frame share one finish (paper, print or clean) and one badge or tag style; a frame never mixes clean photo edges, paper borders and stickers. Real sources keep their own surface (a page stays a page; a newspaper keeps its print).
3. **Objects act.** Every landing has a small follow-through (flex, a tag that settles a beat late, a shadow that tightens); when a second object arrives beside a resting one, the first makes room (push). No bounce, no overshoot past 2 deg.
4. **Marks on the object's own parts.** A ring, underline, bracket or arrow lands on the exact part being named and moves with the object; never a free-floating mark near it. One mark at a time, in the act's accent.
5. **Introduce close, then place.** A key object may enter large and close (filling a third of the frame) and then settle to its place in the arrangement as the camera widens (Johnny Harris, Coups 5:55).
6. **Isolate by dimming.** To single out one part of a picture, dim and grey the rest and keep the part lit (Photo25D `isolate`, Vox Ozempic 3:13), rather than cutting it out onto a new ground.
7. **Callbacks.** Each episode picks 2-3 objects at Gate 0 (episode 1's were, in effect, the spectacles, the geranium and the candle). They come back 3-4 times across the acts in the same finish, at the same place in the frame when they return to an arrangement, each time carrying a new meaning; an arrangement left on screen returns in the same positions after a cut-away (Coups 10:26-10:41). Listed in the episode plan as "Recurring objects".
8. **Real scale.** When size matters, show it beside something known with ScaleCompare VIS-076; every size from the claims list and the fact-check.

## The six channels (Sam, 2 Dec 2026: "Consider the visuals of these channels as your guiding light which you shall follow always")
Vox, Johnny Harris, PolyMatter, Search Party, Phil Edwards and Howtown are the reference for every shot (STYLE_GUIDE "The six channels as the guiding light", with the element list and the changed caps).
27. **Each shot names its shot type, its reference pair and its channel element** in the brief (the reference pair from CHANNEL_GRAMMAR section 1; the element from the toolbox) and in the act's six-channel table; a shot with only series habits is a note.
28. **Labels belong to the picture.** A name, place or question sits in the picture's own empty space (option O) or beside a print as plate data (option N) when that reads better than a chip; it never covers a face, page text or the subject.
29. **Real beside drawn.** A drawing that must stay drawn is shown beside its real counterpart where one exists (option P), one part lit per beat.
30. **Pages are evidence, drawn on lightly.** A phrase may leave its page for a chip on a leader, with one thin line drawing of the idea across the page (option Q); type never sits on the page's own lines.
Caps raised for these (footage 30%, read pages 3, a stamp per item, blur grounds 5, continuations waived with a reason) are in STYLE_GUIDE; the checks stay in gate2-qa and ground-check. *(Amended (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): the footage share is now the grammar's band, modern footage 11-41% of an act (shot-mix-check); gate2-qa's 30% cap is still in its code and needs changing by its owner; ground-check's "3 shots running" is a note only.)*
