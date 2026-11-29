import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette } from "../layers/artPalette";
import { W, H, pts, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-066 RisoPrint (Sam, 29 Nov 2026: "Build all 6 and determine their best use."; one of six new art looks he saw as
// samples). A risograph two-drum print: the accent drum and the ink drum, each a halftone, printed a few pixels off each
// other, on the theme's paper. Our own subjects. Colours only from the art palette (accent + ink + paper).
// Scenes: "beam" (a dark wall with a shutter hole; one beam crosses to a prism and fans out), "sun" (a halftone sun over
// three layered hills).
// Best use: an idea about light told as a picture (a beam, a sun, a fan of colour) where a real photo or the room diagram
// would only repeat the narration: an act's opening image, a chapter card's backdrop, the breath after a key experiment.
// Limit: max 2 beats per episode, 1 per act, 3-6 s; nothing drawn inside but the scene (a chip or tag sits on top, soften
// 0.3-0.5); never behind evidence, a quote, a map or a number; never two print-style plates (VIS-063..071) in a row.
export type RisoScene = "beam" | "sun";
export type RisoPrintProps = { scene?: RisoScene; seed?: number; startSec?: number; soften?: number; offset?: number };

export const RisoPrint: React.FC<RisoPrintProps> = ({ scene = "beam", startSec = 0, soften, offset = 7 }) => {
  useAssets(["VIS-066"]);
  checkSoften("RisoPrint", soften);
  const p = useArtPalette();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.4);
  const dot = (pid: string, col: string, r: number, step: number, ang: number) => (
    <pattern id={`${id}${pid}`} width={step} height={step} patternUnits="userSpaceOnUse" patternTransform={`rotate(${ang})`}>
      <circle cx={step / 2} cy={step / 2} r={r} fill={col} />
    </pattern>
  );
  const fan = (x: number, y: number, a0: number, n: number, k: number) =>
    Array.from({ length: n }, (_, i) => {
      const A = ((a0 + i * 7.2) * Math.PI) / 180;
      const B = ((a0 + (i + 1) * 7.2) * Math.PI) / 180;
      const L = 760 * k;
      return <polygon key={i} points={pts([[x, y], [x + L * Math.cos(A), y + L * Math.sin(A)], [x + L * Math.cos(B), y + L * Math.sin(B)]])} fill={`url(#${id}a2)`} opacity={1 - i * 0.12} />;
    });
  const inkDrum =
    scene === "beam" ? (
      <g opacity={layer(0, 4)}>
        <rect x={0} y={0} width={760} height={H} fill={`url(#${id}i)`} opacity={0.85} />
        <rect x={690} y={0} width={70} height={H} fill={p.ink} />
        <circle cx={725} cy={330} r={9} fill={p.paper} />
        <polygon points="1060,640 1220,370 1380,640" fill="none" stroke={p.ink} strokeWidth={10} strokeLinejoin="round" opacity={layer(2, 4)} />
        <rect x={980} y={640} width={480} height={26} fill={p.ink} opacity={layer(2, 4)} />
      </g>
    ) : (
      <g opacity={layer(0, 4)}>
        {[0, 1, 2].map((k) => {
          const P: [number, number][] = [[0, H]];
          for (let x = 0; x <= W; x += 40) P.push([x, 640 + k * 120 - 90 * Math.sin(x / 300 + k * 1.7) - 30 * Math.sin(x / 110 + k)]);
          P.push([W, H]);
          return <polygon key={k} points={pts(P)} fill={`url(#${id}i)`} opacity={0.45 + k * 0.2} />;
        })}
      </g>
    );
  const accDrum =
    scene === "beam" ? (
      <g>
        <polygon points="725,322 725,338 1170,500 1150,470" fill={`url(#${id}a1)`} opacity={layer(1, 4)} />
        {fan(1300, 520, -14, 7, layer(3, 4))}
        <circle cx={1640} cy={230} r={120} fill={`url(#${id}a1)`} opacity={layer(3, 4)} />
      </g>
    ) : (
      <g>
        <circle cx={1180} cy={520} r={260 * (0.6 + 0.4 * layer(1, 4))} fill={`url(#${id}a1)`} />
        {[0, 1, 2, 3, 4, 5].map((k) => (
          <rect key={k} x={760} y={560 + k * 34} width={840} height={14} fill={p.paper} opacity={layer(2, 4)} />
        ))}
      </g>
    );
  return (
    <AbsoluteFill style={{ background: p.paper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          {dot("i", p.ink, 2.6, 8, 45)}
          {dot("a1", p.accent, 3.2, 9, 15)}
          {dot("a2", p.accent, 1.8, 9, 15)}
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        <g transform={`translate(${-offset},${-offset * 0.6})`} style={{ mixBlendMode: "multiply" }}>{inkDrum}</g>
        <g style={{ mixBlendMode: "multiply" }}>{accDrum}</g>
        <Fibre id={id} />
        <Veil soften={soften} color={p.paper} />
      </svg>
    </AbsoluteFill>
  );
};
