import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette } from "../layers/artPalette";

// VIS-065 ModernistFigure (Sam, 29 Nov 2026: shared a mid-century album-cover style frame: "Another example of an art which
// i like. The objective is to utilize such type of arts in our videos wherever they fit and make the video more appealing.").
// Ingredients only: a cream ground, one huge flat disc, a sweeping arc, a small triangle, a figure built from a few flat
// shapes in profile with no features but one closed eye, three or four flat colours, a fine paper grain. Our own subjects:
//   "flower": a man in a frock coat holds a geranium up to his eye (Dalton looking at the flower he could not see as pink)
//   "prism":  a man holds a prism up to a beam from the left; the beam leaves as a flat fan of colours (the story's colours)
// Every colour comes from src/layers/artPalette.ts (the video's own palette); the fan's colours only in "prism".
// Best use: a person and an idea at once, said as a picture: who looked at what (Dalton and the flower, Newton and the prism),
// at an act's opening or turn, or behind a title (side "right" leaves the left half for words). Limit: max 3 beats per
// episode, at most 1 per act, 3-6 s; never presented as a likeness (no face, no name drawn in it; a tag ILLUSTRATION when a
// real person is meant); nothing drawn inside it (no data, quotes or numbers); never next to a ScreenprintLandscape or an
// AbstractBrushPlate beat.
export type ModernistScene = "flower" | "prism";
export type ModernistFigureProps = { scene: ModernistScene; side?: "center" | "right"; startSec?: number };

const W = 1920;
const H = 1080;

