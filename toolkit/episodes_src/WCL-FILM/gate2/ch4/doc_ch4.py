"""WCL-FILM chapter 4 (Signals), 10 Dec 2026. Plan: styles/../claude/WCL_FILM_CH4_SHOT_PLAN.md (project doc). Voice: 04_signals_paced_160wpm.wav.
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
src = re.sub(r"OLD_END = .*?\nEND = .*?\n", "END = round((TL['words'][-1][2] + 3.0) * 30) / 30\n", src, flags=re.S)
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
src = src.replace("if (i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3):", "if PLAN or (STILLS and k not in (n_ // 2, n_ - 1)) or ((i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3)):")
src = src.replace("    for k in range(n if n is not None else int(round(dur * FPS))):", "    n_ = n if n is not None else int(round(dur * FPS))\n    for k in range(n_):")
STILLS = bool(os.environ.get("STILLS"))
assert "CUT = []" in src and "if PLAN or" in src and "DEPTH = None" in src and "MOVE_OF(mode" in src
exec(src)
VARY.clear(); DRIFTL.clear()
FOLEY_AT = []
import doc_life as L_
import doc_style as DS
S = T.SRC


def fr(t): return round(t * FPS) / FPS
def c(lid): return fr(LS[lid] - 0.3)                                    # a cut 0.3 s before a line starts, on a frame


# ---------------------------------------------------------------- the shot times (plan v1)
B = [0.0, O4, c("f4-02"), c("f4-04"), c("f4-05"), c("f4-06"), c("f4-07"), c("f4-08"), c("f4-11"), c("f4-12"),
     c("f4-16"), c("f4-17"), c("f4-19"), c("f4-20"), c("f4-21"), c("f4-22"), c("f4-23"), c("f4-24"), c("f4-25") + 0.0, c("f4-27"),
     c("f4-29"), c("f4-30"), c("f4-31"), END]
# shot numbers: 0 card | 1 Turner | 2 Wilson title | 3 subtitle | 4 plate | 5 plate, Dalton | 6 collage | 7 top+disc | 8 letter | 9 quote
#               10 night | 11 Lagerlunda | 12 nine marks | 13 Holmgren | 14 seats | 15 wool | 16 2012 | 17 light | 18 light, Dalton | 19 lamp | 20 eye | 21 eye | 22 door
def hold_card(k, last_word_t):                      # a spoken word card stays 1.25 s past its last word (D4)
    B[k] = max(B[k], fr(last_word_t + 1.25))
    if k + 1 < len(B) and B[k + 1] - B[k] < 2.45: B[k + 1] = fr(B[k] + 2.45)


hold_card(10, wt("top", 50.0))
hold_card(17, wt("alone", 80.0))
B[21] = max(B[21], fr(B[20] + 2.45)); B[13] = max(B[13], fr(B[12] + 2.45))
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
    sub = 8; acc = None
    cols = [(224, 70, 60), (70, 160, 90), (70, 90, 190)]
    for k in range(sub):
        a = ang + blur * 360 * (k / sub) / 3.0
        im = Image.new("RGB", (2 * R + 40, 2 * R + 40), (238, 230, 212)); dr = ImageDraw.Draw(im)
        for j, col in enumerate(cols):
            dr.pieslice((20, 20, 2 * R + 20, 2 * R + 20), a + j * 120, a + (j + 1) * 120, fill=col)
        dr.ellipse((R - 14, R - 14, R + 54, R + 54), fill=(30, 24, 22))
        arr = np.asarray(im, float); acc = arr if acc is None else acc + arr
    return Image.fromarray((acc / sub).astype(np.uint8))


def eye_img():
    im = T.R_eye(0.8, 0.8, 0.0, close=True).convert("RGB")
    im.paste(im.crop((0, 0, W, 130)), (0, 950)); return im                      # the old caption's strip is painted over with grain


def glow(im, cx, cy, r, col, k=0.8):
    """additive coloured light on a dark print (D20: never one tone)"""
    yy, xx = np.mgrid[:H, :W]; g = np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r ** 2))[..., None] * k
    return Image.fromarray((np.asarray(im, float) + g * np.array(col, float)).clip(0, 255).astype(np.uint8))



# ================================================================ v2 art (Sam, 10 Dec 2026: "a lot of the frames look dull ... push our limits to get creative")
from scipy.ndimage import gaussian_filter as _gf
from PIL import ImageDraw as _ID


def cv(fn, blur=1.0):
    m = T.canvas(); d = _ID.Draw(m); fn(d); return _gf(T.cov(m), blur) if blur else T.cov(m)


def scene(holes, Y=None, A=None, Pk=None, cap=None, seed=7, extra_holes=None):
    B = T.field("night")[0] * 1.0; B = B * (1 - np.clip(holes, 0, 1))
    if cap: B = T.caption_cut(B, cap)
    layers = [(B, "black")] + [(x, n) for x, n in ((Y, "yellow"), (A, "aqua"), (Pk, "pink")) if x is not None]
    return T.recon(layers, seed, "RECONSTRUCTION").convert("RGB")


def lampglow(cx, cy, r, k=1.0):
    yy, xx = np.mgrid[:H, :W]; return np.exp(-((xx - cx) ** 2 + (yy - cy) ** 2) / (2 * r ** 2)) * k


def lamps(t, cap="TRAINS AND SHIPS SPOKE IN COLOUR"):
    """shot 4/5: a railway signal and a ship seen bow-on, each lamp lit as it is named; labels by position"""
    u = lambda a: ease((t - a) / 0.35)
    def post(d):
        d.rectangle((470, 330, 494, 930), fill=255); d.rectangle((400, 250, 560, 360), fill=255)           # post and lantern box
        d.polygon([(494, 340), (780, 270), (790, 300), (494, 372)], fill=255)                              # the semaphore arm
        d.rectangle((300, 930, 660, 960), fill=255)
    def ship(d):
        d.polygon([(1180, 700), (1700, 700), (1620, 860), (1260, 860)], fill=255); d.rectangle((1426, 360, 1454, 700), fill=255)   # hull and mast
        d.line((1440, 400, 1260, 690), fill=255, width=7); d.line((1440, 400, 1620, 690), fill=255, width=7)
    holes = cv(lambda d: (post(d), ship(d)), 0.8)
    lamp_r = cv(lambda d: d.ellipse((448, 268, 516, 336), fill=255), 0.8) * u(0.2)          # railway lamp: red
    lamp_p = cv(lambda d: d.ellipse((1550, 630, 1630, 710), fill=255), 0.8) * u(1.0)         # port, seen bow-on at the viewer's right: red
    lamp_s = cv(lambda d: d.ellipse((1240, 630, 1320, 710), fill=255), 0.8) * u(1.6)         # starboard, at the viewer's left: green
    Pk = np.clip(lamp_r + lamp_p + lampglow(482, 302, 120, 0.5) * u(0.2) + lampglow(1590, 670, 150, 0.8) * u(1.0), 0, 1)
    A = np.clip(lamp_s + lampglow(1280, 670, 150, 0.8) * u(1.6), 0, 1)
    lab = lambda txt, x, y, a: T.text_cov(txt, T.F("mono", 30), x, y) * a
    labs = np.maximum.reduce([lab("RAIL · RED = STOP", 540, 600, u(0.5)), lab("PORT · RED", 1580, 900, u(1.3)), lab("STARBOARD · GREEN", 1180, 900, u(1.9))])
    holes = np.maximum(holes, labs)
    return scene(holes, None, A, Pk, cap)


def top_scene(t, blur, cap="A COLOUR TOP: THREE COLOURS, SPUN"):
    """shot 7b: Maxwell's top seen from the side: a spindle, a squashed disc, a handle; the sectors blur to one tone as it spins up"""
    dsc = disc_img(360 * 1.6 * t * (0.3 + 0.7 * ease(t / 2.0)), blur, R=400).convert("RGB")
    ell = dsc.resize((800, 300), Image.LANCZOS); g = T._ground(); d = _ID.Draw(g)
    d.polygon([(950, 560), (970, 560), (962, 760), (958, 760)], fill=(200, 190, 170)); d.rectangle((940, 380, 980, 420), fill=(200, 190, 170))   # spindle ends
    g.paste(ell, (560, 400)); d = _ID.Draw(g)
    for k in range(25):                                                                                      # the rim scale
        x = 560 + 400 + 400 * np.cos(np.pi * k / 24 + np.pi); y = 400 + 150 + 150 * np.sin(np.pi * k / 24 + np.pi) * -1
        d.line((x, y + 148, x, y + 160), fill=(30, 24, 22), width=3)
    d.line((960, 420, 960, 330), fill=(200, 190, 170), width=10); d.ellipse((930, 290, 990, 340), fill=(200, 190, 170))
    return capt(g, cap)


