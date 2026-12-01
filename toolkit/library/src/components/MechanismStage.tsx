import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets } from "../registry";
import { reveal, rise, SLOW_OUT } from "../motion";

// VIS-074 MechanismStage (mechanism-explainers study, 1 Dec 2026, option A; Sam: "A: Mechanism stage + replay").
// One fixed drawing - eye, optic nerve, brain, with a magnifier bubble hanging off the back of the eye showing the
// three cones - drawn in the theme's ink only. Colour goes only on what carries the mechanism (study pattern 6):
// the incoming light, the cones that fire, the signal dots on the nerve, and the colour seen (a swatch beside the
// brain = the result beside its cause, pattern 7). `runs` replays the same stage with ONE input swapped (pattern 5):
// the frame never moves; the colours drain, then the next input enters. A chip names what changed.
// Calm limits (register K): max 1 per act, 3 per episode; at most 2 swaps (3 runs); held 30-90 s in an episode.

export type MechanismInput = { color: string; wavelength?: number }; // wavelength = px per wave (shorter = bluer)
export type MechanismRun = {
  atSec: number;
  inputs: MechanismInput[];
  fire: readonly [number, number, number]; // L, M, S response 0-1
  result: string; // the colour seen
  chip?: string; // names this run's input ("RED + GREEN")
  resultLabel?: string; // under the swatch ("YELLOW")
};
export type MechanismStageProps = {
  runs: MechanismRun[];
  runSec?: number; // seconds one run takes from light entering to the swatch landing (default 4.2)
  title?: string; // small running label top-left
  glow?: boolean; // the "lift": glow on the signal (default true)
  startSec?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const EYE = { cx: 470, cy: 470, r: 160 };
const BUBBLE = { cx: 560, cy: 830, r: 175 };
// optic nerve: from the back of the eye to the brain, a gentle S
const NERVE = (u: number) => {
  const p0 = [EYE.cx + EYE.r - 6, EYE.cy], p1 = [800, 520], p2 = [960, 380], p3 = [1192, 485];
  const a = 1 - u;
  return [
    a * a * a * p0[0] + 3 * a * a * u * p1[0] + 3 * a * u * u * p2[0] + u * u * u * p3[0],
    a * a * a * p0[1] + 3 * a * a * u * p1[1] + 3 * a * u * u * p2[1] + u * u * u * p3[1],
  ];
};
const nervePath = () => {
  const pts = Array.from({ length: 41 }, (_, i) => NERVE(i / 40));
  return "M " + pts.map((p) => p.map((v) => v.toFixed(1)).join(" ")).join(" L ");
};
// a simple brain outline: two lobes with a few folds, drawn in ink
const BRAIN_D =
  "M 1180 420 C 1150 330 1210 250 1300 245 C 1340 200 1440 205 1475 250 C 1560 255 1600 330 1575 400 " +
  "C 1610 460 1570 540 1490 545 C 1450 590 1360 590 1330 550 C 1260 575 1185 530 1195 470 C 1170 455 1170 435 1180 420 Z";
const FOLDS = [
  "M 1250 300 C 1290 330 1300 380 1270 420",
  "M 1360 260 C 1340 320 1390 360 1370 420",
  "M 1460 280 C 1440 330 1500 380 1470 440",
  "M 1300 480 C 1350 460 1420 500 1470 480",
  "M 1540 360 C 1510 390 1520 430 1550 450",
];

export const MechanismStage: React.FC<MechanismStageProps> = ({ runs, runSec = 4.2, title, glow = true, startSec = 0 }) => {
  useAssets(["VIS-074", "MOT-002"]);
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const ink = t.colors.ink;
  const coneCols = [t.colors.cones.L, t.colors.cones.M, t.colors.cones.S];
  if (runs.length > 3) throw new Error("MechanismStage: at most 2 swaps (3 runs) on one stage (calm limit).");

  // which run is live: the last one whose atSec has passed; colours drain in the 0.5 s before the next run
  const live = runs.reduce((acc, r, i) => (time >= r.atSec ? i : acc), -1);
  const run = live >= 0 ? runs[live] : null;
  const next = live + 1 < runs.length ? runs[live + 1] : null;
  const drain = next ? interpolate(time, [next.atSec - 0.5, next.atSec], [1, 0], clamp) : 1;
  const rt = run ? time - run.atSec : -1; // seconds into the live run
  // phases of one run (fractions of runSec): light travels in 0-0.3, cones fire 0.28-0.42, signal 0.42-0.78, swatch 0.76-0.9
  const ph = (a: number, b: number) => interpolate(rt / runSec, [a, b], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pLight = run ? ph(0, 0.3) : 0;
  const pFire = run ? ph(0.28, 0.42) : 0;
  const pSig = run ? interpolate(rt / runSec, [0.42, 0.78], [0, 1], clamp) : 0;
  const pSwatch = run ? ph(0.76, 0.9) : 0;

  const pDraw = reveal(frame, fps, startSec, 0.9); // the stage draws on once, then never moves
  const pBubble = reveal(frame, fps, startSec + 0.6, 0.9);
  const g = (c: string, r: number) => (glow ? `drop-shadow(0 0 ${r}px ${c}) drop-shadow(0 0 ${r * 2.2}px ${c})` : "none");

  // incoming light: one wavy line per input, from the frame's left edge to the pupil
  const pupilX = EYE.cx - EYE.r + 10;
  const waves = (run?.inputs ?? []).map((inp, i) => {
    const wl = inp.wavelength ?? 60;
    const y0 = EYE.cy - 18 + i * 36 - ((run!.inputs.length - 1) * 36) / 2;
    const x1 = interpolate(pLight, [0, 1], [-40, pupilX]);
    const phase = (time * 140) % wl;
    const pts: string[] = [];
    for (let x = -60; x <= x1; x += 6) pts.push(`${x.toFixed(0)},${(y0 + 14 * Math.sin(((x - phase) / wl) * 2 * Math.PI)).toFixed(1)}`);
    return { d: pts.length > 1 ? "M " + pts.join(" L ") : "", color: inp.color };
  });

  // signal dots along the nerve: a short train in the result colour mix of the firing cones
  const dots = run
    ? Array.from({ length: 7 }, (_, k) => {
        const u = pSig * 1.25 - k * 0.04;
        if (u <= 0 || u >= 1) return null;
        const [x, y] = NERVE(u);
        const ci = [0, 1, 2].filter((c) => run.fire[c] > 0.2);
        const col = coneCols[ci[k % Math.max(1, ci.length)] ?? 0];
        return { x, y, col, a: Math.min(1, u / 0.06, (1 - u) / 0.08) };
      }).filter(Boolean)
    : [];

  const chipP = run?.chip ? ph(0, 0.12) : 0;

  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <g opacity={pDraw} fill="none" stroke={ink} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round">
          {/* eye */}
          <circle cx={EYE.cx} cy={EYE.cy} r={EYE.r} />
          <path d={`M ${EYE.cx - EYE.r + 2} ${EYE.cy - 70} C ${EYE.cx - EYE.r - 40} ${EYE.cy - 30} ${EYE.cx - EYE.r - 40} ${EYE.cy + 30} ${EYE.cx - EYE.r + 2} ${EYE.cy + 70}`} />
          <ellipse cx={EYE.cx - EYE.r + 34} cy={EYE.cy} rx={16} ry={52} />
          {/* retina at the back */}
          <path d={`M ${EYE.cx + 60} ${EYE.cy - 138} A ${EYE.r - 10} ${EYE.r - 10} 0 0 1 ${EYE.cx + 60} ${EYE.cy + 138}`} strokeWidth={9} opacity={0.5} />
          {/* nerve */}
          <path d={nervePath()} strokeWidth={10} opacity={0.85} />
          {/* brain */}
          <g transform="translate(-60 40) scale(1.06)"><path d={BRAIN_D} />
          {FOLDS.map((d) => (
            <path key={d} d={d} strokeWidth={3} opacity={0.7} />
          ))}</g>
        </g>
        {/* magnifier bubble: a leader from the retina, the circle with three cones inside */}
        <g opacity={pBubble} fill="none" stroke={ink} strokeWidth={3}>
          <path d={`M ${EYE.cx + 110} ${EYE.cy + 100} L ${BUBBLE.cx + 70} ${BUBBLE.cy - BUBBLE.r + 22}`} strokeDasharray="6 8" />
          <circle cx={EYE.cx + 112} cy={EYE.cy + 100} r={7} fill={ink} />
          <circle cx={BUBBLE.cx} cy={BUBBLE.cy} r={BUBBLE.r} strokeWidth={5} />
        </g>
        {/* the three cones in the bubble: ink outlines, filled in their colour only when they fire */}
        {[0, 1, 2].map((c) => {
          const x = BUBBLE.cx - 90 + c * 90, y = BUBBLE.cy + 10;
          const lvl = run ? run.fire[c] * pFire * drain : 0;
          const d = `M ${x - 24} ${y + 50} L ${x - 24} ${y - 20} Q ${x} ${y - 95} ${x + 24} ${y - 20} L ${x + 24} ${y + 50} Z`;
          return (
            <g key={c} opacity={pBubble}>
              <path d={d} fill={coneCols[c]} fillOpacity={lvl} stroke={ink} strokeWidth={3.5} style={{ filter: lvl > 0.05 ? g(coneCols[c], 10 * lvl) : "none" }} />
              <text x={x} y={y + 84} textAnchor="middle" fill={ink} fontFamily={t.fonts.mono} fontSize={22} letterSpacing={3} opacity={0.85}>
                {["L", "M", "S"][c]}
              </text>
            </g>
          );
        })}
        {/* incoming light */}
        {waves.map((w, i) =>
          w.d ? <path key={i} d={w.d} fill="none" stroke={w.color} strokeWidth={6} strokeLinecap="round" opacity={drain} style={{ filter: g(w.color, 8) }} /> : null,
        )}
        {/* signal on the nerve */}
        {dots.map((d, i) =>
          d ? <circle key={i} cx={d.x} cy={d.y} r={11} fill={d.col} opacity={d.a * drain} style={{ filter: g(d.col, 9) }} /> : null,
        )}
      </svg>
      {/* the colour seen: a swatch beside the brain */}
      {run ? (
        <div
          style={{
            position: "absolute",
            left: 1440,
            top: 690,
            width: 190,
            height: 190,
            borderRadius: 18,
            background: run.result,
            opacity: pSwatch * drain,
            transform: `scale(${0.85 + 0.15 * pSwatch})`,
            boxShadow: glow ? `0 0 60px ${run.result}, 0 0 140px ${run.result}` : "none",
            border: `3px solid ${ink}`,
          }}
        />
      ) : null}
      {run?.resultLabel ? (
        <div style={{ position: "absolute", left: 1400, width: 270, top: 905, textAlign: "center", fontFamily: t.fonts.mono, fontSize: 30, letterSpacing: 5, color: ink, ...rise(pSwatch * drain, 14) }}>
          {run.resultLabel}
        </div>
      ) : null}
      {run?.chip ? (
        <div
          style={{
            position: "absolute",
            left: 120,
            top: 150,
            padding: "14px 26px",
            background: t.colors.chip,
            border: `2px solid ${t.colors.accent}`,
            borderRadius: 10,
            fontFamily: t.fonts.mono,
            fontSize: 34,
            letterSpacing: 4,
            color: ink,
            ...rise(chipP * drain, 18),
          }}
        >
          {run.chip}
        </div>
      ) : null}
      {title ? (
        <div style={{ position: "absolute", left: 120, top: 70, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 5, color: t.colors.secondary, opacity: pDraw }}>
          {title}
        </div>
      ) : null}
      <div style={{ position: "absolute", right: 110, bottom: 70, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: t.colors.secondary, opacity: pDraw * 0.9 }}>
        ILLUSTRATION · SIMPLIFIED
      </div>
    </AbsoluteFill>
  );
};
