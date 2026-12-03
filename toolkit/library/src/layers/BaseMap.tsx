import React, { useEffect, useState } from "react";
import { continueRender, delayRender } from "remotion";
import { useSourceFile } from "../registry";

// BaseMap (WCL-E02 act 2 "Clean base maps", Sam 3 Dec 2026): SRC-110 Natural Earth 1:10m drawn as a clean flat map,
// the way Johnny Harris and Search Party build their map stages (CHANNEL_GRAMMAR map: a flat designed map, 64%): flat
// land and sea in the act's colours, a fine coastline, no labels, borders or roads of its own; the story is drawn on it
// by the shot (pins pop on, a line draws on, one big label). No borders are drawn, so the map does not show today's
// borders behind a past story (registry SRC-110 "Not for").
// Projection: Mercator, `k` px per radian, the canvas spanning `bbox` [lonW, latS, lonE, latN]; the act generator
// mirrors these maths (pins and marks in canvas px). Land comes from ne_10m_land, lakes from ne_10m_lakes.
export type BaseMapSpec = {
  bbox: readonly [number, number, number, number];
  k: number;
  land: string;
  sea: string;
  coast?: string; // coastline stroke colour
  coastWidth?: number; // canvas px (default 1.6)
  lake?: string; // default: the sea colour
  // relief (WCL-E02 act 2 "Fix the gaps", Sam 3 Dec 2026: give the clean base depth the way Johnny Harris and Search Party
  // do, keep the toned colours, no unregistered imagery): procedural shading of the land shape itself, no elevation data.
  // The land rises from its own coast (its alpha blurred by `blur` canvas px) with a fine fractal grain (`grain` 0-0.6) as
  // a satellite-like texture, lit from the top-left (`azimuth`, `elevation`), `height` the surface scale; `shelf` a pale
  // shallow-water glow round the coast in the sea. It shades the toned colours, never re-colours them.
  relief?: { soften?: number; octaves?: number; blur?: number; grain?: number; freq?: number; height?: number; azimuth?: number; elevation?: number; seed?: number; shelf?: string; shelfWidth?: number };
};

const LAND = "public/assets/maps/naturalearth/ne_10m_land.geojson";
const LAKES = "public/assets/maps/naturalearth/ne_10m_lakes.geojson";
const R = Math.PI / 180;
const mercY = (lat: number) => Math.log(Math.tan(Math.PI / 4 + (lat * R) / 2));
export const baseSize = (s: BaseMapSpec): [number, number] => [Math.round(s.k * (s.bbox[2] - s.bbox[0]) * R), Math.round(s.k * (mercY(s.bbox[3]) - mercY(s.bbox[1])))];
export const project = (s: BaseMapSpec, lon: number, lat: number): [number, number] => [s.k * (lon - s.bbox[0]) * R, s.k * (mercY(s.bbox[3]) - mercY(lat))];

type Ring = number[][];
const json = new Map<string, Promise<unknown>>();
const load = (url: string) => {
  if (!json.has(url)) json.set(url, fetch(url).then((r) => r.json()));
  return json.get(url)!;
};

/** Sutherland-Hodgman: a ring clipped to a lon/lat rectangle */
const clipRing = (ring: Ring, b: readonly number[]): Ring => {
  let out = ring;
  const edges: [(p: number[]) => boolean, (a: number[], c: number[]) => number[]][] = [
    [(p) => p[0] >= b[0], (a, c) => [b[0], a[1] + ((c[1] - a[1]) * (b[0] - a[0])) / (c[0] - a[0])]],
    [(p) => p[0] <= b[2], (a, c) => [b[2], a[1] + ((c[1] - a[1]) * (b[2] - a[0])) / (c[0] - a[0])]],
    [(p) => p[1] >= b[1], (a, c) => [a[0] + ((c[0] - a[0]) * (b[1] - a[1])) / (c[1] - a[1]), b[1]]],
    [(p) => p[1] <= b[3], (a, c) => [a[0] + ((c[0] - a[0]) * (b[3] - a[1])) / (c[1] - a[1]), b[3]]],
  ];
  for (const [inside, cut] of edges) {
    const res: Ring = [];
    for (let i = 0; i < out.length; i++) {
      const cur = out[i], prev = out[(i + out.length - 1) % out.length];
      const ci = inside(cur), pi = inside(prev);
      if (ci) {
        if (!pi) res.push(cut(prev, cur));
        res.push(cur);
      } else if (pi) res.push(cut(prev, cur));
    }
    out = res;
    if (!out.length) break;
  }
  return out;
};

const ringsOf = (g: { type: string; coordinates: unknown }): Ring[] =>
  g.type === "Polygon" ? (g.coordinates as Ring[]) : g.type === "MultiPolygon" ? (g.coordinates as Ring[][]).flat() : [];

