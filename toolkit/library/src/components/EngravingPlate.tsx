import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { PIGMENTS } from "../layers/artPalette";
import { HatchDefs, hatch } from "../layers/EngravingHatch";
import { W, H, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-078 EngravingPlate (Sam, 2 Dec 2026: "Go with the hand coloured engraving."). The 1840s medical-atlas print:
// black steel-engraved line (TEX-005 hatching, tone by line weight and a crossing set in the darks) on laid paper, coloured
// by hand with transparent watercolour washes in true pigments (vermilion, Prussian blue, sap green, amber, rose): the
// ink shows through the colour, the wash edges bloom a little past the lines, as on a real hand-coloured plate.
// It is episode 2's home style for 1844 (Ransome was a surgeon; the Lit & Phil's world was engraved atlases), used as a
// world (Sam, 2 Dec 2026: one style richly through the act, vivid colour): an opening plate, the study wall behind the
// demonstration bench (VIS-077), a closing plate. Scenes:
//   "eye"   Fig. 1, the eye in section, drawn simply (ILLUSTRATION · SIMPLIFIED), its parts labelled in engraved caps;
//   "glass" Fig. 2, a watch-glass on a table;
//   "study" a surgeon's study wall: a window of Prussian sky, a shelf with two coloured jars, the Fig. 1 plate framed.
// Build: the lines draw in left to right, then the washes bloom (the hand-colouring is the move).
// Limit (register K): max 6 plates an act, 12 an episode; never a real person's likeness, never a real eye or specimen
// drawn as if it were the real one (tag ILLUSTRATION); no gore: diagrams only.
export type EngravingScene = "eye" | "glass" | "study";
export type EngravingPlateProps = { scene?: EngravingScene; startSec?: number; soften?: number; caption?: boolean };

const P = PIGMENTS;

export const EngravingPlate: React.FC<EngravingPlateProps> = ({ scene = "eye", startSec = 0, soften, caption = true }) => {
  useAssets(["VIS-078", "TEX-005"]);
  checkSoften("EngravingPlate", soften);
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { t, life } = useBuild(startSec, 1.6);
  const lines = Math.min(1, Math.max(0, t / 1.1)); // line work draws in
  const wash = Math.min(1, Math.max(0, (t - 0.7) / 1.2)); // then the hand colour
  const h = (tone: number) => hatch(tone, `${id}h`);
  const Wash: React.FC<{ d?: string; children?: React.ReactNode; color: string; o?: number }> = ({ d, children, color, o = 0.78 }) => (
    <g style={{ mixBlendMode: "multiply" }} opacity={o * wash} filter={`url(#${id}wash)`} fill={color}>
      {d ? <path d={d} /> : children}
    </g>
  );
  const label = (x: number, y: number, tx: number, ty: number, text: string, anchor: "start" | "end" = "start") => (
    <g opacity={lines}>
      <line x1={x} y1={y} x2={tx} y2={ty} stroke={P.engraverInk} strokeWidth={1.6} />
      <circle cx={x} cy={y} r={3.5} fill={P.engraverInk} />
      <text x={tx + (anchor === "start" ? 10 : -10)} y={ty + 9} textAnchor={anchor} fontFamily="Georgia, 'Times New Roman', serif" fontSize={30} letterSpacing="0.12em" fill={P.engraverInk}>
        {text}
      </text>
    </g>
  );

  return (
    <AbsoluteFill style={{ background: P.laidPaper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={P.engraverInk} />
          <HatchDefs prefix={`${id}h`} angle={-35} color={P.engraverInk} />
          <HatchDefs prefix={`${id}v`} angle={90} color={P.engraverInk} />
          <filter id={`${id}wash`} x="-10%" y="-10%" width="120%" height="120%">
            <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves={3} seed={4} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={14} />
            <feGaussianBlur stdDeviation={1.4} />
          </filter>
          <clipPath id={`${id}draw`}>
            <rect x={0} y={0} width={W * lines} height={H} />
          </clipPath>
          <linearGradient id={`${id}sky`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={P.prussian} />
            <stop offset="1" stopColor={P.prussianLight} />
          </linearGradient>
        </defs>
        {/* plate mark: the pressed rectangle and a double rule */}
        <rect x={70} y={50} width={W - 140} height={H - 100} fill="none" stroke={P.engraverInk} strokeOpacity={0.18} strokeWidth={10} />
        <rect x={110} y={88} width={W - 220} height={H - 176} fill="none" stroke={P.engraverInk} strokeWidth={2.2} opacity={lines} />
        <rect x={120} y={98} width={W - 240} height={H - 196} fill="none" stroke={P.engraverInk} strokeWidth={0.9} opacity={lines} />

        {scene === "eye" ? (
          <>
            <Wash color={P.parchmentWash} o={0.75}><circle cx={980} cy={520} r={300} /></Wash>
            <Wash color={P.vermilion} o={0.85}><path fillRule="evenodd" d="M 680 520 A 300 300 0 1 0 1280 520 A 300 300 0 1 0 680 520 Z M 712 520 A 268 268 0 1 1 1248 520 A 268 268 0 1 1 712 520 Z" /></Wash>
            <Wash color={P.rose} o={0.8}><path fillRule="evenodd" d="M 712 520 A 268 268 0 1 0 1248 520 A 268 268 0 1 0 712 520 Z M 730 520 A 250 250 0 1 1 1230 520 A 250 250 0 1 1 730 520 Z" /></Wash>
            <Wash color={P.amber} o={0.95}><ellipse cx={770} cy={520} rx={62} ry={128} /></Wash>
            <Wash color={P.prussianLight} o={0.45}><path d="M 700 360 Q 610 520 700 680 L 730 650 Q 680 520 730 390 Z" /></Wash>
            <Wash color={P.vermilion} o={0.9}><rect x={1270} y={490} width={250} height={60} rx={20} /></Wash>
            <g clipPath={`url(#${id}draw)`}>
              {/* the outer coats, hatched by tone */}
              <path fillRule="evenodd" d="M 680 520 A 300 300 0 1 0 1280 520 A 300 300 0 1 0 680 520 Z M 712 520 A 268 268 0 1 1 1248 520 A 268 268 0 1 1 712 520 Z" fill={h(0.6)} />
              <circle cx={980} cy={520} r={300} fill="none" stroke={P.engraverInk} strokeWidth={4} />
              <circle cx={980} cy={520} r={268} fill="none" stroke={P.engraverInk} strokeWidth={2} />
              <circle cx={980} cy={520} r={250} fill="none" stroke={P.engraverInk} strokeWidth={1.2} />
              {/* cornea bulge and the aqueous chamber */}
              <path d="M 720 330 Q 600 520 720 710" fill="none" stroke={P.engraverInk} strokeWidth={4} />
              {/* iris and lens */}
              <path d="M 735 390 L 760 450 M 735 650 L 760 590" stroke={P.engraverInk} strokeWidth={10} strokeLinecap="round" />
              <ellipse cx={770} cy={520} rx={62} ry={128} fill={h(0.15)} stroke={P.engraverInk} strokeWidth={3} />
              {/* optic nerve */}
              <rect x={1270} y={490} width={250} height={60} rx={20} fill={h(0.45)} stroke={P.engraverInk} strokeWidth={3} />
              {/* vessels on the retina, as atlases drew them */}
              <path d="M 1240 520 C 1170 470 1120 410 1080 360 M 1240 520 C 1180 580 1130 640 1090 690" stroke={P.engraverInk} strokeWidth={2} fill="none" />
            </g>
            {label(668, 520, 300, 520, "AQUEOUS", "end")}
            {label(790, 620, 520, 820, "CRYSTALLINE LENS", "end")}
            {label(1020, 450, 1420, 250, "VITREOUS")}
            {label(1178, 686, 1420, 800, "RETINA")}
            {caption ? (
              <text x={W / 2} y={H - 128} textAnchor="middle" fontFamily="Georgia, 'Times New Roman', serif" fontSize={30} letterSpacing="0.16em" fill={P.engraverInk} opacity={lines}>
                FIG. 1. THE EYE IN SECTION, DRAWN SIMPLY
              </text>
            ) : null}
          </>
        ) : scene === "glass" ? (
          <>
            <Wash color={P.ochre} o={0.6}><path d="M 220 640 L 1700 640 L 1820 900 L 100 900 Z" /></Wash>
            <Wash color={P.prussianLight} o={0.25}><ellipse cx={960} cy={560} rx={360} ry={150} /></Wash>
            <g clipPath={`url(#${id}draw)`}>
              <path d="M 220 640 L 1700 640 L 1820 900 L 100 900 Z" fill={h(0.3)} />
              <ellipse cx={1000} cy={700} rx={380} ry={80} fill={h(0.75)} opacity={0.8} />
              <ellipse cx={960} cy={560} rx={380} ry={160} fill="none" stroke={P.engraverInk} strokeWidth={4} />
              <path d="M 580 560 Q 960 760 1340 560" fill="none" stroke={P.engraverInk} strokeWidth={3} />
              <path d="M 660 520 A 330 120 0 0 1 900 430" fill="none" stroke={P.engraverInk} strokeWidth={2} strokeDasharray="10 8" />
            </g>
            {caption ? (
              <text x={W / 2} y={H - 128} textAnchor="middle" fontFamily="Georgia, 'Times New Roman', serif" fontSize={30} letterSpacing="0.16em" fill={P.engraverInk} opacity={lines}>
                FIG. 2. A WATCH-GLASS
              </text>
            ) : null}
          </>
        ) : (
          <>
            {/* the study wall: window (Prussian sky), panelling, a shelf with two jars, the Fig. 1 plate framed */}
            <Wash color={P.parchmentWash} o={0.5}><rect x={120} y={98} width={W - 240} height={H - 196} /></Wash>
            <Wash color={P.prussian} o={0.85}><rect x={230} y={170} width={360} height={430} /></Wash>
            <Wash color={P.ochre} o={0.7}><path d="M 210 150 h 400 v 470 h -400 Z M 230 170 v 430 h 360 v -430 Z" /></Wash>
            <Wash color={P.vermilion} o={0.75}><rect x={1270} y={330} width={70} height={110} rx={12} /></Wash>
            <Wash color={P.sapGreen} o={0.75}><rect x={1380} y={310} width={80} height={130} rx={12} /></Wash>
            <Wash color={P.ochre} o={0.6}><rect x={1200} y={440} width={380} height={24} /></Wash>
            <Wash color={P.amber} o={0.55}><rect x={760} y={180} width={360} height={300} /></Wash>
            <g clipPath={`url(#${id}draw)`}>
              <rect x={120} y={98} width={W - 240} height={H - 196} fill={hatch(0.15, `${id}v`)} />
              <rect x={210} y={150} width={400} height={470} fill="none" stroke={P.engraverInk} strokeWidth={6} />
              <line x1={410} y1={150} x2={410} y2={620} stroke={P.engraverInk} strokeWidth={4} />
              <line x1={210} y1={385} x2={610} y2={385} stroke={P.engraverInk} strokeWidth={4} />
              <rect x={760} y={180} width={360} height={300} fill="none" stroke={P.engraverInk} strokeWidth={8} />
              <circle cx={940} cy={330} r={95} fill={h(0.3)} stroke={P.engraverInk} strokeWidth={3} />
              <ellipse cx={880} cy={330} rx={22} ry={44} fill="none" stroke={P.engraverInk} strokeWidth={2} />
              <rect x={1200} y={440} width={380} height={24} fill={h(0.6)} />
              <rect x={1270} y={330} width={70} height={110} rx={12} fill={h(0.3)} stroke={P.engraverInk} strokeWidth={3} />
              <rect x={1380} y={310} width={80} height={130} rx={12} fill={h(0.3)} stroke={P.engraverInk} strokeWidth={3} />
            </g>
          </>
        )}
        <Fibre id={id} />
        <Veil soften={soften} color={P.laidPaper} />
      </svg>
    </AbsoluteFill>
  );
};
