import React from "react";
import { mixHex } from "../../layers/artPalette";
import { P, Wash, colourOf, rng, ramp, useHatch, usePlate, type FlapRender, type WashColour } from "./core";

// VIS-080 `geranium` (NEW-2, 2 Dec 2026): a hand-coloured zonal geranium plate, drawn freehand (not traced from any
// photograph): scalloped round leaves with the dark zone band, a pink head of florets on a tall stalk. Flap 2 (right
// hinge) lifts off the head to an under-plate washed in a given reported colour (Dalton's sky-blue by day); a candle
// wash then comes over the plate and the petals turn to a given reported red. Shots L and U.
// Parts (washes): petals, leaves, zones, stems, buds, centres. Reported colours are props (data colours, hex).

export type GeraniumOptions = {
  flapSec?: number; // flap 2 lifts
  flapCloseSec?: number;
  dayColour?: WashColour; // the under-plate's reported colour (default: PIGMENTS.cerulean, a sky-blue)
  daySec?: number; // the under-plate's wash bleeds in (default: as the flap opens)
  candleSec?: number; // the candle wash comes over; the petals turn to candleColour
  candleColour?: WashColour; // default PIGMENTS.scarletLake
  // WCL-E02 act 1 Gate 2 (Director/Designer): an engraved candlestick at the lower left, lit on candleSec (the wash's
  // source on screen); dayHold: in candle state the under-plate keeps its day colour at this strength (0.7) instead of
  // turning with the candle, so the day record stays readable
  candlestick?: readonly [number, number];
  dayHold?: number;
};

const HEAD: [number, number] = [700, 380];
export const GERANIUM_FLAP: [number, number, number, number] = [462, 188, 480, 400];
export const GERANIUM_ROUNDEL = { at: [1330, 420] as const, r: 150 };

type Pt = [number, number];
const toPath = (pts: Pt[]) => pts.map(([x, y], i) => `${i ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)}`).join(" ") + " Z";
const tf = (cx: number, cy: number, rot: number, sq: number) => {
  const c = Math.cos((rot * Math.PI) / 180);
  const s = Math.sin((rot * Math.PI) / 180);
  return ([x, y]: Pt): Pt => [cx + x * c - y * sq * s, cy + x * s + y * sq * c];
};

// ---------- florets ----------
type Floret = { x: number; y: number; r: number; rot: number; sq: number; seed: number };
const FLORETS: Floret[] = (() => {
  const R = rng(31);
  const out: Floret[] = [];
  const n = 19;
  for (let i = 0; i < n; i++) {
    const k = Math.sqrt((i + 0.5) / n);
    const a = i * 2.39996;
    out.push({ x: HEAD[0] + Math.cos(a) * k * 172, y: HEAD[1] + Math.sin(a) * k * 116 - (1 - k) * 20, r: 42 + R() * 12, rot: R() * 72, sq: 0.72 + R() * 0.28, seed: i });
  }
  return out.sort((a, b) => a.y - b.y);
})();
const petalPts = (f: Floret, k: number): Pt[] => {
  const T = tf(f.x, f.y, f.rot + k * 72 + (k > 2 ? 6 : 0), f.sq);
  const r = f.r * (k < 2 ? 0.92 : 1);
  const pts: Pt[] = [];
  for (let i = 0; i <= 16; i++) {
    const t = i / 16;
    const a = Math.PI * (t - 0.5) * 0.95; // a broad, round-tipped petal
    const rr = r * Math.sin(Math.PI * Math.min(1, t * 1.02)) ** 0.35;
    const w = 0.62;
    pts.push(T([Math.sin(a) * rr * w, -Math.cos(a * 0.6) * rr * (0.25 + 0.75 * Math.sin(Math.PI * t))]));
  }
  return pts;
};
const BUDS: { at: Pt; r: number; rot: number }[] = [
  { at: [548, 506], r: 20, rot: 40 },
  { at: [598, 540], r: 17, rot: 20 },
  { at: [846, 534], r: 19, rot: -30 },
  { at: [890, 488], r: 15, rot: -55 },
];
const budPath = (b: { at: Pt; r: number; rot: number }) => {
  const T = tf(b.at[0], b.at[1], b.rot, 1);
  const pts: Pt[] = [];
  for (let i = 0; i <= 20; i++) {
    const a = (i / 20) * Math.PI * 2;
    const y = Math.cos(a) * b.r * 1.3;
    const x = Math.sin(a) * b.r * 0.75 * (1 - 0.35 * Math.cos(a));
    pts.push(T([x, y]));
  }
  return toPath(pts);
};

