"""Carved drawings for WCL-FILM (ink = dark, GREY = carved mid-tone the press cuts into line tints, SF = saffron,
WH = paper). Every function draws on a white canvas: f(d, w, h). Shared by the chapter generators."""
import math
from PIL import Image, ImageDraw, ImageFont

INK, SF, WH, GREY, LGREY = (30, 23, 18), (232, 169, 42), (255, 255, 255), (128, 128, 128), (185, 185, 185)
PINK, SKY = (235, 127, 172), (142, 197, 234)


# ---------------------------------------------------------------- the eye and the window
def eye_side(d, w, h, back=False):
    cx, cy, r = w * 0.5, h * 0.5, h * 0.44
    cut = cx + r * 0.35
    def body(dd):
        dd.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        dd.ellipse((cx - r + 22, cy - r + 22, cx + r - 22, cy + r - 22), fill=GREY)
        for k in range(9):                                          # carved contour cuts following the globe
            rr = r - 40 - k * 26
            if rr < 40: break
            dd.arc((cx - rr, cy - rr, cx + rr, cy + rr), 200, 340, fill=INK, width=6)
        dd.chord((cx - r - 50, cy - r * 0.55, cx - r + 70, cy + r * 0.55), 90, 270, fill=INK)
        dd.ellipse((cx - r * 0.8, cy - r * 0.33, cx - r * 0.38, cy + r * 0.33), fill=INK)
        dd.ellipse((cx - r * 0.72, cy - r * 0.22, cx - r * 0.5, cy + r * 0.22), fill=GREY)
        dd.rectangle((cx + r * 0.85, cy - 26, w, cy + 26), fill=INK)                 # the optic nerve
    body(d)
    if not back:
        d.rectangle((cut, 0, w, h), fill=WH)
    else:
        d.rectangle((0, 0, cut + 6, h), fill=WH)


def blade(d, w, h):
    d.rounded_rectangle((w * 0.62, h * 0.40, w * 0.98, h * 0.60), 14, fill=INK)
    for k in range(5): d.line([(w * (0.66 + k * 0.06), h * 0.42), (w * (0.66 + k * 0.06), h * 0.58)], fill=GREY, width=6)
    d.polygon([(w * 0.02, h * 0.5), (w * 0.62, h * 0.36), (w * 0.62, h * 0.64)], fill=INK)
    d.line([(w * 0.04, h * 0.53), (w * 0.6, h * 0.61)], fill=SF, width=10)


def ring(d, w, h):
    d.ellipse((10, 10, w - 10, h - 10), fill=INK); d.ellipse((w * 0.22, h * 0.22, w * 0.78, h * 0.78), fill=WH)
    for k in range(12):
        a = k * math.pi / 6
        d.line([(w / 2 + w * 0.3 * math.cos(a), h / 2 + h * 0.3 * math.sin(a)), (w / 2 + w * 0.44 * math.cos(a), h / 2 + h * 0.44 * math.sin(a))], fill=GREY, width=12)


def forceps(d, w, h):
    d.line([(w * 0.5, 0), (w * 0.28, h)], fill=INK, width=24); d.line([(w * 0.5, 0), (w * 0.72, h)], fill=INK, width=24)
    d.ellipse((w * 0.4, -12, w * 0.6, 44), fill=INK)
    for k in range(6): d.line([(w * (0.47 - k * 0.03), h * (0.15 + k * 0.12)), (w * (0.53 + k * 0.03), h * (0.15 + k * 0.12))], fill=WH, width=3)


def swatch_cloth(d, w, h):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((0, 0, w, h), fill=255)
    c = Image.new("RGB", (w, h), WH); dd = ImageDraw.Draw(c)
    pts = [(w * x / 20, h * 0.22 + 26 * math.sin(x / 3)) for x in range(21)] + [(w * x / 20, h * 0.78 + 26 * math.sin(x / 3)) for x in range(20, -1, -1)]
    dd.polygon(pts, fill=INK)
    for x in range(1, 20, 2): dd.line([(w * x / 20, h * 0.3), (w * x / 20 + 34, h * 0.7)], fill=GREY, width=9)
    d._image.paste(c, (0, 0), m)


