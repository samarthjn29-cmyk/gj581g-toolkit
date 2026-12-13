#!/usr/bin/env python3
"""D37 voice splices: every join made in Sam's narration (pause trims, spliced fixes) is checked after the voice is
edited (Sam, 13 Dec 2026, on the third Reddit batch: "see what is actually helpful"; idea: re-listen around every
splice for a repeated word or a cut mid-thought).

No speech recogniser is reachable from the cloud box, so the check uses the word file and the sound itself:
  S1 clipped   a join falls inside a spoken word (word file, voice-stem time)                                  FAIL
  S2 doubled   the same word ends the passage before a join and starts the one after it                       FAIL
               or the 0.5 s either side of a join sound alike (envelope correlation over 0.9)                 WARN
  S3 crowded   less than 0.18 s between the last word before a join and the first after it                     WARN
  S4 click     a jump at the join: the 4 ms around it peak 4x above the 50 ms around it (high-passed)           WARN
Also writes OUT_splices.wav: 1 s either side of every join with a short tick between, for a listen in one go.

usage: splice-check.py VOICE_STEM.wav --joins JOINS --words WORDS.json [--out DIR]
  JOINS: a JSON list of join times in the stem's time, or a timeline file with "edits": {"<rec>": [[start, end, gap], ...]}
         (pause trims in the original recording's time; with --rec <rec> they are mapped to the edited stem's time)
  WORDS: word times in the stem's time ({"words": [[w, a, b], ...]} or a plain list); --words-offset to shift them
"""
import argparse, json, os, re, subprocess, sys
import numpy as np

ap = argparse.ArgumentParser()
ap.add_argument("voice"); ap.add_argument("--joins", required=True); ap.add_argument("--rec"); ap.add_argument("--words", required=True)
ap.add_argument("--words-offset", type=float, default=0.0); ap.add_argument("--out", default=".")
a = ap.parse_args()
SR = 16000
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", a.voice, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
x = np.frombuffer(raw, np.float32).astype(np.float64)
wj = json.load(open(a.words)); words = [(w, s + a.words_offset, e + a.words_offset) for w, s, e in (wj["words"] if isinstance(wj, dict) else wj)]
jj = json.load(open(a.joins))
if isinstance(jj, dict):
    eds = jj["edits"][a.rec] if a.rec else sum(jj["edits"].values(), [])
    joins, removed = [], 0.0
    for s, e, g in sorted(eds):                       # pause [s, e] of the recording kept as g seconds
        joins.append(s - removed + g / 2); removed += (e - s) - g
else:
    joins = [float(t) for t in jj]
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
fails, warns = [], []


def env(t0, t1):
    a0, a1 = max(0, int(t0 * SR)), min(len(x), int(t1 * SR)); h = SR // 100; seg = x[a0:a1]; n = len(seg) // h
    return np.log(np.sqrt((seg[:n * h].reshape(n, h) ** 2).mean(1) + 1e-12) + 1e-4) if n else np.zeros(1)


hp = np.diff(x, prepend=x[0])
for t in joins:
    inside = [w for w in words if w[1] + 0.02 < t < w[2] - 0.02]
    if inside: fails.append(f"S1 join at {t:.2f} s cuts into the word '{inside[0][0]}' ({inside[0][1]:.2f}-{inside[0][2]:.2f} s)")
    before = [w for w in words if w[2] <= t + 0.02]; after = [w for w in words if w[1] >= t - 0.02]
    if before and after:
        b, f = before[-1], after[0]
        if norm(b[0]) and norm(b[0]) == norm(f[0]): fails.append(f"S2 '{b[0]}' is said on both sides of the join at {t:.2f} s")
        if f[1] - b[2] < 0.18: warns.append(f"S3 only {f[1] - b[2]:.2f} s between '{b[0]}' and '{f[0]}' at the join {t:.2f} s")
        e1, e2 = env(b[2] - 0.5, b[2]), env(f[1], f[1] + 0.5)
        if len(e1) == len(e2) and len(e1) > 10 and e1.std() > 0.3 and e2.std() > 0.3:
            c = float(np.corrcoef(e1, e2)[0, 1])
            if c > 0.9: warns.append(f"S2 the half-second either side of the join at {t:.2f} s sound alike (corr {c:.2f}): a doubled word?")
    i = int(t * SR); near = np.abs(hp[max(0, i - SR // 250):i + SR // 250]); wide = np.abs(hp[max(0, i - SR // 20):i + SR // 20])
    if len(near) and wide.mean() > 1e-5 and near.max() > 4 * np.percentile(wide, 99): warns.append(f"S4 a click at the join {t:.2f} s")
# one listen file: 1 s either side of every join
tick = (0.2 * np.sin(2 * np.pi * 1500 * np.arange(int(0.05 * SR)) / SR)).astype(np.float32)
gap = np.zeros(int(0.25 * SR), np.float32)
parts = []
for t in joins: parts += [x[max(0, int((t - 1) * SR)):int((t + 1) * SR)].astype(np.float32), gap, tick, gap]
if parts:
    os.makedirs(a.out, exist_ok=True); p = os.path.join(a.out, "splices.wav")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", p], input=np.concatenate(parts).tobytes(), check=True)
print(f"  {len(joins)} joins checked" + (f"; listen: {os.path.join(a.out, 'splices.wav')}" if parts else ""))
for w in warns: print("  WARN " + w)
for f in fails: print("  FAIL " + f)
print("  ok" if not fails else "  FAIL D37")
sys.exit(1 if fails else 0)
