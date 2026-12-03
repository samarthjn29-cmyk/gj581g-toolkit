# Channel grammar: how the six channels build a frame, measured (3 Dec 2026)

Sam, 3 Dec 2026: "It's better to write the rules which imitates the channel structure which we are trying to achieve. Check your rules again and make them full proof." The six channels (Vox, Johnny Harris, PolyMatter, Search Party, Phil Edwards, Howtown) are "the guiding light which you shall follow always".

This page is the reference for every look decision. It says **what the channels do**, with numbers, so a shot is planned by copying their structure and checked against their shares. It is not a list of things to avoid. Every example below is a channel frame (channel, video, time). Nothing of theirs goes into our videos; we copy the structure, never the pictures.

## How it was measured (and how far to trust it)
- **Frames:** frame sheets sampled every 2 s, made silently for the 3 Dec sound study (PolyMatter, Search Party, Phil Edwards, Howtown: 2 videos each, an opening and one or two later passages) and the 3 Dec motion study (Vox), plus the 21 Nov Johnny Harris sound-study sheets (3 videos). Sponsor reads left out. No audio was played.
- **Sample:** 688 frames from 12 videos: Vox 108 (1 video: *History Can't Hide*, X9hUgEy__ZE), Johnny Harris 131 (3 passages: nukes cold open, Switzerland, ocean fleets), PolyMatter 134 (College, ITwNiZ_j_24; New Car, QEVTeJtzJFo), Search Party 136 (Olympics, VpMgn0S3QOE; Serbian fans, tQq1UN0x9ao), Phil Edwards 86 (Street View, Jp2Qgw44MsA; 90s, kV42fuPGaXk), Howtown 93 (Brain rot, tdIUMkXxtHg; Horses' toes, uGabaaJ2r7k).
- **Method:** each frame classified by eye by one coder: shot type, ground, strong saturated accent (yes/no). Talking heads (host to camera, interviews, video calls: 115 frames, pooled 17%) are reported apart, because we have no presenter; all shares below are **without** them (571 frames). Colour metrics were computed on the same frames with `colour-range-check.py`'s own maths.
- **Limits:** one Vox video; Johnny Harris's sample is weighted to a 3D-simulation cold open (that is why his "mechanism" share is 54%); openings are over-represented; shares carry roughly ±8 points of sampling error per channel. Where a frame sample had no example, the earlier studies (POLYMATTER_SEARCHPARTY, PHILEDWARDS_HOWTOWN, BACKGROUNDS, VOX/JH TEXTURE) supply it and are cited as "study".
- **Data:** every classified frame is in `scripts/data/channel_frames_2026-12-03.csv`; the bands the checks use are in `scripts/data/channel_grammar_bands.json`; the working scripts in `scripts/data/grammar_study/`.

**Pooled** = the mean of the six channels' shares (each channel weighted equally). **Band** = pooled ±15 points. A share outside the band but inside one channel's own range is allowed with a WARN: the plan names the channel it imitates.

## 1. The frame, by shot type: ground / middle / front

Ground shares are % of that shot type's frames (all channels pooled; n = frames).

### Document or page (n = 41; pooled 8% of screen time, band 0-23)
A document sits as the channels place it. **Ground:** the page itself fills the frame 49%; the page on a paper sheet or desk 24%; over footage 12%; on a black panel 7%. **Middle:** the real page at its own shape, crisp and readable, often pushed in to one line; a small round inset of the speaker may sit at a corner (Phil Edwards). **Front:** one or two words marked with a flat highlighter or a drawn ring on the spoken phrase; the phrase may lift to a chip on a leader while a thin drawn line ties it to its subject.
- Howtown, *Brain rot*, 1:14-1:16: the 1858 newspaper fills the frame, yellow on two phrases, a drawn telegraph pole across the page.
- Vox, *History Can't Hide*, 3:06-3:08: the proclamation fills the frame; a hand-drawn yellow ellipse lands on one line.
- Phil Edwards, *90s*, 8:42-8:52: real web pages fill the frame with the host in a round inset; Search Party, *Serbian fans*, 0:04-0:06: the search page, one phrase highlighted.

