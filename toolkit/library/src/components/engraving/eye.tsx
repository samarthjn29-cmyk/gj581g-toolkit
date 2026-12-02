import React from "react";
import { P, Wash, Engraved, arcPath, bandPath, polar, blobPath, rng, useHatch, usePlate } from "./core";

// The eye in section (VIS-078 `eye`, redrawn for VIS-081, 2 Dec 2026). Front (cornea) to the left. The coats are arcs
// round the back only: the sclera joins the cornea, the choroid runs on into the ciliary body, and the RETINA ends level
// with the lens's edge on each side (fact-check row 19: never a ring in front of the lens).
// Parts (washes): cornea, aqueous, iris, lens, vitreous, retina, coats (choroid + sclera), nerve.
// `prefix` renames every part (the framed copy on the study wall uses "framed": framedVitreous, ...).

const CX = 1000;
const CY = 540;
const R = 300; // sclera outer
const RS = 276; // sclera inner / choroid outer
const RC = 262; // choroid inner / retina outer
const RR = 248; // retina inner
const SCLERA = 140; // the sclera's front ends (degrees either side of the back)
const CHOROID = 137;
const RETINA = 126; // level with the lens equator (x ~ 850)
const LENS = { cx: 850, cy: 540, rx: 48, ry: 118 };

export const EYE_LABEL_POINTS = {
  aqueous: [728, 540] as const,
  lens: [850, 610] as const,
  vitreous: [1090, 440] as const,
  retina: polar(CX, CY, 255, 42),
};

