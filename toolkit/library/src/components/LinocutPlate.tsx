import React, { useId } from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { PIGMENTS, useArtPalette } from "../layers/artPalette";
import { W, H, rng, useBuild, PaperDefs, Fibre, Veil, checkSoften } from "./art/kit";

// VIS-068 LinocutPlate (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). A linocut: the ink block with the
// light carved out of it in gouge strokes, one accent flame or beam, a carved table. Scenes: "candle" (a candle on a table
// with a prism beside it throwing a short accent fan), "shutter" (a dark room carved round a shutter hole, the beam cut
// across it to a prism). Colours only from the art palette (ink, paper, accent).
// Best use: a dark room, a candle, a night experiment: period mood where no picture exists (Newton's darkened chamber,
// Dalton's candlelight) and the drawn PerspectiveGrid room would be too clinical; an act's quiet opening or a chapter break.
// Limit: max 2 beats per episode, 1 per act, 3-6 s; nothing drawn inside but the scene; never as evidence of what a room
// looked like (tag ILLUSTRATION when it stands for a real room); never two print-style plates (VIS-063..071) in a row.
// "searchlights" (WCL-E02 act 2 C, 3 Dec 2026: the Blitz beats drawn, no licensed raid photo): a night sky carved in short
// gouge strokes, three searchlight beams cut out of the block and crossing, a city roofline with chimneys and a mill stack
// left in ink along the bottom; no flame, no accent (nothing in it claims what happened). Tag ILLUSTRATION.
// "lamps" (WCL-E02 act 2 G, Sam 3 Dec 2026: "draw round railway and marine signal lamps as a tagged ILLUSTRATION (period
// look) instead of flat squares"): left, a railway signal post with a lamp case and two round glasses over carved rails;
// right, a ship's two side-light lanterns on the bulwark over carved waves. Each round glass lights on its word (`lamps`)
// in its own data colour (red and green, given by the shot; nothing claims which meant what), with a carved glow. Tag
// ILLUSTRATION.
export type LinocutScene = "candle" | "shutter" | "searchlights" | "lamps";
export type LampTimes = { railAtSec: number; marineAtSec: number; red: string; green: string };
// night (colour pass, Sam 3 Dec 2026: no dull colours; searchlights only): the block printed in Prussian blue (PIGMENTS
// prussianDeep) instead of the theme ink, the beams cream, and a vermilion-to-amber fire glow along the roofline (the raids)
export type LinocutPlateProps = { scene?: LinocutScene; seed?: number; startSec?: number; soften?: number; prism?: boolean; lamps?: LampTimes; night?: boolean }; // prism false: the candle alone on the table (WCL-E01 act 6: Dalton's last evening, no experiment in it)

