import React from "react";
import { AbsoluteFill, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAsset } from "../registry";
import { sec, SLOW_OUT } from "../motion";

// VIS-073 CinemaFX (Sam, 30 Nov 2026: "We also need more effects and arts and need to use those arts in a cinematic
// way"; "Sampler first"). A shot-level light-and-lens pack, set per shot with the beat field `fx`:
//  - dolly: the camera moves into (or out of) the shot over its length; with a ground, the ground moves at `parallax`
//    of the speed, so an art plate reads as a world behind the subject (depth without splitting the art);
//  - rack: a focus pull, blur from -> to px at atSec (the shot in soft focus settling sharp, or the reverse);
//  - rays: soft god rays from a point at an angle, slowly breathing (candlelight, a window, the sun of a plate);
//  - dust: motes drifting through the light (warm on a light theme, pale on a dark one);
//  - flare: a lens flare sweep at atSec (a light turning on, a reveal);
//  - flicker: candle-flame exposure flicker (amount 0-0.12).
// Calm by default: every move eases, dolly <= 8%, rays <= 0.35 opacity. Nothing here carries information: never over
// text that must be read, never on data (rays and dust stop at chips' layer: the overlay sits above).
export type CinemaFXSpec = {
  dolly?: { to: number; from?: number; x?: number; y?: number; parallax?: number }; // scale 1 -> to over the shot; x,y focus (frame px)
  rack?: { atSec: number; from: number; to: number; sec?: number };
  rays?: { x: number; y: number; angle: number; spread?: number; opacity?: number; color?: string; atSec?: number };
  dust?: { count?: number; opacity?: number; color?: string };
  flare?: { atSec: number; y?: number; sec?: number; color?: string };
  flicker?: { amount: number };
};

const ease = { extrapolateLeft: "clamp", extrapolateRight: "clamp", easing: SLOW_OUT } as const;

