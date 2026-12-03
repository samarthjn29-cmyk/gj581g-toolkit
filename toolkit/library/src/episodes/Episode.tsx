import React from "react";
import { AbsoluteFill, Audio, Easing, Freeze, Img, interpolate, Sequence, useCurrentFrame, useVideoConfig } from "remotion";
import { CameraMotionBlur } from "@remotion/motion-blur";
import { FocusMatchCut } from "../components/FocusMatchCut";
import { LensSettle } from "../components/LensSettle";
import { CinematicFinish, type FinishSpec } from "../layers/CinematicFinish";
import { COMPONENTS } from "../components";
import { ThemeColors, ThemeOverride, ThemeProvider, useTheme } from "../themes";
import { Ground, groundId, type GroundSpec } from "../layers/Ground";
import { OpticalGround, OpticalStack } from "../layers/OpticalStack";
import { PrismSplit } from "../components/PrismSplit";
import { PageTurn } from "../components/PageTurn";
import { ColourFlood } from "../components/ColourFlood";
import { IrisBlink, LightLeak, SpectrumSweep, TornPaper, RGBSplit, WhipPan, PinholeProject } from "../components/SeriesTransitions";
import { MacroDive } from "../components/MacroDive";
import { PushThrough } from "../components/PushThrough";
import { SlideAcross } from "../components/SlideAcross";
import { PaperBandWipe } from "../components/PaperBandWipe";
import { ColourBlockWipe } from "../components/ColourBlockWipe";
import { FlashFrame } from "../components/FlashFrame";
import { DraftingWipe } from "../components/DraftingWipe";
import { PhotoToCard } from "../components/PhotoToCard";
import { CanvasGridPan } from "../components/CanvasGridPan";
import { InkBleed } from "../components/InkBleed";
import { ShapeMorph } from "../components/ShapeMorph";
import { CutOnAction } from "../components/CutOnAction";
import { StaticBurst } from "../components/StaticBurst";
import { assetFile, RegistryModeProvider, useAsset, useAssets } from "../registry";
import { sec } from "../motion";
import { RunningHead } from "../layers/RunningHead";
import { ShotOverlay, type ShotOverlaySpec } from "../layers/ShotOverlay";
import { FXCamera, FXLight, useDolly, type CinemaFXSpec } from "../layers/CinemaFX";

