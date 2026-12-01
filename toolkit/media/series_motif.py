#!/usr/bin/env python3
"""Series sound motif candidates (1 Dec 2026; standing rule: "a series sound motif at each episode's turns", one short
figure of about four notes on one instrument, at the series title, the act's hinge line and the episode's last frame,
never under words; chosen by Sam by ear from a sampler first). Written in code, nothing to license.

Episode 1's beds (Singularity / AETHER / CAVERNS) sit in F minor at the act openings and the ending, so the candidates
are in F minor / A-flat:
  A cones  - glass pluck, three notes rising like the three cones (long, medium, short: Ab4 C5 F5), then Eb5 left open
  B felt   - a soft felt piano, F4 Ab4 G4 C5: a small question
  C bowed  - bowed glass (slow attack, slight vibrato), Ab4 Eb5 C5 F5: wider, more cinematic, lands on F
Usage: series_motif.py <A|B|C> <out.wav> [--tail 4.5]   writes the dry+reverb figure, stereo 48 kHz, peak -6 dBFS."""
import sys, numpy as np, soundfile as sf
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from synth_bed import SR, hz, pluck, reverb, lowpass

FIGS = {
    'A': ([68, 72, 77, 75], [0.0, 0.62, 1.24, 2.2]),
    'B': ([65, 68, 67, 72], [0.0, 0.7, 1.35, 2.3]),
    'C': ([68, 75, 72, 77], [0.0, 0.85, 1.7, 2.6]),
}


def felt(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    w = sum(a * np.sin(2 * np.pi * k * f * t * (1 + 0.0004 * k * k)) * np.exp(-t * (0.9 + 0.8 * k))
            for k, a in [(1, 1.0), (2, 0.45), (3, 0.22), (4, 0.1), (5, 0.05)])
    hammer = np.random.default_rng(int(f)).standard_normal(n) * np.exp(-t / 0.012) * 0.08
    x = (w + lowpass(hammer, 1800)) * np.minimum(1, t / 0.004)
    return lowpass(x, 2600) * 0.9


def bowed(f, dur):
    n = int(dur * SR); t = np.arange(n) / SR
    vib = 1 + 0.003 * np.sin(2 * np.pi * 5.2 * t) * np.minimum(1, t / 0.8)
    ph = 2 * np.pi * np.cumsum(f * vib) / SR
    w = np.sin(ph) + 0.25 * np.sin(2 * ph) + 0.08 * np.sin(3 * ph)
    e = np.minimum(1, t / 0.28) * np.exp(-np.maximum(0, t - 0.6) / 1.4)
    return w * e * 0.8


def figure(kind, tail=4.5):
    notes, times = FIGS[kind]
    total = times[-1] + tail
    L = np.zeros(int(total * SR)); R = np.zeros_like(L)
    for i, (m, at) in enumerate(zip(notes, times)):
        f = float(hz(m)); d = total - at
        x = pluck(f, d, decay=1.3) if kind == 'A' else felt(f, d) if kind == 'B' else bowed(f, min(d, 3.2))
        pan = 0.42 + 0.16 * (i / 3)
        k = int(at * SR); x = x[: len(L) - k]
        L[k:k + len(x)] += x * (1 - pan) * 1.4; R[k:k + len(x)] += x * pan * 1.4
    wl, wr = reverb(L, R, rt60=3.8 if kind != 'B' else 2.6, seed=11)
    wet = 0.38 if kind != 'B' else 0.28
    out = np.stack([L * (1 - wet) + wl * wet * 2.2, R * (1 - wet) + wr * wet * 2.2], 1)
    fade = int(0.8 * SR); out[-fade:] *= np.linspace(1, 0, fade)[:, None]
    return out / (np.abs(out).max() + 1e-9) * 10 ** (-6 / 20)


if __name__ == '__main__':
    a = sys.argv
    tail = float(a[a.index('--tail') + 1]) if '--tail' in a else 4.5
    sf.write(a[2], figure(a[1], tail), SR)
    print(a[2])
