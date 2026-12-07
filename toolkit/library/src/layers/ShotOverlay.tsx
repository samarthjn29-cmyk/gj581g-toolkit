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
// pen (Designer v3, Sam 2 Dec 2026 "the Johnny Harris way"): a hand mark in the theme's red pen, drawn on with a wipe and a
// slight boil (the path re-jitters every 4 frames): ring (rx = r, ry = ry ?? r*0.7), underline (at -> to) or arrow (tail
// `to` -> head `at`). One per beat; it lies under the chips so text stays crisp.
// study options F and J (PolyMatter / Search Party, Sam 2 Dec 2026): "lit" lights one phrase on a real page - the box
// at -> to wipes on in the accent highlighter and, with `dim` [x, y, w, h], the rest of that page area dims to about 60%
// (one phrase per page); "callout" is a red-ringed dot on a real photo or print with a leader to a mono pill at `to`
// (`text`), drawn in 0.5 s, one per shot.
// six-channel study option Q (Howtown HT2 1:15, Sam 2 Dec 2026): "path" is one thin line drawing of the idea laid across a
// real page (an SVG path `d` in frame px, `width` default 3), drawn on in 0.7 s in the pen colour; the page stays
// readable under it (no fill), and the spoken phrase is lifted off the page onto a chip with a "leader" back to it.
// color (colour pass, 3 Dec 2026): a data colour in place of the red pen, for a mark that names a colour (the 1986 title's
// "blue", "green", "red" underlined in blue, green and red). Never the theme accent.
// pop / drawSec (motion study 3 Dec 2026, CHANNEL_GRAMMAR "Joins and motion" rule 4): a small mark pops on in 3-6 frames with no
// overshoot (pop: frames, default 4); a line, route or underline draws on over drawSec (2-9 s)
export type OverlayMark = { kind: "ring" | "leader" | "underline" | "arrow" | "lit" | "callout" | "path"; atSec: number; pop?: number | boolean; drawSec?: number; at: readonly [number, number]; r?: number; ry?: number; to?: readonly [number, number]; pen?: boolean; offSec?: number; dim?: readonly [number, number, number, number]; text?: string; d?: string; width?: number; color?: string; carved?: boolean };
// shapes (colour pass, 3 Dec 2026; WCL-E02 act 2 U): one drawn diagram held and built a piece per sentence (explaining
// science), drawn where no real picture can show the thing (tag it ILLUSTRATION). Each shape is an SVG path in frame px:
// its outline draws on over `sec` (default 0.6 s) from atSec, then its fill comes up over 0.4 s; `glow` gives a soft
// halo in the fill colour (a lit data colour). A shape is part of the picture: it stays to the cut unless untilSec.
export type OverlayShape = { d: string; atSec: number; sec?: number; fill?: string; stroke?: string; width?: number; glow?: boolean; untilSec?: number; opacity?: number };

const jit = (seed: number) => {
  let a = seed >>> 0;
  return () => { a = (a + 0x6d2b79f5) >>> 0; let t = a; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296 - 0.5; };
};
const penPath = (m: OverlayMark, boil: number): string => {
  const R = jit(97 + boil * 13);
  const [x, y] = m.at;
  if (m.kind === "ring") {
    const rx = m.r ?? 60, ry = m.ry ?? rx * 0.7;
    const pts: string[] = [];
    const N = 40;
    for (let i = 0; i <= N; i++) {
      const a = -2.4 + (i / N) * Math.PI * 2.18; // a little more than one turn, the ends overlapping like a real pen loop
      const k = 1 + 0.05 * Math.sin(i * 0.7) + R() * 0.035 + (i / N) * 0.06;
      pts.push(`${(x + Math.cos(a) * rx * k).toFixed(1)} ${(y + Math.sin(a) * ry * k).toFixed(1)}`);
    }
    return "M " + pts.join(" L ");
  }
  const to = m.to ?? [x + 200, y];
  const [ax, ay, bx, by] = m.kind === "arrow" ? [to[0], to[1], x, y] : [x, y, to[0], to[1]];
  const mx = (ax + bx) / 2 + R() * 10, my = (ay + by) / 2 + R() * 10 + (m.kind === "underline" ? 5 : -18);
  return `M ${ax + R() * 3} ${ay + R() * 3} Q ${mx} ${my} ${bx + R() * 3} ${by + R() * 3}`;
};
export type ShotOverlaySpec = { chips?: KeywordPanel[]; quotes?: QuotePanel[]; stickers?: StickerSpec[]; drift?: number; spectrum?: SpectrumRow[]; rays?: OverlayRaySpec[]; labels?: LabelSpec[]; tag?: DatelineTagProps; marks?: OverlayMark[]; shapes?: OverlayShape[] };

