#!/usr/bin/env python3
"""A two-colour sector disc spinning up on a desk until its colours blend (Newton / Maxwell disc; Young's own disc test, act 3 shots T and M).
  python3 scripts/assets/disc_spin.py OUT.mp4 [--sec 9] [--a red --b green]
Physically correct: every frame averages many sub-frame exposures in LINEAR light, as a camera shutter (or the eye) integrates a spinning disc,
so the blur is the area-weighted mix of the two paper colours, not a cross-fade."""
import argparse, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *

PAPER = {"red": (0.80, 0.11, 0.03), "green": (0.16, 0.58, 0.07), "blue": (0.05, 0.12, 0.70), "yellow": (0.85, 0.62, 0.04)}

def render(out, sec, ca, cb, sectors=12, radius=330, neutral=False):
    desk = tint_texture(texture("Texturelabs_Concrete_202M.jpg"), "#8a6a4a", 0.45, 1.0) * 0.55
    if neutral: desk = srgb2lin(np.full((H, W, 3), 26 / 255, np.float32))   # --neutral: the act's near-black graphic ground (Vox Color names; 7 Dec 2026)
    vig = 1.0 if neutral else vignette(0.5); cx, cy, R = 960, 540, radius
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); dx, dy = x - cx, y - cy; r = np.hypot(dx, dy); ang = np.arctan2(dy, dx)
    inside = np.clip((R - r) / 1.6, 0, 1)[..., None]                               # antialiased edge
    r2 = np.hypot(dx - 14, dy - 20)
    shadow = 1 - 0.5 * np.exp(-(np.clip(r2 - R, 0, None) / 38) ** 1.4)[..., None]       # a soft contact shadow, lamp upper left
    ring = np.clip(1 - np.abs(r - (R - 3)) / 2.4, 0, 1)[..., None] * 0.10          # a thin paper edge
    hub = np.clip((16 - r) / 1.4, 0, 1)[..., None]
    A, B = np.array(PAPER[ca], np.float32), np.array(PAPER[cb], np.float32)
    light = 0.95 + 0.12 * np.exp(-((x - 700) ** 2 + (y - 300) ** 2) / (2 * 700 ** 2))[..., None]   # a lamp from the upper left
    n = int(sec * FPS); v = VideoOut(out); theta = 0.0; shutter = 0.5; S = 28
    for f in range(n):
        t = f / FPS
        w = 0.0 if t < 1.0 else min(1.0, ease((t - 1.0) / 3.0)) * 2 * np.pi * 26      # rest 1 s, spin up over 3 s to 26 rev/s
        acc = np.zeros((H, W, 3), np.float32)
        for k in range(S):
            th = theta + w * (k / S) * shutter / FPS
            par = (np.floor(((ang - th) % (2 * np.pi)) / (2 * np.pi / sectors)).astype(np.int32) % 2)[..., None]
            acc += np.where(par == 0, A, B)
        disc = (acc / S) * light
        img = desk * shadow
        img = img * (1 - inside) + (disc * (1 - ring) + ring * 0.9) * inside
        img = img * (1 - hub) + hub * np.array([0.5, 0.5, 0.5], np.float32)
        img = soft_tonemap(img * vig) + grain(img.shape, 0.006, f)
        v.write(img); theta += w / FPS
        if f == n - 1: to_png(img, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))  # never beside the video in public/ (registry guard, 6 Dec 2026)
        if f == int(1.0 * FPS) - 1: to_png(img, os.path.splitext(out)[0] + "_rest.png")
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=9); ap.add_argument("--a", default="red"); ap.add_argument("--b", default="green"); ap.add_argument("--radius", type=int, default=330); ap.add_argument("--neutral", action="store_true")
    a = ap.parse_args(); render(a.out, a.sec, a.a, a.b, radius=a.radius, neutral=a.neutral)