const pathOf = (s: BaseMapSpec, fc: { features: { geometry: { type: string; coordinates: unknown } }[] }) => {
  const m = 2; // degrees of margin round the canvas
  const b = [s.bbox[0] - m, Math.max(-84, s.bbox[1] - m), s.bbox[2] + m, Math.min(84, s.bbox[3] + m)];
  const parts: string[] = [];
  for (const f of fc.features) {
    for (const ring of ringsOf(f.geometry)) {
      let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
      for (const p of ring) { if (p[0] < x0) x0 = p[0]; if (p[0] > x1) x1 = p[0]; if (p[1] < y0) y0 = p[1]; if (p[1] > y1) y1 = p[1]; }
      if (x1 < b[0] || x0 > b[2] || y1 < b[1] || y0 > b[3]) continue;
      const c = clipRing(ring, b);
      if (c.length < 3) continue;
      let lx = NaN, ly = NaN;
      const pts: string[] = [];
      for (const p of c) {
        const [x, y] = project(s, p[0], p[1]);
        if (Math.abs(x - lx) + Math.abs(y - ly) < 0.9) continue; // simplify: drop points under a pixel apart
        pts.push(`${x.toFixed(1)} ${y.toFixed(1)}`);
        lx = x; ly = y;
      }
      if (pts.length >= 3) parts.push("M" + pts.join("L") + "Z");
    }
  }
  return parts.join("");
};

const paths = new Map<string, { land: string; lakes: string }>();

export const BaseMapSvg: React.FC<{ spec: BaseMapSpec }> = ({ spec }) => {
  const landUrl = useSourceFile("SRC-110", LAND);
  const lakeUrl = useSourceFile("SRC-110", LAKES);
  const key = JSON.stringify(spec);
  const [d, setD] = useState(paths.get(key) ?? null);
  const [handle] = useState(() => (paths.has(key) ? null : delayRender("BaseMap: Natural Earth")));
  useEffect(() => {
    if (d) return;
    let live = true;
    Promise.all([load(landUrl), load(lakeUrl)]).then(([land, lakes]) => {
      const v = { land: pathOf(spec, land as never), lakes: pathOf(spec, lakes as never) };
      paths.set(key, v);
      if (live) setD(v);
      if (handle !== null) continueRender(handle);
    });
    return () => { live = false; };
  }, [d, key, landUrl, lakeUrl, spec, handle]);
  const [w, h] = baseSize(spec);
  const rl = spec.relief;
  const fid = "bmr" + (key.length + "_" + Math.abs([...key].reduce((a, c) => (a * 31 + c.charCodeAt(0)) | 0, 7)));
  const el = rl?.elevation ?? 48;
  return (
    <svg width={w} height={h} style={{ position: "absolute", left: 0, top: 0, overflow: "visible" }}>
      {rl ? (
        <defs>
          <filter id={fid} x={0} y={0} width={w} height={h} filterUnits="userSpaceOnUse" colorInterpolationFilters="sRGB">
            <feGaussianBlur in="SourceAlpha" stdDeviation={rl.blur ?? 16} result="ramp" />
            <feTurbulence type="fractalNoise" baseFrequency={rl.freq ?? 0.006} numOctaves={rl.octaves ?? 4} seed={rl.seed ?? 11} result="noise" />
            <feColorMatrix in="noise" type="matrix" values="0 0 0 0 0  0 0 0 0 0  0 0 0 0 0  1 0 0 0 0" result="na" />
            <feComposite in="ramp" in2="na" operator="arithmetic" k1={rl.grain ?? 0.4} k2={0.55} k3={0} k4={0} result="hgt" />
            <feDiffuseLighting in="hgt" surfaceScale={rl.height ?? 30} diffuseConstant={1} lightingColor="#ffffff" result="lit">
              <feDistantLight azimuth={rl.azimuth ?? 225} elevation={el} />
            </feDiffuseLighting>
            <feGaussianBlur in="lit" stdDeviation={rl.soften ?? 1.6} result="lits" />
            <feComposite in="SourceGraphic" in2="lits" operator="arithmetic" k1={1 / Math.sin((el * Math.PI) / 180)} k2={0} k3={0} k4={0} result="shaded" />
            <feComposite in="shaded" in2="SourceAlpha" operator="in" />
          </filter>
          <filter id={fid + "s"} x={-50} y={-50} width={w + 100} height={h + 100} filterUnits="userSpaceOnUse">
            <feGaussianBlur stdDeviation={(rl.shelfWidth ?? 26) * 0.6} />
          </filter>
        </defs>
      ) : null}
      <rect x={-w} y={-h} width={3 * w} height={3 * h} fill={spec.sea} />
      {d && rl?.shelf ? <path d={d.land} fill="none" stroke={rl.shelf} strokeWidth={rl.shelfWidth ?? 26} strokeLinejoin="round" filter={`url(#${fid}s)`} opacity={0.55} /> : null}
      {d ? (
        <>
          <path d={d.land} fill={spec.land} fillRule="evenodd" filter={rl ? `url(#${fid})` : undefined} />
          <path d={d.land} fill="none" stroke={spec.coast ?? "none"} strokeWidth={spec.coastWidth ?? 1.6} strokeLinejoin="round" />
          <path d={d.lakes} fill={spec.lake ?? spec.sea} />
        </>
      ) : null}
    </svg>
  );
};
