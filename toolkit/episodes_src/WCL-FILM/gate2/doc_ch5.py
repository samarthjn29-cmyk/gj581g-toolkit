"""WCL-FILM chapter 5 (Three numbers) v1, 13 Dec 2026, from the beat sheet Sam approved (Claude Doc VpChbJ7zEtiFCfG3eqK7fo).
Built on doc_ch4v8.py (same exec of doc_cut5.py). Voice: 05_three_v7.wav (v6 with 5 pauses trimmed to 0.55 s, tighten.py); was 05_three_v5.wav (main take + the v5 fix passages, splice.py).
Run: TIMELINE=timeline_ch5.json python3 doc_ch5.py OUTDIR VOICE_DIR MUSIC_DIR SFX_DIR  (STILLS=1 STILLF=0.5,1.0 for the frame sheet)
Old header: (v8, 11 Dec 2026: riso trains with steam/sparks/debris, full-frame wreck, recap joined by one cobalt line, one label per shot, letter behind the quote, blended traffic-light hold)
 chapter 4 (Signals) v7, 11 Dec 2026 (Sam: "Fixes plus the bigger moves"; review: knowledge wcl_film/ch4/WCL_FILM_CH4_V6_REVIEW.md). Based on v6.
v7 = the chapter in the film's own riso look, the crash as one set piece, a match cut at the payoff, Holmgren's own book, callbacks to the jar and the path.
Old v6 note: 10 Dec 2026. Plan: styles/../claude/WCL_FILM_CH4_SHOT_PLAN.md (project doc). Voice: 04_signals_paced_160wpm.wav.
Timeline: TIMELINE=timeline_ch4.json (chapter-only, starts at 0); the chapter card takes the first CARD seconds, so every time is shifted by CARD.
Run: python3 doc_ch4.py OUTDIR VOICE_DIR MUSIC_DIR SFX_DIR   (PLAN=1: meta only; STILLS=1: two stills per shot; ONLY=i,j: re-render shots)"""
import os, sys, json, re

HERE = os.path.dirname(os.path.abspath(__file__))
CARD = 5.0
TL = json.load(open(os.environ.get("TIMELINE", "timeline_ch5.json")))
TL["words"] = [[w, a + CARD, b + CARD] for w, a, b in TL["words"]]; TL["lines"] = [[k, a + CARD, b + CARD] for k, a, b in TL["lines"]]
O4 = CARD
LS = {k: a for k, a, b in TL["lines"]}; LE = {k: b for k, a, b in TL["lines"]}
PLAN = bool(os.environ.get("PLAN"))

src = open(os.path.join(HERE, "doc_cut5.py")).read().split("FOLEY_AT = []")[0]
src = re.sub(r"CH1 = .*?\nWORDS = .*?\n", "WORDS = [(re.sub(r'[^a-z0-9]', '', w.lower()), a, b) for w, a, b in TL['words']]\n", src, flags=re.S)
src = re.sub(r"OLD_END = .*?\nEND = .*?\n", "END = round((TL['words'][-1][2] + 6.0) * 30) / 30\n", src, flags=re.S)
src = re.sub(r"SKIP_T = .*?\n", "SKIP_T = float(os.environ.get('SKIP_UNTIL', -1.0))\n", src)
src = re.sub(r"S2 = SHIFT\nCUT = \[.*?\]\n", "CUT = []\n", src, flags=re.S)
src = src.replace("ch_ = 0 if t0 < 69.3 else 1", "ch_ = 5")
src = src.replace('DEPTH = ort.InferenceSession("/home/claude/depth/model.onnx")', "DEPTH = None")          # no depth plates in chapter 4 (no rack focus)
src = src.replace('isolate=False, wipe=1.3, go=True):', 'isolate=False, wipe=1.3, go=True, mode="push"):')
src = src.replace("        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))",
                  "        if mode == 'pan': return Image.fromarray((np.asarray(cam(im, 1.3, (x0 + x1) / 2 + 140 * (2 * ease(t / d) - 1), yc), float) * TOPDARK).astype(np.uint8))\n"
                  "        if mode == 'pull': return Image.fromarray((np.asarray(push(im, d - t, d, 1.3, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))\n"
                  "        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))")
src = src.replace('run(i, "document", f, move=PUSH(s1),', 'run(i, "document", f, move=MOVE_OF(mode, s1),')
src = src.replace("if (i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3):", "if PLAN or (STILLS and k not in [min(n_ - 1, int(n_ * float(x))) for x in os.environ.get('STILLF', '0.5,1.0').split(',')]) or ((i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3)) or (os.environ.get('RESUME') and os.path.exists(f'{OUT}/f/{NF[0]:05d}.jpg')):")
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
def c(lid): return fr(LS[lid] - 0.3)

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


def sheet(path, h=1000, rot=0.0, centre=(960, 600), box=None):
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



import numpy as np
from PIL import ImageDraw

def glow(g, x, y, r, col=(255, 200, 110), k=1.0):
    """a soft lamp: additive radial glow"""
    a = np.asarray(g, np.float32); H_, W_ = a.shape[:2]
    x0, x1, y0, y1 = int(max(0, x - 3 * r)), int(min(W_, x + 3 * r)), int(max(0, y - 3 * r)), int(min(H_, y + 3 * r))
    yy, xx = np.mgrid[y0:y1, x0:x1]; d2 = ((xx - x) ** 2 + (yy - y) ** 2) / (r * r)
    m = (np.exp(-d2 * 0.9) * 0.55 + np.exp(-d2 * 6) * 0.9) * k
    a[y0:y1, x0:x1] += m[..., None] * np.array(col, np.float32)
    return Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))



from scipy.ndimage import binary_erosion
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


import ocr_boxes as OB, difflib as _dl
UL_ITEMS = []; UL_META = []
_nrm = lambda s_: re.sub(r"[^a-z]", "", s_.lower().replace("ſ", "s"))
def _page_seq(path, box, phrase):
    """the OCR words of phrase on the page (inside box), in reading order"""
    ws = [w for w in OB.words(path) if box[0] <= w[1] < box[2] and box[1] <= w[2] < box[3] and _nrm(w[0])]
    tg = [_nrm(x) for x in phrase.split() if _nrm(x)]; sq = [_nrm(w[0]) for w in ws]; best, bi = 0, None
    for i in range(len(sq) - len(tg) + 1):
        sc = sum(_dl.SequenceMatcher(None, a, b).ratio() for a, b in zip(sq[i:i + len(tg)], tg)) / len(tg)
        if sc > best: best, bi = sc, i
    assert bi is not None and best > 0.6, (phrase, best)
    return [w for w in ws[bi:bi + len(tg)]]
def read_times(pw, t_from, n_spoken):
    """v4: time each page word by the voice: align the page words to the next n_spoken spoken words after t_from (film time);
    words the voice skips or splits (para- / lysis) take times between their neighbours"""
    sp = [(w, a, b) for w, a, b in WORDS if a >= t_from - 1e-6][:n_spoken]
    P_ = [_nrm(w[0]) for w in pw]; Q_ = [w for w, _, _ in sp]; tm = [None] * len(P_)
    for blk in _dl.SequenceMatcher(None, P_, Q_, autojunk=False).get_matching_blocks():
        for k in range(blk.size): tm[blk.a + k] = (sp[blk.b + k][1], sp[blk.b + k][2])
    for k in range(len(P_) - 1):                                             # a word split over two lines (para- / lysis): share the spoken word's time
        if pw[k][0].endswith("-") and tm[k] is None and tm[k + 1] is None:
            hit = next(((a, b) for w, a, b in sp if w == P_[k] + P_[k + 1]), None)
            if hit: mid = hit[0] + (hit[1] - hit[0]) * len(P_[k]) / (len(P_[k]) + len(P_[k + 1])); tm[k] = (hit[0], mid); tm[k + 1] = (mid, hit[1])
    for k in range(len(tm)):                                                 # fill the gaps
        if tm[k] is None:
            prv = next((tm[j][1] for j in range(k - 1, -1, -1) if tm[j]), sp[0][1]); nxt = next((tm[j][0] for j in range(k + 1, len(tm)) if tm[j]), prv + 0.3)
            tm[k] = (prv, max(prv + 0.05, nxt))
    return tm
def sync_under(path, box, mp, groups, seed=1):
    """v4 (Sam: 'no underlining of the relevant text at the right time'): pencil lines that grow under each page word
    while it is said. groups: [(page_phrase, times)] where times is [(t0, t1)] per word (film time) or one (t0, t1) for the phrase.
    Returns f(im, t_film) -> im."""
    rows = {}
    for phrase, times in groups:
        pw = _page_seq(path, box, phrase)
        if isinstance(times[0], (int, float)):                               # one span: share it out by word length
            L_ = np.cumsum([0] + [len(w[0]) + 1 for w in pw]); t0, t1 = times
            times = [(t0 + (t1 - t0) * L_[k] / L_[-1], t0 + (t1 - t0) * L_[k + 1] / L_[-1]) for k in range(len(pw))]
        say = [w[0] for w in pw]                                             # the words as the voice says them (a split word once, on its first line)
        for k in range(len(say) - 1):
            if say[k].endswith("-"): say[k] = say[k][:-1] + say[k + 1]; say[k + 1] = ""
        hm = float(np.median([w[4] for w in pw]))                           # descenders and semicolons make tall boxes: use the line's x-height box
        for w, (a, b), sw in zip(pw, times, say):
            x0, y1 = mp(w[1], w[2] + min(w[4], hm)); x1, _ = mp(w[1] + w[3], w[2] + min(w[4], hm))
            rows.setdefault((w[6], w[7], w[5]), []).append((a, b, x0, x1, y1, sw))
    for phrase, times in groups:
        UL_META.append(phrase)
    lines_ = []
    for k, (key, ws) in enumerate(sorted(rows.items(), key=lambda kv: min(x[0] for x in kv[1]))):
        ws.sort(key=lambda x: x[2]); X0, X1 = ws[0][2] - 3, ws[-1][3] + 3; y = max(x[4] for x in ws) + 7
        P = pencil(X0, y, X1, y, seed=seed + k, w=5)
        kt = []; kx = []
        for a, b, x0, x1, _, _ in ws: kt += [a, max(a + 0.04, b)]; kx += [x0 - 3, x1 + 3]
        lines_.append((P, np.array(kt), np.array(kx), X0, X1))
        UL_ITEMS.append({"kind": "underline", "anim": "words", "t_film": (float(kt[0]), float(kt[-1])), "box": [int(min(X0, 960 + (X0 - 960) * 1.08)) - 4, int(min(y - 40, 560 + (y - 40 - 560) * 1.08)), int(max(X1, 960 + (X1 - 960) * 1.08)) + 4, int(max(y + 6, 560 + (y + 6 - 560) * 1.08)) + 4],   # the box covers the slow push
                         "spoken": " ".join(x[5] for x in ws if x[5])})
    def f(im, t):
        for P, kt, kx, X0, X1 in lines_:
            if t < kt[0]: continue
            x = np.interp(t, kt, kx); im = under(im, P, (x - X0) / max(1.0, X1 - X0))
        return im
    return f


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

def memo_t(fn, q=1 / 15, key=None):
    cache = {}
    def f(t, d):
        k = key(t) if key else round(t / q)
        if k not in cache:
            if len(cache) > 6: cache.clear()
            cache[k] = fn(t if key else k * q, d)
        return cache[k]
    return f


Z = lambda: np.zeros((H, W))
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



def wx(word, after):
    w = re.sub(r'[^a-z0-9]', '', word.lower())
    for x, a, b in WORDS:
        if a >= after - 1e-6 and x == w: return a
    raise KeyError(word)




