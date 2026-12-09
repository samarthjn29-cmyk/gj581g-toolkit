"""WCL-FILM chapters 2-3 (A hole in the shutter, The eye at the window): the science diagrams, 9 Dec 2026.
Every one follows the film's diagram rule (styles/WCL_FILM_HARMONY_RULES.md, "Animated diagrams for the science"):
lit paper cut out of the night ink, the four riso drums only (key, pink, aqua, yellow), parts print on the words that
name them, a printed caption (D13), sketch rule (rough cut outlines, detail only on the story's subject).
Each function takes progress values 0..1 and returns a finished print (PIL RGB)."""
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import doc_test as T

W, H = T.W, T.H
Z = lambda: np.zeros((H, W))
cl = lambda u: float(np.clip(u, 0, 1))
_SPEC = np.array(T._SPEC)                                   # spectrum stops: (x, pink, aqua, yellow), red end at x=0


def spec_rgb(x):
    """drum coverages (pink, aqua, yellow) for a spectrum position 0 (red) .. 1 (violet)"""
    return tuple(float(np.interp(x, _SPEC[:, 0], _SPEC[:, i + 1])) for i in range(3))


def draw(fn):
    c = T.canvas(); fn(ImageDraw.Draw(c)); return T.cov(c)


def ray_cov(x0, y0, x1, y1, u, w=9, dash=False):
    if u <= 0: return Z()
    def f(d):
        n = 30
        for i in range(n):
            a, b = i / n, (i + (0.55 if dash else 1)) / n
            if a >= u: break
            b = min(b, u); d.line((x0 + (x1 - x0) * a, y0 + (y1 - y0) * a, x0 + (x1 - x0) * b, y0 + (y1 - y0) * b), fill=255, width=w)
    return draw(f)


def label_cut(B, text, x, y, size=28, u=1.0):
    return np.clip(B - T.text_cov(text, T.F("mono", size), x, y) * 0.92 * u, 0, 1)


def prism_cov(cx, cy, s=150, fill=False):
    pts = [(cx, cy - s), (cx - s * 0.9, cy + s * 0.6), (cx + s * 0.9, cy + s * 0.6)]
    return draw(lambda d: d.polygon(pts, fill=255) if fill else d.line(pts + [pts[0]], fill=255, width=10, joint="curve"))


def finish(B, layers, caption, seed, label="RECONSTRUCTION"):
    B = T.caption_cut(np.clip(B, 0, 1), caption, y=1000)
    return T.recon([(B, "black")] + [(np.clip(c, 0, 1), d) for c, d in layers], seed, label=label)


def fan(P, A, Y, x0, y0, x1, ys, us, w=12, n=7):
    """the colour fan from a point to a line of targets (red at ys[0] .. violet at ys[1]); us: progress.
    Returns the rays' coverage: they are lit paper (add it to LIT), coloured by the drums"""
    lit = Z()
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); yt = ys[0] + (ys[1] - ys[0]) * x
        r = ray_cov(x0, y0, x1, yt, us, w)
        P += r * p; A += r * a; Y += r * y_; lit = np.maximum(lit, r)
    return lit


# ---------------------------------------------------------------- f2-03/04: the dark room, the hole, the beam, the prism, the band
def D_room(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.55 + 0.35 * g("dark")); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    hx, hy, px, py, wx = 150, 360, 860, 560, 1680
    sh = draw(lambda d: d.rectangle((100, 200, 200, 560), outline=255, width=8)); LIT = np.maximum(LIT, sh * 0.85)   # the shutter
    if g("hole"):
        hole = draw(lambda d: d.ellipse((hx - 16, hy - 16, hx + 16, hy + 16), fill=255)); LIT = np.maximum(LIT, hole * g("hole")); Y += hole * g("hole")
    LIT = np.maximum(LIT, ray_cov(hx, hy, px - 120, py - 40, g("beam"), 12))                                      # one thin beam
    if g("prism"):
        LIT = np.maximum(LIT, prism_cov(px, py, 130, fill=True) * g("prism") * 0.55); K = np.maximum(K, prism_cov(px, py, 130) * g("prism"))
    if g("band"):
        LIT = np.maximum(LIT, fan(P, A, Y, px + 90, py + 20, wx, (250, 830), g("band"), 14))
        wall = Z(); wall[200:880, wx:wx + 70] = 1; LIT = np.maximum(LIT, wall * g("band"))
        xs = np.linspace(0, 1, 680)
        for i, d_ in enumerate(("pink", "aqua", "yellow")):
            col = np.array([spec_rgb(x)[i] for x in xs]); band = Z(); band[200:880, wx:wx + 70] = col[:, None] * g("band")
            {"pink": P, "aqua": A, "yellow": Y}[d_][:] = np.maximum({"pink": P, "aqua": A, "yellow": Y}[d_], band)
    B = B * (1 - LIT)
    B = label_cut(B, "RED", wx + 35, 175, 30, g("red")); B = label_cut(B, "VIOLET", wx + 35, 912, 30, g("violet"))
    B = label_cut(B, "SHUTTER", 150, 600, 26, 1.0)
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "NEWTON'S DARK ROOM, 1666", 31)