/** the head of florets (the plate's own, and the under-plate's, in any petal colour) */
export const GeraniumHead: React.FC<{ petal: string; part: string; level?: number; o?: number }> = ({ petal, part, level, o = 0.9 }) => {
  const h = useHatch();
  return (
    <>
      {/* pedicels to the buds and the umbel's stalks */}
      {BUDS.map((b, i) => (
        <path key={`p${i}`} d={`M ${HEAD[0]} ${HEAD[1] + 70} Q ${(HEAD[0] + b.at[0]) / 2} ${b.at[1] - 10} ${b.at[0]} ${b.at[1] - b.r}`} fill="none" stroke={P.engraverInk} strokeWidth={1.6} />
      ))}
      {BUDS.map((b, i) => (
        <g key={`b${i}`}>
          <path d={budPath(b)} fill={h(0.3, "l")} stroke={P.engraverInk} strokeWidth={1.8} />
        </g>
      ))}
      {FLORETS.map((f, i) => (
        <g key={i}>
          {[0, 1, 2, 3, 4].map((k) => {
            const pts = petalPts(f, k);
            const base = pts.slice(4, 13);
            return (
              <g key={k}>
                <path d={toPath(pts)} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.7} strokeLinejoin="round" />
                {/* the petal's shade toward its base, and two fine veins */}
                <path d={toPath([[f.x, f.y], ...base.map(([x, y]) => [f.x + (x - f.x) * 0.45, f.y + (y - f.y) * 0.45] as Pt)])} fill={h(0.3)} opacity={0.85} />
                <path d={`M ${f.x} ${f.y} L ${pts[8][0] * 0.7 + f.x * 0.3} ${pts[8][1] * 0.7 + f.y * 0.3}`} stroke={P.engraverInk} strokeWidth={0.8} opacity={0.8} />
              </g>
            );
          })}
          <circle cx={f.x} cy={f.y} r={5} fill={P.engraverInk} />
          {[0, 1, 2, 3, 4].map((k) => (
            <circle key={k} cx={f.x + Math.cos(k * 1.26 + f.rot) * 9} cy={f.y + Math.sin(k * 1.26 + f.rot) * 9 * f.sq} r={1.8} fill={P.engraverInk} />
          ))}
        </g>
      ))}
      {/* the hand colour goes on over the printed line, as on a real plate */}
      <Wash part={part} color={petal} o={o} origin={HEAD} reach={260} level={level}>
        {FLORETS.map((f, i) => [0, 1, 2, 3, 4].map((k) => <path key={`${i}${k}`} d={toPath(petalPts(f, k))} />))}
      </Wash>
      <Wash part={part === "petals" ? "buds" : `${part}Buds`} color="sapGreen" o={0.8} origin={[700, 520]} reach={240} level={level}>
        {BUDS.map((b, i) => (
          <path key={i} d={budPath(b)} />
        ))}
      </Wash>
    </>
  );
};

