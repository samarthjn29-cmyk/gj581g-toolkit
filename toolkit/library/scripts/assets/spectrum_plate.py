#!/usr/bin/env python3
"""A made solar-spectrum plate with the Fraunhofer lines at their real wavelengths (Sam, 6 Dec 2026: gather or make; fallback when no open photo of the spectrum can be fetched).
  python3 scripts/assets/spectrum_plate.py OUT.png            1920x1080, x = wavelength 390-700 nm (6.19 px per nm), so labels can sit on the lines
Colour comes from the CIE 1931 colour-matching functions (Wyman, Sloan & Shirley 2013 analytic fit) in linear light; the dark lines are the named Fraunhofer lines
(K 393.4, H 396.8, G 430.8, F 486.1, b 518.4, E 527.0, D 589.0/589.6, C 656.3, B 686.7 nm), widths exaggerated to be seen. Grain and a slit-edge falloff only: no invented lines."""
import os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *
L0, L1 = 390.0, 700.0
LINES = {"K": (393.4, 2.2, 0.85), "H": (396.8, 2.2, 0.85), "G": (430.8, 1.8, 0.7), "F": (486.1, 2.2, 0.8), "b": (518.4, 2.4, 0.7), "E": (527.0, 1.6, 0.55),
         "D1": (589.6, 1.3, 0.85), "D2": (589.0, 1.3, 0.85), "C": (656.3, 2.2, 0.8), "B": (686.7, 2.0, 0.75)}
def g(x, mu, s1, s2): t = (x - mu) / np.where(x < mu, s1, s2); return np.exp(-0.5 * t * t)
def cmf(l):
    x = 1.056 * g(l, 599.8, 37.9, 31.0) + 0.362 * g(l, 442.0, 16.0, 26.7) - 0.065 * g(l, 501.1, 20.4, 26.2)
    y = 0.821 * g(l, 568.8, 46.9, 40.5) + 0.286 * g(l, 530.9, 16.3, 31.1)
    z = 1.217 * g(l, 437.0, 11.8, 36.0) + 0.681 * g(l, 459.0, 26.0, 13.8)
    return x, y, z
def render(out, wall=False, smooth=False):
    l = L0 + np.arange(W) / (W - 1) * (L1 - L0); x, y, z = cmf(l)
    M = np.array([[3.2406, -1.5372, -0.4986], [-0.9689, 1.8758, 0.0415], [0.0557, -0.2040, 1.0570]], np.float32)
    rgb = np.clip(np.stack([x, y, z], 1) @ M.T, 0, None)                      # linear sRGB of each wavelength
    rgb = rgb / rgb.max(); edge = np.clip(np.minimum(l - 392, 698 - l) / 22, 0, 1)[:, None] ** 1.2; rgb = rgb * (0.25 + 0.75 * edge)   # eye sensitivity falls at both ends
    sun = (1.0 - 0.18 * ((l - 520) / 180) ** 2)[:, None]; rgb = rgb * sun
    for nm, (c, w, d) in LINES.items(): rgb = rgb * (1 - d * np.exp(-0.5 * ((l - c) / (w / 2.355 * 1.0 + 0.001)) ** 2))[:, None]
    img = np.repeat(rgb[None, :, :], H, axis=0).astype(np.float32)
    if wall:   # the spectrum cast by a prism onto the cracked wall of the light plates (WCL-E02 act 3 Q2; the bare band read SPARSE)
        w = texture("Texturelabs_Concrete_198M.jpg"); lw = w.mean(axis=2, keepdims=True); lw = (lw - lw.min()) / (lw.max() - lw.min())
        alb = np.clip(0.30 + 0.42 * lw + 1.38 * (lw - lw.mean()), 0.02, 1) * np.array([0.93, 0.92, 0.90], np.float32)
        if smooth: alb = smooth_wall()   # --smooth: a plain painted wall (blind panel 6 Dec 2026)
        yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None, None]; band = np.exp(-(np.abs(yy / 0.42) ** 6))
        img = alb * ((0.05 if smooth else 0.16) + 2.2 * img * band) * vignette(0.45)
        img = soft_tonemap(img) + grain(img.shape, 0.006, 1); to_png(img, out); log("wrote", out); return
    yy = np.linspace(-1, 1, H, dtype=np.float32)[:, None, None]; img = img * (1 - 0.55 * np.abs(yy) ** 3.0) + 0.012           # slit-edge falloff, a little scatter
    tex = texture("Texturelabs_Grunge_353M.jpg", mono=True); img = img * (0.93 + 0.14 * tex)                       # film/sensor mottling from a registered texture
    img = soft_tonemap(img * 0.95) + grain(img.shape, 0.006, 1); to_png(img, out); log("wrote", out)
if __name__ == "__main__": render(sys.argv[1], wall="--wall" in sys.argv, smooth="--smooth" in sys.argv)