# ---------------------------------------------------------------- f2-07/08: the crucial experiment
def D_crucis(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    p1, bx, hy, p2 = (260, 540), 720, 560, (1180, 560)
    LIT = np.maximum(LIT, prism_cov(*p1, 110, fill=True) * 0.55); K = np.maximum(K, prism_cov(*p1, 110))
    LIT = np.maximum(LIT, fan(P, A, Y, p1[0] + 70, p1[1] + 10, bx, (380, 740), 1.0, 10))                                                  # the spread colours
    if g("board"):
        brd = draw(lambda d: (d.rectangle((bx - 14, 220, bx + 14, hy - 22), fill=255), d.rectangle((bx - 14, hy + 22, bx + 14, 900), fill=255)))
        LIT = np.maximum(LIT, brd * g("board")); K = np.maximum(K, brd * g("board") * 0.25)
    b1 = ray_cov(bx, hy, p2[0] - 90, p2[1], g("blue"), 12); LIT = np.maximum(LIT, b1); A += b1 * 0.95; P += b1 * 0.12
    if g("prism2"):
        LIT = np.maximum(LIT, prism_cov(*p2, 120, fill=True) * g("prism2") * 0.55); K = np.maximum(K, prism_cov(*p2, 120) * g("prism2"))
    sh = g("should") * (1 - g("stays"))
    for k, (dy, d_) in enumerate(((-150, "pink"), (150, "yellow"))):                                              # what it 'should' do
        r = ray_cov(p2[0] + 90, p2[1], 1720, p2[1] + dy, sh, 8, dash=True); LIT = np.maximum(LIT, r * 0.7); {"pink": P, "yellow": Y}[d_][:] += r
    b2 = ray_cov(p2[0] + 90, p2[1], 1740, p2[1], g("through"), 12); LIT = np.maximum(LIT, b2); A += b2 * 0.95; P += b2 * 0.12
    B = B * (1 - LIT)
    B = label_cut(B, "BLUE", 960, hy - 50, 30, g("blue")); B = label_cut(B, "STILL BLUE", 1560, hy - 50, 30, g("stays"))
    B = label_cut(B, "A HOLE IN A BOARD", bx, 940, 26, g("board"))
    B = label_cut(B, "IF THE GLASS MADE COLOUR", 1500, 770, 24, sh)
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "THE CRUCIAL EXPERIMENT", 32)


# ---------------------------------------------------------------- f2-11: backwards, through a lens, to white
def D_lens(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    lx, wp = 960, (1560, 540); n = 7
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); y0 = 260 + 560 * x
        r = ray_cov(200, y0, lx, y0, g("band"), 14)
        r2 = ray_cov(lx, y0, wp[0], wp[1], g("meet"), 10)
        LIT = np.maximum.reduce([LIT, r, r2]); P += (r + r2) * p; A += (r + r2) * a; Y += (r + r2) * y_
    if g("lens"):
        ln = draw(lambda d: d.ellipse((lx - 60, 220, lx + 60, 860), outline=255, width=10)); LIT = np.maximum(LIT, ln * g("lens"))
        K = np.maximum(K, ln * g("lens") * 0.35)
    if g("white"):
        pt = draw(lambda d: d.ellipse((wp[0] - 34, wp[1] - 34, wp[0] + 34, wp[1] + 34), fill=255)); LIT = np.maximum(LIT, pt * g("white"))
        LIT = np.maximum(LIT, ray_cov(wp[0], wp[1], 1820, wp[1], g("white"), 14))
    B = B * (1 - LIT); B = label_cut(B, "A LENS", lx, 905, 28, g("lens")); B = label_cut(B, "WHITE AGAIN", wp[0], wp[1] + 90, 30, g("white"))
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "THE COLOURS, GATHERED BACK", 33)


