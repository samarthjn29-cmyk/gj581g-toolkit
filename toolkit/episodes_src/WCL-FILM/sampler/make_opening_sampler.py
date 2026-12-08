"""WCL-FILM opening sampler (Sam, 8 Dec 2026, 10:43: "Go ahead" - the 60-90 s opening in the new pieces, before Gate 1).
Narration: 00_eyes_paced_160wpm.wav (whole) + a printed chapter card + the start of 01_flower_paced_160wpm.wav (to "this
week."). Built only with lino_motion on the motion-study rules (styles/LINOCUT_MOTION_STUDY_2026-12-08.md): one drawing
clock (10/s), print breath, one piece travelling at a time, words on the paper, hard cuts, two reverse prints (the title
promise; the chapter card), colour as an event (geranium pink and Dalton's sky-blue roll in on their words).
Visual upgrades used: carved chapter card in a frame (7), portrait from a public-domain engraving with carved name (2),
map printed over the real old map with a saffron ring (2), grid of five suspects (Pinterest grid), one look per shot.
Sources (registered): SRC-004 Dalton portrait (Turner 1834 engraving), SRC-033 Bowen 1760 Cumberland & Westmorland map.
Run from toolkit/library:  python3 ../episodes_src/WCL-FILM/sampler/make_opening_sampler.py VOICE_DIR OUT_DIR"""
import json, math, os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

LIB = os.path.abspath(os.getcwd())
sys.path.insert(0, os.path.join(LIB, "scripts", "assets"))
from lino_motion import Scene, Piece, FONTS
VOICE, OUT = sys.argv[1], sys.argv[2]
os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(OUT, "blocks")
PAPER = os.path.join(LIB, "public/assets/sources/linocut/paper.jpg")
SRCD = os.path.join(LIB, "public/assets/sources")
INK, SF, WH, GREY = (30, 23, 18), (232, 169, 42), (255, 255, 255), (128, 128, 128)
PINK, SKY = (235, 127, 172), (142, 197, 234)
PAPER_TXT = (239, 230, 210)

# ---------------------------------------------------------------- timeline: 00_eyes, a card, then 01_flower
W0 = json.load(open(os.path.join(VOICE, "00_eyes_paced_words.json")))
W1 = json.load(open(os.path.join(VOICE, "01_flower_paced_words.json")))
D0 = 69.36
CARD0, CARD1 = 69.9, 72.3            # the printed chapter card sits in the silence between the two files
F1 = CARD1                           # 01_flower starts here
END = F1 + 15.75                     # "...walked past this week."
WORDS = [(w.strip(".,?!'\"").lower(), a) for w, a, b in W0] + [(w.strip(".,?!'\"").lower(), a + F1) for w, a, b in W1 if a < 15.6]


def gw(word, after=0.0):
    word = word.lower()
    for w, a in WORDS:
        if a >= after - 1e-6 and w.startswith(word):
            return a
    raise KeyError(word)


SHOTS = []      # (name, t0, t1, build, kw)


def shot(name, t0, t1, **kw):
    def deco(fn):
        SHOTS.append((name, t0, t1, fn, kw)); return fn
    return deco


def font(size, face="headline"):
    return ImageFont.truetype(FONTS[face], size)


def img_piece(S, name, path, size, mode="carve", flags=(), variants=3, crop=None, boil=10):
    """a registered picture pressed as a block (carve: our carving of it; ink: the evidence printed)"""
    def make():
        im = Image.open(path).convert("RGB")
        if crop: im = im.crop(crop)
        s = min(size[0] / im.width, size[1] / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        c = Image.new("RGB", size, WH); c.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2)); return c
    key = f"{path}|{crop}|{size}"
    p = Piece(name, S._printed(key, make, mode, tuple(flags), variants), boil=boil)
    p.subject = set(); S.pieces.append(p); S.spec.append(["img", name, key, mode, flags, variants]); return p


