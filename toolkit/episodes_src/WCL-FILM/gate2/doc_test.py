"""WCL-FILM documentary-style test (8 Dec 2026, Sam: "turn this into something like a documentary").
Seven shot types; real material first (paintings in their own colours), our linocut-riso prints only for what no
picture shows. Builds one still per shot for 0:00-2:15 and a frame sheet. Run: python3 doc_test.py OUTDIR"""
import os, re, sys, json
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from scipy.ndimage import gaussian_filter, shift as nshift

HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.abspath(os.path.join(HERE, "..", "..", "..", "library"))
SRC = os.path.join(LIB, "public/assets/sources") + "/"
FONT = {k: os.path.join(LIB, "public/fonts", v) for k, v in {
    "serif": "fraunces-latin-600-normal.woff2", "serif_r": "fraunces-latin-400-normal.woff2",
    "serif_i": "fraunces-latin-400-italic.woff2", "mono": "ibm-plex-mono-latin-500-normal.woff2",
    "fell_i": "im-fell-english-latin-400-italic.woff"}.items()}   # IM Fell English: Dalton's own words only (v6)
sys.path.insert(0, HERE)
import ocr_boxes
W, H = 1920, 1080
F = lambda k, s: ImageFont.truetype(FONT[k], s)

# ---------------------------------------------------------------- the look, as numbers
DARK = (22, 20, 18)                    # the archive ground (documentary black, a touch warm)
CREAM = (238, 230, 212)                # supers and quote text
MARK = (250, 222, 120)                 # the document highlighter (v7: only its mask is used; the mark is a cobalt pencil line)
COBALT = (38, 70, 160)                 # v7 (Sam, 9 Dec 2026: "Pick b"): our marking colour, a cobalt pencil, not a yellow marker
PAPER_RGB = np.array((242, 235, 218), float)
RISO = {"black": (38, 34, 36), "pink": (255, 72, 176), "aqua": (94, 200, 229), "yellow": (255, 226, 0)}   # the three drums + key
OFFSET = {"black": (0, 0), "pink": (3, -2), "aqua": (-2, 3), "yellow": (2, 2)}                       # misregistration, px
PAPER_TEX = np.asarray(Image.open(SRC + "linocut/paper.jpg").convert("L").resize((W, H)), float) / 255
RNG = np.random.default_rng(7)

# the sketch helpers of the film (one candle, one geranium everywhere): taken from the v4.2 generator, not copied
_g = open(os.path.join(HERE, "make_ch0_1_v42.py")).read()
INK, PAPER_TXT, PINK = (30, 23, 18), (239, 230, 210), (235, 127, 172)
_ns = {"np": np, "Image": Image, "ImageDraw": ImageDraw, "INK": INK, "PAPER_TXT": PAPER_TXT, "PINK": PINK,
       "K_": INK + (255,), "P_": PAPER_TXT + (255,)}
for fn in ("_wob", "hatch", "sketch_candle", "sketch_geranium"):
    m = re.search(rf"^def {fn}\(.*?(?=^def |^K_ =|^@shot|\Z)", _g, re.S | re.M); exec(m.group(0), _ns)


# ---------------------------------------------------------------- shared pieces
GRADE_BLACK, GRADE_WHITE, PAPER_WHITE = 16, 240, np.array((242, 234, 216), float)


def grade(im):
    """RULE (archive grade): every archive picture gets the same black point, white point and paper white, so scans from
    different libraries cut together as one film. Colour stays the picture's own (a gentle white balance only)."""
    a = np.asarray(im.convert("RGB"), float); lum = a.mean(-1)
    lo, hi = np.percentile(lum, 0.5), np.percentile(lum, 99.6)
    a = (a - lo) / max(1.0, hi - lo) * (GRADE_WHITE - GRADE_BLACK) + GRADE_BLACK
    wp = np.percentile(a.reshape(-1, 3), 99.0, axis=0)                               # the picture's own white
    a = a * np.clip(PAPER_WHITE / np.maximum(wp, 1), 0.85, 1.15)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def cover(path, box=None, focus=(0.5, 0.5), zoom=1.0, size=(W, H)):
    """an archive picture filling the frame (a documentary never letterboxes its own material)"""
    im = grade(Image.open(path).convert("RGB"))
    if box: im = im.crop(box)
    tw, th = size; s = max(tw / im.width, th / im.height) * zoom
    im = im.resize((int(im.width * s + 1), int(im.height * s + 1)), Image.LANCZOS)
    x = int((im.width - tw) * focus[0]); y = int((im.height - th) * focus[1])
    return im.crop((x, y, x + tw, y + th))


def on_dark(im_rgba, centre, shadow=True):
    """an object, a page or a portrait laid on the archive ground"""
    bg = Image.new("RGB", (W, H), DARK)
    g = (np.asarray(bg, float) * (0.92 + 0.16 * PAPER_TEX[..., None])).clip(0, 255).astype(np.uint8); bg = Image.fromarray(g)
    x, y = int(centre[0] - im_rgba.width / 2), int(centre[1] - im_rgba.height / 2)
    if shadow:
        a = im_rgba.split()[-1].point(lambda v: int(v * 0.55)); sh = Image.new("RGBA", im_rgba.size, (0, 0, 0, 0)); sh.putalpha(a)
        sh = sh.filter(ImageFilter.GaussianBlur(18)); bg.paste(sh, (x + 10, y + 16), sh)
    bg.paste(im_rgba, (x, y), im_rgba); return bg


