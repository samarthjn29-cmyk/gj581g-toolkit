import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { sec, SLOW_OUT } from "../motion";

// TXT-024 KeywordChips and TXT-025 QuoteChips (Within Motion blend, Sam 24 Nov 2026: "Blend into E01 from act 3").
// The spoken key word set big on paper chips: white chips (the theme's paper chip, its paper ink), the one key word on
// the accent chip. Lowercase as spoken, the headline serif (Fraunces 600 in LOK-009) so spoken words read apart from
// our uppercase mono labels. Each chip lands on its word with the house lock (rises 12 px, 0.35 s, no overshoot) and
// sits at a fixed tilt of +-1.5 degrees. Options: a strike (6 px accent line swiped across in 0.3 s on its word), a
// hand-drawn arrow (0.35 s) before the next chip of a swap, stacked rows. Exit: un-wipe (MOT-013) or with the shot.
// Silent, as all our text is.
// Best use (TXT-024): one keyword panel at a story turn, the line's key word or words, all spoken; limit 8 panels an
// act, at most one panel every 15 s; never a whole spoken line; never on the act's impact or over a page's own
// highlight. TXT-025: a verbatim quote as spoken, word by word, with its source on a mono chip; max 3 an act.
type XY = readonly [number, number];
export type KeywordChip = { text: string; atSec: number; x: number; y: number; accent?: boolean; color?: string; strikeSec?: number; dimSec?: number; dimTo?: number }; // color: a story colour for a chip that names it, in place of the accent (STYLE_GUIDE harmony 5, 26 Nov 2026), cream text; dimSec: the chip goes quiet (to dimTo, default 0.35) when the story turns away from it (act 4)
// look (WCL-E02 act 2, Sam 3 Dec 2026: "Give act 2 its own label and chip style"): "letterpress" for the 1855-1875 story
// (small caps pressed on aged paper, a double rule, set straight), "modern" for 1986 and today (a clean flat white chip,
// the mono face, an accent bar); unset = act 1's tilted paper chips.
export type ChipLook = "letterpress" | "modern";
export const LETTERPRESS = { paper: "#EBDFC4", accentPaper: "#EDB64A", ink: "#2A1F14", rule: "rgba(42,31,20,0.5)" };
export const MODERN = { paper: "#F7F6F2", ink: "#16211B" };
export const lookStyle = (look: ChipLook | undefined, accent: boolean, size: number, mono: string, accentColor: string): React.CSSProperties => {
  if (look === "letterpress") {
    const bg = accent ? LETTERPRESS.accentPaper : LETTERPRESS.paper;
    return { background: `radial-gradient(ellipse at 30% 30%, ${bg} 0%, ${bg} 60%, rgba(150,120,80,0.18) 140%), ${bg}`, color: LETTERPRESS.ink, fontVariant: "small-caps", letterSpacing: "0.03em", borderRadius: 2, textShadow: "0 0 0.8px rgba(42,31,20,0.55)", boxShadow: `inset 0 0 0 ${Math.max(3, Math.round(size * 0.06))}px ${bg}, inset 0 0 0 ${Math.max(4, Math.round(size * 0.06)) + 1}px ${LETTERPRESS.rule}, 0 5px 12px rgba(0,0,0,0.25)` };
  }
  if (look === "modern")
    return { background: accent ? accentColor : MODERN.paper, color: MODERN.ink, fontFamily: mono, fontWeight: 500, fontSize: Math.round(size * 0.86), letterSpacing: 0, borderRadius: 0, borderLeft: accent ? undefined : `${Math.max(5, Math.round(size * 0.08))}px solid ${accentColor}`, boxShadow: "0 8px 20px rgba(0,0,0,0.22)" };
  return {};
};
export type KeywordPanel = { look?: ChipLook; chips: KeywordChip[]; arrows?: { atSec: number; from: XY; to: XY }[]; untilSec?: number; size?: number; inkStrike?: boolean; exitSec?: number }; // exitSec: un-wipe length (default 0.5 s; 0.25 in act 4 v2, Designer S7: no word fragments left on screen) // inkStrike: strikes in ink, the accent kept for the replacement chip (Designer, 25 Nov 2026)
export type QuotePanel = {
  lines: { x: number; y: number; words: { text: string; atSec: number; accent?: boolean; markSec?: number }[] }[]; // markSec (plain quotes): the marked phrase lights when it is said, after the quote is up // accent (colour pass, 3 Dec 2026): the key phrase's words on the accent paper
  source?: { text: string; atSec: number; x: number; y: number; untilSec?: number };
  untilSec?: number;
  size?: number;
  look?: ChipLook;
  // plain (declutter, Sam 3 Dec 2026: "quotes in large clean type with one marked phrase (no chip per word)"): the words
  // set in the headline serif straight on the ground, the accent words marked by one flat highlighter band; the source a
  // plain mono line (sourceSize px)
  plain?: boolean;
  ink?: string;
  mark?: string; // the marked phrase's band colour (default the theme accent)
  markInk?: string; // the marked words' colour (default: dark ink on the band)
  markStyle?: "band" | "under"; // band: the highlighter covers the whole word, cap height to baseline. under: a rule wholly BELOW the letters (103% to 111% of the line), never through them. Sam, 6 Dec 2026: "Why the blue highlighter doesn't cover the words fully?" — a band that covers half a word is not allowed
  sourceSize?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

const useChipLook = () => {
  const t = useTheme();
  const paper = t.paper ?? {};
  return {
    white: paper.chip ?? t.colors.ink,
    whiteInk: paper.ink ?? t.colors.canvas,
    accent: t.colors.accent,
    accentInk: paper.ink ?? t.colors.canvas,
    font: t.fonts.headline,
    weight: t.fonts.headlineWeight,
    mono: t.fonts.mono,
    t,
  };
};

const unwipe = (frame: number, fps: number, untilSec?: number, exitSec = 0.5) =>
  untilSec === undefined ? 1 : interpolate(frame, [sec(untilSec, fps), sec(untilSec + exitSec, fps)], [1, 0], clamp);
// MOT-013 for a whole panel: one clip sweeping from the panel's left edge to its right, the words going in reading
// order, a short fade at the end
const PanelClip: React.FC<{ out: number; x0: number; x1: number; children: React.ReactNode }> = ({ out, x0, x1, children }) =>
  out <= 0 ? null : (
    <div style={{ position: "absolute", inset: 0, clipPath: out < 1 ? `inset(-40px -40px -40px ${(x0 + (x1 - x0) * (1 - out)).toFixed(1)}px)` : undefined, opacity: Math.min(1, out * 2.5) }}>{children}</div>
  );

const Chip: React.FC<{ text: string; atSec: number; accent?: boolean; color?: string; size: number; tilt: number; strikeSec?: number; dimSec?: number; dimTo?: number; out: number; style?: React.CSSProperties; inkStrike?: boolean; look?: ChipLook }> = ({ text, atSec, accent, color, size, tilt: tilt0, strikeSec, dimSec, dimTo, out, style, inkStrike, look }) => {
  const tilt = look ? 0 : tilt0;
  const L = useChipLook();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = interpolate(frame, [sec(atSec, fps), sec(atSec + 0.35, fps)], [0, 1], { ...clamp, easing: SLOW_OUT });
  if (p <= 0 || out <= 0) return null;
  const ps = strikeSec !== undefined ? interpolate(frame, [sec(strikeSec, fps), sec(strikeSec + 0.3, fps)], [0, 1], { ...clamp, easing: SLOW_OUT }) : 0;
  return (
    <div
      style={{
        position: "relative",
        display: "inline-block",
        padding: `${Math.round(size * 0.13)}px ${Math.round(size * 0.24)}px`,
        borderRadius: 4,
        background: color ?? (accent ? L.accent : L.white),
        color: color ? (((c) => 0.2126 * parseInt(c.slice(1, 3), 16) + 0.7152 * parseInt(c.slice(3, 5), 16) + 0.0722 * parseInt(c.slice(5, 7), 16))(color) > 150 ? "#1E1A17" : "#FFF8EC") : accent ? L.accentInk : L.whiteInk,
        fontFamily: L.font,
        fontWeight: L.weight,
        fontSize: size,
        lineHeight: 1.05,
        whiteSpace: "nowrap",
        transform: `translateY(${((1 - p) * 12).toFixed(1)}px) rotate(${tilt}deg)`,
        opacity: Math.min(1, p * 1.8) * (dimSec === undefined ? 1 : interpolate(frame, [sec(dimSec, fps), sec(dimSec + 0.6, fps)], [1, dimTo ?? 0.35], clamp)),
        boxShadow: "0 6px 16px rgba(0,0,0,0.28)",
        ...(color ? {} : lookStyle(look, !!accent, size, L.mono, L.accent)),
        ...style,
      }}
    >
      {text}
      {ps > 0 ? <div style={{ position: "absolute", left: "6%", top: "52%", height: 6, width: `${(88 * ps).toFixed(1)}%`, borderRadius: 3, background: accent ? L.whiteInk : inkStrike ? L.whiteInk : L.accent, opacity: inkStrike && !accent ? 0.8 : 1 }} /> : null}
    </div>
  );
};

export const KeywordChips: React.FC<{ panel: KeywordPanel }> = ({ panel }) => {
  const L = useChipLook();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const out = unwipe(frame, fps, panel.untilSec, panel.exitSec);
  const size = panel.size ?? 76;
  if (panel.chips.filter((c) => c.accent).length > 1) throw new Error("KeywordChips: one accent chip per panel.");
  const x0 = Math.min(...panel.chips.map((c) => c.x)) - 10;
  const x1 = Math.max(...panel.chips.map((c) => c.x + c.text.length * size * 0.56 + size * 0.5)) + 40;
  return (
    <PanelClip out={out} x0={x0} x1={x1}>
      {(panel.arrows ?? []).map((a, i) => {
        const p = interpolate(frame, [sec(a.atSec, fps), sec(a.atSec + 0.35, fps)], [0, 1], { ...clamp, easing: SLOW_OUT });
        if (p <= 0 || out <= 0) return null;
        const [x0, y0] = a.from;
        const [x1, y1] = a.to;
        // a hand-drawn bow: the control point sits off the straight line, so it reads as drawn, not ruled
        const mx = (x0 + x1) / 2 + (y1 - y0) * 0.25;
        const my = (y0 + y1) / 2 - (x1 - x0) * 0.25;
        const ang = Math.atan2(y1 - my, x1 - mx);
        const hd = (s: number) => `${x1 + 22 * Math.cos(ang + Math.PI + s)},${y1 + 22 * Math.sin(ang + Math.PI + s)}`;
        return (
          <svg key={i} width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
            <path d={`M ${x0} ${y0} Q ${mx} ${my} ${x1} ${y1}`} fill="none" stroke={L.accent} strokeWidth={5} strokeLinecap="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />
            {p > 0.92 ? <polyline points={`${hd(0.45)} ${x1},${y1} ${hd(-0.45)}`} fill="none" stroke={L.accent} strokeWidth={5} strokeLinecap="round" strokeLinejoin="round" /> : null}
          </svg>
        );
      })}
      {panel.chips.map((c, i) => (
        <div key={i} style={{ position: "absolute", left: c.x, top: c.y }}>
          <Chip text={c.text} atSec={c.atSec} accent={c.accent} color={c.color} size={size} tilt={i % 2 ? 1.5 : -1.5} strikeSec={c.strikeSec} dimSec={c.dimSec} dimTo={c.dimTo} out={out} inkStrike={panel.inkStrike} look={panel.look} />
        </div>
      ))}
    </PanelClip>
  );
};

const PlainQuote: React.FC<{ panel: QuotePanel }> = ({ panel }) => {
  const L = useChipLook();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const out = unwipe(frame, fps, panel.untilSec);
  const size = panel.size ?? 72;
  const ink = panel.ink ?? L.t.colors.ink;
  const src = panel.source;
  const sOut = src ? unwipe(frame, fps, src.untilSec) : 0;
  const sIn = src ? interpolate(frame, [sec(src.atSec, fps), sec(src.atSec + 0.35, fps)], [0, 1], { ...clamp, easing: SLOW_OUT }) : 0;
  if (out <= 0) return null;
  return (
    <div style={{ position: "absolute", inset: 0, opacity: Math.min(1, out * 2.5) }}>
      {panel.lines.map((ln, li) => (
        <div key={li} style={{ position: "absolute", left: ln.x, top: ln.y, whiteSpace: "nowrap", fontFamily: L.font, fontWeight: L.weight, fontSize: size, lineHeight: 1.12, color: ink, textShadow: "0 2px 14px rgba(0,0,0,0.45)" }}>
          {ln.words.map((w, wi) => {
            const p = interpolate(frame, [sec(w.atSec, fps), sec(w.atSec + 0.3, fps)], [0, 1], { ...clamp, easing: SLOW_OUT });
            const next = ln.words[wi + 1];
            const band = w.accent ? interpolate(frame, [sec((w.markSec ?? w.atSec) + 0.1, fps), sec((w.markSec ?? w.atSec) + 0.45, fps)], [0, 1], { ...clamp, easing: SLOW_OUT }) : 0;
            return (
              <span key={wi} style={{ position: "relative", display: "inline-block", opacity: p, transform: `translateY(${((1 - p) * 8).toFixed(1)}px)`, paddingRight: next ? size * 0.26 : 0, color: w.accent && band > 0.5 && panel.markStyle !== "under" ? panel.markInk ?? "#1E1712" : ink, textShadow: w.accent && band > 0.5 && panel.markStyle !== "under" ? "none" : undefined }}>
                {w.accent ? <span style={{ position: "absolute", left: -size * 0.06, right: next && next.accent ? 0 : -size * 0.06, top: panel.markStyle === "under" ? "103%" : "8%", bottom: panel.markStyle === "under" ? "-11%" : "2%", background: panel.mark ?? L.accent, transformOrigin: "0 50%", transform: `scaleX(${band.toFixed(3)})` }} /> : null}
                <span style={{ position: "relative" }}>{w.text}</span>
              </span>
            );
          })}
        </div>
      ))}
      {src && sIn > 0 && sOut > 0 ? (
        <div style={{ position: "absolute", left: src.x, top: src.y, fontFamily: L.mono, fontSize: panel.sourceSize ?? 24, letterSpacing: 2, color: ink, opacity: 0.88 * sIn * Math.min(1, sOut * 2.5), whiteSpace: "nowrap", textShadow: "0 1px 6px rgba(0,0,0,0.5)" }}>{src.text}</div>
      ) : null}
    </div>
  );
};

export const QuoteChips: React.FC<{ panel: QuotePanel }> = ({ panel }) => {
  if (panel.plain) return <PlainQuote panel={panel} />;
  return <QuoteChipsBoxed panel={panel} />;
};

const QuoteChipsBoxed: React.FC<{ panel: QuotePanel }> = ({ panel }) => {
  const L = useChipLook();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const out = unwipe(frame, fps, panel.untilSec);
  const size = panel.size ?? 44;
  const src = panel.source;
  const sOut = src ? unwipe(frame, fps, src.untilSec) : 0;
  const sIn = src ? interpolate(frame, [sec(src.atSec, fps), sec(src.atSec + 0.35, fps)], [0, 1], { ...clamp, easing: SLOW_OUT }) : 0;
  let k = 0;
  const qx0 = Math.min(...panel.lines.map((l) => l.x)) - 10;
  const qx1 = Math.max(...panel.lines.map((l) => l.x + l.words.reduce((a, w) => a + w.text.length * size * 0.52 + size * 0.5 + 8, 0))) + 40;
  return (
    <>
      <PanelClip out={out} x0={qx0} x1={qx1}>
      {panel.lines.map((ln, li) => (
        <div key={li} style={{ position: "absolute", left: ln.x, top: ln.y, display: "flex", gap: 8, alignItems: "baseline" }}>
          {ln.words.map((w, wi) => (
            <Chip key={wi} text={w.text} atSec={w.atSec} accent={w.accent} size={size} tilt={(k++ % 2 ? 1 : -1) * 1.0} out={out} look={panel.look} />
          ))}
        </div>
      ))}
      </PanelClip>
      {src && sIn > 0 && sOut > 0 ? (
        <div style={{ position: "absolute", left: src.x, top: src.y, fontFamily: L.mono, fontSize: 20, letterSpacing: 2, color: L.t.colors.ink, background: L.t.colors.chip, padding: "6px 12px", borderRadius: 3, ...tagLook(panel.look, L.t.fonts.serif), opacity: sIn * Math.min(1, sOut * 2.5), transform: `translateY(${((1 - sIn) * 10).toFixed(1)}px)`, clipPath: sOut < 1 ? `inset(-4px -4px -4px ${((1 - sOut) * 100).toFixed(1)}%)` : undefined, whiteSpace: "nowrap" }}>
          {src.text}
        </div>
      ) : null}
    </>
  );
};

/** the mono tag (TXT-010 labels, quote sources) in an act's own look: letterpress small caps on aged paper, or a clean modern chip */
export const tagLook = (look: ChipLook | undefined, serif: string): React.CSSProperties =>
  look === "letterpress"
    ? { fontFamily: serif, fontStyle: "normal", fontWeight: 600, textTransform: "lowercase", fontVariant: "small-caps", letterSpacing: 1.5, color: LETTERPRESS.ink, background: LETTERPRESS.paper, borderRadius: 2, boxShadow: `inset 0 0 0 3px ${LETTERPRESS.paper}, inset 0 0 0 4px ${LETTERPRESS.rule}` }
    : look === "modern"
      ? { color: MODERN.ink, background: MODERN.paper, borderRadius: 0 }
      : {};
