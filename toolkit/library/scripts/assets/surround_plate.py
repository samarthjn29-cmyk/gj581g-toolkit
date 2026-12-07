#!/usr/bin/env python3
"""The surround effect on real paper (act 3 shot U): the same grey square on a warm card and a blue card; a strip of that grey slides across both.
  python3 scripts/assets/surround_plate.py OUT.mp4 [--sec 12]
The two squares are the SAME linear grey. The strip joins them so the eye can see it. Paper relief comes from the Texturelabs paper scans."""
import argparse, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *

NEUTRAL = None
def render(out, sec):
    paper = texture("Texturelabs_Paper_367M.jpg")
    desk = tint_texture(texture("Texturelabs_Concrete_197M.jpg"), "#6b6258", 0.5, 1.0) * 0.45
    left = tint_texture(paper, "#d9964a", 0.58, 1.0); right = tint_texture(paper, "#7fa6d6", 0.58, 1.0)
    G = srgb2lin(np.array([0.50, 0.50, 0.50], np.float32))                      # the one grey
    y, x = np.mgrid[0:H, 0:W].astype(np.float32); vig = vignette(0.4)
    def box(x0, y0, x1, y1, feather=1.2): return (np.clip((x - x0) / feather, 0, 1) * np.clip((x1 - x) / feather, 0, 1) * np.clip((y - y0) / feather, 0, 1) * np.clip((y1 - y) / feather, 0, 1))[..., None]
    cardL, cardR = box(150, 190, 940, 890), box(980, 190, 1770, 890)           # two cards, a thin gap
    sqL, sqR = box(445, 440, 645, 640), box(1275, 440, 1475, 640)
    n = int(sec * FPS); v = VideoOut(out)
    for f in range(n):
        t = f / FPS
        base = NEUTRAL if NEUTRAL is not None else desk
        shadow = 1 - 0.35 * np.clip(box(160, 205, 950, 905, 40) + box(990, 205, 1780, 905, 40), 0, 1)
        img = base * shadow
        img = img * (1 - cardL) + left * cardL; img = img * (1 - cardR) + right * cardR
        img = img * (1 - sqL) + G * sqL; img = img * (1 - sqR) + G * sqR
        # the strip: same grey, 60 px tall, grows from the left square's left edge to the right square's right edge between 4 s and 8 s
        k = ease((t - 4.0) / 4.0); xe = 445 + (1475 - 445) * k
        strip = box(445, 500, xe, 580, 1.2) * (1 if t > 4.0 else 0)
        img = img * (1 - strip) + G * strip
        img = soft_tonemap(img * (1.0 if NEUTRAL is not None else vig) * 1.05) + grain(img.shape, 0.005, f)
        v.write(img)
        if f == n - 1: to_png(img, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))  # never beside the video in public/ (registry guard, 6 Dec 2026)
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=12); ap.add_argument("--neutral", action="store_true", help="cards on a flat neutral near-black, no desk (Vox Color names; 7 Dec 2026)"); a = ap.parse_args()
    if a.neutral: NEUTRAL = srgb2lin(np.full((H, W, 3), 26 / 255, np.float32))
    render(a.out, a.sec)