def vignette(im, k=0.28):
    yy, xx = np.mgrid[:H, :W]; r = np.hypot((xx - W / 2) / (W / 2), (yy - H / 2) / (H / 2))
    a = np.asarray(im, float) * (1 - k * np.clip(r - 0.55, 0, 1) ** 1.5)[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


BAKE = True                                                                          # stills bake text; motion lays it on itself


def lower_third(im, title, sub=None):
    """place / name super: bottom-left, serif title over a mono line, a short rule; a soft dark under it"""
    if not BAKE: return im
    a = np.asarray(im, float); yy = np.arange(H)[:, None]
    a *= (1 - 0.45 * np.clip((yy - 700) / 380, 0, 1))[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    d = ImageDraw.Draw(im); x, y = 110, 912
    d.line((x, y - 80, x + 64, y - 80), fill=CREAM, width=4)
    d.text((x, y - 64), title, font=F("serif", 60), fill=CREAM)
    if sub: d.text((x, y + 12), sub, font=F("mono", 29), fill=CREAM)
    return im


def kind_label(im, text, colour=CREAM):
    """what the viewer is looking at, top-right, always: ENGRAVING · 1834 / PERIOD SCENE / RECONSTRUCTION"""
    if not BAKE: return im
    d = ImageDraw.Draw(im); f = F("mono", 28); w_ = d.textlength(text, font=f)
    if colour == CREAM:                                                                 # a quiet dark tab: legible on any picture or page
        t_ = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(t_).rounded_rectangle((W - 96 - w_ - 16, 58, W - 96 + 16, 110), radius=7, fill=(16, 14, 12, 190))
        im.paste(t_, (0, 0), t_); d = ImageDraw.Draw(im)
    d.text((W - 96 - w_, 66), text, font=f, fill=colour); return im


# ---------------------------------------------------------------- riso: our prints only
_GRAIN = {}


def _grain(seed, k):
    """layer k's grain for a print with this seed: identical to drawing them in order from default_rng(seed)"""
    if (seed, k) not in _GRAIN:
        rng = np.random.default_rng(seed)
        for j in range(max(k + 1, 7)):
            n = gaussian_filter(rng.normal(0, 1, (H, W)), 0.8); n /= n.std()
            low = gaussian_filter(rng.normal(0, 1, (H, W)), 90); low /= (low.std() + 1e-9)
            un = rng.uniform(0, 1, (H, W))
            if (seed, j) not in _GRAIN: _GRAIN[(seed, j)] = (n.astype(np.float32), low.astype(np.float32), un.astype(np.float32))
        while len(_GRAIN) > 30: _GRAIN.pop(next(iter(_GRAIN)))
    return _GRAIN[(seed, k)]


def riso_print(layers, seed=1):
    """layers: [(coverage HxW 0..1, drum)] -> a print on paper: drums overprint (multiply), miss register, carry grain"""
    out = np.ones((H, W, 3))
    for k, (cov, drum) in enumerate(layers):
        c = nshift(cov.astype(float), OFFSET[drum][::-1], order=1, mode="constant")
        if drum != "black":                                                         # v7 (Sam, 9 Dec: "colour spilling outside the border"):
            c = np.maximum(c * np.clip(gaussian_filter((cov > 0.02).astype(float), 0.8) * 2.0, 0, 1), cov * 0.85)   # misregistration stays inside the shape (no spill, no paper sliver)
        n, low, un = _grain(seed, k)                                               # the same grain as before, made once (speed)
        c = np.clip(c * (1 + 0.14 * n + 0.035 * low), 0, 1) * (un > 0.012 * c)
        t = np.array(RISO[drum], float) / 255
        out *= 1 - c[..., None] * (1 - t)[None, None, :]
    paper = PAPER_RGB * (0.93 + 0.09 * PAPER_TEX[..., None])
    return Image.fromarray((paper * out).clip(0, 255).astype(np.uint8))


def canvas():
    return Image.new("L", (W, H), 0)


def cov(im_l):
    return np.asarray(im_l, float) / 255


def split_art(rgba, dark=95):
    """a coloured cut-out -> (key coverage, colour coverage): its darks go to the black drum, its colour to a spot drum"""
    a = np.asarray(rgba, float); al = a[..., 3] / 255; rgb = a[..., :3]
    lum = rgb.mean(-1); sat = (rgb.max(-1) - rgb.min(-1)) / 255
    key = np.clip((dark + 40 - lum) / 80, 0, 1) * al
    col = np.clip(sat * 1.6 + 0.25, 0, 1) * al * (1 - key * 0.6)
    return key, col


def paste_cov(base, arr, x, y):
    """place a coverage array (h,w) into a frame-sized coverage at centre x,y"""
    h, w = arr.shape; x0, y0 = int(x - w / 2), int(y - h / 2)
    xs, ys = max(0, x0), max(0, y0); xe, ye = min(W, x0 + w), min(H, y0 + h)
    base[ys:ye, xs:xe] = np.maximum(base[ys:ye, xs:xe], arr[ys - y0:ye - y0, xs - x0:xe - x0]); return base


def text_cov(text, font, x, y, anchor="mm"):
    m = canvas(); ImageDraw.Draw(m).text((x, y), text, font=font, fill=255, anchor=anchor); return cov(m)


def recon(layers, seed=1, label="RECONSTRUCTION"):
    im = riso_print(layers, seed); return kind_label(im, label)                     # reconstructions live in the dark: cream tab


# ---------------------------------------------------------------- the seven shot types
def PLACE(path, box, title, sub, label, focus=(0.5, 0.5), zoom=1.0):
    im = vignette(cover(path, box, focus, zoom)); im = lower_third(im, title, sub); return kind_label(im, label)


def PAINTING(path, box, label, focus=(0.5, 0.5), zoom=1.0, title=None, sub=None):
    im = vignette(cover(path, box, focus, zoom))
    if title: im = lower_third(im, title, sub)
    return kind_label(im, label)


def PORTRAIT(path, box, title, sub, label, h=1000, x=700):
    im = grade(Image.open(path).convert("RGB"))
    if box: im = im.crop(box)
    s = h / im.height; im = im.resize((int(im.width * s), h), Image.LANCZOS).convert("RGBA")
    # the print's edge fades into the dark, as a documentary lights a framed portrait
    a = np.ones((im.height, im.width)); e = 60
    for k in range(e):
        f_ = k / e; a[k, :] *= f_; a[-k - 1, :] *= f_; a[:, k] *= f_; a[:, -k - 1] *= f_
    im.putalpha(Image.fromarray((a * 255).astype(np.uint8)))
    out = vignette(on_dark(im, (x, H / 2 + 10), shadow=False), 0.35)
    d = ImageDraw.Draw(out); tx = x + im.width / 2 + 90
    if title and BAKE:
        d.line((tx, 450, tx + 64, 450), fill=CREAM, width=4)
        d.text((tx, 468), title, font=F("serif", 74), fill=CREAM); d.text((tx, 566), sub, font=F("mono", 31), fill=CREAM)
    return kind_label(out, label)


def DOCUMENT(path, phrase, label, line_w=1000, crop=None, tilt=-1.2):
    """the real page, close; the camera reads the line the narrator quotes; a highlighter on those words"""
    im = grade(Image.open(path).convert("RGB"))
    if crop: im = im.crop(crop)
    bx, _ = ocr_boxes.boxes(path, phrase) if phrase else ([], 0)
    if crop: bx = [(a - crop[0], b - crop[1], c - crop[0], d - crop[1]) for a, b, c, d in bx]
    hl = Image.new("L", im.size, 0); dh = ImageDraw.Draw(hl)
    for (x0, y0, x1, y1) in bx:
        p = (y1 - y0) * 0.18; dh.rounded_rectangle((x0 - p * 2, y0 - p, x1 + p * 2, y1 + p), radius=int(p * 2), fill=255)
    hl = hl.filter(ImageFilter.GaussianBlur(2))
    a = np.asarray(im, float); m = np.asarray(hl, float)[..., None] / 255
    a = a * (1 - m) + a * (np.array(MARK) / 255) * m                                       # multiply: the ink stays black through it
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    if bx:
        cx = (min(b[0] for b in bx) + max(b[2] for b in bx)) / 2; cy = (min(b[1] for b in bx) + max(b[3] for b in bx)) / 2
        span = max(max(b[2] for b in bx) - min(b[0] for b in bx), im.width * 0.45)
    else:
        cx, cy, span = im.width / 2, im.height / 2, im.width
    s = line_w / span; im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS).convert("RGBA")
    ow, oh = im.size; im = im.rotate(tilt, resample=Image.BICUBIC, expand=True)
    cx, cy = cx * s + (im.width - ow) / 2, cy * s + (im.height - oh) / 2
    out = on_dark(im, (W / 2 + im.width / 2 - cx, H / 2 + 20 + im.height / 2 - cy))
    return kind_label(vignette(out, 0.35), label)


def OBJECT(rgba, label, title=None, sub=None, x=W / 2, y=H / 2):
    out = on_dark(rgba, (x, y)); out = vignette(out, 0.4)
    if title: out = lower_third(out, title, sub)
    return kind_label(out, label)


def tracked(d, xy, text, font, fill, track=0.18):
    """mono caps with letter-spacing, centred"""
    ws = [d.textlength(c, font=font) for c in text]; sp = font.size * track; tot = sum(ws) + sp * (len(text) - 1)
    x = xy[0] - tot / 2
    for c, w_ in zip(text, ws): d.text((x, xy[1]), c, font=font, fill=fill, anchor="lm"); x += w_ + sp


def QUOTE(lines, attrib=None, size=88, italic=False, label=None, kicker=None):
    bg = Image.new("RGB", (W, H), DARK); g = (np.asarray(bg, float) * (0.86 + 0.28 * PAPER_TEX[..., None])).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(g); d = ImageDraw.Draw(im); f = F("serif_i" if italic else "serif", size)
    if not lines: return vignette(im, 0.32)                                       # the card's bare ground: rules and words arrive together
    lh = size * 1.22; top = H / 2 - lh * len(lines) / 2 - (24 if attrib else 0); y = top + lh / 2
    MUTE = (176, 165, 148)
    if kicker: tracked(d, (W / 2, top - 70), kicker, F("mono", 28), MUTE)
    d.line((W / 2 - 36, top - 28, W / 2 + 36, top - 28), fill=CREAM, width=3)
    for l in lines:
        d.text((W / 2, y), l, font=f, fill=CREAM, anchor="mm"); y += lh
    d.line((W / 2 - 36, y - lh / 2 + 34, W / 2 + 36, y - lh / 2 + 34), fill=CREAM, width=3)
    if attrib: tracked(d, (W / 2, y - lh / 2 + 84), attrib, F("mono", 28), MUTE)
    if label: kind_label(im, label)
    return vignette(im, 0.32)


def CHAPTER(num, title, sub):
    return QUOTE([title], attrib=sub, size=96, kicker=num)


# ---------------------------------------------------------------- reconstructions (our prints)
FLOWER = Image.open(SRC + "engr/wellcome_V0044440_pelargonium_three.jpg").convert("RGB").crop((150, 130, 1380, 1225))   # SRC-178, flower 1 (flower 2 below cut away)


def tidy(keep, core_px, close=12, grow=5):
    """a clean cut: the flood mask, limited to the art itself (no paper stains or flecks), holes filled, largest part"""
    from scipy.ndimage import binary_closing, binary_fill_holes, binary_dilation, label
    core = binary_fill_holes(binary_closing(core_px, iterations=close))
    lab, _ = label(core)
    if lab.max(): core = lab == (np.argmax(np.bincount(lab.ravel())[1:]) + 1)
    return keep.astype(bool) & binary_dilation(core, iterations=grow)


def flower_cov(h):
    """the period plate's own flower, separated for print: neutral darks (its engraved line) to the key drum,
    its colour (petal blush and the crimson blotch) to a spot drum"""
    f = np.asarray(FLOWER.resize((int(FLOWER.width * h / FLOWER.height), h), Image.LANCZOS), float)
    bg = np.median(np.concatenate([f[:30, :30].reshape(-1, 3), f[:30, -30:].reshape(-1, 3)]), 0)   # the plate's paper (top corners)
    from scipy.ndimage import label, binary_opening
    lum = f.mean(-1); redness = np.clip((f[..., 0] - f[..., 1]) / 120, 0, 1)
    from scipy.ndimage import binary_dilation
    line = binary_dilation(lum < bg.mean() - 22, iterations=2)                          # the engraved outline closes the flower
    paper = ~line & (np.abs(f - bg).max(-1) < 30)                                      # the plate's paper, reached from its edges
    lab, _ = label(paper); edge = set(np.unique(np.concatenate([lab[0], lab[:, 0], lab[:, -1], lab[-1, int(lab.shape[1] * 0.66):]]))) - {0}    # not the bottom: the cut petal runs off it
    keep = ~np.isin(lab, list(edge))
    lab2, _ = label(keep); big = np.argmax(np.bincount(lab2.ravel())[1:]) + 1; keep = lab2 == big          # flower 1 only
    keep = tidy(keep, (redness > 0.06) | (lum < bg.mean() - 40))
    from scipy.ndimage import binary_dilation as _bd                                # the flower is near-symmetric: its clean left
    cx_ = keep.shape[1] // 2; mir = keep[:, ::-1]                                    # half limits the right, where the plate is stained
    keep[:, cx_:] &= _bd(mir, iterations=2)[:, cx_:]
    hh, ww = keep.shape; yy_, xx_ = np.mgrid[:hh, :ww]                              # v6 review: the plate's crop cuts the lower
    stem = binary_dilation((f[..., 1] > f[..., 0] + 6) & (yy_ > 0.8 * hh), iterations=4)   # petal flat and leaves a stem stub: round the
    band = (np.abs(xx_ - 0.513 * ww) < 0.20 * hh) & (yy_ > 0.86 * hh)                 # petal off and drop the green stem
    circ = np.hypot(xx_ - 0.513 * ww, yy_ - 0.771 * hh) < 0.219 * hh
    keep = keep & ~stem & ~(band & ~circ)
    keep = binary_opening(keep, iterations=2)
    from scipy.ndimage import binary_opening as _bo, label as _lb                 # v7 (Sam, 9 Dec: "Check the area around geranium flower"):
    rr = max(2, int(round(hh * 0.014))); yk, xk = np.mgrid[-rr:rr + 1, -rr:rr + 1]  # no stain shards or spikes on the edge:
    keep = _bo(keep, structure=(xk ** 2 + yk ** 2) <= rr * rr)                    # open with a disc 1.4% of the flower,
    lb_, n_ = _lb(keep); keep = lb_ == (np.argmax(np.bincount(lb_.ravel())[1:]) + 1) if n_ else keep   # keep the flower only,
    keep = gaussian_filter(keep.astype(float), max(1.0, hh * 0.006)) > 0.5       # and smooth the outline
    key = np.clip((120 - lum) / 70, 0, 1) * (redness < 0.35) * keep
    col = np.clip(redness * 1.25 + np.clip((bg.mean() - lum) / 160, 0, 1) * (redness > 0.12), 0, 1) * keep
    global LAST_KEEP; LAST_KEEP = gaussian_filter(keep.astype(float), 0.8)
    return gaussian_filter(key, 0.5), gaussian_filter(col, 0.7)


def R_window():
    k, sc = canvas(), canvas(); dk, ds = ImageDraw.Draw(k), ImageDraw.Draw(sc)
    cx, cy, r = 960, 520, 250
    ds.ellipse((cx - r + 20, cy - r + 20, cx + r - 20, cy - r * 0 + r - 20), fill=255)
    for t in range(3):                                                             # the cut rim, three hand passes
        o = RNG.normal(0, 3, 4); dk.ellipse((cx - r + o[0], cy - r + o[1], cx + r + o[2], cy + r + o[3]), outline=255, width=14)
    dk.line((cx + r * 0.7, cy + r * 0.7, cx + 560, cy + 470), fill=255, width=16)       # forceps
    dk.line((cx + r * 0.78, cy + r * 0.6, cx + 600, cy + 430), fill=255, width=16)
    s = cov(sc); s = s * (0.9 + 0.1 * gaussian_filter(RNG.uniform(0, 1, (H, W)), 6))
    return recon([(s, "pink"), (s * 0.85, "yellow"), (cov(k), "black")], 3)


def R_split():
    key, col = flower_cov(760); h, w = key.shape; half = w // 2
    K = canvas(); K = cov(K); P = cov(canvas()); A = cov(canvas()); x, y = 960, 500
    paste_cov(K, key[:, :half], x - half / 2 - 6, y); paste_cov(K, key[:, half:], x + (w - half) / 2 + 6, y)
    paste_cov(P, col[:, :half], x - half / 2 - 6, y); paste_cov(A, col[:, half:], x + (w - half) / 2 + 6, y)
    f = F("serif_i", 54)
    K = np.maximum(K, text_cov("to you", f, x - half / 2 - 6, 960)); K = np.maximum(K, text_cov("to him", f, x + half / 2 + 6, 960))
    return recon([(P, "pink"), (A, "aqua"), (K, "black")], 5)


def R_day():
    key, col = flower_cov(820); K = paste_cov(cov(canvas()), key, 960, 540); A = paste_cov(cov(canvas()), col, 960, 540)
    return recon([(A, "aqua"), (K, "black")], 9)


def R_jar():
    j = Image.open(SRC + "engr/wellcome_V0007819ER_specimen_jars.jpg").convert("L").crop((700, 665, 905, 1100))   # Fig. 4, an empty jar
    j = j.resize((int(j.width * 1.95), int(j.height * 1.95)), Image.LANCZOS)
    k = np.clip((175 - np.asarray(j, float)) / 90, 0, 1); K = paste_cov(cov(canvas()), k, 960, 500)
    Y = cov(canvas()); m = canvas(); ImageDraw.Draw(m).rectangle((960 - 220, 500 - 150, 960 + 220, 500 + 380), fill=255)
    Y = cov(m) * 0.0; lq = canvas(); ImageDraw.Draw(lq).rectangle((960 - 150, 470, 960 + 150, 890), fill=255); Y = cov(lq) * 0.3
    e = canvas(); de = ImageDraw.Draw(e)                                             # two small remains, drawn plainly
    for (ex, ey, r) in ((920, 640, 34), (1000, 690, 28)):
        de.ellipse((ex - r, ey - r, ex + r, ey + r), outline=255, width=6); de.ellipse((ex - r * 0.35, ey - r * 0.35, ex + r * 0.35, ey + r * 0.35), fill=255)
    K = np.maximum(K, cov(e))
    f = F("mono", 30); K = np.maximum(K, text_cov("J. DALTON  1844", f, 960, 960))
    return recon([(Y, "yellow"), (K, "black")], 11)


def R_suspects():
    K = cov(canvas()); P = cov(canvas()); Yl = cov(canvas()); A = cov(canvas()); m = canvas(); d = ImageDraw.Draw(m)
    xs = [260 + 350 * i for i in range(5)]
    for x in xs: d.rectangle((x - 150, 300, x + 150, 700), outline=255, width=8)
    K = np.maximum(K, cov(m))
    key, col = flower_cov(250); paste_cov(K, key, xs[0], 500); paste_cov(P, col, xs[0], 500)
    r = canvas(); dr = ImageDraw.Draw(r)
    for a in np.linspace(-0.5, 0.5, 7): dr.line((xs[1] - 120, 500, xs[1] + 120 * np.cos(a), 500 + 160 * np.sin(a)), fill=255, width=10)
    Yl = np.maximum(Yl, cov(r))
    e = Image.open(SRC + "eye_section_kirtland_hooper1803_wellcome.jpg").convert("L").crop((0, 0, 2338, 2700)).resize((260, 300))
    paste_cov(K, np.clip((170 - np.asarray(e, float)) / 90, 0, 1), xs[2], 500)
    q = F("serif", 220)
    for x in xs[3:]: K = np.maximum(K, text_cov("?", q, x, 490))
    lf = F("mono", 26)
    for x, t in zip(xs, ["THE FLOWER", "THE LIGHT", "THE FLUID", "", ""]): K = np.maximum(K, text_cov(t, lf, x, 750))
    return recon([(P, "pink"), (Yl, "yellow"), (K, "black")], 13, label="RECONSTRUCTION · THE SUSPECTS")


def R_candle():
    """one print, not a set: the candle and the plant on a dark table edge, warm light from the left"""
    def art(fn, size, seed):
        im = Image.new("RGBA", size, (0, 0, 0, 0)); fn(ImageDraw.Draw(im), size[0], size[1], np.random.default_rng(seed), im); return im
    cd = art(_ns["sketch_candle"], (300, 700), 4); gr = art(_ns["sketch_geranium"], (620, 830), 7)
    K, P, Yl = cov(canvas()), cov(canvas()), cov(canvas())
    for im, x in ((cd, 560), (gr, 1180)):
        a = np.asarray(im, float); al = a[..., 3] / 255; rgb = a[..., :3]
        k = (rgb.mean(-1) < 90) * al; pk = ((rgb[..., 0] > 200) & (rgb[..., 1] < 170)) * al
        y = 900 - im.height / 2; paste_cov(K, k, x, y); paste_cov(P, pk, x, y)
    tb = canvas(); ImageDraw.Draw(tb).rectangle((0, 900, W, H), fill=255); K = np.maximum(K, cov(tb) * 0.82)
    fl = canvas(); ImageDraw.Draw(fl).ellipse((560 - 16, 900 - 700 - 50, 560 + 16, 900 - 700 + 6), fill=255)
    yy, xx = np.mgrid[:H, :W]; glow = np.clip(1 - np.hypot(xx - 560, yy - 230) / 900, 0, 1) ** 1.6 * 0.42
    Yl = np.maximum(glow * (cov(tb) < 0.5), cov(fl)); P = np.maximum(P, cov(fl) * 0.4)
    return recon([(Yl, "yellow"), (P, "pink"), (K, "black")], 17)


# v2 reconstructions (Sam, 8 Dec: the first two looked weak). Rule: a reconstruction is ONE full, lit print built from a
# real period plate (its engraved line is the key drum), framed close, with night or day as a field of ink, never an icon
# floating on empty paper.
def night(glow_xy=None, r=900, k=0.9):
    """the black drum as a night field; a candle opens it into a yellow-lit pool"""
    b = np.full((H, W), k); y_ = np.zeros((H, W))
    if glow_xy:
        yy, xx = np.mgrid[:H, :W]; g = np.clip(1 - np.hypot(xx - glow_xy[0], yy - glow_xy[1]) / r, 0, 1) ** 1.4
        b = b * (1 - 0.92 * g); y_ = 0.85 * g
    return b, y_


def plate_cut(path, box, h, mask=None):
    """a period plate's own drawing: (key from its engraved darks, alpha of the object, rgb)"""
    im = Image.open(path).convert("RGB").crop(box); s = h / im.height; size = (int(im.width * s), h)
    im = im.resize(size, Image.LANCZOS); f = np.asarray(im, float)
    if mask:
        al = np.asarray(Image.open(mask).convert("L").crop(box).resize(size, Image.LANCZOS), float) / 255
    else:
        al = np.ones(f.shape[:2])
    lum = f.mean(-1); key = np.clip((150 - lum) / 90, 0, 1) * al
    return key, al, f


def caption_cut(B, text, y=1000, size=28):
    """RULE: every reconstruction says what it shows, printed in the paper (cut out of the ink field), mono caps, low centre"""
    return np.clip(B - text_cov(text, F("mono", size), 960, y) * 0.92, 0, 1)


def R_window2(scarlet=True):
    """the front of the eye from the 1809 anatomy plate, huge in the dark; its centre is the cut window, scarlet behind"""
    key, al, f = plate_cut(SRC + "engr/wellcome_V0008056EB_eye_seven_figures.jpg", (1580, 1230, 2140, 1790), 860)
    h, w = key.shape; yy, xx = np.mgrid[:h, :w]; rr = np.hypot(xx - w / 2, yy - h / 2)
    disc = (rr < w * 0.47).astype(float); win = (rr < w * 0.17).astype(float)
    win = gaussian_filter(win, 1.2)
    B, Y = night(); A = np.zeros((H, W))
    D = paste_cov(np.zeros((H, W)), disc, 960, 540); WN = paste_cov(np.zeros((H, W)), win, 960, 540)
    K = paste_cov(np.zeros((H, W)), key * disc * (1 - win), 960, 540)
    B = B * (1 - D)                                                                  # the eye is paper in the night
    edge = paste_cov(np.zeros((H, W)), np.clip(1 - np.abs(rr - w * 0.17) / 5, 0, 1), 960, 540)   # the cut rim
    if not scarlet: WN = WN * 0
    B = caption_cut(B, "HIS EYE, THE BACK CUT AWAY: A WINDOW", y=995)
    return recon([(B, "black"), (WN, "pink"), (WN * 0.9, "yellow"), (np.maximum(K, edge), "black")], 21)


def R_candle2():
    """night by one candle: the geranium from the 1840s plate big and close, lit from the left; the candlestick a
    silhouette in its own light"""
    fx, fy = 560, 300
    B, Y = night((fx, fy), 1150, 0.9)
    key, al, f = plate_cut(SRC + "engr/wellcome_V0044747_pelargonium_the_baron.jpg", (60, 40, 1560, 1900), 860,
                           SRC + "engr/wellcome_V0044747_pelargonium_the_baron_mask.png")
    red = np.clip((f[..., 0] - f[..., 1]) / 110, 0, 1) * al
    green = np.clip((f[..., 1] - f[..., 0] + 10) / 60, 0, 1) * al
    key = key * (red < 0.3)
    px, py = 1240, 940 - 430 + 10                                                   # the plant stands on the table
    AL = paste_cov(np.zeros((H, W)), al, px, py); B = B * (1 - AL)
    P = paste_cov(np.zeros((H, W)), red, px, py)
    G = paste_cov(np.zeros((H, W)), green * 0.75, px, py)
    K = paste_cov(np.zeros((H, W)), key, px, py)
    yy, xx = np.mgrid[:H, :W]; shade = np.clip((xx - 1050) / 650, 0, 1) * AL        # the side away from the flame
    K = np.maximum(K, shade * 0.45 * (np.random.default_rng(3).uniform(0, 1, (H, W)) > 0.5))
    cs = Image.open(SRC + "engr/met_candlestick_brass_1700s_126269_mask.png").convert("L")
    bb = cs.getbbox(); cs = cs.crop(bb); s = 560 / cs.height; cs = cs.resize((int(cs.width * s), 560))
    c = np.asarray(cs, float) / 255; cand = np.zeros((H, W)); paste_cov(cand, c, fx, 940 - 280)
    wax = canvas(); ImageDraw.Draw(wax).rectangle((fx - 26, fy + 20, fx + 26, 940 - 545), fill=255)
    WX = cov(wax); B = np.maximum(B * (1 - WX), cand * 0.95); B = B * (1 - WX)
    fl = canvas(); ImageDraw.Draw(fl).ellipse((fx - 18, fy - 48, fx + 18, fy + 16), fill=255); FL = gaussian_filter(cov(fl), 2)
    Y = np.maximum(Y, FL) + G * 0.9; A = G
    tb = canvas(); ImageDraw.Draw(tb).rectangle((0, 940, W, H), fill=255); TB = cov(tb)
    B = np.maximum(B, TB * 0.95)
    return recon([(B, "black"), (np.clip(Y, 0, 1), "yellow"), (A, "aqua"), (np.maximum(P, FL * 0.35), "pink"), (K, "black")], 23)


# v3 reconstructions (Sam, 8 Dec: "do 1 to 4"). RULE: every reconstruction lives in the film's dark world. The black drum
# prints the field (night), and the subject is the paper left bare and lit, carrying its own drums. Day is a dimmer field
# with yellow in it, never bare cream. Every object is cut from a period plate, so all things in one print share one line.
def field(kind="night", glow=None, r=1000):
    yy, xx = np.mgrid[:H, :W]
    b = np.full((H, W), 0.9 if kind == "night" else 0.42); y_ = np.zeros((H, W)) if kind == "night" else np.full((H, W), 0.38)
    if glow:
        g = np.clip(1 - np.hypot(xx - glow[0], yy - glow[1]) / r, 0, 1) ** 1.4; b = b * (1 - 0.9 * g); y_ = np.maximum(y_, 0.8 * g)
    return b, y_


def cutout(f, edges="tlr", tol=30, close=2, keep_largest=True):
    """a period plate's object, cut from its paper: flood the paper from the given edges, stopped by the engraved line"""
    from scipy.ndimage import label, binary_dilation
    bg = np.median(np.concatenate([f[:12, :12].reshape(-1, 3), f[:12, -12:].reshape(-1, 3)]), 0); lum = f.mean(-1)
    line = binary_dilation(lum < bg.mean() - 22, iterations=close)
    paper = ~line & (np.abs(f - bg).max(-1) < tol)
    lab, _ = label(paper); E = []
    if "t" in edges: E.append(lab[0])
    if "b" in edges: E.append(lab[-1])
    if "l" in edges: E.append(lab[:, 0])
    if "r" in edges: E.append(lab[:, -1])
    keep = ~np.isin(lab, list(set(np.unique(np.concatenate(E))) - {0}))
    if keep_largest:
        lab2, _ = label(keep); keep = lab2 == (np.argmax(np.bincount(lab2.ravel())[1:]) + 1)
    return gaussian_filter(keep.astype(float), 0.8), np.clip((bg.mean() - 20 - lum) / 90, 0, 1)


def load(path, box, h):
    im = Image.open(path).convert("RGB").crop(box); s = h / im.height
    return np.asarray(im.resize((int(im.width * s), h), Image.LANCZOS), float)


def put(dst, arr, x, y):
    return paste_cov(dst, arr, x, y)


def R_split3(stage=9):
    key, col = flower_cov(760); keep = LAST_KEEP; h, w = key.shape; half = w // 2; x, y = 960, 470
    Z = lambda: np.zeros((H, W))
    B, _ = field("night"); AL, K, P, A = Z(), Z(), Z(), Z()
    for arr, dst in ((keep, AL), (key, K)):
        put(dst, arr[:, :half], x - half / 2 - 8, y); put(dst, arr[:, half:], x + (w - half) / 2 + 8, y)
    put(P, col[:, :half], x - half / 2 - 8, y); put(A, col[:, half:], x + (w - half) / 2 + 8, y)
    lb = np.maximum(text_cov("to you", F("serif_i", 56), x - half / 2 - 8, 950), text_cov("to him", F("serif_i", 56), x + half / 2 + 8, 950))
    if stage < 3: lb = lb * 0
    if stage < 2: A, P = A * 0, P + 0                                                 # stage 1: both halves pink
    if stage == 1: P = np.maximum(P, put(np.zeros((H, W)), col[:, half:], x + (w - half) / 2 + 8, y))
    if stage < 1: P = P * 0
    B = np.clip(B * (1 - AL) - lb * 0.9, 0, 1)                                       # the words are paper, cut out of the night
    return recon([(B, "black"), (P, "pink"), (A, "aqua"), (K, "black")], 5)


def R_day3(on=True):
    key, col = flower_cov(820); keep = LAST_KEEP
    B, Y = field("day"); AL = put(np.zeros((H, W)), keep, 960, 540)
    B = B * (1 - AL); Y = Y * (1 - AL); B = caption_cut(B, "THE SAME FLOWER BY DAY, AS HE SAW IT", y=995)
    return recon([(B, "black"), (Y, "yellow"), (put(np.zeros((H, W)), col, 960, 540) * (1 if on else 0), "aqua"), (put(np.zeros((H, W)), key, 960, 540), "black")], 9)


def iris(hpx):
    f = load(SRC + "engr/wellcome_V0008056EB_eye_seven_figures.jpg", (1580, 1230, 2140, 1790), hpx)
    yy, xx = np.mgrid[:hpx, :f.shape[1]]; d = (np.hypot(xx - f.shape[1] / 2, yy - hpx / 2) < f.shape[1] * 0.47).astype(float)
    return gaussian_filter(d, 0.8), np.clip((150 - f.mean(-1)) / 90, 0, 1) * d


def R_jar3(dry=False, caption=True):
    """his jar: the empty period jar (Fig. 4), lit in the dark; two small eye remains (the 1809 plate's own eye, small)
    in pale-yellow fluid (Henry 1854: the vitreous humour 'of a pale yellow colour').
    dry=True (9 Dec 2026, reviewer: Ransome kept them "dried, in air, not in any fluid"; fragments survive): no fluid,
    a few small dark dried fragments on the jar's floor. caption=False leaves the printed name off (a label carries it)."""
    f = load(SRC + "engr/wellcome_V0007819ER_specimen_jars.jpg", (716, 770, 905, 1100), 700)
    al, key = cutout(f, "tlrb"); al = gaussian_filter(tidy(al > 0.5, key > 0.35, close=8, grow=3).astype(float), 0.8); x, y = 960, 470
    B, _ = field("night", glow=(960, 330), r=700); AL = put(np.zeros((H, W)), al, x, y); B = B * (1 - AL)
    K = put(np.zeros((H, W)), key * al, x, y)
    Y = np.zeros((H, W)); lq = canvas(); ImageDraw.Draw(lq).rectangle((x - 150, y - 40, x + 150, y + 380), fill=255); Y = cov(lq) * 0.32 * (AL > 0.5)
    if dry:
        Y = np.zeros((H, W)); fr_ = canvas(); dfr = ImageDraw.Draw(fr_); rng_ = np.random.default_rng(7)
        for k in range(9):
            cx, cy = x - 95 + rng_.uniform(0, 190), y + 315 + rng_.uniform(-18, 14); r_ = rng_.uniform(16, 34)
            dfr.polygon([(cx + r_ * np.cos(a_) * rng_.uniform(0.6, 1.2), cy + 0.6 * r_ * np.sin(a_) * rng_.uniform(0.6, 1.2)) for a_ in np.linspace(0, 2 * np.pi, 7)[:-1]], fill=255)
        K = np.maximum(K, cov(fr_) * 0.7 * (AL > 0.5)); Y = np.maximum(Y, gaussian_filter(cov(fr_), 2) * 0.8 * (AL > 0.5)); PD = gaussian_filter(cov(fr_), 2) * 0.4 * (AL > 0.5)   # v9 review: dull amber-brown, dried tissue (not lemon pills)
    else:
        for (ex, ey, s) in ((930, 560, 96), (1010, 640, 78)):
            dsk, ik = iris(s); m = put(np.zeros((H, W)), dsk, ex, ey); Y = Y * (1 - m); K = np.maximum(K * (1 - m), put(np.zeros((H, W)), ik, ex, ey))
    for txt, fnt, yy_ in ((("The remains of John Dalton\u2019s eyes", F("serif", 52), 930), ("KEPT IN A JAR SINCE 1844", F("mono", 28), 995)) if caption else ()):
        B = np.clip(B - text_cov(txt, fnt, x, yy_) * 0.95, 0, 1)                   # named in print: the viewer must know what this is
    return recon([(B, "black"), (Y, "yellow")] + ([(PD, "pink")] if dry else []) + [(K, "black")], 11)


def R_suspects3(n=5):
    Z = lambda: np.zeros((H, W)); B, _ = field("night"); K, P, Yl = Z(), Z(), Z()
    xs = [260 + 350 * i for i in range(5)]; card = canvas(); dc = ImageDraw.Draw(card); fr = canvas(); df = ImageDraw.Draw(fr)
    for x in xs[:n]: dc.rectangle((x - 150, 280, x + 150, 720), fill=255); df.rectangle((x - 150, 280, x + 150, 720), outline=255, width=6)
    B = B * (1 - cov(card)); K = np.maximum(K, cov(fr))
    key, col = flower_cov(250); keep = LAST_KEEP; put(K, key, xs[0], 480); put(P, col, xs[0], 480)
    r = canvas(); dr = ImageDraw.Draw(r)
    for a in np.linspace(-0.5, 0.5, 7): dr.line((xs[1] - 110, 480, xs[1] + 120 * np.cos(a), 480 + 150 * np.sin(a)), fill=255, width=10)
    Yl = np.maximum(Yl, cov(r))
    e = load(SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", (0, 0, 2338, 2700), 300)
    put(K, np.clip((170 - e.mean(-1)) / 90, 0, 1), xs[2], 480)
    for x in xs[3:]: K = np.maximum(K, text_cov("?", F("serif", 220), x, 470))
    for x, t in zip(xs, ["THE FLOWER", "THE LIGHT", "THE FLUID", "", ""]): K = np.maximum(K, text_cov(t, F("mono", 28), x, 680))
    vis = np.zeros((H, W))
    if n: vis[:, :xs[n - 1] + 160] = 1                                                               # cards printed so far (one per spoken suspect)
    K, P, Yl = K * vis, P * vis, Yl * vis; B = np.maximum(B, cov(card) * 0.9 * (1 - vis))
    return recon([(B, "black"), (P, "pink"), (Yl, "yellow"), (K, "black")], 13, label="RECONSTRUCTION · THE SUSPECTS")


def R_candle3(flick=1.0):
    """night by one candle, every object from a period plate: the candlestick with its snuffers (Wellcome V0039265) and the
    geranium (V0044747), both lit paper in the dark, on one table line; light from the left"""
    fx, base = -40, 930
    B, Y = field("night", glow=(fx, 420), r=1500 * flick)
    AL = np.zeros((H, W)); K = np.zeros((H, W)); WX = np.zeros((H, W)); FL = np.zeros((H, W))   # the candle is off-frame: only its light
    g = load(SRC + "engr/wellcome_V0044747_pelargonium_the_baron.jpg", (60, 40, 1560, 1900), 880)
    gm = np.asarray(Image.open(SRC + "engr/wellcome_V0044747_pelargonium_the_baron_mask.png").convert("L").crop((60, 40, 1560, 1900)).resize((g.shape[1], 880)), float) / 255
    red = np.clip((g[..., 0] - g[..., 1]) / 110, 0, 1) * gm; green = np.clip((g[..., 1] - g[..., 0] + 10) / 60, 0, 1) * gm
    gk = np.clip((150 - g.mean(-1)) / 90, 0, 1) * gm * (red < 0.3)
    px, py = 1060, base - 440
    GM = put(np.zeros((H, W)), gm, px, py); AL = np.maximum(AL, GM)
    P = put(np.zeros((H, W)), red, px, py); G = put(np.zeros((H, W)), green * 0.7, px, py); K = np.maximum(K, put(np.zeros((H, W)), gk, px, py))
    yy, xx = np.mgrid[:H, :W]; shade = np.clip((xx - 1000) / 500, 0, 1) * GM * 0.4       # the far side of the plant, away from the flame
    tb = canvas(); ImageDraw.Draw(tb).rectangle((0, base, W, H), fill=255); TB = cov(tb)
    edge = canvas(); ImageDraw.Draw(edge).line((0, base, W, base), fill=255, width=5)
    B = np.maximum(B * (1 - AL) * (1 - WX) + shade, TB * 0.93); B = caption_cut(B, "A GERANIUM BY CANDLELIGHT", y=985)
    Y = np.maximum(Y * (1 - TB), FL) + G * 0.9
    return recon([(B, "black"), (np.clip(Y, 0, 1), "yellow"), (G, "aqua"), (np.maximum(P, FL * 0.3), "pink"), (np.maximum(K, cov(edge) * 0.6), "black")], 23)


def R_red(on=True):
    """by the candle, the same flower 'astonishingly changed' to what he calls red: pink and yellow overprinted, warm light"""
    key, col = flower_cov(820); keep = LAST_KEEP
    B, Y = field("night", glow=(-40, 300), r=1500); AL = put(np.zeros((H, W)), keep, 1060, 540); B = B * (1 - AL); Y = Y * (1 - AL)
    C = put(np.zeros((H, W)), col, 1060, 540) * (1 if on else 0); B = caption_cut(B, "BY CANDLE, AS HE SAW IT", y=995)
    return recon([(B, "black"), (np.clip(Y + C * 0.95, 0, 1), "yellow"), (C, "pink"), (put(np.zeros((H, W)), key, 1060, 540), "black")], 37)


def R_olo(on=True):
    """2025: the colour 'olo'. A screen cannot show it, so the print shows the nearest blue-green our drums make, and says so;
    the paper's own words beneath (Fong et al., Science Advances 2025: 'blue-green of unprecedented saturation')"""
    B, _ = field("night"); sw = canvas(); ImageDraw.Draw(sw).rectangle((960 - 330, 110, 960 + 330, 740), fill=255); S_ = cov(sw)
    B = B * (1 - S_)
    t1 = text_cov("\u201cblue-green of unprecedented saturation\u201d", F("serif_i", 50), 960, 840)
    t2 = text_cov("THE NEAREST A SCREEN CAN GET", F("mono", 26), 960, 915)
    B = np.clip(B - t1 - t2 * 0.85, 0, 1)
    if not on: S_ = S_ * 0
    return recon([(B, "black"), (S_, "aqua"), (S_, "aqua"), (S_ * 0.16, "yellow")], 29, label="RECONSTRUCTION · AN APPROXIMATION")   # aqua twice: as deep a blue-green as the drums go


MAP = SRC + "bowen1760_cumberland_westmorland.jpg"; KENDAL_XY = (1990, 3812)


def MAPSHOT(where, ring=1.0, zoom=1.0, label="BOWEN, MAP OF CUMBERLAND & WESTMORLAND · 1760", title=None, sub=None):
    """RULE (through-line): one period map carries the film's journey. Each return pushes to the next place and draws its
    ring (and later the route) in the highlighter's yellow; earlier rings stay."""
    im = grade(Image.open(MAP).convert("RGB")); x, y = where; vw = 1500 / zoom; vh = vw * 9 / 16
    c = im.crop((int(x - vw / 2), int(y - vh / 2), int(x + vw / 2), int(y + vh / 2))).resize((W, H), Image.LANCZOS)
    if ring > 0:
        m = Image.new("L", (W, H), 0); d = ImageDraw.Draw(m); s_ = W / vw
        cx, cy = (KENDAL_XY[0] - (x - vw / 2)) * s_, (KENDAL_XY[1] - (y - vh / 2)) * s_; r = 95 * s_ / 1.28
        pts = [(cx + r * np.cos(t) * (1 + 0.04 * np.sin(3 * t)), cy + r * 0.8 * np.sin(t)) for t in np.linspace(-2.0, -2.0 + 2 * np.pi * 1.06 * ring, 90)]
        d.line(pts, fill=255, width=int(12 * s_ / 1.28) + 6, joint="curve"); mm = np.asarray(m.filter(ImageFilter.GaussianBlur(2)), float)[..., None] / 255
        a = np.asarray(c, float); c = Image.fromarray((a * (1 - mm) + a * (np.array(COBALT) / 255) * mm).clip(0, 255).astype(np.uint8))
    c = vignette(c)
    if title: c = lower_third(c, title, sub)
    return kind_label(c, label)


import functools


@functools.lru_cache(None)
def _compare_layers():
    key, col = flower_cov(470); keep = LAST_KEEP; Z = lambda: np.zeros((H, W)); AL, K, P = Z(), Z(), Z(); AL3, K3, P3 = Z(), Z(), Z()
    for x in (400, 960):
        put(AL, keep, x, 470); put(K, key, x, 470); put(P, col, x, 470)
    put(AL3, keep, 1520, 470); put(K3, key, 1520, 470); put(P3, col, 1520, 470)
    lb = np.maximum(text_cov("by day", F("serif_i", 50), 400, 830), text_cov("by candle", F("serif_i", 50), 960, 830))
    lb = np.maximum(lb, text_cov("WHAT HIS FRIENDS SEE", F("mono", 28), 680, 905))
    lb3 = np.maximum(text_cov("Jonathan, by candle", F("serif_i", 50), 1520, 830), text_cov("WHAT HIS BROTHER SEES", F("mono", 28), 1520, 905))
    return AL, K, P, lb, AL3, K3, P3, lb3


def R_compare(u3=0.0):
    """TEMPLATE 'compare': what his friends see: the same pink flower by day and by candle (no change); v6 review: a third
    flower prints in (u3) on 'Jonathan': his brother's, by candle, red as John's"""
    AL, K, P, lb, AL3, K3, P3, lb3 = _compare_layers(); B, _ = field("night")
    B = np.clip(B * (1 - AL) * (1 - AL3 * u3) - lb * 0.9 - lb3 * 0.9 * u3, 0, 1)
    return recon([(B, "black"), (P, "pink"), (P3 * u3, "pink"), (P3 * u3 * 0.85, "yellow"), (K, "black"), (K3 * u3, "black")], 31)


EYE_MODEL = SRC + "eye_model_wellcome_cutout_full.png"


# ---------------------------------------------------------------- the sequence, 0:00-2:15
E = SRC + "engr/"; PNT = SRC + "paint/"
SEQ = [
    (0.0, "Archive", "A surgeon cuts the back off a dead man's eye.",
     lambda: PLACE(SRC + "eye_section_kirtland_hooper1803_wellcome.jpg", (150, 250, 2250, 1500), "Manchester, July 1844", "THE EYES OF THE DEAD MAN", "ENGRAVING · KIRTLAND, 1803", (0.5, 0.4))),
    (3.4, "Reconstruction", "Now it's a little window. He holds it up, and looks through it, at something scarlet.", R_window2),
    (10.0, "Document", "The dead man asked him to.",
     lambda: DOCUMENT(SRC + "henry1854_p25.jpg", "in conformity with his strongly expressed wish", "HENRY, MEMOIRS OF DALTON · 1854", 1100)),
    (12.3, "Quote card", "Make your guess. Does the scarlet still look scarlet to him?",
     lambda: QUOTE(["Does the scarlet", "still look scarlet to him?"], kicker="MAKE YOUR GUESS")),
    (19.1, "Portrait", "The dead man is John Dalton.",
     lambda: PORTRAIT(SRC + "dalton_turner1834.jpg", None, "John Dalton", "1766 – 1844", "MEZZOTINT · C. TURNER, 1834")),
    (21.6, "Reconstruction", "To him, a pink flower looked almost sky-blue by day.", R_split3),
    (27.3, "Object", "So badly that he gave his eyes to science to find out.",
     lambda: OBJECT(Image.open(EYE_MODEL).convert("RGBA").crop((206, 81, 1920, 1278)).resize((1371, 958)), "A MODEL OF AN EYE · WELLCOME COLLECTION")),
    (31.5, "Reconstruction", "He never found out. But his eyes held the real answer ... for about 150 years.", R_jar3),
    (40.2, "Reconstruction", "... a blue-green so saturated that the five people who saw it called it unprecedented.",
     R_olo),
    (49.8, "Quote card", "Where the colour you see, right now, on this screen, is actually made.",
     lambda: QUOTE(["Where is the colour you see", "actually made?"], kicker="THE QUESTION")),
    (57.9, "Diagram", "We'll test five suspects. The flower. The light. The fluid inside the eye. And two more.", R_suspects3),
    (67.9, "Painting", "It starts with a flower.",
     lambda: PAINTING(E + "wellcome_V0044440_pelargonium_three.jpg", (100, 150, 2025, 2500), "PELARGONIUMS · COLOURED ENGRAVING, 1830s", (0.5, 0.25))),
    (69.5, "Chapter card", "(chapter 1)", lambda: CHAPTER("CHAPTER 1", "The flower that changed colour", "KENDAL · 1792")),
    (71.9, "Map", "So, here's the story. Kendal, in the north of England.",
     lambda: MAPSHOT((1990, 3700), 1.0, 1.0)),
    (75.0, "Place", "An autumn evening, seventeen ninety-two.",
     lambda: PLACE(E + "allom1833_kendal_from_the_castle_rose_ia.jpg", None, "Kendal, Westmorland", "AUTUMN 1792", "ENGRAVING · KENDAL FROM THE CASTLE, 1833", (0.5, 0.55))),
    (79.1, "Portrait", "A young teacher named John Dalton is looking at a flower by candlelight.",
     lambda: PORTRAIT(E + "wellcome_V0006489_dalton_worthington_after_allen_1814.jpg", (250, 200, 1550, 1700), "", "", "ENGRAVING · AFTER J. ALLEN, 1814", x=960)),
    (83.0, "Reconstruction", "A geranium. Nothing rare.", R_candle3),
    (88.2, "Painting", "He's a Quaker, and Quakers keep things plain.",
     lambda: PAINTING(E + "met744469_quakers_meeting_1809.jpg", (60, 60, 2340, 1720), "QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809")),
    (92.0, "Document", "Plain clothes, plain words.",
     lambda: DOCUMENT(SRC + "quaker_advices1802_p130_plainness_ia.jpg", "all extravagancy in colour and fashion", "QUAKER ADVICES · 1802", 1300)),
    (96.0, "Document", "For more than fifty years, he'll keep a diary of the weather.",
     lambda: DOCUMENT(SRC + "henry1854_p199.jpg", "added the word day, which was the last word that was traced by his tremulous pen", "HENRY, MEMOIRS OF DALTON · 1854 · HIS LAST ENTRY", 1150, tilt=0.6)),
    (103.6, "Reconstruction", "By day, this flower has always looked to him almost exactly sky-blue.", R_day3),
    (108.6, "Document", "In his own words, it is 'astonishingly changed'.",
     lambda: DOCUMENT(SRC + "dalton1798_p30.jpg", "it was astonishingly changed", "DALTON, MEMOIRS OF THE LIT. & PHIL. · 1798", 1250)),
    (115.17, "Reconstruction", "It's now what he calls red.", R_red),
    (117.8, "Painting", "He takes it for granted that everyone will see the same change. So he asks around.",
     lambda: PAINTING(PNT + "cma543981_zoffany_dutton_family_1772.jpg", (1300, 900, 3100, 2000), "PERIOD SCENE · ZOFFANY, 1772", (0.5, 0.4))),
    (123.0, "Quote card", "So who's right about this flower?", lambda: QUOTE(["So who's right", "about this flower?"])),
    (125.4, "Reconstruction", "His friends say it looks much the same by candle as by day.",
     R_compare),
    (131.6, "Quote card", "His brother, Jonathan ... 'saw it in the same light as myself'.",
     lambda: QUOTE(["\u201c\u2026 except my brother who saw it", "in the same light as myself.\u201d"], "JOHN DALTON \u00b7 1798", size=76, italic=True)),
]

if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); only = set(sys.argv[2:]); meta = []
    for i, (t, kind, line, fn) in enumerate(SEQ):
        name = f"D{i:02d}"
        if not only or name in only:
            fn().save(os.path.join(out, f"{name}.jpg"), quality=92)
        meta.append({"id": name, "t": t, "kind": kind, "line": line})
    json.dump(meta, open(os.path.join(out, "doc_seq.json"), "w"), indent=1)


# AI images are the last resort and are always printed through the riso drums (WCL_FILM_HARMONY: "AI images: last resort")
AI_SPOTS = {   # story colours only: (drum, kind, params) in 1920x1080 plate coordinates
    "dalton_candle_v41.png": [("yellow", "glow", (1280, 310, 650, 0.75)), ("pink", "box", (1060, 330, 1240, 470, 0.9))],
    "friends_v41.png": [("yellow", "glow", (920, 790, 520, 0.7)), ("pink", "box", (690, 290, 900, 470, 0.95))],
    "surgeon_v41.png": [("yellow", "glow", (260, 470, 900, 0.55))],   # daylight from the window, from the left (H5)
}


def ai_riso(name, seed=41):
    """an AI plate -> a riso print: luminance to the key drum, story colours as spot drums, misregistered and grained"""
    im = cover(SRC + "ai/" + name, None); a = np.asarray(im, float).mean(-1)
    K = np.clip((205 - a) / 150, 0, 1) ** 1.1
    yy, xx = np.mgrid[:H, :W]; layers = []
    for drum, kind, p in AI_SPOTS.get(name, []):
        if kind == "glow":
            cx, cy, r, k = p; c = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1) ** 1.5 * k
        else:
            x0, y0, x1, y1, k = p; m = np.zeros((H, W)); m[y0:y1, x0:x1] = 1; dense = gaussian_filter(K, 7) > 0.16   # only where the plate's own lines are dense (petals), never the bare wall
            c = gaussian_filter(m * dense, 3) * (a > 150) * k
        layers.append((c, drum))
    boxes = [gaussian_filter(np.pad(np.ones((p[3] - p[1], p[2] - p[0])), ((p[1], H - p[3]), (p[0], W - p[2]))), 25) for d_, k_, p in AI_SPOTS.get(name, []) if k_ == "box"]
    if boxes:                                                                       # v6 review: no candle-yellow over the pink flower
        hole = np.clip(np.maximum.reduce(boxes) * 1.6, 0, 1); layers = [(c * (1 - hole) if d == "yellow" else c, d) for c, d in layers]
    return riso_print(layers + [(K, "black")], seed)