def chair_top(t):
    """shot 9 behind the words: an empty chair, and the top that keeps spinning"""
    g = T._ground(); d = _ID.Draw(g); c_ = (130, 120, 104)
    d.rectangle((280, 640, 640, 700), fill=c_); d.rectangle((280, 360, 340, 700), fill=c_); d.rectangle((300, 700, 340, 900), fill=c_); d.rectangle((580, 700, 620, 900), fill=c_)
    dsc = disc_img(360 * 2.4 * t, 1.0, R=260).convert("RGB").resize((520, 170), Image.LANCZOS); g.paste(dsc, (1180, 700)); d.rectangle((1432, 640, 1448, 700), fill=c_)
    return g


def night_rails(t):
    """shot 10: night; two lamps far down the line grow as they come on (the train sound is under the black)"""
    u = ease(t / 2.4); vp = (960, 560)
    holes = cv(lambda d: ([d.line((vp[0] - 4 + sx * (60 + 700 * u), vp[1], vp[0] + sx * (300 + 520 * u), 1080), fill=255, width=6) for sx in (-1, 1)]), 1.0) * 0.8
    r = 18 + 150 * u * u
    Y = np.clip(lampglow(960 - 30, 560, r, 1.0) + lampglow(960 + 30, 560, r, 1.0), 0, 1)
    holes = np.maximum(holes, np.clip(Y * 1.4, 0, 1) * 0.9)
    return scene(holes, Y, None, None, "SWEDEN · NOVEMBER 1875 · TWO LAMPS ON ONE LINE")


