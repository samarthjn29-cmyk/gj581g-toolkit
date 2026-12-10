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


RAYS = []                                                                          # v8.2: rays as drawn, for doc_life.pulses


def ray_cov(x0, y0, x1, y1, u, w=9, dash=False):
    if u <= 0: return Z()
    if not dash: RAYS.append((x0, y0, x0 + (x1 - x0) * min(u, 1), y0 + (y1 - y0) * min(u, 1), w))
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
    v8 (Sam, 9 Dec 2026: no dull frames): the fan is filled, a solid sheet of colour between the rays.
    Returns the rays' coverage: they are lit paper (add it to LIT), coloured by the drums"""
    lit = Z()
    if us > 0:
        m = 24; xe = x0 + (x1 - x0) * us
        for k in range(m):
            xa, xb = k / m, (k + 1) / m; p, a, y_ = spec_rgb((xa + xb) / 2)
            ya, yb = ys[0] + (ys[1] - ys[0]) * xa, ys[0] + (ys[1] - ys[0]) * xb
            q = [(x0, y0), (xe, y0 + (ya - y0) * us), (xe, y0 + (yb - y0) * us)]
            wd = draw(lambda d, q=q: d.polygon(q, fill=255)) * 0.85
            P += wd * p; A += wd * a; Y += wd * y_; lit = np.maximum(lit, wd)
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); yt = ys[0] + (ys[1] - ys[0]) * x
        r = ray_cov(x0, y0, x1, yt, us, w)
        P += r * p; A += r * a; Y += r * y_; lit = np.maximum(lit, r)
    return lit


# ---------------------------------------------------------------- f2-03/04: the dark room, the hole, the beam, the prism, the band
def D_room(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.55 + 0.35 * g("dark")); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    hx, hy, px, py, wx = 150, 380, 860, 420, 1680                                  # v3 review: prism physics (apex up: all colours bend down)
    sh = draw(lambda d: d.rectangle((100, 200, 200, 560), outline=255, width=8)); LIT = np.maximum(LIT, sh * 0.85)   # the shutter
    if g("hole"):
        hole = draw(lambda d: d.ellipse((hx - 16, hy - 16, hx + 16, hy + 16), fill=255)); LIT = np.maximum(LIT, hole * g("hole")); Y += hole * g("hole")
    LIT = np.maximum(LIT, ray_cov(hx, hy, px - 62, py - 24, g("beam"), 12))                                      # one thin beam
    if g("prism"):
        LIT = np.maximum(LIT, prism_cov(px, py, 130, fill=True) * g("prism") * 0.55); K = np.maximum(K, prism_cov(px, py, 130) * g("prism"))
    if g("band"):
        LIT = np.maximum(LIT, fan(P, A, Y, px + 60, py - 24, wx, (480, 880), g("band"), 14))
        wall = Z(); wall[430:930, wx:wx + 70] = 1; LIT = np.maximum(LIT, wall * g("band"))
        xs = np.linspace(0, 1, 500)
        for i, d_ in enumerate(("pink", "aqua", "yellow")):
            col = np.array([spec_rgb(x)[i] for x in xs]); band = Z(); band[430:930, wx:wx + 70] = col[:, None] * g("band")
            {"pink": P, "aqua": A, "yellow": Y}[d_][:] = np.maximum({"pink": P, "aqua": A, "yellow": Y}[d_], band)
    B = B * (1 - LIT)
    B = label_cut(B, "RED", wx + 35, 402, 30, g("red")); B = label_cut(B, "VIOLET", wx + 35, 960, 30, g("violet"))
    B = label_cut(B, "SHUTTER", 150, 600, 26, 1.0)
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "NEWTON'S DARK ROOM, 1666", 31)


