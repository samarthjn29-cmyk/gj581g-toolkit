# Motion and transitions: the six channels, measured, against WCL-E02 act 1 (3 Dec 2026)

## 1. Request

Sam asked for a "motion and transition study", following the six-channel studies. His standing direction:

- The six channels are the guiding light: Vox, Johnny Harris, PolyMatter, Search Party, Phil Edwards and Howtown.
- Motion stays calm.
- Hard rules are few; everything else is a toolbox.

This doc measures how the six move and join pictures, and sets that beside our own WCL-E02 act 1 (`library/out/WCL-E02-act01_v4_1080.mp4`, 200.6 s, 30 fps). It gives options only. No rule was changed and no asset was registered.

**Earlier studies (not repeated here):**
- MOTION_IDEAS_STUDY_2026-11-22
- WITHIN_MOTION_STUDY_2026-11-24
- VOX_ENTRY_EXIT_STUDY_2026-11-23
- JOHNNY_HARRIS_ENTRY_EXIT_STUDY_2026-11-23
- BEAT_CUT_STUDY_2026-11-28
- MOTION_GRAPHICS_TUTORIAL_STUDY
- OPENINGS_ACT_TURNS_SIX_CHANNELS_2026-12-03
- POLYMATTER_SEARCHPARTY_VISUAL_STUDY_2026-12-02
- PHILEDWARDS_HOWTOWN_VISUAL_STUDY_2026-12-02

This session had no Projects tool, so I could only read the earlier studies that have local copies: Motion Ideas, the Vox and JH entry/exit studies, the PM/SP and PE/HT visual studies, and Openings. WITHIN_MOTION, BEAT_CUT and MOTION_GRAPHICS_TUTORIAL were known to me only from their titles and the activity log. All 10 videos below are new to every study whose video list I could read.

**What is new ground here:**
- motion measured for PolyMatter, Search Party, Phil Edwards and Howtown;
- one new Vox and one new Johnny Harris video as a check;
- a frame-measured comparison with our act 1.

## 2. How it was studied

**Videos.** Two per channel for the four channels never studied for motion, and one each for Vox and JH. I chose recent uploads in different formats. They are listed in section 5.

**Passages per video (230 s per video, 40 passages, about 38 min of picture):**
- the cold open, 0-90 s;
- two act or chapter turns, 10 s before to 30 s after each;
- one mid-chapter minute.

Turns came from YouTube chapters where a video had them (JH, PolyMatter Banks). For the others they came from a contact sheet of the whole video (one frame every 4-6 s), where I picked a chapter card or a clear change of world.

**Capture.** The capture was silent throughout: the built-in browser in my own tab, the player muted, `video.muted` and volume 0 re-applied every 100-200 ms. Nothing was played aloud. Ads ran muted and were skipped with a real click where they could be.
- **Vox:** played at 1.25x and grabbed at every presented frame with requestVideoFrameCallback.
- **All the rest:** the pane was hidden, which throttles frame callbacks, so I switched to paused seeking to every source frame at its exact media time, about 30 ms a seek. 24 fps videos give every frame. The two 60 fps PolyMatter videos give every 2nd frame (29.97 fps).
- **Per frame:** a 64x36 grey frame for measuring, plus a 128x72 colour thumbnail at 12 fps on a contact sheet.

**Measures (`/home/claude/motionstudy/analyze.py`):**
- **Hard cut:** a one-frame change that is big (mean difference over 20/255 on more than 40% of pixels) and not explained by camera motion.
- **Multi-frame transition:** a run of big frames that lands on a settled picture.
- **Dissolve:** over 0.25-2.5 s the picture changes a lot, no single frame changes much, and the middle frames are blends of the two ends. Its length is measured from 8% to 92% of the blend.
- **Build:** a local change (1-30% of pixels) after 0.25 s of stillness.
- **Still frames:** frames with almost no change (mean difference under 0.6, under 1% of pixels changed).
- **Camera move:** a 2 s window, with no cut inside it, where a sub-pixel pan (phase correlation) or a zoom (0.96-1.04) explains the change. This means at least about 0.5% of the frame per 2 s.
- **Visual check:** every passage was read as a 2 fps overview sheet, and the transition candidates as 12 fps strips. Labels such as "dissolve", "hard cut onto a moving page" and "typed card" come from looking, not from the numbers.

