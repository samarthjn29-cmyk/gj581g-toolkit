#!/usr/bin/env python3
"""Extend a music bed that is shorter than its act (3 Dec 2026: act 1's 180 s bed under a 200.6 s act left 24 s with no
music). Finds a loop of L s (searched over --min..--max) whose two ends match best in harmony (chroma) and level (RMS),
as late in the track as possible so the start stays as approved, and crossfades it (4 s, equal power). The track's own
ending then lands --end-at seconds into the act (default: act length - 2.5, the last word).
usage: extend-bed.py BED.wav OUT.wav ACT_SECONDS [--end-at S] [--search-from 0.6]"""
import sys, subprocess, argparse
import numpy as np, librosa
ap = argparse.ArgumentParser(); ap.add_argument("bed"); ap.add_argument("out"); ap.add_argument("act", type=float)
ap.add_argument("--end-at", type=float, default=None); ap.add_argument("--search-from", type=float, default=0.6)
a = ap.parse_args()
y, sr = librosa.load(a.bed, sr=22050); dur = len(y) / sr
R = librosa.feature.rms(y=y, hop_length=512)[0]; fps = sr / 512
db = 20 * np.log10(R + 1e-9); loud = np.where(db > db.max() - 20)[0]
ending = loud[-1] / fps - 4                      # where the track's own ending starts
need = (a.end_at if a.end_at else a.act - 2.5) - ending
if need <= 0: sys.exit(f"bed is long enough (ending at {ending:.1f} s)")
C = librosa.feature.chroma_cqt(y=y, sr=sr, hop_length=512); w = int(4 * fps); best = None
for L in np.arange(max(4, need - 1.5), need + 1.5, 0.1):
    for X in np.arange(max(L + 2, dur * a.search_from), ending - 2, 0.25):
        i, j = int(X * fps), int((X - L) * fps); ca, cb = C[:, i - w // 2:i + w // 2], C[:, j - w // 2:j + w // 2]
        sim = (ca * cb).sum() / np.linalg.norm(ca) / np.linalg.norm(cb)
        r = abs(np.log(R[i - w // 2:i + w // 2].mean() / R[j - w // 2:j + w // 2].mean()))
        sc = sim - 0.5 * r
        if best is None or sc > best[0]: best = (sc, L, X, sim)
sc, L, X, sim = best
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", a.bed, "-filter_complex",
    f"[0:a]atrim=0:{X+2:.3f},asetpts=PTS-STARTPTS[a];[0:a]atrim={X-L-2:.3f}:{dur},asetpts=PTS-STARTPTS[b];"
    "[a][b]acrossfade=d=4:c1=qsin:c2=qsin", a.out], check=True)
print(f"loop {X-L:.2f}->{X:.2f} s (L {L:.2f}, harmony match {sim:.2f}); track ending now at {ending+L:.1f} s; new length {dur+L:.1f} s")
