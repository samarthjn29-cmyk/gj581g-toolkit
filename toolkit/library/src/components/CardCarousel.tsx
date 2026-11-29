import React from "react";
import { AbsoluteFill, Easing, useCurrentFrame, useVideoConfig } from "remotion";
import { useTheme } from "../themes";
import { useAssets, useSourceFile } from "../registry";
import { exit, reveal, sec } from "../motion";
import { CropImage, type Rect } from "../layers/CropImage";
import { Label, type LabelSpec } from "../layers/Label";

// VIS-062 CardCarousel (studied ProCes Motion Design School, "Carousel in after effects tutorial", a 60 s Short,
// 29 Nov 2026; analysis only, nothing of theirs is used). A ring of 4-8 upright rounded cards turns round a
// hub: the whole ring is tilted a few degrees in space, every card counter-turns so it always reads upright,
// the turn eases in and out (slow, fast, slow: the speed curve is a bell), the fast middle is motion-blurred, and
// the card at the top (the focus) is a little larger. Ours: cards are registered pictures (srcId) or flat colour
// tiles with a two-word tag; the ring flies out from the hub on `startSec`, holds, and each `move` brings one card
// to the focus (`to`, the shorter way round) or spins whole turns (`turns`). Words are never set on a spinning card: the ring must
// rest 1.0 s before its next move so the viewer can read what it settled on.
// Best use: one set said as a set (the six dyes, the seven spectrum colours, the people in a story), then one card
// brought forward while the line names it. Limit: max 2 beats per episode, at most one per act; 4-8 cards,
// every card a registered source or a data colour; one move 0.9-3.2 s; at most 4 moves a beat. Not for: a
// sequence in time (TimelineRail), comparing two things (SplitComparisonCard), or any line that is a thesis.
export type CarouselCard = {
  srcId?: string; // a registered source picture (11_Sources)
  file?: string; // one file of that source, when it has several
  imgSize?: readonly [number, number];
  crop?: Rect;
  color?: string; // a data colour tile (given as data, the colour the line names)
  tag?: string; // one or two words in mono on the tile; never a sentence
};
export type CarouselMove = {
  atSec: number;
  durSec?: number; // 0.9-3.2, default 1.6
  to?: number; // bring this card (0-based index) to the focus at the top
  turns?: number; // extra whole turns, +1 clockwise, -1 anticlockwise (alone: a turn that comes back to the same card)
};
export type CardCarouselProps = {
  cards: CarouselCard[];
  moves?: CarouselMove[];
  startSec?: number; // the ring flies out from the hub
  exitSec?: number; // the ring folds back into the hub
  centre?: { text: string; atSec: number; untilSec?: number }; // one big word in the hub (key-word chip rule)
  labels?: LabelSpec[];
  cx?: number;
  cy?: number;
  cardSize?: number; // default 240 px
  tilt?: number; // 0-1, how far the ring leans back in space; default 0.6 (about 7 degrees)
  focus?: boolean; // the card at the top is 1.2x larger; default true
  blur?: boolean; // motion blur through the fast middle of a move; default true
};

// The ease of one move: a bell-shaped speed (slow, fast, slow). Peak speed is about 2.2x the average.
const MOVE_EASE = Easing.bezier(0.65, 0, 0.35, 1);

type Seg = { t0: number; t1: number; from: number; to: number };

