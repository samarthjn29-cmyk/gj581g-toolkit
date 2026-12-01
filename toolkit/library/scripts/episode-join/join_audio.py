"""WCL-E01 joined audio v2: no bed drop-out at any act join (toolkit act-join-check: quietest 50 ms
within 1 s of a join must stay above -50 dBFS).

Each act's audio is already trimmed/padded to frames*1600 samples. At every join the outgoing act's
last bars (bare music: narration ends >= 0.98 s before each act end) are sent through a soft,
dark hall reverb whose tail carries across the cut under the next act's music-only opening.
The dry music still fades as in v1 (no click); nothing before the last ~1.3 s of an act or after
the first ~2 s of the next changes. Episode end keeps v1's 1.2 s fade.
"""
import numpy as np, soundfile as sf
from scipy.signal import fftconvolve, butter, sosfilt

SR = 48000
ms = lambda t: int(round(t * SR / 1000))
rng = np.random.default_rng(581)

FADES = {1: (0, 400), 2: (0, 300), 3: (30, 0), 4: (0, 0), 5: (0, 400), 6: (0, 400), 7: (0, 1200)}
SEND_S = 1.2        # outgoing music sent to the reverb (seconds before its last sound)
RT60 = 1.8          # tail length
TARGET_DB = -43.0   # wet level at the join (RMS over 50 ms), above the -50 hole line
MAX_DB = -36.0      # wet RMS cap in any 50 ms window
RAMP_MS = 250       # wet comes in only over the last 250 ms before the cut


def ir():
    n = int(RT60 * SR)
    t = np.arange(n) / SR
    env = np.exp(-6.91 * t / RT60)                       # -60 dB at RT60
    noise = rng.standard_normal((n, 2))
    sos = butter(2, 3500, "low", fs=SR, output="sos")      # dark hall
    h = sosfilt(sos, noise, axis=0) * env[:, None]
    h[: ms(15)] *= np.linspace(0, 1, ms(15))[:, None]     # soft onset
    return h / np.sqrt((h ** 2).sum(0))


def last_nonsilent(x, thr=1e-5):
    nz = np.nonzero(np.abs(x).max(1) > thr)[0]
    return nz[-1] + 1 if len(nz) else len(x)


rms_db = lambda s: 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-12)
H = ir()
raw = [sf.read(f"wav/a{i}.wav", dtype="float64")[0] for i in range(1, 8)]
parts = []
for i, x in enumerate(raw, 1):
    x = x.copy()
    fi, fo = FADES[i]
    if fi:
        n = ms(fi); x[:n] *= np.sin(np.linspace(0, np.pi / 2, n))[:, None]
    if fo:
        end = last_nonsilent(x); n = ms(fo)
        x[end - n:end] *= np.cos(np.linspace(0, np.pi / 2, n))[:, None]; x[end:] = 0.0
    parts.append(x)

y = np.concatenate(parts)
bounds = np.cumsum([len(p) for p in parts])[:-1]
report = []
for k, b in enumerate(bounds):
    src = raw[k]                                   # outgoing act, unfaded
    end = last_nonsilent(src)
    seg = src[end - int(SEND_S * SR):end].copy()
    seg[: ms(300)] *= np.sin(np.linspace(0, np.pi / 2, ms(300)))[:, None]   # send rises in, no onset
    wet = np.stack([fftconvolve(seg[:, c], H[:, c]) for c in range(2)], 1)
    start = (b - len(src)) + end - len(seg)        # episode sample where the send begins
    j = b - start                                  # join position inside wet
    envw = np.ones(len(wet)); r = ms(RAMP_MS)
    envw[: j - r] = 0.0
    envw[j - r:j] = np.sin(np.linspace(0, np.pi / 2, r)) ** 2
    wet *= envw[:, None]
    lvl = rms_db(wet[j:j + ms(50)])
    g = 10 ** ((TARGET_DB - lvl) / 20)
    wet *= g
    win = ms(50)
    top = max(rms_db(wet[q:q + win]) for q in range(j - r, len(wet) - win, win // 2))
    if top > MAX_DB:
        wet *= 10 ** ((MAX_DB - top) / 20)
    y[start:start + len(wet)] += wet[: len(y) - start]
    report.append((k + 1, round(lvl, 1), round(20 * np.log10(g), 1), round(rms_db(wet[j:j + ms(50)]), 1),
                   round(max(rms_db(wet[q:q + ms(50)]) for q in range(0, len(wet) - ms(50), ms(25))), 1)))

sf.write("episode_audio_v2.wav", y, SR, subtype="PCM_24")
np.save("bounds.npy", bounds)
for r in report:
    print(f"join {r[0]}->{r[0]+1}: wet at join {r[3]} dBFS (gain {r[2]} dB), loudest 50 ms of tail {r[4]} dBFS")
print("peak", round(20 * np.log10(np.abs(y).max()), 2), "dBFS; total", len(y) / SR, "s")