export const useDolly = (fx: CinemaFXSpec | undefined, factor = 1) => {
  const frame = useCurrentFrame();
  const { durationInFrames } = useVideoConfig();
  if (!fx?.dolly) return undefined;
  const d = fx.dolly;
  const p = interpolate(frame, [0, Math.max(1, durationInFrames - 1)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  const s = (d.from ?? 1) + ((d.to - (d.from ?? 1)) * p) * factor;
  return { transform: `scale(${s})`, transformOrigin: `${d.x ?? 960}px ${d.y ?? 540}px` } as React.CSSProperties;
};

/** wraps the shot's picture: dolly and rack focus */
export const FXCamera: React.FC<{ fx?: CinemaFXSpec; children: React.ReactNode }> = ({ fx, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const dolly = useDolly(fx);
  if (!fx || (!fx.dolly && !fx.rack)) return <>{children}</>;
  const r = fx.rack;
  const blur = r ? interpolate(frame, [sec(r.atSec, fps), sec(r.atSec + (r.sec ?? 1.0), fps)], [r.from, r.to], ease) : 0;
  return <AbsoluteFill style={{ ...(dolly ?? {}), filter: blur > 0.05 ? `blur(${blur.toFixed(2)}px)` : undefined }}>{children}</AbsoluteFill>;
};

/** the light layer over the picture (under the chips) */
export const FXLight: React.FC<{ fx?: CinemaFXSpec }> = ({ fx }) => {
  useAsset("VIS-073");
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (!fx) return null;
  const light = (c: string | undefined, fallback: string) => c ?? fallback;
  const warm = light(undefined, t.colors.accent);
  const els: React.ReactNode[] = [];
  if (fx.rays) {
    const r = fx.rays;
    const pin = r.atSec !== undefined ? interpolate(frame, [sec(r.atSec, fps), sec(r.atSec + 1.2, fps)], [0, 1], ease) : 1;
    const breathe = 0.85 + 0.15 * Math.sin((frame / fps) * 1.3);
    const spread = r.spread ?? 50;
    const col = light(r.color, "rgba(255,236,200,1)");
    const beams = 7;
    els.push(
      // drawn at quarter size and scaled up: the 18 px blur costs 1/16 as much (a full-frame blur under 12-sample
      // motion blur took ~15 s a frame on the 2-CPU box, 30 Nov 2026)
      <AbsoluteFill key="rays" style={{ mixBlendMode: "screen", opacity: (r.opacity ?? 0.25) * pin * breathe }}>
        <svg width={480} height={270} viewBox="0 0 1920 1080" style={{ position: "absolute", left: 0, top: 0, transform: "scale(4)", transformOrigin: "0 0", filter: "blur(4.5px)" }}>
          {Array.from({ length: beams }, (_, i) => {
            const a = ((r.angle - spread / 2 + (spread * i) / (beams - 1)) * Math.PI) / 180;
            const w = (2 + random(`ray-w-${i}`) * 4) * (Math.PI / 180);
            const L = 2600;
            const sway = Math.sin(frame / fps * 0.6 + i) * 0.01;
            const x1 = r.x + Math.cos(a - w + sway) * L, y1 = r.y + Math.sin(a - w + sway) * L;
            const x2 = r.x + Math.cos(a + w + sway) * L, y2 = r.y + Math.sin(a + w + sway) * L;
            return <polygon key={i} points={`${r.x},${r.y} ${x1},${y1} ${x2},${y2}`} fill={col} opacity={0.35 + 0.5 * random(`ray-o-${i}`)} />;
          })}
        </svg>
      </AbsoluteFill>,
    );
  }
  if (fx.dust) {
    const n = fx.dust.count ?? 40;
    const col = light(fx.dust.color, "rgba(255,240,215,1)");
    const tt = frame / fps;
    els.push(
      <AbsoluteFill key="dust" style={{ opacity: fx.dust.opacity ?? 0.55 }}>
        <svg width={1920} height={1080}>
          {Array.from({ length: n }, (_, i) => {
            const x0 = random(`dx-${i}`) * 1920, y0 = random(`dy-${i}`) * 1080;
            const vx = (random(`vx-${i}`) - 0.5) * 18, vy = -6 - random(`vy-${i}`) * 14;
            const x = (x0 + vx * tt + Math.sin(tt * 0.7 + i) * 12 + 1920) % 1920;
            const y = (((y0 + vy * tt) % 1080) + 1080) % 1080;
            const rr = 1.2 + random(`dr-${i}`) * 3.2;
            const tw = 0.4 + 0.6 * Math.abs(Math.sin(tt * (0.8 + random(`dt-${i}`)) + i));
            return <circle key={i} cx={x} cy={y} r={rr} fill={col} opacity={tw} style={{ filter: rr > 3 ? "blur(1.5px)" : undefined }} />;
          })}
        </svg>
      </AbsoluteFill>,
    );
  }
  if (fx.flare) {
    const f = fx.flare;
    const p = interpolate(frame, [sec(f.atSec, fps), sec(f.atSec + (f.sec ?? 1.4), fps)], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
    if (p > 0 && p < 1) {
      const x = -300 + 2520 * p;
      const y = f.y ?? 420;
      const a = Math.sin(Math.PI * p);
      const col = light(f.color, warm);
      els.push(
        <AbsoluteFill key="flare" style={{ mixBlendMode: "screen", opacity: 0.8 * a }}>
          <div style={{ position: "absolute", left: x - 420, top: y - 420, width: 840, height: 840, borderRadius: "50%", background: `radial-gradient(circle, rgba(255,245,225,0.9) 0%, ${col} 18%, transparent 62%)`, filter: "blur(10px)" }} />
          <div style={{ position: "absolute", left: 0, top: y - 3, width: 1920, height: 6, background: `linear-gradient(90deg, transparent, rgba(255,240,220,0.7) ${((x / 1920) * 100).toFixed(1)}%, transparent)`, filter: "blur(3px)" }} />
          {[0.35, 0.6, 0.82].map((k, i) => (
            <div key={i} style={{ position: "absolute", left: 960 + (960 - x) * k - 40 - i * 20, top: 540 + (540 - y) * k - 40 - i * 20, width: 80 + i * 40, height: 80 + i * 40, borderRadius: "50%", border: `2px solid ${col}`, opacity: 0.35 }} />
          ))}
        </AbsoluteFill>,
      );
    }
  }
  if (fx.flicker) {
    const k = Math.floor(frame / 2);
    const v = (random(`fl-${k}`) - 0.5) * 2 * fx.flicker.amount;
    els.push(<AbsoluteFill key="flicker" style={{ background: v > 0 ? "rgba(255,200,140,1)" : "rgba(0,0,0,1)", opacity: Math.abs(v), mixBlendMode: v > 0 ? "screen" : "multiply" }} />);
  }
  return <>{els}</>;
};