// The ring's angle in degrees (clockwise positive) is a list of eased segments. Card i sits at -90 + i*360/n + angle,
// so the angle that puts card k at the top (-90) is -k*360/n.
export function planCarousel(n: number, moves: CarouselMove[]): Seg[] {
  if (n < 4 || n > 8) throw new Error(`CardCarousel: 4-8 cards (got ${n}).`);
  if (moves.length > 4) throw new Error("CardCarousel: at most 4 moves a beat.");
  const segs: Seg[] = [];
  let angle = 0;
  let prevEnd = -Infinity;
  for (const m of [...moves].sort((a, b) => a.atSec - b.atSec)) {
    const dur = m.durSec ?? 1.6;
    if (dur < 0.9 || dur > 3.2) throw new Error(`CardCarousel: a move lasts 0.9-3.2 s (got ${dur}).`);
    if (m.atSec - prevEnd < 1.0) throw new Error(`CardCarousel: the ring must rest 1.0 s before the move at ${m.atSec} s.`);
    if (m.to === undefined && m.turns === undefined) throw new Error("CardCarousel: a move needs `to` or `turns`.");
    let delta = 0;
    if (m.to !== undefined) {
      if (m.to < 0 || m.to >= n) throw new Error(`CardCarousel: card ${m.to} is not in the ring.`);
      const target = -(m.to * 360) / n;
      const cw = (((target - angle) % 360) + 360) % 360; // the way round that adds to the angle (clockwise)
      const ccw = (360 - cw) % 360;
      const turns = m.turns ?? 0;
      // no `turns`: the shorter way round; a signed `turns` forces the direction and adds whole turns
      const dir = turns !== 0 ? Math.sign(turns) : cw <= ccw ? 1 : -1;
      delta = dir * ((dir === 1 ? cw : ccw) + 360 * Math.abs(turns));
    } else {
      delta = (m.turns as number) * 360;
    }
    if (delta === 0) continue;
    segs.push({ t0: m.atSec, t1: m.atSec + dur, from: angle, to: angle + delta });
    angle += delta;
    prevEnd = m.atSec + dur;
  }
  return segs;
}

// Times the ring settles (the sound pass puts the landing hit on the settle frame, ENERGY rule 6).
export const carouselSettleSecs = (n: number, moves: CarouselMove[]): number[] => planCarousel(n, moves).map((s) => s.t1);

export function carouselAngle(segs: Seg[], tSec: number): number {
  let a = 0;
  for (const s of segs) {
    if (tSec >= s.t1) a = s.to;
    else if (tSec > s.t0) return s.from + (s.to - s.from) * MOVE_EASE((tSec - s.t0) / (s.t1 - s.t0));
    else break;
  }
  return a;
}

