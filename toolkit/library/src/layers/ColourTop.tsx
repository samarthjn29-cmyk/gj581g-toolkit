import React from "react";
import { interpolate, useCurrentFrame, useVideoConfig } from "remotion";
import { SLOW_OUT } from "../motion";

// ColourTop (WCL-E02 act 2 I, 3 Dec 2026; Sam chose "Real disc demo"): Maxwell's colour top as a working demonstration.
// A disc of coloured paper sectors (Maxwell 1855, Trans. RSE Plate VI fig. 5: vermilion, emerald green, ultramarine on
// slit discs that interleave, so the shares can be set, figs. 3-4) seen from above on its spindle, with a rim scale of 100
// divisions. On `spin` it accelerates; each frame shows what a camera shutter would record: every point of the disc is the
// average, in LINEAR light, of the sector colours that pass it during the exposure (a box blur along the angle), so the
// mixing is optically correct additive (Maxwell's "colour equation": mixed = sum of share x colour in linear light).
// Once the disc turns a full circle within one exposure it shows exactly the mixed colour; no cross-fade is used.
// It is an option of SwatchRows (VIS-017, `disc`), not a registered component of its own. Honest tag: SIMULATION (the
// sector colours are screen approximations of the pigments).
export type TopSector = { color: string; share: number; from?: number }; // share 0-1; from: the share before `adjustSec`
export type ColourTopSpec = {
  at: readonly [number, number];
  r: number;
  sectors: TopSector[];
  inSec?: number; // the disc lands (pops on in 5 frames)
  adjustSec?: number; // the slit discs slide: shares ease from `from` to `share` over 0.9 s
  spin?: { atSec: number; upSec?: number; rps?: number }; // spin-up time (default 1.2 s) to rps (default 40 turns a second)
  shutter?: number; // exposure as a fraction of a frame (default 0.5, a 180-degree shutter)
  rim?: boolean; // the 100-division rim scale (default true)
  startAngle?: number; // degrees
  // physical (Sam, 3 Dec 2026, gap review: "the top lit on its sheet with a soft shadow and motion blur while spinning,
  // then the mixed colour held big"): tilt seen at an angle on its sheet (degrees, 0-50), a fixed light sheen that does
  // not turn with the disc, the spindle's foot under it, and a push in on the disc (scale over sec) once it has mixed
  tilt?: number;
  sheen?: boolean;
  push?: { atSec: number; scale: number; sec?: number };
  // loose (3 Dec 2026): Maxwell's slit paper discs lying on the sheet beside the top, one per pigment (the colours that go
  // in, beside the grey that comes out); seen at the same tilt, with a contact shadow and their radial slit; not pushed
  loose?: { at: readonly [number, number]; r: number; color: string; atSec?: number }[];
};

const toLin = (c: number) => (c <= 0.04045 ? c / 12.92 : Math.pow((c + 0.055) / 1.055, 2.4));
const toSrgb = (c: number) => (c <= 0.0031308 ? 12.92 * c : 1.055 * Math.pow(c, 1 / 2.4) - 0.055);
const hex = (h: string): [number, number, number] => {
  const s = h.replace("#", "");
  return [0, 2, 4].map((k) => toLin(parseInt(s.slice(k, k + 2), 16) / 255)) as [number, number, number];
};
const css = (l: readonly number[]) => `rgb(${l.map((v) => Math.round(255 * Math.min(1, Math.max(0, toSrgb(v))))).join(",")})`;

/** the mixed colour of sectors (linear-light, share-weighted): what the spinning disc shows */
export const topMix = (sectors: { color: string; share: number }[]) => {
  const tot = sectors.reduce((a, s) => a + s.share, 0) || 1;
  const m = [0, 1, 2].map((k) => sectors.reduce((a, s) => a + (s.share / tot) * hex(s.color)[k], 0));
  return css(m);
};

const N = 1440; // samples round the circle (0.25 degree)
const STOPS = 240;

/** conic-gradient of a pattern f (linear rgb per sample) blurred over a window of w samples */
const blurredConic = (f: number[][], w: number, fromDeg: number) => {
  // prefix sums for a circular box blur
  const pre = [0, 1, 2].map((k) => {
    const p = new Float64Array(2 * N + 1);
    for (let i = 0; i < 2 * N; i++) p[i + 1] = p[i] + f[i % N][k];
    return p;
  });
  const win = Math.max(1, Math.min(N, Math.round(w)));
  const stops: string[] = [];
  for (let s = 0; s <= STOPS; s++) {
    const i = Math.round((s / STOPS) * N) % N;
    // the point at angle i saw the sectors from i-win..i during the exposure
    const a = i - win + N;
    const c = [0, 1, 2].map((k) => (pre[k][a + win] - pre[k][a]) / win);
    stops.push(`${css(c)} ${((s / STOPS) * 360).toFixed(2)}deg`);
  }
  return `conic-gradient(from ${fromDeg.toFixed(2)}deg, ${stops.join(", ")})`;
};

