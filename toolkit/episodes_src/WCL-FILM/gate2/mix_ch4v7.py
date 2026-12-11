"""WCL-FILM chapter 4 mix v7 (11 Dec 2026): Sam's narration, Sam's Suno beds (MUS-020/021/026), real foley (SFX-028 Pixabay kit),
SFX-014 room tone under the WHOLE chapter (v6 review: five digital-silence holes), SFX-031 train (Pixabay, mohamed_hassan 589541)
into the crash and SFX-025 sub impact on "collide"; small built tones kept (lamp hum, disc whirr). -16 LUFS.
Run: python3 mix_ch4v7.py NARR.wav OUTDIR KITDIR MUSICDIR"""
import numpy as np, subprocess, json, sys
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR = 48000
NARR = sys.argv[1]; OUT = sys.argv[2]; KIT = sys.argv[3].rstrip("/") + "/"; MUS = sys.argv[4].rstrip("/") + "/"
END = 119.7333
N = int((END + 0.3) * SR)
rng = np.random.default_rng(4)


def load(p):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "2", "-ar", str(SR), "/tmp/_n.wav"], check=True)
    sr, a = wavfile.read("/tmp/_n.wav"); a = a.astype(np.float32) / 32768
    return a


def lp(x, f): return sosfilt(butter(2, f, "low", fs=SR, output="sos"), x)
def hp(x, f): return sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def tt(d): return np.arange(int(d * SR)) / SR
def env(n, fi, fo):
    e = np.ones(n); i, o = min(int(fi * SR), n // 2), min(int(fo * SR), n // 2)
    if i: e[:i] = np.linspace(0, 1, i) ** 1.5
    if o: e[n - o:] = np.linspace(1, 0, o) ** 1.5
    return e


def put(buf, a, t, g=1.0):
    i = int(t * SR); m = min(len(a), len(buf) - i)
    if m > 0:
        if a.ndim == 1: a = np.stack([a, a], 1)
        buf[i:i + m] += a[:m] * g


# ---- the voice: narration starts when the 5 s card ends
v = load(NARR)
voice = np.zeros((N, 2), np.float32); put(voice, v, 5.0)
act = np.abs(voice).mean(1); ref = np.sqrt(np.mean(voice[act > 0.01] ** 2))
voice *= 0.1 / ref                                                     # speech about -20 dBFS rms

fx = np.zeros((N, 2), np.float32)


def hum(d, f=110.0, amp=0.02, fi=0.6, fo=0.3):
    t = tt(d); s = np.sin(2 * np.pi * f * t) + 0.35 * np.sin(2 * np.pi * 2 * f * t + 1) + 0.12 * np.sin(2 * np.pi * 3 * f * t)
    s *= 1 + 0.06 * np.sin(2 * np.pi * 0.7 * t)
    return (s * amp * env(len(t), fi, fo)).astype(np.float32)


def drone(d, f=98.0, amp=0.02, fi=2.0, fo=2.0):
    t = tt(d); s = np.zeros(len(t))
    for k, dt in ((1, 0.0), (1.5, 0.3), (2, -0.25)):
        s += np.sin(2 * np.pi * (f * k + dt) * t) * (0.6 if k == 1 else 0.4)
    s *= 1 + 0.15 * np.sin(2 * np.pi * 0.11 * t)
    return (s * amp * env(len(t), fi, fo)).astype(np.float32)


def noise(d, a, b, amp, fi=0.5, fo=0.5):
    n = rng.normal(0, 1, int(d * SR)); n = bp(n, a, b); n /= np.abs(n).max() + 1e-9
    return (n * amp * env(len(n), fi, fo)).astype(np.float32)


def chuff(d, rate, amp, fi=0.5, fo=0.8):
    n = noise(d, 150, 2500, 1.0, 0, 0); t = tt(d)
    e = (0.35 + 0.65 * np.clip(np.sin(2 * np.pi * rate * t), 0, 1) ** 2)
    return (n * e * amp * env(len(n), fi, fo)).astype(np.float32)


def rumble(d, amp, fi=0.5, fo=0.4):
    n = lp(rng.normal(0, 1, int(d * SR)), 120); n /= np.abs(n).max() + 1e-9
    return (n * amp * env(len(n), fi, fo)).astype(np.float32)


def hit(amp=0.3):
    t = tt(1.8); f = 38 + 70 * np.exp(-t * 9); ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) * np.exp(-t * 3.2) + 0.25 * lp(rng.normal(0, 1, len(t)), 900) * np.exp(-t * 14)
    return (s * amp).astype(np.float32)


def tick(amp=0.05):
    t = tt(0.12); return (np.sin(2 * np.pi * 2300 * t) * np.exp(-t * 70) * amp).astype(np.float32)


