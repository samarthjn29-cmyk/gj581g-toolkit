import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { reveal } from "../motion";
import { useArtPalette, type ArtPalette } from "../layers/artPalette";

// VIS-063 ScreenprintLandscape (Sam, 29 Nov 2026: "Can you create such look for some of the scenes? I really like this
// kind of artwork." after sharing a screenprint-style album-art frame; the look was studied for its ingredients only,
// nothing of that picture is used). A whole shot drawn as a hand-pulled screenprint: an op-art sky of black wave lines
// on cream paper, flat tomato / mauve / ochre fields, a heavy ink line with short hatching, dabs of a second tone, a
// worn paper grain, and the ink plate printed a few pixels off the colour plate. Everything is drawn in code from a
// seed, so a scene is a few numbers and the same seed always gives the same picture.
// Scenes (our own subjects): "fells" (Cumbrian hills at evening: sun, tarn, pines, sheep, a walker), "prism" (a
// white beam from the low sun into a prism on a cairn, fanning into the seven colours across the sky), "bloom" (a big
// geranium head in the foreground over the fells).
// Best use: a place or an idea said as a place (the fells of Dalton's boyhood, the prism, the flower), as the wide
// establishing shot of an act or the shot that carries a feeling rather than a fact. Limit: max 3 beats per episode, at
// most 1 per act, 4-8 s each; no data, no quotes, no numbers drawn inside it (the picture is the mood, a source stays
// a source); every colour from the palette (one warm family); the seven spectrum colours only in "prism", where the
// colours are the story. Not for: evidence shots, maps, or two screenprints in a row.
export type ScreenprintScene = "fells" | "prism" | "bloom";
export type ScreenprintLandscapeProps = {
  scene: ScreenprintScene;
  seed?: number;
  startSec?: number;
  /** the sky's wave lines drift sideways this many px a second (0 = still); default 6 */
  skyDrift?: number;
  /** a tint for the sun and the main field: "tomato" (default), "rose" */
  accent?: "tomato" | "rose";
  /** 0-0.6: a paper veil over the whole plate so words read on it */
  soften?: number;
  /** "left": paper veil fading from the left edge to the middle, for a title on the left */
  veil?: "left" | "none";
  /** bloom scene: where the flower head sits (default 960) */
  bloomX?: number;
  /** bloom scene: flower centre y (default 520) and head size (default 400) */
  bloomY?: number;
  bloomSize?: number;
};

const W = 1920;
const H = 1080;
// Colours come from the shared art palette (src/layers/artPalette.ts), which is the theme's own cream, ink, accent and
// colour-field family, so the plate matches the cards around it. The old key names stay so the drawing code is unchanged;
// the hue-named keys (mauve, ochre, rose) now map to the theme's family: coral, sand, coral.
let PAL: Record<"paper" | "paperShade" | "ink" | "tomato" | "tomatoDeep" | "rust" | "mauve" | "mauveLight" | "mauveDeep" | "ochre" | "ochreDeep" | "rose" | "roseDeep" | "blossom", string> = {
  paper: "#F4ECDD", paperShade: "#E8DCC4", ink: "#1E1A17", tomato: "#FF4F2E", tomatoDeep: "#C73E26", rust: "#80291A",
  mauve: "#FF9A7A", mauveLight: "#FFD9C2", mauveDeep: "#80291A", ochre: "#F2B48C", ochreDeep: "#C28E70", rose: "#FF9A7A", roseDeep: "#CC7B62", blossom: "#FFC9A8",
};
// the sun: orange and yellow together (Sam, 29 Nov 2026: "Can we bring in yellow in the sun? Like a mix of orange and yellow.")
let SUN = { gold: "#FFA43A", orange: "#FF7A34", pink: "#F7A3B5", pinkDeep: "#E07A92" };
const palFrom = (a: ArtPalette): typeof PAL => ({
  paper: a.paper, paperShade: a.paperShade, ink: a.ink, tomato: a.accent, tomatoDeep: a.accentDeep, rust: a.rust,
  mauve: a.coral, mauveLight: a.blush, mauveDeep: a.rust, ochre: a.sand, ochreDeep: a.sandDeep, rose: a.coral, roseDeep: a.coralDeep, blossom: a.peach,
});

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

