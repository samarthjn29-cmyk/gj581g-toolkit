import React from "react";
import { AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useSourceFile } from "../registry";

// The subject's own page, pale and large, as a ground layer (Vox's banknote ground; grounds v3, WCL-E02 act 1,
// 2 Dec 2026: director/ep02-act01_grounds_v3.md 3.1.2 and 3.3.1). Used by Ground `paper.source` (LOK-027) and
// EngravingPlate `underlay` (VIS-078). Never over ink: the caller draws it under the shot's art.
export type GroundSource = {
  srcId: string;
  file?: string;
  size: readonly [number, number];
  crop?: readonly [number, number, number, number]; // x, y, w, h in source px: only this part is laid down
  focus?: readonly [number, number];
  zoom?: number;
  opacity?: number;
  inSec?: number; // fades in over 0.6 s from here (shot seconds)
  outSec?: number; // fades out over 0.6 s from here
  blurPx?: number; // WCL-E02 act 2 (Sam 3 Dec 2026, no plain grounds): the page or photo softened behind the words (0-24 px)
  blend?: "multiply" | "soft-light" | "screen" | "overlay"; // in place of the ground's default blend (screen: a dark page lifted out of a dark desk)
};

const coverBox = (size: readonly [number, number], scale: number, focus: readonly [number, number] = [0.5, 0.5]) => {
  const s = Math.max(1920 / size[0], 1080 / size[1]) * scale;
  const w = size[0] * s;
  const h = size[1] * s;
  return { left: Math.min(0, Math.max(1920 - w, 960 - focus[0] * w)), top: Math.min(0, Math.max(1080 - h, 540 - focus[1] * h)), width: w, height: h, s };
};

export const PaleSource: React.FC<{ s: GroundSource; range: readonly [number, number]; blend: React.CSSProperties["mixBlendMode"]; z?: number; who: string }> = ({ s, range, blend, z = 1, who }) => {
  const src = useSourceFile(s.srcId, s.file);
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const op = s.opacity ?? (range[0] + range[1]) / 2;
  if (op < range[0] || op > range[1]) throw new Error(`${who}: source opacity ${op} is outside ${range[0]}-${range[1]}.`);
  const t = frame / fps;
  const fin = s.inSec !== undefined ? interpolate(t, [s.inSec, s.inSec + 0.6], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  const fout = s.outSec !== undefined ? interpolate(t, [s.outSec, s.outSec + 0.6], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  const c = s.crop ?? [0, 0, s.size[0], s.size[1]];
  const box = coverBox([c[2], c[3]], s.zoom ?? 1.15, s.focus);
  if (s.blurPx !== undefined && (s.blurPx < 0 || s.blurPx > 24)) throw new Error(`${who}: source blur ${s.blurPx} is outside 0-24 px.`);
  return (
    <AbsoluteFill style={{ overflow: "hidden", mixBlendMode: s.blend ?? blend, filter: s.blurPx ? `blur(${s.blurPx}px)` : undefined, opacity: op * fin * fout, transform: `scale(${z})`, transformOrigin: "50% 50%" }}>
      <div style={{ position: "absolute", left: box.left, top: box.top, width: box.width, height: box.height, overflow: "hidden" }}>
        <Img src={src} style={{ position: "absolute", left: -c[0] * box.s, top: -c[1] * box.s, width: s.size[0] * box.s, height: s.size[1] * box.s, maxWidth: "none", filter: "grayscale(0.7) sepia(0.2) contrast(0.9)" }} />
      </div>
    </AbsoluteFill>
  );
};

/** a warm pool of light (soft-light), drawn as light over whatever it lies on */
export const LightPool: React.FC<{ at: readonly [number, number]; size?: number; strength?: number; who: string }> = ({ at, size = 900, strength = 0.2, who }) => {
  if (strength < 0 || strength > 0.35) throw new Error(`${who}: light strength ${strength} is outside 0-0.35.`);
  return <AbsoluteFill style={{ background: `radial-gradient(circle at ${at[0]}px ${at[1]}px, rgba(255,240,215,${strength}) 0%, transparent ${size}px)`, mixBlendMode: "soft-light", pointerEvents: "none" }} />;
};
