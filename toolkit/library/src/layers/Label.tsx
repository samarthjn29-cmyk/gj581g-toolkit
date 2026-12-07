import React from "react";
import { interpolate, interpolateColors, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { exit, lock, rise, sec, SLOW_OUT } from "../motion";
import { tagLook, type ChipLook } from "./Chips";
import { ensureFonts } from "../fonts";
import { useRegistryMode } from "../registry";

// A small mono label (TXT-010 style) that locks on its word, and may later move and shrink to a corner.
// Used inside components (it is not a beat visual of its own). Positions are frame pixels.
// Exit (MOT-013 UnwipeExit, Vox study 23 Nov 2026): a label leaves by un-wiping from its left edge, the words going in
// reading order, with only a short fade at the end, never a plain fade; it leaves before the object it names.
export type LabelSpec = {
  text: string;
  atSec: number;
  untilSec?: number; // un-wipes out from here (MOT-013)
  x: number;
  y: number;
  align?: "left" | "center" | "right";
  size?: number; // font size, default 26
  accent?: boolean; // accent colour for the one focal label
  settle?: boolean; // MOT-014 AccentSettle: arrives in the accent, cools to ink 0.5-1.1 s after (Johnny Harris's place names)
  moveTo?: { atSec: number; x: number; y: number; scale?: number }; // e.g. shrink to a corner
  // an accent underline swipes in under part of the label on its word (Within Motion blend, act 3 W7: HUMOUR);
  // fromCh/toCh: character range underlined (default the whole label); 0.35 s draw; leaves with the label
  underline?: { atSec: number; fromCh?: number; toCh?: number };
  lines?: string[]; // a two-line tag: lines after the first sit under it in the same chip
  // six-channel study (Phil Edwards / Howtown, Sam 2 Dec 2026, options N and O): `plain` sets the label straight into the
  // picture's own empty space with no chip (Howtown's in-scene names, PE3's plate data); `ink` is its colour there (a
  // soft shadow keeps 4.5:1 on a photo); `face: "serif"` sets it in the theme serif, italic, as said (O); `rule` adds a thin
  // accent rule at its left edge (N, the plate-data caption beside a real print). Never textured (DIRECTOR rule 21).
  plain?: boolean;
  ink?: string;
  face?: "mono" | "serif" | "headline" | "sans"; // sans (WCL-E02 act 3 Gate 2, Sam 6 Dec 2026): the channels' bold sans caption, Archivo 800 (TXT-001)
  // // headline (declutter, 3 Dec 2026): the theme headline serif, upright: the act's one reading face
  rule?: boolean;
  look?: ChipLook; // the act's own tag look (WCL-E02 act 2): chip labels only, never plain ones
  // halo (WCL-E02 act 2 "Fix the gaps", 3 Dec 2026): a plain label set bold on a busy map or picture with a dark halo
  // round the letters, so it reads at high contrast without a box (Johnny Harris's one big map label)
  halo?: boolean;
  // device (Sam, 6 Dec 2026, gap study "Names, dates, maps"): the channels' fixed devices, one look each.
  // "name": a person's name in a slash chip at the lower left (CHANNEL_GRAMMAR person row): the name in the headline
  // serif on an accent block cut on a slant, one role/date line under it in small mono on a dark strip.
  // "date": a date or place stamp, mono caps on a dark strip with an accent bar at its left edge.
  device?: "name" | "date";
  deviceColor?: string;
  // deviceStyle "slash" (Sam, 6 Dec 2026 late, "quieter" name chip; the blind panel named the yellow block as a tell):
  // Search Party's "/ Name" chip (Serbian fans, 1:10): the name in the headline serif, white, after an accent slash, on a
  // dark translucent strip. "block" (default) is the accent block cut on a slant.
  deviceStyle?: "block" | "slash";
};

export const Label: React.FC<{ spec: LabelSpec }> = ({ spec }) => {
  const t = useTheme();
  const regMode = useRegistryMode();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = lock(frame, fps, spec.atSec);
  const out =
    spec.untilSec !== undefined
      ? exit(frame, fps, spec.untilSec, t.motion.enterSec)
      : 1;
  let x = spec.x;
  let y = spec.y;
  let sc = 1;
  if (spec.moveTo) {
    const a = sec(spec.moveTo.atSec, fps);
    const m = interpolate(frame, [a, a + sec(0.8, fps)], [0, 1], {
      extrapolateLeft: "clamp",
      extrapolateRight: "clamp",
      easing: SLOW_OUT,
    });
    x += (spec.moveTo.x - spec.x) * m;
    y += (spec.moveTo.y - spec.y) * m;
    sc = 1 + ((spec.moveTo.scale ?? 1) - 1) * m;
  }
  const align = spec.align ?? "left";
  const tx = align === "center" ? "-50%" : align === "right" ? "-100%" : "0%";
  const r = rise(Math.min(1, p), 12);
  const ul = spec.underline;
  const pu = ul ? interpolate(frame, [sec(ul.atSec, fps), sec(ul.atSec + 0.35, fps)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT }) : 0;
  const n = spec.text.length;
  const fs = spec.size ?? 32;
  const serif = spec.face === "serif";
  const head = spec.face === "headline";
  const sans = spec.face === "sans";
  if (sans) ensureFonts(["TXT-001"], regMode);
  const plainInk = spec.ink ?? t.colors.ink;
  const hx = plainInk.replace("#", "");
  const light = !!spec.plain && hx.length >= 6 && (parseInt(hx.slice(0, 2), 16) * 0.3 + parseInt(hx.slice(2, 4), 16) * 0.59 + parseInt(hx.slice(4, 6), 16) * 0.11) > 140;
  if (spec.device === "name" || spec.device === "date") {
    const acc = spec.deviceColor ?? t.colors.accent;
    const wipe = interpolate(frame, [sec(spec.atSec, fps), sec(spec.atSec + 0.45, fps)], [0, 100], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT });
    const gone = (1 - out) * 100;
    const clip = `inset(-6px ${(100 - wipe).toFixed(1)}% -6px ${gone.toFixed(1)}%)`;
    if (spec.device === "date") {
      return (
        <div style={{ position: "absolute", left: x, top: y, transform: `translateX(${tx})`, clipPath: clip, display: "flex", alignItems: "stretch" }}>
          <div style={{ width: 8, background: acc }} />
          <div style={{ background: "rgba(12,12,12,0.78)", color: "#F4EBDC", fontFamily: t.fonts.mono, fontSize: spec.size ?? 30, letterSpacing: 3, padding: "10px 18px", whiteSpace: "nowrap" }}>{spec.text}</div>
        </div>
      );
    }
    const fsN = spec.size ?? 56;
    if (spec.deviceStyle === "slash") {   // in the episode's headline serif (Sam, 7 Dec 2026: "Use serif")
      return (
        <div style={{ position: "absolute", left: x, top: y, transform: `translateX(${tx})`, clipPath: clip }}>
          <div style={{ display: "inline-flex", alignItems: "baseline", gap: Math.round(fsN * 0.3), background: "rgba(10,10,12,0.62)", padding: `${Math.round(fsN * 0.16)}px ${Math.round(fsN * 0.42)}px` }}>
            <span style={{ fontFamily: t.fonts.headline, fontWeight: t.fonts.headlineWeight, fontSize: fsN, color: acc }}>/</span>
            <span style={{ fontFamily: t.fonts.headline, fontWeight: t.fonts.headlineWeight, fontSize: fsN, color: "#F7F5F0", whiteSpace: "nowrap" }}>{spec.text}</span>
          </div>
        </div>
      );
    }
    return (
      <div style={{ position: "absolute", left: x, top: y, transform: `translateX(${tx})`, clipPath: clip }}>
        <div style={{ position: "relative", display: "inline-block", padding: `${Math.round(fsN * 0.18)}px ${Math.round(fsN * 0.55)}px ${Math.round(fsN * 0.14)}px ${Math.round(fsN * 0.35)}px` }}>
          <div style={{ position: "absolute", inset: 0, background: acc, transform: "skewX(-12deg)", transformOrigin: "0 100%", boxShadow: "0 6px 18px rgba(0,0,0,0.35)" }} />
          <span style={{ position: "relative", fontFamily: t.fonts.headline, fontWeight: t.fonts.headlineWeight, fontSize: fsN, color: "#16110E", whiteSpace: "nowrap" }}>{spec.text}</span>
        </div>
        {(spec.lines ?? []).map((l, i) => (
          <div key={i} style={{ display: "table", marginTop: 4, background: "rgba(12,12,12,0.8)", color: "#F4EBDC", fontFamily: t.fonts.mono, fontSize: Math.round(fsN * 0.48), letterSpacing: 2, padding: "6px 14px", textTransform: "uppercase", whiteSpace: "nowrap" }}>{l}</div>
        ))}
      </div>
    );
  }
  return (
    <div
      style={{
        position: "absolute",
        left: x,
        top: y,
        transform: `translateX(${tx}) ${r.transform} scale(${sc})`,
        transformOrigin:
          align === "right"
            ? "100% 0%"
            : align === "center"
              ? "50% 0%"
              : "0% 0%",
        opacity: r.opacity * Math.min(1, out * 2.5),
        clipPath: out < 1 ? `inset(-4px -4px -4px ${((1 - out) * 100).toFixed(1)}%)` : undefined,
        fontFamily: sans ? "Archivo, sans-serif" : head ? t.fonts.headline : serif ? t.fonts.serif : t.fonts.mono,
        fontWeight: sans ? 800 : head ? t.fonts.headlineWeight : undefined,
        fontStyle: serif ? "italic" : undefined,
        fontSize: spec.size ?? 32,
        letterSpacing: sans ? "0.02em" : serif || head ? 0 : 2,
        lineHeight: spec.plain ? 1.35 : undefined,
        color: spec.plain ? plainInk : spec.settle
          ? interpolateColors(frame, [sec(spec.atSec + 0.5, fps), sec(spec.atSec + 1.1, fps)], [t.colors.accent, t.colors.ink])
          : spec.accent
            ? t.colors.accent
            : t.colors.ink,
        background: spec.plain ? undefined : t.colors.chip,
        textShadow: spec.plain && spec.halo ? "0 0 2px rgba(0,0,0,0.95), 0 0 6px rgba(0,0,0,0.85), 0 2px 16px rgba(0,0,0,0.7)" : spec.plain ? (light ? "0 1px 3px rgba(0,0,0,0.75), 0 0 14px rgba(0,0,0,0.45)" : "0 0 10px rgba(255,250,240,0.55)") : undefined,
        borderLeft: spec.rule ? `3px solid ${t.colors.pen ?? t.colors.accent}` : undefined,
        padding: spec.plain ? (spec.rule ? "2px 0 2px 16px" : 0) : "8px 14px",
        borderRadius: 4,
        whiteSpace: "nowrap",
        ...(spec.plain || spec.settle || spec.accent ? {} : tagLook(spec.look, t.fonts.serif)),
      }}
    >
      {spec.text}
      {(spec.lines ?? []).map((l, i) => (
        <div key={i}>{l}</div>
      ))}
      {ul && pu > 0 ? (
        <div style={{ position: "absolute", left: 14 + (ul.fromCh ?? 0) * (0.6 * fs + 2), bottom: 4, height: 5, borderRadius: 3, background: t.colors.accent, width: ((ul.toCh ?? n) - (ul.fromCh ?? 0)) * (0.6 * fs + 2) * pu }} />
      ) : null}
    </div>
  );
};
