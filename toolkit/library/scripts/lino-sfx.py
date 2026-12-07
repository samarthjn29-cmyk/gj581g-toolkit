#!/usr/bin/env python3
"""The linocut sound kit (SFX-030 LinoPress; Sam, 7 Dec 2026: "start building the necessary resources to push it for
future videos"; style sheet LINOCUT_STYLE.md section 5). Own synthesis, deterministic (fixed seed), one sound family
for the one look, so the channel is heard as well as seen:
  gouge_cut v1-v3    a V-gouge pushed through lino: a grainy scrape that rises, chatters, and ends on the chip popping
                     off (0.28-0.45 s). On a carved mark (ring, underline) drawing on.
  ink_roller v1-v2   a brayer rolled over a tacky slab: low rumble with dense sticky crackle, swelling (0.9-1.2 s).
                     On a print appearing (evidence printed in ink, a plate inked up).
  paper_lift v1-v2   a print peeled off the block: papery crinkle rising (0.35-0.5 s). On a print leaving.
  paper_set v1-v2    a sheet set down on the bench: soft low whump with a short paper slap (0.25-0.3 s). On a print landing.
  press_thump v1     the press coming down: wooden thump with knock resonances and a short creak (0.8 s). On an act turn
                     or the carve sweep's end; at most one per act.
Usage: lino-sfx.py OUTDIR   then level each with sfx-prep.py one (as every kit file: -20 LUFS, -1 dBTP).
Use (SOUND.md): small sounds under about 1 in 3 cuts; never two kit sounds within 0.4 s; never over a spoken stress word."""
import os, sys
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

SR = 48000
rng = np.random.default_rng(1207)
t_ = lambda d: np.arange(int(d * SR)) / SR
bp = lambda x, lo, hi, o=2: sosfilt(butter(o, [lo / (SR / 2), hi / (SR / 2)], "band", output="sos"), x)
lp = lambda x, f, o=2: sosfilt(butter(o, f / (SR / 2), "low", output="sos"), x)
hp = lambda x, f, o=2: sosfilt(butter(o, f / (SR / 2), "high", output="sos"), x)


def norm(x, db=-3):
    return x / (np.abs(x).max() + 1e-9) * 10 ** (db / 20)


def env(n, a, r, shape=1.0):
    """attack fraction a, release fraction r of n samples"""
    e = np.ones(n); na, nr = max(1, int(a * n)), max(1, int(r * n))
    e[:na] = np.linspace(0, 1, na) ** shape; e[-nr:] = np.linspace(1, 0, nr) ** 1.5
    return e


def gouge_cut(d, lo, hi):
    n = int(d * SR); t = t_(d)
    x = bp(rng.normal(0, 1, n), lo, hi)
    chatter = 0.55 + 0.45 * np.abs(np.sin(2 * np.pi * np.cumsum(rng.uniform(28, 62, n)) / SR))   # the blade skipping
    grain = 1 + 0.6 * lp(rng.normal(0, 1, n), 180) / 0.05
    x = x * chatter * np.clip(grain, 0.2, 2.2) * env(n, 0.55, 0.12, 0.7) * (0.6 + 0.8 * t / d)
    chip = np.zeros(n); k = int(n * 0.9)                                                             # the chip pops off
    m = int(0.025 * SR); chip[k:k + m] = bp(rng.normal(0, 1, m), 1800, 5200) * np.exp(-np.arange(m) / (0.004 * SR)) * 2.4
    return norm(x + chip[:n])


def ink_roller(d):
    n = int(d * SR); t = t_(d)
    rumble = lp(rng.normal(0, 1, n), 160) * 6
    tack = np.zeros(n)
    for i in rng.choice(n - 400, int(d * 900), replace=False):                                     # sticky crackle
        L = rng.integers(40, 160); tack[i:i + L] += rng.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 4)) * rng.uniform(0.2, 1)
    tack = bp(tack, 1200, 5000)
    swell = 0.5 + 0.5 * np.sin(np.pi * t / d) * (1 + 0.15 * np.sin(2 * np.pi * 3.1 * t))            # the roll back and forth
    return norm((rumble * 1.1 + tack) * swell * env(n, 0.08, 0.2))


def paper_lift(d):
    n = int(d * SR); t = t_(d)
    crinkle = np.zeros(n)
    for i in rng.choice(n - 600, int(d * 260), replace=False):
        L = rng.integers(60, 500); crinkle[i:i + L] += rng.normal(0, 1, L) * np.exp(-np.arange(L) / (L / 3))
    lo = 900 + 2200 * t / d                                                                          # the peel rises
    out = np.zeros(n)
    for j in range(4):
        s, e = j * n // 4, (j + 1) * n // 4
        out[s:e] = bp(crinkle, lo[s], lo[s] * 3.2)[s:e]
    return norm(out * env(n, 0.35, 0.3) + hp(rng.normal(0, 0.05, n), 3000) * env(n, 0.5, 0.4))


def paper_set(d):
    n = int(d * SR); t = t_(d)
    whump = np.sin(2 * np.pi * (140 - 60 * t / d) * t) * np.exp(-t / 0.045)
    slap = bp(rng.normal(0, 1, n), 500, 2200) * np.exp(-t / 0.02) * 0.35
    return norm(lp(whump * 1.4 + slap, 3000))


def press_thump(d):
    n = int(d * SR); t = t_(d)
    body = np.sin(2 * np.pi * (78 - 18 * t) * t) * np.exp(-t / 0.16)
    knock = sum(a * np.sin(2 * np.pi * f * t) * np.exp(-t / dec) for f, a, dec in ((182, 0.6, 0.09), (423, 0.35, 0.05), (761, 0.2, 0.03)))
    hit = bp(rng.normal(0, 1, n), 300, 2500) * np.exp(-t / 0.012) * 0.5
    creak = np.zeros(n); k = int(0.18 * SR); m = int(0.22 * SR)
    f = 95 + 25 * np.sin(np.linspace(0, 3, m)); ph = 2 * np.pi * np.cumsum(f) / SR
    creak[k:k + m] = np.sign(np.sin(ph)) * bp(rng.normal(0, 1, m), 600, 2000) * np.hanning(m) * 0.08
    return norm(body + knock + hit + creak)


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    w = lambda name, x: wavfile.write(os.path.join(out, name + ".wav"), SR, (np.clip(x, -1, 1) * 32767).astype(np.int16))
    for i, (d, lo, hi) in enumerate(((0.32, 1500, 6000), (0.42, 1200, 5000), (0.28, 2000, 7500)), 1):
        w(f"gouge_cut_v{i}", gouge_cut(d, lo, hi))
    for i, d in enumerate((1.0, 1.2), 1):
        w(f"ink_roller_v{i}", ink_roller(d))
    for i, d in enumerate((0.4, 0.48), 1):
        w(f"paper_lift_v{i}", paper_lift(d))
    for i, d in enumerate((0.28, 0.3), 1):
        w(f"paper_set_v{i}", paper_set(d))
    w("press_thump_v1", press_thump(0.8))
    print("ok", out)


if __name__ == "__main__":
    main()
