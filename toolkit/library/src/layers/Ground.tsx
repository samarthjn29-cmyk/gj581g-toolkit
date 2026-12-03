import React, { useId } from "react";
import { AbsoluteFill, Img, interpolate, random, useCurrentFrame, useVideoConfig } from "remotion";
import { isLightTheme, useTheme } from "../themes";
import { assetFile, checkAsset, useAsset, useAssets, useRegistryMode, useSourceFile } from "../registry";
import { LightPool, PaleSource, type GroundSource } from "./PaleSource";
import { chapterColour } from "../themes/chapterKey";
import { ScreenprintLandscape, type ScreenprintScene } from "../components/ScreenprintLandscape";
import { AbstractBrushPlate, type AbstractLayout } from "../components/AbstractBrushPlate";
import { RisoPrint, type RisoScene } from "../components/RisoPrint";
import { PaperCutCollage, type PaperCutScene } from "../components/PaperCutCollage";
import { LinocutPlate, type LinocutScene } from "../components/LinocutPlate";
import { CyanotypePrint, type CyanotypeScene } from "../components/CyanotypePrint";
import { EngravingPlate, type EngravingScene, type EngravingPlateProps } from "../components/EngravingPlate";

// The ground a shot sits on (Sam, 23 Nov 2026: "it gets a bit boring when you use only one background for all
// your frames"; study styles/BACKGROUNDS_STUDY_2026-11-23.md). The rule: no ground for more than 2 shots in a row,
// 4+ grounds an act, graphite at most ~40% of an act (scripts/ground-check.mjs). The ground follows the shot's job:
// place -> map, document or object -> paper, person or photo -> blur, evidence -> collage, data and light -> graphite.
//   paper   LOK-027 PaperDesk: cream sheet, fibre and grunge, warm edge, slow texture zoom, dust. The shot's theme
//           switches to its paper palette (dark ink), so every component reads on it.
//   map     MAP-011 LitMapGround: a registered period map, desaturated and dark under a soft spot, slow pan.
//   blur    LOK-028 BlurPlate: the shot's own photo, enlarged, blurred and darkened behind the sharp card.
//   collage VIS-050 CollageGround: 3-6 registered sources scattered, turned, blurred and dimmed.
//   inset   LOK-029 InsetGround: a deeper canvas with the act's chapter colour (LOK-026) as a low glow and slow dust.
//   art     VIS-063 ScreenprintLandscape or VIS-064 AbstractBrushPlate drawn behind the shot (Sam, 29 Nov 2026: "Update act 1
//           and act 2 for this new art"); only where the art's own best use fits; soften/veil keep the words readable.
// grounds v3 (WCL-E02 act 1, 2 Dec 2026, director/ep02-act01_grounds_v3.md 3.1-3.2): the dark paper takes `tex` (a file or
// "theme": the shot theme's own registered texture), `source` (the subject's own page, pale), `light` (a warm pool),
// `falloff` (its edge colour; default warm dark on a light theme - the old dimMask edge was cream on Rose Clay) and
// `grain` (static card grain, 0-0.08); the collage takes `dim` and `tex`.
export type GroundTex = { file: string; strength?: number; blend?: "multiply" | "overlay" | "soft-light" } | "theme";
// grid (PolyMatter data ground) and pattern (art study option J, a faint period diaper) (Sam, 3 Dec 2026, TOOLBOX 7b: no
// plain colour grounds; a flat field only for pure data, and then with a fine grid or pattern)
export type GroundGrid = { step?: number; opacity?: number; major?: number };
export type GroundPattern = { kind: "diaper" | "chromosome"; opacity?: number; scale?: number };
const GridLayer: React.FC<{ g: GroundGrid; color: string; uid: string }> = ({ g, color, uid }) => {
  const step = g.step ?? 40;
  const op = g.opacity ?? 0.08;
  if (op < 0 || op > 0.16) throw new Error(`Ground grid opacity ${op} is outside 0-0.16.`);
  const M = step * (g.major ?? 5);
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
      <defs>
        <pattern id={`gmin${uid}`} width={step} height={step} patternUnits="userSpaceOnUse">
          <path d={`M ${step} 0 L 0 0 0 ${step}`} fill="none" stroke={color} strokeWidth={1} />
        </pattern>
        <pattern id={`gmaj${uid}`} width={M} height={M} patternUnits="userSpaceOnUse">
          <path d={`M ${M} 0 L 0 0 0 ${M}`} fill="none" stroke={color} strokeWidth={1.6} />
        </pattern>
      </defs>
      <rect width={1920} height={1080} fill={`url(#gmin${uid})`} opacity={op} />
      <rect width={1920} height={1080} fill={`url(#gmaj${uid})`} opacity={op * 1.6} />
    </svg>
  );
};
const PatternLayer: React.FC<{ p: GroundPattern; color: string; uid: string }> = ({ p, color, uid }) => {
  const op = p.opacity ?? 0.08;
  if (op < 0 || op > 0.14) throw new Error(`Ground pattern opacity ${op} is outside 0-0.14.`);
  const k = p.scale ?? 1;
  if (p.kind === "chromosome") {
    // a faint field of paired chromatid bars with banding, like a karyotype plate (no claim: decoration under data labels)
    const T = 150 * k;
    return (
      <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, opacity: op }}>
        <defs>
          <pattern id={`pch${uid}`} width={T} height={T * 1.3} patternUnits="userSpaceOnUse">
            {[0, 1].map((j) => (
              <g key={j} transform={`translate(${T * 0.3 + j * 22 * k} ${T * 0.15})`}>
                <rect x={0} y={0} width={16 * k} height={T * 0.95} rx={8 * k} fill="none" stroke={color} strokeWidth={2} />
                {[0.16, 0.3, 0.38, 0.55, 0.7, 0.82].map((f) => <line key={f} x1={2} y1={T * 0.95 * f} x2={14 * k} y2={T * 0.95 * f} stroke={color} strokeWidth={f === 0.38 ? 5 : 2.5} />)}
              </g>
            ))}
          </pattern>
        </defs>
        <rect width={1920} height={1080} fill={`url(#pch${uid})`} />
      </svg>
    );
  }
  // diaper: a Victorian lattice of fine diagonals with a small quatrefoil at each crossing
  const T = 72 * k;
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, opacity: op }}>
      <defs>
        <pattern id={`pdi${uid}`} width={T} height={T} patternUnits="userSpaceOnUse">
          <path d={`M 0 0 L ${T} ${T} M ${T} 0 L 0 ${T}`} fill="none" stroke={color} strokeWidth={1.2} />
          {[[T / 2, T / 2 - 7 * k], [T / 2, T / 2 + 7 * k], [T / 2 - 7 * k, T / 2], [T / 2 + 7 * k, T / 2]].map(([x, y], i) => <circle key={i} cx={x} cy={y} r={5 * k} fill="none" stroke={color} strokeWidth={1.4} />)}
          {[[0, 0], [T, 0], [0, T], [T, T]].map(([x, y], i) => <circle key={`d${i}`} cx={x} cy={y} r={2.2 * k} fill={color} />)}
        </pattern>
      </defs>
      <rect width={1920} height={1080} fill={`url(#pdi${uid})`} />
    </svg>
  );
};
export type GroundLight = { at: readonly [number, number]; size?: number; strength?: number };
export type GroundSpec =
  | { kind: "paper"; seed?: number; tone?: "light" | "dark"; stock?: PaperStock; tex?: GroundTex; source?: GroundSource; light?: GroundLight; falloff?: string; grain?: number; grid?: GroundGrid; pattern?: GroundPattern } // dark: a warm dark desk under a light pool (things lie on it); tex: a TEX-009 Texturelabs paper inside the desk (multiply, 0.1-0.3), never over the shot's ink (DIRECTOR rules 20-26; WCL-E01 act 1 v2)
  | { kind: "map"; srcId: string; file?: string; size: readonly [number, number]; focus?: readonly [number, number]; zoom?: number }
  | { kind: "blur"; srcId: string; file?: string; size: readonly [number, number]; focus?: readonly [number, number]; blurPx?: number; brightness?: number; zoom?: number; wash?: number } // blurPx/brightness/zoom: default 38 / 0.42 / 1.18; wash 0-1: a light page ground (the theme canvas laid over the blurred page, a soft warm vignette instead of the dark one; act 4 v2 Gate 3, 29 Nov 2026)
  | { kind: "collage"; items: { srcId: string; file?: string; size: readonly [number, number] }[]; seed?: number; dim?: number; tex?: GroundTex; bold?: boolean; clear?: { at: readonly [number, number]; w: number; h: number } } // bold (WCL-E02 act 2 Gate 2, Sam 3 Dec 2026: "bolder collage", E/Q were washed to pale pink): on a light theme the pieces keep their contrast and colour (light blur, full opacity, a warm multiply) instead of the 0.5 wash; clear: a soft canvas pool where the words sit, so the collage stays behind them
  | { kind: "inset"; act: number }
  | { kind: "art"; art: "screenprint"; scene: ScreenprintScene; seed?: number; soften?: number; veil?: "left" | "none"; bloomX?: number; bloomY?: number; bloomSize?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec }
  | { kind: "art"; art: "abstract"; layout: AbstractLayout; seed?: number; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec }
  // the six print-style plates of 29 Nov 2026 (VIS-066..071) that are a scene on their own can also lie behind a keyword shot (soften 0.3-0.5)
  | { kind: "art"; art: "riso"; scene?: RisoScene; seed?: number; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec } // under: the ground the plate lifts off to (Sam, 29 Nov 2026, act 4 v2 Gate 3: the bare colour fields after the lift "can be improved")
  | { kind: "art"; art: "papercut"; scene?: PaperCutScene; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec }
  | { kind: "art"; art: "linocut"; scene?: LinocutScene; prism?: boolean; seed?: number; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec }
  | { kind: "art"; art: "engraving"; scene?: EngravingScene; caption?: boolean | string; plate?: Omit<EngravingPlateProps, "scene" | "caption" | "startSec" | "soften">; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec }
  | { kind: "art"; art: "cyanotype"; scene?: CyanotypeScene; tone?: "tea" | "prussian"; frame?: "sheet" | "full"; soften?: number; builtSec?: number; fromSec?: number; endSec?: number; under?: GroundSpec };

