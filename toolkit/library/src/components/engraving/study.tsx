import React from "react";
import { Easing } from "remotion";
import { P, Wash, PlateContext, ramp, useHatch, usePlate, type WashMap } from "./core";
import { EyeArt, FragmentsCard } from "./eye";

// The surgeon's study wall (VIS-078 `study`, reworked for VIS-081, 2 Dec 2026: no jar anywhere, NEW-3). A window of
// Prussian sky, the framed eye plate (its vitreous keeps E's blue until it drains on cue), a shelf of labelled books
// that can topple, a small drawn card of dried fragments on the shelf, and a night state with one band of window light.
// Shots I, K, M, O, R, V. Parts (washes): wall, sky, window, frame, shelf, book0..book6, fragments, framedVitreous (+ the
// framed eye's other parts, framedCoats etc.).

export type StudyOptions = {
  books?: {
    label?: string; // the same label on every spine (e.g. YOUNG: NO "RED" FIBRES)
    labels?: string[]; // or one per book
    labelSec?: number; // labels appear left to right from here (0.18 s apart); default: with the build
    strikeSec?: number; // a red-ink strike along one label
    strikeBook?: number; // which (default the last)
    toppleSec?: number; // the books topple left to right
    // WCL-E02 act 1 Gate 2 (Director/Designer): only one book (strikeBook, default the last) carries the full label; the
    // others are period-plain (gilt bands, volume numerals I-VI), and small slips with the same words pop in at their tops
    front?: boolean;
    slipSec?: number;
    slipBlank?: boolean; // Designer Gate 2 v2 M5: the slips are plain paper strips (hatched edge, no text); only the front book is lettered
  };
  // an inkpot, a quill and a candlestick on the shelf's free right end (the reading room where the guess was repeated);
  // with props the last book falls against the inkpot instead of lying flat
  props?: boolean | "inkpot";
  night?: boolean; // the study at night: an indigo glaze over the plate
  nightTone?: { color: string; opacity: number }; // Designer Gate 2 v2 M6: the night veil's colour (default the indigo glaze, 0.84)
  // one band of window light crosses left to right (night); x0/x1/top (plate px, optional): the band runs only from x0 to x1
  // and starts at `top`, so it rises from a source inside the frame (Designer Gate 2 v2 M6: no glare off the corner)
  lightBand?: { fromSec: number; toSec: number; x0?: number; x1?: number; top?: number };
  fragments?: boolean | { atSec: number }; // the fragments card on the shelf
};

export const STUDY_VIEWS = {
  wide: { ox: 0, oy: 0, s: 1 },
  shelf: { ox: 761, oy: 21, s: 1.75 },
} as const;

const BOOKS = [
  { w: 70, h: 300, c: "vermilion" },
  { w: 84, h: 272, c: "prussian" },
  { w: 64, h: 312, c: "sapGreen" },
  { w: 90, h: 286, c: "ochre" },
  { w: 74, h: 266, c: "rose" },
  { w: 68, h: 304, c: "prussianDeep" },
  { w: 82, h: 280, c: "amber" },
] as const;
const SHELF_Y = 460;
const BOOK_X0 = 905;
const GAP = 6;

