import React from "react";
import { Easing, interpolate } from "remotion";
import { THEMES } from "../../themes";
import { P, Wash, Engraved, blobPath, clamp, ramp, inOut, useHatch, usePlate, type FlapRender } from "./core";

// VIS-079 `speck` (NEW-1, 2 Dec 2026): engraved tweezers from the right edge holding a ~1 mm brown speck (shots A, C,
// J, T). The plate runs on to the right into a margin column (pan to it with view "margin"), where, on cue, an engraved
// DNA strand draws, printed copies stack like a print run, the top copy lifts on a left hinge (flap 1: its underside
// holds a card) and two gene slots rise: a vermilion slot labelled LW and a dashed empty slot with no label.
// The bottom margin carries 1844 and 1995 with an engraved count that locks on "151 YEARS" (shot C).
// Parts (washes): tweezers, speck, strand, rungs, slotLW.

export const SPECK_WORLD = { w: 3880, h: 1080 };
export const SPECK_VIEWS = {
  speck: { ox: 0, oy: 0, s: 1 },
  // 2040 (was 1960; WCL-E02 act 1 Gate 2 Director: the pan ends past the tweezers, so no stub at the left edge); the stack
  // stands at screen ~1220 so the right third is not empty, and SHIFT keeps the card's text inside the 120 px safe area
  margin: { ox: 2040, oy: 0, s: 1 },
  wide: { ox: 0, oy: -60, s: 0.9 },
} as const;
export const SPECK_ROUNDEL = { at: [1500, 330] as const, r: 170 };

export type SpeckCard = {
  cite: string; // ruled citation at the top, e.g. HUNT ET AL. · SCIENCE · 1995 · P. 985
  quote?: string; // one typed line, as printed
  cover?: string; // words of the quote hidden under a paper slip (fact-check ruling 1: "but no MW")
  slip?: string; // the slip's mark (default LATER)
  typeSec?: number; // the quote types in from here (default: shown with the card)
  underline?: string; // a word of the quote that gets the saffron underline
  underlineSec?: number;
  glowSec?: number; // that word fills vermilion with a soft glow (the act's one effect)
  gloss?: string; // a short line under the quote, with the underline
};
export type SpeckOptions = {
  strandSec?: number; // the strand draws (1.6 s)
  copiesSec?: number; // the print run: copies land one by one (0.42 s apart)
  copies?: number; // 3-8, default 6
  flapSec?: number; // flap 1: the top copy lifts on its left hinge
  flapCloseSec?: number;
  card?: SpeckCard; // what is on the top copy's underside (or pass children)
  slots?: { riseSec: number; label?: string; breatheSec?: number }; // the card slides left, then the two slots rise
  dates?: { atSec: number; countSec?: number; lockSec: number; from?: number; to?: number };
  // an engraved hand lens (WCL-E02 act 1 Gate 2 Director: the ~1 mm speck is a dot at phone size): it enters from the
  // upper right and settles over the speck; inside it the speck drawn at x6, hatched brown tissue in amber
  lens?: { atSec: number; at?: readonly [number, number]; r?: number };
};

// ---------- the tweezers ----------
const T0: [number, number] = [626, 467];
const T1: [number, number] = [1995, 768];
const L = Math.hypot(T1[0] - T0[0], T1[1] - T0[1]);
const U: [number, number] = [(T1[0] - T0[0]) / L, (T1[1] - T0[1]) / L];
const N: [number, number] = [-U[1], U[0]];
const KEYS = [0, 40, 170, 560, 1050, L];
const OFF = [17, 19, 30, 54, 40, 20];
const WID = [8, 11, 22, 40, 46, 50];
const lerpKeys = (s: number, v: number[]) => {
  for (let i = 1; i < KEYS.length; i++) {
    if (s <= KEYS[i]) {
      const k = (s - KEYS[i - 1]) / (KEYS[i] - KEYS[i - 1]);
      const e = k * k * (3 - 2 * k);
      return v[i - 1] + (v[i] - v[i - 1]) * e;
    }
  }
  return v[v.length - 1];
};
const at = (s: number, o: number): [number, number] => [T0[0] + U[0] * s + N[0] * o, T0[1] + U[1] * s + N[1] * o];
const armPath = (side: -1 | 1) => {
  const A: [number, number][] = [];
  const B: [number, number][] = [];
  for (let i = 0; i <= 48; i++) {
    const s = (i / 48) * L;
    const o = side * lerpKeys(s, OFF);
    const w = lerpKeys(s, WID) / 2;
    A.push(at(s, o - w));
    B.push(at(s, o + w));
  }
  const pts = [...A, ...B.reverse()];
  return pts.map(([x, y], i) => `${i ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)}`).join(" ") + " Z";
};
const UPPER = armPath(-1);
const LOWER = armPath(1);
const SPECK_AT: [number, number] = [640, 470];
const SPECK = blobPath(SPECK_AT[0], SPECK_AT[1], 21, 77, 9, 0.38);
const CAP = `M ${at(L, -45)[0].toFixed(1)} ${at(L, -45)[1].toFixed(1)} A 45 45 0 0 1 ${at(L, 45)[0].toFixed(1)} ${at(L, 45)[1].toFixed(1)} Z`;
// the glass slide the speck is held over (in slight perspective), its paper label at the left end
const SLIDE = "M 250 612 L 1010 612 L 1062 716 L 196 716 Z";
const SLIDE_LABEL = "M 250 612 L 420 612 L 404 716 L 196 716 Z";