**Ours:**
- The same measures, from the mp4 (ffmpeg to 64x36 grey, 12 fps thumbnails).
- The act JSON `library/src/episodes/ep02-act01.json` for the true join types.
- The transition durations in `library/src/components/*.tsx`.
- Our act is only 200 s, so its passages overlap: cold open 0-90; turn 1 = J "the speck speaks" at 75.67 (65.67-105.67); turn 2 = L, the page turn at 104.78 (94.78-134.78); mid minute 134-194.

**Limits:**
- The detector over-counts cuts in flickering footage (police lights, flares), and counts the first frame of our eased transitions as a cut. For our act I therefore use the JSON as the truth for joins.
- Builds are under-counted in counters and in continuously animated graphics.
- PolyMatter Switzerland's 0-90 thumbnail sheet failed to download; its numbers are measured, but its picture is described from the 4 s whole-video sheet.

**What was kept:** working files only, in `/home/claude/motionstudy/`. The capture files (`MS_*.bin/.jpg`, `MS_scan_*.jpg`, about 110 files) were saved straight to Sam's Downloads by the browser, and my tools cannot delete them there. They can be deleted at any time; nothing of theirs is used in our videos.

## 3. The numbers

### 3a. Per channel (all 4 passages pooled; per 10 s of picture)

| | Vox | Johnny Harris | PolyMatter | Search Party | Phil Edwards | Howtown | **Ours, act 1** |
|---|---|---|---|---|---|---|---|
| Picture measured | 229 s | 230 s | 460 s | 459 s | 459 s | 459 s | 230 s (overlapping passages; 200.6 s act) |
| Hard cuts / 10 s | 2.5 | 2.9 | 1.2 | 3.4 | 2.5 | 1.0 | **0.5 by JSON** (10 cuts in 200 s, 7 of them inside montages) |
| Designed transitions / 10 s (non-cut joins) | 0.1 | 0.2 | 0.4 (dissolves) | ~0 | 0.1 | 0.3 | **1.35** (27 in 200 s) |
| Share of joins that are plain hard cuts | 97% | 93% | 75% | 99% | 96% | 75% | **27% overall, 10% of scene joins** (3 of 30, one invisible) |
| Kinds of join used | cut (+1 push) | cut, whip/blur move | cut, dissolve | cut | cut (+cut onto a moving page) | cut, dissolve, white flash, title fade | **13**: slide 7, match 6, band 3, cut 3, flood 2, draft 2, rgb, prism, block, page turn, lens, iris, dive |
| Dissolve length | none | none | **0.8-2.1 s** for a change of world (0.1-0.5 s inside a ground) | 0.3 s (one) | none | **1.5-2.2 s** (open); 0.25-0.75 s | **0.17-0.53 s** (our blends; match cut 0.65 s nominal) |
| Visible change of a designed join | n/a | 6 frames (whip) | 25-62 frames | n/a | n/a | 6-53 frames | **5-20 frames, median ~9** (slide 13, match 7.5, band 11, flood 8.5) |
| Builds / 10 s (detected) | 0.3 | 0.3 | 0.1 | 0.4 | 0.7 | 0.6 | 0.8 |
| All picture changes / 10 s (cuts + joins + builds) | 2.9 | 3.4 | 1.7 | 3.8 | 3.4 | 1.9 | 2.9 |
| Shot length, median of passage medians | 3.5 s | 2.6 s | 2.6 s | 2.9 s | 2.6 s | 5.3 s | 3.5 s (detector); scenes 6.5 s average |
| Still frames | 38% | **22%** | 47% | 40% | 32% | 37% | **69%** |
| 2 s windows with a visible camera move | 10% | 19% | 21% | 20% | 17% | 13% | 13% (our drift of 3% per shot is mostly below the 0.5%-per-2 s threshold) |
| Longest still stretch | 6.4 s | 5.0 s | 9.9 s | 5.9 s | 3.5 s | **23.9 s** | 5.7 s |
| Cold open, cuts / 10 s | 3.2 | 4.1 | 0.9 / 0.2 | **6.4 / 6.2** | 4.8 / 3.1 | 1.0 / 0.4 | 2.2 joins (1.6 detected cuts) |

### 3b. Per passage (hard cuts / 10 s; shot median; still share; dissolves in frames)