# ---------------------------------------------------------------- f2-12..14: sorting, not making
NAMES = ("RED", "ORANGE", "YELLOW", "GREEN", "BLUE", "INDIGO", "VIOLET")


def D_sort(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    px, py = 520, 540; n = 7; slots_x = 1420
    LIT = np.maximum(LIT, ray_cov(60, py, px - 90, py, 1.0, 14))
    LIT = np.maximum(LIT, prism_cov(px, py, 120, fill=True) * 0.55); K = np.maximum(K, prism_cov(px, py, 120))
    merge = g("merge")
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); yt = 200 + 680 * x; ym = yt + (py - yt) * merge
        r = ray_cov(px + 80, py, slots_x, ym, g("sort"), 12); LIT = np.maximum(LIT, r)
        r = r * (1 - merge) ** 1.5                                                    # merged, they are white light again
        P += r * p; A += r * a; Y += r * y_
        if g("slots"):
            box = draw(lambda d, yt=yt: d.rectangle((slots_x, yt - 38, slots_x + 300, yt + 38), outline=255, width=6))
            LIT = np.maximum(LIT, box * cl(g("slots") * 7 - k) * (1 - merge))
    if merge:
        LIT = np.maximum(LIT, ray_cov(slots_x, py, 1860, py, merge, 16))
    B = B * (1 - LIT)
    for k, nm in enumerate(NAMES):
        B = label_cut(B, nm, slots_x + 150, 200 + 680 * k / 6, 26, cl(g("slots") * 7 - k) * (1 - merge))
    B = label_cut(B, "SUNLIGHT", 230, py - 50, 28, 1.0); B = label_cut(B, "ALL OF THEM, ALL ALONG", 1600, py - 60, 28, merge)
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "THE PRISM SORTS THE RAYS", 34)