def creak(d=1.1, amp=0.035):
    t = tt(d); f = 62 + 22 * np.sin(np.pi * t / d) ** 2 + 2 * np.sin(2 * np.pi * 7 * t)
    ph = 2 * np.pi * np.cumsum(f) / SR; s = ((ph / (2 * np.pi)) % 1) * 2 - 1
    s = bp(s, 380, 950) * (1 + 0.4 * np.sin(2 * np.pi * 9 * t))
    s /= np.abs(s).max() + 1e-9
    return (s * amp * env(len(t), 0.25, 0.4)).astype(np.float32)


def whirr(d, amp=0.03):
    t = tt(d); u = t / d
    spd = np.where(u < 0.6, (u / 0.6) ** 1.4, np.clip(1 - (u - 0.6) / 0.4, 0, 1) ** 2)
    f = 120 + 520 * spd; ph = 2 * np.pi * np.cumsum(f) / SR
    s = np.sin(ph) + 0.4 * np.sin(2 * ph) + 0.25 * bp(rng.normal(0, 1, len(t)), 800, 3000)
    return (s * spd * amp * env(len(t), 0.4, 0.2)).astype(np.float32)


def pad(d, root, amp, fi=2.0, fo=2.0, bell=False):
    """a soft chord: root, minor third, fifth, octave; slow attack"""
    t = tt(d); s = np.zeros(len(t))
    for r, g in ((1.0, 0.8), (1.189, 0.55), (1.498, 0.6), (2.0, 0.4)):
        for dt in (-0.35, 0.35):
            s += np.sin(2 * np.pi * (root * r + dt) * t + rng.uniform(0, 6)) * g * 0.5
    s *= 1 + 0.08 * np.sin(2 * np.pi * 0.2 * t)
    return (s * amp * env(len(t), fi, fo)).astype(np.float32)


def bellnote(f, amp):
    t = tt(2.6); s = (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 2.76 * f * t)) * np.exp(-t * 1.8)
    return (s * amp * env(len(t), 0.005, 0.3)).astype(np.float32)


def musicline(t0, t1, amp, rootseq=(146.83, 116.54, 174.61, 130.81), seg=6.0, fi=2.5, fo=2.5, bells=None):
    """chords change every seg seconds, overlapped; the whole line fades in and out"""
    d = t1 - t0; out = np.zeros((int(d * SR), 2), np.float32); k = 0; tc = 0.0
    while tc < d:
        r = rootseq[k % len(rootseq)]; L = min(seg + 1.5, d - tc)
        c = pad(L, r, 1.0, 1.5, 1.5); i = int(tc * SR); m = min(len(c), len(out) - i)
        out[i:i + m] += np.stack([c[:m], c[:m]], 1); tc += seg; k += 1
    e = env(len(out), fi, fo)[:, None]
    out *= e * amp / (np.abs(out).max() + 1e-9)
    if bells:
        for tb, f, g in bells:
            if tb < d: put(out, bellnote(f, g), tb)
    put(fx, out, t0)




def real(fn, t, g_db, mx=None, tail=0.15, bus=None):
    a = load(KIT + fn)
    if mx: a = a[:int(mx * SR)]
    k = int(tail * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]
    put(fx if bus is None else bus, a, t, 10 ** (g_db / 20))
P = "x_SFX-028_PixabayFoleyKit/pixabay/"
# ---- paper and pencil, on the actions they name
real(P + "paper_sheet_v1.wav", 11.6, -17, 1.0)            # the half-title arrives
real(P + "page_turn_book_v1.wav", 15.35, -15, 1.4)        # to the subtitle page
for t_, v in ((9.7, 1), (19.3, 2), (68.4, 3), (95.6, 1), (99.9, 2)):
    real(P + f"pen_stroke_v{v}.wav", t_, -19, 1.2)        # the cobalt pencil lines