export const ModernistFigure: React.FC<ModernistFigureProps> = ({ scene, side = "center", startSec = 0 }) => {
  useAssets(["VIS-065"]);
  const A = useArtPalette();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps - startSec;
  const e = Easing.out(Easing.cubic);
  const k = (a: number, b: number) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: e });
  const ox = side === "right" ? 380 : 0;
  const disc = k(0, 0.9);
  const arc = k(0.25, 1.3);
  const fig = k(0.5, 1.4);
  const tri = k(1.0, 1.8);
  const bob = Math.sin(t * 1.1) * 4;
  const dark = A.rust; // the big disc: the accent deep toward ink
  const coat = A.sandDeep;
  const night = A.ink;

  // figure in profile facing left, standing at x=1010 (head), built from flat shapes
  const fx = 1010 + ox;
  const fy = 330 + (1 - fig) * 80 + bob;
  const figure = (
    <g opacity={fig}>
      {/* coat: a long flat shape, back curved */}
      <path d={`M${fx - 70},${fy + 120} C ${fx - 120},${fy + 300} ${fx - 120},${fy + 520} ${fx - 90},${fy + 760} L ${fx + 150},${fy + 760} C ${fx + 170},${fy + 520} ${fx + 150},${fy + 260} ${fx + 70},${fy + 120} Z`} fill={coat} />
      {/* trousers / lower shadow */}
      <path d={`M${fx - 90},${fy + 760} L ${fx + 150},${fy + 760} L ${fx + 140},${fy + 900} L ${fx - 80},${fy + 900} Z`} fill={night} />
      {/* collar and neck */}
      <path d={`M${fx - 34},${fy + 80} L ${fx + 30},${fy + 80} L ${fx + 52},${fy + 150} L ${fx - 46},${fy + 150} Z`} fill={A.paper} />
      <path d={`M${fx - 70},${fy + 120} L ${fx - 10},${fy + 240} L ${fx - 46},${fy + 150} Z`} fill={night} />
      {/* head: smooth profile, nose to the left, a dark cap of hair at the back */}
      <path d={`M${fx + 58},${fy - 40} C ${fx + 64},${fy - 110} ${fx + 10},${fy - 140} ${fx - 30},${fy - 120} C ${fx - 64},${fy - 104} ${fx - 70},${fy - 60} ${fx - 66},${fy - 30} L ${fx - 88},${fy + 2} L ${fx - 64},${fy + 10} C ${fx - 60},${fy + 40} ${fx - 50},${fy + 70} ${fx - 20},${fy + 84} L ${fx + 34},${fy + 84} C ${fx + 60},${fy + 50} ${fx + 62},${fy + 10} ${fx + 58},${fy - 40} Z`} fill={A.blush} />
      <path d={`M${fx + 58},${fy - 40} C ${fx + 64},${fy - 110} ${fx + 10},${fy - 140} ${fx - 30},${fy - 120} C ${fx - 4},${fy - 100} ${fx + 18},${fy - 60} ${fx + 20},${fy - 10} C ${fx + 30},${fy + 30} ${fx + 50},${fy + 40} ${fx + 60},${fy + 30} Z`} fill={night} />
      {/* the one feature: a closed eye */}
      <path d={`M${fx - 52},${fy - 30} q 14,8 26,0`} stroke={A.accent} strokeWidth={5} fill="none" strokeLinecap="round" />
    </g>
  );

  // the arm, raised toward the face, holding the object
  const hx = fx - 150;
  const hy = fy + 40;
  const arm = (
    <g opacity={fig}>
      <path d={`M${fx - 40},${fy + 200} C ${fx - 130},${fy + 230} ${hx - 10},${fy + 160} ${hx + 6},${hy + 20}`} stroke={coat} strokeWidth={58} fill="none" strokeLinecap="round" />
      <path d={`M${fx - 40},${fy + 200} C ${fx - 130},${fy + 230} ${hx - 10},${fy + 160} ${hx + 6},${hy + 20}`} stroke={A.sand} strokeWidth={6} fill="none" strokeLinecap="round" opacity={0.6} />
      <ellipse cx={hx + 6} cy={hy + 10} rx={26} ry={30} fill={A.blush} />
    </g>
  );

  let object: React.ReactNode = null;
  let beam: React.ReactNode = null;
  if (scene === "flower") {
    const cx = hx - 6;
    const cy = hy - 70;
    const petals = [0, 72, 144, 216, 288].map((a, i) => (
      <ellipse key={i} cx={cx} cy={cy - 30} rx={22} ry={34} fill={i % 2 ? A.flowerPink : A.flowerPinkDeep} transform={`rotate(${a + t * 6} ${cx} ${cy})`} />
    ));
    object = (
      <g opacity={fig}>
        <path d={`M${cx},${cy} L ${hx + 6},${hy + 30}`} stroke={night} strokeWidth={6} />
        <path d={`M${cx + 14},${cy + 50} q 30,-8 42,-36 q -34,0 -42,36 Z`} fill={A.sandDeep} />
        {petals}
        <circle cx={cx} cy={cy} r={12} fill={A.sunGold} />
      </g>
    );
  } else {
    const px = hx - 10;
    const py = hy - 50;
    const tri3 = `M${px},${py - 70} L ${px + 62},${py + 40} L ${px - 62},${py + 40} Z`;
    const b = k(1.2, 2.2);
    const fan = [A.accent, A.sunOrange, A.sunGold, "#5FA860", "#3E7FC0", "#4B53A8", "#8B4A9C"];
    // white beam in from the top-left, the colours fan out below-left (away from the light)
    beam = (
      <g>
        <path d={`M0,${py - 300} L ${px - 30},${py - 14} L ${px - 22},${py + 6} L 0,${py - 250} Z`} fill={A.paper} opacity={b} stroke={night} strokeWidth={3} />
        {fan.map((c, i) => {
          const a0 = ((128 + i * 5.2) * Math.PI) / 180;
          const a1 = a0 + (5.2 * Math.PI) / 180;
          const L = 1300 * b;
          const ox0 = px - 34, oy0 = py + 22;
          return <path key={i} d={`M${ox0},${oy0} L ${ox0 + Math.cos(a0) * L},${oy0 + Math.sin(a0) * L} L ${ox0 + Math.cos(a1) * L},${oy0 + Math.sin(a1) * L} Z`} fill={c} opacity={0.95} />;
        })}
      </g>
    );
    object = (
      <g opacity={fig}>
        <path d={tri3} fill={A.paper} stroke={night} strokeWidth={6} strokeLinejoin="round" />
        <path d={`M${px - 20},${py + 30} L ${px},${py - 30}`} stroke={A.sand} strokeWidth={6} />
      </g>
    );
  }

  return (
    <AbsoluteFill style={{ background: A.paper }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="mf-grain" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed={4} />
            <feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.1  0 0 0 0 0.08  1.6 0 0 0 -1.15" />
          </filter>
          <clipPath id="mf-frame">
            <rect width={W} height={H} />
          </clipPath>
        </defs>
        <g clipPath="url(#mf-frame)">
          <rect width={W} height={H} fill={A.paper} />
          {/* the accent arc sweeping round behind, left of the disc */}
          <path
            d={`M${960 + ox},${120} A 420 420 0 0 0 ${700 + ox},${930}`}
            stroke={A.accent}
            strokeWidth={118}
            fill="none"
            pathLength={1}
            strokeDasharray="1 1"
            strokeDashoffset={1 - arc}
          />
          {/* the big disc */}
          <circle cx={1060 + ox} cy={560} r={400 * (0.85 + 0.15 * disc)} fill={dark} opacity={disc} />
          {/* a small triangle above */}
          <path d={`M${1335 + ox},${100 - (1 - tri) * 60} L ${1420 + ox},${240 - (1 - tri) * 60} L ${1250 + ox},${240 - (1 - tri) * 60} Z`} fill={A.sunGold} opacity={tri} />
          {beam}
          {figure}
          {arm}
          {object}
          <rect width={W} height={H} filter="url(#mf-grain)" style={{ mixBlendMode: "multiply" }} opacity={0.5} />
        </g>
      </svg>
    </AbsoluteFill>
  );
};
