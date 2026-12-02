# WCL-E02 act 1 "The opened eye": Director's re-plan v2 (2 Dec 2026)

**Why v2:** Sam's standing rule (2 Dec 2026): "Prepare the Act 1 in a way how Vox and Johnny Harris channel would prepare it."
- Real sources come first. Drawn art is used only for what no real picture can show.
- Each era has its own look:
  - **1844 (and 1798-1807):** period plates, pages and prints, on paper or a desk.
  - **1995 and today:** a modern look. That means lab footage, photographs and clean ink diagrams on the Forest stage, with no engraving paper.
- Lab stock that stands in for the 1995 lab is tagged `TODAY · NOT THE 1995 LAB`.
- No credits on screen.

**What stays fixed:**
- The 81 beats, their words and their times (0-200.60 s) are unchanged.
- Shot letters are unchanged, so `act1_cuts.json` still holds. Shots are split only within one letter: C1-C3, E1/E2, J1/J2, L2a/L2b, R1/R2, T1/T2, U1/U2.
- Every component below already exists in `make_act1.py` or the library. There are no new components and no new assets.

Read with: v1 plan (`ep02-act01_plan.md`), Gate 2 review (`qa/WCL-E02-act01/gate2_director_designer.md`), registry (Active rows only; SRC-078 stays out).

## 0. Act-wide

**Themes:**
- **Forest (LOK-037)** for every 1995, today or idea shot: A, B, C1, C2, C3, J1, J2, T1, T2, U1, U2. That is 75.2 s, 37% of the act.
- **Rose Clay (LOK-036)** for the period story: everything else.
- There are 5 theme switches, each on a story turn and each through a designed transition:
  - C3→D: morph, the man.
  - I→J1: match, "So what did the speck say?"
  - J2→K: colour block, "wrong".
  - S→T1: match, the fragments become the speck.
  - U2→V: band, "The catch?"

**Recurring objects** (each returns in the same place in the frame):
- **The tweezers photo (SRC-080):** A's last clip, J1's first clip, T1. It stands in for the speck.
- **The real 1803 eye plate (SRC-076):** E1, G, P1. In G and P1 it sits on the left third at [620, 540], w 620.
- **The drawn eye:**
  - E2 is the only simulation of the blue fluid.
  - The study wall holds a framed copy in M, R1 and O.
  - R2 drains the blue, then S opens flap 3.
- **The geranium:**
  - L2a is the real flower, today.
  - L2b is the drawn flower with the reported colours.
  - M and R1 use the real cut-out.
  - U1 is the softened plate.
- **The watch-glass:**
  - P2 is the real photo, today.
  - M and R1 use the drawn glasses.
  - T2 uses the drawn glass panel.

**Honesty tags:**
- `TODAY · NOT THE 1995 LAB` on every lab clip.
- `TODAY · A SCREEN, CLOSE UP` on the screen shots.
- `PHOTO TODAY` on the geranium.
- `A WATCH-GLASS · TODAY` on the watch-glass photo.
- `ILLUSTRATION` on every drawn plate that stands for a real thing.
- `SIMULATED` wherever the blue fluid is drawn.
- `REPORTED COLOURS` on L2b.
- Real period sources carry a "what and when" tag only, never a credit:
  - `A DIAGRAM OF THE HUMAN EYE · 1803`: the plate's own engraved title. This is the period plate; the photo of the watch-glasses is the modern one.
  - `JOHN DALTON · ENGRAVED 1842`
  - `JOHN DALTON · 1834`
- Act 1 still never names the missing pigment. No "but no MW" appears on screen.

**Lab-clip honesty:**
- Names (`DAVID HUNT`, `JOHN MOLLON`) never sit over a stock person's face. They sit over the drops clip and the pipette clip, which show hands or no people.
- Nothing is ringed in a stock photo as if it were the speck.

**Real, then model, then real** (meeting points of real and drawn):
- E1 real plate → E2 simulation (match).
- L2a real flower → L2b reported colours (flood).
- L2b drawn flower → M real cut-out (match).
- S drawn fragments → T1 real tweezers (match).

**The act's one effect:** the TRN-027 RGBSplit into C3, on "And the key …", with a low whoosh. J2's hit at 90.85 s is a tick plus SFX-025 only, with no glow burst.

## 1. Asset budget (beats on screen; the per-episode limit in brackets)

**New sources:**

| Source | Beats used | Total (limit) |
|---|---|---|
| SRC-076 Hooper 1803 plate | E1 b19; G b24-27; P1 b58-59 | **7** (14). 7 are left for acts 2-7. |
| SRC-077 Dalton 1842 | N b54-55 | **2** (6) |
| SRC-079 watch-glass photo | P2 b60-61 | **2** (3) |
| SRC-080 tweezers | A b4; J1 b32; T1 b70 | **3** (4) |
| SRC-081 pipette | A b3; J1 b33-34 | **3** (3) |
| SRC-082 robot | J1 b34-35 | **2** (3) |
| SRC-083 microscope clip | A b1; C2 b10-11; J1 b35 | **4** (4) |
| SRC-084 tubes-dropper clip | J1 b33; T2 b71-73 | **4** (4) |
| SRC-085 drops clip | A b2 | **1** (3) |
| SRC-086 rice | B b6-7 | **2** (3) |
| SRC-087 sub-pixels | C3 b12-13 | **2** (4) |

**Existing sources:**

| Source | Beats used | Total (limit) |
|---|---|---|
| SRC-075 pocket watch | P2 b61 | **1** (2) |
| SRC-072 geranium today | L2a b45-47 | **3** (8) |
| SRC-017 RGB clip | U2 b76-77 | **2** (9) |
| SRC-070 citation | D b16-18; J2 b36-38 | **6** (8) |
| SRC-074 quote | J2 b36-38 | **3** (8) |
| SRC-004 Turner | D b14-18 | **5** |
| SRC-068 / SRC-067 / SRC-013 / SRC-014 | as v1 | |

**Components:**

| Component | Use | Total (limit) |
|---|---|---|
| VIS-034 CutoutRig | D, G, N, P1 | **4 shots** (4 an act) |
| VIS-077 LabBench | M b52-53; R1 b64 | **3 beats** (3 an act). v1 used 6: O no longer uses the bench, and R is split. |
| VIS-018 YearCounter | C1 b8-9 | **2** (2) |
| VIS-076 ScaleCompare | B, 7.94 s | 1 (6-12 s) |
| VIS-052 FootageMontage | A, J1 | **2** (2 an act) |
| VIS-016 FootagePlate | C2, C3, L2a, P2, T1, U2 | 12 beats (30) |
| VIS-054 WhatWeKnow | J2 | 1 |
| VIS-020 KineticLine | L1, U1 | 4 beats (12) |
| VIS-008 SplitComparisonCard | T2 | 3 beats (9) |
| VIS-078 plates | eye, study, geranium, glass | **4 plates** (6 an act). The `speck` scene is no longer used anywhere. |
| VIS-079 | — | 0 |
| VIS-080 | L1, L2b, U1 | 8 beats (12) |
| VIS-060 / VIS-061 stickers | B rice; P2 watch | |

**Pages:**
- Page shots are F and Q, 2 of the 3 allowed.
- E1 is PageStage on a plate. A plate counts as a picture, not a page.
- PageStage modes in order: spotlight (E1), lift (F), spotlight (Q). The same mode never comes twice in a row.

