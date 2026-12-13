"""WCL-FILM chapter 6 "The speck" mix (13 Dec 2026), modelled on mix_ch5.py.
Voice: Sam's two takes (06a_speck, 06b_fold) with timeline_ch6.json EDITS applied (long gaps -> 0.55 s, planned breaths),
joined with JOIN s, starting after the 5 s card. Beds (beat sheet v1): MUS-025 card-S09, MUS-021 S10-S15, MUS-023 S16-S21,
cut to room tone for "Not red. Green.", back soft from "The answer" to S32; MUS-024 S33-S49; MUS-020 S50-S53; MUS-021 low from S54;
SFX-022 projector under S55, music-only tail. Foley only where a real page or the pencil moves (bench sounds gone with the bench, v5).
SFX-014 room tone under everything. -16 LUFS, TP -1.8.
Run: python3 mix_ch6.py VOICE_A VOICE_B OUTDIR KITDIR MUSDIR META"""
import numpy as np, subprocess, json, sys, os
from scipy.io import wavfile
SR = 48000; CARD = 5.0
VA, VB, OUT, KIT, MUS, META = sys.argv[1:7]; KIT = KIT.rstrip("/") + "/"; MUS = MUS.rstrip("/") + "/"
HERE = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.path.join(HERE, "timeline_ch6.json")))
SH = {}
for s in json.load(open(META))["shots"]: SH.setdefault(s["id"], s["t0"])
def T0(i): return SH["D%02d" % i]
END = 307.93; N = int((END + 0.5) * SR)

def load(p):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "2", "-ar", str(SR), "/tmp/_m6.wav"], check=True)
    return wavfile.read("/tmp/_m6.wav")[1].astype(np.float32) / 32768