export const EyeArt: React.FC<{ prefix?: string; labels?: boolean; washOnly?: boolean; inkOnly?: boolean }> = ({ prefix = "", labels = true, washOnly, inkOnly }) => {
  const h = useHatch();
  const { lines } = usePlate();
  const part = (n: string) => (prefix ? `${prefix}${n[0].toUpperCase()}${n.slice(1)}` : n);
  const [sTop, sBot] = [polar(CX, CY, R, -SCLERA), polar(CX, CY, R, SCLERA)];
  // cornea: a stronger curve from the sclera's two front ends, bulging forward (left)
  const cornea = `M ${sTop[0]} ${sTop[1]} A 215 215 0 0 0 ${sBot[0]} ${sBot[1]}`;
  const corneaIn = `M ${sTop[0] + 12} ${sTop[1] + 8} A 205 205 0 0 0 ${sBot[0] + 12} ${sBot[1] - 8}`;
  const [rTop, rBot] = [polar(CX, CY, RR, -RETINA), polar(CX, CY, RR, RETINA)];
  const vitreous = `${arcPath(CX, CY, RR, -RETINA, RETINA)} L ${LENS.cx + 4} ${LENS.cy + LENS.ry - 2} C ${LENS.cx + 60} ${LENS.cy + 90} ${LENS.cx + 60} ${LENS.cy - 90} ${LENS.cx + 4} ${LENS.cy - LENS.ry + 2} L ${rTop[0]} ${rTop[1]} Z`;
  const irisTop = `M ${sTop[0] + 20} ${sTop[1] + 18} L 812 ${CY - 62} L 800 ${CY - 60} L ${sTop[0] + 6} ${sTop[1] + 26} Z`;
  const irisBot = `M ${sBot[0] + 20} ${sBot[1] - 18} L 812 ${CY + 62} L 800 ${CY + 60} L ${sBot[0] + 6} ${sBot[1] - 26} Z`;
  const aqueous = `M ${sTop[0] + 12} ${sTop[1] + 8} A 205 205 0 0 0 ${sBot[0] + 12} ${sBot[1] - 8} L ${sBot[0] + 14} ${sBot[1] - 22} L 806 ${CY + 61} Q ${LENS.cx - LENS.rx - 6} ${CY} 806 ${CY - 61} L ${sTop[0] + 14} ${sTop[1] + 22} Z`;
  const [cTop, cBot] = [polar(CX, CY, RC, -CHOROID), polar(CX, CY, RC, CHOROID)];
  const ciliaryTop = `M ${cTop[0]} ${cTop[1]} L ${LENS.cx - 6} ${LENS.cy - LENS.ry + 26} L ${LENS.cx + 8} ${LENS.cy - LENS.ry + 34} L ${rTop[0] + 6} ${rTop[1] + 4} Z`;
  const ciliaryBot = `M ${cBot[0]} ${cBot[1]} L ${LENS.cx - 6} ${LENS.cy + LENS.ry - 26} L ${LENS.cx + 8} ${LENS.cy + LENS.ry - 34} L ${rBot[0] + 6} ${rBot[1] - 4} Z`;
  const nerve = { x: CX + R - 14, y: CY + 10, w: 250, h: 66 };
  const washes = (
    <>
      <Wash part={part("vitreous")} color="parchmentWash" o={0.7} origin={[1060, 540]} reach={300}>
        <path d={vitreous} />
      </Wash>
      <Wash part={part("coats")} color="vermilion" o={0.82} origin={[1240, 540]} reach={420}>
        <path d={bandPath(CX, CY, RS, RC, -CHOROID, CHOROID)} />
        <path d={ciliaryTop} />
        <path d={ciliaryBot} />
      </Wash>
      <Wash part={part("sclera")} color="parchmentWash" o={0.55} origin={[1260, 540]} reach={420}>
        <path d={bandPath(CX, CY, R, RS, -SCLERA, SCLERA)} />
      </Wash>
      <Wash part={part("retina")} color="rose" o={0.85} origin={[1250, 540]} reach={420}>
        <path d={bandPath(CX, CY, RC, RR, -RETINA, RETINA)} />
      </Wash>
      <Wash part={part("aqueous")} color="prussianLight" o={0.42} origin={[730, 540]} reach={240}>
        <path d={aqueous} />
      </Wash>
      <Wash part={part("cornea")} color="prussianLight" o={0.3} origin={[680, 540]} reach={240}>
        <path d={`${cornea} L ${sBot[0] + 12} ${sBot[1] - 8} A 205 205 0 0 1 ${sTop[0] + 12} ${sTop[1] + 8} Z`} />
      </Wash>
      <Wash part={part("iris")} color="sepia" o={0.75} origin={[800, 540]} reach={200}>
        <path d={irisTop} />
        <path d={irisBot} />
      </Wash>
      <Wash part={part("lens")} color="amber" o={0.95} origin={[850, 540]} reach={140}>
        <ellipse cx={LENS.cx} cy={LENS.cy} rx={LENS.rx} ry={LENS.ry} />
      </Wash>
      <Wash part={part("nerve")} color="ochre" o={0.75} origin={[1400, 575]} reach={200}>
        <rect x={nerve.x} y={nerve.y} width={nerve.w} height={nerve.h} rx={18} />
      </Wash>
    </>
  );
  if (washOnly) return washes;
  const ink = (
    <>
      {/* volume: a light hatched shade inside the globe, lower right, and the coats by tone */}
      <path d={`${arcPath(CX, CY, RR, 10, RETINA)} Q ${CX + 40} ${CY + 170} ${CX + 236} ${CY + 70} Z`} fill={h(0.15)} opacity={0.8} />
      <path d={bandPath(CX, CY, R, RS, -SCLERA, SCLERA)} fill={h(0.3, "l")} />
      <path d={bandPath(CX, CY, RS, RC, -CHOROID, CHOROID)} fill={h(0.75)} />
      <path d={bandPath(CX, CY, RC, RR, -RETINA, RETINA)} fill={h(0.3, "v")} />
      <path d={ciliaryTop} fill={h(0.6)} stroke={P.engraverInk} strokeWidth={1.2} />
      <path d={ciliaryBot} fill={h(0.6)} stroke={P.engraverInk} strokeWidth={1.2} />
      {/* outlines */}
      <path d={arcPath(CX, CY, R, -SCLERA, SCLERA)} fill="none" stroke={P.engraverInk} strokeWidth={4} />
      <path d={arcPath(CX, CY, RS, -SCLERA + 1, SCLERA - 1)} fill="none" stroke={P.engraverInk} strokeWidth={1.6} />
      <path d={arcPath(CX, CY, RC, -CHOROID, CHOROID)} fill="none" stroke={P.engraverInk} strokeWidth={1.6} />
      <path d={arcPath(CX, CY, RR, -RETINA, RETINA)} fill="none" stroke={P.engraverInk} strokeWidth={1.2} />
      <path d={cornea} fill="none" stroke={P.engraverInk} strokeWidth={4} />
      <path d={corneaIn} fill="none" stroke={P.engraverInk} strokeWidth={1.4} />
      {/* iris (a diaphragm in front of the lens) and the zonule fibres */}
      <path d={irisTop} fill={h(0.75, "v")} stroke={P.engraverInk} strokeWidth={1.6} />
      <path d={irisBot} fill={h(0.75, "v")} stroke={P.engraverInk} strokeWidth={1.6} />
      {[-1, 1].map((s) =>
        [0, 1, 2].map((k) => (
          <line key={`${s}${k}`} x1={LENS.cx - 8 + k * 6} y1={CY + s * (LENS.ry - 22 + k * 4)} x2={LENS.cx - 2 + k * 9} y2={CY + s * (LENS.ry + 16 + k * 2)} stroke={P.engraverInk} strokeWidth={0.9} />
        )),
      )}
      <ellipse cx={LENS.cx} cy={LENS.cy} rx={LENS.rx} ry={LENS.ry} fill={h(0.15, "v")} stroke={P.engraverInk} strokeWidth={3} />
      <path d={`M ${LENS.cx - 20} ${LENS.cy - 80} Q ${LENS.cx - 34} ${LENS.cy} ${LENS.cx - 20} ${LENS.cy + 80}`} fill="none" stroke={P.engraverInk} strokeWidth={1} opacity={0.7} />
      {/* optic nerve and its sheath */}
      <rect x={nerve.x} y={nerve.y} width={nerve.w} height={nerve.h} rx={18} fill={h(0.45, "x")} stroke={P.engraverInk} strokeWidth={3} />
      <line x1={nerve.x + 20} y1={nerve.y + 14} x2={nerve.x + nerve.w - 6} y2={nerve.y + 14} stroke={P.engraverInk} strokeWidth={1} />
      <line x1={nerve.x + 20} y1={nerve.y + nerve.h - 14} x2={nerve.x + nerve.w - 6} y2={nerve.y + nerve.h - 14} stroke={P.engraverInk} strokeWidth={1} />
      {/* vessels fanning from the disc along the retina, as the atlases drew them */}
      {[arcPath(CX, CY, RR - 9, -78, 3), arcPath(CX, CY, RR - 9, 9, 82), arcPath(CX, CY, RR - 22, -44, 1), arcPath(CX, CY, RR - 20, 11, 48)].map((d, i) => (
        <path key={i} d={d} fill="none" stroke={P.engraverInk} strokeWidth={i < 2 ? 2 : 1.2} />
      ))}
      <circle cx={CX + RR - 6} cy={CY + 6} r={9} fill={P.laidPaper} stroke={P.engraverInk} strokeWidth={1.6} />
    </>
  );
  if (inkOnly) return ink;
  return (
    <>
      {washes}
      {ink}
      {labels ? (
        <g opacity={lines}>
          <Leader from={EYE_LABEL_POINTS.aqueous} to={[480, 540]} text="AQUEOUS" anchor="end" />
          <Leader from={EYE_LABEL_POINTS.lens} to={[620, 860]} text="CRYSTALLINE LENS" anchor="end" />
          <Leader from={EYE_LABEL_POINTS.vitreous} to={[1420, 240]} text="VITREOUS" />
          <Leader from={EYE_LABEL_POINTS.retina} to={[1430, 860]} text="RETINA" />
        </g>
      ) : null}
    </>
  );
};