// ---------- leaves ----------
type Leaf = { c: Pt; R: number; rot: number; sq: number };
const LEAVES: Leaf[] = [
  { c: [1120, 640], R: 100, rot: 24, sq: 0.74 },
  { c: [460, 770], R: 150, rot: -16, sq: 0.7 },
  { c: [990, 800], R: 168, rot: 12, sq: 0.64 },
  { c: [700, 880], R: 118, rot: 4, sq: 0.52 },
];
const STEM_BASE: Pt = [760, 968];
const leafR = (L: Leaf, th: number) => {
  const dth = ((th - Math.PI / 2 + Math.PI) % (2 * Math.PI)) - Math.PI;
  const sinus = 1 - 0.8 * Math.exp(-(dth * dth) / 0.05);
  return L.R * (1 - 0.075 * (1 - Math.abs(Math.cos(7 * th)))) * sinus;
};
const leafOutline = (L: Leaf) => {
  const T = tf(L.c[0], L.c[1], L.rot, L.sq);
  const pts: Pt[] = [];
  for (let i = 0; i < 140; i++) {
    const th = (i / 140) * Math.PI * 2;
    const r = leafR(L, th);
    pts.push(T([Math.cos(th) * r, Math.sin(th) * r]));
  }
  return toPath(pts);
};
const zoneBand = (L: Leaf) => {
  const T = tf(L.c[0], L.c[1], L.rot, L.sq);
  const o: Pt[] = [];
  const inn: Pt[] = [];
  for (let i = 0; i <= 60; i++) {
    const th = Math.PI / 2 + 0.62 + (i / 60) * (2 * Math.PI - 1.24);
    const wob = 1 + 0.06 * Math.sin(th * 9);
    o.push(T([Math.cos(th) * L.R * 0.7 * wob, Math.sin(th) * L.R * 0.7 * wob]));
    inn.push(T([Math.cos(th) * L.R * 0.52 * wob, Math.sin(th) * L.R * 0.52 * wob]));
  }
  return toPath([...o, ...inn.reverse()]);
};
const leafVeins = (L: Leaf) => {
  const T = tf(L.c[0], L.c[1], L.rot, L.sq);
  const hub = T([0, L.R * 0.12]);
  return [-90, -55, -20, 15, 50, 160, 195, 230].map((deg) => {
    const th = (deg * Math.PI) / 180;
    const r = leafR(L, th) * 0.9;
    const end = T([Math.cos(th) * r, Math.sin(th) * r]);
    const mid = T([Math.cos(th + 0.08) * r * 0.5, Math.sin(th + 0.08) * r * 0.5 + L.R * 0.05]);
    return `M ${hub[0].toFixed(1)} ${hub[1].toFixed(1)} Q ${mid[0].toFixed(1)} ${mid[1].toFixed(1)} ${end[0].toFixed(1)} ${end[1].toFixed(1)}`;
  });
};
const leafShade = (L: Leaf) => {
  const T = tf(L.c[0], L.c[1], L.rot, L.sq);
  const pts: Pt[] = [];
  for (let i = 0; i <= 40; i++) {
    const th = -0.2 + (i / 40) * 2.0;
    const r = leafR(L, th) * 0.97;
    pts.push(T([Math.cos(th) * r, Math.sin(th) * r]));
  }
  for (let i = 40; i >= 0; i--) {
    const th = -0.2 + (i / 40) * 2.0;
    pts.push(T([Math.cos(th) * L.R * 0.35, Math.sin(th) * L.R * 0.35]));
  }
  return toPath(pts);
};
const petiole = (L: Leaf) => {
  const T = tf(L.c[0], L.c[1], L.rot, L.sq);
  const hub = T([0, L.R * 0.12]);
  return `M ${hub[0].toFixed(1)} ${hub[1].toFixed(1)} Q ${(hub[0] + STEM_BASE[0]) / 2 + 30} ${(hub[1] + STEM_BASE[1]) / 2 + 40} ${STEM_BASE[0]} ${STEM_BASE[1] - 8}`;
};
const STALK = `M ${HEAD[0] + 6} ${HEAD[1] + 70} C ${HEAD[0] - 20} ${HEAD[1] + 260} ${HEAD[0] + 70} ${HEAD[1] + 420} ${STEM_BASE[0]} ${STEM_BASE[1]}`;

