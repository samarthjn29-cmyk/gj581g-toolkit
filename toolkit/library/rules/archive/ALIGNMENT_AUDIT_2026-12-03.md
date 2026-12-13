# Alignment audit, 3 Dec 2026 (rules, checks, skills, scheduled tasks, memory)

> **Not a rulebook (13 Dec 2026).** The only rules are `CHANNEL_RULEBOOK.md` and the film's style sheet in `films/`. This file is how-to, measurements or history: a line here that is not in those two is not a rule, and where it differs from them, they win.

Sam, 3 Dec 2026: "Are all our skills, artifacts, rules, etc. aligned with each other? Make sure there no new loopholes."

An independent agent that built none of this read, cold: every rule file (`library/rules/*.md`, `rules/notes/*.md`), `story/*.md`, `LESSONS.md`; every check under `library/scripts` against `CHANNEL_GRAMMAR.md` and `data/channel_grammar_bands.json`; the cached skills (`/root/.claude/skills/synced/*/gj581g-*`, `decked-out-*`); the two Mild Astonishment scheduled tasks; and `preferences.md` in project memory. It red-teamed the JSON-stage checks with five synthetic acts, closed what it could in `library/` (not gate2-qa.mjs, not the act files, generators, components or Episode.tsx), and lists the rest below.

**Not read:** the project docs under `claude/` (E02_*_HANDOFF.md, PRODUCTION_PROTOCOL.md, PRODUCTION.md): this session had no Projects tool. A new session should grep them for: "designed transition" / "every scene change", "graphite", "pale page" / "dimmed", "blur ground" under pages, "30%" footage, "ground-check" as the ground gate, "3 shots running", "LOK-030", "one source hunt", and the reading list (CHANNEL_GRAMMAR must be in it); each hit gets the same resolution as the matching row below.

Kinds of resolution: **fixed** (changed here, superseded lines kept with date and reason); **skill save** (exact edit in (c), Sam saves it: the skill cache is read-only); **Sam** (two of Sam's own instructions disagree, or a limit changes: (f)); **task** (scheduled-task prompt, (d)); **memory** ((e)); **owner** (gate2-qa.mjs, which has someone else's uncommitted edits: reported, not touched).

## (a) Contradictions and stale instructions

