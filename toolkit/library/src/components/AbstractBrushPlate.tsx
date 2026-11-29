import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette, type ArtPalette } from "../layers/artPalette";

// VIS-064 AbstractBrushPlate (Sam, 29 Nov 2026: "Can we also create and use random abstract arts like the attached one
// wherever they fit nicely? Else we don't use it."; the attached gouache-style abstract was studied for its ingredients
// only: a flat colour field, ragged-edged discs, feathered clusters of brush strokes, dry-brush ink stripes, an
// orange-style partial disc and a small hatched corner. Nothing of that picture is copied: the layouts below are our own).
// A whole shot, or a backdrop, drawn as an abstract gouache plate. Everything is made in code from a seed; every colour comes
// from the shared art palette (src/layers/artPalette.ts), i.e. the theme's own cream, ink, accent and colour-field family, so
// a plate can never clash with the cards around it. On LOK-033 that is cream, ink, tomato and the peach-coral-sand family.
// Layouts (our own): "rise" (a big sun-like disc rising behind dry ink stripes, a sand disc cropped on the right, a feather
// sweep from the lower right), "drift" (feathers sweeping across from the left, a cropped coral disc above, a small tomato
// disc, vertical dry stripes), "pool" (nested discs pooling in the lower left, stripes across the top, feathers rising).
// Best use: a breath between ideas, where the picture should carry a feeling and say nothing: an act's opening or closing
// beat, the quiet after a heavy line, the backdrop behind a single keyword chip (use soften 0.35-0.5 there so the chip reads).
// Limit: max 3 plates per episode and at most 1 per act, 3-6 s each, never two abstract plates in a row, never next to a
// ScreenprintLandscape (VIS-063) beat; nothing drawn inside it (no words, numbers or data: a chip or label sits on top);
// never behind evidence, a quote, a map, or a number; palette only from artPalette, no free colours. The art is used only
// where it fits the story; when no beat wants it, it is not used.
export type AbstractLayout = "rise" | "drift" | "pool";
export type AbstractBrushPlateProps = {
  layout: AbstractLayout;
  seed?: number;
  startSec?: number;
  /** 0 = full strength, up to 0.6 = a cream veil over the plate so text and chips read on top; default 0 */
  soften?: number;
  /** show the hatched corner (default true) */
  hatch?: boolean;
};

const W = 1920;
const H = 1080;

function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}

type Feather = { x: number; y: number; angle: number; len: number; spread: number; n: number; w: number; color: string; opacity: number };

const featherStrokes = (f: Feather, r: () => number, p: number, keyPrefix: string) => {
  const out: React.ReactNode[] = [];
  for (let i = 0; i < f.n; i++) {
    const k = i / (f.n - 1);
    const a = f.angle + (k - 0.5) * f.spread + (r() - 0.5) * 0.05;
    const l = f.len * (0.55 + 0.45 * Math.sin(k * Math.PI) + (r() - 0.5) * 0.18);
    const bow = (r() - 0.5) * 60;
    const x1 = f.x + Math.cos(a) * l;
    const y1 = f.y + Math.sin(a) * l;
    const mx = f.x + Math.cos(a) * l * 0.5 - Math.sin(a) * bow;
    const my = f.y + Math.sin(a) * l * 0.5 + Math.cos(a) * bow;
    const delay = k * 0.35;
    const q = Math.max(0, Math.min(1, (p - delay) / 0.65));
    out.push(
      <path
        key={`${keyPrefix}${i}`}
        d={`M${f.x},${f.y} Q${mx},${my} ${x1},${y1}`}
        fill="none"
        stroke={f.color}
        strokeWidth={f.w * (0.6 + r() * 0.9)}
        strokeLinecap="round"
        opacity={f.opacity * (0.55 + r() * 0.45)}
        pathLength={1}
        strokeDasharray="1 1"
        strokeDashoffset={1 - q}
      />,
    );
  }
  return out;
};

const hatchLines = (x0: number, y0: number, w: number, h: number, gap: number, ink: string, sw: number, angle = -1) => {
  const out: React.ReactNode[] = [];
  const n = Math.ceil((w + h) / gap);
  for (let i = 0; i < n; i++) {
    const d = i * gap;
    out.push(<line key={i} x1={x0 + d} y1={y0} x2={x0 + d + angle * h} y2={y0 + h} stroke={ink} strokeWidth={sw} strokeLinecap="round" />);
  }
  return out;
};

type DiscSpec = { cx: number; cy: number; r: number; color: string; drift?: number; clip?: boolean };

