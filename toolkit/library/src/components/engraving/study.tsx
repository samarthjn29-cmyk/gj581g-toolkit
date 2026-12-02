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
  };
  night?: boolean; // the study at night: an indigo glaze over the plate
  lightBand?: { fromSec: number; toSec: number }; // one band of window light crosses left to right (night)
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
const TOPPLED = (() => {
  const n = BOOKS.length;
  const ang = new Array<number>(n).fill(0);
  ang[n - 1] = 90;
  for (let i = n - 2; i >= 0; i--) {
    const next = bookPoly(BOOK_XR[i + 1], BOOKS[i + 1].w, BOOKS[i + 1].h, ang[i + 1]);
    let a = 0;
    while (a < 89 && !overlap(bookPoly(BOOK_XR[i], BOOKS[i].w, BOOKS[i].h, a + 0.5), next)) a += 0.5;
    ang[i] = a;
  }
  return ang;
})();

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
  const frag = o.fragments === true ? 1 : o.fragments ? ramp(time, o.fragments.atSec, 0.8) : 0;
  const bookEl = (bk: (typeof books)[number]) => {
    const label = b.labels?.[bk.i] ?? b.label;
    const lp = b.labelSec === undefined ? lines : ramp(time, b.labelSec + bk.i * 0.18, 0.5);
    const top = SHELF_Y - bk.h;
    // each falls as the one before reaches it; the fall speeds up (no bounce)
    const fall = b.toppleSec === undefined ? 0 : ramp(time, b.toppleSec + bk.i * 0.13, 0.6, Easing.in(Easing.quad));
    const ang = TOPPLED[bk.i] * fall;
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
                return (
                  <text x={0} y={0} transform={`translate(${lx - 6} ${ly0 + 11}) rotate(90)`} fontFamily={serif} fontWeight={600} fontSize={natural > avail ? Math.max(14, size * Math.sqrt(avail / natural)) : size} letterSpacing="0.04em" textLength={natural > avail ? avail : undefined} lengthAdjust="spacingAndGlyphs" fill={P.engraverInk}>
                    {label}
                  </text>
                );
              })()}
            </g>
          </g>
        ) : null}
        {strike > 0 ? (
          <path d={`M ${lx - 3} ${ly0 - 10} C ${lx + 6} ${ly0 + 80}, ${lx - 7} ${(ly0 + ly1) / 2}, ${lx + 2} ${ly1 + 10}`} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - strike} fill="none" stroke={P.vermilion} strokeWidth={7} strokeLinecap="round" opacity={0.92} />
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

/** the study at night: an indigo glaze, cut by one band of window light that crosses left to right (drawn above all) */
export const NightGlaze: React.FC<{ o: StudyOptions; id: string; worldW: number; worldH: number }> = ({ o, id, worldW, worldH }) => {
  const { time } = usePlate();
  if (!o.night) return null;
  const band = o.lightBand ? ramp(time, o.lightBand.fromSec, Math.max(0.5, o.lightBand.toSec - o.lightBand.fromSec), (x) => x) : -1;
  const bx = -700 + band * (worldW + 900);
  return (
    <svg width={worldW} height={worldH} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "multiply" }}>
      <defs>
        <filter id={`${id}bandblur`} x="-20%" y="-20%" width="140%" height="140%">
          <feGaussianBlur stdDeviation={22} />
        </filter>
        <mask id={`${id}band`} maskUnits="userSpaceOnUse" x={0} y={0} width={worldW} height={worldH}>
          <rect width={worldW} height={worldH} fill="#FFFFFF" />
          {band >= 0 ? <path d={`M ${bx} -60 h 300 l 340 ${worldH + 120} h -300 Z`} fill="#000000" opacity={0.92} filter={`url(#${id}bandblur)`} /> : null}
        </mask>
      </defs>
      <rect width={worldW} height={worldH} fill={P.nightGlaze} opacity={0.84} mask={`url(#${id}band)`} />
    </svg>
  );
};

/** the watch-glass on a table (VIS-078 `glass`) */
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
      <ellipse cx={960} cy={560} rx={380} ry={160} fill="none" stroke={P.engraverInk} strokeWidth={4} />
      <path d="M 580 560 Q 960 760 1340 560" fill="none" stroke={P.engraverInk} strokeWidth={3} />
      <path d="M 660 520 A 330 120 0 0 1 900 430" fill="none" stroke={P.engraverInk} strokeWidth={2} strokeDasharray="10 8" />
    </>
  );
};