const Shapes: React.FC<{ shapes: OverlayShape[] }> = ({ shapes }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
      {shapes.map((s, i) => {
        const dur = s.sec ?? 0.6;
        const p = Math.min(1, Math.max(0, (t - s.atSec) / dur));
        if (p <= 0) return null;
        const e = 1 - Math.pow(1 - p, 3);
        const f = Math.min(1, Math.max(0, (t - s.atSec - dur * 0.7) / 0.4));
        const out = s.untilSec === undefined ? 1 : Math.min(1, Math.max(0, (s.untilSec - t) / 0.3));
        const L = 8000;
        return (
          <g key={i} opacity={(s.opacity ?? 1) * out}>
            {s.fill ? <path d={s.d} fill={s.fill} opacity={f} style={s.glow ? { filter: `drop-shadow(0 0 14px ${s.fill})` } : undefined} /> : null}
            {s.stroke ? <path d={s.d} fill="none" stroke={s.stroke} strokeWidth={s.width ?? 3} strokeLinecap="round" strokeLinejoin="round" pathLength={L} strokeDasharray={L} strokeDashoffset={L * (1 - e)} /> : null}
          </g>
        );
      })}
    </svg>
  );
};

const Marks: React.FC<{ marks: OverlayMark[] }> = ({ marks }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
      {/* carved (LOK-039 linocut, 7 Dec 2026): the mark cut, not drawn: a broken, chipped edge, no glow */}
      <defs>
        <filter id="lino-carved" x="-10%" y="-10%" width="120%" height="120%">
          <feTurbulence type="fractalNoise" baseFrequency="0.09" numOctaves={2} seed={7} result="n" />
          <feDisplacementMap in="SourceGraphic" in2="n" scale={7} xChannelSelector="R" yChannelSelector="G" />
        </filter>
      </defs>
      {marks.map((m, i) => {
        // offSec (3 Dec 2026, Sam: the ring "moves on to the next scene"): the mark leaves before the cut
        const q = m.offSec === undefined ? 1 : Math.min(1, Math.max(0, (m.offSec - frame / fps) / 0.3));
        if (q <= 0) return null;
        const el = markEl(m, i);
        return el ? <g key={i} opacity={q}>{el}</g> : null;
      })}
    </svg>
  );
  function markEl(m: OverlayMark, i: number) {
        if (m.drawSec !== undefined && (m.drawSec < 2 || m.drawSec > 9)) throw new Error(`ShotOverlay: drawSec ${m.drawSec} is outside 2-9 s.`);
        const popF = m.pop === true ? 4 : typeof m.pop === "number" ? m.pop : 0;
        if (popF && (popF < 3 || popF > 6)) throw new Error(`ShotOverlay: pop ${popF} frames is outside 3-6.`);
        const p = Math.min(1, Math.max(0, (frame / fps - m.atSec) / (m.drawSec ?? (popF ? popF / fps : 0.45))));
        if (p <= 0) return null;
        const e = 1 - Math.pow(1 - p, 3);
        if (m.kind === "path") {
          const pp = Math.min(1, Math.max(0, (frame / fps - m.atSec) / (m.drawSec ?? 0.7)));
          const L = 6000;
          return <path key={i} d={m.d ?? ""} fill="none" stroke={m.color ?? t.colors.pen ?? t.colors.accent} strokeWidth={m.width ?? 3} strokeLinecap="round" strokeLinejoin="round" opacity={0.9} pathLength={L} strokeDasharray={L} strokeDashoffset={L * (1 - (1 - Math.pow(1 - pp, 3)))} />;
        }
        if (m.kind === "lit") {
          const to = m.to ?? [m.at[0] + 200, m.at[1] + 40];
          const [x0, y0, x1, y1] = [m.at[0] - 6, m.at[1] - 4, to[0] + 6, to[1] + 4];
          const dimK = Math.min(1, Math.max(0, (frame / fps - m.atSec + 0.4) / 0.8));
          return (
            <g key={i}>
              {m.dim ? <path d={`M ${m.dim[0]} ${m.dim[1]} h ${m.dim[2]} v ${m.dim[3]} h ${-m.dim[2]} Z M ${x0} ${y0} v ${y1 - y0} h ${x1 - x0} v ${y0 - y1} Z`} fillRule="evenodd" fill="#1A120E" opacity={0.4 * dimK} /> : null}
              <rect x={x0} y={y0} width={(x1 - x0) * e} height={y1 - y0} rx={3} fill={t.colors.accentSoft} style={{ mixBlendMode: "multiply" }} />
            </g>
          );
        }
        if (m.kind === "callout") {
          const pen = t.colors.pen ?? t.colors.accent;
          const to = m.to ?? [m.at[0] + 200, m.at[1] - 120];
          const lx = m.at[0] + (to[0] - m.at[0]) * e, ly = m.at[1] + (to[1] - m.at[1]) * e;
          const tw = (m.text ?? "").length * 14.5 + 26;
          const left = to[0] >= m.at[0];
          return (
            <g key={i}>
              <circle cx={m.at[0]} cy={m.at[1]} r={13} fill="none" stroke={pen} strokeWidth={4} />
              <circle cx={m.at[0]} cy={m.at[1]} r={5} fill={pen} />
              <line x1={m.at[0]} y1={m.at[1]} x2={lx} y2={ly} stroke={pen} strokeWidth={3} strokeLinecap="round" />
              {e >= 0.98 && m.text ? (
                <g>
                  <rect x={left ? to[0] : to[0] - tw} y={to[1] - 19} width={tw} height={38} rx={19} fill={pen} />
                  <text x={left ? to[0] + 13 : to[0] - tw + 13} y={to[1] + 7} fontFamily={t.fonts.mono} fontSize={22} letterSpacing={2} fill="#FBF3EC">{m.text}</text>
                </g>
              ) : null}
            </g>
          );
        }
        if (m.pen || m.kind === "underline" || m.kind === "arrow") {
          const pen = m.color ?? t.colors.pen ?? t.colors.accent;
          const d = penPath(m, Math.floor(frame / 4) % 3);
          const L = 4000;
          const head = m.kind === "arrow" && e > 0.85 ? (() => {
            const to = m.to ?? [m.at[0] + 200, m.at[1]];
            const ang = Math.atan2(m.at[1] - to[1], m.at[0] - to[0]);
            const hx = m.at[0], hy = m.at[1], s = 26;
            return <path d={`M ${hx - s * Math.cos(ang - 0.45)} ${hy - s * Math.sin(ang - 0.45)} L ${hx} ${hy} L ${hx - s * Math.cos(ang + 0.45)} ${hy - s * Math.sin(ang + 0.45)}`} fill="none" stroke={pen} strokeWidth={6} strokeLinecap="round" strokeLinejoin="round" />;
          })() : null;
          return (
            <g key={i} opacity={m.carved ? 1 : 0.92} filter={m.carved ? "url(#lino-carved)" : undefined}>
              <path d={d} fill="none" stroke={pen} strokeWidth={m.carved ? 10 : 6.5} strokeLinecap="round" strokeLinejoin="round" pathLength={L} strokeDasharray={L} strokeDashoffset={L * (1 - e)} />
              {head}
            </g>
          );
        }
        if (m.kind === "ring") {
          const r = m.r ?? 60;
          const C = 2 * Math.PI * r;
          return <circle key={i} cx={m.at[0]} cy={m.at[1]} r={r} fill="none" stroke={t.colors.accent} strokeWidth={6} strokeDasharray={C} strokeDashoffset={C * (1 - e)} transform={`rotate(-90 ${m.at[0]} ${m.at[1]})`} style={{ filter: `drop-shadow(0 0 6px ${t.colors.accent})` }} />;
        }
        const to = m.to ?? m.at;
        return <line key={i} x1={m.at[0]} y1={m.at[1]} x2={m.at[0] + (to[0] - m.at[0]) * e} y2={m.at[1] + (to[1] - m.at[1]) * e} stroke={t.colors.accent} strokeWidth={3} strokeLinecap="round" />;
  }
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
      {(spec.shapes ?? []).length ? <Shapes shapes={spec.shapes!} /> : null}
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
