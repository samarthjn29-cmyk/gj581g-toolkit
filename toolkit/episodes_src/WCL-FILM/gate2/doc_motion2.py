"""WCL-FILM documentary motion test 2 (8 Dec 2026): the opening 0:00-0:27 on Sam's own narration (00_eyes_paced_160wpm),
six shots, cut on his phrase breaks. Text is laid on with fades (not baked); meta for lino-doc-check.py.
Run: python3 doc_motion2.py OUTDIR VOICE_MP3"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw
import doc_test as T

FPS, W, H = 30, 1920, 1080
OUT, VOICE = sys.argv[1], sys.argv[2]; os.makedirs(OUT + "/f", exist_ok=True)
ease = lambda u: 0.5 - 0.5 * np.cos(np.pi * min(1.0, max(0.0, u)))
RNG = np.random.default_rng(1)
from scipy.ndimage import gaussian_filter
GRAIN = [gaussian_filter(RNG.normal(0, 1, (H, W)), 0.7) for _ in range(12)]
FD = 8 / FPS


def fade(t, a, b):
    return min(1, max(0, (t - a) / FD)) * min(1, max(0, (b - t) / FD))


def layer(fn):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(L); return L


def over(im, L, a):
    if a <= 0: return im
    l = L.copy(); l.putalpha(L.split()[-1].point(lambda v: int(v * a))); im = im.copy(); im.paste(l, (0, 0), l); return im


def src_label(text):
    def f(L):
        T.BAKE = True; T.kind_label(L, text); T.BAKE = False
    return layer(f)


def lower3(title, sub):
    def f(L):
        d = ImageDraw.Draw(L); x, y = 110, 912; c = T.CREAM + (255,)
        d.line((x, y - 80, x + 64, y - 80), fill=c, width=4); d.text((x, y - 64), title, font=T.F("serif", 60), fill=c)
        d.text((x, y + 12), sub, font=T.F("mono", 29), fill=c)
    return layer(f)


def name_side(title, sub, tx):
    def f(L):
        d = ImageDraw.Draw(L); c = T.CREAM + (255,)
        d.line((tx, 450, tx + 64, 450), fill=c, width=4); d.text((tx, 468), title, font=T.F("serif", 74), fill=c); d.text((tx, 566), sub, font=T.F("mono", 31), fill=c)
    return layer(f)


def darken_bottom(im):
    a = np.asarray(im, float); yy = np.arange(H)[:, None]; a *= (1 - 0.45 * np.clip((yy - 700) / 380, 0, 1))[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def push(plate, t, dur, s1=1.05, focus=(960, 540)):
    u = ease(t / dur); sc = 1 + (s1 - 1) * u; vw, vh = W / sc, H / sc
    cx = W / 2 + (focus[0] - W / 2) * (1 - 1 / sc); cy = H / 2 + (focus[1] - H / 2) * (1 - 1 / sc)
    return plate.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.LANCZOS)


T.BAKE = False
NF = [0]; META = {"fps": FPS, "shots": []}
_yy, _xx = np.mgrid[:H, :W]; VIG = (1 - 0.2 * np.clip(np.hypot((_xx - W / 2) / (W / 2), (_yy - H / 2) / (H / 2)) - 0.6, 0, 1) ** 1.5)[..., None]


def emit(fr):
    """write each frame as it is made (memory), with the one finish: vignette and a light animated grain"""
    k = NF[0]; a = np.asarray(fr, float) * VIG + GRAIN[k % 12][..., None] * 5.5
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(f"{OUT}/f/{k:05d}.jpg", quality=92); NF[0] += 1
CUTS = [0.0, 3.3, 9.8, 12.25, 19.0, 22.45, 27.3]


def run(i, kind, render, texts, move, src):
    t0, t1 = CUTS[i], CUTS[i + 1]; dur = t1 - t0
    tx_meta = [{"kind": "source_label", "text": src, "t_in": 0, "t_out": dur, "box": [1200, 58, 1824, 110], "anim": "none"}] if src else []
    sl = src_label(src) if src else None
    for k_, (L, a, b, kk, txt, box) in enumerate(texts): tx_meta.append({"kind": kk, "text": txt, "t_in": a, "t_out": b, "box": box, "anim": "fade"})
    for k in range(int(round(dur * FPS))):
        t = k / FPS; fr = render(t, dur)
        if sl: fr = over(fr, sl, 1.0)
        for (L, a, b, kk, txt, box) in texts: fr = over(fr, L, fade(t, a, b))
        emit(fr)
    META["shots"].append({"id": f"S{i}", "type": kind, "dur": round(dur, 3), "move": move, "text": tx_meta})


# 1. archive: the 1803 eye, a slow push; the place and date
eye = darken_bottom(T.PLACE(T.SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", (150, 250, 2250, 1500), "", "", "", (0.5, 0.4)))
run(0, "place", lambda t, d: push(eye, t, d, 1.05, (960, 470)), [(lower3("Manchester, July 1844", "THE EYES OF THE DEAD MAN"), 0.4, 3.0, "lower_third", "Manchester, July 1844", [110, 832, 900, 960])],
    {"kind": "push", "scale": [1, 1.05], "shift_px": [0, 0], "rot": 0}, "ENGRAVING · KIRTLAND, 1803")

# 2. reconstruction: the eye's window, locked; the scarlet prints in on 'scarlet'
w0, w1 = np.asarray(T.R_window2(False), float), np.asarray(T.R_window2(True), float)
run(1, "reconstruction", lambda t, d: Image.fromarray((w0 + (w1 - w0) * ease((t - (8.3 - 3.3)) / 0.5)).clip(0, 255).astype(np.uint8)), [],
    {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, "RECONSTRUCTION")

# 3. document: Henry 1854, push to the line; the highlighter wipes on as it is read
mk = T.MARK; T.MARK = (255, 255, 255)
dA = np.asarray(T.DOCUMENT(T.SRC + "henry1854_p25.jpg", "in conformity with his strongly expressed wish", "", 1100), float); T.MARK = mk
dB = np.asarray(T.DOCUMENT(T.SRC + "henry1854_p25.jpg", "in conformity with his strongly expressed wish", "", 1100), float)
diff = np.abs(dB - dA).sum(-1) > 12; ys, xs = np.nonzero(diff); x0_, x1_ = xs.min(), xs.max(); yy, xx = np.mgrid[:H, :W]
def docf(t, d):
    p = ease((t - 0.25) / 1.2); m = (diff & (xx <= x0_ + (x1_ - x0_) * p))[..., None]
    return push(Image.fromarray(np.where(m, dB, dA).clip(0, 255).astype(np.uint8)), t, d, 1.05, ((x0_ + x1_) / 2, ys.mean()))
run(2, "document", docf, [], {"kind": "push", "scale": [1, 1.05], "shift_px": [0, 0], "rot": 0}, "HENRY, MEMOIRS OF DALTON · 1854")

# 4. quote card, locked; the words fade in
T.BAKE = True; card = T.QUOTE(["Does the scarlet", "still look scarlet to him?"], kicker="MAKE YOUR GUESS"); T.BAKE = False
blank = T.QUOTE([" "]); ca, cb = np.asarray(blank, float), np.asarray(card, float)
run(3, "quote_card", lambda t, d: Image.fromarray((ca + (cb - ca) * fade(t, 0.15, d - 0.2)).clip(0, 255).astype(np.uint8)), [],
    {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, None)
META["shots"][-1]["text"].append({"kind": "quote_card", "text": "Does the scarlet still look scarlet to him?", "t_in": 0.15, "t_out": CUTS[4] - CUTS[3] - 0.2, "box": [560, 380, 1360, 700], "anim": "fade"})

# 5. portrait: a slow push; the name beside him
por = T.PORTRAIT(T.SRC + "dalton_turner1834.jpg", None, "", "", "")
run(4, "portrait", lambda t, d: push(por, t, d, 1.06, (680, 330)), [(name_side("John Dalton", "1766 – 1844", 1185), 0.45, 3.15, "lower_third", "John Dalton 1766 – 1844", [1185, 440, 1640, 610])],
    {"kind": "push", "scale": [1, 1.06], "shift_px": [0, 0], "rot": 0}, "MEZZOTINT · C. TURNER, 1834")

# 6. reconstruction: the split flower prints drum by drum, locked
st = [np.asarray(T.R_split3(k), float) for k in range(4)]
sched = [(0.0, 0), (22.55 - 22.45, 1), (23.75 - 22.45, 2), (25.0 - 22.45, 3)]
def flw(t, d):
    a = st[0]
    for (ta, sa), (tb, sb) in zip(sched, sched[1:]):
        if t >= tb: a = st[sb] if t >= tb + 0.5 else st[sa] + (st[sb] - st[sa]) * ease((t - tb) / 0.5)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
run(5, "reconstruction", flw, [], {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, "RECONSTRUCTION")
META["shots"][-1]["text"].append({"kind": "print_label", "text": "to you / to him", "t_in": 2.55, "t_out": CUTS[6] - CUTS[5], "box": [500, 910, 1420, 990], "anim": "print"})

json.dump(META, open(f"{OUT}/doc_motion2_meta.json", "w"), indent=1)
dur = NF[0] / FPS
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", VOICE, "-t", f"{dur:.3f}",
                "-af", f"afade=t=out:st={dur - 0.4:.2f}:d=0.4", "-c:v", "libx264", "-preset", "veryfast", "-crf", "22", "-pix_fmt", "yuv420p",
                "-c:a", "aac", "-b:a", "160k", f"{OUT}/WCL_FILM_documentary_opening_motion_test.mp4"], check=True)
print(NF[0], "frames", dur)
