"""WCL-FILM v7: the music cue timeline for the first 5 minutes (Sam, 9 Dec 2026: "Do 4,5,6,8 and 9 too").
One cue per section, entering on its turn line (channels: a cue per section, entering on the turn sentence; music alone
under the chapter card). Sam's Suno cues (CUE-A..H, see project doc claude/WCL_FILM_SUNO_CUES_OPENING.md) are used when
their files exist in MUSIC_DIR; until then stand-ins hold each place: MUS-019 (theme) for A-B, MUS-020 (bed) for C-H,
played as one continuous bed so no stand-in change is heard.
Run: python3 doc_cues.py MUSIC_DIR OUT.wav END_SECONDS"""
import sys, os, glob, subprocess
import numpy as np
from scipy.io import wavfile

MDIR, OUT, END = sys.argv[1], sys.argv[2], float(sys.argv[3])
SR = 48000
# (cue, start s, name) -- the start is the turn line minus ~0.4 s
CUES = [("A", 0.0, "mystery"), ("B", 49.4, "suspects"), ("C", 74.0, "kendal"), ("D", 110.6, "candle"),
        ("E", 147.4, "stockings"), ("F", 186.8, "experts"), ("G", 246.2, "explanation"), ("H", 287.6, "question")]
CARD = (69.3, 74.4, 3.0)                                   # the chapter card: music alone, lifted 3 dB
XF = 1.2                                                   # crossfade between cues
# Sam's own Suno beds made for WCL-E02 (one family: same pads and piano, mostly rooted on G), one per section by mood:
STAND = {"A": ("MUS-021_E02_act2_bed.flac", 0.0),    # Uneasy Silence: the mystery
         "B": ("MUS-022_E02_act3_bed.flac", 0.0),    # Curious Circuitry: the suspects, into the chapter card
         "C": ("MUS-024_E02_act5_bed.flac", 0.0),    # Warm Felt Light: Kendal
         "D": ("MUS-020_E02_act1_bed.flac", 0.0),    # Quiet Wonder: the candle
         "E": ("MUS-026_E02_act7_bed.flac", 0.0),    # Soft Analog Pads: the stockings
         "F": ("MUS-022_E02_act3_bed.flac", 80.0),   # Curious Circuitry, later: the experts, his careful work
         "G": ("MUS-025_E02_act6_bed.flac", 0.0),    # Glassy Reverie: the explanation, blue glass
         "H": ("MUS-023_E02_act4_bed.flac", 0.0)}    # Rising Warm Pads: the question, to Newton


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
a0, a1, db = CARD; i0, i1 = int(a0 * SR), int(a1 * SR); g = 10 ** (db / 20)
mix[i0:i1] *= g; mix[i0 - SR // 2:i0] *= np.linspace(1, g, SR // 2)[:, None]
wavfile.write(OUT, SR, mix)