# ---------------------------------------------------------------- animated diagram: the path of colour (Sam: "Bring in these improvements", 3)
PATH_XY = {"light": 250, "flower": (560, 470), "eye": (1090, 470), "retina": (1400, 470), "brain": (1640, 470)}


import functools


@functools.lru_cache(None)
def _flower_300():
    key, col = flower_cov(300); return key, col, LAST_KEEP


@functools.lru_cache(None)
def _eye_sketch():
    """a rough cut eye section (sketch rule): cornea to the left, lens, the round body of fluid, the nerve leaving right.
    returns (lit outline lines, fluid disc, lens key line)"""
    o = canvas(); d = ImageDraw.Draw(o); fl = canvas(); df = ImageDraw.Draw(fl); ln = canvas(); dl = ImageDraw.Draw(ln)
    cx, cy = PATH_XY["eye"]; r = 175
    d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=10)
    d.arc((cx - r - 52, cy - 105, cx - r + 70, cy + 105), 100, 260, fill=255, width=8)         # cornea bulge
    d.line((cx + r - 4, cy + 10, cx + r + 70, cy + 34, cx + r + 120, cy + 30), fill=255, width=12, joint="curve")   # nerve stub
    df.ellipse((cx - r + 10, cy - r + 10, cx + r - 10, cy + r - 10), fill=255)
    dl.ellipse((cx - r + 28, cy - 62, cx - r + 92, cy + 62), outline=255, width=7)              # lens
    for a in np.linspace(-1.1, 1.1, 9):                                                          # a few hatch cuts on the wall
        dl.line((cx + (r - 14) * np.cos(a), cy + (r - 14) * np.sin(a), cx + (r - 32) * np.cos(a), cy + (r - 32) * np.sin(a)), fill=255, width=4)
    return cov(o), cov(fl), cov(ln)


