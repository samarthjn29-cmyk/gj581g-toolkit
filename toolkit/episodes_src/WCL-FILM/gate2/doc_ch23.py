"""WCL-FILM chapters 2-3 (A hole in the shutter, 1666 / The eye at the window, Manchester 1844), 9 Dec 2026.
Sam: "Continue here only" (build chapter 1-after-Newton = film chapters 2 and 3 in this session).
Picture rules: styles/WCL_FILM_HARMONY_RULES.md (D1-D18). Helpers: doc_cut5.py up to build(), patched for this timeline;
doc_ext5.py for the map pins. Diagrams: ch23_diagrams.py. Voice: 02_shutter.wav at O2, 03_window_v5.wav at O3.
Run: python3 doc_ch23.py OUTDIR VOICE_DIR MUSIC_DIR SFX_DIR   (PLAN=1: meta only, no frames; ONLY=i,j: re-render shots)"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
TL = json.load(open(os.environ.get("TIMELINE", "/home/claude/ch1b/timeline.json")))
O2, O3 = TL["O2"], TL["O3"]
LS = {k: a for k, a, b in TL["lines"]}; LE = {k: b for k, a, b in TL["lines"]}
PLAN = bool(os.environ.get("PLAN"))

# ---------------------------------------------------------------- doc_cut5's helpers, patched for this timeline
src = open(os.path.join(HERE, "doc_cut5.py")).read().split("FOLEY_AT = []")[0]
src = re.sub(r"CH1 = .*?\nWORDS = .*?\n", "WORDS = [(re.sub(r'[^a-z0-9]', '', w.lower()), a, b) for w, a, b in TL['words']]\n", src, flags=re.S)
src = re.sub(r"OLD_END = .*?\nEND = .*?\n", "END = round((TL['words'][-1][2] + 3.0) * 30) / 30\n", src, flags=re.S)
src = re.sub(r"SKIP_T = .*?\n", "SKIP_T = float(os.environ.get('SKIP_UNTIL', -1.0))\n", src)
src = re.sub(r"S2 = SHIFT\nCUT = \[.*?\]\n", "CUT = []\n", src, flags=re.S)
src = src.replace("ch_ = 0 if t0 < 69.3 else 1", "ch_ = 2 if t0 < CH3 else 3")
src = src.replace('isolate=False, wipe=1.3, go=True):', 'isolate=False, wipe=1.3, go=True, mode="push"):')
src = src.replace("        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))",
                  "        if mode == 'pan': return Image.fromarray((np.asarray(cam(im, 1.3, (x0 + x1) / 2 + 140 * (2 * ease(t / d) - 1), yc), float) * TOPDARK).astype(np.uint8))\n"
                  "        if mode == 'pull': return Image.fromarray((np.asarray(push(im, d - t, d, 1.3, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))\n"
                  "        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))")
src = src.replace('run(i, "document", f, move=PUSH(s1),', 'run(i, "document", f, move=MOVE_OF(mode, s1),')
assert "mode == 'pan'" in src and "MOVE_OF(mode" in src
src = src.replace("if (i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3):", "if PLAN or (STILLS and k not in (n_ // 2, n_ - 1)) or ((i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3)):")
src = src.replace("    for k in range(n if n is not None else int(round(dur * FPS))):", "    n_ = n if n is not None else int(round(dur * FPS))\n    for k in range(n_):")
STILLS = bool(os.environ.get("STILLS"))
assert "CUT = []" in src and "ch_ = 2" in src and "if PLAN or" in src
exec(src)
VARY.clear(); DRIFTL.clear()                                                    # the opening's v8 move list is for the opening only
FOLEY_AT = []
exec(open(os.path.join(HERE, "doc_ext5.py")).read())          # helpers only (_pin, _chip, ROUTE, KIT_MAP); build_ext is not called
import ch23_diagrams as DG
import doc_life as L_
import doc_style as DS

S = T.SRC; E = S + "engr/"


def c(lid):                                                    # a cut 0.3 s before a line starts, on a frame
    return round((LS[lid] - 0.3) * FPS) / FPS


def fr(t): return round(t * FPS) / FPS


CH3 = fr(LE["f2-25"] + 0.55)
EYE27 = (560, 520, 112, 62)                                                   # in the engraving's own pixels (the closed lid spans x 480-640, y 480-560)                                       # his eye in the profile crop
B = [0.0, 4.7, c("f2-02"), c("f2-03"), c("f2-05"), c("f2-06"), c("f2-07"), c("f2-09"), c("f2-11"), c("f2-12"), c("f2-15"),
     c("f2-16"), c("f2-17"), c("f2-18"), fr(min(wt("kind", 116.0) - 0.5, c("f2-19") - 2.45)), c("f2-19"), c("f2-20"), c("f2-21"), c("f2-22"), c("f2-24"),
     c("f2-25"), CH3, fr(O3 - 0.2), c("f3-02"), c("f3-03"), c("f3-04"), c("f3-05"), c("f3-06"), c("f3-07"), c("f3-08"),
     c("f3-10"), c("f3-12"), c("f3-14"), c("f3-15"), c("f3-15n"), c("f3-16"), c("f3-17"), c("f3-18"), c("f3-19"), c("f3-20"),
     fr(wt("keeps", 323.5) - 0.3), c("f3-22"), c("f3-23"), c("f3-24"), c("f3-25"), c("f3-26"), END]
def hold(k, last_word_t, min_next=2.45):
    """a spoken card stays 1.35 s past its last word (D4); the next shot keeps its own minimum length"""
    B[k] = max(B[k], fr(last_word_t + 1.35))
    if k + 1 < len(B) and B[k + 1] - B[k] < min_next: B[k + 1] = fr(B[k] + min_next)


hold(5, wt("colours", 38.5))                     # 'and that makes the colours.'
hold(8, wt("light", 67.0))                                       # 'Stubborn stuff, light.'
hold(13, wt("colour", 107.0))                                    # 'the rays have no colour'
hold(14, wt("colour", 113.0))                    # Newton's words
hold(35, wt("why", 288.0))                       # 'completely wrong about why'
CUT[:] = B


LIFE = {"segs": []}


def memo(fn, res=20):
    """diagram prints are pure functions of their progress values: hold each state once (most frames repeat one).
    v8.2: the rays each state drew are kept with it (LIFE["segs"]) for the travelling light pulses"""
    cache = {}
    def f(u):
        key = tuple(sorted((k, round(float(v) * res) / res) for k, v in u.items()))          # states in 1/res steps (riso prints move in steps anyway)
        if key not in cache:
            if len(cache) > 40: cache.clear()
            DG.RAYS.clear(); im = fn(dict(key)); cache[key] = (im, list(DG.RAYS))
        LIFE["segs"] = cache[key][1]
        return cache[key][0]
    return f


D_room, D_crucis, D_lens, D_sort, D_push, D_choose, D_lens_eye, D_raid = map(memo, (DG.D_room, DG.D_crucis, DG.D_lens, DG.D_sort, DG.D_push, DG.D_choose, DG.D_lens_eye, DG.D_raid))
CAPB = [420, 976, 1500, 1024]                                    # the printed caption every diagram carries (finish, y=1000)


def keyed(i, fn, keys, s1=None, focus=(960, 540), t0=None, post=None, life=True, extra_u=None):
    """a held build: each key prints over `span` s from its spoken word; returns (render, build times in the shot).
    v8.2 (Sam, 10 Dec 2026: nothing sits idle): light pulses travel along every ray the print has drawn (life=True);
    extra_u(tt) adds keys that run on time (a crowd filing past)"""
    t0 = CUT[i] if t0 is None else t0
    def f(t, d):
        tt = t0 + t; u = {k: ease((tt - a) / s_) for k, (a, s_) in keys.items()}
        if extra_u: u.update(extra_u(tt))
        im = fn(u)
        if life: im = L_.pulses(im, LIFE["segs"], tt)
        if post: im = post(im, t, d)
        return push(im, t, d, s1, focus) if s1 else im
    return f, sorted(round(a - t0, 2) for a, s_ in keys.values() if a - t0 > 0.05)


def quote(i, lines, t_from, kw, t0=None, t1=None, text=None):
    """QUOTE_WORDS card: each word arrives as it is spoken (the film's card rule)"""
    t0 = CUT[i] if t0 is None else t0; t1 = CUT[i + 1] if t1 is None else t1
    tws = [max(t0 + 0.12, x - 0.08) for x in words_at(" ".join(lines), t_from)]; tl = max(tws) + 0.3
    def f(t, d):
        ta = t0 + t; out = 1 - ease((t - (d - 0.2)) / 0.2) if t > d - 0.2 else 1.0
        return T.QUOTE_WORDS(lines, [ease((ta - x) / 0.3) * out for x in tws], attrib_u=ease((ta - tl) / 0.4) * out, **kw)
    return f, {"kind": "quote_card", "text": text or " ".join(lines), "t_in": round(tl - t0, 2), "t_out": round(t1 - t0 - 0.2, 2), "box": [300, 380, 1620, 720], "anim": "words", "spoken": True}


def card_meta(txt, i=None, t0=None, t1=None):
    pass


def tlayer(txt, font, x, y, fill=None):
    if "\n" in txt:                                                              # several lines: centred, top at y
        return layer(lambda L: ImageDraw.Draw(L).multiline_text((x, y), txt, font=font, fill=(fill or T.CREAM) + (255,), anchor="ma", align="center", spacing=10))
    return layer(lambda L: ImageDraw.Draw(L).text((x, y), txt, font=font, fill=(fill or T.CREAM) + (255,), anchor="mm"))


def sheet(path, h=1000, rot=-1.0, centre=(960, 600), box=None):
    """a printed page or plate laid as an object on the dark ground (not a highlighted document)"""
    im = Image.open(path).convert("RGB")
    if box: im = im.crop(box)
    im = T.grade(im); im = im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    im = Image.merge("RGBA", (*im.split(), Image.new("L", im.size, 255))).rotate(rot, expand=True, resample=Image.BICUBIC)
    return T._lay(T._ground(), im, centre)


BOARD_SEGS = [(40, 544, 430, 600, 14), (40, 624, 430, 620, 14), (40, 710, 430, 640, 14), (700, 626, 1300, 626, 12)]


def drift(fn, sc=1.07, dx=120, dy=0):
    """review 10 Dec: a slow drift across a diagram whose light alone moves too softly (D22's 'mostly still')"""
    return lambda t, d: cam(fn(t, d), sc, 960 - dx / 2 + dx * ease(t / d), 540 - dy / 2 + dy * ease(t / d))


def behind(fn, plate, k=0.2, sc=1.25):
    """v3 review: a quote card over a faint print that drifts (lighten blend keeps the words clean)"""
    def f(t, d):
        bg = np.asarray(cam(plate, sc, 860 + 200 * ease(t / d), 540).convert("RGB"), np.float32) * k
        return Image.fromarray(np.maximum(np.asarray(fn(t, d).convert("RGB"), np.float32), bg).astype(np.uint8))
    return f


def eyecup(im):
    """v8: the window print seen through the eye-cup Ransome held up: the round view cut out, set smaller on the night
    ink inside a pink tissue rim (a new framing of the opening's window print, never the same frame)"""
    a = np.asarray(im, float); yy, xx = np.mgrid[:H, :W]; r = np.hypot(xx - 960, yy - 500)
    sub = Image.fromarray(a.astype(np.uint8)).crop((960 - 440, 500 - 440, 960 + 440, 500 + 440)).resize((700, 700), Image.LANCZOS)
    g = np.asarray(T._ground().convert("RGB"), float).copy(); s_ = np.asarray(sub, float)
    rr = np.hypot(*np.mgrid[-350:350, -350:350]); m = np.clip((340 - rr) / 3, 0, 1)[..., None]
    g[90:790, 610:1310] = g[90:790, 610:1310] * (1 - m) + s_ * m
    ring = (np.abs(np.hypot(xx - 960, yy - 440) - 352) < 16).astype(float); ring = gaussian_filter(ring, 2.5)[..., None]
    g = g * (1 - ring) + np.array((214, 96, 128), float) * ring
    return Image.fromarray(g.clip(0, 255).astype(np.uint8))


# v8.2 (Sam, 10 Dec 2026: "showing something on screen and then zooming in more on that ... reduce that and have some
# different types of effects"): pans, tilts, pull-backs, rack focus, things that slide in or move while the camera rests.
PAN = lambda sc, dx, dy=0: {"kind": "tilt" if abs(dy) > abs(dx) else "pan", "scale": [sc, sc], "shift_px": [dx, dy], "rot": 0}
PULL = lambda s0: {"kind": "pull", "scale": [s0, 1], "shift_px": [0, 0], "rot": 0}
RACK = {"kind": "rack", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}
LOCKM = {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}
MOVE_OF = lambda mode, s1: {"pan": PAN(1.3, 280), "pull": PULL(1.3)}.get(mode, PUSH(s1))


def panc(plate, t, d, sc, c0, c1):
    """the camera travels across the picture from c0 to c1 (eased), at one scale"""
    u = ease(t / d); return cam(plate, sc, c0[0] + (c1[0] - c0[0]) * u, c0[1] + (c1[1] - c0[1]) * u)


def pull_(plate, t, d, s0, focus):
    """starts close on the detail, pulls back to show the whole picture (the reverse of a push)"""
    return push(plate, d - t, d, s0, focus)


_RACK = {}


def rack(plate, depth, t, d, z0, z1, key, maxb=7.0, t0=0.0, t1=None):
    """rack focus: the plane of focus travels from depth z0 to z1 (1 = near) between t0 and t1"""
    if key not in _RACK: _RACK[key] = [np.asarray(plate, np.float32)] + [np.asarray(plate.filter(ImageFilter.GaussianBlur(b)), np.float32) for b in (maxb / 3, 2 * maxb / 3, maxb)]
    Ls = _RACK[key]; u = ease((t - t0) / max(0.3, (t1 if t1 is not None else d) - t0)); zf = z0 + (z1 - z0) * u
    idx = np.clip(np.abs(depth - zf) * 8, 0, 3)[..., None]; out = np.zeros_like(Ls[0])
    for k, Lk in enumerate(Ls): out += Lk * np.clip(1 - np.abs(idx - k), 0, 1)
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))