// stock (Designer v3, Sam 2 Dec 2026: no more than 3 rose grounds an act): the sheet's own colour in place of the theme
// canvas. offwhite: Vox-style off-white with toner speckle (diagrams, words); cream: aged cream (period pages); kraft:
// brown wrapping paper (period pages); desk: a dark wood-brown desk for the 1844 documents (use with tone "dark" and a light pool).
export type PaperStock = "offwhite" | "cream" | "kraft" | "desk";
const STOCK: Record<PaperStock, string> = { offwhite: "#EEEAE2", cream: "#E8DAC0", kraft: "#BF9C72", desk: "#2E241F" };
const Speckle: React.FC<{ uid: string; seed: number }> = ({ uid, seed }) => (
  <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0 }}>
    <defs>
      <filter id={`spk${uid}`}>
        <feTurbulence type="fractalNoise" baseFrequency="0.85" numOctaves={1} seed={seed} />
        <feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.11  0 0 0 0 0.10  0 0 0 9 -6.2" />
      </filter>
    </defs>
    <rect width={1920} height={1080} filter={`url(#spk${uid})`} opacity={0.55} />
  </svg>
);

export const GROUND_IDS: Record<Exclude<GroundSpec["kind"], "art">, string> = { paper: "LOK-027", map: "MAP-011", blur: "LOK-028", collage: "VIS-050", inset: "LOK-029" };
const ART_IDS: Record<string, string> = { screenprint: "VIS-063", abstract: "VIS-064", riso: "VIS-066", papercut: "VIS-067", linocut: "VIS-068", cyanotype: "VIS-071", engraving: "VIS-078" };
export const groundId = (g: GroundSpec) => (g.kind === "art" ? ART_IDS[g.art] : GROUND_IDS[g.kind]);