type Ridge = (x: number) => number;
function makeRidge(r: () => number, baseY: number, amp: number, peaks: { x: number; h: number; w: number }[] = [], jag = 0): Ridge {
  const jp = [r() * 6, r() * 6, r() * 6];
  const comps = [0, 1, 2, 3].map((i) => ({ f: (0.0035 + i * 0.0042) * (0.8 + r() * 0.5), p: r() * 6.28, a: 1 / (1 + i * 0.9) }));
  return (x) => {
    let y = baseY;
    for (const c of comps) y += amp * c.a * Math.sin(x * c.f + c.p);
    for (const k of peaks) y -= k.h * Math.pow(Math.max(0, 1 - Math.abs(x - k.x) / k.w), 1.4);
    if (jag) y += jag * (Math.sin(x * 0.083 + jp[0]) + 0.7 * Math.sin(x * 0.171 + jp[1]) + 0.5 * Math.sin(x * 0.37 + jp[2]));
    return y;
  };
}
const pts = (fn: Ridge, x0 = -40, x1 = W + 40, step = 10) => {
  const a: [number, number][] = [];
  for (let x = x0; x <= x1; x += step) a.push([x, fn(x)]);
  return a;
};
const line = (p: [number, number][]) => p.map(([x, y], i) => `${i ? "L" : "M"}${x.toFixed(1)},${y.toFixed(1)}`).join(" ");
const area = (p: [number, number][], bottom = H + 40) => `${line(p)} L${p[p.length - 1][0]},${bottom} L${p[0][0]},${bottom} Z`;

type Layers = { fills: React.ReactNode[]; inks: React.ReactNode[]; key: number; layers: React.ReactNode[]; fillIn: number; inkIn: number };
const K = (L: Layers) => L.key++;
// Painter's order: each drawn thing is one layer (its colour fill, then its ink printed 3 px off), so a hill hides the
// lines of everything behind it, as a screenprint does.
function flush(L: Layers) {
  if (!L.fills.length && !L.inks.length) return;
  L.layers.push(
    <g key={`l${L.key++}`}>
      <g opacity={L.fillIn}>{L.fills}</g>
      <g transform="translate(3 2)" opacity={L.inkIn}>{L.inks}</g>
    </g>,
  );
  L.fills = [];
  L.inks = [];
}

function hill(L: Layers, r: () => number, fn: Ridge, fill: string, tone2: string, opts: { hatchLen?: number; depth?: number; hatch?: number; slant?: number; dabs?: number; bottom?: number; outline?: number } = {}) {
  const { depth = 160, hatch = 0.55, slant = 0.45, dabs = 38, bottom = H + 40, outline = 5, hatchLen = 34 } = opts;
  const p = pts(fn);
  L.fills.push(<path key={K(L)} d={area(p, bottom)} fill={fill} />);
  // dabs of the second tone, like a second pass of the screen
  for (let i = 0; i < dabs; i++) {
    const x = r() * W;
    const y = fn(x) + 24 + r() * depth * 1.4;
    if (y > bottom - 10) continue;
    const rx = 18 + r() * 60;
    const ry = 4 + r() * 12;
    L.fills.push(<ellipse key={K(L)} cx={x} cy={y} rx={rx} ry={ry} fill={tone2} opacity={0.55} transform={`rotate(${(r() - 0.5) * 20} ${x} ${y})`} />);
  }
  L.inks.push(<path key={K(L)} d={line(p)} fill="none" stroke={PAL.ink} strokeWidth={outline} strokeLinejoin="round" strokeLinecap="round" />);
  // short hatching below the line
  let d = "";
  for (let x = -20; x < W + 20; x += 7 + r() * 9) {
    if (r() > hatch) continue;
    const y = fn(x) + 6;
    const len = 6 + r() * hatchLen;
    d += `M${x.toFixed(1)},${y.toFixed(1)} l${(-len * slant).toFixed(1)},${len.toFixed(1)} `;
  }
  L.inks.push(<path key={K(L)} d={d} fill="none" stroke={PAL.ink} strokeWidth={2} strokeLinecap="round" opacity={0.85} />);
  flush(L);
}