// where the books come to rest when they topple (dominoes, left to right): the last lies flat on the shelf, each other
// one leans until it touches the next (found by sweeping its angle until the two rectangles meet)
type V2 = [number, number];
const bookPoly = (xr: number, w: number, h: number, deg: number): V2[] => {
  const a = (deg * Math.PI) / 180;
  const rot = ([x, y]: V2): V2 => [xr + x * Math.cos(a) - y * Math.sin(a), SHELF_Y + x * Math.sin(a) + y * Math.cos(a)];
  return [rot([-w, 0]), rot([0, 0]), rot([0, -h]), rot([-w, -h])];
};
const overlap = (A: V2[], B: V2[]) => {
  for (const poly of [A, B]) {
    for (let i = 0; i < 4; i++) {
      const [x1, y1] = poly[i];
      const [x2, y2] = poly[(i + 1) % 4];
      const n: V2 = [y2 - y1, x1 - x2];
      const pa = A.map(([x, y]) => x * n[0] + y * n[1]);
      const pb = B.map(([x, y]) => x * n[0] + y * n[1]);
      if (Math.max(...pa) < Math.min(...pb) + 0.5 || Math.max(...pb) < Math.min(...pa) + 0.5) return false;
    }
  }
  return true;
};
const BOOK_XR = (() => {
  let x = BOOK_X0;
  return BOOKS.map((b) => {
    x += b.w;
    const r = x;
    x += GAP;
    return r;
  });
})();
const toppledFor = (last: number) => {
  const n = BOOKS.length;
  const ang = new Array<number>(n).fill(0);
  ang[n - 1] = last;
  for (let i = n - 2; i >= 0; i--) {
    const next = bookPoly(BOOK_XR[i + 1], BOOKS[i + 1].w, BOOKS[i + 1].h, ang[i + 1]);
    let a = 0;
    while (a < 89 && !overlap(bookPoly(BOOK_XR[i], BOOKS[i].w, BOOKS[i].h, a + 0.5), next)) a += 0.5;
    ang[i] = a;
  }
  return ang;
};
const TOPPLED = toppledFor(90);
const TOPPLED_ON_INKPOT = toppledFor(43); // the last book's face rests on the inkpot's top corner [1515, 415]
const ROMAN = ["I", "II", "III", "IV", "V", "VI", "VII"];