| Passage | Cuts/10 s | Shot med | Still | Notes |
|---|---|---|---|---|
| VX 0-90 | 3.2 | 2.1 s | 38% | host home base, posters pushed, chart builds; 1 vertical split 12.9-13.2 |
| VX 266-306 / 439-479 / 160-220 | 2.5 / 1.8 / 1.9 | 3.0 / 4.8 / 3.9 s | 30-42% | all hard cuts |
| JH 0-90 | 4.1 | 1.4 s | **11%** | spinning handheld 2.6-8.0; blur whip 29.4 (6 f); route draw 41.5-44 |
| JH 321-361 / 872-912 / 600-660 | 3.3 / 2.0 / 1.3 | 1.9 / 3.3 / 4.0 s | 22-34% | card 881.5-885.5; map held 10-17 s with the camera moving |
| PM Banks 0-90 | 0.9 | 2.4 s | 35% | one satellite ground 54.6 s; dissolves of 37, 55, 62 frames |
| PM Banks 93-133 / 349-389 / 280-340 | 0.5 / 1.8 / 4.8 | 2.0 / 2.9 / 0.2 s | 29-64% | dissolve of 62 f (2.1 s) at the turn; 33 f at the next; banknote burst 301.5-305.4 |
| PM Switzerland 0-90 / 163-203 / 535-575 / 681-741 | 0.2 / 0.8 / 0.5 / 0.7 | 4.5 / 2.8 / 3.3 / 1.9 s | 35-60% | dissolves of 26-45 f; one ranked list held 34 s |
| SP Stadiums 0-90 / 85-125 / 563-603 / 440-500 | **6.4** / 1.8 / 3.0 / 1.2 | 0.6 / 2.7 / 0.5 / 3.2 s | 25-41% | bursts at 0-1.2, 69-73.5, 586-591.5 |
| SP Serbia 0-90 / 118-158 / 1045-1085 / 300-360 | **6.2** / 2.0 / 0.5 / 1.0 | 1.2 / 4.8 / 4.3 / 8.4 s | 34-77% | chart and quote held 30 s at 1045-1076 |
| PE AI bubble 0-90 / 109-149 / 437-477 / 241-301 | 4.8 / 2.8 / 1.8 / 1.2 | 1.3 / 2.8 / 4.6 / 2.3 s | 21-43% | handheld field shoot and hands on screens |
| PE Bowling 0-90 / 221-261 / 501-541 / 301-361 | 3.1 / 2.5 / 2.0 / **0.3** | 1.9 / 2.3 / 5.0 / **10.2 s** | 23-61% | interview of 60 s with 2 cuts |
| HT Hibernation 0-90 / 83-123 / 357-397 / 1117-1177 | 1.0 / 1.0 / 0.8 / 1.3 | 5.9 / 2.7 / 6.8 / 4.8 s | 22-51% | dissolves of 37 f and 53 f in the open |
| HT Moon 0-90 / 340-380 / 951-991 / 780-840 | **0.4** / 1.8 / 1.5 / 1.0 | 8.2 / 4.8 / 2.7 / 5.8 s | 2-54% | a 23 s space animation with no cut; chart held 23.9 s |
| **Ours 0-90** | 2.2 joins (8 hard) | 2.6 s | 66% | 13 scene joins of 8 kinds in 90 s |
| **Ours 65.67-105.67** (turn J) | 2.3 joins (5 hard, all in a montage) | 2.2 s | 65% | match, band, block, page turn |
| **Ours 94.78-134.78** (turn L) | 1.5 joins (0 hard) | 4.5 s | 77% | 6 joins of 6 different kinds |
| **Ours 134-194** | 1.8 joins (1 hard) | 7.3 s | 71% | slide, draft, dive, band, match |

### 3c. Our act 1 joins, from the JSON and the code (30 fps)

| Type (component) | Count | Nominal duration in code | Frames of visible change (mean difference over 3) |
|---|---|---|---|
| slide (SlideAcross) | 7 | 0.7 s, slow-out | 10-16 (median 13) |
| match (FocusMatchCut) | 6 | 0.65 s | 6-11 (median 7.5) |
| band (PaperBandWipe) | 3 | 0.75 s | 10-27 |
| cut | 3 | 0 | 1 (160.59 is an invisible continuation) |
| flood (ColourFlood) | 2 | 0.45 + 0.12 + 0.45 s | 8-9 |
| draft (DraftingWipe) | 2 | 0.8 s | 5-6 |
| rgb, prism, block, page turn, lens, iris, dive | 1 each | 0.6-1.1 s | 3-20 |