def R_path(p, numbers=False):                                      # v8 (Sam, 10 Dec): no suspect numbers anywhere (2 before 1 read as an error)
    """p: progress 0..1 per beat: flower, light, fluid, q4, q5 (each suspect prints as it is named).
    Everything in the dark is lit paper cut out of the night ink (the reconstruction rule); the light travels from the
    candle (off-frame, left) to the flower, then as the flower's pink light into the eye and on, further in."""
    Z = lambda: np.zeros((H, W)); g = lambda k: float(np.clip(p.get(k, 0), 0, 1))
    B, Yg = field("night", glow=(-60, 470), r=700 * (0.35 + 0.65 * g("light")))
    K, P, Yl, A_, LIT = Z(), Z(), Z(), Z(), Z(); fx, fy = PATH_XY["flower"]
    ex, ey = PATH_XY["eye"]; rx, ry = PATH_XY["retina"]; bx, by = PATH_XY["brain"]
    def ray(colour, x0, y0, x1, y1, u, w=9, dash=False):
        if u <= 0: return
        r = canvas(); d = ImageDraw.Draw(r); n = 26
        for i in range(n):
            a, b = i / n, (i + (0.55 if dash else 1)) / n
            if a >= u: break
            b = min(b, u); d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=255, width=w)
        c = cov(r); np.maximum(LIT, c, out=LIT); np.maximum(colour, c * 0.85, out=colour)
    for dy in (-60, 0, 60): ray(Yl, 40, fy + dy * 1.5, fx - 125, fy + dy * 0.45, g("light") * 2)        # candlelight reaches the flower
    ray(P, fx + 125, fy, ex - 235, ey, g("light") * 2 - 1, 11)                                            # the flower's light travels on
    if g("fluid"):
        eo, ef, el = _eye_sketch(); f_ = g("fluid")
        LIT = np.maximum(LIT, np.maximum(eo, ef) * f_); A_ = ef * 0.5 * f_; K = np.maximum(K, el * f_)
        ray(P, ex - 235, ey, ex + 160, ey, g("q4") * 1.6, 9, dash=True)                                  # ... through the eye
        ray(P, ex + 180, ey, rx - 70, ry, g("q4") * 1.6 - 0.6, 7, dash=True)
    if g("q5"): ray(Yl, rx + 70, ry, bx - 80, by, g("q5"), 7, dash=True)
    for k, (x, y), sz in (("q4", (rx, ry), 170), ("q5", (bx, by), 210)):
        if g(k): LIT = np.maximum(LIT, text_cov("?", F("serif", sz), x, y - 10) * g(k))
    if g("flower"):
        key, col, keep = _flower_300(); m = Z(); put(m, keep, fx, fy)
        LIT = np.maximum(LIT, m * g("flower")); put(K, key * g("flower"), fx, fy); put(P, col * g("flower"), fx, fy)
    labels = [("flower", "THE FLOWER", fx), ("light", "THE LIGHT", PATH_XY["light"]), ("fluid", "THE FLUID", ex), ("q4", "FURTHER IN", rx), ("q5", "FURTHER STILL", bx)]
    for i, (k, t, x) in enumerate(labels):
        if g(k): LIT = np.maximum(LIT, np.maximum(text_cov(str(i + 1), F("mono", 30), x, 752) if numbers else 0, text_cov(t, F("mono", 28), x, 796)) * g(k))   # numbers=False: v3 review, "2 THE LIGHT" before "1 THE FLOWER" read as an error
    B = B * (1 - LIT)
    return recon([(B, "black"), (Yg, "yellow"), (Yl, "yellow"), (A_, "aqua"), (P, "pink"), (K, "black")], 13, label="RECONSTRUCTION · THE SUSPECTS")


