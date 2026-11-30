import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette } from "../layers/artPalette";
import { W, H, rng, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-068 LinocutPlate (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). A linocut: the ink block with the
// light carved out of it in gouge strokes, one accent flame or beam, a carved table. Scenes: "candle" (a candle on a table
// with a prism beside it throwing a short accent fan), "shutter" (a dark room carved round a shutter hole, the beam cut
// across it to a prism). Colours only from the art palette (ink, paper, accent).
// Best use: a dark room, a candle, a night experiment: period mood where no picture exists (Newton's darkened chamber,
// Dalton's candlelight) and the drawn PerspectiveGrid room would be too clinical; an act's quiet opening or a chapter break.
// Limit: max 2 beats per episode, 1 per act, 3-6 s; nothing drawn inside but the scene; never as evidence of what a room
// looked like (tag ILLUSTRATION when it stands for a real room); never two print-style plates (VIS-063..071) in a row.
export type LinocutScene = "candle" | "shutter";
export type LinocutPlateProps = { scene?: LinocutScene; seed?: number; startSec?: number; soften?: number; prism?: boolean }; // prism false: the candle alone on the table (WCL-E01 act 6: Dalton's last evening, no experiment in it)

export const LinocutPlate: React.FC<LinocutPlateProps> = ({ scene = "candle", seed = 11, startSec = 0, soften, prism = true }) => {
  useAssets(["VIS-068"]);
  checkSoften("LinocutPlate", soften);
  const p = useArtPalette();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.6);
  const R = rng(seed);
  const [cx, cy] = scene === "candle" ? [620, 470] : [420, 340];
  const rays = Array.from({ length: 140 }, (_, i) => {
    const a = scene === "candle" ? R() * Math.PI * 2 : -0.5 + R() * 1.0;
    const r0 = R() * 50 + 70;
    const r1 = r0 + (R() * 440 + 80) * (0.6 + 0.4 * Math.abs(Math.cos(a)));
    const w = R() * 7 + 4;
    const o = R() * 0.45 + 0.55;
    const v = layer(1 + (i % 5), 8);
    const rr = r0 + (r1 - r0) * v;
    return <line key={i} x1={cx + r0 * Math.cos(a)} y1={cy + r0 * Math.sin(a)} x2={cx + rr * Math.cos(a)} y2={cy + rr * Math.sin(a)} stroke={p.paper} strokeWidth={w} strokeLinecap="round" opacity={o} />;
  });
  const planks: React.ReactNode[] = [];
  for (let y = 790; y < H; y += 22) {
    let x = 0;
    while (x < W) {
      const L = R() * 300 + 120;
      planks.push(<line key={`${x}-${y}`} x1={x} y1={y + (R() - 0.5) * 6} x2={x + L * layer(0, 8)} y2={y + (R() - 0.5) * 6} stroke={p.ink} strokeWidth={R() * 4 + 3} strokeLinecap="round" />);
      x += L + R() * 40 + 20;
    }
  }
  const fan = (x: number, y: number) =>
    [0, 1, 2].map((i) => <polygon key={i} points={`${x},${y} ${W},${y - 140 + i * 70} ${W},${y - 100 + i * 70}`} fill={p.accent} opacity={(1 - i * 0.2) * layer(6, 8)} />);
  return (
    <AbsoluteFill style={{ background: p.ink, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        {rays}
        {scene === "candle" ? (
          <g>
            <circle cx={cx} cy={cy} r={78} fill={p.ink} />
            <path d={`M${cx},${cy - 60} C${cx + 34},${cy - 10} ${cx + 26},${cy + 40} ${cx},${cy + 46} C${cx - 26},${cy + 40} ${cx - 34},${cy - 10} ${cx},${cy - 60} Z`} fill={p.accent} opacity={layer(0, 8)} />
            <rect x={cx - 40} y={cy + 50} width={80} height={230} fill={p.paper} />
            {[0, 1, 2, 3, 4, 5, 6, 7].map((k) => <line key={k} x1={cx - 34} y1={cy + 70 + k * 26} x2={cx + 30} y2={cy + 76 + k * 26} stroke={p.ink} strokeWidth={5} />)}
          </g>
        ) : (
          <g>
            <rect x={cx - 60} y={0} width={60} height={H} fill={p.paper} opacity={0.9} />
            <circle cx={cx - 30} cy={cy} r={12} fill={p.accent} />
            <polygon points={`${cx - 30},${cy - 8} ${cx - 30},${cy + 8} ${1230 * layer(3, 8) + (cx - 30) * (1 - layer(3, 8))},${600} ${1230 * layer(3, 8) + (cx - 30) * (1 - layer(3, 8)) - 20},${580}`} fill={p.paper} />
          </g>
        )}
        <rect x={0} y={770} width={W} height={H - 770} fill={p.paper} />
        {planks}
        {prism ? <g opacity={layer(4, 8)}>
          <polygon points="1180,770 1330,500 1480,770" fill={p.paper} stroke={p.ink} strokeWidth={12} />
          {[0, 1, 2, 3, 4, 5].map((k) => <line key={k} x1={1215 + k * 22} y1={760} x2={1322 + k * 4} y2={530 + k * 30} stroke={p.ink} strokeWidth={5} />)}
        </g> : null}
        {prism ? fan(1460, 700) : null}
        <Fibre id={id} />
        <Veil soften={soften} color={p.ink} />
      </svg>
    </AbsoluteFill>
  );
};