def burst(g, t, cx, cy):
    """an ink burst on impact (pink and saffron), then it fades"""
    u = ease(t / 0.35) * (1 - ease((t - 1.6) / 1.2))
    if u <= 0.01: return g
    rng = np.random.default_rng(5); pts = []
    for k in range(18):
        a = 2 * np.pi * k / 18; rr = (150 + 90 * rng.random()) * (0.4 + 0.6 * u) * (1.0 if k % 2 == 0 else 0.55); pts.append((cx + rr * np.cos(a), cy + rr * np.sin(a)))
    ov = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = _ID.Draw(ov); d.polygon(pts, fill=(236, 90, 150, int(210 * u)))
    pts2 = [(cx + (x - cx) * 0.55, cy + (y - cy) * 0.55) for x, y in pts]; d.polygon(pts2, fill=(255, 190, 60, int(230 * u)))
    out = g.convert("RGBA"); out.alpha_composite(ov); return out.convert("RGB")


def nine_lamps(t):
    """shot 12: nine small lanterns lit one by one, then put out together"""
    out_u = ease((t - 1.5) / 0.7); holes = np.zeros((H, W)); Y = np.zeros((H, W))
    for k in range(9):
        x = 400 + k * 140; lit = ease((t - k * 0.12) / 0.2) * (1 - out_u)
        holes = np.maximum(holes, cv(lambda d, x=x: (d.rectangle((x - 26, 470, x + 26, 560), fill=255), d.line((x - 14, 470, x, 440, x + 14, 470), fill=255, width=6)), 0.8) * 0.9)
        Y = np.maximum(Y, (cv(lambda d, x=x: d.rectangle((x - 16, 484, x + 16, 548), fill=255), 0.8) + lampglow(x, 516, 50, 0.4)) * lit)
    im = scene(holes, Y, None, None, "NINE KILLED")
    for k in range(9):
        lit = ease((t - k * 0.12) / 0.2) * (1 - out_u)
        if lit > 0.02: im = glow(im, 400 + k * 140, 516, 95, (255, 170, 50), 0.95 * lit)
    return glow(im, 960, 520, 700, (150, 30, 80), 0.55 + 0.25 * out_u)


