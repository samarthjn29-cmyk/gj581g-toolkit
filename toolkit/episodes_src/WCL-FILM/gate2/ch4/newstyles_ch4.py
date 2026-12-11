# colour-dot plates (Sam, 11 Dec 2026). The railway blueprint was rejected and is not kept.
import numpy as np
from PIL import Image, ImageDraw
import doc_test as T
W, H = 1920, 1080
FIG = [(212, 92, 58), (228, 124, 74), (196, 78, 64), (224, 146, 92), (204, 108, 52)]      # reds/oranges
GRD = [(140, 152, 70), (118, 140, 84), (164, 162, 88), (102, 128, 72), (150, 170, 100)]  # olives/greens, matched lightness
_DOTS = {}


def dot_layout(seed, R=460, n_try=90000, sc=1.0):
    if (seed, sc) in _DOTS: return _DOTS[(seed, sc)]
    n_try = int(n_try / sc ** 2)
    rng = np.random.default_rng(seed[0] if isinstance(seed, tuple) else seed); pts = []
    grid = {}
    def ok(x, y, r):
        gx, gy = int(x // 50), int(y // 50)
        for i in range(gx - 1, gx + 2):
            for j in range(gy - 1, gy + 2):
                for (px, py, pr) in grid.get((i, j), ()):
                    if (px - x) ** 2 + (py - y) ** 2 < (pr + r + 3) ** 2: return False
        return True
    for k in range(n_try):
        r = (17 - 11 * (k / n_try) ** 0.5 + rng.uniform(-1.5, 1.5)) * sc
        a, rr = rng.uniform(0, 2 * np.pi), R * np.sqrt(rng.uniform(0, 1))
        x, y = rr * np.cos(a), rr * np.sin(a)
        if rr + r > R: continue
        if ok(x, y, r):
            pts.append((x, y, r)); grid.setdefault((int(x // 50), int(y // 50)), []).append((x, y, r))
    order = rng.permutation(len(pts)); col = rng.integers(0, 5, len(pts)); sh = rng.uniform(-14, 14, len(pts))
    _DOTS[(seed, sc)] = (pts, order, col, sh); return _DOTS[(seed, sc)]


def dot_plate(mask_fn, t, seed=3, cx=960, cy=540, R=460, build=1.6, fig_on=1.0, label="PLATE", cap=None, spin=0.0, sc=1.0):
    """a colour-vision-test plate: dots pop in over `build` s; dots whose centre falls inside mask_fn(x,y) take the figure palette"""
    pts, order, col, sh = dot_layout((seed, R), R, sc=sc)
    g = T._ground(); d = ImageDraw.Draw(g)
    d.ellipse((cx - R - 26, cy - R - 26, cx + R + 26, cy + R + 26), fill=(236, 228, 210))      # the plate's paper disc
    n = len(pts); shown = int(n * min(1.0, max(0.0, t / build)) ** 0.8)
    rank = np.empty(n, int); rank[order] = np.arange(n)
    ca, sa = np.cos(spin * t), np.sin(spin * t)
    for i, (x0, y0, r) in enumerate(pts):
        if rank[i] >= shown: continue
        x, y = x0 * ca - y0 * sa, x0 * sa + y0 * ca
        inside = mask_fn(cx + x, cy + y) and fig_on > 0.5
        c = (FIG if inside else GRD)[col[i]]; s = sh[i] + 6 * np.sin(t * 1.7 + i)                 # each dot breathes a little
        c = tuple(int(np.clip(v + s, 0, 255)) for v in c)
        rr = r * (0.96 + 0.04 * np.sin(t * 2.3 + i * 0.7))
        d.ellipse((cx + x - rr, cy + y - rr, cx + x + rr, cy + y + rr), fill=c)
    if label: d.text((cx, 1000), label, font=T.F("mono", 24), fill=(200, 190, 170), anchor="mm")
    return g