function pine(L: Layers, r: () => number, x: number, baseY: number, h: number, fill = PAL.rust) {
  const lean = (r() - 0.5) * 18;
  const wTop = 6;
  const wBase = 14 + h * 0.07;
  L.fills.push(<path key={K(L)} d={`M${x - wBase},${baseY} L${x + lean - wTop},${baseY - h} L${x + lean + wTop},${baseY - h} L${x + wBase},${baseY} Z`} fill={fill} />);
  L.inks.push(<path key={K(L)} d={`M${x},${baseY} L${x + lean},${baseY - h - 14}`} stroke={PAL.ink} strokeWidth={4} fill="none" strokeLinecap="round" />);
  let d = "";
  const n = Math.round(h / 9);
  for (let i = 0; i < n; i++) {
    const t = i / n;
    const y = baseY - 12 - t * (h - 8);
    const cx = x + lean * t;
    const span = (1 - t * 0.85) * (10 + h * 0.07) + 3;
    d += `M${cx.toFixed(1)},${y.toFixed(1)} l${(-span).toFixed(1)},${(span * 0.9).toFixed(1)} M${cx.toFixed(1)},${y.toFixed(1)} l${span.toFixed(1)},${(span * 0.9).toFixed(1)} `;
  }
  L.inks.push(<path key={K(L)} d={d} stroke={PAL.ink} strokeWidth={2.2} fill="none" strokeLinecap="round" />);
  flush(L);
}

function sheep(L: Layers, x: number, y: number, s: number, faceLeft: boolean) {
  const f = faceLeft ? -1 : 1;
  L.fills.push(<ellipse key={K(L)} cx={x} cy={y} rx={34 * s} ry={22 * s} fill={PAL.paper} />);
  L.fills.push(<ellipse key={K(L)} cx={x + f * 32 * s} cy={y - 6 * s} rx={11 * s} ry={9 * s} fill={PAL.ink} />);
  L.inks.push(<ellipse key={K(L)} cx={x} cy={y} rx={34 * s} ry={22 * s} fill="none" stroke={PAL.ink} strokeWidth={3.2} />);
  L.inks.push(
    <path key={K(L)} d={`M${x - 18 * s},${y + 18 * s} l0,${16 * s} M${x - 6 * s},${y + 20 * s} l0,${16 * s} M${x + 10 * s},${y + 20 * s} l0,${16 * s} M${x + 22 * s},${y + 17 * s} l0,${16 * s}`} stroke={PAL.ink} strokeWidth={3.2} strokeLinecap="round" />,
  );
  let d = "";
  for (let i = 0; i < 9; i++) d += `M${x - 24 * s + i * 6 * s},${y - 10 * s} q${3 * s},${6 * s} ${6 * s},0 `;
  L.inks.push(<path key={K(L)} d={d} stroke={PAL.ink} strokeWidth={1.8} fill="none" strokeLinecap="round" />);
  flush(L);
}