### Person or portrait (n = 21; pooled 4%, band 0-19)
A person appears as the channels show people. **Ground:** the person's own footage or photo, full frame, 86%; a period photo 14%; on a card over a blurred copy of the same photo (study: Search Party, *Trump corruption*, 3:28). **Middle:** the face, large. **Front:** a name in a slash chip or pill at the lower left, or a round badge on a map; no invented portraits.
- Search Party, *Serbian fans*, 1:10: the president's footage, "/ Aleksandar Vučić" slash chip.
- Search Party, *Olympics*, 0:20-0:22: the mayors on stage, name pills under each.
- Phil Edwards, *90s*, 8:54-8:58: a period photo of one person, full frame.

### Place (n = 69; pooled 10%, band 0-25)
A place is shown as itself. **Ground:** its own footage or photo, full frame, 100% (drone, street, interior). **Middle:** nothing added, or one marker. **Front:** a date stamp, a big place name, or one coloured marker on the thing that matters.
- PolyMatter, *New Car*, 9:50-9:54: aerial highway, one orange marker on a car.
- Search Party, *Serbian fans*, 1:04-1:08: aerial of the crowd with "Dec 28th, 2024" top-left.
- Search Party, *Olympics*, 8:02-8:04: city footage, "London" / "Rio De Janeiro" set large.

### Map (n = 39; pooled 6%, band 0-21; map or satellite frames pooled 13%)
A map is the stage. **Ground:** a flat designed map 64% (ultramarine and white, dark teal, dark grey) or a satellite / 3D terrain 33%. **Middle:** fills on the countries or region in the story, a route. **Front:** pill labels, counters, a ring on the place; one build per beat while the camera drifts.
- Search Party, *Olympics*, 0:40-0:58: flat blue-and-white world; host cities fill green and red one by one with pill labels.
- PolyMatter, *College*, 1:08-1:20: satellite of the US; yellow and red count rings land on the states.
- Johnny Harris, *Switzerland*, 11:06-11:12: 3D terrain, a red route drawn along the valley with the altitude.
Maps return within a video when the story has places (Search Party 0:38 and 8:06; Phil Edwards 0:28 and 1:24). In the Vox and Howtown samples no map appeared.

### Data or chart (n = 67; pooled 11%, band 0-26)
Data is built in front of the viewer. **Ground:** over its own darkened footage 36% (PolyMatter); on cream paper 34% (Vox); a saturated colour field **with a grid** 27% (PolyMatter red, Search Party black grid); a black panel (study: Search Party rounded panel). **Middle:** the chart or number, one series at a time. **Front:** the one value that matters, in the accent, landing on its beat; a small source line.
- PolyMatter, *College*, 0:46-1:04: red field with a fine grid, a gold line draws left to right, end value called out.
- Vox, *History Can't Hide*, 7:37-7:45: cream paper, a red ring gauge counts up around a badge.
- PolyMatter, *New Car*, 0:02-0:16: white icons and a ring gauge over the landscape footage, "84%", then a count pair.

### Quote or text (n = 15; pooled 3%, band 0-18)
Words stand on their own panel. **Ground:** a near-black panel 60%; the page or screen they come from 27%; an art plate 13%; over the defocused photo they belong to (study: PolyMatter, *New Car*, 10:32). **Middle:** the headline or quote. **Front:** one phrase in a colour box.
- Search Party, *Serbian fans*, 17:37-17:53: "Freedom House Report Downgrades Serbia to 'Partly Free'" on near-black, the phrase in red.
- Phil Edwards, *90s*, 9:00-9:04: the real comment, full frame.
- Howtown, *Brain rot*, 0:30-0:32: "brainrot" set over the brain plate.

### Mechanism, diagram or simulation (n = 82; pooled 15%, band 0-30)
A mechanism is drawn or simulated in its world. **Ground:** a satellite / 3D world 48% (Johnny Harris simulation); paper or parchment 24% (Howtown, Phil Edwards); its own footage 17% (drawing over the real thing). **Middle:** one diagram held while it builds a piece per sentence. **Front:** the one part that acts, lit in colour.
- Howtown, *Horses' toes*, 6:20-6:34: engraved horses on parchment, one species added per sentence.
- Johnny Harris, *nukes*, 0:38-1:26: the blast simulated over a satellite city, one stage per line.
- Phil Edwards, *90s*, 16:25-16:41: a hand-drawn notebook diagram beside the host.

