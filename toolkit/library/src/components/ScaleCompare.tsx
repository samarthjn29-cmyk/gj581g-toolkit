import React from "react";
import { AbsoluteFill, Easing, Img, interpolate, interpolateColors, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";

// VIS-076 ScaleCompare (objects study, 1 Dec 2026, item 7; Sam: "Do 2 to 7"): a thing shown at its real size beside
// something everyone knows (Vox's habit: a cell next to a hair, a pill in a hand). Both are drawn to one scale in the
// theme's ink; the zoom steps down a ladder of known things until the subject appears beside the last one, with a
// scale bar that rewrites its own length at each step. Colour only on the subject (study pattern: colour as signal).
// Sizes are facts: every size on screen comes from the claims list and the fact-check (never estimated in the build).
// Calm limits (register K): max 1 per act, 3 per episode, 6-12 s, at most 4 rungs on the ladder.

export type Rung = {
  name: string;
  sizeUm: number;
  shape?: "circle" | "rod" | "hair" | "coin" | "speck" | "grain"; // speck: A's hatched speck (engraved blob); grain: an ivory grain (beside only)
  // layout "beside" only (WCL-E02 act 1 Gate 2, 2 Dec 2026): the thing is set down at atSec; a rod is drawn lying
  // flat, sizeUm long and widthUm wide (a grain of rice: 6.5 x 2.2 mm); at = its centre; the name sits above or below
  atSec?: number;
  widthUm?: number;
  at?: readonly [number, number];
  nameAt?: "above" | "below";
  // beside only (Designer v3, WCL-E02 act 1: "drop the drawn pill"): the thing as a real photo crop, scaled so that
  // `lenPx` source pixels (the thing's own length in the photo, measured) span sizeUm on the ruler; drawn in place of the shape
  photo?: { srcId: string; file?: string; crop: readonly [number, number, number, number]; lenPx: number; rot?: number; tag?: string };
};
export type ScaleCompareProps = {
  ladder: Rung[]; // from the known thing down to the subject; the last rung is the subject
  stepSec?: number; // time on each rung (default 2.2)
  subjectColor?: string;
  caption?: string;
  startSec?: number;
  // "nest" (default): the zoom steps down the ladder, the smaller thing inside the bigger one. "beside": one fixed
  // scale (pxPerMm), the things side by side, each set down on its word: for a pair whose sizes differ by less than
  // about 20x (the speck beside a grain of rice), where the zoom would lose the known thing off the frame.
  layout?: "nest" | "beside";
  pxPerMm?: number; // beside: the drawing's scale (default 130 px a millimetre)
  subjectTo?: { color: string; atSec: number }; // beside: the subject takes a new colour on its word (0.6 s)
  tag?: string; // default "TO SCALE · ILLUSTRATION" (fact-check: TO SCALE only when the sizes are drawn true)
  names?: boolean; // beside: the mono name tags (default on; off when the episode layer sets the spoken words on chips)
  ruler?: { y: number; x0: number; mm: number }; // beside: an engraved millimetre ruler at the drawing's scale
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const fmt = (um: number) => (um >= 1000 ? `${+(um / 1000).toFixed(um >= 10000 ? 0 : 1)} mm` : um >= 1 ? `${+um.toFixed(um >= 10 ? 0 : 1)} µm` : `${Math.round(um * 1000)} nm`);

export const ScaleCompare: React.FC<ScaleCompareProps> = (props) => {
  useAssets(["VIS-076", ...props.ladder.filter((r) => r.photo).map((r) => r.photo!.srcId)]);
  if (props.ladder.length < 2 || props.ladder.length > 4) throw new Error("ScaleCompare: 2-4 rungs (calm limit).");
  return props.layout === "beside" ? <Beside {...props} /> : <Nest {...props} />;
};

const SPECK_D = (() => {
  // A's speck outline (same seed as VIS-079's), unit radius
  let a = 77 >>> 0;
  const R = () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
  const n = 9, jag = 0.38;
  const pts: [number, number][] = [];
  for (let i = 0; i < n; i++) { const an = (i / n) * Math.PI * 2 + R() * 0.3; const rr = 1 - jag / 2 + R() * jag; pts.push([rr * Math.cos(an), rr * Math.sin(an) * 0.82]); }
  let d = "";
  for (let i = 0; i < n; i++) {
    const p0 = pts[(i - 1 + n) % n], p1 = pts[i], p2 = pts[(i + 1) % n], p3 = pts[(i + 2) % n];
    if (i === 0) d += `M ${p1[0]} ${p1[1]} `;
    d += `C ${p1[0] + (p2[0] - p0[0]) / 6} ${p1[1] + (p2[1] - p0[1]) / 6} ${p2[0] - (p3[0] - p1[0]) / 6} ${p2[1] - (p3[1] - p1[1]) / 6} ${p2[0]} ${p2[1]} `;
  }
  return d + "Z";
})();

// the speck outline placed and scaled in frame px (a scaled group would scale the hatch pattern too)
const speckAt = (cx: number, cy: number, r: number) => {
  let k = 0;
  return SPECK_D.replace(/-?\d+(\.\d+)?(e-?\d+)?/g, (n) => (k++ % 2 === 0 ? (cx + Number(n) * r).toFixed(1) : (cy + Number(n) * r).toFixed(1)));
};

const RungPhoto: React.FC<{ r: Rung; k: number; time: number; i: number }> = ({ r, k, time, i }) => {
  const t = useTheme();
  const ph = r.photo!;
  const src = useSourceFile(ph.srcId, ph.file);
  const p = interpolate(time, [r.atSec ?? -1, (r.atSec ?? -1) + 0.6], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
  if (p <= 0) return null;
  const s = (r.sizeUm * k) / ph.lenPx; // screen px per source px: the thing is drawn true to the ruler
  const [cx, cy0] = r.at ?? [640 + i * 500, 540];
  const cy = cy0 - (1 - p) * 24;
  const [x, y, w, h] = ph.crop;
  const W = w * s, H = h * s;
  return (
    <div style={{ position: "absolute", left: cx - W / 2, top: cy - H / 2, width: W, height: H, opacity: p, transform: `rotate(${ph.rot ?? -1.5}deg)`, border: "8px solid #F7F2EA", boxShadow: "0 18px 40px rgba(0,0,0,0.38)", overflow: "hidden", boxSizing: "content-box" }}>
      <Img src={src} style={{ position: "absolute", left: -x * s, top: -y * s, width: undefined, height: undefined, transform: `scale(${s})`, transformOrigin: "0 0", maxWidth: "none" }} />
      {ph.tag ? <div style={{ position: "absolute", right: 14, bottom: 14, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 2, color: "#24180F", background: "rgba(250,246,240,0.94)", padding: "5px 11px" }}>{ph.tag}</div> : null}
    </div>
  );
};

const Beside: React.FC<ScaleCompareProps> = ({ ladder, subjectColor, caption, subjectTo, pxPerMm = 130, tag = "TO SCALE · ILLUSTRATION", names = true, ruler }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const ink = t.colors.ink;
  const k = pxPerMm / 1000; // px per um
  const n = ladder.length;
  const subj0 = subjectColor ?? t.colors.accent;
  const sp = subjectTo ? interpolate(time, [subjectTo.atSec, subjectTo.atSec + 0.6], [0, 1], clamp) : 0;
  const subj = sp > 0 ? interpolateColors(sp, [0, 1], [subj0, subjectTo!.color]) : subj0;
  const barUm = 1000;
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <pattern id="scHatch" width={7} height={7} patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
            <line x1={0} y1={0} x2={0} y2={7} stroke="#24180F" strokeWidth={1.6} strokeOpacity={0.55} />
          </pattern>
        </defs>
        {ruler ? (
          <g>
            <rect x={ruler.x0 - 20} y={ruler.y - 10} width={ruler.mm * pxPerMm + 40} height={64} rx={4} fill="#EFE3C8" opacity={0.92} />
            <rect x={ruler.x0 - 20} y={ruler.y - 10} width={ruler.mm * pxPerMm + 40} height={64} rx={4} fill="url(#scHatch)" opacity={0.25} />
            <rect x={ruler.x0 - 20} y={ruler.y - 10} width={ruler.mm * pxPerMm + 40} height={64} rx={4} fill="none" stroke="#24180F" strokeWidth={2.4} />
            {Array.from({ length: ruler.mm * 2 + 1 }, (_, k) => (
              <line key={k} x1={ruler.x0 + (k * pxPerMm) / 2} y1={ruler.y - 10} x2={ruler.x0 + (k * pxPerMm) / 2} y2={ruler.y - 10 + (k % 2 ? 14 : 26)} stroke="#24180F" strokeWidth={k % 2 ? 1.4 : 2.2} />
            ))}
            {Array.from({ length: ruler.mm + 1 }, (_, k) => (
              <text key={k} x={ruler.x0 + k * pxPerMm} y={ruler.y + 44} textAnchor="middle" fontFamily={t.fonts.serif} fontSize={20} fill="#24180F">{k}</text>
            ))}
            <text x={ruler.x0 + ruler.mm * pxPerMm + 12} y={ruler.y + 44} fontFamily={t.fonts.serif} fontSize={18} fill="#24180F" textAnchor="end" dx={0}> </text>
          </g>
        ) : null}
        {ladder.map((r, i) => {
          const p = interpolate(time, [r.atSec ?? -1, (r.atSec ?? -1) + 0.6], [0, 1], { ...clamp, easing: Easing.out(Easing.cubic) });
          if (p <= 0) return null;
          const isSubj = i === n - 1;
          const [cx, cy0] = r.at ?? [640 + i * 500, 540];
          const cy = cy0 - (1 - p) * 24; // set down from just above
          const L = r.sizeUm * k;
          const Wd = (r.widthUm ?? r.sizeUm) * k;
          const fill = isSubj ? subj : "none";
          const sty = { opacity: p, filter: isSubj ? `drop-shadow(0 0 14px ${subj})` : undefined };
          if (r.photo) return null;
          if (r.shape === "speck")
            return (
              <g key={i} style={{ opacity: p }}>
                <path d={speckAt(cx, cy, L / 2)} fill={subj} style={{ filter: `drop-shadow(0 0 14px ${subj})` }} />
                <path d={speckAt(cx, cy, L / 2)} fill="url(#scHatch)" />
                <path d={speckAt(cx, cy, L / 2)} fill="none" stroke="#24180F" strokeWidth={3} />
              </g>
            );
          if (r.shape === "grain") {
            // Designer Gate 2 v2 M4 (WCL-E02 act 1): a real grain's silhouette, not a capsule - one blunt end and one
            // tapered end (end radii 1 : 0.6), a slight belly on the top edge, tilted 7 degrees, hatching along the curve
            const R = Wd / 2, rr = 0.6 * R, ga = cx - L / 2 + R, gb = cx + L / 2 - rr;
            const gd = `M ${ga} ${cy - R} Q ${cx} ${cy - 1.28 * R} ${gb} ${cy - rr} A ${rr} ${rr} 0 0 1 ${gb} ${cy + rr} Q ${cx} ${cy + 1.04 * R} ${ga} ${cy + R} A ${R} ${R} 0 0 1 ${ga} ${cy - R} Z`;
            return (
              <g key={i} style={{ opacity: p }} transform={`rotate(-7 ${cx} ${cy})`}>
                <ellipse cx={cx + 10} cy={cy + Wd / 2 + 6} rx={L / 2} ry={10} fill="#000000" opacity={0.35} style={{ filter: "blur(6px)" }} />
                <clipPath id="scGrain"><path d={gd} /></clipPath>
                <path d={gd} fill="#EFE3C8" />
                <g clipPath="url(#scGrain)" fill="none" stroke="#24180F" strokeLinecap="round">
                  {[0.18, 0.36, 0.54, 0.72, 0.9].map((f, k) => (
                    <path key={k} d={`M ${cx - L / 2} ${cy + f * R} Q ${cx} ${cy + f * R + (0.22 + 0.25 * f) * R} ${cx + L / 2} ${cy + f * rr}`} strokeWidth={1.2 + 1.4 * f} strokeOpacity={0.25 + 0.4 * f} />
                  ))}
                </g>
                <path d={`M ${ga - R * 0.2} ${cy - R * 0.5} Q ${cx} ${cy - R * 0.98} ${gb} ${cy - rr * 0.55}`} fill="none" stroke="#FFFFFF" strokeOpacity={0.7} strokeWidth={6} strokeLinecap="round" clipPath="url(#scGrain)" />
                <path d={gd} fill="none" stroke="#24180F" strokeWidth={3} />
              </g>
            );
          }
          return (r.shape ?? "circle") === "rod" ? (
            <rect key={i} x={cx - L / 2} y={cy - Wd / 2} width={L} height={Wd} rx={Wd / 2} fill={fill} fillOpacity={isSubj ? 0.85 : 0} stroke={ink} strokeWidth={4} style={sty} />
          ) : (
            <circle key={i} cx={cx} cy={cy} r={L / 2} fill={fill} fillOpacity={isSubj ? 0.9 : 0} stroke={ink} strokeWidth={4} style={sty} />
          );
        })}
      </svg>
      {ladder.map((r, i) => (r.photo ? <RungPhoto key={`p${i}`} r={r} k={k} time={time} i={i} /> : null))}
      {(names ? ladder : []).map((r, i) => {
        const p = interpolate(time, [(r.atSec ?? -1) + 0.2, (r.atSec ?? -1) + 0.8], [0, 1], clamp);
        if (p <= 0) return null;
        const [cx, cy] = r.at ?? [640 + i * 500, 540];
        const half = ((r.shape === "rod" || r.shape === "grain" ? r.widthUm ?? r.sizeUm : r.sizeUm) * k) / 2;
        const above = r.nameAt === "above";
        return (
          <div key={i} style={{ position: "absolute", left: cx, top: above ? cy - half - 40 : cy + half + 40, transform: `translate(-50%, ${above ? "-100%" : "0"})`, opacity: p, fontFamily: t.fonts.mono, fontSize: 28, letterSpacing: 3, color: ink, background: t.colors.chip, padding: "8px 14px", borderRadius: 4, whiteSpace: "nowrap" }}>
            {r.name}
          </div>
        );
      })}
      {/* scale bar: 1 mm at the drawing's scale (the ruler, when drawn, does its job) */}
      {ruler ? (
        <div style={{ position: "absolute", left: ruler.x0 + ruler.mm * pxPerMm + 36, top: ruler.y + 8, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 3, color: ink }}>mm</div>
      ) : (
        <>
          <div style={{ position: "absolute", left: 150, top: 930, width: barUm * k, height: 6, background: ink }} />
          <div style={{ position: "absolute", left: 150, top: 946, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 3, color: ink }}>{fmt(barUm)}</div>
        </>
      )}
      {caption ? <div style={{ position: "absolute", left: 150, top: 130, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 5, color: t.colors.secondary }}>{caption}</div> : null}
      <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: t.colors.secondary }}>{tag}</div>
    </AbsoluteFill>
  );
};

