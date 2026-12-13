# Documentary watch (weekly, Sundays 17:35 IST)

One to three techniques a week from long-form documentaries outside the six guiding channels, each checked against
`../CHANNEL_RULEBOOK.md` and the film's style sheet (`../films/WCL-FILM_STYLE.md`). Nothing here is a rule and nothing
is used until Sam picks it. Newest first. Never use the same channel two weeks running (channels used are listed per week).

---

## 2026-12-13 (first run)

**Film state:** WCL-FILM. 0:00-11:15 v10 and chapter 4 v8 approved; chapter 5 in its own thread; chapter 6 (06a_speck +
06b_fold) beat sheet approved by Sam 13 Dec 17:28 IST and on stills. So nothing here touches chapter 6: the picks aim at
the next chapters that have no beat sheet yet (07b_land_dress, 08_olo).

**How this week was watched:** from chapters, descriptions and timestamps only. YouTube itself is blocked from this
cloud session and the vidIQ account had no credits left, so no transcript or frame was seen. Each pick names the
technique as the chapter structure shows it; check the timestamp by eye before building on it.

**Channels used this week (skip next week):** Adam Savage's Tested (with the National Gallery of Art), From Cosmos to
Civilization. Also scanned, not picked: 5 to 3, Veritasium, PBS Eons, The Great War (Nebula), Kurzgesagt.

### Pick 1. Band by band: one real picture taken apart into its records, then put back

**Verdict: Picked (Sam, 13 Dec 2026, card: "Both").** Goes into the ch7b beat sheet; stills first (A5).

- **What the viewer sees and feels:** one real photograph shown as separate grey records, side by side, each square to
  the frame; then two of them are laid back together and colour appears that neither record held. The viewer feels the
  trick happen in their own eye, not on the page.
- **Seen in:** Adam Savage's Tested and National Gallery of Art, "How Chemical Imaging Solved a Centuries-Old Art
  Mystery" (19 Nov 2026, https://www.youtube.com/watch?v=42rRIEZqtAE), chapters "Live Hyperspectral Scan & Infrared
  Reveal" (14:15) and "Image Analysis & XRF Chemical Element Mapping" (17:48): one 800-year-old painting shown band by
  band and element by element, each band a grey image of the same panel, before the findings are put back on the colour
  original.