# ---------------------------------------------------------------- the chapter card: a print run (Sam, 8 Dec: "Bring in these improvements", 7)
NUM_WORD = {1: "ONE", 2: "TWO", 3: "THREE", 4: "FOUR", 5: "FIVE", 6: "SIX", 7: "SEVEN", 8: "EIGHT", 9: "NINE"}


@functools.lru_cache(None)
def _chapter_layers(n, title, sub, subject_h=640):
    """static coverages of a chapter card: aqua numeral, pink subject colour, black key (subject line + type)"""
    A_ = text_cov(str(n), F("serif", 700), 560, 500)
    K = np.zeros((H, W)); P = np.zeros((H, W))
    key, col, keep = (lambda r: (r[0], r[1], LAST_KEEP))(flower_cov(subject_h))
    put(K, key, 1390, 540); put(P, col, 1390, 540)
    words = title.split(); half = (len(words) + 1) // 2; l1, l2 = " ".join(words[:half]), " ".join(words[half:])
    for txt, y, f in ((f"CHAPTER {NUM_WORD.get(n, n)}", 360, F("mono", 30)), (l1, 470, F("serif", 92)), (l2, 580, F("serif", 92)), (sub, 690, F("mono", 30))):
        K = np.maximum(K, text_cov(txt, f, 250, y, anchor="lm"))
    return A_, P, K


