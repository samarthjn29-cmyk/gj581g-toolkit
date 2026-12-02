#!/usr/bin/env python3
"""WCL-E01 "The Man Who Saw Pink" thumbnails (2 Dec 2026), built from the six-channel thumbnail study recipe.

A "Same flower": SRC-072 (Cockley, Unsplash Licence, editing allowed) pink zonal geranium split at a hairline:
  left half the photo's true pink, right half the same petals hue-shifted to the sky-blue Dalton REPORTED
  ("almost an exact sky-blue by day", 1798 pp.29-30). A labelled reconstruction of his words, not a simulation.
B "His own words": SRC-029 (Dalton 1798 p.30, "sky-blue by day") with the phrase ringed in red pen, plus the
  real pink geranium (SRC-072) as a photo print. No overlay words.
Never SRC-013 (CC BY-SA, unaltered only). No AI images. Type from library/public/fonts (woff2 -> ttf at run time).

Run: python3 build_thumbs.py   -> thumbs/thumbA.jpg, thumbB.jpg, *_168.jpg, *_246.jpg, thumbs_small_test.jpg
"""
import io, os, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy import ndimage
from fontTools.ttLib import TTFont

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.abspath(os.path.join(HERE, "../../../library"))
SRC = os.path.join(LIB, "public/assets/sources")
FONTS = os.path.join(LIB, "public/fonts")
OUT = os.path.join(HERE, "thumbs")
os.makedirs(OUT, exist_ok=True)
W, H = 1280, 720

# Theme LOK-009 warm graphite + data colours (artPalette / demoProps)
GRAPHITE = (47, 45, 44)
INK = (242, 238, 228)
PINK_TXT = (240, 139, 176)        # label colour sampled near the photo's petals
SKY = (134, 181, 232)             # #86B5E8, the episode's SKY-BLUE swatch
PEN = (226, 85, 63)               # #E2553F theme "pen" (red pen)


def font(name, size):
    path = f"/tmp/wcl_fonts/{name}.ttf"
    if not os.path.exists(path):
        os.makedirs("/tmp/wcl_fonts", exist_ok=True)
        f = TTFont(os.path.join(FONTS, name + ".woff2")); f.flavor = None; f.save(path)
    return ImageFont.truetype(path, size)


def series_marker(img):
    """Fixed bug, bottom-left: a paint-chip spine + WHERE COLOUR LIVES · 1 (same size/place every episode)."""
    d = ImageDraw.Draw(img)
    x0, yb = 56, H - 46           # bottom of marker
    chips = [(217, 83, 110), (134, 181, 232), (242, 178, 51), (47, 143, 78)]
    ch = 18
    for i, c in enumerate(chips):
        y = yb - (len(chips) - i) * (ch + 3)
        d.rectangle([x0, y, x0 + 16, y + ch], fill=c)
    f1 = font("archivo-latin-800-normal", 22)
    f2 = font("archivo-latin-800-normal", 44)
    d.text((x0 + 28, yb - 81), "WHERE COLOUR", font=f1, fill=INK)
    d.text((x0 + 28, yb - 56), "LIVES", font=f1, fill=INK)
    d.text((x0 + 106, yb - 62), "· 1", font=f2, fill=INK)
    return img


def hand_ellipse(d, box, color, width=9, seed=3, turns=1.12):
    """One hand-drawn pen ring: slightly wobbly, overshooting its start."""
    rng = np.random.default_rng(seed)
    cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2
    rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
    n = 220
    pts = []
    ph = rng.uniform(0, 6.28, 3)
    for k in range(n + 1):
        t = -2.4 + 2 * math.pi * turns * k / n
        wob = 1 + 0.035 * math.sin(3 * t + ph[0]) + 0.02 * math.sin(5 * t + ph[1])
        drift = 1 + 0.06 * k / n          # spiral out a little, like a quick pen loop
        pts.append((cx + rx * wob * drift * math.cos(t), cy + ry * wob * drift * math.sin(t) + 4 * math.sin(t * 2 + ph[2])))
    for i in range(len(pts) - 1):
        wv = width * (0.75 + 0.35 * math.sin(math.pi * i / n))
        d.line([pts[i], pts[i + 1]], fill=color, width=int(round(wv)))
        d.ellipse([pts[i][0] - wv / 2, pts[i][1] - wv / 2, pts[i][0] + wv / 2, pts[i][1] + wv / 2], fill=color)