// ---------- the strand ----------
const helix = (x0: number, y0: number, y1: number, amp: number, period: number) => {
  const seg: { d: string; front: boolean; strand: 0 | 1 }[] = [];
  const rungs: [number, number, number][] = [];
  const half = period / 2;
  for (const strand of [0, 1] as const) {
    for (let a = y0; a < y1; a += half) {
      const b = Math.min(y1, a + half);
      let d = "";
      for (let y = a; y <= b + 0.01; y += 6) {
        const ph = ((y - y0) / period) * Math.PI * 2;
        const x = x0 + (strand ? -1 : 1) * amp * Math.sin(ph);
        d += `${d ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)} `;
      }
      const mid = (((a + b) / 2 - y0) / period) * Math.PI * 2;
      seg.push({ d, front: (strand ? -1 : 1) * Math.cos(mid) > 0, strand });
    }
  }
  for (let y = y0 + period / 12; y < y1; y += period / 10) {
    const ph = ((y - y0) / period) * Math.PI * 2;
    rungs.push([x0 - amp * Math.sin(ph), x0 + amp * Math.sin(ph), y]);
  }
  return { seg, rungs };
};

const Strand: React.FC<{ x: number; y0: number; y1: number; amp: number; period: number; p: number; washed?: boolean; weight?: number }> = ({ x, y0, y1, amp, period, p, washed, weight = 1 }) => {
  const { seg, rungs } = helix(x, y0, y1, amp, period);
  const yCut = y0 + (y1 - y0) * p;
  const clipId = `strand${Math.round(x)}${Math.round(y0)}`;
  return (
    <g>
      <clipPath id={clipId}>
        <rect x={x - amp - 30} y={y0 - 20} width={2 * amp + 60} height={yCut - y0 + 20} />
      </clipPath>
      <g clipPath={`url(#${clipId})`}>
        {washed ? (
          <>
            <Wash part="rungs" color="amber" o={0.95} origin={[x, y0]} reach={y1 - y0} stroke={7 * weight}>
              {rungs.map(([a, b, y], i) => (
                <line key={i} x1={a} y1={y} x2={b} y2={y} />
              ))}
            </Wash>
            <Wash part="strand" color="prussian" o={0.85} origin={[x, y0]} reach={y1 - y0} stroke={9 * weight}>
              {seg.map((s, i) => (
                <path key={i} d={s.d} />
              ))}
            </Wash>
          </>
        ) : null}
        {seg.filter((s) => !s.front).map((s, i) => (
          <path key={`b${i}`} d={s.d} fill="none" stroke={P.engraverInk} strokeWidth={2.4 * weight} />
        ))}
        {rungs.map(([a, b, y], i) => (
          <line key={i} x1={a} y1={y} x2={b} y2={y} stroke={P.engraverInk} strokeWidth={1.6 * weight} />
        ))}
        {seg.filter((s) => s.front).map((s, i) => (
          <g key={`f${i}`}>
            <path d={s.d} fill="none" stroke={P.laidPaper} strokeWidth={11 * weight} strokeLinecap="round" />
            <path d={s.d} fill="none" stroke={P.engraverInk} strokeWidth={4.2 * weight} strokeLinecap="round" />
          </g>
        ))}
      </g>
    </g>
  );
};