function walker(L: Layers, x: number, y: number, s: number) {
  // a small figure with a wide hat and a staff, seen from the side; coat in ink, face a paper dot
  L.fills.push(<path key={K(L)} d={`M${x - 7 * s},${y - 34 * s} L${x + 8 * s},${y - 34 * s} L${x + 12 * s},${y - 2 * s} L${x - 10 * s},${y - 2 * s} Z`} fill={PAL.ink} />);
  L.fills.push(<circle key={K(L)} cx={x} cy={y - 42 * s} r={6 * s} fill={PAL.paper} />);
  L.fills.push(<ellipse key={K(L)} cx={x} cy={y - 47 * s} rx={13 * s} ry={3.2 * s} fill={PAL.ink} />);
  L.fills.push(<path key={K(L)} d={`M${x - 5 * s},${y - 50 * s} L${x + 5 * s},${y - 50 * s} L${x + 4 * s},${y - 46 * s} L${x - 4 * s},${y - 46 * s} Z`} fill={PAL.ink} />);
  L.inks.push(<path key={K(L)} d={`M${x - 4 * s},${y - 2 * s} l-6,${12 * s} M${x + 6 * s},${y - 2 * s} l9,${12 * s} M${x + 16 * s},${y - 40 * s} L${x + 24 * s},${y + 12 * s}`} stroke={PAL.ink} strokeWidth={3.2} strokeLinecap="round" fill="none" />);
  flush(L);
}

function skyWaves(frame: number, fps: number, drift: number, bottom: number, ink = PAL.ink, sw = 2.6) {
  const rows: string[] = [];
  const phase = (frame / fps) * drift;
  const spacing = 15;
  for (let y = 4; y < bottom; y += spacing) {
    let d = `M-30,${y}`;
    const row = Math.round(y / spacing);
    for (let x = -30; x <= W + 30; x += 5) {
      const yy = y + 5.2 * Math.sin((x + phase) * 0.19 + row * 0.55) + 1.6 * Math.sin((x + phase) * 0.043 + row * 0.3);
      d += ` L${x},${yy.toFixed(1)}`;
    }
    rows.push(d);
  }
  return <path d={rows.join(" ")} fill="none" stroke={ink} strokeWidth={sw} strokeLinejoin="round" />;
}

function sun(L: Layers, r: () => number, cx: number, cy: number, rad: number, fill: string, deep: string) {
  L.fills.push(<circle key={K(L)} cx={cx} cy={cy} r={rad} fill={fill} />);
  for (let i = 0; i < 26; i++) {
    const a = r() * 6.28;
    const d = Math.sqrt(r()) * rad * 0.9;
    const tone = i % 3 === 0 ? deep : i % 3 === 1 ? SUN.gold : SUN.orange;
    L.fills.push(<ellipse key={K(L)} cx={cx + Math.cos(a) * d} cy={cy + Math.sin(a) * d} rx={20 + r() * 70} ry={5 + r() * 14} fill={tone} opacity={i % 3 === 0 ? 0.3 : 0.45} />);
  }
  L.inks.push(<circle key={K(L)} cx={cx} cy={cy} r={rad} fill="none" stroke={PAL.ink} strokeWidth={3} strokeDasharray={`${120 + r() * 80} ${14 + r() * 20}`} />);
  flush(L);
}

