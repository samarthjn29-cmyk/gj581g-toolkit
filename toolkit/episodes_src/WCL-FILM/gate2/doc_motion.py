"""WCL-FILM documentary motion test (8 Dec 2026): three shots, ~20 s, picture only, to judge the camera and the text.
A  DOCUMENT   Henry 1854 p.25: the camera drifts down the page to the line; the highlighter wipes on as it is read
B  PORTRAIT   Turner 1834 mezzotint: a slow push to the face; the name fades in beside it and out before the cut
C  RECONSTRUCTION  the split flower printed drum by drum (locked camera): key, pink, then his half turns aqua
Writes frames -> MP4 and doc_motion_meta.json (what lino-doc-check.py reads). Run: python3 doc_motion.py OUTDIR"""
import os, sys, json, subprocess
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import doc_test as T

FPS = 30; W, H = 1920, 1080
OUT = sys.argv[1]; os.makedirs(OUT + "/f", exist_ok=True)
ease = lambda u: 0.5 - 0.5 * np.cos(np.pi * min(1.0, max(0.0, u)))
RNG = np.random.default_rng(1)
GRAIN = [gaussian_filter(RNG.normal(0, 1, (H, W)), 0.7) for _ in range(12)]          # film grain, a short loop
VIG = None


def finish(im, k):
    """the one finish over every shot: a light animated film grain and the vignette"""
    global VIG
    if VIG is None:
        yy, xx = np.mgrid[:H, :W]; r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2)); VIG = (1 - 0.22 * np.clip(r - 0.6, 0, 1) ** 1.5)[..., None]
    a = np.asarray(im, float) * VIG + GRAIN[k % len(GRAIN)][..., None] * 5.5
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def fade(t, t_in, t_out, d=8 / 30):
    return min(1, max(0, (t - t_in) / d)) * min(1, max(0, (t_out - t) / d))


def over(im, layer, a):
    if a <= 0: return im
    l = layer.copy(); l.putalpha(layer.split()[-1].point(lambda v: int(v * a))); im = im.copy(); im.paste(l, (0, 0), l); return im


def text_layer(draw_fn):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); draw_fn(ImageDraw.Draw(L)); return L


def source_label(text, colour=T.CREAM):
    def f(d):
        fn = T.F("mono", 22); w_ = d.textlength(text, font=fn)
        if colour == T.CREAM: d.rounded_rectangle((W - 96 - w_ - 14, 62, W - 96 + 14, 104), radius=6, fill=(16, 14, 12, 190))   # a quiet tab: legible on any page
        d.text((W - 96 - w_, 70), text, font=fn, fill=tuple(colour) + (255,))
    return text_layer(f), [int(W - 96 - 700), 64, W - 96, 98]


META = {"fps": FPS, "shots": []}
frames = []


