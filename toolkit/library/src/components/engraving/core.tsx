import React, { createContext, useContext } from "react";
import { Easing, Img, interpolate, OffthreadVideo } from "remotion";
import { PIGMENTS, mixHex } from "../../layers/artPalette";
import { useSourceFile } from "../../registry";
import { SLOW_OUT } from "../../motion";

// Shared pieces of VIS-078 EngravingPlate (VIS-079..081, 2 Dec 2026): the plate context, washes timed by part
// (bleed in, drain), hinged flaps, the engraved roundel and small drawing helpers. All times are seconds on the
// shot's clock (frame / fps); colours come from PIGMENTS, or as hex props for reported (data) colours.

export const P = PIGMENTS;
export type PigmentKey = keyof typeof PIGMENTS;
/** a pigment name, or a hex passed in by the episode for a reported (data) colour */
export type WashColour = PigmentKey | string;
export const colourOf = (c: WashColour): string => (c in PIGMENTS ? PIGMENTS[c as PigmentKey] : c);

/** one part's wash: bleeds in at inSec (else with the build), drains at outSec; color/opacity override the scene's */
export type WashCue = { inSec?: number; outSec?: number; color?: PigmentKey; opacity?: number; off?: boolean };
export type WashMap = Partial<Record<string, WashCue>>;

export const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
export const ramp = (t: number, at: number, dur: number, easing: (x: number) => number = SLOW_OUT) =>
  interpolate(t, [at, at + dur], [0, 1], { ...clamp, easing });
export const inOut = Easing.inOut(Easing.sin);

export type PlateCtx = {
  id: string;
  time: number; // seconds on the shot's clock
  lines: number; // line work drawn in (0..1)
  wash: number; // the build's own wash bloom (0..1), for parts with no cue
  washes?: WashMap;
  inkOnly: boolean; // only the parts named in `washes` take colour
  drainSec?: number; // every wash drains from here
  worldW: number;
  worldH: number;
  serif: string;
  mono: string;
};
export const PlateContext = createContext<PlateCtx | null>(null);
export const usePlate = (): PlateCtx => {
  const c = useContext(PlateContext);
  if (!c) throw new Error("EngravingPlate: a plate part was drawn outside its plate.");
  return c;
};

/** hatch fill (TEX-005): set h = -35 deg (default), v = vertical, l = +25 deg (leaves, metal), x = horizontal */
export const useHatch = () => {
  const { id } = usePlate();
  const LEVELS = [0.15, 0.3, 0.45, 0.6, 0.75, 0.9];
  return (tone: number, set: "h" | "v" | "l" | "x" = "h") => {
    if (tone < 0.08) return "none";
    let best = 0;
    LEVELS.forEach((lv, i) => {
      if (Math.abs(lv - tone) < Math.abs(LEVELS[best] - tone)) best = i;
    });
    return `url(#${id}${set}-${best})`;
  };
};

/** the state of one part's wash now: null when it shows nothing */
export const useWashState = (part: string, base: WashColour, o: number) => {
  const { time, wash, washes, inkOnly, drainSec } = usePlate();
  const cue = washes?.[part];
  if (cue?.off) return null;
  if (inkOnly && !cue) return null;
  const bleed = cue?.inSec !== undefined ? ramp(time, cue.inSec, 1.1) : wash;
  const outAt = cue?.outSec ?? drainSec;
  const drain = outAt !== undefined ? ramp(time, outAt, 1.0, inOut) : 0;
  if (bleed <= 0.001 || drain >= 0.999) return null;
  return { colour: colourOf(cue?.color ?? base), o: cue?.opacity ?? o, bleed, drain };
};

/**
 * A transparent watercolour wash over the line work (multiply, edges blooming a little past the lines). It bleeds
 * in from `origin` as a wet front and drains downward, leaving bare line. `reach` is how far the front must travel.
 */
