"""WCL-FILM v4.2 (8 Dec 2026): opening + chapter 1 rebuilt on the linocut animation study (A-G adopted by Sam).
Run from toolkit/library: python3 ../episodes_src/WCL-FILM/gate2/make_ch0_1_v42.py OUT [SHOT ...] (STILLS=0.25,0.5,0.92)."""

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
    g = S.ground("night", p, press_mode="plate"); S.land(g, 0.0, 960, 540, sound=None); g.maker = "ground"; S.ground_stock = "night"; return g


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
    c = carved_obj(S, name, frame_box, size); S.land(c, t, x, y, sound=None)
    if inner is not None:
        S.pieces.remove(inner); S.pieces.append(inner); S.land(inner, t + 0.05, x, y - 20, sound="set"); touch(S, c, inner)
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


def held_report(S, tq):
    out = []
    for holder, item, (hx, hy) in getattr(S, "held", []):
        q = next((p for p in S.pieces if p.name == item), None); st = q.state(tq) if q else None
        if not st or st["a"] <= 0.5: continue
        a = q.v[0][..., 3] > 128; x0, y0 = st["x"] - q.w / 2, st["y"] - q.h / 2
        yy, xx = np.nonzero(a); dmin = float(np.min(np.hypot(xx + x0 - hx, yy + y0 - hy))) if len(xx) else 1e9
        out.append({"holder": holder, "item": item, "gap_px": round(dmin, 1)})
    return out


def harmony_record(S, sid, kw):
    """what lino-harmony-check reads (WCL_FILM_HARMONY.md): how each piece was made, framing, ground, mat, light, type"""
    kinds = {}
    for e in S.spec:
        if isinstance(e, list) and len(e) > 1 and isinstance(e[1], str) and e[0] not in ("key", "metamorph", "breath", "move", "lift"):
            kinds.setdefault(e[1], e[0])
    ps = []
    for p in S.pieces:
        if not p.keys or getattr(p, "is_mat", False): continue
        mk = getattr(p, "maker", None) or kinds.get(p.name, "piece")
        ps.append({"name": p.name, "maker": mk, "framed": hasattr(p, "frame"), "on_mat": bool(getattr(p, "on_mat", False)), "ink": list(getattr(p, "ink", None) or []) or None,
                   "x": round(p.keys[-1][1].get("x", 0)) if p.keys else None})
    mt = MAT.get(sid, (None, None))[0]
    return {"shot": sid, "kind": "mat" if kw.get("mat") else ("reverse" if kw.get("reverse") else "other"), "pieces": ps,
            "story_inks": [list(c) for c in STORY_INKS], "ground_rgb": getattr(S, "ground_rgb", None), "ground_stock": getattr(S, "ground_stock", None), "mat": "dark" if mt == DARK_MAT[0] else ("sage" if mt == SAGE_MAT[0] else "cream"),
            "overgrain": getattr(S, "overgrain", None) is not None, "ground_line": bool(getattr(S, "ground_line", False)), "chart": bool(kw.get("chart"))}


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
                    "cut_runs": [round(r * sc) for r in run], "frags": frags, "allowed_cut": "_cut" in nm or nm in getattr(S, "allow_cut", ()), "tag": nm.startswith("tag_"),
                    "is_mat": bool(getattr(p, "is_mat", False)), "on_mat": bool(getattr(p, "on_mat", False))})
    mt = [p for p in S.pieces if getattr(p, "is_mat", False)]
    return {"pieces": out, "touch": sorted(getattr(S, "touch", set())), "camera": [list(c) for c in S.cam], "hole": list(mt[0].hole) if mt else None}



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



def window_ring(d, w, h):
    d.ellipse((6, 6, w - 6, h - 6), fill=WH, outline=INK, width=8)
    d.ellipse((w * 0.22, h * 0.22, w * 0.78, h * 0.78), fill=INK)
    d.ellipse((w * 0.22 + 8, h * 0.22 + 8, w * 0.78 - 8, h * 0.78 - 8), fill=WH)


KIRT = SRC + "eye_section_kirtland_hooper1803_wellcome.jpg"     # SRC-076
# ================================================================= v4.2 (8 Dec 2026): the linocut animation study, A-G adopted
# Sam's card after styles/LINOCUT_ANIMATION_STUDY_2026-12-08.md: one cut language (evidence in key ink, plates carved,
# Dalton carved), the picture is a print on its paper (mat) or a full-bleed black frame, two scales + ground line,
# captions as one line in the paper margin, hard cuts + a black breath + print moves only at turns + metamorphosis, fewer
# longer shots (42 -> 34). Director table: claude/ONE_FILM_V4_SHOTS.md (v4.2 section).
GROUPS = [
    ("F0-AB_eye", ["F0-A_cut", "F0-B_window"]), ("F0-CD_guess", ["F0-C_guess", "F0-D_pin"]), ("F0-E_dalton", ["F0-E_dalton"]),
    ("F0-F_flower", ["F0-F_flower"]), ("F0-G_promise", ["F0-G_promise"]), ("F0-H_shelf", ["F0-H_shelf"]), ("F0-I_empty", ["F0-I_empty"]),
    ("F0-J_question", ["F0-J_question"]), ("F0-K_suspects", ["F0-K_suspects"]), ("F0-L_flower", ["F0-L_flower"]), ("F1-CARD", ["F1-CARD"]),
    ("F1-A_kendal", ["F1-A_kendal"]), ("F1-BC_window", ["F1-B_window", "F1-C_quaker"]), ("F1-D_diary", ["F1-D_diary"]),
    ("F1-EF_flower", ["F1-E_daylight", "F1-F_p30"]), ("F1-G_friends", ["F1-G_friends"]), ("F1-H_brothers", ["F1-H_brothers"]),
    ("F1-I_lonsdale", ["F1-I_lonsdale"]), ("F1-JKL_stockings", ["F1-J_stockings", "F1-K_p99", "F1-L_three"]), ("F1-M_grid", ["F1-M_grid"]),
    ("F1-N_you", ["F1-N_you"]), ("F1-O_words", ["F1-O_words"]), ("F1-P_dalton", ["F1-P_dalton"]), ("F1-Q_manchester", ["F1-Q_manchester"]),
    ("F1-R_litphil", ["F1-R_litphil"]), ("F1-ST_paper", ["F1-S_p28", "F1-T_p29"]), ("F1-U_laurel", ["F1-U_laurel"]), ("F1-V_prism", ["F1-V_prism"]),
    ("F1-WX_section", ["F1-W_section", "F1-X_p43"]), ("F1-Y_glass", ["F1-Y_glass"]), ("F1-Z_wish", ["F1-Z_wish"]), ("F1-AA_not", ["F1-AA_not"]),
    ("F1-AB_board", ["F1-AB_board"]), ("F1-AC_newton", ["F1-AC_newton"]),
]
_old = dict(SPAN)
ORDER = [g for g, _ in GROUPS]
SPAN = {g: (_old[m[0]][0], _old[m[-1]][1]) for g, m in GROUPS}
SHOTS.clear()
HOLE = (64, 44, 1856, 866); PCX, PCY = 960, 455; PW, PHH = HOLE[2] - HOLE[0], HOLE[3] - HOLE[1]     # the print's window
BASE = HOLE[3]                                                                                    # its bottom edge (a ground line for busts)


def paper_bounds(path, dark=110, pad=12):
    """the paper of a scan: trims dark scanner/binding borders (rows and columns whose mean is below `dark`)"""
    g = np.asarray(Image.open(path).convert("L"), float); cm, rm = g.mean(0), g.mean(1)
    xs, ys = np.nonzero(cm > dark)[0], np.nonzero(rm > dark)[0]
    return (int(xs[0]) + pad, int(ys[0]) + pad, int(xs[-1]) - pad, int(ys[-1]) - pad)


def ink_page(S, name, path, h, x, y, t, crop=None, sound="set", r=0.0):
    """real evidence in ONE cut language: the page / portrait printed in our key ink only (no colour block), its own shape"""
    iw, ih = Image.open(path).size
    if crop is None: crop = paper_bounds(path)                    # H-rule: a scanned page shows only its paper, never the scanner's black
    cw, ch = (crop[2] - crop[0], crop[3] - crop[1]) if crop else (iw, ih)
    size = (int(h * cw / ch), h)
    col, key = S.photo_blocks(name, path, size, fit="contain", crop=crop)
    S.pieces.remove(col)
    # v4.2c: the page is a real sheet of paper lying on the ground (opaque, a hair lighter, a soft edge), so a coloured
    # ground never shows through the type
    pw_, ph_ = size[0] + 40, size[1] + 40
    sheet = np.clip(np.asarray(Image.open(PAPER).convert("RGB").resize((pw_, ph_)), float) * 1.04, 0, 255)
    sheet[:3], sheet[-3:], sheet[:, :3], sheet[:, -3:] = sheet[:3] * 0.8, sheet[-3:] * 0.8, sheet[:, :3] * 0.8, sheet[:, -3:] * 0.8
    sh_ = Piece(name + "_sheet", [np.dstack([sheet, np.full((ph_, pw_), 255.)]).astype(np.uint8)], boil=0); sh_.subject = set()
    S.pieces.insert(S.pieces.index(key), sh_); S.spec.append(["sheet", name])
    S.land(sh_, t, x, y, r=r, sound=None); S.land(key, t, x, y, r=r, sound=sound); touch(S, sh_, key); key.sheet = sh_; key.no_shadow = True; key.maker = sh_.maker = "page"
    def m(ix, iy):
        bx, by = key.fit_map(ix, iy); return x - size[0] / 2 + bx, y - size[1] / 2 + by
    return key, m


def carved_ground(S, name, path, crop, levels="0.12,0.48"):
    """a period plate CARVED in our key ink (carve mode, no colour) as the scene, full frame under the mat"""
    g = S.ground(name, path, crop=crop, colour=False, levels=levels); S.land(g, 0.0, 960, 540, sound=None); return g


def bust(S, name, x, t, height=760, mirror=False, paler=False, sound="set"):
    """Dalton CARVED (carve mode, our cut), standing on the print's bottom edge (huge scale)"""
    d = S.dalton(name, height=height, mirror=mirror, paler=paler, mode="carve")
    y = BASE - height / 2 + 30; S.land(d, t, x, y, sound=sound)
    hx, hy = S.at_hand(d, x, y); return d, hx, hy


# ---------------------------------------------------------------- v4.2b (Sam, 8 Dec 2026: "Use paintings wherever you can and then bring in
# more colors into the frame sheet for objects just like we had earlier.")
PNT = SRC + "paint/"
WOOD = (110, 68, 38); IRIS = (112, 78, 46); SAFF = (232, 169, 42)
def painting(S, name, path, crop, w_, h_, x, y, t, sound="set", frame=True, bleed=False):
    """a real period painting in its own colours, laid on our paper (a light paper multiply keeps it in the print);
    bleed=True fills the mat's window (22 px under the mat on every side)"""
    if bleed: w_, h_, x, y, frame = PW + 44, PHH + 44, (HOLE[0] + HOLE[2]) / 2, (HOLE[1] + HOLE[3]) / 2, False
    im = Image.open(path).convert("RGB")
    if crop: im = im.crop(crop)
    sc = max(w_ / im.width, h_ / im.height); im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS)
    l, tp = (im.width - w_) // 2, (im.height - h_) // 2; im = im.crop((l, tp, l + w_, tp + h_))
    pap = np.asarray(Image.open(PAPER).convert("RGB").resize((w_, h_)), float)
    rgb = np.asarray(im, float); lum = rgb.mean(-1, keepdims=True); rgb = lum + (rgb - lum) * 0.42   # A: pictures muted; colour is kept for meaning       # one family: a touch less
    rgb = (rgb * 0.88 + np.array(PAPER_TXT, float) * 0.12) * (0.84 + 0.16 * pap / 255)                    # saturated, warmed to our paper
    a = np.full((h_, w_, 1), 255.)
    q = Piece(name, [np.concatenate([rgb, a], -1).clip(0, 255).astype(np.uint8)], boil=0); q.subject = set(); S.pieces.append(q)
    S.__dict__.setdefault("allow_cut", set()); S.allow_cut = set(S.allow_cut) | {name}   # a framed painting is meant to be square-edged
    S.spec.append(["rgba", name, path, w_, h_]); S.land(q, t, x, y, sound=sound); q.maker = "painting"
    if frame: framed(S, q, t, x, y)
    return q