// ---------- the copies (a print run) ----------
export const PILE = { x: 3260, y: 230, w: 480, h: 620 };
const SHIFT = -560;
// depth 0 is the top copy (flap 1); lower copies peek out down and to the left
const copyAt = (d: number) => ({ dx: -d * 7, dy: d * 6, rot: d === 0 ? 0 : d % 2 ? 0.8 : -0.6 });

const CopySheet: React.FC<{ dx: number; dy: number; rot: number; drop: number }> = ({ dx, dy, rot, drop }) => {
  const h = useHatch();
  const { x, y, w, h: hh } = PILE;
  const lift = (1 - drop) * -46;
  return (
    <g opacity={drop} transform={`translate(${dx} ${dy + lift}) rotate(${rot} ${x + w / 2} ${y + hh / 2})`}>
      <rect x={x + 8} y={y + 12} width={w} height={hh} fill={h(0.3)} opacity={0.55 * drop} />
      <rect x={x} y={y} width={w} height={hh} fill={P.laidPaper} />
      <rect x={x} y={y} width={w} height={hh} fill="none" stroke={P.engraverInk} strokeWidth={1.8} />
      <rect x={x + 26} y={y + 26} width={w - 52} height={hh - 52} fill="none" stroke={P.engraverInk} strokeWidth={0.9} opacity={0.8} />
      <Strand x={x + w / 2} y0={y + 70} y1={y + hh - 120} amp={46} period={170} p={1} weight={0.7} />
      {[0, 1].map((k) => (
        <line key={k} x1={x + w / 2 - 120 + k * 30} y1={y + hh - 78 + k * 18} x2={x + w / 2 + 120 - k * 30} y2={y + hh - 78 + k * 18} stroke={P.engraverInk} strokeWidth={1.4} opacity={0.7} />
      ))}
    </g>
  );
};

/** the top copy, drawn on flap 1 (its own sheet, lying on the pile) */
export const TopCopy: React.FC<{ o: SpeckOptions }> = ({ o }) => {
  const { time } = usePlate();
  const n = Math.max(3, Math.min(8, o.copies ?? 6));
  if (o.copiesSec === undefined) return null;
  const drop = ramp(time, o.copiesSec + (n - 1) * 0.42, 0.5);
  return <CopySheet dx={0} dy={0} rot={0} drop={drop} />;
};

export const speckShift = (o: SpeckOptions, time: number) => (o.slots ? SHIFT * ramp(time, o.slots.riseSec, 0.9, inOut) : 0);

