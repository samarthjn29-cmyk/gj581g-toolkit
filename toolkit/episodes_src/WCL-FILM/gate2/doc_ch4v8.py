"""WCL-FILM (v8, 11 Dec 2026: riso trains with steam/sparks/debris, full-frame wreck, recap joined by one cobalt line, one label per shot, letter behind the quote, blended traffic-light hold)
 chapter 4 (Signals) v7, 11 Dec 2026 (Sam: "Fixes plus the bigger moves"; review: knowledge wcl_film/ch4/WCL_FILM_CH4_V6_REVIEW.md). Based on v6.
v7 = the chapter in the film's own riso look, the crash as one set piece, a match cut at the payoff, Holmgren's own book, callbacks to the jar and the path.
Old v6 note: 10 Dec 2026. Plan: styles/../claude/WCL_FILM_CH4_SHOT_PLAN.md (project doc). Voice: 04_signals_paced_160wpm.wav.
Timeline: TIMELINE=timeline_ch4.json (chapter-only, starts at 0); the chapter card takes the first CARD seconds, so every time is shifted by CARD.
Run: python3 doc_ch4.py OUTDIR VOICE_DIR MUSIC_DIR SFX_DIR   (PLAN=1: meta only; STILLS=1: two stills per shot; ONLY=i,j: re-render shots)"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = 5.0
TL = json.load(open(os.environ.get("TIMELINE", "/mnt/user-data/outputs/ch4/timeline_ch4.json")))
TL["words"] = [[w, a + CARD, b + CARD] for w, a, b in TL["words"]]; TL["lines"] = [[k, a + CARD, b + CARD] for k, a, b in TL["lines"]]
O4 = CARD
LS = {k: a for k, a, b in TL["lines"]}; LE = {k: b for k, a, b in TL["lines"]}
PLAN = bool(os.environ.get("PLAN"))

src = open(os.path.join(HERE, "doc_cut5.py")).read().split("FOLEY_AT = []")[0]
src = re.sub(r"CH1 = .*?\nWORDS = .*?\n", "WORDS = [(re.sub(r'[^a-z0-9]', '', w.lower()), a, b) for w, a, b in TL['words']]\n", src, flags=re.S)
src = re.sub(r"OLD_END = .*?\nEND = .*?\n", "END = round((TL['words'][-1][2] + 6.0) * 30) / 30\n", src, flags=re.S)
src = re.sub(r"SKIP_T = .*?\n", "SKIP_T = float(os.environ.get('SKIP_UNTIL', -1.0))\n", src)
src = re.sub(r"S2 = SHIFT\nCUT = \[.*?\]\n", "CUT = []\n", src, flags=re.S)
src = src.replace("ch_ = 0 if t0 < 69.3 else 1", "ch_ = 4")
src = src.replace('DEPTH = ort.InferenceSession("/home/claude/depth/model.onnx")', "DEPTH = None")          # no depth plates in chapter 4 (no rack focus)
src = src.replace('isolate=False, wipe=1.3, go=True):', 'isolate=False, wipe=1.3, go=True, mode="push"):')
src = src.replace("        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))",
                  "        if mode == 'pan': return Image.fromarray((np.asarray(cam(im, 1.3, (x0 + x1) / 2 + 140 * (2 * ease(t / d) - 1), yc), float) * TOPDARK).astype(np.uint8))\n"
                  "        if mode == 'pull': return Image.fromarray((np.asarray(push(im, d - t, d, 1.3, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))\n"
                  "        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))")
src = src.replace('run(i, "document", f, move=PUSH(s1),', 'run(i, "document", f, move=MOVE_OF(mode, s1),')
src = src.replace("if (i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3):", "if PLAN or (STILLS and k not in [min(n_ - 1, int(n_ * float(x))) for x in os.environ.get('STILLF', '0.5,1.0').split(',')]) or ((i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3)):")
src = src.replace("    for k in range(n if n is not None else int(round(dur * FPS))):", "    n_ = n if n is not None else int(round(dur * FPS))\n    for k in range(n_):")
STILLS = bool(os.environ.get("STILLS"))
src = src.replace("if riso and k % 2 and last_fr is not None:", "if riso and k % 2 and last_fr is not None and not STILLS:")
assert "CUT = []" in src and "if PLAN or" in src and "DEPTH = None" in src and "MOVE_OF(mode" in src
exec(src)
VARY.clear(); DRIFTL.clear(); FDRIFT.clear(); GLINT.clear()
FOLEY_AT = []
import doc_life as L_
import doc_style as DS
S = T.SRC


def fr(t): return round(t * FPS) / FPS
def c(lid): return fr(LS[lid] - 0.3)                                    # a cut 0.3 s before a line starts, on a frame


# ---------------------------------------------------------------- the shot times (plan v1)
B = [0.0, O4, c("f4-02"), c("f4-05"), c("f4-07"), c("f4-09"), c("f4-12"), c("f4-17"), c("f4-20"), fr(wt("driver", 64.0) - 0.4),
     c("f4-22"), c("f4-23"), c("f4-24"), c("f4-27"), c("f4-30"), c("f4-31"), c("f4-32"), END]
# v7 shots: 0 card | 1 Turner | 2 map+half-title+subtitle | 3 KEY riso | 4 Maxwell | 5 plate+disc+Tait | 6 quote (fades on "stopped being funny")
# 7 crash: map, riso night, wreck | 8 Holmgren + his book | 9 riso lanterns | 10 his test colours | 11 2012 | 12 traffic light -> riso lamp (match cut)
# 13 the two books | 14 the jar | 15 the path | 16 Young's plate
CUT[:] = B


def memo(fn, res=20):
    cache = {}
    def f(u):
        key = tuple(sorted((k, round(float(v) * res) / res) for k, v in u.items()))
        if key not in cache:
            if len(cache) > 40: cache.clear()
            cache[key] = fn(dict(key))
        return cache[key]
    return f


def quote(i, lines, t_from, kw, t0=None, t1=None, text=None):
    t0 = CUT[i] if t0 is None else t0; t1 = CUT[i + 1] if t1 is None else t1
    tws = [max(t0 + 0.12, x - 0.08) for x in words_at(" ".join(lines), t_from)]; tl = max(tws) + 0.3
    def f(t, d):
        ta = t0 + t; out = 1 - ease((t - (d - 0.2)) / 0.2) if t > d - 0.2 else 1.0
        return T.QUOTE_WORDS(lines, [ease((ta - x) / 0.3) * out for x in tws], attrib_u=ease((ta - tl) / 0.4) * out, **kw)
    return f, {"kind": "quote_card", "text": text or " ".join(lines), "t_in": round(tl - t0, 2), "t_out": round(t1 - t0 - 0.2, 2), "box": [300, 380, 1620, 720], "anim": "words", "spoken": True}


def sheet(path, h=1000, rot=-1.0, centre=(960, 600), box=None):
    im = Image.open(path).convert("RGB")
    if box: im = im.crop(box)
    im = T.grade(im); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    im = Image.merge("RGBA", (*im.split(), Image.new("L", im.size, 255))).rotate(rot, expand=True, resample=Image.BICUBIC)
    return T._lay(T._ground(), im, centre)


def tall(path, box, width, pad=60):
    im = T.grade(Image.open(path).convert("RGB").crop(box)); im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    g = T._ground().resize((W, im.height + 2 * pad)); g.paste(im, ((W - width) // 2, pad)); return g


def panc(plate, t, d, sc, c0, c1):
    u = ease(t / d); return cam(plate, sc, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u)


def slide(ground, items, t, drift=(14.0, -4.0)):
    bg = ground.copy()
    for k, (im, p0, p1, ti, du) in enumerate(items):
        u = ease((t - ti) / du)
        if t < ti: continue
        after = max(0.0, t - ti - du); sg = 1 if k % 2 == 0 else -1
        T._lay(bg, im, (p0[0] + (p1[0] - p0[0]) * u + sg * drift[0] * after, p0[1] + (p1[1] - p0[1]) * u + drift[1] * after))
    return bg


tdark = lambda im: Image.fromarray((np.asarray(im, float) * TOPDARK).astype(np.uint8))
PAN = lambda sc, dx, dy=0: {"kind": "tilt" if abs(dy) > abs(dx) else "pan", "scale": [sc, sc], "shift_px": [dx, dy], "rot": 0}
PULL = lambda s0: {"kind": "pull", "scale": [s0, 1], "shift_px": [0, 0], "rot": 0}
LOCKM = {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}
SLIDEM = {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}
MOVE_OF = lambda mode, s1: {"pan": PAN(1.3, 280), "pull": PULL(1.3)}.get(mode, PUSH(s1))


def disc_img(ang, blur, R=330):
    """the riso colour top disc: three sectors (red, green, blue-violet) on cream; blur=1 averages many turns into one tone"""
    from PIL import ImageDraw
    sub = 12; acc = None
    cols = [(224, 70, 60), (70, 160, 90), (70, 90, 190)]
    for k in range(sub):
        a = ang + blur * 360 * (k / sub)
        im = Image.new("RGB", (2 * R + 40, 2 * R + 40), (238, 230, 212)); dr = ImageDraw.Draw(im)
        for j, col in enumerate(cols):
            dr.pieslice((20, 20, 2 * R + 20, 2 * R + 20), a + j * 120, a + (j + 1) * 120, fill=col)
        dr.ellipse((R - 14, R - 14, R + 54, R + 54), fill=(30, 24, 22))
        arr = np.asarray(im, float); acc = arr if acc is None else acc + arr
    return Image.fromarray((acc / sub).astype(np.uint8))


def eye_img():
    im = T.R_eye(0.0, 0.0, 0.0, close=True).convert("RGB")
    st = im.crop((1450, 0, 1900, 130))
    for x0 in range(0, W, 450): im.paste(st, (x0, 950))
    return im                      # the old caption's strip is painted over with grain


def disc_img(ang, blur, R=330):
    """the riso colour top disc: three sectors (red, green, blue-violet) on cream; blur=1 averages many turns into one tone"""
    from PIL import ImageDraw
    sub = 12; acc = None
    cols = [(224, 70, 60), (70, 160, 90), (70, 90, 190)]
    for k in range(sub):
        a = ang + blur * 360 * (k / sub)
        im = Image.new("RGB", (2 * R + 40, 2 * R + 40), (238, 230, 212)); dr = ImageDraw.Draw(im)
        for j, col in enumerate(cols):
            dr.pieslice((20, 20, 2 * R + 20, 2 * R + 20), a + j * 120, a + (j + 1) * 120, fill=col)
        dr.ellipse((R - 14, R - 14, R + 54, R + 54), fill=(30, 24, 22))
        arr = np.asarray(im, float); acc = arr if acc is None else acc + arr
    return Image.fromarray((acc / sub).astype(np.uint8))


def eye_img():
    im = T.R_eye(0.0, 0.0, 0.0, close=True).convert("RGB")
    st = im.crop((1450, 0, 1900, 130))
    for x0 in range(0, W, 450): im.paste(st, (x0, 950))
    return im                      # the old caption's strip is painted over with grain



import numpy as np
from PIL import ImageDraw
import newstyles_ch4 as NS


def glow(g, x, y, r, col=(255, 200, 110), k=1.0):
    """a soft lamp: additive radial glow"""
    a = np.asarray(g, np.float32); H_, W_ = a.shape[:2]
    x0, x1, y0, y1 = int(max(0, x - 3 * r)), int(min(W_, x + 3 * r)), int(max(0, y - 3 * r)), int(min(H_, y + 3 * r))
    yy, xx = np.mgrid[y0:y1, x0:x1]; d2 = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
    m = (np.exp(-d2 * 0.9) * 0.55 + np.exp(-d2 * 6) * 0.9) * k
    a[y0:y1, x0:x1] += m[..., None] * np.array(col, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))


def lamp_mask(x, y):                       # a railway lantern: ring handle, cap, framed window with a flame, base
    dx, dy = (x - 960) / 0.93, (y - 570) / 0.93
    if 45 ** 2 < dx * dx + (dy + 300) ** 2 < 95 ** 2 and dy < -215: return True
    if abs(dx) < 26 and -240 < dy < -190: return True
    if -200 <= dy < -120 and abs(dx) < 80 + (dy + 200) * 1.1: return True
    if -120 <= dy < 250 and abs(dx) < 155:
        if abs(dx) < 100 and -60 < dy < 185: return (dx / 42) ** 2 + ((dy - 70) / 85) ** 2 < 1
        return True
    if 250 <= dy < 310 and abs(dx) < 195: return True
    return False


def wipe(p, u):                            # the toolkit's dv_wipe turns the whole frame cream for u in (0, 0.004): skip those frames
    return p if u < 0.01 else T.dv_wipe(p, u, keep=False)


def chair_img(col=(200, 190, 170)):
    g = T._ground(); d = ImageDraw.Draw(g)
    d.rectangle((760, 640, 1160, 700), fill=col); d.rectangle((760, 330, 830, 700), fill=col)
    for x0 in (770, 1100): d.rectangle((x0, 700, x0 + 40, 900), fill=col)
    for k in range(5): d.rectangle((790 + 0, 360 + k * 56, 830, 380 + k * 56), fill=col)
    return g


# ================================================================ v7 helpers
from scipy.ndimage import binary_erosion
Z = lambda: np.zeros((H, W))
YY_, XX_ = np.mgrid[:H, :W].astype(np.float32)


def segs(i, pts, specs):
    """shot i of the plan as len(specs) segments cut at pts, frame-exact (v7: a three-part split)"""
    ntot = int(round((CUT[i + 1] - CUT[i]) * FPS)); ts = [CUT[i]] + list(pts) + [CUT[i + 1]]
    ns = [int(round((t - CUT[i]) * FPS)) for t in ts]; ns[-1] = ntot
    for k, sp in enumerate(specs): run_seg(i, ts[k], ts[k + 1], n=ns[k + 1] - ns[k], **sp)


def pencil(x0, y0, x1, y1, seed=1, w=5):
    """a cobalt pencil line from (x0, y0) to (x1, y1), hand-wobbled (the film's marking colour)"""
    rng = np.random.default_rng(seed); xs = np.arange(int(x0), int(x1) + 1)
    ys = y0 + (y1 - y0) * (xs - x0) / max(1.0, x1 - x0) + np.cumsum(rng.normal(0, 0.25, len(xs))).clip(-3, 3) + 1.5 * np.sin(xs / 37.0 + seed)
    m = np.zeros((H, W))
    for x, y in zip(xs, ys):
        if 0 <= x < W and 0 <= y < H: m[max(0, int(y) - w // 2):int(y) + w // 2 + 1, x] = 1
    m = gaussian_filter(m, 0.8) * (0.75 + 0.25 * gaussian_filter(rng.uniform(0, 1, (H, W)), 1.2))
    return np.clip(m * 1.3, 0, 0.92), int(x0), int(x1)


def under(im, P, u):
    """draw pencil line P on im, the first fraction u of it (left to right)"""
    if u <= 0: return im
    m, x0, x1 = P; mm = m.copy(); mm[:, int(x0 + (x1 - x0 + 1) * u) + 1:] = 0; u_ = mm[..., None]
    a = np.asarray(im, float); return Image.fromarray((a * (1 - u_) + np.array(T.COBALT, float) * u_).clip(0, 255).astype(np.uint8))


def compose(items, dim=1.0):
    """items: [(path, box, width, centre)] laid on the dark ground; returns the plate and a mapper per item (page px -> frame px)"""
    g = T._ground().copy(); maps = []
    for path, box, width, centre in items:
        im = T.grade(Image.open(path).convert("RGB").crop(box)); s = width / im.width
        im = im.resize((width, int(round(im.height * s))), Image.LANCZOS)
        if dim != 1.0: im = Image.fromarray((np.asarray(im, float) * dim).astype(np.uint8))
        x0, y0 = int(centre[0] - im.width / 2), int(centre[1] - im.height / 2); g.paste(im, (x0, y0))
        maps.append(lambda X, Y, x0=x0, y0=y0, s=s, b=box: (x0 + (X - b[0]) * s, y0 + (Y - b[1]) * s))
    return g, maps


def zoom_to(plate, t, d, s0, s1, fx, fy):
    """one move across the whole shot: scale s0 -> s1 about the focus (fx, fy)"""
    sc = s0 + (s1 - s0) * ease(t / d)
    return cam(plate, sc, W / 2 + (fx - W / 2) * (1 - 1 / sc), H / 2 + (fy - H / 2) * (1 - 1 / sc))


def halo(x, y, r): return np.exp(-((XX_ - x) ** 2 + (YY_ - y) ** 2) / (2.0 * r * r))
def disc(x, y, r): return np.clip(r + 0.5 - np.hypot(XX_ - x, YY_ - y), 0, 1)
def lines(fn, w=None):
    c = T.canvas(); fn(ImageDraw.Draw(c)); return T.cov(c)
def ptxt(text, size, x, y, font="mono", anchor="mm"): return T.text_cov(text, T.F(font, size), x, y, anchor)

LAMP = {"red": {"pink": 1.0, "yellow": 1.0}, "green": {"aqua": 1.0, "yellow": 0.8}, "white": {"yellow": 0.25}, "warm": {"yellow": 1.0, "pink": 0.3}}


def riso_scene(lit, lamps, night=0.92, extra=None, seed=31, floor=None):
    """the reconstruction rule (chapter 1): everything in the dark is lit paper cut out of the night ink.
    lit: paper coverage (lines, words); lamps: [(x, y, r, colour, on)] -> lamp discs on their drums plus a soft pool of light;
    extra: {drum: coverage} added; floor: a second, lighter ink region (snow, sea) as a coverage of where it lies"""
    L = {"pink": Z(), "aqua": Z(), "yellow": Z()}; G = Z()
    for (x, y, r, col, on) in lamps:
        if on <= 0.003: continue
        dsk = disc(x, y, r) * on; hl = halo(x, y, r * 3.2) * on
        G = np.maximum(G, np.maximum(dsk, hl * 0.85))
        for drum, k in LAMP[col].items(): L[drum] = np.maximum(L[drum], np.maximum(dsk * k, hl * k * 0.55))
    for drum, cv in (extra or {}).items(): L[drum] = np.maximum(L[drum], cv)
    B = np.full((H, W), night)
    if floor is not None: B = B * (1 - 0.22 * floor)
    B = B * (1 - lit) * (1 - 0.9 * G)
    return T.riso_print([(B, "black"), (L["yellow"], "yellow"), (L["pink"], "pink"), (L["aqua"], "aqua")], seed)


def memo_t(fn, q=1 / 15):
    cache = {}
    def f(t, d):
        k = round(t / q)
        if k not in cache:
            if len(cache) > 6: cache.clear()
            cache[k] = fn(k * q, d)
        return cache[k]
    return f


# ---------------------------------------------------------------- the riso night scenes
def key_base():
    def f(d):
        d.line((0, 760, 930, 760), fill=150, width=3)                                                  # the sea's horizon
        d.polygon([(210, 780), (730, 780), (670, 905), (270, 905)], outline=255, width=6)             # a ship, bow on
        d.line((330, 780, 360, 668, 580, 668, 610, 780), fill=255, width=5)                            # its deckhouse
        d.line((470, 668, 470, 380), fill=255, width=5); d.line((395, 470, 545, 470), fill=255, width=4)   # mast and yard
        for x0, y0 in ((60, 930), (180, 960), (640, 940), (800, 970), (330, 985)):                     # a little swell
            d.line((x0, y0, x0 + 70, y0 - 6, x0 + 140, y0), fill=110, width=3)
        d.line((960, 860, 1920, 860), fill=170, width=3)                                               # the railway's embankment
        for x0 in (1260, 1640):                                                                        # two signal posts
            d.rectangle((x0 - 11, 470, x0 + 11, 860), outline=255, width=5)
            for y_ in range(520, 850, 55): d.line((x0 - 11, y_, x0 + 11, y_ + 22), fill=200, width=3)
            d.rounded_rectangle((x0 - 64, 300, x0 + 64, 470), radius=12, outline=255, width=6)
            d.line((x0 - 84, 300, x0 + 84, 300), fill=255, width=6)
        rs = np.random.default_rng(3)
        for _ in range(60): x, y = rs.uniform(0, 1920), rs.uniform(0, 300); d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=160)
    lit = lines(f)
    return np.maximum(lit, np.maximum(ptxt("A SHIP'S LIGHTS", 28, 470, 1030), ptxt("RAILWAY SIGNALS", 28, 1450, 1030)))


KEY_LAMPS = [(350, 724, 24, "green"), (590, 724, 24, "red"), (470, 392, 15, "white"), (1260, 385, 40, "red"), (1640, 385, 40, "green")]


def key_scene(u):
    refl = {"pink": Z(), "aqua": Z(), "yellow": Z()}
    for (x, y, r, col, *_) in KEY_LAMPS[:2]:                                                          # the ship's lights on the water
        m = lines(lambda d: [d.line((x - 26 + 6 * np.sin(k), 925 + 14 * k, x + 26 + 6 * np.sin(k), 925 + 14 * k), fill=255, width=4) for k in range(8)])
        for drum, kk in LAMP[col].items(): refl[drum] = np.maximum(refl[drum], m * kk * 0.55 * u)
    return riso_scene(KEY_LIT, [(x, y, r, col, u) for (x, y, r, col) in KEY_LAMPS], extra=refl, seed=31)


def loco_lines(d, x, f):
    """a small express locomotive in outline; x = its front, f = +1 faces right"""
    m = lambda dx: x - f * dx; xs = lambda a, b: (min(m(a), m(b)), max(m(a), m(b)))
    a, b = xs(0, 230); d.rectangle((a, 640, b, 712), outline=255, width=5)                               # boiler
    a, b = xs(20, 52); d.rectangle((a, 598, b, 640), outline=255, width=5)                               # funnel
    a, b = xs(200, 268); d.rectangle((a, 590, b, 712), outline=255, width=5)                             # cab
    a, b = xs(275, 400); d.rectangle((a, 650, b, 712), outline=255, width=5)                             # tender
    for dx in (40, 110, 180, 300, 370): d.ellipse((m(dx) - 22, 708, m(dx) + 22, 752), outline=255, width=5)
    d.line((m(-6), 740, m(-26), 752), fill=255, width=5)                                                 # the guard at the front


def train_masks(x, f):
    """v8 (Sam: all six): a riso express in lit paper: half-lit body fills, full-lit edges, two coaches; returns (lit, windows)"""
    m = lambda dx: x - f * dx
    def box(d, a, b, y0, y1, fill=95, w=5):
        d.rectangle((min(m(a), m(b)), y0, max(m(a), m(b)), y1), fill=fill, outline=255, width=w)
    def body(d):
        box(d, 0, 230, 640, 712); box(d, 20, 52, 596, 640); box(d, 96, 130, 620, 640, fill=90)          # boiler, funnel, dome
        box(d, 200, 268, 588, 712); box(d, 275, 400, 650, 712)                                         # cab, tender
        d.polygon([(m(-4), 712), (m(-40), 744), (m(0), 744)], fill=46, outline=255, width=4)           # the guard
        for dx in (40, 110, 180, 300, 370): d.ellipse((m(dx) - 24, 706, m(dx) + 24, 754), fill=70, outline=255, width=5)
        d.line((m(40), 730, m(180), 730), fill=255, width=6)                                            # coupling rod
        for c0 in (412, 652):                                                                          # two coaches
            box(d, c0, c0 + 228, 612, 724, fill=80); d.line((min(m(c0), m(c0 + 228)) - 6, 608, max(m(c0), m(c0 + 228)) + 6, 608), fill=255, width=6)
            for dx in (c0 + 40, c0 + 188): d.ellipse((m(dx) - 18, 718, m(dx) + 18, 754), fill=70, outline=255, width=4)
    def win(d):
        box(d, 212, 256, 604, 640, fill=255, w=0)                                                      # the cab fire
        for c0 in (412, 652):
            for k in range(5): a = c0 + 22 + k * 40; box(d, a, a + 24, 630, 664, fill=255, w=0)
    return lines(body), lines(win)


def crash_base():
    def f(d):
        pts = [(x, 560 - 40 * np.sin(x / 240.0) - 22 * np.sin(x / 90.0 + 1)) for x in range(0, 1941, 30)]
        d.line(pts, fill=120, width=3)                                                                   # low hills on the skyline
        for x in range(40, 1920, 130):
            h_ = 34 + 22 * ((x * 7) % 5) / 4; y0 = 560 - 40 * np.sin(x / 240.0) - 22 * np.sin(x / 90.0 + 1)
            d.polygon([(x, y0 - h_), (x - 14, y0 + 2), (x + 14, y0 + 2)], outline=110, width=3)       # firs
        d.line((0, 752, 1920, 752), fill=210, width=4); d.line((0, 772, 1920, 772), fill=210, width=4)   # one line, both trains on it
        for x in range(0, 1920, 46): d.line((x, 776, x + 30, 790), fill=120, width=3)
        rs = np.random.default_rng(9)
        for _ in range(50): x, y = rs.uniform(0, 1920), rs.uniform(0, 420); d.ellipse((x - 1.5, y - 1.5, x + 1.5, y + 1.5), fill=150)
    return lines(f)


def lantern_masks(cx):
    X = (XX_ - cx) / 0.95 + 960; Y = (YY_ - 540) / 0.95 + 570
    dx, dy = (X - 960) / 0.93, (Y - 570) / 0.93; r2 = dx * dx + (dy + 300) ** 2
    m = ((r2 > 45 ** 2) & (r2 < 95 ** 2) & (dy < -215)) | ((abs(dx) < 26) & (dy > -240) & (dy < -190)) | ((dy >= -200) & (dy < -120) & (abs(dx) < 80 + (dy + 200) * 1.1))
    m |= (dy >= -120) & (dy < 250) & (abs(dx) < 155); m |= (dy >= 250) & (dy < 310) & (abs(dx) < 195)
    glass = ((dx / 100) ** 2 + ((dy - 62) / 125) ** 2 < 1) & (dy > -60) & (dy < 185)
    edge = m & ~binary_erosion(m, iterations=6); flame = ((dx / 26) ** 2 + ((dy - 80) / 52) ** 2 < 1)
    return gaussian_filter(edge.astype(float), 0.8), gaussian_filter((glass & ~binary_erosion(glass, iterations=4)).astype(float), 0.8), gaussian_filter(flame.astype(float), 1.2), glass


def signal_base(x, y, r):
    def f(d):
        d.line((0, y - 16, x - r - 40, y - 16), fill=255, width=5); d.line((0, y + 16, x - r - 40, y + 16), fill=255, width=5)   # the arm, from the left
        d.rounded_rectangle((x - r - 40, y - r - 48, x + r + 40, y + r + 60), radius=16, outline=255, width=6)              # the lamp case
        d.arc((x - r - 14, y - r - 14, x + r + 14, y + r + 14), 190, 350, fill=255, width=8)                                  # its hood
        d.rectangle((x - 13, y + r + 60, x + 13, 1080), outline=255, width=5)                                                 # the post
        for y_ in range(y + r + 100, 1080, 60): d.line((x - 13, y_, x + 13, y_ + 24), fill=200, width=3)
        d.line((x + r + 40, y - r - 48, x + r + 70, y - r - 70), fill=200, width=4)
    return np.maximum(lines(f), ptxt("A SIGNAL LAMP · 1870s", 28, 560, 1020))


def build4():
    global KEY_LIT
    T.BAKE = False
    # ---- 0 chapter card (v7: place and year, as chapter 1's card does)
    run(0, "chapter_card", lambda t, d: T.CHAPTER_PRINT(4, "Signals", "EDINBURGH · 1855", {k: ease((t - a) / 0.3) for k, a in {"aqua": 0.15, "pink": 0.9, "black": 2.0}.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter four Signals", "t_in": 1.0, "t_out": round(CUT[1] - CUT[0], 2), "box": [250, 330, 1760, 720], "anim": "print"})
    # ---- 1 Turner (kept)
    tp = T.cover(S + "turner_rain_steam_speed_1844.jpg", None, (0.5, 0.5))
    run(1, "painting", lambda t, d: panc(tp, t, d, 1.3, (700, 560), (1250, 560)), move=PAN(1.3, 550), src="TURNER · RAIN, STEAM AND SPEED · 1844 · NATIONAL GALLERY, LONDON", scale="wide")
    # ---- 2 "Edinburgh, 1855": the railway map, the city's own printed name underlined | the half-title, centred | the subtitle, underlined as it is read
    MP, (mxy,) = compose([(S + "copley1861_britain_railway_map_loc.jpg", (3550, 40, 5050, 884), 1920, (960, 540))], dim=0.82)
    P2 = pencil(*mxy(4212, 419), *mxy(4390, 420), seed=2, w=7)
    t2u = wt("edinburgh", 9.0) - CUT[2]
    f2a = lambda t, d: zoom_to(under(MP, P2, ease((t - t2u) / 0.6)), t, d, 1.0, 1.32, 960, 525)
    HT, _ = compose([(S + "wilson1855_halftitle_leeds.jpg", (78, 1130, 1378, 1820), 1500, (960, 560))])
    SB, (sxy,) = compose([(S + "wilson1855_title_leeds.jpg", (0, 960, 1786, 1530), 1700, (960, 560))])
    P2c = pencil(*sxy(262, 1468), *sxy(1325, 1478), seed=4)
    s2b, s2c = c("f4-03"), fr(LS["f4-04"] - 0.1)
    t2c = wt("railway", 18.0) - 0.15 - s2c; d2c = wt("signals", 19.0, end=True) - wt("railway", 18.0)
    f2b = lambda t, d: tdark(cam(HT, 1.0 + 0.05 * ease(t / d), 960, 560))
    f2c = lambda t, d: tdark(zoom_to(under(SB, P2c, ease((t - t2c) / d2c)), t, d, 1.0, 1.1, 960, sxy(800, 1470)[1]))
    segs(2, [s2b, s2c], [dict(kind="map", render=f2a, move=PUSH(1.32), src="COPLEY · RAILWAYS OF BRITAIN · MAP · 1861", scale="wide"),
                         dict(kind="document", render=f2b, move=LOCKM, src="WILSON · RESEARCHES ON COLOUR-BLINDNESS · EDINBURGH, 1855", scale="medium"),
                         dict(kind="document", render=f2c, move=PUSH(1.1), src="WILSON · THE SUBTITLE · 1855", scale="medium")])
    # ---- 3 KEY IMAGE, riso (the chapter-1 grammar): a ship's lights and two railway signals; the Dalton-vision wipe on "not everyone heard"
    KEY_LIT = key_base(); tw3 = LS["f4-06"] - CUT[3] + 0.1
    k3 = memo_t(lambda t, d: key_scene(ease(t / 0.9)))
    run(3, "reconstruction", lambda t, d: wipe(k3(t, d), ease((t - tw3) / 1.1)), move=LOCKM, src=None, scale="wide", extra={"build": [0.0, 0.9]})
    cap(3, [300, 1005, 640, 1055]); cap(3, [1290, 1005, 1610, 1055])
    # ---- 4 Maxwell collage: the letter in the book, then the young physicist (now on screen to "His colour top?")
    mx = DS.piece(T.grade(Image.open(S + "maxwell_with_top_commons.jpg").convert("RGB")), 700, -2.5, seed=22, torn="both")
    lt = DS.piece(T.grade(Image.open(S + "wilson1855_p153_maxwell_letter.jpg").convert("RGB")).crop((120, 180, 2300, 2400)), 700, 3.0, seed=23, torn="top")
    t4 = wt("physicist", 26.0) - CUT[4]; G4 = T._ground()
    f4 = lambda t, d: slide(G4, [(lt, (-600, 560), (620, 560), 0.0, 0.9), (mx, (2500, 520), (1330, 520), t4, 0.9)], t, drift=(7.0, -2.0))
    run(4, "collage", f4, move=LOCKM, src="WILSON, 1855, P. 153 · JAMES CLERK MAXWELL · WIKIMEDIA COMMONS", scale="medium", foley="paper", extra={"build": [0.0, round(t4, 2)]})
    # ---- 5 Maxwell's plate | the disc (caption clear of it) | his old friend Tait, a badge beside him
    pl = DS.piece(T.grade(Image.open(S + "maxwell1855_plateVI.jpg").convert("RGB")).crop((150, 170, 1450, 1050)), 900, -1.0, seed=26, torn="none")
    s5 = CUT[5]; s5c = c("f4-11"); G5 = T._ground(); tme = wt("measure", 36.0) - s5; tsp = wt("spin", 35.5) - 0.2 - s5   # v7 review: Plate VI was Fig. 6 (a wire loop), cut
    def f5a(t, d): return slide(G5, [(pl, (2600, 560), (960, 560), 0.0, 0.9)], t, drift=(8.0, -2.0))
    def f5b(t, d):
        ts_ = max(0.0, t - tsp); ang = 8 * t + 360 * 1.6 * ts_ * (0.3 + 0.7 * ease(ts_ / 2.0)); dsc = disc_img(ang, ease(max(0.0, t - tsp) / min(max(0.5, tme - tsp), 4.2)))
        g = T._ground(); k_ = 1.0 + 0.12 * ease((t - tsp - 1.0) / 2.5); dsc = dsc.resize((int(dsc.width * k_), int(dsc.height * k_)), Image.LANCZOS)
        T._lay(g, Image.merge("RGBA", (*dsc.split(), Image.new("L", dsc.size, 255))), (960, 500))
        if t > tme: u_ = ease((t - tme) / 0.5); ImageDraw.Draw(g).text((960, 1010), "THREE COLOURS · ONE TONE", font=T.F("mono", 28), fill=tuple(int(c * u_) for c in T.CREAM), anchor="mm")
        return g
    mx2 = DS.piece(T.grade(Image.open(S + "maxwell_with_top_commons.jpg").convert("RGB")), 420, -2.0, seed=28, torn="none")
    ta = DS.piece(T.grade(Image.open(S + "tait_hole1884_wellcome.jpg").convert("RGB")).crop((150, 200, 1500, 1500)), 640, 1.5, seed=29, torn="none")
    G5c = T._ground()
    def f5c(t, d): return slide(G5c, [(mx2, (300, 500), (560, 500), 0.0, 0.35), (ta, (1700, 500), (1270, 500), 0.0, 0.45)], t, drift=(6.0, -2.0))
    segs(5, [s5c], [dict(kind="object", render=f5b, move=LOCKM, src=None, scale="wide", extra={"build": [0.0, round(tme, 2)]}),
                        dict(kind="collage", render=f5c, texts=[(lower3("Peter Guthrie Tait", "MAXWELL'S FRIEND SINCE SCHOOL"), 0.9, CUT[6] - s5c - 0.3, "lower_third", "Peter Guthrie Tait Maxwell's friend since school", [110, 832, 900, 960])],
                             move=SLIDEM, src=None, scale="medium")])
    # ---- 6 ONE held quote card, Maxwell's own top plate faint behind; on "Then it stopped being funny" the words go out, one by one
    f6, m6 = quote(6, ["I have got a good specimen", "of colour blindness in my class.", "I experimented on him yesterday.", "He is absent today.", "I hope not in fear of the top."],
                   wt("specimen", 43.0), dict(kicker="MAXWELL TO P. G. TAIT · 1859", size=70), t1=LS["f4-16"] + 1.2)
    JM, _ = compose([(S + "johnston_sweden_norway_1872_stanford.jpg", (1420, 4844, 4020, 6306), 1920, (960, 540))], dim=0.55)
    JM0 = np.asarray(zoom_to(JM, 0.0, 1.0, 1.0, 1.14, 1100, 560).convert("RGB"), np.float32)
    PLB = np.asarray(slide(T._ground(), [(lt, (960, 560), (960, 560), 0.0, 0.1)], 1.0, drift=(0, 0)), np.float32)   # v8: Maxwell's own letter page behind his words
    t6o, t6x = LS["f4-16"] - CUT[6], LE["f4-16"] - CUT[6]
    t6q = words_at("I have got", wt("specimen", 43.0))[0] - CUT[6] - 0.15                  # v7 review: Tait holds until the quote's first word
    def f6b(t, d):
        if t < t6q: return f5c(t + CUT[6] - s5c, d)
        q = np.asarray(f6(min(t, t6o), d).convert("RGB"), np.float32); bgk = 0.3 * (1 - ease((t - t6o) / (t6x - t6o)))
        if t > t6o:                                                                                  # the words go out left to right
            gone = ease((t - t6o) / (t6x - t6o - 0.2)); m = (XX_ < -40 + (W + 80) * gone)[..., None]
            q = np.where(m, JM0, q)
        return Image.fromarray(np.maximum(q, PLB * bgk * 0.6 * (XX_ >= -40 + (W + 80) * (ease((t - t6o) / (t6x - t6o - 0.2)) if t > t6o else 0.0))[..., None]).clip(0, 255).astype(np.uint8))
    run(6, "quote_card", f6b); META["shots"][-1]["text"].append(m6)
    # ---- 7 THE CRASH, one set piece: the map of Sweden | a riso night, two trains on one line, the impact, silence | the wreck, nine lights go out
    s7b, s7c = c("f4-18"), c("f4-19")
    f7a = lambda t, d: zoom_to(JM, t, d, 1.0, 1.14, 1100, 560)
    CR = crash_base(); tc = wt("collide", 58.0) - s7b; NEAR = ptxt("NEAR LAGERLUNDA, SWEDEN · NOVEMBER 1875", 28, 960, 1020)
    RS7 = np.random.default_rng(77); SPK = [(RS7.uniform(0, 2 * np.pi), RS7.uniform(250, 1100), RS7.uniform(0.3, 1.0), RS7.uniform(4, 10)) for _ in range(120)]
    def f7b(t, d):
        k = min(1.0, t / tc); xl, xr = 430 + (952 - 430) * k ** 1.15, 1490 - (1490 - 968) * k ** 1.15
        s_ = t - tc; alive = 1.0 if s_ < 0 else max(0.0, 1 - s_ / 0.5)
        TL, WL = train_masks(xl, 1); TR, WR = train_masks(xr, -1)
        steam = Z()
        for x, fc in ((xl, 1), (xr, -1)):                                                          # steam rolls back off each funnel
            for j in range(7):
                ph = (t * 1.6 + j / 7.0) % 1.0; sx = x - fc * (36 + 60 + ph * 520); sy = 590 - ph * 150 - 20 * np.sin(j * 2.1 + t)
                steam = np.maximum(steam, halo(sx, sy, 26 + 70 * ph) * (1 - ph) * 0.55)
        spk = Z()
        for x, fc in ((xl, 1), (xr, -1)):                                                          # sparks at the wheels
            for j in range(4):
                if ((int(t * 30) + j * 3) % 5) < 2: spk = np.maximum(spk, disc(x - fc * (40 + 70 * j), 752, 3.5))
        s_ = t - tc; on = 1.0 if s_ < 0 else max(0.0, 1 - s_ / 0.06)
        tr = np.maximum(np.maximum(TL, TR), steam) * alive
        beams = Z()
        for x, fc in ((xl, 1), (xr, -1)):
            m = lines(lambda dd: dd.polygon([(x, 664), (x + fc * 1100, 600), (x + fc * 1100, 790), (x, 676)], fill=255))
            fall = np.clip(1 - (XX_ - x) * fc / 1100.0, 0, 1) ** 1.6; beams = np.maximum(beams, m * fall * 0.5 * on)
        lit = np.maximum(CR, tr); lamps = [(xl, 670, 15, "white", on), (xr, 670, 15, "white", on)]
        wins = np.maximum(WL, WR) * alive
        ex = {"yellow": np.maximum(np.maximum(beams, wins * 0.85), spk), "pink": np.maximum(wins * 0.3, spk * 0.8)}
        if s_ >= 0:                                                                                 # the impact: a flash, a burst, then nothing
            fl = np.exp(-s_ / 0.10); bu = halo(960, 690, 160 + 700 * min(s_, 0.6)) * np.exp(-s_ / 0.45)
            deb = Z()
            for (a, v, life, r) in SPK:                                                             # debris and sparks fly out and fall
                if s_ < life: deb = np.maximum(deb, disc(960 + np.cos(a) * v * s_, 690 - np.sin(a) * v * s_ + 900 * s_ * s_, r) * (1 - s_ / life))
            cloud = halo(960, 660, 220 + 500 * min(s_, 1.2)) * 0.6 * np.exp(-s_ / 1.0)              # the steam of two boilers
            ex = {"yellow": np.maximum(np.maximum(bu, fl * 0.9), deb), "pink": np.maximum(bu * 0.7, deb * 0.6)}
            lit = np.maximum(lit * max(0.15, 1 - s_ / 0.9), fl * 0.85)
            lit = np.maximum(np.maximum(lit, cloud), deb * 0.8)
        im = riso_scene(lit, lamps, extra=ex, seed=33, night=0.92 + 0.06 * (s_ > 0.5))
        im = cam(im, 1.2 + 0.3 * ease(min(t, tc) / tc), 960, 690)                                    # v8: close on the line, pushing in as they meet
        if 0 <= s_ < 0.6:                                                                           # the camera takes the hit
            a_ = 22 * np.exp(-s_ / 0.18); im = cam(im, 1.03, 960 + a_ * np.sin(s_ * 90), 540 + a_ * np.cos(s_ * 70))   # shake inside a 3% overscan: no black edge
        ImageDraw.Draw(im).text((960, 1020), "NEAR LAGERLUNDA, SWEDEN · NOVEMBER 1875", font=T.F("mono", 28), fill=T.CREAM, anchor="mm")   # v8: the caption stays put
        return im
    lg = DS.piece(T.grade(Image.open(S + "lagerlunda1875_wreck_tekniska_1300.jpg").convert("RGB")), 680, -1.0, seed=25, torn="none")   # Sam, 11 Dec: the 1300 px Tekniska print (CC BY 2.0), its own 1875 caption strip kept
    t7c = LS["f4-19"] - s7c + 0.15
    WRK = T.grade(Image.open(S + "lagerlunda1875_wreck_tekniska_1300.jpg").convert("RGB")).crop((0, 110, 1300, 841)).resize((1920, 1080), Image.LANCZOS)
    WRK = Image.fromarray((np.asarray(WRK, np.float32) * np.clip(1.25 - YY_ / H * 0.75, 0.35, 1.0)[..., None]).clip(0, 255).astype(np.uint8))   # darker toward the snow, for the nine lights
    def f7c(t, d):
        g = zoom_to(WRK, t, d, 1.0, 1.1, 1255, 560)
        for k in range(9):
            on = 1.0 - ease((t - (t7c + 0.13 * k)) / 0.35)
            g = glow(g, 600 + k * 90, 985, 13, k=max(0.0, on))
        return g
    segs(7, [s7b, s7c], [dict(kind="map", render=f7a, texts=[(lower3("Sweden", "A NOVEMBER NIGHT · 1875"), 0.3, s7b - CUT[7] - 0.3, "lower_third", "Sweden a November night 1875", [110, 832, 900, 960])],
                              move=PUSH(1.14), src=None, scale="wide"),
                         dict(kind="reconstruction", render=f7b, move=LOCKM, src=None, scale="wide", extra={"impact": round(tc, 2)}),
                         dict(kind="place", render=f7c, move=SLIDEM, src="LAGERLUNDA, 1875 · TEKNISKA MUSEET · CC BY 2.0", scale="medium")])
    cap(7, [560, 1000, 1360, 1040])
    # ---- 8 Holmgren | his own book, "... with railways and the marine" underlined on "suspected colour blindness"
    hp = T.PORTRAIT(S + "holmgren_photo_V0026573.jpg", (0, 120, 1600, 1900), "Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA", "PHOTOGRAPH · WELLCOME COLLECTION", h=1000, x=1250)
    HB, (hxy,) = compose([(S + "holmgren1877_title.jpg", (60, 260, 1990, 1480), 1200, (960, 600))])
    P8 = pencil(*hxy(140, 1414), *hxy(1858, 1414), seed=8, w=6)
    s8 = fr(wt("suspected", 66.0) - 0.6); t8 = wt("suspected", 66.0) + 0.25 - s8
    segs(8, [s8], [dict(kind="portrait", render=lambda t, d: panc(hp, t, d, 1.12, (900, 540), (1020, 540)),
                        texts=[(lower3("Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA"), 0.4, s8 - CUT[8] - 0.3, "lower_third", "Frithiof Holmgren physiologist Uppsala", [110, 832, 900, 960])],
                        move=PAN(1.12, 120), src=None, scale="medium"),
                   dict(kind="document", render=lambda t, d: tdark(zoom_to(under(HB, P8, ease((t - t8) / 1.1)), t, d, 1.0, 1.06, 960, 600)),
                        move=PUSH(1.06), src="HOLMGREN · COLOUR BLINDNESS, RAILWAYS AND THE MARINE · STOCKHOLM", scale="medium")])
    # ---- 9 riso: two lanterns, the driver and the man who oiled the engine; each lights as he is named, both go out on "Both had died"
    LM = {cx: lantern_masks(cx) for cx in (560, 1360)}
    ton = {560: wt("driver", 69.0) - CUT[9] - 0.1, 1360: wt("man", 70.5) - CUT[9]}
    tof = {560: LS["f4-21"] - CUT[9] + 0.05, 1360: LS["f4-21"] - CUT[9] + 0.6}; ttx = LS["f4-21"] - CUT[9] + 1.3
    NAMES = {560: ptxt("THE DRIVER", 30, 560, 940), 1360: ptxt("THE MAN WHO OILED THE ENGINE", 30, 1360, 940)}
    TXT9 = ptxt("BOTH DIED IN THE CRASH · NEITHER WAS EVER TESTED", 26, 960, 1020)
    def f9(t, d):
        lit = Z(); lamps = []; fl = Z()
        for cx, (edge, gedge, flame, glass) in LM.items():
            a = ease((t - ton[cx]) / 0.4); on = a * (1 - ease((t - tof[cx]) / 0.5))
            lit = np.maximum(lit, np.maximum(edge * (0.35 + 0.65 * a), gedge * 0.5 * a)); lit = np.maximum(lit, NAMES[cx] * a)
            if on > 0: lamps.append((cx, 610, 40, "warm", on)); fl = np.maximum(fl, flame * on)
        if t > ttx: lit = np.maximum(lit, TXT9 * ease((t - ttx) / 0.4))
        return riso_scene(lit, lamps, extra={"yellow": fl, "pink": fl * 0.45}, seed=35)
    run(9, "reconstruction", f9, move=LOCKM, src=None, scale="wide")
    # ---- 10 Holmgren's own test colours (his book's plate), a slow push to the red row
    WP = sheet(S + "holmgren1877_wool_plate.jpg", h=1000, rot=-0.8, centre=(600, 560))
    run(10, "object", lambda t, d: zoom_to(WP, t, d, 1.25, 1.45, 600, 760), move=PUSH(1.12), src="HOLMGREN'S TEST COLOURS · WELLCOME COLLECTION", scale="medium")
    # ---- 11 the 2012 line over the darkened wreck; its source is on screen from the first frame
    f11, m11 = quote(11, ["It “cannot be attributed to", "color blindness alone.”"], wt("cannot", 80.0), dict(kicker=None, size=84))
    W11 = np.asarray(slide(T._ground(), [(lg, (960, 540), (960, 540), 0.0, 0.1)], 1.0, drift=(0, 0)).filter(ImageFilter.GaussianBlur(4)), np.float32) * 0.13
    t11q = wt("cannot", 80.0) - CUT[11] - 0.5
    def f11b(t, d):
        q = Image.fromarray(np.maximum(np.asarray(f11(t, d).convert("RGB"), np.float32), W11 * (3.2 - 2.2 * ease((t - t11q) / 0.8))).clip(0, 255).astype(np.uint8))
        u_ = ease((t - 0.2) / 0.5); ImageDraw.Draw(q).text((960, 360), "MOLLON & CAVONIUS · SURVEY OF OPHTHALMOLOGY · 2012", font=T.F("mono", 28), fill=tuple(int(c * u_) for c in (176, 165, 148)), anchor="mm")
        return q
    run(11, "quote_card", f11b, move=SLIDEM); META["shots"][-1]["text"].append(m11)
    # ---- 12 PAYOFF: a traffic light today, red held on "red light"; the simulation crosses it on "You trusted a colour";
    #      MATCH CUT on "So did every driver" to a signal lamp of the 1870s, the same red in the same place; more lamps down the line
    import glob
    VF = sorted(glob.glob("/tmp/sl13/*.jpg")); VC = {}
    def vframe(j):
        j = int(min(max(j, 0), len(VF) - 1))
        if j not in VC:
            if len(VC) > 12: VC.clear()
            VC[j] = Image.open(VF[j]).convert("RGB")
        return VC[j]
    tr12 = wt("red", 86.5) - CUT[12] - 0.1
    vidx = lambda t: 120 + (t - tr12) * 30 if t < tr12 else min(162, 120 + (t - tr12) * 8)
    s12 = c("f4-26"); tw12 = LS["f4-25"] - CUT[12]; d12 = s12 - CUT[12]
    SC = lambda t: 1.0 + 0.05 * ease(t / d12)
    def f12a(t, d):
        j_ = vidx(t); j0 = int(j_); fa = j_ - j0                                                   # v8: blend frames in the slowed hold (no stutter)
        v_ = vframe(j0) if fa < 0.02 else Image.blend(vframe(j0), vframe(j0 + 1), fa)
        p = cam(T.grade(v_), SC(t), 960, 540)
        return wipe(p, ease((t - tw12) / 0.7))                                    # v7 review: the raw dv_wipe left one cream frame
    LX, LY, LR = 960 + (1100 - 960) * SC(d12), 540 + (478 - 540) * SC(d12), int(70 * SC(d12))
    SIG = signal_base(int(LX), int(LY), LR)
    far = [(1480, 600, 13), (1640, 640, 9), (1760, 668, 6), (380, 640, 11), (230, 676, 7)]
    t12f = LS["f4-26"] - s12 + 0.9
    FARL = [lines(lambda d, x=x, y=y, r=r: (d.line((x, y + r + 4, x, y + 12 * r), fill=200, width=max(2, r // 3)))) for (x, y, r) in far]
    def f12b(t, d):
        lit = SIG.copy(); lamps = [(LX, LY, LR, "red", 1.0)]
        for k, (x, y, r) in enumerate(far):
            a = ease((t - t12f - 0.3 * k) / 0.4)
            if a > 0: lamps.append((x, y, r, "red", a)); lit = np.maximum(lit, FARL[k] * a)
        return riso_scene(lit, lamps, seed=37)
    segs(12, [s12], [dict(kind="footage", render=f12a, move=PUSH(1.05), src=None, scale="wide"),
                     dict(kind="reconstruction", render=memo_t(f12b), move=LOCKM, src=None, scale="wide", extra={"match_cut": True})])
    # ---- 13 the stakes: Wilson's subtitle (1855) above Holmgren's (Stockholm), each underlined as the line lands
    # v8 (Sam: all six): the two books joined by one cobalt line through the crash. Wilson's warning (1855) top left,
    # Holmgren's answer bottom right (no date on it: registry SRC-096); the line runs from Wilson's underline to a red lamp, 1875, then on to Holmgren
    BK, (wxy, hxy2) = compose([(S + "wilson1855_title_leeds.jpg", (120, 1340, 1700, 1500), 1300, (760, 330)),
                               (S + "holmgren1877_title.jpg", (100, 1310, 1920, 1425), 1300, (1160, 790))])
    PW = pencil(*wxy(262, 1468), *wxy(1325, 1478), seed=13); PH = pencil(*hxy2(140, 1414), *hxy2(1858, 1414), seed=14, w=6)
    wx0, wy0 = wxy(800, 1478); LPX, LPY = 960, 575; hx1, hy1 = hxy2(1000, 1300)
    PL1 = pencil(wx0, wy0 + 18, LPX - 22, LPY - 8, seed=15, w=6); PL2 = pencil(LPX + 22, LPY + 8, hx1, hy1 - 14, seed=16, w=6)
    dB = ImageDraw.Draw(BK); dB.text((110, 425), "WILSON · EDINBURGH, 1855", font=T.F("mono", 28), fill=T.CREAM, anchor="lm"); dB.text((1810, 870), "HOLMGREN · STOCKHOLM", font=T.F("mono", 28), fill=T.CREAM, anchor="rm")
    t13a = wt("curiosity", 95.0) - CUT[13] - 0.6; t13b = wt("cost", 99.0) - CUT[13] - 0.2
    t13l = t13a + 1.3; t13m = t13l + 0.9; t13n = min(t13m + 0.2, t13b - 1.0)
    def f13(t, d):
        im = under(under(under(under(BK, PW, ease((t - t13a) / 1.2)), PL1, ease((t - t13l) / 0.9)), PL2, ease((t - t13n) / 0.8)), PH, ease((t - t13b) / 1.2))
        if t > t13m:
            u_ = ease((t - t13m) / 0.35); im = glow(im, LPX, LPY, 22, col=(235, 70, 45), k=u_)
            ImageDraw.Draw(im).text((LPX + 46, LPY), "LAGERLUNDA · 1875", font=T.F("mono", 30), fill=tuple(int(c * u_) for c in (235, 120, 100)), anchor="lm")
        return zoom_to(im, t, d, 1.0, 1.05, 960, 560)
    run(13, "document", f13, move=PUSH(1.05), scale="medium")
    # ---- 14 callback: the jar (chapter 1). "when opening it isn't enough"
    JAR = T.R_jar3(dry=True)
    run(14, "reconstruction", lambda t, d: zoom_to(JAR, t, d, 1.0, 1.06, 960, 1000), move=PUSH(1.06), src=None, scale="medium")
    # ---- 15 callback: the path of the light, its two question marks (chapter 1). "Someone needed a way in"
    run(15, "diagram", lambda t, d: T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": ease((t - 0.15) / 0.6), "q5": ease((t - 0.7) / 0.6)}),
        move=LOCKM, src=None, scale="wide")
    # ---- 16 the ending (Sam, 11 Dec: idea A): Young's plate, Figs. 423-426 only (v7: Fig. 427 off), lamp-lit, a short push; one label
    yp = Image.open(S + "young1807_v1_plate29_ia.jpg").convert("RGB").crop((150, 975, 1810, 1505)); a_ = np.asarray(yp).copy()
    papr = np.median(np.asarray(yp)[330:420, 0:60].reshape(-1, 3), 0).astype(np.uint8)
    a_[0:75, 1530:] = papr; a_[65:335, 1583:] = papr; yp = T.grade(Image.fromarray(a_)); yp = yp.resize((1660, int(yp.height * 1660 / yp.width)), Image.LANCZOS)
    G16 = T._ground().copy(); G16.paste(yp, (960 - yp.width // 2, 520 - yp.height // 2)); G16 = np.asarray(G16, np.float32)
    LMP = np.asarray(glow(Image.fromarray(np.zeros((H, W, 3), np.uint8)), 960, 500, 760, col=(255, 190, 110), k=0.5), np.float32)
    def f16(t, d):
        a_in = ease((t - 0.2) / 1.6); fo = 1.0 - ease((t - (d - 3.2)) / 3.0)
        img = Image.fromarray(np.clip((G16 * (0.55 + 0.45 * a_in) + LMP * 0.45 * a_in) * (0.12 + 0.88 * fo), 0, 255).astype(np.uint8))
        return cam(img, 1.0 + 0.15 * ease(t / d), 960, 520)
    run(16, "document", f16, move=PUSH(1.15), src="A PLATE FROM 1807 · MIXING COLOURS", scale="medium")


build4()
ch4 = META["shots"]
json.dump({**META, "shots": ch4, "science": False, "returns_carry": 0.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch4_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "shots", len(ch4))