def cab(t):
    """shot 14: the cab of one engine: a window on the night line, two seats, one lamp left lit"""
    holes = cv(lambda d: (d.rectangle((320, 160, 1600, 520), fill=255), ), 0.8) * 0.0
    win = cv(lambda d: d.rectangle((340, 180, 1580, 500), outline=255, width=14), 0.8)
    track = cv(lambda d: [d.line((960 + sx * 40, 360, 960 + sx * (260 + 40 * k), 500), fill=255, width=6) for sx in (-1, 1) for k in (0, 1)], 0.8) * 0.8
    seats = cv(lambda d: [(d.rectangle((x0, 640, x0 + 300, 700), fill=255), d.rectangle((x0, 520, x0 + 60, 700), fill=255), d.rectangle((x0 + 20, 700, x0 + 50, 900), fill=255), d.rectangle((x0 + 250, 700, x0 + 280, 900), fill=255)) for x0 in (420, 1200)], 0.8)
    k = 0.85 + 0.15 * np.sin(t * 5.0); lamp = cv(lambda d: d.ellipse((930, 600, 990, 660), fill=255), 0.8)
    A = np.clip(seats * 0.9, 0, 1); Y = np.clip(lamp * k + lampglow(960, 630, 220 * k, 0.6), 0, 1); Pk = np.clip(lampglow(960, 630, 340, 0.25), 0, 1)
    im = scene(np.maximum(win, track), Y, A, Pk, "THE TWO CABS")
    im = glow(im, 960, 340, 520, (30, 120, 150), 0.8)                         # night blue through the window
    return glow(glow(im, 960, 630, 260 * k, (255, 150, 40), 1.0), 960, 630, 70, (255, 230, 170), 0.9)


def eye_scene(t, stage):
    """shots 20-22: the eye, closed; the saffron cut-line; the door"""
    cx, cy, r = 1010, 520, 400
    ball = cv(lambda d: (d.ellipse((cx - r, cy - r, cx + r, cy + r), outline=255, width=11), d.line((cx + r - 4, cy + 12, cx + r + 160, cy + 40, cx + r + 250, cy + 34), fill=255, width=14), d.arc((cx - r - 120, cy - 240, cx - r + 160, cy + 240), 100, 260, fill=255, width=9)), 1.0)
    lid = cv(lambda d: d.chord((cx - r + 6, cy - r + 6, cx + r - 6, cy + r - 6), 180, 360, fill=255), 1.0)
    lash = cv(lambda d: [d.line((cx - 330 + 60 * k, cy - 10, cx - 340 + 62 * k, cy + 36), fill=255, width=6) for k in range(12)], 0.8)
    holes = ball; Pk = lid * 0.75; A = lampglow(cx, cy + 190, 190, 0.55); Y = np.zeros((H, W))
    if stage == 20:
        holes = np.maximum(holes, lash)
    if stage >= 21:
        u = ease(t / 3.0); n = max(2, int(60 * u)); ang = np.linspace(np.pi * 1.1, np.pi * (1.1 + 0.9 * u), n)
        Y = cv(lambda d: d.line([(cx + (r + 22) * np.cos(a), cy + (r + 22) * np.sin(a)) for a in ang], fill=255, width=12), 1.0)
        Y = np.maximum(Y, lampglow(cx + (r + 22) * np.cos(ang[-1]), cy + (r + 22) * np.sin(ang[-1]), 26, 0.9)); Pk = lid * 0.35
    if stage == 22:
        u = ease(t / 6.0); w_ = 40 + 170 * u
        door = cv(lambda d: (d.rectangle((900, 300, 1200, 780), outline=255, width=8), d.polygon([(900, 300), (900 + w_, 330), (900 + w_, 760), (900, 780)], fill=255)), 0.8)
        spill = cv(lambda d: d.polygon([(1200, 330), (1900, 120), (1900, 980), (1200, 760)], fill=255), 14) * u * 0.6
        sil = cv(lambda d: (d.ellipse((1010, 430, 1090, 520), fill=255), d.polygon([(980, 780), (1010, 540), (1090, 540), (1120, 780)], fill=255)), 0.8)
        holes = np.maximum(holes, door); Y = np.clip(spill + lampglow(1050, 520, 200, 0.5) * u, 0, 1); holes = np.maximum(holes, np.clip(spill, 0, 1) * 0.3); Pk = lid * 0.2
        holes = np.clip(holes - sil * 0.9, 0, 1)
    cap = {20: "THE EYE, CLOSED", 21: "WHERE A CUT WOULD GO", 22: "A WAY IN"}[stage]
    im = scene(holes, Y, A, Pk, cap, seed=stage)
    if stage == 20: im = glow(glow(im, cx, cy - 180, 380, (200, 40, 110), 0.9), cx, cy + 220, 260, (30, 140, 150), 0.7)
    return im


