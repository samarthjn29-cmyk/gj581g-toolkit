import React from "react";
import { AbsoluteFill, Easing, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { useTheme } from "../themes";
import { sec } from "../motion";

// VIS-083 DataViz (WCL-E02 act 4 data sampler, 7 Dec 2026; Sam: "Can we have better data visualizations and
// infographics in our videos? Use different styles to show something."; picked "Icon crowd + zoom", "Numbers over real
// pictures", "Annotated real figure", "Growth curve + scale"). Three of the four styles draw here; the annotated real
// figure is a real picture with the episode's pen ring and one label (episode layer). Every number comes from the
// fact-checked script; the component draws, the narration says.
//  - crowd: N person icons in a tight grid filling the frame; `lit` of them turn the accent on their word with a count
//    that rolls up beside them; then the camera drives into one icon (`focus`), the rest fall away to dim.
//  - curve: a doubling curve on a dark chart grid, racing up off the top while a big counter rolls 1 -> 2 -> 4 ...;
//    the axis re-scales once (the "it leaves the chart" beat); optional log label.
//  - counter: a big number counting up over the shot's real picture (the ground), with a short unit line under it.
// Best use: crowd for shares of people (8 in 100); curve for repeated doubling or growth; counter for one number that
// matters landing on its real subject. Limit: max 2 shots per act, max 8 beats per act; numbers only from the script.
// Not for: a number the narration does not say; decoration.
// Options (7 Dec 2026, act 4 Gate 2 dull gate): crowd `idle` colours the unlit icons (light, so the crowd reads on the near-black);
// curve `area` fills under the curve with the accent at that opacity (0.3-0.45), as Search Party's filled growth charts.

type Crowd = { mode: "crowd"; idle?: string; total: number; cols: number; lit: number; litAtSec: number; focusAtSec?: number; label?: string; labelAtSec?: number; focusLabel?: string };
type Curve = { mode: "curve"; area?: number; steps: number; startAtSec: number; endAtSec: number; finalLabel?: string; finalAtSec?: number; unit?: string };
type Counter = { mode: "counter"; to: number; from?: number; atSec: number; sec?: number; unit?: string; at?: [number, number]; size?: number; prefix?: string; ink?: string };
export type DataVizProps = (Crowd | Curve | Counter) & { startSec?: number; accent?: string };

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const SAFF = "#F2B233";
const CREAM = "#F4EBDC";

const Person: React.FC<{ x: number; y: number; s: number; fill: string; o: number }> = ({ x, y, s, fill, o }) => (
  <g transform={`translate(${x},${y}) scale(${s})`} opacity={o}>
    <circle cx={0} cy={-26} r={11} fill={fill} />
    <path d="M -17 22 L -17 0 Q -17 -12 -6 -12 L 6 -12 Q 17 -12 17 0 L 17 22 Z" fill={fill} />
  </g>
);

const fmt = (n: number) => (n >= 1e6 ? `${(n / 1e6).toFixed(n >= 1e7 ? 0 : 1)} million` : Math.round(n).toLocaleString("en-GB"));

export const DataViz: React.FC<DataVizProps> = (p) => {
  useAssets(["VIS-083"]);
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const at = (s: number, d = 0.6) => interpolate(frame, [sec(s, fps), sec(s + d, fps)], [0, 1], { ...clamp, easing: Easing.bezier(0.33, 0, 0.15, 1) });
  const accent = p.accent ?? SAFF;
  const serif = t.fonts.serif;

  if (p.mode === "crowd") {
    const rows = Math.ceil(p.total / p.cols);
    const cell = Math.min(1700 / p.cols, 900 / rows);
    const x0 = 960 - (cell * p.cols) / 2 + cell / 2, y0 = 560 - (cell * rows) / 2 + cell / 2;
    // lit icons spread by a fixed pattern (not a map of who)
    const litIdx = new Set<number>();
    for (let k = 0; litIdx.size < p.lit; k++) litIdx.add((k * 37 + 11) % p.total);
    const order = [...litIdx];
    const focus = order[0];
    const fp = p.focusAtSec !== undefined ? at(p.focusAtSec, 1.2) : 0;
    const fx = x0 + (focus % p.cols) * cell, fy = y0 + Math.floor(focus / p.cols) * cell;
    const z = 1 + fp * 5.5;
    const count = Math.round(interpolate(frame, [sec(p.litAtSec, fps), sec(p.litAtSec + 0.12 * p.lit + 0.3, fps)], [0, p.lit], clamp));
    return (
      <AbsoluteFill>
        <svg width={1920} height={1080} style={{ position: "absolute" }}>
          <g transform={`translate(960 560) scale(${z}) translate(${-(960 + (fx - 960) * fp)} ${-(560 + (fy - 560) * fp)})`}>
              {Array.from({ length: p.total }, (_, i) => {
                const x = x0 + (i % p.cols) * cell, y = y0 + Math.floor(i / p.cols) * cell;
                const li = order.indexOf(i);
                const on = li >= 0 ? at(p.litAtSec + 0.12 * li, 0.25) : 0;
                const dim = i === focus ? 1 : 1 - 0.75 * fp;
                return <Person key={i} x={x} y={y} s={cell / 70} fill={on > 0.5 ? accent : (p.idle ?? "#5B5752")} o={(0.85 + 0.15 * on) * dim} />;
              })}
          </g>
        </svg>
        {p.label ? (
          <div style={{ position: "absolute", right: 120, top: 90, textAlign: "right", fontFamily: serif, color: CREAM, opacity: at(p.labelAtSec ?? p.litAtSec) * (1 - fp) }}>
            <div style={{ fontSize: 150, lineHeight: 1, color: accent }}>{count}</div>
            <div style={{ fontSize: 52 }}>{p.label}</div>
          </div>
        ) : null}
        {p.focusLabel && p.focusAtSec !== undefined ? (
          <div style={{ position: "absolute", left: 0, right: 0, top: 860, textAlign: "center", fontFamily: serif, fontSize: 64, color: CREAM, opacity: at(p.focusAtSec + 0.9) }}>{p.focusLabel}</div>
        ) : null}
      </AbsoluteFill>
    );
  }

  if (p.mode === "curve") {
    const L = 620, R = 1700, T = 140, B = 880;
    const u = interpolate(frame, [sec(p.startAtSec, fps), sec(p.endAtSec, fps)], [0, 1], { ...clamp, easing: Easing.in(Easing.quad) });
    const n = u * p.steps; // steps done
    const yMax = Math.max(8, Math.pow(2, Math.min(n, p.steps)) * 1.15);
    const pts: string[] = [];
    for (let k = 0; k <= 120; k++) {
      const s = (k / 120) * n;
      const x = L + (s / p.steps) * (R - L);
      const y = B - (Math.pow(2, s) / yMax) * (B - T);
      pts.push(`${x.toFixed(1)},${y.toFixed(1)}`);
    }
    const value = Math.pow(2, Math.floor(n));
    const fin = p.finalAtSec !== undefined ? at(p.finalAtSec) : 0;
    return (
      <AbsoluteFill>
        <svg width={1920} height={1080} style={{ position: "absolute" }}>
          {Array.from({ length: 11 }, (_, i) => <line key={`v${i}`} x1={L + (i * (R - L)) / 10} x2={L + (i * (R - L)) / 10} y1={T} y2={B} stroke="#3A3836" strokeWidth={1.5} />)}
          {Array.from({ length: 7 }, (_, i) => <line key={`h${i}`} x1={L} x2={R} y1={T + (i * (B - T)) / 6} y2={T + (i * (B - T)) / 6} stroke="#3A3836" strokeWidth={1.5} />)}
          <line x1={L} x2={R} y1={B} y2={B} stroke={CREAM} strokeWidth={3} />
          <line x1={L} x2={L} y1={T} y2={B} stroke={CREAM} strokeWidth={3} />
          {p.area ? <polygon points={`${L},${B} ${pts.join(" ")} ${pts[pts.length - 1].split(",")[0]},${B}`} fill={accent} opacity={p.area} /> : null}
          <polyline points={pts.join(" ")} fill="none" stroke={accent} strokeWidth={9} strokeLinecap="round" strokeLinejoin="round" />
          {pts.length ? <circle cx={Number(pts[pts.length - 1].split(",")[0])} cy={Number(pts[pts.length - 1].split(",")[1])} r={16} fill={accent} /> : null}
        </svg>
        <div style={{ position: "absolute", left: 120, top: T + 10, width: L - 180, fontFamily: serif, color: CREAM }}>
          <div style={{ fontSize: 130, lineHeight: 1, color: accent }}>{fin > 0.5 && p.finalLabel ? p.finalLabel : fmt(value)}</div>
          <div style={{ fontSize: 48 }}>{p.unit ?? "copies"}</div>
        </div>
        <div style={{ position: "absolute", left: L, right: 1920 - R, top: B + 24, display: "flex", justifyContent: "space-between", fontFamily: t.fonts.mono, fontSize: 30, color: "#B9B2A7" }}>
          <span>START</span>
          <span>EACH ROUND DOUBLES</span>
        </div>
      </AbsoluteFill>
    );
  }

  // counter over the shot's real picture
  const q = interpolate(frame, [sec(p.atSec, fps), sec(p.atSec + (p.sec ?? 1.2), fps)], [p.from ?? 0, p.to], { ...clamp, easing: Easing.out(Easing.cubic) });
  const [x, y] = p.at ?? [140, 160];
  return (
    <AbsoluteFill>
      <div style={{ position: "absolute", left: x, top: y, fontFamily: serif, color: p.ink ?? CREAM, opacity: at(p.atSec, 0.3), textShadow: p.ink ? "none" : "0 2px 18px rgba(0,0,0,0.55)" }}>
        <div style={{ fontSize: p.size ?? 220, lineHeight: 1, color: accent }}>{(p.prefix ?? "") + Math.round(q)}</div>
        {p.unit ? <div style={{ fontSize: 60 }}>{p.unit}</div> : null}
      </div>
    </AbsoluteFill>
  );
};
