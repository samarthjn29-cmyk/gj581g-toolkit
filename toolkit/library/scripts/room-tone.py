#!/usr/bin/env python3
"""Room tone per place (WCL-FILM v4 upgrade 7; Sam, 8 Dec 2026 16:41: "Apply them"). Our own synthesis, so no licence:
a quiet bed of the place that sits under the voice (about -38 dB under it; mixed by mix-act-bed / act-audio as a cue).
Foley only, never the voice, never the music. One place per shot; the place changes only on a cut.

  python3 scripts/room-tone.py PLACE SECONDS OUT.wav [--seed 1]
Places:
  candle   night room: a candle's small crackles and the flame's soft breath, a still room under it (night surgery,
           Dalton's room by candle)
  clock    Dalton's room by day: a slow wall clock (about 1 tick/s) over a still room
  street   Kendal street 1790s: distant hooves on stone in bursts, an iron-tyred cart's rumble passing, a faint wind
  hall     a society room settling: a low murmur of many voices far off (formant-filtered noise syllables, no words),
           a chair or a cough now and then
Output: 48 kHz stereo WAV at -30 dBFS RMS (the mix sets the final level). Loops cleanly (1 s crossfade of tail into head).
Not for the present-day lines (they stay dry)."""
import argparse
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000


def band(x, lo, hi, order=2):
    return sosfilt(butter(order, [lo, hi], "bandpass", fs=SR, output="sos"), x)


def lp(x, hz, order=2):
    return sosfilt(butter(order, hz, "lowpass", fs=SR, output="sos"), x)


def room(n, rng, level=0.02):
    """a still room: brown-ish noise, low and dull"""
    b = np.cumsum(rng.normal(0, 1, n)); b -= lp(b, 8)            # brown, de-drifted
    return lp(b / (np.abs(b).max() + 1e-9), 900) * level


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / max(a, 1e-4)) * np.exp(-t / max(d, 1e-4))


def place_events(out, n, rate, make, rng, jitter=0.6):
    t = rng.uniform(0, 1 / rate)
    while t < n / SR:
        ev = make(rng); i = int(t * SR); j = min(n, i + len(ev))
        out[i:j] += ev[: j - i]
        t += (1 / rate) * rng.uniform(1 - jitter, 1 + jitter)


def candle(n, rng):
    x = room(n, rng, 0.015)
    breath = band(rng.normal(0, 1, n), 120, 600) * (0.5 + 0.5 * lp(rng.normal(0, 1, n), 0.7) * 8).clip(0, 1) * 0.035
    x += breath
    def crackle(r):
        m = int(SR * r.uniform(0.004, 0.02)); c = r.normal(0, 1, m) * env(m, 0.0003, r.uniform(0.001, 0.006))
        return band(c, 700, 4500) * r.uniform(0.03, 0.12)
    place_events(x, n, 1.4, crackle, rng, 0.9)
    return x


def clock(n, rng):
    x = room(n, rng, 0.015)
    def tick(r):
        m = int(SR * 0.05); k = np.sin(2 * np.pi * r.uniform(1800, 2300) * np.arange(m) / SR) * env(m, 0.0005, 0.008)
        k += band(r.normal(0, 1, m), 2000, 6000) * env(m, 0.0002, 0.003) * 0.6
        return k * 0.09
    t = 0.3
    while t < n / SR - 0.1:
        ev = tick(rng) * (1.0 if int(t) % 2 == 0 else 0.8); i = int(t * SR); x[i:i + len(ev)] += ev[: n - i]
        t += 1.0
    return x


def street(n, rng):
    wind = band(rng.normal(0, 1, n), 150, 1200) * (0.4 + 0.6 * np.abs(lp(rng.normal(0, 1, n), 0.3)) * 10).clip(0, 1) * 0.02
    x = room(n, rng, 0.01) + wind
    def hoof(r):
        m = int(SR * 0.12); h = band(r.normal(0, 1, m), 250, 2500) * env(m, 0.001, 0.02)
        h += np.sin(2 * np.pi * r.uniform(300, 420) * np.arange(m) / SR) * env(m, 0.001, 0.03) * 0.5
        return h * r.uniform(0.08, 0.16)
    t = rng.uniform(1, 3)                                   # a horse passes: walk rhythm (4 beats), fading in and out
    while t < n / SR - 6:
        dur = rng.uniform(5, 9); k = 0
        while k * 0.32 < dur:
            u = k * 0.32 / dur; amp = np.sin(np.pi * u)
            ev = hoof(rng) * amp; i = int((t + k * 0.32 + rng.normal(0, 0.015)) * SR); j = min(n, i + len(ev))
            if 0 <= i < n: x[i:j] += ev[: j - i]
            k += 1
        cart = lp(rng.normal(0, 1, int(dur * SR)), 180) * np.sin(np.linspace(0, np.pi, int(dur * SR))) * 0.12
        i = int(t * SR); j = min(n, i + len(cart)); x[i:j] += cart[: j - i]
        t += dur + rng.uniform(4, 9)
    return x


def hall(n, rng):
    x = room(n, rng, 0.02)
    forms = [(500, 1500), (700, 1100), (300, 2300), (400, 2000), (600, 1700)]
    def syll(r):
        m = int(SR * r.uniform(0.09, 0.22)); f1, f2 = forms[r.integers(len(forms))]
        src = r.normal(0, 1, m)
        s = band(src, f1 * 0.8, f1 * 1.2) + 0.6 * band(src, f2 * 0.85, f2 * 1.15)
        return s * np.sin(np.linspace(0, np.pi, m)) ** 2 * r.uniform(0.02, 0.06)
    for voice in range(14):                                 # 14 far-off talkers, each in phrases with pauses
        v = np.zeros(n); t = rng.uniform(0, 3)
        while t < n / SR - 1:
            for _ in range(rng.integers(4, 12)):
                ev = syll(rng); i = int(t * SR); j = min(n, i + len(ev)); v[i:j] += ev[: j - i]; t += rng.uniform(0.12, 0.25)
            t += rng.uniform(0.8, 3.0)
        x += lp(v, 2600)
    def chair(r):
        m = int(SR * r.uniform(0.15, 0.4)); return band(r.normal(0, 1, m), 200, 1800) * env(m, 0.01, 0.08) * 0.12
    place_events(x, n, 0.12, chair, rng, 0.8)
    return x


PLACES = {"candle": candle, "clock": clock, "street": street, "hall": hall}

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("place", choices=PLACES); ap.add_argument("seconds", type=float)
    ap.add_argument("out"); ap.add_argument("--seed", type=int, default=1); a = ap.parse_args()
    rng = np.random.default_rng(a.seed); n = int((a.seconds + 1) * SR)
    L = PLACES[a.place](n, rng); R = PLACES[a.place](n, np.random.default_rng(a.seed + 99))
    st = np.stack([L * 0.8 + R * 0.2, R * 0.8 + L * 0.2], 1)
    st = st - st.mean(0)
    f = SR                                                   # loop: crossfade the extra second into the head
    fade = np.linspace(0, 1, f)[:, None]
    st[:f] = st[:f] * fade + st[-f:] * (1 - fade); st = st[:-f]
    rms = np.sqrt((st ** 2).mean()); st = st * (10 ** (-30 / 20) / max(rms, 1e-9))
    st = np.clip(st, -0.98, 0.98)
    wavfile.write(a.out, SR, (st * 32767).astype(np.int16))
    print(a.out, f"{len(st) / SR:.1f}s")