def eye_g(d, w, h):
    d.ellipse((4, 4, w - 4, h - 4), fill=(255, 255, 255, 255), outline=G_(0), width=max(4, w // 26))
    r = w * 0.27; cx, cy = w / 2, h / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=G_(25), outline=G_(0), width=max(3, w // 40))
    d.ellipse((cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42), fill=G_(0))
    d.ellipse((cx - r * 0.6, cy - r * 0.62, cx - r * 0.3, cy - r * 0.32), fill=(255, 255, 255, 255))
def colour_eye(d, w, h):
    """the eyeball with a brown iris (objects in colour, v4.2b)"""
    d.ellipse((4, 4, w - 4, h - 4), fill=WH, outline=INK, width=max(4, w // 28))
    r = w * 0.27; cx, cy = w / 2, h / 2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=IRIS, outline=INK, width=max(3, w // 40))
    d.ellipse((cx - r * 0.42, cy - r * 0.42, cx + r * 0.42, cy + r * 0.42), fill=INK)
    d.ellipse((cx - r * 0.6, cy - r * 0.62, cx - r * 0.3, cy - r * 0.32), fill=WH)


# ---------------------------------------------------------------- v4.2c backgrounds (Sam, 8 Dec 2026: "Almost all the frames have similar
# kind of background ... bring more character and variety". Adopted: paper stocks per world + a wash inside the window + surfaces the
# scene belongs to (table, wallpaper, ledger lines, the bare lino block) + mat colour at night and at the turns; no more than three
# shots in a row on the same ground.)
from scipy import ndimage as _ndi
GW, GH = PW + 44, PHH + 44                                   # the window's ground, 22 px under the mat on every side
STOCK_C = {"cream": PAPER_TXT, "blue": (158, 176, 188), "buff": (226, 204, 164), "greygreen": (196, 205, 186), "umber": (92, 64, 42)}
def _grain():
    return np.asarray(Image.open(PAPER).convert("L").resize((GW, GH)), float)[..., None] / 230.0
def _noise(seed, scale=90, n=1):
    rng = np.random.default_rng(seed); out = 0
    for k in range(n):
        z = rng.random((GH // scale + 3, GW // scale + 3)); z = _ndi.zoom(z, scale, order=3)[:GH, :GW]; out = out + z / (k + 1); scale = max(8, scale // 3)
    out = (out - out.min()) / (out.max() - out.min() + 1e-9); return out
MUSEUM, OXBLOOD = (50, 76, 62), (104, 38, 32)        # retired by v4.3 (A): walls are the two quiet tints
GROUND_PALETTE = {"cream": PAPER_TXT, "buff": (222, 206, 176), "greygreen": (198, 204, 190), "dusk": (118, 118, 110)}   # A: quiet walls only     # + the cork board, the lino block, the night plate
_STOCK_LOG = []
def stock(c):
    nm = c if isinstance(c, str) else next((k for k, v in GROUND_PALETTE.items() if tuple(v) == tuple(c)), "OFF-PALETTE")
    _STOCK_LOG.append(nm)
    return np.clip(np.array(GROUND_PALETTE.get(c, STOCK_C.get(c, c)) if isinstance(c, str) else c, float) * (0.86 + 0.14 * _grain()), 0, 255)
def rolled(a, steps=5, seed=40):
    """a ROLLED BLEND, as a printer rolls two inks on one brayer: the falloff in a few printed steps with brayer streaks
    along the roll (v4.2f harmony: no smooth digital gradients)"""
    rng = np.random.default_rng(seed); H_, W_ = a.shape[:2]
    streak = _ndi.gaussian_filter(rng.random((H_ // 6 + 1, 1)), 1.5).repeat(6, 0)[:H_] * np.ones((1, W_))
    a2 = np.floor(np.clip(a[..., 0] if a.ndim == 3 else a, 0, 0.999) * steps + (streak - 0.5) * 0.9) / steps
    return np.clip(a2, 0, 1)[..., None] if a.ndim == 3 else np.clip(a2, 0, 1)
def glow(base, colour, strength=0.7, centre=(900, 400), radius=900):
    """candlelight as a rolled blend (printed steps, brayer streaks), never a smooth glow"""
    yy, xx = np.mgrid[:GH, :GW]                    # v4.2g: light always enters from the left; centre[0] = where it is strongest
    a = (strength * np.clip(1 - np.maximum(xx - max(centre[0], 0), 0) / radius, 0, 1) ** 1.4 * (0.85 + 0.15 * (1 - yy / GH)))[..., None]
    a = rolled(a, steps=5)
    return base * (1 - a) + np.array(colour, float) * a
def wash(base, colour, strength=0.45, seed=1, centre=None, radius=700):
    """a loose watercolour wash: blotchy, darker at its tide-lines; centre=(x, y) in window coords makes it a glow"""
    n = _noise(seed, 140, 3); a = strength * (0.55 + 0.45 * n)
    edge = np.abs(np.gradient(_ndi.gaussian_filter((n > 0.55).astype(float), 3))[0]) * 6; a = np.clip(a + 0.25 * edge * strength, 0, 1)
    if centre is not None:
        yy, xx = np.mgrid[:GH, :GW]; r = np.hypot(xx - centre[0], yy - centre[1]); a = a * np.clip(1 - r / radius, 0, 1) ** 1.4
    col = np.array(colour, float) / 255; a = rolled(a[..., None], steps=4, seed=seed)
    return base * (1 - a) + base * col * a
_TABLE_LOG = []
def table(base, y_top, colour=(126, 110, 92), seed=3):
    _TABLE_LOG.append(y_top)
    """a wooden table top or sill from y_top down: grain lines, an ink edge (objects stand on it)"""
    out = base.copy(); h = GH - y_top; yy, xx = np.mgrid[:h, :GW]
    g = np.sin((yy + 18 * _noise(seed, 120)[:h] ) / 5.5) * 0.5 + 0.5
    wood = np.array(colour, float) * (0.82 + 0.18 * g[..., None]) * (0.9 + 0.1 * _grain()[:h])
    out[y_top:] = wood; out[y_top:y_top + 7] = INK; return out
def wallpaper(base, colour=(150, 120, 90), step=120, seed=5):
    """a quiet Georgian wallpaper: thin stripes and a small sprig between them, printed faintly"""
    im = Image.new("L", (GW, GH), 0); d = ImageDraw.Draw(im)
    for x in range(0, GW, step):
        d.line((x, 0, x, GH), fill=255, width=3)
        for y in range(step // 2 if (x // step) % 2 else 0, GH, step):
            cx = x + step / 2; d.polygon([(cx, y - 14), (cx + 9, y), (cx, y + 14), (cx - 9, y)], fill=255)
            d.line((cx - 18, y + 22, cx + 18, y + 22), fill=255, width=2)
    m = _ndi.gaussian_filter(np.asarray(im, float) / 255, 0.8)[..., None] * 0.22
    return base * (1 - m) + np.array(colour, float) * m
def ledger(base, pitch=52, margin=170):
    out = base.copy()
    for y in range(90, GH, pitch): out[y:y + 2] = out[y:y + 2] * 0.55 + np.array((92, 128, 168), float) * 0.45
    for x in (margin, margin + 8): out[:, x:x + 2] = out[:, x:x + 2] * 0.4 + np.array((178, 52, 44), float) * 0.6
    return out
def lino(seed=7):
    _STOCK_LOG.append("lino")
    """the bare lino block: warm grey-brown, with gouge marks where earlier cuts went"""
    base = np.array((150, 140, 124), float) * (0.88 + 0.12 * _noise(seed, 60, 2)[..., None]) * (0.92 + 0.08 * _grain())
    im = Image.new("L", (GW, GH), 0); d = ImageDraw.Draw(im); rng = np.random.default_rng(seed)
    for _ in range(70):                                      # gouge strokes in small parallel runs, like real clearing cuts
        x, y = rng.uniform(0, GW), rng.uniform(0, GH); a = rng.uniform(-0.4, 0.4); L = rng.uniform(40, 90)
        for k in range(int(rng.integers(3, 7))):
            ox, oy = -math.sin(a) * 11 * k, math.cos(a) * 11 * k
            d.line((x + ox, y + oy, x + ox + L * math.cos(a), y + oy + L * math.sin(a)), fill=255, width=5)
    m = _ndi.gaussian_filter(np.asarray(im, float), 1.2)[..., None] / 255 * 0.22
    return base * (1 - m) + np.array((214, 196, 170), float) * m
def cork(seed=8):
    _STOCK_LOG.append("cork")
    """a cork pin-board: warm tan, fine dark and light flecks"""
    rng = np.random.default_rng(seed); base = np.array((178, 158, 128), float) * (0.9 + 0.1 * _noise(seed, 40, 2)[..., None])
    f = rng.random((GH, GW)); base[f > 0.985] *= 0.62; base[f < 0.012] = base[f < 0.012] * 0.6 + 90
    return base * (0.94 + 0.06 * _grain())
def printed(rgb, seed=51):
    """every ground is a printed block: brayer streaks, specks where the ink missed, a few clearing cuts in the paper colour"""
    rng = np.random.default_rng(seed); out = rgb.astype(float)
    streak = _ndi.gaussian_filter(rng.random((GH, GW // 40 + 2)), (2, 0.6))[:, :, None]; streak = _ndi.zoom(streak, (1, 40, 1), order=1)[:, :GW]
    out *= 0.95 + 0.08 * streak
    miss = _ndi.gaussian_filter(rng.random((GH, GW)), 1.2) > 0.62; out[miss] = out[miss] * 0.75 + np.array(PAPER_TXT, float) * 0.25
    im = Image.new("L", (GW, GH), 0); d = ImageDraw.Draw(im)
    for _ in range(10):
        x, y = rng.uniform(0, GW), rng.uniform(0, GH); a = rng.uniform(-0.3, 0.3); L = rng.uniform(30, 80)
        for k in range(int(rng.integers(2, 5))):
            ox, oy = -math.sin(a) * 10 * k, math.cos(a) * 10 * k
            d.line((x + ox, y + oy, x + ox + L * math.cos(a), y + oy + L * math.sin(a)), fill=255, width=4)
    m = _ndi.gaussian_filter(np.asarray(im, float), 1.0)[..., None] / 255 * 0.28
    return out * (1 - m) + np.array(PAPER_TXT, float) * m
def ground_in(S, rgb, name="bg"):
    rgb = printed(rgb, seed=abs(hash(getattr(S, "_sid", name))) % 1000)
    q = Piece(name, [np.dstack([np.clip(rgb, 0, 255), np.full((GH, GW), 255.)]).astype(np.uint8)], boil=0)
    q.subject = set(); q.is_ground = True; q.maker = "ground"; S.pieces.insert(0, q); S.spec.append(["bgv42c", name, float(rgb.mean())])
    S.ground_rgb = [float(c) for c in rgb.reshape(-1, 3).mean(0)]; S.ground_stock = _STOCK_LOG[-1] if _STOCK_LOG else None
    S.ground_line = bool(_TABLE_LOG); _TABLE_LOG.clear()
    S._key(q, 0.0, travel=False, x=(HOLE[0] + HOLE[2]) / 2, y=(HOLE[1] + HOLE[3]) / 2, s=1.0, r=0.0, a=1.0); return q
DARK_MAT, SAGE_MAT = ((40, 31, 26), PAPER_TXT), ((150, 162, 132), INK)
CANDLE_W = (156, 96, 44)                                   # the umber of candlelight
BG = {                                                      # sid -> window ground
    "F0-F_flower": lambda S: ground_in(S, table(wash(stock("cream"), (240, 222, 184), 0.35, seed=11), PHH - 120 + 22)),     # daylight, warm, so the sky-blue flower stands out
    "F0-G_promise": lambda S: ground_in(S, glow(stock("buff"), (236, 196, 150), 0.55, centre=(640, 300), radius=700)),   # oxblood wall, a pool of light on the eyes
    "F0-K_suspects": lambda S: ground_in(S, lino()),
    "F1-BC_window": lambda S: ground_in(S, table(glow(stock("greygreen"), (226, 190, 138), 0.75, centre=(330, 420), radius=1200), PHH - 130 + 22)),
    "F1-D_diary": lambda S: ground_in(S, wash(wash(stock("greygreen"), (236, 240, 244), 0.55, seed=31), (120, 140, 160), 0.25, seed=32)),   # a weather diary: a cloudy sky wash (Sam disliked the ledger lines)
    "F1-EF_flower": lambda S: ground_in(S, table(glow(stock("greygreen"), (226, 190, 138), 0.8, centre=(340, 470), radius=1200), PHH - 62 + 22)),
    "F1-WX_section": lambda S: ground_in(S, wash(stock("greygreen"), (120, 160, 190), 0.4, seed=9)),
    "F1-Y_glass": lambda S: ground_in(S, table(wash(stock("greygreen"), (150, 170, 140), 0.3, seed=12), PHH - 150 + 22)),
}
CREAM = lambda S: ground_in(S, wash(stock("cream"), (236, 220, 190), 0.25, seed=21))
BG.update({                                                  # the rest of the film (rule: no more than three in a row on one ground)
    "F0-CD_guess": lambda S: ground_in(S, cork()),
    "F0-E_dalton": lambda S: ground_in(S, glow(stock("greygreen"), (180, 190, 160), 0.45, centre=(896, 0), radius=900)),
    "F1-A_kendal": lambda S: ground_in(S, glow(stock("greygreen"), (180, 190, 160), 0.4, centre=(600, 0), radius=1000)),
    "F1-G_friends": lambda S: ground_in(S, glow(stock("buff"), (236, 196, 150), 0.35, centre=(500, 0), radius=1000)),
    "F1-R_litphil": lambda S: ground_in(S, glow(stock("greygreen"), (226, 214, 190), 0.4, centre=(200, 0), radius=1400)),   # a museum wall, lit from above
    "F0-H_shelf": lambda S: ground_in(S, wash(stock("dusk"), (60, 60, 56), 0.3, seed=13)),   # the store room in shadow
    "F0-I_empty": lambda S: ground_in(S, wash(stock("buff"), (214, 190, 150), 0.3, seed=22)),
    "F1-H_brothers": lambda S: ground_in(S, wallpaper(stock("greygreen"), colour=(120, 126, 112))),
    "F1-I_lonsdale": lambda S: ground_in(S, wash(stock("buff"), (210, 180, 130), 0.3, seed=14)),
    "F1-JKL_stockings": lambda S: ground_in(S, table(stock("buff"), PHH - 70 + 22, colour=(120, 84, 52))),
    "F1-M_grid": CREAM,
    "F1-O_words": lambda S: ground_in(S, table(wash(stock("greygreen"), (170, 196, 210), 0.3, seed=15), PHH - 150 + 22)),
    "F1-P_dalton": lambda S: ground_in(S, wallpaper(stock("buff"))),
    "F1-ST_paper": lambda S: ground_in(S, table(stock("buff"), 0)),
    "F1-U_laurel": lambda S: ground_in(S, table(wash(stock("greygreen"), (200, 210, 214), 0.3, seed=16), PHH - 150 + 22)),
    "F1-Z_wish": lambda S: ground_in(S, wash(stock("dusk"), (60, 40, 26), 0.35, seed=17)),
    "F1-AC_newton": lambda S: ground_in(S, wallpaper(stock("greygreen"), colour=(110, 124, 100))),
})
MAT = {"F1-BC_window": DARK_MAT, "F1-EF_flower": DARK_MAT, "F1-A_kendal": SAGE_MAT}


# ---------------------------------------------------------------- v4.2d foreground (Sam, 8 Dec 2026: "You can do 1 to 7": scale
# variety, contact shadows, close and tilted pages, engravings for the drawn icons, the geranium in new poses, Dalton doing
# things, one small prop per shot)
NEWTON_PRISM = ENG + "wellcome_V0004278_newton_optical_experiments.jpg"   # "Newton with the Prism", 1809 (Wellcome V0004278)
HOWARD = SRC + "howard1803_distant_shower.jpg"
def stalk(d, w, h):
    """the geranium's stalk and two round leaves, cut in leaf-green with our key-ink edge (the plate's own stalk is too short)"""
    G = tuple(LEAF); cx = w / 2
    d.line([(cx, 0), (cx - w * 0.04, h * 0.45), (cx + w * 0.02, h)], fill=INK, width=14); d.line([(cx, 0), (cx - w * 0.04, h * 0.45), (cx + w * 0.02, h)], fill=G, width=8)
    for sx, sy in ((-1, 0.42), (1, 0.62)):
        x0 = cx + sx * w * 0.05; bx = cx + sx * w * 0.42
        d.ellipse((min(x0, bx) - 4, h * sy - w * 0.16, max(x0, bx) + 4, h * sy + w * 0.16), fill=G, outline=INK, width=5)
        d.line((x0, h * sy, bx, h * sy), fill=INK, width=3)
def ger_sprig(S, height=520, name="sprig_key"):
    """the flower head on a stalk with leaves (5): head from the plate + our stalk; returns (head_key, stalk)"""
    head = S.figure(name, PEL, PEL_CROP, int(height * 0.48), mode="ink", colour=False)
    st = carved_obj(S, name + "_stalk", stalk_g, (int(height * 0.5), int(height * 0.6))); return head, st
def inkwell(d, w, h):
    d.ellipse((w * 0.08, h * 0.78, w * 0.92, h * 0.98), fill=(60, 52, 46), outline=INK, width=4)
    d.rounded_rectangle((w * 0.16, h * 0.28, w * 0.84, h * 0.9), 18, fill=(52, 70, 84), outline=INK, width=5)
    d.rectangle((w * 0.34, h * 0.12, w * 0.66, h * 0.3), fill=(52, 70, 84), outline=INK, width=5)
    d.ellipse((w * 0.36, h * 0.08, w * 0.64, h * 0.18), fill=INK)
    d.line((w * 0.26, h * 0.4, w * 0.3, h * 0.78), fill=(230, 236, 240), width=5)
def notebook(d, w, h):
    d.rectangle((6, 6, w - 6, h - 6), fill=(112, 66, 40), outline=INK, width=6)
    d.rectangle((w * 0.12, 6, w * 0.2, h - 6), fill=(84, 48, 30))
    d.rectangle((w - 22, 14, w - 10, h - 14), fill=(236, 226, 204))
def clay_pot(d, w, h):
    d.polygon([(w * 0.1, h * 0.22), (w * 0.9, h * 0.22), (w * 0.78, h - 4), (w * 0.22, h - 4)], fill=(190, 98, 58), outline=INK)
    d.line([(w * 0.1, h * 0.22), (w * 0.9, h * 0.22), (w * 0.78, h - 4), (w * 0.22, h - 4), (w * 0.1, h * 0.22)], fill=INK, width=6)
    d.rectangle((w * 0.04, 4, w * 0.96, h * 0.24), fill=(204, 112, 70), outline=INK, width=6)
def tag(d, w, h, text="J. DALTON"):
    d.line((0, 0, w * 0.28, h * 0.42), fill=INK, width=3)
    d.polygon([(w * 0.2, h * 0.3), (w - 4, h * 0.3), (w - 4, h - 4), (w * 0.2, h - 4), (w * 0.08, h * 0.65)], fill=(236, 222, 190), outline=INK)
    d.ellipse((w * 0.2, h * 0.58, w * 0.28, h * 0.72), fill=INK)
    from PIL import ImageFont as _F
    f = _F.truetype(os.path.join(LIB, "public/fonts/jetbrains-mono-latin-500-normal.woff2"), int(h * 0.22))
    d.text((w * 0.34, h * 0.48), text, font=f, fill=INK)
def silhouette(d, w, h, col=INK):
    """a period profile silhouette in a small oval (the 1790s shade portrait), for the 8-in-100 grid"""
    d.ellipse((2, 2, w - 2, h - 2), fill=(238, 230, 210), outline=col, width=3)
    cx, cy = w * 0.52, h * 0.38; r = w * 0.2
    d.ellipse((cx - r, cy - r, cx + r, cy + r), fill=col)
    d.polygon([(cx - r * 1.05, cy + r * 0.2), (cx - r * 1.45, cy + r * 0.55), (cx - r * 0.9, cy + r * 0.7)], fill=col)
    d.polygon([(w * 0.2, h * 0.92), (w * 0.3, h * 0.62), (w * 0.72, h * 0.62), (w * 0.84, h * 0.92)], fill=col)
def coloured_sky(S, name, w_, h_):
    """Luke Howard's sky (1803 engraving) printed in sky inks: blue in the darks, cream in the lights"""
    im = Image.open(HOWARD).convert("L").crop((0, 80, 1920, 560)); sc = max(w_ / im.width, h_ / im.height)
    im = im.resize((round(im.width * sc), round(im.height * sc)), Image.LANCZOS).crop((0, 0, w_, h_))
    l = (np.asarray(im, float)[..., None] / 255) ** 2.2; rgb = np.array((70, 128, 190), float) * (1 - l) + np.array((246, 242, 230), float) * l
    q = Piece(name, [np.dstack([rgb, np.full((h_, w_), 255.)]).astype(np.uint8)], boil=0); q.subject = set(); S.pieces.append(q)
    S.spec.append(["rgba", name, HOWARD, w_, h_]); S.allow_cut = set(getattr(S, "allow_cut", set())) | {name}; q.maker = "painting"; return q
NO_SHADOW = ("hl", "ring", "rg", "rgm", "blade", "dark", "band", "eight", "tint", "pane", "flame", "inner", "rule", "tag_")
def add_shadows(S):
    kinds = {e[1]: e[0] for e in S.spec if isinstance(e, list) and len(e) > 1 and isinstance(e[1], str)}
    for q in S.pieces:
        if getattr(q, "is_ground", False) or getattr(q, "is_mat", False) or getattr(q, "on_mat", False): continue
        if kinds.get(q.name) in ("caption", "words") or q.blend == "multiply" or getattr(q, "no_shadow", False): continue
        if any(q.name.startswith(k) for k in NO_SHADOW) or q.w >= PW - 100 or q.h >= PHH - 20: continue
        q.shadow = 0.34


# ---------------------------------------------------------------- v4.2e character pass (Sam, 8 Dec 2026: "The first seven frames
# feels a bit dull ... bring in a lot more character": the opening rebuilt as scenes; a Rowlandson caricature; big wood type)
from lino_motion import FONTS
ROWL = PNT + "met788984_rowlandson_world_in_miniature_pl10_1816.jpg"   # Rowlandson, World in Miniature pl. 10, 1816 (Met 788984, CC0)
def raw_piece(S, name, rgba, ground=False):
    """a piece built straight from an RGBA array (no press, so its exact colours survive)"""
    q = Piece(name, [np.clip(rgba, 0, 255).astype(np.uint8)], boil=0); q.subject = set(); S.pieces.append(q); S.spec.append(["raw", name]); q.maker = "raw"
    if ground: q.is_ground = True
    return q
def draw_rgba(size, fn):
    im = Image.new("RGBA", size, (0, 0, 0, 0)); fn(ImageDraw.Draw(im), *size); return np.asarray(im, float)
def font(kind, size):
    from PIL import ImageFont as _F
    return _F.truetype(FONTS[kind], size)
def halves(S, p, name):
    """the same printed block cut down the middle: (left, right) pieces"""
    out = []
    for side in (0, 1):
        vs = [v[:, : v.shape[1] // 2] if side == 0 else v[:, v.shape[1] // 2:] for v in p.v]
        q = Piece(f"{name}_{'L' if side == 0 else 'R'}", [x.copy() for x in vs], blend=p.blend, boil=p.boil)
        q.subject = set(p.subject); q.ink = getattr(p, "ink", None); S.pieces.append(q); S.spec.append(["reink", q.name, p.name, 0, 0]); out.append(q)
    S.pieces.remove(p); return out
def glow_piece(S, name, centre, radius, colour, strength, size=(1920, 1080)):
    W_, H_ = size; yy, xx = np.mgrid[:H_, :W_]
    a = rolled(strength * np.clip(1 - np.maximum(xx - centre[0], 0) / radius, 0, 1) ** 1.6 * (0.8 + 0.2 * (yy / H_)), steps=5) * 255
    q = raw_piece(S, name, np.dstack([np.broadcast_to(np.array(colour, float), (H_, W_, 3)), a]), ground=True); q.no_shadow = True; q.maker = "ground"; return q
def scalpel(d, w, h):
    d.polygon([(0, h * 0.5), (w * 0.38, h * 0.12), (w * 0.42, h * 0.5), (w * 0.38, h * 0.88)], fill=(200, 204, 206), outline=INK)
    d.line([(0, h * 0.5), (w * 0.38, h * 0.12)], fill=(240, 240, 240), width=3)
    d.rounded_rectangle((w * 0.42, h * 0.3, w - 2, h * 0.7), 8, fill=(110, 68, 38), outline=INK, width=4)
def guess_card(d, w, h):
    d.rectangle((0, 0, w - 1, h - 1), fill=(246, 240, 226), outline=(0, 0, 0), width=6)
    for k in range(3):
        y = 140 + k * 74; d.rectangle((44, y, 84, y + 40), outline=(0, 0, 0), width=5)
def guess_text(d, w, h):
    d.text((40, 30), "YOUR GUESS", font=font("headline", 54), fill=INK + (255,)); d.line((40, 104, w - 40, 104), fill=INK + (255,), width=3)
    for k, t in enumerate(("still scarlet", "a dull brown", "grey")): d.text((108, 134 + k * 74), t, font=font("headline", 40), fill=INK + (255,))
def note(d, w, h, seed=0):
    rng = np.random.default_rng(seed)
    d.rectangle((0, 0, w - 1, h - 1), fill=(232, 220, 192), outline=(150, 130, 100), width=2)
    for y in range(26, h - 14, 24): d.line((18, y, 18 + rng.integers(int(w * 0.4), w - 30), y), fill=(70, 60, 50), width=3)
def gilt_frame(inner_w, inner_h, border=38):
    W_, H_ = inner_w + 2 * border, inner_h + 2 * border; a = np.zeros((H_, W_, 4), float)
    yy, xx = np.mgrid[:H_, :W_]; dist = np.minimum(np.minimum(xx, W_ - 1 - xx), np.minimum(yy, H_ - 1 - yy)).astype(float)
    m = dist < border; band = np.cos(dist / border * np.pi * 3) * 0.5 + 0.5
    col = np.array((196, 150, 62), float) * (0.62 + 0.45 * band[..., None])
    a[..., :3] = col; a[..., 3] = m * 255
    for d0 in (0, border - 4): a[(dist >= d0) & (dist < d0 + 4)] = (60, 40, 20, 255)
    return a
def profile(d, w, h, facing=1, hat="tricorn"):
    """a period shade: a real head-and-shoulders profile in key ink (brow, nose, lips, chin), facing right; hats vary"""
    P = [(0.18, 0.30), (0.22, 0.14), (0.36, 0.05), (0.52, 0.04), (0.64, 0.10), (0.68, 0.18), (0.69, 0.24), (0.67, 0.27), (0.77, 0.37),
         (0.68, 0.39), (0.71, 0.43), (0.67, 0.45), (0.70, 0.48), (0.65, 0.52), (0.67, 0.57), (0.58, 0.61), (0.56, 0.67), (0.72, 0.73),
         (0.95, 1.0), (0.03, 1.0), (0.12, 0.76), (0.30, 0.67), (0.28, 0.56), (0.20, 0.46)]
    Y = lambda y: (0.17 + 0.83 * y) * h
    if hat == "bonnet":
        d.ellipse((0.06 * w, Y(-0.06), 0.70 * w, Y(0.42)), fill=INK); d.line((0.08 * w, Y(0.36), 0.62 * w, Y(0.30)), fill=INK, width=6)
    d.polygon([(x * w, Y(y)) for x, y in P], fill=INK)
    if hat == "tricorn":
        d.polygon([(0.08 * w, Y(0.20)), (0.84 * w, Y(0.15)), (0.62 * w, Y(-0.02)), (0.28 * w, Y(-0.04))], fill=INK)
    elif hat == "tophat":
        d.rectangle((0.28 * w, Y(-0.20), 0.66 * w, Y(0.12)), fill=INK); d.rectangle((0.18 * w, Y(0.10), 0.78 * w, Y(0.15)), fill=INK)
    elif hat == "queue":
        d.line((0.20 * w, Y(0.40), 0.10 * w, Y(0.62)), fill=INK, width=max(6, int(w * 0.04)))


def swatch_card(d, w, h):
    d.rectangle((0, 0, w - 1, h - 1), fill=(246, 240, 226), outline=(0, 0, 0), width=6)
def swatch_text(d, w, h):
    d.text((30, 22), "No. 1", font=font("mono", 26), fill=INK + (255,))
    f = font("headline", 40); x0, y0, x1, y1 = d.textbbox((0, 0), "UNPRECEDENTED", font=f)
    d.text(((w - (x1 - x0)) / 2, h - 82), "UNPRECEDENTED", font=f, fill=INK + (255,))
def big_type(S, name, text, t, x, y, size=72, lift=None):
    q = S.words(name, text, size=size); S.land(q, t, x, y, sound="thump")
    if lift is not None: S._key(q, lift, travel=False, a=0.0)
    return q


# ---------------------------------------------------------------- v4.2f harmony (Sam, 8 Dec 2026: "any object which you draw should be
# in linocut style ... the style of overall video should not change too much from frame to frame"; adopted all eight: one cut language,
# carved grounds, fixed palette, paintings always framed objects, one paper over everything, one light, two type voices, ground lines)
import hashlib as _hl
def _finish(S, q, text):
    """drawn objects are designed shapes (straight edges allowed); words on them print clean, never carved"""
    q.maker = "carved"; S.allow_cut = set(getattr(S, "allow_cut", set())) | {q.name}
    if text:
        im = Image.new("RGBA", (q.w, q.h), (0, 0, 0, 0)); text(ImageDraw.Draw(im), q.w, q.h); t_ = np.asarray(im, float)
        al = t_[..., 3:] / 255
        q.v = [v.copy() for v in q.v]
        for v in q.v:
            v[..., :3] = (v[..., :3] * (1 - al) + t_[..., :3] * al).astype(np.uint8); v[..., 3] = np.maximum(v[..., 3], (al[..., 0] * 255).astype(np.uint8))
def fine_print(S, name, fn, size, ink=None):
    """H1 small-shape clause: a solid key shape under ~120 px (a grid of shades, a small glyph) prints through the press
    in its fine mode (ink edge and grain, no gouges), or the cuts eat the shape"""
    q = S.piece(name, fn, size, calm=True, boil=0)
    if ink is not None:
        q.v = [v.copy() for v in q.v]
        for v in q.v:
            m = v[..., :3].astype(float).mean(-1) < 90; v[m, :3] = ink
    _finish(S, q, None); return q
def carved_obj(S, name, fn, size, ink=None, cut=0.42, levels="0.12,0.48", keep_key=True, text=None):
    """THE ONE CUT LANGUAGE for anything we draw: fn(d, w, h) paints the object in greys (0 = solid ink, mid greys = gouged,
    light = cleared to paper) with light from the left; the press carves it like the figures; ink= prints the block in an
    object ink instead of the key (a colour block keeps its cuts, paler)"""
    w_, h_ = size; im = Image.new("RGBA", size, (255, 255, 255, 0)); fn(ImageDraw.Draw(im), w_, h_)
    a = np.asarray(im); rgb = Image.new("RGB", size, (255, 255, 255)); rgb.paste(im, (0, 0), im)
    hsh = _hl.sha1(a.tobytes()).hexdigest()[:12]; d0 = os.path.join(OUT, "objsrc"); os.makedirs(d0, exist_ok=True)
    sp, mp = os.path.join(d0, f"{name}_{hsh}.png"), os.path.join(d0, f"{name}_{hsh}_mask.png")
    if not os.path.exists(sp): rgb.save(sp); Image.fromarray(a[..., 3]).save(mp)
    fig = S.figure(name + "_key" if ink else name, sp, (0, 0, w_, h_), h_, mode="carve", colour=False, mask_path=mp, levels=levels)
    if not ink: _finish(S, fig, text); return fig
    q = S.reink(fig, ink, name, subject=set(), cut=cut); S.pieces.remove(fig)
    if keep_key:                                   # the drawing's own key lines (pure 0) print in key ink over the colour block
        line = np.asarray(Image.fromarray(((a[..., :3].mean(-1) < 8) & (a[..., 3] > 128)).astype(np.uint8) * 255).resize((q.w, q.h)), float) > 127
        for qv in q.v: qv[line, :3] = INK
    _finish(S, q, text); return q


G_ = lambda v: (v, v, v, 255)
TERRA = (190, 98, 58)
def pot_g(d, w, h):
    d.polygon([(w * 0.1, h * 0.22), (w * 0.9, h * 0.22), (w * 0.78, h - 4), (w * 0.22, h - 4)], fill=G_(25), outline=G_(0))
    d.polygon([(w * 0.18, h * 0.3), (w * 0.34, h * 0.3), (w * 0.36, h * 0.9), (w * 0.28, h * 0.9)], fill=G_(110))
    d.line([(w * 0.1, h * 0.22), (w * 0.22, h - 4), (w * 0.78, h - 4), (w * 0.9, h * 0.22)], fill=G_(0), width=7)
    d.rectangle((w * 0.04, 4, w * 0.96, h * 0.24), fill=G_(45), outline=G_(0), width=7)
def notebook_g(d, w, h):
    d.rectangle((6, 6, w - 6, h - 6), fill=G_(25), outline=G_(0), width=7); d.rectangle((w * 0.12, 6, w * 0.22, h - 6), fill=G_(0))
    d.rectangle((w - 24, 14, w - 10, h - 14), fill=G_(240), outline=G_(0), width=2)
def frame_g(d, w, h, b=34):
    d.rectangle((0, 0, w - 1, h - 1), fill=G_(0)); d.rectangle((5, 5, w - 6, h - 6), fill=G_(22))
    d.rectangle((b * 0.5, b * 0.5, w - b * 0.5, h - b * 0.5), fill=G_(70)); d.rectangle((b * 0.62, b * 0.62, w - b * 0.62, h - b * 0.62), fill=G_(22))
    d.rectangle((b - 5, b - 5, w - b + 5, h - b + 5), fill=G_(0)); d.rectangle((b, b, w - b, h - b), fill=(255, 255, 255, 0))
def plate_g(d, w, h):
    d.rectangle((0, 0, w - 1, h - 1), fill=(244, 236, 216, 255), outline=G_(0), width=5)
def block_g(d, w, h):
    d.rectangle((0, 0, w - 1, h - 1), fill=G_(18))
def shelf_g(d, w, h):
    d.rectangle((0, 0, w - 1, h - 1), fill=G_(25), outline=G_(0), width=4)
    for y in range(6, h - 4, 7): d.line((8, y, w - 8, y + 2), fill=G_(90), width=2)
def stalk_g(d, w, h):
    cx = w / 2
    d.line([(cx, 0), (cx - w * 0.04, h * 0.45), (cx + w * 0.02, h)], fill=G_(0), width=14); d.line([(cx, 0), (cx - w * 0.04, h * 0.45), (cx + w * 0.02, h)], fill=G_(40), width=8)
    for sx, sy in ((-1, 0.42), (1, 0.62)):
        x0 = cx + sx * w * 0.05; bx = cx + sx * w * 0.42
        d.ellipse((min(x0, bx) - 4, h * sy - w * 0.16, max(x0, bx) + 4, h * sy + w * 0.16), fill=G_(45), outline=G_(0), width=6)
        d.line((x0, h * sy, bx, h * sy), fill=G_(0), width=3)
def sun_g(d, ww, hh):
    for a in [i * math.pi / 6 for i in range(12)]:
        d.line((ww / 2, hh / 2, ww / 2 + ww * 0.48 * math.cos(a), hh / 2 + hh * 0.48 * math.sin(a)), fill=G_(30), width=10)
    d.ellipse((ww * 0.3, hh * 0.3, ww * 0.7, hh * 0.7), fill=G_(40), outline=G_(0), width=6)
def beam_g(d, w_, h_):
    d.polygon([(w_ * 0.4, 0), (w_ * 0.6, 0), (w_, h_), (0, h_)], fill=G_(60))
def shade_g(hat):
    return lambda d, w, h: profile(d, w, h, 1, hat)
def framed(S, q, t, x, y, b=34, name=None):
    b = max(b, 22)
    """every painting is an object: a carved gilt frame printed in saffron with key-ink cuts"""
    fr = carved_obj(S, name or q.name + "_frame", lambda d, w, h: frame_g(d, w, h, b), (q.w + 2 * b - 12, q.h + 2 * b - 12))
    S.land(fr, t, x, y, sound=None); touch(S, fr, q); q.frame = fr
    S.allow_cut = set(getattr(S, "allow_cut", set())) | {fr.name}; return fr


# ---------------------------------------------------------------- v4.3 (Sam, 8 Dec 2026, "Go ahead" on A-D): colour means meaning;
# objects cut from period engravings; a proper Dalton in several poses; four shot types (scene, specimen, document, chart)
STORY_INKS = {tuple(c) for c in (PINK, SKY, RED, SC, CHERRY, M_INK, SAFF, SF, LEAF, BLUE, DRAB, SUBJECT_C[2])}   # the only saturated inks
DALTON_STAND = ENG + "dalton_moll1834_standing_twohands.png"     # Dalton, 1834 (Wellcome V0006734): Moll painted out, his handshake hand restored from his own other hand
DALTON_SEAT = ENG + "wellcome_V0006489_dalton_worthington_after_allen_1814.jpg"; DALTON_SEAT_CROP = (330, 360, 1460, 1420)        # head to waist: he sits behind the table
CANDLESTICK = ENG + "wellcome_V0039265_items_of_learning.jpg"; CANDLESTICK_CROP = (400, 140, 780, 430)
POT_WOODCUT = ENG + "wellcome_V0044265_ranunculus_pot_woodcut.jpg"; POT_CROP = (430, 1245, 1200, 1880)
QUILL_HAND = ENG + "wellcome_V0015823_moneylenders_ledger.jpg"; QUILL_CROP = (430, 1270, 960, 1870)
LEV_ENGR = "0.12,0.48"
def engraved(S, name, path, crop, height, mirror=False):
    """B: an object cut from a period engraving, carved like the figures (rule: no drawn object where a plate exists)"""
    q = S.figure(name, path, crop, height, mode="ink", colour=False, mirror=mirror, levels=LEV_ENGR); q.maker = "figure"; return q
def dalton_pose(S, name, pose, height, mirror=False):
    """C: Dalton from his own period images, carved: 'stand' (1834, reaching out), 'seat' (1814, thinking at his desk)"""
    if pose == "stand":
        im = Image.open(DALTON_STAND); q = S.figure(name, DALTON_STAND, (0, 0, im.width, im.height), height, mode="ink", colour=False, mirror=mirror, mask_path=DALTON_STAND.replace(".png", "_mask.png"))   # one hand-checked mask: both hands, every size
    else:
        q = S.figure(name, DALTON_SEAT, DALTON_SEAT_CROP, height, mode="ink", colour=False, mirror=mirror)
    q.maker = "figure"; return q
def hand_tip(fig, x, y, band=(0.45, 0.62), mirror=False):
    """the screen point of a figure's lower reaching hand: the outermost cut-out pixel in that height band (measured, never
    guessed, so a held object always meets the fingers)"""
    a = fig.v[0][..., 3] > 128; h, w_ = a.shape; r0, r1 = int(h * band[0]), int(h * band[1])
    cols = np.where(a[r0:r1].any(0))[0]; cx = cols[-1] if mirror else cols[0]
    rows = np.where(a[r0:r1, cx])[0]; cy = r0 + rows.mean()
    return x - w_ / 2 + cx, y - h / 2 + cy
def candle_in_stick(S, name, height=330):
    """the engraved candlestick with our carved candle and its flame (the flame is the light's colour)"""
    st = engraved(S, name + "_stick", CANDLESTICK, CANDLESTICK_CROP, height)
    cd = carved_obj(S, name, lambda d, w, h: (d.rectangle((w * 0.22, 0, w * 0.78, h - 1), fill=(255, 255, 255, 255), outline=(0, 0, 0, 255), width=4),
                                             d.line((w * 0.5, 0, w * 0.5, 10), fill=(0, 0, 0, 255), width=3)), (64, int(height * 0.42)))
    fl = S.piece(name + "_flame", flame, (40, 64)); return st, cd, fl
def place_candle(S, st, cd, fl, t, x, base_y, sound=None):
    S.land(st, t, x, base_y - st.h / 2, sound=sound)
    top = base_y - st.h + st.h * 0.12
    S.land(cd, t, x - st.w * 0.11, top - cd.h / 2 + 8, sound=None)
    S.land(fl, t, x - st.w * 0.11, top - cd.h - 22, sound=None)
    touch(S, st, cd); touch(S, cd, fl); touch(S, st, fl); cd.maker = "carved"


# ---------------------------------------------------------------- v4.3b props (Sam, 8 Dec 2026: "the plant pot and candle stand just
# doesn't look right"): a real 18th-century candlestick (Met, photo printed through the press), the woodcut's own pot recut in its
# woodcut manner, a real geranium plant (Pelargonium 'The Baron', Wellcome V0044747) with only its flowers in the story pink
CANDLESTICK_PHOTO = ENG + "met_candlestick_brass_1700s_126269.jpg"; CANDLESTICK_PHOTO_CROP = (30, 40, 450, 600)
BARON = ENG + "wellcome_V0044747_pelargonium_the_baron.jpg"; BARON_CROP = (0, 0, 1600, 1950)
def woodcut_pot(d, w, h):
    """the 1790s woodcut pot (Wellcome V0044265) recut: tapered pot, rim, horizontal cuts on the shadow side, a plinth"""
    K = (0, 0, 0, 255); top, bot, ph = h * 0.06, h * 0.80, h * 0.14
    L0, R0, L1, R1 = w * 0.10, w * 0.90, w * 0.24, w * 0.76
    d.polygon([(L0, top), (R0, top), (R1, bot), (L1, bot)], fill=PAPER_TXT + (255,))
    for k in range(0, 40):
        y = top + (bot - top) * k / 40; f = (y - top) / (bot - top)
        xl, xr = L0 + (L1 - L0) * f, R0 + (R1 - R0) * f; mid = xl + (xr - xl) * 0.50
        d.line((mid, y, xr, y), fill=K, width=max(2, int(h * 0.012)))
    d.line([(L0, top), (L1, bot)], fill=K, width=int(h * 0.025)); d.line([(R0, top), (R1, bot)], fill=K, width=int(h * 0.025))
    d.line((L0 - 4, top, R0 + 4, top), fill=K, width=int(h * 0.035))
    d.polygon([(w * 0.04, bot), (w * 0.96, bot), (w * 0.92, bot + ph), (w * 0.08, bot + ph)], fill=PAPER_TXT + (255,), outline=K)
    for k in range(5):
        y = bot + ph * (k + 0.5) / 5; d.line((w * 0.06, y, w * 0.94, y), fill=K, width=max(2, int(h * 0.012)))
def woodcut_candle(d, w, h):
    """a tallow candle cut the same way: outline, cuts down the shadow side, one drip, the wick"""
    K = (0, 0, 0, 255)
    d.rectangle((w * 0.12, h * 0.08, w * 0.88, h - 2), fill=PAPER_TXT + (255,), outline=K, width=max(3, int(w * 0.07)))
    for k in range(4):
        x = w * (0.64 + 0.06 * k); d.line((x, h * 0.12, x, h - 4), fill=K, width=max(2, int(w * 0.03)))
    d.ellipse((w * 0.1, h * 0.04, w * 0.9, h * 0.13), fill=PAPER_TXT + (255,), outline=K, width=3)
    d.line((w / 2, 0, w / 2, h * 0.08), fill=K, width=max(2, int(w * 0.06)))
def plate(S, name, size, text):
    """the one label: a paper plate with a key-ink rule, its words printed clean"""
    q = fine_print(S, name, plate_g, size); _finish(S, q, lambda d, w_, h_: d.text((22, 8), text, font=font("mono", 26 if size[1] >= 46 else 24), fill=INK + (255,))); return q
def real_candle(S, t, x, base_y, height=300, name="candle"):
    """THE candlestick of the film (one design everywhere, Sam 8 Dec 2026: a rough sketch suffices): the sketched stick and candle, the flame"""
    cd = sketch(S, name, (int(height * 0.43), height), sketch_candle, seed=4); S.land(cd, t, x, base_y - cd.h / 2, sound=None)
    fl = S.piece(name + "_flame", flame, (int(height * 0.12), int(height * 0.19))); S.land(fl, t, x, base_y - cd.h + cd.h * 0.02 - fl.h * 0.4, sound=None)
    touch(S, cd, fl); return cd, cd, fl
def geranium_plant(S, name, height):
    """the real plant: leaves and stems in key ink (ink mode), the flower head printed in the story pink"""
    q = S.figure(name, BARON, BARON_CROP, height, mode="ink", colour=False, mask_path=BARON.replace(".jpg", "_mask.png")); q.maker = "figure"
    src = np.asarray(Image.open(BARON).convert("RGB").crop(BARON_CROP).resize((q.w, q.h)), float)
    red = (src[..., 0] > 110) & (src[..., 1] < 110) & (src[..., 0] - src[..., 2] > 30)
    red = _ndi.binary_fill_holes(_ndi.binary_closing(red, structure=np.ones((9, 9))))
    lo = src.mean(-1, keepdims=True) / 255; lo = (lo - lo[red].min()) / max(1e-3, np.ptp(lo[red]))          # the plate's own shading
    tint = np.clip(np.array(PINK, float) * (0.78 + 0.32 * lo), 0, 255)
    q.v = [v.copy() for v in q.v]
    for v in q.v:
        v[red, :3] = tint[red].astype(np.uint8)
    q.subject = {"geranium"}; q.ink = None; return q          # its flowers ARE the story pink (colour as event)


# ---------------------------------------------------------------- v4.3d SKETCHED PROPS (Sam, 8 Dec 2026: "For the circled items, a rough
# sketch would suffice"): props are a quick cut outline in key ink on paper, a few cuts for shade, colour only on the story part
def _wob(pts, rng, amp=2.2, n=6):
    """a hand-cut line: each segment subdivided and nudged, so no edge is ruler-straight"""
    out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        for k in range(n):
            u = k / n; out.append((x0 + (x1 - x0) * u + rng.normal(0, amp), y0 + (y1 - y0) * u + rng.normal(0, amp)))
    out.append(pts[-1]); return out
def sketch(S, name, size, fn, seed=3, subject=None):
    """build a sketched prop: fn(d, w, h, rng) draws in INK / PAPER_TXT / story inks; the cut gets a little ink grain"""
    rng = np.random.default_rng(seed); w_, h_ = size
    im = Image.new("RGBA", size, (0, 0, 0, 0)); fn(ImageDraw.Draw(im), w_, h_, rng, im); a = np.asarray(im, float)
    g = np.asarray(Image.open(PAPER).convert("L").resize(size), float)[..., None] / 230
    inkish = (a[..., :3].mean(-1, keepdims=True) < 90)
    a[..., :3] = np.where(inkish, a[..., :3] + 22 * (1 - g), a[..., :3] * (0.9 + 0.1 * g))       # ink sits a touch uneven, paper keeps its grain
    q = Piece(name, [np.clip(a, 0, 255).astype(np.uint8)], boil=0); q.subject = set(subject or ()); q.maker = "sketch"
    S.pieces.append(q); S.spec.append(["sketch", name, seed]); S.allow_cut = set(getattr(S, "allow_cut", set())) | {name}; return q
K_ = INK + (255,); P_ = PAPER_TXT + (255,)
def hatch(im, shape_pts, angle=0.0, spacing=7, width=2, frac=(0.0, 1.0), colour=INK, rng=None, ellipse=False):
    """engraver's shading: parallel cuts inside a shape, only across part of it (frac = left..right share, the shade side)"""
    w_, h_ = im.size; m = Image.new("L", im.size, 0); dm = ImageDraw.Draw(m)
    (dm.ellipse if ellipse else dm.polygon)(shape_pts, fill=255)
    m = np.asarray(m) > 0
    ys, xs = np.nonzero(m)
    if not len(xs): return
    x0, x1 = xs.min(), xs.max(); lo, hi = x0 + (x1 - x0) * frac[0], x0 + (x1 - x0) * frac[1]
    yy, xx = np.mgrid[:h_, :w_]; u = (yy * np.cos(angle) - xx * np.sin(angle)) / spacing
    if rng is not None: u = u + np.interp(xx, np.linspace(0, w_, 9), rng.normal(0, 0.15, 9))
    lines = (u - np.floor(u)) < (width / spacing)
    sel = m & lines & (xx >= lo) & (xx <= hi)
    a = np.array(im); a[sel] = list(colour) + [255]; im.paste(Image.fromarray(a))
def sketch_candle(d, w, h, rng, im=None):
    """candlestick and candle as a quick engraver's sketch: dished foot, turned stem, socket, the candle; cuts on the shade side"""
    cx = w / 2; foot = h - 6
    parts = [[(cx - w * 0.44, foot), (cx - w * 0.30, foot - h * 0.07), (cx + w * 0.30, foot - h * 0.07), (cx + w * 0.44, foot)],
             [(cx - w * 0.09, h * 0.86), (cx - w * 0.07, h * 0.50), (cx + w * 0.07, h * 0.50), (cx + w * 0.09, h * 0.86)],
             [(cx - w * 0.17, h * 0.53), (cx - w * 0.15, h * 0.47), (cx + w * 0.15, h * 0.47), (cx + w * 0.17, h * 0.53)],
             [(cx - w * 0.07, h * 0.47), (cx - w * 0.08, h * 0.40), (cx + w * 0.08, h * 0.40), (cx + w * 0.07, h * 0.47)],
             [(cx - w * 0.19, h * 0.40), (cx - w * 0.15, h * 0.36), (cx + w * 0.15, h * 0.36), (cx + w * 0.19, h * 0.40)],
             [(cx - w * 0.26, h * 0.90), (cx - w * 0.18, h * 0.86), (cx + w * 0.18, h * 0.86), (cx + w * 0.26, h * 0.90)]]
    for pts in parts:
        pw = _wob(pts + [pts[0]], rng, 1.2, 3); d.polygon(pw, fill=P_); hatch(im, pw, 0.0, 6, 2, (0.55, 1.0), rng=rng); d.line(pw, fill=K_, width=4)
    cand = [(cx - w * 0.10, h * 0.36), (cx - w * 0.10, h * 0.07), (cx + w * 0.10, h * 0.07), (cx + w * 0.10, h * 0.36)]
    pw = _wob(cand + [cand[0]], rng, 1.0, 3); d.polygon(pw, fill=P_); hatch(im, pw, np.pi / 2, 6, 2, (0.6, 1.0), rng=rng); d.line(pw, fill=K_, width=4)
    d.line((cx, h * 0.02, cx, h * 0.07), fill=K_, width=3)
    d.line(_wob([(cx - w * 0.44, foot), (cx + w * 0.44, foot)], rng), fill=K_, width=5)
def sketch_geranium(d, w, h, rng, im=None):
    """the potted geranium as an engraver's sketch: woodcut pot, stems, round zonal leaves shaded in cuts, a dome of small
    five-petal flowers (the only colour)"""
    G = PINK + (255,); GD = tuple(int(c * 0.72) for c in PINK) + (255,); cx = w / 2; ptop, pbot = h * 0.68, h * 0.98
    for ang in (-1.0, -0.4, 0.4, 1.0, 0.0):
        d.line(_wob([(cx + ang * w * 0.05, ptop), (cx + ang * w * 0.20, h * 0.46), (cx + ang * w * 0.06, h * 0.30)], rng, 1.5), fill=K_, width=5)
    leaves = ((0.34, 0.45, 0.16, 0.4), (0.66, 0.46, 0.16, -0.4), (0.18, 0.55, 0.19, 0.5), (0.82, 0.55, 0.19, -0.5), (0.5, 0.58, 0.17, 0.0))
    for lx, ly, r, ang in sorted(leaves, key=lambda q: q[1]):                              # back leaves first, front ones over them
        sc = lambda t: 1 + 0.08 * np.sin(7 * t)                                               # the scalloped edge
        X, Y, R = w * lx, h * ly, w * r
        pts = [(X + R * np.cos(t) * sc(t), Y + R * 0.72 * np.sin(t) * sc(t)) for t in np.linspace(0, 2 * np.pi, 72)]
        band = [(X + R * 0.72 * np.cos(t), Y + R * 0.52 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 48)]
        inner = [(X + R * 0.50 * np.cos(t), Y + R * 0.36 * np.sin(t)) for t in np.linspace(0, 2 * np.pi, 48)]
        d.polygon(pts, fill=P_); hatch(im, pts, 0.9, 8, 2, (0.62, 1.0), rng=rng)            # a plain leaf, shaded on its lower side only
        hatch(im, band, 0.9, 4, 2, (0.0, 1.0), rng=rng); d.polygon(inner, fill=P_)          # the dark zonal ring, light centre
        for t in np.linspace(0, 2 * np.pi, 8)[:-1]:                                           # veins as fine ink lines
            d.line((X, Y, X + R * 0.82 * np.cos(t), Y + R * 0.59 * np.sin(t)), fill=K_, width=1)
        d.line(pts + [pts[0]], fill=K_, width=4)
    heads = sorted([(cx + rr * np.cos(a_), h * 0.22 + rr * 0.72 * np.sin(a_)) for a_, rr in zip(rng.uniform(0, 2 * np.pi, 15), np.sqrt(rng.uniform(0, 1, 15)) * w * 0.22)], key=lambda p: p[1])
    for fx, fy in heads:
        fr = w * 0.065
        for k in range(5):
            t = 2 * np.pi * k / 5 + rng.uniform(0, 0.6); px, py = fx + fr * 0.62 * np.cos(t), fy + fr * 0.62 * np.sin(t)
            d.ellipse((px - fr * 0.55, py - fr * 0.55, px + fr * 0.55, py + fr * 0.55), fill=G, outline=K_, width=2)
        d.ellipse((fx - fr * 0.2, fy - fr * 0.2, fx + fr * 0.2, fy + fr * 0.2), fill=GD)
    pot = [(cx - w * 0.30, ptop), (cx + w * 0.30, ptop), (cx + w * 0.22, pbot), (cx - w * 0.22, pbot)]
    pw = _wob(pot + [pot[0]], rng, 1.2, 4); d.polygon(pw, fill=P_); hatch(im, pw, 0.0, 7, 3, (0.5, 1.0), rng=rng); d.line(pw, fill=K_, width=5)
    d.line(_wob([(cx - w * 0.34, ptop), (cx + w * 0.34, ptop)], rng), fill=K_, width=10)


def tag_on_mat(S, text="ILLUSTRATION", right=1824):
    """honesty tag in the margin: ILLUSTRATION (our figure) or PERIOD SCENE (a real painting or print of the time that
    stands in for a place or moment it does not show)"""
    dark = MAT.get(getattr(S, "_sid", ""), (None, None))[1]
    c = S.caption("tag_" + text.split()[0].lower(), text, size=20, font="mono", colour=dark or INK); c.on_mat = True
    S._key(c, 0.0, travel=False, x=right - c.w / 2, y=HOLE[3] + 26, s=1.0, r=0.0, a=1.0); return c   # bottom-right margin, title-safe


def card_rules(S, lines, t=0.0, y=470, size=86, sub=None):
    """a title/quote card (Hattin): serif words on black between two rules"""
    ws = [S.words(f"cl{k}", l, size=size) for k, l in enumerate(lines)]
    tot = sum(p.h for p in ws) + 12 * (len(ws) - 1); yy = y - tot / 2
    for k, p in enumerate(ws):
        S.land(p, t + 0.1 * k, 960, yy + p.h / 2, sound="thump" if k == 0 else None); yy += p.h + 12
    wmax = max(p.w for p in ws)
    for k, ry in enumerate((y - tot / 2 - 40, y + tot / 2 + 40)):
        r = S.piece(f"rule{k}", rect_fill(INK), (int(wmax * 0.9), 8), boil=0, calm=True); S.land(r, t, 960, ry, sound=None); touch(S, ws[0], r)
    for a_ in ws[1:]: touch(S, ws[0], a_)                                     # the card is one element: rules + its lines
    if sub:
        c = S.words("sub", sub, size=40); S.land(c, t + 0.3, 960, y + tot / 2 + 110, sound=None); touch(S, ws[0], c)
    return ws


def scarlet_square(S, name, size=420):
    return carved_obj(S, name, block_g, (size, size), ink=SC, cut=0.35, keep_key=False)


# ---------------------------------------------------------------- opening
@shot("F0-AB_eye", reverse=True)
def _(S, w):
    """night surgery, full bleed: the real 1803 section carved as a paper shape; the blade cuts; the back lifts away; the
    front re-carves into the little window; scarlet shows only inside it; the camera pushes in"""
    night_ground(S, (-80, 380))
    fr = S.figure("eye_front_cut", KIRT, (150, 350, 2250, 2150), 620, mode="carve", colour=False)
    bk = S.figure("eye_back_cut", KIRT, (150, 2150, 2250, 2900), 258, mode="carve", colour=False)
    S.land(fr, 0.05, 900, 130 + 310, sound="set"); S.land(bk, 0.05, 900, 130 + 620 + 129, sound=None)
    bl = S.piece("blade", rect_fill(SF), (880, 10), boil=0, calm=True); S.carve_on(bl, w("cuts") - 0.05, 0.45, 900, 130 + 620)
    S.events.append((w("cuts"), "gouge"))
    S.move(bk, w("back"), 0.8, x=1250, y=1000, r=-10); S.lift(bl, w("back") + 0.6, sound=None)
    rgi = Image.new("RGBA", (430, 430), (0, 0, 0, 0)); dd = ImageDraw.Draw(rgi)
    dd.ellipse((4, 4, 426, 426), fill=PAPER_TXT + (255,), outline=INK + (255,), width=8)
    dd.ellipse((95, 95, 335, 335), fill=(0, 0, 0, 0), outline=INK + (255,), width=8)
    rg = Piece("ring", [np.asarray(rgi)], boil=0); rg.subject = set(); S.pieces.append(rg); S.spec.append(["ringv42", "ring"])
    S.metamorph(fr, rg, w("window") - 0.2, 0.9, x=960, y=470, s=1.0)
    inner = S.piece("inner", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=SC), (250, 250), boil=0, calm=True)
    S.pieces.remove(inner); S.pieces.insert(S.pieces.index(rg), inner)
    S.land(inner, w("scarlet") - 0.2, 960, 470, sound=None)
    touch(S, fr, rg); touch(S, fr, inner); touch(S, rg, inner)               # the scarlet shows inside the ring the eye became
    # v4.2e: a night dissection by one candle (warm light from the left, a scalpel on the table)
    gl = glow_piece(S, "candle_glow", (360, 640), 1300, (226, 190, 138), 0.42); S.pieces.remove(gl); S.pieces.insert(1, gl)
    S._key(gl, 0.0, travel=False, x=960, y=540, s=1.0, r=0.0, a=1.0)
    cd = carved_obj(S, "candle", candle2, (170, 360)); S.land(cd, 0.0, 360, 860, sound=None)
    fl = S.piece("flame", flame, (66, 100)); S.land(fl, 0.0, 360, 860 - 180 - 40, sound=None); touch(S, cd, fl)
    sc_ = carved_obj(S, "scalpel", scalpel, (440, 70)); S.land(sc_, 0.3, 1500, 940, r=-12, sound=None); touch(S, bk, sc_)   # the knife lies by the cut section
    S.camera(w("scarlet") + 0.3, 2.4, 1.25, 960, 520)


@shot("F0-CD_guess", mat=True)
def _(S, w):
    """the viewer's own board: the scarlet swatch pinned beside a guess card, a red thread between, two old notes"""
    sq = scarlet_square(S, "scarlet"); S.land(sq, 0.05, PCX, PCY, sound="set")
    S.move(sq, w("pin") - 0.1, 0.8, x=1540, y=300, s=0.5)
    p = S.piece("pin", pin, (80, 130), calm=True); S.land(p, w("somewhere") - 0.05, 1540, 220, sound="set"); touch(S, sq, p)
    cardp = carved_obj(S, "guess_card", guess_card, (560, 380), text=guess_text); S.land(cardp, w("pin") + 0.5, 860, 470, r=-2, sound="set")
    thr = raw_piece(S, "thread", draw_rgba((420, 200), lambda d, w_, h_: d.line((w_ - 6, 6, 6, h_ - 6), fill=SC, width=5))); thr.no_shadow = True
    S.land(thr, w("somewhere") + 0.1, 1335, 360, sound=None)
    n1 = carved_obj(S, "note1", lambda d, w_, h_: note(d, w_, h_, 1), (260, 170)); S.land(n1, 0.3, 300, 250, r=5, sound=None)
    n2 = carved_obj(S, "note2", lambda d, w_, h_: note(d, w_, h_, 2), (220, 200)); S.land(n2, 0.4, 340, 650, r=-6, sound=None)
    for a_, b_ in ((cardp, thr), (thr, sq), (thr, p), (cardp, n1), (cardp, n2), (n1, n2)): touch(S, a_, b_)   # one board
    return [(0.0, "Make your guess: does the scarlet still look scarlet to him?"), (w("pin") - 0.1, "Pin your guess somewhere. You’ll need it later.")]


@shot("F0-E_dalton", mat=True)
def _(S, w):
    """hung like a museum portrait: a gilt frame on a dark green wall, lit from above, a small brass plate"""
    key, m = ink_page(S, "turner", SRC + "dalton_turner1834.jpg", 540, PCX, PCY - 30, w("dead") - 0.1)
    sh_ = key.sheet; fr = carved_obj(S, "gilt", lambda d, w, h: frame_g(d, w, h, 40), (sh_.w + 68, sh_.h + 68))
    S.allow_cut = set(getattr(S, "allow_cut", set())) | {"gilt"}
    S.land(fr, w("dead") - 0.1, PCX, PCY - 30, sound=None); touch(S, fr, sh_); touch(S, fr, key)
    pl = plate(S, "plate", (250, 46), "J. DALTON");
    S.land(pl, w("dead") + 0.3, PCX, PCY - 30 + fr.h / 2 + 50, sound=None); touch(S, fr, pl)
    return [(w("dalton") - 0.1, "John Dalton, 1766–1844")]


@shot("F0-F_flower", mat=True)
def _(S, w):
    """SPECIMEN: one flower cut down the middle, large, set on the table; our half stays pink, his half turns sky-blue"""
    TY = HOLE[3] - 120
    g = ger_key(S, 640); pk = S.reink(g, PINK, "ger_pink"); sk = S.reink(g, SKY, "ger_sky")
    pL, pR = halves(S, pk, "ger_pink"); sL, sR = halves(S, sk, "ger_sky"); S.pieces.remove(sL)
    S.allow_cut = set(getattr(S, "allow_cut", set())) | {pL.name, pR.name, sR.name}
    gap = 16; fy = TY - pL.h / 2 + 30
    S.colour_in(pL, w("pink") - 0.1, 0.7, PCX - pL.w / 2 - gap / 2, fy); S.colour_in(pR, w("pink") - 0.1, 0.7, PCX + pR.w / 2 + gap / 2, fy)
    S.ink_swap(pR, sR, w("sky") - 0.1, 0.9)
    t1 = S.words("w_you", "to you", size=56); S.land(t1, w("sky") + 0.6, 330, 170, sound=None)
    t2 = S.words("w_him", "to him", size=56); S.land(t2, w("sky") + 0.6, 1590, 170, sound=None)
    for a_, b_ in ((pL, pR), (pL, sR), (pL, t1), (pR, t2), (sR, t2), (t1, t2)): touch(S, a_, b_)
    return [(0.0, "To him, a pink flower looked almost sky-blue by day.")]


@shot("F0-G_promise", mat=True)
def _(S, w):
    tag_on_mat(S)
    d, hx, hy = bust(S, "dalton", 1240, 0.05, height=820)
    eyes = []
    for k in range(2):
        e = carved_obj(S, f"eye{k}", eye_g, (110, 110)); S.cutout(e, 4)
        S.land(e, w("eyes") - 0.05 + 0.12 * k, hx - 45 + 115 * k, hy - 30, sound="set" if k == 0 else None); eyes.append(e); touch(S, d, e)   # held in his hand
        if k: touch(S, eyes[0], e)
    return [(0.0, "He gave his eyes to science to find out.")]


@shot("F0-H_shelf", mat=True)
def _(S, w):
    """a museum shelf in shadow, a row of specimen jars; one beam of light on his; the tag's year moves 1844 -> 1995"""
    sh = carved_obj(S, "shelf", shelf_g, (1720, 30)); S.land(sh, 0.0, PCX, 720, sound=None)
    jars = []
    for k, (x, hh) in enumerate(((330, 360), (600, 420), (1320, 400), (1590, 340))):
        jk = S.figure(f"jarb{k}_key", JARS, JAR_CROP, hh, mode="carve", colour=False); jd = S.reink(jk, DRAB, f"jarb{k}", subject=set(), cut=0.5)
        S.pieces.remove(jk); S.land(jd, 0.0, x, 720 - hh / 2 + 18, sound=None); touch(S, sh, jd); jars.append(jd)
    j = S.figure("jar_carved", JARS, JAR_CROP, 460, mode="carve", colour=False)
    S.land(j, 0.05, 960, 720 - 230 + 20, sound="set"); touch(S, sh, j)
    bm = carved_obj(S, "beam", beam_g, (560, 700), ink=PAPER_TXT, cut=0.6, keep_key=False); bm.is_ground = True
    for v in bm.v: v[..., 3] = (v[..., 3] * 0.3).astype(np.uint8)
    bm.no_shadow = True; S.land(bm, 0.0, 960, 720 - 350, sound=None)
    def yr(t_): return lambda d, w_, h_: d.text((24, 8), t_, font=font("mono", 28), fill=INK + (255,))
    tg = plate(S, "label", (200, 48), "J.D. 1844"); S.land(tg, 0.6, 960, 762, sound=None); touch(S, j, tg)
    tg2 = plate(S, "label2", (200, 48), "J.D. 1995"); S.land(tg2, w("years") - 0.3, 960, 762, sound="set"); touch(S, j, tg2); touch(S, tg, tg2)
    S._key(tg, w("years") - 0.3, travel=False, a=0.0)
    for k in range(2):
        e = carved_obj(S, f"eye{k}", eye_g, (74, 74)); S.cutout(e, 3); touch(S, j, e)
        if k: touch(S, e, [q for q in S.pieces if q.name == "eye0"][0])
        S.land(e, w("eyes") - 0.05 + 0.15 * k, 960 - 32 + 62 * k, 570 + 22 * k, sound=None)
    for a_ in jars: touch(S, a_, j)
    for t_ in (tg, tg2):                                                 # the tag hangs on his jar, by his eyes, at the shelf
        touch(S, sh, t_)
        for q_ in S.pieces:
            if q_.name in ("eye0", "eye1"): touch(S, t_, q_)
    return [(0.0, "He never found out."), (w("eyes") - 0.2, "But his eyes held the real answer, for about 150 years.")]


@shot("F0-I_empty", mat=True)
def _(S, w):
    """five period shades lean in at one swatch card: the blue-green no one had seen named"""
    card_ = carved_obj(S, "swatch_card", swatch_card, (440, 560), text=swatch_text); S.land(card_, w("answer") - 0.1, PCX, PCY - 10, sound="set")
    m = carved_obj(S, "m_guess", block_g, (300, 300), ink=M_INK, cut=0.35, keep_key=False); S.colour_in(m, w("blue") - 0.1, 0.7, PCX, PCY - 40); touch(S, card_, m)
    figs = [((330, 440), 1, "tricorn"), ((580, 380), 1, "bonnet"), ((1340, 400), -1, "tophat"), ((1580, 440), -1, "queue"), ((1790, 360), -1, "bonnet")]
    prev = None
    for k, ((x, hh), fc, hat) in enumerate(figs):
        q = carved_obj(S, f"shade{k}", shade_g(hat), (int(hh * 0.66), hh))
        if fc == -1: q.v = [v[:, ::-1].copy() for v in q.v]
        S.land(q, w("five") - 0.2 + 0.1 * k, x, HOLE[3] + 60 - hh / 2, sound=None)
        if prev: touch(S, prev, q)
        prev = q
    return [(0.0, "That answer leads somewhere he never pictured:"), (w("blue") - 0.1, "a blue-green five people called “unprecedented”.")]


@shot("F0-J_question", reverse=True)
def _(S, w):
    night_ground(S, (2000, 300), n=0)
    card_rules(S, ["Where is the colour you see", "actually made?"], w("where") - 0.2, y=520, size=84)


@shot("F0-K_suspects", mat=True)
def _(S, w):
    xs = [PCX + (k - 2) * 320 for k in range(5)]
    gk = S.reink(ger_key(S, 190), PINK, "ger_pink"); S.pieces.remove([q for q in S.pieces if q.name == "ger_key"][0])
    sun = lambda d, ww, hh: ([d.line((ww / 2, hh / 2, ww / 2 + ww * 0.48 * math.cos(a), hh / 2 + hh * 0.48 * math.sin(a)), fill=SAFF, width=10) for a in [i * math.pi / 6 for i in range(12)]], d.ellipse((ww * 0.3, hh * 0.3, ww * 0.7, hh * 0.7), fill=SAFF, outline=INK, width=6))
    inners = [gk, carved_obj(S, "c1_light", sun_g, (180, 180), ink=SAFF), carved_obj(S, "c2_eye", eye_g, (160, 160)),
              carved_obj(S, "c3_q", glyph("?", 180, (0, 0, 0)), (140, 210)), carved_obj(S, "c4_q", glyph("?", 180, (0, 0, 0)), (140, 210))]
    times = [w("flower") - 0.1, w("light") - 0.1, w("fluid") - 0.1, w("two") - 0.1, w("more") - 0.1]
    for k in range(5): card(S, f"c{k}", inners[k], times[k], xs[k], PCY)
    cs = [q for q in S.pieces if q.name in [f"c{k}" for k in range(5)]]
    for a_, b_ in zip(cs, cs[1:]): touch(S, a_, b_)                         # a row of five like cards reads as one set
    return [(0.0, "Five suspects: the flower, the light, the fluid in the eye, and two more further in.")]


# F0-L_flower: footage (SRC-128), printed in key ink

# ---------------------------------------------------------------- chapter 1
@shot("F1-CARD", reverse=True)
def _(S, w):
    night_ground(S, (2000, 300), n=0)
    card_rules(S, ["1", "The flower that changed colour"], 0.0, y=500, size=84)
    S.peel(0.15, 1.1, os.path.join(OUT, "peel_F0-L.png"))


@shot("F1-A_kendal", mat=True)
def _(S, w):
    """Edward Dayes, The Honister Pass, Lake District, watercolour 1789-1804 (Met 662613, CC0): the north of England in paint"""
    tag_on_mat(S, "PERIOD SCENE")
    painting(S, "lakes", PNT + "met662613_dayes_honister_pass.jpg", (60, 120, 3300, 2350), 1380, 640, PCX, PCY, w("story") - 0.2)
    S.camera(w("kendal") + 0.2, 6.0, 1.10, 880, 520)
    return [(w("kendal") - 0.1, "Kendal, in the north of England · an autumn evening, 1792")]

@shot("F1-BC_window", mat=True)
def _(S, w):
    """SCENE: Dalton himself behind his table (Worthington after Allen, 1814); a sketched candlestick and a sketched potted
    geranium (only its flowers pink); then Quakers' Meeting (Met 744469) on 'quick'"""
    tag_on_mat(S)
    TY = HOLE[3] - 130
    d = dalton_pose(S, "dalton", "seat", 560); S.land(d, w("young") - 0.3, 1440, TY + 8 - d.h / 2, sound="set")
    _, cd, fl = real_candle(S, w("candlelight") - 0.3, 330, TY + 6)
    pl = sketch(S, "geranium", (330, 440), sketch_geranium, seed=7, subject={"geranium"})
    S.colour_in(pl, w("geranium") - 0.1, 0.7, 790, TY + 6 - pl.h / 2)
    touch(S, pl, d)
    S.allow_cut = set(getattr(S, "allow_cut", set())) | {"dalton"}               # seated behind the table: his waist meets its edge
    q = painting(S, "quakers", ENG + "met744469_quakers_meeting_1809.jpg", (60, 60, 2340, 1720), 1300, 640, PCX, PCY, w("quick") - 0.3)
    gone = (d, cd, fl, pl)
    for p_ in gone: S._key(p_, w("quick") - 0.3, travel=False, a=0.0)
    for p_ in gone: touch(S, q, p_); touch(S, q.frame, p_)
    return [(w("young") - 0.2, "John Dalton, a young Quaker teacher, looks at a geranium by candlelight."),
            (w("quick") - 0.1, "Quakers keep things plain: plain clothes, plain words. And he writes everything down.")]

@shot("F1-D_diary", mat=True)
def _(S, w):
    """DOCUMENT: the 1793 title page close and large, running off the bottom of the window"""
    key, m = ink_page(S, "met", SRC + "dalton1793_meteorological_title.jpg", 1240, PCX, PCY + 330, w("50") - 0.2, r=-2.0)
    return [(w("50") - 0.2, "Meteorological Observations, 1793: a weather diary he kept every day for over 50 years")]


@shot("F1-EF_flower", mat=True)
def _(S, w):
    """SPECIMEN: the flower large at right, cut by the window; the engraved candlestick on the sill at left (light from the left)"""
    TY = HOLE[3] - 62
    g = ger_key(S, 820); pk = S.reink(g, PINK, "ger_pink"); sk = S.reink(g, SKY, "ger_sky"); rd = S.reink(g, RED, "ger_red", subject=set())
    S.land(pk, 0.05, 1500, PCY + 40, sound="set")
    S.ink_swap(pk, sk, w("sky") - 0.1, 0.9)
    real_candle(S, w("candle") - 0.2, 380, TY + 6, height=300)
    S.ink_swap(sk, rd, w("now", 114.0) - 0.1, 0.9)
    big_type(S, "bt_changed", "ASTONISHINGLY CHANGED", w("tonight") + 0.4, 640, 130, size=54)
    return [(0.0, "By day: almost exactly sky-blue."), (w("tonight") - 0.1, "By the candle: “astonishingly changed”."), (w("now", 114.0) - 0.1, "Now it is what he calls red.")]


@shot("F1-G_friends", mat=True)
def _(S, w):
    """Johann Zoffany, The Dutton Family in the Drawing Room, c. 1772 (CMA 2023.122, CC0)"""
    tag_on_mat(S, "PERIOD SCENE")
    painting(S, "zoffany", PNT + "cma543981_zoffany_dutton_family_1772.jpg", (0, 500, 3400, 2707), 1380, 660, PCX, PCY, 0.0)
    S.camera(0.2, 10.0, 1.12, 960, 470)
    return [(0.0, "He asks around. His friends see much the same by day as by candle."), (w("only") - 0.1, "Only one of them sees what Dalton sees.")]

@shot("F1-H_brothers", mat=True)
def _(S, w):
    """5 the geranium as a sprig with its stalk, held up between the brothers"""
    tag_on_mat(S)
    d, hx, hy = bust(S, "john", 1500, 0.05, height=740)
    bust(S, "jonathan", 420, w("jonathan") - 0.15, height=720, mirror=True, paler=True)
    g, stl = ger_sprig(S, 440); sk = S.reink(g, SKY, "ger_sky")
    S.land(stl, w("same") - 0.2, hx + 10, hy - stl.h / 2 + 40, sound=None); touch(S, d, stl)
    S.land(sk, w("same") - 0.2, hx + 10, hy - stl.h + 30 - sk.h / 2 + 30, sound=None); touch(S, stl, sk); touch(S, d, sk)
    return [(0.0, "His brother, Jonathan: “he saw it in the same light as myself”.")]

@shot("F1-I_lonsdale", mat=True)
def _(S, w):
    """3 the title page tilted, nearer, its lower half under the window's edge"""
    ink_page(S, "lons", SRC + "lonsdale1874_title.jpg", 1060, 900, PCY + 250, w("another") - 0.1, r=2.5)
    S.move_in(0.0, 0.9, os.path.join(OUT, "last_F1-H_brothers.png"), kind="tear")
    return [(w("another") - 0.1, "A story from a biography written 30 years after he died. It may have grown in the telling.")]

@shot("F1-JKL_stockings", mat=True)
def _(S, w):
    """SCENE: Dalton standing (carved from the 1834 print, Wellcome V0006734) holds the stockings out; the Rowlandson
    caricature hangs on the shop wall behind; the stockings are the only colour"""
    tag_on_mat(S, "PERIOD SCENE"); tag_on_mat(S, right=1630)
    painting(S, "rowlandson", ROWL, (1450, 280, 2950, 2330), 400, 530, 420, PCY - 10, 0.0)
    big_type(S, "bt_cherry", "“RED AS A CHERRY”", w("mother") - 0.1, 1000, 128, size=54, lift=w("both", 156.0) - 0.2)
    d = dalton_pose(S, "dalton", "stand", 900); dx, dy = 1500, HOLE[3] + 125 - 450      # shins run off the window's edge
    S.land(d, 0.05, dx, dy, sound="set")
    hx, hy = hand_tip(d, dx, dy)
    st = S.figure("stock_key", STOCK, (0, 0, 2421, 3400), 260, mode="ink", colour=False)
    dr = S.reink(st, DRAB, "stock_drab", subject=set(), cut=0.25); ch = S.reink(st, CHERRY, "stock_cherry", subject=set(), cut=0.25)
    sxp, syp = hx - st.w / 2 + 18, hy + st.h / 2 - 12          # the stockings' tops in his fingers, hanging clear of his legs
    S.land(dr, w("stockings") - 0.1, sxp, syp, sound="set"); touch(S, d, dr); touch(S, d, ch)
    S.held = [("dalton", n_, (hx, hy)) for n_ in ("stock_drab", "stock_cherry", "stock_drab2")]
    S.ink_swap(dr, ch, w("red", 154.0) - 0.1, 0.9)
    S._key(ch, w("both", 156.0) - 0.1, travel=False, a=0.0); dr2 = S.clone(dr, "stock_drab2"); S.land(dr2, w("both", 156.0) - 0.1, sxp, syp, sound=None); touch(S, d, dr2)
    return [(0.0, "He buys his mother stockings: to him, a sensible dark colour."), (w("mother") - 0.1, "“They’re as red as a cherry, John.”"),
            (w("both", 156.0) - 0.1, "Both sons just see dark.")]


@shot("F1-M_grid", mat=True, chart=True)
def _(S, w):
    """4 period silhouettes in place of icons: a hundred shade portraits; eight printed in saffron"""
    RING = [3, 17, 24, 38, 51, 66, 72, 89]
    def grid(d, ww, hh, col=INK, only=None):
        for k in range(100):
            if only is not None and k not in only: continue
            x, y = (k % 10) * ww / 10, (k // 10) * hh / 10
            sub = Image.new("RGBA", (int(ww / 10 - 10), int(hh / 10 - 8)), (0, 0, 0, 0)); silhouette(ImageDraw.Draw(sub), sub.width, sub.height, col)
            d._image.paste(sub, (int(x + 5), int(y + 4)), sub)
    g = fine_print(S, "grid", grid, (760, 740)); S.land(g, w("thing") - 0.1, PCX, PCY, sound="set")
    hi = fine_print(S, "eight", lambda d, ww, hh: grid(d, ww, hh, col=INK, only=RING), (760, 740), ink=SF)
    S.land(hi, w("eight") - 0.05, PCX, PCY, sound="set"); touch(S, g, hi)
    return [(0.0, "And they aren’t rare:"), (w("eight") - 0.1, "about 8 in 100 men of European descent have trouble telling some reds and greens apart.")]

@shot("F1-O_words", mat=True)
def _(S, w):
    """4 the sky from Luke Howard's 1803 cloud engraving, printed in sky inks; the three on the table"""
    xs = [PCX - 480, PCX, PCX + 480]
    objs = [own(S, "o0", CHER, LEAF_CROP, 260), own(S, "o1", CHER, CHER_CROP, 250), coloured_sky(S, "o2", 330, 220)]
    for k, word in enumerate(("grass", "cherries", "sky")):
        S.land(objs[k], w(word) - 0.15, xs[k], PCY - 100, sound="set")
        if k == 2: framed(S, objs[k], w(word) - 0.15, xs[k], PCY - 100, b=22)
        t = S.words(f"w{k}", word, size=80); S.land(t, w(word) - 0.1, xs[k], PCY + 150, sound=None); touch(S, objs[k], t)
    return [(0.0, "They use the same colour names as everyone else.")]

@shot("F1-P_dalton", mat=True)
def _(S, w):
    key, m = ink_page(S, "steph", SRC + "dalton_stephenson1842_litphil_wellcome.jpg", 680, PCX, PCY, w("dalton") - 0.1)
    framed(S, key.sheet, w("dalton") - 0.1, PCX, PCY); touch(S, key.sheet.frame, key)
    return [(0.0, "Dalton, though, is a scientist. Knowing he’s different isn’t enough.")]


@shot("F1-Q_manchester", mat=True, chart=True)
def _(S, w):
    S.black_breath(0.6)
    col, key = S.photo_blocks("plan", SRC + "manchester_plan_1794.jpg"); S.pieces.remove(col); key.maker = "page"; S.ground_stock = "map"
    S.pieces.remove(key); S.pieces.insert(0, key); S.land(key, 0.0, 960, 540, sound="set")
    rgm = S.piece("ring_m", ring_mark, (300, 240)); S.carve_on(rgm, w("manchester") - 0.1, 0.5, 1000, 520); touch(S, key, rgm)   # the ring is drawn ON the plan
    return [(0.6, "Manchester, the last day of October, 1794")]


@shot("F1-R_litphil", mat=True)
def _(S, w):
    """SCENE with depth: Dalton standing large in the foreground, cut by the window's bottom edge, turned to the room; the
    Surrey Institution hall (Met 398722, muted) framed on the wall behind"""
    tag_on_mat(S, "PERIOD SCENE"); tag_on_mat(S, right=1630)
    painting(S, "surrey", ENG + "met398722_surrey_institution_1809.jpg", (130, 380, 2270, 1700), 1040, 560, 1200, PCY - 55, 0.0)
    d = dalton_pose(S, "dalton", "stand", 1000, mirror=True); S.land(d, 0.3, 400, HOLE[3] + 160 - 500, sound="set")
    return [(0.0, "He stands up in front of the town’s Literary and Philosophical Society: the Lit and Phil.")]


@shot("F1-ST_paper", mat=True)
def _(S, w):
    P = SRC + "dalton1798_p28.jpg"
    cr = para_crop(P, ["Extraordinary facts relating to the vision of colours"], (1300, 780), above=3, below=5)
    k28, m28 = ink_page(S, "p28", P, 780, PCX, PCY, w("reads") - 0.1, crop=cr)
    hl(S, "hlt", P, m28, "Extraordinary facts relating to the vision of colours", w("eyes") - 0.6, sec=0.3)
    P2 = SRC + "dalton1798_p29.jpg"
    cr2 = para_crop(P2, ["white, yellow, or green", "Blue, purple, pink, and crimson"], (1300, 780), above=2, below=2)
    t2 = w("careful") - 0.2
    for p_ in [q for q in S.pieces if q.name.startswith("p28") or q.name.startswith("hlt")]: S.move(p_, t2, 0.6, x=-1200)
    k29, m29 = ink_page(S, "p29", P2, 780, PCX + 2000, PCY, t2, crop=cr2, sound="lift"); S.move(k29, t2, 0.6, x=PCX); S.move(k29.sheet, t2, 0.6, x=PCX); touch(S, k28, k29); touch(S, k28.sheet, k29.sheet); touch(S, k28, k29.sheet); touch(S, k28.sheet, k29)   # one page slides in as the other goes
    hl(S, "hl1", P2, (lambda ix, iy, m=m29: (m(ix, iy)[0] - 2000, m(ix, iy)[1])), "white, yellow, or green", w("colors") - 0.1)
    hl(S, "hl2", P2, (lambda ix, iy, m=m29: (m(ix, iy)[0] - 2000, m(ix, iy)[1])), "Blue, purple, pink, and crimson", w("check") - 0.4)
    return [(0.0, "His first paper. Its subject: his own eyes."), (t2, "Careful work: colours listed one by one, with examples anyone can check.")]


@shot("F1-U_laurel", mat=True)
def _(S, w):
    """1 scale: the leaf large and cropped at left, the wax small at right (far apart, yet a match)"""
    lk = S.figure("leaf_k", SRC + "laurel_runicearth_leaf_cutout.png", (0, 0, 800, 700), 560, mode="carve", colour=False)
    wk = S.figure("wax_k", SRC + "sealingwax_petrik_cutout.png", (0, 0, 438, 497), 260, mode="carve", colour=False)
    lf = S.reink(lk, LEAF, "leaf_green", subject=set(), cut=0.35); wx = S.reink(wk, SC, "wax_red", subject=set(), cut=0.35)
    S.allow_cut = set(getattr(S, "allow_cut", set())) | {"leaf_green", "leaf_drab"}
    TY = HOLE[3] - 150                                                 # the table top (H7 ground line)
    S.land(lf, w("laurel") - 0.2, 300, TY - 280 + 30, sound="set"); S.land(wx, w("wax", 219.0) - 0.2, 1500, TY - 130 + 20, sound="set")
    l2 = S.reink(lk, DRAB, "leaf_drab", subject=set(), cut=0.35); w2 = S.reink(wk, DRAB, "wax_drab", subject=set(), cut=0.35)
    S.ink_swap(lf, l2, w("him", 226.0) - 0.4, 0.6); S.ink_swap(wx, w2, w("him", 226.0) + 0.0, 0.6)
    return [(0.0, "The face of a laurel leaf, he says, matches a stick of red sealing-wax."), (w("you", 223.0) - 0.1, "To you, far apart. To him, a match.")]

@shot("F1-V_prism", mat=True)
def _(S, w):
    """4 'Newton with the Prism' (stipple engraving, 1809; Wellcome V0004278) in place of the drawn triangle; the band of
    colours as flat inks; the red end goes dark on 'shade'"""
    night_ground(S, (2000, 300), n=0)
    tag_on_mat(S, "PERIOD SCENE")
    painting(S, "newton_prism", NEWTON_PRISM, (70, 90, 2330, 1460), 820, 520, 560, PCY, w("prism") - 0.3)
    band = [RED, SC, SF, M_INK, BLUE, SUBJECT_C[2]]
    bars = []
    for k, c in enumerate(band):
        b = carved_obj(S, f"band{k}", block_g, (100, 320), ink=c, cut=0.3, keep_key=False); S.colour_in(b, w("band") - 0.2 + 0.08 * k, 0.4, 1180 + k * 102, PCY); bars.append(b)
    dk = S.piece("dark", rect_fill(INK), (102, 320), boil=0, calm=True, blend="multiply"); S.ink_in(dk, w("shade") - 0.2, 0.8, 1180, PCY, sound=None)
    for a_, b_ in zip(bars, bars[1:] + [dk]): touch(S, a_, b_)
    touch(S, bars[0], dk); touch(S, bars[1], dk)
    return [(0.0, "The band of colours from a prism, thrown on a wall."), (w("red", 235.0) - 0.1, "The red end, he wrote, is “little more than a shade, or defect of light”.")]

def _section42(S, t):
    return ink_page(S, "sec", KIRT, 790, PCX, PCY, t)


@shot("F1-WX_section", mat=True)
def _(S, w):
    key, m = _section42(S, 0.05)
    cx, cy = m(1150, 1750)
    rg = S.piece("rg", ring_mark, (300, 300)); S.carve_on(rg, w("jelly") - 0.1, 0.6, cx, cy)
    tint = S.piece("tint", lambda d, ww, hh: d.ellipse((0, 0, ww, hh), fill=SKY), (320, 340), blend="multiply", boil=0, calm=True)
    S.ink_in(tint, w("tinted") - 0.1, 0.8, cx, cy + 20, sound="roller"); touch(S, key, rg); touch(S, key, tint); touch(S, rg, tint); touch(S, key.sheet, rg); touch(S, key.sheet, tint)
    return [(0.0, "Your eye isn’t hollow: it’s filled with a clear jelly."), (w("guess") - 0.1, "His guess: in his eyes the jelly is tinted, “probably some modification of blue”.")]


@shot("F1-Y_glass", mat=True)
def _(S, w):
    ck = S.figure("cher_k", CHER, CHER_CROP, 380, mode="carve", colour=False); lk = S.figure("leaf_k2", CHER, LEAF_CROP, 380, mode="carve", colour=False)
    c = S.reink(ck, SC, "cher_red", subject=set(), cut=0.35); lf = S.reink(lk, LEAF, "leaf_green2", subject=set(), cut=0.35)
    TY = HOLE[3] - 150
    S.land(lf, 0.05, PCX - 300, TY - 190 + 20, sound=None); S.land(c, 0.05, PCX + 300, TY - 190 + 20, sound=None)
    pn = S.piece("pane", lambda d, ww, hh: d.rectangle((0, 0, ww, hh), fill=BLUE, outline=INK, width=10), (1200, 560), blend="multiply", boil=0, calm=True)
    S.land(pn, w("glass") - 1.8, 2700, TY - 280 + 20, sound=None); S.move(pn, w("glass") - 0.6, 0.9, x=PCX); touch(S, pn, c); touch(S, pn, lf)   # seen through the glass
    return [(0.0, "Think of looking at the world through blue glass."), (w("soaks") - 0.1, "The tint soaks up much of the red and green: both look duller, and more alike.")]


@shot("F1-Z_wish", mat=True)
def _(S, w):
    """7 a stick of sealing-wax by the page (a wish, set down and sealed)"""
    P = SRC + "henry1854_p25.jpg"
    py = ocr_boxes.boxes(P, "The vitreous humour was of a pale yellow")[0][0][1]
    cr = para_crop(P, ["strongly expressed wish"], (1100, 780), above=9, below=2)
    cr = (cr[0], cr[1], cr[2], min(cr[3], py - 12))
    key, m = ink_page(S, "h25", P, 740, 860, PCY, w("tested") - 0.1, crop=cr)
    hl(S, "hlw", P, m, "strongly expressed wish", w("dies") - 0.2)
    wx = S.figure("seal_wax", SRC + "sealingwax_petrik_cutout.png", (0, 0, 438, 497), 260, mode="own")
    S.land(wx, 0.4, 1610, PHH + HOLE[1] - 90, r=-20, sound=None); touch(S, key, wx); touch(S, key.sheet, wx)   # lying on the page's corner
    return [(0.0, "He asks for his eyes to be examined after he dies: his “strongly expressed wish”.")]

@shot("F1-AA_not", reverse=True)
def _(S, w):
    night_ground(S, (2000, 300), n=0)
    card_rules(S, ["Where colour is made"], w("where") - 0.1, y=500, size=96, sub="not colour names · not paint")


@shot("F1-AB_board", reverse=True)
def _(S, w):
    night_ground(S, (2000, 300), n=0)
    xs = [960 + (k - 2) * 320 for k in range(5)]
    cards, labels = [], []
    for k, l in enumerate(["FLOWER", "LIGHT", "FLUID", "?", "?"]):
        c = carved_obj(S, f"c{k}", frame_box, (250, 330)); S.land(c, w("where") - 0.2 + 0.08 * k, xs[k], 470, sound=None)
        t = S.words(f"l{k}", l, size=36); S.land(t, w("where") + 0.08 * k, xs[k], 470 + 120, sound=None); cards.append(c); labels.append(t); touch(S, c, t)
        if k: touch(S, cards[k - 1], c)                                      # the row of cards: one set
    g = ger_key(S, 700); pk = S.reink(g, PINK, "ger_pink")
    S.land(pk, w("flower", 296.0) - 0.1, xs[0], 450, s=0.25, sound="set"); S.move(pk, w("flower", 296.0) + 0.05, 0.7, x=960, y=540, s=1.0)
    for c in cards + labels: S._key(c, w("flower", 296.0) + 0.05, travel=False, a=0.0)


@shot("F1-AC_newton", mat=True)
def _(S, w):
    painting(S, "newton", SRC + "paint/wellcome_thornhill_newton_oil.jpg", (170, 170, 2230, 2670), 640, 780, PCX, PCY, w("leans") - 0.1)   # Thornhill, oil (Wellcome V0018004, PDM)
    S.move_in(0.0, 0.9, os.path.join(OUT, "last_F1-AB_board.png"), kind="slide")
    return [(0.0, "But a blue tint only explains colours if we know what colour is."), (w("leans") - 0.1, "Isaac Newton, 1643–1727")]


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


FOOT = {"F0-L_flower": (SRC + "pink_geranium_pexels29703775.mp4", 0.0, False), "F1-N_you": (SRC + "friends_sky_meadow_mixkit36828.mp4", 1.5, False)}   # v4.2: footage printed in key ink (one cut language)

# ---------------------------------------------------------------- render
reverse_ground = os.path.join(OUT, "reverse_ground.jpg")
if not os.path.exists(reverse_ground):
    blank = os.path.join(OUT, "reverse_blank_src.png"); Image.new("RGB", (1920, 1080), WH).save(blank)
    subprocess.run(["python3", "linocut.py", "reverse", blank, reverse_ground, "--quiet", "0:0:1920:200,0:840:1920:1080"], check=True, cwd=os.path.join(LIB, "scripts/assets"))

shown = {"ch0": set(), "ch1": set()}
INTRO = {"F0-F_flower": {"geranium", "dalton_sky"}, "F0-I_empty": {"cone_M"}, "F1-BC_window": {"geranium"}, "F1-EF_flower": {"dalton_sky"}, "F1-V_prism": {"cone_M", "cone_S"}}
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
        S._sid = sid
        if not hasattr(sys.modules[__name__], "_OVERGRAIN"):
            g_ = np.asarray(Image.open(PAPER).convert("L").resize((1920, 1080)), float); g_ = g_ / np.percentile(g_, 90)
            globals()["_OVERGRAIN"] = np.clip(0.93 + 0.07 * g_, 0.88, 1.0)[..., None]
        S.overgrain = _OVERGRAIN
        res = fn(S, w)
        if sid in BG: BG[sid](S)
        if kw.get("mat"): add_shadows(S)
        if kw.get("mat"): S.mat(res or [], hole=HOLE, tint=MAT.get(sid, (None, None))[0], cap_colour=MAT.get(sid, (None, None))[1])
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
                json.dump({"shot": sid, "frac": f, "boxes": boxes, "mirrored_blocks": [e[1] for e in S.spec if e[0] == "block"], "layout": dump_layout(S, tf, kw), "harmony": dict(harmony_record(S, sid, kw), held=held_report(S, math.floor(tf * S.clock + 1e-6) / S.clock if S.clock else tf))},
                          open(os.path.join(OUT, f"still_{sid}_{int(f * 100)}.json"), "w"))
            Image.fromarray(S.frame(t1 - t0 - 0.05, pimg)).save(os.path.join(OUT, f"last_{sid}.png"))
            print("still", sid, flush=True); continue
        clip, ev = S.render(OUT, sid, reverse_ground if kw.get("reverse") else PAPER)
        subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-sseof", "-0.1", "-i", clip, "-frames:v", "1", os.path.join(OUT, f"last_{sid}.png")], check=True)
    plan.append({"sid": sid, "t0": t0, "t1": t1, "clip": clip, "events": [[round(t0 + t, 3), k] for t, k in ev]})
    print(f"{sid}: {t0:.2f}-{t1:.2f}  {os.path.basename(clip)}", flush=True)

if not ONLY:
    json.dump(plan, open(os.path.join(OUT, "plan.json"), "w"), indent=1)
    lst = os.path.join(OUT, "clips.txt"); open(lst, "w").write("".join(f"file '{p['clip']}'\n" for p in plan))
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", os.path.join(OUT, "video.mp4")], check=True)
    print("joined", os.path.join(OUT, "video.mp4"))
