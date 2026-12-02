import React from "react";
import { AbsoluteFill, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets } from "../registry";
import { drift, lock, reveal, rise } from "../motion";
import { spectrumGradient, wavelengthRGB } from "../layers/spectrum";
import { Label, type LabelSpec } from "../layers/Label";
import { interpolate } from "remotion";
import { sec, SLOW_OUT } from "../motion";
import { Divisions, FEATHER, profileGradient, SpectrumRows, type SpectrumDivisions, type SpectrumRow } from "../layers/SpectrumParts";

// VIS-014 SpectrumStrip: the visible spectrum with wavelength ticks and markers that lock on in turn.
export type SpectrumStripProps = {
  markers?: { nm: number; label: string; atSec?: number }[];
  title?: string;
  caption?: string;
  fromNm?: number;
  toNm?: number;
  startSec?: number;
  // two-track mode (WCL-E01 act 3 a3-07, the Director's S_prism_world): a top track of the six colours others name,
  // drawn left to right from x 210 as discrete bands, and a lower track for what Dalton says he sees: an opaque panel
  // while empty that fills on cue (his yellow dimmed at the red end, one yellow strong to pale under orange-yellow-green,
  // blue, darker blue).
  // No nm ticks and no title in this mode; the track names are mono chips. `count`: a serif line typed in place.
  tracks?: TwoTrack;
  labels?: LabelSpec[];
  // WCL-E01 act 5 (Director's brief, Builders 2-4): ticks off, feathered edges, red on the left, a cued title; labelled
  // strips with brightness profiles (`rows`); Newton's seven divisions with names, a query and a divided string
  ticks?: boolean;
  feather?: boolean;
  reverse?: boolean;
  titleCue?: { text: string; atSec: number; x: number; y: number; size?: number };
  rows?: SpectrumRow[];
  divisions?: SpectrumDivisions;
  // WCL-E02 act 1 Gate 2 (Director/Designer): the spectrum drawn as an object in the act's engraving style: an engraved
  // prism, a white beam fanning into a hand-coloured pigment strip (PIGMENTS, feathered ends, engraved ticks); on dimSec
  // the red end drops to a third, and a saffron bracket lands on it at bracketSec
  engraved?: { prismAt?: readonly [number, number]; dimSec?: number; dimTo?: number; bracketSec?: number };
  // transparent: no canvas of its own (drawn over another component's world, e.g. LayerStage's overlay plane)
};
export type TwoTrack = {
  drawAtSec: number;
  drawSec?: number;
  lowerAtSec: number;
  // false: no empty panel waiting under the six colours; Dalton's track exists only where it is filled, so it
  // arrives with his words (WCL-E01 fix pass, 1 Dec 2026: the blank cream strip read as a missing picture)
  lowerPanel?: boolean;
  fills: { band: "red" | "yellow" | "blue" | "purple"; atSec: number }[];
  count?: { text: string; atSec: number; x?: number; y?: number; untilSec?: number; color?: string }; // color: for a count typed over a dark photo (a cream theme's ink would vanish)
};
// the six named colours as physical wavelength colours (layers/spectrum.ts), not theme colours
const BANDS = [650, 605, 578, 530, 470, 420].map((nm) => wavelengthRGB(nm));
// Dalton's words (p.31): red 'little more than a shade' (dim, not black); one yellow 'from an intense to a rare
// yellow' under orange, yellow and green; his blue under blue; purple 'blue much darkened'
const Y = wavelengthRGB(578);
const LOWER: Record<string, { x0: number; x1: number; bg: string; f?: string }> = {
  // the red end is his yellow, dimmed (Dalton 1798 p.31: his yellow covers "the red, orange, yellow, and green of
  // others"; the red part "little more than a shade, or defect of light"; Subject Expert, act 3 v6: never a red hue)
  // Gate 3 v6 picture pass S6: one yellow running dim -> intense; a ramp from about 22% brightness up to the yellow
  // band's own colour at the boundary, so there is no step
  red: { x0: 0, x1: 1, bg: `linear-gradient(90deg, rgba(54,55,0,1) 0%, rgba(150,152,0,1) 62%, ${Y} 100%)` },
  yellow: { x0: 1, x1: 4, bg: `linear-gradient(90deg, ${Y} 0%, ${Y} 30%, rgba(236,226,170,1) 100%)` },
  blue: { x0: 4, x1: 5, bg: wavelengthRGB(470) },
  purple: { x0: 5, x1: 6, bg: wavelengthRGB(470), f: "brightness(0.5)" },
};

