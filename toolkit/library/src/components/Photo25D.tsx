import React from "react";
import { AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";

// VIS-031 Photo25D (objects study, 1 Dec 2026; Sam: "Do 2 to 7"): a still photo given depth without changing it.
// The registered photo is the far plane; its registered cut-out (the subject, same row) is the near plane. The camera
// moves once: the far plane slides less and softens, the near plane slides more and stays sharp, with a contact
// shadow behind it, so the subject separates from its ground (Johnny Harris photos that "move in depth";
// r/finalcutpro: real separation beats a Ken Burns zoom). Optional `isolate`: the far plane dims and greys while the
// subject stays full colour - Vox's anatomy-plate move (Ozempic 3:13-3:23: the plate dims, the pancreas stays lit).
// Calm limits (register K): one move per shot, travel at most 60 px, near/far scale gap at most 6%; only photos whose
// licence allows changes; never alter a person's look; 4-8 s.

export type Photo25DProps = {
  srcId: string;
  plateFile?: string; // the photo (default: the row's first file)
  cutFile: string; // the subject cut out of the same photo, same pixel size
  move?: "left" | "right" | "in" | "out";
  isolateAtSec?: number; // from here the far plane dims and greys, the subject stays lit
  label?: { text: string; at: readonly [number, number]; atSec: number };
  tag?: string;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = (x: number) => (x < 0.5 ? 2 * x * x : 1 - Math.pow(-2 * x + 2, 2) / 2);

export const Photo25D: React.FC<Photo25DProps> = ({ srcId, plateFile, cutFile, move = "right", isolateAtSec, label, tag }) => {
  useAssets(["VIS-031"]);
  const t = useTheme();
  const plate = useSourceFile(srcId, plateFile);
  const cut = useSourceFile(srcId, cutFile);
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const p = ease(Math.min(1, frame / Math.max(1, durationInFrames - 1)));
  const dir = move === "left" ? -1 : move === "right" ? 1 : 0;
  const farX = dir * 22 * p, nearX = dir * 60 * p;
  const zoom = move === "in" ? 1 : move === "out" ? -1 : 0;
  const farS = 1.06 + zoom * 0.02 * p, nearS = 1.06 + zoom * 0.06 * p + 0.012 * p;
  const iso = isolateAtSec !== undefined ? interpolate(frame / fps, [isolateAtSec, isolateAtSec + 0.8], [0, 1], clamp) : 0;
  const pl = label ? interpolate(frame / fps, [label.atSec, label.atSec + 0.6], [0, 1], clamp) : 0;
  return (
    <AbsoluteFill style={{ overflow: "hidden", background: t.colors.canvas }}>
      <Img src={plate} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover",
        transform: `translateX(${farX}px) scale(${farS})`, filter: `blur(${(0.6 + 1.6 * p).toFixed(2)}px) brightness(${(1 - 0.45 * iso).toFixed(3)}) saturate(${(1 - 0.6 * iso).toFixed(3)})` }} />
      {/* contact shadow: the subject's silhouette, dark and soft, just behind it */}
      <Img src={cut} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", transform: `translate(${nearX + 10}px, 12px) scale(${nearS})`,
        filter: "brightness(0) blur(14px)", opacity: 0.35 + 0.15 * iso }} />
      <Img src={cut} style={{ position: "absolute", inset: 0, width: "100%", height: "100%", objectFit: "cover", transform: `translateX(${nearX}px) scale(${nearS})`,
        filter: iso > 0 ? `drop-shadow(0 0 ${18 * iso}px rgba(255,240,210,${(0.35 * iso).toFixed(2)}))` : undefined }} />
      {label ? (
        <div style={{ position: "absolute", left: label.at[0], top: label.at[1], fontFamily: t.fonts.serif, fontSize: 54, color: "#FFF7EC", textShadow: "0 2px 12px rgba(0,0,0,0.5)", opacity: pl, transform: `translateY(${(1 - pl) * 14}px)` }}>
          {label.text}
        </div>
      ) : null}
      {tag ? <div style={{ position: "absolute", right: 110, bottom: 64, fontFamily: t.fonts.mono, fontSize: 20, letterSpacing: 4, color: "#FFF7EC", opacity: 0.85 }}>{tag}</div> : null}
    </AbsoluteFill>
  );
};