# ---------------------------------------------------------------- f2-18: a kind of push
def D_push(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z(); n = 7
    for k in range(n):
        y0 = 220 + 100 * k
        LIT = np.maximum(LIT, ray_cov(260, y0, 1500, y0, 1.0, 10))
        if g("push"):
            a = draw(lambda d, y0=y0: d.polygon([(1520, y0 - 26), (1600, y0), (1520, y0 + 26)], fill=255))
            Y += a * cl(g("push") * 7 - k); LIT = np.maximum(LIT, a * cl(g("push") * 7 - k))
    B = B * (1 - LIT); B = label_cut(B, "NO COLOUR IN THE RAYS", 880, 940, 30, 1.0)
    return finish(B, [(Y, "yellow"), (K, "black")], "ONLY A PUSH TOWARDS A SENSATION", 35)


# ---------------------------------------------------------------- f2-19/20: each thing chooses from the light
_OBJ = {}


def _objects():
    if not _OBJ:
        lf = Image.open(T.SRC + "laurel_runicearth_leaf_cutout_v2.png").convert("RGBA"); lf = lf.resize((int(lf.width * 380 / lf.height), 380), Image.LANCZOS)
        a = np.asarray(lf, float) / 255; al = a[..., 3]; lum = a[..., :3].mean(-1)
        _OBJ["leaf"] = (np.clip((0.45 - lum) / 0.35, 0, 1) * al, al)                       # its dark veins to the key drum, its body lit
        key, col = T.flower_cov(300); _OBJ["flower"] = (key, col, T.LAST_KEEP)
    return _OBJ


def D_choose(u):
    g = lambda k: cl(u.get(k, 0))
    B, Yg = T.field("night", glow=(120, 120), r=900 * (0.3 + 0.7 * g("sun"))); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    o = _objects(); lk, la = o["leaf"]; fk, fc, fkeep = o["flower"]; L1, F1 = (640, 600), (1300, 600)
    m = Z(); T.put(m, la, *L1); LIT = np.maximum(LIT, m); T.put(K, lk, *L1)
    G_ = Z(); T.put(G_, la * 0.55, *L1); A += G_; Y += G_                                                       # the leaf: green = aqua + yellow
    m = Z(); T.put(m, fkeep, *F1); LIT = np.maximum(LIT, m); T.put(K, fk, *F1); T.put(P, fc, *F1)
    for tgt in (L1, F1):
        for dx in (-60, 0, 60):
            LIT = np.maximum(LIT, ray_cov(140, 140, tgt[0] + dx, tgt[1] - 170, g("rays"), 6) * 0.8)
    for k, (dx, dy) in enumerate(((-260, -150), (-300, 40), (-220, 220))):                                     # what comes back
        r = ray_cov(L1[0] - 90, L1[1], L1[0] + dx, L1[1] + dy, g("leaf"), 9); LIT = np.maximum(LIT, r * 0.5); A += r * 0.6; Y += r * 0.7
        r = ray_cov(F1[0] + 110, F1[1], F1[0] - dx, F1[1] + dy, g("flower"), 9); LIT = np.maximum(LIT, r * 0.5); P += r * 0.9
    B = B * (1 - LIT)
    B = label_cut(B, "ONE MIX", L1[0] - 240, L1[1] + 300, 28, g("leaf")); B = label_cut(B, "ANOTHER", F1[0] + 240, F1[1] + 300, 28, g("flower"))
    B = label_cut(B, "NEITHER PAINTS THE LIGHT", 960, 120, 28, g("paints"))
    return finish(B, [(Yg, "yellow"), (P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "EACH THING SENDS BACK ITS OWN MIX", 36)


# ---------------------------------------------------------------- the suspects board with cleared ticks (D15 through-line)
def board(cleared=(), ticks=None, tag=None, tag_u=0.0):
    """the film's suspects board (T.R_path, all five printed); each cleared suspect gets a cobalt pencil tick
    (the film's marking colour); ticks: progress per cleared suspect; tag: a cobalt line of words under the board"""
    base = np.asarray(T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": 1, "q5": 1}), float)
    pos = {"flower": T.PATH_XY["flower"][0], "light": T.PATH_XY["light"], "fluid": T.PATH_XY["eye"][0], "q4": T.PATH_XY["retina"][0], "q5": T.PATH_XY["brain"][0]}
    m = np.zeros((H, W))
    for k, s in enumerate(cleared):
        u = cl((ticks or {}).get(s, 1.0))
        if u <= 0: continue
        x = pos[s]; y = 680
        pts = [(x - 48, y), (x - 14, y + 34), (x + 58, y - 48)]
        c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c)
        segs = [(pts[0], pts[1]), (pts[1], pts[2])]; L0 = np.hypot(*np.subtract(pts[1], pts[0])); L1 = np.hypot(*np.subtract(pts[2], pts[1]))
        done = u * (L0 + L1)
        d.line([pts[0], tuple(np.add(pts[0], np.subtract(pts[1], pts[0]) * min(1, done / L0)))], fill=255, width=10)
        if done > L0: d.line([pts[1], tuple(np.add(pts[1], np.subtract(pts[2], pts[1]) * min(1, (done - L0) / L1)))], fill=255, width=10)
        m = np.maximum(m, gaussian_filter(np.asarray(c, float) / 255, 1.0))
    if tag and tag_u > 0:
        c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c); f = T.F("mono", 30); d.text((960, 880), tag, font=f, fill=int(255 * cl(tag_u)), anchor="mm")
        m = np.maximum(m, np.asarray(c, float) / 255)
    m = (m * 0.92)[..., None]
    return Image.fromarray((base * (1 - m) + np.array(T.COBALT, float) * m).clip(0, 255).astype(np.uint8))


# ---------------------------------------------------------------- f3-09: the lens a little yellowish; no blue anywhere
def D_lens_eye(u, caption="DALTON'S EYE, AS RANSOME FOUND IT"):
    g = lambda k: cl(u.get(k, 0))
    cx, cy, r = 1010, 520, 400; B, _ = T.field("night")
    o = draw(lambda d: (d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=11),
                        d.arc((cx - r - 0.3 * r, cy - 0.6 * r, cx - r + 0.4 * r, cy + 0.6 * r), 100, 260, fill=255, width=9),
                        d.line((cx + r - 4, cy + 12, cx + r + 0.4 * r, cy + 40, cx + r + 0.62 * r, cy + 34), fill=255, width=14, joint="curve")))
    ln = draw(lambda d: d.ellipse((cx - r + 0.16 * r, cy - 0.36 * r, cx - r + 0.52 * r, cy + 0.36 * r), fill=255))
    fr = draw(lambda d: d.chord((cx - r - 0.3 * r + 6, cy - 0.58 * r, cx - r + 0.4 * r, cy + 0.58 * r), 100, 260, fill=255))
    j = draw(lambda d: d.ellipse((cx - r + 0.5 * r, cy - r + 14, cx + r - 14, cy + r - 14), fill=255))
    LIT = np.maximum.reduce([o, ln, fr, j]); B = B * (1 - LIT)
    Y = ln * 0.55 * g("lens"); A = (j + fr) * 0.12
    B = label_cut(B, "THE LENS: A LITTLE YELLOWISH", 560, 72, 28, g("lens"))
    K = T.text_cov("NO BLUE", T.F("mono", 54), cx + 0.25 * r, cy) * g("noblue")
    B = T.caption_cut(np.clip(B, 0, 1), caption, y=1000)
    return T.recon([(B, "black"), (np.clip(Y, 0, 1), "yellow"), (np.clip(A, 0, 1), "aqua"), (np.clip(K, 0, 1), "black")], 37)


# ---------------------------------------------------------------- f3-23: wartime air raids (no photograph: a reconstruction)
def D_raid(u):
    g = lambda k: cl(u.get(k, 0))
    yy = np.mgrid[:H, :W][0]; B = 0.93 - 0.30 * np.clip((yy - 300) / 520, 0, 1); LIT, Y = Z(), Z()
    for k, (x0, a0) in enumerate(((520, -0.35), (1380, 0.3))):
        a = a0 + 0.22 * np.sin(np.pi * (g("sweep") + k * 0.3))
        x1, y1 = x0 + 1400 * np.sin(a), 760 - 1400 * np.cos(a)
        beam = draw(lambda d, x0=x0, x1=x1, y1=y1: d.polygon([(x0 - 10, 760), (x0 + 10, 760), (x1 + 90, y1), (x1 - 90, y1)], fill=255))
        LIT = np.maximum(LIT, gaussian_filter(beam, 6) * 0.6 * g("beams"))
    roof = draw(lambda d: d.polygon([(0, 1080), (0, 820), (140, 820), (140, 760), (300, 760), (300, 700), (360, 640), (420, 700), (420, 790),
                                     (700, 790), (700, 730), (880, 730), (880, 800), (1100, 800), (1100, 690), (1160, 610), (1220, 690),
                                     (1220, 780), (1500, 780), (1500, 740), (1700, 740), (1700, 820), (1920, 820), (1920, 1080)], fill=255))
    B = np.maximum(B * (1 - LIT), roof * 1.0)
    return finish(B, [(Y, "yellow")], "MANCHESTER, DECEMBER 1940", 38)


# ---------------------------------------------------------------- f3-26: the sensing part, out of reach in 1844
def D_reach(k):
    im = D_lens_eye({}, "THE SENSING PART: OUT OF REACH IN 1844")
    a = np.asarray(im, float); b = np.asarray(im.filter(ImageFilter.GaussianBlur(2 + 22 * cl(k))), float)
    yy, xx = np.mgrid[:H, :W]; m = np.clip((xx - 1050) / 260, 0, 1)[..., None] * cl(k * 1.2)
    m[1000 - 40:1000 + 40] = 0                                                       # the printed caption stays sharp
    return Image.fromarray((a * (1 - m) + b * m).clip(0, 255).astype(np.uint8))