# ---------------------------------------------------------------- f2-07/08: the crucial experiment
def D_crucis(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    p1, bx = (300, 470), 720; hy = int(540 + 320 * spec_rgb_index(0.78)); p2 = (1180, hy)       # v3 review: the fan bends down
    LIT = np.maximum(LIT, ray_cov(30, p1[1], p1[0] - 60, p1[1], 1.0, 18))                                              # sunlight in
    LIT = np.maximum(LIT, prism_cov(*p1, 110, fill=True) * 0.55); K = np.maximum(K, prism_cov(*p1, 110))
    LIT = np.maximum(LIT, fan(P, A, Y, p1[0] + 58, p1[1], bx, (540, 860), 1.0, 10))                              # the spread colours
    if g("board"):
        brd = draw(lambda d: (d.rectangle((bx - 14, 220, bx + 14, hy - 22), fill=255), d.rectangle((bx - 14, hy + 22, bx + 14, 900), fill=255)))
        LIT = np.maximum(LIT, brd * g("board")); K = np.maximum(K, brd * g("board") * 0.25)
    b1 = ray_cov(bx, hy, p2[0] - 90, p2[1], g("blue"), 34); LIT = np.maximum(LIT, b1); A += b1 * 0.95; P += b1 * 0.12
    if g("prism2"):
        LIT = np.maximum(LIT, prism_cov(*p2, 120, fill=True) * g("prism2") * 0.55); K = np.maximum(K, prism_cov(*p2, 120) * g("prism2"))
    sh = g("should") * (1 - 0.45 * g("cross"))                                                    # v3.1 (Sam): the struck beams stay, dimmed, under the X
    for k, (dy, d_) in enumerate(((-230, "pink"), (-120, "yellow"))):                                     # v3: both above the real (bent) beam                                              # what it 'should' do
        r = ray_cov(p2[0] + 90, p2[1], 1720, p2[1] + dy, g("should"), 8, dash=True) * (sh / max(g("should"), 1e-6)); LIT = np.maximum(LIT, r * 0.7); {"pink": P, "yellow": Y}[d_][:] += r
    xu = g("cross") * g("should")                                            # v3 review: the 'should' beams are crossed out
    if xu > 0:                                                                                            # as the real beam comes through, so they never read as the result
        xx = draw(lambda d: (d.line((1470, hy - 210, 1470 + 180 * min(1, xu * 2), hy - 210 + 190 * min(1, xu * 2)), fill=255, width=14),     # an X on both beams
                             d.line((1650, hy - 210, 1650 - 180 * max(0, min(1, xu * 2 - 1)), hy - 210 + 190 * max(0, min(1, xu * 2 - 1))), fill=255, width=14)))
        LIT = np.maximum(LIT, xx * 0.95)
    b2 = ray_cov(p2[0] + 90, p2[1] + 10, 1740, p2[1] + 130, g("through"), 34); LIT = np.maximum(LIT, b2); A += b2 * 0.95; P += b2 * 0.12   # bent, still blue
    B = B * (1 - LIT)
    B = label_cut(B, "BLUE", 960, hy - 50, 30, g("blue")); B = label_cut(B, "STILL BLUE", 1560, hy + 165, 30, g("stays"))
    B = label_cut(B, "A HOLE IN A BOARD", bx, 940, 26, g("board")); B = label_cut(B, "SUNLIGHT", 128, p1[1] - 46, 26, 1.0)                                           # v3.1 (Sam): above the beam, clear of the prism
    B = label_cut(B, "IF THE GLASS MADE COLOUR?", 1500, hy - 300, 30, g("should"))
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "THE CRUCIAL EXPERIMENT", 32)


def spec_rgb_index(x):
    return x


# ---------------------------------------------------------------- f2-11: backwards, through a lens, to white
def D_lens(u):
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    lx, wp = 960, (1560, 540); n = 7
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); y0 = 260 + 560 * x
        r = ray_cov(200, y0, lx, y0, g("band"), 44)
        r2 = ray_cov(lx, y0, wp[0], wp[1], g("meet"), 22)
        LIT = np.maximum.reduce([LIT, r, r2]); P += (r + r2) * p; A += (r + r2) * a; Y += (r + r2) * y_
    if g("lens"):
        ln = draw(lambda d: d.ellipse((lx - 60, 220, lx + 60, 860), outline=255, width=10)); LIT = np.maximum(LIT, ln * g("lens"))
        K = np.maximum(K, ln * g("lens") * 0.35)
    if g("white"):
        pt = draw(lambda d: d.ellipse((wp[0] - 34, wp[1] - 34, wp[0] + 34, wp[1] + 34), fill=255)); LIT = np.maximum(LIT, pt * g("white"))
        LIT = np.maximum(LIT, ray_cov(wp[0], wp[1], 1820, wp[1], g("white"), 40))
    B = B * (1 - LIT); B = label_cut(B, "A LENS", lx, 905, 28, g("lens")); B = label_cut(B, "WHITE AGAIN", wp[0], wp[1] + 90, 30, g("white"))
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "THE COLOURS, GATHERED BACK", 33)