### Object (n = 44; pooled 10%, band 0-25)
A real object is shown as a thing in the hand or under light. **Ground:** a real tabletop or paper 39%; a black panel or round window 34%; a plain light field 14% (Howtown); a collage of related things 7%. **Middle:** the object large, often in a hand. **Front:** one outline or label.
- Phil Edwards, *Street View*, 0:04-0:24: hands on a real tablet on a real table, top-down.
- Howtown, *Horses' toes*, 11:42-11:52: pollen micrographs in a round window on black.
- Howtown, *Brain rot*, 0:14-0:20: a phone in a black-and-white hand on pale grey, the app in colour.

### Footage, modern (n = 154; pooled 26%, band 11-41)
Present-day footage runs full frame. **Ground:** itself 93%; a wall of clips 7%. **Front:** a date line, a source tag, at most one chip.
- Search Party, *Serbian fans*, 0:08-0:28: stadium flares, full frame, cut every 2 s.
- PolyMatter, *New Car*, 0:46-0:54: a truck in a wheat field, one long move.
- Howtown, *Brain rot*, 0:40-0:56: a wall of phone clips.

### Footage or photo, archival (n = 33; pooled 6%, band 0-21)
Archive keeps its own shape and colour. **Ground:** full frame 61%; framed or pillarboxed on black 39%. **Front:** a "/1984" year stamp top-left (Search Party).
- Search Party, *Olympics*, 0:32-0:34: archive with "/1988" and "/1984" stamps.
- Johnny Harris, *nukes*, 1:46-2:08: archive inside a screen frame on black.
- Phil Edwards, *90s*, 15:57-16:17: a 1970s commercial, full frame, untinted.

### Title or turn card (n = 6; pooled 1%, band 0-16)
A turn is marked briefly: a date over footage (Search Party, *Olympics*, 0:08, "SEPTEMBER 2017"), a year over a collage (Howtown, *Brain rot*, 0:02-0:04, "2022"), a title on black (Phil Edwards, *Street View*, 1:18-1:20).

## 2. The act: mix, holds and colour

| Measure | Channels (pooled; range by channel) | What our act matches | Checked by |
|---|---|---|---|
| Ground family PICTURE (map, satellite, footage, photo, blur, collage, art) | 66% (41-89) | 51-81% of screen time | ground-mix-check |
| PAPER (sheet, desk, page filling the frame) | 20% (0-50) | 5-35% | ground-mix-check |
| FIELD (flat colour, with or without grid; theme canvas) | 4% (0-11) | 0-19%, one shot at a time | ground-mix-check |
| BLACK panel | 9% (0-20) | 0-24% | ground-mix-check |
| Each shot's ground is one the channels use for its type (section 1) | | every shot | ground-mix-check |
| A picture ground is a real, registered picture ("own footage/photo", "map", "collage of real sources" as the coder saw them: the picture fills the frame) | how every channel frame was classed | the ground names an Active 11_Sources / 9_Maps row and its file (not a texture, not a flat image); a collage counts as PICTURE only with 3+ sources covering half the frame; our own paper or colour stock never counts; an override (`shotType` / `groundClass`) carries its reason and is listed | ground-mix-check, shot-mix-check (added (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md)) |
| Ground changes a minute | 4.4 (PolyMatter 1.4 ... Phil Edwards 7.6) | 1.4-7.6 | ground-mix-check |
| How long one ground holds | median 10 s (Phil Edwards, Howtown 4 s; PolyMatter 18 s) | a held ground changes by builds, not cuts | Director plan |
| Shot types (table B) | see section 1 | each inside its band | shot-mix-check |
| Shot types used in a sample | 6-10 of 11 | at least 5 | shot-mix-check |
| Strong accent (by eye) | 36% of frames (22-55) | at least 25% (metric: accent >= 30) | colour-range-check |
| Map or satellite frames | 13% (0-43) | when the act names places, a map carries them and returns | Director plan |
| Talking heads | 17% (0-31) | none (no presenter); their time goes to the shot types above | - |