def petal_masks(rgb):
    hsv = np.array(Image.fromarray(rgb).convert("HSV")).astype(np.float32)
    h, s, v = hsv[..., 0] * 360 / 255, hsv[..., 1] / 255, hsv[..., 2] / 255
    pinkness = (((h > 290) | (h < 20)) & (s > 0.12) & (v > 0.40)).astype(np.float32)
    # looser pink for the recolour (petal edges, shadows, magenta fringes)
    loose = (((h > 280) | (h < 25)) & (s > 0.07) & (v > 0.18)).astype(np.float32)
    return hsv, pinkness, loose


# ---------------------------------------------------------------- A: same flower
def build_A():
    im = Image.open(os.path.join(SRC, "geranium_cockley_unsplash.jpg")).convert("RGB")
    # crop around the main flower head (full-res px)
    crop = im.crop((640, 0, 2280, 1640))
    FH = 560                                       # photo block; the flower head itself is ~62% of 720
    scale = FH / crop.height
    crop = crop.resize((int(crop.width * scale), FH), Image.LANCZOS)
    rgb = np.array(crop)
    hsv, pink, loose = petal_masks(rgb)
    hh, ww = pink.shape
    yy, xx = np.mgrid[0:hh, 0:ww]
    cx, cy = ww * 0.50, hh * 0.50
    spatial = np.clip(1.25 - np.sqrt(((xx - cx) / (ww * 0.43)) ** 2 + ((yy - cy) / (hh * 0.50)) ** 2), 0, 1)
    spatial = np.clip(spatial * 3, 0, 1)
    # flower = pink petals + white centres (closing), limited to main head
    flower = ndimage.binary_closing(pink > 0.5, iterations=5)
    flower = ndimage.binary_fill_holes(flower)
    flower = ndimage.binary_opening(flower, iterations=2)
    lab, n = ndimage.label(flower)
    sizes = ndimage.sum(flower, lab, range(1, n + 1))
    keep = np.isin(lab, 1 + np.where(sizes > 1500)[0])
    fmask = ndimage.gaussian_filter(keep.astype(np.float32), 2.2) * spatial
    fmask = np.clip(fmask * 1.3, 0, 1)

    # recolour: hue -> sky-blue for pink pixels only (white stays white, leaves stay green)
    pink_soft = np.maximum(ndimage.gaussian_filter(pink, 1.0), loose * keep)
    hsv_b = hsv.copy()
    tgt_h = 211 / 360 * 255
    hsv_b[..., 0] = hsv[..., 0] * (1 - pink_soft) + tgt_h * pink_soft
    hsv_b[..., 1] = hsv[..., 1] * (1 - pink_soft) + np.clip(hsv[..., 1] * 1.05, 0, 255) * pink_soft
    blue = np.array(Image.fromarray(hsv_b.astype(np.uint8), "HSV").convert("RGB")).astype(np.float32)
    base = rgb.astype(np.float32)

    # ground: leaves dimmed toward graphite (dark ground per recipe), flower kept bright
    def ground(x):
        g = x.mean(axis=2, keepdims=True)
        x2 = (x * 0.55 + g * 0.45) * 0.30
        return x2
    f3 = fmask[..., None]
    pinkside = base * f3 + ground(base) * (1 - f3)
    blueside = blue * f3 + ground(blue) * (1 - f3)

    canvas = np.zeros((H, W, 3), np.float32) + np.array(GRAPHITE, np.float32)
    ox, oy = (W - ww) // 2, (H - hh) // 2 + 10
    # feather photo edges into graphite
    edge = np.ones((hh, ww), np.float32)
    fe = 90
    edge *= np.clip(np.minimum(xx, ww - 1 - xx) / fe, 0, 1)
    edge *= np.clip(np.minimum(yy, hh - 1 - yy) / 30, 0, 1)
    edge = np.maximum(edge, fmask)[..., None]
    split = W // 2 - ox
    comp = pinkside.copy()
    comp[:, split:] = blueside[:, split:]
    region = canvas[oy:oy + hh, ox:ox + ww]
    canvas[oy:oy + hh, ox:ox + ww] = comp * edge + region * (1 - edge)
    img = Image.fromarray(np.clip(canvas, 0, 255).astype(np.uint8))
    d = ImageDraw.Draw(img)
    # hairline split
    d.line([(W // 2, 28), (W // 2, H - 28)], fill=INK, width=2)
    # words
    fw = font("fraunces-latin-600-normal", 128)   # cap height ~90 px = 12.5% of 720
    LX, RX, TY = ox + 18, ox + ww - 18, 70
    d.text((LX, TY), "your", font=fw, fill=PINK_TXT, anchor="ra")
    d.text((LX, TY + 118), "pink", font=fw, fill=PINK_TXT, anchor="ra")
    d.text((RX, TY), "his", font=fw, fill=SKY, anchor="la")
    d.text((RX, TY + 118), "blue", font=fw, fill=SKY, anchor="la")
    # honesty label for the reconstruction (small, under the blue word)
    fs = font("jetbrains-mono-latin-500-normal", 17)
    d.text((RX + 4, TY + 270), "AS DALTON", font=fs, fill=(190, 205, 222))
    d.text((RX + 4, TY + 292), "DESCRIBED IT,", font=fs, fill=(190, 205, 222))
    d.text((RX + 4, TY + 314), "1798", font=fs, fill=(190, 205, 222))
    series_marker(img)
    return img


# ---------------------------------------------------------------- B: his own words
def build_B():
    canvas = Image.new("RGB", (W, H), GRAPHITE)
    # subtle desk vignette
    vg = np.zeros((H, W), np.float32)
    yy, xx = np.mgrid[0:H, 0:W]
    vg = np.clip(1 - np.sqrt(((xx - W * 0.42) / W) ** 2 + ((yy - H * 0.45) / H) ** 2) * 0.9, 0.55, 1)
    canvas = Image.fromarray((np.array(canvas) * vg[..., None]).astype(np.uint8))

    page = Image.open(os.path.join(SRC, "dalton1798_p30.jpg")).convert("RGB")
    # header + first lines of p.30; "sky-blue by day" is line 1
    pc = page.crop((470, 440, 1600, 1000))
    s = 900 / pc.width
    pc = pc.resize((900, int(pc.height * s)), Image.LANCZOS)
    # warm the page slightly, lift contrast of ink
    arr = np.array(pc).astype(np.float32)
    arr = np.clip((arr - 30) * 1.12, 0, 255)
    pc = Image.fromarray(arr.astype(np.uint8))
    pd_ = ImageDraw.Draw(pc)
    # locate "sky-blue by day" in crop coords: full-res x~575-935, y~590-650
    bx0, by0, bx1, by1 = [(v - o) * s for v, o in zip((548, 590, 880, 662), (470, 440, 470, 440))]
    pc = pc.convert("RGBA")
    ang = -2.5
    # shadow
    sh = Image.new("RGBA", (pc.width + 80, pc.height + 80), (0, 0, 0, 0))
    ImageDraw.Draw(sh).rectangle([40, 40, 40 + pc.width, 40 + pc.height], fill=(0, 0, 0, 170))
    sh = sh.filter(ImageFilter.GaussianBlur(18)).rotate(ang, expand=True, resample=Image.BICUBIC)
    pr = pc.rotate(ang, expand=True, resample=Image.BICUBIC)
    px, py = 70, 70
    canvas.paste(sh, (px - 40 + 14, py - 40 + 18), sh)
    canvas.paste(pr, (px, py), pr)
    # map ring box through the rotation
    def rot(x, y):
        cx, cy = pc.width / 2, pc.height / 2
        a = math.radians(-ang)
        dx, dy = x - cx, y - cy
        rx = dx * math.cos(a) - dy * math.sin(a); ry = dx * math.sin(a) + dy * math.cos(a)
        return rx + pr.width / 2 + px, ry + pr.height / 2 + py
    c0 = rot(bx0, by0); c1 = rot(bx1, by1)
    d = ImageDraw.Draw(canvas)
    hand_ellipse(d, (c0[0] - 20, min(c0[1], c1[1]) - 12, c1[0] + 16, max(c0[1], c1[1]) + 4), PEN, width=10)

    # real pink geranium as a photo print, right third, overlapping the page edge
    g = Image.open(os.path.join(SRC, "geranium_cockley_unsplash.jpg")).convert("RGB")
    gc = g.crop((700, 20, 2240, 1560))           # flower head, square
    gc = gc.resize((400, 400), Image.LANCZOS)
    print_ = Image.new("RGBA", (424, 424), (246, 242, 234, 255))
    print_.paste(gc, (12, 12))
    sh2 = Image.new("RGBA", (504, 504), (0, 0, 0, 0))
    ImageDraw.Draw(sh2).rectangle([40, 40, 464, 464], fill=(0, 0, 0, 190))
    sh2 = sh2.filter(ImageFilter.GaussianBlur(16)).rotate(5, expand=True, resample=Image.BICUBIC)
    pr2 = print_.rotate(5, expand=True, resample=Image.BICUBIC)
    gx, gy = 800, 200
    canvas.paste(sh2, (gx - 40 + 12, gy - 40 + 16), sh2)
    canvas.paste(pr2, (gx, gy), pr2)
    series_marker(canvas)
    return canvas


def save(img, name):
    p = os.path.join(OUT, name)
    img.save(p, "JPEG", quality=92, optimize=True)
    img.resize((168, 94), Image.LANCZOS).save(p.replace(".jpg", "_168.jpg"), quality=92)
    img.resize((246, 138), Image.LANCZOS).save(p.replace(".jpg", "_246.jpg"), quality=92)
    return p


def checks(img, name):
    a = np.array(img.convert("L")).astype(np.float32)
    small = np.array(img.resize((168, 94), Image.LANCZOS).convert("L")).astype(np.float32)
    br = np.array(img)[H - 60:, W - 140:].astype(np.float32)
    print(f"{name}: dark share {np.mean(a < 60):.2f}, RMS contrast@168 {small.std():.1f}, "
          f"badge-zone std {br.std():.1f}, size {os.path.getsize(os.path.join(OUT, name)) / 1e6:.2f} MB")


def small_sheet(a, b):
    """Feed mock at 168x94: dark feed and light feed, A and B among 4 grey placeholders."""
    tw, th, gap = 168, 94, 14
    rows = []
    for bgc, tile in (((15, 15, 15), (72, 72, 72)), ((249, 249, 249), (200, 200, 200))):
        row = Image.new("RGB", (gap + 3 * (tw + gap), gap + 2 * (th + 34) ), bgc)
        d = ImageDraw.Draw(row)
        cells = [a, "g", b, "g", "g", "g"]
        f = font("plus-jakarta-sans-latin-500-normal", 11)
        for i, c in enumerate(cells):
            x = gap + (i % 3) * (tw + gap); y = gap + (i // 3) * (th + 34)
            if c == "g":
                d.rectangle([x, y, x + tw - 1, y + th - 1], fill=tile)
                d.rectangle([x, y + th + 6, x + 130, y + th + 14], fill=tile)
                d.rectangle([x, y + th + 18, x + 90, y + th + 25], fill=tile)
            else:
                row.paste(c.resize((tw, th), Image.LANCZOS), (x, y))
                txt = (230, 230, 230) if bgc[0] < 100 else (20, 20, 20)
                d.text((x, y + th + 4), "The Man Who Saw Pink", font=f, fill=txt)
                d.text((x, y + th + 18), "A" if c is a else "B", font=f, fill=(140, 140, 140))
        rows.append(row)
    sheet = Image.new("RGB", (rows[0].width * 2 + 10, rows[0].height), (128, 128, 128))
    sheet.paste(rows[0], (0, 0)); sheet.paste(rows[1], (rows[0].width + 10, 0))
    sheet = sheet.resize((sheet.width * 2, sheet.height * 2), Image.NEAREST)  # 2x nearest so the 168 px tiles are inspectable
    sheet.save(os.path.join(OUT, "thumbs_small_test.jpg"), quality=92)


if __name__ == "__main__":
    A = build_A(); save(A, "thumbA.jpg"); checks(A, "thumbA.jpg")
    B = build_B(); save(B, "thumbB.jpg"); checks(B, "thumbB.jpg")
    small_sheet(A, B)