function bloomHead(L: Layers, r: () => number, cx: number, cy: number, size: number, c1: string, c2: string) {
  // five-petal head (a geranium): each petal a notched heart, veined from the centre
  for (let k = 0; k < 5; k++) {
    const a = (k * 72 - 90) * (Math.PI / 180);
    const rot = k * 72;
    const s = size / 250;
    const petal = `M0,0 C-96,-52 -122,-196 -26,-250 Q0,-226 26,-250 C122,-196 96,-52 0,0 Z`;
    L.fills.push(<path key={K(L)} d={petal} fill={k % 2 ? c1 : c2} transform={`translate(${cx} ${cy}) rotate(${rot}) scale(${s})`} />);
    L.inks.push(<path key={K(L)} d={petal} fill="none" stroke={PAL.ink} strokeWidth={4.2 / s} strokeLinejoin="round" transform={`translate(${cx} ${cy}) rotate(${rot}) scale(${s})`} />);
    let v = "";
    for (let i = -3; i <= 3; i++) v += `M0,-10 Q${i * 14},-100 ${i * 26},-${200 - Math.abs(i) * 18} `;
    L.inks.push(<path key={K(L)} d={v} fill="none" stroke={PAL.ink} strokeWidth={2.4 / s} strokeLinecap="round" opacity={0.75} transform={`translate(${cx} ${cy}) rotate(${rot}) scale(${s})`} />);
    void a;
  }
  L.fills.push(<circle key={K(L)} cx={cx} cy={cy} r={size * 0.06} fill={PAL.ochre} />);
  L.inks.push(<circle key={K(L)} cx={cx} cy={cy} r={size * 0.06} fill="none" stroke={PAL.ink} strokeWidth={3.5} />);
  let st = "";
  for (let i = 0; i < 9; i++) {
    const a = r() * 6.28;
    const l = size * (0.12 + r() * 0.1);
    st += `M${cx},${cy} L${cx + Math.cos(a) * l},${cy + Math.sin(a) * l} `;
  }
  L.inks.push(<path key={K(L)} d={st} stroke={PAL.ink} strokeWidth={3} strokeLinecap="round" fill="none" />);
  flush(L);
}

function leaf(L: Layers, cx: number, cy: number, rad: number, fill: string, rot: number) {
  // a scalloped palmate leaf
  const n = 90;
  let d = "";
  for (let i = 0; i <= n; i++) {
    const t = (i / n) * Math.PI * 2;
    const rr = rad * (1 + 0.13 * Math.sin(t * 7) - 0.18 * Math.max(0, Math.cos(t - 2.4)) * 0);
    d += `${i ? "L" : "M"}${(cx + Math.cos(t + rot) * rr).toFixed(1)},${(cy + Math.sin(t + rot) * rr * 0.86).toFixed(1)} `;
  }
  L.fills.push(<path key={K(L)} d={d + "Z"} fill={fill} />);
  L.inks.push(<path key={K(L)} d={d + "Z"} fill="none" stroke={PAL.ink} strokeWidth={4} strokeLinejoin="round" />);
  let v = "";
  for (let i = 0; i < 7; i++) {
    const t = (i / 7) * Math.PI * 2 + rot;
    v += `M${cx},${cy} L${cx + Math.cos(t) * rad * 0.9},${cy + Math.sin(t) * rad * 0.9 * 0.86} `;
  }
  L.inks.push(<path key={K(L)} d={v} stroke={PAL.ink} strokeWidth={2.2} fill="none" strokeLinecap="round" opacity={0.8} />);
  flush(L);
}

