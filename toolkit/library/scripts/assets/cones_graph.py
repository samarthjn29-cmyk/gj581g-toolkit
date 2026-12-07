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

def dark_grid():
    """PolyMatter's chart ground: near-black navy, a faint grid (WCL-E02 act 3 blind panel, 6 Dec 2026: graph paper read as ours)"""
    im = Image.new("RGB", (W, H), (26, 26, 27)); d = ImageDraw.Draw(im, "RGBA"); step = 120  # neutral near-black graphic ground, as Vox Color names (#181818; Sam, 7 Dec 2026: 'Go ahead and do it')   # LOK-009 Warm Graphite canvas #2F2D2C: the episode's one made-graphic ground (look system, 7 Dec 2026; was navy (16,20,28))
    for i in range(0, W + step, step): d.line([(i, 0), (i, H)], fill=(255, 255, 255, 8), width=2)   # a barely-there grid (Vox charts: none or faint)
    for j in range(0, H + step, step): d.line([(0, j), (W, j)], fill=(255, 255, 255, 8), width=2)
    return im

def render(out, sec, wash=70, dark=False, read=None):
    D = json.load(open(os.path.join(LIB, "public/assets/data/cvrl_cones_2deg.json")))["rows"]
    rows = [r for r in D if 400 <= r[0] <= 700]; X0, X1, YB, YT = 240, 1680, 840, 240
    pk = [max(r[i] for r in rows) for i in (1, 2, 3)]
    pts = {k: [(X0 + (r[0] - 400) / 300 * (X1 - X0), YB - r[i] / pk[i - 1] * (YB - YT)) for r in rows] for k, i in (("L", 1), ("M", 2), ("S", 3))}
    ink = {"S": (46, 70, 200), "M": (30, 150, 70), "L": (205, 40, 35)}
    if dark: ink = {"S": (98, 140, 255), "M": (70, 214, 120), "L": (255, 96, 78)}; order = [("L", 0.8, 4.2), ("M", 4.0, 7.4), ("S", 7.2, 10.6)]   # long, middle, short: the order the narration names them (6 Dec 2026)
    base = dark_grid() if dark else paper_grid(); n = int(sec * FPS); SS = 2; ax = (200, 205, 215, 220) if dark else (30, 30, 30, 230)
    axis = ImageDraw.Draw(base, "RGBA"); axis.line([(X0, YB), (X1 + 20, YB)], fill=ax, width=5); axis.line([(X0, YB), (X0, YT - 30)], fill=ax, width=5)
    if read:   # one still: all three curves, a reading line at READ nm and a dot where it crosses each curve (act 3 S: the three numbers)
        big = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); bd = ImageDraw.Draw(big); xr = X0 + (read - 400) / 300 * (X1 - X0)
        for name in "LMS":
            bd.polygon([(x * SS, y * SS) for x, y in pts[name]] + [(pts[name][-1][0] * SS, YB * SS), (pts[name][0][0] * SS, YB * SS)], fill=ink[name] + (wash,))
            bd.line([(x * SS, y * SS) for x, y in pts[name]], fill=ink[name] + (235,), width=11 * SS, joint="curve")
        for yy in range(int(YT - 40), int(YB), 28): bd.line([(xr * SS, yy * SS), (xr * SS, (yy + 16) * SS)], fill=(240, 240, 240, 230), width=5 * SS)
        for name in "LMS":
            yv = float(np.interp(xr, [p_[0] for p_ in pts[name]], [p_[1] for p_ in pts[name]]))
            if yv < YB - 4: bd.ellipse([(xr - 17) * SS, (yv - 17) * SS, (xr + 17) * SS, (yv + 17) * SS], fill=ink[name] + (255,), outline=(255, 255, 255, 255), width=4 * SS)
        im = base.copy(); layer = big.resize((W, H), Image.LANCZOS); im.paste(layer, (0, 0), layer)
        a = srgb2lin(np.asarray(im.convert("RGB"), np.float32) / 255); a = soft_tonemap(a * vignette(0.2)) + grain(a.shape, 0.004, 0); to_png(a, out); log("wrote", out); return
    v = VideoOut(out)
    for f in range(n):
        t = f / FPS; im = base.copy(); big = Image.new("RGBA", (W * SS, H * SS), (0, 0, 0, 0)); bd = ImageDraw.Draw(big)
        for name, a, b in order:
            k = ease((t - a) / (b - a)); m = int(len(pts[name]) * k)
            if m >= 2:   # a soft wash under each curve: the colour carries the frame (colour gate, Gate 2 6 Dec 2026: the bare graph read FLAT)
                bd.polygon([(x * SS, y * SS) for x, y in pts[name][:m]] + [(pts[name][m - 1][0] * SS, YB * SS), (pts[name][0][0] * SS, YB * SS)], fill=ink[name] + (wash,))
            if m >= 2: bd.line([(x * SS, y * SS) for x, y in pts[name][:m]], fill=ink[name] + (235,), width=11 * SS, joint="curve")
        layer = big.resize((W, H), Image.LANCZOS); im.paste(layer, (0, 0), layer)
        a = srgb2lin(np.asarray(im.convert("RGB"), np.float32) / 255)
        a = soft_tonemap(a * vignette(0.25)) + grain(a.shape, 0.004, f); v.write(a)
        if f == n - 1: to_png(a, os.path.join("/tmp", os.path.splitext(os.path.basename(out))[0] + "_settled.png"))
    v.close(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("out"); ap.add_argument("--sec", type=float, default=12); ap.add_argument("--wash", type=int, default=70, help="alpha of the colour wash under each curve (130: Gate 2 resend 6 Dec 2026, the 70 wash still read FLAT)"); ap.add_argument("--dark", action="store_true"); ap.add_argument("--read", type=float, default=None, help="one PNG still read at this wavelength (nm)"); a = ap.parse_args(); render(a.out, a.sec, a.wash, a.dark, a.read)
