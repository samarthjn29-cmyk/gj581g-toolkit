import React, { useId } from "react";
import { AbsoluteFill, Img, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";
import { drift, reveal, sec, SLOW_OUT } from "../motion";

// VIS-072 PageStage (Sam, 30 Nov 2026, WCL-E01 act 6 Gate 2: "We need to bring in a lot more variety in our backgrounds
// ... the background where we are reading the excerpts from the studies can use frequent changes or different types of
// presentation"; plan "Act 6 now + standing rule"). One real page shown five ways, so a run of page shots never repeats
// the ArchivalScanCard layout (card left, quote column right):
//  - "pan": the page fills the frame width and the camera glides down it, line by line, as each highlight lands;
//  - "spotlight": the page goes dark except one lit line, accent brackets lock onto it;
//  - "clip": the key lines torn out of the page as a paper strip on a full colour field;
//  - "lift": the page lies blurred and dim; the key lines lift off it as a big card;
//  - "book": two facing pages as an open book on the desk, the camera pushing into one.
// Highlights are in page px and wipe in over 0.7 s (the marker of VIS-001). Calm moves: SLOW_OUT 0.9 s, drift <= 3%.
type Rect = readonly [number, number, number, number];
type Hl = { box: Rect; atSec: number; page?: number };
export type PageStageProps = {
  srcId: string;
  file?: string;
  imgSize: readonly [number, number];
  mode: "pan" | "spotlight" | "clip" | "lift" | "book";
  highlights?: Hl[];
  // pan / spotlight / lift: the page column shown (x0..x1 in page px fills `width` px on screen) and the camera stops
  cols?: readonly [number, number];
  width?: number;
  frames?: { atSec: number; y: number }[]; // page y held at screen y 540 from atSec (eased 0.9 s)
  spot?: { box: Rect; atSec: number; dim?: number }; // spotlight: the lit line; dim (colour pass, 3 Dec 2026): how dark the rest of the page goes, 0.3-0.82 (default 0.82; 0.45 keeps the page readable, Sam: pages stay readable)
  fade?: string; // colour pass (3 Dec 2026): the colour the page's top and bottom fade into (the desk's own colour), or "none"; default the theme canvas (on Rose Clay that was a pink haze over a dark desk)
  markColor?: string; // the highlighter colour (default the theme accentSoft), e.g. a highlighter yellow rgba(255,214,0,0.6)
  clip?: { box: Rect; field?: string; w?: number; at?: readonly [number, number]; tilt?: number; atSec?: number; seed?: number }; // clip: region torn out
  lift?: { box: Rect; atSec: number; w?: number; at?: readonly [number, number] }; // lift: region that lifts off
  book?: { file2: string; pushes?: { page: 0 | 1; atSec: number; y: number; scale?: number }[] }; // book: the right-hand page and the camera pushes (each eases on from the last)
  covers?: { box: Rect; page?: number }[]; // page areas veiled from frame 0 (lines that must never read: fact-check)
  coverColor?: string; // the page's own paper tone (default the theme panel); the veil is near solid (0.96) with a soft edge (Gate 3: 0.82 cream let the lines read)
  veil?: { atSec: number; opacity?: number; color?: string }; // the whole page darkens from atSec (pan), e.g. so a later date never reads as the page's own
  dark?: boolean; // the page area on a dark desk (book) or a dark veil (pan)
  liftFade?: number; // lift (colour pass, 3 Dec 2026): how far the page fades as its lines lift (0-0.45, default 0.45); 0 keeps it solid (a faded page took the desk's colour: a pink haze on red paper)
  source: string;
  sourceAt?: "low-left" | "low-right" | "top-left";
  startSec?: number;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const ease = { ...clamp, easing: SLOW_OUT } as const;

const Marker: React.FC<{ h: Hl; k: number; ox: number; oy: number; color: string }> = ({ h, k, ox, oy, color }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const p = interpolate(frame, [sec(h.atSec, fps), sec(h.atSec + 0.7, fps)], [0, 1], ease);
  if (p <= 0) return null;
  return <div style={{ position: "absolute", left: ox + (h.box[0] - 6) * k, top: oy + (h.box[1] - 3) * k, width: (h.box[2] + 12) * k * p, height: (h.box[3] + 6) * k, background: color, mixBlendMode: "multiply", borderRadius: 3 * k }} />;
};

export const PageStage: React.FC<PageStageProps> = (P) => {
  const { srcId, file, imgSize, mode, highlights = [], source, startSec = 0 } = P;
  useAssets(["VIS-072", "MOT-002"]);
  const t = useTheme();
  const uid = useId().replace(/[^a-zA-Z0-9]/g, "");
  const src = useSourceFile(srcId, file);
  const src2 = useSourceFile(srcId, P.book?.file2 ?? file);
  const frame = useCurrentFrame();
  const { fps, durationInFrames } = useVideoConfig();
  const pIn = reveal(frame, fps, startSec, 0.75);
  const dr = drift(frame, durationInFrames, 0.025);
  const mark = P.markColor ?? t.colors.accentSoft;
  const ink = t.colors.ink;

  // the page placed in the frame: columns x0..x1 fill `width` px, centred; the camera holds page y at screen 540
  const [x0, x1] = P.cols ?? [0, imgSize[0]];
  const W = P.width ?? 1500;
  const k = W / (x1 - x0);
  const frames = P.frames && P.frames.length ? P.frames : [{ atSec: 0, y: imgSize[1] / 2 }];
  let y = frames[0].y;
  for (let i = 1; i < frames.length; i++) {
    const f = frames[i];
    const p = interpolate(frame, [sec(f.atSec, fps), sec(f.atSec + 0.9, fps)], [0, 1], ease);
    y = y + (f.y - y) * p;
  }
  const ox = 960 - W / 2 - x0 * k;
  const oy = 540 - y * k;
  const pageLayer = (blur = 0, op = 1) => (
    <div style={{ position: "absolute", inset: 0, transform: `scale(${dr})`, transformOrigin: "50% 50%", filter: blur ? `blur(${blur}px)` : undefined, opacity: op }}>
      <div style={{ position: "absolute", left: ox, top: oy, width: imgSize[0] * k, height: imgSize[1] * k, boxShadow: "0 18px 50px rgba(0,0,0,0.25)" }}>
        <Img src={src} style={{ width: "100%", height: "100%", maxWidth: "none", filter: "contrast(1.04)" }} />
      </div>
      {(P.covers ?? []).filter((c) => (c.page ?? 0) === 0).map((c, i) => <div key={`c${i}`} style={{ position: "absolute", left: ox + c.box[0] * k, top: oy + c.box[1] * k, width: c.box[2] * k, height: c.box[3] * k, background: P.coverColor ?? t.colors.panel, opacity: 0.96, boxShadow: `0 0 ${16 * k}px ${10 * k}px ${P.coverColor ?? t.colors.panel}` }} />)}
      {!blur ? highlights.filter((h) => (h.page ?? 0) === 0).map((h, i) => <Marker key={i} h={h} k={k} ox={ox} oy={oy} color={mark} />) : null}
    </div>
  );
  const tagPos = P.sourceAt ?? "low-left";
  // an empty `source` draws no tag: the shot carries a plate-data caption instead (six-channel study option N)
  const tag = !source ? null : (
    <div style={{ position: "absolute", left: tagPos === "low-right" ? undefined : 120, right: tagPos === "low-right" ? 120 : undefined, top: tagPos === "top-left" ? 84 : 960, fontFamily: t.fonts.mono, fontSize: 22, letterSpacing: 2.5, color: ink, background: t.colors.chip, padding: "6px 12px", borderRadius: 3, opacity: reveal(frame, fps, startSec + 0.4, 0.6) }}>
      {source}
    </div>
  );

  if (mode === "pan" || mode === "spotlight" || mode === "lift") {
    const sp = P.spot;
    if (sp?.dim !== undefined && (sp.dim < 0.3 || sp.dim > 0.82)) throw new Error(`PageStage spot dim ${sp.dim} is outside 0.3-0.82.`);
    const pSpot = sp ? reveal(frame, fps, sp.atSec, 0.7) : 0;
    const lf = P.lift;
    const pLift = lf ? interpolate(frame, [sec(lf.atSec, fps), sec(lf.atSec + 0.9, fps)], [0, 1], ease) : 0;
    return (
      <AbsoluteFill style={{ opacity: pIn }}>
        {pageLayer(mode === "lift" ? 8 * pLift : 0, mode === "lift" ? 1 - (P.liftFade ?? 0.45) * pLift : 1)}
        {/* soft top and bottom fades into the ground, so the page reads as a page, not a wall */}
        {P.fade === "none" ? null : <AbsoluteFill style={{ background: `linear-gradient(180deg, ${P.fade ?? t.colors.canvas} 0%, transparent 14%, transparent 84%, ${P.fade ?? t.colors.canvas} 100%)`, opacity: 0.85 }} />}
        {P.dark ? <AbsoluteFill style={{ background: "rgba(20,16,12,0.35)" }} /> : null}
        {P.veil ? <AbsoluteFill style={{ background: P.veil.color ?? t.colors.canvas, opacity: (P.veil.opacity ?? 0.8) * reveal(frame, fps, P.veil.atSec, 0.7) }} /> : null}
        {sp ? (
          <svg width={1920} height={1080} style={{ position: "absolute", inset: 0 }}>
            <defs>
              <mask id={`sp${uid}`}>
                <rect width={1920} height={1080} fill="white" />
                <rect x={ox + (sp.box[0] - 14) * k} y={oy + (sp.box[1] - 10) * k} width={(sp.box[2] + 28) * k} height={(sp.box[3] + 20) * k} rx={8} fill="black" />
              </mask>
            </defs>
            <rect width={1920} height={1080} fill={`rgba(24,20,17,${sp.dim ?? 0.82})`} mask={`url(#sp${uid})`} opacity={pSpot} />
            {[[-1, -1], [1, -1], [-1, 1], [1, 1]].map(([sx, sy], i) => {
              const L = 34;
              const g = 18 * (1 - pSpot);
              const bx = ox + (sx < 0 ? sp.box[0] - 22 : sp.box[0] + sp.box[2] + 22) * k + sx * g;
              const by = oy + (sy < 0 ? sp.box[1] - 16 : sp.box[1] + sp.box[3] + 16) * k + sy * g;
              return <path key={i} d={`M ${bx} ${by - sy * L} L ${bx} ${by} L ${bx - sx * L} ${by}`} fill="none" stroke={t.colors.accent} strokeWidth={5} opacity={pSpot} />;
            })}
          </svg>
        ) : null}
        {lf
          ? (() => {
              const lw = lf.w ?? 1560;
              const lk = lw / lf.box[2];
              const lh = lf.box[3] * lk;
              const at = lf.at ?? [960, 470];
              return (
                <div style={{ position: "absolute", left: at[0] - lw / 2, top: at[1] - lh / 2 + (1 - pLift) * 40, width: lw, height: lh, opacity: pLift, transform: `scale(${0.92 + 0.08 * pLift})`, boxShadow: "0 24px 60px rgba(0,0,0,0.35)", overflow: "hidden", background: t.colors.panel }}>
                  <Img src={src} style={{ position: "absolute", left: -lf.box[0] * lk, top: -lf.box[1] * lk, width: imgSize[0] * lk, height: imgSize[1] * lk, maxWidth: "none" }} />
                  {highlights.filter((h) => (h.page ?? 0) === 0).map((h, i) => <Marker key={i} h={h} k={lk} ox={-lf.box[0] * lk} oy={-lf.box[1] * lk} color={mark} />)}
                </div>
              );
            })()
          : null}
        {tag}
      </AbsoluteFill>
    );
  }

  if (mode === "clip") {
    const c = P.clip!;
    const cw = c.w ?? 1500;
    const ck = cw / c.box[2];
    const ch = c.box[3] * ck;
    const at = c.at ?? [960, 470];
    const p = reveal(frame, fps, c.atSec ?? startSec, 0.8);
    // ragged top and bottom edges (seeded), straight sides: a strip torn across the page
    const n = 28;
    const rag = (edge: "t" | "b") =>
      Array.from({ length: n + 1 }, (_, i) => {
        const x = (i / n) * 100;
        const d = random(`${c.seed ?? 4}-${edge}-${i}`) * 3.2;
        return `${x.toFixed(2)}% ${edge === "t" ? d.toFixed(2) : (100 - d).toFixed(2)}%`;
      });
    const poly = `polygon(${[...rag("t"), ...rag("b").reverse()].join(", ")})`;
    return (
      <AbsoluteFill style={{ opacity: pIn, background: c.field }}>
        {c.field ? <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, rgba(255,255,255,0.10) 0%, rgba(0,0,0,0.18) 100%)" }} /> : null /* no field: the shot's ground shows through (an art plate, Sam 30 Nov 2026) */}
        <div style={{ position: "absolute", left: at[0] - cw / 2, top: at[1] - ch / 2 + (1 - p) * 50, width: cw, height: ch, transform: `rotate(${((c.tilt ?? -1.2) + (1 - p) * -3).toFixed(2)}deg) scale(${dr})`, opacity: Math.min(1, p * 3), filter: "drop-shadow(0 18px 24px rgba(0,0,0,0.35))" }}>
          <div style={{ position: "absolute", inset: 0, clipPath: poly, overflow: "hidden", background: t.colors.panel }}>
            <Img src={src} style={{ position: "absolute", left: -c.box[0] * ck, top: -c.box[1] * ck, width: imgSize[0] * ck, height: imgSize[1] * ck, maxWidth: "none" }} />
            {highlights.map((h, i) => <Marker key={i} h={h} k={ck} ox={-c.box[0] * ck} oy={-c.box[1] * ck} color={mark} />)}
          </div>
        </div>
        {tag}
      </AbsoluteFill>
    );
  }

  // book: two facing pages on the desk, gutter shadow, the camera pushing into one
  const b = P.book!;
  const ph = 940;
  const pw = (imgSize[0] / imgSize[1]) * ph;
  const bk = ph / imgSize[1];
  const left = 960 - pw;
  const top = 540 - ph / 2 + 10;
  // the camera: a frame point (fx, fy) brought to the frame centre at scale S; each push eases on from the last
  let S = 1;
  let fx = 960;
  let fy = 540;
  for (const pu of b.pushes ?? []) {
    const p = interpolate(frame, [sec(pu.atSec, fps), sec(pu.atSec + 1.1, fps)], [0, 1], ease);
    S = S + ((pu.scale ?? 1.7) - S) * p;
    fx = fx + ((pu.page === 0 ? left + pw / 2 : 960 + pw / 2) - fx) * p;
    fy = fy + (top + pu.y * bk - fy) * p;
  }
  return (
    <AbsoluteFill style={{ opacity: pIn }}>
      {P.dark ? <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 45%, #3A2E25 0%, #1C1612 100%)" }} /> : null}
      <div style={{ position: "absolute", inset: 0, transform: `translate(${960 - fx}px, ${540 - fy}px) scale(${S * dr})`, transformOrigin: `${fx}px ${fy}px` }}>
        <div style={{ position: "absolute", left: left - 18, top: top - 14, width: pw * 2 + 36, height: ph + 28, background: P.dark ? "#2A211B" : "#8C7A63", borderRadius: 8, boxShadow: "0 30px 70px rgba(0,0,0,0.45)" }} />
        {[0, 1].map((i) => (
          <div key={i} style={{ position: "absolute", left: left + i * pw, top, width: pw, height: ph, overflow: "hidden" }}>
            <Img src={i === 0 ? src : src2} style={{ width: "100%", height: "100%", maxWidth: "none" }} />
            {(P.covers ?? []).filter((c) => (c.page ?? 0) === i).map((c, j) => <div key={`c${j}`} style={{ position: "absolute", left: c.box[0] * bk, top: c.box[1] * bk, width: c.box[2] * bk, height: c.box[3] * bk, background: P.coverColor ?? t.colors.panel, opacity: 0.96, boxShadow: `0 0 ${16 * bk}px ${10 * bk}px ${P.coverColor ?? t.colors.panel}` }} />)}
            {highlights.filter((h) => (h.page ?? 0) === i).map((h, j) => <Marker key={j} h={h} k={bk} ox={0} oy={0} color={mark} />)}
            <div style={{ position: "absolute", inset: 0, background: i === 0 ? "linear-gradient(90deg, rgba(0,0,0,0) 78%, rgba(0,0,0,0.28) 100%)" : "linear-gradient(90deg, rgba(0,0,0,0.30) 0%, rgba(0,0,0,0) 20%)" }} />
          </div>
        ))}
      </div>
      {tag}
    </AbsoluteFill>
  );
};
