import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets } from "../registry";

// VIS-076 ScaleCompare (objects study, 1 Dec 2026, item 7; Sam: "Do 2 to 7"): a thing shown at its real size beside
// something everyone knows (Vox's habit: a cell next to a hair, a pill in a hand). Both are drawn to one scale in the
// theme's ink; the zoom steps down a ladder of known things until the subject appears beside the last one, with a
// scale bar that rewrites its own length at each step. Colour only on the subject (study pattern: colour as signal).
// Sizes are facts: every size on screen comes from the claims list and the fact-check (never estimated in the build).
// Calm limits (register K): max 1 per act, 3 per episode, 6-12 s, at most 4 rungs on the ladder.

export type Rung = { name: string; sizeUm: number; shape?: "circle" | "rod" | "hair" | "coin" };
export type ScaleCompareProps = {
  ladder: Rung[]; // from the known thing down to the subject; the last rung is the subject
  stepSec?: number; // time on each rung (default 2.2)
  subjectColor?: string;
  caption?: string;
  startSec?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const fmt = (um: number) => (um >= 1000 ? `${+(um / 1000).toFixed(um >= 10000 ? 0 : 1)} mm` : um >= 1 ? `${+um.toFixed(um >= 10 ? 0 : 1)} µm` : `${Math.round(um * 1000)} nm`);

export const ScaleCompare: React.FC<ScaleCompareProps> = ({ ladder, stepSec = 2.2, subjectColor, caption, startSec = 0 }) => {
  useAssets(["VIS-076"]);
  if (ladder.length < 2 || ladder.length > 4) throw new Error("ScaleCompare: 2-4 rungs (calm limit).");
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
      <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: t.colors.secondary }}>TO SCALE · ILLUSTRATION</div>
    </AbsoluteFill>
  );
};