export const ScreenprintLandscape: React.FC<ScreenprintLandscapeProps> = ({ scene, seed = 11, startSec = 0, skyDrift = 6, accent = "tomato", soften = 0, veil = "none", bloomX = 960, bloomY = 520, bloomSize = 400 }) => {
  useAssets(["VIS-063"]);
  const ART = useArtPalette();
  PAL = palFrom(ART);
  SUN = { gold: ART.sunGold, orange: ART.sunOrange, pink: ART.flowerPink, pinkDeep: ART.flowerPinkDeep };
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps - startSec;
  const fillIn = reveal(frame, fps, startSec, 0.7);
  const inkIn = reveal(frame, fps, startSec + 0.35, 0.9);
  const r = rng(seed * 101 + (scene === "fells" ? 1 : scene === "prism" ? 2 : 3));
  const mk = (key: number): Layers => ({ fills: [], inks: [], key, layers: [], fillIn, inkIn });
  const L = mk(0);
  const sunFill = accent === "rose" ? PAL.rose : "url(#sp-sun)";
  const sunDeep = accent === "rose" ? PAL.roseDeep : PAL.tomatoDeep;
  const rise = interpolate(t, [0, 3.2], [46, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const skyBottom = scene === "bloom" ? 560 : 640;

  // sun (printed first so every hill sits in front of it)
  const sunPos = scene === "prism" ? { x: 300, y: 650, r: 170 } : scene === "bloom" ? { x: Math.min(1380 + (bloomX - 960), 1770), y: 480, r: 210 } : { x: 960, y: 610, r: 300 };
  const sunL = mk(1000);
  sun(sunL, r, sunPos.x, sunPos.y, sunPos.r, sunFill, sunDeep);

  const farPeaks = scene === "fells" ? [{ x: 1560, h: 230, w: 250 }, { x: 1250, h: 60, w: 160 }] : [{ x: 1500, h: 110, w: 260 }];
  const far = makeRidge(r, 600, 22, farPeaks, 3);
  hill(L, r, far, PAL.mauveLight, PAL.mauve, { depth: 90, dabs: 18, hatch: 0.4, hatchLen: 26 });
  // a pale crag on the right fell in "fells": paper-coloured, hatched, jagged
  if (scene === "fells") {
    const crag = makeRidge(r, 660, 10, [{ x: 1565, h: 330, w: 210 }, { x: 1700, h: 90, w: 90 }], 7);
    const p = pts(crag, 1330, 1830, 6);
    L.fills.push(<path key={K(L)} d={area(p, 680)} fill={PAL.paper} />);
    L.inks.push(<path key={K(L)} d={line(p)} fill="none" stroke={PAL.ink} strokeWidth={4.2} strokeLinejoin="round" />);
    let d = "";
    for (let x = 1400; x < 1780; x += 8) {
      const y = crag(x) + 8;
      const len = 14 + r() * 56;
      d += `M${x},${y} l${-len * 0.4},${len} `;
    }
    L.inks.push(<path key={K(L)} d={d} stroke={PAL.ink} strokeWidth={2} fill="none" opacity={0.7} strokeLinecap="round" />);
    flush(L);
  }

  // the tarn (a flat sheet of mauve with cream ripple lines; the sun's reflection runs down it)
  const tarnTop = scene === "bloom" ? 720 : 650;
  L.fills.push(<rect key={K(L)} x={-20} y={tarnTop} width={W + 40} height={H} fill={PAL.mauve} />);
  if (scene !== "bloom") {
    for (let i = 0; i < 9; i++) {
      const y = tarnTop + 14 + i * 24;
      const wdt = (sunPos.r * 1.5 - i * 22) * (0.85 + r() * 0.3);
      L.fills.push(<rect key={K(L)} x={sunPos.x - wdt / 2 + (r() - 0.5) * 20} y={y} width={wdt} height={12} rx={6} fill={accent === "rose" ? sunFill : i % 2 ? SUN.gold : SUN.orange} opacity={0.75 - i * 0.05} />);
    }
  }
  L.inks.push(<path key={K(L)} d={`M-20,${tarnTop} L${W + 20},${tarnTop}`} stroke={PAL.ink} strokeWidth={4.5} />);
  let rip = "";
  for (let i = 0; i < 70; i++) {
    const y = tarnTop + 14 + r() * 230;
    const x = r() * W;
    const l = 30 + r() * 120;
    rip += `M${x.toFixed(0)},${y.toFixed(0)} l${l.toFixed(0)},0 `;
  }
  L.inks.push(<path key={K(L)} d={rip} stroke={PAL.paper} strokeWidth={2.4} opacity={0.75} strokeLinecap="round" fill="none" />);
  flush(L);

  const nearL = makeRidge(r, scene === "bloom" ? 800 : 770, 36, [{ x: 140, h: 110, w: 340 }], 2);
  const nearR = makeRidge(r, scene === "bloom" ? 850 : 830, 30, [{ x: 1700, h: 110, w: 300 }], 2);
  if (scene !== "prism") hill(L, r, nearR, PAL.mauveDeep, PAL.mauve, { depth: 120, dabs: 26, hatch: 0.5, hatchLen: 26 });
  hill(L, r, nearL, PAL.ochre, PAL.ochreDeep, { depth: 260, dabs: 44, hatch: 0.5, hatchLen: 22 });

  if (scene === "fells") {
    for (let i = 0; i < 16; i++) pine(L, r, 40 + i * 24 + r() * 14, nearL(60 + i * 24) + 8, 150 + r() * 160);
    for (let i = 0; i < 7; i++) pine(L, r, 1240 + i * 40 + r() * 20, nearR(1240 + i * 40) + 8, 60 + r() * 70, PAL.mauveDeep);
    sheep(L, 660, 930, 1.2, false);
    sheep(L, 810, 985, 1.05, true);
    sheep(L, 540, 1005, 0.9, false);
    walker(L, 1130, nearR(1130) + 6, 2.2);
  }
  if (scene === "prism") {
    // a cairn on the left fell, the prism on top of it
    const cx = 900;
    const cy = 760;
    for (let i = 0; i < 6; i++) {
      const w = 190 - i * 24;
      const y = cy + 130 - i * 34;
      L.fills.push(<rect key={K(L)} x={cx - w / 2} y={y - 34} width={w} height={34} rx={9} fill={i % 2 ? PAL.ochreDeep : PAL.ochre} />);
      L.inks.push(<rect key={K(L)} x={cx - w / 2} y={y - 34} width={w} height={34} rx={9} fill="none" stroke={PAL.ink} strokeWidth={3.5} />);
      flush(L);
    }
    let g = "";
    for (let x = 0; x < W; x += 11 + r() * 8) {
      const y = nearL(x) + 4;
      g += `M${x},${y} l${(r() - 0.5) * 8},${-14 - r() * 18} `;
    }
    L.inks.push(<path key={K(L)} d={g} stroke={PAL.ink} strokeWidth={2.2} fill="none" strokeLinecap="round" />);
    flush(L);
  }
  if (scene === "bloom") {
    for (let i = 0; i < 10; i++) pine(L, r, 1500 + i * 36 + r() * 16, nearR(1500 + i * 36) + 8, 70 + r() * 90, PAL.mauveDeep);
    L.inks.push(<path key={K(L)} d={`M${770 + bloomX - 960},1090 C ${810 + bloomX - 960},920 ${910 + bloomX - 960},${780 + bloomY - 520} ${bloomX},${650 + bloomY - 520}`} stroke={PAL.ink} strokeWidth={12} fill="none" strokeLinecap="round" />);
    L.inks.push(<path key={K(L)} d={`M${770 + bloomX - 960},1090 C ${810 + bloomX - 960},920 ${910 + bloomX - 960},${780 + bloomY - 520} ${bloomX},${650 + bloomY - 520}`} stroke={PAL.ochre} strokeWidth={5} fill="none" strokeLinecap="round" />);
    flush(L);
    leaf(L, 420, 905, 230, PAL.ochreDeep, 0.3);
    leaf(L, 1540, 965, 200, PAL.ochre, 1.1);
    bloomHead(L, r, bloomX, bloomY, bloomSize, SUN.pink, SUN.pinkDeep);
  }

  // the prism and its beam sit on top of the landscape
  const beam: React.ReactNode[] = [];
  if (scene === "prism") {
    const px = 900;
    const py = 636;
    const tri = `M${px - 78},${py + 74} L${px},${py - 92} L${px + 78},${py + 74} Z`;
    const grow = interpolate(t, [0.8, 2.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    beam.push(<path key="b0" d={`M${sunPos.x + 120},${sunPos.y - 40} L${px - 52},${py - 6} L${px - 54},${py + 30} L${sunPos.x + 120},${sunPos.y + 4} Z`} fill={PAL.paper} stroke={PAL.ink} strokeWidth={3} strokeLinejoin="round" opacity={grow} />);
    const cols = ["#D8392B", "#EE7A2B", "#EFC53D", "#5FA860", "#3E7FC0", "#4B53A8", "#8B4A9C"];
    cols.forEach((c, i) => {
      const a0 = -0.82 + i * 0.075;
      const a1 = a0 + 0.075;
      const ox = px + 46;
      const oy = py - 8 + i * 2.5;
      const len = 1500 * grow;
      beam.push(<path key={`s${i}`} d={`M${ox},${oy} L${ox + Math.cos(a0) * len},${oy + Math.sin(a0) * len} L${ox + Math.cos(a1) * len},${oy + Math.sin(a1) * len} Z`} fill={c} opacity={0.88} style={{ mixBlendMode: "multiply" }} />);
    });
    beam.push(<path key="p" d={tri} fill={PAL.paper} stroke={PAL.ink} strokeWidth={5.5} strokeLinejoin="round" />);
    beam.push(<path key="p2" d={`M${px - 30},${py + 50} L${px},${py - 30} L${px + 8},${py - 14} L${px - 18},${py + 50}`} fill="none" stroke={PAL.ink} strokeWidth={2.2} opacity={0.7} />);
  }

  return (
    <AbsoluteFill style={{ background: PAL.paper }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <filter id="sp-rough" x="-2%" y="-2%" width="104%" height="104%">
            <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="2" seed={seed} result="n" />
            <feDisplacementMap in="SourceGraphic" in2="n" scale="5" />
          </filter>
          <filter id="sp-speck" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves="2" seed={seed + 3} />
            <feColorMatrix values="0 0 0 0 0.11  0 0 0 0 0.08  0 0 0 0 0.06  2.2 0 0 0 -1.5" />
          </filter>
          <filter id="sp-mottle" x="0" y="0" width="100%" height="100%">
            <feTurbulence type="fractalNoise" baseFrequency="0.007 0.02" numOctaves="3" seed={seed + 8} />
            <feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.2  0 0 0 0 0.1  0.9 0 0 0 -0.28" />
          </filter>
          <linearGradient id="sp-veil" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor={PAL.paper} stopOpacity={0.92} />
            <stop offset="0.42" stopColor={PAL.paper} stopOpacity={0.8} />
            <stop offset="0.62" stopColor={PAL.paper} stopOpacity={0} />
          </linearGradient>
          <linearGradient id="sp-sun" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={SUN.gold} />
            <stop offset="0.5" stopColor={SUN.orange} />
            <stop offset="1" stopColor={PAL.tomato} />
          </linearGradient>
          <clipPath id="sp-beamclip">
            <rect x="0" y="0" width={W} height={scene === "prism" ? 700 : H} />
          </clipPath>
          <clipPath id="sp-clip">
            <rect x="0" y="0" width={W} height={H} />
          </clipPath>
        </defs>
        <g clipPath="url(#sp-clip)">
          <rect width={W} height={H} fill={PAL.paper} />
          <g filter="url(#sp-rough)">
            <g transform="translate(3 2)" opacity={inkIn}>{skyWaves(frame, fps, skyDrift, skyBottom)}</g>
            <g transform={`translate(0 ${rise})`}>{sunL.layers}</g>
            {L.layers}
            {beam.length ? <g opacity={fillIn} clipPath="url(#sp-beamclip)">{beam}</g> : null}
          </g>
          <rect width={W} height={H} filter="url(#sp-mottle)" style={{ mixBlendMode: "multiply" }} opacity={0.5} />
          <rect width={W} height={H} filter="url(#sp-speck)" style={{ mixBlendMode: "multiply" }} opacity={0.55} />
          {soften > 0 ? <rect width={W} height={H} fill={PAL.paper} opacity={Math.min(0.6, soften)} /> : null}
          {veil === "left" ? <rect width={W} height={H} fill="url(#sp-veil)" /> : null}
        </g>
      </svg>
    </AbsoluteFill>
  );
};