const TwoTracks: React.FC<{ tr: TwoTrack }> = ({ tr }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const x0 = 210;
  const bw = 250;
  const yTop = 470;
  const yLow = 598;
  const h = 96;
  const ease = { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT } as const;
  const pDraw = interpolate(frame, [sec(tr.drawAtSec, fps), sec(tr.drawAtSec + (tr.drawSec ?? 1.4), fps)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const pLow = interpolate(frame, [sec(tr.lowerAtSec, fps), sec(tr.lowerAtSec + 0.6, fps)], [0, 1], ease);
  const c = tr.count;
  const pType = c ? interpolate(frame, [sec(c.atSec, fps), sec(c.atSec + Math.min(1.6, c.text.length * 0.035), fps)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 0;
  const cOut = c?.untilSec !== undefined ? interpolate(frame, [sec(c.untilSec, fps), sec(c.untilSec + 0.6, fps)], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" }) : 1;
  return (
    <>
      {BANDS.map((col, i) => {
        const f = Math.min(1, Math.max(0, pDraw * 6 - i));
        return f > 0 ? <div key={i} style={{ position: "absolute", left: x0 + i * bw, top: yTop, width: bw * f, height: h, background: col, borderRadius: i === 0 ? "6px 0 0 6px" : i === 5 ? "0 6px 6px 0" : 0 }} /> : null;
      })}
      {pLow > 0 && tr.lowerPanel !== false ? <div style={{ position: "absolute", left: x0, top: yLow, width: bw * 6, height: h, background: t.colors.panel, border: `2px solid ${t.colors.hairline}`, borderRadius: 6, opacity: pLow, boxSizing: "border-box" }} /> : null}
      {tr.fills.map((fl, i) => {
        const L = LOWER[fl.band];
        const p = interpolate(frame, [sec(fl.atSec, fps), sec(fl.atSec + 0.9, fps)], [0, 1], ease);
        return p > 0 ? <div key={i} style={{ position: "absolute", left: x0 + L.x0 * bw, top: yLow, width: (L.x1 - L.x0) * bw * p, height: h, background: L.bg, filter: L.f, borderRadius: L.x0 === 0 ? "6px 0 0 6px" : L.x1 === 6 ? "0 6px 6px 0" : 0 }} /> : null;
      })}
      {c && pType > 0 && cOut > 0 ? (
        <div style={{ position: "absolute", left: c.x ?? x0, top: c.y ?? 790, fontFamily: t.fonts.serif, fontStyle: "italic", fontSize: 40, color: c.color ?? t.colors.ink, opacity: cOut, whiteSpace: "nowrap" }}>
          {c.text.slice(0, Math.round(c.text.length * pType))}
        </div>
      ) : null}
    </>
  );
};

const PIG_STRIP = ["#0A2F6E", "#1550A8", "#3E7FD0", "#7FB3E6", "#3E9A45", "#2F8F4E", "#E8A93A", "#D9892B", "#E5432B", "#C8352A"];
const EngravedSpectrum: React.FC<{ e: NonNullable<SpectrumStripProps["engraved"]> }> = ({ e }) => {
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const time = frame / fps;
  const [px, py] = e.prismAt ?? [300, 470];
  const x0 = 600, x1 = 1720, y0 = 415, h = 110;
  const ink = "#24180F";
  const dim = e.dimSec === undefined ? 0 : interpolate(time, [e.dimSec, e.dimSec + 0.8], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT });
  const redA = 1 - (1 - (e.dimTo ?? 0.33)) * dim;
  const br = e.bracketSec === undefined ? 0 : interpolate(time, [e.bracketSec, e.bracketSec + 0.5], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT });
  const mask = `linear-gradient(90deg, transparent 0%, #000 6%, #000 76%, rgba(0,0,0,${redA.toFixed(3)}) 86%, rgba(0,0,0,${(redA * 0.85).toFixed(3)}) 96%, transparent 100%)`;
  const P = [[px - 110, py + 90], [px + 110, py + 90], [px, py - 110]] as const;
  const exitX = px + 55, exitY = py - 10;
  const nm = [400, 450, 500, 550, 600, 650, 700];
  return (
    <AbsoluteFill>
      <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
        <defs>
          <pattern id="spHatch" width={6} height={6} patternUnits="userSpaceOnUse" patternTransform="rotate(-35)">
            <line x1={0} y1={0} x2={0} y2={6} stroke={ink} strokeWidth={1.3} strokeOpacity={0.6} />
          </pattern>
          <linearGradient id="spFan" x1="0" y1="0" x2="1" y2="0">
            <stop offset="0" stopColor="#FFFDF6" stopOpacity={0.95} />
            <stop offset="1" stopColor="#FFFDF6" stopOpacity={0.15} />
          </linearGradient>
        </defs>
        {/* the white beam in, the fan out to the strip */}
        <polygon points={`120,${py - 24} ${px - 50},${py - 18} ${px - 46},${py + 2} 120,${py - 6}`} fill="#FFFDF6" opacity={0.9} />
        <polygon points={`${exitX},${exitY - 10} ${x0 + 30},${y0} ${x0 + 30},${y0 + h} ${exitX},${exitY + 10}`} fill="url(#spFan)" />
        {/* the engraved prism: laid paper, one shaded face hatched, ink outline */}
        <polygon points={P.map((q) => q.join(",")).join(" ")} fill="#F4EAD5" />
        <polygon points={`${P[1][0]},${P[1][1]} ${P[2][0]},${P[2][1]} ${px + 18},${py + 90}`} fill="url(#spHatch)" />
        <polygon points={P.map((q) => q.join(",")).join(" ")} fill="none" stroke={ink} strokeWidth={3} strokeLinejoin="round" />
        <ellipse cx={px + 14} cy={py + 98} rx={130} ry={10} fill={ink} opacity={0.18} />
        {/* engraved ticks under the strip */}
        {nm.map((n, i) => {
          const x = x0 + 40 + ((n - 400) / 300) * (x1 - x0 - 80);
          return (
            <g key={n}>
              <line x1={x} y1={y0 + h + 10} x2={x} y2={y0 + h + 30} stroke={ink} strokeWidth={2} />
              {i < nm.length - 1 ? <line x1={x + (x1 - x0 - 80) / 12} y1={y0 + h + 10} x2={x + (x1 - x0 - 80) / 12} y2={y0 + h + 20} stroke={ink} strokeWidth={1.2} /> : null}
            </g>
          );
        })}
        <line x1={x0 + 40} y1={y0 + h + 10} x2={x1 - 40} y2={y0 + h + 10} stroke={ink} strokeWidth={1.6} />
      </svg>
      <div style={{ position: "absolute", left: x0, top: y0, width: x1 - x0, height: h, background: `linear-gradient(90deg, ${PIG_STRIP.join(", ")})`, WebkitMaskImage: mask, maskImage: mask }} />
      {/* the paper shows through the wash, and a faint hatch lies over it, as on a hand-coloured plate */}
      <div style={{ position: "absolute", left: x0, top: y0, width: x1 - x0, height: h, backgroundImage: "repeating-linear-gradient(125deg, rgba(36,24,15,0.10) 0 1.5px, transparent 1.5px 7px)", WebkitMaskImage: mask, maskImage: mask }} />
      {nm.map((n) => (
        <div key={n} style={{ position: "absolute", left: x0 + 40 + ((n - 400) / 300) * (x1 - x0 - 80) - 30, top: y0 + h + 34, width: 60, textAlign: "center", fontFamily: t.fonts.serif, fontSize: 20, color: ink }}>
          {n}
        </div>
      ))}
      {br > 0 ? (
        <svg width={1920} height={1080} style={{ position: "absolute", inset: 0, opacity: br }}>
          <path d={`M ${x1 - 250} ${y0 - 14 - 10 * (1 - br)} v -22 h 230 v 22`} fill="none" stroke={t.colors.accent} strokeWidth={6} strokeLinejoin="round" />
        </svg>
      ) : null}
    </AbsoluteFill>
  );
};

export const SpectrumStrip: React.FC<SpectrumStripProps> = ({ markers = [], title, caption, fromNm = 380, toNm = 700, startSec = 0, tracks, labels = [], ticks = true, feather = false, reverse = false, titleCue, rows, divisions, engraved }) => {
  useAssets(["VIS-014", "MOT-001", "MOT-002", "MOT-003"]);
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const x0 = 210;
  const w = 1500;
  const y = 470;
  const h = 96;
  const X = (nm: number) => x0 + ((nm - fromNm) / (toNm - fromNm)) * w;
  const pWipe = reveal(frame, fps, startSec + 0.1, 0.9);
  const pTitle = reveal(frame, fps, startSec, t.motion.enterSec);
  const tickList: number[] = [];
  for (let nm = Math.ceil(fromNm / 50) * 50; nm <= toNm; nm += 50) tickList.push(nm);

  if (engraved)
    return (
      <AbsoluteFill style={{ transform: `scale(${drift(frame, durationInFrames, 0.02)})` }}>
        <EngravedSpectrum e={engraved} />
        {labels.map((l) => (
          <Label key={`${l.text}${l.atSec}`} spec={l} />
        ))}
      </AbsoluteFill>
    );
  if (rows || divisions)
    return (
      <AbsoluteFill style={{ transform: `scale(${drift(frame, durationInFrames, 0.02)})` }}>
        {rows ? <SpectrumRows rows={rows} /> : null}
        {divisions ? <Divisions d={divisions} /> : null}
        {labels.map((l) => (
          <Label key={`${l.text}${l.atSec}`} spec={l} />
        ))}
      </AbsoluteFill>
    );
  if (tracks)
    return (
      <AbsoluteFill style={{ transform: `scale(${drift(frame, durationInFrames, 0.02)})` }}>
        <TwoTracks tr={tracks} />
        {labels.map((l) => (
          <Label key={`${l.text}${l.atSec}`} spec={l} />
        ))}
      </AbsoluteFill>
    );
  return (
    <AbsoluteFill style={{ transform: `scale(${drift(frame, durationInFrames, 0.02)})` }}>
      {title ? (
        <div style={{ position: "absolute", left: x0, top: 250, fontFamily: t.fonts.headline, fontWeight: t.fonts.headlineWeight, letterSpacing: t.fonts.headlineTracking, fontSize: 62, color: t.colors.ink, ...rise(pTitle) }}>
          {title}
        </div>
      ) : null}
      <div
        style={{
          position: "absolute",
          left: x0,
          top: y,
          width: w,
          height: h,
          borderRadius: 6,
          background: reverse ? profileGradient(undefined, true, Math.max(400, fromNm), toNm) : spectrumGradient(fromNm, toNm),
          ...(feather ? FEATHER : {}),
          clipPath: `inset(0 ${(1 - pWipe) * 100}% 0 0)`,
          boxShadow: feather ? undefined : `0 0 60px rgba(0,0,0,0.35)`,
        }}
      />
      {titleCue ? (
        <div style={{ position: "absolute", left: titleCue.x, top: titleCue.y - (titleCue.size ?? 76), fontFamily: t.fonts.headline, fontWeight: 600, fontSize: titleCue.size ?? 76, color: t.colors.ink, whiteSpace: "nowrap", ...rise(reveal(frame, fps, titleCue.atSec, 0.7)), clipPath: `inset(0 ${(1 - reveal(frame, fps, titleCue.atSec, 0.7)) * 100}% 0 0)` }}>
          {titleCue.text}
        </div>
      ) : null}
      {(ticks ? tickList : []).map((nm) => (
        <div key={nm} style={{ position: "absolute", left: X(nm) - 40, top: y + h + 16, width: 80, textAlign: "center", fontFamily: t.fonts.mono, fontSize: 20, color: t.colors.secondary, opacity: pWipe }}>
          {nm}
        </div>
      ))}
      {ticks ? <div style={{ position: "absolute", left: x0 + w + 40, top: y + h + 16, fontFamily: t.fonts.mono, fontSize: 20, color: t.colors.secondary, opacity: pWipe }}>nm</div> : null}
      {markers.map((m, i) => {
        const p = lock(frame, fps, m.atSec ?? startSec + 1.2 + i * 0.6);
        return (
          <div key={`${m.nm}-${i}`} style={{ position: "absolute", left: X(m.nm) - 2, top: y - 40 - 24 * (1 - p), opacity: p }}>
            <div style={{ width: 4, height: h + 80, background: t.colors.ink, borderRadius: 2 }} />
            <div
              style={{
                position: "absolute",
                top: i % 2 ? -104 : -56,
                left: -75,
                width: 150,
                textAlign: "center",
                fontFamily: t.fonts.mono,
                fontSize: 22,
                color: t.colors.ink,
                background: t.colors.chip,
                padding: "6px 0",
                borderRadius: 4,
              }}
            >
              {m.label}
            </div>
          </div>
        );
      })}
      {caption ? (
        <div style={{ position: "absolute", left: x0, top: 760, width: w, fontFamily: t.fonts.serif, fontStyle: "italic", fontSize: 40, color: t.colors.secondary, ...rise(reveal(frame, fps, startSec + 1, t.motion.enterSec), 16) }}>
          {caption}
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
