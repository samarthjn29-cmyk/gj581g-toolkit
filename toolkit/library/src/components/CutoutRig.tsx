import React from "react";
import { AbsoluteFill, Img, interpolate, spring, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";
import { drift } from "../motion";

// VIS-034 CutoutRig (objects study, 1 Dec 2026; Sam: "Do 2 to 7 and do the study too"). Real cut-out objects made
// physical, the way Vox and Johnny Harris build theirs:
//  2. thickness and depth - a paper edge (the cut-out's own silhouette, offset in the paper colour), a slight 3D tilt
//     that eases as it lands, and a shadow that belongs to the light: soft and far while it is in the air, tight and
//     dark once it rests;
//  3. one finish per frame - `finish` is set on the rig, not per object, so every object in the frame shares it:
//     "paper" (white paper border), "print" (paper border + halftone dots), "clean" (no border, shadow only);
//  4. objects that act on each other - secondary motion on landing (a small paper flex that settles), a hanging tag
//     that swings and settles a beat late, and `push`: an arriving object nudges a resting one aside;
//  5. marks anchored to the object's own parts - rings, underlines, brackets and arrows given in the object's own
//     pixel coordinates, so they ride with it through tilt, flex and push.
// Calm limits (register K): max 3 objects a shot, one entrance each (0.6-1.0 s), tilt at most 8 degrees, the flex at
// most 2 degrees; registered cut-outs only, with their source chip; never a real person animated (VIS-060's rule).

type XY = readonly [number, number];
export type RigMark = {
  kind: "ring" | "underline" | "bracket" | "arrow";
  at: XY; // object-local px (in the cut-out's own pixel frame)
  r?: number; // ring radius / underline half-length, object px
  atSec: number;
  offSec?: number; // shot seconds: the mark fades out over 0.3 s ending here (Sam, 3 Dec 2026)
  label?: string;
};
export type RigObject = {
  srcId: string;
  file?: string;
  size: XY; // cut-out pixel size
  at: XY; // resting centre, frame px
  w: number; // width on screen, px
  atSec: number; // entrance start
  from?: "left" | "right" | "top" | "bottom";
  tilt?: number; // degrees of 3D tilt at the start of the entrance (eases to a resting 1-2 deg)
  rest?: number; // resting z-rotation, degrees
  tag?: { text: string; atSec: number; side?: "left" | "right" }; // a hanging kraft tag on a string
  marks?: RigMark[];
  push?: { atSec: number; by: XY }; // nudged aside by another object's arrival
  chip?: string; // source chip under the object
};
export type CutoutRigProps = {
  objects: RigObject[];
  finish?: "paper" | "print" | "clean";
  lightFrom?: "top-left" | "top" | "top-right";
  startSec?: number;
  round?: number; // corner radius (px) of a rectangular print: archival on a rounded card over its own blur (study option B, 2 Dec 2026)
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export const CutoutRig: React.FC<CutoutRigProps> = ({ objects, finish = "paper", lightFrom = "top-left", round = 0 }) => {
  useAssets(["VIS-034", "MOT-001"]);
  if (objects.length > 3) throw new Error("CutoutRig: at most 3 objects in a shot (calm limit).");
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const time = frame / fps;
  const lx = lightFrom === "top-left" ? 1 : lightFrom === "top-right" ? -1 : 0; // shadow falls away from the light
  const paper = "#F7F1E6";

  return (
    <AbsoluteFill style={{ transform: `scale(${drift(frame, durationInFrames, 0.015)})` }}>
      {objects.map((o, i) => {
        return <RigItem key={i} o={o} i={i} time={time} fps={fps} frame={frame} finish={finish} round={round} lx={lx} paper={paper} ink={t.colors.ink} accent={t.colors.accent} mono={t.fonts.mono} chipBg={t.colors.chip} />;
      })}
    </AbsoluteFill>
  );
};

const RigItem: React.FC<{
  o: RigObject; i: number; time: number; fps: number; frame: number; finish: "paper" | "print" | "clean"; round: number; lx: number; paper: string; ink: string; accent: string; mono: string; chipBg: string;
}> = ({ o, time, fps, frame, finish, round, lx, paper, ink, accent, mono, chipBg }) => {
  const src = useSourceFile(o.srcId, o.file);
  const tilt0 = Math.min(8, o.tilt ?? 6);
  const enterSec = 0.85;
  // entrance: travel with a slow-out, then land (p 0..1); spring after landing drives the flex and shadow
  const p = interpolate(time, [o.atSec, o.atSec + enterSec], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) });
  const landF = Math.round((o.atSec + enterSec) * fps);
  const settle = spring({ frame: frame - landF, fps, config: { damping: 14, stiffness: 120, mass: 0.7 } }); // 0 -> 1 with a little life
  const landed = frame >= landF;
  const flex = landed ? (1 - settle) * 2 * Math.sign(Math.sin((frame - landF) / 3) || 1) * Math.exp(-(frame - landF) / 10) : 0; // <= 2 deg, dies quickly
  const off = 1300;
  const dir = o.from ?? "bottom";
  const dx = dir === "left" ? -off : dir === "right" ? off : 0;
  const dy = dir === "top" ? -off * 0.7 : dir === "bottom" ? off * 0.7 : 0;
  const push = o.push ? interpolate(time, [o.push.atSec, o.push.atSec + 0.5], [0, 1], { ...clamp, easing: (x) => 1 - Math.pow(1 - x, 3) }) : 0;
  const x = o.at[0] + dx * (1 - p) + (o.push ? o.push.by[0] * push : 0);
  const y = o.at[1] + dy * (1 - p) + (o.push ? o.push.by[1] * push : 0);
  const h = (o.w * o.size[1]) / o.size[0];
  const scale = o.w / o.size[0]; // object px -> screen px
  const rot = (o.rest ?? -2) + (1 - p) * (dir === "left" ? -10 : dir === "right" ? 10 : 4) + flex + (o.push ? push * 2.5 : 0);
  const tiltX = tilt0 * (1 - p) + 1.5; // eases to a resting tilt
  // shadow: lifted (soft, far, light) in the air; tight and dark when resting
  const air = landed ? 1 - settle : 1;
  const sBlur = 6 + 30 * air, sDist = 6 + 28 * air, sAlpha = 0.42 - 0.2 * air;
  const border = finish === "clean" ? 0 : Math.max(5, o.w * 0.018);
  const dotMask = finish === "print";
  const vis = p > 0 ? 1 : 0;

  return (
    <div style={{ position: "absolute", left: x - o.w / 2, top: y - h / 2, width: o.w, height: h, opacity: vis, perspective: 1400 }}>
      <div style={{ position: "absolute", inset: 0, transform: `rotateX(${tiltX}deg) rotateZ(${rot}deg)`, transformOrigin: "50% 80%" }}>
        {/* the shadow, cast away from the light */}
        <Img src={src} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", borderRadius: round, filter: `brightness(0) blur(${sBlur}px)`, opacity: sAlpha, transform: `translate(${lx * sDist}px, ${sDist}px)` }} />
        {/* the paper edge: the silhouette grown outward in paper colour (thickness reads at its lower right) */}
        {border > 0 ? (
          <Img src={src} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", borderRadius: round,
            filter: `brightness(0) invert(1) drop-shadow(0 0 0 ${paper}) drop-shadow(${border}px 0 0 ${paper}) drop-shadow(-${border}px 0 0 ${paper}) drop-shadow(0 ${border}px 0 ${paper}) drop-shadow(0 -${border}px 0 ${paper}) drop-shadow(1.5px 2.5px 0 #C9BFAE)` }} />
        ) : null}
        <Img src={src} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", borderRadius: round }} />
        {dotMask ? (
          <div style={{ position: "absolute", inset: 0, WebkitMaskImage: `url(${src})`, maskImage: `url(${src})`, WebkitMaskSize: "100% 100%", maskSize: "100% 100%",
            backgroundImage: "radial-gradient(rgba(20,14,10,0.30) 28%, transparent 31%)", backgroundSize: "7px 7px", mixBlendMode: "multiply" }} />
        ) : null}
        {/* marks anchored to the object's own parts */}
        <svg width={o.w} height={h} style={{ position: "absolute", inset: 0, overflow: "visible" }}>
          {(o.marks ?? []).map((m, k) => {
            const q = m.offSec === undefined ? 1 : interpolate(time, [m.offSec - 0.3, m.offSec], [1, 0], clamp);
            return q <= 0 ? null : <g key={k} opacity={q}>{((): React.ReactNode => {
            const mp = interpolate(time, [m.atSec, m.atSec + 0.6], [0, 1], { ...clamp, easing: (z) => 1 - Math.pow(1 - z, 3) });
            if (mp <= 0) return null;
            const cx = m.at[0] * scale, cy = m.at[1] * scale, r = (m.r ?? 60) * scale;
            const glow = `drop-shadow(0 0 6px ${accent})`;
            if (m.kind === "ring") {
              const c = 2 * Math.PI * r;
              return (
                <g key={k} style={{ filter: glow }}>
                  <circle cx={cx} cy={cy} r={r * (1.25 - 0.25 * mp)} fill="none" stroke={accent} strokeWidth={5} strokeDasharray={c * 1.3} strokeDashoffset={c * 1.3 * (1 - mp)} strokeLinecap="round" transform={`rotate(-80 ${cx} ${cy})`} />
                </g>
              );
            }
            if (m.kind === "underline") return <path key={k} d={`M ${cx - r} ${cy} Q ${cx} ${cy + 6} ${cx - r + 2 * r * mp} ${cy - 2}`} stroke={accent} strokeWidth={6} fill="none" strokeLinecap="round" style={{ filter: glow }} />;
            if (m.kind === "bracket") return <path key={k} d={`M ${cx - r + 18} ${cy - r} L ${cx - r} ${cy - r} L ${cx - r} ${cy + r} L ${cx - r + 18} ${cy + r} M ${cx + r - 18} ${cy - r} L ${cx + r} ${cy - r} L ${cx + r} ${cy + r} L ${cx + r - 18} ${cy + r}`} stroke={accent} strokeWidth={5} fill="none" opacity={mp} style={{ filter: glow }} />;
            // arrow: from up-left outside the object to the point
            const ax = cx - 140 * mp, ay = cy - 110 * mp;
            return <g key={k} style={{ filter: glow }}><path d={`M ${cx - 140} ${cy - 110} L ${ax === cx - 140 ? cx - 139 : cx - 18} ${ay === cy - 110 ? cy - 109 : cy - 14}`} stroke={accent} strokeWidth={5} fill="none" strokeLinecap="round" opacity={mp} /><path d={`M ${cx - 6} ${cy - 2} l -26 -6 l 12 -20 z`} fill={accent} opacity={mp} /></g>;
            })()}</g>;
          })}
        </svg>
        {/* labels for marks: they ride with the object too */}
        {(o.marks ?? []).map((m, k) =>
          m.label ? (
            <div key={k} style={{ position: "absolute", left: m.at[0] * scale + (m.r ?? 60) * scale + 14, top: m.at[1] * scale - 18, whiteSpace: "nowrap", fontFamily: mono, fontSize: 24, letterSpacing: 3, color: ink, background: chipBg, padding: "4px 10px", borderRadius: 6,
              opacity: interpolate(time, [m.atSec + 0.3, m.atSec + 0.8], [0, 1], clamp) * (m.offSec === undefined ? 1 : interpolate(time, [m.offSec - 0.3, m.offSec], [1, 0], clamp)) }}>
              {m.label}
            </div>
          ) : null,
        )}
      </div>
      {/* hanging tag: a string from the object's top edge, the tag swings and settles a beat late */}
      {o.tag ? <HangingTag tag={o.tag} w={o.w} time={time} fps={fps} mono={mono} ink={ink} /> : null}
      {o.chip ? (
        <div style={{ position: "absolute", left: 0, right: 0, top: h + 26, textAlign: "center", fontFamily: mono, fontSize: 18, letterSpacing: 3, color: ink, opacity: interpolate(time, [o.atSec + enterSec, o.atSec + enterSec + 0.4], [0, 0.9], clamp) }}>
          {o.chip}
        </div>
      ) : null}
    </div>
  );
};

