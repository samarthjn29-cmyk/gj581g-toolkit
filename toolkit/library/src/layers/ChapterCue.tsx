import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { reveal, rise, sec } from "../motion";

// The one chapter-card style of WCL-E01 (Sam, 1 Dec 2026: "Fix bugs + chapter cards (Recommended)"; the act 4-6
// style): "N · TITLE" in the headline face at 76 px / 600, wiped in left to right with a small rise, standing on
// the act's own opening world. Same look as SpectrumStrip's titleCue and PerspectiveGrid's title (acts 4-6), so
// those stay as rendered. `untilSec`: wipes out again (0.45 s) while the shot carries on.
export type ChapterCueSpec = { text: string; atSec?: number; untilSec?: number; x?: number; y?: number; size?: number; color?: string; halo?: boolean };
// halo: a soft dark shadow behind light letters, for a card over a world that changes from light to dark under it
// (act 1: the Earth fly-in, cream letters as act 4's card on its dark room).

export const ChapterCue: React.FC<{ spec: ChapterCueSpec }> = ({ spec }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const size = spec.size ?? 76;
  const pin = reveal(frame, fps, spec.atSec ?? 0.2, 0.7);
  const pout =
    spec.untilSec === undefined
      ? 1
      : interpolate(frame, [sec(spec.untilSec, fps), sec(spec.untilSec + 0.45, fps)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const wipe = Math.min(pin, pout);
  if (wipe <= 0.001) return null;
  return (
    <div
      style={{
        position: "absolute",
        left: spec.x ?? 210,
        top: (spec.y ?? 440) - size,
        fontFamily: t.fonts.headline,
        fontWeight: 600,
        fontSize: size,
        color: spec.color ?? t.colors.ink,
        whiteSpace: "nowrap",
        textShadow: spec.halo ? "0 2px 4px rgba(12,10,8,0.75), 0 0 22px rgba(12,10,8,0.55)" : undefined,
        ...rise(pin),
        clipPath: `inset(0 ${(1 - wipe) * 100}% 0 0)`,
      }}
    >
      {spec.text}
    </div>
  );
};