// One act of an episode, composed only from library components (src/episodes/epXX-actYY.json).
// Episodes always render in strict registry mode: every ID in a beat must be Active.
export type Beat = {
  id: string;
  start: number; // seconds, from the locked word times
  end: number;
  component: string;
  props: Record<string, unknown>;
  assets: string[]; // every registry ID the beat uses, as on the beat sheet
  themeId?: string; // this shot alone renders in another theme (act 3's last shot is act 4's dark room, LOK-009: the join is one picture)
  transitionIn?: "cut" | "dissolve" | "push" | "slide" | "band" | "block" | "flash" | "match" | "lens" | "draft" | "photocard" | "canvas" | "ink" | "morph" | "action" | "static" | "prism" | "pageturn" | "flood" | "dive" | "iris" | "leak" | "sweep" | "tear" | "rgb" | "whip" | "pinhole"; // lens = TRN-017 LensSettle (a cut that settles through a lens)
  // Options for the transition (22 Nov 2026, Sam: "more transitions and transition music"): band = TRN-011
  // PaperBandWipe {dir, tone}; block = TRN-012 ColourBlockWipe {color (data colour), side}; flash = TRN-013 FlashFrame.
  // 23 Nov 2026 (Sam: "Build the transitions which we haven't built yet"): draft = TRN-002 DraftingWipe {angle, dir};
  // photocard = TRN-003 PhotoToCard {rect}; canvas = TRN-004 CanvasGridPan {dir, pull}; ink = TRN-005 InkBleed {at, tint};
  // morph = TRN-009 ShapeMorph {fromShape, toShape}; action = TRN-010 CutOnAction {dir, px}; static = TRN-014 StaticBurst.
  transition?: Record<string, unknown>;
  // The shot's ground (LOK-027 paper, MAP-011 map, LOK-028 blur, VIS-050 collage, LOK-029 inset); none = the theme
  // canvas (graphite). Its ID must be in `assets`. Rule in scripts/ground-check.mjs.
  ground?: GroundSpec;
  hitSec?: number; // a thump or sub lands here (seconds from the shot's start): the whole shot pops 1 -> 1.05 -> 1 (0.1 s up, 0.35 s down); for shots with no stage of their own (PerspectiveGrid, KeywordPanel)
  focus?: [number, number]; // key point for a push-through (the last shot's key picture)
  beats?: string[]; // the beat-sheet beats this shot covers (a shot may join beats whose picture carries on)
  // chips, quote chips and stickers over the component (layers/ShotOverlay.tsx); their IDs must be in `assets`
  overlay?: ShotOverlaySpec;
  // act join (WCL-E01 act 5, Director's Builder 1): the first beat's match/slide/push starts from a still of the previous
  // act's real last frame (a registered file of `id`, e.g. TRN-015), so the act boundary carries a designed transition
  joinFrom?: { id: string; file: string };
  // VIS-073 CinemaFX (Sam, 30 Nov 2026): dolly (the ground follows at its parallax), rack focus, rays, dust, flare, flicker
  fx?: CinemaFXSpec;
  clean?: boolean; // grounds v3 (DIRECTOR rule 25): TODAY footage keeps its own surface - no act grain, grade wash or film dust on it
  colors?: Record<string, string>; // colour pass (3 Dec 2026): the component's theme colours overridden for this shot (e.g. ink cream on a dark paper ground); ground and overlay keep theirs
  edge?: number; // grammar pass (3 Dec 2026): real darks at the frame's edge over the picture, under the overlay (0-0.85; Johnny Harris's map and page vignettes); the act's colour gate measured pale maps and pages as dull
  groundInTheme?: boolean; // a themeId shot draws its ground too, in its own theme (episode 2 two-theme art grounds); off for the locked acts, where a themeId shot never showed its ground
  note?: string;
};
// Sound: every file is a registered asset (the narration take is an SRC row, the sounds SFX rows).
// `file` picks one of the row's registered files (an SFX kit's variants: rule V in scripts/sound-pass.py, never the
// same file twice within 10 s).
export type Cue = { id: string; atSec: number; volumeDb?: number; fadeInSec?: number; fadeOutSec?: number; endSec?: number; file?: string };
// finish: LOK-030 CinematicFinish over the whole act. motionBlur: LOK-031 on the moving transitions (slide, push,
// match) for their first 0.8 s only, 12 samples (6 until 30 Nov 2026: ghost copies showed at act 6 Gate 3) at a 180-degree shutter (render cost stays inside those frames).
export type EpisodeProps = { episodeId: string; themeId: string; beats: Beat[]; voice?: Cue; audio?: Cue[]; note?: string; runningHead?: { text: string; fromSec?: number; untilSec?: number }; finish?: FinishSpec | false; motionBlur?: boolean | number; previewMode?: boolean };

const MOVING = new Set(["slide", "push", "match", "canvas", "photocard"]);
// motionBlur may be a sample count (default 12): a shot joined from a WebGL globe (MAP-013) crashed Chrome at 12 (sampler, 30 Nov 2026)
const BlurWindow: React.FC<{ frames: number; samples?: number; children: React.ReactNode }> = ({ frames, samples = 12, children }) => {
  useAsset("LOK-031");
  const frame = useCurrentFrame();
  return frame < frames ? <CameraMotionBlur shutterAngle={180} samples={samples}>{children}</CameraMotionBlur> : <>{children}</>;
};

