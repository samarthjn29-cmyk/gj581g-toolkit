#!/usr/bin/env python3
"""THREE-TAXES style test (rulebook 0.8 step 2, 13 Dec 2026).
The same three beats rendered in four candidate looks, so only the look differs:
  A  place     Cambridge spires at sunset, seen from a window (c3-01), light leaving the stone
  B  room      the guitar in the corner; the lamp comes on (c1-30b)
  C  quote     Woolf, read and underlined word by word (c3-03)
usage: build_test.py LOOK OUTDIR      (LOOK = lamp | gouache | sketch | jacket)
"""
import sys, os, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter

W, H, FPS = 1920, 1080, 30
ROOT = os.path.dirname(os.path.abspath(__file__))
F = lambda n: os.path.join(ROOT, "fonts", n)
SRC = lambda n: os.path.join(ROOT, "src", n)
RNG = np.random.default_rng(7)
YY, XX = np.mgrid[:H, :W].astype(np.float32)
SHOTS = [("A", 3.6), ("B", 4.2), ("C", 6.9)]
QUOTE = "a woman must have money and a room of her own if she is to write fiction."
Q0, QW = 0.55, 0.36            # first word at 0.55 s into shot C, 160 wpm-ish per word


def ease(x):
    x = min(1.0, max(0.0, x)); return x * x * (3 - 2 * x)


def hexc(h):
    h = h.lstrip("#"); return np.array([int(h[i:i + 2], 16) for i in (0, 2, 4)], np.float32)


from functools import lru_cache


