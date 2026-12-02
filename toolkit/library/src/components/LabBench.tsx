import React from "react";
import { AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";
import { drift, SLOW_OUT } from "../motion";
import { PIGMENTS } from "../layers/artPalette";
import { HatchDefs, hatch } from "../layers/EngravingHatch";

// VIS-077 LabBench (demonstration study, 2 Dec 2026; Sam: "unfortunately i can't shoot and you will have to design the
// demonstrations here."). A drawn bench where a historical test is re-staged: real cut-out objects rest on it and glass
// vessels slide over them. A glass changes only what a glass can change:
//  - tint: a transmission filter (r, g, b in 0..1) multiplied into everything under the glass, the way a coloured
//    medium removes light (Dalton's guess: a blue humour). Approximate (sRGB multiply), so a tinted glass is always
//    tagged SIMULATED;
//  - lens: a slight magnification of what is under it, a rim and a highlight. A clear glass leaves every colour as it is.
// The bench is one fixed stage (demonstration study pattern 10): objects stay put, glasses come and go (one change).
// Calm limits (register K): max 3 objects and 2 glasses in a shot, one entrance each 0.6-0.9 s, glasses slide in 0.9 s;
// every shot carries its honesty tag (RE-STAGED / DRAWN / SIMULATED); never a person, never a real eye.

type XY = readonly [number, number];
export type BenchObject = { srcId: string; file?: string; size: XY; at: XY; w: number; atSec: number; rest?: number };
export type BenchGlass = {
  at: XY; // resting centre on the bench
  rx: number; // half width; the glass is drawn as a shallow dish seen from slightly above
  inSec: number;
  outSec?: number;
  from?: "left" | "right";
  to?: "left" | "right";
  tint?: readonly [number, number, number]; // transmission 0..1; omit for clear
  magnify?: number; // 1.00-1.10, default 1.06
  label?: { text: string; atSec: number; strikeSec?: number; sub?: string; at?: XY; inkStrike?: boolean }; // inkStrike: the strike in ink, not the accent (STYLE_GUIDE)
  // a thin coloured fluid in the dish (WCL-E02 act 1 Gate 2): the tint at `fluid` strength (about 0.6) with a meniscus
  // line and a highlight, so the glass reads as a glass of tinted fluid, not as a dark plate
  fluid?: number; // at: the label's top-left (default [150, 140]); two labels on screen at once need two places (WCL-E02 act 1 R)
};
export type LabBenchProps = {
  objects: BenchObject[];
  glasses?: BenchGlass[];
  benchTop?: number; // y of the bench's back edge
  tag: string; // honesty tag, always shown: "RE-STAGED · DRAWN", "SIMULATED"
  tagAtSec?: number;
  wall?: "theme" | "ground";
  style?: "plain" | "engraving";
  // engraved instruments laid on the bench (WCL-E02 act 1 O: the examination's tools): hatched watch-glasses, a scalpel, a case book
  props?: { kind: "watchglass" | "scalpel" | "casebook"; at: XY; w: number; rot?: number }[]; // engraving: the bench drawn as a hand-coloured engraving (VIS-078 world): laid paper, ochre wash, hatched grain // ground: the wall is left open so the shot's art ground shows behind the bench
  startSec?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const W = 1920;
const H = 1080;

const mix = (a: string, b: string, t: number) => `color-mix(in srgb, ${a} ${Math.round((1 - t) * 100)}%, ${b})`;

export const LabBench: React.FC<LabBenchProps> = ({ objects, glasses = [], benchTop = 520, tag, tagAtSec = 0.6, wall = "theme", style = "plain", props = [] }) => {
  useAssets(["VIS-077", "MOT-001", "TXT-020", ...(style === "engraving" ? ["TEX-005"] : [])]);
  if (objects.length > 3) throw new Error("LabBench: at most 3 objects in a shot (calm limit).");
  if (glasses.length > 2) throw new Error("LabBench: at most 2 glasses in a shot (calm limit).");
  for (const g of glasses) if ((g.magnify ?? 1.06) < 1 || (g.magnify ?? 1.06) > 1.1) throw new Error("LabBench: magnify outside 1.00-1.10.");
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const time = frame / fps;
  // vivid bench (Sam, 2 Dec 2026: "not dull colors"): ochre wood, so the scarlet and the green read at full strength
  const wood = PIGMENTS.ochre;

  // where each glass is now (x offset), and how far it has come in (0..1)
  const glassPos = (g: BenchGlass) => {
    const fromX = g.from === "left" ? -g.rx - 80 : W + g.rx + 80;
    const toX = g.to === "right" ? W + g.rx + 80 : -g.rx - 80;
    const pin = interpolate(time, [g.inSec, g.inSec + 0.9], [0, 1], { ...clamp, easing: SLOW_OUT });
    const pout = g.outSec === undefined ? 0 : interpolate(time, [g.outSec, g.outSec + 0.7], [0, 1], { ...clamp, easing: (x) => x * x });
    const x = pout > 0 ? g.at[0] + (toX - g.at[0]) * pout : fromX + (g.at[0] - fromX) * pin;
    const lift = interpolate(time, [g.inSec + 0.55, g.inSec + 0.9], [14, 0], clamp); // set down at the end of the slide
    return { x, y: g.at[1] - (pout > 0 ? 0 : lift), shown: time >= g.inSec && !(g.outSec !== undefined && pout >= 1) };
  };

  // the bench and what rests on it, drawn once for the frame and again inside each glass
  const Scene: React.FC<{ under?: boolean }> = ({ under }) => (
    <AbsoluteFill>
      <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <linearGradient id={`benchTop${under ? "u" : ""}`} x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor={PIGMENTS.ochreDeep} />
            <stop offset="1" stopColor={wood} />
          </linearGradient>
        </defs>
        {/* back edge in perspective, front edge thickness */}
        {style === "engraving" ? (
          <>
            <defs><HatchDefs prefix={`bh${under ? "u" : ""}`} angle={-8} color={PIGMENTS.engraverInk} /></defs>
            <polygon points={`${-60},${benchTop} ${W + 60},${benchTop} ${W + 260},${H - 70} ${-260},${H - 70}`} fill={PIGMENTS.laidPaper} />
            <polygon points={`${-60},${benchTop} ${W + 60},${benchTop} ${W + 260},${H - 70} ${-260},${H - 70}`} fill={PIGMENTS.ochre} opacity={0.72} style={{ mixBlendMode: "multiply" }} />
            <polygon points={`${-60},${benchTop} ${W + 60},${benchTop} ${W + 260},${H - 70} ${-260},${H - 70}`} fill={hatch(0.18, `bh${under ? "u" : ""}`)} opacity={0.55} />
            <polygon points={`${-260},${H - 70} ${W + 260},${H - 70} ${W + 260},${H} ${-260},${H}`} fill={PIGMENTS.ochreDeep} />
            <polygon points={`${-260},${H - 70} ${W + 260},${H - 70} ${W + 260},${H} ${-260},${H}`} fill={hatch(0.75, `bh${under ? "u" : ""}`)} />
            <line x1={-60} y1={benchTop} x2={W + 60} y2={benchTop} stroke={PIGMENTS.engraverInk} strokeWidth={4} />
            <line x1={-260} y1={H - 70} x2={W + 260} y2={H - 70} stroke={PIGMENTS.engraverInk} strokeWidth={3} />
          </>
        ) : (
          <>
            <polygon points={`${-60},${benchTop} ${W + 60},${benchTop} ${W + 260},${H - 70} ${-260},${H - 70}`} fill={`url(#benchTop${under ? "u" : ""})`} />
            <polygon points={`${-260},${H - 70} ${W + 260},${H - 70} ${W + 260},${H} ${-260},${H}`} fill={mix(PIGMENTS.ochreDeep, t.colors.ink, 0.35)} />
          </>
        )}
        <line x1={-60} y1={benchTop} x2={W + 60} y2={benchTop} stroke={mix(wood, t.colors.panel, 0.4)} strokeWidth={3} opacity={0.6} />
        {/* faint grain lines on the bench */}
        {[0.18, 0.37, 0.55, 0.74, 0.9].map((k, i) => {
          const y = benchTop + (H - 70 - benchTop) * k;
          return <path key={i} d={`M ${-100} ${y} C ${W * 0.3} ${y - 6}, ${W * 0.7} ${y + 6}, ${W + 100} ${y - 2}`} stroke={t.colors.ink} strokeOpacity={0.06} strokeWidth={2} fill="none" />;
        })}
      </svg>
      {props.length ? <BenchProps props={props} under={!!under} /> : null}
      {objects.map((o, i) => (
        <BenchItem key={i} o={o} time={time} shadow={t.colors.ink} />
      ))}
    </AbsoluteFill>
  );

  return (
    <AbsoluteFill style={{ backgroundColor: wall === "theme" ? t.colors.canvas : undefined, transform: `scale(${drift(frame, durationInFrames, 0.012)})` }}>
      {/* the wall behind the bench: the theme canvas with a soft light pool, or the art ground left open */}
      {wall === "theme" ? <AbsoluteFill style={{ background: `radial-gradient(ellipse 60% 70% at 50% 30%, ${mix(t.colors.canvas, t.colors.panel, 0.55)}, ${t.colors.canvas} 70%)` }} /> : null}
      <Scene />
      {glasses.map((g, i) => {
        const p = glassPos(g);
        if (!p.shown) return null;
        const ry = g.rx * 0.5;
        const m = g.magnify ?? 1.06;
        const clip = `ellipse(${g.rx}px ${ry}px at ${p.x}px ${p.y}px)`;
        const tint = g.tint ? `rgb(${Math.round(g.tint[0] * 255)}, ${Math.round(g.tint[1] * 255)}, ${Math.round(g.tint[2] * 255)})` : null;
        return (
          <React.Fragment key={i}>
            {/* caustic shadow cast on the bench (light from the top left): darker rim, brighter centre */}
            <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
              <ellipse cx={p.x + 34} cy={p.y + ry * 0.55} rx={g.rx * 1.02} ry={ry * 0.92} fill={t.colors.ink} opacity={0.16} style={{ filter: "blur(10px)" }} />
              <ellipse cx={p.x + 26} cy={p.y + ry * 0.45} rx={g.rx * 0.6} ry={ry * 0.5} fill={tint ?? t.colors.panel} opacity={tint ? 0.18 : 0.22} style={{ filter: "blur(14px)" }} />
            </svg>
            {/* what is seen through the glass: the same scene, slightly magnified, then the filter */}
            <AbsoluteFill style={{ clipPath: clip, isolation: "isolate" }}>
              <AbsoluteFill style={{ transform: `scale(${m})`, transformOrigin: `${p.x}px ${p.y}px` }}>
                <Scene under />
              </AbsoluteFill>
              {tint ? <AbsoluteFill style={{ backgroundColor: tint, mixBlendMode: "multiply", opacity: g.fluid ?? 1 }} /> : null}
            </AbsoluteFill>
            {/* the glass itself: rim, a thin edge, a highlight arc */}
            <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
              <defs>
                <radialGradient id={`gl${i}`} cx="0.35" cy="0.3" r="0.8">
                  <stop offset="0" stopColor="#FFFFFF" stopOpacity={0.1} />
                  <stop offset="0.7" stopColor="#FFFFFF" stopOpacity={0.0} />
                  <stop offset="1" stopColor="#FFFFFF" stopOpacity={0.18} />
                </radialGradient>
              </defs>
              <ellipse cx={p.x} cy={p.y} rx={g.rx} ry={ry} fill={`url(#gl${i})`} />
              {g.fluid && tint ? (
                <>
                  {/* the fluid's surface: a meniscus line just inside the rim, a little darker where it meets the glass */}
                  <ellipse cx={p.x} cy={p.y + ry * 0.12} rx={g.rx * 0.86} ry={ry * 0.7} fill="none" stroke={tint} strokeOpacity={0.9} strokeWidth={4} />
                  <ellipse cx={p.x} cy={p.y + ry * 0.12} rx={g.rx * 0.86} ry={ry * 0.7} fill="none" stroke="#FFFFFF" strokeOpacity={0.35} strokeWidth={1.5} transform={`translate(0 -3)`} />
                </>
              ) : null}
              <ellipse cx={p.x} cy={p.y} rx={g.rx} ry={ry} fill="none" stroke={PIGMENTS.engraverInk} strokeOpacity={style === "engraving" ? 0.55 : 0} strokeWidth={2} />
              <ellipse cx={p.x} cy={p.y} rx={g.rx} ry={ry} fill="none" stroke="#FFFFFF" strokeOpacity={0.55} strokeWidth={3} />
              <ellipse cx={p.x} cy={p.y + 3} rx={g.rx - 4} ry={ry - 3} fill="none" stroke={t.colors.ink} strokeOpacity={0.25} strokeWidth={2} />
              <path d={`M ${p.x - g.rx * 0.72} ${p.y - ry * 0.35} A ${g.rx * 0.8} ${ry * 0.75} 0 0 1 ${p.x - g.rx * 0.05} ${p.y - ry * 0.82}`} stroke="#FFFFFF" strokeOpacity={0.75} strokeWidth={6} strokeLinecap="round" fill="none" />
              <path d={`M ${p.x + g.rx * 0.55} ${p.y + ry * 0.55} A ${g.rx * 0.7} ${ry * 0.6} 0 0 0 ${p.x + g.rx * 0.82} ${p.y + ry * 0.1}`} stroke="#FFFFFF" strokeOpacity={0.4} strokeWidth={4} strokeLinecap="round" fill="none" />
            </svg>
            {g.label ? <GlassLabel g={g} time={time} t={t} /> : null}
          </React.Fragment>
        );
      })}
      <HonestyTag text={tag} atSec={tagAtSec} time={time} t={t} />
    </AbsoluteFill>
  );
};

const BenchProps: React.FC<{ props: NonNullable<LabBenchProps["props"]>; under: boolean }> = ({ props, under }) => {
  const ink = PIGMENTS.engraverInk;
  const id = `bp${under ? "u" : ""}`;
  return (
    <svg width={W} height={H} style={{ position: "absolute", inset: 0 }}>
      <defs><HatchDefs prefix={id} angle={-30} color={ink} /></defs>
      {props.map((p, i) => {
        const [x, y] = p.at;
        const w = p.w;
        const tr = `rotate(${p.rot ?? 0} ${x} ${y})`;
        if (p.kind === "watchglass")
          return (
            <g key={i} transform={tr}>
              <ellipse cx={x + 10} cy={y + w * 0.16} rx={w / 2} ry={w * 0.1} fill={ink} opacity={0.18} />
              <ellipse cx={x} cy={y} rx={w / 2} ry={w * 0.2} fill={PIGMENTS.cyanWhite} opacity={0.75} />
              <path d={`M ${x - w / 2} ${y} Q ${x} ${y + w * 0.32} ${x + w / 2} ${y}`} fill={hatch(0.18, id)} stroke={ink} strokeWidth={2} />
              <ellipse cx={x} cy={y} rx={w / 2} ry={w * 0.2} fill="none" stroke={ink} strokeWidth={2.6} />
              <path d={`M ${x - w * 0.3} ${y - w * 0.08} A ${w * 0.35} ${w * 0.12} 0 0 1 ${x + w * 0.05} ${y - w * 0.16}`} fill="none" stroke="#FFFFFF" strokeWidth={3} strokeOpacity={0.9} />
            </g>
          );
        if (p.kind === "scalpel")
          return (
            <g key={i} transform={tr}>
              <path d={`M ${x - w / 2} ${y + 4} L ${x + w * 0.1} ${y + 4} L ${x + w * 0.1} ${y - 6} L ${x - w / 2} ${y - 4} Z`} fill={PIGMENTS.ochre} opacity={0.9} />
              <path d={`M ${x - w / 2} ${y + 4} L ${x + w * 0.1} ${y + 4} L ${x + w * 0.1} ${y - 6} L ${x - w / 2} ${y - 4} Z`} fill={hatch(0.45, id)} stroke={ink} strokeWidth={1.8} />
              <path d={`M ${x + w * 0.1} ${y + 4} L ${x + w / 2} ${y + 2} Q ${x + w * 0.42} ${y - 12} ${x + w * 0.1} ${y - 6} Z`} fill={PIGMENTS.cyanWhite} stroke={ink} strokeWidth={1.8} />
              <ellipse cx={x} cy={y + 10} rx={w / 2} ry={4} fill={ink} opacity={0.15} />
            </g>
          );
        return (
          <g key={i} transform={tr}>
            <path d={`M ${x - w / 2} ${y - w * 0.18} L ${x + w / 2} ${y - w * 0.18} L ${x + w / 2 + 20} ${y + w * 0.18} L ${x - w / 2 + 20} ${y + w * 0.18} Z`} fill={PIGMENTS.sepia} opacity={0.85} />
            <path d={`M ${x - w / 2} ${y - w * 0.18} L ${x + w / 2} ${y - w * 0.18} L ${x + w / 2 + 20} ${y + w * 0.18} L ${x - w / 2 + 20} ${y + w * 0.18} Z`} fill={hatch(0.3, id)} stroke={ink} strokeWidth={2.2} />
            <path d={`M ${x - w / 2 + 20} ${y + w * 0.18} L ${x + w / 2 + 20} ${y + w * 0.18} L ${x + w / 2 + 20} ${y + w * 0.18 + 14} L ${x - w / 2 + 20} ${y + w * 0.18 + 14} Z`} fill={PIGMENTS.laidPaper} stroke={ink} strokeWidth={1.6} />
            <rect x={x - w * 0.18} y={y - w * 0.07} width={w * 0.36} height={w * 0.12} fill={PIGMENTS.laidPaper} stroke={ink} strokeWidth={1.2} />
          </g>
        );
      })}
    </svg>
  );
};

const BenchItem: React.FC<{ o: BenchObject; time: number; shadow: string }> = ({ o, time, shadow }) => {
  const src = useSourceFile(o.srcId, o.file);
  const h = (o.w * o.size[1]) / o.size[0];
  const p = interpolate(time, [o.atSec, o.atSec + 0.75], [0, 1], { ...clamp, easing: SLOW_OUT });
  const lift = (1 - p) * 70; // set down from above
  const sh = 0.35 + 0.65 * p; // the shadow tightens as it lands
  return (
    <div style={{ position: "absolute", left: o.at[0] - o.w / 2, top: o.at[1] - h / 2 - lift, width: o.w, height: h, opacity: p, transform: `rotate(${o.rest ?? 0}deg) scale(${1.04 - 0.04 * p})` }}>
      <Img src={src} style={{ width: "100%", height: "100%", filter: `drop-shadow(${10 + 18 * (1 - sh)}px ${12 + 26 * (1 - sh)}px ${6 + 22 * (1 - sh)}px ${shadow}66)` }} />
    </div>
  );
};

type T = ReturnType<typeof useTheme>;
const GlassLabel: React.FC<{ g: BenchGlass; time: number; t: T }> = ({ g, time, t }) => {
  const l = g.label!;
  const end = g.outSec ?? 1e9;
  const pin = interpolate(time, [l.atSec, l.atSec + 0.7], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pout = interpolate(time, [end - 0.45, end], [0, 1], clamp); // the label leaves before its glass
  const wipe = Math.max(0, pin - pout);
  if (wipe <= 0) return null;
  // the guess is struck through on the spoken correction (TXT-020's look: a rising hand stroke, then the words grey back)
  const sp = l.strikeSec === undefined ? 0 : interpolate(time, [l.strikeSec, l.strikeSec + 0.45], [0, 1], { ...clamp, easing: SLOW_OUT });
  const grey = l.strikeSec === undefined ? 0 : interpolate(time, [l.strikeSec + 0.45, l.strikeSec + 0.85], [0, 1], clamp);
  return (
    <div style={{ position: "absolute", left: l.at?.[0] ?? 150, top: l.at?.[1] ?? 140, clipPath: `inset(-20px ${100 - wipe * 100}% -20px -20px)` }}>
      <div style={{ background: t.colors.chip, padding: "16px 26px", borderRadius: 6, display: "inline-block", position: "relative" }}>
        <span style={{ fontFamily: t.fonts.headline, fontWeight: t.fonts.headlineWeight, letterSpacing: t.fonts.headlineTracking, fontSize: 54, color: grey > 0 ? mix(t.colors.ink, t.colors.secondary, grey) : t.colors.ink, lineHeight: 1.05 }}>{l.text}</span>
        {sp > 0 ? (
          <svg viewBox="0 0 100 100" preserveAspectRatio="none" style={{ position: "absolute", left: 14, right: 14, top: 0, width: "calc(100% - 28px)", height: "100%", overflow: "visible", clipPath: `inset(0 ${100 - sp * 100}% 0 0)` }}>
            <path d="M -3 58 C 18 54, 30 60, 48 52 S 80 50, 103 44" fill="none" stroke={l.inkStrike ? t.colors.ink : t.colors.accent} strokeWidth={7} strokeLinecap="round" vectorEffect="non-scaling-stroke" />
          </svg>
        ) : null}
      </div>
      {l.sub ? (
        <div style={{ marginTop: 12, display: "inline-block", background: t.colors.chip, padding: "6px 14px", borderRadius: 4, fontFamily: t.fonts.mono, fontSize: 26, letterSpacing: "0.08em", color: t.colors.ink }}>{l.sub}</div>
      ) : null}
    </div>
  );
};

const HonestyTag: React.FC<{ text: string; atSec: number; time: number; t: T }> = ({ text, atSec, time, t }) => {
  const p = interpolate(time, [atSec, atSec + 0.7], [0, 1], { ...clamp, easing: SLOW_OUT });
  return (
    <div style={{ position: "absolute", right: 150, top: 150, clipPath: `inset(0 0 0 ${100 - p * 100}%)`, background: t.colors.chip, padding: "8px 16px", borderRadius: 4, fontFamily: t.fonts.mono, fontSize: 24, letterSpacing: "0.1em", color: t.colors.ink }}>
      {text}
    </div>
  );
};
