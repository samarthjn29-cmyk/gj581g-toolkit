import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette } from "../layers/artPalette";
import { W, H, pts, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-067 PaperCutCollage (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). Layered cut paper with soft
// cast shadows: rolling hills in the colour-field family; scene "eye" puts an eye of cut rings over them (the iris a stack
// of paper discs), scene "hills" a paper sun over the hills. Colours only from the art palette.
// Best use: a warm, human picture of an idea about seeing or a place felt rather than mapped: "his own eyes", "picture it
// from the inside", a home valley; the hook or turn of an act where the viewer should feel it. Layers rise in one by one
// (the build is the move), so it works on a line that adds things one at a time.
// Limit: max 2 beats per episode, 1 per act, 3-7 s; nothing drawn inside but the scene (a chip sits on top, soften 0.3-0.5);
// never behind evidence, quotes, maps or numbers; never two print-style plates (VIS-063..071) in a row.
export type PaperCutScene = "eye" | "hills";
export type PaperCutCollageProps = { scene?: PaperCutScene; startSec?: number; soften?: number };

export const PaperCutCollage: React.FC<PaperCutCollageProps> = ({ scene = "eye", startSec = 0, soften }) => {
  useAssets(["VIS-067"]);
  checkSoften("PaperCutCollage", soften);
  const p = useArtPalette();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.6);
  const hills = [p.sand, p.peach, p.blush, p.coral].map((col, k) => {
    const P: [number, number][] = [[0, H]];
    for (let x = 0; x <= W + 60; x += 60) P.push([x, 620 + k * 78 - 90 * Math.sin(x / 260 + k) - 40 * Math.sin(x / 97 + k * 2)]);
    P.push([W, H]);
    const v = layer(k, 8);
    return <polygon key={k} points={pts(P)} fill={col} filter={`url(#${id}-shadow)`} transform={`translate(0,${(1 - v) * 120})`} opacity={v} />;
  });
  const eye = () => {
    const rings: [number, string][] = [[190, p.sand], [160, p.coral], [128, p.accent], [92, p.rust], [60, p.ink]];
    const lashes = Array.from({ length: 9 }, (_, i) => {
      const t = 0.1 + i * 0.1;
      const x = (1 - t) ** 2 * 520 + 2 * (1 - t) * t * 960 + t * t * 1400;
      const y = (1 - t) ** 2 * 420 + 2 * (1 - t) * t * 60 + t * t * 420;
      return <rect key={i} x={x - 6} y={y - 70} width={12} height={60} rx={6} fill={p.ink} transform={`rotate(${(t - 0.5) * 70} ${x} ${y})`} filter={`url(#${id}-shadow)`} opacity={layer(7, 8)} />;
    });
    return (
      <g>
        <path d="M560,420 Q960,140 1360,420 Q960,700 560,420 Z" fill={p.paper} filter={`url(#${id}-shadow)`} opacity={layer(4, 8)} />
        {rings.map(([r, col], i) => (
          <circle key={i} cx={960} cy={420} r={r * (0.7 + 0.3 * layer(5, 8))} fill={col} filter={`url(#${id}-shadow)`} opacity={layer(5, 8)} />
        ))}
        <circle cx={1000} cy={380} r={22} fill={p.paper} opacity={layer(6, 8)} />
        <path d="M520,420 Q960,60 1400,420" fill="none" stroke={p.ink} strokeWidth={16} strokeLinecap="round" filter={`url(#${id}-shadow)`} opacity={layer(6, 8)} />
        {lashes}
      </g>
    );
  };
  return (
    <AbsoluteFill style={{ background: p.paper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        {scene === "hills" ? <circle cx={1300} cy={420} r={170} fill={p.sunOrange} filter={`url(#${id}-shadow)`} opacity={layer(0, 8)} /> : null}
        {hills}
        {scene === "eye" ? eye() : null}
        <Fibre id={id} />
        <Veil soften={soften} color={p.paper} />
      </svg>
    </AbsoluteFill>
  );
};