### Colour, measured (colour-range-check maths on the channel frames)
| channel | frames | median light-to-dark spread (L*) | median accent (95th pct chroma) | frames with accent >= 30 | frames the check flags dull | true darks (L* < 12) |
|---|---|---|---|---|---|---|
| Vox | 108 | 67 | 23 | 32% | 35% | 5.3% |
| Johnny Harris | 131 | 61 | 24 | 29% | 31% | 22.7% |
| PolyMatter | 134 | 67 | 31 | 51% | 17% (6-7% after the field fix) | 7.5% |
| Search Party | 136 | 69 | 36 | 68% | 16% | 19.3% |
| Phil Edwards | 86 | 63 | 21 | 12% | 28% | 3.0% |
| Howtown | 93 | 57 | 21 | 25% | 51% | 3.6% |
| all | 688 | 65 | 26 | 39% | 28% | 10.2% |

What this means: the channels' frames hold a wide light-to-dark range (spread about 65 L*); colour comes in a quarter to two-thirds of frames as one strong accent. Howtown and Phil Edwards are earthier (parchment, archive left dull on purpose, PE3 description); PolyMatter and Search Party are the vivid end. Sam asked for vivid ("I don't think none of the 6 channels use dull colors"), so our act gate sits at the vivid end: dull frames at most 15% of the act (PolyMatter 6-7%, Search Party 9-22%), accent in at least 25% of frames, all three brightness bands. A saturated field with little light-to-dark range (PolyMatter's red chart field) is vivid, not flat. The other checks measured on the same frames: ground-flat-check flags 5% of channel frames PLAIN and frame-fill-check 7% SPARSE (most of them Johnny Harris's space shots), so our zero-PLAIN / zero-SPARSE gates are within two look-sheet tiles of the channels.

## 3. The grammar rules (imitation, each measured and checked)
1. **A document sits as the channels place it:** the page fills the frame or lies on a real sheet or desk (73% of their document frames), crisp; one phrase marked. *(ground-mix-check: DOC on PAGE/PAPER/FTG/BLK)*
2. **A place is shown by its own footage or photo, full frame** (100%), with at most a date stamp, a name or one marker. *(ground-mix-check)*
3. **Data is built on footage, cream paper, or a saturated field with a grid** (36 / 34 / 27%), one value landing per beat. *(ground-mix-check: DAT on FTG/PAPER/GRID)*
4. **Words stand on a near-black panel or on the page they come from** (60 / 27%). *(ground-mix-check: TXT on BLK/PAGE)*
5. **A mechanism is drawn in its world:** on its satellite or 3D world, on parchment or paper, or over its own footage; one diagram held, a piece per sentence. *(ground-mix-check: MEC)*
6. **An object is a thing in the hand or under light:** on a real tabletop or paper, or in a window on black. *(ground-mix-check: OBJ)*
7. **Pictures carry the act:** 51-81% of screen time on picture grounds; paper 5-35%; a colour field at most 19%, one shot at a time. *(ground-mix-check)*
8. **The act's shot types sit where the channels' do** (section 1 bands); at least 5 types. *(shot-mix-check)*
9. **Colour as the vivid channels use it:** real darks and lights, a strong accent in at least a quarter of frames, at most 15% dull frames. *(colour-range-check)*
10. **Every shot has a reference pair:** the closest channel frame from section 1 is named, and the shot passes only if it would sit in that channel's video. *(DESIGNER.md reference pair; preflight requires the column)*

## 4. How a builder uses this
- Plan: for each shot pick its type, then copy the ground / middle / front of that type from section 1, naming the example it follows. Use the shot's own real material (our sources), never the channel's.
- When the act's grammar check WARNs, the plan says which channel the act imitates there (e.g. "object 26%: Howtown, 31%").
- When a new rule is needed, it is written as: "the channels do X (measured), we do X within band Y, checked by Z" (WORKFLOW_GUARDS meta-rule).

