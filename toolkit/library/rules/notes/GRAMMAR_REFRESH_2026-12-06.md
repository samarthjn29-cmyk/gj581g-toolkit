# Channel grammar refresh, 6 Dec 2026 (PROPOSED: nothing changes until Sam approves)

Monthly refresh of `rules/CHANNEL_GRAMMAR.md` (scheduled task, run unattended). This run measured and proposes; it changed no rule, band or check. `scripts/data/channel_grammar_bands.json` (measured 3 Dec 2026) stays in force.

**Files:** `scripts/data/channel_frames_2026-12-06.csv` (all 688 old rows + 630 new; new columns `upload_date`, `measured_on`), `scripts/data/channel_grammar_bands_proposed_2026-12-06.json` (same structure as the bands file, plus `by_channel` and `status`), this report. The classification (`grammar_study/frames_2026-12-06.py`) and the weighted recompute (`grammar_study/analyse_refresh.py NEW_CSV OLD_BANDS OUT_JSON RUN_DATE`) were written this run but not committed, since the task commits only these three files; every classified frame is in the CSV, and the recompute is `analyse.py`'s maths with a weight per row (2 if `upload_date` is within 12 months of the run). Ask for them to be committed if wanted.

## How it was measured
- **Window:** the last measurement was 3 Dec 2026, three days ago. Since then only two channels uploaded long videos: Johnny Harris (*The REAL reason the ocean is rising*, 5 Dec) and Vox (two podcast episodes, *The Gray Area* and *Best of Luck*). PolyMatter, Search Party (now listed as Sam Ellis), Phil Edwards and Howtown uploaded nothing new. So, as the task asks, the run topped up the two thin samples (Vox had 1 video; Johnny Harris leaned on one 3D cold open) with recent explainers not in the CSV.
- **Skipped:** Vox podcast episodes (*The Gray Area*, *Best of Luck*, *America, Actually*) are a host-and-guest show format, not the explainer grammar. *AI ate math* (3MUBLhWdBro, 29 Nov) was captured and turned out to be a *Gray Area* episode (two people on headsets for the whole cold open), so it was dropped and replaced with *Creatine, debunked*.
- **Capture:** the built-in browser on Sam's computer, YouTube muted (every video element held at muted, volume 0), paused and seeked; frames every 2 s drawn from the video element into in-page sheets (4 x 5 cells, 196 x 110) and read as screenshots. Three pre-roll and mid-roll ads: skipped with a real click on Skip where it appeared, otherwise left to run muted. Nothing played aloud. No file was saved: the frames never left the page, so nothing went to Downloads and nothing was staged (Downloads is not a connected folder this session, and the screenshot route did not need it). Nothing of theirs is used in our videos.
- **Passages:** cold open 0-88 s plus two 2-minute stretches from the middle (about 40% and 65% through), 165 frames a video. Sponsor reads removed (Creatine, Colgate segment 4:46-5:44).
- **Classification:** by eye with the same codes as `frames.py` (shot type, ground, strong accent; talking heads as HOST and reported apart). One coder, as before.
- **Weighting:** frames from videos uploaded after 6 Dec 2025 count double. Maths otherwise as `analyse.py` (pooled = mean of the six channels; band = pooled ±15, floored at 0; one-channel range = min/max over channels). Check: with every weight 1 the script reproduces the 3 Dec bands exactly (families, shot types, accent); ground changes a minute come out 4.3 against the file's 4.4 (the 3 Dec counting method was not saved; this one counts every change of ground class within a passage).

## Videos sampled
| Channel | Video | Upload | Frames (non-host) | Code |
|---|---|---|---|---|
| Johnny Harris | The REAL reason the ocean is rising (i92uBelzEZc) | 2026-12-05 | 165 (122) | JHr |
| Johnny Harris | Why Egypt Guards This River With an Army, now titled *The Quiet War for the Nile* (20CgG5pUv9Q) | 2026-11-07 | 165 (124) | JHe |
| Vox | How US intervention is changing Venezuela (OPInvKC5zRc) | 2026-11-18 | 165 (92) | VXv |
| Vox | Creatine, debunked (uK_1UiwTANw) | 2026-11-12 | 135 (88) | VXc |

Upload dates added for the 12 videos already in the CSV (from their pages): VX 2026-11-25; JH nukes 2025-07-24, Switzerland 2025-12-11, ocean dark zones 2025-11-10; PM1 2024-04-13, PM2 2026-07-24; SP1 2024-07-18, SP2 2026-11-18; PE1 2024-09-29, PE2 (now titled *Why Teal was the color of the 90s*) 2026-11-29; HT1 2025-12-30, HT2 2026-11-20. Weighted double: VX, JHs, PM2, SP2, PE2, HT1, HT2 and all four new videos.

