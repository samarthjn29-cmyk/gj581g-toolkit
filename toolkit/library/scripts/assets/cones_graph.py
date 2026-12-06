#!/usr/bin/env python3
"""The three cone curves drawn with a marker on graph paper, from the REAL CVRL numbers (act 3 shots Q2 and Q3).
  python3 scripts/assets/cones_graph.py OUT.mp4 [--sec 12]      needs public/assets/data/cvrl_cones_2deg.json (run cvrl_cones.py first)
Graph paper is built on a Texturelabs paper scan (minor grid, bold every 5, a heavier axis). Curves are normalised to their own peak and revealed
S, then M, then L, left to right, as a marker line with a soft ink edge. No numbers on the axes: the labels are added in the shot."""
import argparse, json, os, sys; sys.path.insert(0, os.path.dirname(__file__))
from _common import *
from PIL import ImageDraw

def paper_grid():
    p = tint_texture(texture("Texturelabs_Paper_363M.jpg"), "#f1efe4", 0.80, 1.0)
    im = Image.fromarray((lin2srgb(p) * 255).astype(np.uint8)); d = ImageDraw.Draw(im, "RGBA"); step = 24
    for i in range(0, W + step, step): d.line([(i, 0), (i, H)], fill=(70, 150, 150, 70 if i // step % 5 else 120), width=1 if i // step % 5 else 2)
    for j in range(0, H + step, step): d.line([(0, j), (W, j)], fill=(70, 150, 150, 70 if j // step % 5 else 120), width=1 if j // step % 5 else 2)
    return im

def render(out, sec):
    D = json.load(open(os.path.join(LIB, "public/assets/data/cvrl_cones_2deg.json")))["rows"]
    rows = [r for r in D if 400 <= r[0] <= 700]; X0, X1, YB, YT = 240, 1680, 840, 240
    pk = [max(r[i] for r in rows) for i in (1, 2, 3)]
    pts = {k: [(X0 + (r[0] - 400) / 300 * (X1 - X0), YB - r[i] / pk[i - 1] * (YB - YT)) for r in rows] for k, i in (("L", 1), ("M", 2), ("S", 3))}
    ink = {"S": (46, 70, 200), "M": (30, 150, 70), "L": (205, 40, 35)}; order = [("L", 0.8, 4.2), ("M", 4.0, 7.4), ("S", 7.2, 10.6)]   # long, middle, short: the order the narration names them (6 Dec 2026)
    base = paper_grid(); n = int(sec * FPS); v = VideoOut(out); SS = 2
    axis = ImageDraw.Draw(base, "RGBA"); axis.line([(X0, YB), (X1 + 20, YB)], fill=(30, 30, 30, 230), width=5); axis.line([(X0, YB), (X0, YT - 30)], fill=(30, 30, 30, 230), width=5)
    for f in range(n):
        t = f / FPS; im = base.copy(); big = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
        for name, a, b in order:
            k = ease((t - a) / (b - a)); m = int(len(pts[name]) * k)
            if m >= 2:   # a soft wash under each curve: the colour carries the frame (colour gate, Gate 2 6 Dec 2026: the bare graph read FLAT)
                bd.polygon([(x * SS, y * SS) for x, y in pts[name][:m]] + [(pts[name][m - 1][0] * SS, YB * SS), (pts[name][0][0] * SS, YB * SS)], fill=ink[name] + (70,))
            if m >= 2: bd.line([(x * SS, y * SS) for x, y in pts[name][:m]], fill=ink[name] + (235,), width=11 * SS, joint="curve")
        layer = big.resize((W, H), Image.LANCZOS); im.paste(layer, (0, 0), layer)
        a = srgb2lin(np.asarray(im.convert("RGB"), np.float32) / 255)
        a = soft_tonemap(a * vignette(0.25)) + grain(a.shape, 0.004, f); v.write(a)
        if f == n - 1: to_png(a, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=12); a = ap.parse_args(); render(a.out, a.sec)