## Appendix: the measured tables

### A. Talking heads among all frames
| | VX (n=108) | JH (n=131) | PM (n=134) | SP (n=136) | PE (n=86) | HT (n=93) | **pooled** |
|---|---|---|---|---|---|---|---|
| talking head (host/interview) | 31 | 19 | 0 | 21 | 12 | 23 | **17** |

### B. Shot types (% of frames, talking heads removed)
| | VX (n=75) | JH (n=106) | PM (n=134) | SP (n=108) | PE (n=76) | HT (n=72) | **pooled** | range |
|---|---|---|---|---|---|---|---|---|
| document/page | 12 | 2 | 4 | 4 | 14 | 14 | **8** | 2-14 |
| person/portrait | 12 | 0 | 0 | 8 | 4 | 0 | **4** | 0-12 |
| place | 0 | 8 | 33 | 7 | 8 | 3 | **10** | 0-33 |
| map | 0 | 7 | 6 | 14 | 12 | 0 | **6** | 0-14 |
| data/chart | 28 | 0 | 28 | 6 | 0 | 3 | **11** | 0-28 |
| quote/text | 0 | 0 | 0 | 9 | 4 | 3 | **3** | 0-9 |
| mechanism/diagram/sim | 0 | 54 | 0 | 0 | 12 | 22 | **15** | 0-54 |
| object | 0 | 1 | 1 | 0 | 26 | 31 | **10** | 0-31 |
| footage, modern | 44 | 16 | 29 | 44 | 3 | 22 | **26** | 3-44 |
| footage/photo, archival | 3 | 12 | 0 | 6 | 14 | 0 | **6** | 0-14 |
| title/turn card | 1 | 0 | 0 | 1 | 3 | 3 | **1** | 0-3 |

### C. Grounds (% of frames, talking heads removed)
| | VX | JH | PM | SP | PE | HT | **pooled** | range |
|---|---|---|---|---|---|---|---|---|
| map | 0 | 1 | 0 | 14 | 12 | 0 | **4** | 0-14 |
| satellite/terrain | 0 | 42 | 6 | 0 | 0 | 0 | **8** | 0-42 |
| own footage/photo, full frame | 59 | 38 | 83 | 67 | 25 | 14 | **47** | 14-83 |
| place/period photo | 0 | 0 | 0 | 0 | 4 | 3 | **1** | 0-4 |
| blurred/toned own photo | 0 | 0 | 0 | 0 | 0 | 0 | **0** | 0 (study examples only) |
| collage of real sources | 4 | 0 | 0 | 0 | 0 | 19 | **4** | 0-19 |
| art/illustration scene | 0 | 0 | 0 | 0 | 0 | 8 | **1** | 0-8 |
| paper sheet/desk | 35 | 0 | 0 | 0 | 38 | 21 | **16** | 0-38 |
| page/screen fills the frame | 3 | 0 | 1 | 5 | 12 | 8 | **5** | 0-12 |
| colour field with grid/pattern | 0 | 0 | 10 | 5 | 0 | 0 | **2** | 0-10 |
| flat colour, plain | 0 | 0 | 0 | 0 | 1 | 11 | **2** | 0-11 |
| black/near-black panel | 0 | 20 | 0 | 10 | 8 | 15 | **9** | 0-20 |

### D. Ground families (% of frames, talking heads removed)
| | VX | JH | PM | SP | PE | HT | **pooled** | range |
|---|---|---|---|---|---|---|---|---|
| PICTURE | 63 | 80 | 89 | 81 | 41 | 44 | **66** | 41-89 |
| PAPER | 37 | 0 | 1 | 5 | 50 | 29 | **20** | 0-50 |
| FIELD | 0 | 0 | 10 | 5 | 1 | 11 | **4** | 0-11 |
| BLACK | 0 | 20 | 0 | 10 | 8 | 15 | **9** | 0-20 |

### E. Strong accent (by eye, all frames)
VX 39, JH 44, PM 33, SP 55, PE 24, HT 22; pooled **36**.