def env(n, fi, fo):
    e = np.ones(n, np.float32); i, o = min(int(fi * SR), n // 2), min(int(fo * SR), n // 2)
    if i: e[:i] = np.linspace(0, 1, i) ** 1.5
    if o: e[n - o:] = np.linspace(1, 0, o) ** 1.5
    return e
def put(buf, a, t, g=1.0):
    i = int(t * SR); m = min(len(a), len(buf) - i)
    if m > 0: buf[i:i + m] += a[:m] * g

# ---- voice with the timeline's edits (each gap a..b becomes n s; the room tone fills it)
def edited(path, es):
    a = load(path); out = []; pos = 0
    for s, e, n in es:
        i, j = int(s * SR), int(e * SR); f = int(0.01 * SR)
        seg = a[pos:i].copy(); seg[-f:] *= np.linspace(1, 0, f)[:, None]; out.append(seg)
        out.append(np.zeros((int(n * SR), 2), np.float32)); pos = j
        tail = a[pos:pos + f]; a[pos:pos + f] = tail * np.linspace(0, 1, len(tail))[:, None]
    out.append(a[pos:]); return np.concatenate(out)
va = edited(VA, TL["edits"]["06a_speck"]); vb = edited(VB, TL["edits"]["06b_fold"])
# trim each take's head silence to where its first word starts in the timeline (word 0 at 0.0)
def head(a):
    lv = np.abs(a).mean(1); k = np.argmax(lv > 0.01); return a[max(0, k - int(0.02 * SR)):]
va, vb = head(va), head(vb)
first_b = min(l[1] for l in TL["lines"] if l[0].startswith("f6b"))
voice = np.zeros((N, 2), np.float32); put(voice, va, CARD); put(voice, vb, CARD + first_b)
act = np.abs(voice).mean(1); ref = np.sqrt(np.mean(voice[act > 0.01] ** 2)); voice *= 0.1 / ref
print("take B at", round(CARD + first_b, 2), "A len", round(len(va) / SR, 2))

def W(word, after=0.0, end=False):
    for w, a, b in TL["words"]:
        if CARD + a >= after - 1e-3 and w.lower().strip(".,?!;:'\"").startswith(word): return CARD + (b if end else a)
    raise KeyError(word)

fx = np.zeros((N, 2), np.float32)
def real(fn, t, g_db, mx=None, tail=0.12):
    a = load(KIT + fn)
    if mx: a = a[:int(mx * SR)]
    k = min(len(a) // 2, int(tail * SR)); a[-k:] *= np.linspace(1, 0, k)[:, None]
    put(fx, a, t, 10 ** (g_db / 20))
P = "pixabay/"
pen = lambda t, v=1, g=-22: real(P + f"pen_stroke_v{v}.wav", t, g, 0.9)
# pencil on the real chromosome (S04)
pen(W("changes", T0(4)), 1); pen(W("red", T0(4)), 2, -23)
real(P + "page_turn_book_v1.wav", T0(9) - 0.1, -19, 1.2)                     # the long book appears
for k in range(8): real(P + f"paper_sheet_v{1 + k % 2}.wav", W("line", T0(9)) + 0.15 + 0.2 * k, -25, 0.5)   # copies dealt
real(P + "paper_handle_v1.wav", T0(10) + 0.05, -21, 0.8)                     # the checks sheet
pen(W("question", T0(10)), 3, -21)
real(P + "paper_rustle_v1.wav", T0(11) + 0.2, -24, 1.0)                      # Galton's print slides
pen(W("one", T0(12)), 1)
for i in (12, 13, 15):                                                        # each tick on the sheet
    segs = [s for s in json.load(open(META))["shots"] if s["id"] == "D%02d" % i]
    pen(segs[-1]["t0"] + 0.4, 2 if i != 13 else 3, -22)
pen(W("two", T0(13)), 3)
real(P + "paper_sheet_v1.wav", W("add", T0(14)) - 0.1, -22, 0.6); pen(W("vanish", T0(14)), 1)
real(P + "page_turn_book_v2.wav", T0(16) + 0.1, -16, 1.5)                    # the real leaf turns
for b in ("l", "then"): pen(W(b, T0(17)), 2, -24)
pen(W("rises", T0(18)), 3, -24)
for k in range(7): pen(W("ran", T0(20)) + 0.16 * k, 1 + k % 3, -26)        # ticks down the L page
real(P + "quill_stroke_v1.wav", W("not", T0(22)), -20, 0.6)                  # the strike-out at the peak (no music)
pen(W("very", T0(23)), 2, -22)
pen(W("wrong", T0(25)), 1)
pen(T0(26) + 0.6, 3, -23)
for k in range(3): real(P + "quill_stroke_v2.wav", T0(28) + 1.0 + 1.1 * k, -27, 0.4)
if os.path.exists(KIT + "shutter_vintage.wav"): real("shutter_vintage.wav", T0(30) + 0.8, -22, 1.0)
real(P + "quill_stroke_v3.wav", W("least", T0(31)) + 0.3, -21, 0.8)         # the grease pencil
real(P + "paper_handle_v2.wav", T0(32) + 0.1, -21, 0.9)                     # the paper cut-out
real(P + "glass_clink.wav", T0(34) + 0.4, -26, 0.6)
pen(T0(35) + 2.0, 2, -22)
pen(W("filtering", T0(36)), 1); pen(W("never", T0(36)) + 0.1, 3, -24)
for k in range(5): real(P + f"paper_sheet_v{1 + k % 2}.wav", T0(37) + 0.6 + 0.6 * k, -26, 0.5)
real(P + "paper_rustle_v2.wav", T0(38) + 0.3, -21, 1.0)                     # the fold
real("SFX-013_candle_strike.wav", W("light", T0(41)) - 0.15, -18, 2.0)
real("SFX-013_candle_strike.wav", W("light", T0(45)) - 0.15, -22, 1.6) if T0(45) else None
for k in range(3): real(P + "paper_handle_v3.wav", T0(48) + 0.3 + 1.6 * k, -25, 0.6)
pen(T0(49) + 1.0, 1, -22)
real(P + "paper_sheet_v2.wav", T0(53) + 0.2, -20, 0.7)
proj = load(KIT + "projector_hum.wav"); proj = proj / (np.sqrt((proj ** 2).mean()) + 1e-9) * 0.006
n_ = int((END - T0(55)) * SR); pj = np.concatenate([proj] * (n_ // len(proj) + 1))[:n_] * env(n_, 0.8, 3.0)[:, None]; put(fx, pj, T0(55))

# ---- beds: about 21 dB under the voice; up a little where the voice rests
def bedload(fn):
    a = load(MUS + fn); return a / (np.sqrt((a ** 2).mean()) + 1e-9) * 0.0076
def bedput(a, t0, t1, keys):
    n = int((t1 - t0) * SR); x = np.concatenate([a] * (n // len(a) + 1))[:n].copy()
    tt_ = t0 + np.arange(n) / SR; g = 10 ** (np.interp(tt_, [k[0] for k in keys], [k[1] for k in keys]) / 20)
    put(fx, x * g[:, None].astype(np.float32), t0)
def lead_in(a):
    l = 0.0
    while l < 6 and np.sqrt((a[int(l * SR):int((l + 0.2) * SR)] ** 2).mean()) < 0.004: l += 0.1
    return a[int(l * SR):]
tnot = W("not", T0(22)); tans = W("answer", T0(22)); t10 = T0(10); t16 = T0(16); t33 = T0(33); t50 = T0(50); t54 = T0(54)
bedput(lead_in(bedload(os.environ.get("M25", "MUS-025_E02_act6_bed_256k.mp3"))), 0.0, t10 + 0.4,
       [(0, -60), (0.15, 10), (4.4, 10), (5.6, 0), (t10 - 0.6, 0), (t10 + 0.4, -60)])
bedput(bedload("MUS-021_E02_act2_bed.flac"), t10 - 0.2, t16 + 0.6, [(t10 - 0.2, -60), (t10 + 0.6, -2), (t16 - 0.4, -2), (t16 + 0.6, -60)])
m23 = lead_in(bedload(os.environ.get("M23", "MUS-023_E02_act4_bed_256k.mp3")))
bedput(m23, t16, tnot, [(t16, -60), (t16 + 1.2, -1), (T0(21), 0), (T0(21) + 1.0, 3), (tnot - 0.5, 3), (tnot - 0.05, -60)])     # lifts at Young, cuts before "Not"
bedput(m23[int(60 * SR):], tans, t33 + 0.8, [(tans, -60), (tans + 1.5, -3), (T0(32), -3), (T0(32) + 3.0, -14), (t33 + 0.8, -60)])
m24 = bedload("MUS-024_E02_act5_bed.flac")
bedput(m24, t33 - 0.2, t50 + 0.6, [(t33 - 0.2, -60), (t33 + 1.0, -1), (T0(35), -1), (T0(35) + 0.3, -7), (T0(36), -7), (T0(36) + 0.6, -1),
       (T0(46), -1), (T0(46) + 0.8, -9), (T0(47), -9), (T0(47) + 0.8, -1), (t50 - 0.4, -1), (t50 + 0.6, -60)])
bedput(bedload("MUS-020_E02_act1_bed.flac"), t50 - 0.2, t54 + 0.6, [(t50 - 0.2, -60), (t50 + 1.0, -1), (t54 - 0.4, -1), (t54 + 0.6, -60)])
vend = W("happen", T0(55), end=True)
bedput(bedload("MUS-021_E02_act2_bed.flac")[int(30 * SR):], t54, END, [(t54, -60), (t54 + 1.0, -5), (vend, -5), (vend + 0.6, 6), (END - 2.2, 6), (END, -50)])   # music-only tail

# ---- room tone under everything
rt = load(KIT + "SFX-014_room_tone.wav"); rt = rt[int(0.5 * SR):]; rt = rt / (np.sqrt((rt ** 2).mean()) + 1e-9)
xf = int(1.0 * SR); w = np.linspace(0, 1, xf)[:, None]; rtl = rt.copy()
while len(rtl) < N: rtl = np.concatenate([rtl[:-xf], rtl[-xf:] * (1 - w) + rt[:xf] * w, rt[xf:]])
rtl = rtl[:N].astype(np.float32) * 10 ** (-50 / 20) * env(N, 0.8, 1.5)[:, None]
mix = np.clip((voice + fx + rtl)[:int(END * SR)], -1, 1)
raw = OUT + "/mix_raw.wav"; wavfile.write(raw, SR, (mix * 32767).astype(np.int16))
txt = subprocess.run(["ffmpeg", "-y", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.8:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(txt[txt.rfind("{"):])
af = (f"loudnorm=I=-16:TP=-1.8:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
      f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", raw, "-af", af, "-ar", str(SR), OUT + "/mix.wav"], check=True)
print("measured", j["input_i"], j["input_tp"])
