# WCL-E02 act 1 "The opened eye": grounds v3, built the Vox / Johnny Harris way (Director, 2 Dec 2026)

Sam, 2 Dec 2026: "Can our backgrounds be like Vox or Johnny Harris backgrounds as well? Like how they create their
backgrounds and then we should also do that."

Read for this plan: `library/src/layers/Ground.tsx`, `scripts/ground-check.mjs`, `director/ep02-act01_plan_v2.md`,
`gate2_act1/make_act1.py`, `qa/WCL-E02-act01/look_sheet.jpg`, `rules/DIRECTOR.md` (rules 20-26), `rules/STYLE_GUIDE.md`,
`docs/studies/BACKGROUNDS_STUDY_2026-11-23.md`, `library/docs/studies/MAPS_AND_CINEMATICS_STUDY_2026-11-23.md`, the
registry (Active rows only) and `src/episodes/Episode.tsx` / `src/layers/OpticalStack.tsx` (how a ground is drawn).
The VOX / JOHNNY_HARRIS / TEXTURELABS texture studies are not in this repo. Their rules are used as DIRECTOR.md
rules 20-26 state them, plus the coordinator's six points (2 Dec).

**Unchanged:** beats, times, words, components, transitions, themes, overlays and sounds. Only grounds change, plus the
small component props in section 3. **Nothing is rendered and make_act1.py is not edited here.** A builder applies
section 4.

## 0. Why the act looks flat now (measured from the code, not just the look sheet)

1. **Forest shots are truly flat.** A `themeId` shot is wrapped in `ShotCanvas` (Episode.tsx), which paints the shot
   theme's `canvas` as one solid colour over the act's OpticalStack. That hides the act's blobs and texture, and Forest's
   own `optical.texture` (Grunge_352) is never drawn. B, C1, J2 and T2 are a solid #1D3A2E.
2. **`paper {tone: "dark"}` on Rose Clay is a flat rose sheet.** The dark branch paints `t.colors.canvas` with a 0.05
   alpha fibre. Its edge fall-off uses `dimMask`, which on Rose Clay is *cream* (rgba(229,191,175,0.86)), so the
   "vignette" lightens the edges instead of darkening them. The dark branch also ignores `tex`. This affects E1 and G
   (DIRECTOR_NOTES 2 Dec already flags this).
3. **The plates are bare cream.** EngravingPlate paints `P.laidPaper` with one 0.09-alpha fibre, and that fibre is drawn
   *over* the ink, which breaks rule 21. L1, U1 and the eye plates read as flat cream.
4. **Blur is over its limit.** LOK-028 allows 3 per act; D, F, N and P1 make 4.
5. **TODAY footage gets grain.** OpticalStack lays the act's grain over every shot, and LOK-038 "full mode on footage"
   adds fine grain. That breaks rule 25 and the coordinator's point 4.

## 1. The grounds we can build (existing kinds, what each becomes)

| Vox / JH ground | Our kind | Used here |
|---|---|---|
| Real scanned paper or card desk: grunge, warm grade, light fall-off, slow texture move | `paper` tone dark + `tex` + `light` + `falloff` (section 3.1) | E1, G, P1 (Rose card); B, J2 (Forest card) |
| The subject's own document, pale and large (Vox banknote) | `paper` + `source` (3.1); EngravingPlate `underlay` (3.3) | E1, E2, R2 (Dalton 1798 p. 43); S (Henry p. 202); L2b (Dalton 1798 p. 30) |
| Blurred, darkened copy of the shot's own photo | `blur` (as built) | D, F, N (3, the limit) |
| Collage pile of the act's own sources, blurred and dimmed | `collage` + `dim` + `tex` (3.2) | C1 (the record, 1834-1854), T2 (the two guesses) |
| Same map, dark under a spot / map that travels | `map` (MAP-011) | **none: gap** (section 6) |
| Inset frame on a deep ground for footage | FootageMontage `frame: "inset"` | not used: A and J1 stay full bleed (real footage, rule 25) |
| Film strip / contact sheet | none | **proposal only** (section 6) |
| Toned card with tritoned photos (Mapal) | `paper` dark + `tex` on the theme colour | G and P1 (Rose card under the Hooper print) |
| The act's period paper world | EngravingPlate `paper` (3.3) + art grounds | I, K, L1, L2b, M, O, R1, U1, V |

