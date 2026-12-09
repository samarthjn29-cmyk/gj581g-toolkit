"""WCL-FILM chapters 2-3 (9 Dec 2026): the music cue timeline, the same machine as doc_cues.py (a cue per section,
entering on its turn line; music alone under each chapter card, lifted 3 dB). Sam's E02 Suno beds stand in until the
film's own cues exist (claude/WCL_FILM_SUNO_CUES_OPENING.md lists only the opening's).
Run: python3 doc_cues23.py MUSIC_DIR OUT.wav END_SECONDS"""
import sys, os, glob, subprocess
import numpy as np
from scipy.io import wavfile

MDIR, OUT, END = sys.argv[1], sys.argv[2], float(sys.argv[3])
SR = 48000
# (cue, start s, name) -- the start is the turn line minus ~0.4 s
CUES = [("I", 0.0, "newton"), ("J", 117.3, "things choose"), ("K", 162.3, "open one up"), ("L", 261.0, "it doesn't"),
        ("M", 309.3, "funeral"), ("N", 348.8, "three down")]
CARDS = [(0.0, 5.0, 3.0), (168.67, 174.4, 3.0)]               # the chapter cards: music alone, lifted 3 dB
XF = 1.2                                                   # crossfade between cues
# Sam's own Suno beds made for WCL-E02 (one family: same pads and piano, mostly rooted on G), one per section by mood:
STAND = {"I": ("MUS-025_E02_act6_bed.flac", 0.0),    # Glassy Reverie: Newton's prisms
         "J": ("MUS-020_E02_act1_bed.flac", 0.0),    # Quiet Wonder: the leaf, the geranium, the candle
         "K": ("MUS-021_E02_act2_bed.flac", 0.0),    # Uneasy Silence: someone has to open one up; Manchester 1844
         "L": ("MUS-023_E02_act4_bed.flac", 0.0),    # Rising Warm Pads: it doesn't; as great as ever
         "M": ("MUS-026_E02_act7_bed.flac", 0.0),    # Soft Analog Pads: the funeral, the eyes kept
         "N": ("MUS-022_E02_act3_bed.flac", 40.0)}   # Curious Circuitry: three down, two to go


def load(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).reshape(-1, 2).copy()


def take(a, start, n):
    """n samples from a starting at start, looped with a short crossfade if the file runs out"""
    out = np.zeros((n, 2), np.float32); i = 0; pos = int(start * SR) % len(a); xf = int(0.8 * SR)
    while i < n:
        seg = a[pos:pos + n - i]; out[i:i + len(seg)] += seg; i += len(seg); pos = 0
        if i < n and i > xf: out[i - xf:i] *= np.linspace(1, 0, xf)[:, None]; i -= xf
    return out


N = int((END + 1) * SR); mix = np.zeros((N, 2), np.float32)
segs = []                                                  # [file, start, cues]: consecutive cues on one stand-in are one stream
for c, t0, name in CUES:
    mine = sorted(glob.glob(os.path.join(MDIR, f"CUE-{c}_*.wav")))
    f = mine[0] if mine else os.path.join(MDIR, STAND[c][0]); off = 0.0 if mine else STAND[c][1]
    segs.append([f, t0, [c], bool(mine), off])
for k, (f, t0, cs, suno, off) in enumerate(segs):
    last = k + 1 == len(segs); t1 = END + 1 if last else segs[k + 1][1] + XF
    n = min(int((t1 - t0) * SR), N - int(t0 * SR)); seg = take(load(f), off, n); x = int(XF * SR)
    if k: seg[:x] *= np.linspace(0, 1, x)[:, None]
    if not last: seg[-x:] *= np.linspace(1, 0, x)[:, None]
    i0 = int(t0 * SR); mix[i0:i0 + n] += seg
    print("segment", "".join(cs), os.path.basename(f), round(t0, 2), "->", round(t1, 2), "new cue" if suno else "E02 Suno bed", "from", off)
for a0, a1, db in CARDS:
    i0, i1 = int(a0 * SR), int(a1 * SR); g = 10 ** (db / 20); mix[i0:i1] *= g
    if i0 >= SR // 2: mix[i0 - SR // 2:i0] *= np.linspace(1, g, SR // 2)[:, None]
    mix[i1:i1 + SR // 2] *= np.linspace(g, 1, SR // 2)[:, None]
wavfile.write(OUT, SR, mix)