export const SpeckArt: React.FC<{ o: SpeckOptions }> = ({ o }) => {
  const h = useHatch();
  const { time } = usePlate();
  const n = Math.max(3, Math.min(8, o.copies ?? 6));
  const shift = speckShift(o, time);
  const strandP = o.strandSec === undefined ? 0 : ramp(time, o.strandSec, 1.6, inOut);
  return (
    <>
      {/* washes first (they sit in the paper), then the line work */}
      {/* the slide: glass with a faint tint, bevelled edges, a paper label */}
      <Wash part="slide" color="prussianLight" o={0.34} origin={[640, 664]} reach={520}>
        <path d={SLIDE} />
      </Wash>
      <Wash part="slideLabel" color="parchmentWash" o={0.9} origin={[300, 664]} reach={200}>
        <path d={SLIDE_LABEL} />
      </Wash>
      <path d={SLIDE} transform="translate(10 10)" fill={h(0.15)} opacity={0.7} />
      <path d={SLIDE} fill={P.laidPaper} />
      <path d={SLIDE} fill="none" stroke={P.engraverInk} strokeWidth={2.2} />
      <path d="M 254 620 L 1006 620 M 202 708 L 1056 708" stroke={P.engraverInk} strokeWidth={0.9} opacity={0.8} />
      <path d={SLIDE_LABEL} fill={h(0.15, "x")} stroke={P.engraverInk} strokeWidth={1.6} />
      {[0, 1, 2].map((k) => (
        <path key={k} d={`M ${560 + k * 140} 626 l ${-60 - k * 8} 80`} stroke={P.engraverInk} strokeWidth={1.2} opacity={0.55} />
      ))}
      <Wash part="tweezers" color="paynesGrey" o={0.62} origin={[1300, 620]} reach={760}>
        <path d={UPPER} />
        <path d={LOWER} />
        <path d={CAP} />
      </Wash>
      {/* cast shadow on the paper, light from the top left */}
      <g transform="translate(20 48)" opacity={0.75}>
        <path d={UPPER} fill={h(0.15)} />
        <path d={LOWER} fill={h(0.15)} />
      </g>
      {/* the speck's own small shadow, down on the glass */}
      <ellipse cx={SPECK_AT[0] + 16} cy={668} rx={20} ry={7} fill={h(0.45)} opacity={0.75} />
      {/* the arms: shaded along their length (the lower one in shadow), ridged grips, a joined end */}
      <path d={CAP} fill={h(0.45, "l")} stroke={P.engraverInk} strokeWidth={2.6} />
      <path d={LOWER} fill={h(0.45, "l")} stroke={P.engraverInk} strokeWidth={2.6} />
      <path d={UPPER} fill={h(0.15, "l")} stroke={P.engraverInk} strokeWidth={2.6} />
      {[-1, 1].map((side) =>
        Array.from({ length: 16 }, (_, i) => {
          const s = 190 + i * 15;
          const o2 = side * lerpKeys(s, OFF);
          const w = lerpKeys(s, WID) / 2 - 2;
          const [ax, ay] = at(s, o2 - w);
          const [bx, by] = at(s, o2 + w);
          return <line key={`${side}${i}`} x1={ax} y1={ay} x2={bx} y2={by} stroke={P.engraverInk} strokeWidth={1.3} />;
        }),
      )}
      <path
        d={Array.from({ length: 30 }, (_, i) => {
          const s = 220 + i * 30;
          const [x, y] = at(s, -lerpKeys(s, OFF) - lerpKeys(s, WID) * 0.22);
          return `${i ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)}`;
        }).join(" ")}
        fill="none"
        stroke={P.laidPaper}
        strokeWidth={3}
        opacity={0.9}
      />
      {/* the speck itself, pinched at the tips */}
      <Wash part="speck" color="amber" o={0.95} origin={SPECK_AT} reach={60} fine>
        <path d={SPECK} />
      </Wash>
      <path d={SPECK} fill={h(0.75)} stroke={P.engraverInk} strokeWidth={2} />
      <path d={`M ${SPECK_AT[0] - 8} ${SPECK_AT[1] - 6} q 5 -5 11 -3`} stroke={P.laidPaper} strokeWidth={2.2} fill="none" />

      {/* the margin column */}
      <line x1={2030} y1={98} x2={2030} y2={982} stroke={P.engraverInk} strokeWidth={2.2} />
      <line x1={2040} y1={98} x2={2040} y2={982} stroke={P.engraverInk} strokeWidth={0.9} />
      {o.strandSec !== undefined ? <Strand x={2160} y0={170} y1={910} amp={64} period={240} p={strandP} washed /> : null}
      <g transform={`translate(${shift} 0)`}>
        {o.copiesSec !== undefined
          ? Array.from({ length: n - 1 }, (_, i) => {
              const c = copyAt(n - 1 - i);
              return <CopySheet key={i} dx={c.dx} dy={c.dy} rot={c.rot} drop={ramp(time, o.copiesSec! + i * 0.42, 0.5)} />;
            })
          : null}
      </g>
      {o.slots ? <Slots s={o.slots} /> : null}
      {o.dates ? <Dates d={o.dates} /> : null}
      {o.lens ? <Lens l={o.lens} /> : null}
    </>
  );
};