Texture placement (DIRECTOR rule 20, the coordinator's 1/2/3): **1 = ground** (textured ground, flat things on it),
**2 = object** (one textured hero on a quiet ground), **3 = collage/ensemble**. "1+hero" means a textured ground plus
one textured hero, the rule 23 ceiling.

## 2. Shot table (32 shots)

Era: P = period (1803-1854 composite), M = modern (1995 / today). Kinds in brackets are what ground-check counts.

| # | Shot (s) | Job | Era | Current ground | New ground + props + assets | Place. | Why |
|---|---|---|---|---|---|---|---|
| 1 | A_lab 0.00-9.62 | today's lab tells 1995 | M | footage full (photo) | **unchanged**: FootageMontage full bleed. Beat `clean: true` (3.4): no act grain on it | 2 | Real footage keeps its own surface (rule 25). No map: London/Cambridge 1995 is a gap that A does not need |
| 2 | B_scale 9.62-17.56 | a millimetre made visible (data) | M | flat Forest (graphite) | **Forest card desk** (desk): `{kind:"paper", tone:"dark", tex:"theme", light:{at:[960,560], size:1000, strength:0.12}}`, `groundInTheme: True` | 1+hero | Data stays flat on a textured card. The rice sticker is the one textured hero. Modern: the theme's own grunge, no paper, no film grain |
| 3 | C1_years 17.56-23.36 | 151 years kept dried | M (counting from P) | flat Forest (graphite) | **Collage of the record** (collage): `{kind:"collage", seed:5, dim:0.36, tex:"theme", items:[SRC-004 dalton_turner1834.jpg [996,1230]; SRC-077 dalton_stephenson1842_litphil_wellcome.jpg [1250,1950]; SRC-067 henry1854_p198.jpg [1600,2804]]}`, `groundInTheme: True` | 3 | "A source's distance in time" (VIS-050 best use). The 151 count sits crisp on the blurred pile of the 1834-1854 record. dim 0.36 keeps the number above 4.5:1 |
| 4 | C2_old_guess 23.36-27.69 | the lab today, "a very old guess" | M | footage (photo) | **unchanged**; `clean: true` | 2 | rule 25 |
| 5 | C3_screen 27.69-31.85 | real sub-pixels | M | photo still (photo) | **unchanged**; `clean: true` | 2 | rule 25; the act's one effect stays |
| 6 | D_dalton 31.85-43.33 | the man, the old answer | P | blur SRC-004 | **unchanged** (blur 1 of 3) | 2 | The byl blurred copy behind the sharp print is exactly the JH portrait ground |
| 7 | E1_real_eye 43.33-45.70 | the real 1803 plate, "Dalton's guess" | P | flat rose (desk) | **Rose card + Dalton's own page pale** (desk): `{kind:"paper", tone:"dark", tex:{file:TEX+"Texturelabs_Paper_367M.jpg", strength:0.22}, source:{srcId:"SRC-003", file:SRC+"dalton1798_p43.jpg", size:[1920,2813], focus:[0.5,0.42], zoom:1.15, opacity:0.16}, light:{at:[960,500], size:950, strength:0.22}, grain:0.05}`; assets + SRC-003, TEX-009 | 1+hero | Vox's banknote rule: p. 43 is where Dalton writes his blue-humour guess, so his own page lies pale under the plate the label calls his guess. The plate is the one hero |
| 8 | E2_blue_guess 45.70-49.98 | the blue-fluid simulation | P | bare cream plate (plate:eye) | **Plate on p. 43**: EngravingPlate `underlay:{srcId:"SRC-003", file:P43, size:[1920,2813], focus:[0.5,0.42], zoom:1.15, opacity:0.10}`, `paper:{light:{at:[990,520], size:1000, strength:0.15}, edge:0.3, stain:0.12}`; assets + SRC-003 | 1+hero | E1's page carries into E2's paper, so the cut reads as one sheet. The engraved eye is the one hero. Ink and washes stay crisp above the page |
| 9 | F_young_page 49.98-55.40 | Young's 1807 line, lifted | P | blur SRC-068, washed | **unchanged** (blur 2 of 3) | 1 | Already the page's own blurred copy (PageStage lift) |
| 10 | G_retina 55.40-65.65 | the back of the eye; Young's guess | P | flat rose (desk) | **Toned Rose card, lit from the top left** (desk): `{kind:"paper", tone:"dark", tex:{file:TEX+"Texturelabs_Paper_363M.jpg", strength:0.22}, light:{at:[560,420], size:900, strength:0.2}, grain:0.05}`; assets + TEX-009 | 2 | One real hero (the Hooper cut-out) on a quiet textured card. The light matches CutoutRig `lightFrom "top-left"`. SRC-068 is not used pale here: F + G would make 6 of 6 |
| 11 | H_prism 65.65-72.93 | the red end dims (data + quote) | P | Rose canvas (graphite) | **unchanged kind**: the act canvas (Rose + Paper_373 + blobs), already textured | 1 | Pure data stays flat on the theme's textured canvas (STYLE "under data: no art"). Graphite is now 6% of the act |
| 12 | I_books 72.93-75.67 | most people went with it | P | study plate (plate:study) | plate + `paper:{light:{at:[1500,300], size:1100, strength:0.14}, edge:0.3}` (light above the art; the study scene fills its own wall) | 2 | The drawn world is its own ground. Add only light fall-off |
| 13 | J1_lab 75.67-86.37 | the lab reads the speck | M | footage (photo) | **unchanged**; `clean: true` | 2 | rule 25 |
| 14 | J2_what_we_know 86.37-99.28 | the running list (evidence) | M | flat Forest (graphite) | **Forest card desk, lit at the list** (desk): `{kind:"paper", tone:"dark", tex:"theme", light:{at:[560,520], size:1000, strength:0.14}}`, `groundInTheme: True` | 1 | JH's case-file sidebar sits on a lit card. The list card and quote stay flat. No source pale: SRC-074/070 have no licensed image |
| 15 | K_wrong 99.28-104.78 | Young's guess falls | P | study plate | plate + `paper` as I | 2 | as I (callback) |
| 16 | L1_question 104.78-109.79 | the hinge question | P | flat cream blank plate (art) | **Blank plate, lit**: BLANK + `plate.paper:{stain:0.16, light:{at:[960,470], size:900, strength:0.2}, edge:0.35}` | 1 | The question on a lit sheet of laid paper with stain and fall-off, the way Vox puts title words on a lit desk. The blank plate stays the motif that becomes L2b |
| 17 | L2a_real_flower 109.79-116.71 | a pink geranium, today | M | photo | **unchanged**; `clean: true` | 2 | rule 25 |
| 18 | L2b_geranium 116.71-126.04 | by day, by candle; "what I called red" | P | plate:geranium | plate + `underlay:{srcId:"SRC-029", file:SRC+"dalton1798_p30.jpg", size:[1920,2934], focus:[0.5,0.5], zoom:1.1, opacity:0.08, inSec:r(123.76)-0.3}` + `paper:{stain:0.12, edge:0.3}`; assets + SRC-029 | 1+hero | The quote's own page comes up faintly under the flower as Dalton's words are read: the subject's material is the ground. Drop it if the quote chip falls under 4.5:1 |
| 19 | M_bench_guess 126.04-130.44 | demonstration: the blue fluid | P | study art ground (art) | art + `plate.paper:{light:{at:[700,520], size:1000, strength:0.16}, edge:0.3}` | 3 | Bench objects (geranium, leaf, glass) together on the drawn wall: an ensemble held by the bench |
| 20 | N_request 130.44-135.04 | the 1842 engraving, his eye | P | blur SRC-077 | **unchanged** (blur 3 of 3). Map gap: with a registered c.1840s Manchester map this becomes `map` under "MANCHESTER · 1844" | 2 | Portrait, so the blur plate. SRC-009 (1794) is "not for Manchester after about 1800" |
| 21 | O_ransome 135.04-139.86 | his doctor, the study | P | study plate | plate + `paper` light as I | 2 | as I |
| 22 | P1_fluids 139.86-144.08 | the fluids of one eye | P | blur Hooper sheet (4th blur) | **Rose card + the plate's own sheet pale** (desk): `{kind:"paper", tone:"dark", tex:{file:TEX+"Texturelabs_Paper_367M.jpg", strength:0.2}, source:{srcId:"SRC-076", file:HOOPER_SHEET, size:[5704,6926], focus:[0.5,0.4], zoom:1.3, opacity:0.18}, light:{at:[600,460], size:950, strength:0.2}, grain:0.05}` | 1+hero | Brings blur back to 3. The plate's own full sheet with its key lies pale under the cut-out, which is the coordinator's "Hooper plate's own paper". It reads unlike G's plain card |
| 23 | P2_watch_glass 144.08-150.38 | the real glasses, the real watch | M | photo | **unchanged**; `clean: true` | 2 | rule 25 (the watch sticker is the one hero) |
| 24 | Q_pellucid 150.38-154.79 | the one lit line (page 2 of 3) | P | Rose canvas (graphite) | **unchanged kind** (the act's textured canvas; the spotlight page fills the frame) | 2 | The page is the hero and gets nothing added. The page-ground rotation is E1 desk / F blur / Q canvas |
| 25 | R1_bench_clear 154.79-157.83 | demonstration: fluids clear | P | study art ground | art + `plate.paper` as M | 3 | as M |
| 26 | R2_drain 157.83-160.59 | the blue drains: the guess goes | P | bare cream eye plate | plate + `underlay` as E2 with `outSec: r(158.73)` (fades out over 0.6 s with the blue), `paper` as E2; assets + SRC-003 | 1+hero | Dalton's guess-page leaves with the guess: the ground is the change itself |
| 27 | S_flap 160.59-170.78 | he kept them dried; the fragments | P | bare cream eye plate | plate + `underlay:{srcId:"SRC-067", file:SRC+"henry1854_p202.jpg", size:[1600,2804], crop:[0,520,1600,2284], focus:[0.5,0.5], zoom:1.1, opacity:0.10, inSec:r(161.97)}` + `paper` as E2; fx dust stays | 1+hero | On "Ransome" his own account comes up under the plate where Dalton's page had been. The crop leaves out Q's covered top block (the phrenology passage stays unseen) |
| 28 | T1_speck 170.78-174.02 | the speck, today | M | photo | **unchanged**; `clean: true` | 2 | rule 25 |
| 29 | T2_two_guesses 174.02-181.25 | recap: two famous guesses | M frame on P sources | flat Forest (graphite) | **Collage of the two guesses** (collage): `{kind:"collage", seed:8, dim:0.34, tex:"theme", items:[SRC-003 dalton1798_p43.jpg [1920,2813]; SRC-068 young1807_v2_p315.jpg [2262,3074]; SRC-076 eye_section_kirtland_hooper1803_wellcome.jpg [2338,3050]; SRC-067 henry1854_p199.jpg [1600,2804]]}`, `groundInTheme: True` | 3 | Faceless/JH recap: the sharp split card on the pile of the very sources the two guesses and their end came from. Collage 2 of 2 |
| 30 | U1_question 181.25-186.31 | the question: what was different? | P plate, science line | flat cream geranium plate (art) | art + `plate.paper:{stain:0.14, light:{at:[1300,420], size:900, strength:0.18}, edge:0.35}` (light on the word column) | 1 | Lit laid paper with fall-off. The theme and contrast question stays with the builder/Designer (STYLE finish 1) |
| 31 | U2_screen 186.31-190.53 | the live sub-pixels | M | footage | **unchanged**; `clean: true` | 2 | rule 25 |
| 32 | V_shelf 190.53-200.60 | the fragments wait | P | study night plate | plate + `paper:{edge:0.4}` (the night glaze and light band stay the light) | 2 | Only fall-off. The period finish (dust) is fine here |

**Ground check of the new order** (simulated on the current act JSON with these kinds): photo > desk > collage > photo >
photo > blur > desk > plate:eye > blur > desk > graphite > plate:study > photo > desk > plate:study > art > photo >
plate:geranium > art > blur > plate:study > desk > photo > graphite > art > plate:eye > plate:eye > photo > collage >
art > photo > plate:study. **PASS**: no run of 3, 9 kinds, graphite 6% (11.7 s). Shares: photo 25%, desk 19% (LOK-027
limit ~35%), plate:study 12%, blur 11%, art 9%, plate:eye 9%, collage 6%, plate:geranium 5%. Limits: blur 3 (D, F, N),
collage 2 (C1, T2), map 0.

**Asset budget added by grounds** (beats; totals for the episode with plan v2's counts):

| ID | Added | New total (limit) |
|---|---|---|
| SRC-003 Dalton 1798 p. 43 | E1 1, E2 2, R2 1, T2 3 | 7 (10) |
| SRC-029 Dalton 1798 p. 30 | L2b 4 | 4 (18) |
| SRC-067 Henry 1854 | C1 2, S 4, T2 3 (+ Q 2) | 11 (40) |
| SRC-068 Young 1807 | T2 3 (+ F 2) | **5 (6)**: 1 left for acts 2-7 |
| SRC-076 Hooper | T2 3 (P1 now ground, still counted) | **10 (14)**: 4 left (plan v2 said 7) |
| SRC-077 Dalton 1842 | C1 2 (+ N 2) | 4 (6) |
| SRC-004 Turner | C1 2 (+ D 5) | 7 (37) |
| TEX-009 files | Paper_367: E1 1 + P1 2; Paper_363: G 4 | 7 beats (80 per episode; 12 per file) |

`tex: "theme"` (B, J2, C1, T2) uses the theme's own registered texture (LOK-037 Grunge_352), which is already drawn on
every shot by OpticalStack. It is not a new TEX-009 use. **Registry check to confirm:** none of the SRC-003/029/067
"Not for: decoration" lines blocks a pale ground that sits under its own subject. If the check reads it that way, the
register needs a note: "as the subject's own material, pale under its diagram (DIRECTOR rule 20, ground)".

## 3. Component changes (small props on existing kinds; spec for a builder, not applied)

### 3.1 Ground.tsx `paper` (LOK-027)
Type: `{ kind:"paper"; seed?; tone?: "light"|"dark"; tex?: {file; strength?; blend?: "multiply"|"overlay"|"soft-light"} | "theme"; source?: GroundSource; light?: {at:[x,y]; size?: number; strength?: number}; falloff?: string; grain?: number }`
with `GroundSource = { srcId; file?; size:[w,h]; crop?:[x,y,w,h]; focus?; zoom?; opacity?; inSec?; outSec? }`.
1. **Dark branch takes `tex`**, as the light branch already does: one `<Img>` under the fibre, `objectFit cover`,
   `scale(z*1.04)`, blend `tex.blend ?? "multiply"`, strength 0-0.3 (same throw), `filter grayscale(0.6) sepia(0.25)`.
   `tex: "theme"` uses `t.optical.texture` (file, blend, strength, capped at 0.3) and adds no TEX-009 asset.
2. **`source`**: the subject's own page, pale and large. Drawn after the tex layer with `useSourceFile(srcId, file)`
   called unconditionally (as map/blur do, with the eslint comment). Use the `cover(size, zoom ?? 1.15, focus)` box,
   `crop` (when given) as an inner offset box, filter `grayscale(0.7) sepia(0.2) contrast(0.9)`, mixBlendMode
   `multiply` on a light theme and `soft-light` on a dark one, opacity 0.06-0.2 (throw outside). It fades in over 0.6 s
   from `inSec` and out over 0.6 s from `outSec` (shot seconds). It moves with the texture zoom `z`.
3. **`light`**: a warm pool, `radial-gradient(circle at x y, rgba(255,240,215,strength) 0%, transparent size px)`,
   mixBlendMode `soft-light`, strength 0-0.35 (default 0.2), size default 900.
4. **`falloff`** (fixes the cream vignette): the dark-branch edge colour becomes `spec.falloff ?? (isLightTheme(t) ?
   "rgba(74,46,42,0.55)" : t.colors.dimMask)`. #4A2E2A is Rose Clay's dark (STYLE finish 4). Apply it to the last
   radial `ellipse at 50% 50%, transparent 50% → falloff 100%`.
5. **`grain`** 0-0.08: one static fine-noise rect (`feTurbulence baseFrequency 1.4`, numOctaves 1, overlay). It does
   not step with frames: card grain, not film grain, so it is fine on modern shots too. Period film grain stays with
   OpticalStack / LOK-038.
6. Optional: the light branch takes `source`, `light` and `grain` the same way.

### 3.2 Ground.tsx `collage` (VIS-050)
Add `dim?: number` (dark-theme brightness of the pile, 0.3-0.6, default 0.5; throw outside) in place of the fixed
`brightness(0.5)`. Add `tex?: GroundTex | "theme"`, drawn on the canvas under the pieces as in 3.1.1, so the gaps
between pieces are card and not a flat colour. `file` per item is already supported.

### 3.3 EngravingPlate (VIS-078)
1. `underlay?: GroundSource` (same shape as 3.1). The subject's page, drawn **between the `P.laidPaper` background and
   the camera div, under the art svg**, inside the same `scale(life)` wrapper so it moves with the plate. multiply,
   0.06-0.14 (throw outside), `inSec`/`outSec` fades. Where a scene fills its sheet opaquely (check eye.tsx's plate
   area on the E2 still), put it inside the svg right after that fill and before the line groups. It must never be
   drawn over ink.
2. `paper?: { stain?: number; light?: {at; size?; strength?}; edge?: number }`. `stain` (0-0.2) is a low-frequency
   mottle (`feTurbulence 0.006`, 3 octaves, warm brown) **under** the art. `light` is the warm soft-light pool and
   `edge` (0-0.45) the warm fall-off (#4A2E2A at that alpha at the corners), both **above** the art as light passes,
   like NightGlaze. That is light, not texture on the ink.
3. Move `<Fibre>` from the top svg to under the art (rule 21: it currently lies over the ink at 0.09).
4. Art grounds pass it through: `{kind:"art", art:"engraving", plate:{paper:{...}}}` already spreads `plate` into
   EngravingPlate, so this needs no Ground.tsx change.

### 3.4 Episode.tsx / OpticalStack.tsx
1. **ShotCanvas draws its theme's texture.** Export the canvas layer of OpticalStack (canvas, blobs, `optical.texture`)
   as `OpticalGround`, and render it in ShotCanvas in place of the solid colour. Then a Forest shot with no ground is
   textured Forest card, not #1D3A2E.
2. **`clean?: boolean` on a Beat** (TODAY footage): Episode passes `grain={!beat.clean}` to OpticalStack (new prop,
   default true), and the grain/grade layers are skipped for that shot. Gate 3 note: LOK-038 LiftFinish's "fine grain"
   in full mode must also skip these shot ranges (A, C2, C3, J1, L2a, P2, T1, U2). That conflicts with the STYLE_GUIDE
   look-lift line "full mode on ... footage"; rule 25 wins (needs Sam's nod at Gate 3).

### 3.5 scripts/ground-check.mjs (optional, a warning only, no rule change)
WARN "flat ground" on a `paper` dark ground with none of `tex`/`source`/`light`, and on an `inset` ground. The PASS/FAIL
rules stay as they are.

### 3.6 New components: proposals only, not for this act
- **ContactStrip** (the BACKGROUNDS_STUDY's planned VIS-051; that ID is now SourcePageStory, so it needs a new ID):
  sprocketed frames of registered photos with a slide and a drawn ring. A candidate for "over and over" (J1) in a
  later act, though J1's sources are at their caps.
- **Map ground for 1844 Manchester**: needs a source (section 6), not a component. MAP-011 exists.

## 4. Generator changes (make_act1.py: apply in order, after the current builder's edits)

1. **Constants** (after `SRC =`): `TEX = "public/assets/textures/texturelabs/"`, `P43 = SRC + "dalton1798_p43.jpg"`,
   `P30 = SRC + "dalton1798_p30.jpg"`, `P202 = SRC + "henry1854_p202.jpg"`.
   `ROSE_CARD = lambda tex, light, **kw: {"kind": "paper", "tone": "dark", "tex": {"file": TEX + tex, "strength": 0.22}, "light": light, "grain": 0.05, **kw}`
   `FOREST_CARD = lambda at: {"kind": "paper", "tone": "dark", "tex": "theme", "light": {"at": at, "size": 1000, "strength": 0.13}}`
   `PLATE_PAPER = {"stain": 0.12, "edge": 0.3}` and `PLATE_LIGHT = lambda at, s=0.15: {"light": {"at": at, "size": 1000, "strength": s}, "edge": 0.3}`.
2. **`shot()` asset bookkeeping:** the gid map becomes
   `{"blur": "LOK-028", "paper": "LOK-027", "inset": "LOK-029", "collage": "VIS-050", "map": "MAP-011"}.get(kind, "VIS-078")`.
   Then add every ground source: `g.get("srcId")`, `g.get("source", {}).get("srcId")` and each `items[i]["srcId"]`.
   Add `"TEX-009"` when `isinstance(g.get("tex"), dict)`. Also add `props["underlay"]["srcId"]` when a shot's props
   carry one (a `need()` after the call is fine).
3. **B:** `ground=FOREST_CARD([960, 560]), groundInTheme=True`.
4. **C1:** `ground={"kind": "collage", "seed": 5, "dim": 0.36, "tex": "theme", "items": [{"srcId": "SRC-004", "file": SRC + "dalton_turner1834.jpg", "size": [996, 1230]}, {"srcId": "SRC-077", "file": DALTON42["file"], "size": [1250, 1950]}, {"srcId": "SRC-067", "file": SRC + "henry1854_p198.jpg", "size": [1600, 2804]}]}, groundInTheme=True`.
5. **A, C2, C3, J1, L2a, P2, T1, U2:** `clean=True` (a beat key; Episode reads it, 3.4.2).
6. **E1:** `ground=ROSE_CARD("Texturelabs_Paper_367M.jpg", {"at": [960, 500], "size": 950, "strength": 0.22}, source={"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.16})`.
7. **E2:** in the props dict add `"underlay": {"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.10}, "paper": {**PLATE_PAPER, **PLATE_LIGHT([990, 520])}`; `need(e2, "SRC-003")`.
8. **G:** `ground=ROSE_CARD("Texturelabs_Paper_363M.jpg", {"at": [560, 420], "size": 900, "strength": 0.2})`.
9. **I, K, O:** add `"paper": PLATE_LIGHT([1500, 300], 0.14)` to the props (O is a plain dict: add the key).
10. **J2:** `ground=FOREST_CARD([560, 520]), groundInTheme=True`.
11. **L1:** `BLANK["plate"]["paper"] = {"stain": 0.16, **PLATE_LIGHT([960, 470], 0.2), "edge": 0.35}`.
12. **L2b:** props add `"underlay": {"srcId": "SRC-029", "file": P30, "size": [1920, 2934], "focus": [0.5, 0.5], "zoom": 1.1, "opacity": 0.08, "inSec": r(123.76) - 0.3}, "paper": PLATE_PAPER`; `need(l2b, "SRC-029")`.
13. **STUDY_GROUND (M, R1):** add `"paper": PLATE_LIGHT([700, 520], 0.16)` inside `plate`.
14. **P1:** replace the blur ground with `ROSE_CARD("Texturelabs_Paper_367M.jpg", {"at": [600, 460], "size": 950, "strength": 0.2}, source={"srcId": "SRC-076", "file": HOOPER_SHEET, "size": [5704, 6926], "focus": [0.5, 0.4], "zoom": 1.3, "opacity": 0.18})`, with tex strength 0.2.
15. **R2:** props add `"underlay": {"srcId": "SRC-003", "file": P43, "size": [1920, 2813], "focus": [0.5, 0.42], "zoom": 1.15, "opacity": 0.10, "outSec": r(158.73)}, "paper": {**PLATE_PAPER, **PLATE_LIGHT([940, 520])}`; `need(r2, "SRC-003")`.
16. **S:** props add `"underlay": {"srcId": "SRC-067", "file": P202, "size": [1600, 2804], "crop": [0, 520, 1600, 2284], "focus": [0.5, 0.5], "zoom": 1.1, "opacity": 0.10, "inSec": r(161.97)}, "paper": {**PLATE_PAPER, **PLATE_LIGHT([940, 520])}`; `need(s_, "SRC-067")`.
    R2 → S stays a continuation: S opens with no p. 43 (R2 ended with it gone) and p. 202 comes up on "Ransome".
17. **T2:** `ground={"kind": "collage", "seed": 8, "dim": 0.34, "tex": "theme", "items": [{"srcId": "SRC-003", "file": P43, "size": [1920, 2813]}, {"srcId": "SRC-068", "file": SRC + Y7 + ".jpg", "size": [2262, 3074]}, {"srcId": "SRC-076", "file": HOOPER["file"], "size": [2338, 3050]}, {"srcId": "SRC-067", "file": SRC + "henry1854_p199.jpg", "size": [1600, 2804]}]}, groundInTheme=True`.
18. **U1:** `GER_TRUE["plate"] = {"paper": {"stain": 0.14, **PLATE_LIGHT([1300, 420], 0.18), "edge": 0.35}}`.
19. **V:** props add `"paper": {"edge": 0.4}`.
20. **Docstring:** add "Grounds v3 (director/ep02-act01_grounds_v3.md): Vox/JH grounds; component props Ground paper
    source/light/falloff/grain/tex theme, collage dim/tex, EngravingPlate underlay/paper, Beat clean."
21. **Checks after the build** (no render needed for these): `node scripts/ground-check.mjs src/episodes/ep02-act01.json`
    should PASS with the order in section 2; `registry-check` for the source beat counts above; `gate2-qa`. Then
    still-check B, C1, E1, E2, G, J2, L1, P1, S, T2 and U1 for: text contrast over the collage and pale pages (4.5:1),
    no page text under a chip (DIRECTOR_NOTES 24 Nov), no texture on ink, and the edge fall-off reading warm dark
    rather than cream.

## 5. What changes on screen, in one line each
- Rose clay behind the eye plate (E1, G, P1): a lit, scanned rose card with dark warm edges. Under E1, Dalton's
  own guess page lies pale; under P1, the plate's own sheet.
- Forest behind B, C1, J2, T2: B and J2 get a Forest card with grunge and a pool of light; C1 and T2 get a blurred pile
  of the act's real sources.
- Cream behind L1, U1 and the eye plates: laid paper with stain, a light pool and fall-off. The eye plates carry the
  story's pages: Dalton's p. 43 under the guess, gone when it drains; Ransome's p. 202 when he keeps the fragments.
- Black behind D and N: the blur plates stay (portraits). N becomes a lit 1844 map once a map source is registered.
- TODAY footage: cleaner, with no grain laid on.

## 6. Gaps
1. **No 1840s Manchester map is registered.** SRC-009 (1794) is "not for Manchester after about 1800", and SRC-045
   Kitchin 1794 is for journeys. To have N (and O's dateline) on a lit map under "MANCHESTER · 1844", register a public
   domain plan of c.1840-1851 (for example the Ordnance Survey Manchester and Salford town plan of 1849-51, or
   Bancks/Adshead), tagged with its year. Then N's ground becomes `map` (MAP-011) and a blur slot is freed.
   `manchester_royal_infirmary_morton_c1855_wellcome.jpg` is on disk but is not a registered row. SRC-078 (Royal
   Institution) is Planned.
2. **London / Cambridge 1995:** no modern map. A does not need one (it is full-bleed footage). If one is wanted later,
   it must be a registered modern map tagged TODAY.
3. **Footage textures:** rule 25 against LOK-038's full-mode grain on footage (3.4.2) needs Sam's decision at Gate 3.
4. **Source caps:** SRC-068 ends at 5/6 and SRC-076 at 10/14 for the episode. Acts 2-7 must budget for this, or T2's
   collage drops SRC-068/076 for SRC-004/SRC-077 (still a pass).
5. **The VOX / JOHNNY_HARRIS / TEXTURELABS texture study files are not in this repo** (only BACKGROUNDS and
   MAPS_AND_CINEMATICS are). The rules were taken from DIRECTOR.md rules 20-26 and the coordinator's summary.