## 2. Ground check (no ground 3 shots running; graphite 23%)

A photo · B graphite · C1 graphite · C2 photo · C3 photo · D blur · E1 desk · E2 plate:eye · F blur · G desk · H graphite · I plate:study · J1 photo · J2 graphite · K plate:study · L1 art · L2a photo · L2b plate:geranium · M art · N blur · O plate:study · P1 blur · P2 photo · Q graphite · R1 art · R2 plate:eye · S plate:eye · T1 photo · T2 graphite · U1 art · U2 photo · V plate:study.

## 3. Transitions (29 scene changes, plus 3 cuts inside a scene)

| Shot | In | Shot | In | Shot | In |
|---|---|---|---|---|---|
| A | none (opens) | H | prism TRN-019 | P1 | slide |
| B | match TRN-015 | I | band TRN-011 | P2 | match |
| C1 | flood TRN-021 | J1 | match | Q | slide |
| C2 | slide TRN-007 | J2 | cut (in scene) | R1 | draft |
| C3 | **rgb TRN-027** | K | block TRN-012 | R2 | dive TRN-022 |
| D | morph TRN-009 | L1 | pageturn TRN-020 | S | cut (identical frames) |
| E1 | slide | L2a | lens TRN-017 | T1 | match |
| E2 | match | L2b | flood | T2 | cut (in scene) |
| F | draft TRN-002 | M | match | U1 | band |
| G | slide | N | iris TRN-023 | U2 | slide |
| | | O | band | V | band |

How this meets the limits:
- TRN-015 is used 6 times, under 1 in 3, and never twice in a row.
- TRN-021 is used 2 times (limit 2).
- TRN-011 is used 4 times, never twice in a row.
- TRN-002 is used 2 times.
- TRN-027, TRN-009, TRN-017, TRN-022, TRN-023, TRN-012, TRN-020 and TRN-019 are used once each.

## 4. Shot list

Key to each block:
- **Era / look:** the era and the look the shot uses.
- **On screen:** the assets the viewer sees, by ID.
- **Component:** the component, with its key props as `make_act1.py` writes them. All times are act seconds.
- **In / land / out:** how the shot enters, where the subject lands, and how it leaves.
- **Tag:** the shot's honesty or source tag.
- **Why:** the reason for the choice.

### A · LAB · b1-4 · 0.00-9.62
- **Era / look:** 1995, told with today's lab (modern look).
- **On screen:** SRC-083, SRC-085, SRC-081, SRC-080 (one each, in that order).
- **Component:** FootageMontage VIS-052, `frame: "full"`, `startSec: -1`, four clips cut on beat starts:

  | Clip | Time | Source | Settings |
  |---|---|---|---|
  | 1 | 0.00 | SRC-083 video | clipStart 0 |
  | 2 | 2.90 | SRC-085 video | clipStart 1 |
  | 3 | 5.26 | SRC-081 image | focus [0.6, 0.5] |
  | 4 | 7.48 | SRC-080 image | focus [0.35, 0.5] |

  - Clips run 2.1-2.9 s, inside the 1.5-3 s rule.
  - Each clip's label is `TODAY · NOT THE 1995 LAB`.
- **Overlay:**
  - Dateline `1995` at 0.00; `LONDON · CAMBRIDGE` added at 2.32.
  - Names at the lower right: `DAVID HUNT` 4.30 (over the drops clip), `JOHN MOLLON` 5.26, `PUBLISHED 1995` 6.26 (both over the pipette clip). No faces are under any name.
  - Chip `a speck of dried tissue` at 7.48, on the tweezers.
- **In / land / out:**
  - In: none; the act opens on footage.
  - Land: the eye ends on the tweezers' tip.
  - Out: a match cut on that tip into B's speck.
- **Tag:** the clip labels.
- **Why:** "A team … publishes" is people at work in a lab. Vox and Johnny Harris open on real footage, not a drawn plate. The engraved speck plate (VIS-079) is retired: 1995 gets no engraving paper.

### B · SCALE · b5-7 · 9.62-17.56
- **Era / look:** idea, today (clean Forest diagram).
- **On screen:**
  - ScaleCompare drawing: the speck (1 mm) and a grain (6.5 x 2.2 mm), drawn to scale.
  - SRC-086 real rice as a photo sticker.
- **Component:** ScaleCompare VIS-076, `layout: "beside"`, `pxPerMm` 130, `names: false`.
  - Speck rung at [640, 560], present from the cut. It sits where the tweezers' tip was.
  - Grain rung at [1330, 640], `atSec` 12.76.
  - `ruler {y: 800, x0: 300, mm: 10}`.
  - Subject amber, turning rose at 15.50.
  - Tag `TO SCALE · ILLUSTRATION`.
- **Overlay:**
  - Sticker SRC-086, crop [800, 500, 960, 720], at [1450, 290], w 440, `atSec` 12.76, edge 6, tilt 2. Its own tag reads `RICE · TODAY`.
  - One chip slot at [120, 130]:
    - `no bigger than about a millimetre` 11.20 (until 12.6)
    - `a grain of rice` 12.76 (until 15.3)
    - `part of a man's eye` 15.50 (accent)
- **In / land / out:**
  - In: match from A's tweezers tip.
  - Land: speck on the left third. The real rice lands at the top right on "grain", and the drawn grain is set down under it.
  - Out: a rose flood from the speck.
- **Tag:** `TO SCALE · ILLUSTRATION` on the drawing. The sticker's own tag is `RICE · TODAY`.
- **Why:** the real grain shows what rice is. The drawn pair keeps TO SCALE true (6.5 x 2.2 against 1 mm, fact-check row 05). The photo makes no size claim.

### C1 · YEARS · b8-9 · 17.56-23.36
- **Era / look:** idea (Forest).
- **On screen:** YearCounter VIS-018.
- **Component:** `from 0, to 151, unit "YEARS", countFromSec 20.86, lockSec 21.94, hitSec 21.94, startSec -1`.
- **Overlay:**
  - Label `1844 → 1995` at [960, 800], centred, 30 px, from 20.60. The dates are on screen before the count starts and while it locks (fact-check item 3).
  - Chip `kept dried, in air` 19.98 at [120, 130], until 23.3.
- **In / land / out:** in through a rose ColourFlood from the speck [640, 560]. The number is the subject. Out by a slide.
- **Sound:** SFX-015 + SFX-005 on the lock.
- **Why:** "Numbers built up" rule. It replaces v1's engraved count on the speck plate.

### C2 · OLD GUESS · b10-11 · 23.36-27.69
- **Era / look:** today (lab clip).
- **On screen:** SRC-083 video.
- **Component:** FootagePlate, `kind video, size [1280, 720], clipStartSec 8, push 0.02, startSec -1`.
- **Overlay:**
  - Chip `a very old guess` 25.00 at [120, 130], 72 px.
  - Ink strike (`strikeSec` 26.64, `inkStrike`) on "wrong".
- **In / land / out:** in by a slide; the chip is the subject. Out through the RGB split.
- **Tag:** `TODAY · NOT THE 1995 LAB`.
- **Why:** "about to prove … wrong" is the lab's job: the test is happening now. The struck chip carries the guess. v1's wash-drain on the speck plate goes.