def slide(ground, items, t, drift=(14.0, -4.0)):
    """objects arrive and settle while the camera rests, then keep drifting slowly (never idle):
    items = (rgba, (x0, y0), (x1, y1), t_in, dur)"""
    bg = ground.copy()
    for k, (im, p0, p1, ti, du) in enumerate(items):
        u = ease((t - ti) / du)
        if t < ti: continue
        after = max(0.0, t - ti - du); sg = 1 if k % 2 == 0 else -1
        T._lay(bg, im, (p0[0] + (p1[0] - p0[0]) * u + sg * drift[0] * after, p0[1] + (p1[1] - p0[1]) * u + drift[1] * after))
    return bg


def tall(path, box, width, pad=60):
    """a tall plate (width px wide, on the dark ground) for a tilt down the picture"""
    im = T.grade(Image.open(path).convert("RGB").crop(box)); im = im.resize((width, int(im.height * width / im.width)), Image.LANCZOS)
    g = T._ground().resize((W, im.height + 2 * pad)); g.paste(im, ((W - width) // 2, pad)); return g


tdark = lambda im: Image.fromarray((np.asarray(im, float) * TOPDARK).astype(np.uint8))
PUSHM = lambda s1, dx=0: {"kind": "push", "scale": [1, s1], "shift_px": [dx, 0], "rot": 0}


def chapter_card(i, n, title, sub, spoken):
    PASS = {"aqua": 0.15, "pink": 0.5, "black": 0.85}
    run(i, "chapter_card", lambda t, d: T.CHAPTER_PRINT(n, title, sub, {k: ease((t - a) / 0.3) for k, a in PASS.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": spoken, "t_in": 1.0, "t_out": round(CUT[i + 1] - CUT[i], 2), "box": [250, 330, 1760, 720], "anim": "print"})
    for k, a in PASS.items(): FOLEY_AT.append((CUT[i] + a, ("paper_handle_v1", "paper_sheet_v1", "paper_sheet_v2")[list(PASS).index(k)], -14))


def build23():
    T.BAKE = False
    # ================================================================ CHAPTER 2 · A hole in the shutter · 1666
    chapter_card(0, 2, "A hole in the shutter", "1666", "Chapter two A hole in the shutter 1666")
    doc_shot(1, S + "newton1672_p3075.jpg", "beginning of the Year 1666", "NEWTON'S FIRST PAPER · PHIL. TRANS., 1672", 1150, -0.8, wt("1666", 5.5), 1.05, "medium", mode="pan")
    p4 = T.cover(S + "newton_opticks1704_plate4_part1.jpg", (330, 1150, 2330, 2275)); p4d = depth_of(p4)
    run(2, "painting", DS.cy(lambda t, d: panc(p4, t, d, 1.35, (720, 540), (1200, 540)), negative=True), move=PAN(1.35, 480),   # v3: Newton's plates as cyanotypes
        src="NEWTON, OPTICKS · BOOK I, PLATE IV · 1704", scale="close", foley="page")
    def leak(im, tt):
        """daylight leaks round the shutter's edges and breathes as clouds pass the sun; dust drifts in the leak (the dark room is never still)"""
        from PIL import ImageDraw, ImageFilter
        m = Image.new("L", im.size, 0); dr = ImageDraw.Draw(m); dr.rectangle((70, 170, 185, 565), outline=255, width=10)
        m = m.filter(ImageFilter.GaussianBlur(26))
        k = 0.55 + 0.45 * np.sin(2 * np.pi * tt / 2.3) * np.sin(2 * np.pi * tt / 3.7 + 1.0)
        a_ = np.asarray(m, np.float32) / 255 * 1.6 * k
        im = L_._screen(im, Image.new("RGB", im.size, (246, 214, 120)), np.clip(a_, 0, 1))
        return L_.motes(im, [(185, 150), (620, 120), (620, 640), (185, 590)], tt, n=90, seed=7)
    f3_, b3_ = keyed(3, D_room, {"dark": (wt("darkens", 15.5), 0.9), "hole": (wt("hole", 17.5), 0.5), "beam": (wt("beam", 21.0), 1.0),
                                 "prism": (wt("prism", 23.3), 0.6), "band": (wt("band", 26.7), 1.4), "red": (wt("red", 28.7), 0.4), "violet": (wt("violet", 29.4), 0.4)},
                    post=lambda im, t, d: cam(leak(im, CUT[3] + t) if CUT[3] + t < wt("beam", 21.0) + 1.0 else L_.motes(im, [(150, 345), (800, 370), (800, 425), (150, 415)], CUT[3] + t, n=60) if CUT[3] + t > wt("beam", 21.0) else im,
                                                         1.1, 873 + 70 * ease(t / d), 540))      # the room drifts while it darkens: never idle before the beam
    run(3, "diagram", DS.cy(f3_), move=PAN(1.1, 70), src="RECONSTRUCTION · NEWTON'S ROOM", scale="wide", extra={"build": b3_}); cap(3, CAPB)
    FOLEY_AT.append((wt("hole", 17.5), "paper_handle_v2", -22))
    rb = T.cover(S + "rubens_rainbow_landscape_1636.jpg", None, (0.5, 0.35)); rbd = depth_of(rb)
    s4 = fr(wt("white", 34.5) - 0.3)
    split(4, s4, dict(kind="painting", render=lambda t, d: rack(rb, rbd, t, d, 0.95, 0.1, "rubens", maxb=11.0, t0=0.0, t1=d), move=RACK,
                      src="PAINTING · RUBENS · c. 1636 · BEFORE NEWTON", scale="wide"),
          dict(kind="quote_card", render=quote(4, ["White light is pure.", "The glass changes it,", "and that makes the colours."], s4, dict(kicker="THE OLD IDEA", size=80), t0=s4)[0]))
    META["shots"][-1]["text"].append(quote(4, ["White light is pure.", "The glass changes it,", "and that makes the colours."], s4, dict(kicker="THE OLD IDEA", size=80), t0=s4)[1])
    doc_shot(5, S + "newton1672_p3078.jpg", "Experimentum Crucis", "NEWTON'S FIRST PAPER · PHIL. TRANS., 1672", 1100, 0.6, wt("crucial", 44.0), 1.05, "close", isolate=True, mode="pan")
    f6, b6 = keyed(6, D_crucis, {"board": (wt("hole", 48.0), 0.6), "blue": (wt("blue", 49.5), 0.8), "prism2": (wt("second", 51.8), 0.6),
                                 "should": (wt("should", 55.5), 1.0), "through": (wt("it", 58.16), 0.45), "cross": (wt("it", 58.16), 0.3), "stays": (wt("doesnt", 58.44), 0.3)})   # v3.1: the X is whole by 58.5 s and holds to the cut
    run(6, "diagram", DS.cy(drift(f6, dx=0, dy=90)), move=PAN(1.07, 0, 90), src="RECONSTRUCTION · THE CRUCIAL EXPERIMENT", scale="wide", extra={"build": b6}); cap(6, CAPB)
    pg7 = doc_shot(7, S + "newton1672_p3082.jpg", "obstinately retained its colour", "", 1250, -0.6, wt("obstinately", 60.0), 1.05, "medium", isolate=True, go=False, mode="pan")
    s7 = fr(wt("stubborn", 66.0) - 0.3); f7b, m7b = quote(7, ["Stubborn stuff, light."], s7 + 0.1, dict(size=96), t0=s7)
    # v3: a cut-paper collage (Newton, hand-coloured; his plate as a cyanotype; his own words cut from the page) replaces the third page shot
    d7 = s7 - CUT[7]; pgf = pg7(min(5.03, d7 - 0.1), d7).convert("RGB")
    nw = Image.open(S + "newton_swaine_after_seeman1726.jpg").convert("RGB").crop((100, 90, 960, 1250)); kn = 2.983
    Q_ = lambda pts: [(x * kn - 100, y * kn - 90) for x, y in pts]
    nfig = np.maximum.reduce([DS.mask_ellipse(nw.size, tuple(v * kn - o for v, o in zip((100, 60, 265, 255), (100, 90, 100, 90))), 6),
                              DS.mask_poly(nw.size, Q_([(80, 330), (120, 250), (300, 260), (300, 360), (90, 360)]), 6)])
    nw = DS.wash(T.grade(nw), [(DS.mask_ellipse(nw.size, tuple(v * kn - o for v, o in zip((138, 108, 213, 203), (100, 90, 100, 90))), 7), (228, 176, 146)),   # face
                               (DS.mask_poly(nw.size, Q_([(108, 100), (150, 65), (222, 70), (262, 120), (258, 250), (228, 245), (214, 205), (138, 205), (110, 255), (98, 200)]), 7), (172, 148, 118)),  # wig
                               (DS.mask_poly(nw.size, Q_([(80, 335), (118, 258), (165, 248), (190, 300), (250, 245), (300, 285), (300, 355), (220, 378), (90, 362)]), 14), (126, 58, 54), "ink"),  # coat
                               (DS.mask_ellipse(nw.size, tuple(v * kn - o for v, o in zip((40, 35, 315, 375), (100, 90, 100, 90))), 10) * (1 - nfig), (176, 196, 210))], strength=0.58)
    pn = DS.piece(nw, 800, -3.0, seed=3)
    pp = DS.piece(DS.cyan(p4, keep_colour=False, edge=False, negative=True).crop((900, 120, 1880, 760)), 330, 4.0, seed=4, torn="top")
    pa = DS.piece(pgf.crop((1342, 456, 1694, 548)), 104, 1.5, border=10, torn="none", seed=5)
    pb = DS.piece(pgf.crop((0, 526, 552, 604)), 96, -1.0, border=10, torn="none", seed=6)
    t_ob = wt("obstinately", 60.0) - CUT[7]; G7 = T._ground()
    col7 = lambda t, d: L_.glint(slide(G7, [(pn, (-500, 560), (560, 545), 0.0, 0.9), (pp, (1420, -320), (1400, 300), 0.5, 0.9),
                                            (pa, (2400, 640), (1330, 650), max(0.6, t_ob - 0.5), 0.6), (pb, (2400, 780), (1360, 790), max(0.9, t_ob + 0.1), 0.6)], t, drift=(6.0, -2.0)),
                                 (200, 120, 920, 1000), t, period=3.2, phase=-1.2)
    split(7, s7, dict(kind="collage", render=col7, move=LOCKM, src="NEWTON, ENGRAVING AFTER SEEMAN · PHIL. TRANS., 1672 · WELLCOME COLLECTION", scale="medium", foley="paper",
                      extra={"build": [0.0, 0.5, round(t_ob - 0.5, 2), round(t_ob + 0.1, 2)]}), dict(kind="quote_card", render=f7b))
    META["shots"][-2]["page"] = "newton1672_p3082.jpg"; META["shots"][-1]["text"].append(m7b)
    f8, b8 = keyed(8, D_lens, {"band": (wt("backwards", 68.8), 0.9), "lens": (wt("lens", 71.8), 0.5), "meet": (wt("meet", 73.3), 0.8), "white": (wt("white", 74.4), 0.5)})
    run(8, "diagram", DS.cy(f8), src="RECONSTRUCTION · NEWTON, BACKWARDS", scale="medium", extra={"build": b8}); cap(8, CAPB)
    ta, tsp = wt("every", 80.0), wt("spreads", 84.0)
    def f9(t, d):
        tt = CUT[9] + t
        u = {"sort": ease((tt - wt("prism", 76.0)) / 0.9), "slots": ease((tt - wt("sorting", 78.5)) / 1.4),
             "merge": ease((tt - ta) / 0.9) * (1 - ease((tt - tsp) / 0.9))}
        return L_.pulses(D_sort(u), LIFE["segs"], tt)
    run(9, "diagram", DS.cy(f9, sat0=0.05), src="RECONSTRUCTION · SORTING", scale="wide", extra={"build": sorted(round(x - CUT[9], 2) for x in (wt("prism", 76.0), wt("sorting", 78.5), ta, tsp))}); cap(9, CAPB)
    rw = T.cover(S + "glass_rainbow_hollos_exstrom.jpg", None, (0.5, 0.45)); s10 = fr(CUT[11] - 2.9)
    RWL = "PHOTO TODAY · R. & S. HOLLOS / EXSTROM, CC BY 4.0"
    run(10, "object", lambda t, d: panc(rw, t, d, 1.25, (780, 560), (1140, 560)), move=PAN(1.25, 360), src=RWL, scale="medium")
    ot = sheet(S + "newton_opticks1704_title.jpg", 1040, -1.0, (960, 600))
    s11 = fr(CUT[12] - 2.9); OTP = S + "newton_opticks1704_title.jpg"
    otw, otd = T.cover(OTP, (100, 90, 1500, 877)), T.cover(OTP, (200, 860, 1400, 1535))      # the title, then LIGHT (the page fills the frame)
    otl = tall(OTP, (100, 60, 1500, 1560), 1300)                                         # tilt down the title page: OPTICKS ... LIGHT
    run(11, "object", lambda t, d: tdark(panc(otl, t, d, 1.0, (960, 540), (960, otl.height - 540))), move=PAN(1.0, 0, otl.height - 1080), src="NEWTON, OPTICKS · LONDON, 1704", scale="close", foley="page")
    pg12 = doc_shot(12, S + "newton_opticks1704_p90.jpg", "For the Rays to speak properly are not coloured", "", 1250, 0.5, wt("for", 100.3), 1.05, "close", isolate=True, go=False, mode="pull")
    s12 = fr(wt("in", 104.0) - 0.3); D_push_ = memo(DG.D_push)
    f12b, b12b = keyed(12, D_push_, {"rays": (s12 + 0.2, 1.2), "label": (wt("no", 106.9), 0.5)}, t0=s12)
    split(12, s12, dict(kind="document", render=pg12, move=PULL(1.3), src="NEWTON, OPTICKS · 1704", scale="close", foley="page"),
          dict(kind="diagram", render=DS.cy(f12b), src="RECONSTRUCTION · NO COLOUR IN THE RAYS", scale="wide", extra={"build": b12b}))
    META["shots"][-2]["page"] = "newton_opticks1704_p90.jpg"; cap(12, CAPB)
    qn = ["“a certain Power and Disposition", "to stir up a Sensation", "of this or that Colour”"]
    f13, m13 = quote(13, qn, wt("certain", 110.0) - 0.05, dict(attrib="ISAAC NEWTON · OPTICKS, 1704", size=76, font="fell_i"))
    p4c = DS.cyan(p4, keep_colour=False, edge=False, negative=True)
    run(13, "quote_card", behind(f13, p4c, 0.2)); META["shots"][-1]["text"].append(m13)
    f14, b14 = keyed(14, D_push_, {"rays": (0, 0.01), "label": (0, 0.01), "push": (wt("push", 116.5) - 0.1, 0.8), "feel": (wt("push", 116.5) + 0.3, 0.7)},
                   post=lambda im, t, d: cam(im, 1.75, 1180 + 340 * ease(t / d), 600))       # close on the push, travelling to the eye: never D12b again
    run(14, "diagram", DS.cy(f14), move=PAN(1.75, 340), src="RECONSTRUCTION · A KIND OF PUSH", scale="close", extra={"build": b14}); cap(14, CAPB)
    gr = T._rgba(S + "geranium_stang_flowerhead_cutout.png", 560); lf = T._rgba(S + "laurel_runicearth_leaf_cutout_v2.png", 560)
    gl = T._lay(T._lay(T._ground(), lf, (600, 560)), gr, (1330, 560))
    G15 = T._ground(); tge = wt("geranium", 118.0) - CUT[15]
    run(15, "object", lambda t, d: slide(G15, [(lf, (-320, 600), (600, 560), max(0.0, tge + 0.5), 1.0), (gr, (2240, 520), (1330, 560), max(0.0, tge - 0.35), 1.0)], t), move=LOCKM,
        src="PHOTOGRAPHS · A GERANIUM, A LAUREL LEAF", scale="wide", extra={"build": [round(max(0.0, tge - 0.35), 2), round(tge + 0.5, 2)]})
    f16, b16 = keyed(16, D_choose, {"sun": (CUT[16] + 0.1, 0.8), "rays": (wt("send", 123.5), 1.0), "leaf": (wt("leaf", 127.0), 0.7),
                                    "flower": (wt("geranium", 128.7), 0.7)})
    # v8 (Sam, 10 Dec 2026: the new styles): "Neither paints the light. Each chooses from it." -> a colour separation in light
    s16 = fr(wt("neither", 130.5) - 0.25); gsep = T._rgba(S + "geranium_stang_flowerhead_cutout.png", 560)
    t3 = [wt("neither", 130.5) - s16 + 0.1 + 0.35 * k for k in range(3)]; tsum = wt("each", 132.5) - s16
    def f16b(t, d):
        im = DS.separation(gsep, [ease((t - a_) / 0.45) for a_ in t3], ease((t - tsum) / 0.6))
        return capt(cam(im, 1.02 + 0.04 * ease(t / d), 960, 540), "ONE GERANIUM, AS THREE LIGHTS")
    split(16, s16, dict(kind="diagram", render=DS.cy(drift(f16, dx=-120)), move=PAN(1.07, -120), src="RECONSTRUCTION · WHAT A THING SENDS BACK", scale="wide", extra={"build": b16}),
          dict(kind="diagram", render=f16b, move={"kind": "push", "scale": [1.02, 1.06], "shift_px": [0, 0], "rot": 0} if False else {"kind": "drift", "scale": [1.02, 1.06], "shift_px": [0, 0], "rot": 0},
               src="RECONSTRUCTION · THREE LIGHTS", scale="medium", extra={"build": [round(x, 2) for x in t3] + [round(tsum, 2)]}))
    for _m in META["shots"][-2:]: _m["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": _m["dur"], "box": [500, 980, 1420, 1020], "anim": "print"})
    cd1, cd0 = A(T.R_candle3(1.0)), A(T.R_candle3(0.62)); tbl = wt("blue", 136.0) - CUT[17]
    clab = tlayer("by candle:\nless blue to choose from", T.F("serif_i", 44), 1560, 380)
    # v8: the magic lantern: the geranium painted on a glass slide, thrown by the lantern's flame; its light turns from daylight to flame
    gl17 = Image.new("RGB", (840, 840), (238, 230, 206)); g17 = T._rgba(S + "geranium_stang_flowerhead_cutout.png", 560); gl17.paste(g17, (140, 150), g17)
    def f17(t, d):
        u = ease((t - tbl) / 0.8); warm = tuple(np.array((250, 246, 238)) * (1 - u) + np.array((255, 190, 112)) * u)
        return over(capt(DS.lantern(gl17, CUT[17] + t, warm=warm, cx=820 + int(60 * ease(t / d))), "A GERANIUM, BY FLAME LIGHT"), clab, ease((t - (wt("by", 138.3) - CUT[17] - 0.2)) / 0.4))
    run(17, "reconstruction", f17, move={"kind": "drift", "scale": [1, 1], "shift_px": [60, 0], "rot": 0},
        src="RECONSTRUCTION · A LANTERN SLIDE", scale="medium", foley="candle", extra={"build": [round(tbl, 2), round(wt("by", 138.3) - CUT[17] - 0.2, 2)]}); cap(17, CAPB)
    tf, tl_, th_, t2 = wt("flower", 145.5), wt("light", 146.5), wt("happens", 148.0), wt("two", 152.8)
    def f18(t, d):
        tt = CUT[18] + t
        tag, tu = ("IT HAPPENS WHERE THE LIGHT MEETS WHOEVER IS LOOKING", ease((tt - th_) / 0.5) * (1 - ease((tt - t2 + 0.4) / 0.3))) if tt < t2 - 0.1 else ("TWO DOWN, THREE TO GO", ease((tt - t2) / 0.4))
        return L_.pulses(DG.board(("flower", "light"), {"flower": ease((tt - tf) / 0.5), "light": ease((tt - tl_) / 0.5)}, tag, tu), BOARD_SEGS, tt)
    for x in (tf, tl_): FOLEY_AT.append((x + 0.1, "pen_stroke_v1", -20))
    run(18, "diagram", drift(f18, dx=-110), move=PAN(1.07, -110), src="RECONSTRUCTION · THE SUSPECTS", scale="wide", extra={"build": sorted(round(x - CUT[18], 2) for x in (tf, tl_, th_, t2)), "returns": "board", "adds": "flower and light ticked"}); cap(18, [160, 730, 1760, 812])
    f19, b19 = keyed(19, memo(DG.D_tint), {"rays": (CUT[19] + 0.2, 1.0), "tint": (wt("jelly", 156.4) - 0.1, 0.6), "filter": (wt("change", 160.5), 0.9)})
    run(19, "diagram", DS.cy(f19), src="RECONSTRUCTION · DALTON'S IDEA, IN NEWTON'S TERMS", scale="medium", extra={"build": b19}); cap(19, CAPB)
    sft = tall(E + "wellcome_V0008056EB_eye_seven_figures.jpg", (900, 250, 2400, 2900), 1100); SFL = "ANATOMY OF THE EYE · ENGRAVING · WELLCOME COLLECTION"
    run(20, "painting", lambda t, d: panc(sft, t, d, 1.0, (960, 540), (960, sft.height - 540)), move=PAN(1.0, 0, sft.height - 1080), src=SFL, scale="medium")   # tilt: one eye, then the other
    # ================================================================ CHAPTER 3 · The eye at the window · Manchester 1844
    chapter_card(21, 3, "The eye at the window", "MANCHESTER · JULY 1844", "Chapter three The eye at the window Manchester July 1844")
    full = T.grade(Image.open(KIT_MAP).convert("RGB")); pts = _route_pts(); t_ring = wt("manchester", 175.5) - CUT[22]
    m0, m1 = np.array([1720.0, 1560.0]), np.array([1815.0, 1765.0])
    def f22(t, d):
        u = ease(t / (t_ring + 0.9)); sc = 1.55 + 0.62 * u + 0.012 * max(0.0, t - t_ring - 0.9); cc = m0 + (m1 - m0) * u + np.array([9.0, 0.0]) * max(0.0, t - t_ring - 0.9)
        vw, vh = W / sc, H / sc; x0, y0 = cc[0] - vw / 2, cc[1] - vh / 2
        im = full.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)
        S_ = lambda p: ((p[0] - x0) * sc, (p[1] - y0) * sc)
        m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
        for k in range(0, len(pts) - 1, 2): dm.line([S_(pts[k]), S_(pts[k + 1])], fill=150, width=10)       # the 1794 route, already drawn
        def ring(p, r_u, r=46):
            if r_u <= 0: return
            cx, cy = S_(p); R = r * sc
            dm.line([(cx + R * np.cos(a) * (1 + 0.04 * np.sin(3 * a)), cy + R * 0.8 * np.sin(a)) for a in np.linspace(-2.0, -2.0 + 2 * np.pi * 1.06 * r_u, 90)], fill=255, width=12, joint="curve")
        ring(KENDAL, 1.0); ring(MANC, ease((t - t_ring) / 0.8), 58)
        mm = (np.asarray(m, float) / 255 * 0.92)[..., None]; a = np.asarray(im, float)
        out = darken_bottom(Image.fromarray((a * (1 - mm) + a * (np.array(MAP_INK) / 255) * mm).clip(0, 255).astype(np.uint8))).convert("RGBA")
        out = _pin(out, S_(MANC), "/1844", ease((t - t_ring - 0.2) / 0.5), side=(110, -110))
        return out.convert("RGB")
    run(22, "map", f22, [(lower3("Manchester", "JULY 1844"), t_ring + 0.3, CUT[23] - CUT[22] - 0.35, "lower_third", "Manchester July 1844", [110, 832, 900, 960])],
        {"kind": "push", "scale": [1.55, 2.25], "shift_px": [0, 0], "rot": 0}, "KITCHIN, MAP OF NORTHERN ENGLAND · 1794", "wide", foley="paper", extra={"returns": "map", "adds": "Manchester pinned, 1844"})
    st = T.PORTRAIT(E + "wellcome_V0006490_dalton_stephenson1845.jpg", None, "", "", "", h=1000, x=700)
    STL = "ENGRAVING · J. STEPHENSON, 1845 · WELLCOME COLLECTION"
    run(23, "portrait", lambda t, d: pull_(st, t, d, 1.32, (700, 330)), [(name_side("John Dalton", "AGED 77", 1185), 0.45, CUT[24] - CUT[23] - 0.35, "lower_third", "John Dalton aged 77", [1185, 440, 1700, 610])],
        PULL(1.32), STL, "medium")
    doc_shot(24, S + "henry1854_p199.jpg", "Little rain this day", "DALTON'S BIOGRAPHY · W. HENRY, 1854", 1150, -0.8, wt("little", 193.0), 1.05, "close", isolate=True, mode="pan")
    inf = T.cover(S + "manchester_royal_institution_winkles_wellcome.jpg", (0, 40, 1690, 990)); infd = depth_of(inf)      # reviewer: not the Infirmary (he died at home)
    INL = "PERIOD SCENE · MANCHESTER, 1830s · ENGRAVING AFTER H. WINKLES · WELLCOME COLLECTION"
    lightsdown = lambda im, t, d: Image.fromarray((np.asarray(im, float) * (1 - 0.35 * ease((t - 2.0) / (d - 2.0)))).astype(np.uint8))
    run(25, "place", lambda t, d: lightsdown(parallax(inf, infd, t, d, 60, 0, 1.03), t, d), move={"kind": "drift", "scale": [1, 1.03], "shift_px": [60, 0], "rot": 0}, src=INL, scale="wide")   # toy theatre tried and dropped (Sam, 10 Dec)
    # the surgeon again, but new: close on his face and the eyepiece (the opening showed him whole)
    sgr = T.ai_riso("surgeon_v41.png"); sgc = sgr.crop((780, 20, 1620, 493)).resize((W, H), Image.LANCZOS); dsc = ImageDraw.Draw(sgc); fcap = T.F("mono", 28)
    ctx = "RANSOME, THE SURGEON FROM THE START OF THIS FILM"; wc = dsc.textlength(ctx, font=fcap)
    dsc.rounded_rectangle((W / 2 - wc / 2 - 18, 968, W / 2 + wc / 2 + 18, 1014), radius=6, fill=(236, 228, 210)); dsc.text((W / 2 - wc / 2, 974), ctx, font=fcap, fill=(40, 34, 30))
    run(26, "reconstruction", lambda t, d: panc(sgc, t, d, 1.15, (880, 600), (1040, 600)), [(lower3("Joseph Ransome", "SURGEON · MANCHESTER"), wt("joseph", 203.0) - CUT[26], CUT[27] - CUT[26] - 0.35, "lower_third", "Joseph Ransome surgeon Manchester", [110, 832, 900, 960])],
        PAN(1.15, 160), "AI RECONSTRUCTION", "close"); cap(26, [560, 960, 1360, 1016])
    pf = T.cover(E + "wellcome_V0001448EL_dalton_profile_litphil_president.jpg", (330, 380, 1050, 785))
    k_ = 1.5; P_ = lambda pts: [(x * k_, y * k_) for x, y in pts]
    pf = DS.wash(pf, [(DS.mask_poly(pf.size, P_([(330, 165), (420, 200), (480, 300), (600, 330), (720, 340), (720, 540), (640, 600), (560, 700), (380, 705), (300, 650),
                                                 (290, 560), (245, 490), (300, 420), (310, 300)]), 8), (228, 172, 142)),                                  # skin
                      (DS.mask_poly(pf.size, P_([(640, 600), (800, 540), (960, 560), (1010, 720), (640, 720)]), 8), (104, 84, 70)),                     # his Quaker coat
                      (DS.mask_poly(pf.size, P_([(990, 0), (1280, 0), (1280, 720), (1010, 720), (990, 550), (910, 220), (820, 60), (880, 0)]), 14), (168, 188, 204))])   # v3: hand-coloured
    tey = wt("eyes", 211.5) - CUT[27]; tno = wt("normal", 214.3) - CUT[27]
    def ring27(L, u):
        d = ImageDraw.Draw(L); cx, cy, rx, ry = EYE27
        d.line([(cx + rx * np.cos(a_), cy + ry * np.sin(a_)) for a_ in np.linspace(-2.2, -2.2 + 2 * np.pi * 1.05 * u, 80)], fill=T.COBALT + (255,), width=9, joint="curve")
    NTAB = layer(lambda L: (ImageDraw.Draw(L).rounded_rectangle((110, 120, 560, 196), radius=8, fill=(16, 14, 12, 225)),
                            ImageDraw.Draw(L).text((335, 158), "they look normal", font=T.F("serif_i", 48), fill=T.CREAM + (255,), anchor="mm")))
    def f27(t, d):
        u = ease((t - tey + 0.2) / 0.7); base = pf
        if u > 0:                                                          # Sam, 10 Dec: the ring is drawn on the engraving, round his eye, so it pans with him
            base = pf.convert("RGBA"); L = Image.new("RGBA", base.size, (0, 0, 0, 0)); ring27(L, u); base = Image.alpha_composite(base, L).convert("RGB")
        im = panc(base, t, d, 1.1, (900, 560), (1020, 540))
        return over(im, NTAB, ease((t - tno + 0.1) / 0.35))
    run(27, "portrait", f27, move=PAN(1.1, 120), src="JOHN DALTON · ENGRAVING · WELLCOME COLLECTION", scale="close", extra={"build": [round(tey, 2), round(tno, 2)]})
    META["shots"][-1]["text"].append({"kind": "pull_quote", "text": "they look normal", "t_in": round(tno, 2), "t_out": round(CUT[28] - CUT[27] - 0.3, 2), "box": [110, 120, 560, 196], "anim": "fade", "spoken": True})
    FOLEY_AT.append((CUT[27] + tey, "pen_stroke_v1", -20))
    wgi = T.grade(Image.open(S + "watchglass_lab_nested_navpreet_ccbysa.jpg").convert("RGB")); wgi = wgi.resize((int(wgi.width * 760 / wgi.height), 760), Image.LANCZOS)
    wgr = Image.merge("RGBA", (*wgi.split(), Image.new("L", wgi.size, 255))).rotate(1.2, expand=True, resample=Image.BICUBIC); G28 = T._ground()
    pw = T.OBJECT(T._rgba(S + "pocketwatch_roskell1820_met199408_cutout.png", 820), "")
    s28 = fr(min(wt("pocket", 223.5) - 0.5, CUT[29] - 2.45))
    split(28, s28, dict(kind="object", render=lambda t, d: L_.glint(slide(G28, [(wgr, (960, 1500), (960, 560), 0.1, 1.0)], t), (520, 150, 1400, 960), t, period=3.2, phase=-1.3),
                        move=LOCKM, src="PHOTOGRAPH · WATCH-GLASSES · N. SINGH, CC BY-SA", scale="close", foley="glass", extra={"build": [0.1, 1.1]}),
          dict(kind="object", render=lambda t, d: L_.glint(L_.sway(pw, t, (960, 120), 3.0, 3.2), (560, 90, 1360, 990), t, period=2.2, phase=-0.4), move=LOCKM, src="POCKET WATCH · LONDON, c. 1820 · THE MET", scale="medium"))
    agel = [(tlayer("normal at 77", T.F("serif_i", 50), 1500, 250), wt("normal", 238.0) - 0.1, wt("probably", 241.5) - 0.3),
            (tlayer("probably yours too, one day", T.F("serif_i", 50), 1500, 250), wt("probably", 241.5), wt("blue", 245.0) - 0.3)]
    def post29(im, t, d):
        im = L_.motes(im, [(120, 40), (1800, 40), (1800, 980), (120, 980)], CUT[29] + t, n=260, seed=29)   # dust turns in the morning light over the table
        for L, a_, b_ in agel: im = over(im, L, min(ease((t + CUT[29] - a_) / 0.35), 1 - ease((t + CUT[29] - b_) / 0.3)))
        return im
    f29, b29 = keyed(29, memo(DG.D_dishes), {"d1": (CUT[29] + 0.4, 0.6), "d1q": (wt("pellucid", 228.0) - 0.1, 0.5), "d2": (wt("jelly", 231.5), 0.6),
                                            "d2q": (wt("colourless", 234.0) - 0.1, 0.5), "d3": (wt("lens", 236.3), 0.6), "noblue": (wt("blue", 245.0), 0.5)},
                     post=lambda im, t, d: post29(L_.glint(L_.glint(L_.glint(im, (180, 400, 660, 720), CUT[29] + t, phase=0.0), (720, 400, 1200, 720), CUT[29] + t, phase=-1.0), (1260, 400, 1740, 720), CUT[29] + t, phase=-2.0), t, d)
                                                  if False else cam(post29(L_.glint(L_.glint(L_.glint(im, (180, 400, 660, 720), CUT[29] + t, phase=0.0), (720, 400, 1200, 720), CUT[29] + t, phase=-1.0),
                                                  (1260, 400, 1740, 720), CUT[29] + t, phase=-2.0), t, d), 1.14, 820 + 300 * ease(t / d), 530 + 30 * ease(t / d)))     # review 10 Dec: the table drifts, dish to dish
    run(29, "diagram", f29, move=PAN(1.14, 300), src="RECONSTRUCTION · THE FIRST EYE", scale="wide", foley="glass", extra={"build": sorted(b29 + [round(agel[0][1] - CUT[29], 2), round(agel[1][1] - CUT[29], 2)])}); cap(29, CAPB)
    META["shots"][-1]["text"].append({"kind": "pull_quote", "text": "perfectly pellucid also perfectly colourless", "t_in": round(wt("colourless", 234.0) - CUT[29] + 0.4, 2), "t_out": round(CUT[30] - CUT[29] - 0.2, 2), "box": [120, 700, 1800, 780], "anim": "print", "spoken": True})
    # the second eye: the window seen through the eye-cup Ransome held up (new framing of the window print)
    w1, w0 = A(eyecup(T.R_window2(True))), A(eyecup(T.R_window2(False)))
    ECC = layer(lambda L: ImageDraw.Draw(L).text((960, 1012), "HIS SECOND EYE, THE BACK CUT AWAY, HELD UP TO THE LIGHT", font=T.F("mono", 26), fill=T.CREAM + (255,), anchor="mm"))
    gl_ = tlayer("the guess:\nto him, the scarlet\nlooks dull", T.F("serif_i", 46), 300, 400)
    tg_, tcu, tsc = wt("guess", 249.5) - CUT[30], wt("cuts", 251.0) - CUT[30], wt("scarlet", 255.0) - CUT[30]
    run(30, "reconstruction", drift(lambda t, d: over(over(L_.sway(Image.fromarray(w1.astype(np.uint8)), CUT[30] + t, (960, 440), 3.4, 5.0), ECC, 1.0), gl_, min(ease((t - tg_ + 0.2) / 0.4), 1 - ease((t - tcu + 0.2) / 0.3))), dx=100),
        move=PAN(1.07, 100), src="RECONSTRUCTION · THE SECOND EYE", scale="medium", extra={"build": [round(tg_, 2), round(tcu, 2), round(tsc, 2)]}); cap(30, [400, 990, 1520, 1034 - 10])
    tdl, tdn, twa = wt("dull", 259.5) - CUT[31], wt("doesnt", 261.8) - CUT[31], wt("was", 265.5) - CUT[31]
    ifl = tlayer("if Dalton\nis right", T.F("serif_i", 46), 300, 420)
    RQ = layer(lambda L: (ImageDraw.Draw(L).multiline_text((300, 380), "“was as great\nas ever”", font=T.F("fell_i", 64), fill=T.CREAM + (255,), anchor="ma", align="center", spacing=12),
                          ImageDraw.Draw(L).multiline_text((300, 560), "JOSEPH RANSOME\nLOOKING THROUGH IT\n1844", font=T.F("mono", 24), fill=T.CREAM + (255,), anchor="ma", align="center", spacing=8)))
    def f31(t, d):
        im = blend(w1, w0, ease((t - tdl + 0.2) / 0.6) * (1 - ease((t - tdn) / 0.5)))
        im = L_.sway(im, CUT[31] + t, (960, 440), 3.4, 5.0)
        im = over(cam(im, 1.75, 900 + 120 * ease(t / d), 450), ECC, 1.0)          # v3.1: closer than D30 (not the same composition twice); im = over(im, ifl, min(ease((t - 0.4) / 0.35), 1 - ease((t - tdn) / 0.3)))
        return over(im, RQ, ease((t - twa + 0.1) / 0.4))
    run(31, "reconstruction", f31, move=PAN(1.75, 120), src="RECONSTRUCTION · THE SECOND EYE", scale="close", extra={"build": [round(tdl, 2), round(tdn, 2), round(twa, 2)]})
    cap(31, [400, 990, 1520, 1024]); META["shots"][-1]["text"].append({"kind": "pull_quote", "text": "was as great as ever", "t_in": round(twa + 0.3, 2), "t_out": round(CUT[32] - CUT[31] - 0.2, 2), "box": [110, 370, 500, 660], "anim": "print", "spoken": True})
    FOLEY_AT.append((CUT[31] + tdn, "paper_sheet_v1", -22))
    ey = T.cover(S + "photo/unsplash_In4XVKhYaiI_eye_v2osk.jpg", None, (0.5, 0.45))
    run(32, "object", lambda t, d: pull_(ey, t, d, 1.32, (1010, 560)), move=PULL(1.32), src="PHOTO TODAY · V2OSK / UNSPLASH", scale="close")   # from the iris, out to the eye
    tw_ = wt("wrong", 277.6)
    run(33, "diagram", lambda t, d: cam(L_.pulses(DG.board(("flower", "light", "fluid"), {"fluid": ease((CUT[33] + t - tw_) / 0.5)}), BOARD_SEGS, CUT[33] + t),
                                        1.5, 780 + 160 * ease(t / d), 520), move=PAN(1.5, 160), src="RECONSTRUCTION · THE SUSPECTS", scale="close",   # v3: close on the fluid's tick
        extra={"build": [round(tw_ - CUT[33], 2)], "returns": "board", "adds": "Dalton's fluid ticked: wrong"}); cap(33, [160, 730, 1760, 812])
    FOLEY_AT.append((tw_ + 0.1, "pen_stroke_v1", -20))
    hl = ["You can be completely sure of what you see,", "and completely wrong about why."]
    f34, m34 = quote(34, hl, wt("you", 282.5) - 0.05, dict(kicker="THE HARD THING ABOUT COLOUR", size=72))
    gfr = []
    for k in range(12):                                                           # v8: a phenakistoscope disc: the geranium, pink to sky blue
        u_ = 0.5 - 0.5 * np.cos(2 * np.pi * k / 12); g_ = np.asarray(g17, np.float32).copy(); lum_ = g_[..., :3].mean(-1, keepdims=True)
        g_[..., :3] = g_[..., :3] * (1 - u_) + (lum_ / 255 * np.array((150, 190, 236))) * u_; gfr.append(Image.fromarray(g_.clip(0, 255).astype(np.uint8), "RGBA"))
    disc = DS.phena_disc(gfr)
    def f34b(t, d):
        bg = A(DS.phena(disc, 24 * t)) * 0.3
        return Image.fromarray(np.maximum(A(f34(t, d)), bg).astype(np.uint8))
    run(34, "quote_card", f34b); META["shots"][-1]["text"].append(m34)
    br = T.PORTRAIT(E + "wellcome_V0000766_brewster_croll.jpg", (250, 120, 1560, 1560), "", "", "", h=1000, x=700)
    bri = T.grade(Image.open(E + "wellcome_V0000766_brewster_croll.jpg").convert("RGB").crop((250, 120, 1560, 1560))); bri = bri.resize((int(bri.width * 880 / bri.height), 880), Image.LANCZOS)
    fig_ = np.maximum.reduce([DS.mask_ellipse(bri.size, (270, 150, 545, 470), 6), DS.mask_poly(bri.size, [(100, 500), (200, 440), (300, 390), (560, 410), (660, 560), (660, 880), (100, 880)], 6)])
    bri = DS.wash(bri, [(DS.mask_ellipse(bri.size, (338, 250, 492, 452), 7), (228, 172, 142)),                                                             # skin
                        (DS.mask_poly(bri.size, [(110, 500), (200, 450), (300, 400), (380, 470), (425, 560), (470, 470), (560, 420), (640, 560), (640, 800), (130, 800)], 16), (66, 92, 122), "ink"),   # coat
                        (DS.mask_ellipse(bri.size, (30, 40, 770, 850), 10) * (1 - fig_), (214, 194, 156))], strength=0.55)                         # v3: hand-coloured
    brr = Image.merge("RGBA", (*bri.split(), Image.new("L", bri.size, 255))).rotate(-1.0, expand=True, resample=Image.BICUBIC); G35 = T._ground()
    run(35, "portrait", lambda t, d: slide(G35, [(brr, (700, 1600), (700, 590), 0.05, 1.0)], t), [(name_side("David Brewster", "SCIENTIST OF LIGHT", 1185), 0.45, CUT[36] - CUT[35] - 0.35, "lower_third", "David Brewster scientist of light", [1185, 440, 1760, 610])],
        LOCKM, "ENGRAVING · F. CROLL · WELLCOME COLLECTION", "medium", extra={"build": [0.05, 1.05]})
    doc_shot(36, S + "henry1854_p203.jpg", "deficient sensorial or perceptive power", "RANSOME AND BREWSTER · IN W. HENRY, 1854", 1250, -0.6, wt("deficient", 296.5), 1.05, "close", isolate=True, mode="pan")
    rt = DS.halftone(T.cover(S + "photo/wellcome_B0006228_retina_optic_disc_mowat_ccby.jpg", None, (0.5, 0.5)))      # v8: printed as a halftone plate
    RTL = "THE BACK OF AN EYE · PRINTED AS A HALFTONE · PHOTO F. MOWAT, WELLCOME COLLECTION, CC BY"
    run(37, "object", lambda t, d: panc(rt, t, d, 1.3, (760, 540), (1160, 540)), move=PAN(1.3, 400), src=RTL, scale="medium")
    svt = tall(E + "wellcome_V0001450_statue_late_dr_dalton.jpg", (0, 0, 1600, 2199), 1000); SVL = "STATUE OF THE LATE DR DALTON · ENGRAVING · WELLCOME COLLECTION"
    # v3: the funeral as a cut-paper collage: the town (Winkles' street, a narrow strip) under the statue made for him
    stp = Image.open(E + "wellcome_V0001450_statue_late_dr_dalton.jpg").convert("RGB"); stp = T.grade(stp.crop((150, 80, 1450, 2120)))
    ps_ = DS.piece(stp, 900, 2.5, seed=7); pst = DS.piece(T.grade(Image.open(S + "manchester_royal_institution_winkles_wellcome.jpg").convert("RGB")).crop((0, 300, 1690, 900)), 380, -2.0, seed=8)
    slip = Image.new("RGB", (760, 230), (236, 229, 211)); dsl = ImageDraw.Draw(slip); dsl.rectangle((10, 10, 749, 219), outline=(20, 18, 16), width=8)   # a mourning card, black-edged
    dsl.text((380, 82), "JOHN DALTON", font=T.F("serif", 56), fill=(24, 22, 20), anchor="mm"); dsl.text((380, 158), "DIED 27 JULY 1844 · AGED 77", font=T.F("mono", 30), fill=(24, 22, 20), anchor="mm")
    psl = DS.piece(slip, 200, -4.0, border=6, torn="none", seed=12)
    G38 = T._ground()
    col38 = lambda t, d: slide(G38, [(pst, (-900, 640), (720, 660), 0.0, 1.0), (ps_, (1420, 1740), (1380, 585), 0.5, 1.1), (psl, (640, -200), (640, 300), 3.6, 0.8)], t, drift=(8.0, -3.0))
    run(38, "collage", col38, [(lower3("Manchester", "HIS FUNERAL · 12 AUGUST 1844"), 0.5, CUT[39] - CUT[38] - 0.35, "lower_third", "Manchester his funeral 12 August 1844", [110, 832, 900, 960])],
        LOCKM, "STATUE OF THE LATE DR DALTON · ROYAL INSTITUTION, AFTER WINKLES · WELLCOME COLLECTION", "medium", extra={"build": [0.0, 0.5, 3.6]})
    f39, b39 = keyed(39, memo(DG.D_crowd, res=400), {"crowd": (CUT[39] + 0.1, 1.6), "few": (wt("few", 317.8), 0.5), "ring": (wt("taken", 319.8), 0.6)},
                   extra_u=lambda tt: {"flow": (tt - CUT[39]) * 0.12})
    run(39, "diagram", f39, src="RECONSTRUCTION · THE FUNERAL", scale="wide", extra={"build": b39}); cap(39, CAPB)
    f40, m40 = quote(40, ["He keeps them dried, in air,", "not in any fluid."], CUT[40] + 0.1, dict(size=80))
    run(40, "quote_card", f40); META["shots"][-1]["text"].append(m40)
    bm = T.cover(S + "bradshaw1854_manchester_salford_map_commons.jpg", (900, 900, 2900, 2025)); s41 = fr(wt("then", 332.8) - 0.3)
    lp = T.PORTRAIT(E + "wellcome_V0001448EL_dalton_profile_litphil_president.jpg", (150, 300, 1300, 1950), "", "", "", h=1000, x=960)
    # v3: where the fragments went, as a collage: the 1854 map, then the Lit & Phil's president laid on it as the narrator names it
    bmi = T.grade(Image.open(S + "bradshaw1854_manchester_salford_map_commons.jpg").convert("RGB")); bw_, bh_ = bmi.size
    pmap = DS.piece(bmi.crop((int(bw_ * 0.28), int(bh_ * 0.3), int(bw_ * 0.72), int(bh_ * 0.62))), 760, -1.5, seed=9, torn="both")
    plp = DS.piece(T.grade(Image.open(E + "wellcome_V0001448EL_dalton_profile_litphil_president.jpg").convert("RGB")).crop((150, 300, 1300, 1950)), 720, 3.0, seed=10)
    t41 = s41 - CUT[41]; G41 = T._ground()
    col41 = lambda t, d: slide(G41, [(pmap, (760, 1700), (780, 560), 0.0, 1.0), (plp, (2500, 520), (1400, 540), max(0.6, t41 - 0.2), 0.9)], t, drift=(7.0, -2.0))
    run(41, "collage", col41, move=LOCKM, src="BRADSHAW'S MAP, 1854 · DALTON, LIT & PHIL PRESIDENT · WELLCOME COLLECTION", scale="medium", foley="paper", extra={"build": [0.0, round(t41 - 0.2, 2)]})
    f42, b42 = keyed(42, memo(DG.D_raid), {"beams": (CUT[42] + 0.2, 0.8), "sweep": (CUT[42] + 0.4, CUT[43] - CUT[42] - 0.6)})
    run(42, "diagram", f42, src="RECONSTRUCTION · AIR RAIDS", scale="wide", extra={"build": [0.2, round((CUT[43] - CUT[42]) / 2, 2)]}); cap(42, CAPB)
    # the jar returns, now with what it is called today: the museum's own label (no text card)
    jar = A(T.R_jar3(dry=True, caption=False)); tli = wt("listed", 345.4) - CUT[43]
    def tagl(L):
        d = ImageDraw.Draw(L); x0, y0 = 1250, 360
        d.line((1080, 300, x0 + 40, y0 + 10), fill=T.CREAM + (255,), width=3)
        d.rounded_rectangle((x0, y0, x0 + 560, y0 + 230), radius=10, fill=(238, 230, 212, 255))
        d.text((x0 + 280, y0 + 60), "Remains of", font=T.F("fell_i", 46), fill=(40, 34, 30, 255), anchor="mm")
        d.text((x0 + 280, y0 + 115), "John Dalton’s eyes", font=T.F("fell_i", 46), fill=(40, 34, 30, 255), anchor="mm")
        d.line((x0 + 60, y0 + 158, x0 + 500, y0 + 158), fill=(40, 34, 30, 255), width=2)
        d.text((x0 + 280, y0 + 192), "SCIENCE MUSEUM GROUP", font=T.F("mono", 26), fill=(40, 34, 30, 255), anchor="mm")
    TAG = layer(tagl)
    JCAP = layer(lambda L: ImageDraw.Draw(L).text((960, 1000), "WHAT SURVIVES: DRIED FRAGMENTS", font=T.F("mono", 28), fill=T.CREAM + (255,), anchor="mm"))
    run(43, "reconstruction", drift(lambda t, d: over(over(L_.glint(Image.fromarray(jar.astype(np.uint8)), (760, 100, 1160, 860), t, period=2.4, phase=-0.6), JCAP, 1.0), TAG, ease((t - tli + 0.1) / 0.4)), dx=-100), move=PAN(1.07, -100), src="RECONSTRUCTION", scale="medium",
        extra={"build": [round(tli, 2)], "returns": "jar", "adds": "its museum label today"}); cap(43, [660, 975, 1260, 1025])
    META["shots"][-1]["text"].append({"kind": "pull_quote", "text": "Remains of John Dalton's eyes Science Museum Group", "t_in": round(tli + 0.3, 2), "t_out": round(CUT[44] - CUT[43] - 0.2, 2), "box": [1250, 360, 1810, 590], "anim": "print", "spoken": True})
    FOLEY_AT.append((CUT[43] + tli, "paper_handle_v2", -20))
    t3 = wt("three", 349.4)
    run(44, "diagram", lambda t, d: L_.pulses(DG.board(("flower", "light", "fluid"), {}, "THREE DOWN, TWO TO GO", ease((CUT[44] + t - t3) / 0.4), ring=ease((CUT[44] + t - t3 - 0.4) / 0.6)), BOARD_SEGS, CUT[44] + t), src="RECONSTRUCTION · THE SUSPECTS", scale="wide",
        extra={"build": [round(t3 - CUT[44], 2)], "returns": "board", "adds": "three ticks; the last two ringed"}); cap(44, [160, 730, 1760, 812])
    # the end of the chapter: the best microscope of the decade, and still not close enough (it goes out of focus)
    mic = sheet(E + "wellcome_M0018156_microscope_powell_lealand1849_ccby.jpg", 940, -1.0, (960, 560))   # a print on the dark, like the watch-glasses
    tnb, tcl = wt("nobody", 356.3) - CUT[45], wt("closely", 357.4) - CUT[45]
    def f45(t, d):
        im = L_.glint(mic, (420, 60, 1500, 1060), t, period=2.6, phase=-0.3); b = 9 * ease((t - tcl) / 1.2)
        im = cam(im, 1.22, 960, 400 + 300 * ease(t / d))                                     # review 10 Dec: tilt from the eyepiece to the objectives
        return im.filter(ImageFilter.GaussianBlur(float(b))) if b > 0.2 else im
    run(45, "object", f45, move=PAN(1.22, 0, 300), src="ACHROMATIC MICROSCOPE · POWELL & LEALAND, 1849 · WELLCOME COLLECTION, CC BY", scale="medium",
        extra={"build": [round(wt("sensing", 352.5) - CUT[45], 2), round(tnb, 2), round(tcl, 2)]})

build23()
assert abs(NF[0] - round(END * FPS)) <= len(CUT), (NF[0], END * FPS)
ch2 = [s for s in META["shots"] if s["t0"] < CH3 - 0.01]; ch3 = [s for s in META["shots"] if s["t0"] >= CH3 - 0.01]
json.dump({**META, "shots": ch2, "science": True, "returns_carry": 20.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch2_meta.json", "w"), indent=1)
json.dump({**META, "shots": ch3, "science": False, "returns_carry": round(CH3 - 142.5, 1), "ref_mean_shot": 3.7}, open(f"{OUT}/ch3_meta.json", "w"), indent=1)
json.dump(META, open(f"{OUT}/doc_cut_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "CH3", CH3)
if PLAN or STILLS: sys.exit(0)

# ---------------------------------------------------------------- sound: voice, room tone, foley (cues are mixed after)
SR = 48000; N = int(END * SR) + SR


def load(p, start=0.0, dur=None):
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(args, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def put(dst, a, t, gain_db=0.0):
    i = int(t * SR); m = min(len(a), len(dst) - i)
    if m > 0: dst[i:i + m] += a[:m] * 10 ** (gain_db / 20)


voice = np.zeros((N, 2), np.float32)
put(voice, load(os.path.join(VDIR, "02_shutter.wav")), O2); put(voice, load(os.path.join(VDIR, "03_window_v5.wav")), O3)
fx = np.zeros((N, 2), np.float32)
room = load(os.path.join(SFX, "SFX-014_room_tone_mk3080.wav")); room = np.tile(room, (int(np.ceil(N / len(room))) + 1, 1))[:N]
fx += room * 10 ** (-24 / 20)
KIT = os.path.join(SFX, "SFX-028_PixabayFoleyKit/pixabay/")
FILE = {"page": ["page_flip_v1", "paper_sheet_v1", "page_flip_v2", "paper_handle_v1", "page_flip_v3", "paper_sheet_v2", "page_turn_single"], "glass": ["glass_clink"], "paper": ["paper_rustle_v1"]}
pauses = []; ws = sorted((a, b) for _, a, b in WORDS)
for (a1, b1), (a2, b2) in zip(ws, ws[1:]):
    if a2 - b1 >= 0.35: pauses.append((b1 + 0.05, a2 - 0.05))
used = 0; placed = []
for t0, kind in FOLEY:
    pz = [p for p in pauses if t0 - 0.05 <= p[0] < t0 + 2.5]
    if not pz and t0 < O2 - 0.5: pz = [(t0 + 0.6, O2 - 0.1)]                                    # the card: before the voice starts
    if not pz: continue
    t = pz[0][0]
    if kind == "candle": a = load(os.path.join(SFX, "SFX-013_candle_strike_mk2590.wav")); g = -16
    else: fl = FILE[kind]; a = load(KIT + fl[used % len(fl)] + ".wav"); used += 1; g = -12 if kind != "glass" else -16
    a = a[:int(max(0.3, pz[0][1] - t + 0.6) * SR)]; a[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
    put(fx, a, t, g); placed.append((round(t, 2), kind))
for t, fn, g in FOLEY_AT:
    p = KIT + fn + ".wav"
    if not os.path.exists(p): print("missing foley", fn); continue
    a = load(p)[:int(0.9 * SR)]; a[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR))[:, None]; put(fx, a, t, g); placed.append((round(t, 2), fn))
print("foley", placed)
from scipy.io import wavfile
wavfile.write(f"{OUT}/act_audio.wav", SR, (voice + fx).astype(np.float32)); wavfile.write(f"{OUT}/voice.wav", SR, voice.astype(np.float32))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", f"{OUT}/act_audio.wav", "-t", f"{NF[0] / FPS:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/act.mp4"], check=True)
json.dump({"cards": [[0.0, O2], [CH3, O3]], "end": END, "last_word": TL["words"][-1][2], "frames": NF[0]}, open(f"{OUT}/mixplan.json", "w"))