export const Wash: React.FC<{
  part: string;
  color: WashColour;
  o?: number;
  origin: readonly [number, number];
  reach?: number;
  stroke?: number; // wash the children's strokes at this width instead of filling them
  level?: number; // drive the wash directly (0..1 bleed), bypassing the part's cue
  fine?: boolean; // a tighter bloom, for small or thin shapes
  children: React.ReactNode;
}> = ({ part, color, o = 0.78, origin, reach = 520, stroke, level, fine, children }) => {
  const { id, worldW, worldH } = usePlate();
  const cued = useWashState(part, color, o);
  const s = level === undefined ? cued : level <= 0.001 ? null : { colour: colourOf(color), o, bleed: level, drain: 0 };
  if (!s) return null;
  const masked = s.bleed < 0.999 || s.drain > 0.001;
  const mid = `${id}m-${part}`;
  return (
    <>
      {masked ? (
        <mask id={mid} maskUnits="userSpaceOnUse" x={-worldW} y={-worldH} width={worldW * 3} height={worldH * 3}>
          <g filter={`url(#${id}wet)`}>
            {s.bleed < 0.999 ? (
              <circle cx={origin[0]} cy={origin[1]} r={Math.max(1, reach * 1.15 * s.bleed)} fill="#FFFFFF" />
            ) : (
              <rect x={-worldW} y={-worldH} width={worldW * 3} height={worldH * 3} fill="#FFFFFF" />
            )}
            {s.drain > 0.001 ? (
              <rect x={-worldW} y={-worldH} width={worldW * 3} height={worldH + origin[1] - reach + 2 * reach * s.drain} fill="#000000" />
            ) : null}
          </g>
        </mask>
      ) : null}
      {/* the blend sits on the outermost group: a mask isolates what is inside it, so a multiply inside would paint over the line */}
      <g mask={masked ? `url(#${mid})` : undefined} style={{ mixBlendMode: "multiply" }} opacity={s.o * (1 - 0.3 * s.drain)}>
        <g filter={`url(#${id}${stroke || fine ? "washFine" : "wash"})`} fill={stroke ? "none" : s.colour} stroke={stroke ? s.colour : undefined} strokeWidth={stroke} strokeLinecap="round">
          {children}
        </g>
      </g>
    </>
  );
};

/** the defs every plate svg needs: hatch sets, the wash bloom and the wet front */
export const WashDefs: React.FC<{ id: string }> = ({ id }) => (
  <>
    <filter id={`${id}wash`} x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.02" numOctaves={3} seed={4} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={12} />
      <feGaussianBlur stdDeviation={1.3} />
    </filter>
    <filter id={`${id}washFine`} x="-10%" y="-10%" width="120%" height="120%">
      <feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves={2} seed={4} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={4} />
      <feGaussianBlur stdDeviation={0.9} />
    </filter>
    <filter id={`${id}wet`} x="-20%" y="-20%" width="140%" height="140%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves={3} seed={9} result="n" />
      <feDisplacementMap in="SourceGraphic" in2="n" scale={70} />
      <feGaussianBlur stdDeviation={7} />
    </filter>
  </>
);