def CHAPTER_PRINT(n, title, sub, passes):
    """passes: {'aqua': u, 'pink': u, 'black': u} each 0..1 -- a drum prints in as u rises (the sheet settles into register)"""
    A_, P, K = _chapter_layers(n, title, sub); layers = []
    for cov_, drum in ((A_, "aqua"), (P, "pink"), (K, "black")):
        u = float(np.clip(passes.get(drum, 0), 0, 1))
        if u <= 0: continue
        dx = int(round(26 * (1 - u) ** 2))                          # the sheet slides the last few px into register
        layers.append((np.roll(cov_, dx, axis=1) * min(1.0, u * 1.6), drum))
    return vignette(riso_print(layers, 23), 0.18)


# ================================================================ 2:22-5:13 (Sam, 9 Dec 2026: "Complete the first 5 mins of the documentary")
def ease(u):
    u = min(1.0, max(0.0, u)); return u * u * (3 - 2 * u)


def _rgba(path, h, mask=None, box=None):
    im = Image.open(path).convert("RGBA")
    if mask:
        m = Image.open(mask); im.putalpha(m.split()[-1] if m.mode in ("RGBA", "LA") else m.convert("L"))
    if box: im = im.crop(box)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)


def _ground():
    bg = Image.new("RGB", (W, H), DARK); return Image.fromarray((np.asarray(bg, float) * (0.92 + 0.16 * PAPER_TEX[..., None])).clip(0, 255).astype(np.uint8))


def _lay(bg, im, centre):
    x, y = int(centre[0] - im.width / 2), int(centre[1] - im.height / 2)
    a = im.split()[-1].point(lambda v: int(v * 0.55)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); sh.putalpha(a)
    sh = sh.filter(ImageFilter.GaussianBlur(18)); bg.paste(sh, (x + 10, y + 16), sh); bg.paste(im, (x, y), im); return bg


def seen_as(im, colour, k=1.0):
    """a reconstruction of what a colour-blind eye reports: the object's own light and shade, carried in one colour
    (Dalton's 'dark' or 'drab'); k blends from the object's own colours (0) to the reported colour (1)"""
    a = np.asarray(im, float); lum = (a[..., :3] @ [0.3, 0.55, 0.15]) / 255
    rec = np.clip((0.35 + 0.9 * lum)[..., None] * np.array(colour, float), 0, 255)
    out = a.copy(); out[..., :3] = a[..., :3] * (1 - k) + rec * k; return Image.fromarray(out.clip(0, 255).astype(np.uint8), "RGBA")


DRAB, CHERRY = (92, 80, 58), (190, 28, 34)


def tab_caption(im, text, y=968):
    """D13: a reconstruction says what it shows, on its own paper tab (the same tab as the AI plates)"""
    d = ImageDraw.Draw(im); f = F("mono", 28); w_ = d.textlength(text, font=f)
    d.rounded_rectangle((W / 2 - w_ / 2 - 18, y, W / 2 + w_ / 2 + 18, y + 46), radius=6, fill=(236, 228, 210)); d.text((W / 2 - w_ / 2, y + 6), text, font=f, fill=(40, 34, 30))
    return im


def word_under(im, text, x, y, size=34, italic=True):
    d = ImageDraw.Draw(im); d.text((x, y), text, font=F("serif_i" if italic else "mono", size), fill=CREAM, anchor="mm"); return im


STOCK = (SRC + "period_stockings_flat.jpg", SRC + "period_stockings_flat_mask.png")


