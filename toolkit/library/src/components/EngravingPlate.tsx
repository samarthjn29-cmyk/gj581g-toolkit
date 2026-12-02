import React, { useId } from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { useTheme } from "../themes";
import { HatchDefs } from "../layers/EngravingHatch";
import { W, H, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";
import { P, PlateContext, WashDefs, Flap, Roundel, clamp, inOut, type PlateCtx, type WashMap, type FlapRender, type Hinge, type RoundelSpec } from "./engraving/core";
import { EyeArt, FragmentsCard } from "./engraving/eye";
import { SpeckArt, SpeckCardView, speckFlap, SPECK_WORLD, SPECK_VIEWS, SPECK_ROUNDEL, PILE, type SpeckOptions } from "./engraving/speck";
import { GeraniumArt, GeraniumUnder, CandleGlaze, geraniumFlap, GERANIUM_ROUNDEL, type GeraniumOptions } from "./engraving/geranium";
import { StudyArt, NightGlaze, GlassArt, STUDY_VIEWS, type StudyOptions } from "./engraving/study";
import { LightPool, PaleSource, type GroundSource } from "../layers/PaleSource";

// VIS-078 EngravingPlate (Sam, 2 Dec 2026: "Go with the hand coloured engraving."). The 1840s medical-atlas print:
// black steel-engraved line (TEX-005 hatching, tone by line weight and a crossing set in the darks) on laid paper, coloured
// by hand with transparent watercolour washes in true pigments (vermilion, Prussian blue, sap green, amber, rose): the
// ink shows through the colour, the wash edges bloom a little past the lines, as on a real hand-coloured plate.
// Episode 2's home style for 1844, used as a world (Sam, 2 Dec 2026: one style richly through the act, vivid colour).
// Scenes:
//   "eye"      the eye in section, drawn simply, its parts labelled in engraved caps; flap 3 (top hinge) lifts to a
//              card of dried fragments. The coats and RETINA are arcs round the back only (fact-check row 19).
//   "glass"    a watch-glass on a table;
//   "study"    the surgeon's study wall: a window, the framed eye plate, a shelf of labelled books (no jars), a small
//              card of dried fragments; books topple on cue; a night state with one band of window light;
//   "speck"    (VIS-079) tweezers holding a ~1 mm speck; a margin with the DNA strand, the print run, flap 1 (its
//              underside a card), the gene slots LW and an unlabelled dashed slot; the 1844 / 1995 count (151 YEARS);
//   "geranium" (VIS-080) a hand-coloured zonal geranium; flap 2 lifts to an under-plate in a reported colour; a
//              candle wash turns the petals a reported red.
// Options (VIS-081): washes timed per part (bleed in at inSec, drain at outSec; drainSec drains them all), inkOnly
// (only the cued parts take colour), up to 3 hinged flaps, an engraved roundel holding a registered clip or still,
// camera views with one slow pan. All times are seconds on the shot's clock. No figure numbers anywhere (fact-check
// ruling 6): captions are off by default and never numbered. Honesty tags are the episode layer's, not the plate's.
// Build: the lines draw in left to right, then the washes bloom (the hand-colouring is the move).
// Limit (register K): never a real person's likeness, never a real eye or specimen drawn as if it were the real one
// (tag ILLUSTRATION); no gore: diagrams only.
export type EngravingScene = "eye" | "glass" | "study" | "speck" | "geranium";
export type EngravingView = "plate" | "left" | "right" | "speck" | "margin" | "wide" | "shelf";
/** a hinged flap cut in the plate (in plate px); what lies under it: paper, or the dried-fragments card */
export type PlateFlap = { at: [number, number, number, number]; hinge?: Hinge; openSec: number; closeSec?: number; under?: "paper" | "fragments" };
export type EngravingPlateProps = {
  scene?: EngravingScene;
  startSec?: number;
  soften?: number;
  caption?: boolean | string; // off by default; true gives the scene's plain caption (no figure number)
  labels?: boolean; // the eye's engraved part labels (default on)
  washes?: WashMap; // per part: { inSec, outSec, color, opacity, off }
  inkOnly?: boolean;
  drainSec?: number;
  view?: EngravingView;
  panTo?: EngravingView;
  panSec?: number;
  panDur?: number; // default 2.4 s
  flaps?: PlateFlap[];
  roundel?: RoundelSpec;
  eye?: { flapSec?: number; flapCloseSec?: number }; // flap 3
  speck?: SpeckOptions;
  geranium?: GeraniumOptions;
  study?: StudyOptions;
  children?: React.ReactNode; // the underside of flap 1 (speck), in place of speck.card
  // faint engraved dates in the lower margin, joined by an arrow, shown even before the plate's lines are cut (a blank
  // plate that already carries its span: WCL-E02 act 1 L1)
  inscription?: { left: string; right: string; opacity?: number };
  // grounds v3 (WCL-E02 act 1, 2 Dec 2026, director/ep02-act01_grounds_v3.md 3.3): the subject's own page laid pale
  // under the art (multiply, 0.06-0.14), and the paper itself: a low mottle `stain` (0-0.2, under the art), a warm
  // `light` pool and a warm `edge` fall-off (0-0.45), both above the art as light, never as texture on the ink
  underlay?: GroundSource;
  paper?: { stain?: number; light?: { at: readonly [number, number]; size?: number; strength?: number }; edge?: number };
};

type View = { ox: number; oy: number; s: number };
// "left": the plate slides to the left half (WCL-E02 act 1 P: the watch-glass plate makes room for the real watch)
// "right": the plate, at 0.75, takes the right half beside a real photo (six-channel study option P, Howtown HT1 0:09:
// the real thing left, the drawing right, one part lit per beat; WCL-E02 act 1 L2b)
const PLATE_VIEWS: Record<string, View> = { plate: { ox: 0, oy: 0, s: 1 }, left: { ox: 440, oy: 0, s: 1 }, right: { ox: -1237, oy: -180, s: 0.75 } };
const viewsFor = (scene: EngravingScene): Record<string, View> => (scene === "speck" ? SPECK_VIEWS : scene === "study" ? STUDY_VIEWS : PLATE_VIEWS);
const EYE_FLAP: [number, number, number, number] = [830, 400, 300, 290];
const CAPTIONS: Partial<Record<EngravingScene, string>> = { eye: "THE EYE IN SECTION, DRAWN SIMPLY", glass: "A WATCH-GLASS" };

export const EngravingPlate: React.FC<EngravingPlateProps> = (props) => {
  const { scene = "eye", startSec = 0, soften, caption = false, labels = true, washes, inkOnly = false, drainSec } = props;
  const usesOptions = !!(washes || inkOnly || drainSec !== undefined || props.flaps?.length || props.roundel || props.eye?.flapSec !== undefined || props.study || props.panTo);
  useAssets(["VIS-078", "TEX-005", ...(scene === "speck" ? ["VIS-079"] : scene === "geranium" ? ["VIS-080"] : []), ...(usesOptions ? ["VIS-081"] : [])]);
  checkSoften("EngravingPlate", soften);
  const theme = useTheme();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const { t, life } = useBuild(startSec, 1.6);
  const lines = Math.min(1, Math.max(0, t / 1.1));
  const wash = Math.min(1, Math.max(0, (t - 0.7) / 1.2));
  const world = scene === "speck" ? SPECK_WORLD : { w: W, h: H };
  const ctx: PlateCtx = { id, time, lines, wash, washes, inkOnly, drainSec, worldW: world.w, worldH: world.h, serif: theme.fonts.serif, mono: theme.fonts.mono };

  // camera: a view, and at most one slow pan to another (calm: one move a shot)
  const views = viewsFor(scene);
  const v0 = views[props.view ?? (scene === "speck" ? "speck" : scene === "study" ? "wide" : "plate")];
  if (!v0) throw new Error(`EngravingPlate: view "${props.view}" is not one of ${Object.keys(views).join(", ")} for "${scene}".`);
  const v1 = props.panTo ? views[props.panTo] : undefined;
  if (props.panTo && !v1) throw new Error(`EngravingPlate: panTo "${props.panTo}" is not one of ${Object.keys(views).join(", ")} for "${scene}".`);
  const k = v1 && props.panSec !== undefined ? interpolate(time, [props.panSec, props.panSec + (props.panDur ?? 2.4)], [0, 1], { ...clamp, easing: inOut }) : 0;
  const cam = v1 ? { ox: v0.ox + (v1.ox - v0.ox) * k, oy: v0.oy + (v1.oy - v0.oy) * k, s: v0.s + (v1.s - v0.s) * k } : v0;

  // flaps: the scene's own (1 speck, 2 geranium, 3 eye) and any general ones, at most 3 in a shot
  const generic = props.flaps ?? [];
  const cuts: [number, number, number, number][] = generic.map((f) => f.at);
  if (scene === "eye" && props.eye?.flapSec !== undefined) cuts.push(EYE_FLAP);
  if (scene === "geranium" && props.geranium?.flapSec !== undefined) cuts.push([462, 188, 480, 400]);

  const sceneArt = (() => {
    switch (scene) {
      case "eye":
        return <EyeArt labels={labels} />;
      case "glass":
        return <GlassArt />;
      case "study":
        return <StudyArt o={props.study ?? {}} />;
      case "speck":
        return <SpeckArt o={props.speck ?? {}} />;
      case "geranium":
        return <GeraniumArt o={props.geranium ?? {}} />;
    }
  })();
  const capText = caption === true ? CAPTIONS[scene] : typeof caption === "string" ? caption : undefined;
  if (capText && /\bFIG\b/i.test(capText)) throw new Error("EngravingPlate: no figure numbers on the plates (fact-check ruling 6).");
  const art = (
    <>
      {/* plate mark: the pressed rectangle and a double rule */}
      <rect x={70} y={50} width={world.w - 140} height={world.h - 100} fill="none" stroke={P.engraverInk} strokeOpacity={0.18} strokeWidth={10} />
      <g opacity={lines}>
        <rect x={110} y={88} width={world.w - 220} height={world.h - 176} fill="none" stroke={P.engraverInk} strokeWidth={2.2} />
        <rect x={120} y={98} width={world.w - 240} height={world.h - 196} fill="none" stroke={P.engraverInk} strokeWidth={0.9} />
      </g>
      <g clipPath={`url(#${id}draw)`}>
        {sceneArt}
        {cuts.map(([x, y, w, h], i) => (
          <rect key={i} x={x} y={y} width={w} height={h} fill="none" stroke={P.engraverInk} strokeWidth={1.1} opacity={0.55} />
        ))}
      </g>
      {props.inscription ? (
        <g opacity={props.inscription.opacity ?? 0.45}>
          <text x={330} y={930} textAnchor="middle" fontFamily={theme.fonts.serif} fontWeight={600} fontSize={60} fill={P.engraverInk}>{props.inscription.left}</text>
          <text x={1590} y={930} textAnchor="middle" fontFamily={theme.fonts.serif} fontWeight={600} fontSize={60} fill={P.engraverInk}>{props.inscription.right}</text>
          <line x1={470} y1={910} x2={1440} y2={910} stroke={P.engraverInk} strokeWidth={2.2} />
          <line x1={470} y1={896} x2={470} y2={924} stroke={P.engraverInk} strokeWidth={2.2} />
          <path d="M 1424 901 L 1440 910 L 1424 919" fill="none" stroke={P.engraverInk} strokeWidth={2.2} />
        </g>
      ) : null}
      {capText ? (
        <text x={world.w / 2} y={world.h - 128} textAnchor="middle" fontFamily={theme.fonts.serif} fontSize={30} letterSpacing="0.16em" fill={P.engraverInk} opacity={lines}>
          {capText}
        </text>
      ) : null}
    </>
  );

  const flaps: FlapRender[] = generic.map((f) => ({
    at: f.at,
    hinge: f.hinge ?? "top",
    openSec: f.openSec,
    closeSec: f.closeSec,
    front: art,
    under: <UnderCard kind={f.under ?? "paper"} at={f.at} world={world} />,
  }));
  if (scene === "eye" && props.eye?.flapSec !== undefined)
    flaps.push({ at: EYE_FLAP, hinge: "top", openSec: props.eye.flapSec, closeSec: props.eye.flapCloseSec, front: art, finish: true, under: <UnderCard kind="fragments" at={EYE_FLAP} world={world} /> });
  if (scene === "speck") {
    const o = props.speck ?? {};
    const back = props.children ?? (o.card ? <SpeckCardView c={o.card} time={time} w={PILE.w} h={PILE.h} /> : null);
    const f1 = speckFlap(o, time, back);
    if (f1) flaps.push(f1);
  }
  if (scene === "geranium") {
    const o = props.geranium ?? {};
    const f2 = geraniumFlap(o, art, <GeraniumUnder o={o} worldW={world.w} worldH={world.h} />);
    if (f2) flaps.push(f2);
  }
  if (flaps.length > 3) throw new Error(`EngravingPlate: ${flaps.length} flaps; at most 3 in a shot.`);

  const pp = props.paper;
  if (pp?.stain !== undefined && (pp.stain < 0 || pp.stain > 0.2)) throw new Error(`EngravingPlate: paper stain ${pp.stain} is outside 0-0.2.`);
  if (pp?.edge !== undefined && (pp.edge < 0 || pp.edge > 0.45)) throw new Error(`EngravingPlate: paper edge ${pp.edge} is outside 0-0.45.`);
  const rd = props.roundel;
  const rdDefault = scene === "speck" ? SPECK_ROUNDEL : GERANIUM_ROUNDEL;

  return (
    <AbsoluteFill style={{ background: P.laidPaper, overflow: "hidden" }}>
      <PlateContext.Provider value={ctx}>
        {/* the paper under the art (rule 21: fibre and stain never over the ink) */}
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
          <defs>
            <PaperDefs id={`${id}p`} ink={P.engraverInk} />
            {pp?.stain ? (
              <filter id={`${id}stain`}>
                <feTurbulence type="fractalNoise" baseFrequency={0.006} numOctaves={3} seed={9} />
                <feColorMatrix values={`0 0 0 0 0.42  0 0 0 0 0.3  0 0 0 0 0.2  0 0 0 ${(pp.stain * 4).toFixed(3)} ${(-pp.stain * 1.2).toFixed(3)}`} />
              </filter>
            ) : null}
          </defs>
          {pp?.stain ? <rect width={W} height={H} filter={`url(#${id}stain)`} style={{ mixBlendMode: "multiply" }} /> : null}
          <Fibre id={`${id}p`} />
        </svg>
        <AbsoluteFill style={{ transform: `scale(${life})` }}>
          {props.underlay ? <PaleSource s={props.underlay} range={[0.06, 0.14]} blend="multiply" who="EngravingPlate underlay" /> : null}
          <div style={{ position: "absolute", left: 0, top: 0, width: world.w, height: world.h, transformOrigin: "0 0", transform: `scale(${cam.s}) translate(${-cam.ox}px, ${-cam.oy}px)` }}>
            <svg width={world.w} height={world.h} viewBox={`0 0 ${world.w} ${world.h}`} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
              <defs>
                <HatchDefs prefix={`${id}h`} angle={-35} color={P.engraverInk} />
                <HatchDefs prefix={`${id}v`} angle={90} color={P.engraverInk} />
                <HatchDefs prefix={`${id}l`} angle={13} color={P.engraverInk} />
                <HatchDefs prefix={`${id}x`} angle={0} color={P.engraverInk} />
                <WashDefs id={id} />
                <clipPath id={`${id}draw`}>
                  <rect x={-50} y={-50} width={(world.w + 100) * lines} height={world.h + 100} />
                </clipPath>
              </defs>
              {art}
            </svg>
            {flaps.map((f, i) => (
              <Flap key={i} f={f} time={time} worldW={world.w} worldH={world.h} />
            ))}
            {rd ? <Roundel s={rd} at={rd.at ?? rdDefault.at} r={rd.r ?? rdDefault.r} time={time} fps={fps} /> : null}
            {scene === "geranium" ? <CandleGlaze o={props.geranium ?? {}} id={id} worldW={world.w} worldH={world.h} /> : null}
            {scene === "study" ? <NightGlaze o={props.study ?? {}} id={id} worldW={world.w} worldH={world.h} /> : null}
          </div>
        </AbsoluteFill>
        {pp?.light ? <LightPool at={pp.light.at} size={pp.light.size ?? 1000} strength={pp.light.strength ?? 0.15} who="EngravingPlate paper" /> : null}
        {pp?.edge ? <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(74,46,42,0) 52%, rgba(74,46,42,${pp.edge}) 100%)`, pointerEvents: "none" }} /> : null}
        <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0, pointerEvents: "none" }}>
          <Veil soften={soften} color={P.laidPaper} />
        </svg>
      </PlateContext.Provider>
    </AbsoluteFill>
  );
};

/** what lies in a flap's opening: plain paper, or the dried fragments drawn on a paper card */
const UnderCard: React.FC<{ kind: "paper" | "fragments"; at: readonly [number, number, number, number]; world: { w: number; h: number } }> = ({ kind, at, world }) => {
  const [x, y, w, h] = at;
  return (
    <svg width={world.w} height={world.h} style={{ position: "absolute", left: -x - 2, top: -y - 2 }}>
      <rect x={0} y={0} width={world.w} height={world.h} fill={P.laidPaper} />
      <rect x={x} y={y} width={w} height={h} fill={P.engraverInk} opacity={0.06} />
      {kind === "fragments" ? <FragmentsCard x={x + w * 0.12} y={y + h * 0.14} w={w * 0.76} h={h * 0.72} rot={-2.5} seed={21} /> : null}
    </svg>
  );
};
