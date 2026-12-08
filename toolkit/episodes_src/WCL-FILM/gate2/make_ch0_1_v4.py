"""WCL-FILM v4, opening + chapter 1 (0:00-5:08), built shot by shot from the director table
claude/ONE_FILM_V4_SHOTS.md (Sam, 8 Dec 2026 16:41: "Apply them"; 16:58: "Do the next step here.").
v3's helpers and render loop are kept; every shot is new. Devices: Scene.dalton (SRC-177), reink/ink_swap (MOT-020),
layer/drift (MOT-021). Run from toolkit/library:
  python3 ../episodes_src/WCL-FILM/gate2/make_ch0_1_v4.py OUT [SHOT ...]      (STILLS=0.25,0.5,0.92 for stills)"""
import json, math, os, subprocess, sys, re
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




# ================================================================= v4 (8 Dec 2026): every shot from the director table
# claude/ONE_FILM_V4_SHOTS.md (Sam, 16:41: "Apply them"; 16:40: "someone needs to think through those and correct them
# properly"). Rules: one subject; max 3 made elements (ground + subject + one word block); words on a paper strip over
# plates; title-safe (96 px sides, 54 px top); the bottom 90 px clear; 4 reverse (night) shots only.
from lino_motion import SUBJECT_C, INK_EXTRA
CH = (157, 36, 11)
M_INK = SUBJECT_C[1]
DRAB, CHERRY, RED = INK_EXTRA["drab"], INK_EXTRA["cherry"], INK_EXTRA["red"]
PEL = ENG + "wellcome_V0044440_pelargonium_three.jpg"; PEL_CROP = (150, 130, 1380, 1330)        # SRC-178 flower 1 (whole outline; flower 3 tucks behind flower 2)
JARS = ENG + "wellcome_V0007819ER_specimen_jars.jpg"; JAR_CROP = (690, 640, 900, 1125)         # SRC-179 Fig. 5 (empty)
EYES = ENG + "wellcome_V0008056EB_eye_seven_figures.jpg"; EYE_CROP = (1230, 1440, 1670, 1880)   # SRC-180 fig. II
CHER = ENG + "cma380086_brookshaw_cherries_1812.jpg"; CHER_CROP = (1050, 2200, 2000, 2980); LEAF_CROP = (1680, 1520, 2560, 2260)  # SRC-181
STOCK = ENG + "cma101583_stockings_1790.jpg"                                                    # SRC-182
SAFE_L, SAFE_R, SAFE_T, SAFE_B = 96, 1824, 54, 975                                              # title-safe + the 90 px player band
PH = 918                                                                                        # pages at 85% of the height


def strip(S, name, text, t, x=None, y=None, where="bl", size=40, max_w=1100):
    """the one word block: clean Fraunces on a paper strip, always inside title-safe, never in the bottom 90 px"""
    c = S.caption(name, text, size=size, max_w=max_w, bg=True)
    if x is None:
        x = {"bl": SAFE_L + c.w / 2, "br": SAFE_R - c.w / 2, "bc": 960, "tl": SAFE_L + c.w / 2, "tr": SAFE_R - c.w / 2, "tc": 960}[where]
    if y is None:
        y = SAFE_B - c.h / 2 - 6 if where[0] == "b" else SAFE_T + 80 + c.h / 2      # top strips sit under the tag row
    assert SAFE_L - 1 <= x - c.w / 2 and x + c.w / 2 <= SAFE_R + 1 and SAFE_T - 1 <= y - c.h / 2 and y + c.h / 2 <= SAFE_B + 1, (name, x, y, c.w, c.h)
    S.land(c, t, x, y, sound=None); return c


def illus(S, t=0.0):
    """honesty tag wherever the Dalton figure acts (top-left, fixed; not counted as an element)"""
    c = S.caption("tag_illus", "ILLUSTRATION", size=22, font="mono", bg=True)
    S.land(c, t, SAFE_L + c.w / 2, SAFE_T + c.h / 2, sound=None); return c


def ground_plate(S, name, file, crop, depth=0.0, s=1.0, t=0.0):
    g = S.ground(name, file, crop=crop, press_mode="plate")
    if depth: S.layer(g, depth)
    S.land(g, t, 960, 540, s=s, sound=None); return g


_NIGHT = {}
def night_ground(S, rays_from=(-80, 420), n=5):
    """the four night shots: flat key ink, the only cuts are a fan of light rays from one side (no wavy fill)"""
    p = os.path.join(OUT, f"night_{rays_from[0]}_{rays_from[1]}_{n}.png")
    if not os.path.exists(p):
        im = Image.new("RGB", (1920, 1080), INK); d = ImageDraw.Draw(im)
        import math as _m
        cx, cy = rays_from
        for k in range(n):
            a = _m.radians(-22 + 44 * k / max(1, n - 1)); w_ = 0.018
            d.polygon([(cx, cy), (cx + 2600 * _m.cos(a - w_), cy + 2600 * _m.sin(a - w_)), (cx + 2600 * _m.cos(a + w_), cy + 2600 * _m.sin(a + w_))], fill=(84, 74, 64))
        im.save(p)
    g = S.ground("night", p, press_mode="plate"); S.land(g, 0.0, 960, 540, sound=None); return g


def own(S, name, path, crop, height, mask=True):
    """a real object cut from its plate, printed in its OWN colours (cherries red, leaves green)"""
    return S.figure(name, path, crop, height, mode="own")