// ---------- geometry helpers ----------
export const polar = (cx: number, cy: number, r: number, deg: number): [number, number] => [
  cx + r * Math.cos((deg * Math.PI) / 180),
  cy + r * Math.sin((deg * Math.PI) / 180),
];
const f = (n: number) => n.toFixed(1);
/** an open arc from a0 to a1 degrees, clockwise on screen */
export const arcPath = (cx: number, cy: number, r: number, a0: number, a1: number) => {
  const [x0, y0] = polar(cx, cy, r, a0);
  const [x1, y1] = polar(cx, cy, r, a1);
  return `M ${f(x0)} ${f(y0)} A ${r} ${r} 0 ${a1 - a0 > 180 ? 1 : 0} 1 ${f(x1)} ${f(y1)}`;
};
/** a closed band between radii ro and ri from a0 to a1 degrees (clockwise) */
export const bandPath = (cx: number, cy: number, ro: number, ri: number, a0: number, a1: number) => {
  const large = a1 - a0 > 180 ? 1 : 0;
  const [ax, ay] = polar(cx, cy, ro, a0);
  const [bx, by] = polar(cx, cy, ro, a1);
  const [cx1, cy1] = polar(cx, cy, ri, a1);
  const [dx, dy] = polar(cx, cy, ri, a0);
  return `M ${f(ax)} ${f(ay)} A ${ro} ${ro} 0 ${large} 1 ${f(bx)} ${f(by)} L ${f(cx1)} ${f(cy1)} A ${ri} ${ri} 0 ${large} 0 ${f(dx)} ${f(dy)} Z`;
};
export const poly = (p: readonly (readonly [number, number])[]) => p.map(([x, y], i) => `${i ? "L" : "M"} ${f(x)} ${f(y)}`).join(" ") + " Z";
export function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
/** a smooth closed blob through n jittered points (fragments, the speck) */
export const blobPath = (cx: number, cy: number, r: number, seed: number, n = 9, jag = 0.32) => {
  const R = rng(seed);
  const pts: [number, number][] = [];
  for (let i = 0; i < n; i++) {
    const a = (i / n) * Math.PI * 2 + R() * 0.3;
    const rr = r * (1 - jag / 2 + R() * jag);
    pts.push([cx + rr * Math.cos(a), cy + rr * Math.sin(a) * 0.82]);
  }
  let d = "";
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n], p3 = pts[(i + 2) % n];
    if (i === 0) d += `M ${f(p1[0])} ${f(p1[1])} `;
    const c1 = [p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6];
    const c2 = [p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6];
    d += `C ${f(c1[0])} ${f(c1[1])} ${f(c2[0])} ${f(c2[1])} ${f(p2[0])} ${f(p2[1])} `;
  }
  return d + "Z";
};

/** engraved caps (the plate's lettering) */
export const Engraved: React.FC<{ x: number; y: number; size?: number; anchor?: "start" | "middle" | "end"; opacity?: number; spacing?: string; children: React.ReactNode; weight?: number }> = ({ x, y, size = 30, anchor = "start", opacity = 1, spacing = "0.12em", children, weight = 500 }) => {
  const { serif } = usePlate();
  return (
    <text x={x} y={y} textAnchor={anchor} fontFamily={serif} fontWeight={weight} fontSize={size} letterSpacing={spacing} fill={P.engraverInk} opacity={opacity}>
      {children}
    </text>
  );
};

// ---------- hinged flaps (MOT-016-style hinge: one eased lift, ~1 s, slow-out, no overshoot) ----------
export type Hinge = "left" | "right" | "top" | "bottom";
export type FlapRender = {
  at: readonly [number, number, number, number]; // x, y, w, h in plate px
  hinge: Hinge;
  openSec: number;
  closeSec?: number;
  angle?: number; // how far it opens, degrees (default 166: lies back, still lifted a little off the sheet)
  front: React.ReactNode; // svg content in plate coordinates (drawn clipped to the flap)
  clipFront?: boolean; // default true (a cut in the plate); false for a sheet lying on it
  back?: React.ReactNode; // HTML on the flap's underside (a card)
  under?: React.ReactNode; // HTML seen in the opening once it lifts
  dx?: number; // a later slide of the whole flap (px)
  // Designer Gate 2 v2 M7 (WCL-E02 act 1, 2 Dec 2026): a finished back - laid paper, hatching on the side away from the
  // light, a 2 px ink edge, nothing of the print ghosting through, and a fold shadow along the hinge
  finish?: boolean;
};