Because the easing is slow-out, most of each move happens in its first 4-6 frames. Our joins read as quick snaps of about 0.2-0.4 s, not as the 0.7-0.8 s the code gives them.

## 4. Patterns (numbered, with timed examples)

**1. The plain hard cut is the default join.** Vox, JH, Search Party and Phil Edwards make 93-99% of their joins as hard cuts; PolyMatter and Howtown make 75%. No channel used more than three join types in 230 s.
- VX: 266-306, 439-479 and 160-220 are all hard cuts; even a graphic with a counting badge (456-465) arrives on a cut.
- SP Serbia: in 90 s of cold open, 56 joins and not one designed transition.
- PE Bowling 221-261: the move into a patent drawing (232.5) is a hard cut onto a page that is already moving.
- Ours: 3 of 30 scene joins are cuts, with 13 transition types in 200 s; 6 different kinds in the single passage 94.78-134.78.

**2. When they do not cut, they dissolve, slowly, and only to change worlds.**
- PolyMatter Banks: road to satellite at 7.2 (37 frames, 1.2 s); calculator to collage at 38.0 (55 frames, 1.8 s); document to satellite at 53.1 (62 frames, 2.1 s); and the chapter turn itself at 103.9 (62 frames, 2.1 s) into the red-grid chart ground.
- PolyMatter Switzerland: footage to the dark relief map at 543.3 (45 frames, 1.5 s).
- Howtown Hibernation: 41.7 (37 frames, 1.5 s) and 53.2 (53 frames, 2.2 s), chaining silhouette, brain texture, eye and the Vitruvian figure.
- Inside one ground, layer changes dissolve faster: 0.25-0.75 s (PM Switzerland 182-183 and 194-195, where the language map comes and goes).
- Ours: our softest joins take 5-11 visible frames (0.17-0.37 s). Nothing in act 1 dissolves for longer than about 0.5 s.

**3. Motion lives inside the shot, not in the join.** Their pictures move between cuts; ours sit still between moving joins.
- JH cold open: only 11% still frames. Handheld spinning camera 2.6-8.0 s; host handheld throughout; the map at 600-660 held 10-17 s while the camera flies over it.
- Phil Edwards: 23-32% still. Gimbal kayak shots (AI bubble 12-33); hands scrolling a tablet for 28 s (52-80); the camera travelling over a patent page (Bowling 15.5-19.5).
- Search Party: a map pull-back from China to Africa as countries fill (Stadiums 577-586).
- Ours: 69% still frames, the stillest of all seven. Joins carry most of our motion: 27 designed joins in 200 s.

**4. Held grounds that change one build at a time.** All six stay on one ground for 10-35 s while single elements arrive every 2-5 s.
- PolyMatter: 'NUMBER OF BANKS' red-grid chart (106-128, about 22 s); an equation built term by term (315.5-340, about 25 s); 'TARIFF RATE' ranked list, rows lighting one at a time (Switzerland 693.5-727.5, about 34 s).
- Search Party: a map of Serbia where portrait badges pop one by one (300-309) and green tags in pairs (324.5-341); a chart line drawing for about 9 s, then a quote with a highlighter sweep (Serbia 1046.5-1076); stadium icons gathering into an Africa-shaped grid (Stadiums 462-484).
- Howtown Moon: a chart where a line draws on and labels arrive, then held 23.9 s (816-840), the longest still stretch measured.
- Vox: a circle badge whose percentage counts up (456-465); an icon array whose tag steps from 20,000 to 22,000 (204-213).
- Ours: our longest still stretch is 5.7 s (32.7), and our scenes average 6.5 s. Our builds are dense (0.8 per 10 s), but each sits on a ground that stays only 3-11 s.

**5. Turns are a change of world, often with a card held 4-5 s and entered on a hard cut.**
- Search Party, both videos: circuit-line ident, orange S/P card, then the chapter card '/01 …' typing on letter by letter and held about 4.5 s (Stadiums 90-94.5, Serbia 128.5-133). Hard cuts in and out.
- Johnny Harris: a dark bokeh card whose light slowly brightens (luma 44 to 54 over 2.5 s), on screen 881.5-885.5. The 5:31 turn has no card at all; it changes world from a street selfie-walk to archive on black (331-333).
- Howtown: titles fade up word by word and animate their letter spacing ('hi·ber·na·tion' 93-95; 'The Giant Impact Hypothesis' 347-349.5; 'The Synestia Hypothesis' over a spinning disc, 956.5-966).
- Phil Edwards: a full-frame logo acts as the card ('Bowlero', 510.5-515.5), and typed titles in a document ('FUNNY BUSINESS', AI bubble 49-51.5 and Bowling 57-60).
- PolyMatter: no card; the turn is a 2 s dissolve into the chart ground (103.9) or into the map (543.3).
- Ours: our turns use designed transitions (J at 75.67 is a match cut; L at 104.78 is a page turn).