# ---------------------------------------------------------------- drawings
def eye_side(d, w, h, back=False):
    cx, cy, r = w * 0.5, h * 0.5, h * 0.42
    if not back:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        d.ellipse((cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18), fill=GREY)          # carved tint inside
        d.chord((cx - r - 40, cy - r * 0.55, cx - r + 60, cy + r * 0.55), 90, 270, fill=INK)   # cornea bulge
        d.ellipse((cx - r * 0.78, cy - r * 0.32, cx - r * 0.38, cy + r * 0.32), fill=INK)     # lens
        d.rectangle((cx + r * 0.35, 0, w, h), fill=WH)                                        # the back is its own block
    else:
        d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=INK)
        d.ellipse((cx - r + 18, cy - r + 18, cx + r - 18, cy + r - 18), fill=GREY)
        d.rectangle((0, 0, cx + r * 0.35 + 6, h), fill=WH)


def blade(d, w, h):
    d.rounded_rectangle((w * 0.62, h * 0.42, w * 0.98, h * 0.58), 12, fill=INK)          # handle
    d.polygon([(w * 0.02, h * 0.5), (w * 0.62, h * 0.38), (w * 0.62, h * 0.62)], fill=INK)
    d.line([(w * 0.04, h * 0.52), (w * 0.6, h * 0.6)], fill=SF, width=9)                     # the edge: the cut


def ring(d, w, h):
    d.ellipse((10, 10, w - 10, h - 10), fill=INK); d.ellipse((w * 0.22, h * 0.22, w * 0.78, h * 0.78), fill=WH)
    for k in range(10):
        a = k * math.pi / 5; d.line([(w / 2 + w * 0.3 * math.cos(a), h / 2 + h * 0.3 * math.sin(a)), (w / 2 + w * 0.44 * math.cos(a), h / 2 + h * 0.44 * math.sin(a))], fill=GREY, width=10)


def forceps(d, w, h):
    d.line([(w * 0.5, 0), (w * 0.3, h)], fill=INK, width=22); d.line([(w * 0.5, 0), (w * 0.7, h)], fill=INK, width=22)
    d.ellipse((w * 0.42, -10, w * 0.58, 40), fill=INK)


def swatch(d, w, h):
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).ellipse((0, 0, w, h), fill=255)
    c = Image.new("RGB", (w, h), WH); _swatch(ImageDraw.Draw(c), w, h); d._image.paste(c, (0, 0), m)    # seen only through the window


def _swatch(d, w, h):
    pts = [(w * x / 20, h * 0.25 + 26 * math.sin(x / 3)) for x in range(21)] + [(w * x / 20, h * 0.75 + 26 * math.sin(x / 3)) for x in range(20, -1, -1)]
    d.polygon(pts, fill=INK)
    for x in range(2, 20, 3): d.line([(w * x / 20, h * 0.34), (w * x / 20 + 30, h * 0.66)], fill=GREY, width=8)


def glyph(ch, size, col):
    f = font(size)
    def dr(d, w, h):
        x0, y0, x1, y1 = d.textbbox((0, 0), ch, font=f); d.text(((w - (x1 - x0)) / 2 - x0, (h - (y1 - y0)) / 2 - y0), ch, font=f, fill=col)
    return dr