Totals: 16 videos, 1,318 frames (talking heads removed: 1,105). Per channel: Vox 3 videos / 281 non-host, Johnny Harris 5 / 362, PolyMatter 2 / 134, Search Party 2 / 108, Phil Edwards 2 / 76, Howtown 2 / 72.

## Bands that moved 5 points or more
| Band | 3 Dec | Proposed | Driven by | Example frames |
|---|---|---|---|---|
| **Mechanism / diagram / simulation, one-channel max** | 53.8% | **22.2%** | Johnny Harris: his 54% came from the *Nukes* simulation cold open; his two new documentaries have almost none (JH now 9%, Howtown 22% is the top). With it the FAIL line for mechanism moves from 54% to 23%. | old: JH *Nukes* 0:38-1:26 (blast simulation on satellite); new: JH *Ocean rising* 0:30-0:34 and 27:30-27:40 (real reef dives, no diagram); *Nile* 17:20 the only drawn river (MEC on art) |
| **Mechanism, pooled** (band hi) | 14.6% (0-29.6) | **7.9% (0-22.9)** | the same (Johnny Harris), plus the double weight on recent Howtown | as above; Howtown *Brain rot* 0:06-0:10 test diagram (the mechanism now leans on Howtown) |
| **Footage, modern, pooled** (band) | 26.3% (11.3-41.3) | **32.9% (17.9-47.9)** | Vox (33% → 52%: news, rally and lab footage in both new videos) and Johnny Harris (17% → 40%: documentary travel footage) | Vox *Venezuela* 0:12-0:16 (the capture footage), 8:48-8:58 (opposition rally); Vox *Creatine* 7:44-7:52 (lab footage); JH *Ocean rising* 17:28-17:34 (night camp footage) |
| **Footage, modern, one-channel max** | 44.0% | **52.0%** | Vox | Vox *Venezuela* 4:20-4:38; 9:10-9:16 |
| **Strong accent, pooled (all frames)** | 36.1% | **29.2%** | New videos coded 14-21% accent against 39-57% for the 3 Dec coding of the same channels. Vox went 39 → 24 within one month's uploads, which points to coder drift (this run marked accent more strictly), not a change in the channels. **Do not adopt this number without recalibrating** (re-code a dozen 3 Dec frames side by side). The gate (`our_min` 25%) is unchanged and is still inside the channels' range (21-59). | accent yes: Vox *Venezuela* 0:18-0:24 (flags), 4:16-4:22 (yellow date, CAPTURADO poster); JH *Nile* 16:40-16:46 (lit route on satellite); accent no: JH *Ocean rising* 26:40-27:00 (blue night) |
| **Data / chart, one-channel max** | 28.0% | **22.4%** | PolyMatter: *College* (2024, DAT-heavy cold open) now counts half as much as *New Car* (2026). Pooled 10.8 → 7.7; band hi 25.8 → 22.7 (moves under 5). | PM *College* 0:02-0:24 (bars over footage, weight 1); PM *New Car* 0:02-0:16 (weight 2) |

Where each move comes from (same maths, one factor at a time): the double weighting alone moves only the mechanism max (53.8 → 45.2); the new frames alone move mechanism pooled (→ 8.5), mechanism max (→ 22.2), footage max (→ 52.0) and accent (→ 30.2). So the moves are mostly the new Vox and Johnny Harris frames, i.e. the top-up of the two thin samples doing its job.

**Smaller moves (under 5 points), for the record:** picture family 66.2 → 68.7 (one-channel 40.8-88.8 → 38.5-92.8); paper 20.4 → 19.8; field 4.5 → 4.1; black 8.9 → 7.3 (max 19.8 → 15.3); place 9.9 → 12.8; map 6.4 → 4.9; quote/text 2.7 → 3.9; archival 6.0 → 6.6; card 1.3 → 1.7; ground changes a minute 4.4 → 3.8 (one channel 1.4-7.6 → 0.9-6.4).

