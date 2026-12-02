import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useAssets } from "../registry";
import { useTheme } from "../themes";
import { drift } from "../motion";
import { KeywordChips, QuoteChips, type KeywordPanel, type QuotePanel } from "./Chips";
import { Sticker, type StickerSpec } from "./Sticker";
import { SpectrumRows, type SpectrumRow } from "./SpectrumParts";
import { OverlayRays, type OverlayRaySpec } from "./OverlayRays";
import { Label, type LabelSpec } from "./Label";
import { DatelineTag, type DatelineTagProps } from "../components/DatelineTag";

// A shot's overlay plane (Within Motion blend, act 3): keyword chips (TXT-024), quote chips (TXT-025) and stickers
// (VIS-060, VIS-061 objects) laid over any component, in frame px and shot seconds. It belongs to the shot, so it
// leaves with it (carried off by a glide, wiped by a drafting line, dropped by a cut on action, blurred by a match).
// `drift`: stickers ride the component's own slow drift (EyeDiagram 0.02) so they stay with the drawing.
// act 5 (Builders 3 and 5): `spectrum` labelled strips (VIS-014) and `rays` along paths (VIS-021) over any component
// WCL-E02 act 1 Gate 2 (2 Dec 2026): `labels` mono tags (TXT-010: honesty tags, names, source and page tags) and `tag`
// a dateline (TXT-011) over any component, for components that draw none of their own (EngravingPlate VIS-078 leaves
// its honesty tags to the episode layer: "Honesty tags are the episode layer's, not the plate's").
// `marks`: an accent ring on a named part (objects rule 4) or a thin leader from it, in frame px and shot seconds
export type OverlayMark = { kind: "ring" | "leader"; atSec: number; at: readonly [number, number]; r?: number; to?: readonly [number, number] };
export type ShotOverlaySpec = { chips?: KeywordPanel[]; quotes?: QuotePanel[]; stickers?: StickerSpec[]; drift?: number; spectrum?: SpectrumRow[]; rays?: OverlayRaySpec[]; labels?: LabelSpec[]; tag?: DatelineTagProps; marks?: OverlayMark[] };

const Marks: React.FC<{ marks: OverlayMark[] }> = ({ marks }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
      {marks.map((m, i) => {
        const p = Math.min(1, Math.max(0, (frame / fps - m.atSec) / 0.45));
        if (p <= 0) return null;
        const e = 1 - Math.pow(1 - p, 3);
        if (m.kind === "ring") {
          const r = m.r ?? 60;
          const C = 2 * Math.PI * r;
          return <circle key={i} cx={m.at[0]} cy={m.at[1]} r={r} fill="none" stroke={t.colors.accent} strokeWidth={6} strokeDasharray={C} strokeDashoffset={C * (1 - e)} transform={`rotate(-90 ${m.at[0]} ${m.at[1]})`} style={{ filter: `drop-shadow(0 0 6px ${t.colors.accent})` }} />;
        }
        const to = m.to ?? m.at;
        return <line key={i} x1={m.at[0]} y1={m.at[1]} x2={m.at[0] + (to[0] - m.at[0]) * e} y2={m.at[1] + (to[1] - m.at[1]) * e} stroke={t.colors.accent} strokeWidth={3} strokeLinecap="round" />;
      })}
    </svg>
  );
};

export const ShotOverlay: React.FC<{ spec: ShotOverlaySpec }> = ({ spec }) => {
  const st = spec.stickers ?? [];
  useAssets([
    ...((spec.chips ?? []).length ? ["TXT-024"] : []),
    ...((spec.quotes ?? []).length ? ["TXT-025"] : []),
    ...(st.length ? ["VIS-060"] : []),
    ...(st.some((s) => s.object) ? ["VIS-061"] : []),
    ...st.map((s) => s.srcId),
    ...((spec.spectrum ?? []).length ? ["VIS-014"] : []),
    ...((spec.rays ?? []).length ? ["VIS-021"] : []),
    ...((spec.labels ?? []).length ? ["TXT-010"] : []),
    ...(spec.tag ? ["TXT-011"] : []),
  ]);
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  const d = spec.drift ?? 0;
  // one sticker entrance at a time: a pop lasts 0.6 s
  const starts = st.map((s) => s.atSec).sort((a, b) => a - b);
  for (let i = 1; i < starts.length; i++) if (starts[i] - starts[i - 1] < 0.6 - 1e-6) throw new Error("ShotOverlay: one sticker entrance at a time (0.6 s apart).");
  return (
    <AbsoluteFill style={{ pointerEvents: "none" }}>
      {(spec.rays ?? []).length ? <OverlayRays rays={spec.rays!} /> : null}
      {(spec.spectrum ?? []).length ? <SpectrumRows rows={spec.spectrum!} /> : null}
      <AbsoluteFill style={{ transform: d ? `scale(${drift(frame, durationInFrames, d)})` : undefined }}>
        {st.map((s, i) => (
          <Sticker key={i} s={s} />
        ))}
      </AbsoluteFill>
      {(spec.marks ?? []).length ? <Marks marks={spec.marks!} /> : null}
      {(spec.quotes ?? []).map((q, i) => (
        <QuoteChips key={`q${i}`} panel={q} />
      ))}
      {(spec.chips ?? []).map((c, i) => (
        <KeywordChips key={`c${i}`} panel={c} />
      ))}
      {(spec.labels ?? []).map((l, i) => (
        <Label key={`l${i}`} spec={l} />
      ))}
      {spec.tag ? <DatelineTag {...spec.tag} /> : null}
    </AbsoluteFill>
  );
};
