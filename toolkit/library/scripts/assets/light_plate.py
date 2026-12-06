#!/usr/bin/env python3
"""Coloured lights on a real wall texture, physically correct additive mixing (Sam, 6 Dec 2026, act 3 shots G2, I, J, B).
  python3 scripts/assets/light_plate.py three  OUT.mp4 [--sec 8]    red, green and violet pools fade up one at a time and overlap
  python3 scripts/assets/light_plate.py yellow OUT.mp4 [--sec 8]    red and green pools slide together; the overlap reads yellow
Each light is an irradiance pool on the wall's own albedo (a Texturelabs concrete); pools add in LINEAR light, then a soft roll-off and sRGB.
Also writes OUT.png (the settled frame). The pools are light, not drawn shapes: the wall's grain shows through them."""
import argparse, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *

LIGHTS = {"red": (1.0, 0.07, 0.04), "green": (0.05, 0.85, 0.12), "violet": (0.30, 0.06, 1.0)}

def pool(cx, cy, r, soft=3.2):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(x - cx, y - cy) / r
    return (np.exp(-(d ** soft))).astype(np.float32)[..., None]   # near-flat core, soft edge: a torch on a wall

def render(kind, sec, out):
    wall = texture("Texturelabs_Concrete_198M.jpg", gain=1.0)
    l = wall.mean(axis=2, keepdims=True); l = (l - l.min()) / (l.max() - l.min())
    albedo = (0.30 + 0.42 * l) * np.array([0.93, 0.92, 0.90], np.float32)     # a warm-grey wall, relief from the texture
    vig = vignette(0.45); n = int(sec * FPS); v = VideoOut(out)
    for f in range(n):
        t = f / (n - 1)
        if kind == "three":
            # violet in 0-0.25, red 0.18-0.43, green 0.36-0.6, then all three drift together to overlap (0.62-0.9)
            on = [ease((t - s) / 0.15) for s in (0.00, 0.18, 0.36)]
            m = ease((t - 0.62) / 0.28)
            pos = [((520 + (800 - 520) * m, 450 + (440 - 450) * m)), ((1400 + (1120 - 1400) * m, 450 + (440 - 450) * m)), ((960, 760 + (670 - 760) * m))]
            names = ["red", "green", "violet"]; order = [1, 2, 0]
            E = sum(on[order[i]] * pool(*pos[i], 300) * np.array(LIGHTS[names[i]], np.float32) for i in range(3))
        else:
            on = ease(t / 0.2); m = ease((t - 0.35) / 0.4)
            E = (on * pool(600 + (840 - 600) * m, 520, 300) * np.array(LIGHTS["red"], np.float32)
                 + on * pool(1320 + (1080 - 1320) * m, 520, 300) * np.array(LIGHTS["green"], np.float32))
        img = albedo * (0.05 + 1.5 * E)               # a dim room: the wall is nearly dark until a light reaches it
        img = soft_tonemap(img * vig) + grain(img.shape, 0.006, f)
        v.write(img)
        if f == n - 1: to_png(img, os.path.splitext(out)[0] + ".png")
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["three", "yellow"]); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=8)
    a = ap.parse_args(); render(a.kind, a.sec, a.out)