def R_stockings(mode, k=1.0):
    """'drab': the stockings as John saw them (k: from their own colour to his); 'compare': to his mother / to John and Jonathan"""
    if mode == "drab":                                                              # v6 review: cherry red first, then his drab
        st = _rgba(STOCK[0], 620, STOCK[1]); a = np.asarray(seen_as(st, CHERRY, 1.0), float) * (1 - k) + np.asarray(seen_as(st, DRAB, 1.0), float) * k
        bg = _lay(_ground(), Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA"), (960, 500))
        return kind_label(tab_caption(vignette(bg, 0.4), "THE STOCKINGS, AS JOHN SAW THEM" if k >= 0.5 else "A PAIR OF CHERRY-RED STOCKINGS"), "RECONSTRUCTION")
    st = _rgba(STOCK[0], 420, STOCK[1]); bg = _ground()
    bg = _lay(bg, seen_as(st, CHERRY, 1.0), (520, 470)); bg = _lay(bg, seen_as(st, DRAB, 1.0), (1400, 470))
    word_under(bg, "to his mother", 520, 760, 50); word_under(bg, "to John and Jonathan", 1400, 760, 50)
    return kind_label(tab_caption(vignette(bg, 0.4), "THE SAME PAIR OF STOCKINGS"), "RECONSTRUCTION")


LEAF, WAX = SRC + "leaf_unsplash_1591495746097_cutout.png", SRC + "sealingwax_petrik_cutout.png"


def R_leafwax(u_leaf, u_wax, k=0.0, cap="A GREEN LEAF AND RED SEALING WAX"):
    """his example: the face of a laurel leaf 'a good match' to red sealing wax. Real photos in their own colours; k -> both
    carried in one drab (to him, a match)"""
    bg = _ground(); lf = _rgba(LEAF, 520); wx = _rgba(WAX, 470)
    if k > 0: lf, wx = seen_as(lf, DRAB, k), seen_as(wx, DRAB, k)
    if u_leaf > 0: lf.putalpha(lf.split()[-1].point(lambda v: int(v * u_leaf))); bg = _lay(bg, lf, (620, 480))
    if u_wax > 0: wx.putalpha(wx.split()[-1].point(lambda v: int(v * u_wax))); bg = _lay(bg, wx, (1320, 480))
    return kind_label(tab_caption(vignette(bg, 0.4), cap), "RECONSTRUCTION")


CHERRIES = SRC + "engr/cma380086_brookshaw_cherries_1812.jpg"
BLUE_GLASS = np.array([0.30, 0.30, 1.0])                                   # what a blue glass passes (a real filter's multiply)


def R_blueglass(u, close=False, lab=1.0):
    """the 1812 cherries plate in its own colours; a pane of blue glass slides over it (a real multiply), so the reds and
    the greens both go dull and alike"""
    box = (1450, 2350, 2350, 2860) if close else (620, 2270, 2345, 3175)
    pl = np.asarray(cover(CHERRIES, box), float)
    yy, xx = np.mgrid[:H, :W]
    if close:                                                                 # left half clear, right half through the glass
        m = np.clip((xx - (960 - 3)) / 6, 0, 1) * ease(u)
    else:
        cx = -420 + (960 + 420) * ease(u); m = np.clip((400 - np.hypot(xx - cx, yy - 540)) / 4, 0, 1)
    filt = pl * BLUE_GLASS[None, None, :] * 1.18
    out = pl * (1 - m[..., None]) + filt * m[..., None]
    if not close:                                                             # the glass's own edge
        rim = np.clip(1 - np.abs(np.hypot(xx - cx, yy - 540) - 400) / 3, 0, 1); out = out * (1 - 0.5 * rim[..., None]) + 230 * 0.5 * rim[..., None]
    im = vignette(Image.fromarray(out.clip(0, 255).astype(np.uint8)), 0.25)
    if close and lab > 0:
        wl = word_under(word_under(im.copy(), "without", 480, 900, 46), "through blue glass", 1440, 900, 46); im = Image.blend(im, wl, min(1.0, lab))
    return kind_label(tab_caption(im, "REDS AND GREENS, DULLER AND ALIKE" if close else "THE 1812 CHERRIES, THROUGH BLUE GLASS"), "RECONSTRUCTION")


def _man(d, x, y, s=1.0):
    d.ellipse((x - 9 * s, y - 30 * s, x + 9 * s, y - 12 * s), fill=255)
    d.rounded_rectangle((x - 15 * s, y - 9 * s, x + 15 * s, y + 26 * s), radius=int(9 * s), fill=255)


def R_grid8(u, u8):
    """about 8 in 100 men: a 10x10 grid of small cut figures prints in row by row (u), then 8 of them print in pink (u8)"""
    B, _ = field("night"); P = np.zeros((H, W)); Y = np.zeros((H, W)); LIT = np.zeros((H, W))
    eight = {7, 19, 26, 43, 58, 61, 84, 95}
    for k in range(100):
        if k >= u * 100: break
        r, c = divmod(k, 10); x, y = 250 + c * 92, 135 + r * 80
        m = canvas(); _man(ImageDraw.Draw(m), x, y, 1.35); mc = cov(m); LIT = np.maximum(LIT, mc)
        if k in eight: P = np.maximum(P, mc * u8); Y = np.maximum(Y, mc * u8 * 0.55)
    t = np.maximum.reduce([text_cov("ABOUT", F("mono", 30), 1450, 330), text_cov("8 in 100", F("serif", 130), 1450, 450),
                           text_cov("MEN OF EUROPEAN DESCENT", F("mono", 28), 1450, 570)]) * u8
    LIT = np.maximum(LIT, t); B = B * (1 - LIT)
    B = caption_cut(B, "TROUBLE TELLING CERTAIN REDS AND GREENS APART", y=930)
    return recon([(B, "black"), (Y, "yellow"), (P, "pink")], 51)


def R_names(us):
    """the same names as everyone else: grass, cherries, sky; each swatch prints on its word (drum mixes)"""
    B, _ = field("night"); LIT = np.zeros((H, W)); A_, P, Y = np.zeros((H, W)), np.zeros((H, W)), np.zeros((H, W))
    spec = [("grass", 480, {"aqua": 0.95, "yellow": 0.9}), ("cherries", 960, {"pink": 1.0, "yellow": 0.75}), ("sky", 1440, {"aqua": 0.75})]
    for (word, x, mix), u in zip(spec, us):
        if u <= 0: continue
        sw = canvas(); ImageDraw.Draw(sw).rectangle((x - 170, 250, x + 170, 590), fill=255); s_ = cov(sw) * u
        LIT = np.maximum(LIT, np.maximum(s_, text_cov(word, F("serif_i", 70), x, 690) * u))
        A_ += s_ * mix.get("aqua", 0); P += s_ * mix.get("pink", 0); Y += s_ * mix.get("yellow", 0)
    B = caption_cut(B * (1 - LIT), "THE SAME COLOUR NAMES AS EVERYONE ELSE", y=900)
    return recon([(B, "black"), (np.clip(Y, 0, 1), "yellow"), (np.clip(A_, 0, 1), "aqua"), (np.clip(P, 0, 1), "pink")], 53)


_SPEC = [(0.00, 1.0, 0.0, 0.9), (0.16, 0.55, 0.0, 1.0), (0.33, 0.0, 0.0, 1.0), (0.50, 0.0, 0.9, 0.8), (0.70, 0.35, 1.0, 0.0), (0.86, 0.35, 1.0, 0.0), (1.0, 0.65, 0.85, 0.0)]   # (x, pink, aqua, yellow)


def R_spectrum(k):
    """the prism's band: to you (top) and as he describes it (bottom): the red end 'little more than a shade, or defect of
    light', then orange, yellow and green 'one colour'; k fades the lower band from yours to his"""
    B, _ = field("night"); xs = np.linspace(0, 1, 1400); LIT = np.zeros((H, W)); D = {d: np.zeros((H, W)) for d in ("pink", "aqua", "yellow", "black")}
    stops = np.array(_SPEC)
    mix = {d: np.interp(xs, stops[:, 0], stops[:, i + 1]) for i, d in enumerate(("pink", "aqua", "yellow"))}
    his = {"pink": mix["pink"].copy(), "aqua": mix["aqua"].copy(), "yellow": mix["yellow"].copy()}; dark = np.zeros(1400)
    r = xs < 0.2; dark[r] = 0.85 * (1 - xs[r] / 0.2) ** 0.5; his["pink"][r] *= 0.2
    g = (xs >= 0.12) & (xs < 0.62); his["pink"][g] = 0.12; his["aqua"][g] = 0.18; his["yellow"][g] = 0.75
    for y0, src, kk in ((300, mix, 0.0), (620, his, k)):
        band = np.zeros((H, W)); band[y0:y0 + 170, 260:1660] = 1; LIT = np.maximum(LIT, band)
        for d in ("pink", "aqua", "yellow"):
            row = mix[d] * (1 - kk) + src[d] * kk; D[d][y0:y0 + 170, 260:1660] = row[None, :]
        if y0 == 620: D["black"][y0:y0 + 170, 260:1660] = (dark * kk)[None, :]
    lab = np.maximum(text_cov("to you", F("serif_i", 46), 960, 250), text_cov("to Dalton", F("serif_i", 46), 960, 570))
    B = caption_cut(B * (1 - LIT) - lab * 0.9, "A PRISM'S BAND OF COLOURS, AS HE DESCRIBED IT", y=900)
    return recon([(np.clip(B, 0, 1), "black"), (D["yellow"], "yellow"), (D["aqua"], "aqua"), (D["pink"], "pink"), (D["black"] * 0.9, "black")], 57)


def R_eye(fl, hi, tint, close=False):
    """the eye is not hollow: lit paper outlines in the night; fl fills its clear fluids, hi rings the big clear jelly,
    tint makes the jelly blue (Dalton's guess)"""
    cx, cy, r = (1010, 520, 400) if close else (900, 500, 290); B, _ = field("night")
    o, j, ln, fr = canvas(), canvas(), canvas(), canvas(); do, dj, dl, df = (ImageDraw.Draw(x) for x in (o, j, ln, fr))
    do.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=11)
    do.arc((cx - r - 0.3 * r, cy - 0.6 * r, cx - r + 0.4 * r, cy + 0.6 * r), 100, 260, fill=255, width=9)
    do.line((cx + r - 4, cy + 12, cx + r + 0.4 * r, cy + 40, cx + r + 0.62 * r, cy + 34), fill=255, width=14, joint="curve")
    dl.ellipse((cx - r + 0.16 * r, cy - 0.36 * r, cx - r + 0.52 * r, cy + 0.36 * r), fill=255)                 # lens
    df.chord((cx - r - 0.3 * r + 6, cy - 0.58 * r, cx - r + 0.4 * r, cy + 0.58 * r), 100, 260, fill=255)      # the front fluid
    dj.ellipse((cx - r + 0.5 * r, cy - r + 14, cx + r - 14, cy + r - 14), fill=255)                          # the big clear jelly
    O, J, LN, FR = cov(o), cov(j), cov(ln), cov(fr)
    LIT = np.maximum.reduce([O, LN * fl, FR * fl, J * fl]); B = B * (1 - LIT)
    A_ = (J + FR) * 0.16 * fl + J * 0.85 * tint; P = J * 0.35 * tint
    Yr = np.zeros((H, W))
    if hi > 0:
        rr = canvas(); ImageDraw.Draw(rr).ellipse((cx - r + 0.5 * r - 14, cy - r, cx + r, cy + r), outline=255, width=12); Yr = cov(rr) * hi
    lx = cx + r + 60; labs = []
    if fl > 0 and not close: labs.append(text_cov("CLEAR FLUIDS", F("mono", 30), cx - r - 40, cy + r + 70) * fl)
    if hi > 0 and not close: labs.append(text_cov("THE CLEAR JELLY", F("mono", 30), cx + 0.25 * r, cy + r + 70) * hi)
    if labs: B = np.clip(B - np.maximum.reduce(labs) * 0.9, 0, 1)
    if close:                                                                         # v6 review: the caption says what is shown
        s_ = ease((tint - 0.3) / 0.4); B = caption_cut(B, "THE CLEAR JELLY", y=1000) * (1 - s_) + caption_cut(B, "HIS GUESS: THE JELLY IS TINTED BLUE", y=1000) * s_
    else: B = caption_cut(B, "YOUR EYE, FILLED WITH CLEAR FLUIDS", y=1000)
    return recon([(B, "black"), (np.clip(Yr, 0, 1), "yellow"), (np.clip(A_, 0, 1), "aqua"), (np.clip(P, 0, 1), "pink")], 59)


# ================================================================ v6 devices (Sam, 9 Dec 2026: "Let's do 1,3,4,5,6,7,8, and 10")
# DALTON VISION: what a deuteranope sees (Dalton's DNA, Hunt et al., Science 1995: deuteranope), Machado, Oliveira &
# Fernandes 2009 simulation matrix at severity 1.0, applied in linear RGB. Always labelled as a simulation.
MACHADO_DEUTAN = np.array([[0.367322, 0.860646, -0.227968], [0.280085, 0.672501, 0.047413], [-0.011820, 0.042940, 0.968881]])


def _lin(a): return np.where(a <= 0.04045, a / 12.92, ((a + 0.055) / 1.055) ** 2.4)
def _srgb(a): return np.where(a <= 0.0031308, a * 12.92, 1.055 * np.clip(a, 0, None) ** (1 / 2.4) - 0.055)


def dalton_vision(im):
    a = _lin(np.asarray(im.convert("RGB"), float) / 255) @ MACHADO_DEUTAN.T
    return Image.fromarray((_srgb(np.clip(a, 0, 1)) * 255).clip(0, 255).astype(np.uint8))