### F. Ground by shot type
| shot type | n | grounds (% of that type) | channels (frames) |
|---|---|---|---|
| document/page | 41 | page fills frame 49, paper/desk 24, own footage 12, black 7, art 5, collage 2 | PE 11, HT 10, VX 9, PM 5, SP 4, JH 2 |
| person/portrait | 21 | own footage 86, period photo 14 | SP 9, VX 9, PE 3 |
| place | 69 | own footage 100 | PM 44, JH 9, SP 8, PE 6, HT 2 |
| map | 39 | map 64, satellite 33, black 3 | SP 15, PE 9, PM 8, JH 7 |
| data/chart | 67 | own footage 36, paper 34, colour field with grid 27, black 3 | PM 37, VX 21, SP 7, HT 2 |
| quote/text | 15 | black 60, page fills frame 27, art 13 | SP 10, PE 3, HT 2 |
| mechanism/diagram/sim | 82 | satellite 48, paper 24, own footage 17, black 5, flat 4, art 2 | JH 57, HT 16, PE 9 |
| object | 44 | paper/desk 39, black 34, flat 14, collage 7, photo 5, footage 2 | HT 22, PE 20, PM 1, JH 1 |
| footage, modern | 154 | own footage 93, collage 7 | SP 47, PM 39, VX 33, JH 17, HT 16, PE 2 |
| footage/photo, archival | 33 | own footage 61, black 39 | JH 13, PE 11, SP 7, VX 2 |
| title/turn card | 6 | footage 33, black 33, collage 33 | PE 2, HT 2, SP 1, VX 1 |

### G. Ground hold and change
| channel | median hold of one ground class (s) | longest (s) | ground changes a minute | map or satellite frames |
|---|---|---|---|---|
| Vox | 8 | 26 | 5.1 | 0% |
| Johnny Harris | 11 | 54 | 3.8 | 43% |
| PolyMatter | 18 | 88 | 1.4 | 6% |
| Search Party | 14 | 82 | 2.0 | 14% |
| Phil Edwards | 4 | 24 | 7.6 | 12% |
| Howtown | 4 | 16 | 6.6 | 0% |
| pooled | 10 | | 4.4 | 13% |
"Hold" counts the ground class, so a run of different footage clips counts as one footage ground; it overstates holds on footage-heavy channels.

## Keeping this rulebook current (Sam, 3 Dec 2026: "How will you make sure that the rulebook will stay up to date?")
1. **Dated bands.** `scripts/data/channel_grammar_bands.json` carries `measured_on` and `max_age_days` (35; refreshed monthly). Preflight prints the age on every run and WARNs when it is stale; a stale rulebook is refreshed before the next Gate 2 sign-off.
2. **Refresh monthly (scheduled task "Channel grammar monthly refresh", 5th of each month, 14:57 IST) and after any new channel study:** sample the six channels' newest videos (2 per channel, recent first; top up the thin samples first: Vox has 1 video, Johnny Harris leans on one 3D cold open), classify frames with the same method (`scripts/data/grammar_study/`), add them to `channel_frames_<date>.csv`, and recompute the bands, weighting the last 12 months of uploads double (the channels change their looks by era: PolyMatter's data ground went from light-grey tiles in 2019 to saturated red in 2026).
3. **Changes go to Sam as a diff, never silently:** a table of every band that moved by 5 points or more, with the frames behind it. On his approval the new bands file replaces the old (the old one is kept as `channel_grammar_bands_<date>.json`), this file's tables are updated, and the rules audit is re-run on every rule file for lines the new bands contradict.
4. **Sam's notes feed it too:** a frame Sam rejects that passed the checks means a band or a check is missing; it is added as "the channels do X (measured), we do X within band Y, checked by Z" in the same turn.
5. **The reference library** (`/home/claude/reflib`, built by `scripts/ref-library-build.py` from the study frame sheets; a copy as `REF_frames.zip` in G: Video Reference Library) is rebuilt with every refresh, so the pair sheet always draws from the newest measured frames.
6. **Motion and sound** join as their studies finish (motion and transitions study, 3 Dec; sound rules in SOUND.md), measured the same way.