const Nest: React.FC<ScaleCompareProps> = ({ ladder, stepSec = 2.2, subjectColor, caption, startSec = 0, tag = "TO SCALE · ILLUSTRATION" }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps - startSec;
  const ink = t.colors.ink;
  const subj = subjectColor ?? t.colors.accent;
  // continuous rung position k (0..n-1): eased hops between rungs
  const n = ladder.length;
  const raw = Math.max(0, time) / stepSec;
  const kInt = Math.min(n - 1, Math.floor(raw));
  const frac = kInt >= n - 1 ? 0 : Math.min(1, Math.max(0, (raw - kInt - 0.55) / 0.45));
  const e = frac < 0.5 ? 2 * frac * frac : 1 - Math.pow(-2 * frac + 2, 2) / 2;
  const logS = Math.log(ladder[kInt].sizeUm) + (kInt < n - 1 ? (Math.log(ladder[kInt + 1].sizeUm) - Math.log(ladder[kInt].sizeUm)) * e : 0);
  const pxPerUm = 440 / Math.exp(logS); // the current rung's thing is about 440 px across
  const barUm = Math.pow(10, Math.floor(Math.log10(220 / pxPerUm)));
  const barPx = barUm * pxPerUm;

  const draw = (r: Rung, i: number) => {
    const d = r.sizeUm * pxPerUm;
    if (d < 1.5 || d > 6000) return null;
    const isSubj = i === n - 1;
    const cx = 720, cy = 540; // one shared centre: the smaller thing sits inside the bigger one it is compared with
    const o = interpolate(d, [1.5, 6, 1600, 6000], [0, 1, 1, 0], clamp);
    const shape = r.shape ?? "circle";
    const sty = { opacity: o, filter: isSubj ? `drop-shadow(0 0 ${Math.min(24, d / 6)}px ${subj})` : undefined };
    const fill = isSubj ? subj : "none";
    if (shape === "hair") return <rect key={i} x={cx - d / 2} y={-40} width={d} height={1160} fill="none" stroke={ink} strokeWidth={3} style={sty} />;
    if (shape === "rod") return <rect key={i} x={cx - d * 0.35} y={cy - d * 0.8} width={d * 0.7} height={d * 1.6} rx={d * 0.35} fill={fill} fillOpacity={isSubj ? 0.85 : 0} stroke={ink} strokeWidth={3} style={sty} />;
    return <circle key={i} cx={cx} cy={cy} r={d / 2} fill={fill} fillOpacity={isSubj ? 0.85 : 0} stroke={ink} strokeWidth={shape === "coin" ? 5 : 3} style={sty} />;
  };
  const cur = ladder[Math.min(n - 1, kInt + (frac > 0.5 ? 1 : 0))];

  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        {ladder.map(draw)}
      </svg>
      <div style={{ position: "absolute", left: 1180, top: 420, fontFamily: t.fonts.serif, fontSize: 56, color: ink }}>{cur.name}</div>
      <div style={{ position: "absolute", left: 1180, top: 500, fontFamily: t.fonts.mono, fontSize: 28, letterSpacing: 3, color: t.colors.secondary }}>about {fmt(cur.sizeUm)}</div>
      {/* scale bar */}
      <div style={{ position: "absolute", left: 150, top: 930, width: barPx, height: 6, background: ink }} />
      <div style={{ position: "absolute", left: 150, top: 946, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 3, color: ink }}>{fmt(barUm)}</div>
      {caption ? <div style={{ position: "absolute", left: 150, top: 130, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 5, color: t.colors.secondary }}>{caption}</div> : null}
      <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: t.colors.secondary }}>{tag}</div>
    </AbsoluteFill>
  );
};
