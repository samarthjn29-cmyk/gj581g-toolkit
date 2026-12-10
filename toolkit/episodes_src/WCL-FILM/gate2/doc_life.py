"""WCL-FILM secondary motion kit (Sam, 10 Dec 2026: "bring in more visual effects or more objects on some of the frames as
the objects on some frames just sit idle which looks weird"). Measured first: 48% of chapters 2-3 had nothing visibly
moving for 0.5 s or more; the held diagram builds sat still for up to 9.5 s. Every device here is one helper used
everywhere (harmony rule "one of each thing"), drawn in the film's own light (cream, the riso drums), never a new look.

- pulses(): light travelling along the drawn rays (what a diagram of light is about: it moves). White-cream pulses,
  soft, about 300 px/s, on every ray a diagram has printed (ch23_diagrams records its rays in RAYS).
- motes(): dust turning slowly in a beam of light (Newton's dark room).
- glint(): a soft band of light sweeping once across glass or metal (watch-glass, jar, prism), every few seconds.
- sway(): an object held in a hand turns a little (the eye-cup), about its own centre.
All work on a PIL RGB frame and return one; all are pure functions of time, so a resumed render matches."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter

W, H = 1920, 1080
CREAM = (246, 238, 220)


def _screen(base, over, a):
    b = np.asarray(base, np.float32) / 255; o = np.asarray(over, np.float32) / 255
    a = np.asarray(a, np.float32); a = a[..., None] if a.ndim == 2 else a
    out = 1 - (1 - b) * (1 - o * a)
    return Image.fromarray((out * 255).clip(0, 255).astype(np.uint8))


def pulses(im, segs, t, speed=320.0, gap=1150.0, length=240.0, strength=0.75, min_w=4):
    """segs: (x0, y0, x1, y1, w) of rays as drawn now; a train of soft pulses runs from (x0, y0) to (x1, y1)"""
    if not segs: return im
    s = 2; L = Image.new("L", (W // s, H // s), 0); d = ImageDraw.Draw(L)
    for (x0, y0, x1, y1, w) in segs:
        if w < min_w: continue
        dx, dy = x1 - x0, y1 - y0; n = float(np.hypot(dx, dy))
        if n < 40: continue
        ux, uy = dx / n, dy / n; off = (t * speed + 37.0 * (x0 + 3 * y0) / 97.0) % gap
        p = off
        while p < n:
            a_, b_ = max(0.0, p - length), min(n, p)
            if b_ > a_:
                d.line(((x0 + ux * a_) / s, (y0 + uy * a_) / s, (x0 + ux * b_) / s, (y0 + uy * b_) / s), fill=255, width=max(3, int(w * 1.05 / s)))
            p += gap
    L = L.filter(ImageFilter.GaussianBlur(9)).resize((W, H), Image.BILINEAR)              # v3 (review 10 Dec): one soft swell per ray, staggered,
    a = np.asarray(L, np.float32) / 255 * strength                                        # in the ray's own colour lifted toward cream, never white dashes
    base = np.asarray(im.convert("RGB"), np.float32)
    over = Image.fromarray((base * 0.55 + np.array(CREAM, np.float32) * 0.45).clip(0, 255).astype(np.uint8))
    return _screen(im.convert("RGB"), over, a)


def motes(im, poly, t, n=170, seed=3, strength=0.95):
    """dust in a beam: particles inside polygon `poly` (a list of points) drift slowly and twinkle"""
    rng = np.random.default_rng(seed); m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
    mask = np.asarray(m) > 0; ys, xs = np.nonzero(mask)
    if len(xs) == 0: return im
    k = rng.integers(0, len(xs), n); bx, by = xs[k].astype(float), ys[k].astype(float)
    ph = rng.uniform(0, 2 * np.pi, n); sp = rng.uniform(6, 18, n); sz = rng.uniform(2.5, 5.5, n)
    px = bx + 30 * np.sin(t * 0.35 + ph) + sp * 0.4 * t % 40; py = by + 22 * np.cos(t * 0.27 + ph * 1.3) - sp * 0.3 * t % 30
    L = Image.new("L", (W, H), 0); d = ImageDraw.Draw(L)
    for x, y, r, p in zip(px, py, sz, ph):
        xi, yi = int(x), int(y)
        if 0 <= xi < W and 0 <= yi < H and mask[yi, xi]:
            v = int(255 * (0.45 + 0.55 * (0.5 + 0.5 * np.sin(t * 1.7 + p))))
            d.ellipse((x - r, y - r, x + r, y + r), fill=v)
    a = np.asarray(L.filter(ImageFilter.GaussianBlur(1.2)), np.float32) / 255 * strength
    return _screen(im, Image.new("RGB", (W, H), CREAM), a)


def glint(im, *a, **k):
    """RETIRED (Sam, 10 Dec 2026: "I don't like ... that diagonal flashing of light on the images ... Don't do it going forward.").
    Kept as a no-op so old shot code still runs; doc-gate.sh D24 fails if it ever draws anything again."""
    return im


def _old_glint(im, box, t, period=3.0, width=150, strength=0.62, phase=0.0, lit_only=True):
    """a soft diagonal band of light sweeps once across `box` (x0, y0, x1, y1) every `period` s (on the lit parts only)"""
    x0, y0, x1, y1 = box; u = ((t + phase) % period) / 1.2                          # the sweep takes 1.2 s, then rests
    if u > 1: return im
    yy, xx = np.mgrid[y0:y1, x0:x1].astype(np.float32)
    c = (x0 - (y1 - y0)) + u * ((x1 - x0) + 2 * (y1 - y0)); dist = (xx + (yy - y0)) - c
    band = np.exp(-(dist / width) ** 2) * np.sin(np.pi * u) * strength
    a = np.asarray(im, np.float32); reg = a[y0:y1, x0:x1]
    if lit_only: band = band * np.clip((reg.mean(-1) - 90) / 80, 0, 1)
    a[y0:y1, x0:x1] = 255 - (255 - reg) * (1 - band[..., None])
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def sway(im, t, centre, deg=1.6, period=7.0, bg=None):
    """an object held in a hand turns a little about its centre (rotation of the object, not the camera)"""
    a = deg * np.sin(2 * np.pi * t / period)
    return im.rotate(a, resample=Image.BICUBIC, center=centre, fillcolor=bg or (20, 18, 16))