export const GeraniumArt: React.FC<{ o: GeraniumOptions }> = ({ o }) => {
  const h = useHatch();
  const { time } = usePlate();
  const candle = o.candleSec === undefined ? 0 : ramp(time, o.candleSec, 1.4);
  const petal = candle > 0 ? mixHex(P.madder, colourOf(o.candleColour ?? "scarletLake"), candle) : "madder";
  const stems = (
    <>
      {LEAVES.map((L, i) => (
        <path key={i} d={petiole(L)} />
      ))}
      <path d={STALK} />
    </>
  );
  return (
    <>
      {/* stems and petioles (washed as strokes), then leaves back to front, then the head */}
      <Wash part="stems" color="sapGreen" o={0.8} origin={STEM_BASE} reach={700} stroke={7}>
        {stems}
      </Wash>
      <g fill="none" stroke={P.engraverInk}>
        {LEAVES.map((L, i) => (
          <g key={i}>
            <path d={petiole(L)} strokeWidth={9} />
            <path d={petiole(L)} strokeWidth={5} stroke={P.laidPaper} />
          </g>
        ))}
        <path d={STALK} strokeWidth={11} />
        <path d={STALK} strokeWidth={6.5} stroke={P.laidPaper} />
        <path d={STALK} strokeWidth={1} transform="translate(2 0)" />
      </g>
      {LEAVES.map((L, i) => (
        <g key={i}>
          <path d={leafOutline(L)} fill={P.laidPaper} />
          <Wash part="leaves" color="sapGreen" o={0.86} origin={L.c} reach={L.R * 1.2}>
            <path d={leafOutline(L)} />
          </Wash>
          <Wash part="zones" color="sepia" o={0.62} origin={L.c} reach={L.R}>
            <path d={zoneBand(L)} />
          </Wash>
          <path d={leafShade(L)} fill={h(0.3, "l")} opacity={0.9} />
          <path d={zoneBand(L)} fill={h(0.45)} opacity={0.85} />
          {leafVeins(L).map((d, k) => (
            <path key={k} d={d} fill="none" stroke={P.engraverInk} strokeWidth={1.3} />
          ))}
          <path d={leafOutline(L)} fill="none" stroke={P.engraverInk} strokeWidth={2.4} strokeLinejoin="round" />
        </g>
      ))}
      {o.candlestick ? <Candlestick at={o.candlestick} o={o} /> : null}
      <GeraniumHead petal={petal} part="petals" />
      <Wash part="centres" color="amber" o={0.9} origin={HEAD} reach={200}>
        {FLORETS.map((f, i) => (
          <circle key={i} cx={f.x} cy={f.y} r={9} />
        ))}
      </Wash>
      {/* cut end of the stalk */}
      <ellipse cx={STEM_BASE[0]} cy={STEM_BASE[1]} rx={7} ry={3} fill={P.engraverInk} />
    </>
  );
};