# ---------------------------------------------------------------- f2-12..14: sorting, not making
NAMES = ("RED", "ORANGE", "YELLOW", "GREEN", "BLUE", "INDIGO", "VIOLET")


def D_sort(u):
    """f2-12..14 (v8.1, reviewer: white light never leaves a prism unspread): the fan after the prism stays; on 'every
    kind of ray ... all along' the incoming sunlight opens to show its seven strands inside it. keys: sort, slots, merge"""
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z()
    px, py = 620, 540; n = 7; slots_x = 1420
    LIT = np.maximum(LIT, prism_cov(px, py, 120, fill=True) * 0.55); K = np.maximum(K, prism_cov(px, py, 120))
    inside = g("merge")
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); yt = 440 + 470 * x                              # v3 review: bent down, red least
        r = ray_cov(px + 60, py - 10, slots_x, yt, g("sort"), 26); LIT = np.maximum(LIT, r); P += r * p; A += r * a; Y += r * y_
        ys = py - 45 + 90 * x                                                          # the strand inside the incoming beam
        st = ray_cov(60, ys, px - 95, py - 6 + 12 * x, 1.0, 12) * inside; P += st * p; A += st * a; Y += st * y_
        if g("slots"):
            box = draw(lambda d, yt=yt: d.rectangle((slots_x, yt - 34, slots_x + 300, yt + 34), fill=255)) * cl(g("slots") * 7 - k)
            LIT = np.maximum(LIT, box); P += box * p * 0.9; A += box * a * 0.9; Y += box * y_ * 0.9
    beam = draw(lambda d: d.polygon([(60, py - 16 - 40 * inside), (px - 95, py - 10), (px - 95, py + 10), (60, py + 16 + 40 * inside)], fill=255))
    LIT = np.maximum(LIT, beam * (1 - 0.35 * inside))
    B = B * (1 - LIT)
    for k, nm in enumerate(NAMES):
        B = np.clip(B + T.text_cov(nm, T.F("mono", 26), slots_x + 150, 440 + 470 * k / 6) * 0.9 * cl(g("slots") * 7 - k), 0, 1)
    B = label_cut(B, "SUNLIGHT", 300, py - 90, 28, 1 - inside); B = label_cut(B, "ALL OF THEM, ALL ALONG", 330, py - 110, 28, inside)
    cap_ = "THE PRISM SORTS THE RAYS" if g("slots") > 0.05 else "SUNLIGHT THROUGH A PRISM"
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], cap_, 34)


