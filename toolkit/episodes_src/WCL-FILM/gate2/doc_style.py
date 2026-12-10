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


# ================================================================ five period/subject styles (Sam, 10 Dec 2026:
# "Let's focus on using other styles which you have chosen"); study: styles/JOINER_AND_MODERN_STYLES_2026-12-10.md
_yy2, _xx2 = np.mgrid[:H, :W]


def _ground():
    import doc_test as T
    return np.asarray(T._ground().convert("RGB"), np.float32)


def lantern(content, t=0.0, warm=(255, 214, 150), r=420, cx=960, cy=500, wall=None):
    """MAGIC LANTERN: a painted glass slide thrown by a flame onto a dark wall; the flame breathes (never a strobe)"""
    G = (_ground() if wall is None else wall) * 0.5
    fl = 1.0 + 0.035 * np.sin(t * 7.1) + 0.025 * np.sin(t * 11.3 + 1.0)
    sl = content.convert("RGB").resize((2 * r, 2 * r), Image.LANCZOS)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((cx - r, cy - r, cx + r, cy + r), fill=255)
    m = np.asarray(m.filter(ImageFilter.GaussianBlur(9)), np.float32)[..., None] / 255
    lay = Image.new("RGB", (W, H)); lay.paste(sl, (cx - r, cy - r))
    hot = np.exp(-((_xx2 - cx) ** 2 + (_yy2 - cy) ** 2) / (2 * (r * 0.8) ** 2))[..., None]
    L = np.asarray(lay, np.float32) * (np.array(warm, np.float32) / 255) * (0.74 + 0.36 * hot) * fl
    halo = gaussian_filter(m[..., 0], 44)[..., None] * np.array(warm, np.float32) * 0.16 * fl
    out = G * (1 - m) + L * m + halo
    ring = Image.new("L", (W, H), 0); ImageDraw.Draw(ring).ellipse((cx - r - 6, cy - r - 6, cx + r + 6, cy + r + 6), outline=255, width=14)
    rg = np.asarray(ring.filter(ImageFilter.GaussianBlur(4)), np.float32)[..., None] / 255
    out = out * (1 - rg * 0.85) + np.array((60, 45, 22), np.float32) * rg * 0.85
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def phena_disc(frames, R=510):
    """PHENAKISTOSCOPE (1830s): the disc, made once; turn it with .rotate"""
    D = Image.new("RGBA", (2 * R, 2 * R), (0, 0, 0, 0)); d = ImageDraw.Draw(D)
    d.ellipse((0, 0, 2 * R, 2 * R), fill=(236, 228, 208, 255)); d.ellipse((20, 20, 2 * R - 20, 2 * R - 20), outline=(40, 34, 30, 255), width=4)
    n = len(frames)
    for k, f in enumerate(frames):
        a = 2 * np.pi * k / n; fs = f.resize((220, 220), Image.LANCZOS).rotate(-np.degrees(a), expand=True, resample=Image.BICUBIC)
        D.alpha_composite(fs, (int(R + 0.62 * R * np.sin(a) - fs.width / 2), int(R - 0.62 * R * np.cos(a) - fs.height / 2)))
        sx, sy = R + 0.9 * R * np.sin(a + np.pi / n), R - 0.9 * R * np.cos(a + np.pi / n)
        d.polygon([(sx - 9, sy - 30), (sx + 9, sy - 30), (sx + 9, sy + 30), (sx - 9, sy + 30)], fill=(20, 18, 16, 255))
    d.ellipse((R - 26, R - 26, R + 26, R + 26), fill=(70, 52, 30, 255))
    return D


def phena(D, ang, cx=960, cy=540, ground=None):
    G = Image.fromarray(_ground().astype(np.uint8)).convert("RGBA") if ground is None else ground.convert("RGBA")
    Dr = D.rotate(ang, resample=Image.BICUBIC); R = D.width // 2
    sh = Image.new("RGBA", Dr.size, (0, 0, 0, 0)); sh.putalpha(Dr.split()[-1].point(lambda v: int(v * 0.6))); sh = sh.filter(ImageFilter.GaussianBlur(16))
    G.alpha_composite(sh, (cx - R + 14, cy - R + 20)); G.alpha_composite(Dr, (cx - R, cy - R)); return G.convert("RGB")


def theatre_layers(img, depth, cuts=(0.0, 0.33, 0.6, 1.01)):
    """TOY THEATRE: a period print cut into paper layers on its depth (far to near), each with its own shadow"""
    base = img.convert("RGBA"); out = []
    for k in range(len(cuts) - 1):
        m = gaussian_filter(((depth >= cuts[k]) & (depth < cuts[k + 1])).astype(np.float32), 1.2)
        L = base.copy(); L.putalpha(Image.fromarray((m * 255).astype(np.uint8))); out.append(L)
    return out


_PROS = None