| # | Where | Says | Conflicts with | Resolution |
|---|---|---|---|---|
| 1 | TOOLBOX hard rule 5; marks-check.py; memory "hard rules ... marks leave before the cut" | every drawn mark leaves by `offSec` <= shot - 0.2 s | CHANNEL_GRAMMAR "Joins and motion" rule 4: "elements leave with the cut rather than on their own" | **Sam** (f1); notes added to both lines; hard rule holds meanwhile |
| 2 | WORKFLOW_GUARDS time rule 5; memory "one source hunt per episode" | one hunt session per episode | TOOLBOX hard rule 7 + AGENT_BRIEFS Gate 1 + memory "keep looking for new visuals for every act": a fresh hunt in every act's Gate 1 | **Sam** (f2); interim reading written into both files |
| 3 | WORKFLOW_GUARDS time rule 8 | "next: motion and transitions" study | the study is done (CHANNEL_GRAMMAR "Joins and motion") | fixed |
| 4 | ENERGY.md 1 | 2-3 bursts an act | grammar rule 6: at most one burst | fixed (superseded in part) |
| 5 | ENERGY.md 4 | every scene change moves; hard cuts only inside a burst | grammar rule 1: hard cuts by default | fixed (superseded) |
| 6 | ENERGY.md 5 | drift up to 6% | grammar rule 3: 3% drift on stills, travel <= ~2% frame width/s | fixed (amended) |
| 7 | STYLE_GUIDE "Motion and finish" | designed transitions between scenes | grammar rule 1 (only a blanket note at the top marked it) | fixed (inline SUPERSEDED) |
| 8 | STYLE_GUIDE "Two themes" 2 | theme switch 3-6 times an act, only through a designed transition, never a plain cut | designed transitions only on act turns (1-2) | fixed (superseded in part: switch on a cut or a 0.8-2.2 s dissolve) |
| 9 | STYLE_GUIDE "Two themes" 5 | art and real meet twice an act through MacroDive / FocusMatchCut | same | fixed (superseded in part) |
| 10 | STYLE_GUIDE "Page variety" 1-2 | `spotlight` (dark page), `clip` (colour field), `lift` (blurred page); 4+ layouts when 5+ pages | grammar 1 (documents on page / sheet / desk / footage / black); the 3-read-page cap makes point 2 dead | fixed (amended); gate2-qa still enforces: **owner** |
| 11 | STYLE_GUIDE look lift D | one effect per act (leak, RGB split, glow burst) | grammar rule 6 (one flash) and rule 1 (designed join only at a turn) | fixed (amended: a join effect sits on a turn and shares the flash allowance) |
| 12 | STYLE_GUIDE caps 1; DIRECTOR line 157; VIS-016/052 register limits; gate2-qa MAX_FOOTAGE 0.3 | modern footage <= 30% of an act | CHANNEL_GRAMMAR table B: modern footage band 11-41% (pooled 26) | fixed in rules (superseded); register limit = **Sam** (f6); gate2-qa = **owner** |
| 13 | STYLE_GUIDE Grounds "no ground three shots running"; ground-check.mjs FAIL | 3 shots on one ground = FAIL | grammar "Joins and motion" rule 2 (hold one ground 10-25 s); ground-mix measures 1.4-7.6 changes/min | fixed (ground-check prints a note only) |
| 14 | beat-routing.md Pace | entrances 0.6-0.9 s; nothing static past 3.5 s; exits 1.35x faster | grammar rules 2 and 4 (builds every 2-5 s; pops 3-6 frames; draws 2-9 s; leave with the cut) | fixed (amended) |
| 15 | SIX_CHANNEL_PLAYBOOK "When the grammar is applied" 3 | calm motion: one move per shot, entrances 0.6-0.9 s | "Joins and motion" | fixed (rewritten) |
| 16 | DIRECTOR.md rule 12 | calm version (no joins rule) | "Joins and motion" | fixed (amended) |
| 17 | DIRECTOR.md brief field Exit | reverse of entry first | channels' hard cut 93-99% | fixed (amended) |
| 18 | DIRECTOR_NOTES 2026-12-02 E1, G | a blur copy of the page's source as a "dark desk" | grammar: document on blur not attested (ground-mix FAIL) | fixed (superseded in part) |
| 19 | EDITOR.md 3; stillness-check.py --max 4.0 | no stretch over 4 s without a change | grammar rule 2: one build every 2-5 s | fixed (5 s; justified by the 2-5 s band) |
| 20 | EDITOR.md 9 | exits match their entrances | grammar rule 4 | fixed (amended) |
| 21 | frame-fill-check.py docstring | "a WARN aid, not a hard gate" | preflight FAILs on SPARSE (Sam, 3 Dec) | fixed |
| 22 | TOOLBOX toolbox "music breath at every join" | read literally, a 1.5-2.5 s breath at every shot cut | hard cuts every few seconds; SOUND "silence at the turn" | fixed (clarified: every act join) |
| 23 | CREATIVE_DIRECTOR.md "Fit" | series rules without the grammar | CHANNEL_GRAMMAR (grounds, drawn share, joins) | fixed |
| 24 | notes/CREATIVE_IDEAS taste lines; STYLE_GUIDE "Art as a world" 1; memory "use each art style richly" | 3-6 plates an act, demonstrations drawn in the act's art | TOOLBOX hard rule 4 (drawn ~15%), grammar art 1% of grounds; STYLE_GUIDE "one real demonstration per act, a drawing never stands in" | note added; **Sam** (f4, f5) |
| 25 | gate2-qa.mjs: a beat unit over 6 s is critical "static risk" | | held grounds 10-25 s (fine only if `beatTimes` splits the shot) | **owner**: accept a held shot when it has builds every 2-5 s |
| 26 | gate2-qa.mjs: repeats only WARN; TRN-015 "1 match in 3 scene changes" | | preflight requires 0 repeat WARNs; designed joins now ~1 per 30 s | **owner** (minor; harmless) |
| 27 | skill library-build 4 "Six guiding channels": grounds from "the page or plate pale behind its diagram, the photo's own blurred copy ... a lit desk with real paper texture" | | CHANNEL_GRAMMAR 1 (RULES_AUDIT rows 2, 5, 10) | **skill save** (c1) |
| 28 | same paragraph: "one lit phrase on a dimmed real page" | | page crisp, highlighter / colour box (RULES_AUDIT row 3, 28) | **skill save** (c2) |
| 29 | same paragraph: footage cap 30% of an episode; blur grounds 5 per act | | table B band 11-41%; blur attested only for person/archival/object | **skill save** (c3) |
| 30 | library-build "Paintings": the painting dimmed ~0.55 and blurred as the ground under a page or chips | | grammar: art behind a page attested once at full strength; no dimmed wash | **skill save** (c4) |
| 31 | library-build "Standing picture rules": no ground 3 shots running, graphite <= 40% (ground-check), LOK-030 finish on every act | | rows 13 and 44 of RULES_AUDIT; LiftFinish LOK-038 replaced the warm grade | **skill save** (c5) |
| 32 | library-build calm version: "25-50% of frames moving" | | channels' still frames 22-47% (moving 53-78%) | **skill save** (c6) |
| 33 | library-build soft motion: entrances only | | pops 3-6 frames, draws 2-9 s | **skill save** (c7) |
| 34 | library-build hard bans: 4 s | | 2-5 s builds | **skill save** (c8) |
| 35 | library-build 6b reading list without CHANNEL_GRAMMAR | | AGENT_BRIEFS and WORKFLOW_GUARDS reading list | **skill save** (c9) |
| 36 | library-build 6b "eight points in DESIGNER.md" | | DESIGNER now uses the reference-pair column | **skill save** (c10) |
| 37 | library-build 6b preflight list (no grammar checks) | | preflight runs ground/shot/motion/colour/pairs | **skill save** (c11) |
| 38 | library-build Gate 2: "also run ground-check.mjs" (as the ground gate) | | preflight is the gate | **skill save** (c12) |
| 39 | library-build Themes: "Default: LOK-009 Warm Graphite" | | no default ground; theme canvas = colour field <= 19% | **skill save** (c13) |
| 40 | producer "Standing now": "designed, sounded transitions at scene changes (22 Nov 2026)" | | Sam 3 Dec "Follow the channels" | **skill save** (c14) |
| 41 | producer "Scheduled tasks": weekly idea scout Mon 06:33, peer watch Mon 14:42 | | both deleted 24 Nov (activity log); live tasks are the CD sweep and the grammar refresh | **skill save** (c15) |
| 42 | producer quality gate compares with SIX_CHANNEL_PLAYBOOK | | the grammar and the reference-pair sheet are the comparison | **skill save** (c16) |
| 43 | reference-study 4: "lettered options with their calm-version limits" | | WORKFLOW_GUARDS meta-rule (measured, band, check) and the grammar CSV | **skill save** (c17, c18) |
| 44 | scout B peer watch: visuals not read against the grammar | | refresh procedure | **skill save** (c19) |
| 45 | Task "Creative Director weekly sweep": "art as a world per act", no grammar | | drawn ~15%, grammar grounds, joins | **task** (d1) |
| 46 | Task "Channel grammar monthly refresh": grounds and shots only | | motion bands, skills and red-team acts also drift | **task** (d2) |
| 47 | memory: "colour fields in one warm family" (26 Nov) | | grammar colour; STYLE_GUIDE harmony 4 superseded | **memory** (e1) |
| 48 | memory: narration 140-150 wpm, never over 150 | | STYLE_GUIDE "Pace about 160 wpm" (Sam, 1 Dec) | **Sam** (f3) |
| 49 | memory: "more animations and 3D graphics" | | real sources first, drawn ~15% (hard rules) | **Sam** (f7) / memory (e3) |
| 50 | memory: renders on his Mac | | library-build and WORKFLOW_GUARDS render in the workspace in parts | **Sam** (f8) |
| 51 | memory: "never put a photo of a place ... on screen alone" | | grammar 2: a place is its own footage full frame with at most a date stamp, a name or one marker | **memory** (e2, wording compatible) |
| 52 | memory: "doesn't want one background for all frames" | | held grounds 10-25 s | **memory** (e4, wording compatible) |
| 53 | memory: art "several plates of the same style in an act" | | drawn ~15% | **Sam** (f5) |

