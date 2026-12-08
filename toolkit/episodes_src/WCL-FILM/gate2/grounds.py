"""Carved scene grounds we draw ourselves (v2 frame upgrade "Full frames", Sam, 8 Dec 2026), for made shots with no fitting
public-domain engraving. Drawn on a white 1920x1080 canvas and pulled through the flat press: GREY / LGREY areas become
carved line tints, INK is solid block, the object inks (WOOD, LEAF, BLUE, SC) print as their own colour blocks.
Each keeps a calm, lighter zone where the shot's subject lands (named in the docstring) so the subject reads."""
import math, random
from drawings import INK, GREY, LGREY, WH, SF, WOOD, LEAF, BLUE, SC


def _planks(d, box, n, col=WOOD, seam=INK):
    x0, y0, x1, y1 = box
    d.rectangle(box, fill=col)
    for k in range(1, n):
        y = y0 + (y1 - y0) * k / n
        d.line([(x0, y), (x1, y)], fill=seam, width=5)
    rnd = random.Random(3)
    for k in range(60):                                       # wood grain cuts
        y = rnd.uniform(y0 + 6, y1 - 6); x = rnd.uniform(x0, x1 - 200)
        d.line([(x, y), (x + rnd.uniform(80, 260), y + rnd.uniform(-3, 3))], fill=seam, width=2)


def surgery(d, w, h):
    """1844 night room where the eye is cut: a dark panelled wall, a candle glow (saffron) upper left, a wooden table
    across the bottom third. Calm zone: centre 500-1400 x 120-760 (the eye, the ring)."""
    d.rectangle((0, 0, w, h), fill=INK)
    for k in range(7):                                        # wall panels carved in light tint
        x = 40 + k * 270
        d.rectangle((x, 60, x + 230, 700), fill=GREY, outline=INK, width=10)
    d.rectangle((0, 0, w, 50), fill=INK)
    d.ellipse((90, 120, 470, 500), fill=LGREY)                # candle glow
    d.ellipse((210, 240, 350, 380), fill=SF)
    d.rectangle((270, 330, 290, 470), fill=WH); d.ellipse((262, 300, 298, 345), fill=SF)
    _planks(d, (0, 760, w, h), 4)
    d.rectangle((0, 740, w, 770), fill=INK)


def corkwall(d, w, h):
    """a study wall behind the case board: striped paper in carved tint, a wooden dado rail and floorboards.
    The board covers the middle; the wall shows round its edges."""
    d.rectangle((0, 0, w, h), fill=WH)
    for x in range(0, w, 60):
        d.rectangle((x, 0, x + 26, 900), fill=LGREY)
    d.rectangle((0, 880, w, 930), fill=WOOD, outline=INK, width=6)
    _planks(d, (0, 930, w, h), 3)


def museum(d, w, h):
    """a museum case: dark wooden cabinet frame, glass shelves in light tint, a brass-saffron label rail.
    Calm zone: the middle shelf 300-1600 x 150-760 (the jar, the label)."""
    d.rectangle((0, 0, w, h), fill=WOOD)
    d.rectangle((70, 60, w - 70, 820), fill=INK)
    d.rectangle((100, 90, w - 100, 790), fill=LGREY)
    for x in (640, 1280):
        d.rectangle((x - 10, 90, x + 10, 790), fill=INK)
    for k in range(40):                                       # glass glints cut as white strokes
        x = 120 + (k * 137) % (w - 260); y = 110 + (k * 71) % 640
        d.line([(x, y), (x + 40, y - 40)], fill=WH, width=4)
    d.rectangle((70, 820, w - 70, 880), fill=SF, outline=INK, width=6)
    _planks(d, (0, 900, w, h), 2)


def lab(d, w, h):
    """a lab of today (2025): pale tiled wall, a dark bench with sample racks, a blue-lit monitor at right.
    Calm zone: centre 560-1360 x 150-800 (the empty block)."""
    d.rectangle((0, 0, w, h), fill=WH)
    for y in range(0, 760, 90):
        for x in range(0, w, 150):
            d.rectangle((x + 4, y + 4, x + 146, y + 86), fill=LGREY)
    d.rectangle((0, 760, w, h), fill=INK)
    d.rectangle((0, 760, w, 790), fill=GREY)
    for k in range(9):                                        # sample tubes in a rack, left
        d.rounded_rectangle((60 + k * 46, 560, 92 + k * 46, 760), 14, fill=WH, outline=INK, width=6)
        d.rectangle((62 + k * 46, 680, 90 + k * 46, 756), fill=BLUE if k % 3 else SC)
    d.rectangle((40, 700, 480, 760), fill=INK)
    d.rectangle((1500, 380, 1860, 640), fill=INK); d.rectangle((1520, 400, 1840, 620), fill=BLUE)
    for k in range(5): d.line([(1550, 430 + k * 36), (1550 + 60 * (k + 1), 430 + k * 36)], fill=WH, width=8)
    d.rectangle((1660, 640, 1700, 760), fill=INK)


