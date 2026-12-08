"""WCL-FILM Gate 2 v3 (Sam, 8 Dec 2026 14:37: "Let's incorporate these in our videos": the seven upgrades + the
composition study styles/LINOCUT_COMPOSITION_STUDY_2026-12-08.md). v2 shots are kept and the made shots are overridden below.
Original v2 docstring: opening + chapter 1 (0:00-5:08), built from the approved Gate 1 beat sheet (FILM-001..116).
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
import grounds as GR
import ocr_boxes

OUT = sys.argv[1]; ONLY = set(sys.argv[2:])
os.makedirs(OUT, exist_ok=True)
CACHE = os.path.join(OUT, "blocks")
PAPER = os.path.join(LIB, "public/assets/sources/linocut/paper.jpg")
SRC = os.path.join(LIB, "public/assets/sources") + "/"
ENG = SRC + "engr/"                                             # SRC-168..174, public-domain period plates (v2)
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


def page(S, name, path, size, x, y, t, crop=None, sound="set", soft=None, backing=False):
    """a real page printed on the paper at its own shape (its own colour block + key ink, never boiled). backing: a
    sheet of our paper under it, so it reads over a carved ground (v2)"""
    if backing:
        cw, ch = crop[2] - crop[0], crop[3] - crop[1]
        sc = min(size[0] / cw, size[1] / ch); bw, bh = round(cw * sc) + 36, round(ch * sc) + 36
        bk = solid(S, name + "_bk", (bw, bh)); S.cutout(bk, 6, colour=INK); S.land(bk, t - 0.05, x, y, sound=None)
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


def para_crop(path, phrases, size, above=2.0, below=2.0, xpad=30):
    """v2 frame upgrade: a page cropped to its paragraph so it fills 70%+ of the frame height. The crop holds the
    highlighted phrases with `above`/`below` lines around them and is widened or heightened to the box's shape."""
    W = ocr_boxes.words(path); bx = [b for ph in phrases for b in ocr_boxes.boxes(path, ph)[0]]
    lh = sorted(w[4] for w in W)[len(W) // 2] * 1.6
    y0 = min(b[1] for b in bx) - above * lh; y1 = max(b[3] for b in bx) + below * lh
    band = [w for w in W if y0 <= w[2] <= y1 and w[4] < lh * 1.5]
    x0 = min(w[1] for w in band) - xpad; x1 = max(w[1] + w[3] for w in band) + xpad
    from PIL import Image as _I
    iw, ih = _I.open(path).size
    asp = size[0] / size[1]; cw, ch = x1 - x0, y1 - y0
    if cw / ch > asp:
        grow = cw / asp - ch; y0 -= grow / 2; y1 += grow / 2
    else:
        grow = ch * asp - cw; x0 -= grow / 2; x1 += grow / 2
    x0, y0 = max(0, x0), max(0, y0); x1, y1 = min(iw, x1), min(ih, y1)
    return tuple(int(v) for v in (x0, y0, x1, y1))


def eng_ground(S, name, file, crop, t_pale, t_full, sec=1.0, tag=None, **kw):
    """CARVED FROM REAL ENGRAVINGS + PROOF STATES: the period plate carved through the press over its own colours; the
    pale first pull lands, then the key block rolls over it on the word"""
    full, pale = S.ground(name, ENG + file, crop=crop, press_mode="plate", proof=True, **kw)
    S.proof_in(full, pale, t_pale, t_full, sec)
    if tag: exhibit(S, tag, t_full + 0.3, right=True, y=40)
    return full


def drawn_ground(S, name, fn, t=0.0, sound=None):
    g = S.ground(name, draw=fn); S.land(g, t, 960, 540, sound=sound); return g


def roll(S, t, y=540, sec=1.0, sound=None):
    """PRINT-CRAFT MOVE: the brayer rolls ink across the block on a turn"""
    br = S.piece("brayer", brayer, (520, 300), variants=2, boil=4, calm=True)
    S.land(br, t, -300, y, sound=sound); S.move(br, t, sec, x=2250); return br


def put(S, p, t, x, y, s=1.0, sound=None, px=10, r=0.0):
    S.cutout(p, px); S.land(p, t, x, y, s=s, r=r, sound=sound); return p


# ================================================================= chapter 0
@shot("F0-A_cut")
def _(S, w):
    drawn_ground(S, "surgery", GR.surgery)
    e = S.piece("eye", lambda d, ww, hh: eye_clean(d, ww, hh, "front"), (1000, 820), calm=True)
    b = S.piece("eye_back", lambda d, ww, hh: eye_clean(d, ww, hh, "back"), (1000, 820), calm=True)
    put(S, e, 0.05, 900, 440); put(S, b, 0.05, 900, 440)
    bl = S.piece("blade", blade, (700, 250)); S.cutout(bl, 8)
    S.land(bl, w("cuts") - 0.15, 1330, 120, r=-62, sound=None); S.move(bl, w("cuts") - 0.05, 0.5, y=620)
    S.events.append((w("cuts"), "gouge"))
    S.move(b, w("back"), 0.7, x=1300, y=380, r=-14)
    S.lift(bl, w("back") + 0.6, sound=None)


@shot("F0-B_window")
def _(S, w):
    """Sam, v1 note: the viewer could not tell someone is looking THROUGH the window: a man in profile at left brings the
    ring up to his eye; a saffron sight line runs from his eye through the ring to the scarlet cloth; then the push
    into the ring shows the scarlet framed by it"""
    drawn_ground(S, "surgery", GR.surgery)
    man = S.piece("surgeon", surgeon_profile, (620, 900), calm=True); put(S, man, 0.05, 330, 640)
    ey = (330 - 310 + 0.65 * 620, 640 - 450 + 0.28 * 900)                    # his eye on screen
    rg = S.piece("ring", ring, (300, 300)); S.cutout(rg, 8); S.land(rg, 0.05, 900, ey[1] + 260, sound=None)
    fc = S.piece("forceps", forceps, (120, 260)); S.cutout(fc, 6); S.land(fc, 0.05, 900, ey[1] + 260 + 270, sound=None)
    S.move(rg, w("holds"), 0.7, y=ey[1]); S.move(fc, w("holds"), 0.7, y=ey[1] + 270)
    cl = S.piece("cloth", lambda d, ww, hh: swatch_cloth(d, ww, hh, clip=False), (380, 300)); put(S, cl, w("holds") + 0.3, 1560, ey[1], sound="set")
    sl = S.piece("sight", sightline, (1080, 22), boil=0, calm=True); S.carve_on(sl, w("looks") - 0.1, 0.7, ey[0] + 560, ey[1])
    inner = S.piece("inner", swatch_cloth, (170, 170), boil=0); S.land(inner, w("scarlet") - 0.15, 900, ey[1], sound=None)
    S.camera(w("looks") + 0.7, 1.8, 2.4, 960, ey[1] + 20)
    c = S.caption("cap_scarlet", "scarlet", size=30, bg=True); S.land(c, w("scarlet"), 900, ey[1] + 120, sound=None)
    u = S.piece("u_scarlet", underline, (110, 10), boil=10); S.carve_on(u, w("scarlet") + 0.2, 0.4, 900, ey[1] + 145)


@shot("F0-C_guess")
def _(S, w):
    drawn_ground(S, "surgery", GR.surgery)
    rg = S.piece("ring", ring, (640, 640)); S.cutout(rg, 10); S.land(rg, 0.0, 620, 470, sound=None)
    sw = S.piece("swatch", swatch_cloth, (350, 350)); S.land(sw, 0.0, 620, 470, sound=None)
    q = S.piece("q", glyph("?", 560, SF), (420, 680)); put(S, q, w("guess") - 0.1, 1380, 450, sound="thump")
    chip(S, "scar", "scarlet", w("scarlet", 12.35 + 2.0), 620, 880, size=44)


@shot("F0-D_pin")
def _(S, w):
    drawn_ground(S, "corkwall", GR.corkwall)
    bd = S.piece("board", board, (1560, 860)); S.land(bd, 0.0, 960, 470, sound="set")
    q = S.piece("q", glyph("?", 400, SF), (320, 480)); S.cutout(q, 8); S.land(q, 0.0, 1700, 300, s=0.8, sound=None)
    S.move(q, w("pin") + 0.1, 0.6, x=960, y=500, s=1.0)
    p = S.piece("pin", pin, (90, 150)); S.land(p, w("somewhere") - 0.05, 960, 270, sound="set")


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
    """RICHER WHITE-LINE PRINT: a full scene, the clean eye cut in white line at left, the promise on its quiet zone;
    the brayer rolls the block first"""
    def scene(d, ww, hh):
        im = Image.new("RGB", (860, 720), WH); eye_clean(ImageDraw.Draw(im), 860, 720); d._image.paste(im, (40, 180))
        for k in range(14): d.line([(0, 960 + k * 8), (ww, 950 + k * 9)], fill=GREY, width=3)
    g = S.ground("promise_scene", draw=scene, press_mode="reverse", quiet="940:120:1900:900")
    S.ink_in(g, 0.05, 0.9, 960, 540, sound="roller"); roll(S, 0.0, 540, 1.0)
    a = S.words("p1", "HE GAVE", size=128); b = S.words("p2", "HIS EYES", size=128); c = S.words("p3", "TO SCIENCE", size=128)
    S.land(a, w("gave") - 0.05, 1420, 330, sound="thump"); S.land(b, w("eyes") - 0.05, 1420, 520, sound="set"); S.land(c, w("science") - 0.05, 1420, 710, sound="set")


@shot("F0-H_shelf")
def _(S, w):
    drawn_ground(S, "museum", GR.museum)
    jr = S.piece("jar", jar, (420, 520)); put(S, jr, w("eyes") - 0.1, 760, 470, sound="set")
    chip(S, "museum", "REMAINS OF JOHN DALTON’S EYES", w("answer"), 1360, 420, size=36, max_w=560)
    r = S.piece("ruler", ruler, (1400, 110)); S.cutout(r, 8); S.carve_on(r, w("about") - 0.2, 1.0, 960, 850)
    chip(S, "y1", "1844", w("years") - 0.4, 260, 980, size=44)
    chip(S, "y2", "1995", w("years") - 0.2, 1660, 980, size=44)
    chip(S, "y3", "about 150 years", w("years") + 0.1, 960, 980, size=44)


@shot("F0-I_empty")
def _(S, w):
    drawn_ground(S, "lab", GR.lab)
    e = S.piece("empty", empty_block, (600, 600)); put(S, e, w("somewhere") - 0.1, 960, 450, sound="thump")
    chip(S, "yr", "2025", w("blue") - 0.1, 960, 90, size=60)
    chip(S, "unp", "“unprecedented”", w("unprecedented"), 960, 900, size=54)


@shot("F0-J_question", reverse=True)
def _(S, w):
    """BLOCK BESIDE ITS PRINT: the carved block of the question (mirrored, inked) lands first, small, at left; the
    print of it is pulled beside it"""
    a = S.words("q1", "WHERE THE COLOUR YOU SEE", size=96); b = S.words("q2", "IS ACTUALLY MADE", size=96)
    ba, bb = S.block_of(a, "q1_block"), S.block_of(b, "q2_block")
    S.land(ba, w("where") - 0.6, 520, 420, s=0.5, sound="set"); S.land(bb, w("where") - 0.6, 520, 560, s=0.5, sound=None)
    S.move(ba, w("where") - 0.1, 0.6, x=330, y=130, s=0.3); S.move(bb, w("where") - 0.1, 0.6, x=330, y=210, s=0.3)
    roll(S, w("where") - 0.2, 480, 0.9)
    S.land(a, w("where") + 0.2, 960, 470, sound="set"); S.land(b, w("made") - 0.1, 960, 650, sound="thump")


@shot("F0-K_suspects")
def _(S, w):
    drawn_ground(S, "corkwall2", GR.corkwall)
    xs = [260, 610, 960, 1310, 1660]
    for k, x in enumerate(xs):
        f = S.piece(f"box{k}", frame_box, (330, 470)); S.land(f, w("suspects") - 0.15, x, 450, sound="set" if k == 0 else None)
    icons = [(lambda d, ww, hh: geranium(d, ww, hh, col=PINK), w("flower")), (icon_beam, w("light")), (lambda d, ww, hh: eye_clean(d, ww, hh, jelly=True), w("fluid")), (glyph("?", 240, INK), w("two")), (glyph("?", 240, INK), w("further"))]
    for k, (fn, at) in enumerate(icons):
        p = S.piece(f"icon{k}", fn, (270, 270), calm=True); S.land(p, at, xs[k], 450, sound=None)
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID"]):
        chip(S, f"lab{k}", l, icons[k][1] + 0.1, xs[k], 760, size=38)
    ar = S.piece("arrow", arrow, (420, 100)); S.cutout(ar, 6); S.carve_on(ar, w("answer") - 0.3, 0.5, 1480, 870)


# F0-L_flower: footage (SRC-128), built by footage()

@shot("F1-CARD", reverse=True)
def _(S, w):
    """RICHER WHITE-LINE PRINT: the chapter card is a scene, a window by candlelight with the geranium (pink in the cuts)"""
    def scene(d, ww, hh):
        d.rectangle((1430, 140, 1860, 700), fill=WH); d.rectangle((1430, 140, 1860, 700), outline=INK, width=24)
        d.rectangle((1636, 140, 1656, 700), fill=INK); d.rectangle((1430, 410, 1860, 430), fill=INK)
        d.rectangle((1380, 700, 1900, 740), fill=GREY)
        im = Image.new("RGB", (360, 360), WH); geranium(ImageDraw.Draw(im), 360, 360, col=PINK); d._image.paste(im, (1470, 330))
        d.polygon([(1560, 690), (1740, 690), (1715, 760), (1585, 760)], fill=GREY)
        d.rectangle((1420, 600, 1450, 760), fill=WH); d.ellipse((1412, 560, 1458, 610), fill=SF)
    g = S.ground("card_scene", draw=scene, press_mode="reverse", quiet="60:120:1380:960")
    S.land(g, 0.0, 960, 540, sound=None)
    n = S.words("ch_n", "1", size=180); t = S.words("ch_t", "THE FLOWER THAT", size=80); t2 = S.words("ch_t2", "CHANGED COLOUR", size=80)
    S.land(n, 0.0, 700, 300, sound=None); S.land(t, 0.0, 700, 560, sound=None); S.land(t2, 0.0, 700, 690, sound=None)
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
    eng_ground(S, "breakfast", "met788227_the_breakfast_1813.jpg", (1150, 180, 2200, 770), 0.0, w("young") - 0.2, tag="THE BREAKFAST · ACKERMANN, 1813")
    chip(S, "jd", "JOHN DALTON · 1792", w("dalton"), 560, 1010, size=36)
    cd = S.piece("candle", candle, (160, 320)); put(S, cd, w("candlelight") - 0.3, 1230, 850)
    fl = S.piece("flame", flame, (64, 96)); S.ink_in(fl, w("candlelight"), 0.4, 1230, 712, sound=None)
    pt = S.piece("pot", pot, (240, 180)); put(S, pt, w("geranium") - 0.2, 1580, 930)
    g = S.piece("ger_pot", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (400, 400)); S.cutout(g, 8)
    S.colour_in(g, w("geranium") - 0.1, 0.7, 1580, 710)
    S.camera(w("walked") - 0.3, 2.5, 1.25, 1420, 720)


@shot("F1-C_quaker")
def _(S, w):
    eng_ground(S, "quakers", "met744469_quakers_meeting_1809.jpg", (110, 560, 2290, 1786), 0.0, w("quakers") - 0.4, tag="QUAKERS MEETING · MICROCOSM OF LONDON, 1809")
    P = SRC + "quaker_advices_plainness.jpg"
    cr = para_crop(P, ["keep to truth and plainness, in language, habit"], (900, 820), above=3, below=3)
    col, key, m = page(S, "quaker", P, (900, 820), 560, 520, w("quick") - 0.05, crop=cr, backing=True)
    hl(S, "hlq", P, m, "keep to truth and plainness, in language, habit", w("quakers") - 0.1)
    chip(S, "plain", "plain clothes · plain words", w("plain"), 1460, 960, size=40, max_w=700)
    exhibit(S, "QUAKER ADVICES · ON PLAINNESS", w("quick"))


@shot("F1-D_diary")
def _(S, w):
    drawn_ground(S, "writing", GR.writing)
    P = SRC + "dalton1793_meteorological_title.jpg"
    from PIL import Image as _I
    iw, ih = _I.open(P).size
    col, key, m = page(S, "met", P, (620, 980), 560, 530, w("50") - 0.2, crop=(0, 0, iw, ih), backing=True)
    dp = S.piece("dpage", diary_page, (700, 880)); put(S, dp, w("diary") - 0.1, 1360, 530, sound="set")
    rows = [cloud_row("cloud"), cloud_row("rain"), cloud_row("sun"), cloud_row("cloud"), cloud_row("rain"), cloud_row("sun")]
    y0, step = 150, (880 - 170) / 6
    for k, fn in enumerate(rows):
        p = S.piece(f"row{k}", fn, (480, 86)); at = w("weather") if k == 0 else w("single") - 0.3 + 0.1 * k
        S.land(p, at, 1400, 530 - 440 + y0 + k * step - 30, sound=None)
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
    """the men he asks: real 1809 figures (Lloyd's room) carved; each answer stamped SAME; one is ringed"""
    eng_ground(S, "lloyds", "met744543_lloyds_subscription_room_1809.jpg", (200, 700, 2300, 1880), 0.0, w("asks") - 0.3, tag="LLOYD’S SUBSCRIPTION ROOM · 1809")
    g = S.piece("ger", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (420, 420)); put(S, g, w("granted") - 0.1, 960, 330)
    for k, (x, y) in enumerate([(380, 560), (1500, 540), (700, 600)]):
        st = S.piece(f"same{k}", glyph("SAME", 64, SC), (220, 86)); S.cutout(st, 8)
        S.land(st, w("same", 126.0) + 0.15 * k, x, y, r=-8, sound="set" if k == 0 else None)
    rg = S.piece("rg_one", ring_mark, (260, 420)); S.carve_on(rg, w("only") - 0.1, 0.5, 1640, 780)
    chip(S, "one", "only one sees what Dalton sees", w("sees", 130.0) - 0.1, 1380, 1010, size=38, max_w=900)


@shot("F1-H_brothers")
def _(S, w):
    """Sam, 8 Dec 2026: "I like these old paintings and if we can use them as it is anywhere then we should": the
    Library plate (1813) as it is, two plain-dressed men ringed and named (the v2 white-line try was too noisy)"""
    eng_ground(S, "library", "met788238_the_library_1813.jpg", (100, 450, 1500, 1240), 0.0, 0.2, tag="THE LIBRARY · ACKERMANN, 1813")
    r1 = S.piece("r1", ring_mark, (200, 560)); S.carve_on(r1, 0.4, 0.5, 650, 760)
    r2 = S.piece("r2", ring_mark, (240, 600)); S.carve_on(r2, w("jonathan") - 0.1, 0.5, 870, 740)
    chip(S, "nj", "JOHN", 0.5, 620, 1030, size=40)
    chip(S, "nn", "JONATHAN", w("jonathan"), 900, 1030, size=40)
    chip(S, "q", "“saw it in the same light as myself”", w("same", 135.0) - 0.2, 1340, 120, size=46, max_w=1000)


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
    eng_ground(S, "shop", "met788230_boot_shoe_shop_1813.jpg", (200, 170, 2200, 1295), 0.0, w("shop") - 0.2, tag="BOOT & SHOE SHOP · ACKERMANN, 1813")
    bk = solid(S, "stock_bk", (560, 800)); S.cutout(bk, 6, colour=INK); S.land(bk, w("stockings") - 0.15, 1320, 560, sound=None)
    col, key = S.photo_blocks("stock", SRC + "period_stockings.jpg", (520, 760), fit="contain")
    S.land(col, w("stockings") - 0.1, 1320, 560, sound=None); S.land(key, w("stockings") - 0.1, 1320, 560, sound="set")
    chip(S, "dd", "dark drab (to John)", w("dark") - 0.1, 1320, 1010, size=44)
    exhibit(S, "STOCKINGS OF THE PERIOD", w("stockings"), right=True, y=1040)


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
    """Sam, v1 note "We can draw the characters in a much better way": the brothers and the mother are real period
    figures cut from public-domain plates (The Quaker and the Clarke 1809; Quakers Meeting 1809), in their own colours"""
    drawn_ground(S, "parlour", GR.parlour)
    CL = ENG + "met786232_quaker_and_clarke_1809.jpg"
    b1 = S.figure("b1", CL, (1250, 250, 2050, 1620), 800, mode="own"); put(S, b1, 0.1, 360, 600, sound="set", px=6)
    b2 = S.figure("b2", ENG + "met823883_quaker_in_love_1815.jpg", (160, 1030, 570, 1930), 760, mode="own"); put(S, b2, w("grown") - 0.1, 760, 620, px=6)
    mo = S.figure("mo", ENG + "met744469_quakers_meeting_1809.jpg", (380, 1410, 490, 1800), 800, mode="own"); put(S, mo, w("mother") - 0.1, 1480, 620, sound="set", px=6)
    pg = S.piece("peg", lambda d, ww, hh: d.rectangle((0, 0, ww, hh), fill=WOOD, outline=INK, width=4), (200, 26)); put(S, pg, 0.05, 1110, 190, px=4)
    st = S.piece("stk", stockings, (240, 280)); put(S, st, 0.05, 1110, 340)
    chip(S, "dk", "“dark” (to both sons)", 0.6, 560, 90, size=40, max_w=700)
    chip(S, "rd", "“red” (to their mother)", w("mother") + 0.2, 1480, 90, size=40, max_w=600)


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
        sq = S.piece(f"sw{k}", lambda d, ww, hh, c=(SC, LEAF)[k]: d.rectangle((0, 0, ww, hh), fill=c, outline=INK, width=8), (150, 110)); S.land(sq, w("reds") - 0.1 + 0.3 * k, x, 800, sound=None)
        label(S, f"swl{k}", nm, w("reds") + 0.3 * k, x, 900, size=40)


# F1-N_you: footage (SRC-071), built by footage()

@shot("F1-O_words")
def _(S, w):
    """Sam, v1 note "use more colours in the objects": green grass, red cherries, blue sky, on a daylight meadow"""
    drawn_ground(S, "meadow", GR.meadow)
    sn = S.words("samenames", "same names", size=64, frame=True); put(S, sn, w("names") - 0.1, 960, 200, px=6)
    for k, (fn, word, txt, x) in enumerate(((grass, "grass", "grass", 480), (cherry, "cherries", "cherries", 960), (sky_icon, "sky", "sky", 1440))):
        p = S.piece(f"o{k}", fn, (340, 360)); put(S, p, w(word) - 0.15, x, 590, sound="set" if k != 1 else None)
        chip(S, f"ol{k}", txt, w(word), x, 850, size=46)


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
    eng_ground(S, "surrey", "met398722_surrey_institution_1809.jpg", (130, 560, 2270, 1764), 0.0, w("stands") - 0.3)
    rg = S.piece("rg_lect", ring_mark, (220, 300)); S.carve_on(rg, w("stands") + 0.3, 0.5, 1494, 628)
    bn = S.words("banner", "LITERARY & PHILOSOPHICAL SOCIETY", size=64, frame=True); put(S, bn, w("literary") - 0.1, 960, 90, sound="thump", px=6)
    lp = S.piece("lp", glyph("LIT & PHIL", 56, SF), (420, 90)); put(S, lp, w("lit") - 0.05, 1500, 260, r=-6, sound="set")
    exhibit(S, "A LECTURE THEATRE OF THE TIME · 1809", 0.3)


@shot("F1-S_p28")
def _(S, w):
    P = SRC + "dalton1798_p28.jpg"
    cr = para_crop(P, ["Extraordinary facts relating to the vision of colours"], (1150, 960), above=3, below=4)
    col, key, m = page(S, "p28", P, (1150, 960), 615, 540, w("reads") - 0.1, crop=cr)
    hl(S, "hlt", P, m, "Extraordinary facts relating to the vision of colours", w("paper") - 0.2, sec=0.35)
    label(S, "rp", "read 1794 · printed 1798", w("eyes") - 0.3, 1560, 540, size=44, max_w=560)
    exhibit(S, "DALTON · 1798 · P. 28", w("reads"))


@shot("F1-T_p29")
def _(S, w):
    P = SRC + "dalton1798_p29.jpg"
    cr = para_crop(P, ["white, yellow, or green", "Blue, purple, pink, and crimson"], (1150, 960), above=1.5, below=1.5)
    col, key, m = page(S, "p29", P, (1150, 960), 615, 540, w("careful") - 0.1, crop=cr)
    hl(S, "h1", P, m, "white, yellow, or green", w("colors") - 0.1)
    hl(S, "h2", P, m, "Blue, purple, pink, and crimson", w("check") - 0.4)
    for k, (txt, at) in enumerate((("white, yellow, green: one", w("colors")), ("blue, purple, pink,", w("check") - 0.3), ("crimson: another", w("check") + 0.1))):
        label(S, f"l{k}", txt, at, 1560, 400 + k * 120, size=42, max_w=560)
    exhibit(S, "DALTON · 1798 · P. 29", w("careful"))


@shot("F1-U_laurel")
def _(S, w):
    a1, a2, ma = page(S, "leaf", SRC + "laurel_runicearth.jpg", (760, 760), 480, 600, w("laurel") - 0.2, soft=0.4)
    b1, b2, mb = page(S, "wax", SRC + "sealingwax_petrik.jpg", (760, 760), 1440, 600, w("wax", 219.0) - 0.2, soft=0.4)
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
    """Sam, v1 note: "make the eye a much cleaner linocut picture ... to show the liquid in the eye we can use a different
    color": the real 1803 section stays as evidence at left; our clean eye at right fills with the jelly ink on 'fluids'"""
    P = SRC + "eye_section_kirtland_hooper1803_wellcome.jpg"
    col, key, m = page(S, "sec", P, (640, 1000), 340, 540, 0.05)
    e = S.piece("eye_c", eye_clean, (1100, 860), calm=True); S.land(e, w("explanation") + 0.1, 1260, 470, sound="set")
    jl = S.piece("jelly", lambda d, ww, hh: eye_clean(d, ww, hh, jelly=True), (1100, 860), calm=True)
    S.ink_in(jl, w("fluids") - 0.2, 0.9, 1260, 470, sound="roller")
    jr = S.piece("jl", ring_mark, (560, 560)); S.carve_on(jr, w("jelly") - 0.1, 0.6, 1300, 470)
    label(S, "hol", "not hollow: filled", w("hollow"), 1260, 950, size=46, max_w=700)
    label(S, "jlab", "the clear jelly", w("jelly"), 1260, 1020, size=44, max_w=700)
    exhibit(S, "EYE SECTION · HOOPER, 1803", 0.3, y=40)


@shot("F1-X_p43")
def _(S, w):
    P = SRC + "dalton1798_p43.jpg"
    cr = para_crop(P, ["probably some modification of blue"], (1150, 960), above=4, below=3)
    col, key, m = page(S, "p43", P, (1150, 960), 615, 540, w("guess") - 0.1, crop=cr)
    inset = S.piece("inset", lambda d, ww, hh: eye_clean(d, ww, hh), (420, 330), calm=True); S.land(inset, w("clear", 255.0) - 0.1, 1560, 720, sound="set")
    tint = S.piece("tint", lambda d, ww, hh: d.ellipse((ww * 0.18, hh * 0.13, ww * 0.86, hh * 0.87), fill=BLUE), (420, 330), blend="multiply", boil=0)
    S.ink_in(tint, w("tinted") - 0.1, 0.6, 1560, 720, sound=None)
    label(S, "tinted", "his guess: tinted blue", w("tinted") - 0.05, 1560, 920, size=40, max_w=520)
    hl(S, "hlb", P, m, "probably some modification of blue", w("probably") - 0.3)
    chip(S, "qb", "“probably some modification of blue”", w("blue", 259.0) - 0.2, 1560, 330, size=40, max_w=540)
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
    cr = para_crop(P, ["strongly expressed wish"], (1150, 960), above=9, below=2)
    cr = (cr[0], cr[1], cr[2], min(cr[3], py - 12))
    col, key, m = page(S, "h25", P, (1150, 960), 615, 540, w("tested") - 0.1, crop=cr)
    hl(S, "hlw", P, m, "strongly expressed wish", w("dies") - 0.2)
    chip(S, "qw", "“strongly expressed wish”", w("wish") - 0.2, 1560, 420, size=42, max_w=520)
    exhibit(S, "HENRY · 1854 · P. 25", w("biographer"))


@shot("F1-AA_not")
def _(S, w):
    """Sam, v1 note "I don't like the idea that everything is just black": a cream colour-name tag and an open tin of
    scarlet paint, on Dalton's desk (callback to F1-D's desk: his question returns to where he wrote)"""
    drawn_ground(S, "writing2", GR.writing)
    tg = S.piece("tag", tag, (560, 320), calm=True); tn = S.piece("tin", tin, (420, 460), calm=True)
    put(S, tg, w("film") - 0.1, 600, 520, sound="set"); put(S, tn, w("film") + 0.3, 1320, 480)
    chip(S, "nl", "colour names", w("names") - 0.2, 600, 800, size=44); chip(S, "pl", "paint", w("paint") - 0.2, 1320, 800, size=44)
    x1 = S.piece("x1", cross, (520, 440)); S.carve_on(x1, w("names") - 0.05, 0.3, 600, 520)
    x2 = S.piece("x2", cross, (440, 440)); S.carve_on(x2, w("paint") - 0.05, 0.3, 1320, 480)
    chip(S, "where", "where colour is made", w("where"), 960, 110, size=52, max_w=1200)


@shot("F1-AB_board")
def _(S, w):
    drawn_ground(S, "corkwall3", GR.corkwall)
    bd = S.piece("board", board_slots(None), (1700, 800)); S.land(bd, w("where") - 0.2, 960, 500, sound="set")
    sw = (1700 - 120) / 5
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID", "CONES", "BRAIN"]):
        x = 960 - 850 + 60 + (k + 0.5) * sw
        label(S, f"s{k}", l, w("suspect") - 0.1 + 0.1 * k, x, 500 - 400 + 0.45 * 800, size=40)
    p = S.piece("pin", pin, (110, 180)); S.land(p, w("flower", 296.0) - 0.1, 960 - 850 + 60 + 0.5 * sw, 220, sound="set")


@shot("F1-AC_newton")
def _(S, w):
    drawn_ground(S, "darkroom", GR.darkroom)
    pn = S.piece("pane", pane, (900, 600), blend="multiply"); S.land(pn, 0.05, 960, 520, sound=None)
    S.move(pn, w("tint") - 0.1, 0.6, y=-500)
    from PIL import Image as _I
    iw, ih = _I.open(SRC + "newton_swaine_after_seeman1726.jpg").size
    col, key, m = page(S, "newton", SRC + "newton_swaine_after_seeman1726.jpg", (600, 900), 560, 500, w("leans") - 0.1, crop=(0, 0, iw, ih), backing=True)
    nm = S.words("nm", "ISAAC NEWTON", size=72, frame=True); put(S, nm, w("newton", 307.0) - 0.1, 1280, 900, sound="thump", px=6)
    exhibit(S, "ISAAC NEWTON · AFTER ENOCH SEEMAN", w("leans"), y=40)


# ================================================================= v3 (8 Dec 2026): helpers
import grounds_v3 as G3
REMB = SRC + "engr/met373045_rembrandt_scholar_study.jpg"        # SRC-176 Rembrandt, A Scholar in His Study, c.1652 (Met CC0)


def seat(S, p, t, x, y, s=1.0, r=0.0, sound=None, light=(-1, -1), dist=22, a=0.42):
    """ONE PICTURE, NOT A COLLAGE (upgrade 1): the object is set INTO the scene, no paper halo: it casts a soft
    key-ink shadow away from the scene's light (light = direction the light comes FROM, as a unit-ish vector)"""
    from scipy import ndimage as ndi
    al = p.v[0][..., 3].astype(float) / 255
    sh = ndi.gaussian_filter(al, 6) * a
    arr = np.zeros(al.shape + (4,), np.uint8); arr[..., :3] = INK; arr[..., 3] = (sh * 255).astype(np.uint8)
    q = Piece(p.name + "_shadow", [arr], blend="multiply", boil=0); q.subject = set()
    S.pieces.insert(S.pieces.index(p), q); S.spec.append(["shadow", p.name, dist, a, light])
    S.land(q, t, x - light[0] * dist * s, y - light[1] * dist * s, s=s, r=r, sound=None)
    S.land(p, t, x, y, s=s, r=r, sound=sound); return p


def cbox(S, name, text, t, where="ll", size=44, sound=None, frame=True):
    """TYPE BELONGS TO THE PRINT (upgrade 6, study LC8): words cut into a framed block at a fixed place: ll = Vallotton's
    title box lower left, ul / ur = cartouche, lr, top = band. Returns the piece."""
    c = S.words(name, text, size=size, frame=frame)
    pos = {"ll": (24 + c.w / 2, 1056 - c.h / 2), "lr": (1896 - c.w / 2, 1056 - c.h / 2), "ul": (24 + c.w / 2, 24 + c.h / 2),
           "ur": (1896 - c.w / 2, 24 + c.h / 2), "top": (960, 24 + c.h / 2), "bottom": (960, 1056 - c.h / 2)}
    x, y = pos[where] if isinstance(where, str) else where
    S.land(c, t, x, y, sound=sound); return c


_chip_v2 = chip
def chip(S, name, text, t, x, y, size=40, max_w=820, sound=None):
    """v3: a chip is printed: carved words in a cut frame (no UI sticker); quotes stay clean"""
    if text[:1] in "“\"": return _chip_v2(S, name, text, t, x, y, size, max_w, sound)
    c = S.words(name, text, size=max(30, int(size * 0.85)), frame=True); S.land(c, t, x, y, sound=sound); return c


_label_v2 = label
def label(S, name, text, t, x, y, size=44, colour=INK, sound=None, max_w=900):
    """v3: non-quote labels are printed words; quotes and long explanations stay clean type"""
    if text[:1] in "“\"" or len(text) > 34 or tuple(colour) != tuple(INK): return _label_v2(S, name, text, t, x, y, size, colour, sound, max_w)
    c = S.words(name, text, size=int(size * 0.95)); S.land(c, t, x, y, sound=sound); return c


def proof_lift(S, t, sec=0.8):
    """MOTION INSIDE THE PRINT (upgrade 7): the proof is pulled: a sheet of paper lies on the block and is lifted off,
    corner first, showing the print"""
    sh = solid(S, "proof_sheet", (2100, 1240)); S.pieces.remove(sh); S.pieces.append(sh)
    S.land(sh, 0.0, 960, 540, sound=None); S.move(sh, t, sec, x=1500, y=-900, r=-14); S.events.append((t, "lift"))


def night(S, name, fn):
    g = S.ground(name, draw=fn, press_mode="reverse"); S.land(g, 0.0, 960, 540, sound=None); return g


# ================================================================= v3 made shots (overrides)
@shot("F0-A_cut", reverse=True)
def _(S, w):
    """scale: huge (the eye bleeds off the top and bottom); light: one candle, right; palette: key + scarlet blade"""
    night(S, "night_a", G3.night_room(candle=(1720, 560), table_y=900))
    e = S.piece("eye", lambda d, ww, hh: eye_clean(d, ww, hh, "front"), (1500, 1230), calm=True)
    b = S.piece("eye_back", lambda d, ww, hh: eye_clean(d, ww, hh, "back"), (1500, 1230), calm=True)
    S.land(e, 0.05, 700, 540, sound=None); S.land(b, 0.05, 700, 540, sound=None)
    bl = S.piece("blade", blade, (760, 270))
    S.land(bl, w("cuts") - 0.15, 1180, 60, r=-62, sound=None); S.move(bl, w("cuts") - 0.05, 0.5, y=600)
    S.events.append((w("cuts"), "gouge"))
    S.move(b, w("back"), 0.7, x=1180, y=420, r=-14)
    S.lift(bl, w("back") + 0.6, sound=None)
    proof_lift(S, 0.0, 0.7)


@shot("F0-B_window", reverse=True)
def _(S, w):
    """scale: huge (the man's head and shoulders bleed off the left and bottom); light: candle behind the cloth, right;
    palette: key + scarlet + one saffron sight line"""
    night(S, "night_b", G3.night_room(candle=(1820, 300), table_y=960, panels=False))
    man = S.piece("surgeon", surgeon_profile, (900, 1300), calm=True); S.land(man, 0.05, 330, 680, sound=None)
    ey = (330 - 450 + 0.65 * 900, 680 - 650 + 0.28 * 1300)
    rg = S.piece("ring", ring, (300, 300)); S.land(rg, 0.05, 980, ey[1] + 300, sound=None)
    fc = S.piece("forceps", forceps, (120, 260)); S.land(fc, 0.05, 980, ey[1] + 300 + 270, sound=None)
    S.move(rg, w("holds"), 0.7, y=ey[1]); S.move(fc, w("holds"), 0.7, y=ey[1] + 270)
    cl = S.piece("cloth", lambda d, ww, hh: swatch_cloth(d, ww, hh, clip=False), (420, 340)); S.land(cl, w("holds") + 0.3, 1560, ey[1], sound="set")
    sl = S.piece("sight", sightline, (1000, 22), boil=0, calm=True); S.carve_on(sl, w("looks") - 0.1, 0.7, ey[0] + 520, ey[1])
    inner = S.piece("inner", swatch_cloth, (170, 170), boil=0); S.land(inner, w("scarlet") - 0.15, 980, ey[1], sound=None)
    S.camera(w("looks") + 0.7, 1.8, 2.4, 980, ey[1] + 20)
    cbox(S, "cap_scarlet", "SCARLET", w("scarlet"), "ll")


@shot("F0-C_guess", reverse=True)
def _(S, w):
    """scale: huge (the ring bleeds off top and bottom); palette: key + scarlet + saffron '?'"""
    night(S, "night_c", G3.night_room(candle=(1880, 980), table_y=1000, panels=False))
    rg = S.piece("ring", ring, (1180, 1180)); S.land(rg, 0.0, 700, 540, sound=None)
    sw = S.piece("swatch", swatch_cloth, (640, 640)); S.land(sw, 0.0, 700, 540, sound=None)
    q = S.piece("q", glyph("?", 700, SF), (520, 860)); S.land(q, w("guess") - 0.1, 1500, 500, sound="thump")
    cbox(S, "scar", "SCARLET", w("scarlet", 12.35 + 2.0), "lr", size=64)


@shot("F0-D_pin")
def _(S, w):
    """the open question pinned in a real study (Rembrandt's, c.1652, as it is): scale: world; light: the window"""
    g = S.ground("study", REMB, crop=(0, 150, 1827, 1178), press_mode="plate"); S.land(g, 0.0, 960, 540, sound=None)
    q = S.piece("q", glyph("?", 420, SF), (330, 500)); S.land(q, 0.0, 1650, 260, s=0.8, sound=None)
    S.move(q, w("pin") + 0.1, 0.6, x=820, y=560, s=1.0)
    p = S.piece("pin", pin, (90, 150)); S.land(p, w("somewhere") - 0.05, 820, 330, sound="set")


@shot("F0-H_shelf", reverse=True)
def _(S, w):
    """scale: huge (the jar fills the height, lid cut by the top); light: lamp above; museum cabinet in perspective"""
    night(S, "cabinet", G3.cabinet_dark())
    jr = S.piece("jar", jar, (760, 960)); S.land(jr, w("eyes") - 0.1, 960, 400, sound="set")
    cbox(S, "museum", "REMAINS OF JOHN DALTON’S EYES", w("answer"), "ur", size=36)
    r = S.piece("ruler", ruler, (1500, 110)); S.carve_on(r, w("about") - 0.2, 1.0, 960, 860)
    cbox(S, "y1", "1844", w("years") - 0.4, "ll"); cbox(S, "y2", "1995", w("years") - 0.2, "lr")
    cbox(S, "y3", "ABOUT 150 YEARS", w("years") + 0.1, "bottom", frame=False)


@shot("F0-I_empty", reverse=True)
def _(S, w):
    """2025: scale: world (an empty block under one lamp in a dark lab); light: the lamp's cone"""
    night(S, "lab25", G3.lamp_dark())
    e = S.piece("empty", empty_block, (420, 420)); S.land(e, w("somewhere") - 0.1, 960, 690, sound="thump")
    cbox(S, "yr", "2025", w("blue") - 0.1, "ur", size=60)
    label(S, "unp", "“unprecedented”", w("unprecedented"), 960, 990, size=54, colour=PAPER_TXT)


@shot("F0-K_suspects", reverse=True)
def _(S, w):
    """the case board fills the frame and bleeds off both sides; lamp above"""
    night(S, "board_k", G3.board_dark())
    xs = [140, 550, 960, 1370, 1780]
    icons = [(lambda d, ww, hh: geranium(d, ww, hh, col=PINK), w("flower")), (icon_beam, w("light")), (lambda d, ww, hh: eye_clean(d, ww, hh, jelly=True), w("fluid")), (glyph("?", 240, INK), w("two")), (glyph("?", 240, INK), w("further"))]
    for k, (fn, at) in enumerate(icons):
        p = S.piece(f"icon{k}", fn, (300, 300), calm=True); S.land(p, at, xs[k], 540, sound="set" if k == 0 else None)
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID"]):
        c = S.words(f"lab{k}", l, size=44); S.land(c, icons[k][1] + 0.1, xs[k], 820, sound=None)
    ar = S.piece("arrow", arrow, (420, 100)); S.carve_on(ar, w("answer") - 0.3, 0.5, 1480, 980)


@shot("F1-B_window")
def _(S, w):
    """the period room as it is; the candle and the geranium set INTO it (shadows away from the window), no halos"""
    eng_ground(S, "breakfast", "met788227_the_breakfast_1813.jpg", (1150, 180, 2200, 770), 0.0, w("young") - 0.2)
    cbox(S, "jd", "JOHN DALTON · 1792", w("dalton"), "ll", size=40)
    cd = S.piece("candle", candle, (160, 320)); seat(S, cd, w("candlelight") - 0.3, 1230, 850, light=(1, -0.6))
    fl = S.piece("flame", flame, (64, 96)); S.ink_in(fl, w("candlelight"), 0.4, 1230, 712, sound=None)
    pt = S.piece("pot", pot, (240, 180)); seat(S, pt, w("geranium") - 0.2, 1580, 930, light=(1, -0.6))
    g = S.piece("ger_pot", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (400, 400))
    S.colour_in(g, w("geranium") - 0.1, 0.7, 1580, 710)


@shot("F1-D_diary")
def _(S, w):
    """the real 1793 book and his diary on his desk under the lamp (scale: world; light: lamp upper left)"""
    S.land(S.ground("desk_d", draw=G3.desk()), 0.0, 960, 540, sound=None)
    P = SRC + "dalton1793_meteorological_title.jpg"
    from PIL import Image as _I
    iw, ih = _I.open(P).size
    col, key, m = page(S, "met", P, (640, 1010), 560, 560, w("50") - 0.2, crop=(0, 0, iw, ih), backing=True)
    dp = S.piece("dpage", diary_page, (720, 900)); seat(S, dp, w("diary") - 0.1, 1360, 560, r=-3, sound="set")
    rows = [cloud_row("cloud"), cloud_row("rain"), cloud_row("sun"), cloud_row("cloud"), cloud_row("rain"), cloud_row("sun")]
    y0, step = 150, (880 - 170) / 6
    for k, fn in enumerate(rows):
        p = S.piece(f"row{k}", fn, (480, 86)); at = w("weather") if k == 0 else w("single") - 0.3 + 0.1 * k
        S.land(p, at, 1400, 560 - 440 + y0 + k * step - 30, sound=None)
    cbox(S, "ex", "METEOROLOGICAL OBSERVATIONS · 1793", w("50"), "ll", size=32)


@shot("F1-G_friends")
def _(S, w):
    eng_ground(S, "lloyds", "met744543_lloyds_subscription_room_1809.jpg", (200, 700, 2300, 1880), 0.0, w("asks") - 0.3)
    g = S.piece("ger", lambda d, ww, hh: geranium(d, ww, hh, col=PINK), (300, 300)); seat(S, g, w("granted") - 0.1, 960, 560, light=(0.4, -1))
    for k, (x, y) in enumerate([(380, 560), (1500, 540), (700, 600)]):
        st = S.words(f"same{k}", "SAME", size=56, frame=True)
        S.land(st, w("same", 126.0) + 0.15 * k, x, y, r=-8, sound="set" if k == 0 else None)
    rg = S.piece("rg_one", ring_mark, (260, 420)); S.carve_on(rg, w("only") - 0.1, 0.5, 1640, 780)
    cbox(S, "one", "ONLY ONE SEES WHAT DALTON SEES", w("sees", 130.0) - 0.1, "ll", size=36)


@shot("F1-L_three")
def _(S, w):
    """the brothers and the mother in one room: day room in perspective, the window the light; the figures stand on
    the floor and cast shadows away from the window (no halos)"""
    S.land(S.ground("room_l", draw=G3.day_room(vp=(1100, 470), window=(1380, 150, 1700, 600))), 0.0, 960, 540, sound=None)
    CL = ENG + "met786232_quaker_and_clarke_1809.jpg"
    b1 = S.figure("b1", CL, (1250, 250, 2050, 1620), 860, mode="own"); seat(S, b1, 0.1, 420, 590, sound="set", light=(0.8, -0.4), dist=34)
    b2 = S.figure("b2", ENG + "met823883_quaker_in_love_1815.jpg", (160, 1030, 570, 1930), 800, mode="own"); seat(S, b2, w("grown") - 0.1, 800, 610, light=(0.8, -0.4), dist=34)
    mo = S.figure("mo", ENG + "met744469_quakers_meeting_1809.jpg", (380, 1410, 490, 1800), 780, mode="own"); seat(S, mo, w("mother") - 0.1, 1500, 640, sound="set", light=(0.8, -0.4), dist=34)
    pg = S.piece("peg", lambda d, ww, hh: d.rectangle((0, 0, ww, hh), fill=WOOD, outline=INK, width=4), (200, 26)); S.land(pg, 0.05, 1150, 200, sound=None)
    st = S.piece("stk", stockings, (240, 280)); seat(S, st, 0.05, 1150, 350, light=(0.8, -0.4))
    cbox(S, "dk", "“DARK” TO BOTH SONS", 0.6, "ul", size=38)
    cbox(S, "rd", "“RED” TO THEIR MOTHER", w("mother") + 0.2, "ur", size=38)


@shot("F1-M_grid")
def _(S, w):
    """scale: world, seen from above (Vallotton's crowd): a hundred men in rows that grow toward us, filling the frame;
    eight are ringed"""
    rows = 10
    def crowd(d, ww, hh, col=INK, only=None):
        for r in range(rows):
            y = 60 + (r ** 1.25) * 52; sc = 0.45 + r * 0.075
            for c in range(10):
                k = r * 10 + c
                if only is not None and k not in only: continue
                x = ww / 2 + (c - 4.5) * (150 * sc + 40)
                hw = 46 * sc
                d.ellipse((x - hw * 0.55, y, x + hw * 0.55, y + hw * 1.1), fill=col)                 # head
                d.rectangle((x - hw, y - hw * 0.2, x + hw, y + hw * 0.05), fill=col)                 # hat brim
                d.rectangle((x - hw * 0.55, y - hw * 0.75, x + hw * 0.55, y), fill=col)              # crown
                d.polygon([(x - hw * 1.3, y + hw * 3.2), (x - hw * 0.8, y + hw * 1.1), (x + hw * 0.8, y + hw * 1.1), (x + hw * 1.3, y + hw * 3.2)], fill=col)
    RING = [3, 17, 24, 38, 51, 66, 72, 89]
    S.land(S.ground("room_m", draw=G3.day_room(vp=(960, 300), window=(820, 60, 1100, 200), light_floor=False, posts=False)), 0.0, 960, 540, sound=None)
    g = S.piece("crowd", crowd, (1920, 1080)); S.land(g, w("thing") - 0.1, 960, 540, sound="set")
    for i, k in enumerate(RING):
        r, c = divmod(k, 10); y = 60 + (r ** 1.25) * 52; sc = 0.45 + r * 0.075; x = 960 + (c - 4.5) * (150 * sc + 40)
        rr = S.piece(f"r{i}", ring_mark, (int(150 * sc), int(260 * sc))); S.land(rr, w("eight") + 0.1 * i, x, y + 70 * sc, sound="set" if i == 0 else None)
    cbox(S, "n8", "8 IN 100", w("hundred") - 0.1, "ul", size=84)
    cbox(S, "eu", "MEN OF EUROPEAN DESCENT", w("european") - 0.1, "ur", size=34)
    for k, (nm, x) in enumerate((("RED", 1560), ("GREEN", 1760))):
        sq = S.piece(f"sw{k}", lambda d, ww, hh, c=(SC, LEAF)[k]: d.rectangle((0, 0, ww, hh), fill=c, outline=INK, width=8), (150, 110)); S.land(sq, w("reds") - 0.1 + 0.3 * k, x, 930, sound=None)
        c = S.words(f"swl{k}", nm, size=34); S.land(c, w("reds") + 0.3 * k, x, 1030, sound=None)


@shot("F1-O_words")
def _(S, w):
    """three planes, blue sky the dominant field, sun the light; the words cut into blocks"""
    S.land(S.ground("meadow3", draw=G3.meadow()), 0.0, 960, 540, sound=None)
    cbox(S, "samenames", "SAME NAMES", w("names") - 0.1, "ul", size=60)
    c = S.piece("cherries", cherry, (360, 420)); seat(S, c, w("cherries") - 0.15, 1000, 520, light=(-0.6, 1), sound="set")
    cbox(S, "ol0", "GRASS", w("grass"), (330, 740), size=48)
    cbox(S, "ol1", "CHERRIES", w("cherries"), (1000, 780), size=48)
    cbox(S, "ol2", "SKY", w("sky"), (1660, 330), size=48)


@shot("F1-R_litphil")
def _(S, w):
    eng_ground(S, "surrey", "met398722_surrey_institution_1809.jpg", (130, 560, 2270, 1764), 0.0, w("stands") - 0.3)
    rg = S.piece("rg_lect", ring_mark, (220, 300)); S.carve_on(rg, w("stands") + 0.3, 0.5, 1494, 628)
    cbox(S, "banner", "LITERARY & PHILOSOPHICAL SOCIETY", w("literary") - 0.1, "top", size=60, sound="thump")
    lp = S.words("lp", "LIT & PHIL", size=52, frame=True); S.land(lp, w("lit") - 0.05, 1500, 270, r=-6, sound="set")


@shot("F1-AA_not")
def _(S, w):
    """back on his desk under the lamp (callback to F1-D, the same place on purpose): the tag and the tin set in the
    lamplight, struck through"""
    S.land(S.ground("desk_aa", draw=G3.desk()), 0.0, 960, 540, sound=None)
    tg = S.piece("tag", tag, (620, 360), calm=True); tn = S.piece("tin", tin, (460, 500), calm=True)
    seat(S, tg, w("film") - 0.1, 640, 600, sound="set", r=-4); seat(S, tn, w("film") + 0.3, 1320, 560)
    x1 = S.piece("x1", cross, (560, 480)); S.carve_on(x1, w("names") - 0.05, 0.3, 640, 600)
    x2 = S.piece("x2", cross, (480, 480)); S.carve_on(x2, w("paint") - 0.05, 0.3, 1320, 560)
    cbox(S, "nl", "COLOUR NAMES", w("names") - 0.2, (640, 900), size=44); cbox(S, "pl", "PAINT", w("paint") - 0.2, (1320, 900), size=44)
    cbox(S, "where", "WHERE COLOUR IS MADE", w("where"), "top", size=56)


@shot("F1-AB_board", reverse=True)
def _(S, w):
    night(S, "board_ab", G3.board_dark())
    xs = [140, 550, 960, 1370, 1780]
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID", "CONES", "BRAIN"]):
        c = S.words(f"s{k}", l, size=52); S.land(c, w("suspect") - 0.1 + 0.1 * k, xs[k], 580, sound="set" if k == 0 else None)
    p = S.piece("pin", pin, (130, 210)); S.land(p, w("flower", 296.0) - 0.1, xs[0], 300, sound="set")


@shot("F1-AC_newton", reverse=True)
def _(S, w):
    """Newton's darkened room: the beam from the shutter hole to the prism is the light and the subject"""
    night(S, "newton_room", G3.newton_dark(hole=(1900, 120), prism=(1340, 600)))
    pr = S.piece("prism", lambda d, ww, hh: d.polygon([(ww / 2, 0), (ww, hh), (0, hh)], outline=INK, width=22), (300, 280)); S.land(pr, 0.05, 1300, 640, sound=None)
    def spec(d, ww, hh):
        for k, c in enumerate((SC, SF, LEAF, BLUE)):
            d.polygon([(0, hh / 2 - 6), (ww, k * hh / 4), (ww, (k + 1) * hh / 4), (0, hh / 2 + 6)], fill=c)
    sp = S.piece("spectrum", spec, (520, 420), boil=0); S.ink_in(sp, w("leans") + 0.4, 0.8, 1180 - 260 + 30, 860, sound=None)
    from PIL import Image as _I
    iw, ih = _I.open(SRC + "newton_swaine_after_seeman1726.jpg").size
    col, key, m = page(S, "newton", SRC + "newton_swaine_after_seeman1726.jpg", (620, 940), 440, 540, w("leans") - 0.1, crop=(0, 0, iw, ih), backing=True)
    cbox(S, "nm", "ISAAC NEWTON", w("newton", 307.0) - 0.1, "lr", size=64, sound="thump")


# upgrade 7 on the turns: the proof is lifted off the opening's promise card and the question card
_g = SHOTS["F0-G_promise"][0]
def _promise(S, w): _g(S, w); proof_lift(S, 0.0, 0.7)
SHOTS["F0-G_promise"] = (_promise, SHOTS["F0-G_promise"][1])
_j = SHOTS["F0-J_question"][0]
def _question(S, w): _j(S, w); proof_lift(S, 0.0, 0.6)
SHOTS["F0-J_question"] = (_question, SHOTS["F0-J_question"][1])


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
    if sid in FOOT and os.environ.get("STILLS") and not os.path.exists(FOOT[sid][0]):
        print("skip footage (missing)", sid); continue
    if sid in FOOT:
        src, ss, colour = FOOT[sid]; clip = footage(sid, src, ss, colour); ev = [(0.05, "roller")]
        if sid == "F0-L_flower":
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", clip, "-frames:v", "1", os.path.join(OUT, "peel_F0-L.png")], check=True)
    else:
        fn, kw = SHOTS[sid]
        S = Scene(round(t1 - t0, 3), CACHE, reverse=kw.get("reverse", False), shown=shown["ch1" if sid.startswith("F1") else "ch0"])
        w = lambda word, after=None, t0=t0: round(gw(word, t0 if after is None else after) - t0, 3)
        fn(S, w)
        if os.environ.get("STILLS"):                     # look-sheet mode: settled stills only, no video (v2)
            S.check_colour_events()
            pimg = np.asarray(Image.open(reverse_ground if kw.get("reverse") else PAPER).convert("RGB").resize((1920, 1080)), float)
            fr = [float(f) for f in os.environ["STILLS"].split(",")]
            for f in fr:
                Image.fromarray(S.frame(min(t1 - t0 - 0.05, (t1 - t0) * f), pimg)).save(os.path.join(OUT, f"still_{sid}_{int(f * 100)}.jpg"), quality=88)
            print("still", sid, flush=True); continue
        clip, ev = S.render(OUT, sid, reverse_ground if kw.get("reverse") else PAPER)
    plan.append({"sid": sid, "t0": t0, "t1": t1, "clip": clip, "events": [[round(t0 + t, 3), k] for t, k in ev]})
    print(f"{sid}: {t0:.2f}-{t1:.2f}  {os.path.basename(clip)}", flush=True)

if not ONLY:
    json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=1)
    lst = os.path.join(OUT, "clips.txt"); open(lst, "w").write("".join(f"file '{p['clip']}'\n" for p in plan))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "video.mp4")], check=True)
    print("joined", os.path.join(OUT, "video.mp4"))