export const AbstractBrushPlate: React.FC<AbstractBrushPlateProps> = ({ layout, seed = 5, startSec = 0, soften = 0, hatch = true }) => {
  useAssets(["VIS-064"]);
  const A: ArtPalette = useArtPalette();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps - startSec;
  const ease = Easing.out(Easing.cubic);
  const inP = (a: number, b: number) => interpolate(t, [a, b], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: ease });
  const breathe = Math.sin(t * 0.9);

  // ---- layouts: all colours from the palette ----
  let field = A.peach;
  let discs: DiscSpec[] = [];
  let feathers: Feather[] = [];
  let stripes: { x: number; y: number; w: number; h: number; rot: number }[] = [];
  let partial: { cx: number; cy: number; r: number; color: string; clip: { x: number; y: number; w: number; h: number } } | null = null;
  let corner: { x: number; y: number; w: number; h: number } | null = null;

  if (layout === "rise") {
    field = A.blush;
    discs = [
      { cx: 760, cy: 470, r: 330, color: "url(#ab-sun)", drift: 6 },
      { cx: 1980, cy: 360, r: 300, color: A.sand, drift: -5 },
    ];
    feathers = [
      { x: 1500, y: 1120, angle: -2.05, len: 760, spread: 1.15, n: 26, w: 24, color: A.coral, opacity: 0.8 },
      { x: 1600, y: 1130, angle: -2.3, len: 520, spread: 0.7, n: 14, w: 16, color: A.accentDeep, opacity: 0.55 },
    ];
    stripes = [
      { x: -60, y: 690, w: 2100, h: 70, rot: -1.2 },
      { x: -60, y: 790, w: 1700, h: 46, rot: -1.2 },
      { x: 200, y: 880, w: 2000, h: 96, rot: -1.2 },
    ];
    partial = { cx: 300, cy: 1000, r: 230, color: A.sandDeep, clip: { x: 0, y: 900, w: 600, h: 180 } };
    corner = { x: 1540, y: 0, w: 380, h: 300 };
  } else if (layout === "drift") {
    field = A.sand;
    discs = [
      { cx: 1120, cy: -40, r: 420, color: A.coral, drift: 5 },
      { cx: 1560, cy: 640, r: 150, color: "url(#ab-sun)", drift: -7 },
    ];
    feathers = [
      { x: -40, y: 760, angle: -0.35, len: 1180, spread: 1.0, n: 30, w: 26, color: A.blush, opacity: 0.85 },
      { x: -40, y: 820, angle: -0.1, len: 900, spread: 0.65, n: 16, w: 16, color: A.peach, opacity: 0.7 },
    ];
    stripes = [
      { x: 1380, y: -40, w: 70, h: 1200, rot: 2.5 },
      { x: 1500, y: -40, w: 40, h: 1200, rot: 2.5 },
      { x: 1640, y: -40, w: 96, h: 1200, rot: 2.5 },
    ];
    partial = { cx: 380, cy: 190, r: 210, color: A.accentDeep, clip: { x: 0, y: 0, w: 420, h: 190 } };
    corner = { x: 0, y: 780, w: 340, h: 300 };
  } else {
    field = A.coral;
    discs = [
      { cx: 560, cy: 760, r: 420, color: A.peach, drift: 5 },
      { cx: 620, cy: 790, r: 290, color: A.accent, drift: -6 },
      { cx: 680, cy: 820, r: 150, color: A.blush, drift: 7 },
    ];
    feathers = [
      { x: 1500, y: 1130, angle: -1.35, len: 880, spread: 1.0, n: 24, w: 24, color: A.blush, opacity: 0.8 },
      { x: 1100, y: 1140, angle: -1.0, len: 640, spread: 0.7, n: 14, w: 15, color: A.accentDeep, opacity: 0.5 },
    ];
    stripes = [
      { x: -60, y: 170, w: 2100, h: 56, rot: 0.8 },
      { x: 300, y: 250, w: 1700, h: 90, rot: 0.8 },
      { x: -60, y: 370, w: 1200, h: 40, rot: 0.8 },
    ];
    partial = { cx: 1700, cy: 560, r: 240, color: A.sand, clip: { x: 1500, y: 360, w: 420, h: 400 } };
    corner = { x: 1580, y: 780, w: 340, h: 300 };
  }

  const fieldIn = inP(0, 0.5);
  const discIn = inP(0.2, 1.4);
  const featherIn = inP(0.6, 2.4);
  const stripeIn = inP(1.2, 2.6);
  const cornerIn = inP(2.0, 3.0);

  return (
    <AbsoluteFill style={{ background: A.paper }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <defs>
          {/* ragged gouache edge */}
          <filter id="ab-rag" x="-6%" y="-6%" width="112%" height="112%">
            <feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed={seed} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale="26" />
          </filter>
          <filter id="ab-rag-small" x="-4%" y="-4%" width="108%" height="108%">
            <feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed={seed + 2} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale="9" />
          </filter>
          {/* dry-brush: streaks run along the stripe, bare paper shows through between them */}
          <filter id="ab-dry" x="-2%" y="-10%" width="104%" height="120%">
            <feTurbulence type="fractalNoise" baseFrequency="0.0035 0.42" numOctaves="2" seed={seed + 5} result="s" />
            <feColorMatrix in="s" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  0 0 0 -7 4.1" result="m" />
            <feComposite in="SourceGraphic" in2="m" operator="in" result="d" />
            <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed={seed + 9} result="e" />
            <feDisplacementMap in="d" in2="e" scale="12" />
          </filter>
          <filter id="ab-speck" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.8" numOctaves="2" seed={seed + 3} />
            <feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.1  0 0 0 0 0.09  2.0 0 0 0 -1.45" />
          </filter>
          <filter id="ab-mottle" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.006 0.016" numOctaves="3" seed={seed + 8} />
            <feColorMatrix values="0 0 0 0 0.5  0 0 0 0 0.3  0 0 0 0 0.2  0.9 0 0 0 -0.3" />
          </filter>
          {/* sun-like discs: yellow at the heart, orange at the rim (Sam, 29 Nov 2026) */}
          <radialGradient id="ab-sun" cx="0.42" cy="0.38" r="0.7">
            <stop offset="0" stopColor={A.sunGold} />
            <stop offset="0.55" stopColor={A.sunOrange} />
            <stop offset="1" stopColor={A.accent} />
          </radialGradient>
          <clipPath id="ab-frame">
            <rect x="0" y="0" width={W} height={H} />
          </clipPath>
          {partial ? (
            <clipPath id="ab-partial">
              <rect x={partial.clip.x} y={partial.clip.y} width={partial.clip.w} height={partial.clip.h} />
            </clipPath>
          ) : null}
        </defs>
        <g clipPath="url(#ab-frame)">
          <rect width={W} height={H} fill={A.paper} />
          <rect width={W} height={H} fill={field} opacity={fieldIn} />
          {/* discs */}
          <g filter="url(#ab-rag)">
            {discs.map((d, i) => {
              const k = Math.max(0, Math.min(1, (discIn - i * 0.12) / (1 - i * 0.12)));
              return (
                <circle
                  key={i}
                  cx={d.cx + breathe * (d.drift ?? 0) * 3}
                  cy={d.cy + Math.cos(t * 0.7 + i) * (d.drift ?? 0) * 2}
                  r={d.r * (0.9 + 0.1 * k) * (1 + 0.006 * breathe)}
                  fill={d.color}
                  opacity={k}
                />
              );
            })}
          </g>
          {/* the partial disc, cropped by a window */}
          {partial ? (
            <g clipPath="url(#ab-partial)" opacity={discIn}>
              <g filter="url(#ab-rag-small)">
                <circle cx={partial.cx} cy={partial.cy} r={partial.r} fill={partial.color} />
              </g>
              <g opacity={0.55}>{hatchLines(partial.clip.x, partial.clip.y, partial.clip.w + 200, partial.clip.h, 16, A.ink, 1.6)}</g>
            </g>
          ) : null}
          {/* feathered brush clusters */}
          <g filter="url(#ab-rag-small)">{feathers.flatMap((f, i) => featherStrokes(f, rng(seed * 17 + i * 31), featherIn, `f${i}-`))}</g>
          {/* dry-brush ink stripes */}
          <g filter="url(#ab-dry)">
            {stripes.map((s, i) => {
              const k = Math.max(0, Math.min(1, (stripeIn - i * 0.15) / (1 - i * 0.15)));
              const horizontal = s.w > s.h;
              return (
                <rect
                  key={i}
                  x={s.x}
                  y={s.y}
                  width={horizontal ? s.w * k : s.w}
                  height={horizontal ? s.h : s.h * k}
                  fill={A.ink}
                  transform={`rotate(${s.rot} ${s.x + s.w / 2} ${s.y + s.h / 2})`}
                  opacity={0.92}
                />
              );
            })}
          </g>
          {/* small hatched corner */}
          {hatch && corner ? (
            <g opacity={cornerIn * 0.85}>
              <clipPath id="ab-corner">
                <rect x={corner.x} y={corner.y} width={corner.w} height={corner.h} />
              </clipPath>
              <g clipPath="url(#ab-corner)">{hatchLines(corner.x - corner.h, corner.y, corner.w + corner.h, corner.h, 14, A.ink, 2.2)}</g>
            </g>
          ) : null}
          <rect width={W} height={H} filter="url(#ab-mottle)" style={{ mixBlendMode: "multiply" }} opacity={0.4} />
          <rect width={W} height={H} filter="url(#ab-speck)" style={{ mixBlendMode: "multiply" }} opacity={0.5} />
          {soften > 0 ? <rect width={W} height={H} fill={A.paper} opacity={Math.min(0.6, soften)} /> : null}
        </g>
      </svg>
    </AbsoluteFill>
  );
};
