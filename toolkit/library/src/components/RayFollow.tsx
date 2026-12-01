import React from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets } from "../registry";
import { reveal, rise, SLOW_OUT } from "../motion";

// VIS-021 RayParticles, follow-one mode (mechanism-explainers study, 1 Dec 2026, option B; Sam: "B: Follow one ray").
// Study pattern 2-3 (Branch Education, ray tracing 6:35-7:14): first the honest mess - many rays fanning out from a
// light, too many to follow (about 2 s) - then everything fades but one, and the camera rides that ray to where it
// lands, where the target is named (and can be opened next with CutawayCallout VIS-075). Rays are drawn lines,
// not the 40-particle stream, so the particle cap does not apply; one travelling spark rides the chosen ray.
// Calm limits (register K, VIS-021): follow-one at most 1 per act; the ride 3-6 s.

export type RayFollowProps = {
  source?: { x: number; y: number };
  target?: { x: number; y: number }; // where the chosen ray lands
  rays?: number; // in the flood (<= 90)
  color?: string; // the light's colour (default: warm white)
  floodSec?: number; // flood before the others fade (default 2.0)
  rideSec?: number; // camera ride along the chosen ray (3-6 s)
  zoom?: number; // camera scale at the landing (default 2.6)
  targetLabel?: string;
  targetArt?: "geranium" | "eye" | "none";
  startSec?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const rnd = (i: number) => {
  const x = Math.sin(i * 91.7 + 13.3) * 43758.5453;
  return x - Math.floor(x);
};

export const RayFollow: React.FC<RayFollowProps> = ({
  source = { x: 260, y: 230 }, target = { x: 1450, y: 760 }, rays = 70, color = "#FFF3D6", floodSec = 2.0, rideSec = 4.0, zoom = 2.6,
  targetLabel, targetArt = "geranium", startSec = 0,
}) => {
  useAssets(["VIS-021", "MOT-002"]);
  if (rideSec < 3 || rideSec > 6) throw new Error("RayFollow: the ride is 3-6 s (calm limit).");
  if (rays > 90) throw new Error("RayFollow: at most 90 rays in the flood.");
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps - startSec;
  const ang0 = Math.atan2(target.y - source.y, target.x - source.x);
  const L = 2600;
  // flood: rays grow out from the source over 1 s, hold, then all but the chosen one fade over 0.7 s
  const pGrow = interpolate(time, [0, 1.0], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pFade = interpolate(time, [floodSec, floodSec + 0.7], [1, 0], clamp);
  const r0 = floodSec + 0.5, r1 = r0 + rideSec; // ride window
  const pRide = interpolate(time, [r0, r1], [0, 1], { ...clamp, easing: (x) => (x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2) });
  // the spark on the chosen ray, and the camera centred on it, scaling up
  const sx = source.x + (target.x - source.x) * pRide, sy = source.y + (target.y - source.y) * pRide;
  const sc = interpolate(pRide, [0, 0.35, 1], [1, zoom * 0.8, zoom]);
  const camX = interpolate(pRide, [0, 0.2], [960, sx], clamp) , camY = interpolate(pRide, [0, 0.2], [540, sy], clamp);
  const cx = pRide > 0.2 ? sx : camX, cy = pRide > 0.2 ? sy : camY;
  const tx = 960 - cx * sc, ty = 540 - cy * sc;
  const pLand = interpolate(time, [r1 - 0.2, r1 + 0.5], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pLab = reveal(frame, 30, startSec + r1 + 0.1, 0.75);
  const glow = (c: string, r: number) => `drop-shadow(0 0 ${r}px ${c}) drop-shadow(0 0 ${r * 2.5}px ${c})`;

  return (
    <AbsoluteFill style={{ overflow: "hidden" }}>
      <AbsoluteFill style={{ transform: `translate(${tx}px, ${ty}px) scale(${sc})`, transformOrigin: "0 0" }}>
        <svg width={1920} height={1080} style={{ overflow: "visible" }}>
          {/* the flood */}
          {Array.from({ length: rays }, (_, i) => {
            const a = ang0 + (rnd(i) - 0.5) * 2.2;
            const len = L * pGrow * (0.6 + 0.4 * rnd(i + 50));
            return (
              <line key={i} x1={source.x} y1={source.y} x2={source.x + Math.cos(a) * len} y2={source.y + Math.sin(a) * len}
                stroke={color} strokeWidth={1.6} opacity={0.32 * pFade} />
            );
          })}
          {/* the chosen ray */}
          <line x1={source.x} y1={source.y} x2={source.x + (target.x - source.x) * Math.max(pGrow, 0)} y2={source.y + (target.y - source.y) * Math.max(pGrow, 0)}
            stroke={color} strokeWidth={3} opacity={0.5 + 0.5 * (1 - pFade)} style={{ filter: glow(color, 4) }} />
          {/* the source */}
          <circle cx={source.x} cy={source.y} r={22} fill={color} style={{ filter: glow(color, 18) }} />
          {/* target */}
          {targetArt === "geranium" ? (
            <g transform={`translate(${target.x} ${target.y})`} opacity={0.9}>
              {[0, 1, 2, 3, 4].map((k) => {
                const a = (k / 5) * Math.PI * 2;
                return <ellipse key={k} cx={Math.cos(a) * 26} cy={Math.sin(a) * 26} rx={24} ry={16} transform={`rotate(${(a * 180) / Math.PI} ${Math.cos(a) * 26} ${Math.sin(a) * 26})`} fill="none" stroke={t.colors.ink} strokeWidth={2.5} />;
              })}
              <circle r={9} fill="none" stroke={t.colors.ink} strokeWidth={2.5} />
              <circle r={60} fill="#E8475F" opacity={0.55 * pLand} style={{ filter: glow("#E8475F", 14) }} />
            </g>
          ) : targetArt === "eye" ? (
            <g transform={`translate(${target.x} ${target.y})`}>
              <ellipse rx={70} ry={38} fill="none" stroke={t.colors.ink} strokeWidth={3} />
              <circle r={22} fill={t.colors.ink} opacity={0.9} />
              <circle r={50} fill={color} opacity={0.35 * pLand} style={{ filter: glow(color, 12) }} />
            </g>
          ) : null}
          {/* the spark riding the chosen ray */}
          {pRide > 0 && pRide < 1 ? <circle cx={sx} cy={sy} r={7} fill="#FFFFFF" style={{ filter: glow(color, 10) }} /> : null}
        </svg>
      </AbsoluteFill>
      {targetLabel ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: 760, textAlign: "center" }}>
          <span style={{ padding: "12px 24px", background: t.colors.chip, border: `2px solid ${t.colors.accent}`, borderRadius: 10, fontFamily: t.fonts.mono, fontSize: 32, letterSpacing: 4, color: t.colors.ink, display: "inline-block", ...rise(pLab, 16) }}>
            {targetLabel}
          </span>
        </div>
      ) : null}
      <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: t.colors.secondary, opacity: 0.9 }}>ILLUSTRATION · SIMPLIFIED</div>
    </AbsoluteFill>
  );
};
