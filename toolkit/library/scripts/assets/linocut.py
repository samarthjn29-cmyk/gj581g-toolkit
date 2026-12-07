#!/usr/bin/env python3
"""Linocut press (Sam, 7 Dec 2026: "Can't we merge linocut with real evidence?" -> "Do it."). Our own, so every video's
pictures come out in one hand: the channel's linocut look is a recipe, not a commission.

Two modes, one paper, one ink set (cream paper #EFE6D2, ink #1E1712, saffron #E8A92A):
  carve  IMAGE OUT  : a picture becomes a carving. Tones are cut into solid ink, gouged mid-tones (parallel cuts that
                      follow the forms, wider cuts where the picture is lighter) and bare paper. For drawn plates and for
                      the 'photo becomes carving' move. NOT for evidence (it changes what is seen).
  ink    IMAGE OUT  : real evidence printed in the channel's ink. Every pixel keeps its place and tone order (a duotone
                      through the ink on the paper, plus paper grain): nothing added or removed. Use on real photos and
                      frames; real pages keep their own paper.
  flat   IMAGE OUT  : a drawn plate (dark = ink, saffron = saffron block, white = paper) printed as two blocks with
                      rough edges and ink speckle, the gouge marks only inside the dark block.
usage: linocut.py carve|ink|flat IN.png OUT.png [--w 1920] [--seed 7] [--levels 0.30,0.70] [--colour] [--cuts 1.0]
Ground: linocut.py paper OUT.png  (the cream paper alone, 1920x1080).

v2 (Sam, 7 Dec 2026: "as the retina is red shouldn't we be using red in the linocut?"):
  --colour  a second block in the picture's OWN colours (k-means of the photo into 3-4 flat print colours, lightened
            like printing ink), printed under the ink with a 3 px misregistration, as a two-block print. For evidence
            (ink) the colours and their places are the photo's own: nothing invented. For carve, the colour block sits
            under the carved key block. Channel rule: the subject's colour appears only where colour is the point.
  --cuts N  strength of the gouge marks inside flat ink blocks (1 = default, 2 = deeply cut).
  sweep A.jpg B.jpg OUT.mp4 [--sec 1.4]: the signature 'photo becomes carving' move: B is cut into A along a moving
            gouged edge, left to right, as if carved while you watch (30 fps)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

PAPER = np.array([239, 230, 210], float)
INK = np.array([30, 23, 18], float)
SAFF = np.array([232, 169, 42], float)
args = sys.argv[1:]
mode = args[0]
opt = lambda k, d: type(d)(args[args.index(k) + 1]) if k in args else d
W = opt("--w", 1920)
rng = np.random.default_rng(opt("--seed", 7))


def paper(h, w):
    g = rng.normal(0, 1, (h, w))
    fib = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (0.6, 6))          # long fibres
    blot = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 40)                # uneven sizing
    t = 3.0 * g + 9.0 * fib / (fib.std() + 1e-6) * 0.35 + 6.0 * blot / (blot.std() + 1e-6) * 0.5
    return np.clip(PAPER[None, None, :] + t[..., None], 0, 255)


def ink_texture(mask, h, w):
    """ink that did not fully take: small paper specks inside solid areas, a little more near edges"""
    edge = ndi.distance_transform_edt(mask) < 6
    n = ndi.gaussian_filter(rng.random((h, w)), 1.2)
    holes = (n > np.quantile(n, 0.996)) | (edge & (n > np.quantile(n, 0.96)))
    return mask & ~holes


def rough(mask, amt=2.2):
    """carved edges: displace the mask boundary with low-frequency noise"""
    h, w = mask.shape
    dx = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 3) * amt * 3
    dy = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 3) * amt * 3
    yy, xx = np.mgrid[0:h, 0:w]
    return ndi.map_coordinates(mask.astype(float), [yy + dy, xx + dx], order=1) > 0.5


def gouges(tone, h, w, spacing=11.0):
    """parallel cuts following the forms: angle from the structure tensor of the blurred picture; cut width grows with
    lightness, so mid-tones read as hatching, as on a real block"""
    b = ndi.gaussian_filter(tone, 6)
    gx, gy = ndi.sobel(b, 1), ndi.sobel(b, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(v, 18) for v in (gx * gx, gy * gy, gx * gy))
    th = 0.5 * np.arctan2(2 * jxy, jxx - jyy) + np.pi / 2                    # along the edges, not across them
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    wob = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 8) * 4
    ph = (xx * np.cos(th) + yy * np.sin(th) + wob) / spacing
    s = np.abs(np.sin(np.pi * ph))                                            # 0 at the cut centre
    return s < np.clip((tone - 0.25) * 1.6, 0, 0.95)                          # True = cut away (paper shows)


def load(p):
    im = Image.open(p).convert("RGB")
    if im.width != W:
        im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    return np.asarray(im, float)


def save(rgb, p):
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(p, quality=93)


def colour_block(src, k=4):
    """the picture's own colours as k flat print colours (k-means in RGB on a sample), lightened like ink on paper"""
    h, w = src.shape[:2]
    sm = ndi.gaussian_filter(src, (3, 3, 0))
    pix = sm.reshape(-1, 3)[rng.choice(h * w, min(h * w, 20000), replace=False)]
    cen = pix[rng.choice(len(pix), k, replace=False)].copy()
    for _ in range(12):
        lab = np.argmin(((pix[:, None, :] - cen[None]) ** 2).sum(-1), 1)
        cen = np.array([pix[lab == j].mean(0) if (lab == j).any() else cen[j] for j in range(k)])
    full = np.argmin(((sm.reshape(-1, 3)[:, None, :] - cen[None]) ** 2).sum(-1), 1).reshape(h, w)
    full = ndi.median_filter(full, 5)
    cen = np.clip(cen * 0.75 + PAPER * 0.25 + 18, 0, 255)                    # printing ink is lighter than the photo
    blk = cen[full]
    blk = np.roll(blk, (3, 2), (0, 1))                                         # misregistration of the second block
    return blk