**6. Rhythmic bursts as punctuation: short, rare, then back to calm.**
- Search Party Stadiums: a stutter zoom on a stadium, 10 cuts at 0.125 s (0-1.2); a stadium montage of 13 cuts at 0.17-0.4 s (69.2-73.5); aerials at 0.54 s (586.4-591.5).
- PolyMatter Banks: banknote macros changing every 4-5 frames (0.16 s), 25 cuts in 301.5-305.4.
- JH: a strobe of 5 cuts at 0.25 s (51.1-52.1).
- Each burst lasts 1-5 s, at most once a passage.
- Ours: FootageMontage runs at 1.8-2.4 s a picture (A 0-9.62; J 75.67-86.37). It is a montage, but not a burst.

**7. A home base the picture keeps returning to.** The host shot (Vox, JH, SP, PE) or the hosts' two-shot (Howtown) returns every 10-20 s and lets every graphic be short.
- VX 0-90: host at 0, 35, 72.
- SP Serbia: host at 1.5, 6.5, 29.5, 42, 52.5, 74.5.
- PE: host at the desk between every 1-3 inserts.
- Ours: we have no host. Our nearest home base is the recurring speck plate (A, J), which comes back once.

**8. The flash is a single accent.**
- Howtown: a white flash into running silhouettes (Hibernation 44); a 6-frame white burst into the synestia (Moon 951.5); a 23-frame burst into a comic panel (Hibernation 390.5).
- About one per video, used where the story jumps.
- Ours: none in act 1. Our one designed "accent" (the LW fill and glow at 90.85) is inside a shot.

**How marks and labels animate (across the 40 passages):**

| Mark | Example and timing |
|---|---|
| Pin or icon pop | Arrives in 3-6 frames with no visible ease or overshoot, in cascades of one per 0.5-1 s (SP badges 300-309; Africa grid 462-484) |
| Line draw | 2.5 s for a route (JH 41.5-44); up to about 9 s for a chart line (SP Serbia 1046.5-1056); Howtown chart 816-818 |
| Typed text | Letter by letter over 2-4 s (SP chapter cards; PE '=SUM(' and 'FUNNY BUSINESS') |
| Highlighter sweep | Over a quote (SP 572-577); line by line down a document (PE 241-265, beside the host) |
| Counter | Counting % in a badge (VX 456-465); '$0 BILLION' figures (PM 555-565) |
| Bar rise | One bar rises in about 1 s after the grey bars are in place (VX 197.5-198.5) |
| Title fade | Fade up word by word, 1-2 s (HT) |

Exits are almost always the cut itself. Elements rarely leave on their own; the shot ends. Ours: entrances are 0.6-0.9 s slow-out with a 28 px rise (`motion.ts` reveal/rise), and exits run 1.35x faster. Theirs are shorter (pop) or much longer (draw, type).

**Turns against inside chapters.** Inside chapters the six cut, and they move the camera within the shot or hold a ground and build. At turns they do one of three things:
- **card:** a held 4-5 s title card (SP, JH, HT, PE);
- **slow dissolve:** 1.5-2 s (PM, HT);
- **change of world:** on a plain cut (JH 5:31, PE).

A turn is never a flurry of different transitions. Cut density near turns is the same as or lower than inside chapters (SP 85-125: 1.8 per 10 s, against 6.4 in the cold open).

## 5. One line per video