# ---------------------------------------------------------------- A: the document drift
def shot_A(dur=6.6):
    path = T.SRC + "henry1854_p25.jpg"; phrase = "in conformity with his strongly expressed wish"
    bx, _ = T.ocr_boxes.boxes(path, phrase); page = Image.open(path).convert("RGB")
    cx = (min(b[0] for b in bx) + max(b[2] for b in bx)) / 2; cy = (min(b[1] for b in bx) + max(b[3] for b in bx)) / 2
    span = max(b[2] for b in bx) - min(b[0] for b in bx); s = 1100 / span
    page = page.resize((int(page.width * s), int(page.height * s)), Image.LANCZOS)
    CW, CH = 2600, 2200; plate = Image.new("RGB", (CW, CH), T.DARK)
    ox, oy = int(CW / 2 - cx * s), int(CH / 2 - cy * s)
    sh = Image.new("RGBA", page.size, (0, 0, 0, 150)).filter(ImageFilter.GaussianBlur(0)); plate.paste((0, 0, 0), (ox + 12, oy + 18, ox + 12 + page.width, oy + 18 + page.height))
    plate = plate.filter(ImageFilter.GaussianBlur(14)); plate.paste(page, (ox, oy))
    hl_boxes = [(ox + b[0] * s, oy + b[1] * s, ox + b[2] * s, oy + b[3] * s) for b in bx]
    lab, lbox = source_label("HENRY, MEMOIRS OF DALTON · 1854")
    n = int(dur * FPS); hl_t0, hl_d = 2.4, 1.3
    for k in range(n):
        t = k / FPS; u = ease(t / (dur - 0.8))
        y = CH / 2 - 260 * (1 - u); x = CW / 2 + 40 * (1 - u)                              # one move: a drift down to the line
        a = np.asarray(plate, float).copy()
        wip = ease((t - hl_t0) / hl_d)
        if wip > 0:
            m = Image.new("L", (CW, CH), 0); d = ImageDraw.Draw(m)
            for (x0, y0, x1, y1) in hl_boxes:
                p = (y1 - y0) * 0.18; xe = x0 - p * 2 + (x1 - x0 + p * 4) * min(1, wip * len(hl_boxes) - hl_boxes.index((x0, y0, x1, y1)))
                if xe > x0 - p * 2: d.rounded_rectangle((x0 - p * 2, y0 - p, xe, y1 + p), radius=int(p * 2), fill=255)
            mm = np.asarray(m.filter(ImageFilter.GaussianBlur(2)), float)[..., None] / 255
            a = a * (1 - mm) + a * (np.array(T.MARK) / 255) * mm
        fr = Image.fromarray(a.clip(0, 255).astype(np.uint8)).crop((int(x - W / 2), int(y - H / 2), int(x + W / 2), int(y + H / 2)))
        fr = over(fr, lab, 1.0); frames.append(fr)
    META["shots"].append({"id": "A", "type": "document", "dur": dur, "move": {"kind": "drift", "scale": [1, 1], "shift_px": [40, 260], "rot": 0},
                          "text": [{"kind": "source_label", "text": "HENRY, MEMOIRS OF DALTON · 1854", "t_in": 0, "t_out": dur, "box": lbox, "anim": "none"}]})


# ---------------------------------------------------------------- B: the portrait push
def shot_B(dur=7.0):
    S = 1.09; CW, CH = int(W * S), int(H * S)
    im = Image.open(T.SRC + "dalton_turner1834.jpg").convert("RGB"); h = int(1000 * S); s = h / im.height
    im = im.resize((int(im.width * s), h), Image.LANCZOS).convert("RGBA")
    a = np.ones((im.height, im.width)); e = int(60 * S)
    for k in range(e):
        f_ = k / e; a[k, :] *= f_; a[-k - 1, :] *= f_; a[:, k] *= f_; a[:, -k - 1] *= f_
    im.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    plate = Image.new("RGB", (CW, CH), T.DARK); px = int(700 * S - im.width / 2); plate.paste(im, (px, int(CH / 2 + 10 * S - im.height / 2)), im)
    face = (700 * S - 40 * S, CH / 2 - 250 * S)                                              # the push ends on his face
    tx = 700 + 1000 * (im.width / im.height) / 2 / 1 * 0 + 520
    def name(d):
        d.line((1180, 470, 1236, 470), fill=T.CREAM + (255,), width=3)
        d.text((1180, 486), "John Dalton", font=T.F("serif", 58), fill=T.CREAM + (255,))
        d.text((1180, 562), "1766 – 1844", font=T.F("mono", 24), fill=T.CREAM + (255,))
    nm = text_layer(name); lab, lbox = source_label("MEZZOTINT · C. TURNER, 1834")
    n = int(dur * FPS)
    for k in range(n):
        t = k / FPS; u = ease(t / dur); sc = 1.0 + 0.07 * u                                  # one move: a 7% push
        vw, vh = CW / sc, CH / sc
        cx = CW / 2 + (face[0] - CW / 2) * 0.35 * u; cy = CH / 2 + (face[1] - CH / 2) * 0.35 * u
        fr = plate.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.LANCZOS)
        fr = over(fr, lab, 1.0); fr = over(fr, nm, fade(t, 0.6, dur - 0.5)); frames.append(fr)
    META["shots"].append({"id": "B", "type": "portrait", "dur": dur, "move": {"kind": "push", "scale": [1.0, 1.07], "shift_px": [0, 0], "rot": 0},
                          "text": [{"kind": "source_label", "text": "MEZZOTINT · C. TURNER, 1834", "t_in": 0, "t_out": dur, "box": lbox, "anim": "none"},
                                   {"kind": "lower_third", "text": "John Dalton 1766 – 1844", "t_in": 0.6, "t_out": dur - 0.5, "box": [1180, 460, 1600, 600], "anim": "fade"}]})


