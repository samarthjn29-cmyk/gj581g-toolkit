import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette, shiftHue, mixHex } from "../layers/artPalette";
import { useTheme } from "../themes";
import { W, H, rng, useBuild, PaperDefs, Fibre, checkSoften } from "./art/kit";

// VIS-070 BotanicalPlate (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). A watercolour-and-ink botanical
// plate: wet-edged washes (turbulence-displaced), a bleeding ink outline, a ruled plate border and specimen labels with
// leader lines. Scenes: "geranium" (a zonal pelargonium: scalloped leaves with their dark horseshoe zone, a stem, a head of
// light-pink florets), "leaf" (one large leaf with its veins). Colours from the art palette: the geranium's own pink
// (flowerPink) and a leaf olive turned from the palette's sand (a story colour, never a free green).
// Best use: the flower or leaf the story is about, shown as a period specimen plate: Dalton's geranium by daylight, a leaf
// matched to sealing wax; the plate reads as "a careful look", so it suits the line that describes or compares the thing.
// Labels say only what is spoken or true (the Latin name, FIG. 1 · BY DAYLIGHT).
// Limit: max 3 beats per episode, 1 per act, 4-8 s; labels at most 3; never in place of a real photograph when the colour
// itself is the evidence (then the photo); never two print-style plates (VIS-063..071) in a row.
export type BotanicalScene = "geranium" | "leaf";
export type BotanicalPlateProps = { scene?: BotanicalScene; title?: string; labels?: { text: string; to: [number, number] }[]; seed?: number; startSec?: number; soften?: number };

export const BotanicalPlate: React.FC<BotanicalPlateProps> = ({ scene = "geranium", title, labels = [], seed = 11, startSec = 0, soften }) => {
  useAssets(["VIS-070", "TXT-009", "TXT-010"]);
  checkSoften("BotanicalPlate", soften);
  if (labels.length > 3) throw new Error("BotanicalPlate: at most 3 labels.");
  const p = useArtPalette();
  const t = useTheme();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 2.0);
  const R = rng(seed);
  const olive = mixHex(shiftHue(p.sand, 34, 0.62, 0.45), p.ink, 0.18); // a muted sage-olive, never a bright green
  const zone = mixHex(olive, p.ink, 0.45);
  const leaf = (x: number, y: number, r: number, k: number) => {
    const n = 72;
    const P = Array.from({ length: n }, (_, i) => {
      const rr = r + 9 * Math.cos((i * 2 * Math.PI * 9) / n);
      return `${(x + rr * Math.cos((2 * Math.PI * i) / n)).toFixed(0)},${(y + 0.82 * rr * Math.sin((2 * Math.PI * i) / n)).toFixed(0)}`;
    }).join(" ");
    const v = layer(k, 8);
    return (
      <g key={`l${k}`} opacity={v}>
        <polygon points={P} fill={olive} opacity={0.55} filter={`url(#${id}wash)`} />
        <ellipse cx={x} cy={y} rx={r * 0.62} ry={r * 0.5} fill="none" stroke={zone} strokeWidth={r * 0.16} opacity={0.35} filter={`url(#${id}wash)`} />
        <polygon points={P} fill="none" stroke={p.ink} strokeWidth={2.4} filter={`url(#${id}bleed)`} />
        {Array.from({ length: 9 }, (_, i) => {
          const a = (2 * Math.PI * i) / 9 + 0.2;
          return <line key={i} x1={x} y1={y} x2={x + r * 0.9 * Math.cos(a)} y2={y + 0.82 * r * 0.9 * Math.sin(a)} stroke={p.ink} strokeWidth={1.4} opacity={0.6} filter={`url(#${id}bleed)`} />;
        })}
      </g>
    );
  };
  const florets: React.ReactNode[] = [];
  if (scene === "geranium") {
    for (let i = 0; i < 14; i++) {
      const [rr, aa] = i < 9 ? [95, i * 40] : [38, (i - 9) * 72 + 20];
      const a = ((aa + (R() - 0.5) * 16) * Math.PI) / 180;
      const fx = 960 + rr * Math.cos(a);
      const fy = 330 + rr * 0.84 * Math.sin(a);
      const v = layer(4 + (i % 4), 8);
      for (let j = 0; j < 5; j++) {
        const b = (j * 72 * Math.PI) / 180 + a;
        florets.push(<circle key={`${i}-${j}`} cx={fx + 34 * Math.cos(b)} cy={fy + 34 * Math.sin(b)} r={30 * v} fill={p.flowerPink} opacity={0.45} filter={`url(#${id}wash)`} />);
      }
      florets.push(<circle key={`c${i}`} cx={fx} cy={fy} r={9} fill={p.flowerPinkDeep} opacity={0.8 * v} />);
    }
  }
  return (
    <AbsoluteFill style={{ background: p.paper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
          <filter id={`${id}wash`} x="-20%" y="-20%" width="140%" height="140%">
            <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves={3} seed={5} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={38} />
            <feGaussianBlur stdDeviation={1.2} />
          </filter>
          <filter id={`${id}bleed`}>
            <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves={2} seed={9} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale={6} />
          </filter>
        </defs>
        <rect x={280} y={150} width={1360} height={800} fill="none" stroke={p.ink} strokeWidth={2} opacity={layer(0, 8)} />
        {scene === "geranium" ? (
          <>
            {leaf(820, 760, 150, 1)}
            {leaf(1080, 820, 120, 2)}
            <path d="M960,860 C955,700 980,560 960,420" fill="none" stroke={olive} strokeWidth={10} opacity={0.7 * layer(3, 8)} filter={`url(#${id}wash)`} />
            <path d="M960,860 C955,700 980,560 960,420" fill="none" stroke={p.ink} strokeWidth={2.4} opacity={layer(3, 8)} filter={`url(#${id}bleed)`} />
            {florets}
          </>
        ) : (
          leaf(960, 560, 300, 1)
        )}
        {labels.map((l, i) => <line key={i} x1={1330} y1={300 + i * 230} x2={l.to[0]} y2={l.to[1]} stroke={p.ink} strokeWidth={1.5} opacity={layer(7, 8)} />)}
        <Fibre id={id} />
      </svg>
      {title ? <div style={{ position: "absolute", left: 1340, top: 252, fontFamily: t.fonts.serif, fontStyle: "italic", fontSize: 44, color: p.ink, opacity: layer(6, 8) }}>{title}</div> : null}
      {labels.map((l, i) => (
        <div key={i} style={{ position: "absolute", left: 1340, top: 286 + i * 230 + (i === 0 && title ? 40 : 0), fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 3, color: p.ink, opacity: layer(7, 8) }}>{l.text}</div>
      ))}
      {soften ? <AbsoluteFill style={{ background: p.paper, opacity: soften }} /> : null}
    </AbsoluteFill>
  );
};
