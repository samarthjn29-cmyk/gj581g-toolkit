"""WCL-FILM Gate 2, opening + chapter 1 (0:00-5:08), built from the approved Gate 1 beat sheet (FILM-001..116).
Sam, 8 Dec 2026 12:39: "Post Gate 1, can you do gate 2 and 3 for Chapter 1. I want to see the end result first before
moving forward." Card answer: "Opening + ch1 (Recommended)".
Pure lino_motion (clock 10/s + print breath), one Scene per shot, hard cuts; footage shots (SRC-128, SRC-071) printed
through ffmpeg; the ch1 card revealed by the peel (MOT-019). Shot ids, sources and words follow the beat sheet notes.
Run from toolkit/library:  python3 ../episodes_src/WCL-FILM/gate2/make_ch0_1.py OUT_DIR [SHOT ...]
  (with SHOT names: render only those shots; the join runs only when every clip exists)."""
import json, os, subprocess, sys, re
import numpy as np
from PIL import Image

LIB = os.path.abspath(os.getcwd())
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(LIB, "scripts", "assets")); sys.path.insert(0, HERE)
from lino_motion import Scene, Piece, PAPER as PAPER_ARR
from drawings import *
import ocr_boxes

OUT = sys.argv[1]; ONLY = set(sys.argv[2:])
os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(OUT, "blocks")
PAPER = os.path.join(LIB, "public/assets/sources/linocut/paper.jpg")
SRC = os.path.join(LIB, "public/assets/sources") + "/"
PAPER_TXT = (239, 230, 210)

G1 = os.path.join(HERE, "..", "gate1")
D = json.load(open(os.path.join(G1, "film_timed_ch0-1.json")))
ROWS = json.load(open(os.path.join(G1, "ch0_1_rows.json")))
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
WORDS = [(norm(w), a) for w, a, b, c in D["words"]]
END = 308.31                                                    # the ch2 card starts here (Gate 1 ch2-3)


def gw(word, after=0.0):
    word = norm(word)
    for w, a in WORDS:
        if a >= after - 1e-6 and w.startswith(word):
            return a
    raise KeyError((word, after))


STARTS = {}
for r in ROWS:
    sid = r[21].split("]")[0][1:]
    STARTS.setdefault(sid, float(r[2]))
ORDER = list(STARTS)
SPAN = {sid: (STARTS[sid], STARTS[ORDER[i + 1]] if i + 1 < len(ORDER) else END) for i, sid in enumerate(ORDER)}

SHOTS = {}


def shot(sid, **kw):
    def deco(fn):
        SHOTS[sid] = (fn, kw); return fn
    return deco


# ---------------------------------------------------------------- helpers
def soft_key(S, key, f):
    """colour is the point: the key ink printed lighter so the picture's own colours read (tones keep their order)"""
    a = key.v[0].copy(); a[..., 3] = (a[..., 3] * f).astype(np.uint8); key.v = [a]; S.spec.append(["softkey", key.name, f])


def page(S, name, path, size, x, y, t, crop=None, sound="set", soft=None):
    """a real page printed on the paper at its own shape (its own colour block + key ink, never boiled)"""
    col, key = S.photo_blocks(name, path, size, fit="contain", crop=crop)
    if soft: soft_key(S, key, soft)
    S.land(col, t, x, y, sound=None); S.land(key, t, x, y, sound=sound)
    def m(ix, iy):
        bx, by = key.fit_map(ix, iy); return x - size[0] / 2 + bx, y - size[1] / 2 + by
    return col, key, m


def photo(S, name, path, t_col, t_key, sound_key="set", soft=None):
    """a full-frame real photo: its own colour block rolls in, then the key ink is pressed"""
    col, key = S.photo_blocks(name, path)
    if soft: soft_key(S, key, soft)
    S.ink_in(col, t_col, 0.8, 960, 540); S.land(key, t_key, 960, 540, sound=sound_key)
    return col, key


def hl(S, name, path, m, phrase, t, sec=0.45, pad=(10, 6)):
    """flat highlighter on the phrase (OCR boxes of the real page), drawn on in the page's own place"""
    bxs, sc = ocr_boxes.boxes(path, phrase)
    out = []
    for i, (x0, y0, x1, y1) in enumerate(bxs):
        a, b = m(x0, y0), m(x1, y1)
        w, h = max(20, int(b[0] - a[0]) + 2 * pad[0]), max(14, int(b[1] - a[1]) + 2 * pad[1])
        p = S.piece(f"{name}{i}", rect_fill(SF), (w, h), variants=2, boil=6, calm=True, blend="multiply")
        S.carve_on(p, t + i * sec, sec, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2)
        out.append(((a[0] + b[0]) / 2, (a[1] + b[1]) / 2, w, h))
    return out


def chip(S, name, text, t, x, y, size=40, max_w=820, sound=None):
    c = S.caption(name, text, size=size, max_w=max_w, bg=True); S.land(c, t, x, y, sound=sound); return c


def label(S, name, text, t, x, y, size=44, colour=INK, sound=None, max_w=900):
    c = S.caption(name, text, size=size, colour=colour, max_w=max_w); S.land(c, t, x, y, sound=sound); return c


def exhibit(S, text, t, x=None, y=1040, right=False):
    c = S.caption("exhibit", text, size=24, font="mono", bg=True)
    if x is None: x = 1900 - c.w / 2 if right else 20 + c.w / 2
    S.land(c, t, x, y, sound=None); return c


def solid(S, name, size, colour=PAPER_TXT):
    arr = np.zeros((size[1], size[0], 4), np.uint8); arr[..., :3] = colour; arr[..., 3] = 255
    p = Piece(name, [arr], boil=0); p.subject = set(); S.pieces.append(p); S.spec.append(["solid", name, size, colour]); return p