const BIG = blobPath(0, 0, 21 * 6, 77, 9, 0.38);
const Lens: React.FC<{ l: NonNullable<SpeckOptions["lens"]> }> = ({ l }) => {
  const h = useHatch();
  const { time, id } = usePlate();
  const p = ramp(time, l.atSec, 0.9, inOut);
  if (p <= 0) return null;
  const [cx0, cy0] = l.at ?? [700, 380];
  const r = l.r ?? 150;
  const cx = cx0 + (1 - p) * 900;
  const cy = cy0 - (1 - p) * 520;
  const hx = Math.cos(-Math.PI / 4), hy = Math.sin(-Math.PI / 4);
  const clip = `${id}lens`;
  const cells = Array.from({ length: 22 }, (_, i) => [((i * 37) % 200) - 100, ((i * 61) % 180) - 90, 6 + (i % 4) * 3] as const);
  return (
    <g>
      {/* shadow on the paper, then the handle, the glass and its rim */}
      <ellipse cx={cx + 26} cy={cy + 40} rx={r} ry={r * 0.92} fill={h(0.3)} opacity={0.5 * p} />
      <g transform={`translate(${cx + hx * (r + 8)} ${cy + hy * (r + 8)}) rotate(-45)`}>
        <rect x={0} y={-17} width={270} height={34} rx={14} fill={P.laidPaper} />
        <rect x={0} y={-17} width={270} height={34} rx={14} fill={h(0.45, "l")} stroke={P.engraverInk} strokeWidth={2.6} />
        <rect x={0} y={-12} width={26} height={24} fill={h(0.75)} stroke={P.engraverInk} strokeWidth={1.6} />
      </g>
      <clipPath id={clip}>
        <circle cx={cx} cy={cy} r={r - 6} />
      </clipPath>
      <circle cx={cx} cy={cy} r={r} fill={P.laidPaper} />
      <g clipPath={`url(#${clip})`}>
        <g transform={`translate(${cx} ${cy})`}>
          <path d={BIG} fill={P.amber} opacity={0.85} />
          <path d={BIG} fill={h(0.6)} />
          {cells.map(([x, y, rr], i) => (
            <ellipse key={i} cx={x} cy={y} rx={rr} ry={rr * 0.7} fill="none" stroke={P.sepia} strokeWidth={1.4} opacity={0.8} />
          ))}
          <path d={BIG} fill="none" stroke={P.engraverInk} strokeWidth={3} />
        </g>
        <path d={`M ${cx - r * 0.7} ${cy - r * 0.2} A ${r * 0.8} ${r * 0.8} 0 0 1 ${cx - r * 0.1} ${cy - r * 0.78}`} fill="none" stroke="#FFFFFF" strokeOpacity={0.8} strokeWidth={8} strokeLinecap="round" />
      </g>
      <circle cx={cx} cy={cy} r={r} fill="none" stroke={P.engraverInk} strokeWidth={10} />
      <circle cx={cx} cy={cy} r={r - 9} fill="none" stroke={P.engraverInk} strokeWidth={1.4} />
      <circle cx={cx} cy={cy} r={r + 7} fill="none" stroke={P.engraverInk} strokeWidth={1.2} />
    </g>
  );
};

const Slots: React.FC<{ s: NonNullable<SpeckOptions["slots"]> }> = ({ s }) => {
  const { time } = usePlate();
  const p = ramp(time, s.riseSec + 0.35, 0.9);
  if (p <= 0) return null;
  const breathe = s.breatheSec === undefined ? 0 : Math.sin(Math.PI * ramp(time, s.breatheSec, 0.9, inOut));
  const y = 480;
  const hh = 120;
  const lw = { x: 3230, w: 230 };
  const empty = { x: 3500, w: 230 };
  const sc = 1 + 0.05 * breathe;
  return (
    <g opacity={p} transform={`translate(0 ${(1 - p) * 70})`}>
      {/* the gene's track: a double rule the slots sit on */}
      <line x1={3190} y1={y + hh / 2 - 8} x2={3760} y2={y + hh / 2 - 8} stroke={P.engraverInk} strokeWidth={2} />
      <line x1={3190} y1={y + hh / 2 + 8} x2={3760} y2={y + hh / 2 + 8} stroke={P.engraverInk} strokeWidth={2} />
      <rect x={lw.x} y={y} width={lw.w} height={hh} fill={P.laidPaper} />
      <Wash part="slotLW" color="vermilion" o={0.92} origin={[lw.x + lw.w / 2, y + hh / 2]} reach={160}>
        <rect x={lw.x} y={y} width={lw.w} height={hh} rx={6} />
      </Wash>
      <rect x={lw.x} y={y} width={lw.w} height={hh} rx={6} fill="none" stroke={P.engraverInk} strokeWidth={3} />
      <rect x={lw.x + 9} y={y + 9} width={lw.w - 18} height={hh - 18} rx={3} fill="none" stroke={P.engraverInk} strokeWidth={1} />
      <Engraved x={lw.x + lw.w / 2} y={y + hh / 2 + 24} size={66} anchor="middle" spacing="0.08em" weight={600}>
        {s.label ?? "LW"}
      </Engraved>
      <g transform={`translate(${empty.x + empty.w / 2} ${y + hh / 2}) scale(${sc}) translate(${-(empty.x + empty.w / 2)} ${-(y + hh / 2)})`}>
        <rect x={empty.x} y={y} width={empty.w} height={hh} rx={6} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={3} strokeDasharray="16 11" />
      </g>
    </g>
  );
};