@lru_cache(maxsize=64)
def _noise(h, w, scale, seed=0, octaves=3):
    r = np.random.default_rng(seed); out = np.zeros((h, w), np.float32); amp = 1.0; tot = 0
    for o in range(octaves):
        s = max(2, int(scale / (2 ** o)))
        n = r.random((h // s + 2, w // s + 2)).astype(np.float32)
        out += cv2.resize(n, (w, h), interpolation=cv2.INTER_CUBIC) * amp; tot += amp; amp *= 0.5
    return out / tot


def noise(h, w, scale, seed=0, octaves=3):
    return _noise(int(h), int(w), scale, seed, octaves).copy()


def paper(base, tooth=10, seed=1, fibre=True):
    n = noise(H + 200, W + 200, 3, seed, 1) - 0.5
    g = base[None, None, :] * (1 + n[..., None] * tooth / 255 * 3)
    m = noise(H + 200, W + 200, 260, seed + 3, 3) - 0.5
    g = g * (1 + m[..., None] * 0.06)
    return np.clip(g, 0, 255)


# ---------------------------------------------------------------- source plates (shared by every look)
def cambridge():
    im = np.asarray(Image.open(SRC("cambridge_spires_benwicks_unsplash.jpg")).convert("RGB"), np.float32)
    h, w = im.shape[:2]; s = (H * 1.12) / h
    im = cv2.resize(im, (int(w * s), int(H * 1.12)), interpolation=cv2.INTER_AREA)
    x0 = int(im.shape[1] * 0.08); im = im[:, x0:x0 + int(W * 1.12)]
    r, g, b = im[..., 0], im[..., 1], im[..., 2]
    L = im.mean(-1); m1 = cv2.blur(L, (9, 9)); sd = np.sqrt(np.maximum(cv2.blur(L * L, (9, 9)) - m1 * m1, 0))
    sky = ((((b - r) >= 3) & ((r + g + b) > 330)) | ((sd < 2.2) & ((r + g + b) > 420) & (np.abs(r - b) < 25)))
    sky = cv2.morphologyEx(sky.astype(np.uint8), cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
    n, lab = cv2.connectedComponents(sky)
    top = np.unique(lab[:12, :]); keep = np.isin(lab, top[top > 0])
    bmask = (~keep).astype(np.uint8); n2, lab2 = cv2.connectedComponents(bmask)
    bot = np.unique(lab2[-12:, :]); bmask = np.isin(lab2, bot[bot > 0])            # drop stray islands in the sky
    a = cv2.GaussianBlur(bmask.astype(np.float32), (0, 0), 1.2)
    return im, a          # building alpha (sky = 0)


def guitar():
    g = Image.open(SRC("GuitareClassique5.png")).convert("RGBA")
    a = np.asarray(g)[..., 3]; cols = np.where(a.max(0) > 10)[0]
    gaps = np.where(np.diff(cols) > 20)[0]; xe = cols[gaps[0]] if len(gaps) else cols[-1]
    g = g.crop((cols[0], 0, xe + 4, g.height)); g = g.crop(g.getbbox())
    g = g.resize((int(g.width * 760 / g.height), 760), Image.LANCZOS)
    return np.asarray(g, np.float32)


def window_frame(col_frame, col_shadow):
    """a sash window seen from inside: left jamb, a mullion stub and the sill (foreground, z 0.8)"""
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    w2, h2 = im.size
    d.rectangle([-10, -10, 150, h2 + 10], fill=col_frame)               # jamb
    d.rectangle([150, -10, 168, h2 + 10], fill=col_shadow)              # its inner shadow
    d.rectangle([-10, h2 - 120, w2 + 10, h2 + 10], fill=col_frame)      # sill
    d.rectangle([168, h2 - 134, w2 + 10, h2 - 120], fill=col_shadow)
    return np.asarray(im, np.float32)


def room(look):
    """the corner of a room: two walls, floor, skirting, an empty frame; returns RGB plate + lamp geometry"""
    P = look.room_cols
    im = Image.new("RGB", (W, H), P["wallL"]); d = ImageDraw.Draw(im)
    seam = 1240; floor = 845
    d.polygon([(seam, 0), (W, 0), (W, floor - 70), (seam, floor)], fill=P["wallR"])
    d.polygon([(0, floor + 40), (seam, floor), (W, floor - 70), (W, H), (0, H)], fill=P["floor"])
    d.polygon([(0, floor + 10), (seam, floor - 22), (seam, floor), (0, floor + 40)], fill=P["skirt"])
    d.polygon([(seam, floor - 22), (W, floor - 88), (W, floor - 70), (seam, floor)], fill=P["skirt"])
    d.line([(seam, 0), (seam, floor)], fill=P["seam"], width=3)
    # an empty picture frame on the left wall (the film's "empty frames" motif)
    d.rectangle([760, 250, 1040, 470], outline=P["frame"], width=16)
    d.rectangle([776, 266, 1024, 454], fill=P["inframe"])
    # a window on the right wall: blue hour outside, so the lamp is the warm thing in the room
    win = [(1600, 150), (1850, 120), (1850, 520), (1600, 500)]
    d.polygon([(1590, 140), (1862, 106), (1862, 534), (1590, 510)], fill=P["frame"])
    d.polygon(win, fill=P["dusk"])
    d.polygon([(1600, 420), (1650, 405), (1680, 418), (1720, 395), (1760, 410), (1850, 388), (1850, 520), (1600, 500)], fill=P["roofs"])
    d.line([(1725, 135), (1725, 510)], fill=P["frame"], width=10); d.line([(1600, 325), (1850, 320)], fill=P["frame"], width=10)
    # a rug, and books stacked on the floor by the guitar
    d.ellipse([260, 905, 1150, 1060], fill=P["rug"])
    for i, (bw, c) in enumerate([(150, P["book1"]), (130, P["book2"]), (160, P["book3"])]):
        y = 900 - i * 28; d.rectangle([1090 - bw // 2, y - 28, 1090 + bw // 2, y], fill=c)
    a = np.asarray(im, np.float32)
    if look.name == "lamp":                                              # plaster and boards for the photographic look
        a = a * (1 + (noise(H, W, 40, 5, 3)[..., None] - 0.5) * 0.10)
        fl = YY > floor + (seam - XX) * 0.025
        boards = (np.sin(XX * 0.012 + YY * 0.11) * 0.5 + 0.5) * 0.10 + (noise(H, W, 6, 9, 2) - 0.5) * 0.10
        a[fl] = a[fl] * (1 + boards[fl][..., None] - 0.04)
    return np.clip(a, 0, 255), seam, floor


def lamp_shape(look):
    """a floor lamp (RGBA, its own plane) and the shade's mouth (where the light comes from)"""
    P = look.room_cols
    im = Image.new("RGBA", (420, 900), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([130, 860, 290, 892], fill=P["lampdark"])                  # base
    d.rectangle([205, 230, 215, 870], fill=P["lampdark"])                # stem
    d.polygon([(110, 230), (310, 230), (260, 70), (160, 70)], fill=P["shade"])
    d.line([(110, 230), (310, 230)], fill=P["lampdark"], width=4)
    return np.asarray(im, np.float32)


# ---------------------------------------------------------------- the four looks
class Look:
    name = ""; label_font = None
    def treat(self, rgb, kind): return rgb                               # turn a source plate into this look
    def grade(self, fr, t, shot): return fr
    def ground_quote(self): ...


def gouache_flat(rgb, brush=1.0, seed=3):
    """drawn shapes painted: no re-quantising, just opaque brushwork and pigment gathering at edges"""
    h, w = rgb.shape[:2]; q = rgb.astype(np.float32).copy()
    n = np.random.default_rng(seed).random((h, w)).astype(np.float32)
    k = np.ones((1, 31), np.float32) / 31; s1 = cv2.filter2D(n, -1, k); s2 = cv2.filter2D(n, -1, k.T)
    m = noise(h, w, 160, seed + 1, 2)
    streak = np.where(m > 0.5, s1, s2) - 0.5
    q = q * (1 + streak[..., None] * 0.30 * brush) * (1 + (noise(h, w, 240, seed + 2, 2) - 0.5)[..., None] * 0.10)
    lum = cv2.GaussianBlur(rgb.astype(np.float32).mean(-1), (0, 0), 1.5)
    e = np.abs(cv2.Laplacian(lum, cv2.CV_32F)); e = cv2.GaussianBlur(np.clip(e / 8, 0, 1), (0, 0), 1.2)
    return np.clip(q * (1 - e[..., None] * 0.18), 0, 255)


def gouache_paint(rgb, palette, brush=1.0, seed=3):
    img = rgb.astype(np.uint8)
    for _ in range(2): img = cv2.bilateralFilter(img, 9, 40, 9)
    img = cv2.edgePreservingFilter(img, flags=1, sigma_s=40, sigma_r=0.35)
    lab = cv2.cvtColor(img, cv2.COLOR_RGB2LAB).astype(np.float32)
    pal = cv2.cvtColor(palette.astype(np.uint8)[None], cv2.COLOR_RGB2LAB)[0].astype(np.float32)
    jitter = (noise(rgb.shape[0], rgb.shape[1], 14, seed, 2) - 0.5)[..., None] * np.array([8, 2, 2], np.float32)
    dd = ((lab[..., None, :] + jitter[..., None, :] - pal[None, None]) ** 2).sum(-1)
    idx = dd.argmin(-1); q = palette[idx]
    q = cv2.GaussianBlur(q, (0, 0), 1.6)
    q = 0.72 * q + 0.28 * cv2.GaussianBlur(img.astype(np.float32), (0, 0), 3)      # keep a little of the light
    # brush texture: directional streaks that vary by region
    h, w = rgb.shape[:2]
    n = np.random.default_rng(seed).random((h, w)).astype(np.float32)
    k = np.zeros((1, 23), np.float32); k[0, :] = 1 / 23
    s1 = cv2.filter2D(n, -1, k); s2 = cv2.filter2D(n, -1, k.T)
    m = noise(h, w, 120, seed + 1, 2)
    streak = np.where(m > 0.5, s1, s2) - 0.5
    q = q * (1 + streak[..., None] * 0.22 * brush)
    edges = cv2.Laplacian(cv2.GaussianBlur(idx.astype(np.float32), (0, 0), 1.0), cv2.CV_32F)
    q = q * (1 - np.clip(np.abs(edges), 0, 1)[..., None] * 0.10)      # pigment gathers at shape edges
    return np.clip(q, 0, 255)


class Lamp(Look):
    """Evening lamp: real photographs kept photographic, graded to late warm light; umber shadows; book type."""
    name = "lamp"; title = "Evening lamp"
    ink = hexc("#F2E6CF"); mark = hexc("#E3A64A")
    room_cols = dict(wallL=(178, 150, 120), wallR=(150, 124, 98), floor=(96, 66, 44), skirt=(196, 176, 150), seam=(120, 96, 74),
                     frame=(70, 50, 34), inframe=(160, 136, 108), lampdark=(40, 30, 24), shade=(214, 196, 160),
                     dusk=(70, 96, 140), roofs=(30, 34, 48), rug=(110, 50, 38), book1=(120, 44, 36), book2=(40, 70, 72), book3=(190, 160, 110))
    qfont = (F("EBGaramond-Italic.ttf"), 74); lfont = (F("EBGaramond.ttf"), 30)
    def treat(self, rgb, kind):
        x = rgb / 255.0
        x = np.clip((x - 0.03) / 0.97, 0, 1) ** 1.05
        lum = x.mean(-1, keepdims=True)
        sh = np.array([0.20, 0.13, 0.09]); hi = np.array([1.0, 0.94, 0.82])
        x = x * (0.82 + 0.18 * lum) + (1 - lum) * sh * 0.25
        x = x * (lum * hi + (1 - lum) * np.array([0.96, 0.9, 0.86]))
        return np.clip(x * 255, 0, 255)
    def quote_ground(self):
        g = paper(hexc("#3B2A20"), 6, 4)[:H, :W]
        return g
    def grade(self, fr, t, shot):
        r = np.hypot((XX - W * 0.5) / W, (YY - H * 0.55) / H)
        fr = fr * (1 - 0.32 * np.clip(r - 0.25, 0, 1) ** 1.3)[..., None]
        gr = (np.random.default_rng(int(t * FPS) + 99).random((H // 2, W // 2)).astype(np.float32) - 0.5)
        gr = cv2.resize(gr, (W, H), interpolation=cv2.INTER_LINEAR)
        return fr + gr[..., None] * 9


class Gouache(Look):
    """Gouache storybook: everything painted in opaque gouache on cream cotton paper, a warm earth palette."""
    name = "gouache"; title = "Gouache storybook"
    PAL = np.array([hexc(c) for c in ["#F3E7CE", "#E9C98F", "#D89B3A", "#B8603E", "#8A3E2E", "#9FB3B8", "#6F8F9A",
                                      "#2F5560", "#55402F", "#2B211B", "#C9B49A", "#8C9A6E"]])
    ink = hexc("#2B211B"); mark = hexc("#B8603E")
    room_cols = dict(wallL=(232, 205, 160), wallR=(200, 168, 128), floor=(150, 90, 58), skirt=(240, 228, 205), seam=(160, 120, 90),
                     frame=(95, 60, 40), inframe=(160, 182, 186), lampdark=(50, 38, 30), shade=(236, 176, 80),
                     dusk=(111, 143, 154), roofs=(47, 85, 96), rug=(184, 96, 62), book1=(138, 62, 46), book2=(47, 85, 96), book3=(233, 201, 143))
    qfont = (F("LibreCaslonText-Italic.ttf"), 70); lfont = (F("LibreCaslonText.ttf"), 28)
    def treat(self, rgb, kind):
        return gouache_flat(rgb) if kind == "flat" else gouache_paint(rgb, self.PAL, 1.0)
    def quote_ground(self):
        return paper(hexc("#F1E5CC"), 9, 6)[:H, :W]
    def grade(self, fr, t, shot):
        tex = getattr(self, "_tex", None)
        if tex is None:
            self._tex = tex = (noise(H, W, 2, 21, 1) - 0.5) * 0.07 + (noise(H, W, 300, 22, 2) - 0.5) * 0.05
        r = np.hypot((XX - W * 0.5) / W, (YY - H * 0.5) / H)
        return fr * (1 + tex[..., None]) * (1 - 0.15 * np.clip(r - 0.35, 0, 1))[..., None]


class Sketch(Look):
    """Pencil and watercolour sketchbook: graphite that draws itself, loose washes, a cream sketchbook page."""
    name = "sketch"; title = "Sketchbook"
    paperc = hexc("#F3ECDB"); ink = hexc("#3A3836"); mark = hexc("#B9453A")
    room_cols = dict(wallL=(226, 206, 170), wallR=(196, 186, 170), floor=(176, 128, 88), skirt=(240, 236, 226), seam=(120, 110, 100),
                     frame=(110, 84, 60), inframe=(170, 190, 200), lampdark=(60, 56, 52), shade=(228, 190, 120),
                     dusk=(150, 175, 200), roofs=(110, 120, 140), rug=(200, 140, 110), book1=(180, 90, 70), book2=(110, 140, 150), book3=(220, 200, 150))
    qfont = (F("Spectral-Italic.ttf"), 70); lfont = (F("Caveat.ttf"), 40)
    def treat(self, rgb, kind):
        g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        inv = 255 - g; bl = cv2.GaussianBlur(inv, (0, 0), 3.2)
        dodge = np.clip(g * 255 / np.maximum(1, 255 - bl), 0, 255)            # pencil from colour dodge
        line = 1 - dodge / 255.0
        line = np.clip(line * 1.9 - 0.06, 0, 1) ** 0.85
        yy, xx = np.mgrid[:g.shape[0], :g.shape[1]].astype(np.float32); hatch = (np.sin((xx + yy) * 0.55) * 0.5 + 0.5)
        tone = np.clip((150 - g) / 150, 0, 1) * (hatch > 0.55) * 0.35         # light diagonal hatching in shadows
        line = np.clip(line + tone, 0, 1) * (0.75 + 0.25 * noise(g.shape[0], g.shape[1], 2, 31, 1))
        wash = cv2.GaussianBlur(rgb, (0, 0), 7)
        wash = cv2.pyrMeanShiftFiltering(wash.astype(np.uint8), 12, 30).astype(np.float32)
        lum = wash.mean(-1, keepdims=True); wash = lum + (wash - lum) * 0.75
        wet = np.abs(cv2.Laplacian(cv2.GaussianBlur(wash.mean(-1), (0, 0), 2), cv2.CV_32F))
        wash = wash * (1 - np.clip(wet / 6, 0, 0.18))[..., None]
        cover = np.clip(0.62 + 0.30 * noise(g.shape[0], g.shape[1], 380, 33, 2), 0, 1)   # one even wash, a little lighter in places
        out = self.paperc * (1 - cover[..., None] * 0.85) + wash * cover[..., None] * 0.85
        out = out * (1 - line[..., None] * 0.78) + self.ink * line[..., None] * 0.78 * 0.0
        self._line = line
        return np.clip(out, 0, 255)
    def quote_ground(self):
        g = paper(self.paperc, 8, 8)[:H, :W]
        for y in range(160, H, 54): g[y:y + 1] = g[y:y + 1] * 0.93 + np.array([150, 170, 190]) * 0.07    # faint ruled lines
        return g
    def grade(self, fr, t, shot):
        tex = getattr(self, "_tex", None)
        if tex is None: self._tex = tex = (noise(H, W, 2, 41, 1) - 0.5) * 0.06
        return fr * (1 + tex[..., None])


class Jacket(Look):
    """Book jacket: Ray's own day job (1950s jackets and ads). Mid-century flat inks, brush-cut, on a cream board.
    Palette from Sam's poster-style library, 'Mid-century modern' (cream, mustard, burnt orange, teal, brown key)."""
    name = "jacket"; title = "Book jacket"
    board = hexc("#F3E7CF"); inks = [hexc("#3A2A20"), hexc("#D9622B"), hexc("#E1A73B")]
    teal = hexc("#2A7F7A")
    ink = hexc("#3A2A20"); mark = hexc("#E1A73B")
    room_cols = dict(wallL=(243, 231, 207), wallR=(201, 138, 91), floor=(42, 127, 122), skirt=(58, 42, 32), seam=(58, 42, 32),
                     frame=(58, 42, 32), inframe=(225, 167, 59), lampdark=(58, 42, 32), shade=(217, 98, 43),
                     dusk=(42, 127, 122), roofs=(58, 42, 32), rug=(225, 167, 59), book1=(217, 98, 43), book2=(243, 231, 207), book3=(58, 42, 32))
    qfont = (F("DMSerifDisplay-Regular.ttf"), 76); lfont = (F("YoungSerif-Regular.ttf"), 26)
    def treat(self, rgb, kind):
        g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        g = cv2.bilateralFilter(g, 9, 30, 9)
        h, w = g.shape
        dn = (noise(h, w, 5, 51, 2) - 0.5) * 34 + (noise(h, w, 40, 52, 2) - 0.5) * 20     # ragged brush edges
        out = np.empty((h, w, 3), np.float32); out[:] = self.board
        hsv = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
        warm = (hsv[..., 0] < 30) & (hsv[..., 1] > 40)
        mid = (g + dn < 175) & (g + dn >= 105)
        out[mid & warm] = self.inks[2]; out[mid & ~warm] = self.teal
        dark = g + dn < 105
        out[dark] = self.inks[0]
        if kind == "flat":                                                    # drawn shapes keep their own inks
            out = rgb.copy()
        dry = np.random.default_rng(53).random((h, w)).astype(np.float32)     # dry-brush: board shows through the ink
        k = np.zeros((1, 61), np.float32); k[0] = 1 / 61
        dry = cv2.filter2D(dry, -1, k) + (noise(h, w, 90, 54, 2) - 0.5) * 0.06
        inked = (np.abs(out - self.board).sum(-1) > 30)
        out[inked] = out[inked] * 0.94 + self.board * 0.06 + ((dry[inked] > 0.545)[..., None] * (self.board - out[inked]) * 0.28)
        return np.clip(out, 0, 255)
    def quote_ground(self):
        return paper(self.board, 6, 10)[:H, :W]
    def grade(self, fr, t, shot):
        tex = getattr(self, "_tex", None)
        if tex is None: self._tex = tex = (noise(H, W, 2, 61, 1) - 0.5) * 0.05 + (noise(H, W, 220, 62, 2) - 0.5) * 0.04
        return fr * (1 + tex[..., None])


LOOKS = dict(lamp=Lamp, gouache=Gouache, sketch=Sketch, jacket=Jacket)


# ---------------------------------------------------------------- compositing
def place(a, pos, z, cam, out_w=W, out_h=H):
    cx, cy, zoom = cam; k = zoom / z
    h, w = a.shape[:2]; px = (pos[0] - cx) * k + W / 2; py = (pos[1] - cy) * k + H / 2
    M = np.float32([[k, 0, px - w * k / 2], [0, k, py - h * k / 2]])
    return cv2.warpAffine(a, M, (out_w, out_h), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE if a.shape[2] == 3 else cv2.BORDER_CONSTANT)


def over(base, rgba, blur=0.0, shadow=None):
    a = rgba[..., 3:4] / 255.0; rgb = rgba[..., :3]
    if blur > 0.5: rgb = cv2.GaussianBlur(rgb, (0, 0), blur); a = cv2.GaussianBlur(a[..., 0], (0, 0), blur)[..., None]
    if shadow is not None:
        dx, dy, sb, so = shadow
        s = cv2.warpAffine(a[..., 0], np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
        s = cv2.GaussianBlur(s, (0, 0), sb)[..., None] * so
        base = base * (1 - s)
    return base * (1 - a) + rgb * a


def text_layer(look, words_t, t):
    """the quote set in the look's type; returns RGBA ink layer, RGBA underline layer, meta boxes"""
    fpath, size = look.qfont; fnt = ImageFont.truetype(fpath, size)
    words = QUOTE.split(" "); maxw = 1280; lines = [[]]; x = 0
    for wd in words:
        ww = fnt.getlength(wd + " ")
        if x + ww > maxw and lines[-1]: lines.append([]); x = 0
        lines[-1].append(wd); x += ww
    lh = int(size * 1.42); y0 = H // 2 - lh * len(lines) // 2 - 20; x0 = 330
    ink = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ink)
    ul = np.zeros((H, W), np.float32); boxes = []; i = 0
    asc, desc = fnt.getmetrics()
    for li, ln in enumerate(lines):
        x = x0; y = y0 + li * lh
        for wd in ln:
            ww = fnt.getlength(wd); col = tuple(int(c) for c in look.ink)
            d.text((x, y), wd, font=fnt, fill=col + (255,))
            ts, te = words_t[i]
            base = y + asc + 12
            prog = ease((t - ts) / max(0.05, te - ts))
            if prog > 0:
                xe = x + ww * prog
                pts = np.array([[xx, base + 3 * math.sin(xx * 0.03 + i)] for xx in np.arange(x - 4, xe + 1, 3)], np.int32)
                if len(pts) > 1: cv2.polylines(ul, [pts], False, 1.0, look_mark_w(look), cv2.LINE_AA)
            boxes.append(dict(word=wd, box=[int(x), int(y), int(x + ww), int(base + 6)], t0=round(ts, 3), t1=round(te, 3)))
            x += fnt.getlength(wd + " "); i += 1
    ul = cv2.GaussianBlur(ul, (0, 0), 0.8)
    if look.name == "sketch": ul = ul * (0.85 + 0.15 * noise(H, W, 2, 71, 1))
    if look.name == "gouache": ul = np.clip(ul * 1.2, 0, 1) * (0.8 + 0.2 * noise(H, W, 6, 72, 1))
    return np.asarray(ink, np.float32), ul, boxes, (x0, y0, lh, len(lines))


def look_mark_w(look):
    return dict(lamp=5, gouache=9, sketch=5, jacket=12)[look.name]


def label(fr, look, text, t, at=(110, H - 120), col=None):
    fpath, size = look.lfont; fnt = ImageFont.truetype(fpath, size)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    if look.name in ("lamp", "gouache"): text = text.upper(); sp = 3
    else: sp = 0
    x = at[0]
    col = col or dict(lamp=(242, 230, 207), gouache=(43, 33, 27), sketch=(58, 56, 54), jacket=(58, 42, 32))[look.name]
    for ch in text:
        d.text((x, at[1]), ch, font=fnt, fill=col + (255,)); x += fnt.getlength(ch) + sp
    a = np.asarray(im, np.float32); a[..., 3] *= ease((t - 0.4) / 0.5) * (0.92 if look.name != "lamp" else 0.85)
    return over(fr, a)


# ---------------------------------------------------------------- the three shots
def shot_A(look):
    im, a = cambridge()
    th = im.shape[0]; tw = im.shape[1]
    sky = im.copy(); bld = np.dstack([im, a * 255])
    if look.name == "jacket":
        skyp = np.empty_like(sky); skyp[:] = look.board
        bp = look.treat(im, "photo"); bld = np.dstack([bp, a * 255])
    elif look.name == "sketch":
        skyp = look.treat(sky, "photo"); bld = np.dstack([skyp, a * 255]); line_b = look._line.copy()
        yv = np.arange(th, dtype=np.float32)[:, None]; xv = np.arange(tw, dtype=np.float32)[None, :]
        edge = 300 + 40 * np.sin(xv * 0.004) + (noise(th, tw, 30, 81, 2) - 0.5) * 60
        blue = np.clip((edge - yv) / 120, 0, 1); blue = blue * (0.55 + 0.25 * noise(th, tw, 200, 82, 2))
        wet = np.exp(-((yv - edge) / 6) ** 2) * 0.35
        warm = np.clip(1 - np.abs(yv - th * 0.62) / 260, 0, 1) * 0.45
        skyp = np.ones((th, tw, 3), np.float32) * look.paperc
        skyp = skyp * (1 - (blue + wet)[..., None] * 0.5) + np.array([120, 150, 185]) * ((blue + wet)[..., None] * 0.5)
        skyp = skyp * (1 - warm[..., None] * 0.35) + np.array([232, 180, 120]) * warm[..., None] * 0.35
    elif look.name == "gouache":
        bld = np.dstack([look.treat(im, "photo"), a * 255])
        vy = (np.arange(th, dtype=np.float32) / th)[:, None, None]
        skyp = hexc("#7F9DAE") * (1 - vy) + hexc("#F1D9AE") * vy
        skyp = np.repeat(skyp, tw, 1)
        n = np.random.default_rng(5).random((th, tw)).astype(np.float32); k = np.ones((1, 41), np.float32) / 41
        skyp = skyp * (1 + (cv2.filter2D(n, -1, k) - 0.5)[..., None] * 0.25 + (noise(th, tw, 200, 6, 2) - 0.5)[..., None] * 0.08)
    else:
        skyp = look.treat(sky, "photo"); bld = np.dstack([skyp, a * 255])
    # foreground window in the look's own medium
    wc = dict(lamp=((52, 38, 30, 255), (30, 22, 18, 255)), gouache=((228, 214, 186, 255), (176, 150, 120, 255)),
              sketch=((236, 230, 216, 255), (200, 190, 175, 255)), jacket=((58, 42, 32, 255), (40, 28, 22, 255)))[look.name]
    win = window_frame(*wc)
    if look.name == "gouache": win[..., :3] = gouache_flat(win[..., :3], 0.8, 9)
    if look.name == "sketch":
        win[..., 3] = 0
        wline = cv2.Canny(window_frame((255, 255, 255, 255), (255, 255, 255, 255))[..., 3].astype(np.uint8), 50, 150).astype(np.float32) / 255
        wline = cv2.GaussianBlur(cv2.dilate(wline, np.ones((3, 3))), (0, 0), 0.8)
    frames = []
    dur = SHOTS[0][1]; n = int(dur * FPS)
    sun = None
    for f in range(n):
        t = f / FPS; u = ease(t / dur)
        cam = (W / 2 + 40, H / 2 - 10, 1.0 + 0.06 * u)
        fr = place(skyp.astype(np.float32), (W / 2, H / 2), 1.0, (W / 2 + (cam[0] - W / 2) * 0.7, H / 2 + (cam[1] - H / 2) * 0.7, 1 + (cam[2] - 1) * 0.6))
        if look.name == "jacket":                                            # the sun sinks behind the spires
            sy = 330 + 300 * u
            disc = ((XX - 1240) ** 2 + (YY - sy) ** 2 < 120 ** 2).astype(np.float32)
            fr = fr * (1 - disc[..., None]) + look.inks[1] * disc[..., None]
        b = place(bld, (W / 2, H / 2), 1.0, cam)
        bb = b[..., :3].copy()
        if look.name in ("lamp", "gouache"):                                 # the warm light leaves the stone from the bottom up
            edge = 380 + 520 * (1 - u)
            warmth = np.clip((edge - YY) / 260 + 0.6, 0.0, 1.0)[..., None]
            cool = bb * np.array([0.78, 0.80, 0.90]) * 0.82
            bb = cool * (1 - warmth) + bb * warmth * np.array([1.06, 1.0, 0.92])
        if look.name == "sketch":                                            # the pencil draws the college in
            ln = place(np.dstack([line_b * 255] * 3).astype(np.float32), (W / 2, H / 2), 1.0, cam)[..., 0] / 255
            rev = ease((t - 0.0) / 2.4); field = noise(H, W, 160, 91, 2) * 0.5 + (1 - XX / W) * 0.5
            m = (field < rev * 1.05).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 6)
            wash_m = ease((t - 0.9) / 2.0)
            paperbg = fr
            bb = paperbg * (1 - wash_m) + bb * wash_m
            al = b[..., 3:4] / 255
            fr = fr * (1 - al) + bb * al
            fr = fr * (1 - (ln * m * 0.8)[..., None]) + look.ink * (ln * m * 0.8)[..., None]
        else:
            al = b[..., 3:4] / 255; fr = fr * (1 - al) + bb * al
        wp = place(win, (W * 0.5, H * 0.5), 1.0, (W / 2 - (cam[0] - W / 2) * 0.6, H / 2, 1 + (cam[2] - 1) * 1.6))
        fr = over(fr, wp, blur=2.5, shadow=None)
        if look.name == "sketch":
            wlp = place(np.dstack([wline * 255] * 3 + [wline * 255]).astype(np.float32), (W * 0.5, H * 0.5), 1.0, (W / 2 - (cam[0] - W / 2) * 0.6, H / 2, 1 + (cam[2] - 1) * 1.6))
            fr = fr * (1 - (wlp[..., 3:4] / 255) * 0.7) + look.ink * (wlp[..., 3:4] / 255) * 0.7
        fr = look.grade(fr, t, "A")
        lab_txt = dict(lamp="Cambridge · today", gouache="Cambridge · today", sketch="Cambridge, today", jacket="CAMBRIDGE · TODAY")[look.name]
        fr = label(fr, look, lab_txt, t, at=(230, H - 92), col=(243, 231, 207) if look.name == 'jacket' else None)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


def shot_B(look):
    base, seam, floor = room(look)
    g = guitar()
    lamp = lamp_shape(look)
    # treat the static plates once (no boil), lamp light is added on top
    if look.name == "sketch":
        roomp = look.treat(base, "photo"); line_r = look._line.copy()
        gp = look.treat(g[..., :3], "photo"); line_g = look._line.copy(); g = np.dstack([gp, g[..., 3]])
    elif look.name == "jacket":
        roomp = look.treat(base, "flat")
        gq = look.treat(np.where(g[..., 3:4] > 10, g[..., :3], 255), "photo"); g = np.dstack([gq, g[..., 3]])
    else:
        roomp = look.treat(base, "flat" if look.name == "gouache" else "photo")
        gq = look.treat(np.where(g[..., 3:4] > 10, g[..., :3], g[..., :3].mean((0, 1))), "photo"); g = np.dstack([gq, g[..., 3]])
    if look.name == "gouache": lamp[..., :3] = gouache_flat(lamp[..., :3], 0.6, 12)
    if look.name == "sketch":
        la = lamp[..., 3:4] / 255; lr = lamp[..., :3] * la + look.paperc * (1 - la)
        lt = look.treat(lr, "flat"); ll = look._line[..., None] * 0.8
        lamp[..., :3] = lt * (1 - ll) + look.ink * ll
        lamp[..., 3] = np.clip(cv2.dilate(lamp[..., 3], np.ones((3, 3))), 0, 255)
    gpos = (1390, floor - 330)
    lpos = (430, floor - 360)
    chair = np.zeros((H + 200, W + 200, 4), np.float32)                   # an armchair's arm, nearest plane
    cc = dict(lamp=(70, 46, 34), gouache=(138, 62, 46), sketch=(150, 110, 80), jacket=(58, 42, 32))[look.name]
    cv2.ellipse(chair, (150, H + 120), (420, 260), 0, 180, 360, cc + (255,), -1, cv2.LINE_AA)
    if look.name == "gouache": chair[..., :3] = gouache_flat(chair[..., :3], 0.8, 13)
    frames = []; dur = SHOTS[1][1]; n = int(dur * FPS)
    for f in range(n):
        t = f / FPS
        on = ease((t - 0.9) / 0.45)                                         # the lamp comes on
        cam = (W / 2, H / 2, 1.0 + 0.025 * ease(t / dur))
        fr = place(roomp.astype(np.float32), (W / 2, H / 2), 1.0, cam)
        if look.name == "sketch":
            ln = place(np.dstack([line_r * 255] * 3).astype(np.float32), (W / 2, H / 2), 1.0, cam)[..., 0] / 255
            fr = fr * (1 - (ln * 0.75)[..., None]) + look.ink * (ln * 0.75)[..., None]
        # lamp light: a warm pool on the wall and floor, the guitar's shadow appears with it
        lx, ly = lpos[0] + 0, lpos[1] - 220
        sx = (lx - cam[0]) * cam[2] + W / 2; sy = (ly - cam[1]) * cam[2] + H / 2
        r = np.hypot((XX - sx) / 900, (YY - sy - 160) / 700)
        pool = np.exp(-r * r * 2.2)
        cone = np.clip(1 - np.abs(XX - sx) / (120 + np.clip(sy - YY, 0, 9e9) * -0.0 + np.clip(YY - sy, 0, 9e9) * 0.9), 0, 1) * (YY < sy - 20)
        amb = dict(lamp=0.55, gouache=0.70, sketch=0.80, jacket=1.0)[look.name]
        gain = dict(lamp=0.85, gouache=0.40, sketch=0.25, jacket=0.0)[look.name]
        light = amb + (1 - amb) * 0.15 + on * gain * pool + on * 0.10 * gain * cone
        tint = np.array([1.0, 0.93, 0.80]) if look.name != "jacket" else np.array([1, 1, 1])
        gl = place(g, gpos, 1.0, cam)
        dx = (gpos[0] - lx) * 0.07; shadow = (dx, 14, 10, 0.18 + 0.30 * on)
        fr = over(fr, gl, shadow=shadow)
        if look.name == "sketch":
            lg = np.dstack([line_g * 255] * 3 + [g[..., 3]]).astype(np.float32)
            lgp = place(lg, gpos, 1.0, cam); m = lgp[..., 0:1] / 255 * (lgp[..., 3:4] / 255) * 0.8
            fr = fr * (1 - m) + look.ink * m
        lp = place(lamp, lpos, 0.97, cam)
        fr = over(fr, lp, shadow=(-30, 18, 14, 0.18))
        if look.name == "jacket":                                            # light as a flat ochre wedge, printed in place
            wedge = np.zeros((H, W), np.float32)
            pts = np.array([[sx - 95, sy + 10], [sx + 95, sy + 10], [sx + 520, H], [sx - 520, H]], np.int32)
            cv2.fillPoly(wedge, [pts], 1.0); wedge = cv2.GaussianBlur(wedge, (0, 0), 2) * on
            yel = look.inks[2]
            lpm = lp[..., 3:4] / 255
            fr = fr * (1 - wedge[..., None] * 0.55 * (1 - lpm)) + yel * wedge[..., None] * 0.55 * (1 - lpm)
            shade_glow = np.clip(1 - np.hypot(XX - sx, YY - sy + 60) / 110, 0, 1) * on
            fr = fr * (1 - shade_glow[..., None] * 0.6) + yel * shade_glow[..., None] * 0.6
        else:
            fr = fr * (light[..., None] * tint) ** 1.0
            glow = np.exp(-((XX - sx) ** 2 + (YY - sy + 70) ** 2) / (2 * 60 ** 2)) * on
            fr = fr + glow[..., None] * np.array([255, 220, 160]) * 0.55
        ch = place(chair, (W / 2 + 100, H / 2 + 100), 0.80, cam)
        fr = over(fr, ch, blur=7.0)
        fr = look.grade(fr, t, "B")
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


def shot_C(look):
    ground = look.quote_ground()
    words = QUOTE.split(" ")
    LEAD = 0.25   # the ink runs a quarter second ahead of the voice, so the eye arrives with the word (X2: start within 0.35 s)
    wt = [(Q0 + i * QW - LEAD, Q0 + (i + 1) * QW - 0.04 - LEAD) for i in range(len(words))]
    # a key on a ribbon, nearer the camera: "a room of her own"
    key = Image.new("RGBA", (360, 160), (0, 0, 0, 0)); d = ImageDraw.Draw(key)
    kc = dict(lamp=(196, 150, 80), gouache=(184, 96, 62), sketch=(70, 66, 62), jacket=(217, 98, 43))[look.name]
    d.ellipse([10, 30, 110, 130], outline=kc + (255,), width=18)
    d.rectangle([100, 70, 330, 90], fill=kc + (255,)); d.rectangle([270, 90, 290, 130], fill=kc + (255,)); d.rectangle([310, 90, 330, 120], fill=kc + (255,))
    key = np.asarray(key, np.float32)
    if look.name == "sketch": key[..., 3] *= 0.85
    frames = []; dur = SHOTS[2][1]; n = int(dur * FPS); meta = None
    for f in range(n):
        t = f / FPS
        cam = (W / 2, H / 2, 1.0 + 0.035 * ease(t / dur))
        fr = place(ground.astype(np.float32), (W / 2, H / 2), 1.0, cam)
        if look.name == "lamp":
            r = np.hypot((XX - W * 0.38) / 1100, (YY - H * 0.40) / 800)
            fr = fr * (0.55 + 0.75 * np.exp(-r * r * 2.0))[..., None]
        ink, ul, boxes, geo = text_layer(look, wt, t)
        ink = place(ink, (W / 2, H / 2), 1.0, cam)
        ul = place(np.dstack([ul * 255] * 4).astype(np.float32), (W / 2, H / 2), 1.0, cam)[..., 3] / 255
        if look.name == "jacket":                                             # an ochre bar under the words
            fr = fr * (1 - ul[..., None]) + look.mark * ul[..., None]
            fr = over(fr, ink)
        else:
            fr = over(fr, ink)
            fr = fr * (1 - ul[..., None]) + look.mark * ul[..., None]
        kp = place(key, (1560, 820), 0.85, cam)
        fr = over(fr, kp, blur=1.5, shadow=(-18, 22, 8, 0.25))
        src = dict(lamp="Virginia Woolf · A Room of One's Own · 1929", gouache="Virginia Woolf · A Room of One's Own · 1929",
                   sketch="Virginia Woolf, A Room of One's Own (1929)", jacket="VIRGINIA WOOLF · A ROOM OF ONE'S OWN · 1929")[look.name]
        fr = look.grade(fr, t, "C")
        fr = label(fr, look, src, t, at=(geo[0], geo[1] + geo[2] * geo[3] + 30))
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
        if meta is None: meta = boxes
    return frames, meta


def main():
    look = LOOKS[sys.argv[1]](); out = sys.argv[2]; os.makedirs(out, exist_ok=True)
    only = sys.argv[3] if len(sys.argv) > 3 else None
    fa = shot_A(look) if only in (None, "A") else []
    fb = shot_B(look) if only in (None, "B") else []
    fc, boxes = shot_C(look) if only in (None, "C") else ([], [])
    if only:
        for i, fr in enumerate((fa + fb + fc)[::15]):
            Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(f"{out}/{look.name}_{only}_{i:02d}.jpg", quality=90)
        return
    t0 = SHOTS[0][1] + SHOTS[1][1]
    words = QUOTE.split(" ")
    meta = dict(film="THREE-TAXES", look=look.name, fps=FPS, shots=[])
    tt = 0
    for nm, d in SHOTS:
        sh = dict(id=nm, t0=round(tt, 3), dur=d, text=[])
        if nm == "C":
            xs = [b["box"] for b in boxes]
            sh["text"].append(dict(kind="underline", spoken=QUOTE, colour=[int(c) for c in look.mark],
                                   box=[min(b[0] for b in xs) - 10, min(b[1] for b in xs), max(b[2] for b in xs) + 10, max(b[3] for b in xs) + 14],
                                   t_in=0.0, t_out=d, words=boxes))
        meta["shots"].append(sh); tt += d
    json.dump(meta, open(f"{out}/{look.name}_meta.json", "w"), indent=1)
    wj = [[w, round(t0 + Q0 + i * QW, 3), round(t0 + Q0 + (i + 1) * QW - 0.04, 3)] for i, w in enumerate(words)]
    json.dump(wj, open(f"{out}/{look.name}_words.json", "w"))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={tt}", "-shortest",
                          "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                          f"{out}/TT_style_{look.name}.mp4"], stdin=subprocess.PIPE)
    for fr in fa + fb + fc: p.stdin.write(np.clip(fr, 0, 255).astype(np.uint8).tobytes())
    p.stdin.close(); p.wait()
    for nm, fr in (("A", fa[int(len(fa) * 0.8)]), ("B", fb[int(len(fb) * 0.8)]), ("C", fc[int(len(fc) * 0.85)])):
        Image.fromarray(np.clip(fr, 0, 255).astype(np.uint8)).save(f"{out}/{look.name}_{nm}.jpg", quality=92)
    print("done", look.name)


if __name__ == "__main__":
    main()