def img_piece(S, name, path, size, mode="carve", crop=None, variants=3, boil=8):
    def make():
        im = Image.open(path).convert("RGB")
        if crop: im = im.crop(crop)
        s = min(size[0] / im.width, size[1] / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        c = Image.new("RGB", size, WH); c.paste(im, ((size[0] - im.width) // 2, (size[1] - im.height) // 2)); return c
    key = f"{path}|{crop}|{size}|{mode}"
    p = Piece(name, S._printed(key, make, mode, (), variants), boil=boil)
    p.subject = set(); S.pieces.append(p); S.spec.append(["img", name, key, mode, variants]); return p


def draw_mask_piece(S, name, path, size, x0frac, test, colour, crop=None, keep="right"):
    """a subject-ink block cut to a real photo's own shapes (the petals where `test` holds), cover-fit like photo_blocks"""
    def dr(d, w, h):
        im = Image.open(path).convert("RGB")
        s = max(w / im.width, h / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
        ox, oy = (im.width - w) // 2, (im.height - h) // 2; a = np.asarray(im.crop((ox, oy, ox + w, oy + h)), float)
        m = test(a)
        if keep == "right": m[:, :int(w * x0frac)] = False
        else: m[:, int(w * x0frac):] = False
        c = np.full((h, w, 3), 255, np.uint8); c[m] = colour
        d._image.paste(Image.fromarray(c), (0, 0))
    return S.piece(name, dr, size, variants=2, boil=0, calm=True)


# ================================================================= chapter 0
@shot("F0-A_cut")
def _(S, w):
    e = S.piece("eye", eye_side, (980, 820)); b = S.piece("eye_back", lambda d, ww, hh: eye_side(d, ww, hh, True), (980, 820))
    S.land(e, 0.05, 900, 560); S.land(b, 0.05, 900, 560, sound=None)
    bl = S.piece("blade", blade, (700, 250))
    S.land(bl, w("cuts") - 0.15, 1330, 160, r=-62, sound=None); S.move(bl, w("cuts") - 0.05, 0.5, y=720)
    S.events.append((w("cuts"), "gouge"))
    S.move(b, w("back"), 0.7, x=1300, y=470, r=-14)
    S.lift(bl, w("back") + 0.6, sound=None)


@shot("F0-B_window")
def _(S, w):
    rg = S.piece("ring", ring, (700, 700)); fc = S.piece("forceps", forceps, (230, 480))
    sw = S.piece("swatch", swatch_cloth, (380, 380))
    S.land(rg, 0.05, 960, 500); S.land(fc, w("holds"), 960, 1010, sound=None)
    S.move(rg, w("holds"), 0.6, y=460); S.move(fc, w("holds"), 0.6, y=960)
    S.land(sw, w("looks") - 0.1, 960, 460, sound=None)
    S.camera(w("looks"), 2.4, 1.3, 1080, 470)
    c = label(S, "cap_scarlet", "scarlet", w("scarlet"), 1480, 440, size=60)
    u = S.piece("u_scarlet", underline, (230, 24), boil=10); S.carve_on(u, w("scarlet") + 0.2, 0.4, 1480, 495)


@shot("F0-C_guess")
def _(S, w):
    rg = S.piece("ring", ring, (640, 640)); S.land(rg, 0.0, 620, 540, sound=None)
    sw = S.piece("swatch", swatch_cloth, (350, 350)); S.land(sw, 0.0, 620, 540, sound=None)
    q = S.piece("q", glyph("?", 560, SF), (420, 680)); S.land(q, w("guess") - 0.1, 1380, 540, sound="thump")
    label(S, "scar", "scarlet", w("scarlet", 12.35 + 2.0), 620, 920, size=44)


@shot("F0-D_pin")
def _(S, w):
    bd = S.piece("board", board, (1560, 940)); S.land(bd, 0.0, 960, 540, sound="set")
    q = S.piece("q", glyph("?", 400, SF), (320, 480)); S.land(q, 0.0, 1700, 300, s=0.8, sound=None)
    S.move(q, w("pin") + 0.1, 0.6, x=960, y=560, s=1.0)
    p = S.piece("pin", pin, (90, 150)); S.land(p, w("somewhere") - 0.05, 960, 330, sound="set")


@shot("F0-E_dalton")
def _(S, w):
    col, key, m = page(S, "dalton", SRC + "dalton_turner1834.jpg", (720, 960), 640, 520, w("dead") - 0.1)
    pt = S.piece("pot", pot, (220, 170)); g = S.piece("ger_grey", lambda d, ww, hh: geranium(d, ww, hh, col=LGREY), (330, 330))
    dy = S.piece("diary", diary, (260, 330))
    S.land(pt, w("dalton") + 0.1, 1260, 870, sound=None); S.land(g, w("dalton") + 0.1, 1260, 690, sound=None)
    S.land(dy, w("dalton") + 0.3, 1560, 760, r=-6, sound="set")
    nm = S.words("name", "JOHN DALTON", size=84, frame=True); S.land(nm, w("dalton") - 0.05, 1410, 300, sound="thump")
    exhibit(S, "JOHN DALTON · 1834", w("dead"))


@shot("F0-F_flower")
def _(S, w):
    col, key = S.photo_blocks("ger_photo", SRC + "geranium_stang.jpg"); soft_key(S, key, 0.5)
    S.land(key, 0.05, 960, 540, sound="set"); S.ink_in(col, w("pink") - 0.1, 0.8)
    pinkish = lambda a: (a[..., 0] > 170) & (a[..., 0] - a[..., 1] > 45) & (a[..., 2] > 110)
    sky = draw_mask_piece(S, "ger_sky", SRC + "geranium_stang.jpg", (1920, 1080), 0.5, pinkish, SKY)
    pk = draw_mask_piece(S, "ger_pink", SRC + "geranium_stang.jpg", (1920, 1080), 0.5, pinkish, PINK, keep="left")
    S.colour_in(pk, w("pink") + 0.1, 0.8, 960, 540)
    S.colour_in(sky, w("sky") - 0.1, 0.8, 960, 540)
    chip(S, "c_pink", "pink", w("pink") + 0.4, 520, 990, size=44)
    chip(S, "c_sky", "almost sky-blue (to Dalton, by day)", w("sky") + 0.6, 1380, 990, size=44, max_w=1000)
    u = S.piece("u_sky", underline, (560, 18)); S.carve_on(u, w("wanted"), 0.4, 1380, 1035)


@shot("F0-G_promise", reverse=True)
def _(S, w):
    a = S.words("p1", "HE GAVE HIS EYES", size=140); b = S.words("p2", "TO SCIENCE", size=140)
    S.land(a, w("gave") - 0.05, 960, 430, sound="thump"); S.land(b, w("science") - 0.05, 960, 650, sound="set")


@shot("F0-H_shelf")
def _(S, w):
    sh = S.piece("shelf", shelf, (1300, 120)); S.land(sh, w("never") - 0.05, 960, 720)
    jr = S.piece("jar", jar, (460, 560)); S.land(jr, w("eyes") - 0.1, 760, 400, sound="set")
    chip(S, "museum", "REMAINS OF JOHN DALTON’S EYES", w("answer"), 1390, 420, size=36, max_w=560)
    r = S.piece("ruler", ruler, (1400, 110)); S.carve_on(r, w("about") - 0.2, 1.0, 960, 870)
    label(S, "y1", "1844", w("years") - 0.4, 260, 960, size=46)
    label(S, "y2", "1995", w("years") - 0.2, 1660, 960, size=46)
    label(S, "y3", "about 150 years", w("years") + 0.1, 960, 980, size=46)


@shot("F0-I_empty")
def _(S, w):
    e = S.piece("empty", empty_block, (700, 700)); S.land(e, w("somewhere") - 0.1, 960, 540, sound="thump")
    label(S, "yr", "2025", w("blue") - 0.1, 960, 120, size=64)
    label(S, "unp", "“unprecedented”", w("unprecedented"), 960, 960, size=56)


@shot("F0-J_question", reverse=True)
def _(S, w):
    a = S.words("q1", "WHERE THE COLOUR YOU SEE", size=104); b = S.words("q2", "IS ACTUALLY MADE", size=104)
    fr = S.piece("qframe", lambda d, ww, hh: (d.rectangle((0, 0, ww, hh), fill=INK), d.rectangle((26, 26, ww - 26, hh - 26), fill=WH)), (1700, 600))
    S.land(a, w("where") - 0.1, 960, 440, sound="set"); S.land(fr, w("screen") - 0.1, 960, 540, sound=None)
    S.land(b, w("made") - 0.1, 960, 640, sound="thump")


@shot("F0-K_suspects")
def _(S, w):
    xs = [260, 610, 960, 1310, 1660]
    for k, x in enumerate(xs):
        f = S.piece(f"box{k}", frame_box, (330, 470)); S.land(f, w("suspects") - 0.15, x, 470, sound="set" if k == 0 else None)
    icons = [(icon_flower, w("flower")), (icon_beam, w("light")), (icon_eye, w("fluid")), (glyph("?", 240, INK), w("two")), (glyph("?", 240, INK), w("further"))]
    for k, (fn, at) in enumerate(icons):
        p = S.piece(f"icon{k}", fn, (270, 270)); S.land(p, at, xs[k], 470, sound=None)
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID"]):
        label(S, f"lab{k}", l, icons[k][1] + 0.1, xs[k], 770, size=40)
    ar = S.piece("arrow", arrow, (420, 100)); S.carve_on(ar, w("answer") - 0.3, 0.5, 1480, 900)


# F0-L_flower: footage (SRC-128), built by footage()

@shot("F1-CARD")
def _(S, w):
    n = S.words("ch_n", "1", size=200); t = S.words("ch_t", "THE FLOWER THAT CHANGED COLOUR", size=86, frame=True)
    S.land(n, 0.0, 960, 360, sound=None); S.land(t, 0.0, 960, 640, sound=None)
    S.peel(0.15, 1.1, os.path.join(OUT, "peel_F0-L.png"))


# ================================================================= chapter 1
@shot("F1-A_kendal")
def _(S, w):
    crop = os.path.join(OUT, "kendal_crop.png")
    if not os.path.exists(crop):
        Image.open(SRC + "bowen1760_cumberland_westmorland.jpg").convert("RGB").crop((1200, 3270, 2800, 4170)).resize((1920, 1080), Image.LANCZOS).save(crop)
    col, key = S.photo_blocks("map", crop)
    S.ink_in(col, w("story") - 0.2, 0.8); S.land(key, w("kendal") - 0.3, 960, 540, sound="set")
    rgm = S.piece("ring_k", ring_mark, (320, 240)); S.carve_on(rgm, w("kendal"), 0.5, 940, 700)
    S.camera(w("kendal") + 0.5, 4.5, 1.4, 940, 660)
    chip(S, "k1", "KENDAL", w("autumn") - 0.3, 760, 980, size=44)
    chip(S, "k2", "AUTUMN 1792", w("1792") - 0.1, 1140, 980, size=44)
    exhibit(S, "CUMBERLAND & WESTMORLAND · BOWEN, 1760", w("story"), y=40)


@shot("F1-B_window")
def _(S, w):
    wn = S.piece("window", window, (700, 640)); S.land(wn, w("young") - 0.1, 1330, 420)
    dal = S.piece("dalton_back", man_back, (430, 760)); S.land(dal, w("dalton") - 0.15, 600, 640, sound="set")
    cd = S.piece("candle", candle, (160, 320)); S.land(cd, w("candlelight") - 0.3, 1000, 880, sound=None)
    fl = S.piece("flame", flame, (64, 96)); S.ink_in(fl, w("candlelight"), 0.4, 1000, 740, sound=None)
    pt = S.piece("pot", pot, (260, 190)); S.land(pt, w("geranium") - 0.2, 1420, 930, sound=None)
    g = S.piece("ger_pot", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (420, 420))
    S.colour_in(g, w("geranium") - 0.1, 0.7, 1420, 700)
    S.camera(w("walked") - 0.3, 2.5, 1.25, 1300, 720)


@shot("F1-C_quaker")
def _(S, w):
    P = SRC + "quaker_advices_plainness.jpg"
    col, key, m = page(S, "quaker", P, (760, 1040), 640, 540, w("quick") - 0.05)
    hl(S, "hlq", P, m, "keep to truth and plainness, in language, habit", w("quakers") - 0.1)
    c = S.piece("coat", coat, (300, 420)); S.land(c, w("clothes") - 0.1, 1320, 560, sound="set")
    q = S.piece("quill", quill, (300, 420)); S.land(q, w("writes") - 0.1, 1640, 600, sound="set")
    label(S, "plain", "plain", w("plain") , 1320, 840, size=44)
    exhibit(S, "QUAKER ADVICES · ON PLAINNESS", w("quick"))


@shot("F1-D_diary")
def _(S, w):
    P = SRC + "dalton1793_meteorological_title.jpg"
    col, key, m = page(S, "met", P, (620, 1010), 500, 540, w("50") - 0.2)
    dp = S.piece("dpage", diary_page, (760, 900)); S.land(dp, w("diary") - 0.1, 1360, 540, sound="set")
    rows = [cloud_row("cloud"), cloud_row("rain"), cloud_row("sun"), cloud_row("cloud"), cloud_row("rain"), cloud_row("sun")]
    y0, step = 152, (900 - 170) / 6
    for k, fn in enumerate(rows):
        p = S.piece(f"row{k}", fn, (520, 90)); at = w("weather") if k == 0 else w("single") - 0.3 + 0.1 * k
        S.land(p, at, 1360 + 60, 540 - 450 + y0 + k * step - 30, sound=None)
    exhibit(S, "DALTON · METEOROLOGICAL OBSERVATIONS · 1793", w("50"))


@shot("F1-E_daylight")
def _(S, w):
    col, key, m = page(S, "cockley", SRC + "geranium_cockley_unsplash.jpg", (1300, 1000), 720, 540, w("by") - 0.05, soft=0.4)
    sk = S.piece("skycard", lambda d, ww, hh: (d.rectangle((0, 0, ww, hh), fill=INK), d.rectangle((22, 22, ww - 22, hh - 22), fill=SKY)), (420, 520))
    S.colour_in(sk, w("sky") - 0.2, 0.7, 1610, 460)
    label(S, "skylab", "sky-blue (to Dalton)", w("sky") + 0.3, 1610, 790, size=40, max_w=440)


@shot("F1-F_p30")
def _(S, w):
    P = SRC + "dalton1798_p30.jpg"
    col, key, m = page(S, "p30", P, (980, 1040), 640, 540, w("tonight") - 0.05, crop=(250, 280, 1700, 1500))
    hl(S, "hla", P, m, "astonishingly changed", w("astonishingly") - 0.1)
    chip(S, "qa", "“astonishingly changed”", w("astonishingly") + 0.6, 1460, 420, size=46)
    hl(S, "hlr", P, m, "red", w("red", 115.0) - 0.1)
    label(S, "redl", "now: “red”", w("red", 115.0) + 0.2, 1460, 600, size=44)
    exhibit(S, "DALTON · 1798 · P. 30", w("tonight"))


@shot("F1-G_friends")
def _(S, w):
    g = S.piece("ger", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (520, 520)); S.land(g, w("granted") - 0.1, 960, 470)
    spots = [(260, 360, False, w("asks")), (1660, 360, True, w("right")), (330, 780, False, w("right") + 0.3), (1590, 780, True, w("friends"))]
    heads = []
    for k, (x, y, fr, at) in enumerate(spots):
        h = S.piece(f"head{k}", lambda d, ww, hh, fr=fr: head_profile(d, ww, hh, face_right=not fr), (300, 340))
        S.land(h, at, x + (-160 if not fr else 160), y, sound=None); S.move(h, at + 0.05, 0.5, x=x); heads.append((h, x, y))
    for k, (h, x, y) in enumerate(heads[:3]):
        st = S.piece(f"same{k}", glyph("SAME", 60, INK), (200, 80)); S.land(st, w("same", 126.0) + 0.1 * k, x, y + 200, r=-8, sound="set" if k == 0 else None)
    h3, x3, y3 = heads[3]
    b = S.piece("blank", lambda d, ww, hh: head_profile(d, ww, hh, face_right=False, blank=True), (300, 340))
    S.lift(h3, w("only") - 0.1, sound=None); S.land(b, w("only"), x3, y3, sound=None)
    rg = S.piece("rg_blank", ring_mark, (360, 400)); S.carve_on(rg, w("sees") - 0.1, 0.5, x3, y3)
    label(S, "dal", "Dalton", w("sees", 130.0) - 0.1, x3, y3 + 230, size=40)


@shot("F1-H_brothers", reverse=True)
def _(S, w):
    a = S.piece("john", lambda d, ww, hh: head_profile(d, ww, hh, face_right=True), (480, 560))
    b = S.piece("jon", lambda d, ww, hh: head_profile(d, ww, hh, face_right=False), (480, 560))
    S.land(a, 0.05, 620, 430, sound="set"); S.land(b, w("jonathan") - 0.1, 1300, 430, sound="thump")
    label(S, "nj", "JOHN", 0.3, 620, 760, size=46, colour=PAPER_TXT)
    label(S, "nn", "JONATHAN", w("jonathan"), 1300, 760, size=46, colour=PAPER_TXT)
    label(S, "q", "“saw it in the same light as myself”", w("same", 135.0) - 0.2, 960, 930, size=50, colour=PAPER_TXT, max_w=1500)


@shot("F1-I_lonsdale")
def _(S, w):
    P = SRC + "lonsdale1874_title.jpg"
    col, key, m = page(S, "lons", P, (700, 1030), 760, 540, w("another") - 0.1)
    hl(S, "hlt", P, m, "JOHN DALTON", w("biography") - 0.1)
    q = S.piece("q", glyph("?", 380, SF), (300, 460)); S.land(q, w("grown") - 0.1, 1420, 520, sound="set")
    label(S, "later", "written in 1874", w("long"), 1420, 860, size=44)
    exhibit(S, "LONSDALE · WORTHIES OF CUMBERLAND · 1874", w("another"))


@shot("F1-J_stockings")
def _(S, w):
    sw = S.piece("shopwin", shop_window, (900, 1000)); S.land(sw, w("shop") - 0.1, 760, 540)
    col, key = S.photo_blocks("stock", SRC + "period_stockings.jpg", (560, 820), fit="contain")
    S.land(key, w("stockings") - 0.1, 760, 600, sound="set")             # key ink only: how John saw them
    label(S, "dd", "dark drab (to John)", w("dark") - 0.1, 1480, 540, size=48)
    exhibit(S, "STOCKINGS OF THE PERIOD", w("stockings"), right=True)


@shot("F1-K_p99")
def _(S, w):
    P = SRC + "lonsdale1874_p99.jpg"
    col, key, m = page(S, "p99", P, (1160, 900), 640, 540, w("mother") - 0.1, crop=(150, 1850, 2350, 2950))
    hl(S, "hlm", P, m, "as red as a cherry", w("red", 154.0) - 0.2)
    chip(S, "qm", "“They’re as red as a cherry, John!”", w("red", 154.0) + 0.3, 1560, 300, size=44, max_w=560)
    c = S.piece("cherry", cherry, (300, 360)); S.land(c, w("cherry") - 0.05, 1560, 700, sound="set")
    exhibit(S, "LONSDALE · 1874 · P. 99", w("mother"))


@shot("F1-L_three")
def _(S, w):
    b1 = S.piece("b1", lambda d, ww, hh: man_front(d, ww, hh, squint=True), (340, 760)); S.land(b1, 0.1, 470, 470, sound="set")
    b2 = S.piece("b2", lambda d, ww, hh: man_front(d, ww, hh, squint=True), (340, 760)); S.land(b2, w("grown") - 0.1, 860, 470, sound=None)
    st = S.piece("stk", stockings, (300, 330)); S.land(st, 0.05, 665, 690, sound=None)
    mo = S.piece("mo", mother, (380, 780)); S.land(mo, w("mother") - 0.1, 1440, 480, sound="set")
    S.move(mo, w("right") - 0.2, 0.3, r=6)
    label(S, "dk", "“dark”", 0.6, 665, 70, size=44)


@shot("F1-M_grid")
def _(S, w):
    def grid(d, ww, hh, col=INK, only=None):
        for k in range(100):
            if only is not None and k not in only: continue
            x, y = (k % 10) * ww / 10, (k // 10) * hh / 10
            man_icon(_Sub(d, x + 8, y + 6), ww / 10 - 16, hh / 10 - 12, col)
    class _Sub:
        def __init__(s, d, ox, oy): s.d, s.ox, s.oy = d, ox, oy
        def ellipse(s, b, **k): s.d.ellipse((b[0] + s.ox, b[1] + s.oy, b[2] + s.ox, b[3] + s.oy), **k)
        def chord(s, b, a0, a1, **k): s.d.chord((b[0] + s.ox, b[1] + s.oy, b[2] + s.ox, b[3] + s.oy), a0, a1, **k)
    RING = [3, 17, 24, 38, 51, 66, 72, 89]
    g = S.piece("grid", grid, (1000, 900)); S.land(g, w("thing") - 0.1, 620, 520, sound="set")
    pale = S.piece("pale", lambda d, ww, hh: grid(d, ww, hh, col=LGREY, only=[k for k in range(100) if k not in RING]), (1000, 900), boil=0)
    for i, k in enumerate(RING):
        r = S.piece(f"r{i}", ring_mark, (100, 92)); x, y = 620 - 500 + (k % 10) * 100 + 50, 520 - 450 + (k // 10) * 90 + 45
        S.land(r, w("eight") + 0.1 * i, x, y, sound="set" if i == 0 else None)
    n = S.words("n8", "8 in 100", size=120); S.land(n, w("hundred") - 0.1, 1490, 380, sound="thump")
    label(S, "eu", "men of European descent", w("european") - 0.1, 1490, 560, size=40, max_w=600)
    for k, (nm, x) in enumerate((("red", 1380), ("green", 1600))):
        sq = S.piece(f"sw{k}", lambda d, ww, hh: d.rectangle((0, 0, ww, hh), fill=INK), (150, 110)); S.land(sq, w("reds") - 0.1 + 0.3 * k, x, 800, sound=None)
        label(S, f"swl{k}", nm, w("reds") + 0.3 * k, x, 900, size=40)


# F1-N_you: footage (SRC-071), built by footage()

@shot("F1-O_words")
def _(S, w):
    f = S.piece("fig", man_front, (300, 700)); S.land(f, w("never") - 0.1, 250, 560, sound="set")
    sn = S.words("samenames", "same names", size=64, frame=True); S.land(sn, w("names") - 0.1, 960, 220, sound=None)
    for k, (fn, word, txt, x) in enumerate(((grass, "grass", "grass", 720), (cherry, "cherries", "cherries", 1180), (sky_icon, "sky", "sky", 1640))):
        p = S.piece(f"o{k}", fn, (340, 360)); S.land(p, w(word) - 0.15, x, 590, sound="set" if k != 1 else None)
        label(S, f"ol{k}", txt, w(word), x, 830, size=48)


@shot("F1-P_dalton")
def _(S, w):
    col, key, m = page(S, "steph", SRC + "dalton_stephenson1842_litphil_wellcome.jpg", (640, 1000), 720, 520, w("dalton") - 0.1)
    nm = S.words("nm", "JOHN DALTON", size=80, frame=True); S.land(nm, w("scientist") - 0.1, 1380, 460, sound="thump")
    u = S.piece("u", underline, (460, 20)); S.carve_on(u, w("enough") - 0.2, 0.5, 1380, 600)
    label(S, "why", "wants to know why", w("about") - 1.2, 1380, 720, size=46, max_w=600)
    exhibit(S, "JOHN DALTON · 1842", w("dalton"))


@shot("F1-Q_manchester")
def _(S, w):
    col, key = photo(S, "plan", SRC + "manchester_plan_1794.jpg", w("years") - 0.2, w("years") + 0.5)
    S.camera(w("experts") - 0.3, 3.0, 1.3, 1000, 560)
    p = S.piece("pin", pin, (110, 180)); S.land(p, w("manchester") - 0.1, 1000, 500, sound="set")
    chip(S, "stamp", "MANCHESTER · 31 OCT 1794", w("october") - 0.1, 1000, 700, size=44)
    exhibit(S, "PLAN OF MANCHESTER & SALFORD · 1794", w("years"), y=40)


@shot("F1-R_litphil")
def _(S, w):
    hl_ = S.piece("hall", hall, (1800, 620)); S.land(hl_, 0.05, 960, 760, sound="set")
    lc = S.piece("lectern", lectern, (260, 360)); S.land(lc, 0.05, 960, 470, sound=None)
    dal = S.piece("dalton", man_front, (260, 560)); S.land(dal, 0.1, 960, 560, sound=None)
    S.move(dal, w("stands") - 0.1, 0.6, y=440)
    bn = S.words("banner", "LITERARY & PHILOSOPHICAL SOCIETY", size=70, frame=True); S.land(bn, w("literary") - 0.1, 960, 80, sound="thump")
    lp = S.piece("lp", glyph("LIT & PHIL", 56, SF), (420, 90)); S.land(lp, w("lit") - 0.05, 1500, 300, r=-6, sound="set")


@shot("F1-S_p28")
def _(S, w):
    P = SRC + "dalton1798_p28.jpg"
    col, key, m = page(S, "p28", P, (940, 1060), 720, 540, w("reads") - 0.1)
    hl(S, "hlt", P, m, "Extraordinary facts relating to the vision of colours", w("paper") - 0.2, sec=0.35)
    label(S, "rp", "read 1794 · printed 1798", w("eyes") - 0.3, 1480, 540, size=44, max_w=600)
    exhibit(S, "DALTON · 1798 · P. 28", w("reads"))


@shot("F1-T_p29")
def _(S, w):
    P = SRC + "dalton1798_p29.jpg"
    col, key, m = page(S, "p29", P, (980, 1040), 560, 540, w("careful") - 0.1, crop=(0, 1100, 1920, 2200))
    hl(S, "h1", P, m, "white, yellow, or green", w("colors") - 0.1)
    hl(S, "h2", P, m, "Blue, purple, pink, and crimson", w("check") - 0.4)
    for k, (txt, at) in enumerate((("white, yellow, green: one", w("colors")), ("blue, purple, pink,", w("check") - 0.3), ("crimson: another", w("check") + 0.1))):
        label(S, f"l{k}", txt, at, 1450, 380 + k * 120, size=44, max_w=700)
    exhibit(S, "DALTON · 1798 · P. 29", w("careful"))


@shot("F1-U_laurel")
def _(S, w):
    a1, a2, ma = page(S, "leaf", SRC + "laurel_runicearth.jpg", (700, 640), 520, 600, w("laurel") - 0.2, soft=0.4)
    b1, b2, mb = page(S, "wax", SRC + "sealingwax_petrik.jpg", (640, 640), 1400, 600, w("wax", 219.0) - 0.2, soft=0.4)
    chip(S, "q34", "“The face of a laurel-leaf … is a good match to a stick of red sealing-wax”", w("letters") - 0.6, 960, 140, size=38, max_w=1500)
    exhibit(S, "DALTON · 1798 · P. 34", w("letters") - 0.4)
    label(S, "lg", "green", w("laurel") + 0.4, 520, 960, size=46); label(S, "lr", "red", w("wax", 219.0) + 0.3, 1400, 960, size=46)
    ne = S.piece("neq", neq, (160, 130)); S.land(ne, w("apart") - 0.1, 960, 600, sound="set")
    label(S, "tyou", "to you", w("apart"), 960, 720, size=40)
    eq = S.piece("eq", lambda d, ww, hh: neq(d, ww, hh, eq=True), (160, 130))
    S.lift(ne, w("match", 226.0) - 0.2, sound=None); S.land(eq, w("match", 226.0) - 0.1, 960, 600, sound="set")
    label(S, "thim", "to him", w("match", 226.0), 960, 780, size=40)


@shot("F1-V_prism")
def _(S, w):
    col, key = photo(S, "prism", SRC + "prism_evies.jpg", w("prism") - 0.4, w("prism") - 0.1, soft=0.5)
    rg = S.piece("rg", ring_mark, (360, 300)); S.carve_on(rg, w("triangle") - 0.1, 0.5, 960, 500)
    ov = S.piece("ov", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=GREY), (760, 170), blend="multiply", boil=0)
    S.ink_in(ov, w("red", 235.0), 0.7, 640, 700, sound=None)
    chip(S, "q31", "“little more than a shade, or defect of light”  DALTON · 1798 · P. 31", w("shade") - 0.4, 960, 960, size=38, max_w=1600)
    label(S, "re", "red end", w("almost") - 0.1, 640, 840, size=44, colour=PAPER_TXT)


@shot("F1-W_section")
def _(S, w):
    P = SRC + "eye_section_kirtland_hooper1803_wellcome.jpg"
    col, key, m = page(S, "sec", P, (800, 1050), 760, 540, 0.05)
    pw = int(key.fit_map(2338, 3050)[0] - key.fit_map(0, 0)[0]); ph = int(key.fit_map(2338, 3050)[1] - key.fit_map(0, 0)[1])
    back = solid(S, "back", (pw, ph))
    cv = img_piece(S, "carved", P, (back.w, back.h), mode="carve")
    t0 = w("explanation") + 0.2
    S.carve_on(back, t0, 1.4, 760, 540); S.carve_on(cv, t0, 1.4, 760, 540)
    cx, cy = m(1170, 1690); r = 0.33 * 2338 * (back.w / 2338)
    tint = S.piece("tint", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=LGREY), (int(2 * r), int(2 * r)), blend="multiply")
    S.ink_in(tint, w("fluids") - 0.2, 0.6, cx, cy, sound=None)
    jl = S.piece("jl", ring_mark, (int(2 * r + 30), int(2 * r + 30))); S.carve_on(jl, w("jelly") - 0.1, 0.6, cx, cy)
    label(S, "jlab", "the clear jelly", w("jelly"), 1480, 560, size=48, max_w=600)
    label(S, "hol", "not hollow: filled", w("hollow"), 1480, 420, size=44, max_w=600)
    exhibit(S, "EYE SECTION · HOOPER, 1803", 0.3)


@shot("F1-X_p43")
def _(S, w):
    P = SRC + "dalton1798_p43.jpg"
    col, key, m = page(S, "p43", P, (900, 1040), 600, 540, w("guess") - 0.1, crop=(0, 500, 1920, 1700))
    inset = S.piece("inset", lambda d, ww, hh: (d.ellipse((0, 0, ww, hh), fill=INK), d.ellipse((16, 16, ww - 16, hh - 16), fill=LGREY)), (300, 300))
    S.land(inset, w("clear", 255.0) - 0.1, 1450, 700, sound="set")
    label(S, "tinted", "tinted", w("tinted") - 0.05, 1450, 900, size=44)
    hl(S, "hlb", P, m, "probably some modification of blue", w("probably") - 0.3)
    chip(S, "qb", "“probably some modification of blue”", w("blue", 259.0) - 0.2, 1450, 360, size=44, max_w=700)
    exhibit(S, "DALTON · 1798 · P. 43", w("guess"))


@shot("F1-Y_glass")
def _(S, w):
    a1, a2, ma = page(S, "leaf2", SRC + "laurel_runicearth.jpg", (700, 640), 540, 520, 0.05, crop=(200, 200, 1440, 1440), soft=0.4)
    b1, b2, mb = page(S, "wax2", SRC + "sealingwax_petrik.jpg", (640, 640), 1380, 520, 0.05, sound=None, crop=(80, 80, 872, 872), soft=0.4)
    pn = S.piece("pane", pane, (1800, 760), blend="multiply"); S.land(pn, w("glass") - 1.8, 2900, 520, sound=None)
    S.move(pn, w("glass") - 0.6, 0.9, x=960)
    label(S, "gl", "his guessed blue tint", w("glass") + 0.4, 960, 960, size=42, max_w=700)
    ov = S.piece("deep", rect_fill(GREY), (1600, 600), blend="multiply", boil=0); S.ink_in(ov, w("soaks") - 0.1, 1.0, 960, 520, sound=None)
    label(S, "dl", "red & green: duller, more alike", w("duller") - 0.1, 960, 1020, size=42, max_w=1200)


@shot("F1-Z_wish")
def _(S, w):
    P = SRC + "henry1854_p25.jpg"
    py = ocr_boxes.boxes(P, "The vitreous humour was of a pale yellow")[0][0][1]
    col, key, m = page(S, "h25", P, (1080, 900), 700, 520, w("tested") - 0.1, crop=(0, 700, 2288, py - 12))
    hl(S, "hlw", P, m, "strongly expressed wish", w("dies") - 0.2)
    chip(S, "qw", "“strongly expressed wish”", w("wish") - 0.2, 1560, 420, size=44, max_w=560)
    exhibit(S, "HENRY · 1854 · P. 25", w("biographer"))


@shot("F1-AA_not")
def _(S, w):
    tg = S.piece("tag", tag, (560, 320)); tn = S.piece("tin", tin, (420, 460))
    S.land(tg, w("film") - 0.1, 600, 520, sound="set"); S.land(tn, w("film") + 0.3, 1320, 520, sound=None)
    label(S, "nl", "colour names", w("names") - 0.2, 600, 800, size=46); label(S, "pl", "paint", w("paint") - 0.2, 1320, 800, size=46)
    x1 = S.piece("x1", cross, (520, 440)); S.carve_on(x1, w("names") - 0.05, 0.3, 600, 520)
    x2 = S.piece("x2", cross, (440, 440)); S.carve_on(x2, w("paint") - 0.05, 0.3, 1320, 520)
    label(S, "where", "where colour is made", w("where") , 960, 120, size=52, max_w=1200)


@shot("F1-AB_board")
def _(S, w):
    bd = S.piece("board", board_slots(None), (1700, 800)); S.land(bd, w("where") - 0.2, 960, 560, sound="set")
    sw = (1700 - 120) / 5
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID", "CONES", "BRAIN"]):
        x = 960 - 850 + 60 + (k + 0.5) * sw
        label(S, f"s{k}", l, w("suspect") - 0.1 + 0.1 * k, x, 560 - 400 + 0.45 * 800, size=40)
    p = S.piece("pin", pin, (110, 180)); S.land(p, w("flower", 296.0) - 0.1, 960 - 850 + 60 + 0.5 * sw, 280, sound="set")


@shot("F1-AC_newton")
def _(S, w):
    pn = S.piece("pane", pane, (900, 600), blend="multiply"); S.land(pn, 0.05, 960, 520, sound=None)
    S.move(pn, w("tint") - 0.1, 0.6, y=-500)
    sh = S.piece("shutter", shutter, (380, 560)); S.land(sh, w("know") - 0.1, 1560, 500, sound="set")
    sil = S.piece("sil", lambda d, ww, hh: head_profile(d, ww, hh, face_right=True), (300, 360)); S.land(sil, w("know"), 1340, 560, sound=None)
    col, key, m = page(S, "newton", SRC + "newton_swaine_after_seeman1726.jpg", (600, 980), 620, 520, w("leans") - 0.1)
    nm = S.words("nm", "ISAAC NEWTON", size=72, frame=True); S.land(nm, w("newton", 307.0) - 0.1, 1200, 900, sound="thump")
    exhibit(S, "ISAAC NEWTON · AFTER ENOCH SEEMAN", w("leans"))


# ---------------------------------------------------------------- footage (SRC-128, SRC-071)
def footage(sid, src, ss, colour):
    t0, t1 = SPAN[sid]; dur = round(t1 - t0, 3)
    out = os.path.join(OUT, f"{sid}_foot_{dur}.mp4")
    if not os.path.exists(out):
        pp = os.path.join(OUT, "paper_1080.jpg")
        if not os.path.exists(pp): Image.open(PAPER).convert("RGB").resize((1920, 1080)).save(pp)
        if colour:          # its own colours, printed on the paper (multiply), nothing added or removed
            fc = "[0]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=gbrp[d];[1]format=gbrp[p];[d][p]blend=all_mode=multiply:all_opacity=0.45:shortest=1,format=yuv420p"
        else:
            I, Pp = (30, 23, 18), (239, 230, 210)
            lut = "lutrgb=r='%d+val*%d/255':g='%d+val*%d/255':b='%d+val*%d/255'" % (I[0], Pp[0] - I[0], I[1], Pp[1] - I[1], I[2], Pp[2] - I[2])
            fc = f"[0]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=gray,format=gbrp,{lut}[d];[1]format=gbrp[p];[d][p]blend=all_mode=multiply:all_opacity=0.35:shortest=1,format=yuv420p"
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(ss), "-t", str(dur), "-i", src, "-loop", "1", "-t", str(dur), "-i", pp,
                        "-filter_complex", fc, "-an", "-r", "30", "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-frames:v", str(round(dur * 30)), out], check=True)
    return out


FOOT = {"F0-L_flower": (SRC + "pink_geranium_pexels29703775.mp4", 0.0, True), "F1-N_you": (SRC + "friends_sky_meadow_mixkit36828.mp4", 1.5, False)}

# ---------------------------------------------------------------- render
reverse_ground = os.path.join(OUT, "reverse_ground.jpg")
if not os.path.exists(reverse_ground):
    blank = os.path.join(OUT, "reverse_blank_src.png"); Image.new("RGB", (1920, 1080), WH).save(blank)
    subprocess.run(["python3", "linocut.py", "reverse", blank, reverse_ground, "--quiet", "0:0:1920:200,0:840:1920:1080"], check=True, cwd=os.path.join(LIB, "scripts/assets"))

shown = {"ch0": set(), "ch1": set()}
INTRO = {"F0-F_flower": {"geranium", "dalton_sky"}, "F1-B_window": {"geranium"}, "F1-E_daylight": {"dalton_sky"}}
plan = []
for sid in ORDER:
    t0, t1 = SPAN[sid]
    if ONLY and sid not in ONLY and not (sid == "F0-L_flower" and "F1-CARD" in ONLY):
        shown["ch1" if sid.startswith("F1") else "ch0"].update(INTRO.get(sid, ()))   # inks this skipped shot introduced
        continue
    if sid in FOOT:
        src, ss, colour = FOOT[sid]; clip = footage(sid, src, ss, colour); ev = [(0.05, "roller")]
        if sid == "F0-L_flower":
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", clip, "-frames:v", "1", os.path.join(OUT, "peel_F0-L.png")], check=True)
    else:
        fn, kw = SHOTS[sid]
        S = Scene(round(t1 - t0, 3), CACHE, reverse=kw.get("reverse", False), shown=shown["ch1" if sid.startswith("F1") else "ch0"])
        w = lambda word, after=None, t0=t0: round(gw(word, t0 if after is None else after) - t0, 3)
        fn(S, w)
        clip, ev = S.render(OUT, sid, reverse_ground if kw.get("reverse") else PAPER)
    plan.append({"sid": sid, "t0": t0, "t1": t1, "clip": clip, "events": [[round(t0 + t, 3), k] for t, k in ev]})
    print(f"{sid}: {t0:.2f}-{t1:.2f}  {os.path.basename(clip)}", flush=True)

if not ONLY:
    json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=1)
    lst = os.path.join(OUT, "clips.txt"); open(lst, "w").write("".join(f"file '{p['clip']}'\n" for p in plan))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "video.mp4")], check=True)
    print("joined", os.path.join(OUT, "video.mp4"))