const Dust: React.FC<{ n: number; color: string; opacity: number; seed: number }> = ({ n, color, opacity, seed }) => {
  const frame = useCurrentFrame();
  const step = Math.floor(frame / 6); // dust jumps every 6 frames, like film
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, opacity }}>
      {Array.from({ length: n }, (_, i) => {
        const r = (k: string) => random(`dust${seed}-${i}-${k}-${step}`);
        return <circle key={i} cx={r("x") * 1920} cy={r("y") * 1080} r={0.6 + r("r") * 1.8} fill={color} />;
      })}
    </svg>
  );
};

const cover = (size: readonly [number, number], scale: number, focus: readonly [number, number] = [0.5, 0.5]) => {
  const s = Math.max(1920 / size[0], 1080 / size[1]) * scale;
  const w = size[0] * s;
  const h = size[1] * s;
  const left = Math.min(0, Math.max(1920 - w, 960 - focus[0] * w));
  const top = Math.min(0, Math.max(1080 - h, 540 - focus[1] * h));
  return { left, top, width: w, height: h };
};

/** a texture laid in a ground: a TEX-009 file, or the shot theme's own registered texture ("theme", no new asset) */
const TexLayer: React.FC<{ tex: GroundTex; z: number; who: string }> = ({ tex, z, who }) => {
  const t = useTheme();
  const mode = useRegistryMode();
  const e = checkAsset("TEX-009", mode);
  const own = tex === "theme" ? t.optical.texture : undefined;
  if (tex === "theme" && !own) return null;
  const file = tex === "theme" ? own!.file : tex.file;
  const strength = Math.min(0.3, tex === "theme" ? own!.strength : tex.strength ?? 0.2);
  if (tex !== "theme" && ((tex.strength ?? 0.2) < 0 || (tex.strength ?? 0.2) > 0.3)) throw new Error(`${who}: tex strength ${tex.strength} is outside 0-0.3.`);
  const blend = tex === "theme" ? own!.blend : tex.blend ?? "multiply";
  return (
    <Img src={assetFile(e, file)} style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, objectFit: "cover", transform: `scale(${z * 1.04})`, transformOrigin: "50% 50%", mixBlendMode: blend, opacity: strength, filter: tex === "theme" ? "grayscale(1)" : "grayscale(0.6) sepia(0.25)" }} />
  );
};