export const StudyArt: React.FC<{ o: StudyOptions }> = ({ o }) => {
  const h = useHatch();
  const ctx = usePlate();
  const { time, lines, serif } = ctx;
  const b = o.books ?? {};
  // the framed eye keeps E's blue vitreous by default
  const framedWashes: WashMap = { framedVitreous: { color: "prussian", opacity: 0.8 }, ...ctx.washes };
  if (ctx.washes?.framedVitreous) framedWashes.framedVitreous = { color: "prussian", opacity: 0.8, ...ctx.washes.framedVitreous };
  const books = BOOKS.map((bk, i) => ({ ...bk, x: BOOK_XR[i] - bk.w, i }));
  const strikeI = b.strikeBook ?? books.length - 1;
  const TOP = o.props ? TOPPLED_ON_INKPOT : TOPPLED;
  let plainN = 0;
  const frag = o.fragments === true ? 1 : o.fragments ? ramp(time, o.fragments.atSec, 0.8) : 0;
  const bookEl = (bk: (typeof books)[number]) => {
    const full = !b.front || bk.i === strikeI;
    const label = full ? b.labels?.[bk.i] ?? b.label : undefined;
    const numeral = !full ? ROMAN[plainN++] : undefined;
    const lp = b.labelSec === undefined ? lines : ramp(time, b.labelSec + bk.i * 0.18, 0.5);
    const top = SHELF_Y - bk.h;
    // each falls as the one before reaches it; the fall speeds up (no bounce)
    const fall = b.toppleSec === undefined ? 0 : ramp(time, b.toppleSec + bk.i * 0.13, 0.6, Easing.in(Easing.quad));
    const ang = TOP[bk.i] * fall;
    const slip = b.front && !full && b.slipSec !== undefined ? ramp(time, b.slipSec + bk.i * 0.15, 0.35) : 0;
    const lx = bk.x + bk.w / 2;
    const ly0 = top + 36;
    const ly1 = SHELF_Y - 36;
    const strike = label && b.strikeSec !== undefined && bk.i === strikeI ? ramp(time, b.strikeSec, 0.45) : 0;
    return (
      <g key={bk.i} transform={`rotate(${ang} ${bk.x + bk.w} ${SHELF_Y})`}>
        <rect x={bk.x} y={top} width={bk.w} height={bk.h} rx={4} fill={P.laidPaper} />
        <Wash part={`book${bk.i}`} color={bk.c} o={0.88} origin={[lx, top + bk.h / 2]} reach={bk.h * 0.7}>
          <rect x={bk.x} y={top} width={bk.w} height={bk.h} rx={4} />
        </Wash>
        <rect x={bk.x + bk.w * 0.62} y={top} width={bk.w * 0.38} height={bk.h} fill={h(0.45, "v")} opacity={0.9} />
        <rect x={bk.x} y={top} width={bk.w * 0.12} height={bk.h} fill={h(0.3, "v")} />
        {[18, 28, bk.h - 28, bk.h - 18].map((dy, k) => (
          <line key={k} x1={bk.x} y1={top + dy} x2={bk.x + bk.w} y2={top + dy} stroke={P.engraverInk} strokeWidth={k % 3 === 0 ? 2.2 : 1} />
        ))}
        <rect x={bk.x} y={top} width={bk.w} height={bk.h} rx={4} fill="none" stroke={P.engraverInk} strokeWidth={2.4} />
        {label && lp > 0 ? (
          <g opacity={lp}>
            <rect x={lx - 17} y={ly0} width={34} height={(ly1 - ly0) * lp} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.2} />
            <clipPath id={`${ctx.id}lb${bk.i}`}>
              <rect x={lx - 20} y={ly0} width={40} height={(ly1 - ly0) * lp} />
            </clipPath>
            <g clipPath={`url(#${ctx.id}lb${bk.i})`}>
              {(() => {
                // fit the label to its slip: squeeze the spacing (and a little the glyphs) when it would run long
                const avail = ly1 - ly0 - 22;
                const size = 18;
                const natural = label.length * size * 0.66;
                // blank slips (Designer v2 M5): the one lettered spine keeps its spaces: shrink the type, never squeeze the glyphs
                const fs = b.slipBlank ? Math.min(size, avail / (label.length * 0.6)) : natural > avail ? Math.max(14, size * Math.sqrt(avail / natural)) : size;
                return (
                  <text x={0} y={0} transform={`translate(${lx - 6} ${ly0 + 11}) rotate(90)`} fontFamily={serif} fontWeight={600} fontSize={fs} letterSpacing={b.slipBlank ? undefined : "0.04em"} textLength={!b.slipBlank && natural > avail ? avail : undefined} lengthAdjust="spacingAndGlyphs" fill={P.engraverInk}>
                    {label}
                  </text>
                );
              })()}
            </g>
          </g>
        ) : null}
        {strike > 0 ? (
          <path d={`M ${lx - 3} ${ly0 - 10} C ${lx + 6} ${ly0 + 80}, ${lx - 7} ${(ly0 + ly1) / 2}, ${lx + 2} ${ly1 + 10}`} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - strike} fill="none" stroke={P.vermilion} strokeWidth={6} strokeLinecap="round" opacity={0.95} />
        ) : null}
        {numeral ? (
          <g>
            {/* period-plain spine: two gilt bands and a volume numeral */}
            {[top + 60, top + 72, SHELF_Y - 72, SHELF_Y - 60].map((y, k) => (
              <line key={k} x1={bk.x + 6} y1={y} x2={bk.x + bk.w - 6} y2={y} stroke={P.amber} strokeWidth={k % 2 ? 1.4 : 3} opacity={0.95} />
            ))}
            <text x={lx} y={top + bk.h / 2 + 12} textAnchor="middle" fontFamily={serif} fontWeight={600} fontSize={30} fill={P.amber} stroke={P.engraverInk} strokeWidth={0.6}>
              {numeral}
            </text>
          </g>
        ) : null}
        {slip > 0 && b.label ? (
          <g opacity={slip} transform={`translate(0 ${(1 - slip) * 30})`}>
            <rect x={lx - 13} y={top - 68} width={26} height={84} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.2} />
            {b.slipBlank ? <rect x={lx + 5} y={top - 66} width={7} height={80} fill={h(0.45, "v")} /> : null}
            {b.slipBlank ? null : <text x={0} y={0} transform={`translate(${lx - 5} ${top - 63}) rotate(90)`} fontFamily={serif} fontWeight={600} fontSize={11} textLength={74} lengthAdjust="spacingAndGlyphs" fill={P.engraverInk}>
              {b.label}
            </text>}
          </g>
        ) : null}
      </g>
    );
  };
  return (
    <>
      {/* the wall: a parchment wash and vertical panel hatching; a dado rail */}
      <Wash part="wall" color="parchmentWash" o={0.55} origin={[960, 540]} reach={1100}>
        <rect x={120} y={98} width={1680} height={884} />
      </Wash>
      <rect x={120} y={98} width={1680} height={884} fill={h(0.15, "v")} opacity={0.38} />
      <line x1={120} y1={650} x2={1800} y2={650} stroke={P.engraverInk} strokeWidth={4} />
      <line x1={120} y1={662} x2={1800} y2={662} stroke={P.engraverInk} strokeWidth={1.4} />
      <Wash part="wainscot" color="ochre" o={0.26} origin={[960, 820]} reach={900}>
        <rect x={120} y={650} width={1680} height={332} />
      </Wash>
      {[300, 700, 1100, 1500].map((px) => (
        <g key={px}>
          <rect x={px - 150} y={700} width={300} height={240} fill="none" stroke={P.engraverInk} strokeWidth={2} />
          <rect x={px - 136} y={714} width={272} height={212} fill="none" stroke={P.engraverInk} strokeWidth={0.9} />
          <path d={`M ${px - 150} 700 L ${px - 136} 714 L ${px - 136} 926 L ${px - 150} 940 Z`} fill={h(0.45)} />
          <path d={`M ${px - 150} 700 L ${px + 150} 700 L ${px + 136} 714 L ${px - 136} 714 Z`} fill={h(0.3)} />
        </g>
      ))}
      {/* the window: Prussian sky, sash bars, a deep reveal */}
      <Wash part="sky" color={o.night ? "prussianDeep" : "prussian"} o={o.night ? 0.95 : 0.85} origin={[320, 370]} reach={300}>
        <rect x={180} y={170} width={280} height={400} />
      </Wash>
      {/* the sky ruled as engravers ruled it: close horizontal lines, closer toward the top */}
      {Array.from({ length: 26 }, (_, k) => {
        const y = 176 + k * k * 0.58;
        return y < 566 ? <line key={k} x1={182} y1={y} x2={458} y2={y} stroke={P.engraverInk} strokeWidth={1.1} opacity={0.55} /> : null;
      })}
      <Wash part="window" color="ochre" o={0.7} origin={[320, 370]} reach={320}>
        <path fillRule="evenodd" d="M 160 150 h 320 v 440 h -320 Z M 180 170 v 400 h 280 v -400 Z" />
      </Wash>
      <path fillRule="evenodd" d="M 160 150 h 320 v 440 h -320 Z M 180 170 v 400 h 280 v -400 Z" fill={h(0.45, "v")} stroke={P.engraverInk} strokeWidth={4} />
      <line x1={320} y1={170} x2={320} y2={570} stroke={P.engraverInk} strokeWidth={7} />
      <line x1={180} y1={370} x2={460} y2={370} stroke={P.engraverInk} strokeWidth={7} />
      <rect x={146} y={590} width={348} height={22} fill={h(0.6)} stroke={P.engraverInk} strokeWidth={2.4} />
      {/* the framed eye plate: moulding, mat, and the eye in small (its vitreous keeps the act's blue until it drains) */}
      <Wash part="frame" color="ochre" o={0.75} origin={[700, 300]} reach={260}>
        <path fillRule="evenodd" d="M 540 160 h 320 v 280 h -320 Z M 566 186 v 228 h 268 v -228 Z" />
      </Wash>
      <path fillRule="evenodd" d="M 540 160 h 320 v 280 h -320 Z M 566 186 v 228 h 268 v -228 Z" fill={h(0.6, "l")} stroke={P.engraverInk} strokeWidth={4} />
      <rect x={566} y={186} width={268} height={228} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.6} />
      <rect x={577} y={197} width={246} height={206} fill="none" stroke={P.engraverInk} strokeWidth={0.8} />
      <PlateContext.Provider value={{ ...ctx, washes: framedWashes }}>
        <g transform={`translate(${704 - 1090 * 0.235} ${300 - 545 * 0.235}) scale(0.235)`}>
          <EyeArt prefix="framed" labels={false} />
        </g>
      </PlateContext.Provider>
      <line x1={700} y1={122} x2={580} y2={162} stroke={P.engraverInk} strokeWidth={1.4} />
      <line x1={700} y1={122} x2={820} y2={162} stroke={P.engraverInk} strokeWidth={1.4} />
      <circle cx={700} cy={120} r={6} fill={P.engraverInk} />
      {/* the shelf, its brackets, the books, the fragments card */}
      <Wash part="shelf" color="ochre" o={0.75} origin={[1310, 470]} reach={460}>
        <rect x={880} y={SHELF_Y} width={860} height={26} />
      </Wash>
      <rect x={880} y={SHELF_Y} width={860} height={26} fill={h(0.45, "x")} stroke={P.engraverInk} strokeWidth={2.4} />
      {[930, 1690].map((bx) => (
        <path key={bx} d={`M ${bx - 14} ${SHELF_Y + 26} h 28 v 18 q -6 40 -28 60 Z`} fill={h(0.6)} stroke={P.engraverInk} strokeWidth={2} />
      ))}
      <rect x={880} y={SHELF_Y + 26} width={860} height={30} fill={h(0.3)} opacity={0.5} />
      {o.props ? <ShelfProps full={o.props === true} /> : null}
      {books.map(bookEl)}
      {frag > 0 ? (
        <g opacity={frag} transform={`translate(0 ${(1 - frag) * -20})`}>
          <path d={`M 1600 ${SHELF_Y - 2} l 4 -112 l 114 0 l 0 112 Z`} fill={h(0.3)} opacity={0.5} transform="translate(12 0)" />
          <FragmentsCard x={1596} y={SHELF_Y - 110} w={116} h={108} rot={3} seed={21} />
        </g>
      ) : null}
    </>
  );
};

