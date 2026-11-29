import React, { useId } from "react";
import { AbsoluteFill } from "remotion";
import { useAssets } from "../registry";
import { useArtPalette } from "../layers/artPalette";
import { useTheme } from "../themes";
import { W, H, useBuild, PaperDefs, Fibre, checkSoften } from "./art/kit";

// VIS-069 SwissPoster (Sam, 29 Nov 2026: "Build all 6 and determine their best use."). A Swiss geometric poster: a faint
// column grid, overlapping discs in the colour-field family with one accent disc (multiply), a heavy ink rule, a stack of
// bars, and the poster's own big type (one number or two words) with a mono line and an italic line under it.
// Best use: one number or one short claim said aloud that should land as a poster: a chapter number, "6 × 1", "1666",
// "five times longer"; the punch of a set-up-then-punch burst; an episode or act card. The type is the content, so it
// carries only what the voice says on that beat (fact-checked like any on-screen text).
// Limit: max 3 beats per episode, 1 per act, 2.5-5 s; one big type line of 1-6 characters or 1-2 words; bars are decoration,
// never data (no axis, no values); never two print-style plates (VIS-063..071) in a row.
export type SwissPosterProps = { big: string; line?: string; italic?: string; bars?: number; startSec?: number; soften?: number };

export const SwissPoster: React.FC<SwissPosterProps> = ({ big, line, italic, bars = 6, startSec = 0, soften }) => {
  useAssets(["VIS-069", "TXT-009", "TXT-010"]);
  checkSoften("SwissPoster", soften);
  if (big.length > 14) throw new Error(`SwissPoster: big "${big}" is longer than a poster line (14 characters).`);
  const p = useArtPalette();
  const t = useTheme();
  const id = useId().replace(/[^a-zA-Z0-9]/g, "");
  const { layer, life } = useBuild(startSec, 1.2);
  const barCols = [p.accent, p.coral, p.sand, p.peach, p.blush, p.rust];
  return (
    <AbsoluteFill style={{ background: p.paper, overflow: "hidden" }}>
      <svg width={W} height={H} viewBox={`0 0 ${W} ${H}`} style={{ position: "absolute", transform: `scale(${life})` }}>
        <defs>
          <PaperDefs id={id} ink={p.ink} />
        </defs>
        {Array.from({ length: 14 }, (_, i) => <line key={i} x1={120 + i * 140} y1={0} x2={120 + i * 140} y2={H} stroke={p.ink} strokeOpacity={0.06} />)}
        <circle cx={1360} cy={420} r={300 * (0.5 + 0.5 * layer(0, 5))} fill={p.coral} />
        <circle cx={1520} cy={560} r={200 * (0.5 + 0.5 * layer(1, 5))} fill={p.accent} style={{ mixBlendMode: "multiply" }} />
        <circle cx={1200} cy={620} r={120} fill="none" stroke={p.ink} strokeWidth={14} opacity={layer(2, 5)} />
        <rect x={120} y={120} width={40} height={560 * layer(0, 5)} fill={p.ink} />
        {barCols.slice(0, bars).map((c, i) => <rect key={i} x={220} y={480 + i * 34} width={(740 - i * 90) * layer(3, 5)} height={22} fill={c} />)}
        <Fibre id={id} />
      </svg>
      <div style={{ position: "absolute", left: 210, top: 120, fontFamily: t.fonts.serif, fontWeight: 600, fontSize: 210, letterSpacing: -6, lineHeight: 1, color: p.ink, opacity: layer(1, 5), transform: `translateY(${(1 - layer(1, 5)) * 24}px)` }}>{big}</div>
      {line ? <div style={{ position: "absolute", left: 216, top: 352, fontFamily: t.fonts.mono, fontSize: 28, letterSpacing: 6, color: p.ink, opacity: layer(2, 5) }}>{line}</div> : null}
      {italic ? <div style={{ position: "absolute", left: 216, top: 712, fontFamily: t.fonts.serif, fontStyle: "italic", fontSize: 44, color: p.ink, opacity: layer(4, 5) }}>{italic}</div> : null}
      {soften ? <AbsoluteFill style={{ background: p.paper, opacity: soften }} /> : null}
    </AbsoluteFill>
  );
};
