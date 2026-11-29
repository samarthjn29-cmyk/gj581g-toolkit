import React, { useId } from "react";
import { AbsoluteFill, interpolate } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette, mixHex } from "../layers/artPalette";
import { W, H, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-071 CyanotypePrint (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). A tea-toned cyanotype sun print:
// a sheet brushed with sensitiser (ragged edges), darkened by the light everywhere except where things lay on it, so they
// print pale and soft-edged. The sheet darkens as the plate plays (the exposure is the move). Scenes: "fronds" (three fern
// fronds and a prism), "leaves" (scattered leaves). Warm browns only: the palette's rust toward ink, paper for the pale prints.
// Best use: light acting on a surface, a record made by light: a sun print, "light leaves a mark", a shadow; an idea about
// what light does to things, or a quiet backdrop for one keyword about light. Never a real artefact (tag ILLUSTRATION if
// it could be taken for one).
// Limit: max 2 beats per episode, 1 per act, 3-6 s; nothing drawn on it but the shapes (a chip sits on top, soften 0.3-0.5);
// never behind evidence, quotes, maps or numbers; never two print-style plates (VIS-063..071) in a row.
export type CyanotypeScene = "fronds" | "leaves";
export type CyanotypePrintProps = { scene?: CyanotypeScene; startSec?: number; soften?: number };

export const CyanotypePrint: React.FC<CyanotypePrintProps> = ({ scene = "fronds", startSec = 0, soften }) => {
  useAssets(["VIS-071"]);
  checkSoften("CyanotypePrint", soften);
  const p = useArtPalette();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { t, layer, life } = useBuild(startSec, 1.4);
  const expose = interpolate(t, [0, 2.2], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const tea = mixHex(p.rust, p.sandDeep, 0.45); // tea-toned: brown, not red
  const dark = mixHex(tea, p.ink, 0.55);
  const mid = mixHex(tea, p.ink, 0.15);
  const pale = mixHex(p.paper, p.sand, 0.25);
  const frond = (x: number, y: number, L: number, rot: number, k: number) => (
    <g key={k} transform={`rotate(${rot} ${x} ${y})`} filter={`url(#${id}soft)`} fill={pale} opacity={0.92 * layer(k, 6)}>
      <rect x={x - 3} y={y - L} width={6} height={L} />
      {Array.from({ length: 14 }, (_, i) => {
        const yy = y - (L * (i + 1)) / 15;
        const w = 70 * (1 - (i + 1) / 16);
        return (
          <g key={i}>
            <ellipse cx={x - w / 2 - 4} cy={yy} rx={w / 2} ry={10} transform={`rotate(-25 ${x} ${yy})`} />
            <ellipse cx={x + w / 2 + 4} cy={yy} rx={w / 2} ry={10} transform={`rotate(25 ${x} ${yy})`} />
          </g>
        );
      })}
    </g>
  );
  const leaf = (x: number, y: number, r: number, rot: number, k: number) => (
    <path key={k} d={`M${x},${y - r} C${x + r * 0.8},${y - r * 0.4} ${x + r * 0.6},${y + r * 0.6} ${x},${y + r} C${x - r * 0.6},${y + r * 0.6} ${x - r * 0.8},${y - r * 0.4} ${x},${y - r} Z`} fill={pale} transform={`rotate(${rot} ${x} ${y})`} filter={`url(#${id}soft)`} opacity={0.9 * layer(k, 6)} />
  );
  return (
    <AbsoluteFill style={{ background: p.paper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
          <radialGradient id={`${id}sun`} cx="0.5" cy="0.5" r="0.75">
            <stop offset="0" stopColor={mid} />
            <stop offset="1" stopColor={dark} />
          </radialGradient>
          <filter id={`${id}soft`}><feGaussianBlur stdDeviation={3} /></filter>
          <filter id={`${id}edge`}>
            <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves={3} seed={2} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={22} />
          </filter>
        </defs>
        <rect x={150} y={90} width={1620} height={900} fill={pale} filter={`url(#${id}edge)`} />
        <rect x={150} y={90} width={1620} height={900} fill={`url(#${id}sun)`} filter={`url(#${id}edge)`} opacity={0.25 + 0.75 * expose} />
        {scene === "fronds" ? (
          <>
            {frond(520, 900, 600, -12, 0)}
            {frond(760, 960, 520, 18, 1)}
            {frond(1500, 940, 560, 8, 2)}
            <polygon points="1000,780 1150,500 1300,780" fill={pale} opacity={0.9 * layer(3, 6)} filter={`url(#${id}soft)`} />
            <polygon points="1060,760 1150,590 1240,760" fill={mid} opacity={0.8 * layer(3, 6)} filter={`url(#${id}soft)`} />
          </>
        ) : (
          [[500, 400, 140, -20], [820, 660, 120, 35], [1180, 380, 160, 10], [1460, 700, 130, -40], [700, 260, 90, 70]].map(([x, y, r, a], k) => leaf(x, y, r, a, k))
        )}
        <Fibre id={id} />
        <Veil soften={soften} color={p.paper} />
      </svg>
    </AbsoluteFill>
  );
};