def glyph(ch, size, col, face="headline"):
    from lino_motion import FONTS
    f = ImageFont.truetype(FONTS[face], size)
    def dr(d, w, h):
        x0, y0, x1, y1 = d.textbbox((0, 0), ch, font=f); d.text(((w - (x1 - x0)) / 2 - x0, (h - (y1 - y0)) / 2 - y0), ch, font=f, fill=col)
    return dr


def board(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((30, 30, w - 30, h - 30), fill=GREY)
    for k in range(140):
        x = 44 + (k * 97) % (w - 88); y = 44 + (k * 53) % (h - 88); d.ellipse((x, y, x + 10, y + 10), fill=INK)


def board_slots(labels_font):
    def dr(d, w, h):
        board(d, w, h)
        n = 5; sw = (w - 120) / n
        for k in range(n):
            x = 60 + k * sw
            d.rectangle((x + 14, h * 0.18, x + sw - 14, h * 0.72), fill=WH, outline=INK, width=12)
    return dr


def pin(d, w, h):
    d.line([(w / 2, h * 0.45), (w / 2, h)], fill=INK, width=9); d.ellipse((w * 0.12, 0, w * 0.88, h * 0.56), fill=SF)
    d.ellipse((w * 0.3, h * 0.1, w * 0.48, h * 0.24), fill=WH)


# ---------------------------------------------------------------- geranium, objects
CLUSTER = [(0.30, 0.30), (0.50, 0.22), (0.70, 0.30), (0.22, 0.52), (0.42, 0.48), (0.60, 0.47), (0.78, 0.52), (0.34, 0.70), (0.52, 0.68), (0.68, 0.72)]


def blossom(d, cx, cy, r, col):
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        x, y = cx + r * 0.55 * math.cos(a), cy + r * 0.55 * math.sin(a)
        d.ellipse((x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5), fill=col, outline=INK, width=6)
    d.ellipse((cx - r * 0.16, cy - r * 0.16, cx + r * 0.16, cy + r * 0.16), fill=INK)


def geranium(d, w, h, col=PINK, stem=True):
    if stem:
        d.line([(w * 0.5, h * 0.78), (w * 0.5, h)], fill=INK, width=22)
        d.ellipse((w * 0.14, h * 0.84, w * 0.48, h * 0.98), fill=INK); d.ellipse((w * 0.52, h * 0.82, w * 0.88, h * 0.97), fill=INK)
        for x0 in (0.2, 0.6):
            for k in range(4): d.line([(w * (x0 + 0.03 + k * 0.06), h * 0.87), (w * (x0 + 0.06 + k * 0.06), h * 0.95)], fill=GREY, width=5)
    for x, y in CLUSTER:
        blossom(d, w * x, h * y * 0.95, w * 0.13, col)


def pot(d, w, h):
    d.polygon([(w * 0.1, 0), (w * 0.9, 0), (w * 0.76, h), (w * 0.24, h)], fill=INK)
    d.rectangle((w * 0.06, 0, w * 0.94, h * 0.16), fill=INK)
    for k in range(5): d.line([(w * (0.22 + k * 0.14), h * 0.24), (w * (0.27 + k * 0.12), h * 0.92)], fill=GREY, width=10)


def diary(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((22, 22, w - 22, h - 22), fill=WH)
    for k in range(9): d.line([(44, 60 + k * (h - 100) / 9), (w - 44, 60 + k * (h - 100) / 9)], fill=GREY, width=6)
    d.rectangle((0, 0, 30, h), fill=INK)


def diary_page(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((24, 24, w - 24, h - 24), fill=WH)
    for k in range(6):
        y = 120 + k * (h - 170) / 6
        d.line([(50, y), (w - 50, y)], fill=INK, width=5)
    d.line([(210, 80), (210, h - 50)], fill=INK, width=5)
    d.rectangle((50, 40, w - 50, 90), fill=GREY)


def cloud_row(kind):
    def dr(d, w, h):
        if kind in ("cloud", "rain"):
            for k, (x, r) in enumerate([(0.3, 0.32), (0.45, 0.4), (0.6, 0.3)]):
                d.ellipse((w * x - h * r, h * 0.5 - h * r, w * x + h * r, h * 0.5 + h * r), fill=INK)
            if kind == "rain":
                for k in range(4): d.line([(w * (0.3 + k * 0.1), h * 0.85), (w * (0.27 + k * 0.1), h)], fill=INK, width=6)
        elif kind == "sun":
            d.ellipse((w * 0.4 - h * 0.3, h * 0.2, w * 0.4 + h * 0.3, h * 0.8), fill=SF, outline=INK, width=5)
        d.text((w * 0.72, h * 0.25), "", fill=INK)
        for k in range(3): d.line([(w * (0.72 + k * 0.06), h * 0.3), (w * (0.72 + k * 0.06), h * 0.75)], fill=INK, width=7)
    return dr


def candle(d, w, h):
    d.rectangle((w * 0.36, h * 0.36, w * 0.64, h), fill=WH, outline=INK, width=12)
    for k in range(4): d.line([(w * 0.42, h * (0.45 + k * 0.13)), (w * 0.58, h * (0.47 + k * 0.13))], fill=GREY, width=6)
    d.line([(w / 2, h * 0.36), (w / 2, h * 0.28)], fill=INK, width=7)


def flame(d, w, h):
    d.ellipse((w * 0.28, 0, w * 0.72, h), fill=SF); d.ellipse((w * 0.42, h * 0.45, w * 0.58, h * 0.9), fill=WH)


def window(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((44, 44, w - 44, h - 44), fill=GREY)
    d.rectangle((w / 2 - 16, 44, w / 2 + 16, h - 44), fill=INK); d.rectangle((44, h / 2 - 16, w - 44, h / 2 + 16), fill=INK)
    for k in range(6): d.line([(60 + k * 40, h * 0.1), (100 + k * 40, h * 0.4)], fill=LGREY, width=6)


def man_back(d, w, h, hat=False):
    """a carved man seen from behind: head, collar, long coat (solid ink, carved folds)"""
    cx = w / 2
    d.ellipse((cx - w * 0.17, 0, cx + w * 0.17, h * 0.2), fill=INK)
    d.polygon([(cx - w * 0.2, h * 0.18), (cx + w * 0.2, h * 0.18), (cx + w * 0.48, h * 0.42), (cx + w * 0.42, h), (cx - w * 0.42, h), (cx - w * 0.48, h * 0.42)], fill=INK)
    for k in range(5): d.line([(cx - w * 0.3 + k * w * 0.15, h * 0.45), (cx - w * 0.33 + k * w * 0.16, h * 0.97)], fill=GREY, width=8)
    d.line([(cx, h * 0.2), (cx, h * 0.97)], fill=GREY, width=5)


def head_profile(d, w, h, face_right=True, blank=False, col=INK):
    """a carved head and shoulders in profile"""
    s = 1 if face_right else -1; cx = w / 2
    d.ellipse((cx - w * 0.28, h * 0.05, cx + w * 0.28, h * 0.6), fill=col)
    d.polygon([(cx + s * w * 0.24, h * 0.3), (cx + s * w * 0.36, h * 0.4), (cx + s * w * 0.24, h * 0.44)], fill=col)   # nose
    d.rectangle((cx - w * 0.12, h * 0.55, cx + w * 0.12, h * 0.68), fill=col)
    d.chord((cx - w * 0.48, h * 0.62, cx + w * 0.48, h * 1.35), 180, 360, fill=col)
    if not blank:
        ex = cx + s * w * 0.13; d.ellipse((ex - w * 0.03, h * 0.25, ex + w * 0.03, h * 0.3), fill=WH)
        for k in range(4): d.arc((cx - w * 0.22, h * (0.08 + k * 0.04), cx + w * 0.22, h * (0.5 + k * 0.04)), 200 if face_right else 270, 270 if face_right else 340, fill=GREY, width=6)
    else:
        d.ellipse((cx - w * 0.2, h * 0.13, cx + w * 0.2, h * 0.52), fill=GREY)


def head_front(d, w, h, eyes=True):
    cx = w / 2
    d.ellipse((cx - w * 0.3, h * 0.04, cx + w * 0.3, h * 0.62), fill=INK)
    d.rectangle((cx - w * 0.12, h * 0.58, cx + w * 0.12, h * 0.7), fill=INK)
    d.chord((cx - w * 0.5, h * 0.64, cx + w * 0.5, h * 1.4), 180, 360, fill=INK)
    if eyes:
        for s in (-1, 1): d.ellipse((cx + s * w * 0.13 - 14, h * 0.3, cx + s * w * 0.13 + 14, h * 0.34), fill=WH)
        d.line([(cx - w * 0.08, h * 0.48), (cx + w * 0.08, h * 0.48)], fill=WH, width=6)
    for k in range(4): d.line([(cx - w * 0.3 + k * w * 0.2, h * 0.75), (cx - w * 0.33 + k * w * 0.22, h)], fill=GREY, width=8)


def mother(d, w, h):
    cx = w / 2
    d.ellipse((cx - w * 0.17, 0, cx + w * 0.17, h * 0.2), fill=INK)
    d.ellipse((cx - w * 0.22, -h * 0.03, cx + w * 0.22, h * 0.09), fill=GREY)                      # bonnet
    d.ellipse((cx - w * 0.07, h * 0.08, cx - w * 0.03, h * 0.1), fill=WH); d.ellipse((cx + w * 0.03, h * 0.08, cx + w * 0.07, h * 0.1), fill=WH)
    d.polygon([(cx - w * 0.2, h * 0.2), (cx + w * 0.2, h * 0.2), (cx + w * 0.5, h), (cx - w * 0.5, h)], fill=INK)
    d.rectangle((cx - w * 0.3, h * 0.33, cx + w * 0.3, h * 0.42), fill=GREY)                         # folded arms
    d.line([(cx - w * 0.3, h * 0.33), (cx + w * 0.3, h * 0.42)], fill=INK, width=8)
    for k in range(5): d.line([(cx - w * 0.36 + k * w * 0.18, h * 0.5), (cx - w * 0.42 + k * w * 0.21, h * 0.98)], fill=GREY, width=8)


def man_front(d, w, h, squint=False):
    cx = w / 2
    d.ellipse((cx - w * 0.17, 0, cx + w * 0.17, h * 0.2), fill=INK)
    if squint:
        for s in (-1, 1): d.line([(cx + s * w * 0.09 - 12, h * 0.09), (cx + s * w * 0.09 + 12, h * 0.09)], fill=WH, width=5)
    else:
        for s in (-1, 1): d.ellipse((cx + s * w * 0.08 - 7, h * 0.08, cx + s * w * 0.08 + 7, h * 0.1), fill=WH)
    d.polygon([(cx - w * 0.2, h * 0.2), (cx + w * 0.2, h * 0.2), (cx + w * 0.44, h * 0.42), (cx + w * 0.4, h), (cx - w * 0.4, h), (cx - w * 0.44, h * 0.42)], fill=INK)
    for k in range(4): d.ellipse((cx - 8, h * (0.28 + k * 0.1), cx + 8, h * (0.28 + k * 0.1) + 16), fill=WH)
    for k in range(4): d.line([(cx - w * 0.3 + k * w * 0.2, h * 0.5), (cx - w * 0.33 + k * w * 0.22, h * 0.97)], fill=GREY, width=8)


def stockings(d, w, h, col=INK):
    for x0 in (0.18, 0.56):
        d.polygon([(w * x0, 0), (w * (x0 + 0.24), 0), (w * (x0 + 0.22), h * 0.8), (w * (x0 + 0.3), h * 0.92), (w * (x0 + 0.26), h), (w * (x0 + 0.04), h), (w * (x0 + 0.02), h * 0.8)], fill=col)
        for k in range(6): d.line([(w * (x0 + 0.04), h * (0.08 + k * 0.12)), (w * (x0 + 0.2), h * (0.08 + k * 0.12))], fill=GREY, width=6)


def cherry(d, w, h):
    d.line([(w * 0.5, h * 0.05), (w * 0.3, h * 0.5)], fill=INK, width=10); d.line([(w * 0.5, h * 0.05), (w * 0.72, h * 0.52)], fill=INK, width=10)
    d.ellipse((w * 0.5, 0, w * 0.75, h * 0.14), fill=INK)
    for cx in (0.3, 0.72):
        d.ellipse((w * cx - w * 0.22, h * 0.45, w * cx + w * 0.22, h * 0.95), fill=INK)
        d.ellipse((w * cx - w * 0.12, h * 0.55, w * cx - w * 0.04, h * 0.65), fill=WH)


def grass(d, w, h):
    for k in range(13):
        x = w * (0.08 + k * 0.07); d.polygon([(x - 14, h), (x + 14, h), (x + (k % 3 - 1) * 30, h * (0.1 + (k % 4) * 0.08))], fill=INK)
    d.rectangle((0, h * 0.9, w, h), fill=INK)


def sky_icon(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((14, 14, w - 14, h - 14), fill=WH)
    for k, (x, y, r) in enumerate([(0.3, 0.45, 0.14), (0.45, 0.38, 0.18), (0.6, 0.45, 0.13)]):
        d.ellipse((w * x - w * r, h * y - w * r * 0.7, w * x + w * r, h * y + w * r * 0.7), fill=GREY)
    for k in range(5): d.line([(30, h * (0.7 + k * 0.05)), (w - 30, h * (0.7 + k * 0.05))], fill=LGREY, width=4)


def man_icon(d, w, h, col=INK):
    d.ellipse((w * 0.32, 0, w * 0.68, h * 0.34), fill=col)
    d.chord((w * 0.08, h * 0.38, w * 0.92, h * 1.6), 180, 360, fill=col)


def hall(d, w, h):
    """rows of listeners seen from behind (heads and shoulders, solid ink coats)"""
    for row in range(3):
        y = h * (0.42 + row * 0.2); r = 34 + row * 8; n = 7 + row
        for k in range(n):
            x = w * (k + 0.5 + (0.5 if row % 2 else 0)) / (n + 0.5)
            d.ellipse((x - r, y - r, x + r, y + r), fill=INK)
            d.chord((x - r * 2.2, y + r * 0.5, x + r * 2.2, y + r * 4), 180, 360, fill=INK)
            d.line([(x, y + r), (x, y + r * 2.2)], fill=GREY, width=5)
    d.rectangle((0, h - 30, w, h), fill=INK)


def lectern(d, w, h):
    d.polygon([(w * 0.1, 0), (w * 0.9, 0), (w * 0.75, h * 0.2), (w * 0.25, h * 0.2)], fill=INK)
    d.rectangle((w * 0.4, h * 0.2, w * 0.6, h), fill=INK); d.rectangle((w * 0.15, h * 0.92, w * 0.85, h), fill=INK)
    for k in range(3): d.line([(w * 0.45, h * (0.3 + k * 0.2)), (w * 0.55, h * (0.36 + k * 0.2))], fill=GREY, width=6)


def man_front_full(d, w, h):
    man_front(d, w, h)


def tag(d, w, h):
    d.polygon([(0, h * 0.5), (w * 0.2, 0), (w, 0), (w, h), (w * 0.2, h)], fill=INK)
    d.ellipse((w * 0.12, h * 0.4, w * 0.22, h * 0.6), fill=WH)
    for k in range(3): d.line([(w * 0.34, h * (0.3 + k * 0.2)), (w * 0.9, h * (0.3 + k * 0.2))], fill=GREY, width=10)


def tin(d, w, h):
    d.rectangle((w * 0.1, h * 0.2, w * 0.9, h), fill=INK); d.ellipse((w * 0.1, h * 0.1, w * 0.9, h * 0.3), fill=GREY, outline=INK, width=10)
    d.arc((w * 0.2, -h * 0.15, w * 0.8, h * 0.35), 180, 360, fill=INK, width=10)
    d.polygon([(w * 0.3, h * 0.2), (w * 0.45, h * 0.2), (w * 0.4, h * 0.45)], fill=GREY)
    for k in range(4): d.line([(w * 0.2, h * (0.45 + k * 0.13)), (w * 0.8, h * (0.45 + k * 0.13))], fill=GREY, width=8)


def cross(d, w, h):
    d.line([(10, 10), (w - 10, h - 10)], fill=INK, width=26); d.line([(w - 10, 10), (10, h - 10)], fill=INK, width=26)


def frame_box(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((18, 18, w - 18, h - 18), fill=WH)


def icon_flower(d, w, h): geranium(d, w, h, col=LGREY)


def icon_beam(d, w, h):
    d.ellipse((w * 0.04, h * 0.36, w * 0.3, h * 0.64), fill=SF, outline=INK, width=8)
    for k in range(-2, 3): d.line([(w * 0.3, h * 0.5), (w * 0.96, h * 0.5 + k * h * 0.13)], fill=INK, width=14)


def icon_eye(d, w, h):
    d.ellipse((w * 0.1, h * 0.1, w * 0.9, h * 0.9), fill=INK); d.ellipse((w * 0.18, h * 0.18, w * 0.82, h * 0.82), fill=GREY)
    d.ellipse((w * 0.12, h * 0.36, w * 0.36, h * 0.64), fill=INK)


def arrow(d, w, h, col=SF):
    d.rectangle((0, h * 0.38, w * 0.76, h * 0.62), fill=col); d.polygon([(w * 0.72, 0), (w, h / 2), (w * 0.72, h)], fill=col)


def shelf(d, w, h):
    d.rectangle((0, h - 46, w, h - 10), fill=INK)
    for k in range(8): d.line([(k * w / 8, h - 40), (k * w / 8 + 40, h - 16)], fill=GREY, width=5)


def jar(d, w, h):
    d.rounded_rectangle((w * 0.12, h * 0.14, w * 0.88, h), 34, fill=WH, outline=INK, width=16)
    d.rectangle((w * 0.06, 0, w * 0.94, h * 0.14), fill=INK)
    for k in range(3): d.line([(w * 0.2, h * (0.25 + k * 0.08)), (w * 0.3, h * (0.22 + k * 0.08))], fill=LGREY, width=6)
    for x in (0.38, 0.62):
        d.ellipse((w * x - 46, h * 0.56 - 40, w * x + 46, h * 0.56 + 40), fill=GREY, outline=INK, width=8)


def ruler(d, w, h):
    d.rectangle((0, h * 0.45, w, h * 0.56), fill=INK)
    for k in range(16): x = w * k / 15; d.rectangle((x - 4, h * 0.18 if k in (0, 15) else h * 0.32, x + 4, h * 0.45), fill=INK)


def empty_block(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((48, 48, w - 48, h - 48), fill=WH)


def underline(d, w, h, col=SF):
    d.rectangle((0, h * 0.25, w, h * 0.75), fill=col)


def ring_mark(d, w, h, col=SF, width=16):
    d.ellipse((width // 2, width // 2, w - width // 2, h - width // 2), outline=col, width=width)


def rect_fill(col):
    return lambda d, w, h: d.rectangle((0, 0, w, h), fill=col)


def coat(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK)
    for k in range(4): d.ellipse((w / 2 - 14, 40 + k * (h - 80) / 4, w / 2 + 14, 68 + k * (h - 80) / 4), fill=WH)
    for k in range(6): d.line([(w * 0.15 + k * w * 0.12, 20), (w * 0.12 + k * w * 0.13, h - 20)], fill=GREY, width=7)


def quill(d, w, h):
    d.polygon([(w * 0.95, h * 0.02), (w * 0.62, h * 0.4), (w * 0.12, h * 0.98), (w * 0.4, h * 0.45), (w * 0.85, h * 0.0)], fill=INK)
    for k in range(9): d.line([(w * (0.9 - k * 0.07), h * (0.05 + k * 0.09)), (w * (0.98 - k * 0.07), h * (0.1 + k * 0.09))], fill=GREY, width=5)


def shop_window(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((50, 110, w - 50, h - 50), fill=WH)
    d.rectangle((50, 30, w - 50, 90), fill=GREY)
    for k in range(10): d.line([(60 + k * (w - 120) / 10, 140), (60 + k * (w - 120) / 10 + 30, 200)], fill=LGREY, width=5)


def shutter(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK)
    for k in range(7): d.line([(20, 30 + k * (h - 60) / 7), (w - 20, 30 + k * (h - 60) / 7)], fill=GREY, width=8)
    d.ellipse((w * 0.6, h * 0.4, w * 0.68, h * 0.46), fill=WH)


def pane(d, w, h):
    d.rectangle((0, 0, w, h), fill=SKY)
    d.rectangle((0, 0, w, 16), fill=INK); d.rectangle((0, h - 16, w, h), fill=INK); d.rectangle((0, 0, 16, h), fill=INK); d.rectangle((w - 16, 0, w, h), fill=INK)
    for k in range(5): d.line([(w * (0.15 + k * 0.08), h * 0.1), (w * (0.05 + k * 0.08), h * 0.4)], fill=WH, width=8)


def neq(d, w, h, eq=False):
    d.rectangle((0, h * 0.28, w, h * 0.4), fill=INK); d.rectangle((0, h * 0.6, w, h * 0.72), fill=INK)
    if not eq: d.line([(w * 0.7, 0), (w * 0.3, h)], fill=INK, width=26)


def tick(d, w, h):
    d.line([(w * 0.08, h * 0.55), (w * 0.38, h * 0.88), (w * 0.94, h * 0.08)], fill=INK, width=30)
