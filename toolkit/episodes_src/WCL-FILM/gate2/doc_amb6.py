# WCL-FILM v6 sound world (Sam, 9 Dec 2026, point 4): every place gets its own quiet atmosphere, plus a few one-off
# sounds in the narration's pauses. Exec'd inside doc_cut5.py's sound section (uses load, put, fx, voice, SR, N, WORDS).
# All files: Mixkit Sound Effects Free License (ids below), levelled to one reference first.
MX = os.path.join(SFX, "mixkit_v6/")
AMB = [  # (from, to, mixkit id, gain dB after levelling, fade in, fade out)
    (0.0, 9.8, 1172, -17, 0.4, 1.5),        # Manchester, July 1844: cold interior wind
    (3.3, 12.4, 1072, -24, 1.0, 1.5),       # the surgeon's room: a pendulum clock
    (27.2, 40.1, 1172, -22, 1.0, 1.5),      # the eye model, the jar
    (40.1, 44.0, 2504, -21, 0.3, 0.4),      # a lab today: hum
    (77.4, 81.6, 2472, -21, 0.6, 0.8),      # Kendal from the castle: morning birds
    (81.5, 86.8, 1072, -23, 0.4, 0.6),      # Dalton by the candle: the clock
    (86.7, 90.6, 2472, -20, 0.3, 0.5),      # geraniums today: birds
    (103.4, 106.3, 2393, -15, 0.3, 0.6),    # rain
    (120.2, 125.5, 444, -29, 0.5, 0.6),     # he asks his friends: a room talking
    (147.1, 151.8, 375, -21, 0.4, 0.6),     # the shop: street outside
    (158.6, 167.4, 1072, -23, 0.6, 0.8),    # a family at home: clock
    (161.5, 167.4, 1329, -29, 0.6, 0.8),    #   and the fire
    (176.0, 181.2, 361, -15, 0.2, 0.6),     # a street today: city crowd
    (191.5, 199.5, 2658, -24, 0.8, 0.8),    # the road to Manchester: open-air wind
    (199.3, 205.4, 444, -23, 0.4, 1.2),     # the lecture: an audience settling
    (277.8, 287.5, 1072, -25, 0.6, 0.8),    # old Dalton: the clock
    (300.0, 304.8, 1072, -24, 0.4, 0.6),    # Newton's room: the clock
]
ONE = [  # (time, mixkit id, gain dB, max length s)
    (77.8, 81, -22, 4.0),                   # a horse passes in Kendal
    (147.6, 81, -25, 3.5),                  # and outside the shop
    (192.0, 81, -24, 5.0),                  # on the road
    (99.0, 2368, -16, 2.2),                 # a pen writes (his diary)
    (210.6, 2369, -15, 1.2), (212.4, 2368, -16, 2.6),   # careful work: writing
    (231.5, 2936, -19, 1.2),                # the prism: glass
    (266.0, 2936, -22, 1.2),                # the pane of blue glass
]


def _lev(a):
    """level a clip to one reference loudness (RMS of its loud half), so the plan's gains mean the same for every file"""
    r = np.sqrt(np.mean(a ** 2, axis=1)); ref = np.sqrt(np.mean(np.sort(r)[len(r) // 2:] ** 2)) + 1e-9
    return a * (0.1 / ref)                                           # 0.1 rms = -20 dBFS


def _loop(a, n):
    """loop a clip to n samples with a 1.5 s crossfade at each join"""
    xf = int(1.5 * SR); out = a.copy()
    while len(out) < n:
        k = min(xf, len(out), len(a)); r = np.linspace(0, 1, k)[:, None]
        out = np.concatenate([out[:-k], out[-k:] * (1 - r) + a[:k] * r, a[k:]])
    return out[:n]


amb = np.zeros((N, 2), np.float32)
for t0, t1, mid, g, fi, fo in AMB:
    n = int((t1 - t0) * SR); a = _loop(_lev(load(MX + f"{mid}.mp3")), n)
    env = np.ones(n); i_, o_ = int(fi * SR), int(fo * SR); env[:i_] = np.linspace(0, 1, i_); env[n - o_:] = np.linspace(1, 0, o_)
    put(amb, (a * env[:, None]).astype(np.float32), t0, g)
for t, mid, g, mx in ONE:
    a = _lev(load(MX + f"{mid}.mp3"))[:int(mx * SR)]; k = int(0.25 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; put(amb, a.astype(np.float32), t, g)
for t in DV_AT:                                                       # each Dalton-vision wipe: a soft air swoosh
    a = _lev(load(MX + "1461.mp3"))[:int(1.2 * SR)]; k = int(0.2 * SR); a[-k:] *= np.linspace(1, 0, k)[:, None]; put(amb, a.astype(np.float32), t - 0.15, -24)
# the atmosphere steps back 5 dB while Sam speaks (a slow envelope from the voice itself)
from scipy.ndimage import uniform_filter1d
vl = uniform_filter1d(np.abs(voice).mean(1), int(0.25 * SR)); speaking = uniform_filter1d((vl > 0.01).astype(float), int(0.4 * SR))
amb *= (1 - (1 - 10 ** (-5 / 20)) * np.clip(speaking, 0, 1))[:, None].astype(np.float32)
fx += amb
print("ambience", len(AMB), "beds,", len(ONE), "one-offs,", len(DV_AT), "wipes")