| # | Video (id, length, views, age) | What it shows about motion |
|---|---|---|
| VX | The paradox of Latino ICE agents (X9hUgEy__ZE, 10:24, 165K, 7 days; History Can't Hide series) | All hard cuts. The host is the home base; posters get slow pushes; cream-paper graphics are held 5-10 s and change by one build (badge counter, one rising bar). |
| JH | China's Dirty Money Problem, Explained (nAFw5i39m9I, 33:18, 4.5M, 7 months) | The busiest camera: 11% still in the open, a spinning handheld, a blur whip into texture, letterboxed inserts, a breathing chapter card, map flights. |
| PM1 | How America's 4,488 Banks Work (Jz5L3X453Jw, 16:04, 212K, 4 months) | Few cuts; one satellite ground for 54.6 s; 1.2-2.1 s dissolves between worlds; red-grid chart and equation held 22-25 s; one 4 s banknote burst. |
| PM2 | Can Switzerland Stay Neutral? (Y2v6rAK6pZs, 17:30, 115K, 6 months) | The calmest PolyMatter: 0.2 cuts per 10 s in the open; a dark relief map that changes by dissolving layers; a ranked list held 34 s. |
| SP1 | Why China is building stadiums everywhere (5xdAfzCPGps, 12:45, 475K, 3 months) | Fast open (6.4 cuts per 10 s) made of bursts between map holds; ident, then a typed chapter card held about 4.5 s; map pull-back while countries fill. |
| SP2 | The surreal power of Serbian football fans (tQq1UN0x9ao, 31:12, 522K, 2 weeks) | A host-and-footage open of 56 hard cuts; the same ident and card; dark maps where badges pop one by one; a chart and quote held about 30 s. |
| PE1 | The real AI bubble (difPlwouuPY, 14:21, 199K, 1 month) | A desk host and a field shoot (kayak gimbal); hands on screens; a split screen with document lines highlighting; no designed transitions. |
| PE2 | Why bowling alleys are replacing pins with strings (vhjp--rA9ho, 17:19, 844K, 4 months) | Hard cuts onto pages that are already moving; a full-frame logo used as the card; a 60 s interview with 2 cuts (the calmest passage measured). |
| HT1 | Triggering hibernation in humans (Cm00TFrmQRs, 26:24, 981K, 2 months) | A composited photo-collage world built over 20 s with no cut; 1.5-2.2 s dissolves; a title that splits into syllables; a white flash as the accent. |
| HT2 | The Moon's origin story doesn't add up (ghW7BEC0byg, 20:57, 1.3M, 8 months) | A 23 s space animation with no cut; hypothesis titles fading up; a disc that turns constantly (2% still); a chart held 23.9 s. |
| Ours | WCL-E02 act 1 v4 (200.6 s) | 30 scene joins of 13 kinds; joins land in 5-20 frames; 69% still frames; longest hold 5.7 s; turns made with designed transitions. |

## 6. What this means for us (options for Sam to pick; none is a rule yet)

Each option gives what it would mean, a limit for the calm version, which of our pieces already do it, and what would need building.

**A. Hard cut as the default join inside chapters; designed transitions only at turns.**
- **Meaning:** most scene joins become plain cuts.
- **Calm limit:** at most one designed transition per 30-40 s, and none inside a chapter unless it carries a story move (into an eye, into a page).
- **Already have:** `transitionIn: "cut"` in Episode.tsx, and the cut-like `lens` (LensSettle, 0.7 s).
- **To build:** nothing. It is a choice of what goes in the act JSON.
- **For act 1:** 30 designed joins would become about 6-8, with about 22 cuts.

**B. A slow dissolve for a change of world (PolyMatter and Howtown).**
- **Meaning:** a plain crossfade of 0.8-2.0 s, linear or gentle in-out, with no blur, scale or colour.
- **Calm limit:** only between two worlds (footage to diagram ground, chapter into chart), 1-3 per act, never between two shots of the same world.
- **Already have:** FocusMatchCut (`match`) blends, but in 0.65 s with scale and focus pull; FlashFrame, LightLeak and ColourFlood are not plain dissolves.
- **To build:** a small `dissolve` transitionIn in Episode.tsx, using the frozen previous shot (as the other transitions do) with `durSec` 0.8-2.0.

**C. Held grounds of 10-25 s that change one build at a time.**
- **Meaning:** one map, chart, page or plate stays while single elements arrive every 2-5 s (pins, a line drawing, a highlighted row, a counting number).
- **Calm limit:** at most 25 s on one ground; at least 2 s between builds; one build at a time.
- **Already have:** BuildUpMap, LayerStage, PageStage, TravellingMap, ObjectStory, MinimalDataChart, WhatWeKnow, EngravingPlate flaps, TimelineRail; `reveal`/`lock`/`snap` in motion.ts; YearCounter for counters.
- **To build:** nothing. Beats can simply be given longer.

**D. Visible motion inside the shot instead of in the join.**
- **Meaning:** a camera that travels over a page or map at a visible but slow speed, and photos given depth.
- **Calm limit:** one move per shot, eased, no faster than about 2% of frame width per second; no handheld shake.
- **Already have:** TravellingMap (fly and tilt), EarthFlyIn, Photo25D, ParallaxCutout, ZoomNest, CutOnAction (TRN-010) for cutting into a page already moving (Phil Edwards' patent drawings).
- **The catch:** motion.ts `drift()` caps the push at 3% per shot, and most of that is below what the eye picks up (our camera move is measurable in only 13% of 2 s windows).
- **To build:** a separate `travel()` helper (pan or push of 5-15% over a shot, same sine easing). It would leave `drift` and its cap untouched.

**E. A held chapter card on a hard cut, with typed or word-by-word text (Search Party and Howtown).**
- **Calm limit:** 3-5 s on screen, hard cut in and out, text typing over 1.5-3 s or fading word by word; one per chapter.
- **Already have:** ChapterSlate (VIS-007; the 'cue' variant is the series card), KineticLine, LetterDrop, KeywordPanel.
- **To build:** possibly only a typing or letter-spacing option on ChapterSlate cue, if Sam wants the SP or HT feel.

**F. One short rhythmic burst per act, then calm.**
- **Calm limit:** 1-4 s, 0.3-0.5 s per picture, real sources only, at most once per act, then a hold of at least 6 s.
- **Already have:** FlashMontage (TRN-016, 0.3 s flashes over a held hero picture); FootageMontage (1.5-3 s per clip; too slow for a burst).
- **To build:** perhaps a 'burst' option in FootageMontage (0.3-0.5 s per clip, no per-clip push).

**G. A single white flash or burst as the act's accent (Howtown).**
- **Calm limit:** 4-6 frames, once per act at most, only on a jump in the story; never on data.
- **Already have:** FlashFrame (`flash`), LightLeak (TRN-024).
- **To build:** nothing.

**H. A smaller transition palette per act.**
- **Meaning:** pick 2-3 join kinds per act (for example cut, dissolve and one series signature such as the page turn or the band) instead of 13.
- **Calm limit:** no single passage of 40 s uses more than 2 kinds.
- **Already have:** all 26 `transitionIn` kinds in Episode.tsx.
- **To build:** nothing. It is a selection, which Sam may want as a director preference.

**I. Let entrances be either a quick pop or a slow draw, not always 0.75 s.**
- **What they do:** pins pop in 3-6 frames; lines and type draw over 2-9 s. Ours are mostly 0.6-0.9 s slow-out rises.
- **Calm limit:** pops only for small marks (pins, badges); draws at most 3 s for routes and labels, longer only for chart lines.
- **Already have:** `snap()` (0.4-0.8 s), RayFollow and TravellingMap line draws, LineBoil for drawn lines.
- **The catch:** a pop under 0.4 s falls outside the current `snap`/`reveal` ranges, so it would need a new option there. That is a change in motion.ts, so it is for Sam to decide.

## 7. Sources

**Videos:**
- https://www.youtube.com/watch?v=X9hUgEy__ZE
- https://www.youtube.com/watch?v=nAFw5i39m9I
- https://www.youtube.com/watch?v=Jz5L3X453Jw
- https://www.youtube.com/watch?v=Y2v6rAK6pZs
- https://www.youtube.com/watch?v=5xdAfzCPGps
- https://www.youtube.com/watch?v=tQq1UN0x9ao
- https://www.youtube.com/watch?v=difPlwouuPY
- https://www.youtube.com/watch?v=vhjp--rA9ho
- https://www.youtube.com/watch?v=Cm00TFrmQRs
- https://www.youtube.com/watch?v=ghW7BEC0byg

**Ours:**
- `toolkit/library/out/WCL-E02-act01_v4_1080.mp4`
- `toolkit/library/src/episodes/ep02-act01.json`
- `toolkit/library/src/episodes/Episode.tsx`
- `toolkit/library/src/motion.ts`
- `toolkit/library/src/components/*.tsx`

**Working files and per-video notes (study use only):**
- `/home/claude/motionstudy/notes.md`
- `/home/claude/motionstudy/analyze.py`
- `/home/claude/motionstudy/out/*.json`
