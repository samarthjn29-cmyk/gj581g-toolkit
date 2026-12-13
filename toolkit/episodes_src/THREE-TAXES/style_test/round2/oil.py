#!/usr/bin/env python3
"""Oil-paint plate test for THREE-TAXES (13 Dec 2026, Sam: "Can we do oil paint style something in the video?").
A real photo repainted stroke by stroke (layered brushes, coarse to fine, strokes run along the forms),
then lit as thick paint (height map from the strokes plus bristle drag, raking light, a little sheen).
The plate is painted once; it never re-paints per frame (no crawling strokes). Motion = slow push,
the raking light turning, warm evening glaze draining off the stone.
usage: oil.py OUTDIR [still]
"""
import sys, os, math, subprocess
import numpy as np, cv2
from PIL import Image
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_test as bt
from build_test import W, H, FPS, ease, noise, place, XX, YY
import collage as cl

RNG = np.random.default_rng(3)


def direction_field(img):
    g = cv2.GaussianBlur(cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32), (0, 0), 2)
    gx = cv2.Sobel(g, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(g, cv2.CV_32F, 0, 1, ksize=3)
    jxx = cv2.GaussianBlur(gx * gx, (0, 0), 6); jyy = cv2.GaussianBlur(gy * gy, (0, 0), 6); jxy = cv2.GaussianBlur(gx * gy, (0, 0), 6)
    ang = 0.5 * np.arctan2(2 * jxy, jxx - jyy) + np.pi / 2         # along the isophotes (strokes follow the form)
    coh = np.sqrt((jxx - jyy) ** 2 + 4 * jxy ** 2) / (jxx + jyy + 1e-3)
    flat = (cv2.GaussianBlur(np.hypot(gx, gy), (0, 0), 8) < 14).astype(np.float32)
    wav = (noise(img.shape[0], img.shape[1], 400, 5, 2) - 0.5) * 0.35
    ang = np.where(flat > 0.5, wav, ang)                          # open sky: long, gently waving horizontal strokes
    coh = np.where(flat > 0.5, 0.6, coh)
    return ang, coh


def paint(img, radii=(24, 14, 8, 4), thresh=14):
    h, w = img.shape[:2]
    ang, coh = direction_field(img)
    gg = cv2.cvtColor(img.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
    detail = cv2.GaussianBlur(np.hypot(cv2.Sobel(gg, cv2.CV_32F, 1, 0), cv2.Sobel(gg, cv2.CV_32F, 0, 1)), (0, 0), 5)
    canvas = cv2.GaussianBlur(img, (0, 0), 4).astype(np.float32)
    height = np.zeros((h, w), np.float32); sid = np.zeros((h, w), np.float32)
    first = True
    for r in radii:
        ref = cv2.GaussianBlur(img, (0, 0), r * 0.5)
        err = np.abs(canvas - ref).sum(-1); err = cv2.blur(err, (r, r))
        pts = [(x, y) for y in range(0, h, r) for x in range(0, w, r)]
        RNG.shuffle(pts)
        for (x, y) in pts:
            x = min(w - 1, x + int(RNG.integers(0, r))); y = min(h - 1, y + int(RNG.integers(0, r)))
            if not first and err[y, x] < thresh: continue
            if r <= 8 and detail[y, x] < (40 if r <= 4 else 22): continue      # fine brushes only where there is detail
            col = ref[y, x] * (1 + RNG.normal(0, 0.03)) + RNG.normal(0, 2.0, 3)          # each stroke a touch different, like mixed paint
            L = int(r * (2 + 5 * min(1, coh[y, x] * 2)))
            line = [(x, y)]; px, py = float(x), float(y); a0 = ang[y, x]; dx0, dy0 = math.cos(a0), math.sin(a0)
            for sgn in (1, -1):
                px, py = float(x), float(y); dxp, dyp = dx0 * sgn, dy0 * sgn; seg = []
                for _ in range(max(1, L // max(2, r // 2) // 2)):
                    a = ang[int(py), int(px)]; dx, dy = math.cos(a), math.sin(a)
                    if dx * dxp + dy * dyp < 0: dx, dy = -dx, -dy
                    step = max(2, r // 2); px += dx * step; py += dy * step
                    if not (0 <= px < w and 0 <= py < h): break
                    if np.abs(ref[int(py), int(px)] - col).sum() > 60: break   # stop at an edge
                    seg.append((int(px), int(py))); dxp, dyp = dx, dy
                line = (seg[::-1] + line) if sgn == -1 else (line + seg)
            p = np.array(line, np.int32)
            th = max(2, int(r * RNG.uniform(1.4, 2.0)))
            cv2.polylines(canvas, [p], False, tuple(float(c) for c in col), th, cv2.LINE_AA)
            cv2.polylines(height, [p], False, float(RNG.uniform(0.55, 1.0)), th, cv2.LINE_AA)
            cv2.polylines(sid, [p], False, float(RNG.uniform(0, 6.28)), th, cv2.LINE_8)
        first = False
    # bristle drag: streaky noise smeared along the stroke direction
    n = RNG.random((h, w)).astype(np.float32); bri = np.zeros((h, w), np.float32)
    q = ((ang % np.pi) / np.pi * 8).astype(np.int32) % 8
    for k in range(8):
        a = k * np.pi / 8; ker = np.zeros((15, 15), np.float32)
        cv2.line(ker, (7 - int(7 * math.cos(a)), 7 - int(7 * math.sin(a))), (7 + int(7 * math.cos(a)), 7 + int(7 * math.sin(a))), 1, 1)
        ker /= ker.sum(); bri[q == k] = cv2.filter2D(n, -1, ker)[q == k]
    hgt = cv2.GaussianBlur(height, (0, 0), 1.3) + (bri - 0.5) * 0.45
    return np.clip(canvas, 0, 255), hgt


def light(canvas, hgt, la, warm=0.0, k=0.75, spec=0.14):
    gx = cv2.Sobel(hgt, cv2.CV_32F, 1, 0, ksize=3); gy = cv2.Sobel(hgt, cv2.CV_32F, 0, 1, ksize=3)
    nx, ny, nz = -gx * k, -gy * k, np.ones_like(gx); nn = np.sqrt(nx * nx + ny * ny + nz * nz); nx /= nn; ny /= nn; nz /= nn
    lx, ly, lz = math.cos(la) * 0.6, math.sin(la) * 0.6, 0.8
    d = nx * lx + ny * ly + nz * lz
    hx, hy, hz = lx, ly, lz + 1; hn = math.sqrt(hx * hx + hy * hy + hz * hz)
    s = np.clip((nx * hx + ny * hy + nz * hz) / hn, 0, 1) ** 40 * spec
    out = canvas * (0.55 + 0.55 * d)[..., None] + 255 * s[..., None]
    glaze = np.array([1.0 + 0.10 * warm, 1.0 + 0.02 * warm, 1.0 - 0.12 * warm], np.float32)
    return np.clip(out * glaze, 0, 255)


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    im, a = bt.cambridge()                                       # H*1.12 tall, W*1.12 wide crop
    im = cv2.resize(im, (int(W * 1.08), int(H * 1.08)), interpolation=cv2.INTER_AREA).astype(np.float32)
    # a warmer evening grade under the paint, so the oil reads as painted at golden hour
    lum = im.mean(-1, keepdims=True); im = lum + (im - lum) * 1.25
    im = np.clip(im * np.array([1.04, 0.99, 0.93]), 0, 255)
    canvas, hgt = paint(im)
    np.save(f"{out}/oil_canvas.npy", canvas.astype(np.uint8)); np.save(f"{out}/oil_hgt.npy", hgt.astype(np.float16))
    if len(sys.argv) > 2:
        Image.fromarray(light(canvas, hgt, -2.3, 1.0).astype(np.uint8)).save(f"{out}/oil_still.jpg", quality=93); return
    dur = 4.2; frames = []
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        lit = light(canvas, hgt, -2.4 + 0.5 * e, warm=1.0 - 0.8 * ease((t - 0.5) / 3.2))
        cam = (W / 2, H / 2, 1.0 + 0.05 * e)
        fr = place(lit.astype(np.float32), (W / 2, H / 2), 1.08, cam)
        fr = cl.grade(fr, t, (0.62, 0.3), 0.6)
        fr = cl.label(fr, "Cambridge · October 1928", t, (110, H - 96), col=cl.WHITE)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={dur}", "-shortest",
                          "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                          f"{out}/TT_style_oil.mp4"], stdin=subprocess.PIPE)
    for fr in frames: p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    Image.fromarray(frames[int(len(frames) * 0.5)]).save(f"{out}/oil_A.jpg", quality=93)
    print("done")


if __name__ == "__main__":
    main()
