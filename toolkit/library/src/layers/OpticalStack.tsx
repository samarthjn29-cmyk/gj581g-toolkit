import React, { useId } from "react";
import { AbsoluteFill, Img, useCurrentFrame } from "remotion";
import { useTheme } from "../themes";
import { assetFile, checkAsset, useAsset, useRegistryMode } from "../registry";

// grounds v3 (WCL-E02 act 1, 2 Dec 2026): layer 1 on its own, so a shot in its own theme (Episode's ShotCanvas) draws
// that theme's canvas, blobs and texture instead of one solid colour (Forest shots were a flat #1D3A2E).
export const OpticalGround: React.FC<{ grid?: boolean }> = ({ grid = true }) => {
  const t = useTheme();
  const mode = useRegistryMode();
  const frame = useCurrentFrame();
  const uid = useId().replace(/[^a-zA-Z0-9]/g, "");
  const corners = ["0% 0%", "100% 0%", "100% 100%"];
  return (
    <AbsoluteFill style={{ backgroundColor: t.colors.canvas, overflow: "hidden" }}>
      {grid && t.colors.grid ? (
        <svg
          width={1920}
          height={1080}
          style={{ position: "absolute", opacity: t.optical.gridOpacity }}
        >
          <defs>
            <pattern
              id={`grid${uid}`}
              width={80}
              height={80}
              patternUnits="userSpaceOnUse"
            >
              <path
                d="M 80 0 L 0 0 0 80"
                fill="none"
                stroke={t.colors.grid}
                strokeWidth={1}
              />
            </pattern>
          </defs>
          <rect width="100%" height="100%" fill={`url(#grid${uid})`} />
        </svg>
      ) : null}
      {t.optical.blobs
        ? t.optical.blobs.colors.map((c, i) => {
            const b = t.optical.blobs!;
            const ph = (frame / 30) * b.speed + i * 2.1;
            const cx = 960 + Math.cos(ph * 0.7 + i) * (520 + 120 * i) * (i % 2 ? -1 : 1);
            const cy = 540 + Math.sin(ph * 0.9 + i * 1.7) * (300 + 40 * i);
            return (
              <div key={`b${i}`} style={{ position: "absolute", left: cx - b.size / 2, top: cy - b.size / 2, width: b.size, height: b.size, borderRadius: "50%", background: `radial-gradient(circle, ${c} 0%, transparent 68%)`, opacity: b.opacity, mixBlendMode: "multiply", filter: "blur(30px)" }} />
            );
          })
        : null}
      {t.optical.texture
        ? (() => {
            const tx = t.optical.texture!;
            const e = checkAsset("TEX-009", mode);
            const z = 1.06 + 0.02 * Math.sin(frame / 300);
            return <Img src={assetFile(e, tx.file)} style={{ position: "absolute", left: 0, top: 0, width: 1920, height: 1080, objectFit: "cover", transform: `scale(${z})`, mixBlendMode: tx.blend, opacity: tx.strength, filter: "grayscale(1)" }} />;
          })()
        : null}
      {t.colors.leaks.map((c, i) => (
        <AbsoluteFill
          key={c}
          style={{
            background: `radial-gradient(circle at ${corners[i % corners.length]}, ${c} 0%, transparent 42%)`,
          }}
        />
      ))}
    </AbsoluteFill>
  );
};

// LOK-010 OpticalStack: the five-layer frame every shot sits in, all from the active theme.
// 1 canvas (+ optional hairline grid and faint corner glows), 2 evidence (children), 3 callouts,
// 4 grade, 5 grain (pattern changes every N frames) and vignette.
export const OpticalStack: React.FC<{
  children: React.ReactNode;
  callouts?: React.ReactNode;
  grid?: boolean;
  grain?: boolean; // grounds v3: false on a `clean` beat (TODAY footage keeps its own surface: no grade wash, no grain; DIRECTOR rule 25)
}> = ({ children, callouts, grid = true, grain = true }) => {
  useAsset("LOK-010");
  const t = useTheme();
  const mode = useRegistryMode();
  const frame = useCurrentFrame();
  const uid = useId().replace(/[^a-zA-Z0-9]/g, "");
  const seed = Math.floor(frame / t.optical.grainStepFrames);
  return (
    <AbsoluteFill
      style={{ backgroundColor: t.colors.canvas, overflow: "hidden" }}
    >
      <OpticalGround grid={grid} />
      <AbsoluteFill>{children}</AbsoluteFill>
      {callouts ? <AbsoluteFill>{callouts}</AbsoluteFill> : null}
      {grain ? (<>
      <AbsoluteFill
        style={{
          background:
            "linear-gradient(180deg, rgba(255,250,240,0.025) 0%, rgba(0,0,0,0) 45%, rgba(0,0,0,0.08) 100%)",
        }}
      />
      <AbsoluteFill
        style={{ opacity: t.optical.grain, mixBlendMode: "overlay" }}
      >
        <svg width={1920} height={1080}>
          <filter id={`grain${uid}`}>
            <feTurbulence
              type="fractalNoise"
              baseFrequency={0.8}
              numOctaves={2}
              seed={seed}
              stitchTiles="stitch"
            />
            <feColorMatrix type="saturate" values="0" />
          </filter>
          <rect width="100%" height="100%" filter={`url(#grain${uid})`} />
        </svg>
      </AbsoluteFill>
      </>) : null}
      <AbsoluteFill
        style={{
          background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 55%, rgba(0,0,0,${t.optical.vignette}) 100%)`,
        }}
      />
      {mode === "build" ? (
        <div
          style={{
            position: "absolute",
            right: 28,
            top: 24,
            fontFamily: t.fonts.mono,
            fontSize: 18,
            letterSpacing: 1.5,
            color: t.colors.secondary,
            background: t.colors.chip,
            padding: "6px 12px",
            borderRadius: 4,
          }}
        >
          BUILD PREVIEW · NOT ALL ACTIVE
        </div>
      ) : null}
    </AbsoluteFill>
  );
};