def sweep(a, b, outp, sec=1.4, fps=30):
    import subprocess, tempfile, os
    A_ = np.asarray(Image.open(a).convert("RGB"), float); B_ = np.asarray(Image.open(b).convert("RGB"), float)
    h, w = A_.shape[:2]; n = int(sec * fps)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    edge_noise = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (12, 2)) * 60 + ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (40, 6)) * 90
    td = tempfile.mkdtemp()
    for i in range(n):
        p = (i + 1) / n; p = p * p * (3 - 2 * p)
        front = -200 + p * (w + 400) - 0.25 * (yy - h / 2)
        m = (xx + edge_noise) < front
        f = np.where(m[..., None], B_, A_)
        Image.fromarray(f.astype(np.uint8)).save(f"{td}/f{i:03d}.png")
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", f"{td}/f%03d.png", "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", outp], check=True)


if mode == "paper":
    save(paper(1080, 1920), args[1]); sys.exit()
if mode == "sweep":
    sweep(args[1], args[2], args[3], opt("--sec", 1.4)); sys.exit()
src = load(args[1]); h, w = src.shape[:2]
lum = (0.299 * src[..., 0] + 0.587 * src[..., 1] + 0.114 * src[..., 2]) / 255
out = paper(h, w)

COLOUR = "--colour" in args
if COLOUR:
    out = out * colour_block(src, k=6 if mode == "ink" else 4) / 255.0                                       # the colour block, multiplied into the paper
if mode == "ink":
    # duotone (or, with --colour, the key block over the colour block): tone order kept exactly; paper grain shows through
    t = np.clip((lum - np.quantile(lum, 0.01)) / (np.quantile(lum, 0.99) - np.quantile(lum, 0.01) + 1e-6), 0, 1)
    d = (1 - t) ** (1.1 if not COLOUR else 1.6)                                 # with colour, the ink carries only the darks
    out = out * (1 - d[..., None]) + INK[None, None, :] * d[..., None]
elif mode == "carve":
    lo, hi = (float(v) for v in (opt("--levels", "0.30,0.70").split(",")))
    t = ndi.gaussian_filter(lum, 1.0)
    t = (t - np.quantile(t, 0.02)) / (np.quantile(t, 0.98) - np.quantile(t, 0.02) + 1e-6)
    det = t - ndi.gaussian_filter(t, 22)                                         # local contrast: vessels, edges become cuts
    t = np.clip(0.45 * t + 0.5 + 3.2 * det - 0.22, 0, 1)
    t = np.clip(t + ndi.gaussian_filter(rng.normal(0, 0.05, (h, w)), 2), 0, 1)
    solid = t < lo
    mid = (t >= lo) & (t < hi)
    cut = gouges(np.clip((t - lo) / (hi - lo), 0, 1), h, w)
    m = rough(solid | (mid & ~cut))
    m = ndi.binary_opening(m, iterations=1)
    m = ink_texture(m, h, w)
    out[m] = out[m] * 0.08 + INK * 0.92
elif mode == "flat":
    dist = lambda c: np.sqrt(((src - c[None, None, :]) ** 2).sum(-1))
    ink_m = rough(dist(INK) < 90)
    sf_m = rough(dist(SAFF) < 80) & ~ink_m
    tone = ndi.gaussian_filter(ink_m.astype(float), 14)                      # gouges only well inside the dark block
    cuts = opt("--cuts", 1.0)
    cut = gouges(1 - tone * min(0.95, 0.85 / cuts), h, w, spacing=13) & (ndi.distance_transform_edt(ink_m) > max(4, 10 / cuts))
    ink_m = ink_texture(ink_m & ~cut, h, w)
    sf_m = ink_texture(sf_m, h, w)
    out[sf_m] = out[sf_m] * 0.15 + SAFF * 0.85
    out[ink_m] = out[ink_m] * 0.08 + INK * 0.92
else:
    sys.exit("mode: carve | ink | flat | paper")
save(out, args[2])
