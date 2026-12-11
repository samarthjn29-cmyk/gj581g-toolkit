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
B = [0.0, O4, c("f4-02"), c("f4-05"), c("f4-07"), c("f4-08"), c("f4-12"), c("f4-16"), fr(wt("collide", 55.0) - 0.2), c("f4-20"),
     c("f4-21"), c("f4-22"), c("f4-23"), c("f4-24"), c("f4-30"), c("f4-31"), END]
# v3 shots: 0 card | 1 Turner | 2 Wilson | 3 KEY plate | 4 Maxwell | 5 top+disc | 6 quote | 7 night | 8 wreck | 9 Holmgren | 10 seats | 11 wool | 12 2012 | 13 payoff | 14 eye | 15 door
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


def build4():
    T.BAKE = False
    # ---- 0 chapter card
    run(0, "chapter_card", lambda t, d: T.CHAPTER_PRINT(4, "Signals", "1855–1875", {k: ease((t - a) / 0.3) for k, a in {"aqua": 0.15, "pink": 0.9, "black": 2.0}.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter four Signals", "t_in": 1.0, "t_out": round(CUT[1] - CUT[0], 2), "box": [250, 330, 1760, 720], "anim": "print"})
    # ---- 1 Turner
    tp = T.cover(S + "turner_rain_steam_speed_1844.jpg", None, (0.5, 0.5))
    run(1, "painting", lambda t, d: panc(tp, t, d, 1.3, (700, 560), (1250, 560)), move=PAN(1.3, 550), src="TURNER · RAIN, STEAM AND SPEED · 1844 · NATIONAL GALLERY, LONDON", scale="wide")
    # ---- 2 Wilson title page then the subtitle, one camera travel
    HT = tall(S + "wilson1855_halftitle_leeds.jpg", (0, 600, 1206, 1400), 1240, pad=170)
    wtall = tall(S + "wilson1855_title_leeds.jpg", (0, 1050, 1786, 2963), 1000, pad=60)
    s2 = fr(LS["f4-04"] - 0.1) if "f4-04" in LS else fr(15.3)
    def f2a(t, d): return tdark(cam(HT, 1.0 + 0.05 * ease(t / d), 960, 570))
    def f2b(t, d): return tdark(cam(wtall, 1.0 + 0.04 * ease(t / d), 960, 560))
    split(2, s2, dict(kind="document", render=f2a, move=LOCKM, src="WILSON · RESEARCHES ON COLOUR-BLINDNESS · EDINBURGH, 1855", scale="medium"),
          dict(kind="document", render=f2b, move=LOCKM, src="WILSON · THE SUBTITLE · EDINBURGH, 1855", scale="medium"))
    # ---- 3 KEY IMAGE v4: a ship's lights and a railway signal in the night; the colour-blind wipe makes red and green the same
    tw3 = LS["f4-06"] - CUT[3] + 0.1
    RED, GRN = (240, 56, 44), (48, 214, 120)
    def scene3(u):
        g = T._ground(); a_ = np.asarray(g, np.float32); yy = np.linspace(0, 1, H)[:, None, None]
        a_ = a_ * (0.55 + 0.6 * yy) + np.array([0, 4, 12], np.float32) * (1 - yy)                        # a night sky, a little blue at the top
        a_[820:, :960] = a_[820:, :960] * 0.55 + np.array([4, 8, 16], np.float32)                         # the sea
        a_[820:, 960:] = a_[820:, 960:] * 0.7 + np.array([6, 5, 4], np.float32)                           # the embankment
        g = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(g)
        rs = np.random.default_rng(3)
        for _ in range(70): x, y = int(rs.uniform(0, 1920)), int(rs.uniform(0, 520)); d.point((x, y), fill=(120, 124, 140))
        d.line((0, 820, 960, 820), fill=(34, 40, 52), width=3)
        d.line((960, 820, 960, 1080), fill=(10, 10, 10), width=3)
        SX = lambda x: 520 + (x - 520) * 1.45
        SY = lambda y: 880 + (y - 880) * 1.45
        P = lambda pts: [(SX(x), SY(y)) for x, y in pts]
        d.polygon(P([(150, 880), (900, 880), (820, 990), (240, 990)]), fill=(26, 28, 34), outline=(52, 56, 66))        # hull, bow-on
        d.polygon(P([(330, 880), (720, 880), (690, 760), (360, 760)]), fill=(34, 36, 44), outline=(52, 56, 66))
        d.rectangle([SX(500), SY(520), SX(538), SY(760)], fill=(30, 32, 40)); d.polygon(P([(440, 610), (598, 610), (519, 520)]), fill=(30, 32, 40))
        for x0 in (1260, 1640):                                                                           # two signal posts
            d.rectangle((x0 - 12, 300, x0 + 12, 880), fill=(62, 56, 50)); d.rectangle((x0 - 74, 310, x0 + 74, 480), fill=(48, 42, 38), outline=(110, 100, 88), width=4)
            for yy_ in range(380, 880, 70): d.line((x0 - 12, yy_, x0 + 12, yy_ + 35), fill=(36, 32, 28), width=3)
        lights = ((SX(375), SY(800), RED, 24), (SX(665), SY(800), GRN, 24), (SX(519), SY(610), (255, 236, 190), 16), (1260, 395, RED, 42), (1640, 395, GRN, 42))
        for (x, y, col, r) in lights:
            d.ellipse((x - r, y - r, x + r, y + r), fill=tuple(int(c * (0.35 + 0.65 * u)) for c in col))
        for (x, y, col, r) in lights:
            g = glow(g, x, y, r * 2.2, col=col, k=0.55 * u)
            if y < 840 and x < 960:                                                                      # its reflection in the water
                for k_, dy in enumerate(range(0, 200, 14)):
                    dd = ImageDraw.Draw(g); w_ = max(2, int(r * 0.9 - k_ * 0.8)); sh = int(8 * np.sin(k_ * 1.3 + x))
                    dd.line((x - w_ + sh, 890 + dy, x + w_ + sh, 890 + dy), fill=tuple(int(c * 0.35 * u * (1 - dy / 220)) for c in col), width=3)
        d = ImageDraw.Draw(g); fnt = T.F("mono", 28)
        d.text((520, 1030), "A SHIP'S LIGHTS", font=fnt, fill=T.CREAM, anchor="mm"); d.text((1450, 1030), "A RAILWAY SIGNAL", font=fnt, fill=T.CREAM, anchor="mm")
        return g
    def f3(t, d): return wipe(scene3(ease(t / 0.9)), ease((t - tw3) / 1.1))
    run(3, "object", f3, move=LOCKM, src="NIGHT SIGNALS · DRAWN FOR THIS FILM", scale="wide", extra={"build": [0.0, 0.9]}); cap(3, [330, 1005, 710, 1055]); cap(3, [1230, 1005, 1670, 1055])
    # ---- 4 Maxwell collage: young Maxwell (undated) + the book's page with his letter
    mx = DS.piece(T.grade(Image.open(S + "maxwell_with_top_commons.jpg").convert("RGB")), 760, -2.5, seed=22, torn="both")
    lt = DS.piece(T.grade(Image.open(S + "wilson1855_p153_maxwell_letter.jpg").convert("RGB")).crop((120, 180, 2300, 2400)), 700, 3.0, seed=23, torn="top")
    t4 = wt("maxwell", 22.0) - CUT[4]; G4 = T._ground()
    f4 = lambda t, d: slide(G4, [(lt, (-600, 560), (640, 560), 0.0, 0.9), (mx, (2500, 520), (1330, 520), max(0.6, t4 - 0.3), 0.9)], t, drift=(7.0, -2.0))
    run(4, "collage", f4, move=LOCKM, src="WILSON, 1855, P. 153 · JAMES CLERK MAXWELL · WIKIMEDIA COMMONS", scale="medium", foley="paper", extra={"build": [0.0, round(max(0.6, t4 - 0.3), 2)]})
    # ---- 5 the colour top: Maxwell's own 1855 plate, then the demonstration on the viewer's own eyes
    pl = DS.piece(T.grade(Image.open(S + "maxwell1855_plateVI.jpg").convert("RGB")).crop((150, 170, 1450, 1050)), 900, -1.0, seed=26, torn="none")
    s5 = fr(wt("spin", 26.5) - 0.2); G5 = T._ground(); tme = wt("measure", 30.0) - s5
    def f5a(t, d): return slide(G5, [(pl, (2600, 560), (960, 560), 0.0, 0.9)], t, drift=(8.0, -2.0))
    def f5b(t, d):
        ang = 360 * 1.6 * t * (0.3 + 0.7 * ease(t / 2.0)); dsc = disc_img(ang, ease(t / min(max(0.5, tme), 4.2)))
        g = T._ground(); k_ = 1.0 + 0.3 * ease((t - 4.4) / 3.0); dsc = dsc.resize((int(dsc.width * k_), int(dsc.height * k_)), Image.LANCZOS); T._lay(g, Image.merge("RGBA", (*dsc.split(), Image.new("L", dsc.size, 255))), (960, 540))
        if t > 4.4: u_ = ease((t - 4.4) / 0.5); ImageDraw.Draw(g).text((960, 1000), "THREE COLOURS · ONE TONE", font=T.F("mono", 28), fill=tuple(int(c * u_) for c in T.CREAM), anchor="mm")
        return g
    split(5, s5, dict(kind="object", render=f5a, move=SLIDEM, src="MAXWELL · THE COLOUR TOP · TRANS. ROYAL SOCIETY OF EDINBURGH · 1855", scale="medium"),
          dict(kind="object", render=f5b, move=LOCKM, src="OUR DISC · THREE COLOURS, SPUN", scale="wide", extra={"build": [0.0, round(tme, 2)]}))
    # ---- 6 ONE held quote card, an empty chair behind it
    f6, m6 = quote(6, ["I have got a good specimen", "of colour blindness in my class.", "I experimented on him yesterday.", "He is absent today.", "I hope not in fear of the top."],
                   wt("specimen", 37.0), dict(kicker="MAXWELL TO P. G. TAIT · 1859", size=70))
    CH = chair_img()
    def f6b(t, d):
        bg = np.asarray(CH, np.float32) * 0.16
        return Image.fromarray(np.maximum(np.asarray(f6(t, d).convert("RGB"), np.float32), bg).astype(np.uint8))
    run(6, "quote_card", lambda t, d: f6(t, d)); META["shots"][-1]["text"].append(m6)
    # ---- 7 v4: a Swedish November night, snow and hills, two locomotives on one line closing on each other, their lamps throwing beams down the rails
    dl = CUT[7 + 1] - CUT[7]
    rs7 = np.random.default_rng(11); STARS = [(int(rs7.uniform(0, 1920)), int(rs7.uniform(0, 470)), int(rs7.uniform(70, 150))) for _ in range(90)]
    def base7():
        g = T._ground(); a_ = np.asarray(g, np.float32); yy = np.linspace(0, 1, H)[:, None, None]
        a_ = a_ * (0.5 + 0.7 * yy) + np.array([0, 5, 16], np.float32) * (1 - yy)
        a_[600:] = a_[600:] * 0.6 + np.array([14, 16, 22], np.float32)                                    # snow
        g = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)); d = ImageDraw.Draw(g)
        for x, y, v in STARS: d.point((x, y), fill=(v, v, v + 14))
        pts = [(0, 560)] + [(x, 540 - 50 * np.sin(x / 260.0) - 28 * np.sin(x / 97.0 + 1)) for x in range(0, 1941, 40)] + [(1920, 600), (0, 600)]
        d.polygon(pts, fill=(8, 9, 12))                                                                    # low hills
        for x in range(60, 1920, 140):                                                                      # fir trees
            h_ = 40 + 30 * ((x * 7) % 5) / 4; d.polygon([(x, 560), (x - 16, 575), (x + 16, 575)], fill=(6, 7, 9)); d.polygon([(x, 540 - h_ * 0.3), (x - 14, 568), (x + 14, 568)], fill=(6, 7, 9))
        d.rectangle((0, 640, 1920, 650), fill=(30, 32, 38)); d.rectangle((0, 668, 1920, 676), fill=(30, 32, 38))      # the two rails
        for x in range(0, 1920, 46): d.polygon([(x, 676), (x + 30, 676), (x + 34, 690), (x - 4, 690)], fill=(16, 14, 14))   # sleepers
        return g
    B7 = base7()
    def loco(g, x, face, a):
        """a small locomotive in silhouette; x is its headlamp, face = +1 faces right"""
        d = ImageDraw.Draw(g); m = lambda dx: x - face * dx; col = (9, 9, 12)
        d.rectangle((min(m(0), m(240)), 560, max(m(0), m(240)), 640), fill=col)                                  # boiler
        d.rectangle((min(m(180), m(215)), 520, max(m(180), m(215)), 562), fill=col)                               # cab roof
        d.polygon([(m(40), 560), (m(26), 520), (m(56), 520)], fill=col)                                           # funnel
        d.rectangle((min(m(300), m(240)), 540, max(m(300), m(240)), 640), fill=col)                               # tender
        for dx in (30, 90, 150, 215): d.ellipse((m(dx) - 20, 630, m(dx) + 20, 670), fill=col)
        return g
    def f7(t, d):
        k = ease((t - 1.0) / max(1.0, d - 1.2)); a = ease((t - 0.6) / 1.0)
        g = B7.copy()
        if a <= 0: return Image.fromarray((np.asarray(g, np.float32) * 0).astype(np.uint8))
        xl, xr = 340 + 400 * k, 1580 - 400 * k
        g = loco(g, xl, 1, a); g = loco(g, xr, -1, a)
        arr = np.asarray(g, np.float32)
        arr *= (0.25 + 0.75 * a)
        for x, fc in ((xl, 1), (xr, -1)):                                                                  # a beam down the line
            xs = np.arange(1920); dist = (xs - x) * fc; m = np.clip(dist / 1100.0, 0, 1)
            b = (np.exp(-m * 2.2) * (dist > 0))[None, :] * np.exp(-((np.arange(H)[:, None] - 624) / (14 + 70 * m[None, :] + 6)) ** 2)
            arr += b[..., None] * np.array([255, 205, 130], np.float32) * 0.28 * a
        g = Image.fromarray(np.clip(arr, 0, 255).astype(np.uint8))
        for x in (xl, xr): g = glow(g, x, 590, 28 + 18 * k, k=a)
        fog = np.asarray(g, np.float32); fog[560:700] += 5 + 4 * np.sin(np.arange(1920)[None, :, None] / 190.0 + t * 0.4)
        return Image.fromarray(np.clip(fog, 0, 255).astype(np.uint8))
    run(7, "place", f7, move=LOCKM, src="SWEDEN · NIGHT · NOVEMBER 1875", scale="wide")
    # ---- 8 the wreck, nine lanterns going out
    lg = DS.piece(T.grade(Image.open(S + "lagerlunda_wreck_1875.jpg").convert("RGB")), 560, -1.0, seed=25, torn="none")
    t8 = LS["f4-19"] - CUT[8] + 0.2
    def f8(t, d):
        g = T._ground(); T._lay(g, lg, (960, 440))
        for k in range(9):
            on = 1.0 - ease((t - (t8 + 0.12 * k)) / 0.35)
            g = glow(g, 1000 + k * 90, 905, 16, k=max(0.0, on))
        return g
    run(8, "place", f8, [(lower3("Lagerlunda, Sweden", "NOVEMBER 1875"), 0.4, CUT[9] - CUT[8] - 0.35, "lower_third", "Lagerlunda Sweden November 1875", [110, 832, 900, 960])],
        SLIDEM, "THE WRECK AT LAGERLUNDA · 1875", "medium")
    # ---- 9 Holmgren (no date on screen: unverified)
    hp = T.PORTRAIT(S + "holmgren_photo_V0026573.jpg", (0, 120, 1600, 1900), "Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA", "PHOTOGRAPH · WELLCOME COLLECTION", h=1000, x=1250)
    run(9, "portrait", lambda t, d: panc(hp, t, d, 1.12, (900, 540), (1020, 540)), [(lower3("Frithiof Holmgren", "PHYSIOLOGIST · UPPSALA"), 0.5, CUT[10] - CUT[9] - 0.35, "lower_third", "Frithiof Holmgren physiologist Uppsala", [110, 832, 900, 960])],
        PAN(1.12, 120), "HOLMGREN · PHOTOGRAPH · WELLCOME COLLECTION", "medium")
    # ---- 10 v5: two lanterns, the driver and the man who oiled the engine; they go out on "Both had died"
    YY, XX = np.mgrid[0:H, 0:W]
    def lantern(cx, on):
        X = (XX - cx) / 0.95 + 960; Y = (YY - 540) / 0.95 + 570
        dx, dy = (X - 960) / 0.93, (Y - 570) / 0.93; r2 = dx * dx + (dy + 300) ** 2
        m = ((r2 > 45 ** 2) & (r2 < 95 ** 2) & (dy < -215)) | ((abs(dx) < 26) & (dy > -240) & (dy < -190)) | ((dy >= -200) & (dy < -120) & (abs(dx) < 80 + (dy + 200) * 1.1))
        m |= (dy >= -120) & (dy < 250) & (abs(dx) < 155) & ~((abs(dx) < 100) & (dy > -60) & (dy < 185)); m |= (dy >= 250) & (dy < 310) & (abs(dx) < 195)
        glass = ((dx / 100) ** 2 + ((dy - 62) / 125) ** 2 < 1) & (dy > -60) & (dy < 185)
        return m, glass, dx, dy
    LAN = {cx: lantern(cx, 1) for cx in (560, 1360)}
    t_out1, t_out2, t_txt = LS["f4-21"] - CUT[10] + 0.05, LS["f4-21"] - CUT[10] + 0.75, LS["f4-21"] - CUT[10] + 1.5
    def f10(t, d):
        a_ = np.asarray(T._ground(), np.float32) * 0.8
        for cx, tout in ((560, t_out1), (1360, t_out2)):
            m, glass, dx, dy = LAN[cx]; on = 1.0 - ease((t - tout) / 0.5); fl = 1.0 + 0.04 * np.sin(t * 9 + cx)
            a_[m] = np.array([52, 46, 40]) * (0.7 + 0.3 * on)
            if on > 0.01:
                g = np.exp(-(dx ** 2 / 100 ** 2 + (dy - 62) ** 2 / 125 ** 2) * 0.9); a_ += g[..., None] * np.array([255, 170, 80], np.float32) * 0.55 * on * fl
                a_ += (np.exp(-(((XX - cx) ** 2 + (YY - 585) ** 2) / 380.0 ** 2) * 1.4))[..., None] * np.array([255, 150, 60], np.float32) * 0.25 * on
            a_[glass] = np.array([26, 22, 20]) * (1 - on) + np.array([255, 214, 140]) * on
        im = Image.fromarray(np.clip(a_, 0, 255).astype(np.uint8)); dd = ImageDraw.Draw(im); fnt = T.F("mono", 30)
        for cx, n in ((560, "THE DRIVER"), (1360, "THE MAN WHO OILED THE ENGINE")): dd.text((cx, 930), n, font=fnt, fill=T.CREAM, anchor="mm")
        if t > t_txt: u_ = ease((t - t_txt) / 0.4); dd.text((960, 1010), "BOTH DIED IN THE CRASH · NEITHER WAS EVER TESTED", font=T.F("mono", 26), fill=tuple(int(c * u_) for c in T.CREAM), anchor="mm")
        return im
    run(10, "reconstruction", f10, move=LOCKM, src="TWO MEN, ONE QUESTION · DRAWN FOR THIS FILM", scale="wide")
    # ---- 11 the wool test: the printed table of coloured wools, Roberts 1881
    wsh = DS.piece(T.grade(Image.open(S + "roberts1881_wool_table.jpg").convert("RGB")), 860, -1.0, seed=27, torn="none")
    G11 = T._ground()
    run(11, "object", lambda t, d: slide(G11, [(wsh, (2600, 590), (960, 590), 0.0, 0.6)], t, drift=(10.0, -3.0)), move=SLIDEM, src="COLOURED WOOLS TEST TABLE · ROBERTS, 1881 · WELLCOME COLLECTION", scale="medium")
    # ---- 12 the 2012 line, on the night field
    f12, m12 = quote(12, ["It “cannot be attributed to", "color blindness alone.”"], wt("cannot", 74.0), dict(kicker="A REVIEW OF THE CRASH · 2012", size=84))
    def f12b(t, d):
        g = T._ground()
        return Image.fromarray(np.maximum(np.asarray(f12(t, d).convert("RGB"), np.float32), np.asarray(g, np.float32)).astype(np.uint8))
    run(12, "quote_card", f12b, move=SLIDEM); META["shots"][-1]["text"].append(m12)
    # ---- 13 PAYOFF v4: a real traffic light today (Mixkit timelapse); on "every driver at those signal lamps" the colour-blind wipe crosses the red
    import glob
    VF = sorted(glob.glob("/tmp/sl13/*.jpg")); VC = {}
    def vframe(sec):
        n = len(VF); i = sec * 30.0
        i = i % (2 * n - 2); i = i if i < n else 2 * n - 2 - i                                  # ping-pong, never past the clip
        j = int(i)
        if j not in VC:
            if len(VC) > 12: VC.clear()
            VC[j] = Image.open(VF[j]).convert("RGB")
        return VC[j]
    def vsec(t): return 3.7 + t if t < 6.0 else 9.7 + (t - 6.0) * 0.6
    tw13 = LS["f4-26"] - CUT[13] + 0.1
    LBL = lambda q, txt, u=1.0: (ImageDraw.Draw(q).text((960, 1000), txt, font=T.F("mono", 28), fill=tuple(int(c * u) for c in T.CREAM), anchor="mm"), q)[1]
    def f13(t, d):
        p = T.grade(vframe(vsec(t))); p = cam(p, 1.02 + 0.03 * ease(t / 8.0), 960, 540)
        q = wipe(p, ease((t - tw13) / 1.1)).copy()
        if t < tw13: LBL(q, "A TRAFFIC LIGHT · NORMAL VISION")
        else: LBL(q, "SIMULATION · RED-GREEN COLOUR BLINDNESS")
        return q
    s13 = fr(LS["f4-27"] - 0.2); d7 = CUT[8] - CUT[7]
    def f13b(t, d):
        tt = 1.6 + t / max(0.5, d) * (d7 - 1.6)
        q = f7(tt, d7)
        fade = 1.0 - 0.92 * ease((t - (d - 2.6)) / 1.3)
        return Image.fromarray((np.asarray(q, np.float32) * fade).astype(np.uint8))
    split(13, s13, dict(kind="object", render=f13, move=LOCKM, src="A TRAFFIC LIGHT · TODAY", scale="wide", extra={"build": [0.0, 0.0]}),
          dict(kind="place", render=f13b, move=LOCKM, src="SWEDEN · NIGHT · NOVEMBER 1875", scale="wide"))
    # ---- 14 the sealed eye
    EYE = eye_img()
    run(14, "reconstruction", lambda t, d: cam(EYE, 1.15 - 0.1 * ease(t / d) + 0.015 * np.sin(t * 2.6), 1010, 520), move=PULL(1.15), src="RECONSTRUCTION · THE EYE, SEALED", scale="close", extra={"keep_tab": True})
    # ---- 15 v6: the ending (Sam, 11 Dec: idea A). A plate from 1807 with circles of mixed colours, lamp-lit, one slow push; a fade on the tail
    PLT = Image.open(S + "young1807_v1_plate29_ia.jpg").convert("RGB").crop((100, 950, 1800, 1760)); PLT = T.grade(PLT); PLT = PLT.resize((int(PLT.width * 740 / PLT.height), 740), Image.LANCZOS)
    G15 = T._ground().copy(); G15.paste(PLT, (960 - PLT.width // 2, 500 - PLT.height // 2)); G15 = np.asarray(G15, np.float32)
    LAMP = np.asarray(glow(Image.fromarray(np.zeros((H, W, 3), np.uint8)), 960, 470, 760, col=(255, 190, 110), k=0.55), np.float32)
    def f15(t, d):
        u = ease(t / d); a_in = ease((t - 0.2) / 1.6); fo = 1.0 - ease((t - (d - 3.2)) / 3.0)
        base = np.clip(G15 * 0.5 + LAMP * 0.35, 0, 255) * 0.0 + np.asarray(T._ground(), np.float32)
        pl = G15 * (0.55 + 0.45 * a_in) + LAMP * 0.5 * a_in
        img = Image.fromarray(np.clip(pl * (0.15 + 0.85 * fo), 0, 255).astype(np.uint8))
        img = cam(img, 1.0 + 0.55 * u, 960 - 60 * u, 500)
        q = img.copy(); ImageDraw.Draw(q).text((960, 1010), "A PLATE FROM 1807 · MIXING COLOURS", font=T.F("mono", 28), fill=tuple(int(c * a_in * fo) for c in T.CREAM), anchor="mm")
        return q
    run(15, "document", f15, move=PAN(1.55, -60, 0), src="A PLATE FROM 1807 · MIXING COLOURS", scale="medium")


build4()
ch4 = META["shots"]
json.dump({**META, "shots": ch4, "science": False, "returns_carry": 0.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch4_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "shots", len(ch4))