/** an inkpot, a quill lying on the shelf, a candlestick: engraved, washed in ochre and sepia */
const ShelfProps: React.FC<{ full: boolean }> = ({ full }) => {
  const h = useHatch();
  const y = SHELF_Y;
  return (
    <g>
      {/* inkpot (its top corner holds the falling book) */}
      <Wash part="inkpot" color="sepia" o={0.75} origin={[1540, 440]} reach={60}>
        <path d={`M 1515 ${y} L 1515 ${y - 30} Q 1515 ${y - 45} 1528 ${y - 45} L 1552 ${y - 45} Q 1565 ${y - 45} 1565 ${y - 30} L 1565 ${y} Z`} />
      </Wash>
      <path d={`M 1515 ${y} L 1515 ${y - 30} Q 1515 ${y - 45} 1528 ${y - 45} L 1552 ${y - 45} Q 1565 ${y - 45} 1565 ${y - 30} L 1565 ${y} Z`} fill={h(0.45, "v")} stroke={P.engraverInk} strokeWidth={2.2} />
      <rect x={1532} y={y - 54} width={16} height={10} fill={h(0.75)} stroke={P.engraverInk} strokeWidth={1.6} />
      {full ? (
        <>
          {/* quill lying on the shelf */}
          <path d={`M 1582 ${y - 4} C 1620 ${y - 14} 1660 ${y - 22} 1702 ${y - 20} C 1668 ${y - 10} 1624 ${y - 4} 1582 ${y - 4} Z`} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.6} />
          <path d={`M 1600 ${y - 7} L 1700 ${y - 19}`} stroke={P.engraverInk} strokeWidth={1} />
          {/* candlestick with a short candle */}
          <Wash part="candlestick" color="amber" o={0.8} origin={[1720, 420]} reach={90}>
            <path d={`M 1700 ${y} L 1740 ${y} L 1732 ${y - 10} L 1724 ${y - 12} L 1724 ${y - 70} L 1716 ${y - 70} L 1716 ${y - 12} L 1708 ${y - 10} Z`} />
          </Wash>
          <path d={`M 1700 ${y} L 1740 ${y} L 1732 ${y - 10} L 1724 ${y - 12} L 1724 ${y - 70} L 1716 ${y - 70} L 1716 ${y - 12} L 1708 ${y - 10} Z`} fill={h(0.3, "v")} stroke={P.engraverInk} strokeWidth={2} />
          <rect x={1708} y={y - 76} width={24} height={8} fill={h(0.6)} stroke={P.engraverInk} strokeWidth={1.6} />
          <rect x={1712} y={y - 140} width={16} height={64} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.6} />
          <line x1={1720} y1={y - 140} x2={1720} y2={y - 148} stroke={P.engraverInk} strokeWidth={1.6} />
        </>
      ) : null}
    </g>
  );
};