const luma = (hex: string) => {
  const h = hex.replace("#", "");
  const [r, g, b] = [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
  return 0.2126 * r + 0.7152 * g + 0.0722 * b;
};

const Face: React.FC<{ card: CarouselCard; size: number }> = ({ card, size }) => {
  const t = useTheme();
  const src = card.srcId ? useSourceFile(card.srcId, card.file) : null; // eslint-disable-line react-hooks/rules-of-hooks
  if (src && card.imgSize) return <CropImage src={src} imgSize={card.imgSize} crop={card.crop} width={size} height={size} />;
  const bg = card.color ?? t.colors.panel;
  return (
    <div style={{ width: size, height: size, background: bg, position: "relative" }}>
      {card.tag ? (
        <div
          style={{
            position: "absolute",
            left: 0,
            right: 0,
            bottom: 20,
            textAlign: "center", // the middle of the tile stays clear of the neighbours' corners
            fontFamily: t.fonts.mono,
            fontSize: 24,
            letterSpacing: 3,
            textTransform: "uppercase",
            color: luma(bg) > 150 ? t.colors.ink : "#FFF8EC",
          }}
        >
          {card.tag}
        </div>
      ) : null}
    </div>
  );
};

export const CardCarousel: React.FC<CardCarouselProps> = ({
  cards,
  moves = [],
  startSec = 0,
  exitSec,
  centre,
  labels = [],
  cx = 960,
  cy = 560,
  cardSize = 240,
  tilt = 0.6,
  focus = true,
  blur = true,
}) => {
  useAssets(["VIS-062", "MOT-001", "MOT-002"]);
  const t = useTheme();
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  const n = cards.length;
  const segs = planCarousel(n, moves);
  if (tilt < 0 || tilt > 1) throw new Error("CardCarousel: tilt is 0-1.");
  const R = cardSize / (2 * Math.sin(Math.PI / n)); // neighbours just touch at the corners
  const step = 360 / n;

  // how far the ring has flown out (0 at the hub, 1 on the ring) and folded back
  const stagger = t.motion.staggerSec * 0.6;
  const out = exitSec !== undefined ? exit(frame, fps, exitSec, t.motion.enterSec) : 1;

  // one motion-blur sample set: more samples where the ring turns fast
  const speed = Math.abs(carouselAngle(segs, (frame + 0.5) / fps) - carouselAngle(segs, (frame - 0.5) / fps)); // deg per frame
  const samples = blur && speed > 1.2 ? Math.min(7, 2 + Math.ceil(speed / 2)) : 1;
  const shutter = 0.6; // frames the virtual shutter stays open

  const ringAt = (angleDeg: number, key: string, opacity: number) => (
    <div key={key} style={{ position: "absolute", left: 0, top: 0, width: 0, height: 0, opacity }}>
      {cards.map((c, i) => {
        const p = reveal(frame, fps, startSec + i * stagger, t.motion.enterSec) * out;
        if (p <= 0) return null;
        const phi = ((-90 + i * step + angleDeg) * Math.PI) / 180;
        // closeness to the focus slot at the top: 1 at the top, 0 a full step away
        const off = Math.abs((((-90 + i * step + angleDeg + 90) % 360) + 540) % 360 - 180);
        const f = focus ? Math.max(0, 1 - off / step) : 0;
        const fe = f * f * (3 - 2 * f);
        const r = R * p;
        const sc = (0.35 + 0.65 * p) * (1 + 0.2 * fe);
        return (
          <div
            key={i}
            style={{
              position: "absolute",
              left: r * Math.cos(phi) - cardSize / 2,
              top: r * Math.sin(phi) - cardSize / 2,
              width: cardSize,
              height: cardSize,
              borderRadius: Math.round(cardSize * 0.13),
              overflow: "hidden",
              transform: `scale(${sc.toFixed(4)})`,
              opacity: Math.min(1, p * 1.6),
              boxShadow: `0 ${14 + 22 * fe}px ${36 + 30 * fe}px rgba(30,26,23,${(0.2 + 0.1 * fe).toFixed(3)})`,
              zIndex: Math.round(fe * 100) + i,
            }}
          >
            <Face card={c} size={cardSize} />
          </div>
        );
      })}
    </div>
  );

  const centreP = centre ? reveal(frame, fps, centre.atSec, t.motion.enterSec) * (centre.untilSec !== undefined ? exit(frame, fps, centre.untilSec, t.motion.enterSec) : 1) : 0;
  const hole = (2 * R - cardSize * 1.2) * 0.9;
  const word = centre ? centre.text.toUpperCase() : "";
  const centreSize = centre ? Math.max(48, Math.min(120, Math.floor(hole / (Math.max(3, word.length) * 0.72)))) : 0;

  return (
    <AbsoluteFill>
      <div
        style={{
          position: "absolute",
          left: cx,
          top: cy,
          width: 0,
          height: 0,
          transform: `perspective(2400px) rotateX(${(12 * tilt).toFixed(2)}deg) rotateY(${(-9 * tilt).toFixed(2)}deg)`,
          transformStyle: "preserve-3d",
        }}
      >
        {Array.from({ length: samples }, (_, s) => {
          const off = samples === 1 ? 0 : (s / (samples - 1) - 0.5) * shutter;
          const a = carouselAngle(segs, (frame + off) / fps);
          // equal-weight average of the samples: the s-th layer takes 1/(s+1) of the pile
          return ringAt(a, `s${s}`, 1 / (s + 1));
        })}
        {centre && centreP > 0 ? (
          <div
            style={{
              position: "absolute",
              left: -hole / 2,
              top: -centreSize,
              width: hole,
              textAlign: "center",
              fontFamily: t.fonts.headline,
              fontWeight: t.fonts.headlineWeight,
              letterSpacing: t.fonts.headlineTracking,
              fontSize: centreSize,
              lineHeight: 1.05,
              color: t.colors.accent,
              opacity: centreP,
              transform: `translateY(${((1 - centreP) * 24).toFixed(1)}px)`,
              zIndex: 500,
            }}
          >
            {word}
          </div>
        ) : null}
      </div>
      {labels.map((l, i) => (
        <Label key={i} spec={l} />
      ))}
    </AbsoluteFill>
  );
};

// kept for the sound pass and the Gate 2 checks: the frames a move runs
export const carouselMoveFrames = (n: number, moves: CarouselMove[], fps: number) =>
  planCarousel(n, moves).map((s) => ({ from: sec(s.t0, fps), to: sec(s.t1, fps) }));