/** an engraved brass candlestick; the flame is lit on candleSec */
export const Candlestick: React.FC<{ at: readonly [number, number]; o: GeraniumOptions }> = ({ at, o }) => {
  const h = useHatch();
  const { time } = usePlate();
  const lit = o.candleSec === undefined ? 0 : ramp(time, o.candleSec - 0.3, 0.5);
  const [x, y] = at; // the base's centre
  const stick = `M ${x - 70} ${y} L ${x + 70} ${y} L ${x + 56} ${y - 16} L ${x + 18} ${y - 24} L ${x + 12} ${y - 130} L ${x + 30} ${y - 140} L ${x - 30} ${y - 140} L ${x - 12} ${y - 130} L ${x - 18} ${y - 24} L ${x - 56} ${y - 16} Z`;
  return (
    <g>
      <ellipse cx={x + 30} cy={y + 6} rx={90} ry={12} fill={h(0.45)} opacity={0.6} />
      <Wash part="candlestick" color="amber" o={0.85} origin={[x, y - 60]} reach={160}>
        <path d={stick} />
      </Wash>
      <path d={stick} fill={h(0.3, "v")} stroke={P.engraverInk} strokeWidth={2.4} />
      <rect x={x - 14} y={y - 250} width={28} height={110} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={2} />
      <line x1={x} y1={y - 250} x2={x} y2={y - 262} stroke={P.engraverInk} strokeWidth={2} />
      {lit > 0 ? (
        <g opacity={lit}>
          <circle cx={x} cy={y - 285} r={60} fill={P.amber} opacity={0.25} />
          <path d={`M ${x} ${y - 318} C ${x + 14} ${y - 296}, ${x + 12} ${y - 270}, ${x} ${y - 262} C ${x - 12} ${y - 270}, ${x - 14} ${y - 296}, ${x} ${y - 318} Z`} fill={P.amber} stroke={P.engraverInk} strokeWidth={1.6} />
          <path d={`M ${x} ${y - 296} C ${x + 5} ${y - 284}, ${x + 4} ${y - 272}, ${x} ${y - 268} C ${x - 4} ${y - 272}, ${x - 5} ${y - 284}, ${x} ${y - 296} Z`} fill={P.laidPaper} />
        </g>
      ) : null}
    </g>
  );
};

/** the under-plate in the opening: the head again, washed in the reported colour (it turns with the candle too) */
export const GeraniumUnder: React.FC<{ o: GeraniumOptions; worldW: number; worldH: number }> = ({ o, worldW, worldH }) => {
  const { time } = usePlate();
  const [x, y] = GERANIUM_FLAP;
  const day = ramp(time, o.daySec ?? (o.flapSec ?? 0) + 0.3, 1.1);
  const candle = o.candleSec === undefined ? 0 : ramp(time, o.candleSec, 1.4);
  const colour = o.dayHold !== undefined ? colourOf(o.dayColour ?? "cerulean") : mixHex(colourOf(o.dayColour ?? "cerulean"), colourOf(o.candleColour ?? "scarletLake"), candle);
  const level = o.dayHold !== undefined ? day * (1 - (1 - o.dayHold) * candle) : day;
  return (
    <svg width={worldW} height={worldH} style={{ position: "absolute", left: -x - 2, top: -y - 2 }}>
      <rect x={0} y={0} width={worldW} height={worldH} fill={P.laidPaper} />
      <path d={STALK} fill="none" stroke={P.engraverInk} strokeWidth={11} />
      <path d={STALK} fill="none" stroke={P.laidPaper} strokeWidth={6.5} />
      <GeraniumHead petal={colour} part="underPetals" level={level} o={0.95} />
    </svg>
  );
};

export const geraniumFlap = (o: GeraniumOptions, front: React.ReactNode, under: React.ReactNode): FlapRender | null =>
  o.flapSec === undefined ? null : { at: GERANIUM_FLAP, hinge: "right", openSec: o.flapSec, closeSec: o.flapCloseSec, front, under };

/** the candle's warm wash over the whole plate, from the lower left (drawn above the flaps) */
export const CandleGlaze: React.FC<{ o: GeraniumOptions; id: string; worldW: number; worldH: number }> = ({ o, id, worldW, worldH }) => {
  const { time } = usePlate();
  const c = o.candleSec === undefined ? 0 : ramp(time, o.candleSec, 1.4);
  if (c <= 0) return null;
  return (
    <svg width={worldW} height={worldH} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "multiply" }}>
      <defs>
        <radialGradient id={`${id}candle`} cx="0.05" cy="1.02" r="1.25">
          <stop offset="0" stopColor={P.amber} stopOpacity={0.85} />
          <stop offset="0.45" stopColor={P.ochre} stopOpacity={0.5} />
          <stop offset="1" stopColor={P.ochreDeep} stopOpacity={0.55} />
        </radialGradient>
      </defs>
      <rect width={worldW} height={worldH} fill={`url(#${id}candle)`} opacity={0.62 * c} />
    </svg>
  );
};