/** the study at night: an indigo glaze, cut by one band of window light that crosses left to right (drawn above all) */
export const NightGlaze: React.FC<{ o: StudyOptions; id: string; worldW: number; worldH: number }> = ({ o, id, worldW, worldH }) => {
  const { time } = usePlate();
  if (!o.night) return null;
  const band = o.lightBand ? ramp(time, o.lightBand.fromSec, Math.max(0.5, o.lightBand.toSec - o.lightBand.fromSec), (x) => x) : -1;
  const lb = o.lightBand;
  const bx = lb?.x0 !== undefined || lb?.x1 !== undefined ? (lb?.x0 ?? 0) + band * ((lb?.x1 ?? worldW) - (lb?.x0 ?? 0)) - 150 : -700 + band * (worldW + 900);
  const by = lb?.top ?? -60;
  const tone = o.nightTone ?? { color: P.nightGlaze, opacity: 0.84 };
  return (
    <svg width={worldW} height={worldH} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "multiply" }}>
      <defs>
        <filter id={`${id}bandblur`} x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation={22} />
        </filter>
        <mask id={`${id}band`} maskUnits="userSpaceOnUse" x={0} y={0} width={worldW} height={worldH}>
          <rect width={worldW} height={worldH} fill="#FFFFFF" />
          {band >= 0 ? <path d={`M ${bx} ${by} h 300 l ${(340 * (worldH + 60 - by)) / (worldH + 120)} ${worldH + 60 - by} h -300 Z`} fill="#000000" opacity={0.92} filter={`url(#${id}bandblur)`} /> : null}
        </mask>
      </defs>
      <rect width={worldW} height={worldH} fill={tone.color} opacity={tone.opacity} mask={`url(#${id}band)`} />
    </svg>
  );
};