**Counts:** 53 contradictions or stale instructions. Fixed here: 21 (rows 3-23; rows 10 and 12 also need gate2-qa's owner and row 12 Sam's register change). Need Sam's skill save: 18 rows (27-44, 19 edits). Scheduled-task prompts: 2 (rows 45-46). Memory lines: 3 (rows 47, 51, 52; row 49 follows f7). Sam's decisions: 7 rows (1, 2, 24, 48, 49, 50, 53) as decisions f1-f8, plus f9 (the limits this audit set). gate2-qa.mjs owner: rows 25-26 (and the gate2-qa side of 10 and 12).

## (b) Red team: five synthetic acts against the JSON-stage checks

Acts, generator and runner: `library/scripts/data/redteam/` (`make.py` writes `rt*.json` from ep02-act02.json's header and the registry; `bash scripts/data/redteam/run.sh` from `library/` prints the table and exits 1 if any act passes every check). Each act is ~200 s, kept inside every measured band so that only the cheat differs.

| act | the cheat | before (HEAD 0ef4f5f): ground / shot / motion / marks / repeat | after |
|---|---|---|---|
| rt1_mislabelled | words and charts on our own prussian / teal / oxblood paper with `groundClass` FTG / MAP / SAT / PHO; `shotType` MAP / PLC / FTM on keyword panels; no reasons | pass / pass / pass / pass / pass | **FAIL** (8 picture claims on stock; FIELD 45%) / **FAIL** (3 overrides without a reason) / pass / pass / pass |
| rt2_fake_photo | footage grounds pointing at a Texturelabs file, an unregistered SRC-999, a LOK row, a file not registered to its SRC; a FootagePlate with an unregistered source | pass / pass / pass / pass / pass | **FAIL** (6 unbacked picture grounds) / pass / pass / pass / pass |
| rt3_turns_everywhere | `"turn": true` on all 31 shots; 6 designed joins dressed as turns; 6 lens settles counted as cuts (24/30 "cuts", 4 kinds) | pass / pass / pass / pass / pass | pass / pass / **FAIL** (hard cuts 60%, 5 kinds, 12 designed in 207 s, 30 turns) / pass / pass |
| rt4_dissolves_flashes | 7 dissolves of 0.5 s, 2 white flashes (marked turns), 2 rhythmic bursts | pass (WARNs only) / pass / pass / pass / pass | pass / pass / **FAIL** (7 dissolves outside 0.8-2.2 s, 2 flashes, 2 bursts) / pass / pass |
| rt5_collage_repeat_drawn | collages of 3 own pages on prussian stock (38% covered) as data grounds with `groundClass` FTG; one railway map (SRC-103) behind 4 separate shots; 4 art plates (37 s, 20%) relabelled `shotType` MEC / TXT | pass / pass / pass / pass / pass | **FAIL** (collages are stock; 7 unreasoned overrides) / **FAIL** (drawn 20%, overrides) / pass / pass / **FAIL** (map in 4 shots) |

Also found and closed: preflight read "Repeat check ...: 10 WARN" as clean (`grep -q "0 WARN"`); motion-check counted every beat as a join (beats of one shot now merge); preflight hid motion-check WARNs and the override lists. A flat image registered as a source is caught too (unit test: a one-colour PNG flags, `dalton_turner1834.jpg` does not).

What closed them (all in `library/scripts`, thresholds from the grammar):
- `grammar.py` `ground_check`: a PICTURE ground must name an Active 11_Sources / 9_Maps row and one of its registered files, not a texture, not a flat image (std < 6/255 on a 64x36 grey copy); a collage is a picture only with 3+ registered sources covering at least half the frame (estimated from Ground.tsx's own slot layout; this is the definition the channel frames were coded by, the ground being what fills the frame; checked by eye on act 1's C1_years: 33% covered, a green field with three blurred pages); a `groundClass` override cannot claim a picture on our own stock. Overrides need `shotTypeWhy` / `groundClassWhy`; redundant overrides (same as the component default) need none. `is_drawn`: plates count by component.
- `ground-mix-check.py`: FAILs every unbacked claim and counts the shot as what it shows; lists overrides; WARN when more than a third of shots override.
- `shot-mix-check.py`: drawn share by plate; unreasoned overrides FAIL; a drawn plate is not counted as a channel shot type.
- `motion-check.py`: per shot; lens = designed; designed off a turn FAIL (rule 1 "only on an act turn"); turns <= 2 besides the first shot (STORY_EDITOR check 1: the hinge in, one turn, the loop out); designed > 1 per 30 s FAIL (was 1 per 20 s; no channel above 0.3 per 10 s); dissolve outside 0.8-2.2 s FAIL (no channel outside it); dissolves > 0.4 per 10 s FAIL (PolyMatter), 4+ WARN; flashes > 1 and bursts > 1 FAIL, burst > 4 s WARN. All numbers read from `channel_grammar_bands.json` "motion".
- `repeat-check.mjs`: ground pictures count; a ground held over consecutive shots counts once.
- `preflight.sh`: grep fixed; WARN and override lines shown.

Real acts under the new checks: WCL-E02 act 1 (locked, expected to fail) now also fails on two collages that are mostly green field and on 16 repeats; preflight runs end to end (25 s): PREFLIGHT FAIL as before. WCL-E02 act 2 as it stood at the end of this audit (being rebuilt by another agent): ground mix ok, shot mix ok, motion ok (2 turns), repeats 0. Earlier in this audit the same act showed 10 unreasoned `shotType` overrides (two of them art plates relabelled MEC and TXT), a collage 42% covered, and 4 turns; the rebuild cleared them.

Still open (cannot be read from the act JSON): pop length (3-6 frames), draw length (2-9 s) and camera travel speed (<= ~2% frame width/s) are not in a checkable field; the Designer checks them on the mark-QC stills. Proposed next guard: components expose their entrance and travel timings in the act JSON so motion-check can read them.

## (c) Skill edits for Sam to save (each old_string occurs exactly once in the cached SKILL.md, checked 3 Dec 2026)

### 1. gj581g-library-build: L1 grounds from the grammar, not pale pages/blur/lit desks
old_string:
```
Grounds are built the Vox/Johnny Harris way: from the shot's own material (the page or plate pale behind its diagram, the photo's own blurred copy, a collage of the act's real sources, a lit desk with real paper texture), never a flat solid colour.
```
new_string:
```
Grounds follow `library/rules/CHANNEL_GRAMMAR.md` section 1 for each shot type (a document on its own page, a sheet or desk; a place on its own footage or photo; data on footage, cream paper or a gridded colour field; words on a near-black panel or their page; a mechanism in its world; an object on a real tabletop or in a window on black). A picture ground is a registered real source that fills the frame (a collage counts only with 3+ sources covering half of it); our own paper or colour stock is paper or a colour field, never a picture (checked by `ground-mix-check.py`, 3 Dec 2026).
```

### 2. gj581g-library-build: L2 page crisp, phrase highlighted (not dimmed page)
old_string:
```
one lit phrase on a dimmed real page,
```
new_string:
```
one phrase marked with a flat highlighter or a colour box on a crisp real page (never a dimmed page),
```

### 3. gj581g-library-build: L3 footage share = grammar band; blur grounds attested uses
old_string:
```
Rules may change where the studies call for it (Sam, 2 Dec 2026): footage cap 30% of an episode, blur grounds 5 per act (never 3 in a row), the page cap counts only pages being read.
```
new_string:
```
Rules may change where the studies call for it (Sam, 2 Dec 2026): modern footage 11-41% of an act (the measured band in CHANNEL_GRAMMAR table B, replacing the 30% cap), blur grounds at most 5 per act and only where the channels use one (a person or archival photo on a card over its own blur, an object over a blurred photo; never under a document), the page cap counts only pages being read.
```

### 4. gj581g-library-build: L4 paintings not dimmed into page grounds
old_string:
```
and the same painting dimmed (about 0.55) and lightly blurred as the ground under a page or chips, never behind data;
```
new_string:
```
and, as a ground, only at full strength where the grammar attests art behind that shot type (a page over a painting, Howtown, Brain rot, 1:08), never dimmed into a wash (the 0.55 dimmed, blurred painting ground is superseded, 3 Dec 2026) and never behind data;
```

### 5. gj581g-library-build: L5 ground-check rules + finish = LiftFinish
old_string:
```
no ground for 3 shots running, 4+ grounds an act, graphite at most 40% (`scripts/ground-check.mjs`); LOK-030 finish on every act, LOK-031 blur on moving transitions only;
```
new_string:
```
4+ grounds an act (`scripts/ground-check.mjs`; a ground held over several shots is fine, the channels hold one 10-25 s), ground changes 1.4-7.6 a minute and colour fields at most 19% of an act (`scripts/ground-mix-check.py`; the graphite 40% cap and the 3-shots-running rule are superseded, 3 Dec 2026); the LOK-038 LiftFinish on every act (it replaced the LOK-030 warm grade; TODAY footage and archival scans get nothing added), LOK-031 blur on moving transitions only;
```

### 6. gj581g-library-build: L6 drift vs camera travel; still-frame share
old_string:
```
- **One slow move per shot:** drift 1.00 -> 1.03 at most (not 1.07); no hand-held wobble; 25-50% of frames moving.
```
new_string:
```
- **One slow move per shot:** drift 1.00 -> 1.03 at most on a still picture (not 1.07); on held grounds and maps, camera travel you can see, up to ~2% of the frame width a second; no hand-held wobble; 22-47% of frames still, as the channels measure (CHANNEL_GRAMMAR "Joins and motion").
```

### 7. gj581g-library-build: L7 pops and draws
old_string:
```
exits may be 1.35x faster; staggers 0.1-0.2 s.
```
new_string:
```
exits may be 1.35x faster; staggers 0.1-0.2 s. Pins and small marks pop in 3-6 frames and lines draw over 2-9 s (CHANNEL_GRAMMAR "Joins and motion" rule 4).
```

### 8. gj581g-library-build: L8 stillness 5 s
old_string:
```
no stretch over 4 s without a visible change (drift alone does not count; `scripts/stillness-check.py` at Gate 3)
```
new_string:
```
no stretch over 5 s without a visible change (the channels change a held ground one build every 2-5 s; drift alone does not count; `scripts/stillness-check.py` at Gate 3, default 5.0 from 3 Dec 2026)
```

### 9. gj581g-library-build: L9 reading list includes CHANNEL_GRAMMAR
old_string:
```
reads, in order, `library/rules/SIX_CHANNEL_PLAYBOOK.md`, `TOOLBOX.md`, `WORKFLOW_GUARDS.md`, then its role file.
```
new_string:
```
reads, in order, `library/rules/SIX_CHANNEL_PLAYBOOK.md`, `CHANNEL_GRAMMAR.md`, `TOOLBOX.md`, `WORKFLOW_GUARDS.md`, then its role file (AGENT_BRIEFS.md block).
```

### 10. gj581g-library-build: L10 six-channel check = reference pairs
old_string:
```
(`six_channel_check.md`, eight points in DESIGNER.md)
```
new_string:
```
(`six_channel_check.md` with a reference pair per shot, DESIGNER.md, and `reference_pairs.jpg`)
```

### 11. gj581g-library-build: L11 what preflight checks
old_string:
```
(marks leave before the cut, no repeats, no plain-colour grounds on the look-sheet tiles, frame-fill warnings judged, six-channel table with no FIX)
```
new_string:
```
(marks leave before the cut; ground mix with verified ground claims, shot mix and joins/motion against the grammar; overrides listed with their reasons; no repeats, grounds included; on the look-sheet tiles no plain grounds, the colour range and no sparse frames; the six-channel table with reference pairs and no FIX; the reference-pair sheet)
```

### 12. gj581g-library-build: L12 Gate 2 runs preflight
old_string:
```
At Gate 2 also run `scripts/sound-pass.py` and `scripts/ground-check.mjs`.
```
new_string:
```
At Gate 2 also run `scripts/sound-pass.py`, `scripts/ground-check.mjs` (4+ grounds, blur cap) and `scripts/preflight.sh` (PREFLIGHT PASS before Sam sees the sheet).
```

### 13. gj581g-library-build: L13 no default graphite ground
old_string:
```
- Default: **LOK-009 Warm Graphite Light Lab** (the Colour_v1 look).
```
new_string:
```
- Episode 2 uses the theme pair LOK-036 Rose Clay / LOK-037 Forest (`library/rules/STYLE_GUIDE.md` "Two themes"). A theme's canvas is a colour field in the grammar (at most 19% of an act, one shot at a time), never a default ground (3 Dec 2026). Earlier default: **LOK-009 Warm Graphite Light Lab** (the Colour_v1 look).
```

### 14. gj581g-producer: P1 standing decision on joins
old_string:
```
designed, sounded transitions at scene changes (22 Nov 2026);
```
new_string:
```
joins follow the six channels (3 Dec 2026, replacing the 22 Nov 2026 designed, sounded transitions at scene changes): hard cuts by default, slow dissolves to change worlds, designed transitions only at act turns;
```

### 15. gj581g-producer: P2 the scheduled tasks that really exist
old_string:
```
  - the weekly idea scout (Mon 06:33 IST);
  - the weekly peer watch (Mon 14:42 IST).
  Both follow `gj581g-scout`; read their outputs at the catch-up.
```
new_string:
```
  - Creative Director weekly sweep (Mon 14:59 IST; `library/rules/CREATIVE_DIRECTOR.md`);
  - Channel grammar monthly refresh (5th of each month, 14:57 IST; `library/rules/CHANNEL_GRAMMAR.md` "Keeping this rulebook current").
  The weekly idea scout and peer watch were deleted on 24 Nov 2026 (Sam: "Delete all scheduled tasks"); `gj581g-scout` runs them on request. Read the outputs at the catch-up.
```

### 16. gj581g-producer: P3 compare against the grammar and pair sheet
old_string:
```
then compare the sheet with `library/rules/SIX_CHANNEL_PLAYBOOK.md` at its real size.
```
new_string:
```
then compare the sheet and `reference_pairs.jpg` with `library/rules/CHANNEL_GRAMMAR.md` (entry page SIX_CHANNEL_PLAYBOOK.md) at real size.
```

### 17. gj581g-reference-study: R1 findings in the meta-rule form, frames into the grammar CSV
old_string:
```
**what this means for us**, as lettered options with their calm-version limits; sources.
```
new_string:
```
**what this means for us**, as lettered options, each written as "the channels do X (measured: share, channel, video, time), we do X within band Y, checked by Z" (`library/rules/WORKFLOW_GUARDS.md` meta-rule); frames classified with the grammar's categories go into `library/scripts/data/channel_frames_<date>.csv` so CHANNEL_GRAMMAR and its bands can be recomputed; sources.
```

### 18. gj581g-reference-study: R2 look rules land in the grammar with a check
old_string:
```
small engineering fixes (a component option, a rule in `library/rules/DIRECTOR.md`) can be built and shown.
```
new_string:
```
small engineering fixes (a component option, a rule in `library/rules/DIRECTOR.md`) can be built and shown. A look rule Sam adopts goes into `library/rules/CHANNEL_GRAMMAR.md` with its measured band and the check that enforces it (3 Dec 2026), never only into a role file.
```

### 19. gj581g-scout: S1 peer watch reads against the grammar
old_string:
```
  - visuals: devices, camera moves against cuts, light, change rate, visual errors, any AI-looking images;
```
new_string:
```
  - visuals: devices, camera moves against cuts, light, change rate, visual errors, any AI-looking images; compared with `library/rules/CHANNEL_GRAMMAR.md` (shot types, grounds, joins); a band that looks out of date is noted for the monthly grammar refresh, never changed here;
```

## (d) Scheduled-task prompts (proposed; no task was changed)

### d1. "Creative Director weekly sweep" (trig_01SMSSB3SQwSMP3EqLFHixjY): change two passages
In SETUP step 2, replace
```
Skim toolkit/library/rules/STYLE_GUIDE.md headings and the names/best-use lines in toolkit/library/src/registry/registry.json so you know what the channel already has.
```
with
```
Read toolkit/library/rules/CHANNEL_GRAMMAR.md (sections 1-3 and "Joins and motion": the measured frame structure of the six channels, which wins over older style lines) and the hard rules in toolkit/library/rules/TOOLBOX.md. Skim toolkit/library/rules/STYLE_GUIDE.md headings (lines marked SUPERSEDED no longer apply) and the names/best-use lines in toolkit/library/src/registry/registry.json so you know what the channel already has.
```
In OUTPUT, replace
```
Respect the standing taste lines (vivid colour, art as a world per act, demonstrations built in the studio since Sam does not film, honesty tags, calm pace).
```
with
```
Respect the measured rulebook and the standing taste lines: each idea names the grammar shot type and ground it uses (CHANNEL_GRAMMAR section 1) and the channel example it follows; vivid colour (CHANNEL_GRAMMAR "Colour, measured"); real sources first, drawn art within about 15% of an act and never a default ground (art plates of the act's style are welcome inside that share); joins are hard cuts, a slow dissolve only to change worlds, a designed transition only on one of the act's 1-2 turns, at most one rhythmic burst and one white flash an act, motion lives inside held shots; demonstrations built in the studio since Sam does not film; honesty tags; no on-screen credits. An idea that needs a designed transition between ordinary shots, an art plate or our own coloured paper as a ground, or a dimmed page is out of bounds.
```

### d2. "Channel grammar monthly refresh" (trig_01Q5boQFjmPL2vzXmVocmNH5): add to MEASURE and REPORT
After the MEASURE bullet that ends "...(do NOT overwrite channel_grammar_bands.json).", add:
```
- Joins and motion: on the same sampled stretches, count joins by scene detection (ffmpeg scdet or the toolkit's study scripts) and classify each as hard cut, dissolve (with its length) or designed; note held grounds (seconds), still-frame share, bursts and white flashes. Recompute the "motion" block of the bands (hard-cut share, kinds of join, designed and dissolve rates, dissolve lengths, held-ground minimum, still share) into the same proposed file.
- Run the red-team acts: from toolkit/library, bash scripts/data/redteam/run.sh; with the proposed bands copied to a temporary data dir, run it again. Any act that passes every JSON-stage check is a loophole: report it.
```
In REPORT, after "...(re-run the audit logic of RULES_AUDIT_2026-12-03.md).", add:
```
Also list lines in the cached skills (/root/.claude/skills/synced/*/gj581g-*/SKILL.md and decked-out-*/SKILL.md) and in the two Mild Astonishment scheduled-task prompts that the proposed bands would contradict, as old_string/new_string pairs whose old_string occurs exactly once (the format of rules/ALIGNMENT_AUDIT_2026-12-03.md (c)); never edit the skill cache.
```

## (e) Memory lines that conflict (project memory /projects/01a191b6-e31a-708d-8cf4-b5dea38cb991/preferences.md; not changed)

| # | Current line | Conflict | Suggested replacement |
|---|---|---|---|
| e1 | "Colours in videos must feel harmonious, never "too much"; chose background colour fields in one warm family over several unrelated hues (26 Nov 2026)" | CHANNEL_GRAMMAR colour (3 Dec): "one warm family" made frames one colour; STYLE_GUIDE harmony 4 superseded; the later memory line on vivid colour already says the opposite | "Colours must feel harmonious, never "too much": at most two story colours on a frame and one accent per act (26 Nov 2026); since 3 Dec 2026 frames are vivid like the six channels (real darks, bright subjects, one strong accent), and the old "one warm family of background colour fields" no longer applies" |
| e2 | "Never put a photo of a place, book, person or article on screen alone; always pair it with other elements (text, his narration's words, or an animation beside it)" | CHANNEL_GRAMMAR 2: a place is its own footage or photo full frame with at most a date stamp, a name or one marker; adding more is off-grammar | "Never put a photo of a place, book, person or article on screen with nothing on it: it carries at least what the six channels add (a date stamp, a name, one marker, a highlighted phrase), and no more than the grammar allows for its shot type" |
| e3 | "Use more animations and 3D graphics so the audience understands better; aim for better visuals and a simpler script" | hard rules: real sources first, drawn art about 15% of an act | depends on (f7); if Sam keeps the hard rules: "Use animation and 3D where a real picture cannot show the idea (mechanisms, simulations), within about 15% of an act; real sources first" |
| e4 | "Doesn't want one background used for all frames (finds it boring); vary the backgrounds across shots" | the channels hold one ground 10-25 s across shots and change it by builds | "Doesn't want one background for the whole act (boring): grounds change 1.4-7.6 times a minute as the six channels do, while one ground may be held 10-25 s and change by builds" |

## (f) Decisions only Sam can make

1. **Marks at the cut.** TOOLBOX hard rule 5 (Sam, 3 Dec, also in memory: "marks leave before the cut"): "Drawn marks sit on their subject and leave before the cut (`offSec`)". CHANNEL_GRAMMAR "Joins and motion" rule 4 (Sam adopted "Pops and draws", 3 Dec): "elements leave with the cut rather than on their own". Proposed: keep the hard rule's purpose (nothing rides into the next shot) and allow `offSec` up to the shot's end, so a mark may leave with a hard cut; marks-check then FAILs only `offSec` missing or past the shot's end, and a mark before a dissolve or designed join still leaves 0.2 s early.
2. **Source hunts.** WORKFLOW_GUARDS time rule 5 (Sam approved "Do all 8", 3 Dec; memory): "One source hunt per episode. Hunt all remaining acts' sources in one session". TOOLBOX hard rule 7 (Sam, 3 Dec: "we need to keep on looking for new visuals and assets for every act"): "every act's Gate 1 includes a fresh source hunt". Interim reading written into both: one session per episode producing a separate fresh list per act (with the grammar's ground sources), each act's Gate 1 tops up its gaps.
3. **Narration pace.** Memory: "Narration pace: 140-150 words a minute is fine; it should never cross 150". STYLE_GUIDE (Sam, 1 Dec: "Pace 160 wpm"): "Pace about 160 wpm ... Act 7 of episode 1 is the reference (149 wpm read as "pauses a little too long")". Which stands?
4. **Demonstrations.** CREATIVE_IDEAS taste line and memory (2 Dec): "demonstrations are drawn in the act's art style" / "align demonstrations with the act's art style"; STYLE_GUIDE (1 Dec): "One real demonstration per act ... present-day footage, a filmed object ... A drawing never stands in for a demo that could be filmed"; memory (2 Dec): "demonstrate ideas for real whenever possible"; Sam does not film. Proposed: real present-day footage of the effect when it exists (stock, archive), drawn in the art style only when no footage exists, inside the drawn share.
5. **Art plates per act.** STYLE_GUIDE "Art as a world" and memory: "3-6 plates an act", "use each art style richly"; TOOLBOX hard rule 4 and memory: drawn art about 15% of an act. This audit counts every plate (also one relabelled with `shotType`, and art used as a ground without a real source) toward the 15%. Confirm, or set another share.
6. **Footage share.** Register limits VIS-016 / VIS-052 and gate2-qa: 30% of an act (Sam, 2 Dec). CHANNEL_GRAMMAR table B: modern footage 11-41% (pooled 26). Confirm the register limit follows the grammar band.
7. **Animation and 3D.** Memory: "Use more animations and 3D graphics"; hard rules: real sources first, drawing about 15%. Which wins where they meet?
8. **Where renders run.** Memory: "Video renders run on his Mac ... not in the cloud workspace"; gj581g-library-build and WORKFLOW_GUARDS: render in the workspace in parts of 2000 frames as background jobs. Which is current?
9. **New limits set by this audit, for Sam's yes** (WORKFLOW_GUARDS: a changed limit is Sam's call; each is derived from a measured number or an existing rule, not invented): at most 2 marked turns besides an act's first shot (STORY_EDITOR check 1); a lens settle counts as a designed join; a collage is a picture only when its sources cover half the frame; overrides need a written reason; FAIL (not WARN) for a designed join off a turn, a dissolve outside 0.8-2.2 s, designed joins over 1 per 30 s, a second flash or burst; stillness gap 5 s (was 4 s).

## Files changed by this audit
Rules: AGENT_BRIEFS, CHANNEL_GRAMMAR, CREATIVE_DIRECTOR, DIRECTOR, DIRECTOR_NOTES, EDITOR, ENERGY, RULES_AUDIT_2026-12-03 (pointer), SIX_CHANNEL_PLAYBOOK, STYLE_GUIDE, TOOLBOX, WORKFLOW_GUARDS, beat-routing, notes/CREATIVE_IDEAS; this file; toolkit/LESSONS.md. Scripts: grammar.py, ground-mix-check.py, shot-mix-check.py, motion-check.py, repeat-check.mjs, preflight.sh, ground-check.mjs, stillness-check.py, frame-fill-check.py; new `scripts/data/redteam/` (make.py, run.sh, rt1-rt5 acts). Not touched: gate2-qa.mjs, src/episodes/*.json, make_act2.py, src/ components, Episode.tsx, the skill cache, scheduled tasks, memory. story/*.md: read, no conflict found (STORYTELLER and STORY_EDITOR are script rules; SKILL_EDITS_3DEC.md's edits do not touch the look).


## Sam's decisions (3 Dec 2026, after this audit)
- f1 Marks: "Follow the channels" - marks may stay to the cut, never past it (TOOLBOX 5, marks-check.py).
- f2 Source hunts: "One per episode + top-up" (TOOLBOX 7, WORKFLOW_GUARDS 5, AGENT_BRIEFS).
- f3 Pace: "About 160 wpm" (memory, STORYTELLER, STORY_EDITOR, simple_lint).
- f4 Demonstrations: "Real first" (TOOLBOX 4).
- f5/f7 Animation and 3D: "Mechanisms only" - within ~15%; animated real sources are not drawing (TOOLBOX 4).
- f6 Footage share: the grammar's 11-41% band (skill edit L3, VIS-016 limit 100).
- f8 Renders: "Cloud, in parts".
- f9 Audit limits: "Approve all".
- Scheduled-task prompts (d1, d2): the update was blocked by the permission check; texts above wait for Sam.
- Memory lines e1, e2, e4 left as Sam stated them (they are his words); the rulebook governs where they read differently.