const Sound: React.FC<{ cue: Cue }> = ({ cue }) => {
  const e = useAsset(cue.id);
  const { fps } = useVideoConfig();
  const from = sec(cue.atSec, fps);
  const dur = cue.endSec !== undefined ? sec(cue.endSec, fps) - from : undefined;
  const g = Math.pow(10, (cue.volumeDb ?? 0) / 20);
  const fi = sec(cue.fadeInSec ?? 0, fps);
  const fo = sec(cue.fadeOutSec ?? 0, fps);
  return (
    <Sequence from={from} durationInFrames={dur} name={`sound ${cue.id}`}>
      <Audio
        src={assetFile(e, cue.file)}
        volume={(f) => {
          let v = g;
          if (fi > 0) v *= interpolate(f, [0, fi], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          if (fo > 0 && dur !== undefined) v *= interpolate(f, [dur - fo, dur], [1, 0], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
          return v;
        }}
      />
    </Sequence>
  );
};

// `built`: a hard cut lands on a fully built frame (independent review, 22 Nov 2026: 12 of 19 cuts blinked
// to the bare canvas because every component faded its base in from 0). The shot's base entrance is moved
// before its first frame (startSec -1); cued overlays keep their own times. A shot whose act file sets a
// deliberate startSec (> 0.3 s, e.g. a dark room fading up from a dark shot) keeps it.
const HitPop: React.FC<{ hitSec?: number; children: React.ReactNode }> = ({ hitSec, children }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (hitSec === undefined) return <>{children}</>;
  const t = frame / fps - hitSec;
  const s = t < 0 ? 1 : t < 0.1 ? 1 + 0.05 * Easing.out(Easing.cubic)(t / 0.1) : t < 0.45 ? 1 + 0.05 * (1 - Easing.inOut(Easing.cubic)((t - 0.1) / 0.35)) : 1;
  return <AbsoluteFill style={{ transform: `scale(${s})`, transformOrigin: "50% 50%" }}>{children}</AbsoluteFill>;
};

const Shot: React.FC<{ beat: Beat; built?: boolean }> = ({ beat, built }) => {
  const entry = COMPONENTS[beat.component];
  if (!entry) throw new Error(`${beat.id}: ${beat.component} is not a library component.`);
  const C = entry.Component;
  const st = beat.props.startSec as number | undefined;
  const props = built && !(st !== undefined && st > 0.3) ? { ...beat.props, startSec: -1 } : beat.props;
  const ov = beat.overlay;
  if (ov) {
    const need = [...((ov.chips ?? []).length ? ["TXT-024"] : []), ...((ov.quotes ?? []).length ? ["TXT-025"] : []), ...((ov.stickers ?? []).length ? ["VIS-060"] : []), ...(ov.stickers ?? []).map((x) => x.srcId), ...((ov.labels ?? []).length ? ["TXT-010"] : []), ...(ov.tag ? ["TXT-011"] : [])];
    for (const id of need) if (!beat.assets.includes(id)) throw new Error(`${beat.id}: overlay uses ${id}, which is not listed in the beat's assets.`);
  }
  const over = ov ? <ShotOverlay spec={ov} /> : null;
  const actTheme = useTheme();
  const fx = beat.fx;
  if (fx && !beat.assets.includes("VIS-073")) throw new Error(`${beat.id}: fx uses VIS-073 CinemaFX, which is not listed in the beat's assets.`);
  const hit = (n: React.ReactNode) => (beat.hitSec !== undefined ? <HitPop hitSec={beat.hitSec}>{n}</HitPop> : <>{n}</>);
  const picture = (
    <>
      <FXCamera fx={fx}>
        <ThemeColors colors={beat.colors as any}>
          <C {...props} />
        </ThemeColors>
      </FXCamera>
      {fx ? <FXLight fx={fx} /> : null}
      {beat.edge ? <AbsoluteFill style={{ pointerEvents: "none", background: `radial-gradient(ellipse at 50% 50%, rgba(0,0,0,0) 38%, rgba(8,6,4,${Math.min(0.85, beat.edge)}) 100%)` }} /> : null}
    </>
  );
  if (beat.ground && !beat.assets.includes(groundId(beat.ground))) throw new Error(`${beat.id}: ground ${groundId(beat.ground)} is not listed in the beat's assets.`);
  const grounded = (n: React.ReactNode) =>
    beat.ground ? (
      <ThemeOverride paper={beat.ground.kind === "paper" && beat.ground.tone !== "dark"}>
        <GroundDolly fx={fx}>
          <Ground spec={beat.ground} />
        </GroundDolly>
        {n}
      </ThemeOverride>
    ) : (
      <>{n}</>
    );
  if (beat.themeId) {
    // the shot's picture is in its own theme (act 4's drawn dark room, LOK-009; from episode 2 the second colour theme);
    // its chips, tags and quotes stay in the act's theme, so one accent runs through the act
    return hit(
      <>
        <ThemeProvider themeId={beat.themeId} accent={actTheme.colors.accent}>
          <ShotCanvas>{beat.groundInTheme ? grounded(picture) : picture}</ShotCanvas>
        </ThemeProvider>
        {over}
      </>,
    );
  }
  if (!beat.ground) return hit(<>{picture}{over}</>);
  return grounded(hit(<>{picture}{over}</>));
};

// the ground under a dollying shot moves at the dolly's parallax (default 0.35): the art plate reads as a world behind
const GroundDolly: React.FC<{ fx?: CinemaFXSpec; children: React.ReactNode }> = ({ fx, children }) => {
  const st = useDolly(fx, fx?.dolly?.parallax ?? 0.35);
  return st ? <AbsoluteFill style={st}>{children}</AbsoluteFill> : <>{children}</>;
};

const JoinStill: React.FC<{ id: string; file: string }> = ({ id, file }) => {
  const e = useAsset(id);
  return (
    <AbsoluteFill>
      <Img src={assetFile(e, file)} style={{ width: 1920, height: 1080 }} />
    </AbsoluteFill>
  );
};

// dissolve (motion study 3 Dec 2026, CHANNEL_GRAMMAR "Joins and motion" rule 1; Sam: "Follow the channels"): a plain
// crossfade, the last frame of the old shot fading off the new one as it plays, over transition.durSec (0.8-2.2 s,
// default 1.5); no blur, no scale. Only where the act changes world or era (PolyMatter, Howtown), 1-3 per act.
// Needs a registry row (TRN) before an act may use it.
const Dissolve: React.FC<{ durSec?: number; from: React.ReactNode; to: React.ReactNode }> = ({ durSec = 1.5, from, to }) => {
  const frame = useCurrentFrame();
  const { fps } = useVideoConfig();
  if (durSec < 0.8 || durSec > 2.2) throw new Error(`dissolve ${durSec} s is outside 0.8-2.2 s.`);
  const p = interpolate(frame, [0, durSec * fps], [0, 1], { extrapolateLeft: "clamp", extrapolateRight: "clamp" });
  return (
    <AbsoluteFill>
      <AbsoluteFill>{to}</AbsoluteFill>
      {p < 1 ? <AbsoluteFill style={{ opacity: 1 - p }}>{from}</AbsoluteFill> : null}
    </AbsoluteFill>
  );
};

const Beats: React.FC<{ beats: Beat[]; motionBlur?: boolean | number }> = ({ beats, motionBlur }) => {
  const { fps } = useVideoConfig();
  useAssets(Array.from(new Set(beats.flatMap((b) => [...b.assets, COMPONENTS[b.component]?.assetId ?? b.component]))));
  return (
    <>
      {beats.map((b, i) => {
        const from = sec(b.start, fps);
        const dur = sec(b.end, fps) - from;
        const prev = beats[i - 1];
        const entry = COMPONENTS[b.component];
        const cut = i > 0 && (!b.transitionIn || b.transitionIn === "cut" || b.transitionIn === "lens");
        let body: React.ReactNode = <Shot beat={b} built={cut} />;
        if (b.transitionIn === "slide" && prev) {
          const prevDur = sec(prev.end, fps) - sec(prev.start, fps);
          body = (
            <SlideAcross
              from={
                <Freeze frame={prevDur - 1}>
                  <Sequence durationInFrames={prevDur} layout="none">
                    <Shot beat={prev} />
                  </Sequence>
                </Freeze>
              }
              to={<Shot beat={b} built />}
            />
          );
        }
        const frozenPrev = () => {
          const prevDur = sec(prev.end, fps) - sec(prev.start, fps);
          return (
            <Freeze frame={prevDur - 1}>
              <Sequence durationInFrames={prevDur} layout="none">
                <Shot beat={prev} />
              </Sequence>
            </Freeze>
          );
        };
        // eslint-disable-next-line @typescript-eslint/no-explicit-any
        const o = (b.transition ?? {}) as any;
        if (b.transitionIn === "dissolve" && prev) body = <Dissolve durSec={o.durSec} from={frozenPrev()} to={<Shot beat={b} />} />;
        if (b.transitionIn === "band" && prev) body = <PaperBandWipe {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "block" && prev) body = <ColourBlockWipe {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "flash" && prev) body = <FlashFrame {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "match" && prev) body = <FocusMatchCut from={frozenPrev()} to={<Shot beat={b} built />} focus={b.focus ?? [960, 540]} />;
        if (b.transitionIn === "match" && !prev && b.joinFrom) body = <FocusMatchCut from={<JoinStill {...b.joinFrom} />} to={<Shot beat={b} built />} focus={b.focus ?? [960, 540]} />;
        if (b.transitionIn === "lens" && prev) body = <LensSettle {...o}><Shot beat={b} built /></LensSettle>;
        if (b.transitionIn === "draft" && prev) body = <DraftingWipe {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "photocard" && prev) body = <PhotoToCard {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "canvas" && prev) body = <CanvasGridPan {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "ink" && prev) body = <InkBleed {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "morph" && prev) body = <ShapeMorph {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        // Cut on action plays the old shot ON past its end (its movement keeps going: the lid keeps closing) until the cut
        // at leadSec, never a frozen frame (Director, 23 Nov 2026: a frozen lid stops dead and only the frame slides).
        if (b.transitionIn === "action" && prev) {
          const prevDur = sec(prev.end, fps) - sec(prev.start, fps);
          body = (
            <CutOnAction
              {...o}
              from={
                <Sequence from={-prevDur} layout="none">
                  <Shot beat={prev} />
                </Sequence>
              }
              to={<Shot beat={b} built />}
            />
          );
        }
        if (b.transitionIn === "prism" && prev) body = <PrismSplit {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "pageturn" && prev) body = <PageTurn {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "flood" && prev) body = <ColourFlood {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "dive" && prev) body = <MacroDive {...o} focus={o.focus ?? b.focus ?? [960, 540]} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "static" && prev) body = <StaticBurst {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "iris" && prev) body = <IrisBlink {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "leak" && prev) body = <LightLeak {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "sweep" && prev) body = <SpectrumSweep {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "tear" && prev) body = <TornPaper {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "rgb" && prev) body = <RGBSplit {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "whip" && prev) body = <WhipPan {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "pinhole" && prev) body = <PinholeProject {...o} from={frozenPrev()} to={<Shot beat={b} built />} />;
        if (b.transitionIn === "push" && prev) {
          const prevDur = sec(prev.end, fps) - sec(prev.start, fps);
          body = (
            <PushThrough
              from={
                <Freeze frame={prevDur - 1}>
                  <Sequence durationInFrames={prevDur} layout="none">
                    <Shot beat={prev} />
                  </Sequence>
                </Freeze>
              }
              to={<Shot beat={b} built />}
              atSec={0}
              focus={b.focus ?? [960, 540]}
            />
          );
        }
        if (motionBlur && prev && b.transitionIn && MOVING.has(b.transitionIn)) body = <BlurWindow frames={Math.round(0.8 * fps)} samples={typeof motionBlur === "number" ? motionBlur : 12}>{body}</BlurWindow>;
        return (
          <Sequence key={b.id} from={from} durationInFrames={dur} name={`${b.id} ${b.component}`}>
            <OpticalStack grid={entry?.grid ?? true} grain={!b.clean}>{body}</OpticalStack>
          </Sequence>
        );
      })}
    </>
  );
};

// A shot in its own theme paints that theme's canvas over the act's moving colour fields (act 3's last shot is act 4's dark room).
// grounds v3 (2 Dec 2026): the theme's whole layer 1 (canvas, blobs, texture), not one solid colour.
const ShotCanvas: React.FC<{ children: React.ReactNode }> = ({ children }) => (
  <AbsoluteFill>
    <OpticalGround grid={false} />
    {children}
  </AbsoluteFill>
);

export const Episode: React.FC<EpisodeProps> = ({ themeId, beats, voice, audio = [], runningHead, finish, motionBlur, previewMode }) => (
  // previewMode: a test cut for Sam with candidate (Planned) pieces; frames carry BUILD PREVIEW. Never for a delivery.
  <RegistryModeProvider mode={previewMode ? "build" : "render"}>
    <ThemeProvider themeId={themeId}>
      <AbsoluteFill>
        {finish ? (
          <CinematicFinish spec={finish} cleanFrames={beats.filter((b) => b.clean).map((b) => [Math.round(b.start * 30), Math.round(b.end * 30)] as [number, number])}>
            <Beats beats={beats} motionBlur={motionBlur} />
          </CinematicFinish>
        ) : (
          <Beats beats={beats} motionBlur={motionBlur} />
        )}
        {runningHead ? <RunningHead text={runningHead.text} fromSec={runningHead.fromSec} untilSec={runningHead.untilSec} beats={beats} /> : null}
        {voice ? <Sound cue={voice} /> : null}
        {audio.map((c) => (
          <Sound key={`${c.id}${c.atSec}`} cue={c} />
        ))}
      </AbsoluteFill>
    </ThemeProvider>
  </RegistryModeProvider>
);
