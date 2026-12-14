# Rulebook keeper (weekly, inside the Monday Creative Director sweep)

Rulebook 0.9 (Sam, 13 Dec 2026: "Yes."): the keeper only reports. It never writes or changes a rule; each fix Sam picks
goes through protocol 0.3-0.6. Newest first.

---

## 2026-12-14 (first run)

**Read:** project copies `knowledge/styles/CHANNEL_RULEBOOK.md` (v10-2026-12-13) and `WCL-FILM_STYLE.md` (v1-2026-12-13),
toolkit main at cfe0668 (rulebook v7), the board's standing decisions, `ACTIVITY_LOG.md` (its last entry is 11 Dec; work
moved to threads), project memory for chapters 5 and 6, open pull requests, chapter METAs under `wcl_film/`.

### 1. Copies: the project copies are AHEAD of main, so nothing was copied

0.9 step 2 says to re-copy main over a stale project copy. This week the difference runs the other way:

| File | Project copy | Toolkit main | Why |
|---|---|---|---|
| CHANNEL_RULEBOOK.md | v10-2026-12-13 | v7-2026-12-13 | v8 and v9 sit in PR 12 (v9 was merged into PR 12's branch, not main); v10 (Adobe Firefly, Adobe Stock free, P1a) exists only on the project copy (`knowledge/claude/rule_pending/2026-12-13_adobe.md`, `rules_work/CHANNEL_RULEBOOK_v10.md`). |
| films/WCL-FILM_STYLE.md | W4 names Adobe Firefly and the ILLUSTRATION tab | W4 says "AI RECONSTRUCTION" | same v10 change, version line not bumped (still v1). |
| films/THREE-TAXES_STYLE.md | same | same | ok |

Copying main over them would have undone three rule versions Sam approved, so the keeper left both files as they are.
**Fix for Sam:** merge PR 12, then a PR that brings v10 and the style-sheet W4 change to main (with the style sheet's
version bumped to v1.1). After that, main and the project copies match again.

### 2. Pending rule pull requests

| PR | Touches | Opened (UTC) | Age at this run |
|---|---|---|---|
| #12 Rulebook v8 (+ v9 merged into its branch): plan-built chapters, render cache, D34-D37, taste board D40 | library/rules/CHANNEL_RULEBOOK.md, rules/taste/*, scripts/FILM_ENGINE.md, av-sync-check.py, cut-scan.py, doc-gate.sh, engine_demo/* | 2026-12-13 17:12 | about 16 h |
| #10 WCL-FILM chapter 6 (letterpress, riso) | library/rules/MOVES_LEDGER.json, scripts/doc-gate.sh, scripts/voice-cut-check.py (D38) | 2026-12-13 13:19 | about 20 h |
| #3 THREE-TAXES story script | no rule or script files | 2026-12-11 15:28 | about 3 days |

### 3. Chapter METAs built on older versions

Current: rulebook v10-2026-12-13, WCL style sheet v1-2026-12-13.

| META | rulebook | style_sheet | Note |
|---|---|---|---|
| wcl_film/ch5/v5_cut/ch5_meta.json | v5 | v1 | approved 13 Dec; stays as is (0.7) |
| wcl_film/ch6/v3_cut/ch6_meta.json | v6 | v1 | in review; D0 fails on the next gate run unless rebuilt on v10 |
| ch6 v1/v2 METAs, ch5 v4 draft | older | v1 | superseded drafts |

### 4. Sam's decisions from the past 8 days that are not in the rulebook or a style sheet

| # | Sam's words (as recorded) | Date (IST) | Where | Belongs in |
|---|---|---|---|---|
| a | On ch6 v1, about the traced/sketch look on footage: "use a different video with no effects... all similar shots" (real-footage effects banned) | 13 Dec, 23:57 | memory `wcl-film-ch6-status.md` | P (new P14, or P1a, which already points to a "P footage rule" that does not exist) |
| b | On ch6 v1: wants key lines written on screen (e.g. "Stray DNA") | 13 Dec, 23:57 | same | X (new X5) |
| c | Dislikes the white cut-paper silhouette covering the man in S32: never cover a real person with a shape | 14 Dec, 00:12 | same; taste board N15 only | P (P12/P13 area) |
| d | On ch6 v2: the camera "starting over" (shots on the same picture re-arrived and restarted their zoom) | 14 Dec, 10:48 | same | M (M3 or M6: a shot that continues the same picture keeps its frame) |
| e | Picked "Grade + riso accents" (paper grade on footage and modern photos) and "Yes, prints on dark" (prints laid on the dark ground, not edge to edge) | 14 Dec, after 10:48 | same; harmony measure memory | WCL style sheet W1/W2 (narrows W2's single warm grade) |
| f | "Add letterpress" as chapter 6's new art style | 13 Dec, 18:11 | same | WCL style sheet W6 (print styles list); the Caveat hand font for pencil notes is also not in W10 |
| g | On ch6 v1: "too fast"; ch6 v2/v3 keep 32 natural pauses of 0.65-1.2 s on purpose | 13 Dec, 23:57 | same | R1 (see clash 5.1) |

Also missing (a check without a rule, 0.5/0.6): `voice-cut-check.py` (D38, PR 10) runs in `doc-gate.sh` but has no line in
section G or N. It came from the ch6 lesson that 104 voice cuts removed real speech; it belongs beside N1a.

### 5. Clashes

1. **R1 vs Sam's "too fast" (13 Dec).** R1 caps pauses at about 0.6 s (W4 fails over 0.65 s); ch6 v2/v3 keep longer natural
   pauses because Sam found v1 too fast. Needs Sam's card: keep R1, or let natural take pauses up to about 1.2 s stand.
2. **S5 vs P1 and W4 (labels).** S5 lists the honesty tags as TODAY, RECONSTRUCTION, AI RECONSTRUCTION; v10 P1 and W4 use
   ILLUSTRATION for Firefly and AI plates. Main's W4 still says "AI RECONSTRUCTION". One name should win.
3. **A8 vs section G.** A8 says `doc-gate.sh` D0-D33 must pass; G now lists D34-D37 and D40 (and D38 runs). Not opposite,
   but A8's range is out of date.
4. **M1 vs held demos** (watch item, not yet a clash): W13 names held-patch demos (`patch-hold-check.py`) but the style
   sheet has no Overrides row for M1. The ch7a afterimage stare (this week's sweep) will need one.

### 6. Drive check (rulebook D4; report only, nothing moved)

1. **Chapter 5 v5 (approved 13 Dec) is not in `WCL_FILM/cuts/`.** The folder holds `WCL_FILM_0-11_v10_720p.mp4`,
   `WCL_FILM_0-11_v10_360_noaudio.mp4` and `WCL_ch4_v8_720p.mp4`. The 61 MB ch5 cut was too big for the connector; Sam was
   asked on 13 Dec to drop it in as `WCL_ch5_v5_720p.mp4`.
2. **`Episode_Usage_Log` has no rows for the approved 0:00-11:15 v10 or chapter 5 v5** (only WCL-E02 acts and one
   whole-chapter row for ch4).
3. **SRC-196, SRC-197, SRC-198, SRC-199 are Active with a blank Drive_Copy**, and SRC-197..199 are named
   `ch6_lens_v3.png`, `ch6_balance_v3.png`, `ch6_lantern_v2.png`, not `<ID>_<slug>` (L2.1). None of the four is in Video
   Reference Library yet.
4. **MUS-019 names two different tracks** in `7_Music/masters`: `MUS-019_master_E02_theme.mp3` and
   `MUS-019_master_the_first_discovery.mp3` (IDs are never shared, L2.1).
5. Minor: an empty row sits in the registry between SRC-195 and SRC-168; MUS-010/MUS-011 and LOK-036/LOK-037 each point
   to one shared Drive file.

Clean: no Asset_ID appears twice in column A; no file in column E (rows 280-520 read) starts with another row's ID; every
ID-named file changed in the library in the last 8 days (116 files) has a registry row; no other channel's clip (REF-*)
is in the library.