def rgba_piece(S, name, png, height):
    """a cut-out photo already saved with its alpha (laurel, sealing wax), in its own colours on our paper"""
    im = Image.open(png).convert("RGBA"); s = height / im.height; im = im.resize((round(im.width * s), height), Image.LANCZOS)
    a = np.asarray(im, float); rgb = a[..., :3] / 255 * np.array(PAPER_TXT, float)
    p = Piece(name, [np.dstack([rgb, a[..., 3]]).astype(np.uint8)], boil=0); p.subject = set(); S.pieces.append(p)
    S.spec.append(["rgba", name, png, height]); return p


def ger_key(S, height=460):
    return S.figure("ger_key", PEL, PEL_CROP, height, mode="ink", colour=False)


def dalton_at(S, name, x, t, height=820, mirror=False, paler=False, sound="set"):
    """Dalton enters from the bottom edge (the bust's cut foot stays below the frame); returns (piece, hand x, hand y)"""
    d = S.dalton(name, height=height, mirror=mirror, paler=paler)
    y = 1080 - height / 2 + 30; S.land(d, t, x, y, sound=sound)
    hx, hy = S.at_hand(d, x, y); return d, hx, hy


def eyeball(d, w, h):
    """an eyeball seen from the front: white, a carved iris ring, a dark pupil, one catch-light (reads as an eye at once)"""
    d.ellipse((4, 4, w - 4, h - 4), fill=WH, outline=INK, width=max(4, w // 28))
    r = w * 0.27; cx, cy = w / 2, h / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=GREY, outline=INK, width=max(3, w // 40))
    for k in range(10):
        import math as _m; a = 2 * _m.pi * k / 10
        d.line((cx + r * 0.45 * _m.cos(a), cy + r * 0.45 * _m.sin(a), cx + r * 0.95 * _m.cos(a), cy + r * 0.95 * _m.sin(a)), fill=INK, width=2)
    d.ellipse((cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42), fill=INK)
    d.ellipse((cx - r * 0.6, cy - r * 0.62, cx - r * 0.3, cy - r * 0.32), fill=WH)


def candle2(d, w, h):
    """a plain tallow candle in a pewter stick: cream stick, ink outline, one drip, the stick's dish"""
    cx = w / 2; sw = w * 0.34
    d.rectangle((cx - sw / 2, h * 0.08, cx + sw / 2, h * 0.80), fill=(244, 236, 214), outline=INK, width=max(3, w // 30))
    d.polygon([(cx + sw / 2, h * 0.12), (cx + sw / 2 + 6, h * 0.30), (cx + sw / 2 - 4, h * 0.34)], fill=(244, 236, 214), outline=INK)
    d.line((cx, h * 0.02, cx, h * 0.09), fill=INK, width=max(2, w // 40))
    d.ellipse((w * 0.05, h * 0.80, w * 0.95, h * 0.92), fill=GREY, outline=INK, width=max(3, w // 30))
    d.rectangle((cx - w * 0.12, h * 0.86, cx + w * 0.12, h * 0.99), fill=GREY, outline=INK, width=max(3, w // 30))


def card(S, name, inner, t, x, y, size=(250, 330)):
    c = S.piece(name, frame_box, size, calm=True); S.cutout(c, 6); S.land(c, t, x, y, sound=None)
    if inner is not None:
        S.pieces.remove(inner); S.pieces.append(inner); S.land(inner, t + 0.05, x, y - 20, sound="set")
    return c



# ---------------------------------------------------------------- v4 cleanliness study (8 Dec 2026): layout dump for lino-clean-check
TOUCH = {}                       # shot -> set of (a, b) piece names allowed to overlap / touch (held, stacked, on a page)
def touch(S, a, b):
    S.__dict__.setdefault("touch", set()).add(tuple(sorted((a.name, b.name)))); return b


def _cut_metrics(p):
    from scipy import ndimage as _nd
    al = p.v[0][..., 3] > 127
    if not al.any(): return [0, 0, 0, 0], 0
    runs = []
    for edge in (al[0], al[-1], al[:, 0], al[:, -1]):           # alpha running along the piece's own border = a crop cut (top, bottom, left, right)
        e = np.r_[0, edge.astype(int), 0]; d = np.diff(e); st, en = np.where(d == 1)[0], np.where(d == -1)[0]
        runs.append(int((en - st).max()) if len(st) else 0)
    if not al.any(): return [0, 0, 0, 0], 0
    lab, n = _nd.label(al); sz = _nd.sum(al, lab, range(1, n + 1)) if n else np.array([0])
    big = sz.max() if n else 1
    frags = int(((sz > al.sum() * 0.002) & (sz < big * 0.05)).sum()) if n else 0
    return runs, frags


def dump_layout(S, tf, kw):
    kinds = {}
    for e in S.spec:
        if isinstance(e, list) and len(e) > 1 and isinstance(e[1], str) and e[0] in ("figure", "reink", "rgba", "piece", "caption", "words", "photo", "solid", "cutout"):
            kinds.setdefault(e[1], e[0])
    tq = math.floor(tf * S.clock + 1e-6) / S.clock if S.clock else tf
    dx, dy = S._drift(tf) if S.drifts else (0, 0)
    out = []
    for p in S.pieces:
        if getattr(p, "is_ground", False): continue
        st = p.state(tq)
        if not st or st["a"] <= 0.5: continue
        nm = p.name; base = nm.rsplit("_colour", 1)[0].rsplit("_key", 1)[0]
        kind = kinds.get(nm) or kinds.get(base) or "piece"
        if nm.startswith("brayer") or nm.endswith("_shadow"): continue
        sc = st["s"]; w_, h_ = p.w * sc, p.h * sc
        x0 = st["x"] - w_ / 2 - dx * p.depth; y0 = st["y"] - h_ / 2 - dy * p.depth
        al = Image.fromarray(p.v[0][..., 3]).resize((max(1, int(w_ / 4)), max(1, int(h_ / 4))))
        fp = os.path.join(OUT, "layout", f"{S._sid}_{nm}_{int(tf*100)}.png"); os.makedirs(os.path.dirname(fp), exist_ok=True); al.save(fp)
        run, frags = _cut_metrics(p) if kind in ("figure", "reink", "rgba") else ([0, 0, 0, 0], 0)
        out.append({"name": nm, "group": base, "kind": kind, "box": [round(x0), round(y0), round(x0 + w_), round(y0 + h_)], "alpha": fp,
                    "cut_runs": [round(r * sc) for r in run], "frags": frags, "allowed_cut": "_cut" in nm, "tag": nm.startswith("tag_")})
    return {"pieces": out, "touch": sorted(getattr(S, "touch", set())), "camera": [list(c) for c in S.cam]}

# ---------------------------------------------------------------- opening
# v4.1 (8 Dec 2026, after the cleanliness study styles/LINOCUT_CLEANLINESS_STUDY_2026-12-08.md): one source per picture
# (Dalton on the paper stage, plates alone), whole cut-outs, held things in the hand, touch-or-clear, no strip under a
# camera push, words never repeat the narration.
KIRT = SRC + "eye_section_kirtland_hooper1803_wellcome.jpg"     # SRC-076


def held(S, fig, item, hx, hy, t, dx=0, dy=0, sound=None, colour=False):
    """an object IN the hand: its lower part overlaps the fingers (declared touching for the clean check)"""
    x, y = hx + dx, hy + dy - item.h / 2 + 30
    (S.colour_in(item, t, 0.7, x, y) if colour else S.land(item, t, x, y, sound=sound))
    touch(S, fig, item); return item


def side(S, name, text, t, px, pw, size=44, y=None):
    """a strip set close beside a page (40 px off its right edge, bottom-aligned with the page)"""
    c = S.caption(name, text, size=size, max_w=760, bg=True)
    x = px + pw / 2 + 40 + c.w / 2; x = min(x, SAFE_R - c.w / 2)
    y = y if y is not None else 540 + PH / 2 - c.h / 2 - 10
    S.land(c, t, x, y, sound=None); return c


@shot("F0-A_cut")
def _(S, w):
    """night surgery 1/2: the real 1803 eye section as a paper shape on black; the saffron blade cuts; the back lifts away"""
    night_ground(S, (-80, 380))
    fr = S.figure("eye_front_cut", KIRT, (150, 350, 2250, 2150), 640, mode="own")
    bk = S.figure("eye_back_cut", KIRT, (150, 2150, 2250, 2900), 266, mode="own")
    S.land(fr, 0.05, 900, 120 + 320, sound="set"); S.land(bk, 0.05, 900, 120 + 640 + 133, sound=None)
    touch(S, fr, bk)
    bl = S.piece("blade", rect_fill(SF), (900, 10), boil=0, calm=True)
    S.carve_on(bl, w("cuts") - 0.05, 0.45, 900, 120 + 640); touch(S, bl, fr); touch(S, bl, bk)
    S.events.append((w("cuts"), "gouge"))
    S.move(bk, w("back"), 0.8, x=1250, y=980, r=-10)
    S.lift(bl, w("back") + 0.6, sound=None)


def window_ring(d, w, h):
    d.ellipse((6, 6, w - 6, h - 6), fill=WH, outline=INK, width=8)
    d.ellipse((w * 0.22, h * 0.22, w * 0.78, h * 0.78), fill=INK)
    d.ellipse((w * 0.22 + 8, h * 0.22 + 8, w * 0.78 - 8, h * 0.78 - 8), fill=WH)


@shot("F0-B_window")
def _(S, w):
    """night surgery 2/2: the front of the eye, a clean paper ring, held up on two forceps tips; scarlet only inside"""
    night_ground(S, (-80, 380))
    inner = S.piece("inner", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=SC), (250, 250), boil=0, calm=True)
    rgi = Image.new("RGBA", (430, 430), (0, 0, 0, 0)); dd = ImageDraw.Draw(rgi)
    dd.ellipse((4, 4, 426, 426), fill=PAPER_TXT + (255,), outline=INK + (255,), width=8)
    dd.ellipse((95, 95, 335, 335), fill=(0, 0, 0, 0), outline=INK + (255,), width=8)
    rg = Piece("ring", [np.asarray(rgi)], boil=0); rg.subject = set(); S.pieces.append(rg); S.spec.append(["ringv41", "ring"])
    fc = S.piece("forceps", lambda d, ww, hh: (d.line((ww * 0.35, 0, ww * 0.48, hh), fill=WH, width=10), d.line((ww * 0.65, 0, ww * 0.52, hh), fill=WH, width=10)), (90, 300), boil=0, calm=True)
    for p_ in (rg, fc): S.land(p_, 0.05, 960, 740 if p_ is rg else 740 + 330, sound=None)
    S.move(rg, w("holds"), 0.8, y=470); S.move(fc, w("holds"), 0.8, y=470 + 330)
    S.pieces.remove(inner); S.pieces.insert(S.pieces.index(rg), inner)
    S.land(inner, w("scarlet") - 0.2, 960, 470, sound=None)
    touch(S, rg, inner); touch(S, rg, fc)
    S.camera(w("scarlet") + 0.3, 2.4, 1.8, 960, 470)


@shot("F0-C_guess")
def _(S, w):
    sq = S.piece("scarlet", rect_fill(SC), (460, 460), calm=True, boil=0); S.land(sq, 0.05, 960, 450, sound="set")
    strip(S, "q", "Does it still look scarlet to him?", w("guess") - 0.1, 960, 820, size=48)


@shot("F0-D_pin")
def _(S, w):
    sq = S.piece("scarlet", rect_fill(SC), (460, 460), calm=True, boil=0); S.land(sq, 0.0, 960, 450, sound=None)
    S.move(sq, w("pin") - 0.1, 0.7, x=1620, y=260, s=0.46)
    p = S.piece("pin", pin, (90, 150), calm=True); S.land(p, w("somewhere") - 0.05, 1620, 200, sound="set"); touch(S, sq, p)


@shot("F0-E_dalton")
def _(S, w):
    P = SRC + "dalton_turner1834.jpg"; iw, ih = Image.open(P).size; pw = int(PH * iw / ih)
    page(S, "turner", P, (pw, PH), 820, 540, w("dead") - 0.1)
    side(S, "nm", "John Dalton · 1766–1844", w("dalton") - 0.05, 820, pw, size=46)


@shot("F0-F_flower")
def _(S, w):
    g = ger_key(S, 640); pk = S.reink(g, PINK, "ger_pink"); sk = S.reink(g, SKY, "ger_sky")
    S.colour_in(pk, w("pink") - 0.1, 0.7, 960, 470)
    S.ink_swap(pk, sk, w("sky") - 0.1, 0.9)
    strip(S, "day", "to Dalton, by day", w("day") - 0.1, 960, 900, size=44)


@shot("F0-G_promise")
def _(S, w):
    """Dalton on the paper stage; two carved eyes settle ON his raised fingers on 'eyes'"""
    illus(S, 0.0)
    d, hx, hy = dalton_at(S, "dalton", 1320, 0.05, height=900)
    eyes = []
    for k in range(2):
        e = S.piece(f"eye{k}", eyeball, (120, 120), calm=True); S.cutout(e, 4)
        S.land(e, w("eyes") - 0.05 + 0.12 * k, hx - 50 + 125 * k, hy - 30, sound="set" if k == 0 else None); touch(S, d, e); eyes.append(e)
    touch(S, eyes[0], eyes[1])


@shot("F0-H_shelf")
def _(S, w):
    """the real 1749 jar plate excerpt standing on one shelf line; the two eyes inside it"""
    sh = S.piece("shelf", rect_fill(INK), (640, 22), boil=0, calm=True); S.land(sh, 0.0, 960, 820, sound=None)
    cw, ch_ = JAR_CROP[2] - JAR_CROP[0], JAR_CROP[3] - JAR_CROP[1]; jh = 620; jw = int(jh * cw / ch_)
    col, key, m = page(S, "jar", JARS, (jw, jh), 960, 820 - jh / 2 - 11, 0.05, crop=JAR_CROP)
    touch(S, sh, col)
    for k in range(2):
        e = S.piece(f"eye{k}", eyeball, (96, 96), calm=True); S.cutout(e, 3)
        S.land(e, w("eyes") - 0.05 + 0.15 * k, 925 + 70 * k, 690 + 26 * k, sound=None); touch(S, col, e)
    touch(S, S.pieces[-1], S.pieces[-2])
    strip(S, "yrs", "about 150 years", w("150") - 0.1, 960, 920, size=46)


@shot("F0-I_empty")
def _(S, w):
    eb = S.piece("empty", empty_block, (600, 600), calm=True); S.land(eb, w("answer") - 0.1, 960, 440, sound="set")
    m = S.piece("m_guess", rect_fill(M_INK), (200, 200), calm=True, boil=0); S.colour_in(m, w("blue") - 0.1, 0.7, 960, 440); touch(S, eb, m)
    strip(S, "five", "seen by five people: “unprecedented”", w("five") - 0.1, 960, 870, size=44)


@shot("F0-J_question")
def _(S, w):
    l1 = S.words("l1", "Where is the colour you see", size=92); l2 = S.words("l2", "actually made?", size=92)
    S.land(l1, w("where") - 0.1, 960, 470, sound="thump"); S.land(l2, w("made") - 0.1, 960, 600, sound=None)
    touch(S, l1, l2)


@shot("F0-K_suspects")
def _(S, w):
    """five cards in a row (one group), each picture on its word"""
    xs = [960 + (k - 2) * 320 for k in range(5)]
    gk = ger_key(S, 200)
    sun = lambda d, ww, hh: ([d.line((ww / 2, hh / 2, ww / 2 + ww * 0.48 * math.cos(a), hh / 2 + hh * 0.48 * math.sin(a)), fill=SF, width=8) for a in [i * math.pi / 6 for i in range(12)]], d.ellipse((ww * 0.3, hh * 0.3, ww * 0.7, hh * 0.7), fill=SF, outline=INK, width=6))
    inners = [gk, S.piece("c1_light", sun, (190, 190), calm=True), S.piece("c2_eye", eyeball, (170, 170), calm=True),
              S.piece("c3_q", glyph("?", 190, INK), (150, 220), calm=True), S.piece("c4_q", glyph("?", 190, INK), (150, 220), calm=True)]
    times = [w("flower") - 0.1, w("light") - 0.1, w("fluid") - 0.1, w("two") - 0.1, w("more") - 0.1]
    cards = []
    for k in range(5):
        c = card(S, f"c{k}", inners[k], times[k], xs[k], 470); touch(S, c, inners[k]); cards.append(c)
    for k in range(4): touch(S, cards[k], cards[k + 1])


# F0-L_flower: footage (SRC-128)

# ---------------------------------------------------------------- chapter 1
@shot("F1-CARD", reverse=True)
def _(S, w):
    night_ground(S, (2000, 300))
    n = S.words("ch_n", "1", size=180); t1 = S.words("ch_t", "THE FLOWER THAT", size=80); t2 = S.words("ch_t2", "CHANGED COLOUR", size=80)
    S.land(n, 0.0, 960, 300, sound=None); S.land(t1, 0.0, 960, 540, sound=None); S.land(t2, 0.0, 960, 670, sound=None)
    touch(S, t1, t2); touch(S, n, t1)
    S.peel(0.15, 1.1, os.path.join(OUT, "peel_F0-L.png"))


@shot("F1-A_kendal")
def _(S, w):
    """the map alone; the town ringed; the place and date carved into a box lower left (no camera push under words)"""
    crop = os.path.join(OUT, "kendal_crop.png")
    if not os.path.exists(crop):
        Image.open(SRC + "bowen1760_cumberland_westmorland.jpg").convert("RGB").crop((1200, 3270, 2800, 4170)).resize((1920, 1080), Image.LANCZOS).save(crop)
    col, key = S.photo_blocks("map", crop)
    S.ink_in(col, w("story") - 0.2, 0.8); S.land(key, w("kendal") - 0.3, 960, 540, sound="set")
    rgm = S.piece("ring_k", ring_mark, (320, 240)); S.carve_on(rgm, w("kendal"), 0.5, 940, 700); touch(S, col, rgm)
    c = strip(S, "k", "Kendal · autumn 1792", w("autumn") - 0.3, where="bl", size=46); touch(S, col, c)


@shot("F1-B_window")
def _(S, w):
    """Dalton on the paper stage holding the geranium by candlelight: the candle on a carved table line at left"""
    illus(S, 0.0)
    d, hx, hy = dalton_at(S, "dalton", 1340, w("young") - 0.2)
    tb = S.piece("table", rect_fill(INK), (560, 18), boil=0, calm=True); S.land(tb, w("candlelight") - 0.4, 420, 800, sound=None)
    cd = S.piece("candle", candle2, (140, 280), calm=True); S.land(cd, w("candlelight") - 0.3, 420, 800 - 140 - 4, sound=None)
    fl = S.piece("flame", flame, (56, 84)); S.ink_in(fl, w("candlelight"), 0.4, 420, 800 - 280 - 30, sound=None)
    touch(S, tb, cd); touch(S, cd, fl)
    g = ger_key(S, 330); pk = S.reink(g, PINK, "ger_pink")
    held(S, d, pk, hx, hy, w("geranium") - 0.1, dx=10, colour=True)
    strip(S, "jd", "John Dalton · 1792", w("dalton") + 0.2, where="bl", size=40)


@shot("F1-C_quaker")
def _(S, w):
    ground_plate(S, "quakers", ENG + "met744469_quakers_meeting_1809.jpg", (110, 560, 2290, 1786), depth=1.0, s=1.06)
    S.drift(0.3, 7.0, 40)
    strip(S, "plain", "plain clothes · plain words", w("plain") - 0.1, where="tl", size=44)


@shot("F1-D_diary")
def _(S, w):
    """his real 1793 book at left; Dalton at right with a quill in his raised hand"""
    illus(S, 0.0)
    P = SRC + "dalton1793_meteorological_title.jpg"; iw, ih = Image.open(P).size
    ph = 820; page(S, "met", P, (int(ph * iw / ih), ph), 560, 560, w("50") - 0.2)
    d, hx, hy = dalton_at(S, "dalton", 1460, w("diary") - 0.3, height=800)
    strip(S, "yrs", "every day, for 50+ years", w("single") - 0.2, where="tr", size=44)


@shot("F1-E_daylight")
def _(S, w):
    g = ger_key(S, 640); pk = S.reink(g, PINK, "ger_pink"); sk = S.reink(g, SKY, "ger_sky")
    S.land(pk, 0.05, 960, 470, sound="set")
    S.ink_swap(pk, sk, w("sky") - 0.1, 0.9)


@shot("F1-F_p30")
def _(S, w):
    P = SRC + "dalton1798_p30.jpg"
    cr = para_crop(P, ["astonishingly changed"], (900, PH), above=3, below=4)
    col, key, m = page(S, "p30", P, (900, PH), 560, 540, w("tonight") - 0.05, crop=cr)
    hl(S, "hla", P, m, "astonishingly changed", w("astonishingly") - 0.1)
    g = ger_key(S, 440); sk = S.reink(g, SKY, "ger_sky"); rd = S.reink(g, RED, "ger_red", subject=set())
    S.land(sk, 0.05, 1450, 470, sound=None)
    S.ink_swap(sk, rd, w("now", 114.0) - 0.1, 0.9)


@shot("F1-G_friends")
def _(S, w):
    """the room of men alone (Lloyd's 1809), drifting; on 'Only one' it pales; the question in a box"""
    full, pale = S.ground("lloyds", ENG + "met744543_lloyds_subscription_room_1809.jpg", crop=(200, 700, 2300, 1880), press_mode="plate", proof=True)
    for p_ in (full, pale): S.layer(p_, 1.0); S.land(p_, 0.0, 960, 540, s=1.05, sound=None)
    S.drift(0.2, 8.0, 40)
    S._key(full, w("only") - 0.1, travel=False, a=0.0)
    strip(S, "who", "Who’s right?", w("right") - 0.1, where="tl", size=48)


@shot("F1-H_brothers")
def _(S, w):
    """John and Jonathan face to face (one carving, mirrored, Jonathan paler); the sky-blue flower in John's hand"""
    illus(S, 0.0)
    d, hx, hy = dalton_at(S, "john", 1500, 0.05, height=780)
    dalton_at(S, "jonathan", 420, w("jonathan") - 0.15, height=760, mirror=True, paler=True)
    g = ger_key(S, 300); sk = S.reink(g, SKY, "ger_sky", subject=None)
    held(S, d, sk, hx, hy, w("same") - 0.2, dx=10)
    strip(S, "jn", "Jonathan", w("jonathan"), where="tl", size=44)


@shot("F1-I_lonsdale")
def _(S, w):
    P = SRC + "lonsdale1874_title.jpg"; iw, ih = Image.open(P).size; pw = int(PH * iw / ih)
    page(S, "lons", P, (pw, PH), 760, 540, w("another") - 0.1)
    side(S, "later", "written 30 years after he died", w("long") - 0.1, 760, pw, size=42)


@shot("F1-J_stockings")
def _(S, w):
    """Dalton on the paper stage; the 1790 stockings hang from his hand in his own dark ink"""
    illus(S, 0.0)
    d, hx, hy = dalton_at(S, "dalton", 1380, 0.1, height=820)
    st = S.figure("stock_key", STOCK, (0, 0, 2421, 3400), 360, mode="ink", colour=False)
    dr = S.reink(st, DRAB, "stock_drab", subject=set(), cut=0.25)
    S.land(dr, w("stockings") - 0.1, hx + 30, hy + 120, sound="set"); touch(S, d, dr)


@shot("F1-K_p99")
def _(S, w):
    P = SRC + "lonsdale1874_p99.jpg"
    cr = para_crop(P, ["as red as a cherry"], (980, PH), above=6, below=5)
    col, key, m = page(S, "p99", P, (980, PH), 590, 540, w("mother") - 0.1, crop=cr)
    hl(S, "hlm", P, m, "as red as a cherry", w("red", 154.0) - 0.2)
    st = S.figure("stock_key", STOCK, (0, 0, 2421, 3400), 520, mode="ink", colour=False)
    dr = S.reink(st, DRAB, "stock_drab", subject=set(), cut=0.25); ch = S.reink(st, CHERRY, "stock_cherry", subject=set(), cut=0.25)
    S.land(dr, 0.05, 1450, 420, sound=None)
    S.ink_swap(dr, ch, w("red", 154.0) - 0.1, 0.9)
    c = own(S, "cherries", CHER, CHER_CROP, 230); S.land(c, w("cherry") - 0.05, 1640, 830, sound="set")


@shot("F1-L_three")
def _(S, w):
    """the brothers (one carving, mirrored; Jonathan paler) and the stockings: theirs drab, the same pair cherry for her"""
    illus(S, 0.0)
    jo, _, _ = dalton_at(S, "jonathan", 300, w("grown") - 0.1, height=660, mirror=True, paler=True)
    jn, _, _ = dalton_at(S, "john", 640, 0.05, height=720, mirror=True)
    touch(S, jo, jn)                                       # a staggered pair, John in front (Vox's row of figures)
    st = S.figure("stock_key", STOCK, (0, 0, 2421, 3400), 330, mode="ink", colour=False)
    dr = S.reink(st, DRAB, "stock_drab", subject=set(), cut=0.25); ch = S.reink(st, CHERRY, "stock_cherry", subject=set(), cut=0.25)
    S.land(dr, 0.1, 1330, 330, sound=None); S.land(ch, w("mother") - 0.1, 1640, 330, sound="set")
    touch(S, dr, ch)
    strip(S, "her", "to her", w("mother") + 0.1, 1640, 620, size=42)


@shot("F1-M_grid")
def _(S, w):
    RING = [3, 17, 24, 38, 51, 66, 72, 89]
    def grid(d, ww, hh, col=INK, only=None):
        for k in range(100):
            if only is not None and k not in only: continue
            x, y = (k % 10) * ww / 10, (k // 10) * hh / 10
            sub = Image.new("RGB", (int(ww / 10 - 16), int(hh / 10 - 12)), WH); man_icon(ImageDraw.Draw(sub), sub.width, sub.height, col)
            d._image.paste(sub, (int(x + 8), int(y + 6)))
    g = S.piece("grid", grid, (880, 740), calm=True); S.land(g, w("thing") - 0.1, 960, 450, sound="set")
    hi = S.piece("eight", lambda d, ww, hh: grid(d, ww, hh, col=SF, only=RING), (880, 740), boil=0, calm=True)
    S.land(hi, w("eight") - 0.05, 960, 450, sound="set"); touch(S, g, hi)
    strip(S, "eu", "about 8 in 100 men of European descent", w("european") - 0.2, 960, 920, size=42, max_w=1400)


@shot("F1-O_words")
def _(S, w):
    xs = [480, 960, 1440]
    objs = [own(S, "o0", CHER, LEAF_CROP, 260), own(S, "o1", CHER, CHER_CROP, 250), S.piece("o2", sky_icon, (260, 240), calm=True)]
    for k, word in enumerate(("grass", "cherries", "sky")):
        S.land(objs[k], w(word) - 0.15, xs[k], 420, sound="set")
        t = S.words(f"w{k}", word, size=80); S.land(t, w(word) - 0.1, xs[k], 690, sound=None); touch(S, objs[k], t)
    for k in range(2): touch(S, objs[k], objs[k + 1])


@shot("F1-P_dalton")
def _(S, w):
    P = SRC + "dalton_stephenson1842_litphil_wellcome.jpg"; iw, ih = Image.open(P).size; pw = int(PH * iw / ih)
    page(S, "steph", P, (pw, PH), 820, 540, w("dalton") - 0.1)


@shot("F1-Q_manchester")
def _(S, w):
    col, key = photo(S, "plan", SRC + "manchester_plan_1794.jpg", w("years") - 0.2, w("years") + 0.5)
    rgm = S.piece("ring_m", ring_mark, (300, 240)); S.carve_on(rgm, w("manchester") - 0.1, 0.5, 1000, 540); touch(S, col, rgm)
    c = strip(S, "m", "Manchester · 31 October 1794", w("october") - 0.2, where="bl", size=46); touch(S, col, c)


@shot("F1-R_litphil")
def _(S, w):
    """a lecture room of the time, alone, drifting; the society's name in a box"""
    ground_plate(S, "surrey", ENG + "met398722_surrey_institution_1809.jpg", (130, 560, 2270, 1764), depth=1.0, s=1.05)
    S.drift(0.2, 6.0, 40)
    strip(S, "lp", "the Lit & Phil, Manchester", w("short") - 0.2, where="tl", size=46)


@shot("F1-S_p28")
def _(S, w):
    P = SRC + "dalton1798_p28.jpg"
    cr = para_crop(P, ["Extraordinary facts relating to the vision of colours"], (1300, PH), above=3, below=5)
    col, key, m = page(S, "p28", P, (1300, PH), 960, 540, w("reads") - 0.1, crop=cr)
    hl(S, "hlt", P, m, "Extraordinary facts relating to the vision of colours", w("eyes") - 0.6, sec=0.3)


@shot("F1-T_p29")
def _(S, w):
    P = SRC + "dalton1798_p29.jpg"
    cr = para_crop(P, ["white, yellow, or green", "Blue, purple, pink, and crimson"], (1300, PH), above=2, below=2)
    col, key, m = page(S, "p29", P, (1300, PH), 960, 540, w("careful") - 0.1, crop=cr)
    hl(S, "hl1", P, m, "white, yellow, or green", w("colors") - 0.1)
    hl(S, "hl2", P, m, "Blue, purple, pink, and crimson", w("check") - 0.4)


@shot("F1-U_laurel")
def _(S, w):
    """the real leaf and the real wax, the same size, in their own colours; on 'To him' both reprint in his one drab"""
    lf = rgba_piece(S, "leaf", SRC + "laurel_runicearth_leaf_cutout.png", 520)
    wx = rgba_piece(S, "wax", SRC + "sealingwax_petrik_cutout.png", 520)
    S.land(lf, w("laurel") - 0.2, 600, 500, sound="set"); S.land(wx, w("wax", 219.0) - 0.2, 1320, 500, sound="set")
    l2 = S.reink(lf, DRAB, "leaf_drab", subject=set(), cut=0.3); w2 = S.reink(wx, DRAB, "wax_drab", subject=set(), cut=0.3)
    S.ink_swap(lf, l2, w("him", 226.0) - 0.4, 0.6); S.ink_swap(wx, w2, w("him", 226.0) + 0.0, 0.6)


@shot("F1-V_prism")
def _(S, w):
    """the real prism photo in its own colours; the red end dims on 'shade'; his words in a box"""
    im = Image.open(SRC + "prism_evies.jpg").convert("RGB"); sc_ = max(1920 / im.width, 1080 / im.height)
    im = im.resize((round(im.width * sc_), round(im.height * sc_)), Image.LANCZOS); ox, oy = (im.width - 1920) // 2, (im.height - 1080) // 2
    a_ = np.asarray(im.crop((ox, oy, ox + 1920, oy + 1080)), float) / 255 * np.array(PAPER_TXT, float)
    col = Piece("prism_photo", [np.dstack([a_, np.full((1080, 1920), 255.)]).astype(np.uint8)], boil=0); col.subject = set(); S.pieces.append(col)
    S.spec.append(["photo_own", "prism"]); S.ink_in(col, w("prism") - 0.4, 0.8, 960, 540)
    ov = S.piece("ov", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=GREY), (700, 160), blend="multiply", boil=0, calm=True)
    S.ink_in(ov, w("shade") - 0.2, 0.8, 640, 700, sound=None); touch(S, col, ov)
    c = strip(S, "q31", "“little more than a shade, or defect of light”", w("shade") - 0.3, where="tc", size=44, max_w=1500); touch(S, col, c)


def _section(S, t):
    P = KIRT; iw, ih = Image.open(P).size
    return page(S, "sec", P, (int(PH * iw / ih), PH), 960, 540, t)


@shot("F1-W_section")
def _(S, w):
    col, key, m = _section(S, 0.05)
    cx, cy = m(1150, 1750)
    rg = S.piece("rg", ring_mark, (330, 330)); S.carve_on(rg, w("jelly") - 0.1, 0.6, cx, cy); touch(S, col, rg)


@shot("F1-X_p43")
def _(S, w):
    col, key, m = _section(S, 0.0)
    cx, cy = m(1150, 1780)
    tint = S.piece("tint", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=SKY), (360, 380), blend="multiply", boil=0, calm=True)
    S.ink_in(tint, w("tinted") - 0.1, 0.8, cx, cy, sound="roller"); touch(S, col, tint)
    side(S, "q43", "“probably some modification of blue”", w("modification") - 0.3, 960, int(PH * 2338 / 3050), size=40, y=300)


@shot("F1-Y_glass")
def _(S, w):
    c = own(S, "cherries", CHER, CHER_CROP, 400); lf = own(S, "leaf", CHER, LEAF_CROP, 400)
    S.land(lf, 0.05, 680, 480, sound=None); S.land(c, 0.05, 1240, 480, sound=None); touch(S, lf, c)
    pn = S.piece("pane", lambda d, ww, hh: d.rectangle((0, 0, ww, hh), fill=BLUE, outline=INK, width=10), (1300, 620), blend="multiply", boil=0, calm=True)
    S.land(pn, w("glass") - 1.8, 2700, 480, sound=None); S.move(pn, w("glass") - 0.6, 0.9, x=960)
    touch(S, pn, c); touch(S, pn, lf)


@shot("F1-Z_wish")
def _(S, w):
    illus(S, 0.0)
    P = SRC + "henry1854_p25.jpg"
    py = ocr_boxes.boxes(P, "The vitreous humour was of a pale yellow")[0][0][1]
    cr = para_crop(P, ["strongly expressed wish"], (960, PH), above=9, below=2)
    cr = (cr[0], cr[1], cr[2], min(cr[3], py - 12))
    col, key, m = page(S, "h25", P, (960, PH), 560, 540, w("tested") - 0.1, crop=cr)
    hl(S, "hlw", P, m, "strongly expressed wish", w("dies") - 0.2)
    dalton_at(S, "dalton", 1640, w("asks") - 0.1, height=740)


@shot("F1-AA_not")
def _(S, w):
    l1 = S.words("l1", "where colour is made", size=110); S.land(l1, w("where") - 0.1, 960, 470, sound="thump")
    l2 = S.caption("l2", "not names · not paint", size=48); S.land(l2, w("not") - 0.1, 960, 640, sound=None); touch(S, l1, l2)


@shot("F1-AB_board", reverse=True)
def _(S, w):
    """the five suspects in white line; the flower card's picture lifts out and fills the frame in pink"""
    night_ground(S, (2000, 300))
    xs = [960 + (k - 2) * 320 for k in range(5)]
    cards, labels = [], []
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID", "?", "?"]):
        c = S.piece(f"c{k}", frame_box, (250, 330), calm=True); S.land(c, w("where") - 0.2 + 0.08 * k, xs[k], 470, sound=None)
        t = S.words(f"l{k}", l, size=36); S.land(t, w("where") + 0.08 * k, xs[k], 470 + 120, sound=None); touch(S, c, t); cards.append(c); labels.append(t)
    for k in range(4): touch(S, cards[k], cards[k + 1])
    g = ger_key(S, 760); pk = S.reink(g, PINK, "ger_pink")
    S.land(pk, w("flower", 296.0) - 0.1, xs[0], 450, s=0.25, sound="set"); S.move(pk, w("flower", 296.0) + 0.05, 0.7, x=960, y=540, s=1.0)
    for c in cards: touch(S, c, pk)
    for c in cards + labels: S._key(c, w("flower", 296.0) + 0.05, travel=False, a=0.0)


@shot("F1-AC_newton")
def _(S, w):
    P = SRC + "newton_swaine_after_seeman1726.jpg"; iw, ih = Image.open(P).size; pw = int(PH * iw / ih)
    page(S, "newton", P, (pw, PH), 820, 540, w("leans") - 0.1)
    side(S, "nm", "Isaac Newton · 1643–1727", w("newton", 307.0) - 0.1, 820, pw, size=46)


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
INTRO = {"F0-F_flower": {"geranium", "dalton_sky"}, "F0-I_empty": {"cone_M"}, "F1-B_window": {"geranium"}, "F1-E_daylight": {"dalton_sky"}}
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
                tf = min(t1 - t0 - 0.05, (t1 - t0) * f)
                Image.fromarray(S.frame(tf, pimg)).save(os.path.join(OUT, f"still_{sid}_{int(f * 100)}.jpg"), quality=88)
                # word blocks on screen at this moment, for scripts/lino-legibility-check.py (v4: the legibility check)
                texts = {e[1]: e[0] for e in S.spec if e[0] in ("caption", "words")}
                boxes = []
                for p_ in S.pieces:
                    st_ = p_.state(math.floor(tf * S.clock + 1e-6) / S.clock if S.clock else tf)
                    if p_.name in texts and st_ and st_["a"] > 0.5:
                        ww_, hh_ = p_.w * st_["s"], p_.h * st_["s"]
                        boxes.append({"name": p_.name, "kind": texts[p_.name], "bg": bool(getattr(p_, "caption", False)) and any(e[0] == "caption" and e[1] == p_.name and e[-1] for e in S.spec),
                                      "box": [round(st_["x"] - ww_ / 2), round(st_["y"] - hh_ / 2), round(st_["x"] + ww_ / 2), round(st_["y"] + hh_ / 2)],
                                      "camera": S._cam(tf)[0] > 1.001, "reverse": bool(kw.get("reverse"))})
                S._sid = sid
                json.dump({"shot": sid, "frac": f, "boxes": boxes, "mirrored_blocks": [e[1] for e in S.spec if e[0] == "block"], "layout": dump_layout(S, tf, kw)},
                          open(os.path.join(OUT, f"still_{sid}_{int(f * 100)}.json"), "w"))
            print("still", sid, flush=True); continue
        clip, ev = S.render(OUT, sid, reverse_ground if kw.get("reverse") else PAPER)
    plan.append({"sid": sid, "t0": t0, "t1": t1, "clip": clip, "events": [[round(t0 + t, 3), k] for t, k in ev]})
    print(f"{sid}: {t0:.2f}-{t1:.2f}  {os.path.basename(clip)}", flush=True)

if not ONLY:
    json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=1)
    lst = os.path.join(OUT, "clips.txt"); open(lst, "w").write("".join(f"file '{p['clip']}'\n" for p in plan))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "video.mp4")], check=True)
    print("joined", os.path.join(OUT, "video.mp4"))