def toy_theatre(layers, u, light=1.0):
    """u: 0..1 through the shot; the layers slide at different speeds, the house lights go down with light"""
    global _PROS
    G = Image.fromarray(_ground().astype(np.uint8)).convert("RGBA")
    for k, L in enumerate(layers):
        sc = 0.82 + 0.08 * k; Ls = L.resize((int(W * sc), int(H * sc)), Image.BILINEAR); dx = int((k - 1) * 90 * (u - 0.5))
        sh = Image.new("RGBA", Ls.size, (0, 0, 0, 0)); sh.putalpha(Ls.split()[-1].point(lambda v: int(v * 0.55))); sh = sh.filter(ImageFilter.GaussianBlur(14))
        ox, oy = (W - Ls.width) // 2 + dx, (H - Ls.height) // 2 + 40 + 30 * (2 - k)
        G.alpha_composite(sh, (ox + 10, oy + 12)); G.alpha_composite(Ls, (ox, oy))
    if light < 1: G = Image.fromarray((np.asarray(G, np.float32) * np.array([light, light, light, 1])).astype(np.uint8), "RGBA")
    if _PROS is None:
        P = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(P)
        for box in ((0, 0, W, 120), (0, 0, 150, H), (W - 150, 0, W, H)): d.rectangle(box, fill=(122, 32, 34, 255))
        d.rectangle((0, H - 90, W, H), fill=(60, 40, 26, 255))
        for x in range(150, W - 150, 60): d.pieslice((x, 80, x + 60, 160), 0, 180, fill=(122, 32, 34, 255))
        d.rectangle((140, 110, W - 140, H - 80), outline=(205, 170, 80, 255), width=8); _PROS = P
    G.alpha_composite(_PROS); return G.convert("RGB")


def separation(cut, u3, usum, label_font=None):
    """COLOUR SEPARATION in light (additive): a cut-out as the red, green and blue light it sends back, then their sum.
    u3: arrival of each of the three panels; usum: the sum"""
    import doc_test as T
    a = np.asarray(cut.convert("RGBA").resize((400, 400), Image.LANCZOS), np.float32); al = a[..., 3:4] / 255; rgb = a[..., :3] * al
    out = _ground().copy(); y0 = 300; inks = ((236, 74, 60), (96, 186, 96), (70, 120, 214))
    for k, col in enumerate(inks):
        if u3[k] <= 0: continue
        ch = rgb[..., k:k + 1] / 255 * np.array(col, np.float32); x0 = 80 + k * 440; y = int(y0 + 60 * (1 - u3[k]))
        out[y:y + 400, x0:x0 + 400] = out[y:y + 400, x0:x0 + 400] * (1 - al * u3[k]) + ch * u3[k]
    if usum > 0: x0 = 1400; out[y0 - 40:y0 + 360, x0:x0 + 400] = out[y0 - 40:y0 + 360, x0:x0 + 400] * (1 - al * usum) + rgb * usum
    o = Image.fromarray(out.clip(0, 255).astype(np.uint8)); d = ImageDraw.Draw(o); f = T.F("mono", 28)
    for k, nm in enumerate(("RED LIGHT", "GREEN LIGHT", "BLUE LIGHT")):
        if u3[k] > 0.5: d.text((80 + k * 440 + 200, y0 + 450), nm, font=f, fill=T.CREAM, anchor="mm")
        if k < 2 and u3[k + 1] > 0.5: d.text((80 + k * 440 + 420, y0 + 200), "+", font=T.F("mono", 48), fill=T.CREAM, anchor="mm")
    if usum > 0.5: d.text((1380, y0 + 160), "=", font=T.F("mono", 48), fill=T.CREAM, anchor="mm"); d.text((1600, y0 + 410), "WHAT REACHES YOU", font=f, fill=T.CREAM, anchor="mm")
    return o


def halftone(img, cell=14, inks=(((232, 64, 140), 15, 1.0), ((40, 170, 190), 75, 0.55)), invert=True):
    """HALFTONE plate in the riso inks: a photograph broken into printed dots on paper (made once; move it with the camera)"""
    a = np.asarray(img.convert("L").resize((W, H)), np.float32) / 255
    if invert: a = 1 - a
    out = np.full((H, W, 3), (238, 230, 212), np.float32)
    for col, ang, k in inks:
        th = np.radians(ang); u = _xx2 * np.cos(th) + _yy2 * np.sin(th); v = -_xx2 * np.sin(th) + _yy2 * np.cos(th)
        fu, fv = (u % cell) / cell - 0.5, (v % cell) / cell - 0.5; dist = np.sqrt(fu ** 2 + fv ** 2)
        ch = (1 - a) if k == 1.0 else (1 - gaussian_filter(a, 6)) * k
        dot = gaussian_filter((dist < np.sqrt(np.clip(ch, 0, 1)) * 0.62).astype(np.float32), 0.6)[..., None]
        out = out * (1 - dot * 0.85) + out * (np.array(col) / 255) * dot * 0.85
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))
