import React, { useMemo } from "react";
import { AbsoluteFill, interpolate, useCurrentFrame, useVideoConfig, Easing } from "remotion";
import { ThreeCanvas } from "@remotion/three";
import { useThree } from "@react-three/fiber";
import * as THREE from "three";
import { useAssets } from "../registry";
import { sec } from "../motion";

// VIS-082 PopUpBook (WCL-E02 act 4 Gate 2, 7 Dec 2026; Sam: "Try the 3D book", from the three.js account's
// book-opening post: idea only, our own build). A real 3D hardback in three.js (@remotion/three), lit from the top
// left, on whatever ground the shot sets (the canvas is transparent). The book opens on `openSec`, and on its right
// page a row of slots stands up like a pop-up card: each slot's bar rises on its `riseSec`; a slot with `flat` stays
// a dashed outline on the page (the gene that is not there). `turns` turn the right page over to a new page whose
// slots are given in `pages[i]`; the frame never moves except one slow camera drift (MechanismStage's rule: one
// input swapped, the stage held). Colours: only the bars carry colour (L vermilion, M green), the book is ink and
// paper. Labels are not drawn in 3D: the episode layer sets them as 2D chips (crisp type, the house face).
// Best use: a gene "page" in a very long book (the genome as a book), or any step where a page shows what is present
// and what is missing. Limit: max 1 shot per act, max 12 beats per episode; at most 2 page turns; 2-4 slots a page.
// Not for: a real document (use a real page), anything that claims to show a real molecule.

export type BookSlot = { gene: string; color: string; riseSec?: number; flat?: boolean };
export type PopUpBookProps = {
  openSec?: number; // the book opens (cover and pages swing flat over 1.4 s)
  pages: BookSlot[][]; // pages[0] is the first right page; pages[k] appears after turns[k-1]
  turns?: number[]; // seconds the right page turns over (max 2)
  coverColor?: string;
  drift?: number; // slow camera orbit in radians over the shot (default 0.12)
  durationSec?: number;
  startSec?: number;
};

const CamRig: React.FC<{ pos: [number, number, number] }> = ({ pos }) => {
  const { camera } = useThree();
  camera.position.set(pos[0], pos[1], pos[2]);
  camera.lookAt(0, -0.1, 0.35);
  camera.updateProjectionMatrix();
  return null;
};

const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;
const PAGE_W = 2.6, PAGE_D = 3.4, COVER_T = 0.08, BLOCK_T = 0.22;
const PAPER = "#EFE6D3", PAPER_EDGE = "#D9CDB3", INK = "#2A2522";

const ease = (frame: number, fps: number, at: number, dur: number) =>
  interpolate(frame, [sec(at, fps), sec(at + dur, fps)], [0, 1], { ...clamp, easing: Easing.bezier(0.33, 0, 0.15, 1) });

const DashedOutline: React.FC<{ w: number; h: number; d: number; color: string }> = ({ w, h, d, color }) => {
  const geo = useMemo(() => new THREE.EdgesGeometry(new THREE.BoxGeometry(w, h, d)), [w, h, d]);
  const line = useMemo(() => {
    const l = new THREE.LineSegments(geo, new THREE.LineDashedMaterial({ color, dashSize: 0.06, gapSize: 0.05, linewidth: 1 }));
    l.computeLineDistances();
    return l;
  }, [geo, color]);
  return <primitive object={line} />;
};

// slots stand on the page's surface (local y = 0), across the page (x), centred in depth (z)
const Slots: React.FC<{ slots: BookSlot[]; frame: number; fps: number; vis: number }> = ({ slots, frame, fps, vis }) => {
  const n = slots.length;
  const gap = PAGE_W / (n + 1);
  return (
    <group>
      {slots.map((s, i) => {
        const x = gap * (i + 1) - PAGE_W / 2;
        const h = 1.55;
        const p = s.flat || s.riseSec === undefined ? 0 : ease(frame, fps, s.riseSec, 0.9);
        const hh = Math.max(0.002, h * p);
        return (
          <group key={i} position={[x, 0, 0]}>
            {/* the slot's footprint, printed on the page */}
            <mesh position={[0, 0.003, 0]} rotation={[-Math.PI / 2, 0, 0]}>
              <planeGeometry args={[0.46, 0.34]} />
              <meshStandardMaterial color={INK} transparent opacity={0.18 * vis} />
            </mesh>
            {s.flat ? (
              <group position={[0, 0.78, 0]}>
                <mesh>
                  <boxGeometry args={[0.42, 1.55, 0.3]} />
                  <meshStandardMaterial color={"#F4EBDC"} transparent opacity={0.1 * vis} depthWrite={false} />
                </mesh>
                <DashedOutline w={0.42} h={1.55} d={0.3} color={"#1A1A1B"} />
              </group>
            ) : (
              <mesh position={[0, hh / 2, 0]} castShadow>
                <boxGeometry args={[0.42, hh, 0.3]} />
                <meshStandardMaterial color={s.color} roughness={0.55} metalness={0.0} transparent opacity={vis} />
              </mesh>
            )}
          </group>
        );
      })}
    </group>
  );
};

