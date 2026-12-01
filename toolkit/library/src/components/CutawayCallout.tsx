import React from "react";
import { AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSource } from "../registry";
import { drift, reveal, rise, SLOW_OUT } from "../motion";

// VIS-075 CutawayCallout (mechanism-explainers study, 1 Dec 2026, option C; Sam: "C: Cut-away callout").
// A real photo stays on screen; at the one spot where the mechanism happens a thin leader line runs out to a
// magnifier circle that shows the inside, drawn in the theme's ink (study pattern 4: TED-Ed's magnifier off the
// eye, Branch's wireframe only where the ray lands). The photo around it softens and dims so the eye goes to the
// bubble, but stays real and visible. Inside, colour only on what carries the mechanism (pattern 6).
// Calm limits (register K): max 2 per act, 8 per episode, held at least 6 s; never over evidence pages or data.

export type CutawayInside = "retina" | "layers";
export type CutawayCalloutProps = {
  srcId: string; // a registered SRC photo
  focus: { x: number; y: number }; // px in the 1920x1080 frame: the spot being opened
  bubble?: { x: number; y: number; r?: number };
  inside?: CutawayInside;
  fireAtSec?: number; // when the cones inside light (retina)
  fire?: readonly [number, number, number];
  label?: string; // e.g. "THE RETINA, MAGNIFIED"
  tag?: string; // source tag for the photo, e.g. "EYE MODEL · WELLCOME COLLECTION"
  startSec?: number;
  glow?: boolean;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const CutawayCallout: React.FC<CutawayCalloutProps> = ({
  srcId, focus, bubble = { x: 1380, y: 520, r: 300 }, inside = "retina", fireAtSec = 3, fire = [1, 1, 0], label, tag, startSec = 0, glow = true,
}) => {
  useAssets(["VIS-075", "MOT-001", "MOT-002"]);
  const t = useTheme();
  const src = useSource(srcId);
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const ink = t.colors.ink;
  const R = bubble.r ?? 300;
  const pSoft = interpolate(frame / fps, [startSec + 0.8, startSec + 1.8], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pLine = interpolate(frame / fps, [startSec + 1.2, startSec + 2.0], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pBub = reveal(frame, fps, startSec + 1.8, 0.9);
  const pFire = interpolate(frame / fps, [fireAtSec, fireAtSec + 0.8], [0, 1], { ...clamp, easing: SLOW_OUT });
  const pLab = reveal(frame, fps, startSec + 2.4, 0.75);
  const cones = [t.colors.cones.L, t.colors.cones.M, t.colors.cones.S];
  const sc = drift(frame, durationInFrames, 0.02);
  // leader: from the focus ring to the bubble's nearest edge
  const dx = bubble.x - focus.x, dy = bubble.y - focus.y, dl = Math.hypot(dx, dy) || 1;
  const ex = bubble.x - (dx / dl) * R, ey = bubble.y - (dy / dl) * R;
  const lx = focus.x + (ex - focus.x) * pLine, ly = focus.y + (ey - focus.y) * pLine;

  const insideArt = () => {
    if (inside === "layers") {
      return [0, 1, 2, 3].map((k) => (
        <path key={k} d={`M ${bubble.x - R * 0.8} ${bubble.y - R * 0.45 + k * R * 0.3} Q ${bubble.x} ${bubble.y - R * 0.6 + k * R * 0.3} ${bubble.x + R * 0.8} ${bubble.y - R * 0.45 + k * R * 0.3}`} fill="none" stroke={ink} strokeWidth={4} opacity={0.85} />
      ));
    }
    // retina: a row of rods (thin) with three cones among them; light arrives from the left
    const items: React.ReactNode[] = [];
    const n = 11;
    for (let i = 0; i < n; i++) {
      const x = bubble.x - R * 0.72 + (i * (R * 1.44)) / (n - 1);
      const coneIdx = i === 3 ? 0 : i === 5 ? 1 : i === 7 ? 2 : -1;
      if (coneIdx < 0) {
        items.push(<rect key={i} x={x - 7} y={bubble.y - R * 0.42} width={14} height={R * 0.9} rx={7} fill="none" stroke={ink} strokeWidth={3} opacity={0.6} />);
      } else {
        const lvl = (fire[coneIdx as 0 | 1 | 2] ?? 0) * pFire;
        const c = cones[coneIdx] ?? ink;
        const y = bubble.y - R * 0.1;
        items.push(
          <path key={i} d={`M ${x - 22} ${y + R * 0.52} L ${x - 22} ${y - R * 0.05} Q ${x} ${y - R * 0.36} ${x + 22} ${y - R * 0.05} L ${x + 22} ${y + R * 0.52} Z`} fill={c} fillOpacity={lvl} stroke={ink} strokeWidth={4}
            style={{ filter: glow && lvl > 0.05 ? `drop-shadow(0 0 ${12 * lvl}px ${c}) drop-shadow(0 0 ${28 * lvl}px ${c})` : "none" }} />,
        );
      }
    }
    return items;
  };

  return (
    <AbsoluteFill style={{ background: t.colors.canvas }}>
      {/* the real photo, softened and dimmed away from the focus once the bubble opens */}
      <AbsoluteFill style={{ transform: `scale(${sc})` }}>
        <Img src={src} style={{ width: "100%", height: "100%", objectFit: "cover", filter: `blur(${(pSoft * 3).toFixed(2)}px) brightness(${(1 - 0.38 * pSoft).toFixed(3)}) saturate(${(1 - 0.3 * pSoft).toFixed(3)})` }} />
        {/* the focus stays sharp: a clear window cut back over the spot */}
        <div style={{ position: "absolute", left: focus.x - 95, top: focus.y - 95, width: 190, height: 190, borderRadius: "50%", overflow: "hidden", opacity: pSoft }}>
          <Img src={src} style={{ position: "absolute", left: -(focus.x - 95), top: -(focus.y - 95), width: 1920, height: 1080, objectFit: "cover" }} />
        </div>
      </AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <circle cx={focus.x} cy={focus.y} r={95} fill="none" stroke={t.colors.accent} strokeWidth={4} opacity={pSoft}
          style={{ filter: glow ? `drop-shadow(0 0 10px ${t.colors.accent})` : "none" }} />
        <line x1={focus.x} y1={focus.y} x2={lx} y2={ly} stroke={t.colors.accent} strokeWidth={3} opacity={pLine > 0 ? 1 : 0} />
        <g opacity={pBub} style={{ transformOrigin: `${bubble.x}px ${bubble.y}px`, transform: `scale(${0.9 + 0.1 * pBub})` }}>
          <circle cx={bubble.x} cy={bubble.y} r={R} fill={t.colors.panel} stroke={ink} strokeWidth={6} />
          <clipPath id="cut-bub">
            <circle cx={bubble.x} cy={bubble.y} r={R - 4} />
          </clipPath>
          <g clipPath="url(#cut-bub)">{insideArt()}</g>
        </g>
      </svg>
      {label ? (
        <div style={{ position: "absolute", left: bubble.x - R, width: 2 * R, top: bubble.y + R + 26, textAlign: "center", fontFamily: t.fonts.mono, fontSize: 26, letterSpacing: 5, color: ink, ...rise(pLab, 14) }}>
          {label}
        </div>
      ) : null}
      <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: ink, opacity: 0.85 * pBub, textAlign: "right" }}>
        {tag ? <div style={{ marginBottom: 8 }}>{tag}</div> : null}
        ILLUSTRATION · SIMPLIFIED
      </div>
    </AbsoluteFill>
  );
};
