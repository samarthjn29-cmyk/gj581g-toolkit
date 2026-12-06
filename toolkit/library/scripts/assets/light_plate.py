#!/usr/bin/env python3
"""Coloured lights on a real wall texture, physically correct additive mixing (Sam, 6 Dec 2026, act 3 shots G2, I, J, B).
  python3 scripts/assets/light_plate.py three  OUT.mp4 [--sec 8]    red, green and violet pools fade up one at a time and overlap
  python3 scripts/assets/light_plate.py yellow OUT.mp4 [--sec 8]    red and green pools slide together; the overlap reads yellow
Each light is an irradiance pool on the wall's own albedo (a Texturelabs concrete); pools add in LINEAR light, then a soft roll-off and sRGB.
Also writes OUT.png (the settled frame). The pools are light, not drawn shapes: the wall's grain shows through them."""
import argparse, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *

AMB = {"three": 0.22, "yellow": 0.22, "match": 0.22, "wall": 0.42}   # ambient room light: the three-lights wall keeps its cracks readable at the frame edge (plain-ground check, 6 Dec 2026)
RELIEF = {"three": 2.0, "yellow": 2.0, "match": 2.0, "wall": 1.8}   # the wall reads as a wall in every plate (frame-fill and plain-ground, Gate 2 6 Dec 2026)   # stronger wall relief for the three-lights wall
LIGHTS = {"red": (1.0, 0.07, 0.04), "green": (0.05, 0.85, 0.12), "violet": (0.30, 0.06, 1.0)}

def pool(cx, cy, r, soft=3.2):
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(x - cx, y - cy) / r
    return (np.exp(-(d ** soft))).astype(np.float32)[..., None]   # near-flat core, soft edge: a torch on a wall

def render(kind, sec, out, smooth=False):
    wall = texture("Texturelabs_Concrete_198M.jpg", gain=1.0)
    l = wall.mean(axis=2, keepdims=True); l = (l - l.min()) / (l.max() - l.min())
    rel = RELIEF.get(kind, 0.42); albedo = (0.30 + 0.42 * l + (rel - 0.42) * (l - l.mean())) * np.array([0.93, 0.92, 0.90], np.float32)
    if smooth: albedo = smooth_wall()   # --smooth: a plain painted wall in a dark room (blind panel 6 Dec 2026)     # a warm-grey wall, relief from the texture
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
        elif kind == "match":
            # act 3 shot M: red + green light (left) and one yellow light (right) on the same wall; they swap sides near the end.
            # both pools carry the SAME linear colour (the sum of the two lights), so there is no seam: the screen-made yellow of Sam's 6 Dec 2026 call
            on = ease(t / 0.14); m = ease((t - 0.74) / 0.2); yel = np.array(LIGHTS["red"], np.float32) + np.array(LIGHTS["green"], np.float32)
            xa, xb = 640 + (1280 - 640) * m, 1280 + (640 - 1280) * m
            E = on * (pool(xa - 14, 520, 290) * np.array(LIGHTS["red"], np.float32) + pool(xa + 14, 520, 290) * np.array(LIGHTS["green"], np.float32)) + on * pool(xb, 520, 290) * yel
        elif kind == "wall":
            E = np.zeros((H, W, 1), np.float32)   # the same wall with the room light on and no coloured light: act 3 B, emoji stickers on it
        else:
            on = ease(t / 0.2); m = ease((t - 0.35) / 0.4)
            E = (on * pool(600 + (840 - 600) * m, 520, 300) * np.array(LIGHTS["red"], np.float32)
                 + on * pool(1320 + (1080 - 1320) * m, 520, 300) * np.array(LIGHTS["green"], np.float32))
        img = albedo * ((0.06 if smooth else AMB.get(kind, 0.05)) + 1.5 * E)               # a dim room: the wall is nearly dark until a light reaches it
        img = soft_tonemap(img * vig) + grain(img.shape, 0.006, f)
        v.write(img)
        if f == n - 1: to_png(img, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))  # never beside the video in public/ (registry guard, 6 Dec 2026)
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["three", "yellow", "match", "wall"]); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=8); ap.add_argument("--smooth", action="store_true")
    a = ap.parse_args()
    if a.kind == "wall" and a.out.endswith(".png"):   # one still: render one frame and keep the settled PNG as the output
        render("wall", 1 / FPS * 2, "/tmp/wall_tmp.mp4"); import shutil; shutil.copy("/tmp/wall_tmp_settled.png", a.out)
    else: render(a.kind, a.sec, a.out, a.smooth)