### C3 · SCREEN · b12-13 · 27.69-31.85
- **Era / look:** today.
- **On screen:** SRC-087, the real sub-pixel macro.
- **Component:** FootagePlate, `kind image, size [2560, 2560], crop [0, 560, 2560, 1440], push 0.03, warmth [0, 0]`. There is no grade: the colour is the evidence.
- **Overlay:** label `TODAY · A SCREEN, CLOSE UP` 29.97 ("screen").
- **In / land / out:**
  - In: **TRN-027 RGBSplit**, the act's one effect, with SFX-020 at 27.62.
  - Out: morph (the frame shrinks into D's portrait card).
- **Why:** this is the screen line, so it gets the real macro. v1's engraved roundel goes.

### D · DALTON · b14-18 · 31.85-43.33
- **Era / look:** 1834 print (period).
- **On screen:** SRC-004, with SRC-070 citation text.
- **Component:** as built (CutoutRig, Turner print on its own blur).
- **Only change:** `transitionIn "morph"` with `fromShape [960, 540, 1920, 1080, 0]` (C3's full frame) and `toShape [620, 540, 560, 690, 6]`.
- **Theme:** Forest to Rose.
- **Tag:** `JOHN DALTON · 1834`.
- **Why:** it is already a real period print. The Gate 2 TASTE note about the duotone ground stays open for Sam.

### E1 · THE REAL EYE · b19 · 43.33-45.70
- **Era / look:** period plate (1803; Dalton's guess, made in 1794-98).
- **On screen:** SRC-076, the real Hooper plate, whole.
- **Component:** PageStage VIS-072, `mode "spotlight"`:
  - `file` eye_section…jpg, `imgSize [2338, 3050]`, `cols [0, 2338]`, `width 900`, `frames [{atSec 0, y 1600}]`.
  - `spot {box [430, 1000, 1480, 1400], atSec 45.22}`: the vitreous is lit and the rest dims (objects rule 6). The spot box surrounds the plate's own "Vitreous Humour" lettering without covering it.
  - `source "A DIAGRAM OF THE HUMAN EYE · 1803"`, `sourceAt "low-right"`.
  - `ground {kind: "paper", tone: "dark"}`.
- **Overlay:**
  - Label `DALTON'S GUESS` 44.25 at [120, 140], 40 px, on the desk, clear of the plate.
  - Label `COLOURS AS PRINTED · 1803` at the top right, 22 px, for the fact-check (see section 5, item 1).
- **In / land / out:**
  - In: a slide from D.
  - Land: the spotlight on "fluid" 45.42.
  - Out: a match cut at the vitreous (about [990, 550]) into E2.
- **Why:** real first. The line names a part of the eye ("the fluid"), so the real plate shows it. 1 beat: it is the real half of the E scene.

### E2 · BLUE GUESS (simulation) · b20-21 · 45.70-49.98
- **Era / look:** simulation of Dalton's guess (period plate).
- **On screen:** VIS-078 `eye`, drawn.
- **Component:** EngravingPlate, `scene eye, caption false, inkOnly true, startSec -1`, washes:
  - `coats {inSec -1, outSec 48.00}`
  - `lens {inSec -1}`
  - `vitreous {inSec 46.94, color prussian, opacity 0.8}`

  Plus fx dolly to 1.03 at [1000, 520].
- **Overlay:** `DALTON'S GUESS` held at [120, 140] from the shot start.
- **In / land / out:** in by a match from E1, so the drawing lands where the real vitreous was. Out by a drafting wipe.
- **Tag:** `SIMULATED · ILLUSTRATION · SIMPLIFIED`.
- **Why:** no real picture can show a tinted humour (rule 3). This is the only blue-fluid simulation in the act.

### F · YOUNG'S PAGE · b22-23 · 49.98-55.40
- **Component:** as built (PageStage `lift`, SRC-068).
- **Only change:** `transitionIn "draft"`, `{angle 8, dir right}`. It runs from a drawing into a document, and frees the lens transition for L2a.
- **Sound:** SFX-017 J-cut at 49.5 replaces SFX-003.

### G · RETINA · b24-27 · 55.40-65.65
- **Era / look:** period plate (1803; Young's 1807 guess).
- **On screen:** SRC-076, plus the Young quote (TXT-025).
- **Component:** CutoutRig VIS-034, `finish "paper"`, `lightFrom "top-left"`, `ground {paper, dark}`. One object:
  - SRC-076 main file, `size [2338, 3050]`, at [620, 540], w 620, `atSec -1`, `rest -1`.
  - `chip "A DIAGRAM OF THE HUMAN EYE · 1803"`.
  - `marks [{kind "bracket", at [1170, 2380], r 420, atSec 58.74, label "THE RETINA"}]`: along the back of the eye, in the plate's own pixels.
- **Overlay:**
  - Chip `Thomas Young` 56.38 at [1080, 160], until 58.5.
  - Quote `"…calculated to perceive red"` 61.16 at [1080, 330] + `YOUNG · 1807`.
  - Chip `fair guess` 64.72 (accent) at [1080, 700].
  - Label `YOUNG'S GUESS` 56.38, top right, 22 px.
- **In / land / out:** in by a slide (page to plate). The plate lands on the left third; the words sit in the right column. Out through a prism split.
- **Check:** the bracket and its label must miss the plate's own small lettering ("Retina", "Choroid", "Optic Nerve") on the 58.9 s still. Move `at` by up to ±120 px if needed.
- **Why:** "the retina, the back of the eye" is a named part, so the real plate shows it. v1's vermilion wash on a drawn retina goes: we never paint on a real source.

### H · PRISM · b28-30 · 65.65-72.93
As built (engraved SpectrumStrip). Its prism is a diagram of Dalton's 1798 words; no real picture exists.

### I · BOOKS · b31 · 72.93-75.67
As built (VIS-078 `study` shelf, ILLUSTRATION). The idea "most people went with it" has no real picture.

### J1 · THE LAB READS IT · b32-35 · 75.67-86.37
- **Era / look:** 1995, told with today's lab.
- **On screen:** SRC-080, SRC-084, SRC-081, SRC-082, SRC-083.
- **Component:** FootageMontage VIS-052, `frame "full"`, `startSec -1`, five clips:

  | Clip | Time | Source | Settings | Words |
  |---|---|---|---|---|
  | 1 | 75.67 | SRC-080 image | A's framing | "what did the speck say?" |
  | 2 | 78.55 | SRC-084 video | clipStart 0 | |
  | 3 | 80.61 | SRC-081 image | | "genes … pigments" |
  | 4 | 82.83 | SRC-082 image | | "over and over" |
  | 5 | 84.59 | SRC-083 video | clipStart 14 | "enough to read" |

  - Clips run 1.76-2.88 s.
  - Each label is `TODAY · NOT THE 1995 LAB`.
- **Overlay:**
  - Dateline `1995` 75.97, until 78.5.
  - Chips at [120, 130]: `the pigment genes` 80.61 (until 82.6), `over and over` 82.83 (until 84.4), `enough to read` 84.87 (until 86.2).
- **In / land / out:**
  - In: a match from I's front label [1400, 560] to the tweezers' tip (Rose to Forest).
  - Out: a hard cut on "They found" into J2.
- **Sound:** SFX-018 low under clip 4 (copies).
- **Why:** copying DNA "over and over" is something we can show happening in a real lab. v1's engraved strand and stacked copies go.

### J2 · WHAT THE SPECK SAID · b36-40 · 86.37-99.28
- **Era / look:** 1995 (clean Forest card).
- **On screen:** VIS-054 WhatWeKnow, plus the SRC-074 quote and the SRC-070 citation.
- **Component:** WhatWeKnow, `title "WHAT THE SPECK SAID"`, `side "left"`, `startSec -1` (the card is whole on the cut frame). Lines, each word for word from the narration:
  1. `They found the gene for one pigment,` 86.83
  2. `the one Young said was missing.` 88.73, `tickAtSec 90.85` (the hit)
  3. `The red one was there.` 91.79, `tickAtSec 92.59`
- **Overlay, right column:**
  - Quote `"a LW … opsin gene is present"` 86.83 at [1060, 330], 52 px, source `HUNT ET AL. · SCIENCE · 1995 · P. 985`, until 93.6.
  - Label `QUOTED FROM THE PAPER · WORDS LEFT OUT` 87.6 at [1060, 520], until 93.6.
  - Label `LW = THE LONG-WAVE ("RED") PIGMENT GENE` 88.73 at [1060, 570], until 93.6.
  - Chips `what was` 95.63 at [1060, 420], then `missing?` 96.49 (accent) at [1060, 520]. There is no slot and no label for the missing gene.
- **In / land / out:** in by a cut. The eye goes to the card, then to the quote. Out through a vermilion colour block into K (Forest to Rose).
- **Sound:**
  - SFX-027 typewriter under the quote at 86.83.
  - MUS-015 riser from 88.35.
  - SFX-025 at 90.85 on the tick.
  - Then near silence under "The red one was there."
- **Why:** this is Johnny Harris's running "what we know" list, beside the paper's own words, on a clean modern ground. It replaces v1's engraved flap card and gene slots. The quote and citation hold for 3 beats only, which keeps SRC-070 at 6 of 8.

### K · WRONG · b41-42 · 99.28-104.78
As built (study shelf, books struck and toppled, ILLUSTRATION).

### L1 · THE QUESTION · b43-44 · 104.78-109.79
As built (KineticLine on the blank plate).

### L2a · THE REAL FLOWER · b45-47 · 109.79-116.71
- **Era / look:** today.
- **On screen:** SRC-072, a real pink zonal geranium.
- **Component:** FootagePlate, `kind image, size [2600, 1733], crop [0, 0, 2600, 1462]` (the builder sets the crop so the flower head sits on the left third), `push 0.03, warmth [0, 0], startSec -1`.
- **Overlay:** chips at [120, 130], each followed by the next:
  - `a pink geranium` 112.15 (until 113.1)
  - `nothing rare` 113.27 (until 114.7)
  - `walked past this week` 114.89 (until 116.5)
- **In / land / out:** in through TRN-017 LensSettle (`durSec 0.7, blur 14`). Out through a pink ColourFlood from the flower head into L2b.
- **Tag:** `PHOTO TODAY`.
- **Why:** "the kind you've probably walked past this week" is today, and a real flower can show it.

### L2b · BY DAY, BY CANDLE · b48-51 · 116.71-126.04
- **Era / look:** simulation of what he reported (period plate).
- **On screen:** VIS-078 `geranium`, drawn.
- **Component:** EngravingPlate, `scene geranium, startSec -1, inkOnly true`.
  - Washes `petals`, `centres`, `leaves`, `zones`, `stems`, `buds`, all `inSec -1`: the flower is already pink on the cut, carried by the flood.
  - `geranium {flapSec 117.01, daySec 119.39, dayColour SKY, candleSec 121.16, candleColour RED, candlestick [200, 840]}`.
  - fx rays from the candlestick at 121.16, as built.
- **Overlay:**
  - Day chips 119.40 / 119.79, as built.
  - Quote `"what I called red"` 123.76, as built.
  - `REPORTED COLOURS` 117.0.
- **In / land / out:** in by the pink flood; the flower at [700, 480]. Out by a match into M's real cut-out.
- **Tag:** `ILLUSTRATION`.
- **Why:** nobody can photograph what Dalton saw. The drawn plate stays, tagged.

### M · BENCH: THE GUESS · b52-53 · 126.04-130.44
As built (LabBench in the drawn study, `RE-STAGED · SIMULATED`), 2 beats.

### N · THE REQUEST · b54-55 · 130.44-135.04
- **Era / look:** 1842 print, standing for Dalton in 1844 (period).
- **On screen:** SRC-077, the real Stephenson engraving.
- **Component:** CutoutRig, `finish "paper"`. One object:
  - `{srcId SRC-077, size [1250, 1950], at [620, 540], w 500, atSec -1, rest -1.5}`.
  - `marks [{kind "ring", at [490, 585], r 110, atSec 132.18}]`: his eye, in profile.
  - `ground {kind "blur", srcId SRC-077, size [1250, 1950], focus [0.45, 0.3], blurPx 34, brightness 0.5}`.
- **Overlay:**
  - Label `JOHN DALTON · ENGRAVED 1842` 130.60 at [1010, 420], 26 px.
  - Chip `examined, after he died` 132.72 at [1010, 560].
  - Dateline `MANCHESTER · 1844` 133.54.
- **In / land / out:** in through IrisBlink. The print lands on the left third; its own engraved lettering stays visible and uncovered. Out by a dark band.
- **Why:** this is the last likeness made before his death. It replaces v1's repeat of the 1834 print, so VIS-004's repeat exception is no longer needed.

### O · RANSOME · b56-57 · 135.04-139.86
- **Era / look:** 1844 (drawn study, period).
- **On screen:** VIS-078 `study`.
- **Component:** EngravingPlate, `scene study, view wide, study {props: true}`, fx dust 12. There is no LabBench, to respect VIS-077's 3 beats an act.
- **Overlay:**
  - Dateline `MANCHESTER · 1844` 135.04.
  - Chips `his doctor,` 136.26 and `Joseph Ransome` 137.34 (accent) at [1180, 800] / [1180, 890], in the wall's lower right, clear of the window and the framed eye.
- **In / land / out:** in by a dark band. Out by a slide.
- **Tag:** `ILLUSTRATION`.
- **Why:** no portrait of Ransome is registered. SRC-078 (the Manchester Royal Institution) is Planned and stays out.
- **Check:** if the lower wall reads empty on the 137.5 s still, add a CinemaFX dolly to 1.03 on the window.

### P1 · THE FLUIDS · b58-59 · 139.86-144.08
- **Era / look:** period plate (1803).
- **On screen:** SRC-076, in G's exact place (callback).
- **Component:** CutoutRig, as G.
  - Object `marks [{kind "ring", at [1237, 1700], r 640, atSec 140.94}]`: round the vitreous, outside its lettering.
  - `ground {kind "blur", srcId SRC-076, file eye_diagram_hooper1803_fullsheet_key_wellcome.jpg, size [5704, 6926], focus [0.5, 0.4], blurPx 30, brightness 0.6}`: the plate's own full sheet, blurred.
- **Overlay:**
  - Chips `the fluids of one eye` 140.94 at [1080, 300]; `watch-glasses` 142.24 (accent) at [1080, 420].
  - Label `COLOURS AS PRINTED · 1803`, top right, 22 px.
- **In / land / out:** in by a slide. Out by a match from the ring centre (screen about [620, 585]) into P2's glass.
- **Why:** "the fluids of one eye" names the humours, so the real plate shows them.

### P2 · WHAT A WATCH-GLASS IS · b60-61 · 144.08-150.38
- **Era / look:** today photo, plus an 1820-21 object.
- **On screen:** SRC-079, the real watch-glasses; SRC-075, the real pocket watch.
- **Component:** FootagePlate, `srcId SRC-079, kind image, size [1084, 1123], crop [0, 260, 1084, 610], push 0.02, warmth [0, 0], startSec -1`. The broken `_cutout.png` is not used.
- **Overlay:**
  - Sticker VIS-061 (`object: true`), SRC-075 file `pocketwatch_roskell1820_met199408_cutout.png`, size [1007, 1371], at [1500, 560], w 360, `atSec 147.72` ("like"), tilt 4, edge 0. Its tag is `A POCKET WATCH · 1820–21`.
  - Mark ring [1515, 615] r 145 at 148.88, on its crystal.
  - Chip `the glass over its face` 148.88 at [1000, 150].
  - Chips `small` 145.16, `shallow` 145.62, `curved` 146.10 at y 880 (x 120 / 380 / 720).
  - Label `A WATCH-GLASS · TODAY`, top right.
- **In / land / out:** in by a match. The glasses fill the frame. The watch pops in on the right third, then the ring. Out by a slide.
- **Sound:** SFX-026 on the watch landing; SFX-028 clink at 148.95.
- **Why:** rule 2 says the real watch-glass photo goes where "watch-glass" is explained. This replaces v1's drawn dish plus ObjectEntrance.

### Q · PELLUCID · b62-63 · 150.38-154.79
As built (PageStage `spotlight`, Henry 1854 p. 202, covers).

### R1 · BENCH: CLEAR · b64 · 154.79-157.83
- **Component:** LabBench as built, cut to beat 64.
  - The blue glass rests at the left (`inSec -2`) and stays (no `outSec`). Its label shows from -1, with no strike.
  - The clear glass comes from the right at 155.83. Label `RANSOME, 1844: FLUIDS CLEAR` 156.3.
  - `STUDY_GROUND(r)` with no drain.
- **Tag:** `RE-STAGED · SIMULATED`.
- **In / out:** in by a drafting wipe; out by a MacroDive into the framed eye on the wall [940, 330].
- **Why:** 1 beat, a callback of M's set-up. This keeps LabBench at 3 beats.

### R2 · THERE GOES THE GUESS · b65 · 157.83-160.59
- **Era / look:** simulation (period plate).
- **On screen:** VIS-078 `eye`, drawn, in E2's framing and state (blue vitreous, coats off).
- **Component:** EngravingPlate, `scene eye, caption false, startSec -1`, washes:
  - `vitreous {inSec -2, color prussian, opacity 0.8, outSec 158.73}`
  - `aqueous {off}`, `cornea {off}`

  The blue drains on "there goes".
- **Overlay:**
  - Chip `Dalton's guess` 157.9 at [120, 130], `strikeSec 158.73`, ink strike.
  - Label `SIMULATED · ILLUSTRATION` until 158.9, then `ILLUSTRATION · DRAWN`.
- **In / out:** in by a dive from R1's framed eye. Out by a plain cut to S, which opens on an identical frame (the L1/L2 precedent).
- **Why:** the struck guess plays out on the eye itself: the blue goes.

### S · FLAP 3 · b66-69 · 160.59-170.78
- **Component:** as built, except:
  - It opens in R2's end state: vitreous off from -1, with no blue.
  - `transitionIn "cut"`.
  - The `Ransome` chip moves to 161.97.
- **Tag:** `ILLUSTRATION · DRAWN`.
- **Why:** the 1982 photograph of the fragments is copyright and is not shown. The drawn fragments are honest.

### T1 · THE SPECK · b70 · 170.78-174.02
- **Era / look:** today.
- **On screen:** SRC-080 (callback of A's last clip and J1's first clip, same framing).
- **Component:** FootagePlate, `kind image, size [2560, 1668], crop [0, 114, 2560, 1440], push 0.02, startSec -1`.
- **Overlay:** chip `the speck` 172.22 at [150, 780], 64 px. No ring and no leader on the stock photo.
- **Tag:** `TODAY · NOT THE 1995 LAB`.
- **In / out:** in by a match from S's fragments [900, 580] to the tweezers' tip (Rose to Forest). Out by a cut on "Two famous guesses".

### T2 · TWO GUESSES · b71-73 · 174.02-181.25
- **Era / look:** 1844 against 1995, side by side, each in its own look.
- **On screen:** VIS-078 `glass` panel (left), SRC-084 clip (right).
- **Component:** SplitComparisonCard.
  - Left panel as built: `plate {scene glass, washes CLEAR_GLASS}`.
  - Right panel: `{srcId SRC-084, kind "video", file lab_tubes_dropper_mixkit17497.mp4, size [1280, 720], focus 0.5, clipStartSec 4, label " ", atSec -1}`.
  - Both panels are whole on the cut frame.
- **Overlay:**
  - Struck chips as built (ink).
  - Captions on dark chips: left `THE WATCH-GLASS · ILLUSTRATION`, then `FELL TO A WATCH-GLASS · 1844` 176.34; right `TODAY · NOT THE 1995 LAB`, then `FELL TO DNA FROM A SPECK · 1995` 178.69.
  - The top-left `ILLUSTRATION` label is removed: it now sits in the left caption.
- **Out:** a dark band.
- **Why:** each guess is shown in its own era's look.

### U1 · THE QUESTION · b74-75 · 181.25-186.31
- **Component:** as built (KineticLine with the softened geranium plate at the left, the question at the right).
- **Changes:**
  - `themeId FOREST`, `groundInTheme true`. The plate takes Forest's colour mood. This is the science question, and it avoids a sixth theme switch.
  - `transitionIn "band"` (dark): TornPaper is not for leaving footage.

### U2 · THE SCREEN AGAIN · b76-77 · 186.31-190.53
- **Era / look:** today.
- **On screen:** SRC-017, the live sub-pixel clip.
- **Component:** FootagePlate, `kind video, size [1920, 1080], push 0.02, warmth [0, 0], startSec -1`.
- **Overlay:**
  - Label `TODAY · A SCREEN, CLOSE UP` 188.29.
  - Chip `right now` 189.01 (accent) at [120, 130].
- **In / out:** in by a slide. Out by a dark band (Forest to Rose).
- **Why:** this bookends C3. The live clip glows "right now", where C3 is a still.

### V · SHELF · b78-81 · 190.53-200.60
As built (the study at night, in K's end state, fragments card, `1844 → 1995`).

## 5. For Sam and the fact-check (decisions this plan needs)
1. **The plate's vitreous is printed bluish-green.** Hooper's colourist coloured each part as a key; the full sheet has the key. This could be taken as Dalton's blue.
   - Proposed tag on E1 and P1: `COLOURS AS PRINTED · 1803`.
   - Alternatives: no tag, or a fact-checked line such as `COLOURED AS A KEY TO THE PARTS`.
2. **J2's quote now uses an ellipsis** (`"a LW … opsin gene is present"`, tagged `WORDS LEFT OUT`). The earlier ruling was the whole quote under a LATER slip. ShotOverlay quotes cannot hold a slip, so this needs a fresh ruling.
3. **Footage share.** FootagePlate plus montages now make about 49.5 s, 25% of act 1. The register cap is 15% of an episode (VIS-016, VIS-052). The new real-first rule needs this raised, or other acts kept lighter. Sam to decide.
4. **CutoutRig and portraits.** VIS-034 says "Not for portraits of real people", but D (inherited from Gate 2) and N use it for prints. A register note or exception is needed. ParallaxCutout cannot land on the left third or carry a ring.
5. **Tag wording.** Check `JOHN DALTON · ENGRAVED 1842` against the SRC-077 record. The print is lettered as engraved by J. Stephenson from a photographic picture.
6. **Beat_Sheet.** The beats, words and times are untouched. The ID columns (Visual, Source, Transition) of the changed beats must be updated so the Gate 1 register check counts the new sources on the beats above. This is not a script change.
7. **Shots outside the 2-4 beat layout rule.**
   - E1 and R1 run 1 beat each. Each is the real or callback half of a pair.
   - J2 and S run 5 beats each. Each has a structural change inside: the list's lines, and the flap.

## 6. Music and sound
- The music map is as in v1. MUS-018 runs under J1 and J2.
- Add sounds:
  - SFX-020 on the RGB split at 27.62.
  - SFX-024 on each slide (C2, E1, G, P1, Q, U2), 0.08 s before the cut.
  - SFX-026 on chip and label landings (the generator's `chips()` adds these).
  - SFX-028 clink at 148.95.
  - SFX-018 under J1 clip 4.
- There are no sounds on the montage's inner cuts. That keeps "a sound under about 1 in 3 cuts".

---
## 7. Generator changes (make_act1.py: apply in order)

### 1. Set-up
- `TRN`: add `"rgb": "TRN-027"`.
- Constants:
  ```
  HOOPER = {"srcId": "SRC-076", "file": SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", "size": [2338, 3050], "at": [620, 540], "w": 620}
  HOOPER_SHEET = SRC + "eye_diagram_hooper1803_fullsheet_key_wellcome.jpg"   # [5704, 6926]
  DALTON42 = {"srcId": "SRC-077", "file": SRC + "dalton_stephenson1842_litphil_wellcome.jpg", "size": [1250, 1950], "at": [620, 540], "w": 500}
  LAB = "TODAY · NOT THE 1995 LAB"
  KEEP = ["LOK-010", "MOT-013"]
  ```
  Plus the clip and photo paths listed in section 1.
- For every rebuilt shot (A, B, C1-3, E1, G, J1, J2, L2a, N, O, P1, P2, R2, T1, T2, U2): pass `drop=tuple(ids(B(...)))` and `extra=KEEP + [the IDs listed]`. The asset list is then what is on screen. The helpers add the TXT IDs, and the cue pass adds the SFX IDs.

### 2. Remove
- The old A, B, C, E, J, P, R_, T1 and U2 blocks.
- `labels(t2, ("ILLUSTRATION", 174.4, …))`.

### 3. A
```
shot(B(1,2,3,4), "A_lab", "FootageMontage", {frame:"full", startSec:-1, clips:[…]}, "cut", themeId=FOREST,
     extra=KEEP+["VIS-052","SRC-083","SRC-085","SRC-081","SRC-080"])
```
- Set `a["transitionIn"] = "cut"`.
- Clips (`atSec` in shot seconds):
  - SRC-083 video [1280, 720], atSec 0, clipStartSec 0
  - SRC-085 video [1280, 720], atSec 2.90, clipStartSec 1
  - SRC-081 image [2560, 1707], atSec 5.26, focus [0.6, 0.5]
  - SRC-080 image [2560, 1668], atSec 7.48, focus [0.35, 0.5]
  - All with `label: LAB`.
- Dateline and the three name labels as built.
- Chips: `chips(a, 64, [("a speck of dried tissue", 7.48, 120, 130, {})])`.
- Delete `honesty(a, …)`.

### 4. B
- Keep the ScaleCompare props, with these changes:
  - Speck rung `at [640, 560]`.
  - Grain rung `at [1330, 640]`.
  - `ruler {y: 800, x0: 300, mm: 10}`.
- `focus=[640, 560]` (measure the tweezers' tip on A's end still and put the speck there).
- Chips in one slot at [120, 130]:
  - `chips(b, 56, [("no bigger than about a millimetre", 11.20, 120, 130, {})], until=12.6)`
  - `chips(b, 64, [("a grain of rice", 12.76, 120, 130, {})], until=15.3)`
  - `chips(b, 56, [("part of a man's eye", 15.50, 120, 130, {"accent": True})])`
- Sticker: `ov(b)["stickers"] = [{"srcId": "SRC-086", "file": SRC + "rice_white_closeup_alchapar_unsplash.jpg", "size": [2400, 1802], "crop": [800, 500, 960, 720], "at": [1450, 290], "w": 440, "atSec": r(12.76), "tilt": 2, "tag": {"text": "RICE · TODAY"}}]`.
- `extra += ["SRC-086", "VIS-060"]`.

### 5. C1
```
shot(B(8,9), "C1_years", "YearCounter",
     lambda r: {"from": 0, "to": 151, "unit": "YEARS", "countFromSec": r(20.86), "lockSec": r(21.94), "hitSec": r(21.94), "startSec": -1},
     "flood", transition={"color": PIG["rose"], "at": [640, 560], "r0": 60}, themeId=FOREST, extra=KEEP+["VIS-018"])
```
- `labels(c1, ("1844 → 1995", 20.60, 960, 800, {"align": "center", "size": 30}))`
- `chips(c1, 64, [("kept dried, in air", 19.98, 120, 130, {})], until=23.3)`
- Cues: SFX-015 at 21.94, SFX-005 at 21.96.

### 6. C2
```
shot(B(10,11), "C2_old_guess", "FootagePlate",
     {"srcId": "SRC-083", "file": SRC + "lab_microscope_sampletubes_mixkit4733.mp4", "kind": "video", "size": [1280, 720], "clipStartSec": 8, "push": 0.02, "startSec": -1},
     "slide", themeId=FOREST, extra=KEEP+["VIS-016","SRC-083","TXT-020"])
```
- `chips(c2, 72, [("a very old guess", 25.00, 120, 130, {"strikeSec": 26.64})])`, then set `inkStrike=True` on that panel.
- `honesty(c2, LAB)`.
- Cue: SFX-024 at 23.28.

### 7. C3
```
shot(B(12,13), "C3_screen", "FootagePlate",
     {"srcId": "SRC-087", "file": SRC + "screen_subpixels_maltsev_unsplash.jpg", "kind": "image", "size": [2560, 2560], "crop": [0, 560, 2560, 1440], "push": 0.03, "warmth": [0, 0], "startSec": -1},
     "rgb", themeId=FOREST, extra=KEEP+["VIS-016","SRC-087"])
```
- `honesty(c3, "TODAY · A SCREEN, CLOSE UP", at=29.97)`.
- Cue: SFX-020 at 27.62, file low_whoosh_v1.

### 8. D
- `transition={"fromShape": [960, 540, 1920, 1080, 0], "toShape": [620, 540, 560, 690, 6], "fill": False}` (still `"morph"`).
- Nothing else changes.

### 9. E1
```
shot(B(19), "E1_real_eye", "PageStage",
     lambda r: {"srcId": "SRC-076", "file": HOOPER["file"], "imgSize": [2338, 3050], "mode": "spotlight", "cols": [0, 2338], "width": 900,
                "frames": [{"atSec": 0, "y": 1600}], "spot": {"box": [430, 1000, 1480, 1400], "atSec": r(45.22)},
                "source": "A DIAGRAM OF THE HUMAN EYE · 1803", "sourceAt": "low-right"},
     "slide", ground={"kind": "paper", "tone": "dark"}, extra=KEEP+["VIS-072","SRC-076"])
```
- `labels(e1, ("DALTON'S GUESS", 44.25, 120, 140, {"size": 40}))`
- `honesty(e1, "COLOURS AS PRINTED · 1803")`
- Cues: SFX-024 at 43.25, SFX-026 at 45.22.

### 10. E2
- The old `e` block, renamed `"E2_blue_guess"`, on `B(20, 21)`.
- Props: `dict(EYE_E, startSec=-1, washes={"coats": {"inSec": -1, "outSec": r(48.00)}, "lens": {"inSec": -1}, "vitreous": {"inSec": r(46.94), "color": "prussian", "opacity": 0.8}})`.
- `transitionIn "match"`, `focus=[990, 550]` (re-measure E1's spot centre on its still); remove the ink transition dict.
- `labels(e2, ("DALTON'S GUESS", 45.25, 120, 140, {"size": 40}))`.
- `honesty(e2, "SIMULATED · ILLUSTRATION · SIMPLIFIED")`.
- Remove the SFX-017 cue at 43.40.

### 11. F
- `"draft"`, `transition={"angle": 8, "dir": "right"}`.
- Replace the SFX-003 cue with SFX-017 at 49.50, file pencil_stroke.

### 12. G
```
shot(B(24,25,26,27), "G_retina", "CutoutRig",
     lambda r: {"finish": "paper", "lightFrom": "top-left",
                "objects": [dict(HOOPER, atSec=-1, rest=-1, chip="A DIAGRAM OF THE HUMAN EYE · 1803",
                                 marks=[{"kind": "bracket", "at": [1170, 2380], "r": 420, "atSec": r(58.74), "label": "THE RETINA"}])]},
     "slide", ground={"kind": "paper", "tone": "dark"}, extra=KEEP+["VIS-034","SRC-076"])
```
- `chips(g, 64, [("Thomas Young", 56.38, 1080, 160, {})], until=58.5)`
- `quote(g, "“…calculated to perceive red”", 61.16, 1080, 330, "YOUNG · 1807", size=56)`
- `chips(g, 72, [("fair guess", 64.72, 1080, 700, {"accent": True})])`
- `labels(g, ("YOUNG'S GUESS", 56.38, 1800, 84, {"align": "right", "size": 22}))`
- Delete the old `honesty(g, …)` and the SFX-017 at 54.90. Cue SFX-024 at 55.32.

### 13. J1
```
shot(B(32,33,34,35), "J1_lab", "FootageMontage", {frame:"full", startSec:-1, clips:[…]},
     "match", focus=[1400, 560], themeId=FOREST, extra=KEEP+["VIS-052","SRC-080","SRC-084","SRC-081","SRC-082","SRC-083"])
```
- Clips (shot seconds):
  - SRC-080 image, atSec 0, focus [0.35, 0.5]
  - SRC-084 video [1280, 720], atSec 2.88, clipStartSec 0
  - SRC-081 image, atSec 4.94
  - SRC-082 image, atSec 7.16
  - SRC-083 video, atSec 8.92, clipStartSec 14
  - All `label: LAB`.
- `dateline(j1, [("1995", 75.97)], until=78.5)`
- Chips at [120, 130]:
  - `chips(j1, 64, [("the pigment genes", 80.61, 120, 130, {})], until=82.6)`
  - `chips(j1, 64, [("over and over", 82.83, 120, 130, {})], until=84.4)`
  - `chips(j1, 64, [("enough to read", 84.87, 120, 130, {})], until=86.2)`
- Cue: SFX-018 at 82.83, dur 1.6, -30 dB.
- Delete the old J page-turn cue (SFX-016 at 75.67). The match cut takes no added sound.

### 14. J2
```
shot(B(36,37,38,39,40), "J2_what_we_know", "WhatWeKnow",
     lambda r: {"title": "WHAT THE SPECK SAID", "side": "left", "startSec": -1,
                "lines": [{"text": "They found the gene for one pigment,", "atSec": r(86.83)},
                          {"text": "the one Young said was missing.", "atSec": r(88.73), "tickAtSec": r(90.85)},
                          {"text": "The red one was there.", "atSec": r(91.79), "tickAtSec": r(92.59)}]},
     "cut", themeId=FOREST, extra=KEEP+["VIS-054","SRC-074","SRC-070"])
```
- `quote(j2, "“a LW … opsin gene is present”", 86.83, 1060, 330, "HUNT ET AL. · SCIENCE · 1995 · P. 985", size=52, until=93.6)`
- `labels(j2, ("QUOTED FROM THE PAPER · WORDS LEFT OUT", 87.6, 1060, 520, {"size": 22, "untilSec": 93.6}), ("LW = THE LONG-WAVE (“RED”) PIGMENT GENE", 88.73, 1060, 570, {"size": 24, "untilSec": 93.6}))`
- `chips(j2, 72, [("what was", 95.63, 1060, 420, {}), ("missing?", 96.49, 1060, 520, {"accent": True})])`
- Keep the cues SFX-027 at 86.83, MUS-015 at 88.35 and SFX-025 at 90.85. Drop the SFX-016 at 86.67.

### 15. L2a and L2b (replace the l2 block)
L2a:
```
shot(B(45,46,47), "L2a_real_flower", "FootagePlate",
     {"srcId": "SRC-072", "file": SRC + "geranium_cockley_unsplash.jpg", "kind": "image", "size": [2600, 1733], "crop": [0, 0, 2600, 1462], "push": 0.03, "warmth": [0, 0], "startSec": -1},
     "lens", transition={"durSec": 0.7, "blur": 14}, extra=KEEP+["VIS-016","SRC-072"])
```
- `honesty(l2a, "PHOTO TODAY")`
- Chips, each with its `until`:
  - `("a pink geranium", 112.15, 120, 130)` until 113.1
  - `("nothing rare", 113.27, 120, 130)` until 114.7
  - `("walked past this week", 114.89, 120, 130)` until 116.5
- Move the SFX-017 cue at 110.09 to an SFX-026 at 109.79.

L2b:
- The old l2 props on `B(48, 49, 50, 51)`, with `"startSec": -1` and every wash `inSec: -1`.
- `"flood"`, `transition={"color": PIG["rose"], "at": [flower centre on the L2a still], "r0": 60}`.
- Drop the `a pink geranium` chip. Keep the day chips, the quote, `REPORTED COLOURS` and `ILLUSTRATION`.

### 16. N
- `objects: [dict(DALTON42, atSec=-1, rest=-1.5, marks=[{"kind": "ring", "at": [490, 585], "r": 110, "atSec": r(132.18)}])]`
- `ground={"kind": "blur", "srcId": "SRC-077", "file": DALTON42["file"], "size": [1250, 1950], "focus": [0.45, 0.3], "blurPx": 34, "brightness": 0.5}`
- `drop=("VIS-004", "SRC-004")`, `extra=["VIS-034", "SRC-077"]`.
- Label: `("JOHN DALTON · ENGRAVED 1842", 130.6, 1010, 420, {"size": 26})`.
- Chip: `("examined, after he died", 132.72, 1010, 560, {})`.

### 17. O
```
shot(B(56,57), "O_ransome", "EngravingPlate", {"scene": "study", "view": "wide", "study": {"props": True}},
     "band", transition={"dir": "down", "tone": "dark"}, fx={"dust": {"count": 12, "opacity": 0.18, "color": "#7A4526"}},
     drop=("VIS-077",), extra=["TEX-005"])
```
- Dateline as built.
- Chips: `("his doctor,", 136.26, 1180, 800, {})`, `("Joseph Ransome", 137.34, 1180, 890, {"accent": True})`.
- `honesty(o, "ILLUSTRATION")`.

### 18. P1
```
shot(B(58,59), "P1_fluids", "CutoutRig",
     lambda r: {"finish": "paper", "lightFrom": "top-left",
                "objects": [dict(HOOPER, atSec=-1, rest=-1, chip="A DIAGRAM OF THE HUMAN EYE · 1803",
                                 marks=[{"kind": "ring", "at": [1237, 1700], "r": 640, "atSec": r(140.94)}])]},
     "slide", ground={"kind": "blur", "srcId": "SRC-076", "file": HOOPER_SHEET, "size": [5704, 6926], "focus": [0.5, 0.4], "blurPx": 30, "brightness": 0.6},
     extra=KEEP+["VIS-034","SRC-076"])
```
- Chips: `("the fluids of one eye", 140.94, 1080, 300, {})`, `("watch-glasses", 142.24, 1080, 420, {"accent": True})`.
- `honesty(p1, "COLOURS AS PRINTED · 1803")`.

### 19. P2
```
shot(B(60,61), "P2_watch_glass", "FootagePlate",
     {"srcId": "SRC-079", "file": SRC + "watchglass_lab_nested_navpreet_ccbysa.jpg", "kind": "image", "size": [1084, 1123], "crop": [0, 260, 1084, 610], "push": 0.02, "warmth": [0, 0], "startSec": -1},
     "match", focus=[620, 585], extra=KEEP+["VIS-016","SRC-079","SRC-075","VIS-061","MOT-015"])
```
- Sticker: `ov(p2)["stickers"] = [{"srcId": "SRC-075", "file": WATCH["file"], "size": [1007, 1371], "at": [1500, 560], "w": 360, "atSec": r(147.72), "tilt": 4, "edge": 0, "object": True, "tag": {"text": "A POCKET WATCH · 1820–21"}}]`
- Marks: `ov(p2)["marks"] = [{"kind": "ring", "atSec": r(148.88), "at": [1515, 615], "r": 145}]`
- Chips: `small` / `shallow` / `curved` at (120 / 380 / 720, 880); `the glass over its face` at 148.88, (1000, 150).
- `honesty(p2, "A WATCH-GLASS · TODAY")`.
- Cues: SFX-026 at 148.0, SFX-028 at 148.95.

### 20. R1 (replaces R_)
- `shot(B(64), "R1_bench_clear", "LabBench", …)`: as built, with these changes:
  - Blue glass without `outSec`, with `to`, without `strikeSec`.
  - Ground `STUDY_GROUND(r)` (no drain).
- Cue: SFX-028 at 156.60.
- Delete the SFX-026 at 158.73.

### 21. R2 (new)
```
shot(B(65), "R2_drain", "EngravingPlate",
     lambda r: {"scene": "eye", "caption": False, "startSec": -1,
                "washes": {"vitreous": {"inSec": -2, "color": "prussian", "opacity": 0.8, "outSec": r(158.73)}, "aqueous": {"off": True}, "cornea": {"off": True}}},
     "dive", transition={"focus": [940, 330], "r0": 30}, focus=[940, 330], extra=["TEX-005", "TXT-020"])
```
- `chips(r2, 72, [("Dalton's guess", 157.9, 120, 130, {"strikeSec": 158.73})])` with `inkStrike`.
- Labels: `("SIMULATED · ILLUSTRATION", 157.9, 1800, 84, {"align": "right", "size": 22, "untilSec": 158.9})` and `("ILLUSTRATION · DRAWN", 159.0, 1800, 84, {"align": "right", "size": 22})`.
- Cue: SFX-016 at 158.73, paper_move.

### 22. S
- `transitionIn "cut"`; delete `focus` and the match.
- Keep `washes` vitreous `off` (now R2's end state).
- Ransome chip at 161.97.

### 23. T1
```
shot(B(70), "T1_speck", "FootagePlate",
     {"srcId": "SRC-080", "file": SRC + "lab_tweezers_petri_nci_unsplash.jpg", "kind": "image", "size": [2560, 1668], "crop": [0, 114, 2560, 1440], "push": 0.02, "startSec": -1},
     "match", focus=[900, 580], themeId=FOREST, extra=KEEP+["VIS-016","SRC-080"])
```
- `chips(t1, 64, [("the speck", 172.22, 150, 780, {})])`
- `honesty(t1, LAB)`
- No marks.

### 24. T2
- `themeId=FOREST`.
- Right panel: `{"srcId": "SRC-084", "kind": "video", "file": SRC + "lab_tubes_dropper_mixkit17497.mp4", "size": [1280, 720], "focus": 0.5, "clipStartSec": 4, "label": " ", "atSec": -1}`.
- Captions: `("THE WATCH-GLASS · ILLUSTRATION", 174.02, 528, 882)` and `(LAB, 174.02, 1392, 882)`, on dark chips. Keep the two `FELL TO …` captions.
- `extra` adds SRC-084 and drops VIS-079.

### 25. U1 and U2
U1:
- `"band"`, `transition={"dir": "down", "tone": "dark"}`.
- `themeId=FOREST`, `groundInTheme=True`.

U2:
```
shot(B(76,77), "U2_screen", "FootagePlate",
     {"srcId": "SRC-017", "file": SRC + "rgb_pixels_mixkit258.mp4", "kind": "video", "size": [1920, 1080], "push": 0.02, "warmth": [0, 0], "startSec": -1},
     "slide", themeId=FOREST, extra=KEEP+["VIS-016","SRC-017"])
```
- `labels(u2, ("TODAY · A SCREEN, CLOSE UP", 188.29, 1800, 84, {"align": "right", "size": 24}))`
- `chips(u2, 72, [("right now", 189.01, 120, 130, {"accent": True})])`
- Delete the old `honesty(u2, …)`.

### 26. V
Unchanged (`"band"` dark; the theme returns to Rose through it).

### 27. Checks after the build
- `node scripts/ground-check.mjs`: expect PASS, with graphite at about 23%.
- `gate2-qa.mjs`: expect no match-cut or push pairs, and the PageStage modes not repeating.
- Re-measure every `focus` and `marks` point on the strict stills:
  - A→B: the tweezers' tip.
  - E1→E2: the spot centre.
  - G: the bracket.
  - P1→P2: the ring centre.
  - P2: the watch crystal.
  - S→T1: the fragment to the tip.
- Each move is at most 120 px.
- Update the module docstring's "Gate 2 changes from the plan" list to point to this file.