/** static card grain (not film grain: it does not step with frames) */
const CardGrain: React.FC<{ amount: number; uid: string }> = ({ amount, uid }) => {
  if (amount < 0 || amount > 0.08) throw new Error(`Ground paper grain ${amount} is outside 0-0.08.`);
  return (
    <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, mixBlendMode: "overlay", opacity: amount * 6 }}>
      <filter id={`cg${uid}`}>
        <feTurbulence type="fractalNoise" baseFrequency={1.4} numOctaves={1} seed={7} />
        <feColorMatrix type="saturate" values="0" />
      </filter>
      <rect width={1920} height={1080} filter={`url(#cg${uid})`} />
    </svg>
  );
};

export const Ground: React.FC<{ spec: GroundSpec }> = ({ spec }) => {
  useAssets([groundId(spec)]);
  const t = useTheme();
  const frame = useCurrentFrame();
  const { durationInFrames, fps } = useVideoConfig();
  const p = durationInFrames > 1 ? frame / (durationInFrames - 1) : 0;
  const uid = useId().replace(/[^a-zA-Z0-9]/g, "");
  switch (spec.kind) {
    case "paper": {
      const z = 1 + 0.03 * p; // the texture zooms slowly, under a still layout
      if (spec.tone === "dark") {
        const warm = t.colors.kraft ?? t.colors.secondary;
        const light = isLightTheme(t);
        const edge = spec.falloff ?? (spec.stock === "desk" ? "rgba(10,7,5,0.72)" : light ? "rgba(74,46,42,0.55)" : t.colors.dimMask); // #4A2E2A, Rose Clay's dark (STYLE finish 4)
        return (
          <AbsoluteFill style={{ background: spec.stock ? STOCK[spec.stock] : t.colors.canvas, overflow: "hidden" }}>
            <AbsoluteFill style={{ background: warm, opacity: 0.1 }} />
            {spec.tex ? <TexLayer tex={spec.tex} z={z} who="Ground paper" /> : null}
            {spec.source ? <PaleSource s={spec.source} range={[0.06, 0.2]} blend={spec.stock === "desk" ? "soft-light" : light ? "multiply" : "soft-light"} z={z} who="Ground paper" /> : null}
            {spec.pattern ? <PatternLayer p={spec.pattern} color={spec.stock === "kraft" || spec.stock === "desk" ? "#2A1F14" : t.colors.ink} uid={uid} /> : null}
            {spec.grid ? <GridLayer g={spec.grid} color={spec.stock === "kraft" ? "#2A1F14" : t.colors.ink} uid={uid} /> : null}
            <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, transform: `scale(${z})` }}>
              <defs>
                <filter id={`dfib${uid}`}>
                  <feTurbulence type="fractalNoise" baseFrequency="0.7 0.03" numOctaves={2} seed={spec.seed ?? 4} />
                  <feColorMatrix values="0 0 0 0 0.9  0 0 0 0 0.8  0 0 0 0 0.65  0 0 0 0.05 0" />
                </filter>
              </defs>
              <rect width={1920} height={1080} filter={`url(#dfib${uid})`} />
            </svg>
            <AbsoluteFill style={{ background: `radial-gradient(ellipse at 28% 18%, ${t.colors.ink} 0%, transparent 55%)`, opacity: 0.09 }} />
            {spec.light ? <LightPool at={spec.light.at} size={spec.light.size} strength={spec.light.strength} who="Ground paper" /> : null}
            {spec.grain ? <CardGrain amount={spec.grain} uid={uid} /> : null}
            {spec.stock === "offwhite" ? <Speckle uid={uid} seed={spec.seed ?? 4} /> : null}
            <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 50%, ${edge} 100%)` }} />
          </AbsoluteFill>
        );
      }
      const tex = spec.tex === "theme" ? undefined : spec.tex;
      if (spec.tex === "theme") throw new Error("Ground paper: tex \"theme\" is for the dark tone.");
      if (tex && ((tex.strength ?? 0.2) < 0 || (tex.strength ?? 0.2) > 0.3))
        throw new Error(`Ground paper tex strength ${tex.strength} is outside 0-0.3.`);
      // eslint-disable-next-line react-hooks/rules-of-hooks
      const texEntry = tex ? useAsset("TEX-009") : null;
      return (
        <AbsoluteFill style={{ background: spec.stock ? STOCK[spec.stock] : t.colors.canvas }}>
          {tex && texEntry ? (
            <Img
              src={assetFile(texEntry, tex.file)}
              style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, objectFit: "cover", transform: `scale(${z * 1.04})`, transformOrigin: "50% 50%", mixBlendMode: "multiply", opacity: tex.strength ?? 0.2, filter: "grayscale(0.6) sepia(0.25)" }}
            />
          ) : null}
          {spec.source ? <PaleSource s={spec.source} range={[0.06, 0.24]} blend="multiply" z={z} who="Ground paper" /> : null}
          {spec.pattern ? <PatternLayer p={spec.pattern} color={t.colors.ink} uid={uid} /> : null}
          {spec.grid ? <GridLayer g={spec.grid} color={t.colors.ink} uid={uid} /> : null}
          {spec.light ? <LightPool at={spec.light.at} size={spec.light.size} strength={spec.light.strength} who="Ground paper" /> : null}
          <svg width={1920} height={1080} style={{ position: "absolute", left: 0, top: 0, transform: `scale(${z})`, transformOrigin: "50% 50%" }}>
            <defs>
              <filter id={`fib${uid}`}>
                <feTurbulence type="fractalNoise" baseFrequency="0.9 0.06" numOctaves={2} seed={spec.seed ?? 3} />
                <feColorMatrix values="0 0 0 0 0.45  0 0 0 0 0.38  0 0 0 0 0.30  0 0 0 0.09 0" />
              </filter>
              <filter id={`gru${uid}`}>
                <feTurbulence type="fractalNoise" baseFrequency="0.012" numOctaves={4} seed={(spec.seed ?? 3) + 7} />
                <feColorMatrix values="0 0 0 0 0.42  0 0 0 0 0.34  0 0 0 0 0.26  0 0 0 0.9 -0.42" />
              </filter>
              <radialGradient id={`edge${uid}`} cx="50%" cy="48%" r="75%">
                <stop offset="55%" stopColor={t.colors.kraft ?? t.colors.secondary} stopOpacity={0} />
                <stop offset="100%" stopColor={t.colors.kraft ?? t.colors.secondary} stopOpacity={0.38} />
              </radialGradient>
            </defs>
            {spec.stock === "offwhite" ? null : <rect width={1920} height={1080} filter={`url(#gru${uid})`} style={{ mixBlendMode: "multiply" }} />}
            <rect width={1920} height={1080} filter={`url(#fib${uid})`} />
            <rect width={1920} height={1080} fill={`url(#edge${uid})`} style={{ mixBlendMode: "multiply" }} />
          </svg>
          {spec.stock === "offwhite" ? <Speckle uid={uid} seed={spec.seed ?? 3} /> : null}
          <Dust n={70} color={t.colors.secondary} opacity={0.35} seed={spec.seed ?? 3} />
        </AbsoluteFill>
      );
    }
    case "map":
    case "blur": {
      // eslint-disable-next-line react-hooks/rules-of-hooks
      const src = useSourceFile(spec.srcId, spec.file);
      const isMap = spec.kind === "map";
      const z = isMap ? (spec.zoom ?? 1.25) * (1 + 0.035 * p) : ((spec as { zoom?: number }).zoom ?? 1.18) * (1 + 0.03 * p);
      const bl = spec.kind === "blur" ? spec : undefined;
      const box = cover(spec.size, z, spec.focus);
      const panX = isMap ? interpolate(p, [0, 1], [18, -18]) : 0;
      return (
        <AbsoluteFill style={{ background: t.colors.canvas, overflow: "hidden" }}>
          <Img
            src={src}
            style={{
              position: "absolute",
              left: box.left + panX,
              top: box.top,
              width: box.width,
              height: box.height,
              maxWidth: "none",
              filter: isMap ? "grayscale(0.85) sepia(0.25) contrast(1.1) brightness(0.42)" : `blur(${bl?.blurPx ?? 38}px) saturate(0.85) brightness(${bl?.brightness ?? 0.42})`,
            }}
          />
          {bl?.wash ? (
            <>
              <AbsoluteFill style={{ background: t.colors.canvas, opacity: bl.wash }} />
              <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 45%, rgba(90,60,40,0.22) 100%)" }} />
            </>
          ) : (
            <AbsoluteFill style={{ background: "radial-gradient(ellipse at 50% 46%, rgba(0,0,0,0) 30%, rgba(22,21,20,0.8) 100%)" }} />
          )}{/* a darkened picture vignettes to dark on every theme (dimMask is cream on light themes; act 2 v2 Gate 3); a washed page stays light */}
        </AbsoluteFill>
      );
    }
    case "collage": {
      const n = spec.items.length;
      if (n < 3 || n > 6) throw new Error("CollageGround: 3-6 sources.");
      // eslint-disable-next-line react-hooks/rules-of-hooks
      const srcs = spec.items.map((it) => useSourceFile(it.srcId, it.file));
      const seed = spec.seed ?? 5;
      const dim = spec.dim ?? 0.5;
      if (dim < 0.3 || dim > 0.6) throw new Error(`CollageGround dim ${dim} is outside 0.3-0.6.`);
      const slots = [
        [180, 160], [760, 90], [1380, 200], [330, 620], [1050, 560], [1600, 700],
      ];
      return (
        <AbsoluteFill style={{ background: t.colors.canvas, overflow: "hidden" }}>
          {spec.tex ? <TexLayer tex={spec.tex} z={1 + 0.03 * p} who="CollageGround" /> : null}
          <AbsoluteFill style={{ transform: `scale(${1.06 + 0.03 * p})`, filter: spec.bold ? (isLightTheme(t) ? "blur(2.5px) brightness(0.9) contrast(1.12) saturate(1.05)" : `blur(2.5px) brightness(${Math.min(0.8, dim + 0.2)}) contrast(1.1) saturate(0.95)`) : isLightTheme(t) ? "blur(7px) brightness(0.95) saturate(0.5)" : `blur(5px) brightness(${dim}) saturate(0.6)`, opacity: isLightTheme(t) && !spec.bold ? 0.5 : 1 }}>
            {spec.items.map((it, i) => {
              const h = 520 + random(`cg${seed}-${i}-h`) * 160;
              const w = (h * it.size[0]) / it.size[1];
              const [x, y] = slots[(i * 2 + seed) % slots.length];
              const rot = (random(`cg${seed}-${i}-r`) - 0.5) * 18;
              return (
                <div key={i} style={{ position: "absolute", left: x - w / 2, top: y - h / 3, width: w, height: h, transform: `rotate(${rot}deg)`, padding: 12, background: t.colors.panel, boxShadow: "0 30px 60px rgba(0,0,0,0.6)" }}>
                  <Img src={srcs[i]} style={{ width: "100%", height: "100%", objectFit: "cover", filter: spec.bold ? "grayscale(0.15) sepia(0.3)" : "grayscale(0.5) sepia(0.15)" }} />
                </div>
              );
            })}
          </AbsoluteFill>
          {spec.bold ? <AbsoluteFill style={{ background: t.colors.kraft ?? t.colors.secondary, mixBlendMode: "multiply", opacity: 0.22 }} /> : null}
          {spec.clear ? <div style={{ position: "absolute", left: spec.clear.at[0] - spec.clear.w / 2, top: spec.clear.at[1] - spec.clear.h / 2, width: spec.clear.w, height: spec.clear.h, borderRadius: "50%", background: `radial-gradient(ellipse at 50% 50%, ${t.colors.canvas} 0%, ${t.colors.canvas} 45%, rgba(0,0,0,0) 72%)`, opacity: 0.92 }} /> : null}
          <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 35%, ${spec.bold && isLightTheme(t) ? "rgba(74,46,42,0.45)" : t.colors.dimMask} 100%)` }} />
        </AbsoluteFill>
      );
    }
    case "art": {
      // the art arrives already drawn (builtSec seconds into its own reveal), then keeps its slow life (drift, breathing)
      const built = ("fromSec" in spec && spec.fromSec !== undefined ? spec.fromSec : 0) - (spec.builtSec ?? (spec.art === "screenprint" ? 3.2 : 1.2));
      // endSec (print plates, 29 Nov 2026): the plate lifts away over 0.9 s so it stays inside its 3-6 s limit while the shot runs on
      const lift0 = "endSec" in spec && spec.endSec !== undefined ? 1 - Math.min(1, Math.max(0, (frame / fps - (spec.endSec - 0.9)) / 0.9)) : 1;
      // fromSec (WCL-E01 act 5 v2, 29 Nov 2026): the plate comes up over 0.6 s mid-shot, on the line it pictures, over `under`
      const from = "fromSec" in spec && spec.fromSec !== undefined ? Math.min(1, Math.max(0, (frame / fps - spec.fromSec) / 0.6)) : 1;
      const lift = Math.min(lift0, from);
      const plate = ((): React.ReactNode => { switch (spec.art) {
        case "screenprint":
          return <ScreenprintLandscape scene={spec.scene} seed={spec.seed ?? 11} startSec={built} soften={spec.soften} veil={spec.veil} bloomX={spec.bloomX} bloomY={spec.bloomY} bloomSize={spec.bloomSize} />;
        case "riso":
          return <RisoPrint scene={spec.scene} seed={spec.seed} startSec={built} soften={spec.soften} />;
        case "papercut":
          return <PaperCutCollage scene={spec.scene} startSec={built} soften={spec.soften} />;
        case "linocut":
          return <LinocutPlate scene={spec.scene} prism={spec.prism} seed={spec.seed} startSec={built} soften={spec.soften} />;
        case "engraving":
          return <EngravingPlate {...spec.plate} scene={spec.scene} caption={spec.caption} startSec={built} soften={spec.soften} />;
        case "cyanotype":
          return <CyanotypePrint scene={spec.scene} tone={spec.tone} frame={spec.frame} startSec={built} soften={spec.soften} />;
        default:
          return <AbstractBrushPlate layout={spec.layout} seed={spec.seed ?? 5} startSec={built} soften={spec.soften} />;
      } })();
      const lifted = lift >= 1 ? <>{plate}</> : <AbsoluteFill style={{ opacity: lift }}>{plate}</AbsoluteFill>;
      const under = "under" in spec ? spec.under : undefined;
      return under ? <><Ground spec={under} />{lifted}</> : lifted;
    }
    case "inset": {
      const c = chapterColour(spec.act);
      return (
        <AbsoluteFill style={{ background: t.colors.dimMask }}>
          <AbsoluteFill style={{ background: t.colors.canvas, opacity: 0.55 }} />
          <AbsoluteFill style={{ background: `radial-gradient(ellipse at ${50 + 6 * Math.sin(p * 3)}% 42%, ${c} 0%, transparent 60%)`, opacity: 0.3 }} />
          <AbsoluteFill style={{ background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 45%, ${t.colors.dimMask} 100%)` }} />
          <Dust n={90} color={t.colors.ink} opacity={0.22} seed={spec.act + 11} />
        </AbsoluteFill>
      );
    }
  }
};