const HangingTag: React.FC<{ tag: NonNullable<RigObject["tag"]>; w: number; time: number; fps: number; mono: string; ink: string }> = ({ tag, w, time, mono, ink }) => {
  const tt = time - tag.atSec;
  if (tt < 0) return null;
  const drop = Math.min(1, tt / 0.35);
  const swing = 14 * Math.exp(-tt * 2.2) * Math.cos(tt * 7.5); // damped pendulum, degrees
  const left = tag.side === "left" ? w * 0.12 : w * 0.82;
  return (
    <div style={{ position: "absolute", left, top: -8, width: 2, height: 1, transformOrigin: "0 0", transform: `rotate(${swing}deg)` }}>
      <div style={{ position: "absolute", left: 0, top: 0, width: 2, height: 90 * drop, background: "#8A7A63" }} />
      <div style={{ position: "absolute", left: -70, top: 90 * drop - 4, padding: "10px 16px", background: "#C8A47A", color: "#2A1F14", fontFamily: mono, fontSize: 22, letterSpacing: 3, whiteSpace: "nowrap",
        clipPath: "polygon(12% 0, 100% 0, 100% 100%, 12% 100%, 0 50%)", paddingLeft: 30, boxShadow: "2px 4px 8px rgba(0,0,0,0.3)", opacity: drop }}>
        {tag.text}
      </div>
    </div>
  );
};