## Shot type and ground pairs seen that the grammar lacks
Each of these is in the proposed `attested` table; adopting it would let `ground-mix-check.py` PASS the pair.
1. **Object on art filling the frame (OBJ on ART, 28% of object frames once weighted):** Johnny Harris *Nile* 17:12-17:32 and 18:18-18:32, Egyptian and Minoan wall paintings pushed in until they fill the frame. Not in the grammar (objects: paper, flat, black, collage).
2. **Title sequence on art (CRD on ART):** Johnny Harris's new show *The Human Element* opens with a 10 s painted title sequence, *Ocean rising* 1:04-1:12. The grammar's cards are on footage, black or collage.
3. **Footage on paper (FTM on PAPER):** Vox *Creatine* 0:08, 0:14, 8:04-8:28: vertical social-media clips laid on the grey-cream paper ground. Not in the grammar (footage: own picture, collage).
4. **Person on paper and person in a collage (PER on PAPER, PER on COL):** Vox *Venezuela* 0:00-0:04 (Maduro photo on cream paper, yellow arrow and name), 1:08-1:10 (two portraits cut into one frame with labels); *Creatine* 1:02-1:04 (archival portrait on paper). PER on PAPER was in the 3 Dec study notes (Howtown) but not in the measured table.
5. **Document on art and on collage** (DOC on ART, COL: 2-4%) and **mechanism on art/flat/black** came in from the 3 Dec study notes and are now in the measured table too.
6. **Not a category, worth a line:** Johnny Harris's new show is a presenter documentary (host to camera or interview on 27% of *Ocean rising*'s sampled frames, 18% of *Nile*'s; night vlog passages of 30-60 s); the grammar keeps talking heads apart, so it does not change our bands, but his explainer graphics are now a small part of his screen time.

## Rule lines the proposed bands would contradict (audit logic of RULES_AUDIT_2026-12-03)
Kinds as in that audit: C contradiction, S stale. Proposed resolutions are for Sam; none applied.
| # | File:line | Kind | Line says | Proposed band says | Proposed resolution |
|---|---|---|---|---|---|
| 1 | CHANNEL_GRAMMAR.md:69 | C | Footage, modern "pooled 26%, band 11-41" | 33%, band 18-48 (one channel 2-52) | REWRITE the heading and table B/F on approval. An act with 11-18% modern footage moves from PASS to WARN. |
| 2 | WORKFLOW_GUARDS.md:58 | C | source hunt aims "footage toward the 11-41% band" | 18-48% | REWRITE to point at the bands file rather than quote the numbers. |
| 3 | DIRECTOR.md:157 | C | "modern footage 11-41% of an act (shot-mix-check)" | 18-48% | REWRITE as 2. |
| 4 | CHANNEL_GRAMMAR.md:57 | C | Mechanism "pooled 15%, band 0-30" | 8%, band 0-23; one channel 0-22 | **Decision needed.** With these numbers a mechanism-heavy act above 23% FAILs outright (today it WARNs up to 54%). Where Colour Lives is a science series whose mechanism acts follow STYLE_GUIDE 110-115 (real, then model, then proof). Options: (a) adopt as measured; (b) keep the WARN range to Howtown plus a margin for mechanism acts, naming Howtown; (c) hold the 3 Dec mechanism band until a Howtown/Phil Edwards top-up (their next uploads) re-measures it. |
| 5 | CHANNEL_GRAMMAR.md:11 | S | "Johnny Harris ... 'mechanism' share is 54%" | 9% weighted (16% unweighted) over 5 videos | REWRITE the limits line: Vox and JH no longer thin; Phil Edwards and Howtown now are. |
| 6 | CHANNEL_GRAMMAR.md:98 | C (soft) | Strong accent "36% of frames (22-55)" | 29% (21-59) | HOLD: likely coder drift (above). The gate "at least 25%" (also WORKFLOW_GUARDS.md:29) is not contradicted. |
| 7 | CHANNEL_GRAMMAR.md:45 | ok | Data "pooled 11%, band 0-26" | 8%, band 0-23 | Moves under 5 points; table B updated with the rest on approval. |
| 8 | scripts/shot-mix-check.py:39 | ok | "channels use 6-10 of the 11 in a 2-video sample" | Vox's new videos use 7 and 9 types; Johnny Harris's 7 (*Nile*) and 5 (*Ocean rising*, a travel documentary) | KEEP (5 is still our floor). |
| 9 | TOOLBOX.md:9, DESIGNER.md:58, STYLE_GUIDE.md:126 | ok | drawn art about 15% of an act | not a channel band (our own cap) | KEEP; note that the channels' mechanism share now sits under it. |
The checks (`shot-mix-check.py`, `ground-mix-check.py`) read their numbers from the bands file, so on approval they follow by replacing the file (keeping the old one as `channel_grammar_bands_2026-12-03.json`), as the rulebook's step 3 says. The motion bands and "What sits on top" were not re-measured this run.

## Limits
- Three days since the last measurement; the four new videos are a top-up of two channels, not a month of all six. PolyMatter, Search Party, Phil Edwards and Howtown had no new uploads.
- One coder, by eye, on 196 x 110 cells; the accent judgement drifted (see above). Shot type is the steadier measure.
- Johnny Harris's two new videos are travel documentaries; his explainer-heavy formats (3-hour films, simulations) are now under-weighted the other way. A balanced JH sample would add one of his long explainers.
- The reference library (`/home/claude/reflib`) was not rebuilt: no frames were saved this run.
