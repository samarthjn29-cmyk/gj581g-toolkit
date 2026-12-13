#!/usr/bin/env python3
"""D38 voice cuts (Sam, 13 Dec 2026, ch6 v1: "some words were not spoken completely").
Cause: pauses were trimmed at gaps taken from a word file whose words end where the next begins, so the cuts removed
breaths and parts of words. A cut may only remove audio measured as silence on the take itself.
usage: voice-cut-check.py TIMELINE.json TAKE_KEY=take.(wav|mp3) [...] [--floor -45] [--pad 0.08]
TIMELINE["edits"][TAKE_KEY] = [[start, end, kept_seconds], ...] in take time. The whole window start..end is removed and
kept_seconds of silence put in its place (as mix_chN.py edited() does). FAIL if any removed audio (30 ms RMS) is above --floor dB, or speech is within --pad s
of the removed span. Exit 1 on any FAIL."""
import json, subprocess, sys, argparse
import numpy as np
ap = argparse.ArgumentParser(); ap.add_argument("timeline"); ap.add_argument("takes", nargs="+")
ap.add_argument("--floor", type=float, default=-45.0); ap.add_argument("--pad", type=float, default=0.08)
a = ap.parse_args(); SR = 16000
ed = json.load(open(a.timeline)).get("edits", {}); fails = 0; n = 0
for kv in a.takes:
    key, path = kv.split("=", 1)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32); fr = int(0.03 * SR)
    db = 20 * np.log10(np.sqrt(np.convolve(x * x, np.ones(fr) / fr, "same")) + 1e-9)
    for s, e, keep in ed.get(key, []):
        n += 1; r0, r1 = s, e
        if r1 <= r0: continue
        lo, hi = int(max(0, r0 - a.pad) * SR), int(min(len(x) / SR, r1 + a.pad) * SR)
        peak = db[lo:hi].max() if hi > lo else -120
        if peak > a.floor:
            fails += 1; print(f"FAIL D38 {key} cut {r0:.2f}-{r1:.2f}s removes sound up to {peak:.1f} dB (floor {a.floor} dB, pad {a.pad}s)")
print(f"D38 voice cuts: {n} checked, {fails} remove speech or breath" if fails else f"  ok D38 {n} voice cuts remove only silence")
sys.exit(1 if fails else 0)