export const ColourTop: React.FC<{ spec: ColourTopSpec }> = ({ spec }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const t = frame / fps;
  const { at, r } = spec;
  if (spec.sectors.length < 2 || spec.sectors.length > 4) throw new Error("ColourTop: 2-4 sectors.");
  const pIn = spec.inSec === undefined ? 1 : interpolate(t, [spec.inSec, spec.inSec + 5 / fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  if (pIn <= 0) return null;
  const pAdj = spec.adjustSec === undefined ? 1 : interpolate(t, [spec.adjustSec, spec.adjustSec + 0.9], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT });
  const shares = spec.sectors.map((s) => (s.from ?? s.share) + (s.share - (s.from ?? s.share)) * pAdj);
  const tot = shares.reduce((a, b) => a + b, 0);
  // angle (radians) and angular speed: omega ramps as u^2 over upSec, then holds
  const sp = spec.spin;
  const up = sp?.upSec ?? 1.2;
  const wMax = 2 * Math.PI * (sp?.rps ?? 40);
  let theta = 0, omega = 0;
  if (sp && t > sp.atSec) {
    const u = Math.min(1, (t - sp.atSec) / up);
    omega = wMax * u * u;
    theta = (wMax * up * Math.pow(u, 3)) / 3 + (t - sp.atSec > up ? wMax * (t - sp.atSec - up) : 0);
  }
  const exposure = (spec.shutter ?? 0.5) / fps;
  const wSamples = (omega * exposure * N) / (2 * Math.PI);
  const fromDeg = (spec.startAngle ?? -90) + ((theta * 180) / Math.PI) % 360;
  // the sector pattern (linear light), one sample every 0.25 degree; sectors interleave as Maxwell's slit discs do
  const lin = spec.sectors.map((s) => hex(s.color));
  const edges: number[] = [];
  shares.reduce((a, s) => (edges.push(a + s / tot), a + s / tot), 0);
  const sect: number[][] = [];
  for (let i = 0; i < N; i++) {
    const u = (i + 0.5) / N;
    const k = edges.findIndex((e) => u < e);
    sect.push(lin[k < 0 ? lin.length - 1 : k]);
  }
  // the rim: 100 divisions, a black tick on white card every 3.6 degrees (a longer tick every 10)
  const card = hex("#F1EBDD"), ink = hex("#1B1712");
  const rimF: number[][] = [];
  for (let i = 0; i < N; i++) {
    const d = (i / N) * 100;
    rimF.push(d - Math.floor(d) < 0.2 ? ink : card);
  }
  const R = r * 1.12;
  const tilt = Math.min(50, Math.max(0, spec.tilt ?? 0));
  if (tilt > 0 || spec.sheen || spec.push) {
    const cy = Math.cos((tilt * Math.PI) / 180);
    const pu = spec.push ? interpolate(t, [spec.push.atSec, spec.push.atSec + (spec.push.sec ?? 1.4)], [1, spec.push.scale], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT }) : 1;
    // a small wobble while it spins up (a real top precesses a little before it sleeps)
    const wob = sp && t > sp.atSec ? Math.max(0, 1 - (t - sp.atSec) / (up + 0.8)) * Math.sin((t - sp.atSec) * 9) * 1.5 : 0;
    const hub = r * 0.07;
    const looseEls = (spec.loose ?? []).map((d, i) => {
      const o = d.atSec === undefined ? 1 : interpolate(t, [d.atSec, d.atSec + 5 / fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
      if (o <= 0) return null;
      return (
        <div key={i} style={{ position: "absolute", left: d.at[0] - d.r, top: d.at[1] - d.r * cy, width: 2 * d.r, height: 2 * d.r * cy, opacity: o }}>
          <div style={{ position: "absolute", left: 10, top: 12, width: "100%", height: "100%", borderRadius: "50%", background: "rgba(30,18,8,0.35)", filter: "blur(8px)" }} />
          <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: `radial-gradient(ellipse at 35% 30%, rgba(255,255,255,0.22) 0%, rgba(0,0,0,0) 55%), ${d.color}`, boxShadow: "inset 0 0 0 2px rgba(27,23,18,0.35)" }} />
          <div style={{ position: "absolute", left: "50%", top: "50%", width: d.r, height: 2, background: "rgba(27,23,18,0.55)", transformOrigin: "0 50%", transform: "rotate(-20deg)" }} />
          <div style={{ position: "absolute", left: `calc(50% - ${d.r * 0.08}px)`, top: `calc(50% - ${d.r * 0.08 * cy}px)`, width: d.r * 0.16, height: d.r * 0.16 * cy, borderRadius: "50%", background: "#E9DFC8" }} />
        </div>
      );
    });
    return (
      <>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, opacity: pIn }}>{looseEls}</div>
      <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, opacity: pIn, transformOrigin: `${at[0]}px ${at[1]}px`, transform: `scale(${pu.toFixed(4)})` }}>
        {/* the soft shadow it casts on the sheet (light from the upper left), and a tight contact shadow at the foot */}
        <div style={{ position: "absolute", left: at[0] - R + 40, top: at[1] - R * cy + r * 0.55, width: 2 * R, height: 2 * R * cy, borderRadius: "50%", background: "rgba(30,18,8,0.38)", filter: "blur(26px)" }} />
        <div style={{ position: "absolute", left: at[0] - r * 0.1 + 6, top: at[1] + r * 0.5 * Math.sin((tilt * Math.PI) / 180) + r * 0.32, width: r * 0.2, height: r * 0.07, borderRadius: "50%", background: "rgba(20,12,6,0.55)", filter: "blur(4px)" }} />
        {/* the spindle's foot under the disc */}
        <div style={{ position: "absolute", left: at[0] - hub * 0.55, top: at[1], width: hub * 1.1, height: r * 0.5 * Math.sin((tilt * Math.PI) / 180) + r * 0.34, borderRadius: `0 0 ${hub}px ${hub}px`, background: "linear-gradient(90deg, #5C4318 0%, #E9CF8E 40%, #B98E3E 60%, #4A3412 100%)" }} />
        <div style={{ position: "absolute", left: at[0] - R, top: at[1] - R, width: 2 * R, height: 2 * R, transform: `perspective(1800px) rotateX(${(tilt + wob).toFixed(2)}deg)`, transformOrigin: "50% 50%" }}>
          {spec.rim === false ? null : (
            <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: blurredConic(rimF, wSamples, fromDeg), boxShadow: "inset 0 0 0 2px rgba(27,23,18,0.8), 0 3px 0 0 #8E8270, 0 5px 0 0 #6E6354" }} />
          )}
          <div style={{ position: "absolute", left: R - r, top: R - r, width: 2 * r, height: 2 * r, borderRadius: "50%", background: blurredConic(sect, wSamples, fromDeg), boxShadow: "0 0 0 2px rgba(27,23,18,0.85)" }} />
          {spec.sheen ? <div style={{ position: "absolute", inset: 0, borderRadius: "50%", background: "radial-gradient(ellipse 55% 45% at 32% 28%, rgba(255,250,238,0.30) 0%, rgba(255,250,238,0.08) 45%, rgba(0,0,0,0) 60%), radial-gradient(circle at 70% 78%, rgba(0,0,0,0.16) 0%, rgba(0,0,0,0) 55%)" }} /> : null}
          <div style={{ position: "absolute", left: R - hub, top: R - hub, width: 2 * hub, height: 2 * hub, borderRadius: "50%", background: "radial-gradient(circle at 35% 35%, #F4E2B0 0%, #B98E3E 45%, #5C4318 100%)", boxShadow: "0 3px 8px rgba(0,0,0,0.5)" }} />
        </div>
      </div>
      </>
    );
  }
  return (
    <div style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, opacity: pIn }}>
      {/* the shadow the top casts on the sheet */}
      <div style={{ position: "absolute", left: at[0] - R + 26, top: at[1] - R + 34, width: 2 * R, height: 2 * R, borderRadius: "50%", background: "rgba(20,12,6,0.42)", filter: "blur(22px)" }} />
      {spec.rim === false ? null : (
        <div style={{ position: "absolute", left: at[0] - R, top: at[1] - R, width: 2 * R, height: 2 * R, borderRadius: "50%", background: blurredConic(rimF, wSamples, fromDeg), boxShadow: "inset 0 0 0 2px rgba(27,23,18,0.8)" }} />
      )}
      <div style={{ position: "absolute", left: at[0] - r, top: at[1] - r, width: 2 * r, height: 2 * r, borderRadius: "50%", background: blurredConic(sect, wSamples, fromDeg), boxShadow: "0 0 0 2px rgba(27,23,18,0.85)" }} />
      {/* the spindle: a small brass hub with a highlight */}
      <div style={{ position: "absolute", left: at[0] - r * 0.07, top: at[1] - r * 0.07, width: r * 0.14, height: r * 0.14, borderRadius: "50%", background: "radial-gradient(circle at 35% 35%, #F4E2B0 0%, #B98E3E 45%, #5C4318 100%)", boxShadow: "0 3px 8px rgba(0,0,0,0.5)" }} />
    </div>
  );
};