def dv_wipe(im, u, dv=None, keep=True):
    """the Dalton-vision wipe: a cream line crosses left to right; behind it (left) the world as Dalton saw it.
    u: 0..1 position of the line; dv: precomputed dalton_vision(im) (else computed)"""
    if u <= 0: return im
    dv = dv or dalton_vision(im); x = int(round(-6 + (W + 12) * u))
    a, b = np.asarray(im, float), np.asarray(dv, float); m = (np.arange(W)[None, :, None] < x)
    out = np.where(m, b, a); out[:, max(0, x - 2):max(0, min(W, x + 2))] = (242, 234, 216)   # 14 Dec: x<-2 sliced to [:-3] and painted the whole frame cream (4:23 flash)
    o = Image.fromarray(out.astype(np.uint8))
    if 0 < x < W:                                                                    # the tab rides on the line
        d = ImageDraw.Draw(o); f = F("mono", 26); t = "DALTON VISION · A SIMULATION"; tw = d.textlength(t, font=f)
        tx = min(max(x - tw - 30, 40), W - tw - 60)
        d.rounded_rectangle((tx, 172, tx + tw + 24, 212), radius=5, fill=(242, 234, 216)); d.text((tx + 12, 178), t, font=f, fill=(40, 34, 30))
    elif keep:                                                                       # v7: after the first use the tab rides the line only
        d = ImageDraw.Draw(o); f = F("mono", 26); t = "DALTON VISION · A SIMULATION"; tw = d.textlength(t, font=f)
        d.rounded_rectangle((W - tw - 120, 172, W - 96, 212), radius=5, fill=(242, 234, 216)); d.text((W - tw - 108, 178), t, font=f, fill=(40, 34, 30))
    return o


# ANIMATED ENGRAVINGS (v6, Sam's point 3): a part of a real plate is cut loose and moves a little; what it uncovers is
# filled from the plate's own paper (inpaint). Small moves only: the picture breathes, it does not perform.
import cv2 as _cv2
GLASS_ARM = [(626, 388), (738, 388), (782, 596), (796, 700), (800, 770), (704, 790), (676, 724), (620, 584)]
GLASS_PIVOT = (752, 782)
_CLEAN = {}


def anim_part(plate, poly, pivot, angle, dy=0.0):
    """rotate the polygon's part of the plate by angle (deg) about pivot, lift it dy px; fill the gap from the paper"""
    a = np.asarray(plate.convert("RGB")); m = np.zeros(a.shape[:2], np.uint8); _cv2.fillPoly(m, [np.array(poly, np.int32)], 255)
    M = _cv2.getRotationMatrix2D(pivot, angle, 1.0); M[1, 2] += dy
    part = _cv2.warpAffine(a, M, (W, H), flags=_cv2.INTER_LINEAR); mm = _cv2.warpAffine(m, M, (W, H))
    key = (tuple(map(tuple, poly)), a.shape)
    if key not in _CLEAN:                                                            # the plate with the part removed (once)
        _CLEAN[key] = _cv2.inpaint(a, _cv2.dilate(m, np.ones((9, 9), np.uint8)), 9, _cv2.INPAINT_TELEA)
    base = np.where((m > 0)[..., None], _CLEAN[key], a)
    k = _cv2.GaussianBlur(mm, (5, 5), 0)[..., None] / 255.0
    return Image.fromarray((base * (1 - k) + part * k).astype(np.uint8))


BEAM = ((499, -11), (1393, 333), 105)                        # v6 review: re-measured for the tighter crop (no plate margins)                         # Newton's room: the beam's centre line and half-width (px)
_RNG = np.random.default_rng(7); _MOTES = _RNG.uniform(0, 1, (46, 3))


def anim_beam(plate, t):
    """the light in the Newton plate shimmers a little and dust drifts down it"""
    a = np.asarray(plate.convert("RGB"), float); (x0, y0), (x1, y1), hw = BEAM
    yy, xx = np.mgrid[:H, :W]; dx, dy = x1 - x0, y1 - y0; L = np.hypot(dx, dy)
    s = ((xx - x0) * dx + (yy - y0) * dy) / L; dist = np.abs((xx - x0) * dy - (yy - y0) * dx) / L
    band = np.clip(1 - dist / hw, 0, 1) ** 1.5 * (s > 0) * (s < L)
    shimmer = 1 + 0.07 * np.sin(2 * np.pi * (0.35 * t - s / 520)) 
    a = a * (1 + ((shimmer - 1) * band)[..., None]) + 10 * band[..., None] * (0.5 + 0.5 * np.sin(1.3 * t))
    for u, v, ph in _MOTES:
        p = (u + 0.035 * t) % 1.0; q = (v - 0.5) * 1.4
        cx = x0 + dx * p - dy / L * hw * q; cy = y0 + dy * p + dx / L * hw * q
        al = 0.55 * (0.5 + 0.5 * np.sin(2 * np.pi * (ph + 0.6 * t)))
        r0 = int(cy), int(cx)
        if 2 <= r0[0] < H - 2 and 2 <= r0[1] < W - 2: a[r0[0] - 1:r0[0] + 2, r0[1] - 1:r0[1] + 2] += 70 * al
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def candle_flicker(im, t, cx, cy, r=620, k=0.10):
    """a candle's light breathes: two slow, out-of-step waves (never a strobe)"""
    a = np.asarray(im, float); yy, xx = np.mgrid[:H, :W]; g = np.clip(1 - np.hypot(xx - cx, yy - cy) / r, 0, 1) ** 1.6
    f = 0.6 * np.sin(2 * np.pi * 1.7 * t) + 0.4 * np.sin(2 * np.pi * 2.9 * t + 1.3)
    return Image.fromarray((a * (1 + k * f * g[..., None])).clip(0, 255).astype(np.uint8))


def anim_bend(plate, poly, pivot, angle, y_top, y_fixed):
    """a soft bend instead of a rigid cut: the part turns by angle about pivot at full strength above y_top, fading to
    nothing at y_fixed (a wrist bends; the sleeve stays). No holes, no seams."""
    a = np.asarray(plate.convert("RGB")); m = np.zeros(a.shape[:2], np.uint8); _cv2.fillPoly(m, [np.array(poly, np.int32)], 255)
    soft = _cv2.GaussianBlur(_cv2.dilate(m, np.ones((15, 15), np.uint8)), (31, 31), 0).astype(np.float32) / 255
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    ramp = np.clip((y_fixed - yy) / max(1, y_fixed - y_top), 0, 1) ** 1.2; w = soft * ramp
    th = np.deg2rad(-angle); c, s_ = np.cos(th), np.sin(th); px, py = pivot           # inverse rotation for the source map
    sx = px + (xx - px) * c - (yy - py) * s_; sy = py + (xx - px) * s_ + (yy - py) * c
    mx = xx + w * (sx - xx); my = yy + w * (sy - yy)
    return Image.fromarray(_cv2.remap(a, mx.astype(np.float32), my.astype(np.float32), _cv2.INTER_LINEAR, borderMode=_cv2.BORDER_REFLECT))


# MOVING WORDS (v6, point 7): a card's words arrive one by one as they are spoken; the rules arrive with the first word,
# the attribution after the last. Dalton's own words are set in IM Fell English (period type); ours in Fraunces.
def QUOTE_WORDS(lines, reveal, attrib=None, size=88, font="serif", kicker=None, attrib_u=0.0):
    """reveal: one value 0..1 per word (reading order); a word rises 10 px as it fades in"""
    bg = Image.new("RGB", (W, H), DARK); g = (np.asarray(bg, float) * (0.86 + 0.28 * PAPER_TEX[..., None])).clip(0, 255).astype(np.uint8)
    im = Image.fromarray(g).convert("RGBA"); ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ov); f = F(font, size)
    lh = size * 1.22; top = H / 2 - lh * len(lines) / 2 - (24 if attrib else 0); y = top + lh / 2; MUTE = (176, 165, 148)
    u0 = reveal[0] if reveal else 0.0; k = 0
    if kicker: tracked(d, (W / 2, top - 70), kicker, F("mono", 28), MUTE + (int(255 * u0),))
    d.line((W / 2 - 36, top - 28, W / 2 + 36, top - 28), fill=CREAM + (int(255 * u0),), width=3)
    sp = f.getlength(" ")
    for l in lines:
        ws = l.split(" "); lw = f.getlength(l); x = W / 2 - lw / 2
        for wd in ws:
            u = reveal[k] if k < len(reveal) else 1.0; k += 1
            if u > 0: d.text((x, y + 10 * (1 - u)), wd, font=f, fill=CREAM + (int(255 * u),), anchor="lm")
            x += f.getlength(wd) + sp
        y += lh
    d.line((W / 2 - 36, y - lh / 2 + 34, W / 2 + 36, y - lh / 2 + 34), fill=CREAM + (int(255 * u0),), width=3)
    if attrib and attrib_u > 0: tracked(d, (W / 2, y - lh / 2 + 84), attrib, F("mono", 28), MUTE + (int(255 * attrib_u),))
    im.alpha_composite(ov); return vignette(im.convert("RGB"), 0.32)


# ================================================================ v7 (Sam, 9 Dec 2026: "Do 4,5,6,8 and 9 too in addition to the above")
CHERRY_CUT = SRC + "cherry_brookshaw1812_cutout.png"                       # Brookshaw, Pomona Britannica, 1812 (CMA, CC0)
MADDER = (172, 30, 36)                                                     # a period madder red


def dyed(im, base, k_tex=3.0):
    """recolour a real object to a dye, keeping its own knit and folds (texture from its own light, no edge halo)"""
    a = np.asarray(im, float); al = a[..., 3] / 255; lum = (a[..., :3] @ [0.3, 0.55, 0.15]) / 255
    m = lum[al > 0.5].mean() if (al > 0.5).any() else 0.5; lf = lum * al + m * (1 - al)
    hp = lf - gaussian_filter(lf, 6); lo = gaussian_filter(lf, 40); lo = (lo - lo.mean()) / (lo.std() + 1e-6)
    s = np.clip(0.88 + 0.04 * lo + k_tex * hp, 0.6, 1.12)[..., None]
    return Image.fromarray(np.concatenate([np.clip(np.array(base, float) * s, 0, 255), a[..., 3:]], -1).astype(np.uint8), "RGBA")


@functools.lru_cache(None)
def _stock_build_layers():
    """the dyed stockings on the archive ground, and the 1812 cherry (cropped to itself) to arrive beside them"""
    st = dyed(_rgba(STOCK[0], 600, STOCK[1]), MADDER); base = _lay(_ground(), st, (760, 470))
    c = Image.open(CHERRY_CUT); c = c.crop(c.split()[-1].getbbox()); c = c.resize((int(c.width * 330 / c.height), 330), Image.LANCZOS)
    return vignette(base, 0.4).convert("RGB"), c


def STOCK_BUILD(t, T_):
    """one held build (channels hold a ground 10-35 s and add a thing every 2-5 s). t: seconds into the shot; T_: dict of
    times (seconds into the shot): dv0 (wipe back to true colour), cherry, dv1 (both sons: dark), split (back to the middle),
    plus label windows. Returns the frame and the Dalton-vision line position."""
    base, ch = _stock_build_layers(); im = base.copy()
    uc = ease((t - T_["cherry"]) / 0.6)
    if uc > 0:
        c = ch.copy(); c.putalpha(c.split()[-1].point(lambda v: int(v * uc))); im = _lay(im, c, (1580, 490 - 30 * (1 - uc)))
    if t < T_["dv0"]: x = W + 10
    elif t < T_["dv1"]: x = (W + 10) * (1 - ease((t - T_["dv0"]) / 1.1))
    elif t < T_["split"]: x = (W + 10) * ease((t - T_["dv1"]) / 1.1)
    else: x = (W + 10) - (W + 10 - 770) * ease((t - T_["split"]) / 0.9)
    if x > 0:
        a, b = np.asarray(im, float), np.asarray(dalton_vision(im), float); m = (np.arange(W)[None, :, None] < x)
        o = np.where(m, b, a)
        if 0 < x < W: o[:, max(0, int(x) - 2):min(W, int(x) + 2)] = (242, 234, 216)
        im = Image.fromarray(o.astype(np.uint8))
        d = ImageDraw.Draw(im); f = F("mono", 26); tx = "DALTON VISION · A SIMULATION"; tw = d.textlength(tx, font=f)
        d.rounded_rectangle((W - tw - 120, 172, W - 96, 212), radius=5, fill=(242, 234, 216)); d.text((W - tw - 108, 178), tx, font=f, fill=(40, 34, 30))
    return im