export const PopUpBook: React.FC<PopUpBookProps> = ({ openSec = 0.3, pages, turns = [], coverColor = "#7A2E22", drift = 0.12, durationSec = 20, startSec = 0 }) => {
  useAssets(["VIS-082"]);
  if (turns.length > 2) throw new Error("PopUpBook: at most 2 page turns.");
  if (pages.length !== turns.length + 1) throw new Error("PopUpBook: pages = turns + 1.");
  pages.forEach((pg) => {
    if (pg.length < 2 || pg.length > 4) throw new Error("PopUpBook: 2-4 slots a page.");
  });
  const frame = useCurrentFrame() - sec(startSec, 30);
  const { fps, width, height } = useVideoConfig();
  const open = ease(frame, fps, openSec, 1.4); // 0 closed -> 1 flat open
  const orbit = interpolate(frame, [0, sec(durationSec, fps)], [-drift / 2, drift / 2], clamp);
  // which page is showing, and the turning sheet
  let shown = 0;
  let turnP = 0;
  turns.forEach((t, k) => {
    const p = ease(frame, fps, t, 1.1);
    if (p >= 1) shown = k + 1;
    else if (p > 0) turnP = p;
  });
  const turning = turnP > 0 && turnP < 1;
  const coverAngle = Math.PI * (1 - open); // the right half swings from closed (folded over the left) to flat
  return (
    <AbsoluteFill>
      <ThreeCanvas width={width} height={height} gl={{ alpha: true, antialias: true }} style={{ background: "transparent" }}
        camera={{ fov: 30, position: [0, 7.6, 7.0], near: 0.1, far: 100 }}>
        <CamRig pos={[Math.sin(orbit) * 6.1, 6.9, Math.cos(orbit) * 6.1]} />
        <ambientLight intensity={0.85} />
        <directionalLight position={[-4, 8, 4]} intensity={1.9} />
        <directionalLight position={[5, 3, -2]} intensity={0.35} color={"#9fb7ff"} />
        <group rotation={[0, 0, 0]} position={[0, -0.6, 0.25]}>
          {/* left half: cover + page block, page on top */}
          <group position={[-PAGE_W / 2 - 0.02, 0, 0]}>
            <mesh position={[0, -COVER_T / 2, 0]}>
              <boxGeometry args={[PAGE_W + 0.12, COVER_T, PAGE_D + 0.16]} />
              <meshStandardMaterial color={coverColor} roughness={0.8} />
            </mesh>
            <mesh position={[0, BLOCK_T / 2, 0]}>
              <boxGeometry args={[PAGE_W, BLOCK_T, PAGE_D]} />
              <meshStandardMaterial color={PAPER_EDGE} roughness={0.9} />
            </mesh>
            <mesh position={[0, BLOCK_T + 0.002, 0]} rotation={[-Math.PI / 2, 0, 0]}>
              <planeGeometry args={[PAGE_W - 0.04, PAGE_D - 0.04]} />
              <meshStandardMaterial color={PAPER} roughness={0.95} />
            </mesh>
            {/* printed lines on the left page: a page of a very long book */}
            {Array.from({ length: 14 }, (_, i) => (
              <mesh key={i} position={[0, BLOCK_T + 0.004, -PAGE_D / 2 + 0.35 + i * 0.21]} rotation={[-Math.PI / 2, 0, 0]}>
                <planeGeometry args={[PAGE_W - 0.6 - (i % 3) * 0.25, 0.045]} />
                <meshStandardMaterial color={INK} transparent opacity={0.35} />
              </mesh>
            ))}
          </group>
          {/* right half hinged at the spine (x = 0) */}
          <group rotation={[0, 0, coverAngle]}>
            <group position={[PAGE_W / 2 + 0.02, 0, 0]}>
              <mesh position={[0, -COVER_T / 2, 0]}>
                <boxGeometry args={[PAGE_W + 0.12, COVER_T, PAGE_D + 0.16]} />
                <meshStandardMaterial color={coverColor} roughness={0.8} />
              </mesh>
              <mesh position={[0, BLOCK_T / 2, 0]}>
                <boxGeometry args={[PAGE_W, BLOCK_T, PAGE_D]} />
                <meshStandardMaterial color={PAPER_EDGE} roughness={0.9} />
              </mesh>
              <group position={[0, BLOCK_T + 0.002, 0]}>
                <mesh rotation={[-Math.PI / 2, 0, 0]}>
                  <planeGeometry args={[PAGE_W - 0.04, PAGE_D - 0.04]} />
                  <meshStandardMaterial color={PAPER} roughness={0.95} />
                </mesh>
                {/* the X chromosome rule along the page's foot */}
                <mesh position={[0, 0.003, 0.9]} rotation={[-Math.PI / 2, 0, 0]}>
                  <planeGeometry args={[PAGE_W - 0.5, 0.06]} />
                  <meshStandardMaterial color={INK} transparent opacity={0.55} />
                </mesh>
                {open > 0.92 && !turning ? <Slots slots={pages[shown]} frame={frame} fps={fps} vis={1} /> : null}
                {turning && turnP < 0.35 ? <Slots slots={pages[shown]} frame={frame} fps={fps} vis={1 - turnP / 0.35} /> : null}
              </group>
              {/* the turning sheet: lifts from the right page and swings over the spine to the left */}
              {turning ? (
                <group position={[-PAGE_W / 2 - 0.02, BLOCK_T + 0.01, 0]} rotation={[0, 0, Math.PI * turnP]}>
                  <mesh position={[PAGE_W / 2, 0, 0]} rotation={[-Math.PI / 2, 0, 0]}>
                    <planeGeometry args={[PAGE_W - 0.04, PAGE_D - 0.04]} />
                    <meshStandardMaterial color={PAPER} roughness={0.95} side={THREE.DoubleSide} />
                  </mesh>
                </group>
              ) : null}
            </group>
          </group>
        </group>
      </ThreeCanvas>
    </AbsoluteFill>
  );
};
