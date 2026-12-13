#!/usr/bin/env python3
"""D35 sound sync: is the voice in the finished cut where the voice file says it is? (Sam, 13 Dec 2026: "If something
can improve our workflow then use it".)

The mix lays Sam's narration, trimmed and spliced, under the picture; every underline, word card and cut is timed to
the voice's word file. If the mix and the word file disagree (a trim applied in one and not the other, a splice
shifted, a wrong offset) the whole chapter drifts, and the motion watch only sees it where an underline happens to sit.
This check cross-correlates the voice (as the word file times it) with the cut's sound, window by window, and reports
the offset in each window.

  FAIL  any window whose voice is found more than --max-ms (default 40 ms, about one frame) from where it should be
  WARN  windows where the voice is not found at all (music over it, or that passage was edited in only one of the two)

usage: av-sync-check.py CUT.mp4 VOICE.wav [--at 5.0] [--win 8] [--max-ms 40] [--report OUT.json]
  VOICE.wav: the voice exactly as the word file times it (the mix script's voice stem, or the trimmed narration file)
  --at: film time where VOICE.wav starts (the chapter card's length when the voice file starts at the first word)
"""
import argparse, json, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("cut"); ap.add_argument("voice"); ap.add_argument("--at", type=float, default=0.0)
ap.add_argument("--win", type=float, default=8.0); ap.add_argument("--search", type=float, default=0.6)
ap.add_argument("--max-ms", type=float, default=40.0); ap.add_argument("--report")
a = ap.parse_args()
SR = 4000


def load(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-vn", "-ac", "1", "-ar", str(SR),
                          "-af", "highpass=f=250,lowpass=f=1800", "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).astype(np.float64)


def env(x):
    """speech envelope (10 ms frames): robust to the music bed, the room tone and phase"""
    h = SR // 100; n = len(x) // h
    e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12)
    return np.log(e + 1e-4)


cut, voice = load(a.cut), load(a.voice)
ec, ev = env(cut), env(voice)
FR = 100; off = int(round(a.at * FR)); S = int(a.search * FR); Wn = int(a.win * FR)
rows, fails, warns = [], [], []
loud = ev > np.percentile(ev, 60)
for v0 in range(0, len(ev) - Wn, Wn):
    seg = ev[v0:v0 + Wn]
    if loud[v0:v0 + Wn].mean() < 0.25: continue                    # mostly pause: nothing to lock onto
    c0 = v0 + off
    lo, hi = c0 - S, c0 + Wn + S
    if lo < 0 or hi > len(ec): continue
    ref = ec[lo:hi]; s_ = (seg - seg.mean()) / (seg.std() + 1e-9)
    best, lag = -2, 0
    for L in range(0, 2 * S + 1):
        w = ref[L:L + Wn]; c = float(np.dot(s_, (w - w.mean()) / (w.std() + 1e-9)) / Wn)
        if c > best: best, lag = c, L - S
    t = (v0 + off) / FR; ms = lag * 1000 / FR
    rows.append({"t": round(t, 2), "offset_ms": ms, "corr": round(best, 3)})
    if best < 0.45: warns.append(f"voice not found near {t:.1f} s (corr {best:.2f}): music over it, or edited in only one of mix and word file")
    elif abs(ms) > a.max_ms: fails.append(f"voice at {t:.1f} s is {ms:+.0f} ms from where the word file puts it (corr {best:.2f})")
good = [r["offset_ms"] for r in rows if r["corr"] >= 0.45]
print(f"  {len(rows)} windows, voice found in {len(good)}; offset median {np.median(good) if good else float('nan'):+.0f} ms, "
      f"range {min(good) if good else 0:+.0f} to {max(good) if good else 0:+.0f} ms")
if a.report: json.dump({"windows": rows, "fails": fails, "warns": warns}, open(a.report, "w"), indent=1)
for w in warns[:8]: print("  WARN " + w)
if len(warns) > 8: print(f"  WARN ... {len(warns) - 8} more")
for f in fails[:12]: print("  FAIL " + f)
if len(fails) > 12: print(f"  FAIL ... {len(fails) - 12} more")
if not good: print("  FAIL D35 the voice was not found in the cut at all (wrong file or --at?)"); sys.exit(1)
print("  ok" if not fails else "  FAIL D35")
sys.exit(1 if fails else 0)