export const Flap: React.FC<{ f: FlapRender; time: number; worldW: number; worldH: number }> = ({ f: fl, time, worldW, worldH }) => {
  const [x, y, w, h] = fl.at;
  const open = Math.max(0, ramp(time, fl.openSec, 1.05) - (fl.closeSec !== undefined ? ramp(time, fl.closeSec, 0.8) : 0));
  const ang = (fl.angle ?? 166) * open;
  const axisY = fl.hinge === "left" || fl.hinge === "right";
  const sign = fl.hinge === "left" || fl.hinge === "bottom" ? -1 : 1;
  const rot = axisY ? `rotateY(${sign * ang}deg)` : `rotateX(${sign * ang}deg)`;
  const origin = { left: "0% 50%", right: "100% 50%", top: "50% 0%", bottom: "50% 100%" }[fl.hinge];
  const hx = fl.hinge === "left" ? x : fl.hinge === "right" ? x + w : x + w / 2;
  const hy = fl.hinge === "top" ? y : fl.hinge === "bottom" ? y + h : y + h / 2;
  const lifting = open > 0.001;
  const turn = Math.sin(Math.min(1, open) * Math.PI); // how edge-on it is (for light and shadow)
  const backTint = mixHex(P.laidPaper, P.engraverInk, 0.05);
  const frontArt = (
    <svg width={worldW} height={worldH} viewBox={`0 0 ${worldW} ${worldH}`} style={{ position: "absolute", left: -x, top: -y, overflow: "visible" }}>
      {fl.front}
    </svg>
  );
  return (
    <div style={{ position: "absolute", left: (fl.dx ?? 0), top: 0, width: worldW, height: worldH, perspective: 2600, perspectiveOrigin: `${hx}px ${hy}px`, pointerEvents: "none" }}>
      {lifting && fl.under ? (
        <div style={{ position: "absolute", left: x + 2, top: y + 2, width: w - 4, height: h - 4, overflow: "hidden" }}>
          {fl.under}
          {/* the opening sits a sheet's depth below: a soft inner shade on the hinge side */}
          <div style={{ position: "absolute", inset: 0, boxShadow: `inset 0 0 18px ${P.engraverInk}55` }} />
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          left: x,
          top: y,
          width: w,
          height: h,
          transformOrigin: origin,
          transform: lifting ? rot : undefined,
          transformStyle: "preserve-3d",
        }}
      >
        {/* (a CSS filter on this 3D box would flatten it and hide the underside: the shadow goes on each face) */}
        <div style={{ position: "absolute", inset: 0, overflow: fl.clipFront === false ? "visible" : "hidden", backfaceVisibility: "hidden", boxShadow: lifting && fl.clipFront !== false ? `0 ${8 + 14 * turn}px ${12 + 16 * turn}px ${P.engraverInk}55` : undefined }}>
          {frontArt}
          {lifting ? <div style={{ position: "absolute", inset: 0, background: P.engraverInk, opacity: 0.16 * turn }} /> : null}
        </div>
        {lifting ? (
          <div style={{ position: "absolute", inset: 0, overflow: "hidden", backfaceVisibility: "hidden", transform: axisY ? "rotateY(180deg)" : "rotateX(180deg)", background: backTint, boxShadow: `0 ${6 + 10 * (1 - turn)}px ${14}px ${P.engraverInk}44` }}>
            {/* the print shows through the back of the sheet, mirrored and faint (not on a finished back) */}
            {fl.finish ? null : <div style={{ position: "absolute", inset: 0, opacity: 0.1, transform: axisY ? "scaleX(-1)" : "scaleY(-1)", filter: "blur(0.6px)" }}>{frontArt}</div>}
            {fl.finish ? (
              <>
                <div style={{ position: "absolute", inset: 0, background: P.laidPaper }} />
                {/* hatching on the side away from the light (the light is top-left on the plates) */}
                <div style={{ position: "absolute", inset: 0, background: `repeating-linear-gradient(135deg, ${P.engraverInk}2E 0 1.4px, transparent 1.4px 7px)`, WebkitMaskImage: "linear-gradient(110deg, transparent 35%, #000 85%)", maskImage: "linear-gradient(110deg, transparent 35%, #000 85%)" }} />
                {/* the fold shadow along the hinge (the back is mirrored: the hinge edge is on the same side) */}
                <div style={{ position: "absolute", inset: 0, background: `linear-gradient(${{ top: "180deg", bottom: "0deg", left: "90deg", right: "270deg" }[fl.hinge]}, #2B211E40 0, transparent 18px)` }} />
                <div style={{ position: "absolute", inset: 0, border: `2px solid ${P.engraverInk}` }} />
              </>
            ) : null}
            {fl.back}
            <div style={{ position: "absolute", inset: 0, background: P.engraverInk, opacity: 0.1 * turn }} />
          </div>
        ) : null}
      </div>
    </div>
  );
};