# ---------------------------------------------------------------- f2-18: a kind of push
def D_push(u):
    """v8: the rays carry no colour (cream, thick); on 'push' arrows drive them into an eye, which glows: the sensation.
    keys: rays (the rays print), label, push (arrows), feel (the eye's glow)"""
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z(); n = 7; ex, ey, er = 1560, 540, 250
    eye = draw(lambda d: (d.ellipse((ex - er, ey - er, ex + er, ey + er), outline=255, width=12), d.arc((ex - er - 70, ey - 150, ex - er + 90, ey + 150), 110, 250, fill=255, width=10)))
    LIT = np.maximum(LIT, eye); K = np.maximum(K, eye * 0.3)
    for k in range(n):
        y0 = 300 + 80 * k
        LIT = np.maximum(LIT, ray_cov(140, y0, 1160, y0 + (ey - y0) * 0.35, g("rays"), 30))
        if g("push"):
            uk = cl(g("push") * 7 - k)
            a = draw(lambda d, y0=y0: d.polygon([(1170, y0 + (ey - y0) * 0.35 - 34), (1270, y0 + (ey - y0) * 0.4), (1170, y0 + (ey - y0) * 0.35 + 34)], fill=255))
            Y += a * uk; LIT = np.maximum(LIT, a * uk)
    if g("feel"):
        yy, xx = np.mgrid[:H, :W]; gl = np.clip(1 - np.hypot(xx - ex, yy - ey) / (er - 14), 0, 1) ** 0.8 * g("feel")
        P += gl * 0.95; LIT = np.maximum(LIT, gl * 0.9)
    B = B * (1 - LIT); B = label_cut(B, "NO COLOUR IN THE RAYS", 650, 220, 32, g("label")); B = label_cut(B, "A SENSATION", ex, ey + er + 60, 32, g("feel"))
    cap_ = "ONLY A PUSH TOWARDS A SENSATION" if g("push") > 0.05 else "NEWTON: THE RAYS THEMSELVES HAVE NO COLOUR"
    return finish(B, [(P, "pink"), (Y, "yellow"), (K, "black")], cap_, 35)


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
            LIT = np.maximum(LIT, ray_cov(140, 140, tgt[0] + dx, tgt[1] - 95, g("rays"), 6) * 0.8)
    for k, (dx, dy) in enumerate(((-260, -150), (-300, 40), (-220, 220))):                                     # what comes back
        r = ray_cov(L1[0] - 90, L1[1], L1[0] + dx, L1[1] + dy, g("leaf"), 9); LIT = np.maximum(LIT, r * 0.5); A += r * 0.6; Y += r * 0.7
        r = ray_cov(F1[0] + 110, F1[1], F1[0] - dx, F1[1] + dy, g("flower"), 9); LIT = np.maximum(LIT, r * 0.5); P += r * 0.9
    B = B * (1 - LIT)
    B = label_cut(B, "ONE MIX", L1[0] - 240, L1[1] + 300, 28, g("leaf")); B = label_cut(B, "ANOTHER", F1[0] + 240, F1[1] + 300, 28, g("flower"))
    B = label_cut(B, "NEITHER PAINTS THE LIGHT", 960, 120, 28, g("paints"))
    return finish(B, [(Yg, "yellow"), (P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "EACH THING SENDS BACK ITS OWN MIX", 36)


# ---------------------------------------------------------------- the suspects board with cleared ticks (D15 through-line)
def board(cleared=(), ticks=None, tag=None, tag_u=0.0, ring=0.0):
    """the film's suspects board (T.R_path, all five printed); each cleared suspect gets a cobalt pencil tick
    (the film's marking colour); ticks: progress per cleared suspect; tag: a cobalt line of words under the board"""
    base = np.asarray(T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": 1, "q5": 1}, numbers=False), float)
    pos = {"flower": T.PATH_XY["flower"][0], "light": T.PATH_XY["light"], "fluid": T.PATH_XY["eye"][0], "q4": T.PATH_XY["retina"][0], "q5": T.PATH_XY["brain"][0]}
    dm_ = np.zeros((H, W))
    for s in cleared:                                                                 # v8: a cleared suspect fades back into the ink
        u = cl((ticks or {}).get(s, 1.0)); x = int(pos[s]); dm_[260:670, max(0, x - 150):x + 150] = np.maximum(dm_[260:670, max(0, x - 150):x + 150], u)
    if cleared:                                                                       # v3 review: dim only the printed marks (no grey box)
        low = np.minimum(base, gaussian_filter(base, (24, 24, 0))); k_ = (0.55 * gaussian_filter(dm_, 10))[..., None]
        base = low + (base - low) * (1 - k_)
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
    if ring > 0:                                                                      # v8: the sensing part ringed (retina, brain)
        x0, x1 = pos["q4"] - 120, pos["q5"] + 120; c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c)
        q = [((x0 + x1) / 2 + (x1 - x0) / 2 * np.cos(a), 480 + 190 * np.sin(a)) for a in np.linspace(-2.0, -2.0 + 2 * np.pi * 1.05 * cl(ring), 90)]
        fl = Image.new("L", (W, H), 0); ImageDraw.Draw(fl).ellipse((x0, 480 - 190, x1, 480 + 190), fill=255)   # the two left, washed in pink
        fw = (gaussian_filter(np.asarray(fl, float) / 255, 6) * 0.38 * cl(ring))[..., None]; base = base * (1 - fw) + np.array((214, 96, 128), float) * fw
        d.line(q, fill=255, width=16, joint="curve"); rm = gaussian_filter(np.asarray(c, float) / 255, 1.0)[..., None]
        base = base * (1 - rm) + np.array((214, 96, 128), float) * rm                  # the two left, ringed in pink
    m = (m * 0.92)[..., None]
    out = base * (1 - m) + np.array(T.COBALT, float) * m
    if tag and tag_u > 0:                                                            # the tag in cream: cobalt on the night ink can't be read
        c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c); d.text((960, 880), tag, font=T.F("mono", 32), fill=255, anchor="mm")
        mt = (np.asarray(c, float) / 255 * cl(tag_u))[..., None]; out = out * (1 - mt) + np.array(T.CREAM, float) * mt
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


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
        LIT = np.maximum(LIT, gaussian_filter(beam, 6) * 0.6 * g("beams")); Y += gaussian_filter(beam, 6) * 0.55 * g("beams")
    roof = draw(lambda d: d.polygon([(0, 1080), (0, 820), (140, 820), (140, 760), (300, 760), (300, 700), (360, 640), (420, 700), (420, 790),
                                     (700, 790), (700, 730), (880, 730), (880, 800), (1100, 800), (1100, 690), (1160, 610), (1220, 690),
                                     (1220, 780), (1500, 780), (1500, 740), (1700, 740), (1700, 820), (1920, 820), (1920, 1080)], fill=255))
    glow = np.clip(1 - np.abs(yy - 800) / 260, 0, 1) ** 1.6 * g("beams"); Pg = glow * 0.85 * (1 - roof)
    B = np.maximum(B * (1 - LIT) * (1 - 0.5 * glow), roof * 1.0)
    return finish(B, [(Y, "yellow"), (Pg, "pink")], "MANCHESTER, DECEMBER 1940", 38)


# ---------------------------------------------------------------- f3-26: the sensing part, out of reach in 1844
def D_reach(k):
    im = D_lens_eye({}, "THE SENSING PART: OUT OF REACH IN 1844")
    a = np.asarray(im, float); b = np.asarray(im.filter(ImageFilter.GaussianBlur(2 + 22 * cl(k))), float)
    yy, xx = np.mgrid[:H, :W]; m = np.clip((xx - 1050) / 260, 0, 1)[..., None] * cl(k * 1.2)
    m[1000 - 40:1000 + 40] = 0                                                       # the printed caption stays sharp
    return Image.fromarray((a * (1 - m) + b * m).clip(0, 255).astype(np.uint8))


# ---------------------------------------------------------------- v8 (Sam, 9 Dec 2026: "always bring new things and new ideas")
def _eye_outline(ex, ey, er):
    return draw(lambda d: (d.ellipse((ex - er, ey - er, ex + er, ey + er), outline=255, width=12),
                           d.arc((ex - er - 80, ey - 0.6 * er, ex - er + 100, ey + 0.6 * er), 110, 250, fill=255, width=10),
                           d.line((ex + er - 6, ey + 10, ex + er + 120, ey + 30, ex + er + 200, ey + 20), fill=255, width=14, joint="curve")))


def D_tint(u):
    """f2-24: Dalton's idea in Newton's terms: a blue jelly would stop some rays before they reach the back.
    keys: rays (the spectrum fan into the eye), tint (the jelly prints blue), filter (the red end stops at the jelly)"""
    g = lambda k: cl(u.get(k, 0))
    B = np.full((H, W), 0.9); P, A, Y, K, LIT = Z(), Z(), Z(), Z(), Z(); ex, ey, er = 1260, 540, 360
    o = _eye_outline(ex, ey, er); LIT = np.maximum(LIT, o)
    jel = draw(lambda d: d.ellipse((ex - er + 40, ey - er + 40, ex + er - 40, ey + er - 40), fill=255))
    LIT = np.maximum(LIT, jel * 0.55 * g("tint")); RM = Z()
    n = 7; filt = g("filter")
    for k in range(n):
        x = k / (n - 1); p, a, y_ = spec_rgb(x); y0 = ey - 150 + 300 * x
        r = ray_cov(60, 220 + 640 * x, ex - er + 60, y0, g("rays"), 30)                   # into the eye
        stop = 1.0 - cl((0.55 - x) * 3) * filt                                          # red..yellow stop at the jelly
        r2 = ray_cov(ex - er + 60, y0, ex + er - 50, ey - 10 + 20 * x, g("rays") * stop, 22)   # v3 review: the rays that get through converge on the back
        for rr in (r, r2): LIT = np.maximum(LIT, rr); P += rr * p; A += rr * a; Y += rr * y_; RM = np.maximum(RM, rr)
    A += jel * 0.75 * g("tint") * (1 - np.clip(RM * 1.2, 0, 1))                          # v3 review: the jelly prints around the rays, so a ray keeps its colour
    B = B * (1 - LIT)
    B = label_cut(B, "A BLUE JELLY?", ex, ey - er - 50, 32, g("tint")); B = label_cut(B, "THE RED END STOPS HERE", 560, 150, 30, filt)
    return finish(B, [(P, "pink"), (A, "aqua"), (Y, "yellow"), (K, "black")], "IF THE JELLY WERE TINTED, SOME RAYS WOULD NEVER ARRIVE", 41)


def D_dishes(u):
    """f3-08..09: Ransome's three watch-glasses, the parts of the first eye laid out, each under his own words.
    keys: d1, d1q (his words under it), d2, d2q, d3, noblue"""
    g = lambda k: cl(u.get(k, 0))
    B, Yg = T.field("night", glow=(960, -120), r=1250); P, A, K, LIT = Z(), Z(), Z(), Z(); Y = Yg.copy()      # the morning light over the table
    xs = (420, 960, 1500); labs = ("THE FRONT FLUID", "THE JELLY", "THE LENS"); qs = ("\u201cperfectly pellucid\u201d", "\u201calso perfectly colourless\u201d", "a little yellowish")
    QK = Z()
    for k, (x, key) in enumerate(zip(xs, ("d1", "d2", "d3"))):
        uk = g(key)
        if uk <= 0: continue
        rim = draw(lambda d, x=x: (d.ellipse((x - 230, 420, x + 230, 640), outline=255, width=10), d.arc((x - 200, 470, x + 200, 700), 10, 170, fill=255, width=8)))
        LIT = np.maximum(LIT, rim * uk)
        drop = draw(lambda d, x=x, k=k: d.ellipse((x - 150 + 50 * (k == 2), 470 + 20 * (k == 2), x + 150 - 50 * (k == 2), 600 - 20 * (k == 2)), fill=255))
        LIT = np.maximum(LIT, drop * 0.75 * uk); A += drop * (0.12 if k < 2 else 0.0) * uk
        if k == 2: Y += drop * 0.8 * uk
        B = label_cut(B * (1 - LIT), labs[k], x, 360, 26, uk)
        uq = g(("d1q", "d2q", "d3")[k])
        if uq > 0: QK = np.maximum(QK, T.text_cov(qs[k], T.F("fell_i", 44), x, 740) * uq)
    B = np.clip(B * (1 - LIT) - QK * 0.95, 0, 1)
    st = T.text_cov("NO BLUE ANYWHERE", T.F("mono", 84), 960, 880) * g("noblue")
    B = np.clip(B - st * 0.95, 0, 1)
    return finish(B, [(A, "aqua"), (Y, "yellow"), (st * 0.7, "pink"), (K, "black")], "RANSOME'S WATCH-GLASSES, 28 JULY 1844", 42)


def D_crowd(u):
    """f3-19/20: tens of thousands file past; a handful know. keys: crowd (the dots fill in), few (a handful light up)"""
    g = lambda k: cl(u.get(k, 0)); rng = np.random.default_rng(44)
    B = np.full((H, W), 0.9); Y, P = Z(), Z(); LIT = Z()
    pts = np.c_[rng.uniform(110, 1810, 2600), rng.uniform(130, 860, 2600)]; n = int(len(pts) * g("crowd"))
    pts[:, 0] = 110 + (pts[:, 0] - 110 + 260 * float(u.get("flow", 0.0))) % 1700           # v8.2: they file past, slowly
    c = Image.new("L", (W, H), 0); d = ImageDraw.Draw(c)
    for x, y in pts[:n]: d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=210)
    LIT = np.asarray(c, float) / 255
    few = draw(lambda d: [d.ellipse((x - 24, y - 24, x + 24, y + 24), fill=255) for x, y in pts[[37, 901, 1650, 2210, 1288]]])
    Y += few * g("few"); P += few * 0.6 * g("few"); LIT = np.maximum(LIT, few * g("few"))
    if g("ring"):
        rg = draw(lambda d: [d.ellipse((x - 44, y - 44, x + 44, y + 44), outline=255, width=6) for x, y in pts[[37, 901, 1650, 2210, 1288]]]) * g("ring")
        P += rg; LIT = np.maximum(LIT, rg)
    B = B * (1 - LIT)
    return finish(B, [(Y, "yellow"), (P, "pink")], "TENS OF THOUSANDS FILE PAST. A HANDFUL KNOW.", 43)
