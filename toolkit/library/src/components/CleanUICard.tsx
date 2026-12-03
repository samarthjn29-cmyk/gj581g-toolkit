import React from "react";
import { AbsoluteFill, Img, interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";
import { drift, lock, reveal, rise, sec } from "../motion";

// VIS-006 CleanUICard (beat type 6: web, spec or process evidence, calm).
// A stripped-down card whose rows light up one at a time; no sidebars, no clutter.
export type CleanUICardProps = {
  kicker: string;
  title: string;
  nodes: { label: string; detail: string }[];
  firstSec?: number;
  stepSec?: number;
  startSec?: number;
  // WCL-E02 act 2 Gate 2 (Sam, 3 Dec 2026: fill the frame, real material large): the real thing the record is about, a
  // framed print at its own shape left of the card (h px tall, about 2/3 of the frame), with its own name tag
  beside?: { srcId: string; file?: string; imgSize: readonly [number, number]; h: number; label?: string; rot?: number };
  cardW?: number;
  zoom?: number; // WCL-E02 act 2 six-channel check (fill the frame): the whole card set larger about the frame centre (1-1.4)
  // look (colour pass, Sam 3 Dec 2026: "no made-up UI card on green"): "slip" sets the same rows as a typeset paper slip
  // (white paper, black type, torn top and bottom edges, a slight tilt, a deep shadow) for a citation or quote laid on a
  // dark or coloured desk; it is our typesetting of the citation, not a page image. Default "card".
  look?: "card" | "slip";
  tilt?: number; // slip: degrees (default -1.2)
};
const SLIP = { paper: "#F5F1E8", ink: "#15120E", secondary: "#5A5247", hairline: "rgba(21,18,14,0.2)" };
const ragged = (seed: number) => {
  const n = 36;
  const pts = (edge: "t" | "b") => Array.from({ length: n + 1 }, (_, i) => {
    const x = (i / n) * 100;
    const r = Math.abs(Math.sin(seed * 12.9898 + i * 78.233 + (edge === "t" ? 0 : 3.1)) * 43758.5453) % 1;
    return `${x.toFixed(2)}% ${edge === "t" ? (r * 1.6).toFixed(2) : (100 - r * 1.6).toFixed(2)}%`;
  });
  return `polygon(${[...pts("t"), ...pts("b").reverse()].join(", ")})`;
};

const BesidePrint: React.FC<{ b: NonNullable<CleanUICardProps["beside"]>; p: number }> = ({ b, p }) => {
  const t = useTheme();
  const src = useSourceFile(b.srcId, b.file);
  const w = (b.h * b.imgSize[0]) / b.imgSize[1];
  return (
    <div style={{ position: "relative", width: w, height: b.h, flex: "none", ...rise(p, 30) }}>
      <Img src={src} style={{ width: w, height: b.h, display: "block", transform: `rotate(${b.rot ?? -1.5}deg)`, boxSizing: "border-box", border: "12px solid #F4EAD5", boxShadow: "0 30px 70px rgba(0,0,0,0.5)", filter: "contrast(1.04)" }} />
      {b.label ? (
        <div style={{ position: "absolute", left: "50%", top: b.h + 22, transform: "translateX(-50%)", whiteSpace: "nowrap", fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 2, color: t.colors.ink, background: t.colors.chip, padding: "6px 12px", borderRadius: 3 }}>{b.label}</div>
      ) : null}
    </div>
  );
};

export const CleanUICard: React.FC<CleanUICardProps> = ({ kicker, title, nodes, firstSec = 1, stepSec = 1, startSec = 0, beside, cardW: cardWProp, zoom = 1, look = "card", tilt = -1.2 }) => {
  useAssets(["VIS-006", "MOT-001", "MOT-002", "MOT-003", ...(beside ? [beside.srcId] : [])]);
  if (nodes.length < 2 || nodes.length > 5) throw new Error("CleanUICard takes 2-5 rows.");
  const t0 = useTheme();
  const slip = look === "slip";
  const t = slip ? { ...t0, colors: { ...t0.colors, panel: SLIP.paper, ink: SLIP.ink, secondary: SLIP.secondary, hairline: SLIP.hairline } } : t0;
  const detailOn = slip ? (t0.colors.pen ?? t0.colors.accent) : t.colors.accent;
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const pCard = reveal(frame, fps, startSec, t.motion.enterSec);
  const active = Math.min(nodes.length - 1, Math.floor((frame - sec(firstSec, fps)) / Math.max(1, sec(stepSec, fps))));
  if (zoom < 1 || zoom > 1.4) throw new Error("CleanUICard: zoom 1-1.4.");
  const cardW = cardWProp ?? (beside ? 900 : 1120);

  return (
    <AbsoluteFill style={{ alignItems: "center", justifyContent: "center", flexDirection: "row", gap: 80, transform: `scale(${drift(frame, durationInFrames, 0.02) * zoom})` }}>
      {beside ? <BesidePrint b={beside} p={pCard} /> : null}
      <div style={{ filter: slip ? "drop-shadow(0 34px 40px rgba(0,0,0,0.55))" : undefined, transform: slip ? `rotate(${tilt}deg)` : undefined }}>
      <div
        style={{
          width: cardW,
          background: t.colors.panel,
          borderRadius: slip ? 0 : 16,
          border: slip ? undefined : `1px solid ${t.colors.hairline}`,
          boxShadow: slip ? undefined : "0 40px 90px rgba(0,0,0,0.45)",
          clipPath: slip ? ragged(7) : undefined,
          padding: slip ? "56px 60px 40px" : "44px 56px 30px",
          ...rise(pCard, 34),
        }}
      >
        <div style={{ fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 2.5, color: t.colors.secondary }}>{kicker}</div>
        <div
          style={{
            fontFamily: t.fonts.headline,
            fontWeight: t.fonts.headlineWeight,
            letterSpacing: t.fonts.headlineTracking,
            fontSize: 54,
            color: t.colors.ink,
            margin: "12px 0 26px",
          }}
        >
          {title}
        </div>
        {nodes.map((n, i) => {
          const pRow = reveal(frame, fps, startSec + t.motion.staggerSec * (i + 2), t.motion.enterSec);
          const on = i === active ? lock(frame, fps, firstSec + i * stepSec) : 0;
          const was = i < active ? 1 : 0;
          const ink = interpolate(on, [0, 1], [0, 1]);
          return (
            <div
              key={n.label}
              style={{
                position: "relative",
                display: "flex",
                alignItems: "baseline",
                justifyContent: "space-between",
                padding: "22px 0 22px 34px",
                borderTop: `1px solid ${t.colors.hairline}`,
                ...rise(pRow, 16),
              }}
            >
              <div
                style={{
                  position: "absolute",
                  left: 0,
                  top: 18,
                  bottom: 18,
                  width: 6,
                  borderRadius: 3,
                  background: t.colors.accent,
                  opacity: Math.max(ink, was * 0.35),
                  transform: `scaleY(${Math.max(ink, was)})`,
                }}
              />
              <div style={{ fontFamily: t.fonts.serif, fontSize: 38, color: ink > 0.5 || was ? t.colors.ink : t.colors.secondary }}>{n.label}</div>
              <div style={{ fontFamily: t.fonts.mono, fontSize: 24, color: ink > 0.5 ? detailOn : t.colors.secondary }}>{n.detail}</div>
            </div>
          );
        })}
      </div>
      </div>
    </AbsoluteFill>
  );
};