export const Leader: React.FC<{ from: readonly [number, number]; to: readonly [number, number]; text: string; anchor?: "start" | "end" }> = ({ from, to, text, anchor = "start" }) => (
  <g>
    <line x1={from[0]} y1={from[1]} x2={to[0]} y2={to[1]} stroke={P.engraverInk} strokeWidth={1.6} />
    <circle cx={from[0]} cy={from[1]} r={4} fill={P.engraverInk} />
    <Engraved x={to[0] + (anchor === "start" ? 12 : -12)} y={to[1] + 10} anchor={anchor} size={30}>
      {text}
    </Engraved>
  </g>
);

/** a small paper card with dried fragments drawn on it (no jar, no fluid): the eye's flap 3 and the study shelf */
export const FragmentsCard: React.FC<{ x: number; y: number; w: number; h: number; rot?: number; seed?: number; part?: string }> = ({ x, y, w, h, rot = 0, seed = 21, part = "fragments" }) => {
  const hatch = useHatch();
  const R = rng(seed);
  const n = 6;
  const frags = Array.from({ length: n }, (_, i) => {
    const col = i % 3;
    const row = Math.floor(i / 3);
    const fx = x + w * (0.2 + col * 0.3 + (R() - 0.5) * 0.1);
    const fy = y + h * (0.36 + row * 0.34 + (R() - 0.5) * 0.08);
    const r = Math.min(w, h) * (0.06 + R() * 0.045);
    return { fx, fy, r, d: blobPath(fx, fy, r, seed * 7 + i, 8, 0.5) };
  });
  return (
    <g transform={`rotate(${rot} ${x + w / 2} ${y + h / 2})`}>
      <rect x={x + 6} y={y + 9} width={w} height={h} fill={hatch(0.3)} opacity={0.6} />
      <rect x={x} y={y} width={w} height={h} fill={P.cyanWhite} />
      <rect x={x} y={y} width={w} height={h} fill={P.laidPaper} opacity={0.55} />
      <rect x={x} y={y} width={w} height={h} fill="none" stroke={P.engraverInk} strokeWidth={2.4} />
      <rect x={x + 10} y={y + 10} width={w - 20} height={h - 20} fill="none" stroke={P.engraverInk} strokeWidth={0.9} />
      <Wash part={part} color="sepia" o={0.9} origin={[x + w / 2, y + h / 2]} reach={Math.max(w, h) * 0.7}>
        {frags.map((fr, i) => (
          <path key={i} d={fr.d} />
        ))}
      </Wash>
      {frags.map((fr, i) => (
        <g key={i}>
          <path d={fr.d} transform={`translate(3 5)`} fill={hatch(0.3)} opacity={0.5} />
          <path d={fr.d} fill={hatch(0.6)} stroke={P.engraverInk} strokeWidth={1.6} />
          <path d={`M ${fr.fx - fr.r * 0.45} ${fr.fy - fr.r * 0.3} q ${fr.r * 0.3} ${-fr.r * 0.25} ${fr.r * 0.6} ${-fr.r * 0.1}`} stroke={P.laidPaper} strokeWidth={1.6} fill="none" />
        </g>
      ))}
    </g>
  );
};
