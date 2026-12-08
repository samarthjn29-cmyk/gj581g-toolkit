# Cleanliness and integration study (8 Dec 2026)

Sam, 8 Dec 2026 17:21: "Did your linocut study included doing a study of cleanliness of the frames and how things kind
of come together on the screen?" It had not: the composition study (styles/LINOCUT_COMPOSITION_STUDY_2026-12-08.md)
measured fill, dark mass, scale, light and word places on still relief prints, and pushed towards fuller frames. Sam's
card, 17:2x: "Study first (Recommended)". The trigger: an independent review of v4 stills found the plain-paper and
real-page shots clean, but every shot built from cut-outs (the Dalton figure, the geranium) a rough collage: leftover
glass and paper patches in the hand, a petal sliced straight, Dalton five to ten times the size of the people in the
plate behind him, props floating near the hand, strips colliding with tags, half-cut objects, words cut by a camera push.

## How it was studied
Picture only, muted, in the built-in browser: 12 frames spread through each video, drawn as a contact sheet in the page
and read at once (nothing downloaded or kept). Earlier studies were not repeated (The Sacrifice was studied for motion
only, not for how its pieces sit together).
1. The Reckless Boneless, "The Sacrifice: a woodcut animated short" (UMKAHs_nhPE): print animation, figures in scenes.
2. Johnny Harris, "Why USA 1.0 failed" (nSBbX5gn1Lg): our era (1770s-80s), documents, maps, made shapes.
3. Vox (Phil Edwards), "Why Yankee Doodle called it 'macaroni'" (9QcVNahOavw): 18th-century caricature cut-outs.
4. Arts in action, "Parallax 2.5D: Paintings in motion" (zlawdSjtCoY): period paintings split into moving layers.

## What they do
1. **One source per picture.** Nobody puts a person cut from one picture into a different picture. The Sacrifice
   carves figures and world in one cut at one line weight; the parallax piece moves a painting's OWN figures, trees and
   arches over its OWN sky; Vox sets its caricature cut-outs on a flat coloured stage, never into another engraving;
   Johnny Harris shows a real painting alone, full frame (720 s, the Virginia / Maryland landscape).
2. **One treatment per frame.** JH's made frames are all the same flat olive shapes and one repeated black silhouette
   on one parchment (240, 300, 480, 640 s); Vox's are all own-colour cut-outs with a white scissor border (39, 87, 106,
   115 s); The Sacrifice is all white-line cut. A flat drawing, a photo cut-out and an engraving never share a frame,
   except real evidence that is the point of the shot.
3. **Two scales.** Cut-outs are either huge, bleeding off the bottom or side (Vox 87, 106, 115 s; The Sacrifice 102 s,
   the fire) or small and standing on a ground line at the scene's own scale (The Sacrifice 48, 156, 174 s: feet on the
   horizon, as tall as the trees allow). A middle-size person floating over a scene does not occur.
4. **Things touch or keep clear.** Held things are in the hand; things on a table sit on its line; otherwise elements
   keep a clear gap from each other and from the frame edge, or bleed well off it. No near-misses (a flower 100 px above
   a hand, a candle base on a strip, a tag under a strip).
5. **Clean edges.** Every cut-out has its whole outline (a petal is never sliced by its source crop); Vox's border makes
   the cut deliberate. Fragments of neighbours never come along.
6. **Few things.** 1-3 elements; a repeated group (Vox's three figures on sticks at 39 s, JH's 13 silhouettes at
   640 s, The Sacrifice's dancers) reads as one. Lots of plain ground is normal in made frames (JH 240-640 s: about 70%
   bare parchment) and does not look empty, because nothing in the frame is broken.
7. **Words belong to an object or the margin.** Wooden signs on sticks under the figures (Vox 39 s), ribbon banners
   on the painted land (JH 720 s), one line of small serif in the paper margin under the picture (The Sacrifice), a
   small paper label in the sky (parallax piece). Never a strip that repeats the narration.
8. **Real documents fill the frame** (JH 420 s, 560 s: the page bleeds off all edges, a hand points) or sit as an
   object; no page cropped through half a line inside the frame.
9. **The camera never cuts the words.** Pushes happen on pictures without strips, or the words are set after the push.

## Rules for us (adopted for v4 under Sam's "Study first"; look rules stay Sam's call at the sheet)
- **CL1 One source per picture:** a cut-out never goes into a different plate. Either the plate alone (its own layers
  may drift), or the cut-out on our paper stage. Dalton lives on the paper stage.
- **CL2 Clean cut-outs (automatic):** no straight edge of 60 px or more along a cut-out's outline inside the frame
  (a sliced source crop), no stray fragments (separate bits under 5% of the main piece). `lino-clean-check.py`.
- **CL3 Scale:** a figure is huge (bust from the bottom edge) or small on a ground line at the scene's scale.
- **CL4 One treatment per frame**, real evidence excepted.
- **CL5 Touch or clear (automatic):** two elements either overlap by design (held, stacked: declared `touch`) or keep
  40 px apart; an element keeps 40 px from the frame edge or bleeds 10% of its size off it; words keep 30 px from
  everything. `lino-clean-check.py`.
- **CL6 At most 3 elements** (ground, subject, one word block; a repeated group is one).
- **CL7 Words on an object or one strip in the margin; never repeating the narration.**
- **CL8 Pages bleed or sit whole; no sliced lines at a crop edge inside the frame.**
- **CL9 No camera push in a shot that carries a strip** (automatic: the legibility check flags strips under a push).

## Sources
- https://www.youtube.com/watch?v=UMKAHs_nhPE
- https://www.youtube.com/watch?v=nSBbX5gn1Lg
- https://www.youtube.com/watch?v=9QcVNahOavw
- https://www.youtube.com/watch?v=zlawdSjtCoY
