"""WCL-FILM art styles v3 (Sam, 10 Dec 2026: "apply new art style of cyanotype, cut paper collage and hand colouring").
Each style is a treatment of material the film already uses, on the film's paper and grain (see styles/ART_STYLE_TEST_2026-12-10.md):

  cyanotype   Newton's optics: the optics diagrams and Newton's plates (chapter 2, and D19 'in Newton's terms').
              Prussian-blue ground, the lit lines left as white paper, the story's colours (spectrum, flower pink) overprinted.
  collage     people and place beats: real archive pieces cut out with a paper margin, torn edge, real shadow, arriving one by one.
  hand-colour period watercolour washes over an engraving's own line, laid by hand-drawn regions (never a filter over all).
"""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter

W, H = 1920, 1080
_rng = np.random.default_rng(11)
PRUSSIAN = np.array((22, 58, 104), np.float32)
CREAMW = np.array((236, 232, 218), np.float32)


def _noise(sig, seed):
    r = np.random.default_rng(seed); n = gaussian_filter(r.normal(0, 1, (H, W)), sig); return (n / n.std()).astype(np.float32)


# fixed per film: an uneven coating, paper tooth, and the brushed edge of the sensitised sheet (computed once)
_BLOT = _noise(40, 21) * 0.06 + _noise(0.8, 22) * 0.035
_yy, _xx = np.mgrid[:H, :W]
_e = np.minimum.reduce([_xx, W - 1 - _xx, _yy, H - 1 - _yy]).astype(np.float32)
_EDGE = np.clip((_e - 30 - 9 * _noise(5, 23) - 6 * _noise(1.5, 24)) / 10, 0, 1)[..., None].astype(np.float32)
del _yy, _xx, _e


def cyan(im, keep_colour=True, edge=True, negative=False, sat0=0.12):
    """a frame as a cyanotype: light = paper left white, dark = Prussian blue; saturated story colours overprint.
    negative=True for a printed plate (dark lines on paper): contact-printed, its lines come out white on blue"""
    rgb = np.asarray(im.convert("RGB"), np.float32)
    a = rgb.mean(-1) / 255
    if negative: a = 1 - a
    a = np.clip((a - 0.15) / 0.7, 0, 1) ** 0.9
    a = np.clip(a + _BLOT, 0, 1)[..., None]
    out = PRUSSIAN * (1 - a) + CREAMW * a
    if keep_colour:
        sat = (rgb.max(-1) - rgb.min(-1)) / 255
        m = gaussian_filter(np.clip((sat - sat0) / 0.16, 0, 1), 1.2)[..., None].astype(np.float32)
        out = out * (1 - m) + rgb * m
    if edge: out = out * _EDGE + CREAMW * (1 - _EDGE)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def inset(im, k=0.93, pad=14):
    """the picture sits inside the coated sheet, so the sheet's edge never eats a label or the shutter"""
    w, h = int(W * k), int(H * k); c = Image.new("RGB", (W, H), (pad, pad, pad))
    c.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), ((W - w) // 2, (H - h) // 2)); return c


def cy(fn, k=0.9, **kw):
    """wrap a shot renderer so every frame prints as a cyanotype"""
    pad = 240 if kw.get("negative") else 14
    return lambda t, d: cyan(inset(fn(t, d), k, pad) if k < 1 else fn(t, d), **kw)


# ---------------------------------------------------------------- hand colouring
def mask_poly(size, pts, blur=6):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).polygon([tuple(p) for p in pts], fill=255)
    return gaussian_filter(np.asarray(m, np.float32) / 255, blur)


def mask_ellipse(size, box, blur=6):
    m = Image.new("L", size, 0); ImageDraw.Draw(m).ellipse(box, fill=255)
    return gaussian_filter(np.asarray(m, np.float32) / 255, blur)


def wash(im, regions, strength=0.62, seed=5):
    """regions: [(mask (h, w) 0..1, colour)]; the wash pools at its edges and the engraved line stays on top"""
    base = np.asarray(im.convert("RGB"), np.float32) / 255; h, w = base.shape[:2]
    L = base.mean(-1, keepdims=True); out = base.copy(); r = np.random.default_rng(seed)
    ink = None
    for k, reg in enumerate(regions):
        m, col = reg[0], reg[1]
        if len(reg) > 2 and reg[2] == "ink":                                                     # v3 review: a coat wash follows the engraved hatching,
            if ink is None: ink = np.clip(gaussian_filter(1 - L[..., 0], 9) * 3.2 - 0.25, 0, 1)   # so its edge is the drawing's edge, not a polygon
            m = m * ink
        mm = m * (0.85 + 0.3 * gaussian_filter(r.normal(0, 1, (h, w)), 10))
        rim = np.clip(gaussian_filter(m, 2) - gaussian_filter(m, 9), 0, 1) * 1.6                   # pigment pools at the edge
        kk = np.clip(mm + rim * 0.5, 0, 1)[..., None] * strength
        tint = np.asarray(col, np.float32) / 255
        out = out * (1 - kk) + (tint * np.clip(L * 1.12, 0, 1)) * kk                              # multiply-like: lines stay dark
    return Image.fromarray((out * 255).clip(0, 255).astype(np.uint8))


# ---------------------------------------------------------------- cut-paper collage
def piece(img, h, rot=0.0, border=14, torn="bottom", seed=1, shadow=True):
    """an archive piece cut out with a paper margin, one torn edge, and its own drop shadow baked in (RGBA)"""
    im = img.convert("RGB"); im = im.resize((max(1, int(im.width * h / im.height)), h), Image.LANCZOS)
    pw, ph = im.width + 2 * border, im.height + 2 * border
    p = Image.new("RGBA", (pw, ph), (238, 230, 212, 255)); p.paste(im, (border, border))
    a = np.full((ph, pw), 255, np.uint8); r = np.random.default_rng(seed)
    if torn in ("bottom", "both"):
        prof = (gaussian_filter(r.normal(0, 1, pw), 3) * 6 + 9).astype(int).clip(2, 30)
        for x in range(pw): a[ph - prof[x]:, x] = 0
    if torn in ("top", "both"):
        prof = (gaussian_filter(r.normal(0, 1, pw), 3) * 6 + 9).astype(int).clip(2, 30)
        for x in range(pw): a[:prof[x], x] = 0
    p.putalpha(Image.fromarray(a)); p = p.rotate(rot, expand=True, resample=Image.BICUBIC)
    if not shadow: return p
    pad = 40; c = Image.new("RGBA", (p.width + 2 * pad, p.height + 2 * pad), (0, 0, 0, 0))
    sh = Image.new("RGBA", p.size, (0, 0, 0, 0)); sh.putalpha(p.split()[-1].point(lambda v: int(v * 0.62)))
    sh = sh.filter(ImageFilter.GaussianBlur(13)); c.alpha_composite(sh, (pad + 12, pad + 18)); c.alpha_composite(p, (pad, pad))
    return c