export const LinocutPlate: React.FC<LinocutPlateProps> = ({ scene = "candle", seed = 11, startSec = 0, soften, prism = true, lamps, night }) => {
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
  if (scene === "searchlights") return <Searchlights seed={seed} startSec={startSec} soften={soften} night={night} />;
  if (scene === "lamps") {
    if (!lamps) throw new Error("LinocutPlate lamps: give the lamps' times and colours.");
    return <Lamps seed={seed} startSec={startSec} soften={soften} lamps={lamps} />;
  }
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

const Searchlights: React.FC<{ seed: number; startSec: number; soften?: number; night?: boolean }> = ({ seed, startSec, soften, night }) => {
  const p0 = useArtPalette();
  const p = night ? { ...p0, ink: PIGMENTS.prussianDeep, paper: "#F4EBD8" } : p0;
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.6);
  const R = rng(seed);
  // the sky: short carved strokes, denser near the horizon glow
  const sky = Array.from({ length: 260 }, (_, i) => {
    const y = Math.pow(R(), 0.7) * 700 + 20;
    const x = R() * W;
    const L = R() * 40 + 14;
    const o = (0.12 + 0.28 * (y / 720)) * layer(i % 4, 8);
    return <line key={i} x1={x} y1={y} x2={x + L} y2={y + (R() - 0.5) * 4} stroke={p.paper} strokeWidth={R() * 2.5 + 1.5} strokeLinecap="round" opacity={o} />;
  });
  // three beams from the roofline, carved out of the block as long wedges with gouge lines along them
  const beams = [
    { x: 420, a: -62, w: 46 },
    { x: 1080, a: -112, w: 52 },
    { x: 1560, a: -78, w: 40 },
  ].map((b, i) => {
    const v = layer(2 + i, 8);
    const L = 1250 * v;
    const ar = (b.a * Math.PI) / 180;
    const ex = b.x + Math.cos(ar) * L;
    const ey = 760 + Math.sin(ar) * L;
    const nx = -Math.sin(ar), ny = Math.cos(ar);
    const spread = b.w * (0.4 + 0.6 * v);
    const lines = Array.from({ length: 7 }, (_, k) => {
      const f = (k - 3) / 3.4;
      return <line key={k} x1={b.x + nx * f * 8} y1={760 + ny * f * 8} x2={ex + nx * f * spread * 1.6} y2={ey + ny * f * spread * 1.6} stroke={p.ink} strokeWidth={2.2} opacity={0.45} />;
    });
    return (
      <g key={i}>
        <polygon points={`${b.x - 6},760 ${b.x + 6},760 ${ex + nx * spread * 2},${ey + ny * spread * 2} ${ex - nx * spread * 2},${ey - ny * spread * 2}`} fill={p.paper} opacity={0.82} />
        {lines}
      </g>
    );
  });
  // the roofline: pitched roofs, chimney stacks and one tall mill chimney, in ink, its top edge carved in paper
  const roofs: string[] = [];
  let x = -20;
  let k = 0;
  while (x < W + 40) {
    const w = R() * 140 + 110;
    const h = R() * 90 + 760;
    const pitch = R() * 50 + 30;
    roofs.push(`${x},${h} ${x + w / 2},${h - pitch} ${x + w},${h}`);
    x += w + (R() < 0.3 ? 20 : 0);
    k++;
  }
  const stacks = Array.from({ length: 14 }, (_, i) => {
    const sx = 60 + i * 135 + R() * 50;
    const sh = R() * 50 + 30;
    const top = 700 + R() * 60;
    return <rect key={i} x={sx} y={top} width={22} height={sh + 120} fill={p.ink} stroke={p.paper} strokeWidth={2.5} strokeOpacity={0.55} />;
  });
  return (
    <AbsoluteFill style={{ background: p.ink, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        {night ? (
          <>
            <defs>
              <linearGradient id={`fire${id}`} x1="0" y1="0" x2="0" y2="1">
                <stop offset="0%" stopColor={PIGMENTS.vermilion} stopOpacity={0} />
                <stop offset="55%" stopColor={PIGMENTS.vermilion} stopOpacity={0.75} />
                <stop offset="100%" stopColor={PIGMENTS.amber} stopOpacity={0.95} />
              </linearGradient>
            </defs>
            <rect x={0} y={520} width={W} height={300} fill={`url(#fire${id})`} opacity={life > 0 ? 1 : 0} />
          </>
        ) : null}
        {sky}
        {beams}
        {stacks}
        <rect x={1290} y={520} width={46} height={480} fill={p.ink} stroke={p.paper} strokeWidth={3} strokeOpacity={0.6} />
        <polygon points={`-40,${H} ${roofs.map((r) => r).join(" ")} ${W + 40},${H}`} fill={p.ink} stroke={p.paper} strokeWidth={3} strokeOpacity={0.7} strokeLinejoin="round" />
        {Array.from({ length: 90 }, (_, i) => {
          const wx = R() * W, wy = 860 + R() * 200;
          return <line key={`w${i}`} x1={wx} y1={wy} x2={wx + R() * 30 + 10} y2={wy} stroke={p.paper} strokeWidth={2} opacity={0.18} />;
        })}
        <Fibre id={id} />
        <Veil soften={soften} color={p.ink} />
      </svg>
    </AbsoluteFill>
  );
};

/** one round signal glass, dark until its word, then lit in its own colour with a carved glow */
const Glass: React.FC<{ cx: number; cy: number; r: number; color: string; on: number; ink: string; paper: string; seed: number }> = ({ cx, cy, r, color, on, ink, paper, seed }) => {
  const R = rng(seed);
  const rays = Array.from({ length: 22 }, (_, i) => {
    const a = (i / 22) * Math.PI * 2 + R() * 0.12;
    const r0 = r + 18 + R() * 8;
    const r1 = r0 + (40 + R() * 70) * on;
    return <line key={i} x1={cx + r0 * Math.cos(a)} y1={cy + r0 * Math.sin(a)} x2={cx + r1 * Math.cos(a)} y2={cy + r1 * Math.sin(a)} stroke={color} strokeWidth={R() * 4 + 3} strokeLinecap="round" opacity={0.75 * on} />;
  });
  const gid = `g${seed}`;
  return (
    <g>
      <defs>
        <radialGradient id={gid}>
          <stop offset="0%" stopColor={color} stopOpacity={0.55} />
          <stop offset="100%" stopColor={color} stopOpacity={0} />
        </radialGradient>
      </defs>
      <circle cx={cx} cy={cy} r={r * 2.6} fill={`url(#${gid})`} opacity={on} />
      {rays}
      <circle cx={cx} cy={cy} r={r + 12} fill={ink} stroke={paper} strokeWidth={7} />
      <circle cx={cx} cy={cy} r={r} fill={color} opacity={0.12 + 0.88 * on} />
      {/* the glass's carved ring and a crescent highlight cut into it */}
      <circle cx={cx} cy={cy} r={r * 0.72} fill="none" stroke={paper} strokeWidth={2.5} opacity={0.35 + 0.3 * on} />
      <path d={`M ${cx - r * 0.62} ${cy - r * 0.18} A ${r * 0.66} ${r * 0.66} 0 0 1 ${cx - r * 0.1} ${cy - r * 0.64}`} fill="none" stroke={paper} strokeWidth={6} strokeLinecap="round" opacity={0.85} />
    </g>
  );
};

const Lamps: React.FC<{ seed: number; startSec: number; soften?: number; lamps: LampTimes }> = ({ seed, startSec, soften, lamps }) => {
  const p = useArtPalette();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.6);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const lit = (at: number) => interpolate(frame / fps, [at, at + 0.35], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const R = rng(seed);
  // the night air: short carved strokes, fainter at the top
  const air = Array.from({ length: 200 }, (_, i) => {
    const y = Math.pow(R(), 0.8) * 760 + 20;
    const x = R() * W;
    const L = R() * 36 + 12;
    return <line key={i} x1={x} y1={y} x2={x + L} y2={y + (R() - 0.5) * 3} stroke={p.paper} strokeWidth={R() * 2 + 1.2} strokeLinecap="round" opacity={(0.06 + 0.16 * (y / 780)) * layer(i % 4, 8)} />;
  });
  // railway: rails running away to a vanishing point under the post, sleepers carved across them
  const rails = [
    <polygon key="bed" points={`120,${H} 480,840 600,840 960,${H}`} fill={p.ink} />,
    <line key="r1" x1={250} y1={H} x2={505} y2={840} stroke={p.paper} strokeWidth={9} opacity={layer(1, 8)} />,
    <line key="r2" x1={820} y1={H} x2={575} y2={840} stroke={p.paper} strokeWidth={9} opacity={layer(1, 8)} />,
    ...Array.from({ length: 9 }, (_, k) => {
      const f = Math.pow(k / 8, 1.6);
      const y = 850 + f * 225;
      const half = 45 + f * 330;
      return <line key={`s${k}`} x1={540 - half} y1={y} x2={540 + half} y2={y} stroke={p.paper} strokeWidth={3 + f * 9} strokeLinecap="round" opacity={0.55 * layer(2, 8)} />;
    }),
  ];
  const postX = 540;
  const caseX = 440, caseY = 260, caseW = 200, caseH = 500;
  const post = (
    <g opacity={layer(2, 8)}>
      <rect x={postX - 20} y={110} width={40} height={760} fill={p.ink} stroke={p.paper} strokeWidth={4} />
      {Array.from({ length: 18 }, (_, k) => <line key={k} x1={postX - 12} y1={140 + k * 40} x2={postX - 12} y2={160 + k * 40} stroke={p.paper} strokeWidth={3} opacity={0.6} />)}
      {/* the semaphore arm, carved, with its stripe */}
      <polygon points={`${postX + 20},150 ${postX + 330},130 ${postX + 340},182 ${postX + 20},196`} fill={p.ink} stroke={p.paper} strokeWidth={4} />
      <line x1={postX + 250} y1={140} x2={postX + 256} y2={186} stroke={p.paper} strokeWidth={10} />
      {/* finial */}
      <polygon points={`${postX - 26},110 ${postX},62 ${postX + 26},110`} fill={p.ink} stroke={p.paper} strokeWidth={4} />
      {/* the lamp case: chimney, vented cap, handle, a body with carved light down its left side */}
      <rect x={caseX + 60} y={caseY - 70} width={80} height={70} fill={p.ink} stroke={p.paper} strokeWidth={5} />
      <polygon points={`${caseX + 40},${caseY - 70} ${caseX + 100},${caseY - 112} ${caseX + 160},${caseY - 70}`} fill={p.ink} stroke={p.paper} strokeWidth={5} strokeLinejoin="round" />
      <path d={`M ${caseX + 70} ${caseY - 110} Q ${caseX + 100} ${caseY - 170} ${caseX + 130} ${caseY - 110}`} fill="none" stroke={p.paper} strokeWidth={6} />
      <rect x={caseX} y={caseY} width={caseW} height={caseH} rx={26} fill={p.ink} stroke={p.paper} strokeWidth={7} />
      {Array.from({ length: 14 }, (_, k) => <line key={`c${k}`} x1={caseX + 16} y1={caseY + 30 + k * 32} x2={caseX + 16 + (R() * 10 + 6)} y2={caseY + 46 + k * 32} stroke={p.paper} strokeWidth={4} strokeLinecap="round" opacity={0.7} />)}
      <rect x={caseX - 18} y={caseY + caseH - 10} width={caseW + 36} height={26} fill={p.ink} stroke={p.paper} strokeWidth={5} />
    </g>
  );
  // marine: the bulwark with two side-light lanterns (port and starboard), carved waves below
  const waves = Array.from({ length: 11 }, (_, k) => {
    const y = 860 + k * 21;
    const amp = 6 + k * 1.2;
    let d = `M 1000 ${y}`;
    for (let x = 1000; x <= W; x += 40) d += ` Q ${x + 20} ${y - amp * (k % 2 ? 1 : -1)} ${x + 40} ${y}`;
    return <path key={k} d={d} fill="none" stroke={p.paper} strokeWidth={2.5 + k * 0.5} opacity={(0.25 + k * 0.05) * layer(1, 8)} />;
  });
  const lantern = (cx: number, k: number) => {
    const bw = 210, bh = 330, top = 360;
    return (
      <g key={k} opacity={layer(3 + k, 8)}>
        <circle cx={cx} cy={top - 92} r={30} fill="none" stroke={p.paper} strokeWidth={7} />
        <polygon points={`${cx - 80},${top} ${cx},${top - 64} ${cx + 80},${top}`} fill={p.ink} stroke={p.paper} strokeWidth={6} strokeLinejoin="round" />
        <rect x={cx - 30} y={top - 64} width={60} height={14} fill={p.paper} opacity={0.8} />
        <rect x={cx - bw / 2} y={top} width={bw} height={bh} rx={70} fill={p.ink} stroke={p.paper} strokeWidth={7} />
        {[0.18, 0.82].map((f) => <line key={f} x1={cx - bw / 2 + 8} y1={top + bh * f} x2={cx + bw / 2 - 8} y2={top + bh * f} stroke={p.paper} strokeWidth={6} opacity={0.85} />)}
        {Array.from({ length: 8 }, (_, j) => <line key={`l${j}`} x1={cx + bw / 2 - 22} y1={top + 70 + j * 26} x2={cx + bw / 2 - 16} y2={top + 84 + j * 26} stroke={p.paper} strokeWidth={4} strokeLinecap="round" opacity={0.6} />)}
        <rect x={cx - 70} y={top + bh} width={140} height={26} fill={p.ink} stroke={p.paper} strokeWidth={5} />
      </g>
    );
  };
  const rail = (
    <g opacity={layer(2, 8)}>
      <rect x={1000} y={716} width={W - 1000} height={60} fill={p.ink} stroke={p.paper} strokeWidth={5} />
      {Array.from({ length: 22 }, (_, k) => <line key={k} x1={1010 + k * 42} y1={726} x2={1030 + k * 42} y2={726} stroke={p.paper} strokeWidth={3} opacity={0.55} />)}
      <rect x={1000} y={776} width={W - 1000} height={70} fill={p.ink} />
      {Array.from({ length: 5 }, (_, k) => <line key={`h${k}`} x1={1000} y1={790 + k * 12} x2={W} y2={790 + k * 12} stroke={p.paper} strokeWidth={2} opacity={0.3} />)}
    </g>
  );
  const LX = [1290, 1650];
  return (
    <AbsoluteFill style={{ background: p.ink, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        {air}
        {rails}
        {waves}
        {post}
        {rail}
        {LX.map((x, k) => lantern(x, k))}
        <Glass cx={postX} cy={caseY + 135} r={74} color={lamps.red} on={lit(lamps.railAtSec)} ink={p.ink} paper={p.paper} seed={seed + 1} />
        <Glass cx={postX} cy={caseY + 365} r={74} color={lamps.green} on={lit(lamps.railAtSec + 0.3)} ink={p.ink} paper={p.paper} seed={seed + 2} />
        <Glass cx={LX[0]} cy={525} r={66} color={lamps.red} on={lit(lamps.marineAtSec)} ink={p.ink} paper={p.paper} seed={seed + 3} />
        <Glass cx={LX[1]} cy={525} r={66} color={lamps.green} on={lit(lamps.marineAtSec + 0.3)} ink={p.ink} paper={p.paper} seed={seed + 4} />
        <Fibre id={id} />
        <Veil soften={soften} color={p.ink} />
      </svg>
    </AbsoluteFill>
  );
};
