# Long documentaries, picture side: LEMMiNO, Fern, Johnny Harris (study 1, 9 Dec 2026)

Sam, 9 Dec 2026: "This video is much better and i would like to move forward but still improve our shots going forward. The improvement shall never stop." Study 1 of the film's two picture studies (hand-off `claude/WCL_FILM_STUDY1_CH1_HANDOFF.md`): how three long documentaries pace their picture across 30-40 minutes, so chapters 1-9 of *Where Colour Lives* are built against measured numbers, not only against the first five minutes.

## How it was studied
- **Films.** One per kind of long documentary:

  | Film | Video ID | Length (story / file) | Kind |
  |---|---|---|---|
  | LEMMiNO, *Bygone Visions of Cosmic Neighbors* | LhfCietvDZo | 32:26 / 34:10 | history of an idea, archive on black |
  | Fern, *McDonald's Darkest Secret* | 65hjeAq6Oq0 | ~29:00 / 29:16 | investigation, 3D re-enactment + interview |
  | Johnny Harris, *The Dark Truth of the Panama Canal* | GRDGQERSmDE | ~39:50 / 40:20 | history + reporting on location |

  The Johnny Harris film is new to every earlier study (checked against `styles/JOHNNY_HARRIS_*`, the beat-cut, sound-density, motion and thumbnail studies; those used *I don't get democracy*, *Coups*, *Sudan*, *Egypt river*, *Gold*, *Iran*, *Oligarchy*, *China*, *Fascism*, *Nukes*, *Ocean dark zones*, *Prison break*, *Switzerland*, *How I Make My Maps*).
- **Capture.** Built-in browser, player muted before and during every load, nothing played aloud; one pre-roll ad played muted and was skipped with a real click. `toolkit/study/frame_capture_long.js`: one 480x270 frame every 5 s over the whole film, plus a 64x36 grey difference every 0.25 s in three windows (0-4%, 50-53%, 96-100% of the runtime).
- **Analysis.** `toolkit/study/longdoc_analyse.py` (contact sheets, cuts, ground per frame, held runs, per-tenth table) and `longdoc_repeats.py` (how often a device returns). Our own first 5 minutes (v7.1, the 360p Drive copy) went through the same scripts.
- **Cut rule, and a correction.** The hand-off rule (a local peak of at least 14, peaks 0.6 s apart) counts fast camera moves as cuts: Fern's and Johnny Harris's cameras never stop, so their 0.25 s differences sit at 9-16 all the time. Cuts below are **strict**: the rule plus a peak at least 2x the median difference around it (2 s each side). The rule-only counts are kept in `cuts.json`.
- **What was kept.** The captures and contact sheets, for private study only, in the Drive folder `Decked out Data\studies\captures\` (they land in Downloads first, because the browser saves there). Nothing of theirs appears in our videos.

## Measured

| | LEMMiNO | Fern | Johnny Harris | **Ours, v7.1 (0:00-5:13)** |
|---|---|---|---|---|
| Opening, cuts / mean shot | 6 in 102 s / **14.6 s** (first shot held 33 s) | 24 in 70 s / 2.8 s | 42 in 97 s / **2.3 s** | 26 in 100 s / 3.7 s |
| Middle (50-53%), cuts / mean shot | 8 in 61 s / 6.8 s | 16 in 53 s / 3.1 s | 22 in 73 s / 3.2 s | after 1:40: 44 in 213 s / 4.7 s |
| Median shot, opening / middle | 12.3 / 3.0 s | 2.0 / 2.0 s | 1.75 / 1.5 s | 3.25 / 3.75 s |
| Share of time in shots of 10 s+ (measured windows) | **83-85%** | 0-21% | 11-38% | 13% |
| Longest shot measured | 33 s (opening) | 11 s | 27.5 s (a moving map) | 15.5 s |
| 5 s samples where the picture is near-unchanged ("held") | **22%** (37% in the last tenth) | 4% | 0-1% (6% in the last tenth) | 3% |
| Dark ground / paper ground share | **64%** / 0% | 23% / 11% | 7% / 5% | 30% / 11% |

The "held" count is about stillness, not shot length: Johnny Harris holds a map for 27 s but the camera moves the whole time, so no two 5 s samples match.

## Patterns (with times)
1. **Each film picks one pace and keeps it for 30-40 minutes.** Johnny Harris cuts every 1.5-3 s in all three windows; Fern every 2-3 s; LEMMiNO holds shots of 10-30 s with a cut every 3 s only inside montages. The per-tenth change rate barely moves across any of the three runtimes (Fern 35-75, JH 43-61 grey levels per 5 s). There is no "slow middle".
2. **LEMMiNO builds on one ground instead of cutting.** Near-black ground in 64% of frames; framed objects (a named portrait, a book, a plate) are added one by one and held while the narrator reads, with the quote set as type beside them (4:31-4:46 Lowell portrait + his drawing + the quote; 6:41-7:01 the Institute of France and the 100,000-franc prize built up line by line; 11:21-11:46 Bianchini's portrait, the plate and the quote). That is how 83-85% of his measured time sits in 10 s+ shots without feeling static.
3. **Devices return on a clock.** Fern: the interview comes back 27 times (about once a minute, 15% of frames); the dark-red diagram board with glowing yellow line art 12 times (13% of frames, 5:36 to 22:01); the clamshell in the briefcase, the film's evidence object, at 0:46, 6:56, 10:16 and 16:01, then under the credits. Johnny Harris: his Port of Balboa map at 16:06, then 34:01, 34:16, 36:21, 37:11 and 37:41, gaining a new piece (the CK Hutchison mark, US flag chips) each time.
4. **Archive as objects on black, the map as the stage.** Johnny Harris's history chapter (19:21-21:56) moves between full-frame period maps, with the camera always drifting, and black-and-white photos set small on black with a subtitle under them; interviews cut in between. It is our own grammar (evidence as objects, the through-line map), with more maps and more motion.
5. **Openings differ more than middles.** LEMMiNO: one held image for 33 s, then a montage. Fern: a 46 s 3D re-enactment in a period office before the first fact. Johnny Harris: drone footage of the canal and news clips at a cut every 1-2 s, a local's speech at 1:06, his own face at 4:06.
6. **Endings tie back; none ends on a long held shot.** The story's last minute changes picture every 2-5 s in all three. Johnny Harris rolls through each interviewee once more for a line (39:21-39:41), then runs the credits over a canal drone shot that echoes his first frame (0:01 and 39:51). Fern runs the credits over the briefcase pin and the clamshell. LEMMiNO closes on a montage of the planets and the night sky (31:36-32:26), then the patrons roll.
7. **Pages carry a mark.** Fern's newspaper and report pages (14:51-15:11, 25:21-26:06, 28:51-28:56) get a yellow highlight on the exact words; Johnny Harris marks the treaty text (34:11, "take unilateral action"). Paper is 5-11% of frames in both.

## One line per film
- **LEMMiNO, Bygone Visions:** calm and built; a dark ground, framed objects added and held, quotes as type; the last 100 s of the file are the patrons roll, not a held ending shot (corrected below).
- **Fern, McDonald's:** restless and cinematic; 3D re-enactments, a two-angle expert interview, real pages highlighted, and one red diagram board that keeps returning; mean shot about 3 s throughout.
- **Johnny Harris, Panama:** fast and physical; location footage, interviews and news clips, period maps that never stop moving, archive photos on black in the history chapter, and an ending roll call of the people met.

## Correction to the LEMMiNO script study (picture section)
The 9 Dec LEMMiNO study recorded "12 cuts in the first 100 s" and "the last 100 s run uncut; one slow move carries it". Re-measured with the strict rule: **6 hard cuts** in the first 102 s (the other six peaks are fast moves at 30-34 s and 91-94 s), and the last 100 s of the file are **the patrons credit roll** (32:31-34:10). The story's ending (30:00-32:26) changes picture every 5-10 s. The portrait + quote card held 10-20 s stands.

## What this means for us (options for Sam; none is a rule until he picks it)
Each in the meta-rule form: the channels do X (measured), we do X within band Y, checked by Z.

- **A. Hold longer in the science chapters (2-9).** LEMMiNO spends 83-85% of measured time in shots of 10 s or more by building on one ground; we spend 13% (v7.1). *We do:* in explanation chapters, 25-40% of each chapter's time in held builds of 10-35 s (D2c already allows 35 s with no gap over 5.5 s between builds); story passages stay at about 3.5 s a shot. *Checked by:* a new `lino-doc-check.py` line per chapter: share of time in shots of 10 s+ (WARN outside 25-40% in chapters 2-9). Picture only, no re-record.
- **B. A through-line device returns every 3-6 minutes.** Fern's evidence object returns every 3-6 min, his diagram board 12 times; Johnny Harris's map 6 times, growing each time. *We do:* each chapter brings back at least one of our three through-lines (the map, the suspects board, Dalton's eye jar), with one new piece on each return; no gap over 6 min of film between returns. *Checked by:* a `returns` list in each chapter's meta, counted by `lino-doc-check.py` (FAIL on a gap over 6 min).
- **C. One diagram ground, held to a share.** Fern's red board is 13% of frames and is the only place the science is drawn. *We do:* the riso diagram on night ink stays our one diagram ground, 10-20% of a science chapter's time, never a second diagram style. *Checked by:* the ground-share line of `longdoc_analyse.py` run on each chapter cut, beside the harmony check (H2, H8).
- **D. Keep one pace across the film.** All three keep their change rate flat across 30-40 minutes. *We do:* each chapter's mean shot stays within 3-5 s outside held builds (ours: 3.7 s opening, 4.7 s after it), with no chapter more than 1.5x slower than chapter 1. *Checked by:* `longdoc_analyse.py` on each chapter's render, numbers in the chapter hand-off.
- **E. The ending ties back to the first picture.** Johnny Harris ends the credits on the shot he opened with; Fern under his evidence object; LEMMiNO on a wonder montage. *We do:* the film's last held picture repeats the subject of its first (the surgeon's window, or the candle), and the last minute changes picture every 2-5 s before it, never one long held shot. *Checked by:* the chapter 9 gate list (first/last subject named in the meta).
- **F. Pages: keep the mark.** Both mark the exact words on real pages; we already do, in cobalt (v7). No change; paper stays at 5-11% of frames (ours: 11%).
- **Not open to us:** both Fern (15% of frames) and Johnny Harris lean on interviews and a person on camera. We can't film anyone, so period people speak through their own words on quote cards (the LEMMiNO way, held 10-20 s).

**My recommendation:** A, B and D for chapter 1 onward (picture only, no re-records), E when chapter 9 is built, C as written. A and D together keep our 3-5 s story pace and add LEMMiNO-style held builds where the science needs them.

## Limits
- One film per channel, three 1-3 minute windows of 0.25 s data per film; the 5 s grid covers the whole runtime.
- A dissolve or slow push shows as a sustained difference, not a peak, so it is not counted as a cut.
- The device-return count works on distinct grounds (Fern, Johnny Harris); on LEMMiNO's black ground it matched nearly every dark frame and was dropped.
- Our numbers are the first 5 minutes only, at 360p.

## Sources
- LEMMiNO, *Bygone Visions of Cosmic Neighbors*: https://www.youtube.com/watch?v=LhfCietvDZo
- Fern, *McDonald's Darkest Secret*: https://www.youtube.com/watch?v=65hjeAq6Oq0
- Johnny Harris, *The Dark Truth of the Panama Canal*: https://www.youtube.com/watch?v=GRDGQERSmDE
- Ours: `WCL_FILM_documentary_first5min_v7_1_360.mp4` (Drive, projects\WCL_FILM)
- Tools: `toolkit/study/frame_capture_long.js`, `longdoc_analyse.py`, `longdoc_repeats.py`
- Earlier: `styles/LEMMINO_SCRIPT_STUDY_2026-12-09.md`, `styles/MOTION_TRANSITIONS_SIX_CHANNELS_2026-12-03.md`, `styles/JOHNNY_HARRIS_STUDY_2026-11-22.md`
