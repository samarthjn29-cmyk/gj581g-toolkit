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
usage: linocut.py carve|ink|flat IN.png OUT.png [--w 1920] [--seed 7] [--levels 0.32,0.62]
Ground: linocut.py paper OUT.png  (the cream paper alone, 1920x1080)."""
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


if mode == "paper":
    save(paper(1080, 1920), args[1]); sys.exit()
src = load(args[1]); h, w = src.shape[:2]
lum = (0.299 * src[..., 0] + 0.587 * src[..., 1] + 0.114 * src[..., 2]) / 255
out = paper(h, w)

if mode == "ink":
    # duotone: tone order kept exactly; ink density follows the picture's own darkness, paper grain shows through
    t = np.clip((lum - np.quantile(lum, 0.01)) / (np.quantile(lum, 0.99) - np.quantile(lum, 0.01) + 1e-6), 0, 1)
    d = (1 - t) ** 1.1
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
    cut = gouges(1 - tone * 0.85, h, w, spacing=13) & (ndi.distance_transform_edt(ink_m) > 10)
    ink_m = ink_texture(ink_m & ~cut, h, w)
    sf_m = ink_texture(sf_m, h, w)
    out[sf_m] = out[sf_m] * 0.15 + SAFF * 0.85
    out[ink_m] = out[ink_m] * 0.08 + INK * 0.92
else:
    sys.exit("mode: carve | ink | flat | paper")
save(out, args[2])