def writing(d, w, h):
    """Dalton's writing desk: a wooden desk top filling the lower half, an inkwell and quill at right, a window with
    daylight-blue panes upper left, plastered wall in tint. Calm zone: centre 420-1500 x 80-1000 (pages)."""
    d.rectangle((0, 0, w, h), fill=LGREY)
    d.rectangle((60, 60, 380, 520), fill=WOOD, outline=INK, width=10)
    for i in range(2):
        for j in range(3):
            d.rectangle((84 + i * 146, 84 + j * 142, 210 + i * 146, 206 + j * 142), fill=BLUE)
    _planks(d, (0, 600, w, h), 5)
    d.rectangle((0, 586, w, 610), fill=INK)
    d.ellipse((1700, 760, 1860, 840), fill=INK); d.rectangle((1710, 690, 1850, 800), fill=INK)
    d.line([(1780, 700), (1900, 420)], fill=WH, width=10); d.line([(1820, 610), (1900, 420)], fill=GREY, width=18)


def parlour(d, w, h):
    """a plain Quaker parlour, Kendal 1790s: wainscot in wood, plain plastered wall in light tint, a sash window with
    daylight-blue panes centre-left, floorboards. Calm zone: 200-1800 x 100-950 (three figures)."""
    d.rectangle((0, 0, w, h), fill=WH)
    for x in range(0, w, 34): d.line([(x, 0), (x + 20, 560)], fill=LGREY, width=10)
    d.rectangle((760, 80, 1160, 520), fill=WOOD, outline=INK, width=12)
    for i in range(3):
        for j in range(2):
            d.rectangle((786 + i * 124, 104 + j * 200, 898 + i * 124, 290 + j * 200), fill=BLUE)
    d.rectangle((0, 560, w, 820), fill=WOOD, outline=INK, width=8)
    for x in range(0, w, 240): d.rectangle((x + 20, 590, x + 220, 790), outline=INK, width=6)
    _planks(d, (0, 820, w, h), 3)


def meadow(d, w, h):
    """an open landscape in daylight: blue sky with cut cloud bands, green rolling fields, a hedge line, a cherry tree
    at far right. Calm zone: centre 480-1880 x 380-900 (three objects)."""
    d.rectangle((0, 0, w, 560), fill=BLUE)
    for k, (x, y, r) in enumerate([(300, 140, 90), (420, 120, 120), (560, 150, 80), (1300, 100, 100), (1450, 90, 130), (1600, 120, 90)]):
        d.ellipse((x - r * 1.6, y - r * 0.7, x + r * 1.6, y + r * 0.7), fill=WH)
    pts = [(0, 560)] + [(x, 520 + 40 * math.sin(x / 260)) for x in range(0, w + 40, 40)] + [(w, h), (0, h)]
    d.polygon(pts, fill=LEAF)
    for k in range(10):
        y = 600 + k * 50
        d.line([(0, y), (w, y + 30 * math.sin(k))], fill=INK, width=3)
    for x in range(0, w, 90): d.ellipse((x, 470, x + 120, 560), fill=INK)          # hedge
    d.rectangle((1820, 260, 1850, 560), fill=WOOD)


def darkroom(d, w, h):
    """Newton's darkened room: solid dark walls, a shuttered window at right with one hole, a saffron beam of daylight
    crossing to the left. Calm zone: left 260-1000 (portrait) stays in the dark."""
    d.rectangle((0, 0, w, h), fill=INK)
    for k in range(5): d.rectangle((60 + k * 380, 40, 360 + k * 380, 760), outline=GREY, width=6)
    d.polygon([(1640, 470), (1660, 500), (620, 1080), (380, 1080)], fill=SF)
    _planks(d, (0, 900, w, h), 2, col=GREY)
