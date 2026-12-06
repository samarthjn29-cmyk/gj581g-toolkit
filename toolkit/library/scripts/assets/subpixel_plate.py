#!/usr/bin/env python3
"""A phone screen under a macro lens: red, green and blue sub-pixels, physically lit (act 3 shot V_phone, 6 Dec 2026).
  python3 scripts/assets/subpixel_plate.py OUT.mp4 [--sec 14]
The screen first shows white (all three sub-pixels lit), then a yellow patch spreads from the centre: in it the blue
sub-pixels go dark and only red + green stay lit - the yellow you see on a phone is red and green light, nothing yellow.
Emission is added in LINEAR light with a bloom (light spilling in the cover glass), a slow focus breath, fine dust on the
glass from a registered Texturelabs grunge, and grain. Writes the settled frame to /tmp (never next to the video: an
unregistered PNG in public/ fails the registry guard, WCL-E02 act 3 Gate 2)."""
import argparse, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *
from scipy.ndimage import gaussian_filter

PITCH = 66                    # one pixel = three bars, at macro scale
BAR = (0.26, 0.74)            # bar width and height as a share of the pitch (the black matrix between them)
EMIT = {"r": (1.0, 0.04, 0.02), "g": (0.04, 0.9, 0.08), "b": (0.04, 0.10, 1.0)}

def blur(img, r):
    return gaussian_filter(img, sigma=(float(r), float(r), 0)).astype(np.float32)

def masks():
    y, x = np.mgrid[0:H, 0:W].astype(np.float32)
    # a slight tilt and barrel so it reads as a lens on glass, not a drawn grid
    cx, cy = (x - W / 2) / W, (y - H / 2) / H; k = 1 + 0.035 * (cx ** 2 + cy ** 2)
    xs, ys = (x - W / 2) * k + W / 2 + 0.03 * (y - H / 2), (y - H / 2) * k + H / 2
    fx, fy = (xs % PITCH) / PITCH, (ys % PITCH) / PITCH
    out = {}
    for i, c in enumerate("rgb"):
        lo = i / 3 + (1 / 3 - BAR[0]) / 2
        bx = np.clip(1 - np.abs((fx - lo - BAR[0] / 2) / (BAR[0] / 2)) ** 6, 0, 1)
        by = np.clip(1 - np.abs((fy - 0.5) / (BAR[1] / 2)) ** 4, 0, 1)
        out[c] = (bx * by).astype(np.float32)[..., None]
    return out, xs, ys

def render(sec, out):
    m, xs, ys = masks(); n = int(sec * FPS); v = VideoOut(out)
    dust = texture("Texturelabs_Grunge_353M.jpg", mono=True); dust = (dust - dust.min()) / (dust.max() - dust.min() + 1e-6)
    r = np.hypot((xs - W / 2) / (W / 2), (ys - H / 2) / (H / 2))[..., None]
    vig = vignette(0.4)
    for f in range(n):
        t = f / (n - 1)
        rad = 0.05 + 0.75 * ease((t - 0.18) / 0.5)           # the yellow patch spreads from the centre
        yel = np.clip((rad - r) / 0.22, 0, 1)                   # 1 inside the patch: blue off
        lvl = 0.85 * ease(t / 0.08)
        E = lvl * (m["r"] * np.array(EMIT["r"], np.float32) + m["g"] * np.array(EMIT["g"], np.float32)
                   + (1 - yel) * m["b"] * np.array(EMIT["b"], np.float32))
        focus = 2.4 + 1.0 * (0.5 + 0.5 * np.cos(2 * np.pi * t))   # a slow focus breath of the macro lens
        img = blur(E, focus) + 0.45 * blur(E, 12) + 0.25 * blur(E, 40)                 # sharp bars + bloom in the cover glass
        img = img * (0.92 + 0.08 * dust) + 0.012 * dust            # fine dust on the glass
        img = soft_tonemap(img * vig) + grain(img.shape, 0.008, f)
        v.write(img)
        if f == n - 1: to_png(img, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=14)
    a = ap.parse_args(); render(a.sec, a.out)