/** the watch-glass on a table (VIS-078 `glass`): rim thickness, a faint glass tint, a curved highlight and a caustic on the cloth */
export const GlassArt: React.FC = () => {
  const h = useHatch();
  return (
    <>
      <Wash part="table" color="ochre" o={0.6} origin={[960, 770]} reach={900}>
        <path d="M 220 640 L 1700 640 L 1800 900 L 120 900 Z" />
      </Wash>
      <Wash part="glass" color="prussianLight" o={0.25} origin={[960, 560]} reach={400}>
        <ellipse cx={960} cy={560} rx={360} ry={150} />
      </Wash>
      <path d="M 220 640 L 1700 640 L 1800 900 L 120 900 Z" fill={h(0.3)} />
      <ellipse cx={1000} cy={700} rx={380} ry={80} fill={h(0.75)} opacity={0.8} />
      {/* the caustic: light gathered by the curved glass, bright on the cloth inside the shadow */}
      <ellipse cx={990} cy={696} rx={170} ry={32} fill={P.laidPaper} opacity={0.85} />
      <ellipse cx={990} cy={696} rx={90} ry={16} fill="#FFFFFF" opacity={0.7} />
      <ellipse cx={960} cy={560} rx={380} ry={160} fill="none" stroke={P.engraverInk} strokeWidth={4} />
      <ellipse cx={960} cy={566} rx={368} ry={152} fill="none" stroke={P.engraverInk} strokeWidth={1.6} />
      <path d="M 580 560 Q 960 760 1340 560" fill="none" stroke={P.engraverInk} strokeWidth={3} />
      <path d="M 596 568 Q 960 748 1324 568" fill="none" stroke={P.engraverInk} strokeWidth={1.2} opacity={0.7} />
      <path d="M 660 520 A 330 120 0 0 1 900 430" fill="none" stroke={P.engraverInk} strokeWidth={2} strokeDasharray="10 8" />
      <path d="M 700 500 A 320 120 0 0 1 980 424" fill="none" stroke="#FFFFFF" strokeWidth={9} strokeLinecap="round" opacity={0.85} />
      <path d="M 1180 640 A 300 110 0 0 0 1290 590" fill="none" stroke="#FFFFFF" strokeWidth={5} strokeLinecap="round" opacity={0.7} />
    </>
  );
};