# ---------------------------------------------------------------- C: the reconstruction, printed drum by drum
def shot_C(dur=7.0):
    key, col = T.flower_cov(760); h, w = key.shape; half = w // 2; x, y = 960, 500
    def place(arr_l, arr_r, dx=6):
        a = np.zeros((H, W)); T.paste_cov(a, arr_l, x - half / 2 - dx, y); T.paste_cov(a, arr_r, x + (w - half) / 2 + dx, y); return a
    K = place(key[:, :half], key[:, half:]); PL = place(col[:, :half], col[:, :half] * 0); PR = place(col[:, :half] * 0, col[:, half:])
    f = T.F("serif_i", 54); LB = np.maximum(T.text_cov("to you", f, x - half / 2 - 6, 960), T.text_cov("to him", f, x + half / 2 + 6, 960))
    states = {                                                                          # each state printed once; the shot dissolves between them
        "paper": T.riso_print([], 5), "key": T.riso_print([(K, "black")], 5),
        "pink": T.riso_print([(PL + PR, "pink"), (K, "black")], 5),
        "split": T.riso_print([(PL, "pink"), (PR, "aqua"), (K, "black")], 5),
        "labels": T.riso_print([(PL, "pink"), (PR, "aqua"), (np.maximum(K, LB), "black")], 5)}
    seq = [(0.0, "key"), (0.9, "pink"), (2.9, "split"), (4.6, "labels")]
    lab, lbox = source_label("RECONSTRUCTION", colour=(60, 52, 50))
    n = int(dur * FPS); arr = {k_: np.asarray(v, float) for k_, v in states.items()}
    for k in range(n):
        t = k / FPS; cur = "key"; a = arr["key"]
        for i, (t0, st) in enumerate(seq[1:], 1):
            prev = seq[i - 1][1]; u = ease((t - t0) / 0.6)
            if t >= t0: a = arr[prev] * (1 - u) + arr[st] * u
        fr = Image.fromarray(a.clip(0, 255).astype(np.uint8)); fr = over(fr, lab, 1.0); frames.append(fr)
    META["shots"].append({"id": "C", "type": "reconstruction", "dur": dur, "move": {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0},
                          "text": [{"kind": "source_label", "text": "RECONSTRUCTION", "t_in": 0, "t_out": dur, "box": lbox, "anim": "none"},
                                   {"kind": "print_label", "text": "to you / to him", "t_in": 4.6, "t_out": dur, "box": [500, 920, 1420, 1000], "anim": "print"}]})


if __name__ == "__main__":
    shot_A(); shot_B(); shot_C()
    for k, fr in enumerate(frames): finish(fr, k).save(f"{OUT}/f/{k:05d}.jpg", quality=93)
    json.dump(META, open(f"{OUT}/doc_motion_meta.json", "w"), indent=1)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-c:v", "libx264", "-preset", "veryfast",
                    "-crf", "18", "-pix_fmt", "yuv420p", f"{OUT}/WCL_FILM_documentary_motion_test.mp4"], check=True)
    print(len(frames), "frames")