# ================================================================ v2 (13 Dec 2026, Sam: "new VFX, transitions, animations"): print-family transitions
# A transition runs over the first TD seconds of a shot: the outgoing shot keeps rendering past its end (its moves are clamped),
# the incoming shot is revealed through a mask. Kinds: tear (paper torn away), ink (ink bleeds the new print in), halftone
# (the old frame breaks into shrinking dots), iris (a circle opens from a point: match cuts), whip (camera whip with blur),
# register (the new print lands in three plates sliding into register), lift (the old sheet is lifted off the desk).
import cv2 as _cv2
_RS0 = run_seg
TRANS = {}                     # start time (rounded to the frame) -> (kind, dur, opts)
_PREV = [None]                 # (render, dur) of the last segment
_RNG2 = np.random.default_rng(77)
_TEDGE = gaussian_filter(_RNG2.normal(0, 1, H + 400), 28); _TEDGE = _TEDGE / np.abs(_TEDGE).max()
_TFINE = gaussian_filter(_RNG2.normal(0, 1, H + 400), 2.5); _TFINE = _TFINE / np.abs(_TFINE).max()
_TINK = gaussian_filter(_RNG2.normal(0, 1, (H // 4, W // 4)), 7); _TINK = (_TINK - _TINK.min()) / np.ptp(_TINK)
_TINK = _cv2.resize(_TINK.astype(np.float32), (W, H)) + 0.08 * gaussian_filter(_RNG2.normal(0, 1, (H, W)), 1.5)


def _A(im): return np.asarray(im.convert("RGB") if im.mode != "RGB" else im, np.float32)


def tmix(kind, A0, B0, u, o):
    """u: 0..1 through the transition (eased by caller)"""
    if kind == "tear":                                                         # the old print is torn away left to right
        x = -260 + (W + 520) * u
        edge = x + 70 * _TEDGE[:H] + 5 * _TFINE[:H]
        m = (XX_ < edge[:, None]).astype(np.float32)                              # 1 = new
        band = ((XX_ >= edge[:, None]) & (XX_ < edge[:, None] + 10 + 6 * np.abs(_TFINE[50:50 + H, None]))).astype(np.float32)
        sh = np.clip((edge[:, None] - XX_) / 40, 0, 1); sh = 1 - 0.45 * (1 - sh) * m       # the torn sheet's shadow on the new
        out = B0 * (m * sh)[..., None] + A0 * (1 - m)[..., None]
        return out * (1 - band[..., None]) + np.array(PAPER, np.float32) * band[..., None]
    if kind == "black":                                                        # v4: a cut to black for a breath, then a cut in
        return A0 * 0.0 if u < 0.999 else B0
    if kind == "ink":                                                          # ink spreads from a point, ragged
        cx, cy = o.get("at", (W / 2, H / 2))
        r = np.hypot(XX_ - cx, YY_ - cy) / np.hypot(W, H)
        f = r * 1.15 + 0.35 * _TINK
        th = -0.1 + 1.6 * u
        m = np.clip((th - f) / 0.03, 0, 1)
        fringe = np.clip(1 - np.abs(th - f) / 0.025, 0, 1) * (u < 0.98)
        out = B0 * m[..., None] + A0 * (1 - m)[..., None]
        return out * (1 - 0.75 * fringe[..., None]) + np.array(INK, np.float32) * 0.75 * fringe[..., None]
    if kind == "halftone":                                                     # the old frame breaks into dots that shrink away
        cell = o.get("cell", 26)
        gx = (XX_ % cell) - cell / 2; gy = (YY_ % cell) - cell / 2
        lum = _cv2.resize(_cv2.resize(A0.mean(-1), (W // cell + 1, H // cell + 1), interpolation=_cv2.INTER_AREA), (W, H), interpolation=_cv2.INTER_NEAREST) / 255
        rad = cell * 0.72 * (1 - u) * (0.45 + 0.55 * lum) + 0.01
        m = np.clip(rad - np.hypot(gx, gy), 0, 1)                                 # 1 = old dot
        if u < 0.25: m = np.maximum(m, 1 - u / 0.25)
        return A0 * m[..., None] + B0 * (1 - m)[..., None]
    if kind == "iris":
        cx, cy = o.get("at", (W / 2, H / 2)); r0 = o.get("r0", 0)
        r = r0 + (np.hypot(W, H) - r0) * u
        m = np.clip(r - np.hypot(XX_ - cx, YY_ - cy), 0, 1)
        ring = np.clip(1 - np.abs(r - np.hypot(XX_ - cx, YY_ - cy)) / 5, 0, 1) * (0.05 < u < 0.97)
        out = B0 * m[..., None] + A0 * (1 - m)[..., None]
        return out * (1 - ring[..., None]) + np.array(T.CREAM, np.float32) * ring[..., None]
    if kind == "whip":                                                         # camera whips sideways between two sheets
        sg = o.get("dir", 1); off = int(W * u) * sg
        Ma = np.float32([[1, 0, -off], [0, 1, 0]]); Mb = np.float32([[1, 0, sg * W - off], [0, 1, 0]])
        a = _cv2.warpAffine(A0, Ma, (W, H), borderMode=_cv2.BORDER_CONSTANT); b = _cv2.warpAffine(B0, Mb, (W, H), borderMode=_cv2.BORDER_CONSTANT)
        out = a + b; k = int(2 + 120 * np.sin(np.pi * u))
        if k > 2: out = _cv2.filter2D(out, -1, np.ones((1, k), np.float32) / k)
        return out
    if kind == "register":                                                     # v2b "lay": a fresh print is laid down on the old one (RGB split read as glitch)
        v = 1 - u; s = 1 + 0.10 * v; ang = -5 * v * o.get("dir", 1)
        M = _cv2.getRotationMatrix2D((W / 2, H / 2), ang, s); M[0, 2] += 260 * v; M[1, 2] += -420 * v ** 1.6
        b = _cv2.warpAffine(B0, M, (W, H), borderMode=_cv2.BORDER_CONSTANT)
        al = _cv2.warpAffine(np.ones((H, W), np.float32), M, (W, H))
        shm = _cv2.GaussianBlur(_cv2.warpAffine(al, np.float32([[1, 0, 20 + 70 * v], [0, 1, 30 + 90 * v]]), (W, H)), (0, 0), 12 + 30 * v)
        a = A0 * (1 - 0.5 * shm[..., None])
        return a * (1 - al[..., None]) + b * al[..., None]
    if kind == "lift":                                                         # the old sheet is lifted off: shrinks, turns, leaves
        s = 1 - 0.18 * u; ang = 6 * u * o.get("dir", 1); ty = -1250 * u ** 2.2
        M = _cv2.getRotationMatrix2D((W / 2, H / 2), ang, s); M[1, 2] += ty
        a = _cv2.warpAffine(A0, M, (W, H), borderMode=_cv2.BORDER_CONSTANT)
        al = _cv2.warpAffine(np.ones((H, W), np.float32), M, (W, H))
        shm = _cv2.GaussianBlur(_cv2.warpAffine(al, np.float32([[1, 0, 18 + 60 * u], [0, 1, 26 + 80 * u]]), (W, H)), (0, 0), 14 + 30 * u)
        b = B0 * (1 - 0.55 * shm[..., None])
        return b * (1 - al[..., None]) + a * al[..., None]
    return B0


def run_seg(i, t0, t1, kind, render, texts=(), move=None, src=None, scale="medium", foley=None, extra=None, n=None):
    key = round(t0 * FPS); tr = TRANS.get(key); prev = _PREV[0]
    if tr and prev is not None:
        tkind, td, o = tr; pr, pd = prev; r0 = render
        def render(t, d, r0=r0, pr=pr, pd=pd, tkind=tkind, td=td, o=o):
            B_ = r0(t, d)
            if t >= td: return B_
            A_ = pr(pd + t, pd); u = ease(t / td) if tkind not in ("whip",) else (0.5 - 0.5 * np.cos(np.pi * t / td))
            return Image.fromarray(np.clip(tmix(tkind, _A(A_), _A(B_), u, o), 0, 255).astype(np.uint8))
        extra = {**(extra or {}), "transition_in": {"kind": tkind, "dur": td}}
    ai = globals()["arrive_in"]
    if tr and prev is not None: globals()["arrive_in"] = lambda im, e: im
    try: _RS0(i, t0, t1, kind, render, texts, move, src, scale, foley, extra, n)
    finally: globals()["arrive_in"] = ai
    _PREV[0] = (render, t1 - t0)


def lamp(im, t, d, x0=520, x1=1300, y=260, k=0.32):
    """a warm reading lamp drifting across a page (the ch4 ending was lamp-lit): light falls off from a moving centre"""
    x = x0 + (x1 - x0) * ease(t / max(d, 0.1)); r = np.hypot(XX_ - x, YY_ - y) / 900
    g = (1 - k) + k * 1.25 * np.exp(-r * r * 1.6)
    a = np.asarray(im, np.float32) * g[..., None] * np.array((1.04, 1.0, 0.92), np.float32)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def spring(u, k=7.0, z=3.2):
    """0 -> 1 with a damped overshoot (balance swing, stamps)"""
    u = max(0.0, u); return 1 - np.exp(-z * u) * np.cos(k * u)


# ================================================================ chapter 5 helpers
CONE = {"L": (157, 36, 11), "M": (83, 145, 100), "S": (21, 77, 174)}     # the locked cone inks (7 Dec 2026), always lettered
INK = (30, 24, 22)
PAPER = (238, 230, 212)
def F(k, s): return T.F(k, s)
ARCH = os.path.join(T.LIB, "public/fonts", "archivo-latin-800-normal.woff2")    # the grid style's grotesque (Swiss/Bauhaus)
def G_(s): return ImageFont.truetype(ARCH, s)
from PIL import ImageFont


def night_print(lit, extra=None, seed=51, cap=None, label="RECONSTRUCTION"):
    """the reconstruction rule: lit paper cut out of the night ink, drums for colour (extra: {drum: coverage})"""
    B = np.full((H, W), 0.9) * (1 - np.clip(lit, 0, 1))
    if cap: B = T.caption_cut(B, cap, y=970)
    layers = [(B, "black")] + [(v, k) for k, v in (extra or {}).items()]
    return T.riso_print(layers, seed)


def paper_print(lit, extra=None, seed=52, cap=None):
    """v2 (variety gate V3): the same riso print the other way round: ink lines on bare paper, caption in ink"""
    B = np.clip(lit, 0, 1) * 0.92
    if cap: B = np.maximum(B, T.text_cov(cap, T.F("mono", 28), 960, 970) * 0.92)
    return T.riso_print([(B, "black")] + [(v, k) for k, v in (extra or {}).items()], seed)


_WARP = None
def hand(a):
    """v3 (Sam: diagrams look coded): a hand-drawn wobble and uneven ink. Lines are displaced by a slow noise field (about 2 px)
    and the ink is thinned and thickened by the paper's own texture, so no edge is ruler-perfect"""
    global _WARP
    if _WARP is None:
        r = np.random.default_rng(91)
        dx = gaussian_filter(r.normal(0, 1, (H, W)), 18); dy = gaussian_filter(r.normal(0, 1, (H, W)), 18)
        dx *= 2.4 / (np.abs(dx).max() + 1e-6); dy *= 2.4 / (np.abs(dy).max() + 1e-6)
        _WARP = ((XX_ + dx).astype(np.float32), (YY_ + dy).astype(np.float32), gaussian_filter(r.normal(0, 1, (H, W)), 1.4))
    mx, my, nz = _WARP
    a = cv2.remap(np.asarray(a, np.float32), mx, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    ink = 1 - a.mean(-1, keepdims=True) / 255                                  # how much ink is here
    a = a + ink * 255 * 0.10 * np.clip(nz[..., None], -1.5, 1.5)               # uneven ink: a little paper shows through the strokes
    return a


def paper_grain(a, seed=3):
    """a flat paper print (the grid style): paper texture plus a fine grain, no vignette games"""
    a = hand(a)
    rng = np.random.default_rng(seed); n = gaussian_filter(rng.normal(0, 1, (H, W)), 0.8)
    a = np.asarray(a, np.float32) * (0.95 + 0.07 * T.PAPER_TEX[..., None]) + n[..., None] * 4.0
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


_HI_CACHE = {}
def hand_ink(g, seed=0, amp=2.6, bleed=0.5):
    """v4b: the drawn look. A steady (never boiling) low-frequency wobble so ruled lines waver like a pen, plus a soft ink
    spread where strokes are dark. Applied to the whole diagram plate, so grid, bars, curves and type all share one hand."""
    from scipy.ndimage import map_coordinates, gaussian_filter
    k = (seed, g.size)
    if k not in _HI_CACHE:
        r = np.random.default_rng(seed)
        dx = gaussian_filter(r.standard_normal((H, W)), 38); dy = gaussian_filter(r.standard_normal((H, W)), 38)
        dx *= amp / (np.abs(dx).max() + 1e-6); dy *= amp / (np.abs(dy).max() + 1e-6)
        fine = gaussian_filter(r.standard_normal((H, W)), 1.2); fine /= (np.abs(fine).max() + 1e-6)
        yy, xx = np.mgrid[:H, :W].astype(np.float32)
        _HI_CACHE.clear(); _HI_CACHE[k] = (yy + dy, xx + dx, fine)
    Y_, X_, fine = _HI_CACHE[k]
    a = np.asarray(g, np.float32)
    out = np.stack([map_coordinates(a[..., c], [Y_, X_], order=1, mode="nearest") for c in range(3)], -1)
    dark = np.clip((180 - out.mean(-1)) / 140, 0, 1)                         # ink edges: a little ragged, a little pooled
    soft = gaussian_filter(dark, 1.4); edge = np.clip(soft - dark, 0, 1) * (0.5 + 0.5 * fine)
    out = out * (1 - bleed * edge[..., None]) + np.array(INK, np.float32) * bleed * edge[..., None]
    return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))

def grid_counters(vals, u, title="ONE SPOT · ANY LIGHT", nums=False, missing=None, beam=1.0, sub=None, ghost=None, two=None, build=None, hue=None):
    """KEY IMAGE (Swiss/Bauhaus grid print): one spot, three counters under it lettered L, M, S, filling to three heights.
    vals: three heights 0..1; u: three fill progresses; missing: a letter drawn as an empty outline (Young's guess)"""
    g = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(g)
    for x in range(160, W - 159, 200): d.line((x, 120, x, 960), fill=(222, 212, 192), width=2)          # the 8-column grid
    for y in range(120, 961, 120): d.line((160, y, W - 160, y), fill=(222, 212, 192), width=2)
    d.text((160, 70), title, font=G_(40), fill=INK, anchor="lm")
    d.line((160, 108, W - 160, 108), fill=INK, width=6)
    # the spot and the beam (left block: columns 1-3)
    cx, cy = 460, 520
    bs, bb, bx = build if build is not None else (1.0, 1.0, 3.0)              # v4: the key image builds on the words
    beam = beam * float(np.clip(bb, 0, 1))
    if beam > 0:
        if hue is None: bc = (250, 214, 120)
        else:                                                                  # "any light": the light runs through our drum inks, softened toward paper
            pal = [(255, 226, 0), (255, 64, 0), (255, 72, 176), (94, 56, 158), (94, 200, 229), (94, 200, 0), (255, 226, 0)]
            q = (hue * 4.0) % (len(pal) - 1); i0 = int(q); fq = q - i0
            bc = tuple(int(0.72 * (pal[i0][j] * (1 - fq) + pal[i0 + 1][j] * fq) + 0.28 * PAPER[j]) for j in range(3))
        if two is None:
            xe = 160 + (cx - 30 - 160) * ease(beam)
            d.polygon([(160, 300), (160, 740), (xe, cy + 22 + (1 - ease(beam)) * 198), (xe, cy - 22 - (1 - ease(beam)) * 198)], fill=bc)
        else:                                                                # v2: two different lights, one after the other
            for j, (yy0, lab) in enumerate(((250, "RAINBOW"), (650, "SCREEN"))):
                on = two[j]
                if on <= 0: continue
                col = (250, 214, 120) if j == 0 else (236, 196, 70)
                d.polygon([(260, yy0 + 40), (260, yy0 + 140), (cx - 30, cy + 14), (cx - 30, cy - 14)], fill=tuple(int(PAPER[q] + (col[q] - PAPER[q]) * on) for q in range(3)))
                if j == 0:
                    for q in range(100): d.line((160 + q, yy0 + 40, 160 + q, yy0 + 140), fill=tuple(int(v * 255) for v in __import__("colorsys").hsv_to_rgb(0.75 * (1 - q / 100) * 0.92, 0.8, 0.95)))
                else:
                    for q in range(0, 100, 12):
                        for ci, cc in enumerate(((236, 50, 40), (50, 190, 70), (50, 80, 210))): d.rectangle((160 + q + ci * 4, yy0 + 40, 160 + q + ci * 4 + 3, yy0 + 140), fill=cc)
                d.text((210, yy0 + 170), lab, font=G_(26), fill=INK, anchor="mm")
    if bs > 0:
        rs = 60 * (1 + 0.5 * (1 - spring(min(1.0, bs) * 0.9, 9, 5)))
        d.ellipse((cx - rs, cy - rs, cx + rs, cy + rs), fill=INK); d.ellipse((cx - rs * 0.37, cy - rs * 0.37, cx + rs * 0.37, cy + rs * 0.37), fill=PAPER)
        d.text((cx, cy + 120), "ONE SPOT", font=G_(30), fill=INK, anchor="mm")
    if bx > 0: d.line((cx + 90, cy, 820, cy), fill=INK, width=6); d.polygon([(820, cy - 16), (850, cy), (820, cy + 16)], fill=INK)
    # three counters (columns 5-8)
    for k, (ltr, v) in enumerate(zip("LMS", vals)):
        x0 = 920 + k * 280; x1 = x0 + 200; y0, y1 = 220, 860
        if bx <= k: continue
        d.rectangle((x0, y0, x1, y1), outline=INK, width=6)
        hgt = (y1 - y0 - 12) * v * ease(u[k])
        if ltr != missing and hgt > 0: d.rectangle((x0 + 6, y1 - 6 - hgt, x1 - 6, y1 - 6), fill=CONE[ltr])
        if ghost is not None and ltr == missing:
            gh = (y1 - y0 - 12) * ghost
            for yy in range(int(y1 - 6 - gh), y1 - 6, 18): d.line((x0 + 10, yy, x1 - 10, yy), fill=CONE[ltr], width=3)
        d.text(((x0 + x1) / 2, y1 + 50), ltr, font=G_(64), fill=INK, anchor="mm")
        if nums and u[k] > 0.6 and ltr != missing:
            d.text(((x0 + x1) / 2, y1 - 6 - hgt - 34), f"{int(round(v * 100))}", font=G_(44), fill=INK, anchor="mm")
    if sub: d.text((160, 1010), sub, font=F("mono", 28), fill=INK, anchor="lm")
    return paper_grain(hand_ink(g, seed=14))


def boxes_plate(n, words):
    """the obvious answer: little letterpress boxes, one per colour, stacking on the spot until they overflow"""
    lit = Z(); rng = np.random.default_rng(5); c_ = T.canvas(); d = ImageDraw.Draw(c_); P = Z()
    dr = {k_: T.canvas() for k_ in ("pink", "aqua", "yellow")}; dd_ = {k_: ImageDraw.Draw(v) for k_, v in dr.items()}
    cx, cy = 960, 760
    nn = int(np.ceil(n)); fr_ = n - int(n) if n != int(n) else 1.0
    for k in range(nn):
        col, row = [4, 3, 5, 2, 6, 1, 7, 0, 8][k % 9], k // 9; x = 960 + (col - 4) * 176 + rng.uniform(-6, 6); y = 820 - row * 92 + rng.uniform(-4, 4)
        sc = 1.0 if (k < nn - 1 or n < 5) else 1 + 0.9 * (1 - spring(fr_ * 2.2, 9, 4))          # v2: the newest box stamps down
        w_, h_ = 80 * sc, 38 * sc
        d.rectangle((x - w_, y - h_, x + w_, y + h_), outline=255, width=5)
        w = words[k % len(words)]
        for k_, v_ in _BOXINK.get(w, {}).items(): dd_[k_].rectangle((x - w_ + 4, y - h_ + 4, x + w_ - 4, y + h_ - 4), fill=int(255 * v_))   # v4: each box printed in the colour it names d.text((x, y), w, font=F("mono", int((22 if len(w) < 9 else 17) * sc)), fill=255, anchor="mm")
    lit = T.cov(c_)
    return paper_print(lit, {k_: T.cov(v) for k_, v in dr.items()}, seed=61, cap="ONE DETECTOR FOR EVERY COLOUR?")
_BOXINK = {"YELLOW": {"yellow": 1}, "ORANGE": {"pink": .5, "yellow": 1}, "TEAL": {"aqua": 1, "yellow": .35}, "SCARLET": {"pink": 1, "yellow": .9},
           "LILAC": {"pink": .4, "aqua": .4}, "OCHRE": {"yellow": .8, "pink": .3, "aqua": .1}, "SAGE": {"aqua": .35, "yellow": .45}, "CRIMSON": {"pink": 1, "yellow": .5, "aqua": .2},
           "AMBER": {"yellow": 1, "pink": .4}, "CYAN": {"aqua": 1}, "UMBER": {"yellow": .5, "pink": .45, "aqua": .35}, "ROSE": {"pink": .55},
           "MAUVE": {"pink": .5, "aqua": .35}, "OLIVE": {"yellow": .7, "aqua": .4, "pink": .2}, "IVORY": {"yellow": .12}, "PLUM": {"pink": .8, "aqua": .6},
           "RUST": {"pink": .8, "yellow": .8, "aqua": .25}, "LIME": {"yellow": 1, "aqua": .4}}


_INKS = {"RED": {"pink": 1.0, "yellow": 1.0}, "YELLOW": {"yellow": 1.0}, "BLUE": {"aqua": 1.0, "pink": 0.58},
         "GREEN": {"aqua": 1.0, "yellow": 1.0}, "VIOLET": {"pink": 1.0, "aqua": 1.0}}
def particles(labels, strike=0.0, relabel=0.0, sweep=1.0, fills=(1.0, 1.0, 1.0), tick=0.0, rep_=0.0, pulse=0.0):
    """Young's guess: three sensitive particles at one spot, each printed in the colour he named as it is said
    (v4, Sam: 'the red, yellow and blue colors should be on the frame'); labels struck through in saffron, re-set"""
    c_ = T.canvas(); d = ImageDraw.Draw(c_); Y = Z(); yc = T.canvas(); dy = ImageDraw.Draw(yc)
    xs = (600, 960, 1320); ink = {"pink": Z(), "aqua": Z(), "yellow": Z()}
    for k, x in enumerate(xs):
        nm = labels[1][k] if relabel >= 0.5 else labels[0][k]; f_ = 1.0 if relabel >= 0.5 else float(np.clip(fills[k], 0, 1))
        if f_ > 0:
            dm = disc(x, 400, 83 * (0.6 + 0.4 * ease(f_)) * (1 + 0.16 * np.sin(np.pi * np.clip(pulse - k * 0.18, 0, 1)))) * ease(f_)
            for dr, v in _INKS[nm].items(): ink[dr] = np.maximum(ink[dr], dm * v)
        d.ellipse((x - 95, 400 - 95, x + 95, 400 + 95), outline=255, width=12)
        d.ellipse((x - 30, 400 - 30, x + 30, 400 + 30), fill=255)
        a = labels[0][k]; b = labels[1][k]
        if relabel < 0.5: d.text((x, 620), a, font=F("mono", 46), fill=255, anchor="mm")
        else: d.text((x, 620), b, font=F("mono", 46), fill=255, anchor="mm")
        if strike > 0 and relabel < 0.5:
            wd = 130 * ease(strike); dy.line((x - 130, 622, x - 130 + 2 * wd, 618), fill=255, width=9)
    if tick > 0:                                                              # v4d: "what scientists are meant to do": a saffron tick
        e_ = ease(tick); pts = [(1490, 600), (1535, 650), (1630, 540)]
        if e_ < 0.4: dy.line((pts[0][0], pts[0][1], pts[0][0] + (pts[1][0] - pts[0][0]) * e_ / 0.4, pts[0][1] + (pts[1][1] - pts[0][1]) * e_ / 0.4), fill=255, width=11)
        else:
            k_ = (e_ - 0.4) / 0.6; dy.line(pts[:2], fill=255, width=11); dy.line((pts[1][0], pts[1][1], pts[1][0] + (pts[2][0] - pts[1][0]) * k_, pts[1][1] + (pts[2][1] - pts[1][1]) * k_), fill=255, width=11)
    if tick > 0:
        TK = T.cov(yc); ink["pink"] = np.maximum(ink["pink"], TK * 0.55)     # saffron = yellow + a little pink
    if rep_ > 0:                                                              # v4d: "made it famous": the trio prints again and again, outward
        nm3 = labels[1] if relabel >= 0.5 else labels[0]
        for gy in range(90, H, 170):
            for gx in range(110, W, 300):
                if abs(gy - 400) < 170 and 420 < gx < 1500: continue          # keep the big trio clear
                if 560 < gy < 700 and 420 < gx < 1500: continue               # and its labels
                if gy > 900 or (1380 < gx < 1760 and 470 < gy < 720): continue   # v5: and the caption band and the tick
                r_ = np.hypot(gx - 960, (gy - 420) * 1.3) / 1150; v_ = ease((rep_ * 1.25 - r_) / 0.15)
                if v_ <= 0: continue
                for q, nm in enumerate(nm3):
                    dm = disc(gx - 70 + q * 70, gy, 26 * v_) * v_ * 0.85
                    for dr, vv in _INKS[nm].items(): ink[dr] = np.maximum(ink[dr], dm * vv)
    lit = T.cov(c_); Y = T.cov(yc)
    lit = np.maximum(lit, np.maximum(ink["pink"], np.maximum(ink["aqua"], ink["yellow"])))   # paper under the inks (drums print on paper, not on the night)
    ink["yellow"] = np.maximum(ink["yellow"], Y)
    return night_print(lit, {k_: v for k_, v in ink.items() if v.max() > 0}, seed=63, cap="JUST THREE KINDS, HE SAID")


def balance(tip):
    """three particles outweigh every colour: a carved balance tipping toward three"""
    c_ = T.canvas(); d = ImageDraw.Draw(c_); ang = np.radians(14 * spring(tip * 1.6, 8, 2.6)); cx, cy = 960, 380
    dx, dy = 520 * np.cos(ang), 520 * np.sin(ang)
    d.polygon([(cx - 40, 900), (cx + 40, 900), (cx + 10, cy), (cx - 10, cy)], fill=255)
    d.line((cx - dx, cy - dy, cx + dx, cy + dy), fill=255, width=14)
    for sgn in (-1, 1):
        px, py = cx + sgn * dx, cy + sgn * dy
        d.line((px, py, px - 110, py + 230), fill=255, width=5); d.line((px, py, px + 110, py + 230), fill=255, width=5)
        d.arc((px - 170, py + 170, px + 170, py + 320), 0, 180, fill=255, width=12)
    lit = T.cov(c_)
    # left pan: every colour (the Werner swatch plate, small); right pan: three particles
    sw = Image.new("RGB", (300, 418), (238, 230, 212))
    for k_, (p_, bx_) in enumerate(zip(("yellows", "blues", "greens", "reds"), ((560, 900, 700, 2700), (1150, 800, 1290, 3200), (1150, 900, 1290, 2950), (560, 900, 700, 3250)))):
        st = Image.open(S + f"werner1821_{p_}_getty_ia.jpg").convert("RGB").crop(bx_).resize((62, 400)); sw.paste(st, (14 + k_ * 72, 9))
    out = paper_print(lit, seed=65, cap="EVERY COLOUR AGAINST THREE")
    lx, ly = cx - dx, cy - dy
    g = np.asarray(out).copy(); s = np.asarray(sw)
    x0, y0 = int(lx - 150), int(ly + 245 - 418)
    g[max(0, y0):y0 + 418, x0:x0 + 300] = s[max(0, -y0):, :]
    out = Image.fromarray(g); d2 = ImageDraw.Draw(out); rx, ry = cx + dx, cy + dy
    for k in range(3):
        x = rx - 90 + k * 90; d2.ellipse((x - 36, ry + 175, x + 36, ry + 247), fill=(38, 34, 36))
    return out


def subpixel_plate(empty=0.0):
    """the real macro photo of a screen's sub-pixels (Unsplash, Maltsev; TODAY); 'Y?' set into an empty slot"""
    im = T.cover(S + "screen_subpixels_maltsev_unsplash.jpg", (300, 1100, 2260, 2203), (0.5, 0.5))
    im = Image.blend(im, im.convert("L").convert("RGB"), 0.22)                # v3b harmony: a touch less saturated (still the real photo)
    if empty > 0:
        d = ImageDraw.Draw(im); x, y = 1420, 470
        d.rectangle((x - 60, y - 120, x + 60, y + 120), fill=(14, 12, 12), outline=T.CREAM + (0,), width=int(4 * empty))
        d.text((x, y), "Y?", font=F("mono", 56), fill=tuple(int(c * empty) for c in T.CREAM), anchor="mm")
    return im


def spectrum_mix(u_slide=0.0, swap=0.0, split=0.0, shuffle=0.0):
    """left: a spectrum's yellow; right: red + green light overprinted into the same-looking yellow.
    split: a cyanotype prism splits the mix back into red and green (Maxwell); the spectrum yellow stays one"""
    g = T._ground().copy(); d = ImageDraw.Draw(g)
    xs = np.linspace(0, 1, 900); band = Image.new("RGB", (900, 120))
    import colorsys
    arr = np.zeros((120, 900, 3), np.uint8)
    for i, x in enumerate(xs):
        r, gg, b = colorsys.hsv_to_rgb(0.78 * (1 - x) * 0.92, 0.85, 0.95); arr[:, i] = (b * 255, gg * 255, r * 255)
    band = Image.fromarray(arr[:, ::-1])
    g.paste(band, (510, 140)); d.text((960, 100), "A RAINBOW'S BAND", font=F("mono", 26), fill=T.CREAM, anchor="mm")
    Yc = (247, 214, 46)
    off = 260 * (1 - ease(u_slide))
    xl, xr = 700 + 0 * off, 1220 - 0 * off
    xl = 960 - 180 - off; xr = 960 + 180 + off
    yl = yr = 0.0
    if shuffle > 0:                                                         # v2: the shell game
        k_ = int(min(shuffle, 2.999)); f_ = ease(shuffle - k_) if shuffle < 3 else 1.0
        a_, b_ = (xl, xr) if k_ % 2 == 0 else (xr, xl)
        xl, xr = a_ + (b_ - a_) * f_, b_ + (a_ - b_) * f_; yl, yr = -150 * np.sin(np.pi * f_), 150 * np.sin(np.pi * f_)
    d.rectangle((xl - 170, 450 + yl, xl + 170, 730 + yl), fill=Yc); d.rectangle((xr - 170, 450 + yr, xr + 170, 730 + yr), fill=Yc)
    labs = ("RAINBOW", "MIX") if swap < 0.5 else ("MIX", "RAINBOW")
    if shuffle > 0: pass
    elif u_slide < 0.95:
        d.text((xl, 760), labs[0], font=F("mono", 30), fill=T.CREAM, anchor="mm"); d.text((xr, 760), labs[1], font=F("mono", 30), fill=T.CREAM, anchor="mm")
    if u_slide >= 0.95 and (shuffle <= 0 or shuffle >= 3):
        d.text((960, 790), "WHICH IS WHICH?", font=F("mono", 30), fill=T.CREAM, anchor="mm")
    if u_slide <= 0: d.line((1100, 262, xl, 450), fill=Yc, width=3)                     # from the band's own yellow, gone once they move
    return g


def prism_split(u, beam=1.0, cap=True):
    """cyanotype (optics): a prism takes the mix apart into red and green; the rainbow's yellow goes through as one"""
    c_ = T.canvas(); d = ImageDraw.Draw(c_)
    d.polygon([(960, 300), (820, 640), (1100, 640)], outline=255, width=8)
    for y0, lab in ((380, "MIX"), (560, "RAINBOW")):
        ye = 470 if y0 == 380 else 520; b_ = ease(beam); d.line((300, y0, 300 + 580 * b_, y0 + (ye - y0) * b_), fill=255, width=10)
        d.text((300, y0 - 40), lab, font=F("mono", 34), fill=255, anchor="lm")
    cy = DS.cyan(Image.fromarray((T.cov(c_) * 255).astype(np.uint8)).convert("RGB"), keep_colour=False) if hasattr(DS, "cyan") else None
    base = np.asarray(cy if cy is not None else T._ground(), np.float32).copy()
    out = Image.fromarray(base.clip(0, 255).astype(np.uint8)); dd = ImageDraw.Draw(out)
    k = ease(u)
    if k > 0:
        dd.line((1040, 470, 1040 + 520 * k, 330), fill=(236, 74, 60), width=12); dd.line((1040, 480, 1040 + 520 * k, 420), fill=(96, 186, 96), width=12)
        dd.line((1040, 525, 1040 + 520 * k, 560), fill=(247, 214, 46), width=12)
        if k > 0.8:
            dd.text((1600, 320), "RED", font=F("mono", 30), fill=T.CREAM, anchor="lm"); dd.text((1600, 420), "GREEN", font=F("mono", 30), fill=T.CREAM, anchor="lm"); dd.text((1600, 565), "STILL ONE", font=F("mono", 30), fill=T.CREAM, anchor="lm")
    if cap: dd.text((960, 1000), "A PRISM CAN TELL THEM APART. YOUR EYE CAN'T.", font=F("mono", 28), fill=T.CREAM, anchor="mm")
    return out


def phone_bow(u, split=0.0):
    """the phone, as a print; on "trick" its yellow screen opens into red and green stripes, then closes again"""
    c_ = T.canvas(); d = ImageDraw.Draw(c_); ang = 0.0                       # v4: no bow (no tilted screen)
    ph = Image.new("L", (360, 680), 0); dp = ImageDraw.Draw(ph); dp.rounded_rectangle((10, 10, 350, 670), 46, outline=255, width=14)
    dp.rounded_rectangle((44, 70, 316, 590), 10, fill=255); dp.ellipse((160, 615, 200, 655), outline=255, width=6)
    ph = ph.rotate(-ang, center=(180, 680), resample=Image.BICUBIC, expand=False)
    c_.paste(ph, (780, 250)); lit = T.cov(c_)
    Y = Z(); Y[316:846, 820:1100] = lit[316:846, 820:1100] * 0.9
    sp = float(np.clip(split, 0, 1))
    if sp <= 0: return night_print(lit, {"yellow": Y}, seed=67)
    xx = np.arange(W)[None, :].repeat(H, 0); ph_ = (xx - 820) % 30
    scr = Z(); scr[316:846, 820:1100] = lit[316:846, 820:1100]
    R_ = scr * (ph_ < 10); G_ = scr * ((ph_ >= 12) & (ph_ < 22))
    lit2 = lit * (1 - sp * (scr > 0)) + (R_ + G_) * sp
    return night_print(lit2, {"yellow": Y * (1 - sp) + (R_ + G_) * 0.9 * sp, "pink": R_ * 0.95 * sp, "aqua": G_ * 0.9 * sp}, seed=67)


def mosaic_plate(lab=0.0, rev=1.0, xo=220, wave=0.0):
    """today: a real map of a living person's cone mosaic (Sabesan et al. 2015, PLOS ONE, CC BY), lettered L, M, S"""
    im = Image.open(S + "sabesan2015_plosone_fig2_conemosaics.jpg").convert("RGB").crop((75, 1040, 530, 1515)).resize((800, 835), Image.LANCZOS)
    g = T._ground().copy(); im = im.crop((3, 3, im.width - 3, im.height - 3))
    a_ = np.asarray(im, np.float32) / 255                                    # false colour is arbitrary: print it in our locked L M S cone inks
    ink = np.array([CONE["L"], CONE["M"], CONE["S"]], np.float32) * 1.18
    im = Image.fromarray(np.clip(a_ @ ink, 0, 255).astype(np.uint8))
    if rev < 1:                                                              # v2: cones light up from the centre outward
        yy, xx = np.mgrid[:im.height, :im.width]; r = np.hypot(xx - im.width / 2, yy - im.height / 2) / (0.5 * np.hypot(*im.size))
        m = np.clip((ease(rev) * 1.25 - r - 0.25 * _TINK[:im.height, :im.width]) / 0.08, 0, 1)
        im = Image.fromarray((np.asarray(im, np.float32) * m[..., None] + np.asarray(g.crop((int(xo), 175, int(xo) + im.width, 175 + im.height)), np.float32) * (1 - m[..., None])).astype(np.uint8))
    g.paste(im, (int(xo), 175)); d = ImageDraw.Draw(g)
    labs = lab if isinstance(lab, (list, tuple)) else [ (lab - k * 0.25) / 0.4 for k in range(3) ]
    if 0 < wave < 2.0:                                                        # v4d: "light comes in waves, longer and shorter"
        fade = 1 - ease((wave - 1.4) / 0.6); g0 = np.asarray(g, np.float32)
        band = np.zeros((H, 1, 1), np.float32); band[470:710] = 0.62
        gw = Image.fromarray((g0 * (1 - band) + 14 * band).astype(np.uint8))   # a dark band so the wave reads over the cones
        dw = ImageDraw.Draw(gw); n_ = int(1700 * ease(min(1.0, wave)))
        ph = 0.0; prev = None; cL, cS = np.array(CONE["L"], float), np.array(CONE["S"], float)
        for x in range(0, n_, 4):
            f = x / 1700; lam = 280 * (1 - f) + 90 * f; ph += 2 * np.pi * 4 / lam
            pt = (110 + x, 590 + 70 * np.sin(ph)); col = tuple(int(v) for v in (cL * (1 - f) + cS * f))
            if prev: dw.line((prev, pt), fill=col, width=12)
            prev = pt
        if wave > 0.3:
            dw.text((140, 470), "LONGER", font=F("mono", 30), fill=T.CREAM, anchor="lm"); dw.text((1780, 470), "SHORTER", font=F("mono", 30), fill=T.CREAM, anchor="rm")
        g = Image.fromarray((g0 * (1 - fade) + np.asarray(gw, np.float32) * fade).astype(np.uint8))
    if max(labs) > 0:
        for k, (ltr, word) in enumerate((("L", "LONG-WAVE"), ("M", "MIDDLE-WAVE"), ("S", "SHORT-WAVE"))):
            y = 300 + k * 230; a = ease(labs[k])
            if a <= 0: continue
            d.ellipse((1150, y - 40, 1230, y + 40), fill=CONE[ltr]); d.text((1190, y), ltr, font=G_(44), fill=PAPER, anchor="mm")
            d.text((1270, y), word, font=F("mono", 36), fill=T.CREAM, anchor="lm")
    return g


def govardovskii(lmax, wl):
    a, b, c_ = 0.8795 + 0.0459 * np.exp(-(lmax - 300) ** 2 / 11940), 0.922, 1.104
    x = lmax / wl
    return 1 / (np.exp(69.7 * (a - x)) + np.exp(28 * (b - x)) + np.exp(-14.9 * (c_ - x)) + 0.674)


def curves_plate(u, tags=0.0, sweep=None, tint=0.0):
    """three broad overlapping bands, drawn as an old technical print; nicknames hung on in quote marks"""
    g = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(g)
    x0, x1, y0, y1 = 260, 1660, 220, 860
    for x in range(x0, x1 + 1, 70): d.line((x, y0, x, y1), fill=(226, 216, 196), width=1)
    for y in range(y0, y1 + 1, 64): d.line((x0, y, x1, y), fill=(226, 216, 196), width=1)
    d.line((x0, y1, x1, y1), fill=INK, width=4); d.line((x0, y0, x0, y1), fill=INK, width=4)
    wl = np.linspace(400, 700, 600)
    pk = {"S": 442, "M": 543, "L": 570}
    if tint > 0:                                                              # v4d: each band's whole reach, tinted: broad, and overlapping
        e_ = ease(tint); base = np.asarray(g, np.float32)
        for ltr in "SML":
            yv = govardovskii(pk[ltr], wl); poly = [(x0, y1)] + [(x0 + (w - 400) / 300 * (x1 - x0), y1 - 8 - v * (y1 - y0 - 40)) for w, v in zip(wl, yv)] + [(x1, y1)]
            m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).polygon(poly, fill=255)
            a_ = np.asarray(m, np.float32)[..., None] / 255 * 0.22 * e_
            base = base * (1 - a_) + np.array(CONE[ltr], np.float32) * a_
        g = Image.fromarray(base.astype(np.uint8)); d = ImageDraw.Draw(g)
    for k, ltr in enumerate("SML"):
        a = ease((u - k * 0.25) / 0.45)
        if a <= 0: continue
        yv = govardovskii(pk[ltr], wl); n = int(len(wl) * a)
        pts = [(x0 + (w - 400) / 300 * (x1 - x0), y1 - 8 - v * (y1 - y0 - 40)) for w, v in zip(wl[:n], yv[:n])]
        if len(pts) > 1: d.line(pts, fill=CONE[ltr], width=8)
        if 0 < a < 1 and pts:                                                   # v2: the pen
            px_, py_ = pts[-1]; d.ellipse((px_ - 12, py_ - 12, px_ + 12, py_ + 12), fill=CONE[ltr]); d.polygon([(px_, py_ - 6), (px_ + 26, py_ - 70), (px_ + 44, py_ - 60)], fill=INK)
        if a > 0.9:
            px = x0 + (pk[ltr] - 400) / 300 * (x1 - x0); d.text((px, y0 - 40), ltr, font=G_(48), fill=CONE[ltr], anchor="mm")
            tg_ = tags.get(ltr, 0) if isinstance(tags, dict) else tags
            if tg_ > 0:
                nick = {"L": '"red"', "M": '"green"', "S": '"blue"'}[ltr]
                if ltr == "M": d.text((px - 40, y0 - 40), nick, font=F("serif_i", 38), fill=INK, anchor="rm")
                else: d.text((px + 40, y0 - 40), nick, font=F("serif_i", 38), fill=INK, anchor="lm")
    if sweep is not None and 0 < sweep < 1:                                       # v4b: one light, all three answer: a dot rides each curve
        wv = 420 + 260 * sweep; sx = x0 + (wv - 400) / 300 * (x1 - x0)
        for yy_ in range(y0, y1, 22): d.line((sx, yy_, sx, yy_ + 12), fill=INK, width=3)
        for ltr in "SML":
            v = float(govardovskii(pk[ltr], np.array([wv]))[0]); py = y1 - 8 - v * (y1 - y0 - 40)
            if v > 0.02: d.ellipse((sx - 15, py - 15, sx + 15, py + 15), fill=CONE[ltr], outline=INK, width=3)
    d.text((x0, y1 + 40), "SHORTER WAVES", font=F("mono", 26), fill=INK, anchor="lm"); d.text((x1, y1 + 40), "LONGER WAVES", font=F("mono", 26), fill=INK, anchor="rm")
    d.text((960, 1010), "HOW STRONGLY EACH CONE ANSWERS · SHAPES DRAWN AFTER MODERN MEASUREMENTS", font=F("mono", 24), fill=INK, anchor="mm")
    return paper_grain(hand_ink(g, seed=13), 9)


def footnote(base, u):
    """v4b: a real footnote. The saffron mark springs onto the end of the title; its note sits under the grid, clear of the counters"""
    im = base.copy(); d = ImageDraw.Draw(im); a = ease(u)
    if a > 0:
        tw = d.textlength("ONE SPOT · ANY LIGHT", font=G_(40)); sc = 1 + 1.2 * (1 - spring(max(0.0, u) * 1.4, 10, 4.5))
        d.text((160 + tw + 34, 78), "*", font=F("serif", int(96 * sc)), fill=(232, 169, 42), anchor="mm")
        b = ease((u - 0.5) / 0.6)
        if b > 0:
            note = "SURROUNDINGS COUNT TOO"; n = int(len(note) * b)
            d.text((172, 1012), "*", font=F("serif", 54), fill=(232, 169, 42), anchor="mm")
            d.text((200, 1010), note[:n], font=F("mono", 28), fill=INK, anchor="lm")
    return im


def heads_row(n_u, hold=0.0):
    """a long tradition: cut-paper heads nod in a row behind Young (collage), then Young alone"""
    G = T._ground()
    yg = DS.piece(T.grade(Image.open(S + "young_thomson1840_lawrence_wellcome.jpg").convert("RGB").crop((420, 420, 1220, 1260))), 620, 0.0, seed=31, torn="none")
    heads = []
    for k in range(5):
        hd = Image.new("RGBA", (150, 190), (0, 0, 0, 0)); dh = ImageDraw.Draw(hd)
        dh.ellipse((25, 0, 125, 110), fill=(205, 192, 168, 255)); dh.rectangle((10, 110, 140, 190), fill=(205, 192, 168, 255))
        heads.append(hd)
    items = []
    for k, hd in enumerate(heads):
        x = 260 + k * 350; bob = 14 * np.sin(n_u * 9 + k) * (1 - hold)
        if hold > 0: continue
        items.append((hd, (x, 820 + bob), (x, 820 + bob), 0.0, 0.01))
    bg = slide(G, items, 1.0, drift=(0, 0)); T._lay(bg, yg, (960, 470))
    return bg


_D20 = {}
def dalton_with_counters(u, t=0.0, d=4.0):
    """the tool you'd need: three counters beside Dalton (Turner, 1834). v4b: layered, a real place behind him:
    Manchester's Royal Institution (engraving by Winkles, Wellcome Collection, CC BY) far back in the dark; slow pull with parallax"""
    if not _D20:
        mri = T.grade(Image.open(S + "manchester_royal_institution_winkles_wellcome.jpg").convert("RGB"))
        mri = mri.resize((2300, int(mri.height * 2300 / mri.width)), Image.LANCZOS)
        _D20["bg"] = Image.fromarray((np.asarray(mri, np.float32) * 0.42).astype(np.uint8)).convert("RGBA")
        _D20["dp"] = DS.piece(T.grade(Image.open(S + "dalton_turner1834.jpg").convert("RGB")), 700, 0.0, seed=33, torn="none")
    sc = K.Scene(T._ground())
    sc.add(_D20["bg"], (960, 560), z=1.5, alpha=0.85)
    sc.add(_D20["dp"], (620, 540), z=0.92, lift=0.25)
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl = ImageDraw.Draw(lay)
    for k, ltr in enumerate("LMS"):
        x = 1180 + k * 190; a = ease((u - k * 0.15) / 0.4)
        if a <= 0: continue
        dl.rectangle((x, 300 + 60 * (1 - a), x + 130, 760), outline=T.CREAM + (255,), width=5)
        dl.text((x + 65, 810), ltr, font=G_(52), fill=T.CREAM + (255,), anchor="mm"); dl.text((x + 65, 520), "?", font=F("serif", 90), fill=(232, 169, 42, 255), anchor="mm")
    sc.add(lay, (960, 540), z=0.95, lift=0.12)
    e = ease(t / max(d, 0.1))
    return sc.render(cam=(960 - 60 * e, 540, 1.12 - 0.1 * e), lamp=(560 + 200 * e, 260, 1000, 0.36), t=t, focus=0.93, dof=5.0, dust=0.0)


def jar_lamp(im, e):
    """v4b: a lamp drifts slowly across the jar, so the light, not a particle, carries the last hold"""
    a = np.asarray(im, np.float32); yy, xx = np.mgrid[:H, :W].astype(np.float32)
    lx = 700 + 520 * e; r = np.hypot(xx - lx, (yy - 380) * 1.2) / 760
    g = 0.78 + 0.34 * np.exp(-r * r * 1.6)
    return Image.fromarray(np.clip(a * g[..., None], 0, 255).astype(np.uint8))


def three_card(u):
    sc = 1 + 0.9 * (1 - spring(max(0.0, u) * 0.9, 9, 5)) if u > 0 else 1.9
    c_ = T.canvas(); ImageDraw.Draw(c_).text((960, 520), "3", font=F("serif", int(640 * sc)), fill=255, anchor="mm")
    lit = T.cov(c_) * min(1.0, max(0.0, u) * 3)
    ring = Z()
    if False:                                                                # v4 (Sam: no flying particles): no ink specks
        rr = 300 + 260 * ease((u - 0.35) / 1.2); rng = np.random.default_rng(9)
        for q in range(70):
            a = rng.uniform(0, 2 * np.pi); r_ = rr * rng.uniform(0.85, 1.15)
            ring = np.maximum(ring, disc(960 + r_ * np.cos(a), 540 + r_ * np.sin(a) * 0.8, rng.uniform(3, 9)) * (1 - ease((u - 0.35) / 2.5)))
    return paper_print(Z(), {"yellow": np.maximum(lit, ring)}, seed=69)        # v2 (variety V3): the 3 is printed on bare paper




# ================================================================ v3 (13 Dec 2026): the peak, shots 6-9, built with the layered-scene kit
# v3b harmony (Sam, 13 Dec: "in harmony with previous chapters?"): every colour here is a drum overprint, not a screen RGB
DR_RED, DR_GREEN, DR_BLUE, DR_YEL, DR_AQUA = (255, 64, 0), (94, 200, 0), (94, 56, 158), (255, 226, 0), (94, 200, 229)
import doc_layers as K
import cv2
_GD = None
def desk_paper():
    """the table: a riso paper sheet (shots 6-7 sit on it)"""
    global _GD
    if _GD is None: _GD = T.riso_print([(Z(), "black")], 66)
    return _GD


def _riso_icon(kind, size=300):
    """the three yellows as riso cut-paper pieces (drum yellow + black key on paper, a paper margin, grain, misregistration)"""
    from PIL import ImageDraw as D_
    n = size; Y_ = Image.new("L", (n, n), 0); B_ = Image.new("L", (n, n), 0); y, b = D_.Draw(Y_), D_.Draw(B_)
    if kind == "banana":                                                      # a crescent: one ellipse minus another shifted up, turned
        o = Image.new("L", (n, n), 0); D_.Draw(o).ellipse((30, 40, n - 30, n - 40), fill=255); D_.Draw(o).ellipse((40, 0, n - 20, n - 110), fill=0)
        o = o.rotate(-28, resample=Image.BICUBIC); Y_.paste(o, (0, 0))
        ed = np.asarray(o, np.float32) / 255; e2 = cv2.dilate((ed > 0.5).astype(np.uint8), np.ones((9, 9), np.uint8)) - (ed > 0.5).astype(np.uint8)
        B_ = Image.fromarray((e2 * 255).astype(np.uint8)); b = D_.Draw(B_)
        ys, xs = np.nonzero(ed > 0.5); k = int(np.argmax(xs)); tx, ty = int(xs[k]), int(ys[k])                   # stem on the right tip
        st = Image.new("L", (n, n), 0); D_.Draw(st).polygon([(tx - 12, ty + 6), (tx + 2, ty + 10), (tx + 16, ty - 22), (tx + 4, ty - 26)], fill=255)
        Y_.paste(255, (0, 0), st); B_.paste(255, (0, 0), st)
    elif kind == "note":
        y.polygon([(40, 40), (n - 40, 40), (n - 40, n - 100), (n - 100, n - 40), (40, n - 40)], fill=255)
        b.polygon([(40, 40), (n - 40, 40), (n - 40, n - 100), (n - 100, n - 40), (40, n - 40)], outline=255, width=7)
        b.polygon([(n - 40, n - 100), (n - 100, n - 100), (n - 100, n - 40)], outline=255, width=6)
    else:
        y.polygon([(n // 2, 34), (n - 26, n - 50), (26, n - 50)], fill=255); b.polygon([(n // 2, 34), (n - 26, n - 50), (26, n - 50)], outline=255, width=9)
        b.rounded_rectangle((n // 2 - 13, 110, n // 2 + 13, 190), 8, fill=255); b.ellipse((n // 2 - 15, 205, n // 2 + 15, 235), fill=255)
    Ya, Ba = np.asarray(Y_, np.float32) / 255, np.asarray(B_, np.float32) / 255
    r_ = np.random.default_rng(len(kind)); gr = gaussian_filter(r_.normal(0, 1, (n, n)), 1.0)
    Ya = np.clip(Ya * (1 + 0.12 * gr), 0, 1); Ba = np.roll(np.clip(Ba * (1 + 0.15 * gr), 0, 1), (2, -1), (0, 1))     # misregistered key
    pap = np.array(T.PAPER_RGB, np.float32) * (0.93 + 0.09 * T.PAPER_TEX[:n, :n, None])
    col = pap * (1 - Ya[..., None] * (1 - np.array(DR_YEL, np.float32) / 255)) * (1 - Ba[..., None] * (1 - np.array(T.RISO["black"], np.float32) / 255))
    al = gaussian_filter((cv2.dilate(((Ya + Ba) > 0.1).astype(np.uint8), np.ones((19, 19), np.uint8))).astype(np.float32), 0.8)   # cut out with a paper margin
    return Image.fromarray(np.dstack([col.clip(0, 255), al.clip(0, 1) * 255]).astype(np.uint8), "RGBA")


def _label_plane(text, size=30, col=INK, w=520, h=60):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(im).text((w / 2, h / 2), text, font=F("mono", size), fill=col, anchor="mm"); return im


_ICONS = None
def icons_scene(drop=(1, 1, 1), ring=0.0, cam=(960, 540, 1.0), t=0.0, focus=1.0, ghost=1.0):
    """shots 6-7: the three yellows as cut-paper pieces dropped on the lit table; they fall from above the camera (z < 1, blurred, big)
    and land with a shadow that tightens as they settle"""
    global _ICONS
    if _ICONS is None: _ICONS = [(_riso_icon(k), _label_plane(nm)) for k, nm in (("banana", "A BANANA"), ("note", "A STICKY NOTE"), ("sign", "A WARNING SIGN"))]
    sc = K.Scene(desk_paper())
    for k, (ic, lb) in enumerate(_ICONS):
        u = drop[k]; x = 460 + 500 * k
        gh = ease(ghost); 
        if u <= 0:
            if gh > 0: sc.add(ic, (x, 380), z=0.98, lift=0.0, alpha=(0.16 + 0.29 * float(np.clip(ghost - 1.0, 0, 1))) * gh)       # v4e: a faint print waits; v5: brightens on "yellow"
            continue
        e = min(1.0, u * 1.5); sc_ = 1.0 + 0.12 * (1 - spring(e * 1.2, 9, 4.5))       # v4e: inks in where it lies, a small spring, no fly-in
        sc.add(ic, (x, 380), z=0.98, lift=0.12 * ease(e), scale=sc_, alpha=0.16 + 0.84 * ease(min(1.0, e * 2)))
        la = min(1.0, (u - 0.6) / 0.3) * float(np.clip(1 - (cam[2] - 1.08) / 0.25, 0, 1))   # v5: labels fade as the camera dives in
        if u > 0.6 and la > 0: sc.add(lb, (x, 610), z=1.0, lift=0.0, alpha=la)
    if ring > 0:
        rg = Image.new("RGBA", (440, 440), (0, 0, 0, 0)); ImageDraw.Draw(rg).ellipse((10, 10, 430, 430), outline=T.COBALT + (255,), width=int(3 + 9 * ring))
        sc.add(rg, (1460, 380), z=0.995, lift=0.02)
    return sc.render(cam=cam, lamp=(700, 160, 1000, 0.42), t=t, focus=focus, dust=0.0)


def dot_plates(src_rgb, cell=44):
    """three separations of a picture as dot screens (red, green, blue light), each its own transparent plane"""
    a = np.asarray(src_rgb.resize((W, H)), np.float32) / 255; out = []
    for ch, (col, ang) in enumerate(((DR_RED, 15), (DR_GREEN, 75), (DR_BLUE, 45))):
        th = np.radians(ang); u = XX_ * np.cos(th) + YY_ * np.sin(th); v = -XX_ * np.sin(th) + YY_ * np.cos(th)
        gu = (u % cell) - cell / 2; gv = (v % cell) - cell / 2
        val = cv2.blur(a[..., ch], (cell, cell)); r = cell * 0.5 * np.sqrt(np.clip(val, 0, 1))
        m = np.clip(r - np.hypot(gu, gv), 0, 1)
        im = np.zeros((H, W, 4), np.float32); im[..., :3] = np.array(col, np.float32) / 255; im[..., 3] = m
        out.append(Image.fromarray((im * 255).astype(np.uint8), "RGBA"))
    return out


def screen_dive(u_split, u_land, sp_plate, t):
    """shot 7: the warning sign's yellow breaks into three plates of dots that fly apart past the camera (parallax);
    the real sub-pixel photo is waiting behind them"""
    sc = K.Scene(Image.new("RGB", (W, H), (14, 12, 12)), haze=(10, 9, 9))
    if u_land > 0: sc.add(sp_plate.convert("RGBA"), (960, 540), z=1.0 + 0.6 * (1 - ease(u_land)), alpha=1.0)
    for k, pl in enumerate(_PLATES[0]):
        z = 1.0 - (0.18 + 0.12 * k) * ease(u_split) - 0.55 * ease(u_land)              # each plate comes toward the camera at its own speed
        dx = (k - 1) * 140 * ease(u_split)
        al = 1.0 - ease(u_land * 1.2)
        if al > 0.01 and z > 0.12: sc.add(pl, (960 + dx, 540 + (k - 1) * 40 * ease(u_split)), z=z, alpha=al)
    drift = max(0.0, u_land - 1.0) / 8.0                                       # after landing: a slow push and pan across the dots
    return sc.render(cam=(960 - 220 * ease(drift), 540 + 40 * ease(drift), 1.0 + 0.15 * ease(u_split) + 0.25 * ease(drift)), lamp=(960, 540, 1400, 0.2), t=t, focus=1.0, dof=9.0, dust=0.0)
_PLATES = [None]


def light_mix(ur, ug, m, t, labels=True):
    """shot 8: two real lamps, a red one and a green one, shine through hazy air onto the paper; where the spots overlap it is yellow"""
    base = np.asarray(desk_paper(), np.float32) * 0.16 * (1 - 0.5 * (np.hypot(XX_ - 960, YY_ - 560) / 1100))[..., None]   # the table, in a dark room
    xr, xg = 960 - 330 + 170 * m, 960 + 330 - 170 * m
    light = K.light_cone((300, -120), (xr, 520), 300, DR_RED, 1.0 * ur) + K.light_cone((1620, -120), (xg, 520), 300, DR_GREEN, 1.0 * ug)
    paper = np.asarray(desk_paper(), np.float32) / 255
    a = base + light * (0.35 + 0.65 * paper)                                   # light lands on paper (its fibre shows in the spots)
    rng = np.random.default_rng(3); d = np.zeros((H, W), np.float32)
    for q in range(0):                                                          # v4 (Sam: no flying particles): no dust in the beams
        x = (rng.uniform(0, W) + 9 * t * rng.uniform(-1, 1)) % W; y = (rng.uniform(0, H) - 14 * t * rng.uniform(0.2, 1)) % H
        cv2.circle(d, (int(x), int(y)), int(rng.uniform(1, 3)), 1.0, -1)
    d = cv2.GaussianBlur(d, (0, 0), 1.6)[..., None]
    a = a + d * np.clip(light, 0, 255) * 0.9
    im = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)); dd = ImageDraw.Draw(im)
    if labels and m < 0.8 and ur > 0.5: dd.text((xr - 120, 880), "RED LIGHT", font=F("mono", 32), fill=T.CREAM, anchor="mm")
    if labels and m < 0.8 and ug > 0.5: dd.text((xg + 120, 880), "GREEN LIGHT", font=F("mono", 32), fill=T.CREAM, anchor="mm")
    if m > 0.8: dd.text((960, 880), "YELLOW", font=F("mono", 32), fill=T.CREAM, anchor="mm")
    return im


def _card(col=DR_YEL, w=340, h=280):
    c = np.ones((h, w, 4), np.float32); c[..., :3] = np.array(col, np.float32) / 255
    tex = T.PAPER_TEX[:h, :w]; c[..., :3] *= (0.94 + 0.08 * tex[..., None])
    return Image.fromarray((np.clip(c, 0, 1) * 255).astype(np.uint8), "RGBA")


_CARD = [None]
def cards_scene(u_slide, shuffle, t, labels=True, drop=(1, 1), band=1.0, beams=(0.0, 0.0), zoom=1.0):
    """shot 9: a band of rainbow light thrown across the dark table; two yellow cards on it, one matched to the band's yellow and
    one mixed from red and green light. They slide together and are shuffled like a shell game: each lifts as it crosses (bigger,
    softer shadow), so the swap reads in depth"""
    if _CARD[0] is None: _CARD[0] = _card()
    g = np.asarray(desk_paper(), np.float32) * 0.30 * (1 - 0.55 * np.clip(np.hypot(XX_ - 960, YY_ - 600) / 1100, 0, 1))[..., None]   # the table, dim
    import colorsys
    band_ = np.zeros((H, W, 3), np.float32)
    xs = np.arange(W); x0, x1 = 420, 1500
    stops = [DR_BLUE, DR_AQUA, DR_GREEN, DR_YEL, (255, 150, 0), DR_RED]          # the band in drum overprints, violet to red
    for x in range(x0, x1):
        q = (x - x0) / (x1 - x0) * (len(stops) - 1); i_ = min(int(q), len(stops) - 2); f_ = q - i_
        band_[:, x] = [stops[i_][c] * (1 - f_) + stops[i_ + 1][c] * f_ for c in range(3)]
    yy = np.exp(-((YY_ - 200) / 70) ** 4)[..., None]; xx = np.clip(np.minimum(XX_ - x0, x1 - XX_) / 60, 0, 1)[..., None]
    paper = np.asarray(desk_paper(), np.float32) / 255
    sweep = np.clip((x0 + (x1 - x0 + 200) * ease(band) - XX_) / 200, 0, 1)[..., None]     # the light sweeps on, violet to red
    g = g + band_ * yy * xx * sweep * (0.4 + 0.6 * paper) * 0.95
    sc = K.Scene(Image.fromarray(np.clip(g, 0, 255).astype(np.uint8)))
    off = 260 * (1 - ease(u_slide)); xl, xr = 960 - 180 - off, 960 + 180 + off; ll = lr = 0.08
    if shuffle > 0:
        k_ = int(min(shuffle, 2.999)); f_ = ease(shuffle - k_) if shuffle < 3 else 1.0
        a_, b_ = (xl, xr) if k_ % 2 == 0 else (xr, xl)
        xl, xr = a_ + (b_ - a_) * f_, b_ + (a_ - b_) * f_; ll = 0.08 + 0.7 * np.sin(np.pi * f_); lr = 0.08 + 0.25 * np.sin(np.pi * f_)
    for (xc, lc, dp, nm) in ((xl, ll, drop[0], "RAINBOW"), (xr, lr, drop[1], "MIX")):
        if dp <= 0: continue
        e = ease(min(1.0, dp * 1.4)); zc = 1.0 - 0.06 * (lc - 0.08); lft = lc                              # v4e: appears where it lies
        sc.add(_CARD[0], (xc, 600), z=zc, lift=lft, scale=1.0 + 0.1 * (1 - spring(e * 1.2, 9, 4.5)), alpha=ease(min(1.0, e * 2)))
        if labels and shuffle <= 0 and u_slide < 0.95 and dp > 0.7: sc.add(_label_plane(nm, 30, T.CREAM), (xc, 790), z=1.0)
    if shuffle >= 3 or (u_slide >= 0.95 and shuffle <= 0):
        sc.add(_label_plane("WHICH IS WHICH?", 30, T.CREAM), (960, 820), z=1.0)
    sc.add(_label_plane("A RAINBOW'S BAND", 24, T.CREAM), (960, 300), z=1.0)
    if max(beams) > 0 and shuffle <= 0:                                        # v4e: "red and green light" thrown onto the MIX card
        lay = np.zeros((H, W, 4), np.float32)
        for (sx_, col, b_) in ((300, DR_RED, beams[0]), (1620, DR_GREEN, beams[1])):
            if b_ <= 0: continue
            tx, ty = xr, 700; d_ = np.hypot(XX_ - sx_, YY_ - 1080); ang = np.arctan2(YY_ - 1080, XX_ - sx_); a0 = np.arctan2(ty - 1080, tx - sx_)
            L_ = np.hypot(tx - sx_, ty - 1080); cone = np.exp(-((ang - a0) / 0.06) ** 2) * np.clip(d_ / L_, 0, 1) ** 0.5 * np.clip((L_ - d_) / 40, 0, 1)   # stops at the card's lower edge
            a_ = cone * 0.55 * ease(b_); lay[..., :3] += np.array(col, np.float32)[None, None] / 255 * a_[..., None]; lay[..., 3] = np.maximum(lay[..., 3], a_)
        lay[..., :3] = np.clip(lay[..., :3] / np.maximum(lay[..., 3:4], 1e-3), 0, 1)
        gl = np.exp(-(((XX_ - xr) / 150) ** 2 + ((YY_ - 600) / 150) ** 2)) * 0.28 * ease(min(beams[0], beams[1]))
        lay[..., :3] = lay[..., :3] * (1 - gl[..., None]) + np.array(DR_YEL, np.float32) / 255 * gl[..., None]; lay[..., 3] = np.maximum(lay[..., 3], gl)
        sc.add(Image.fromarray((lay * 255).astype(np.uint8), "RGBA"), (960, 540), z=1.0)
    return sc.render(cam=(960, 540, zoom + 0.03 * np.sin(t * 0.4)), lamp=(960, 560, 1100, 0.3), t=t, dust=0.0)




# ================================================================ v3: every shot on the lit table (Sam: "every shot is a hero")
_TBL = [None]
def table_ground():
    if _TBL[0] is None:
        g = np.asarray(T._ground(), np.float32) * 0.62; _TBL[0] = Image.fromarray(g.astype(np.uint8))
    return _TBL[0]


def card_of(im, scale=0.86, edge=10):
    """a full-frame print as a paper card: scaled, a thin paper margin, RGBA"""
    w, h = int(W * scale), int(H * scale); c = Image.new("RGBA", (w + 2 * edge, h + 2 * edge), PAPER + (255,))
    c.paste(im.convert("RGB").resize((w, h), Image.LANCZOS), (edge, edge)); return c


def lit(render, drift=(30, 8), push=0.04, lamp=(640, 230, 1100, 0.22)):
    """v3b: a full-frame night print keeps its own ground (as in ch4); it only gets the lamp, the dust and a slow drift"""
    def f(t, d):
        sc = K.Scene(render(t, d)); e = ease(t / max(d, 0.1))
        return sc.render(cam=(960 + drift[0] * (e - 0.5), 540 + drift[1] * (e - 0.5), 1.0 + push * e + 0.02), lamp=lamp, t=t, dust=0.0)
    return f


def on_table(render, scale=0.86, rot=-0.8, lift=0.07, drift=(40, 10), push=0.05, lamp=(640, 230, 1000, 0.30), crop=None, seed=0):
    """wrap a flat shot render(t, d) so its print lies on the lamp-lit table: shadow, depth of field on the table edge, slow drift
    crop: (x0, y0, x1, y1) of the plate to keep as the card (documents: just the page strip)"""
    return lambda t, d: zoom_to(render(t, d), t, d, 1.0, 1.0 + push, 960, 540)   # v4 (Sam: tilted cards look poor): flat, full frame
    rng = np.random.default_rng(seed); r0 = rot + rng.uniform(-0.4, 0.4)
    def f(t, d):
        im = render(t, d)
        if crop: cd = im.crop(crop).convert("RGBA"); cd = Image.fromarray(np.dstack([np.asarray(cd)[..., :3], np.full(cd.size[::-1], 255, np.uint8)]), "RGBA")
        else: cd = card_of(im, scale)
        sc = K.Scene(table_ground()); e = ease(t / max(d, 0.1))
        sc.add(cd, (960, 540), z=0.97, lift=lift, rot=r0)
        return sc.render(cam=(960 + drift[0] * (e - 0.5), 540 + drift[1] * (e - 0.5), 1.0 / 0.97 * (1.0 + push * e)), lamp=lamp, t=t, focus=0.97, dof=1.2, dust=0.0)
    return f


# ================================================================ shot times (beat sheet v1)
B = [0.0, O4, c("f5-03"), c("f5-05"), c("f5-06"), c("f5-09"), c("f5-10"), c("f5-13"), c("f5-16"), c("f5-17"), c("f5-19"), c("f5-20"),
     c("f5-21"), c("f5-23"), c("f5-26"), c("f5-27"), c("f5-29"), c("f5-30"), c("f5-32"), c("f5-35"), c("f5-37"), c("f5-41"), END]
CUT[:] = B


def build5():
    T.BAKE = False
    def tr(t, kind, dur=0.5, **o): TRANS[round(t * FPS)] = (kind, dur, o)
    # v4 (Sam, 13 Dec: "only one type of transition going left to right... doesn't look good"; his 8 Dec rule: hard cuts by default,
    # print moves only at big turns, metamorphosis for motifs). Hard cuts everywhere else; nothing sweeps sideways.
    tr(CUT[3], "iris", 0.6, at=(960, 560), r0=150)           # the tiny spot opens into the boxes (the same circle)
    tr(CUT[12], "halftone", 0.7, cell=22)                    # screen dots become cone dots (the same dots)
    tr(CUT[21], "black", 0.28)                                # a black breath before the ending (the big turn)
    tr(c("f5-42"), "ink", 1.0, at=(960, 700))                # the eye window becomes the jar (the motif)
    # ---- 0 chapter card: music from frame 1 (ch4 lesson); the place-and-year line as chapters 1 and 4
    run(0, "chapter_card", lambda t, d: T.CHAPTER_PRINT(5, "Three numbers", "LONDON · 1802", {k: ease((t - a) / 0.3) for k, a in {"aqua": 0.15, "pink": 0.9, "black": 2.0}.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter five Three numbers", "t_in": 1.0, "t_out": round(CUT[1] - CUT[0], 2), "box": [250, 330, 1760, 720], "anim": "print"})
    # ---- 1 Young (hand-coloured engraving, after Lawrence), Dalton's small portrait slides in on "Dalton's lifetime"; one label
    yp = T.grade(Image.open(S + "young_thomson1840_lawrence_wellcome.jpg").convert("RGB").crop((250, 330, 1350, 1700)))
    yp = DS.wash(yp, [(DS.mask_ellipse(yp.size, (330, 160, 760, 640)), (226, 176, 150))], strength=0.35) if hasattr(DS, "wash") else yp
    YP = Image.merge("RGBA", (*yp.resize((int(yp.width * 900 / yp.height), 900)).split(), Image.new("L", (int(yp.width * 900 / yp.height), 900), 255)))
    dl = DS.piece(T.grade(Image.open(S + "dalton_turner1834.jpg").convert("RGB")), 360, 0.0, seed=12, torn="none")
    td = wt("daltons", CUT[1]) - CUT[1]; G1 = T._ground()
    f1 = lambda t, d: cam(slide(G1, [(YP, (1010, 540), (1010, 540), 0.0, 0.01), (dl, (2300, 690), (1640, 690), td, 0.8)], t, drift=(4.0, -1.0)), 1.08 - 0.08 * ease(t / d), 960, 540)
    # v3 (layered, a real place): Young's portrait lies lit on the table; on "A London doctor" the camera pulls back and London's
    # Royal Institution (Rowlandson & Pugin, 1809, Met CC0) opens up behind it in depth; Dalton's small portrait is dealt in on "Dalton's"
    RI = T.grade(Image.open(S + "royalinstitution_rowlandson_pugin1809_met744854.jpg").convert("RGB").crop((60, 100, 3150, 2350)))
    RI = RI.resize((2300, int(RI.height * 2300 / RI.width)), Image.LANCZOS)
    YPc = DS.piece(yp, 560, 0.0, seed=21, torn="none"); DLc = DS.piece(T.grade(Image.open(S + "dalton_turner1834.jpg").convert("RGB")), 300, 0.0, seed=12, torn="none")
    s1b = c("f5-02"); tdl = wt("daltons", s1b) - s1b
    def f1s(t, pull, tdal, slow=0.0):
        sc = K.Scene(T._ground())
        e = ease(pull)
        if e > 0: sc.add(Image.fromarray((np.asarray(RI, np.float32) * (0.35 + 0.55 * e)).astype(np.uint8)).convert("RGBA"), (960, 560), z=1.55 - 0.15 * e, alpha=e)
        sc.add(YPc, (960 + 330 * e, 540 + 40 * e), z=0.92, lift=0.25, alpha=1.0)
        if tdal is not None and tdal > 0: de = ease(tdal / 0.7); sc.add(DLc, (1900 - 260 * de, 760 - 40 * de), z=0.86, lift=0.35)
        zoom = 1.25 - 0.27 * e + 0.08 * ease(slow)                              # v5: no frozen hold after the pull
        return sc.render(cam=(960 + 120 * e, 540, zoom), lamp=(700, 250, 950, 0.38), t=t, focus=0.92, dof=5.0, dust=0.0)
    f1a = lambda t, d: f1s(t, 0.0, None)
    f1b = lambda t, d: f1s(t + (s1b - CUT[1]), 0.25 + t / 1.4, t - tdl, slow=(t - 1.2) / max(1.0, d - 1.2))
    segs(1, [s1b], [dict(kind="portrait", render=f1a, texts=[(lower3("Thomas Young", "A LONDON DOCTOR"), 0.4, s1b - CUT[1] - 0.2, "lower_third", "Thomas Young A London doctor", [110, 832, 900, 960])], move=PULL(1.25), scale="close"),
                    dict(kind="portrait", render=f1b, move=PULL(1.25), src="THE ROYAL INSTITUTION · LONDON · 1809", scale="wide")])
    # ---- 2 countless colours: Werner's 1821 named swatches (four plates), pulled out until they fit inside one tiny spot
    plates = [S + f"werner1821_{k}_getty_ia.jpg" for k in ("yellows", "blues", "greens", "reds")]
    WBOX = [(204, 783, 1737, 2758), (920, 715, 2486, 3270), (920, 817, 2452, 3030), (238, 817, 1737, 3338)]   # each plate's own table
    WM = T._ground().copy()
    for k, (p, bx) in enumerate(zip(plates, WBOX)):
        im = T.grade(Image.open(p).convert("RGB").crop(bx)); im = im.resize((int(im.width * 900 / im.height), 900), Image.LANCZOS)
        if im.width > 420: im = im.resize((420, int(im.height * 420 / im.width)), Image.LANCZOS)
        if im.height > 860: im = im.resize((int(im.width * 860 / im.height), 860), Image.LANCZOS)
        WM.paste(im, (int(285 + k * 450 - im.width / 2), 540 - im.height // 2))
    spot_t = wt("spot", CUT[2]) - CUT[2]
    def f2(t, d):
        if t < spot_t: return zoom_to(WM, t, spot_t, 1.08, 1.0, 960, 540)
        u = ease((t - spot_t) / 1.6); s_ = 1.0 - 0.88 * u
        small = WM.resize((max(2, int(W * s_)), max(2, int(H * s_))), Image.LANCZOS)
        g = night_print(np.maximum(disc(960, 560, 150) * u, Z()), seed=71, cap="ALL OF THEM, THROUGH ONE TINY SPOT")
        g.paste(small, (960 - small.width // 2, 560 - small.height // 2)); return g
    run(2, "document", f2, src="WERNER'S NOMENCLATURE OF COLOURS · 1821", scale="wide")
    # ---- 3 the obvious answer: a box per colour, stacking until it overflows
    words = ["YELLOW", "ORANGE", "TEAL", "SCARLET", "LILAC", "OCHRE", "SAGE", "CRIMSON", "AMBER", "CYAN", "UMBER", "ROSE", "MAUVE", "OLIVE", "IVORY", "PLUM", "RUST", "LIME"]
    tw3 = [wt(w, CUT[3]) - CUT[3] for w in ("yellow", "orange", "deal")]   # whisper hears "teal" as "deal"
    f3 = memo_t(lambda t, d: boxes_plate(1 + 3 * min(1, t / max(0.1, tw3[2])) + 100 * max(0.0, t - tw3[2]) / max(0.5, d - tw3[2]), words))
    run(3, "reconstruction", on_table(lambda t, d: zoom_to(f3(t, d), t, d, 1.14, 1.0, 960, 700), seed=3), move=PULL(1.14), src=None, scale="wide")   # v2: pull back as the wall overflows
    # ---- 4 Young's own page (1802): "the three principal colours, red, yellow, and blue" underlined | the particles, relabelled
    P4, (pxy,) = compose([(S + "young1802_p21.jpg", (150, 280, 1680, 560), 1700, (960, 540))])
    PL = pencil(*pxy(345, 398), *pxy(1226, 398), seed=5)
    s4b = c("f5-07"); tu = wt("three", CUT[4] + 6) - CUT[4]
    UL4 = sync_under(S + "young1802_p21.jpg", (150, 280, 1680, 560), pxy, [("the number limited,", (wt("small", CUT[4]), wt("number", CUT[4], end=True))),
                                                                          ("three principal colours,", (wt("three", CUT[4]), wt("three", CUT[4], end=True) + 0.35))], seed=5)
    te4 = wt("point", CUT[4]) - CUT[4]; tb4 = wt("back", CUT[4] + te4) - CUT[4]; tdt4 = wt("detectors", CUT[4]) - CUT[4]; tj4 = wt("three", CUT[4] + tdt4) - CUT[4]
    def margin4(im, t):                                                          # v4d: the idea, pencilled under the page as it is said
        im = im.copy(); dd = ImageDraw.Draw(im); C_ = T.CREAM; ex, ey, R = 700, 870, 120
        a = ease((t - te4 + 0.2) / 1.4)
        if a > 0:
            dd.arc((ex - R, ey - R, ex + R, ey + R), 200, 200 + 320 * a, fill=C_, width=5)               # the eyeball
            if a > 0.6: k = ease((a - 0.6) / 0.4); dd.arc((ex - R - 40, ey - 60, ex - R + 30, ey + 60), 120, 120 + 120 * k, fill=C_, width=5)   # the front
        b = ease((t - tb4 + 0.1) / 0.5)
        if b > 0:
            dd.ellipse((ex + R - 22 - 14 * b, ey - 14 * b, ex + R - 22 + 14 * b, ey + 14 * b), fill=(232, 169, 42))   # the spot at the back
            dd.line((ex + R + 10, ey, ex + R + 10 + 150 * b, ey), fill=C_, width=3)
            if b > 0.9: dd.text((ex + R + 175, ey), "ONE SPOT", font=F("mono", 26), fill=C_, anchor="lm")
        for k in range(3):                                                        # "tiny detectors, just three": three dots, one by one
            c_ = ease((t - tdt4 - 0.1 - k * (tj4 - tdt4) / 3) / 0.35)
            if c_ > 0:
                x_ = 1210 + k * 90; dd.ellipse((x_ - 22 * c_, ey - 22 * c_, x_ + 22 * c_, ey + 22 * c_), outline=C_, width=5)
                dd.text((x_, ey + 58), str(k + 1), font=F("mono", 28), fill=C_, anchor="mm")
        return im
    f4a = lambda t, d: tdark(lamp(zoom_to(margin4(UL4(P4, CUT[4] + t), t), t, d, 1.0, 1.08, 960, 540), t, d, 300, 1500, 500))
    tg = wt("green", s4b) - s4b; tch = wt("changed", s4b) - s4b
    tf4 = [wt(w_, s4b) - s4b for w_ in ("red", "yellow", "blue")]
    tsc4 = wt("scientists", s4b) - s4b; tsg4 = wt("three", wt("suggest", s4b)) - s4b; tfm4 = wt("one", s4b + tsc4 + 2) - s4b - 0.2              # v4: each particle inks in on its own word
    f4b = memo_t(lambda t, d: particles((("RED", "YELLOW", "BLUE"), ("RED", "GREEN", "VIOLET")), strike=(t - tch) / 0.7, relabel=1.0 if t > tg + 0.2 else 0.0,
                                        fills=[(t - x_ + 0.1) / 0.35 for x_ in tf4], tick=(t - tsc4) / 0.6, rep_=(t - tfm4) / 1.6, pulse=(t - tsg4 + 0.1) / 0.7))
    segs(4, [s4b], [dict(kind="document", render=f4a, move=PUSH(1.08), src="YOUNG · ON THE THEORY OF LIGHT AND COLOURS · 1802", scale="medium"),
                     dict(kind="reconstruction", render=lit(f4b, push=0.10), move=PUSH(1.10), src=None, scale="wide")])
    # ---- 5 sounds like a cheat: the balance tips toward three
    tc5 = wt("cheat", CUT[5]) - CUT[5]
    run(5, "reconstruction", on_table(memo_t(lambda t, d: balance((t - 1.0) / max(1.0, tc5 - 1.0))), seed=5), move=PUSH(1.05), src=None, scale="wide", extra={"real_share": 0.3})   # v4f: the left pan holds Werner's real 1821 plates
    # ---- 6 check it: the viewer's own yellow (a 3 s look, no words over it in the mix); the warning sign ringed on "keep"
    tk6 = wt("keep", CUT[6]) - CUT[6]
    td6 = [wt(w, CUT[6]) - CUT[6] for w in ("banana", "sticky", "warning")]; tg6 = wt("find", CUT[6]) - CUT[6]; ty6 = wt("yellow", CUT[6] + tg6) - CUT[6]   # v4e: each yellow on its own word   # v3: the first yellow lands on "yellow"
    run(6, "object", lambda t, d: icons_scene(drop=[(t - x + 0.15) / 0.6 for x in td6], ring=ease((t - tk6) / 0.5), ghost=(t + 0.2) / 0.5 if t < tg6 else 1.0 + ease((t - ty6 + 0.1) / 0.4), cam=(960 + 30 * ease(t / d), 520, 1.0 + 0.05 * ease(t / d)), t=t),
        move=PUSH(1.05), src=None, scale="wide", extra={"undated_ok": "everyday objects of today (banana, sticky note, warning sign); no period date to show"})   # v3: layered, lit table
    # ---- 7 THE PEAK, one camera move: into the warning sign, the dots break up (halftone), then the real sub-pixels; 'Y?' empty
    t7h = 1.2; t7p = wt("phone", CUT[7]) - CUT[7]; t7n = wt("not", CUT[7] + 5) - CUT[7]
    SP0 = subpixel_plate(0.0); SP1 = subpixel_plate(1.0)
    _PLATES[0] = dot_plates(icons_scene(ring=1.0, cam=(1460, 380, 4.8)))
    def f7(t, d):                                                          # v3: dive into the sign on the lit table, the dots split into plates, the photo behind
        if t < t7h: e = ease(t / t7h); return icons_scene(ring=1.0, cam=(990 + 470 * e, 525 - 145 * e, 1.05 + 3.75 * e ** 1.6), t=6.0 + t)
        return screen_dive((t - t7h) / max(0.5, t7p - t7h), (t - t7p) / 1.2, SP1 if t > t7n else SP0, t)
    s7b = fr(CUT[7] + t7p)                                                 # v3: the photo's tab arrives with the photo, not over the icons
    segs(7, [s7b], [dict(kind="footage", render=f7, move=PUSH(4.8), src=None, scale="close"),
                    dict(kind="footage", render=lambda t, d: f7(t + (s7b - CUT[7]), d), move=PUSH(1.25), src="A SCREEN UNDER A MAGNIFIER · TODAY · UNSPLASH", scale="close")])
    # ---- 8 red light plus green light: two separation plates overprint into yellow
    star = Image.new("RGBA", (400, 400), (0, 0, 0, 0)); ImageDraw.Draw(star).rectangle((20, 20, 380, 380), fill=(255, 255, 0, 255))
    tr8, tg8 = wt("red", CUT[8]) - CUT[8], wt("green", CUT[8]) - CUT[8]
    def f8(t, d):
        a = np.asarray(T._ground(), np.float32).copy(); ur, ug = ease((t - tr8 + 0.3) / 0.4), ease((t - tg8 + 0.3) / 0.4); m = ease((t - tg8 - 0.2) / 1.2)
        xr, xg = 960 - 330 + 170 * m, 960 + 330 - 170 * m
        R_ = disc(xr, 500, 300) * ur; G_ = disc(xg, 500, 300) * ug                       # additive light: red + green = yellow where they meet
        a = a * (1 - np.clip(R_ + G_, 0, 1)[..., None] * 0.9) + (R_[..., None] * np.array((236, 40, 30)) + G_[..., None] * np.array((40, 210, 60))).clip(0, 255) * 1.0
        ov = np.minimum(R_, G_); a = a * (1 - ov[..., None]) + ov[..., None] * np.array((250, 222, 40))
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); dd = ImageDraw.Draw(im)
        if ur > 0.5: dd.text((xr - 120, 860), "RED LIGHT", font=F("mono", 32), fill=T.CREAM, anchor="mm")
        if ug > 0.5: dd.text((xg + 120, 860), "GREEN LIGHT", font=F("mono", 32), fill=T.CREAM, anchor="mm")
        if m > 0.8: dd.text((960, 860), "YELLOW", font=F("mono", 32), fill=T.CREAM, anchor="mm")
        return im
    m8 = lambda t: 1.0 - ease((t - tr8 + 0.15) / 0.5) + ease((t - tg8 - 0.35) / 1.0)                 # v5: "That yellow" is on screen from frame 1
    run(8, "diagram", lambda t, d: light_mix(1.0, 1.0, m8(t), t, labels=(t > tr8 - 0.15)), move=LOCKM, src=None, scale="wide")   # v3: real light
    # ---- 9 identical: a rainbow's yellow beside the mix; they slide together, the labels swap
    ts9 = wt("side", CUT[9]) - CUT[9]; tw9 = wt("which", CUT[9] + ts9) - CUT[9]
    tm9 = wt("mix", CUT[9]) - CUT[9]; tr9 = wt("red", CUT[9] + tm9) - CUT[9]; tgr9 = wt("green", CUT[9] + tr9) - CUT[9]; ty9 = wt("yellow", CUT[9] + tm9) - CUT[9]
    run(9, "diagram", lambda t, d: cards_scene(ease((t - ts9 + 0.6) / 0.6), max(0.0, (t - ts9) / 0.75) if t < tw9 + 0.1 else 3.0, t,
                                               drop=((t - ty9 + 0.2) / 0.7, (t - tm9 + 0.2) / 0.7), band=(t + 0.4) / 0.6,
                                               beams=((t - tr9 + 0.1) / 0.4, (t - tgr9 + 0.1) / 0.4), zoom=1.0 + 0.10 * ease(t / max(d, 0.1))), move=LOCKM, src=None, scale="wide")   # v3: cards dealt onto a band of light
    # ---- 10 Maxwell: the top spins in the corner (ch4 callback), a cyanotype prism splits the mix
    tp10 = wt("prism", CUT[10]) - CUT[10]
    dsc_cache = {}
    def f10(t, d):
        im = prism_split((t - tp10) / 0.9, beam=t / 1.4, cap=t > tp10 - 0.35)
        k = int(t * 15)
        if k not in dsc_cache: dsc_cache.clear(); dsc_cache[k] = disc_img(360 * 2.2 * t, 0.6, R=120)
        ds_ = dsc_cache[k]; mk = Image.new("L", ds_.size, 0); ImageDraw.Draw(mk).ellipse((20, 20, ds_.width - 20, ds_.height - 20), fill=255)
        im.paste(ds_, (110, 740), mk); return im
    run(10, "diagram", lit(f10), move=PUSH(1.05), src=None, scale="wide")
    # ---- 11 nicely done, phone
    tn11 = wt("nicely", CUT[11]) - CUT[11]
    tt11 = wt("trick", CUT[11]) - CUT[11]
    sp11 = lambda t: round(min(ease((t - tt11 + 0.2) / 0.5), 1 - ease((t - tn11 + 0.1) / 0.5)), 2)
    run(11, "reconstruction", lit(memo_t(lambda t, d: phone_bow(0.0, split=sp11(t)), key=lambda t: sp11(t)), push=0.14, drift=(0, 0)), move=PUSH(1.14), src=None, scale="wide")
    # ---- 12 today: a real cone mosaic (Sabesan 2015), lettered L, M, S on "L, M and S"
    tl12 = [wt(w, CUT[12] + 11.5) - CUT[12] for w in ("long",)] ; tl12.append(wt("middle", CUT[12] + tl12[0]) - CUT[12]); tl12.append(wt("short", CUT[12] + tl12[1]) - CUT[12])
    tc12 = wt("kinds", CUT[12]) - CUT[12]; tk12 = wt("cones", CUT[12]) - CUT[12]; tw12 = wt("light", CUT[12] + tk12) - CUT[12]; tx12 = wt("answers", CUT[12] + 8) - CUT[12]
    def f12(t, d):
        rev = 0.45 + 0.55 * ease(t / max(1.0, tk12))                       # the cones light up outward as the three kinds are named
        xo = 560 - 340 * ease((t - tx12) / 1.0)                                 # centred, then steps aside for the letters
        return mosaic_plate(lab=[(t - k + 0.15) / 0.4 for k in tl12], rev=rev, xo=xo, wave=(t - tw12 + 0.1) / 1.5)
    run(12, "document", lit(f12, drift=(-90, 0), push=0.12), move=PUSH(1.05),
        src="A LIVING EYE'S CONES, FALSE COLOUR · SABESAN ET AL. 2015 · CC BY", scale="medium")
    # ---- 13 broad bands, overlapping; the nicknames hang on in quote marks
    tn13 = wt("nicknamed", CUT[13]) - CUT[13]; tnk13 = wt("nicknames", CUT[13] + tn13 + 1) - CUT[13]; tst13 = wt("stay", CUT[13]) - CUT[13]; ts13 = wt("overlapping", CUT[13]) - CUT[13] - 0.2
    tg13 = [wt("red", CUT[13] + tn13) - CUT[13] - 0.1]; tg13.append(wt("green", CUT[13] + tg13[0]) - CUT[13] - 0.1); tg13.append(wt("blue", CUT[13] + tg13[1]) - CUT[13] - 0.1)
    run(13, "diagram", on_table(memo_t(lambda t, d: cam(curves_plate(t / 3.0, tags={l: (1.0 if t > k else 0.0) for l, k in zip("LMS", tg13)}, sweep=(t - ts13) / 2.2, tint=(t - tnk13) / 0.9),
                                     1.0 + 0.09 * ease((t - tst13) / 2.2), 960, 980), key=lambda t: (round(t / 3.0, 3) if t < 3.2 else 9, sum(t > k for k in tg13), round((t - ts13) / 2.2, 3) if 0 < (t - ts13) / 2.2 < 1 else 0,
                                     round(min(1, max(0, (t - tnk13) / 0.9)), 2), round(min(1, max(0, (t - tst13) / 2.2)), 3))), seed=13), move=PUSH(1.05), src=None, scale="wide")
    # ---- 14 KEY IMAGE: one spot, any light, three numbers (Swiss grid); counters fill on "L", "M", "S"
    k14 = [wx(w, CUT[14] + 3) - CUT[14] for w in ("l", "m", "s")]
    VAL = (0.92, 0.78, 0.06)                                     # 580 nm yellow: L high, M a bit lower, S almost none (Stockman & Sharpe shape)
    b14 = [wt(w, CUT[14]) - CUT[14] for w in ("spot", "any", "three")]; tl14 = wt("whatever", CUT[14]) - CUT[14]
    def f14(t, d):
        bx = 0.0 if t < b14[2] else 1.0 + min(2.0, (t - b14[2]) / 0.18)           # the three counters stamp in one by one on "three numbers"
        hue = None if t < b14[1] or t > k14[0] - 0.3 else 0.12 + 0.55 * (t - b14[1]) / 3.0   # "any light": the light runs through colours
        return grid_counters(VAL, [(t - k + 0.2) / 0.6 for k in k14], build=((t + 0.4) / 0.4, (t - b14[1] + 0.1) / 0.5, bx), hue=hue)
    run(14, "diagram", on_table(memo_t(f14), seed=14, push=0.08), move=PUSH(1.08), src=None, scale="wide")
    # ---- 15 two lights, same three numbers: the grid again, its title changed; back to the screen's yellow
    ts15 = wt("screens", CUT[15]) - CUT[15]
    def f15(t, d):                                                            # v2: the rainbow fills the counters; they empty; the screen fills them to the same marks
        if t < ts15 - 0.6: two, uu = (1, 0), [(t - 0.4 - 0.15 * k) / 0.6 for k in range(3)]
        elif t < ts15: two, uu = (1 - ease((t - ts15 + 0.6) / 0.6), 0), [1 - ease((t - ts15 + 0.6) / 0.5)] * 3
        else: two, uu = (0, 1), [(t - ts15 - 0.1 - 0.15 * k) / 0.6 for k in range(3)]
        return grid_counters(VAL, uu, title="TWO LIGHTS · SAME THREE NUMBERS", two=two)
    run(15, "diagram", on_table(memo_t(f15), seed=15, drift=(-50, 0)), move=PUSH(1.05), src=None, scale="wide")
    # ---- 16 an honest footnote: a saffron printer's mark pinned to the key image
    KEYF = grid_counters(VAL, [1, 1, 1], title="ONE SPOT · ANY LIGHT")
    ta16 = wt("around", CUT[16]) - CUT[16]
    def contrast_plate(u, su=0.0):
        g = Image.new("RGB", (W, H), PAPER); d = ImageDraw.Draw(g)
        d.rectangle((0, 0, W // 2, H), fill=(34, 30, 30)); d.rectangle((W // 2, 0, W, H), fill=(238, 230, 212))
        sq = (150, 138, 120)                                                  # the same square, the same ink, on both halves
        e = ease(u)
        for cx in (W // 4, 3 * W // 4): d.rectangle((cx - 150, 390 + 40 * (1 - e), cx + 150, 690 + 40 * (1 - e)), fill=sq)
        if su > 0: d.rectangle((W // 4 + 150, 505 + 40 * (1 - e), W // 4 + 150 + (W // 2 - 300) * ease(su), 575 + 40 * (1 - e)), fill=sq)   # v4d: joined, one grey
        d.text((W // 4, 860), "THE SAME SQUARE", font=F("mono", 30), fill=T.CREAM, anchor="mm"); d.text((3 * W // 4, 860), "THE SAME SQUARE", font=F("mono", 30), fill=INK, anchor="mm")
        return paper_grain(g, 12)
    def f16(t, d):
        if t < ta16 - 0.3: return zoom_to(footnote(KEYF, (t - 0.4) / 0.6), t, ta16 - 0.3, 1.0, 1.08, 1300, 400)   # v4: the mark lands, a gentle push, then a hard cut
        return contrast_plate((t - ta16 + 0.3) / 0.6, su=(t - ta16 - 1.0) / 1.0)
    run(16, "diagram", f16, move=PUSH(1.08), src=None, scale="wide")
    # ---- 17 Dalton's own page (1798): the laurel leaf and the sealing wax | his blue-jelly guess crossed in saffron
    P17, (dxy,) = compose([(S + "dalton1798_p34.jpg", (150, 1180, 1800, 1560), 1720, (960, 540))])
    s17b = c("f5-31")
    UL17 = sync_under(S + "dalton1798_p34.jpg", (150, 1180, 1800, 1560), dxy, [("ofalaurel-leaf", (wt("leaf", CUT[17]) - 0.25, wt("leaf", CUT[17], end=True))),
                                                                             ("red sealing-wax;", (wt("ceiling", CUT[17]), wt("wax", CUT[17], end=True)))], seed=17)
    f17a = lambda t, d: tdark(lamp(zoom_to(UL17(P17, CUT[17] + t), t, d, 1.0, 1.06, 960, 540), t, d, 1500, 500, 450))
    tob = wt("observed", s17b) - s17b
    tbl = wt("blue", s17b) - s17b; tnv = wt("never", s17b + tbl) - s17b; tan_ = wt("anatomists", s17b + tnv, end=True) - s17b
    # v4f (real share): Dalton's guess drawn on a real 1803 engraving of the eye in section (Kirtland after Hooper, Wellcome), not a made diagram
    EYE = Image.open(S + "eye_section_kirtland_hooper1803_wellcome.jpg").convert("RGB").crop((40, 100, 2300, 2950))
    EYE = T.grade(EYE).resize((714, 900), Image.LANCZOS)
    ea = np.asarray(EYE, np.float32); eg = ea.mean(-1, keepdims=True); EYE0 = eg + (ea - eg) * 0.28      # the print's own blue muted at first
    VM = Image.new("L", EYE.size, 0); dv = ImageDraw.Draw(VM); dv.ellipse((378 - 232, 504 - 210, 378 + 232, 504 + 210), fill=255); dv.ellipse((378 - 138, 290 - 72, 378 + 138, 290 + 72), fill=0)   # minus the lens
    VM = np.asarray(VM.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255.0
    BLU = np.array([86, 128, 206], np.float32)
    NG = night_print(Z(), seed=59)
    eye17 = {}
    def f17b(t, d):
        hi = round(ease((t - 0.3) / 0.8), 2); ti = round(ease((t - tbl + 0.35) / 0.6), 2)
        if (hi, ti) not in eye17:
            eye17.clear(); a = EYE0 * (1 - VM * 0.8 * ti) + (EYE0 * BLU / 255.0 * 1.25) * VM * 0.8 * ti
            pl = Image.fromarray(a.clip(0, 255).astype(np.uint8)); dp = ImageDraw.Draw(pl)
            if hi > 0:
                rg = Image.new("L", EYE.size, 0); ImageDraw.Draw(rg).arc((378 - 240, 504 - 218, 378 + 240, 504 + 218), 90, 90 + 360 * hi, fill=255, width=8)
                ImageDraw.Draw(rg).ellipse((378 - 146, 290 - 80, 378 + 146, 290 + 80), fill=0)           # the ring stops at the lens, as the engraved line does
                pl.paste((232, 169, 42), (0, 0), rg)
            g = NG.copy(); g.paste(pl, (1090 - 357, 130)); eye17[(hi, ti)] = g
        im = eye17[(hi, ti)].copy(); u = ease((t - tob) / 0.5)
        q = "“never been observed by anatomists”"; n = int(len(q) * np.clip((t - tnv + 0.1) / max(0.5, tan_ - tnv), 0, 1))
        if n > 0:
            dq = ImageDraw.Draw(im); fq = F("serif_i", 40); k1 = len("“never been observed ")
            dq.text((200, 470), q[:min(n, k1)], font=fq, fill=T.CREAM, anchor="lm")
            if n > k1: dq.text((200, 523), q[k1:n], font=fq, fill=T.CREAM, anchor="lm")
        if u > 0:
            x0, y0 = 1090 - 357 + 378 - 150, 130 + 504 - 150
            dd = ImageDraw.Draw(im); dd.line((x0, y0, x0 + 300 * u, y0 + 300 * u), fill=(232, 169, 42), width=16); dd.line((x0 + 300, y0, x0 + 300 - 300 * u, y0 + 300 * u), fill=(232, 169, 42), width=16)
        return im
    segs(17, [s17b], [dict(kind="document", render=f17a, move=PUSH(1.06), src="DALTON · ON THE VISION OF COLOURS · 1798, P. 34", scale="medium"),
                      dict(kind="reconstruction", render=lit(f17b, push=0.09, drift=(10, 0)), move=PUSH(1.09), src="THE EYE IN SECTION · ENGRAVING BY KIRTLAND · 1803", scale="wide", extra={"real_share": 0.85})])
    # ---- 18 Young's own words (1807), underlined as said | in today's words: the L counter drains (a Dalton version of the key image)
    P18, (yxy,) = compose([(S + "young1807_v2_p315.jpg", (1040, 2400, 2230, 2790), 1700, (960, 540))])
    PQ = pencil(*yxy(1090, 2648), *yxy(1880, 2650), seed=8)
    s18b = c("f5-34"); tm = wt("much", CUT[18] + 2) - CUT[18]
    Q18 = "much more simple to suppose the absence or para- lysis of those fibres of the retina, which are calculated to perceive red;"
    pw18 = _page_seq(S + "young1807_v2_p315.jpg", (1040, 2400, 2230, 2790), Q18)
    UL18 = sync_under(S + "young1807_v2_p315.jpg", (1040, 2400, 2230, 2790), yxy, [(Q18, read_times(pw18, wt("much", CUT[18]), len(pw18) + 3))], seed=8)
    wr18 = pw18[-1]; rx0, ry0 = yxy(wr18[1] - 6, wr18[2] - 4); rx1, ry1 = yxy(wr18[1] + wr18[3] + 6, wr18[2] + wr18[4] + 6); trd18 = wt("red", CUT[18] + 4) - CUT[18]
    def redmark(im, t):                                                          # v5: the colour named is on screen at its word
        k = ease((t - trd18 + 0.1) / 0.3)
        if k <= 0: return im
        a = np.asarray(im, np.float32).copy(); y0, y1, x0, x1 = int(ry0), int(ry1), int(rx0), int(rx0 + (rx1 - rx0) * k)
        a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (np.array(DR_RED, np.float32) / 255) * 0.85 + np.array(DR_RED, np.float32) * 0.15
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    f18a = lambda t, d: tdark(lamp(zoom_to(redmark(UL18(P18, CUT[18] + t), CUT[18] + t - CUT[18]), t, d, 1.0, 1.08, 960, 600), t, d, 400, 1400, 520))
    tlw = max(wt("long", s18b) - s18b, wt("red", s18b) - s18b + 0.7)          # v5: the red L stays until "the so-called red one" is said
    f18b = memo_t(lambda t, d: grid_counters(VAL, [1, 1, 1], title="YOUNG'S GUESS FOR DALTON", missing="L", ghost=VAL[0] * (1 - ease((t - tlw) / 1.0))))
    segs(18, [s18b], [dict(kind="document", render=f18a, move=PUSH(1.08), src="YOUNG · LECTURES, VOL. 2 · 1807, P. 315", scale="medium"),
                      dict(kind="diagram", render=on_table(f18b, seed=181), move=PUSH(1.05), src=None, scale="wide")])
    # ---- 19 most people guessed the same: cut-paper heads nod behind Young | the heads go, Young alone, the music drops
    th19 = wt("now", CUT[19]) - CUT[19]
    GC = grid_counters(VAL, [1, 1, 1], title="YOUNG'S GUESS FOR DALTON", missing="L", ghost=0.0)
    cards = [DS.piece(GC.resize((480, 270)), 270, rot, seed=40 + k, torn="none") for k, rot in enumerate((0, 0, 0, 0))]
    YG = DS.piece(T.grade(Image.open(S + "young_thomson1840_lawrence_wellcome.jpg").convert("RGB").crop((560, 470, 1100, 1010))), 520, 0.0, seed=31, torn="none")
    POS = [(330, 270), (1590, 270), (330, 800), (1590, 800)]
    RI19 = Image.fromarray((np.asarray(RI, np.float32) * 0.4).astype(np.uint8)).convert("RGBA")
    def f19(t, d):
        sc = K.Scene(T._ground()); sc.add(RI19, (560, 420), z=1.7, alpha=0.8)      # v4b: the Royal Institution again, far back (bookends shot 1)
        go = ease((t - th19) / 0.5)                                              # on "Now", the copies lift away and leave Young alone
        for k, cd in enumerate(cards):
            tk_ = 0.25 + 0.3 * k
            if t > tk_:                                                          # each copy is dealt in from off the table
                e_ = ease((t - tk_) / 0.35)                                       # v4e: each copy prints in place, no slide
                if go < 1: sc.add(cd, POS[k], z=0.95, lift=0.15 * e_, scale=1.0 + 0.1 * (1 - spring(e_ * 1.2, 9, 4.5)), alpha=min(e_ * 2, 1.0) * (1 - go))
        sc.add(YG, (960, 500), z=0.92, lift=0.25)
        z_ = 1.0 + 0.1 * ease((t - th19) / max(0.5, d - th19))
        return sc.render(cam=(960, 500, z_), lamp=(760, 260, 1000, 0.36), t=t, focus=0.92, dof=5.0, dust=0.0)
    run(19, "collage", f19, move=PUSH(1.1), src="THOMAS YOUNG · ENGRAVING AFTER LAWRENCE · WELLCOME", scale="medium",
        extra={"undated_ok": "engraving date not confirmed from the Wellcome record yet; the label names the portrait instead"})
    # ---- 20 the tool you'd need: counters beside Dalton | "Three." held | suspect four on the board
    s20b, s20c = c("f5-39"), c("f5-40")
    f20c = lambda t, d: zoom_to(T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": ease((t - 0.3) / 0.7)}), t, d, 1.0, 1.06, 1150, 500)
    segs(20, [s20b, s20c], [dict(kind="collage", render=lambda t, d: dalton_with_counters(t / 1.2, t, d), move=PULL(1.12), src="JOHN DALTON · 1834", scale="medium"),
                            dict(kind="reconstruction", render=lambda t, d: three_card(t / 0.4), move=LOCKM, src=None, scale="wide"),
                            dict(kind="diagram", render=f20c, move=LOCKM, src=None, scale="wide")])
    # ---- 21 not enough to look through it: the eye-cup window, then the dried remains in the jar; slow push, hard cut to ch6
    s21b = c("f5-42")
    W21 = T.R_window2(True); JAR = T.R_jar3(dry=True); tsm21 = wt("much", CUT[21]) - CUT[21]
    segs(21, [s21b], [dict(kind="reconstruction", render=lambda t, d: cam(W21, 1.0 + 0.04 * ease(t / max(d, 0.1)) + 0.7 * ease((t - tsm21) / 1.4) ** 2, 960, 540), move=PUSH(1.7), src=None, scale="wide", extra={"real_share": 0.85}),
                      dict(kind="reconstruction", render=lambda t, d: jar_lamp(zoom_to(JAR, t, d, 1.0, 1.18, 960, 900), ease(t / max(d, 0.1))), move=PUSH(1.18), src=None, scale="close", extra={"real_share": 0.8})])   # v4f: real Wellcome engravings (eye plate, specimen jar)


build5()
for it in UL_ITEMS:                                                          # v4: synced underlines recorded per shot (motion-watch W5)
    for sh in META["shots"]:
        if sh["t0"] - 1e-3 <= it["t_film"][0] < sh["t0"] + sh["dur"]:
            sh["text"].append({"kind": "underline", "anim": "words", "t_in": round(it["t_film"][0] - sh["t0"], 2), "t_out": round(it["t_film"][1] - sh["t0"], 2),
                               "box": it["box"], "spoken": it["spoken"]}); break
for sh in META["shots"]:                                                     # v4f: motion-watch notes (D27), judged at the watch
    if sh["id"] == "D07": sh["w2_exempt"] = "real magnified LED / sub-pixel photo: the dots are the subject, not dust"
    for tx in sh.get("text", []):
        if tx.get("kind") != "underline": continue
        if sh["id"] in ("D04", "D17"):                                          # page wording differs from the narration: watch the spoken words
            a0, a1 = sh["t0"] + tx["t_in"] - 0.15, sh["t0"] + tx["t_out"] + 0.15
            tx["voice"] = " ".join(w for w, ws, we in WORDS if a0 <= ws <= a1)
        if sh["id"] == "D18": tx["w5_exempt"] = "checked by eye: Young's line split over two page lines under a slow push"
META.update({"film": "WCL-FILM", "rulebook": "v5-2026-12-13", "style_sheet": "v1-2026-12-13", "legacy_plan": True})
json.dump({**META, "science": True, "returns_carry": 0.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch5_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "shots", len(META["shots"]))