// ---------- the engraved roundel holding a registered picture or clip ----------
export type RoundelSpec = {
  srcId: string; // a registered SRC (11_Sources); a clip or a still
  file?: string; // one of the entry's files (default its first)
  at?: readonly [number, number]; // centre in plate px (each scene has its default)
  r?: number;
  openSec: number;
  closeSec?: number;
  clipStartSec?: number; // where in the clip to start
};

const RoundelMedia: React.FC<{ s: RoundelSpec; fps: number }> = ({ s, fps }) => {
  const src = useSourceFile(s.srcId, s.file);
  const isVideo = /\.(mp4|webm|mov)$/i.test(s.file ?? src);
  const st: React.CSSProperties = { width: "100%", height: "100%", objectFit: "cover" };
  return isVideo ? (
    <OffthreadVideo src={src} muted startFrom={Math.round((s.clipStartSec ?? 0) * fps)} style={st} />
  ) : (
    <Img src={src} style={st} />
  );
};

/** the ring is engraved first (it draws round), then the window opens like an iris on the clip, held with no zoom */
export const Roundel: React.FC<{ s: RoundelSpec; at: readonly [number, number]; r: number; time: number; fps: number }> = ({ s, at, r, time, fps }) => {
  const ring = ramp(time, s.openSec, 0.7);
  const open = ramp(time, s.openSec + 0.35, 0.9) * (s.closeSec !== undefined ? 1 - ramp(time, s.closeSec, 0.7) : 1);
  if (ring <= 0) return null;
  const [cx, cy] = at;
  const C = 2 * Math.PI * (r + 22);
  return (
    <>
      {open > 0.001 ? (
        <div style={{ position: "absolute", left: cx - r, top: cy - r, width: 2 * r, height: 2 * r, borderRadius: "50%", overflow: "hidden", clipPath: `circle(${(open * 100 * 0.72).toFixed(2)}% at 50% 50%)`, background: P.engraverInk }}>
          <RoundelMedia s={s} fps={fps} />
          <div style={{ position: "absolute", inset: 0, borderRadius: "50%", boxShadow: `inset 0 0 ${r * 0.18}px ${P.engraverInk}AA` }} />
        </div>
      ) : null}
      <svg width={2 * r + 120} height={2 * r + 120} style={{ position: "absolute", left: cx - r - 60, top: cy - r - 60, overflow: "visible" }}>
        <g transform={`translate(${r + 60} ${r + 60})`} fill="none" stroke={P.engraverInk}>
          {/* the engraved frame: a hatched band between two rules, a bead row, a fine inner rule */}
          <circle r={r + 22} strokeWidth={3.2} strokeDasharray={C} strokeDashoffset={C * (1 - ring)} transform="rotate(-90)" />
          <circle r={r + 8} strokeWidth={1.4} strokeDasharray={C} strokeDashoffset={C * (1 - ring)} transform="rotate(-90)" opacity={0.9} />
          {Array.from({ length: 60 }, (_, i) => {
            const a = (i / 60) * Math.PI * 2 - Math.PI / 2;
            if (i / 60 > ring) return null;
            return <line key={i} x1={Math.cos(a) * (r + 9)} y1={Math.sin(a) * (r + 9)} x2={Math.cos(a + 0.05) * (r + 21)} y2={Math.sin(a + 0.05) * (r + 21)} strokeWidth={1.6} />;
          })}
          {Array.from({ length: 36 }, (_, i) => {
            const a = (i / 36) * Math.PI * 2 - Math.PI / 2;
            if (i / 36 > ring) return null;
            return <circle key={`b${i}`} cx={Math.cos(a) * (r + 32)} cy={Math.sin(a) * (r + 32)} r={2.6} fill={P.engraverInk} stroke="none" />;
          })}
          <circle r={r} strokeWidth={2} opacity={open} />
        </g>
      </svg>
    </>
  );
};