import newstyles_ch4 as NS
LAMP_M = lambda x, y: (x - 960) ** 2 + (y - 430) ** 2 < 130 ** 2 or (905 < x < 1015 and 540 < y < 690)
EYE_M = lambda x, y: (((x - 960) / 330) ** 2 + ((y - 490) / 170) ** 2 < 1 and not ((x - 960) ** 2 + (y - 490) ** 2 < 70 ** 2)) or (x - 960) ** 2 + (y - 490) ** 2 < 32 ** 2

EYE_M2 = lambda x, y: (((x - 1180) / 470) ** 2 + ((y - 540) / 240) ** 2 < 1 and not ((x - 1180) ** 2 + (y - 540) ** 2 < 100 ** 2)) or (x - 1180) ** 2 + (y - 540) ** 2 < 44 ** 2

def build4():
    T.BAKE = False
    # ---- 0 chapter card
    run(0, "chapter_card", lambda t, d: T.CHAPTER_PRINT(4, "Signals", "1855–1875", {k: ease((t - a) / 0.3) for k, a in {"aqua": 0.15, "pink": 0.9, "black": 2.0}.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter four Signals", "t_in": 1.0, "t_out": round(CUT[1] - CUT[0], 2), "box": [250, 330, 1760, 720], "anim": "print"})
    # ---- 1 Turner: the train arrives before the words
    tp = T.cover(S + "turner_rain_steam_speed_1844.jpg", None, (0.5, 0.5))
    run(1, "painting", lambda t, d: panc(tp, t, d, 1.3, (700, 560), (1250, 560)), move=PAN(1.3, 550), src="TURNER · RAIN, STEAM AND SPEED · 1844 · NATIONAL GALLERY, LONDON", scale="wide")
    # ---- 2 Wilson title page, tilt down it
    WT = S + "wilson1855_title.jpg"; wtall = tall(WT, (0, 150, 2510, 3000), 1100)
    run(2, "document", lambda t, d: tdark(panc(wtall, t, d, 1.0, (960, 540), (960, wtall.height - 540))), move=PAN(1.0, 0, wtall.height - 1080),
        src="WILSON · RESEARCHES ON COLOUR-BLINDNESS · EDINBURGH, 1855", scale="medium", foley="page")
    # ---- 3 the subtitle, cobalt underline on "danger"
    doc_shot(3, WT, "danger attending", "WILSON, 1855 · THE SUBTITLE", 1100, -0.6, wt("danger", 10.0), 1.05, "close", isolate=True, mode="pan")
    # ---- 4 / 5 the plate of signal colours (Holmgren's own colour plate), then the same plate as a colour-blind eye sees it
    HP = S + "holmgren1877_wool_plate.jpg"
    plate = DS.piece(T.grade(Image.open(HP).convert("RGB")).crop((60, 120, 1990, 2400)), 900, -1.5, seed=21, torn="none")
    G4 = T._ground()
    f4 = lambda t, d: slide(G4, [(plate, (2500, 560), (1060, 560), 0.0, 0.9)], t, drift=(10.0, -3.0))
    run(4, "object", f4, move=SLIDEM, src="HOLMGREN · COLOUR PLATE · STOCKHOLM, 1877 · WELLCOME COLLECTION", scale="medium")
    f5 = lambda t, d: T.dv_wipe(NS.dot_plate(LAMP_M, t, seed=3, cy=490, R=400, build=1.0, label="A RED LAMP IN THE DOTS · RECONSTRUCTION"), ease((t - 1.3) / 1.2), keep=False)
    run(5, "reconstruction", f5, move=LOCKM, src="RECONSTRUCTION · A COLOUR-DOT PLATE", scale="close", extra={"keep_tab": True}); cap(5, [660, 975, 1260, 1025])
    # ---- 6 collage: Maxwell, and the book's page with his letter
    mx = DS.piece(T.grade(Image.open(S + "maxwell_stodart1881_wellcome.jpg").convert("RGB")).crop((160, 380, 1440, 1620)), 760, -2.5, seed=22, torn="both")
    lt = DS.piece(T.grade(Image.open(S + "wilson1855_p153_maxwell_letter.jpg").convert("RGB")).crop((120, 180, 2300, 2400)), 700, 3.0, seed=23, torn="top")
    t6 = wt("maxwell", 22.0) - CUT[6]; G6 = T._ground()
    f6 = lambda t, d: slide(G6, [(lt, (-600, 560), (640, 560), 0.0, 0.9), (mx, (2500, 520), (1330, 520), max(0.6, t6 - 0.3), 0.9)], t, drift=(7.0, -2.0))
    run(6, "collage", f6, move=LOCKM, src="WILSON, 1855, P. 153 · MAXWELL, ENGRAVING 1881 · WELLCOME COLLECTION", scale="medium", foley="paper", extra={"build": [0.0, round(max(0.6, t6 - 0.3), 2)]})
    # ---- 7 the top: a real photograph, then the demonstration on the viewer's own eyes
    ph = DS.piece(T.grade(Image.open(S + "maxwell_with_top_commons.jpg").convert("RGB")), 700, 2.0, seed=24, torn="none")
    s7 = fr(wt("spin", 26.5) - 0.2); G7 = T._ground(); tsp = wt("spin", 26.5) - s7; tme = wt("measure", 30.0) - s7
    def f7a(t, d): return slide(G7, [(ph, (2400, 560), (960, 560), 0.0, 0.9)], t, drift=(8.0, -2.0))
    def f7b(t, d):
        return top_scene(t, ease(t / max(0.5, tme)))
    split(7, s7, dict(kind="object", render=f7a, move=SLIDEM, src="MAXWELL WITH HIS COLOUR TOP · WIKIMEDIA COMMONS", scale="medium"),
          dict(kind="object", render=f7b, move=LOCKM, src="OUR DISC · THREE COLOURS, SPUN", scale="wide", extra={"build": [0.0, round(tme, 2)]}))
    # ---- 8 his letter
    lt8 = sheet(S + "wilson1855_p159_maxwell_signed.jpg", 1500, -1.0, (960, 560), box=(100, 420, 2400, 1750))
    run(8, "document", lambda t, d: tdark(panc(lt8, t, d, 1.3, (700, 700), (1020, 460))), move=PULL(1.3), src="MAXWELL · HIS SIGNED LETTER · IN WILSON, 1855, P. 159", scale="close", foley="page")
    # ---- 9 ONE held quote card, the top beside an empty chair
    f9, m9 = quote(9, ["I have got a good specimen", "of colour blindness in my class.", "I experimented on him yesterday.", "He is absent today.", "I hope not in fear of the top."],
                   wt("specimen", 37.0), dict(kicker="MAXWELL TO P. G. TAIT · 1859", size=62))
    faint = T.cover(S + "maxwell_with_top_commons.jpg", None, (0.5, 0.45))
    def f9b(t, d):
        bg = np.asarray(cam(faint, 1.25, 860 + 200 * ease(t / d), 540).convert("RGB"), np.float32) * 0.18
        bg = np.maximum(bg, np.asarray(chair_top(t).convert("RGB"), np.float32) * 0.30)
        return Image.fromarray(np.maximum(np.asarray(f9(t, d).convert("RGB"), np.float32), bg).astype(np.uint8))
    run(9, "quote_card", f9b); META["shots"][-1]["text"].append(m9)
    # ---- 10 night, with the train under the black
    NIGHT = glow(glow(T._ground(), 1500, 620, 180, (255, 170, 70), 0.9), 1500, 620, 40, (255, 230, 170), 0.7)
    run(10, "reconstruction", lambda t, d: night_rails(t), move=LOCKM, src="RECONSTRUCTION · SWEDEN · NOVEMBER 1875", scale="wide", extra={"keep_tab": True}); cap(10, [660, 975, 1260, 1025])
    # ---- 11 Lagerlunda
    lg = DS.piece(T.grade(Image.open(S + "lagerlunda_wreck_1875.jpg").convert("RGB")), 700, -1.0, seed=25, torn="none")
    G11 = T._ground()
    run(11, "place", lambda t, d: burst(slide(G11, [(lg, (2700, 540), (960, 540), 0.0, 1.0)], t, drift=(12.0, -2.0)), t - 1.6, 1100, 560), [(lower3("Lagerlunda, Sweden", "NOVEMBER 1875"), 0.5, CUT[12] - CUT[11] - 0.35, "lower_third", "Lagerlunda Sweden November 1875", [110, 832, 900, 960])],
        SLIDEM, "THE WRECK AT LAGERLUNDA · 1875 · PUBLIC DOMAIN", "medium")
    # ---- 12 nine marks
    run(12, "reconstruction", lambda t, d: nine_lamps(t), move=LOCKM, src="RECONSTRUCTION · NINE KILLED", scale="medium", extra={"keep_tab": True}); cap(12, [660, 975, 1260, 1025])
    # ---- 13 Holmgren
    hp = T.PORTRAIT(S + "holmgren_photo_V0026573.jpg", (0, 120, 1600, 1900), "Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA", "PHOTOGRAPH, 1892 · WELLCOME COLLECTION", h=1000, x=700)
    run(13, "portrait", lambda t, d: panc(hp, t, d, 1.12, (900, 540), (1020, 540)), [(lower3("Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA"), 0.5, CUT[14] - CUT[13] - 0.35, "lower_third", "Frithiof Holmgren physiologist Uppsala", [110, 832, 900, 960])],
        PAN(1.12, 120), "HOLMGREN · PHOTOGRAPH · WELLCOME COLLECTION", "medium")
    # ---- 14 two empty cab seats and the lamp
    run(14, "reconstruction", lambda t, d: cab(t), move=LOCKM, src="RECONSTRUCTION · THE TWO CABS", scale="wide", extra={"keep_tab": True}); cap(14, [660, 975, 1260, 1025])
    # ---- 15 wool
    yp = T.cover(S + "yarn_unsplash_k8.jpg", None, (0.5, 0.5))
    run(15, "object", lambda t, d: panc(yp, t, d, 1.0 + 0.0, (960, 540), (960, 540)) if False else cam(yp, 1.0 + 0.3 * (1 - ease(t / d)), 700 + 260 * ease(t / d), 540), move=PULL(1.3), src="COLOURED YARN · PHOTO K8 / UNSPLASH · STAND-IN FOR HOLMGREN'S WOOL", scale="close")
    # ---- 16 the 2012 line
    f16, m16 = quote(16, ["It “cannot be attributed to", "color blindness alone.”"], wt("cannot", 74.0), dict(kicker="A REVIEW OF THE CRASH · 2012", size=84))
    lgf = T.cover(S + "lagerlunda_wreck_1875.jpg", None, (0.5, 0.5))
    def f16b(t, d):
        bg = np.asarray(cam(lgf, 1.3, 760 + 300 * ease(t / d), 540).convert("RGB"), np.float32) * 0.2
        return Image.fromarray(np.maximum(np.asarray(f16(t, d).convert("RGB"), np.float32), bg).astype(np.uint8))
    run(16, "quote_card", f16b, move=SLIDEM); META["shots"][-1]["text"].append(m16)
    # ---- 17 / 18 a traffic light today, then as a colour-blind eye sees it
    tl_ = T.cover(S + "trafficlight_unsplash_beamer.jpg", None, (0.5, 0.5))
    f17 = lambda t, d: L_.motes(cam(tl_, 1.08, 960 - 40 + 80 * ease(t / d), 540), [(0, 0), (1920, 0), (1920, 1080), (0, 1080)], CUT[17] + t, n=40)
    run(17, "object", f17, move=PAN(1.08, 80), src="A TRAFFIC LIGHT · TODAY · PHOTO DREW BEAMER / UNSPLASH", scale="wide")
    f18 = lambda t, d: T.dv_wipe(L_.motes(cam(tl_, 1.3, 760 + 120 * ease(t / d), 700 - 120 * ease(t / d)), [(0, 0), (1920, 0), (1920, 1080), (0, 1080)], CUT[18] + t, n=90), ease((t - 0.8) / 1.1), keep=False)
    run(18, "object", f18, move=PAN(1.3, 120), src="THE SAME LIGHT · SIMULATED COLOUR-BLIND VISION", scale="medium")
    # ---- 19 the lamp held alone
    lamp = T.cover(S + "trafficlight_unsplash_beamer.jpg", None, (0.5, 0.2), zoom=2.0)
    def f19(t, d):
        im = L_.motes(cam(lamp, 1.2, 800 + 320 * ease(t / d), 540), [(0, 0), (1920, 0), (1920, 1080), (0, 1080)], CUT[19] + t, n=110)
        return Image.fromarray((np.asarray(im, float) * (0.93 + 0.07 * np.sin(t * 2.2))).clip(0, 255).astype(np.uint8))
    run(19, "object", f19, move=PAN(1.2, 320), src="THE LAMP · TODAY", scale="close")
    # ---- 20 / 21 the eye returns, closed
    EYE = eye_img()
    run(20, "reconstruction", lambda t, d: eye_scene(t, 20), move=PULL(1.15), src="RECONSTRUCTION · THE EYE, SEALED", scale="close", extra={"keep_tab": True}); cap(20, [660, 975, 1260, 1025])
    run(21, "reconstruction", lambda t, d: NS.dot_plate(EYE_M2, t, seed=5, cx=1180, cy=540, R=620, build=1.4, label="THE EYE, IN DOTS · RECONSTRUCTION", spin=0.06), move=LOCKM, src="RECONSTRUCTION · A COLOUR-DOT PLATE", scale="medium", extra={"keep_tab": True}); cap(21, [660, 975, 1260, 1025])
    # ---- 22 a door in the eye, ajar, a silhouette behind it
    run(22, "reconstruction", lambda t, d: eye_scene(t, 22), move=SLIDEM, src="RECONSTRUCTION · A DOOR INTO THE EYE", scale="wide", extra={"keep_tab": True}); cap(22, [660, 975, 1260, 1025])


build4()
ch4 = META["shots"]
json.dump({**META, "shots": ch4, "science": False, "returns_carry": 0.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch4_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "shots", len(ch4))

if PLAN or STILLS: sys.exit(0)

# ---------------------------------------------------------------- sound: voice at CARD, then room tone and foley if the SFX folder is there
import subprocess
SR = 48000; N = int(END * SR) + SR


def load(p, start=0.0, dur=None):
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(args, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def put(dst, a, t, gain_db=0.0):
    i = int(t * SR); m = min(len(a), len(dst) - i)
    if m > 0: dst[i:i + m] += a[:m] * 10 ** (gain_db / 20)


voice = np.zeros((N, 2), np.float32); put(voice, load(os.path.join(VDIR, "04_signals_paced_160wpm.wav")), O4)
fx = np.zeros((N, 2), np.float32)
rt = os.path.join(SFX, "SFX-014_room_tone_mk3080.wav")
if os.path.exists(rt):
    room = load(rt); room = np.tile(room, (int(np.ceil(N / len(room))) + 1, 1))[:N]; fx += room * 10 ** (-24 / 20)
else: print("no room tone found: voice only")
from scipy.io import wavfile
wavfile.write(f"{OUT}/act_audio.wav", SR, (voice + fx).astype(np.float32)); wavfile.write(f"{OUT}/voice.wav", SR, voice.astype(np.float32))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", f"{OUT}/act_audio.wav", "-t", f"{NF[0] / FPS:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/act.mp4"], check=True)
print("done", NF[0])