const Dates: React.FC<{ d: NonNullable<SpeckOptions["dates"]> }> = ({ d }) => {
  const { time } = usePlate();
  const from = d.from ?? 1844;
  const to = d.to ?? 1995;
  const a = ramp(time, d.atSec, 0.8);
  if (a <= 0) return null;
  const c0 = d.countSec ?? d.atSec + 0.5;
  const k = interpolate(time, [c0, d.lockSec], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  const n = Math.round((to - from) * k);
  const lock = ramp(time, d.lockSec, 0.5);
  const x0 = 720;
  const x1 = 1690;
  const ry = 925;
  const xr = x0 + (x1 - x0) * k;
  return (
    <g>
      <g opacity={a}>
        <Engraved x={560} y={950} size={76} anchor="middle" spacing="0.06em" weight={600}>
          {from}
        </Engraved>
        <Engraved x={1850} y={950} size={76} anchor="middle" spacing="0.06em" weight={600}>
          {to}
        </Engraved>
      </g>
      {k > 0 ? (
        <>
          <line x1={x0} y1={ry} x2={xr} y2={ry} stroke={P.engraverInk} strokeWidth={2.4} />
          <line x1={x0} y1={ry - 14} x2={x0} y2={ry + 14} stroke={P.engraverInk} strokeWidth={2.4} />
          <path d={`M ${xr - 16} ${ry - 9} L ${xr} ${ry} L ${xr - 16} ${ry + 9}`} fill="none" stroke={P.engraverInk} strokeWidth={2.4} />
          <Engraved x={1205} y={887} size={78} anchor="middle" spacing="0.08em" weight={600}>
            {`${n} YEARS`}
          </Engraved>
        </>
      ) : null}
      {lock > 0 ? (
        <g opacity={lock}>
          <rect x={1205 - 290 - 12 * (1 - lock)} y={800 - 6 * (1 - lock)} width={580 + 24 * (1 - lock)} height={116 + 12 * (1 - lock)} rx={14} fill="none" stroke={P.engraverInk} strokeWidth={2.6} />
          <rect x={1205 - 279} y={810} width={558} height={96} rx={9} fill="none" stroke={P.engraverInk} strokeWidth={1} />
        </g>
      ) : null}
    </g>
  );
};

/** the card on flap 1's underside, in the science theme (Forest): a ruled citation and one typed line */
export const SpeckCardView: React.FC<{ c: SpeckCard; time: number; w: number; h: number }> = ({ c, time, w, h }) => {
  const f = THEMES["LOK-037"];
  const q = c.quote ?? "";
  const typed = c.typeSec === undefined ? q.length : Math.floor(q.length * ramp(time, c.typeSec, Math.max(0.6, q.length * 0.035), (x) => x));
  const under = c.underlineSec === undefined ? 0 : ramp(time, c.underlineSec, 0.5);
  const glow = c.glowSec === undefined ? 0 : ramp(time, c.glowSec, 0.6);
  // split the quote into plain / covered / underlined runs
  const marks: { a: number; b: number; kind: "cover" | "under" }[] = [];
  if (c.cover && q.includes(c.cover)) marks.push({ a: q.indexOf(c.cover), b: q.indexOf(c.cover) + c.cover.length, kind: "cover" });
  if (c.underline) {
    const m = new RegExp(`\\b${c.underline.replace(/[.*+?^${}()|[\]\\]/g, "\\$&")}\\b`).exec(q);
    if (m) marks.push({ a: m.index, b: m.index + c.underline.length, kind: "under" });
  }
  marks.sort((x, y) => x.a - y.a);
  const runs: { text: string; kind?: "cover" | "under"; start: number }[] = [];
  let pos = 0;
  for (const m of marks) {
    if (m.a < pos) continue;
    if (m.a > pos) runs.push({ text: q.slice(pos, m.a), start: pos });
    runs.push({ text: q.slice(m.a, m.b), kind: m.kind, start: m.a });
    pos = m.b;
  }
  if (pos < q.length) runs.push({ text: q.slice(pos), start: pos });
  const shown = (r: { text: string; start: number }) => r.text.slice(0, Math.max(0, Math.min(r.text.length, typed - r.start)));
  return (
    <div style={{ position: "absolute", inset: 0, background: f.colors.canvas, padding: "38px 34px", boxSizing: "border-box", display: "flex", flexDirection: "column", width: w, height: h }}>
      <div style={{ position: "absolute", inset: 12, border: `1.5px solid ${f.colors.hairline}` }} />
      <div style={{ fontFamily: f.fonts.mono, fontSize: 17, letterSpacing: "0.04em", color: f.colors.secondary, lineHeight: 1.35, whiteSpace: "nowrap" }}>{c.cite}</div>
      <div style={{ height: 2, background: f.colors.secondary, opacity: 0.7, margin: "16px 0 30px" }} />
      <div style={{ fontFamily: f.fonts.mono, fontSize: 31, lineHeight: 1.5, color: f.colors.ink }}>
        {q ? "“" : null}
        {runs.map((r, i) => {
          const t = shown(r);
          if (r.kind === "cover")
            return (
              <span key={i} style={{ position: "relative", display: "inline-block" }}>
                <span>{r.text}</span>
                {/* the paper slip over the covered words: visible, so the withholding is honest */}
                <span style={{ position: "absolute", left: -6, right: -6, top: 2, bottom: 0, background: P.laidPaper, transform: "rotate(-2deg)", boxShadow: `2px 4px 6px ${P.engraverInk}88`, display: "flex", alignItems: "center", justifyContent: "center", fontFamily: f.fonts.mono, fontSize: 18, letterSpacing: "0.14em", color: P.engraverInk, opacity: typed > r.start ? 1 : 0 }}>
                  {c.slip ?? "LATER"}
                </span>
              </span>
            );
          if (r.kind === "under")
            return (
              <span key={i} style={{ position: "relative", display: "inline-block", color: glow > 0 ? P.vermilion : undefined, textShadow: glow > 0 ? `0 0 ${18 * glow}px ${P.vermilion}` : undefined, fontWeight: glow > 0.5 ? 700 : undefined }}>
                {t}
                <span style={{ position: "absolute", left: -2, right: -2, bottom: 2, height: 5, background: f.colors.accent, transformOrigin: "left center", transform: `scaleX(${under})`, borderRadius: 2 }} />
              </span>
            );
          return <span key={i}>{t}</span>;
        })}
        {q && typed >= q.length ? "”" : null}
      </div>
      {/* a faint printed strand at the foot of the card, in the card's own ink */}
      <svg width={w - 68} height={150} viewBox={`0 0 ${w - 68} 150`} style={{ position: "absolute", left: 34, bottom: 30, opacity: 0.22 }}>
        {[0, 1].map((k) => (
          <path key={k} d={Array.from({ length: 61 }, (_, i) => { const x = (i / 60) * (w - 68); const y = 75 + (k ? -1 : 1) * 46 * Math.sin((i / 60) * Math.PI * 4); return `${i ? "L" : "M"} ${x.toFixed(1)} ${y.toFixed(1)}`; }).join(" ")} fill="none" stroke={f.colors.ink} strokeWidth={3} />
        ))}
        {Array.from({ length: 24 }, (_, i) => { const x = ((i + 0.5) / 24) * (w - 68); const a = 46 * Math.sin(((i + 0.5) / 24) * Math.PI * 4); return <line key={i} x1={x} y1={75 - a} x2={x} y2={75 + a} stroke={f.colors.ink} strokeWidth={1.5} />; })}
      </svg>
      {c.gloss ? (
        <div style={{ marginTop: 34, fontFamily: f.fonts.mono, fontSize: 19, letterSpacing: "0.06em", lineHeight: 1.4, color: f.colors.accent, opacity: c.underlineSec === undefined ? 1 : ramp(time, c.underlineSec + 0.3, 0.6) }}>{c.gloss}</div>
      ) : null}
    </div>
  );
};

/** flap 1: the top copy of the print run, on a left hinge; its underside is the card (or children) */
export const speckFlap = (o: SpeckOptions, time: number, back: React.ReactNode): FlapRender | null => {
  if (o.flapSec === undefined || o.copiesSec === undefined) return null;
  return {
    at: [PILE.x, PILE.y, PILE.w, PILE.h],
    hinge: "left",
    openSec: o.flapSec,
    closeSec: o.flapCloseSec,
    angle: 170,
    front: <TopCopy o={o} />,
    clipFront: false,
    back,
    dx: speckShift(o, time),
  };
};