def board(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((26, 26, w - 26, h - 26), fill=GREY)
    for k in range(60):
        x = 40 + (k * 97) % (w - 80); y = 40 + (k * 53) % (h - 80); d.ellipse((x, y, x + 9, y + 9), fill=INK)


def pin(d, w, h):
    d.line([(w / 2, h * 0.45), (w / 2, h)], fill=INK, width=8); d.ellipse((w * 0.15, 0, w * 0.85, h * 0.55), fill=SF)


def blossom(d, cx, cy, r, col):
    for k in range(5):
        a = k * 2 * math.pi / 5 - math.pi / 2
        x, y = cx + r * 0.55 * math.cos(a), cy + r * 0.55 * math.sin(a)
        d.ellipse((x - r * 0.5, y - r * 0.5, x + r * 0.5, y + r * 0.5), fill=col, outline=INK, width=6)
    d.ellipse((cx - r * 0.16, cy - r * 0.16, cx + r * 0.16, cy + r * 0.16), fill=INK)


CLUSTER = [(0.30, 0.30), (0.50, 0.22), (0.70, 0.30), (0.22, 0.52), (0.42, 0.48), (0.60, 0.47), (0.78, 0.52), (0.34, 0.70), (0.52, 0.68), (0.68, 0.72)]


def geranium(d, w, h, side="all", col=PINK, stem=True):
    if stem:
        d.line([(w * 0.5, h * 0.78), (w * 0.5, h)], fill=INK, width=20)
        d.ellipse((w * 0.18, h * 0.86, w * 0.48, h * 0.98), fill=INK); d.ellipse((w * 0.52, h * 0.84, w * 0.84, h * 0.97), fill=INK)
    for x, y in CLUSTER:
        if side == "left" and x > 0.5: continue
        if side == "right" and x <= 0.5: continue
        blossom(d, w * x, h * y * 0.95, w * 0.13, col)


def shelf(d, w, h):
    d.rectangle((0, h - 40, w, h - 10), fill=INK)
    d.rounded_rectangle((w * 0.36, h * 0.12, w * 0.64, h - 40), 30, fill=WH, outline=INK, width=14)    # the jar
    d.rectangle((w * 0.33, h * 0.06, w * 0.67, h * 0.16), fill=INK)                                   # lid
    for x in (0.45, 0.55):
        d.ellipse((w * x - 30, h * 0.5 - 30, w * x + 30, h * 0.5 + 30), fill=GREY, outline=INK, width=6)


def ruler(d, w, h):
    d.rectangle((0, h * 0.45, w, h * 0.55), fill=INK)
    for k in range(16): x = w * k / 15; d.rectangle((x - 4, h * 0.2 if k in (0, 15) else h * 0.32, x + 4, h * 0.45), fill=INK)


def empty_block(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((40, 40, w - 40, h - 40), fill=WH)


def frame_box(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((16, 16, w - 16, h - 16), fill=WH)


def icon_flower(d, w, h): geranium(d, w, h, col=GREY)


def icon_beam(d, w, h):
    d.ellipse((w * 0.05, h * 0.35, w * 0.3, h * 0.65), fill=INK)
    for k in range(-2, 3): d.line([(w * 0.3, h * 0.5), (w * 0.95, h * 0.5 + k * h * 0.12)], fill=INK, width=14)


def icon_eye(d, w, h):
    d.ellipse((w * 0.1, h * 0.1, w * 0.9, h * 0.9), fill=INK); d.ellipse((w * 0.18, h * 0.18, w * 0.82, h * 0.82), fill=GREY)
    d.ellipse((w * 0.12, h * 0.36, w * 0.36, h * 0.64), fill=INK)


def arrow(d, w, h):
    d.rectangle((0, h * 0.4, w * 0.78, h * 0.6), fill=SF); d.polygon([(w * 0.74, 0), (w, h / 2), (w * 0.74, h)], fill=SF)


def window(d, w, h):
    d.rectangle((0, 0, w, h), fill=INK); d.rectangle((40, 40, w - 40, h - 40), fill=GREY)
    d.rectangle((w / 2 - 14, 40, w / 2 + 14, h - 40), fill=INK); d.rectangle((40, h / 2 - 14, w - 40, h / 2 + 14), fill=INK)


def candle(d, w, h):
    d.rectangle((w * 0.38, h * 0.38, w * 0.62, h), fill=WH, outline=INK, width=10)
    d.line([(w / 2, h * 0.38), (w / 2, h * 0.3)], fill=INK, width=6)


def flame(d, w, h):
    d.ellipse((w * 0.3, h * 0.0, w * 0.7, h), fill=SF)


def pot(d, w, h):
    d.polygon([(w * 0.12, 0), (w * 0.88, 0), (w * 0.75, h), (w * 0.25, h)], fill=INK)
    for k in range(5): d.line([(w * (0.2 + k * 0.15), h * 0.15), (w * (0.25 + k * 0.13), h * 0.9)], fill=GREY, width=10)


# ---------------------------------------------------------------- shots
@shot("A_cut", 0.0, gw("now") - 0.05)
def _(S, w):
    e = S.piece("eye", eye_side, (720, 620)); b = S.piece("eye_back", lambda d, ww, hh: eye_side(d, ww, hh, True), (720, 620))
    S.land(e, 0.15, 900, 520); S.land(b, 0.15, 900, 520, sound=None)
    bl = S.piece("blade", blade, (620, 220))
    S.land(bl, w("cuts") - 0.05, 1290, 220, r=-60, sound=None); S.move(bl, w("cuts"), 0.5, y=640)       # the stroke
    S.events.append((w("cuts"), "gouge"))
    S.move(b, w("back"), 0.6, x=1180, y=470, r=-12)                                                      # the back lifts away
    S.lift(bl, w("back") + 0.6, sound=None)


@shot("B_window", gw("now") - 0.05, gw("make") - 0.15)
def _(S, w):
    sw = S.piece("swatch", swatch, (280, 280))
    rg = S.piece("ring", ring, (520, 520)); fc = S.piece("forceps", forceps, (200, 420))
    S.land(rg, 0.1, 960, 520); S.land(fc, w("holds"), 960, 900, sound=None); S.move(rg, w("holds"), 0.6, y=470); S.move(fc, w("holds"), 0.6, y=850)
    S.land(sw, w("looks") - 0.2, 960, 470, sound=None)                                           # seen through the window
    S.camera(w("looks"), 2.2, 1.35, 960, 480)
    c = S.caption("cap_scarlet", "scarlet", size=56); S.land(c, w("scarlet"), 1330, 470, sound=None)
    u = S.piece("u_scarlet", lambda d, ww, hh: d.rectangle((0, hh * 0.3, ww, hh * 0.7), fill=SF), (200, 22), boil=10)
    S.carve_on(u, w("scarlet") + 0.15, 0.4, 1330, 515)


@shot("C_question", gw("make") - 0.15, gw("pin") - 0.15)
def _(S, w):
    rg = S.piece("ring", ring, (560, 560)); S.land(rg, 0.0, 740, 540, sound=None)
    q = S.piece("q", glyph("?", 380, SF), (300, 420)); S.land(q, w("guess") - 0.1, 1240, 520, sound="thump")


@shot("D_pin", gw("pin") - 0.15, gw("the", gw("later")) - 0.1)
def _(S, w):
    bd = S.piece("board", board, (1100, 720)); S.land(bd, 0.0, 960, 560, sound=None)
    q = S.piece("q", glyph("?", 300, SF), (240, 330)); S.land(q, 0.0, 1500, 560, s=0.9, sound=None)
    S.move(q, 0.05, 0.5, x=960, y=540)
    p = S.piece("pin", pin, (70, 120)); S.land(p, w("pin") + 0.35, 960, 380, sound="set")


@shot("E_dalton", gw("the", gw("later")) - 0.1, gw("to", gw("dalton")) - 0.1)
def _(S, w):
    sheet = os.path.join(OUT, "dalton_sheet.png")
    if not os.path.exists(sheet):
        c = Image.new("RGB", (1920, 1080), WH); im = Image.open(os.path.join(SRCD, "dalton_turner1834.jpg")).convert("RGB")
        im = im.resize((round(im.width * 900 / im.height), 900), Image.LANCZOS); c.paste(im, (360, 90)); c.save(sheet)
    col, key = S.photo_blocks("dalton", sheet)
    S.land(key, 0.05, 960, 540, sound="set")
    nm = S.words("name", "JOHN DALTON", size=92, frame=True); S.land(nm, w("dalton") - 0.1, 1520, 540, sound="thump")
    ex = S.caption("ex", "JOHN DALTON  ·  ENGRAVING, 1834", size=26, font="mono"); S.land(ex, 0.3, 400, 1035, sound=None)


@shot("F_geranium", gw("to", gw("dalton")) - 0.1, gw("he", gw("day")) - 0.1)
def _(S, w):
    key = S.piece("ger_key", lambda d, ww, hh: geranium(d, ww, hh, col=WH), (760, 760)); S.land(key, 0.1, 960, 500)
    L = S.piece("ger_pink", lambda d, ww, hh: geranium(d, ww, hh, "left", PINK, stem=False), (760, 760))
    R = S.piece("ger_sky", lambda d, ww, hh: geranium(d, ww, hh, "right", SKY, stem=False), (760, 760))
    S.colour_in(L, w("pink"), 0.6, 960, 500); S.colour_in(R, w("sky"), 0.6, 960, 500)
    a = S.caption("c_pink", "pink", size=46); S.land(a, w("pink") + 0.2, 770, 930, sound=None)
    b = S.caption("c_sky", "almost sky-blue (to Dalton, by day)", size=46); S.land(b, w("sky") + 0.2, 1290, 930, sound=None)


@shot("G_promise", gw("he", gw("day")) - 0.1, gw("he", gw("out")) - 0.1, reverse=True)
def _(S, w):
    a = S.words("p1", "HE GAVE HIS EYES", size=120); b = S.words("p2", "TO SCIENCE", size=120)
    S.land(a, w("gave") - 0.05, 960, 440, sound="thump"); S.land(b, w("science"), 960, 640, sound="set")


@shot("H_shelf", gw("he", gw("out")) - 0.1, gw("and", gw("years")) - 0.15)
def _(S, w):
    sh = S.piece("shelf", shelf, (900, 620)); S.land(sh, w("eyes") - 0.1, 960, 400)
    r = S.piece("ruler", ruler, (1300, 120)); S.carve_on(r, w("about") - 0.2, 1.0, 960, 780)
    a = S.caption("y1", "1844", size=48); S.land(a, w("about") - 0.1, 330, 880, sound=None)
    b = S.caption("y2", "1995", size=48); S.land(b, w("years") - 0.3, 1590, 880, sound=None)
    m = S.caption("y3", "about 150 years", size=44, colour=INK); S.land(m, w("years"), 960, 960, sound=None)


@shot("I_empty", gw("and", gw("years")) - 0.15, gw("so", gw("unprecedented")) - 0.15)
def _(S, w):
    e = S.piece("empty", empty_block, (620, 620)); S.land(e, w("somewhere") - 0.1, 960, 500, sound="thump")
    y = S.caption("yr", "2025", size=64, font="mono"); S.land(y, w("blue") - 0.1, 960, 120, sound=None)
    q = S.caption("unp", "“unprecedented”", size=50); S.land(q, w("unprecedented"), 960, 900, sound=None)


@shot("J_question", gw("so", gw("unprecedented")) - 0.15, gw("we'll") - 0.15)
def _(S, w):
    a = S.words("q1", "Where is the colour you see", size=96, frame=False); b = S.words("q2", "actually made?", size=96)
    S.land(a, w("where") - 0.1, 960, 450, sound="set"); S.land(b, w("made") - 0.1, 960, 610, sound="thump")


@shot("K_suspects", gw("we'll") - 0.15, gw("it", 67.0) - 0.15)
def _(S, w):
    xs = [300, 630, 960, 1290, 1620]
    for k, x in enumerate(xs):
        f = S.piece(f"box{k}", frame_box, (290, 360)); S.land(f, w("suspects") - 0.15, x, 500, sound="set" if k == 0 else None)
    icons = [(icon_flower, w("flower")), (icon_beam, w("light")), (icon_eye, w("fluid")), (glyph("?", 220, INK), w("two")), (glyph("?", 220, INK), w("more"))]
    for k, (fn, at) in enumerate(icons):
        p = S.piece(f"icon{k}", fn, (230, 230)); S.land(p, at, xs[k], 500, sound="set" if k % 2 == 0 else None)
    labels = ["the flower", "the light", "the eye's fluid", "?", "?"]
    for k, l in enumerate(labels[:3]):
        c = S.caption(f"lab{k}", l, size=34); S.land(c, icons[k][1] + 0.1, xs[k], 740, sound=None)
    ar = S.piece("arrow", arrow, (300, 90)); S.carve_on(ar, w("answer") - 0.3, 0.5, 1455, 800)


@shot("L_flower", gw("it", 67.0) - 0.15, CARD0)
def _(S, w):
    g = S.piece("ger_full", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (760, 760)); S.land(g, w("flower") - 0.1, 960, 520)


@shot("M_card", CARD0, CARD1, reverse=True)
def _(S, w):
    n = S.words("ch_n", "1", size=150); t = S.words("ch_t", "THE FLOWER THAT CHANGED COLOUR", size=84, frame=True)
    S.land(n, 0.1, 960, 380, sound="thump"); S.land(t, 0.5, 960, 600, sound=None)


@shot("N_kendal", CARD1, gw("a", F1 + 6.5) - 0.1)
def _(S, w):
    crop = os.path.join(OUT, "kendal_crop.png")
    if not os.path.exists(crop):
        Image.open(os.path.join(SRCD, "bowen1760_cumberland_westmorland.jpg")).convert("RGB").crop((1200, 3270, 2800, 4170)).resize((1920, 1080), Image.LANCZOS).save(crop)
    col, key = S.photo_blocks("map", crop)
    S.ink_in(col, 0.05, 0.8); S.land(key, 0.7, 960, 540, sound="set")
    rgm = S.piece("ring_k", lambda d, ww, hh: (d.ellipse((6, 6, ww - 6, hh - 6), outline=SF, width=16)), (300, 220))
    S.carve_on(rgm, w("kendall") - 0.05, 0.5, 940, 700)
    S.camera(w("kendall") + 0.5, 4.0, 1.45, 940, 680)
    c = S.caption("k_cap", "KENDAL  ·  AUTUMN 1792", size=40, font="mono", bg=True); S.land(c, w("1792") - 0.1, 960, 1000, sound=None)
    ex = S.caption("k_ex", "WESTMORLAND  ·  MAP, 1760", size=24, font="mono", bg=True); S.land(ex, 0.4, 330, 60, sound=None)


@shot("O_window", gw("a", F1 + 6.5) - 0.1, END)
def _(S, w):
    wn = S.piece("window", window, (640, 560)); S.land(wn, 0.05, 1330, 430)
    dal = img_piece(S, "dalton_carved", os.path.join(SRCD, "dalton_turner1834.jpg"), (560, 760), crop=(120, 60, 996, 1230))
    S.land(dal, w("dalton") - 0.15, 560, 560, sound="set")
    cd = S.piece("candle", candle, (150, 300)); S.land(cd, w("candlelight") - 0.3, 1060, 860, sound=None)
    fl = S.piece("flame", flame, (60, 90)); S.ink_in(fl, w("candlelight"), 0.4, 1060, 735, sound=None)
    pt = S.piece("pot", pot, (240, 170)); S.land(pt, w("geranium") - 0.1, 1420, 900, sound="set")
    g = S.piece("ger_pot", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (380, 380)); S.land(g, w("geranium") - 0.1, 1420, 680, sound=None)
    S.camera(w("walked") - 0.3, 2.5, 1.25, 1300, 700)


# ---------------------------------------------------------------- render each shot, then join, then sound
shown = set(); clips = []; events = []
for name, t0, t1, fn, kw in SHOTS:
    S = Scene(round(t1 - t0, 3), CACHE, reverse=kw.get("reverse", False), shown=shown)
    w = lambda word, after=None, t0=t0: round(gw(word, t0 if after is None else after) - t0, 3)
    fn(S, w)
    ground = PAPER
    if kw.get("reverse"):
        ground = os.path.join(OUT, "reverse_ground.jpg")
        if not os.path.exists(ground):                       # the kit's white-line ground: a blank block through the press
            blank = os.path.join(OUT, "reverse_blank_src.png"); Image.new("RGB", (1920, 1080), WH).save(blank)
            subprocess.run(["python3", "linocut.py", "reverse", blank, ground, "--quiet", "0:0:1920:200,0:840:1920:1080"],
                           check=True, cwd=os.path.join(LIB, "scripts/assets"))
    clip, ev = S.render(OUT, name, ground)
    clips.append((clip, t1 - t0)); events += [(t0 + t, k) for t, k in ev]
    print(f"{name}: {t0:.2f}-{t1:.2f} s  {clip}", flush=True)

lst = os.path.join(OUT, "clips.txt")
open(lst, "w").write("".join(f"file '{c}'\n" for c, _ in clips))
video = os.path.join(OUT, "sampler_video.mp4")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", video], check=True)
json.dump({"shots": [[n, a, b] for n, a, b, _, _ in SHOTS], "events": events, "end": END}, open(os.path.join(OUT, "sampler_plan.json"), "w"), indent=1)
print("video", video, "events", len(events))
