import React from "react";
import { interpolate, Easing, useCurrentFrame, useVideoConfig } from "remotion";

// Shared helpers for the print-style art plates (VIS-066..071, Sam 29 Nov 2026: "Build all 6 and determine their best use.").
export const W = 1920;
export const H = 1080;
export function rng(seed: number) {
  let a = seed >>> 0;
  return () => {
    a = (a + 0x6d2b79f5) >>> 0;
    let t = a;
    t = Math.imul(t ^ (t >>> 15), t | 1);
    t ^= t + Math.imul(t ^ (t >>> 7), t | 61);
    return ((t ^ (t >>> 14)) >>> 0) / 4294967296;
  };
}
export const pts = (p: [number, number][]) => p.map(([x, y]) => `${x.toFixed(1)},${y.toFixed(1)}`).join(" ");

/** build-in progress for layer i of n (staggered over ~buildSec), then held at 1; t is seconds since the plate started */
export const useBuild = (startSec = 0, buildSec = 1.4) => {
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const t = frame / fps - startSec;
  const layer = (i: number, n: number) => {
    const a = (i / Math.max(1, n)) * buildSec * 0.6;
    return interpolate(t, [a, a + buildSec * 0.5], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.out(Easing.cubic) });
  };
  // the slow life after the build: a 1.00 -> 1.03 drift over the shot (calm rules)
  const life = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [1, 1.03], { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: Easing.inOut(Easing.sin) });
  return { t, layer, life };
};

/** paper fibre + fine grain over a plate (kept faint; the act's finish adds its own) */
export const PaperDefs: React.FC<{ id: string; ink: string }> = ({ id }) => (
  <>
    <filter id={`${id}-fibre`} x="0" y="0" width="100%" height="100%">
      <feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves={4} seed={7} />
      <feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.15  0 0 0 0.09 0" />
    </filter>
    <filter id={`${id}-shadow`} x="-10%" y="-10%" width="130%" height="140%">
      <feDropShadow dx="6" dy="10" stdDeviation="8" floodColor="#3A2818" floodOpacity="0.32" />
    </filter>
  </>
);
export const Fibre: React.FC<{ id: string }> = ({ id }) => <rect width={W} height={H} filter={`url(#${id}-fibre)`} />;

/** a cream veil so a chip or a line can sit on top (0..0.6) */
export const Veil: React.FC<{ soften?: number; color: string }> = ({ soften = 0, color }) =>
  soften > 0 ? <rect width={W} height={H} fill={color} opacity={Math.min(0.6, soften)} /> : null;

export const checkSoften = (name: string, soften?: number) => {
  if (soften !== undefined && (soften < 0 || soften > 0.6)) throw new Error(`${name}: soften ${soften} is outside 0-0.6.`);
};