- **Where it would improve our film:** chapter 7b (07b_land_dress), f7b-02 to f7b-06, Land's 1959 two-photo experiment.
  Today the script describes it ("two black-and-white photos ... one through red light, the other in plain white light
  ... people saw green peppers, a yellow lemon, a blue pattern on a plate"). With this, the viewer sees the two grey
  records first (f7b-02), sees one printed through our pink + yellow (red) drum and the other in plain cream laid square
  over it (f7b-03), and at f7b-05 gets the surprise themselves: a red-and-white print on screen does show some of Land's
  extra colours. At f7b-06 we cut to the full-colour photograph so peppers, lemon and plate show their named colours
  (P10). This is also the chapter's "demonstration that works on the viewer" (P11), without asking them to do anything.
- **How we would build it:** a free still life (Pexels/Pixabay: green peppers, lemon, blue-patterned plate; label
  "TODAY, after Land 1959"), split in code into a long-wave record and a short-wave record (two grey plates printed in
  our key drum on paper white). The overlay fades in on its word (no slide). Builder: a new `gate2` helper
  `doc_separation.py` (records side by side, then overlay by fade), riso drums from `doc_style.py`. Registry row before
  use (L2). Optional period echo: one Prokudin-Gorskii separation triple (Library of Congress, public domain, about
  1910) as a 3-4 s establishing shot that records like these are a real, old practice.
- **Cost:** M (one helper, one free photo, a test that the red-and-white overlay really shows colour on a normal screen).
- **Risk to harmony and how to avoid it:** a screen does not show Land's effect as strongly as a dark room. If the test
  shows little, keep the records and the overlay as a diagram and let the full-colour cut carry f7b-06; never claim on
  screen that the viewer is seeing the full effect (P4). Plates stay straight and full-frame (P7); records are grey on
  our paper, so the look stays in the print family (S1, W1, W6 colour separation).
- **Rule check:** P1 fits (a real photo is the base; counts toward real share). P3 fits (dated TODAY label, "after Land
  1959"). P7 fits (plates square to the frame). P10 fits (named colours on screen at f7b-06). P11 fits (the chapter's
  one demonstration). T4 fits (records fade in, nothing slides; no scanner bar crossing the frame). S4 fits (greys plus
  one red drum; 4 families at f7b-06 where colour is the subject). W1, W6 fit (colour separation is a listed print style
  "where a beat fits"). W5 narrows nothing. L1, L2 fit (free photo, registry row). No clash.

### Pick 2. Say the scale out loud: the real frozen image first, then the slowed reconstruction, misses included

**Verdict: Picked (Sam, 13 Dec 2026, card: "Both").** Goes into the ch8 beat sheet; stills first (A5).

- **What the viewer sees and feels:** a real microscope image that is frozen and silent, then the same place rebuilt so
  the event can be followed, with a plain tag that states how much it has been slowed or enlarged; the film then shows
  the attempts that miss, not only the hits. The viewer trusts it because it says what is real, what is rebuilt and
  what went wrong.
- **Seen in:** From Cosmos to Civilization, "Inside a Living Cell at Real Scale and Speed" (30 Nov 2026,
  https://www.youtube.com/watch?v=oswXygwZ3WQ; a small channel's breakout, about 119K views on about 4.5K subscribers in
  8 days), chapters "Frozen Slices Miss Motion" (2:23) into "Life at a Billionth Speed" (4:32), and "Why Targets Get
  Missed" (11:08).
- **Where it would improve our film:** chapter 8 (08_olo), f8-10 "They mapped single cones in a small patch of retina",
  f8-11 "with tiny laser doses, they set off the M cones as nearly alone as they could ... Nearly", and f8-18 "The aim
  wasn't perfect ... a partial success". The olo beat is the film's most modern, most abstract moment; the risk is a
  coded-looking diagram. This keeps it on a real image and makes "nearly" and "partial success" visible.
- **How we would build it:** f8-10 opens on a real adaptive-optics image of a living cone mosaic (needs a free licence:
  check Commons and the team's open-access 2025 paper figures for a CC BY image; Roorda and Williams 1999 is Nature
  copyright, so not that one). f8-11 cuts to a riso reconstruction of the same patch: cones as printed dots on night ink,
  M cones ringed in cobalt (W9), doses stamped in place one by one with a small mono tag top-right ("RECONSTRUCTION ·
  slowed" with the real factor once fact-checked). On "Nearly", two doses land on a neighbouring L cone and stamp there
  too. f8-18 returns to that patch and counts the misses. Builder: `doc_layers.py` for the three layers, riso on twos
  (W8).
- **Cost:** M (licence hunt for the real image, one reconstruction plate, a fact-check of the slowing factor and of how
  often doses missed).
- **Risk to harmony and how to avoid it:** dots can read as flying particles. They never travel: each dose appears in
  place, prints, and stays (M4). No beam drawn across the frame (T4, M5). If no free real image exists, the shot becomes
  a labelled reconstruction and the chapter's real share must still clear the science floor (50%).
- **Rule check:** P1 fits if the real AO image is found; otherwise narrows the shot to a reconstruction, which D30 must
  still pass. P3 fits (dated label on the real image, RECONSTRUCTION tab per W4). P4 fits (slowing factor and miss rate
  only on screen once fact-checked). P11 fits (parts arrive on the word that names them). M4 fits (no drifting dots).
  T4, M5 fit (nothing sweeps, no beam glint). X1 fits (tag reading time). W8, W9 fit. No clash.

### Not to copy (would break our look or a rule)

- Colourised black-and-white newsreel (DroneScapes "The Birth of Modern America ... Restored in Color", 23 Nov 2026;
  National Geographic "King Tut in Color") breaks W2 (archive in its own colours) and L3 (never passed off as another
  time).
- The full 3D fly-through recap of a whole machine (5 to 3, "How Photosynthesis Actually Works", 2 Dec 2026, 16:27)
  breaks S1 and W1 (our look is print, not rendered 3D); a recap joined by one line already exists in chapter 4.
- A scanner bar or light band moving across the painting, as in a live scan (Tested, 14:15), breaks T4 (nothing
  sweeps) and M5 (no light sweeps); show the bands as separate records instead (pick 1).