real(P + "paper_handle_v1.wav", 26.9, -15, 1.2)           # Maxwell's letter and photo
real(P + "paper_sheet_v1.wav", 29.9, -17, 1.0)
real(P + "paper_sheet_v2.wav", 33.1, -16, 1.2)            # his plate
real(P + "paper_handle_v2.wav", 39.0, -16, 1.0)           # Tait's etching
real(P + "paper_sheet_v2.wav", 62.4, -18, 1.0)            # the wreck print lands
real(P + "page_turn_book_v2.wav", 67.6, -15, 1.4)         # Holmgren's book
real(P + "paper_sheet_v1.wav", 75.85, -15, 1.2)           # his test colours
# ---- built tones (kept from v6, retimed to v7)
put(fx, hum(4.2, 110, 0.02, 0.8, 0.12), 21.9)              # the night lamps; cut as the wipe crosses
put(fx, whirr(3.4, 0.035), 35.6)                           # the disc spins up and settles
put(fx, hum(4.1, 98, 0.016, 0.3, 1.0), 90.25)              # the 1870s lamp after the match cut
put(fx, tick(0.04), 104.0)
# ---- the train: under the Turner (low) and into the crash, cut dead on "collide"; the impact; then only the room
tr = load(KIT + "SFX-031_train.mp3")
seg = tr[int(9.0 * SR):int(13.2 * SR)].copy(); seg *= env(len(seg), 1.0, 1.2)[:, None]; put(fx, seg, 5.0, 10 ** (-24 / 20))
TC = 60.94
a = tr[int(1.5 * SR):int((1.5 + TC - 58.3) * SR)].copy(); a *= env(len(a), 0.6, 0.0)[:, None]; a[-int(0.01 * SR):] *= np.linspace(1, 0, int(0.01 * SR))[:, None]
put(fx, a, 58.3, 10 ** (-20 / 20))                              # v7 review: rumble ~8 dB under the voice
real("x_SFX-025_SubImpact/sub_impact_v1.wav", TC, -16, 3.0, tail=0.6)   # v7 review: -10 dB so "head on" stays clear
put(fx, hit(0.18), TC, 10 ** (-10 / 20))

# ---- Sam's Suno beds, about 21 dB under the voice
def bedload(fn):
    subprocess.run(["ffmpeg","-loglevel","error","-y","-i",MUS+fn,"-ac","2","-ar",str(SR),"/tmp/_b.wav"],check=True)
    sr,a=wavfile.read("/tmp/_b.wav"); a=a.astype(np.float32)/32768
    return a/(np.sqrt((a**2).mean())+1e-9)*0.0089
def bedput(a, t0, t1, keys):
    n=int((t1-t0)*SR); x=np.concatenate([a]*(n//len(a)+1))[:n].copy()
    kt=[k[0] for k in keys]; kd=[k[1] for k in keys]
    tt_=t0+np.arange(n)/SR; g=10**(np.interp(tt_,kt,kd)/20)
    x*=g[:,None].astype(np.float32); put(fx,x,t0)
bedput(bedload("MUS-020_E02_act1_bed.flac")[int(2.5 * SR):],0.0,54.7,[(0,-60),(0.3,11),(4.5,11),(7.5,0),(42.8,0),(45,-13),(51.5,-13),(52.8,-6),(54.4,-40),(54.7,-60)])
bedput(bedload("MUS-021_E02_act2_bed.flac"),55.1,101.6,[(55.1,-60),(57.0,-2),(58.3,-8),(60.9,-60),(62.4,-60),(64.5,0),(83.5,0),(86,-3),(94.0,-1),(96.5,3),(100.4,3),(101.3,-40),(101.6,-60)])
bedput(bedload("MUS-026_E02_act7_bed.flac"),103.2,END+0.3,[(103.2,-60),(105.3,-1),(110.0,-1),(111.2,3),(113.7,3),(115.5,17),(END-4.5,17),(END+0.2,-50)])

# ---- the room: one continuous real room tone under everything (never digital silence), a touch up in the held quiet beats
rt = load(KIT + "SFX-014_room_tone.wav")[int(1.0 * SR):int(18.0 * SR)]       # skip the file's own fade-in/out
rt = rt / (np.sqrt((rt ** 2).mean()) + 1e-9)                                     # unit rms, so the dB below are dBFS
xf = int(1.0 * SR); w = np.linspace(0, 1, xf)[:, None]; rtl = rt.copy()
while len(rtl) < N:                                                              # equal-gain crossfaded loop, no seams
    rtl = np.concatenate([rtl[:-xf], rtl[-xf:] * (1 - w) + rt[:xf] * w, rt[xf:]])
rtl = rtl[:N].astype(np.float32)
g_rt = np.full(N, -52.0); tt_all = np.arange(N) / SR
for a_, b_, lv in ((54.5, 55.3, -46), (61.2, 62.4, -44), (101.3, 103.4, -46)):
    m = (tt_all >= a_) & (tt_all < b_); g_rt[m] = lv
from scipy.ndimage import uniform_filter1d
g_rt = uniform_filter1d(g_rt, int(0.3 * SR))
rtl *= (10 ** (g_rt / 20))[:, None].astype(np.float32); rtl *= env(N, 0.8, 1.5)[:, None].astype(np.float32)
mix = (voice + fx + rtl)[:int(END * SR)]
mix = np.clip(mix, -1, 1)
raw = OUT + "/mix_raw.wav"; wavfile.write(raw, SR, (mix * 32767).astype(np.int16))
txt = subprocess.run(["ffmpeg", "-y", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(txt[txt.rfind("{"):])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ar", str(SR), OUT + "/mix.wav"], check=True)
print("measured", j["input_i"], j["input_tp"])