## Joins and motion (measured 3 Dec 2026; Sam: "Follow the channels (Recommended)"; adopted "Held backgrounds, Camera travel, Pops and draws, Turn cards + 1 burst")
Study: styles/MOTION_TRANSITIONS_SIX_CHANNELS_2026-12-03.md (10 new videos, 4 passages each, against WCL-E02 act 1).
| | Vox | JH | PolyMatter | Search Party | Phil Edwards | Howtown | band for us |
|---|---|---|---|---|---|---|---|
| joins that are plain hard cuts | 97% | 93% | 75% | 99% | 96% | 75% | >= 75% |
| kinds of join | 1-2 | 2 | 2 | 1 | 1-2 | 3-4 | <= 4 (cut counts) |
| designed transitions / 10 s | 0.1 | 0.2 | 0.4 (dissolves) | ~0 | 0.1 | 0.3 | <= 1 per 30 s, at turns only |
| dissolve length | - | - | 0.8-2.1 s | - | - | 1.5-2.2 s | 0.8-2.2 s, 1-3 per act, only to change worlds |
| still frames | 38% | 22% | 47% | 40% | 32% | 37% | 22-47% |
| longest held ground | - | - | 22-34 s | maps held | - | 23.9 s | at least one 10-25 s hold per act |
1. **A join is a hard cut,** as the channels make 93-99% of theirs. A slow dissolve (0.8-2.2 s) carries a change of world or era (PolyMatter, Howtown), 1-3 per act. A designed transition (wipe, band, match, page turn, flash) sits only on an act turn, at most one per 30 s, marked `"turn": true` on the shot. 2-4 kinds of join per act. (Supersedes the 22 Nov 2026 "every scene change gets a designed, sounded transition".)
2. **Motion lives inside the shot:** hold one ground 10-25 s and change it one build at a time every 2-5 s (a pin, a line, a label, a value), as PolyMatter's charts, Search Party's maps and Howtown's 24 s chart do.
3. **Camera travel you can see:** a slow pan or push inside the shot, up to about 2% of the frame width per second (Johnny Harris's map flights, Search Party's map pushes), on held grounds and maps; the 3% drift stays for still pictures.
4. **Marks pop or draw:** pins, badges and small marks pop on in 3-6 frames; lines, routes and underlines draw on over 2-9 s; elements leave with the cut rather than on their own. *(Open, (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md): TOOLBOX hard rule 5 and marks-check.py still require every drawn mark to leave by `offSec` at least 0.2 s before the cut. Until Sam decides, hard rule 5 holds; with hard cuts a mark that ends on the cut frame cannot ride into the next shot, so the proposed reading is `offSec` <= shot length, never after it.)*
5. **Turns:** an act turn is a 3-5 s card entered on a hard cut, its words typing or fading in one by one (Search Party "/01", Howtown), or PolyMatter's 2 s dissolve into a new world.
6. **Punctuation, once:** at most one rhythmic burst per act (1-4 s, 0.3-0.5 s per picture) and at most one 4-6 frame white flash, where the story jumps.
Checked by `scripts/motion-check.py` in preflight (hard-cut share, kinds of join, designed-transition rate and turn marking, dissolve length and count, longest held ground). Tightened (alignment audit 3 Dec 2026, ALIGNMENT_AUDIT_2026-12-03.md), each against the numbers above: a lens settle (TRN-017) is a designed join, not a plain cut; a designed transition off a marked turn is a FAIL (rule 1 says *only* on a turn); `"turn": true` marks the act's real turns, at most 2 besides its first shot (STORY_EDITOR check 1: the hinge in, one turn or payoff, the loop out); designed joins over 1 per 30 s FAIL (no channel above 0.3 per 10 s); a dissolve outside 0.8-2.2 s FAILs (no channel dissolves outside it) and dissolves over 0.4 per 10 s FAIL (PolyMatter's rate; 4 up to that rate WARN); more than one white flash or more than one burst (3+ shots of 0.6 s or less in a row) FAILs (rule 6). Pops, draws and camera travel are not in the act JSON in a checkable form yet: the Designer checks them on the mark-QC stills.
