"""WCL-FILM chapter 6 (The speck) v1, 13 Dec 2026, from the beat sheet Sam approved ("Approve as written", 13 Dec 2026;
Claude Doc ADovreXzDsYCLJEBGq2fJT; plan /mnt/project-files/wcl_film/ch6/plan.json).
Built on doc_ch5.py (its helpers are exec'd: same print look, same gate hooks). Voice: 06a_speck + 06b_fold, pauses
re-timed by make_tl.py (gaps over 0.6 s -> 0.55 s, planned breaths kept) -> timeline_ch6.json.
Run: TIMELINE=timeline_ch6.json MEDIA=/tmp/ch6/media/ python3 doc_ch6.py OUTDIR VOICE_DIR MUSIC_DIR SFX_DIR
     (STILLS=1 STILLF=0.5,1.0 for the frame sheet; PLAN=1 meta only; ONLY=6,7 re-render shots by number)
New styles in this chapter (shown beside approved frames at the still check): letterpress (type slugs = genes, the chase
= the sceptic's tally), the riso print run as the copier, the real 1755 dictionary as the through-object (the empty M
page is the key image), a duotone group photograph with one man lifted, real swatches folding like a paper fan, a
magic-lantern disc for the turn to chapter 7."""
import os, sys, re, json
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ.setdefault("TIMELINE", "timeline_ch6.json")
_s5 = open(os.path.join(HERE, "doc_ch5.py")).read()
_s5 = _s5.split("# ================================================================ shot times")[0]
_s5 = _s5.replace('src = src.replace("ch_ = 0 if t0 < 69.3 else 1", "ch_ = 5")', 'src = src.replace("ch_ = 0 if t0 < 69.3 else 1", "ch_ = 6")')
_s5 = _s5.replace('HERE = os.path.dirname(os.path.abspath(__file__))', 'HERE = %r' % HERE)
sys.path.insert(0, HERE)
exec(compile(_s5, "doc_ch5_prefix", "exec"))
MK = os.environ.get("MEDIA", "/tmp/ch6/media/")                          # footage() reads MK + clip
from PIL import ImageFont, ImageFilter

# ================================================================ chapter 6 kit
PAPER = (238, 230, 212); INK = (30, 24, 22)
LEAD = (118, 116, 112)                                                    # type metal
BOX = (26, 22, 20)
def ffont(k, s): return T.F(k, s)
SERIF_B = T.FONT["serif"]
def woodfont(s): return ImageFont.truetype(SERIF_B, s)

def _rgba_of(im):
    return im if im.mode == "RGBA" else im.convert("RGBA")

def slug(ch, w=150, h=190, depth=0.0, nick=False, seed=0):
    """a piece of metal type seen from above at a slight angle: lead body, a raised reversed letter on the face, a nick.
    Returns RGBA."""
    r = np.random.default_rng(seed)
    im = Image.new("RGBA", (w + 24, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    body = np.zeros((h + 40, w + 24, 3), np.float32)
    g = np.linspace(1.08, 0.78, w)[None, :, None] * np.linspace(1.0, 0.86, h)[:, None, None]
    face = np.array(LEAD, np.float32) * g + r.normal(0, 4, (h, w, 1))
    body[12:12 + h, 12:12 + w] = face
    body[12 + h:12 + h + 22, 12:12 + w] = np.array(LEAD, np.float32) * 0.55                      # the side of the body
    a = np.zeros((h + 40, w + 24), np.float32); a[12:12 + h + 22, 12:12 + w] = 1
    if nick:
        body[12 + h:12 + h + 22, 12 + w // 2 - 10:12 + w // 2 + 10] *= 0.5
    m = Image.new("L", (w, h), 0); f = woodfont(int(h * 0.82))
    ImageDraw.Draw(m).text((w / 2, h / 2 + 6), ch, font=f, fill=255, anchor="mm")
    mm = np.asarray(m, np.float32) / 255                                                  # v2: drawn readable (a mirrored L read as J)
    sh = np.asarray(m.filter(ImageFilter.GaussianBlur(3)).transform(m.size, Image.AFFINE, (1, 0, -5, 0, 1, -6)), np.float32) / 255
    f_ = body[12:12 + h, 12:12 + w]
    f_ *= (1 - 0.45 * sh[..., None])                                                          # the letter's shadow on the face
    f_[:] = f_ * (1 - mm[..., None]) + np.array((176, 172, 164), np.float32) * mm[..., None]   # the raised letter catches the lamp
    out = np.dstack([body.clip(0, 255), a * 255]).astype(np.uint8)
    return Image.fromarray(out, "RGBA")

def impression(text, size, x, y, anchor="mm", font=None, seed=3, k=1.0):
    """letterpress on paper: ink coverage with a squeezed dark rim, a little uneven, plus the bite (shadow) for depth."""
    f = font or woodfont(size)
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).text((x, y), text, font=f, fill=255, anchor=anchor)
    c = np.asarray(m, np.float32) / 255
    er = gaussian_filter(c, 1.2); rim = np.clip((c - er) * 3.0, 0, 1)
    rng = np.random.default_rng(seed); n = gaussian_filter(rng.normal(0, 1, (H, W)), 2.2)
    cov = np.clip(c * (0.86 + 0.12 * n) + 0.25 * rim, 0, 1) * k
    bite = np.clip(gaussian_filter(np.roll(np.roll(c, 2, 0), 2, 1), 1.5) - c, 0, 1) * k
    return cov, bite

def press_paper(covs, ground=PAPER, ink=INK, inks=None, seed=4):
    """compose letterpress coverages on a cream sheet: ink multiplies, the bite darkens the paper under the edges"""
    a = np.ones((H, W, 3), np.float32) * np.array(ground, np.float32) * (0.93 + 0.09 * T.PAPER_TEX[..., None])
    for cov, bite, col in covs:
        a *= (1 - 0.18 * bite[..., None])
        t = np.array(col, np.float32) / 255
        a *= 1 - cov[..., None] * (1 - t)[None, None, :]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def iron(w, h, seed=0):
    """the printer's chase: an iron frame, dark and worn (RGBA)"""
    r = np.random.default_rng(seed)
    a = np.zeros((h, w, 4), np.float32)
    base = 46 + gaussian_filter(r.normal(0, 1, (h, w)), 3) * 9
    a[..., :3] = base[..., None] * np.array((1.0, 0.97, 0.95)); a[..., 3] = 255
    t = 34; a[t:h - t, t:w - t, 3] = 0
    hl = np.zeros((h, w)); hl[:6, :] = 1; hl[:, :6] = 1
    a[..., :3] += hl[..., None] * 40
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")

def _fibres(h, w, seed, sx=1.3, sy=55, horizontal=True):
    r = np.random.default_rng(seed)
    f = gaussian_filter(r.normal(0, 1, (h, w)), (sx, sy) if horizontal else (sy, sx)); f /= f.std() + 1e-6
    warp = gaussian_filter(r.normal(0, 1, (h, w)), 80) * 40
    yy, xx = np.mgrid[:h, :w]
    rings = np.sin(((yy if horizontal else xx) + warp) / 7.0) * 0.5 + 0.5
    return f, rings

def wood_block(w, h, seed=0, tone=(170, 128, 84)):
    """a block of wood furniture: fine long fibres, a soft bevel (RGBA) (v2: no stripes)"""
    f, rings = _fibres(h, w, seed, 1.0, 30, horizontal=False)
    a = np.zeros((h, w, 4), np.float32); a[..., :3] = np.array(tone, np.float32) * (0.9 + 0.05 * f[..., None] + 0.05 * rings[..., None]); a[..., 3] = 255
    a[:5, :, :3] *= 1.18; a[:, :5, :3] *= 1.1; a[-5:, :, :3] *= 0.66; a[:, -5:, :3] *= 0.75
    return Image.fromarray(a.clip(0, 255).astype(np.uint8), "RGBA")

def bench(seed=7):
    """the press-room bench: dark planks with long fibres, seams and old ink stains (v2: no regular stripes)"""
    r = np.random.default_rng(seed); f, rings = _fibres(H, W, seed)
    a = np.array((44, 35, 29), np.float32) * (0.9 + 0.07 * f[..., None] + 0.06 * rings[..., None]) * (0.94 + 0.08 * T.PAPER_TEX[..., None])
    for y in (95, 372, 655, 948): a[y:y + 3] *= 0.45; a[y + 3:y + 5] *= 1.12
    st = gaussian_filter((r.random((H, W)) > 0.99965).astype(np.float32), 18); st /= st.max() + 1e-6
    a *= (1 - 0.35 * np.clip(st, 0, 1))[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

_BENCH = [None]
def BENCH():
    if _BENCH[0] is None: _BENCH[0] = T._ground().copy()                              # v4: no wooden bench
    return _BENCH[0]

def label_tab(im, text, y=968):
    return T.tab_caption(im, text, y)

def riso_copy(line_img, n, t, seed=5, at=(960, 600), spread=(16, -10)):
    """the copier: a line lifted off the page prints again and again as riso copies; each copy lands on the stack"""
    pass

def page(path, box=None, h=1000):
    im = Image.open(path).convert("RGB")
    if box: im = im.crop(box)
    return T.grade(im)

def fit(im, w=None, h=None):
    if w and h: return im.resize((w, h), Image.LANCZOS)
    if w: return im.resize((w, int(im.height * w / im.width)), Image.LANCZOS)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def duotone(im, dark=(38, 34, 36), light=(94, 200, 229), paper=PAPER):
    """a photograph printed in two drums on cream: key for the shadows, aqua for the mid-tones (the riso duotone)"""
    g = np.asarray(im.convert("L"), np.float32) / 255
    k = np.clip((0.55 - g) / 0.55, 0, 1) ** 0.9; c = np.clip(1.0 - g, 0, 1) ** 1.2 * 0.85
    base = np.ones(g.shape + (3,), np.float32) * np.array(paper, np.float32)
    base *= 1 - c[..., None] * (1 - np.array(light, np.float32) / 255)
    base *= 1 - k[..., None] * (1 - np.array(dark, np.float32) / 255)
    return Image.fromarray(base.clip(0, 255).astype(np.uint8))

def cobalt_ring(im, x, y, r, u=1.0, w=6):
    if u <= 0: return im
    d = ImageDraw.Draw(im); a0 = -90
    d.arc((x - r, y - r, x + r, y + r), a0, a0 + 360 * min(1.0, u), fill=T.COBALT, width=w)
    return im

def disc_print(base, x, y, r, drums, seed=11, k=1.0, paper=False):
    """a riso disc printed onto an existing frame: multiply drums (e.g. {'aqua':1,'yellow':1} = green);
    paper=True: on a dark ground the disc is printed on its own cut circle of cream paper"""
    a = np.asarray(base, np.float32).copy(); m = np.clip(r + 0.5 - np.hypot(XX_ - x, YY_ - y), 0, 1) * k
    if paper:
        pm = np.clip(r + 14.5 - np.hypot(XX_ - x, YY_ - y), 0, 1) * min(1.0, k * 3); sh = gaussian_filter(np.roll(np.roll(pm, 8, 0), 6, 1), 6)
        a *= (1 - 0.5 * sh)[..., None]; a = a * (1 - pm[..., None]) + np.array(PAPER, np.float32) * pm[..., None]
    rng = np.random.default_rng(seed); n = gaussian_filter(rng.normal(0, 1, (H, W)), 1.4)
    for dr, v in drums.items():
        t = np.array(T.RISO[dr], np.float32) / 255; c = np.clip(m * v * (1 + 0.12 * n), 0, 1)
        a *= 1 - c[..., None] * (1 - t)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def mono_cap(im, text, x, y, size=30, col=INK, anchor="mm"):
    d = ImageDraw.Draw(im); d.text((x, y), text, font=ffont("mono", size), fill=col, anchor=anchor); return im

GREEN_D = {"aqua": 1.0, "yellow": 1.0}; RED_D = {"pink": 1.0, "yellow": 1.0}; BLUE_D = {"aqua": 1.0, "pink": 0.58}
L_D = {"pink": 1.0, "yellow": 0.55}; M_D = GREEN_D; S_D = BLUE_D

# ================================================================ sources
S6 = T.SRC
JOHN = {k: S6 + f"SRC-189_johnson1755_v2_p{k}.jpg" for k in ("0010", "0088", "0089", "0090", "0091")}
GALTON = S6 + "SRC-190_galton1892_fingerprints_plate.jpg"
DALTON31 = S6 + "SRC-191_dalton1798_p31.jpg"; DALTON30 = S6 + "dalton1798_p30.jpg"
LABOR = S6 + "SRC-194_labormen_1926_loc.jpg"; WORKS = S6 + "SRC-193_blastfurnacemen_bolckow_vaughan.jpg"
WINBOX = S6 + "SRC-195_geranium_window_box.jpg"
JARS = S6 + "engr/wellcome_V0007819ER_specimen_jars.jpg"
KARYO = S6 + "karyotype_male_nhgri_pd.jpg"; RICE = S6 + "rice_white_closeup_alchapar_unsplash.jpg"
TWEEZ = S6 + "lab_tweezers_petri_nci_unsplash.jpg"; RETINA = S6 + "retina_fundus_cdc_phil20465.jpg"
EYEM = S6 + "eye_model_wellcome_L0058734.jpg"; KIRT = S6 + "eye_section_kirtland_hooper1803_wellcome.jpg"
GER = S6 + "geranium_cockley_unsplash.jpg"; GERCUT = S6 + "geranium_stang_flowerhead_cutout.png"
WERN = {k: S6 + f"werner1821_{k}_getty_ia.jpg" for k in ("blues", "reds", "greens", "yellows")}
YOUNG = S6 + "young_thomson1840_lawrence_wellcome.jpg"; PELARG = S6 + "engr/wellcome_V0044440_pelargonium_three.jpg"
CLIP = {"gel": "SRC-109_gel_pipette_pexels31767898.mp4", "hand": "SRC-121_lab_pipette_hand_pexels8863360.mp4",
        "robot": "SRC-124_machine_pipetting_vials_pexels8940765.mp4", "ger": "SRC-128_pink_geranium_pexels29703775.mp4",
        "candle": "SRC-196_candle_match_adobestock573497951.mp4", "cycler": "SRC-166_lab_instrument_strips_pexels31767911.mp4",
        "gowned": "SRC-084_lab_tubes_dropper_mixkit17497.mp4", "rack": "SRC-125_tubes_tray_pexels8940760.mp4"}
def have(clip): return os.path.exists(MK + clip)

# ================================================================ the long book (the through-object)
_PG = {}
def jpage(k, h=1000):
    key = (k, h)
    if key not in _PG: _PG[key] = fit(page(JOHN[k]), h=h)
    return _PG[key]

def blank_m(pg):
    """Dalton's page: the M page with its type lifted off, back to bare paper (RECONSTRUCTION): the paper and its
    foxing are kept, the ink is replaced by the paper around it"""
    a = np.asarray(pg, np.float32); g = a.mean(-1)
    paper = cv2.medianBlur(a.astype(np.uint8), 31).astype(np.float32)
    ink = np.clip((paper.mean(-1) - g - 14) / 40, 0, 1)
    ink = cv2.dilate(ink, np.ones((3, 3), np.uint8))
    out = a * (1 - ink[..., None]) + paper * ink[..., None]
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))

def spread(left, right, h=980, gap=0, gutter=True):
    """two facing pages of the real book on the dark ground, a soft gutter shadow between them"""
    L = fit(left, h=h); R = fit(right, h=h); w = L.width + R.width + gap
    g = T._ground().copy(); x0 = (W - w) // 2; y0 = (H - h) // 2
    g.paste(L, (x0, y0)); g.paste(R, (x0 + L.width + gap, y0))
    if gutter:
        a = np.asarray(g, np.float32); xc = x0 + L.width
        s = np.exp(-((np.arange(W) - xc) / 26.0) ** 2) * 0.45
        a[y0:y0 + h] *= (1 - s[None, :, None]); g = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return g, (x0, y0, L.width, R.width, h)

def margin_bar(im, x, y_base, hpx, drums, wpx=46, seed=21):
    """a hand-inked bar rising up a page margin (riso drums, hand wobble)"""
    if hpx <= 1: return im
    a = np.asarray(im, np.float32).copy()
    rng = np.random.default_rng(seed); edge = gaussian_filter(rng.normal(0, 1, H), 6) * 3
    m = np.zeros((H, W), np.float32); y0 = int(y_base - hpx)
    for yy in range(max(0, y0), min(H, int(y_base))):
        x_a, x_b = int(x - wpx / 2 + edge[yy]), int(x + wpx / 2 + edge[(yy + 300) % H])
        if x_b > 0 and x_a < W: m[yy, max(0, x_a):min(W, x_b)] = 1
    m = gaussian_filter(m, 0.8); n = gaussian_filter(rng.normal(0, 1, (H, W)), 1.2)
    for dr, v in drums.items():
        t = np.array(T.RISO[dr], np.float32) / 255; c = np.clip(m * v * (0.9 + 0.14 * n), 0, 1)
        a *= 1 - c[..., None] * (1 - t)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def running_head(im, box, text, size=40):
    """re-set the page's running head in the book's own type (a printed correction, tabbed RECONSTRUCTION)"""
    x0, y0, x1, y1 = box; a = np.asarray(im, np.float32).copy()
    pap = np.median(a[y0:y1, x0:x1].reshape(-1, 3), 0); a[y0:y1, x0:x1] = pap
    im = Image.fromarray(a.astype(np.uint8)); d = ImageDraw.Draw(im)
    d.text(((x0 + x1) / 2, (y0 + y1) / 2), text, font=ffont("serif_r", size), fill=(52, 40, 32), anchor="mm"); return im

# ================================================================ the copier (riso print run)
def copy_stack(strip, n, t, at=(960, 640), dt=0.22, seed=5, rot=1.6):
    """strip (RGB) is printed n times; each copy drops onto the stack with a small turn; returns a frame on the bench"""
    sc = K.Scene(BENCH())
    k_ = int(min(n, max(0, t / dt + 1)))
    rng = np.random.default_rng(seed)
    rots = rng.normal(0, rot, 64); offs = rng.normal(0, 6, (64, 2))
    for j in range(k_):
        u = ease((t - j * dt) / 0.18)
        p = DS.piece(strip, strip.height, rots[j], border=18, torn="none", seed=seed + j, shadow=False)
        sc.add(p, (at[0] + offs[j, 0], at[1] + offs[j, 1] - j * 2.2 - 40 * (1 - u)), z=0.95, lift=0.05 + 0.2 * (1 - u), alpha=min(1.0, u * 2))
    return sc.render(cam=(960, 560, 1.0), lamp=(820, 300, 900, 0.40), t=t, focus=0.95, dof=3.0, dust=0.0)

def riso_line(text, w=1180, h=150, drums=("black",), seed=8):
    """a dictionary line as a riso copy (key drum on cream paper, slightly mis-registered)"""
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text((40, h / 2), text, font=ffont("serif_r", 64), fill=255, anchor="lm")
    c = np.asarray(m, np.float32) / 255
    rng = np.random.default_rng(seed); n = gaussian_filter(rng.normal(0, 1, (h, w)), 1.0)
    a = np.ones((h, w, 3), np.float32) * np.array(PAPER, np.float32) * (0.95 + 0.06 * T.PAPER_TEX[:h, :w, None])
    t_ = np.array(T.RISO["black"], np.float32) / 255; cc = np.clip(c * (0.92 + 0.15 * n), 0, 1)
    a *= 1 - cc[..., None] * (1 - t_)
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

# ================================================================ letterpress scenes
_FORME = {}
def forme_bed(w=1100, h=560):
    """v3 (Sam: fix the flat frame): a real-looking forme: lines of small metal type locked in the chase, three empty
    slots in the middle and one at the top for the big wood letters; lead body, raised letters catching the lamp"""
    if (w, h) in _FORME: return _FORME[(w, h)]
    rng = np.random.default_rng(12)
    a = np.ones((h, w, 3), np.float32) * np.array(LEAD, np.float32) * 0.62
    m = Image.new("L", (w, h), 0); d = ImageDraw.Draw(m); f = ffont("serif_r", 30)
    TXT = "LYRE. n.s. [lyra, Latin.] A harp; a musical instrument to which poetry is, by poetical writers, supposed to be sung. "
    for k, y in enumerate(range(14, h - 20, 40)):
        d.text((10 - (k * 37) % 300, y), TXT * 3, font=f, fill=255)
    c = np.asarray(m, np.float32) / 255
    for y in range(52, h, 40): a[y:y + 4] *= 0.55                                         # leads between the lines
    sh = gaussian_filter(np.roll(np.roll(c, 2, 0), 2, 1), 1.2)
    a *= (1 - 0.5 * sh)[..., None]; a = a * (1 - c[..., None]) + np.array((178, 174, 166), np.float32) * c[..., None]
    a *= (0.92 + 0.1 * gaussian_filter(rng.normal(0, 1, (h, w)), 2))[..., None]
    out = np.dstack([a.clip(0, 255), np.full((h, w), 255.0)]).astype(np.uint8)
    im = Image.fromarray(out, "RGBA"); dd = ImageDraw.Draw(im)
    for x in (w / 2 - 210, w / 2, w / 2 + 210): dd.rectangle((x - 92, h / 2 + 10, x + 92, h / 2 + 230), fill=(22, 19, 17, 255))
    dd.rectangle((w / 2 - 118, 20, w / 2 + 118, 270), fill=(22, 19, 17, 255))
    _FORME[(w, h)] = im; return im

def chase_scene(filled, q=0.0, t=0.0, lock=0.0, cam=(960, 540, 1.0), hum=0.0):
    """the sceptic's tally: an iron chase locked round a forme of real type; the wood '?' and the check numerals drop into its slots"""
    sc = K.Scene(BENCH())
    CH = iron(1260, 700, seed=3); sc.add(CH, (960, 540), z=1.0)
    for x, w_ in ((960 - 580, 46), (960 + 580, 46)): sc.add(wood_block(w_, 620, seed=int(x)), (x, 540), z=1.0)
    sc.add(wood_block(1100, 34, seed=5), (960, 540 - 300), z=1.0); sc.add(wood_block(1100, 34, seed=6), (960, 540 + 300), z=1.0)
    FB = forme_bed(); sc.add(FB, (960, 540), z=1.0)
    for k in range(3):
        x = 960 + (k - 1) * 210; u = filled[k] if k < len(filled) else 0.0
        if u > 0:
            blk = Image.new("RGBA", (176, 212), (0, 0, 0, 0)); bd = ImageDraw.Draw(blk)
            bd.rectangle((4, 4, 172, 208), fill=(150, 112, 74)); bd.text((88, 104), str(k + 1), font=woodfont(176), fill=(36, 26, 20), anchor="mm")
            blk = Image.fromarray(np.dstack([np.asarray(wood_block(176, 212, seed=30 + k, tone=(158, 118, 78)))[..., :3] * (1 - np.asarray(blk)[..., 3:] / 255 * 0) , np.asarray(blk)[..., 3]]).astype(np.uint8), "RGBA") if False else blk
            sc.add(blk, (x, 540 + 120 - 60 * (1 - spring(u * 1.4, 9, 4.0))), z=0.97, lift=0.25 * (1 - u))
    qb = Image.new("RGBA", (226, 240), (0, 0, 0, 0)); qd = ImageDraw.Draw(qb)
    qd.rectangle((4, 4, 222, 236), fill=(158, 118, 78)); qd.text((113, 118), "?", font=woodfont(220), fill=(38, 28, 22), anchor="mm")
    if q > 0: sc.add(qb, (960, 540 - 125 - 50 * (1 - q)), z=0.97, lift=0.2 * (1 - q), alpha=min(1, q * 2))
    for qx in (960 - 420, 960 + 420):                                                        # the quoins, keyed shut on the lock
        qn = Image.new("RGBA", (150, 30), (0, 0, 0, 0)); ImageDraw.Draw(qn).polygon([(0, 4), (150, 0), (150, 30), (0, 26)], fill=(96, 94, 90)); sc.add(qn, (qx, 540 + 318), z=0.99)
    if lock > 0:
        key = Image.new("RGBA", (260, 60), (0, 0, 0, 0)); kd = ImageDraw.Draw(key); kd.rounded_rectangle((0, 18, 200, 42), 8, fill=(90, 88, 84)); kd.ellipse((180, 0, 260, 60), fill=(100, 98, 94))
        sc.add(key, (960 + 470, 540 + 380), z=0.9, lift=0.2, rot=-30 * lock)
    return sc.render(cam=cam, lamp=(760, 220, 900, 0.48), t=t, focus=1.0, dof=3.0, dust=0.0)

def stick_scene(letters, t=0.0, flag=None, gap_lit=0.0, nick_m=False, thumb=0.0, extra_letter=0.0, cam=(960, 540, 1.0), lift_m=0.0):
    """a composing stick holding type slugs (letters); flag: index of the slug with a small paper flag; gap: '' letter"""
    sc = K.Scene(BENCH())
    stick = Image.new("RGBA", (1300, 300), (0, 0, 0, 0)); sd = ImageDraw.Draw(stick)
    sd.rectangle((0, 40, 1300, 280), fill=(92, 90, 86)); sd.rectangle((0, 40, 1300, 70), fill=(150, 148, 142)); sd.rectangle((0, 40, 40, 280), fill=(70, 68, 64))
    sc.add(stick, (960, 560), z=1.0)
    n = len(letters); x0 = 960 - (n - 1) * 100
    for k, ch in enumerate(letters):
        x = x0 + k * 200
        if ch == "":
            continue
        s = slug(ch, nick=(nick_m and ch == "M"), seed=k + 3)
        dy = -90 * lift_m if ch == "M" else 0
        sc.add(s, (x, 560 + dy), z=0.98, lift=0.05 + 0.15 * abs(dy) / 90)
        if flag is not None and flag[0] == k:
            fl = Image.new("RGBA", (120, 180), (0, 0, 0, 0)); fd = ImageDraw.Draw(fl)
            fd.line((10, 0, 10, 180), fill=(60, 50, 40), width=5); fd.polygon([(12, 4), (110, 30), (12, 60)], fill=(255, 72, 120))
            sc.add(fl, (x + 40 + 30 * flag[1], 420), z=0.93, lift=0.3)
    if extra_letter > 0:
        s = slug("X", seed=9); sc.add(s, (x0 + n * 200, 560 - 40 * (1 - extra_letter)), z=0.97, lift=0.1, alpha=extra_letter)
    out = sc.render(cam=cam, lamp=(760, 250, 950, 0.40), t=t, focus=0.98, dof=3.0, dust=0.0)
    if gap_lit > 0:
        k = letters.index("") if "" in letters else None
        if k is not None:
            x = x0 + k * 200; a = np.asarray(out, np.float32); r = np.hypot(XX_ - x, YY_ - 560) / 200
            a *= (1 + 0.55 * gap_lit * np.exp(-r * r * 2))[..., None]; out = Image.fromarray(a.clip(0, 255).astype(np.uint8))
    return out

def galton_print(h=300):
    """one real fingerprint pattern cut from Galton's 1892 plate (ink on its own paper), RGBA"""
    im = page(GALTON); w_, h_ = im.size
    box = (int(w_ * 0.36), int(h_ * 0.22), int(w_ * 0.56), int(h_ * 0.33))
    cut = im.crop(box); return DS.piece(cut, h, -4, border=10, torn="none", seed=31)

def lino_block(x0, y0, x1, y1, seed=0):
    """v7 (Sam 14 Dec: more linocut + riso): a cut lino block's coverage: chipped edges and horizontal gouge streaks left uncut"""
    r = np.random.default_rng(seed); m = np.zeros((H, W), np.float32)
    m[int(y0):int(y1), int(x0):int(x1)] = 1
    edge = gaussian_filter(r.normal(0, 1, (H, W)), 3.0) * 9
    m = gaussian_filter(m, 4.0) + edge * 0.02; m = (m > 0.5).astype(np.float32)
    streak = gaussian_filter(r.normal(0, 1, (H, W)), (0.8, 24))                      # gouge lines run along the block
    m *= np.clip(0.80 + 2.2 * streak, 0.25, 1.0)
    return gaussian_filter(m, 0.8)

class KeyPrint:
    """v7: a key line printed on cream in letterpress, word by word as it is said (timed from the measured audio),
    with riso drum colour on lino blocks behind the words that carry the idea.
    rows: [(words, y, size)]; each word may be 'WORD' or ('WORD', drum)"""
    def __init__(self, rows, seed=40):
        self.items = []; d = ImageDraw.Draw(Image.new("L", (8, 8)))
        for ri, row in enumerate(rows):
            words, y, size = row[:3]; cx = row[3] if len(row) > 3 else W / 2
            f = woodfont(size); ws = [w if isinstance(w, tuple) else (w, None) for w in words]
            sp = size * 0.28; tot = sum(d.textlength(w, font=f) for w, _ in ws) + sp * (len(ws) - 1); x = cx - tot / 2
            for wi, (w, dr) in enumerate(ws):
                tw = d.textlength(w, font=f); cov, bite = impression(w, size, x, y, anchor="lm", font=f, seed=seed + ri * 13 + wi)
                blk = lino_block(x - 22, y - size * 0.62, x + tw + 22, y + size * 0.55, seed=seed + 7 * wi + ri) if dr else None
                self.items.append(dict(w=w, cov=cov, bite=bite, dr=dr, blk=blk, box=(x, y - size * 0.6, x + tw, y + size * 0.6)))
                x += tw + sp
    def render(self, times, t, base=None, extra=None):
        """times: one onset per word (shot time); a word inks in over 0.12 s from its onset"""
        covs = []; layers = []
        for it, tw in zip(self.items, times):
            k = float(np.clip((t - tw) / 0.12, 0, 1))
            if k <= 0: continue
            if it["blk"] is not None: layers.append((it["blk"] * 0.9 * k, it["dr"]))
            covs.append((it["cov"] * k, it["bite"] * k, INK))
        im = base.copy() if base is not None else press_paper([])
        if layers: im = drum_over(im, layers, seed=9)
        if covs:
            a = np.asarray(im, np.float32)
            for cov, bite, col in covs:
                a = a * (1 - 0.18 * bite[..., None]); a = a * (1 - cov[..., None] * (1 - np.array(col, np.float32) / 255))
            im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        return im


# ---- v3 (14 Dec): Adobe Firefly linocut prints (Sam: "use adobe for creating pictures"), flattened to ink + drum coverage
FFDIR = os.environ.get("FFDIR", "/mnt/project-files/wcl_film/ch6/adobe/")
_FF = {}
def ff_layers(name, edge=40):
    """a Firefly print photographed on paper -> (ink, pink, yellow) coverages 1920x1080; the paper and its light falloff dropped"""
    if name in _FF: return _FF[name]
    from scipy.ndimage import grey_closing, zoom
    a = np.asarray(Image.open(FFDIR + name).convert("RGB").resize((W, H)), np.float32)
    L = a.mean(2); r, g, b = a[..., 0], a[..., 1], a[..., 2]
    pap = zoom(gaussian_filter(grey_closing(L[::8, ::8], size=(15, 15)), 6), 8, order=1)[:H, :W]
    pink = np.clip(((r - g) - 60) / 60, 0, 1) * (b > g)
    yel = np.clip(((r + g) / 2 - b - 70) / 50, 0, 1) * (np.abs(r - g) < 60)
    ink = np.clip(np.clip((pap - L - 18) / (pap - 58), 0, 1) * 1.15, 0, 1) * (1 - np.maximum(pink, yel))
    m = np.zeros((H, W), np.float32); m[edge:-edge, edge:-edge] = 1; m = gaussian_filter(m, edge / 3)
    _FF[name] = tuple((x * m).astype(np.float32) for x in (ink, pink, yel)); return _FF[name]
def ff_place(name, s, c0, c, edge=40):
    """scale the print by s about its point c0 and set that point at c (frame pixels)"""
    out = []
    for x in ff_layers(name, edge):
        im = Image.fromarray((x * 255).astype(np.uint8)).transform((W, H), Image.AFFINE, (1 / s, 0, c0[0] - c[0] / s, 0, 1 / s, c0[1] - c[1] / s), resample=Image.BICUBIC)
        out.append(np.asarray(im, np.float32) / 255)
    return out
def ff_pt(p, s, c0, c): return (c0 and ((p[0] - c0[0]) * s + c[0], (p[1] - c0[1]) * s + c[1]))
LENS = None
def lens_layers():
    global LENS
    if LENS is None: LENS = ff_place("ch6_lens_v3.png", 0.6, (1420, 540), (1635, 470))
    return LENS


# ---- v3b (14 Dec, Sam picked "Grade + riso accents"): modern stock clips and photos take ONE print-paper grade, so they sit in
#      the film's palette (blacks = the riso key ink, whites = the paper, the clip's own colour kept at half strength). A grade, not an effect.
def paper_grade(im, chroma=0.5):
    a = np.asarray(im, np.float32); g = a.mean(2, keepdims=True); gn = np.clip((g - 6) / 240, 0, 1) ** 0.95
    ink = np.array(INK, np.float32); pap = np.array(PAPER, np.float32)
    return Image.fromarray((ink + (pap - ink) * gn + chroma * (a - g)).clip(0, 255).astype(np.uint8))
_footage0 = footage
def footage(clip, start, dur, *a, **k):
    f_ = _footage0(clip, start, dur, *a, **k); return lambda t, d: paper_grade(f_(t, d))
def cite_card(im, box, u, lines, under=None, drum="pink", seed=2):
    """a citation printed on a cream card laid over the footage (ink type), with a riso drum bar under the name"""
    if u <= 0: return im
    x0, y0, x1, y1 = box; a = np.asarray(im, np.float32).copy()
    card = np.array(PAPER, np.float32) * (0.95 + 0.06 * T.PAPER_TEX[y0:y1, x0:x1, None])
    a[y0:y1, x0:x1] = a[y0:y1, x0:x1] * (1 - u) + card * u
    im = Image.fromarray(a.clip(0, 255).astype(np.uint8)); dd = ImageDraw.Draw(im)
    col = tuple(int(c * u + 238 * (1 - u)) for c in INK)
    for txt, (x, y), fnt in lines: dd.text((x, y), txt, font=fnt, fill=col)
    if under: im = drum_over(im, [(box_cov(*under[0]) * 0.85 * min(1.0, under[1]), drum)], seed=seed)
    return im


# ---- v3c (14 Dec, Sam picked "Yes, prints on dark"): the film's look (ch1-4) is prints laid on the dark grainy ground. Photos,
#      footage and cream sheets now sit as straight prints with a margin on that ground; full-frame cream stays only for the
#      ch5 counters (S36) and the fold diagram (S39, S40, S50). Measured: ch1-4 dark 25-49%, ch6 v2 20%.
ON_DARK = {2, 3, 4, 5, 6, 7, 8, 10, 12, 13, 14, 15, 22, 23, 24, 25, 27, 29, 30, 33, 34, 38, 41, 42, 43, 44, 45, 46, 51, 52, 55}
PHOTO_ON_DARK = {2, 5, 6, 7, 8, 12, 13, 33, 41, 43, 44, 45, 46, 52}          # real photographs/footage get a thin print border
_GROUND = [None]
def on_dark(im, border, s=0.80):
    if _GROUND[0] is None:
        _GROUND[0] = np.asarray(T._ground(), np.float32)
        yy, xx = np.mgrid[:H, :W]; v = 1 - 0.28 * (((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)   # a soft lamp falloff, as in ch4
        _GROUND[0] = _GROUND[0] * np.clip(v, 0.6, 1)[..., None]
        w, h = int(W * s), int(H * s); x0, y0 = (W - w) // 2, (H - h) // 2 - 6
        sh = np.zeros((H, W), np.float32); sh[y0 + 14:y0 + h + 22, x0 + 8:x0 + w + 16] = 1; sh = gaussian_filter(sh, 16)
        _GROUND[0] = _GROUND[0] * (1 - 0.55 * sh)[..., None]                 # the print's shadow, made once (speed)
    w, h = int(W * s), int(H * s); x0, y0 = (W - w) // 2, (H - h) // 2 - 6
    g = _GROUND[0].copy()
    pic = np.asarray(im.resize((w, h), Image.BILINEAR), np.float32)
    if border:
        b = 12; pap = np.array(PAPER, np.float32) * (0.95 + 0.05 * T.PAPER_TEX[y0 - b:y0 + h + b, x0 - b:x0 + w + b, None])
        g[y0 - b:y0 + h + b, x0 - b:x0 + w + b] = pap
    g[y0:y0 + h, x0:x0 + w] = pic
    return Image.fromarray(g.clip(0, 255).astype(np.uint8))
_run_seg0 = run_seg
def run_seg(i, t0, t1, kind, render, *a, **k):
    if i in ON_DARK:
        r0 = render; bd = i in PHOTO_ON_DARK
        render = lambda t, d, r0=r0, bd=bd: on_dark(r0(t, d), bd)
    return _run_seg0(i, t0, t1, kind, render, *a, **k)

# ================================================================ shot times (beat sheet v1: S00 card + S01-S55)
FIRST = ["f6a-01", "f6a-02", "f6a-03", "f6a-04", "f6a-05", "f6a-06", "f6a-07", "f6a-08", "f6a-09", "f6a-10", "f6a-11", "f6a-12",
         "f6a-14", "f6a-16", "f6a-17", "f6a-18", "f6a-19", "f6a-20", "f6a-21", "f6a-22", "f6a-23", "f6a-24", "f6a-24b", "f6a-25",
         "f6a-26", "f6a-28", None, "f6a-29", "f6a-30", "f6a-32", "f6a-33", "f6a-34", "f6b-01", "f6b-03", "f6b-04", "f6b-05", "f6b-06",
         "f6b-07", "f6b-08", "f6b-09", "f6b-10", "f6b-11", "f6b-12", "f6b-13", "f6b-14", "f6b-15", "f6b-16", "f6b-17", "f6b-18",
         "f6b-19", "f6b-20", "f6b-21", "f6b-22", "f6b-23", "f6b-24"]
def _start(k, lid):
    if lid is None: return fr(wt("and", LS["f6a-28"]) - 0.3)                      # S27 begins on "And Dalton's own descriptions" (v2 line E)
    return c(lid)
B = [0.0, O4] + [_start(k, l) for k, l in enumerate(FIRST[1:], 2)] + [END]
B[22] = fr(LS["f6a-24"] - 0.5)
B[25] = fr(LS["f6a-26"] + 0.6)                                                     # v2: DEUTERANOPE (said last in S24) holds ~1.2 s                                                     # S22: the black breath sits in the planned pause
CUT[:] = B
assert len(B) == 57 and all(b1 > b0 for b0, b1 in zip(B, B[1:])), B

def W_(word, i, end=False):                                                       # a word's time inside shot i
    v = wt(word, CUT[i], end) - CUT[i]
    if not (0 <= v <= CUT[i + 1] - CUT[i] - 0.3): print(f"WARN W_ {word!r} in S{i}: {v:.2f} s of {CUT[i + 1] - CUT[i]:.2f}", file=sys.stderr)
    return v

# ================================================================ camera helpers for ch6 (a move whose centre travels)
def vmap(x, y, cx, cy, sc): return ((x - cx) * sc + W / 2, (y - cy) * sc + H / 2)
def zmap(x, y, fx, fy, sc): return (fx + (x - fx) * sc, fy + (y - fy) * sc)          # for zoom_to (its focus stays put)
def view(plate, t, d, a, b):
    """camera from a=(cx, cy, sc) to b over the whole shot (eased)"""
    u = ease(t / max(d, 0.1)); return cam(plate, a[2] + (b[2] - a[2]) * u, a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u)

def karyo_plate():
    """the real karyotype (NHGRI, PD) on its own pale ground, with room round it for the camera; returns plate, X centre, Y box"""
    ka = page(KARYO); KW, KH = ka.size; kf = fit(ka, h=1040)
    bg = tuple(int(v) for v in np.median(np.asarray(kf)[:30, :30].reshape(-1, 3), 0))
    P = Image.new("RGB", (W + 240, H + 240), bg); ox = (W - kf.width) // 2; P.paste(kf, (ox, 20))
    s = kf.width / KW
    X = (ox + 0.919 * KW * s, 20 + 0.86 * KH * s)                                     # the X: bottom right, the larger one
    Yb = (int(ox + 0.933 * KW * s), int(20 + 0.822 * KH * s), int(ox + 0.952 * KW * s), int(20 + 0.882 * KH * s))
    Xb = (int(ox + 0.902 * KW * s), int(20 + 0.805 * KH * s), int(ox + 0.931 * KW * s), int(20 + 0.905 * KH * s))
    return P, X, Yb, Xb
KP, XC, YBOX, XBOX = karyo_plate()

# ================================================================ v4 (Sam, 13 Dec: the bench/type-frame frames "seem very cheap"; removed):
# the letterpress beats are ink pressed into cream paper only, marked with the film's cobalt pencil
_BIG = woodfont(330)
def sheet(items, t, seed=4):
    """items: (text, size, x, y, t_in, colour, font, damage) printed in when t passes t_in; damage: (dx, dy, r) a bite out of the letter"""
    covs = []
    for text, size, x, y, t_in, col, font, dmg in items:
        if t < t_in: continue
        c_, b_ = impression(text, size, x, y, anchor="lm" if size == 58 else "mm", font=font or (_BIG if size == 330 else woodfont(size)), k=ease((t - t_in) / 0.15), seed=seed + len(covs))
        if dmg:
            dx, dy, r = dmg; hole = np.clip(1 - np.hypot(XX_ - x - dx, YY_ - y - dy) / r, 0, 1) ** 0.4
            rng = np.random.default_rng(9); hole = np.clip(hole + gaussian_filter(rng.normal(0, 0.6, (H, W)), 4) * 0.5 * (hole > 0.05), 0, 1)
            c_ = c_ * (1 - hole); b_ = b_ * (1 - hole)
        covs.append((c_, b_, col))
    return press_paper(covs or [(np.zeros((H, W)), np.zeros((H, W)), INK)])
def boxes(im):
    """three hand-ruled pencil boxes down the sheet's left margin (the checks to be ticked)"""
    for y in (380, 520, 660):
        im = pencil_path(im, [(250, y - 34), (312, y - 36), (314, y + 30), (248, y + 32), (250, y - 38)], 1.0, width=4)
    return im
def drum_over(im, layers, seed=5):
    """v6 (gate D20): lay riso drum colour onto a finished frame, multiplied like a second pass through the press.
    layers: [(coverage HxW 0..1, drum name)]"""
    a = np.asarray(im, np.float32).copy(); n = gaussian_filter(np.random.default_rng(seed).normal(0, 1, (H, W)), 1.6)
    for cov, dr in layers:
        tt = np.array(T.RISO[dr], np.float32) / 255; c = np.clip(cov * (0.9 + 0.12 * n), 0, 1)
        a *= 1 - c[..., None] * (1 - tt)[None, None, :]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))
def disc_cov(x, y, r, soft=1.2):
    return gaussian_filter((np.hypot(XX_ - x, YY_ - y) <= r).astype(np.float32), soft)
def box_cov(x0, y0, x1, y1, soft=1.2):
    m = np.zeros((H, W), np.float32); m[int(y0):int(y1), int(x0):int(x1)] = 1; return gaussian_filter(m, soft)
def chk_wash(im, n, k_=None):
    """v6: the checks sheet gets its drums: an aqua disc under the pink '?', and an aqua highlight band on the newest check"""
    ink, pk, _ = lens_layers(); k = 1.0 if k_ is None else k_                 # v3: the Firefly linocut lens + vial replaces the pink '?' disc
    L = [(pk * 0.95 * k, "pink")]
    if n > 0:
        y = (380, 520, 660)[n - 1]; L.append((box_cov(330, y - 46, 1365, y + 46) * 0.8, "aqua"))
    a = np.asarray(im, np.float32) * (1 - (ink * 0.92 * k)[..., None] * (1 - np.array(INK, np.float32) / 255))
    return drum_over(Image.fromarray(a.clip(0, 255).astype(np.uint8)), L, seed=10 + n)
def pencil_ring(im, x, y, rx, ry, u, seed=1, alpha=1.0):
    if u <= 0 or alpha <= 0: return im
    o = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(o); rng = np.random.default_rng(seed)
    n = 80; th = np.linspace(-np.pi / 2, -np.pi / 2 + 2.1 * np.pi * u, n); jit = gaussian_filter(rng.normal(0, 4, n), 3)
    pts = [(x + (rx + j) * np.cos(a), y + (ry + j) * np.sin(a)) for a, j in zip(th, jit)]
    d.line(pts, fill=T.COBALT + (int(235 * alpha),), width=6, joint="curve")
    im = im.convert("RGBA"); im.alpha_composite(o); return im.convert("RGB")
def pencil_tick(im, x, y, u, seed=2):
    if u <= 0: return im
    d = ImageDraw.Draw(im); a, b, c = (x, y), (x + 22, y + 26), (x + 70, y - 40)
    if u < 0.4: d.line((a, (a[0] + (b[0] - a[0]) * u / 0.4, a[1] + (b[1] - a[1]) * u / 0.4)), fill=T.COBALT, width=7)
    else: d.line((a, b, (b[0] + (c[0] - b[0]) * (u - 0.4) / 0.6, b[1] + (c[1] - b[1]) * (u - 0.4) / 0.6)), fill=T.COBALT, width=7, joint="curve")
    return im

# ---------------------------------------------------------------- v5 kit (Sam, 13 Dec: "We can do 1 to 5 if that goes with our current style")
HANDF = os.path.join(os.path.dirname(T.FONT["serif"]), "caveat-latin-600-normal.woff")
def hfont(s): return ImageFont.truetype(HANDF, s)
def pencil_write(im, text, x, y, size, u, col=None, anchor="lm", rot=0.0, alpha=0.92, halo=False):
    """handwriting in the film's cobalt pencil, written on left to right as u goes 0 -> 1 (a real mark-up of a real page)"""
    if u <= 0: return im
    col = col or T.COBALT; f_ = hfont(size); tw = int(f_.getlength(text)) + 20; th = int(size * 1.5)
    lay = Image.new("L", (tw, th), 0); ImageDraw.Draw(lay).text((10, th // 2), text, font=f_, fill=255, anchor="lm")
    a = np.asarray(lay, np.float32) / 255
    rng = np.random.default_rng(len(text)); a *= np.clip(0.78 + 0.3 * gaussian_filter(rng.normal(0, 1, a.shape), 0.7), 0, 1)   # graphite grain
    a[:, int(tw * min(1, u)):] = 0
    lay = Image.fromarray((a * 255 * alpha).astype(np.uint8))
    if rot: lay = lay.rotate(rot, resample=Image.BICUBIC, expand=True)
    ox = x if anchor[0] == "l" else x - lay.width // 2 if anchor[0] == "m" else x - lay.width
    oy = y - lay.height // 2
    im = im.copy()
    if halo:                                                                              # written over dense type: the paper is rubbed clean round the words
        hl = lay.filter(ImageFilter.MaxFilter(15)).filter(ImageFilter.GaussianBlur(9)); hl = hl.point(lambda v: int(min(255, v * 1.6) * 0.82))
        im.paste(Image.new("RGB", lay.size, (232, 220, 196)), (int(ox), int(oy)), hl)
    im.paste(Image.new("RGB", lay.size, col), (int(ox), int(oy)), lay); return im
def pencil_path(im, pts, u, col=None, width=6):
    """a hand-drawn pencil stroke along pts, drawn on as u goes 0 -> 1"""
    if u <= 0 or len(pts) < 2: return im
    col = col or T.COBALT; pts = np.asarray(pts, np.float32); seg = np.hypot(*np.diff(pts, axis=0).T); L = seg.sum() * min(1, u)
    out = [tuple(pts[0])]; acc = 0
    for (a_, b_), s_ in zip(zip(pts[:-1], pts[1:]), seg):
        if acc + s_ >= L: f = (L - acc) / max(s_, 1e-6); out.append(tuple(a_ + (b_ - a_) * f)); break
        out.append(tuple(b_)); acc += s_
    im = im.copy(); ImageDraw.Draw(im).line(out, fill=col, width=width, joint="curve"); return im
def arc_pts(x0, y0, x1, y1, lift, n=40, seed=0):
    rng = np.random.default_rng(seed); jit = gaussian_filter(rng.normal(0, 1.5, n), 3)
    s_ = np.linspace(0, 1, n); return [(x0 + (x1 - x0) * v, y0 + (y1 - y0) * v - lift * 4 * v * (1 - v) + j) for v, j in zip(s_, jit)]
def traced(frame, wash=None):
    """1. traced footage (rotoscope): the real clip redrawn as ink lines and hatching on the cream paper, on twos.
    The footage stays real underneath (its lines come from it); only the surface is the film's print look."""
    a = np.asarray(frame, np.float32); g = a.mean(-1).astype(np.uint8)
    g = cv2.bilateralFilter(cv2.GaussianBlur(g, (0, 0), 2.2), 9, 50, 9)
    e8 = cv2.Canny(g, 22, 60)                                                            # v6: drop short edge bits, which read as floating specks on twos
    n_, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(e8, np.ones((3, 3), np.uint8)), 8)
    keep = np.zeros(n_, bool); keep[1:] = st[1:, cv2.CC_STAT_AREA] >= 160; e8 = (keep[lab] & (e8 > 0)).astype(np.float32)
    ed = np.clip(gaussian_filter(cv2.dilate(e8, np.ones((3, 3), np.uint8)), 1.0) * 1.5, 0, 1)
    dark = np.clip((150 - cv2.GaussianBlur(g, (0, 0), 5).astype(np.float32)) / 110, 0, 1)
    hatch1 = (((XX_ + YY_) % 11) < 2).astype(np.float32); hatch2 = (((XX_ - YY_) % 11) < 2).astype(np.float32)
    hat = hatch1 * (dark > 0.35) + hatch2 * (dark > 0.7); hat = gaussian_filter(hat, 0.6) * 0.45
    paper = np.array(PAPER, np.float32) * (0.94 + 0.08 * T.PAPER_TEX[..., None])
    lum = cv2.GaussianBlur(a.mean(-1), (0, 0), 1.2) / 255
    tone = np.clip((lum - 0.1) / 0.8, 0, 1) ** 0.9                                          # the clip itself, printed in one ink so it stays readable
    out = paper * (0.42 + 0.58 * tone[..., None]) + np.array(INK, np.float32) * (0.58 * (1 - tone[..., None])) * 0.0
    if wash is not None:                                                                 # one drum, laid where the clip is mid-dark (multiply)
        tdr = np.array(T.RISO[wash], np.float32) / 255; gf = g.astype(np.float32)
        m = (0.3 * (gf < 160)).astype(np.float32); m = gaussian_filter(m, 1.2)[..., None]   # two flat tones, like a hand wash
        out = out * (1 - m * (1 - tdr))
    ink = np.clip(np.maximum(ed, hat), 0, 1)[..., None]
    out = out * (1 - ink) + np.array(INK, np.float32) * ink
    return Image.fromarray(out.clip(0, 255).astype(np.uint8))
def traced_footage(fv, wash=None):
    cache = {}
    def f(t, d):
        k = int(t * 15)                                                                  # on twos, like hand rotoscoping
        if k not in cache: cache.clear(); cache[k] = traced(fv(k / 15, d), wash)
        return cache[k]
    return f
def film_edges(P, x0, w, seed=3):
    """3. contact print: the photo's own frame printed with its film edges either side (sprocket holes, frame numbers)"""
    a = np.asarray(P, np.float32).copy(); base = np.array((26, 22, 20), np.float32)
    for xa, xb in ((x0 - 130, x0), (x0 + w, x0 + w + 130)):
        xa, xb = max(0, xa), min(W, xb); a[:, xa:xb] = base
    im = Image.fromarray(a.astype(np.uint8)); d_ = ImageDraw.Draw(im)
    for xa in (x0 - 92, x0 + w + 40):
        for y in range(18, H, 74): d_.rounded_rectangle((xa, y, xa + 52, y + 40), 7, fill=(214, 204, 186))
    f_ = ffont("mono", 26)
    for y, txt in ((300, "12"), (720, "12A")):
        lay = Image.new("L", (120, 40), 0); ImageDraw.Draw(lay).text((60, 20), txt, font=f_, fill=255, anchor="mm"); lay = lay.rotate(90, expand=True)
        im.paste(Image.new("RGB", lay.size, (232, 170, 60)), (x0 - 128, y), lay)
    return im
def grease_box(im, box, u, col=(200, 46, 52), seed=5):
    """3b. the editor's red grease pencil: a loose box drawn round the chosen frame"""
    if u <= 0: return im
    x0, y0, x1, y1 = box; rng = np.random.default_rng(seed)
    pts = [(x0, y0), (x1 + 6, y0 - 4), (x1, y1 + 5), (x0 - 5, y1), (x0 + 4, y0 - 8)]
    pts = [(x + rng.normal(0, 3), y + rng.normal(0, 3)) for x, y in pts]
    dense = []
    for a_, b_ in zip(pts[:-1], pts[1:]):
        for v in np.linspace(0, 1, 12, endpoint=False): dense.append((a_[0] + (b_[0] - a_[0]) * v, a_[1] + (b_[1] - a_[1]) * v))
    dense.append(pts[-1])
    return pencil_path(im, dense, u, col=col, width=11)

def build6():
    T.BAKE = False
    def tr(t, kind, dur=0.5, **o): TRANS[round(t * FPS)] = (kind, dur, o)
    # joins (rulebook T1-T4): hard cuts by default; five carries, each motivated
    tr(CUT[7], "iris", 0.5, at=(1180, 520), r0=60)       # the speck becomes the tweezer tip (the same small thing)
    tr(CUT[22], "black", 0.45)                            # the peak's black breath
    tr(CUT[33], "halftone", 0.6)                          # movement 6: the paper man breaks into dots before the geranium (v6: not a second black in a row)
    tr(CUT[51], "ink", 0.8, at=(960, 540))                # the print fades from its plate (the motif)
    tr(CUT[55], "black", 0.3)                             # the turn to chapter 7

    # ---- 0 chapter card
    run(0, "chapter_card", lambda t, d: T.CHAPTER_PRINT(6, "The speck", "LONDON · 1995", {k: ease((t - a) / 0.3) for k, a in {"aqua": 0.15, "pink": 0.9, "black": 2.0}.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter six The speck", "t_in": 1.0, "t_out": round(CUT[1] - CUT[0], 2), "box": [250, 330, 1760, 720], "anim": "print"})

    # ---- 1 the jar, FIND / READ printed in on the words (riso over the real 1749 engraving)
    jars = T.grade(Image.open(JARS).convert("RGB")); jars = fit(jars, h=1000)
    JP = T._ground().copy(); JP.paste(jars, ((W - jars.width) // 2 - 260, 40))
    JP1 = JP.copy(); ca = np.asarray(JP1, np.float32); sh = np.zeros((H, W), np.float32); sh[318:778, 1152:1712] = 1; sh = gaussian_filter(sh, 10)
    ca *= (1 - 0.55 * sh)[..., None]; ca[300:760, 1140:1700] = np.array(PAPER, np.float32) * (0.93 + 0.09 * T.PAPER_TEX[300:760, 1140:1700, None])
    JP1 = Image.fromarray(ca.clip(0, 255).astype(np.uint8))                              # v2: the words print on a cream sheet, not on the dark
    tf, trd = W_("find", 1), W_("read", 1)
    def f1(t, d):
        im = lamp(zoom_to(JP1, t, d, 1.0, 1.06, 960, 540), t, d, 300, 900, 300)
        a = np.zeros((H, W)); b = np.zeros((H, W))
        if t > tf: a = impression("FIND", 150, 1420, 430, k=ease((t - tf) / 0.15))[0]
        if t > trd: b = impression("READ", 150, 1420, 640, k=ease((t - trd) / 0.15))[0]
        if t > tf:
            arr = np.asarray(im, np.float32)
            for cv_, dr in ((a, {"pink": 1.0}), (b, {"aqua": 1.0})):
                for k_, v in dr.items():
                    tt = np.array(T.RISO[k_], np.float32) / 255; arr = arr * (1 - (cv_ * v)[..., None] * (1 - tt)) + 0
            im = Image.fromarray(arr.clip(0, 255).astype(np.uint8))
            ar = np.asarray(im, np.float32); m = np.clip(a + b, 0, 1)[..., None]
            ar = ar * (1 - m * 0.0) + m * 0
            im = Image.fromarray(ar.astype(np.uint8))
        return im
    run(1, "collage", f1, move=PUSH(1.06), src="SPECIMEN JARS · ENGRAVING · 1749", scale="medium", extra={"real_share": 0.8})

    # ---- 2 Nathans 1986: a pipette loads a gel; the citation prints in on "Jeremy Nathans"
    f2v = footage(CLIP["gel"], 1.0, CUT[3] - CUT[2])
    tn = W_("jeremy", 2); tcp = W_("cone", 2)
    def f2(t, d):
        im = f2v(t, d)
        if t > tn:
            u = ease((t - tn) / 0.35); fs_, fm_ = ffont("serif", 58), ffont("mono", 34)
            und = ((150, 940, 150 + 640 * min(1.0, (t - tcp) / 0.6), 958), 1.0) if t > tcp else None
            im = cite_card(im, (100, 740, 1000, 990), u, [("Nathans, Thomas & Hogness", (150, 770), fs_), ("SCIENCE · 11 APRIL 1986", (150, 865), fm_)], und, "pink", 21)
        return im
    run(2, "footage", f2, move=LOCKM, src="LOADING A GEL · TODAY · PEXELS", scale="close", extra={"real_share": 0.9})

    # ---- 3 the X chromosome: the camera travels from the whole karyotype to the X; two neighbouring bands light L and M
    tsb, trm = W_("side", 3), W_("remember", 3)
    def f3(t, d):
        u = ease(t / d); cx, cy, sc = 960 + (XC[0] - 960) * u, 540 + (XC[1] - 540) * u, 1.0 + 2.2 * u
        im = cam(KP, sc, cx, cy)
        u1 = ease((t - tsb) / 0.4)
        if u1 > 0:
            gx, gy = vmap(XC[0] - 4, XC[1] + 34, cx, cy, sc)                        # Xq28, near the end of the long arm
            im = disc_print(im, gx - 34, gy, 30, L_D, k=u1 * 0.9); im = disc_print(im, gx + 34, gy, 30, M_D, k=u1 * 0.9)
            mono_cap(im, "L", gx - 34, gy + 62, 30); mono_cap(im, "M", gx + 34, gy + 62, 30)
        if t > trm:
            e_ = ease((t - trm) / 0.5); a = np.asarray(im, np.float32); r = np.hypot(XX_ - W / 2, YY_ - H / 2) / 300
            a *= (1 - 0.5 * e_ + 0.5 * e_ * np.exp(-r * r * 1.5))[..., None]; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        return im
    run(3, "object", f3, move=PUSH(3.2), src="HUMAN CHROMOSOMES · NHGRI · TODAY", scale="close", extra={"real_share": 0.85})

    # ---- 4 (v5, mark-up of a real document): we stay on the real chromosome where shot 3 ended; on "changes" the cobalt pencil
    #      circles the L and M pair and draws an arrow out; on "red-green" it writes the result in the margin of the plate
    tch, trg = W_("changes", 4), W_("red", 4)
    def f4(t, d):
        sc = 3.2 + 0.4 * ease(t / d); cx, cy = XC[0] + 50 * ease(t / d), XC[1] - 30 * ease(t / d)   # v6: a real push in (gate D22: thin pencil alone reads idle)
        im = cam(KP, sc, cx, cy)
        gx, gy = vmap(XC[0] - 4, XC[1] + 34, cx, cy, sc)
        im = disc_print(im, gx - 34, gy, 30, L_D, k=0.9); im = disc_print(im, gx + 34, gy, 30, M_D, k=0.9)
        mono_cap(im, "L", gx - 34, gy + 62, 30); mono_cap(im, "M", gx + 34, gy + 62, 30)
        a = np.asarray(im, np.float32); r = np.hypot(XX_ - W / 2, YY_ - H / 2) / 420
        im = Image.fromarray((a * (0.72 + 0.28 * np.exp(-r * r * 1.5))[..., None]).clip(0, 255).astype(np.uint8))
        if t > tch:
            u = ease((t - tch) / 0.6)
            im = pencil_ring(im, gx, gy + 14, 110, 72, u, seed=6)
            im = pencil_path(im, arc_pts(gx + 120, gy - 30, gx + 380, gy - 200, 40, seed=2), ease((t - tch - 0.5) / 0.5))
        if t > trg:
            im = pencil_write(im, "red-green", gx + 400, gy - 250, 92, ease((t - trg) / 0.5))
            im = pencil_write(im, "colour blindness", gx + 400, gy - 160, 92, ease((t - trg - 0.45) / 0.7))
        return im
    run(4, "object", f4, move=PUSH(1.12), src="HUMAN CHROMOSOMES · NHGRI · TODAY", scale="close", extra={"real_share": 0.85, "new_move": "mark-up: cobalt pencil notes on a real document"})

    # ---- 5 Hunt 1995: a gloved hand at a pipette; the citation; London and Cambridge ring on an inked England
    f5v = footage(CLIP["hand"], 0.5, CUT[6] - CUT[5])
    th = W_("hunt", 5); tl_ = W_("london", 5)
    def f5(t, d):
        im = f5v(t, d)
        if t > tl_:
            u = ease((t - tl_) / 0.4); a = np.asarray(im, np.float32); a[:, 1250:] = a[:, 1250:] * (1 - u) + np.array(PAPER, np.float32) * (0.95 + 0.06 * T.PAPER_TEX[:, 1250:, None]) * u; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
            dd = ImageDraw.Draw(im)
            for (y, nm, tw) in ((330, "LONDON", tl_), (410, "CAMBRIDGE", W_("cambridge", 5))):
                if t > tw:
                    f_ = ffont("mono", 40); w_ = dd.textlength(nm, font=f_); e_ = ease((t - tw) / 0.25)
                    dd.rounded_rectangle((1500, y, 1500 + w_ + 40, y + 60), 6, fill=tuple(int(v * e_ + 20 * (1 - e_)) for v in T.CREAM)); dd.text((1520, y + 9), nm, font=f_, fill=INK)
        if t > th:
            u = ease((t - th) / 0.35); tdh = W_("david", 5)
            und = ((130, 870, 130 + 120 * min(1.0, (t - tdh) / 0.4), 886), 1.0) if t > tdh else None
            im = cite_card(im, (80, 760, 1150, 1000), u, [("Hunt, Dulai, Bowmaker & Mollon", (130, 790), ffont("serif", 56)), ("SCIENCE · 17 FEBRUARY 1995", (130, 900), ffont("mono", 34))], und, "aqua", 51)
        return im
    run(5, "footage", f5, move=LOCKM, src="A PIPETTE IN A CLEAN CABINET · TODAY · PEXELS", scale="medium", extra={"real_share": 0.85})

    # ---- 6 the speck beside a grain of rice; a 1 mm bar inks across on "a millimetre"
    rice = T.grade(Image.open(RICE).convert("RGB")); rice = rice.resize((2600, int(rice.height * 2600 / rice.width)), Image.LANCZOS)
    RP = paper_grade(rice.crop((300, 250, 300 + W, 250 + H)), 0.6)
    tsp, tmm = W_("speck", 6), W_("millimetre", 6)
    MMPX = 40                                                                           # 1 mm in plate px (a grain here is ~7 mm, ~240 px)
    def f6(t, d):
        P = RP
        if t > tsp:
            u = ease((t - tsp) / 0.3); a = np.asarray(RP, np.float32).copy(); rr = np.hypot(XX_ - 1180, YY_ - 520)
            sp = np.clip(MMPX * 0.42 - rr, 0, 1) * u * 0.95; sp = np.maximum(sp, gaussian_filter(sp, 2) * 0.8)
            a = a * (1 - sp[..., None]) + sp[..., None] * np.array((96, 60, 40)); P = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        sc = 1.0 + 1.3 * ease(t / d); im = zoom_to(P, t, d, 1.0, 2.3, 1180, 520)
        if t > tmm:
            u = ease((t - tmm) / 0.5); dd = ImageDraw.Draw(im); x0, y0 = zmap(1180 - MMPX / 2, 520 + 40, 1180, 520, sc); x1, _ = zmap(1180 + MMPX / 2, 520, 1180, 520, sc)
            dd.line((x0, y0, x0 + (x1 - x0) * u, y0), fill=T.COBALT, width=6); dd.line((x0, y0 - 12, x0, y0 + 12), fill=T.COBALT, width=5)
            if u >= 1: dd.line((x1, y0 - 12, x1, y0 + 12), fill=T.COBALT, width=5); dd.text(((x0 + x1) / 2, y0 + 40), "1 mm", font=ffont("mono", 34), fill=T.COBALT, anchor="mm")
        return im
    run(6, "object", f6, move=PUSH(2.3), src="RICE, CLOSE UP · TODAY · UNSPLASH", scale="close", extra={"real_share": 0.9})

    # ---- 7 tweezers: slow push to the tip, focus pulls from the dish to the tip
    tw_ = T.grade(Image.open(TWEEZ).convert("RGB")); tw_ = fit(tw_, w=W + 200); TP = paper_grade(tw_.crop((100, (tw_.height - H) // 2, 100 + W, (tw_.height - H) // 2 + H)))
    def f7(t, d):
        im = zoom_to(TP, t, d, 1.0, 1.25, 1160, 300); a = np.asarray(im, np.float32)
        u = ease(t / d); bl = cv2.GaussianBlur(a, (0, 0), 6); r = np.hypot(XX_ - 1160, YY_ - 300) / 500
        m = np.clip(r * u, 0, 1)[..., None]; return Image.fromarray((a * (1 - m) + bl * m).clip(0, 255).astype(np.uint8))
    run(7, "object", f7, move=PUSH(1.25), src="TWEEZERS AND A DISH · TODAY · NCI / UNSPLASH", scale="close", extra={"real_share": 0.95})

    # ---- 8 copied, then copied the copies: the copying machine (real footage) and doubling numerals
    clip8 = CLIP["cycler"] if have(CLIP["cycler"]) else CLIP["robot"]
    f8v = footage(clip8, 2.0, CUT[9] - CUT[8]); tcc = W_("copies", 8); tmi = W_("millions", 8)
    NUMS = ["1", "2", "4", "8", "16", "32", "64", "128", "256", "512"]
    def f8(t, d):
        im = f8v(t, d)
        if t > tcc:
            k = min(len(NUMS) - 1, int((t - tcc) / 0.28)); a = np.asarray(im, np.float32); u8 = ease((t - tcc) / 0.3)
            a[:, :760] = a[:, :760] * (1 - u8) + np.array(PAPER, np.float32) * (0.95 + 0.06 * T.PAPER_TEX[:, :760, None]) * u8; im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
            if t > tmi: im = drum_over(im, [(lino_block(80, 450, 680, 630, seed=8) * 0.85 * ease((t - tmi) / 0.3), "pink")], seed=8)
            dd = ImageDraw.Draw(im); y = 540
            txt = "MILLIONS" if t > tmi else NUMS[k]; sz = 130 if t > tmi else 220
            dd.text((380, y), txt, font=woodfont(sz), fill=INK, anchor="mm")
        return im
    run(8, "footage", f8, move=LOCKM, src="A PIPETTING MACHINE · TODAY · PEXELS", scale="medium", extra={"real_share": 0.8})

    # ---- 9 the long book: the real 1755 dictionary; one line lifts off and is copied again and again (riso print run)
    P90 = jpage("0090", 1060); tline = W_("line", 9)
    PG9 = T._ground().copy(); PG9.paste(P90, ((W - P90.width) // 2, 10))
    STRIP = riso_line("LYRE.  n.s. [lyra, Latin.]  A harp.")
    def f9(t, d):
        if t < tline + 0.1:
            im = lamp(zoom_to(PG9, t, tline + 0.3, 1.0, 1.25, 960, 520), t, d, 600, 1100, 300)
            return im
        return copy_stack(STRIP, 14, t - tline - 0.1, at=(960, 600))
    run(9, "document", f9, move=PUSH(1.25), src="JOHNSON · A DICTIONARY OF THE ENGLISH LANGUAGE · 1755", scale="medium", extra={"real_share": 0.6, "new_move": "a line lifted off a real page and riso-copied into a stack"})

    CHECKS = [("1  FROM INSIDE THE EYE", 380), ("2  SAME RESULT, EVERY RUN", 520), ("3  AN ABSENCE IS HARD TO FAKE", 660)]
    def checks(t, n_done, t_new, q=True):
        it = [("THE SCEPTIC'S CHECKS", 44, 760, 200, 0.0, INK, ffont("mono", 44), None)]
        # v3: no '?' any more; the Firefly lens (chk_wash) stands for the sceptic's question
        for k_, (txt, y) in enumerate(CHECKS[:n_done]):
            it.append((txt, 58, 360, y, -1.0 if k_ < n_done - 1 else t_new, INK, ffont("serif", 58), None))
        for k_ in range(len(it)): it[k_] = (it[k_][0], it[k_][1], it[k_][2] if it[k_][1] != 58 else it[k_][2], it[k_][3], it[k_][4], it[k_][5], it[k_][6], it[k_][7])
        return it
    # ---- 10 the sceptic: a printed sheet, THE SCEPTIC'S CHECKS; a big pink '?' presses in on "question"
    tq = W_("question", 10)
    run(10, "reconstruction", lit(lambda t, d: chk_wash(boxes(sheet(checks(t, 0, tq), t)), 0, ease((t - tq + 0.1) / 0.25)), push=0.015, drift=(70, 16)), move=MOVE_V["drift"], src="ILLUSTRATION", scale="wide", extra={"real_share": 0.0, "keep_tab": True, "ai": "Adobe Firefly"})

    # ---- 11 Galton's fingerprint drifts in toward the speck and stops short
    GP = galton_print(420)
    def f11(t, d):
        sc = K.Scene(T._ground()); u = ease(t / (d * 0.8))
        dot = Image.new("RGBA", (60, 60), (0, 0, 0, 0)); ImageDraw.Draw(dot).ellipse((20, 20, 40, 40), fill=(150, 104, 70))
        sc.add(dot, (1260, 560), z=1.0)
        sc.add(GP, (500 + 480 * u, 560 - 30 * u), z=0.94, lift=0.2)
        return sc.render(cam=(960, 560, 1.0 + 0.06 * u), lamp=(900, 300, 900, 0.40), t=t, focus=0.95, dof=3.0, dust=0.0)
    run(11, "document", f11, move=PUSH(1.06), src="GALTON · FINGER PRINTS · 1892", scale="medium", extra={"real_share": 0.85})

    # ---- 12 check one (v2, Sam 13 Dec: real footage plain, no redraw): a gowned, masked, gloved worker at clean tubes, then the checks sheet
    s12b = c("f6a-13"); f12v = footage(CLIP["gowned"], 0.6, s12b - CUT[12])
    segs(12, [s12b], [dict(kind="footage", render=lit(f12v, push=0.03, drift=(10, 0)), move=LOCKM, src="A CLEAN LAB · TODAY · MIXKIT", scale="medium", extra={"real_share": 1.0}),
                      dict(kind="reconstruction", render=lit(lambda t, d: pencil_tick(chk_wash(boxes(sheet(checks(t, 1, 0.1), t)), 1), 258, 380, ease((t - 0.35) / 0.4)), push=0.03, drift=(10, 0)), move=PUSH(1.03), src="ILLUSTRATION", scale="wide", extra={"keep_tab": True, "ai": "Adobe Firefly", "returns": "the checks sheet", "adds": "the next check, ticked and highlighted"})])

    # ---- 13 check two (v2): a gloved hand sets separate tubes in a rack (one piece per run), plain; then the sheet
    s13b = c("f6a-15"); f13v = footage(CLIP["rack"], 0.0, s13b - CUT[13])
    segs(13, [s13b], [dict(kind="footage", render=lit(f13v, push=0.03, drift=(-10, 0)), move=LOCKM, src="SEPARATE SAMPLES · TODAY · PEXELS", scale="close", extra={"real_share": 1.0}),
                      dict(kind="reconstruction", render=lit(lambda t, d: pencil_tick(pencil_tick(chk_wash(boxes(sheet(checks(t, 2, 0.1), t)), 2), 258, 380, 1.0), 258, 520, ease((t - 0.35) / 0.4)), push=0.03, drift=(10, 0)), move=PUSH(1.03), src="ILLUSTRATION", scale="wide", extra={"keep_tab": True, "ai": "Adobe Firefly", "returns": "the checks sheet", "adds": "the next check, ticked and highlighted"})])

    # ---- 14 check three (v2, Sam: layout poor + key line wanted): a clean key-line print. "CHECK 3" heads the sheet; the line
    #      prints word by word as said; ADD on a pink lino block with a real Galton fingerprint (the stray) pressed beside it;
    #      DELETE on an aqua block. No notes over type; everything is down 1.5 s before the cut.
    KW14 = ["stray", "dna", "can", "add", "a", "gene", "it", "can't", "easily", "delete", "one"]
    tk14 = []; tcur = CUT[14]
    for w_ in KW14: tcur = wt(w_, tcur); tk14.append(tcur - CUT[14]); tcur += 0.05
    K14 = KeyPrint([(["CHECK 3"], 250, 70), (["STRAY", "DNA", "CAN", ("ADD", "pink"), "A", "GENE."], 520, 100),
                    (["IT", "CAN'T", "EASILY", ("DELETE", "aqua"), "ONE."], 700, 100)], seed=140)
    GP14 = galton_print(230)
    tch = W_("check", 14)
    def f14(t, d):
        im = K14.render([tch] + tk14, t)
        if t > tk14[3] + 0.15:                                                          # the stray print lands just right of the line
            u = ease((t - tk14[3] - 0.15) / 0.35); sc_ = K.Scene(im)
            sc_.add(GP14, (1600, 920 - 20 * (1 - u)), z=0.98, lift=0.03 + 0.1 * (1 - u), alpha=min(1, u * 1.5))
            im = sc_.render(cam=(960, 540, 1.0), lamp=(700, 250, 950, 0.0), t=t, focus=0.98, dof=0.0, dust=0.0)
        return im
    run(14, "diagram", lit(f14, push=0.015, drift=(70, 16)), move=MOVE_V["drift"], src=None, scale="medium",
        extra={"real_share": 0.15, "new_move": "a key line printed in letterpress on lino-cut riso blocks, word by word as said",
               "returns": "the checks", "adds": "check 3 as a printed key line"})

    # ---- 15 an absence is hard to fake: the third check prints and is ticked
    KW15 = ["an", "absence", "is", "hard", "to", "fake"]; tk15 = []; tc_ = CUT[15]
    for w_ in KW15: tc_ = wt(w_, tc_); tk15.append(tc_ - CUT[15]); tc_ += 0.05
    K15 = KeyPrint([(["AN", ("ABSENCE", "pink"), "IS", "HARD", "TO", "FAKE."], 880, 74)], seed=150)
    run(15, "reconstruction", lit(lambda t, d: K15.render(tk15, t, base=pencil_tick(pencil_tick(pencil_tick(chk_wash(boxes(sheet(checks(t, 3, 0.1), t)), 3), 258, 380, 1.0), 258, 520, 1.0), 258, 660, ease((t - 0.4) / 0.4))), push=0.03, drift=(10, 0)),
        move=PUSH(1.03), src="ILLUSTRATION", scale="wide", extra={"keep_tab": True, "ai": "Adobe Firefly", "returns": "the checks sheet", "adds": "check 3, ticked and highlighted"})

    # ================================================================ movement 3: the long book (S16-S22)
    L88, R89, L90, R91 = jpage("0088", 980), jpage("0089", 980), jpage("0090", 980), jpage("0091", 980)
    SPB, (bx0, by0, bLw, bRw, bh) = spread(L90, R91)
    R91B = blank_m(R91)                                                                  # Dalton's M page: the type lifted off
    SPD, _ = spread(L90, R91B)
    SPD = running_head(SPD, (int(bx0 + bLw * 0.12), int(by0 + bh * 0.028), int(bx0 + bLw * 0.88), int(by0 + bh * 0.075)), "DALTON", 46)
    BARL = (bx0 + bLw * 0.045, by0 + bh * 0.93); BARM = (bx0 + bLw + bRw * 0.955, by0 + bh * 0.93)

    # ---- 16 open the long book: a real leaf turns from the K/L pages and settles on L | M
    tturn = 0.15
    def f16(t, d):
        u = ease((t - tturn) / 1.1)
        if u >= 1:
            return lamp(view(SPB, t - tturn - 1.1, d - tturn - 1.1, (960, 540, 1.0), (960, 520, 1.08)), t, d, 700, 1200, 260)
        g, (x0, y0, Lw, Rw, h) = spread(L88 if u < 0.5 else L90, R91)
        xc = x0 + Lw
        if u < 0.5:                                                                     # the right leaf (p. 89) lifts and narrows toward the gutter
            wl = max(2, int(R89.width * np.cos(np.pi * u))); leaf = R89.resize((wl, h)); sh = 1 - 0.35 * (u / 0.5)
            leaf = Image.fromarray((np.asarray(leaf, np.float32) * sh).astype(np.uint8)); g.paste(leaf, (xc, y0))
        else:                                                                           # its back (p. 90) opens to the left
            wl = max(2, int(L90.width * -np.cos(np.pi * u))); leaf = L90.resize((wl, h)); sh = 0.65 + 0.35 * ((u - 0.5) / 0.5)
            leaf = Image.fromarray((np.asarray(leaf, np.float32) * sh).astype(np.uint8)); g.paste(leaf, (xc - wl, y0))
        return lamp(g, t, d, 700, 1200, 260)
    run(16, "document", f16, move=PUSH(1.08), src="JOHNSON · A DICTIONARY OF THE ENGLISH LANGUAGE · 1755", scale="wide", extra={"real_share": 1.0, "new_move": "a real leaf of the through-object turns"})

    # ---- 17 a typical page: an L bar inks up the L margin, then an M bar up the M margin
    tl17, tm17 = W_("l", 17), W_("then", 17)
    def f17(t, d):
        im = lamp(view(SPB, t, d, (960, 520, 1.08), (960, 540, 1.12)), t, d, 900, 1100, 300)
        s_ = 1.08 + 0.04 * ease(t / d)
        for (bx, by), tt, dr, sd in ((BARL, tl17, L_D, 21), (BARM, tm17, M_D, 22)):
            if t > tt:
                x, y = vmap(bx, by, 960, 520 + 20 * ease(t / d), s_); im = margin_bar(im, x, y, 560 * s_ * ease((t - tt) / 0.7), dr, wpx=40, seed=sd)
        return im
    run(17, "document", f17, move=PUSH(1.12), src="JOHNSON · A DICTIONARY OF THE ENGLISH LANGUAGE · 1755", scale="wide", extra={"real_share": 0.7, "continues": True, "returns": "the long book's L|M spread", "adds": "the L and M bars ink up the margins"})

    # ---- 18 Dalton's page: the running head reads DALTON; the L bar shows up (the camera settles on the L page)
    tr18 = W_("l", 18)                                                                # v2 line D: "Dalton's sample. L shows up."
    PL = (bx0 + bLw * 0.5, 540)
    def f18(t, d):
        a_, b_ = (960, 540, 1.12), (PL[0] + 60, 420, 1.45)
        u = ease(t / d); cx, cy, sc = a_[0] + (b_[0] - a_[0]) * u, a_[1] + (b_[1] - a_[1]) * u, a_[2] + (b_[2] - a_[2]) * u
        im = lamp(cam(SPD, sc, cx, cy), t, d, 500, 900, 300)
        if t > tr18:
            x, y = vmap(*BARL, cx, cy, sc); im = margin_bar(im, x, y, 560 * sc * ease((t - tr18) / 0.7), L_D, wpx=40, seed=21)
        return im
    run(18, "reconstruction", f18, move=PUSH(1.45), src="RECONSTRUCTION", scale="medium", extra={"real_share": 0.6, "keep_tab": True})

    # ---- 19 and next to it, nothing: the camera eases right onto the blank M page and holds (breath)
    PR = (bx0 + bLw + bRw * 0.5, 540)
    def f19(t, d):
        u = ease(t / max(0.1, d - 2.0))
        cx, cy, sc = PL[0] + 60 + (PR[0] - PL[0] - 60) * u, 420 + 100 * u, 1.45 + 0.05 * u
        im = lamp(cam(SPD, sc, cx, cy), t, d, 900, 1300, 300, k=0.36)
        x, y = vmap(*BARL, cx, cy, sc); im = margin_bar(im, x, y, 560 * sc, L_D, wpx=40, seed=21)
        return im
    run(19, "reconstruction", f19, move={"kind": "pan", "scale": [1.45, 1.5], "shift_px": [int((PR[0] - PL[0]) * 1.45), 0], "rot": 0}, src="RECONSTRUCTION", scale="medium", extra={"real_share": 0.6, "keep_tab": True})

    # ---- 20 (v5, mark-up on the long book): the L|M spread of Dalton's page; on "ran fine" pencil ticks run down the L page's margin
    #      (each a good copy); on "never" the lamp crosses to the M page, where the pencil has nothing to mark
    trf = W_("ran", 20); tnv20 = W_("never", 20)
    def f20(t, d):
        un = ease((t - tnv20) / 1.2) if t > tnv20 else 0.0                       # v6: close on the L margin (not the wide spread of 17), then across to M
        cx = PL[0] - 80 + (PR[0] - PL[0] + 80) * un; cy = 430 + 60 * un; sc = 1.5 + 0.04 * ease(t / d)
        lx = 760 + 400 * un
        im = lamp(cam(SPD, sc, cx, cy), t, d, lx, 1100, 320, k=0.36)
        x, y = vmap(*BARL, cx, cy, sc); im = margin_bar(im, x, y, 560 * sc, L_D, wpx=40, seed=21)
        if t > trf:
            for j in range(7):
                u = ease((t - trf - j * 0.16) / 0.2)
                tx, ty = vmap(BARL[0] + 50, BARL[1] - 500 + j * 75, cx, cy, sc)
                im = pencil_path(im, [(tx, ty), (tx + 14, ty + 18), (tx + 46, ty - 26)], u, width=6)
        return im
    run(20, "reconstruction", f20, move={"kind": "pan", "scale": [1.5, 1.54], "shift_px": [int((PR[0] - PL[0] + 80) * 1.5), 0], "rot": 0}, src="RECONSTRUCTION", scale="close", extra={"real_share": 0.6, "keep_tab": True})

    # ---- 21 Young's bet: his engraved portrait, hand-coloured; a red disc prints beside him on "red"
    yg = page(YOUNG); YG = fit(yg.crop((int(yg.width * 0.16), int(yg.height * 0.12), int(yg.width * 0.86), int(yg.height * 0.66))), h=1000)
    ya = np.asarray(YG, np.float32); yy, xx = np.mgrid[:YG.height, :YG.width]
    face = np.exp(-(((xx - YG.width * 0.53) / (YG.width * 0.13)) ** 2 + ((yy - YG.height * 0.30) / (YG.height * 0.14)) ** 2))[..., None]
    dark = np.clip((150 - ya.mean(-1, keepdims=True)) / 150, 0, 1) * (yy[..., None] > YG.height * 0.45)
    ya = ya * (1 - 0.22 * face) + ya * np.array((1.12, 0.92, 0.80)) * 0.22 * face                      # a watercolour wash on the face
    ya = ya * (1 - 0.35 * dark) + ya * np.array((0.70, 0.80, 1.10)) * 0.35 * dark                     # and a blue wash on the coat
    YG = Image.fromarray(ya.clip(0, 255).astype(np.uint8))
    YP = T._ground().copy(); YP.paste(YG, (560 - YG.width // 2, 40))
    # v2 (Sam: "Not red. Green." jumped): S21 SETS UP Young's guess on screen; S22 answers it with the same three discs.
    GREY_D = {"black": 0.38}
    CONES = ((1190, "L", RED_D), (1450, "M", GREEN_D), (1710, "S", BLUE_D))           # S22 spreads them wider via dx
    def cone_row(im, t, red_grey=0.0, green_grey=0.0, y=560, r=105, k=1.0, labels=True, dx=0, paper=True):
        for (x, nm, dr) in CONES:
            g = red_grey if nm == "L" else (green_grey if nm == "M" else 0.0)
            x = int(1450 + (x - 1450) * (1.25 if r >= 130 else 1.0)) + dx
            col = disc_print(im, x, y, r, dr, seed=11 + x, k=k, paper=paper)
            if g > 0: col = Image.blend(col, disc_print(im, x, y, r, GREY_D, seed=11 + x, k=k, paper=paper), g)
            im = col
            if labels and k > 0.5:
                dd = ImageDraw.Draw(im); dd.text((x, y + r + 58), nm, font=woodfont(64), fill=INK, anchor="mm")
        return im
    tgs = W_("guessed", 21); tlo = W_("lost", 21); trc = W_("red", 21)
    K21 = KeyPrint([(["YOUNG'S", ("GUESS", "pink")], 300, 84, 1450)], seed=210)
    SH21 = np.zeros((H, W), np.float32); SH21[150:930, 1080:1840] = 1; SH21s = gaussian_filter(np.roll(np.roll(SH21, 14, 0), 10, 1), 12)
    PAP21 = np.asarray(press_paper([]), np.float32)
    def f21(t, d):
        im = lamp(zoom_to(YP, t, d, 1.0, 1.05, 560, 420), t, d, 400, 700, 240)
        a_ = np.asarray(im, np.float32) * (1 - 0.55 * SH21s[..., None]); a_ = a_ * (1 - SH21[..., None]) + PAP21 * SH21[..., None]   # a cream proof sheet laid beside him
        im = Image.fromarray(a_.clip(0, 255).astype(np.uint8))
        k = ease((t - 0.2) / 0.5)
        im = cone_row(im, t, red_grey=ease((t - trc) / 0.5) if t > trc else 0.0, k=k, y=600, paper=False)
        im = K21.render([tgs, tgs + 0.25], t, base=im)
        return im
    run(21, "portrait", f21, move=PUSH(1.05), src="THOMAS YOUNG · ENGRAVING AFTER LAWRENCE · 1840", scale="medium",
        extra={"real_share": 0.8, "adds": "Young's guess set up on screen: the red cone greys out"})

    # ---- 22 the peak (v2): the three discs on cream; on "Not red" the red disc inks back to full colour; on "Green" the green
    #      disc greys out and NOT RED. GREEN. prints, GREEN on an aqua lino block. Music cut as planned.
    tnot, trd2, tgrn = W_("not", 22), W_("red", 22), W_("green", 22)
    K22 = KeyPrint([(["NOT", "RED.", ("GREEN.", "aqua")], 270, 126)], seed=220)
    BASE22 = press_paper([])
    def f22(t, d):
        rg = 1.0 - (ease((t - tnot) / 0.35) if t > tnot else 0.0)
        gg = ease((t - tgrn) / 0.35) if t > tgrn else 0.0
        im = cone_row(BASE22, t, red_grey=rg, green_grey=gg, y=620, r=130, dx=960 - 1450, paper=False)
        return K22.render([tnot, trd2, tgrn], t, base=im)
    run(22, "diagram", lit(f22, push=0.02, drift=(0, 0)), move=LOCKM, src=None, scale="medium", extra={"real_share": 0.0, "key": True, "returns": "Young's three discs", "adds": "the red comes back, the green greys: NOT RED. GREEN."})

    # ---- 23 (v5, a timeline printed as an old chart): a ruled chart of years on cream; the jar engraving stands at 1844;
    #      on "late" the pencil throws an arc to 1995 and writes the gap
    tlate = W_("very", 23)
    JAR = JP.crop((700 - 300, 520 - 330, 700 + 300, 520 + 270)).resize((420, 420), Image.LANCZOS)
    X_ = lambda yr: 200 + (yr - 1780) / (2010 - 1780) * 1520
    def chart():
        im = Image.fromarray((np.array(PAPER, np.float32) * (0.94 + 0.08 * T.PAPER_TEX[..., None])).astype(np.uint8)); d_ = ImageDraw.Draw(im)
        d_.line((X_(1780), 760, X_(2010), 760), fill=INK, width=4); d_.line((X_(1780), 770, X_(2010), 770), fill=INK, width=1)
        for yr in range(1780, 2011, 10):
            big = yr % 50 == 0; d_.line((X_(yr), 760 - (26 if big else 12), X_(yr), 760), fill=INK, width=3 if big else 2)
            if big: d_.text((X_(yr), 815), str(yr), font=ffont("serif_r", 34), fill=INK, anchor="mm")
        im.paste(JAR, (int(X_(1844)) - 210, 300))
        d_.line((X_(1844), 720, X_(1844), 760), fill=INK, width=4)
        d_.text((X_(1844), 880), "1844", font=ffont("serif", 52), fill=INK, anchor="mm"); d_.text((X_(1844), 935), "HIS EYES KEPT", font=ffont("mono", 26), fill=INK, anchor="mm")
        return im
    CH23 = chart()
    def f23(t, d):
        im = CH23.copy()
        if t > tlate:
            u = ease((t - tlate) / 0.8)
            im = drum_over(im, [(box_cov(X_(1844), 620, X_(1844) + (X_(1995) - X_(1844)) * u, 756) * 0.85, "pink")], seed=23)   # v6: the gap printed in pink
            im = pencil_path(im, arc_pts(X_(1844), 700, X_(1995), 700, 300, seed=23), u, width=7)
            if u > 0.9:
                d_ = ImageDraw.Draw(im); d_.line((X_(1995), 720, X_(1995), 760), fill=INK, width=4)
                d_.text((X_(1995), 880), "1995", font=ffont("serif", 52), fill=INK, anchor="mm"); d_.text((X_(1995), 935), "THE ANSWER", font=ffont("mono", 26), fill=INK, anchor="mm")
            im = pencil_write(im, "151 years", (X_(1844) + X_(1995)) / 2, 330, 96, ease((t - tlate - 0.7) / 0.6), anchor="mm")
        return im
    run(23, "diagram", lit(f23, push=0.04, drift=(14, 0)), move=PUSH(1.04), src="SPECIMEN JARS · ENGRAVING · 1749", scale="wide", extra={"real_share": 0.3, "new_move": "a timeline printed as an old chart"})

    # ---- 24 DEUTERANOPE prints letter by letter as it is said; NO M PIGMENT under it
    tdeu, tdeu1 = W_("deuteron", 24), W_("deuteron", 24, end=True); tmis = W_("missing", 24)
    WORD = "DEUTERANOPE"; fw = woodfont(150); x_left = 960 - fw.getlength(WORD) / 2
    tent = W_("entirely", 24)
    def f24(t, d):
        n = int(np.clip((t - tdeu) / max(0.3, tdeu1 - tdeu) * len(WORD) + 0.5, 0, len(WORD)))
        covs = []
        if n > 0: c_, b_ = impression(WORD[:n], 150, x_left, 470, anchor="lm", font=fw); covs.append((c_, b_, INK))
        elif t > 0.1:                                                                   # v5b: before the name, the missing letter itself: a big M, struck through
            c_, b_ = impression("M", 330, 960, 440, k=ease((t - 0.1) / 0.15)); covs.append((c_, b_, INK))
        if t > tmis: c2, b2 = impression("NO  M  PIGMENT", 54, 960, 690, font=ffont("mono", 54), k=ease((t - tmis) / 0.3)); covs.append((c2, b2, (200, 40, 120)))
        if not covs: covs = [(np.zeros((H, W)), np.zeros((H, W)), INK)]
        im = press_paper(covs)
        if n == 0 and t > tent: im = pencil_path(im, [(780, 560), (1140, 330)], ease((t - tent) / 0.35), width=14)
        return im
    run(24, "card", lit(f24, push=0.015, drift=(70, 16)), move=MOVE_V["drift"], src=None, scale="wide", extra={"real_share": 0.0, "keep_tab": True})

    # ---- 25 (v5) L M S pressed into cream paper; the cobalt pencil ring sits on L, and on "wrong" moves to M
    twr = W_("wrong", 25)
    def f25(t, d):
        im = sheet([("L", 330, 560, 450, -1, INK, None, None), ("M", 330, 960, 450, -1, INK, None, None), ("S", 330, 1360, 450, -1, INK, None, None)], t)
        im = drum_over(im, [(disc_cov(560, 460, 175) * 0.85, "pink"), (disc_cov(560, 460, 175) * 0.8, "yellow"),      # v6: L red, M green, S blue (drum overprints)
                            (disc_cov(960, 460, 175) * 0.8, "aqua"), (disc_cov(960, 460, 175) * 0.75, "yellow"),
                            (disc_cov(1360, 460, 175) * 0.85, "aqua"), (disc_cov(1360, 460, 175) * 0.6, "pink")], seed=25)
        im = pencil_ring(im, 560, 460, 170, 200, 1.0, seed=3, alpha=1.0 - ease((t - twr) / 0.3))
        if t > twr: im = pencil_ring(im, 960, 460, 190, 200, ease((t - twr - 0.2) / 0.5), seed=4)
        return im
    run(25, "diagram", lit(f25, push=0.04, drift=(12, 0)),
        move=PULL(1.06), src=None, scale="close", extra={"real_share": 0.0, "keep_tab": True})

    # ---- 26 Dalton's own words: "defect of light" underlined as the voice reads it
    P26, (dmp,) = compose([(DALTON31, (60, 1420, 1500, 1840), 1700, (960, 540))])
    # v2 (line E paraphrases Dalton, so no page words are read aloud): no underline; the page is shown plain
    s27 = CUT[27]
    def f26(t, d):
        im = lamp(zoom_to(P26, t, d, 1.0, 1.06, 960, 600), t, d, 600, 1100, 280)
        return im
    run(26, "document", f26, move=PUSH(1.06), src="DALTON · ON THE VISION OF COLOURS · 1798, P. 31", scale="medium", extra={"real_share": 1.0})

    # ---- 27 an engraved balance: MISSING L | MISSING M; the beam swings and settles level
    tfit = W_("fit", 27)
    # v3 (14 Dec): the balance is now an Adobe Firefly linocut print (balance_v3); the coloured discs press into the pans
    B27 = (1.2, (965, 675), (960, 590)); INK27 = ff_place("ch6_balance_v3.png", *B27)[0]
    pans27 = [ff_pt(p_, *B27) for p_ in ((700, 755), (1220, 755))]
    LBL27 = np.zeros((H, W), np.float32)
    for (px, py), txt in zip(pans27, ("MISSING L", "MISSING M")): LBL27 = np.maximum(LBL27, T.text_cov(txt, ffont("mono", 40), px, py + 120))
    for (px, py) in pans27: INK27[int(py + 88):int(py + 152), int(px - 150):int(px + 150)] *= 0.0   # v3: clear the lino hatching behind each label
    def f27(t, d):
        u = ease((t - tfit + 0.2) / 0.35)                                            # on "fit" the discs press in, M (green) a beat after L (red)
        u2 = ease((t - tfit - 0.25) / 0.35)
        (lx, ly), (rx, ry) = pans27
        dl = disc(lx, ly - 70, 82) * u; dr_ = disc(rx, ry - 70, 82) * u2
        return paper_print(np.maximum(INK27, LBL27 * 0.95), extra={"pink": dl * 0.9, "yellow": dl * 0.8 + dr_ * 0.75, "aqua": dr_ * 0.8}, seed=67)
    run(27, "reconstruction", lit(f27, push=0.04, drift=(16, 0)), move=PUSH(1.04), src="ILLUSTRATION", scale="wide", extra={"real_share": 0.0, "keep_tab": True, "ai": "Adobe Firefly", "new_move": "linocut balance, discs pressed into the pans"})

    # ---- 28 count your own: the real back of an eye; L, M, S dots light as said; on "Probably" the M dot flickers
    ret = page(RETINA); RT = fit(ret, h=1040); RP2 = Image.new("RGB", (W, H), (0, 0, 0)); rox = (W - RT.width) // 2; RP2.paste(RT, (rox, 20))
    FOV = (rox + 0.25 * RT.width, 20 + 0.39 * RT.height)
    tL, tM, tS, tpr = W_("l", 28), W_("m", 28), W_("s", 28), W_("probably", 28)
    def f28(t, d):
        im = zoom_to(RP2, t, d, 1.0, 1.12, FOV[0], FOV[1])
        s_ = 1.0 + 0.12 * ease(t / d)
        for k_, (tt, dr_) in enumerate(((tL, L_D), (tM, M_D), (tS, S_D))):
            if t > tt:
                on = 1.0
                if k_ == 1 and tpr < t < tpr + 0.5: on = 0.25 if int((t - tpr) * 12) % 2 == 0 else 1.0
                x, y = zmap(FOV[0] - 80 + 80 * k_, FOV[1] + (34 if k_ == 1 else 0), FOV[0], FOV[1], s_)
                im = disc_print(im, x, y, 24, {kk: v * on for kk, v in dr_.items()}, k=ease((t - tt) / 0.15) * 0.9 + 0.1 * on)
                cobalt_ring(im, x, y, 36, 1.0, w=3)
        return im
    run(28, "object", f28, move=PUSH(1.12), src="A HUMAN RETINA · TODAY · CDC", scale="close", extra={"real_share": 0.8})

    # ---- 29 one X or two: the X rings on "one X"; on "women have two" the Y slides aside and an inked copy of the X takes its place
    t1x, t2x = W_("one", 29), W_("two", 29)
    xa = np.asarray(KP.crop(XBOX).convert("L"), np.float32)
    ink_m = gaussian_filter(np.clip((200 - xa) / 90, 0, 1), 0.8)
    XINK = Image.new("RGBA", (XBOX[2] - XBOX[0], XBOX[3] - XBOX[1]), INK + (0,)); XINK.putalpha(Image.fromarray((ink_m * 235).astype(np.uint8)))
    YCUT = KP.crop(YBOX)
    def f29(t, d):
        P = KP.copy()
        u_ = ease(t / d); cx, cy, sc = XC[0] + 30 + 40 * u_, XC[1] - 10, 2.0 + 0.8 * u_            # v6: a slow push across the whole shot (gate D22)
        if t > t2x:
            u = ease((t - t2x) / 0.5); P.paste((242, 240, 236), YBOX)
            P.paste(YCUT, (YBOX[0] + int(70 * u), YBOX[1] - int(10 * u)))
            Pa = P.convert("RGBA"); xi = XINK.copy(); xi.putalpha(Image.fromarray((np.asarray(XINK.getchannel("A"), np.float32) * u).astype(np.uint8)))
            Pa.alpha_composite(xi, (XBOX[2] + 2, XBOX[1])); P = Pa.convert("RGB")
        im = cam(P, sc, cx, cy)
        if t > t1x:
            x, y = vmap(XC[0], XC[1], cx, cy, sc); cobalt_ring(im, x, y, 120, ease((t - t1x) / 0.4), w=6)
        if t > t2x:
            dd = ImageDraw.Draw(im); f_ = ffont("mono", 28); tx_ = "ILLUSTRATION"; tw = dd.textlength(tx_, font=f_)
            x, y = vmap(XBOX[2] + 20, XBOX[3] + 6, cx, cy, sc); dd.rounded_rectangle((x - 10, y, x + tw + 14, y + 42), 5, fill=T.CREAM); dd.text((x + 2, y + 6), tx_, font=f_, fill=INK)
        return im
    run(29, "object", f29, move=PUSH(1.06), src="HUMAN CHROMOSOMES · NHGRI · TODAY", scale="close", extra={"real_share": 0.8})

    # ---- 30 (v6, an Isotype chart in print): a hundred little ink men in ten rows, Neurath style, on cream;
    #      on "man" one of them is pulled in cobalt and ringed in pencil. (The furnacemen photo was too small and its UK rights unclear.)
    t1m = W_("man", 30); t1h = W_("hundred", 30)
    ONEi = (6, 3)                                                                     # row, column of the one man
    GX0, GY0, GDX, GDY = 520, 175, 98, 78
    def man_cov(col_rows, k=1.0):
        m = Image.new("L", (W, H), 0); d_ = ImageDraw.Draw(m)
        for (r, c) in col_rows:
            x = GX0 + c * GDX; y = GY0 + r * GDY
            d_.ellipse((x - 11, y, x + 11, y + 22), fill=255)
            d_.rounded_rectangle((x - 17, y + 25, x + 17, y + 52), 6, fill=255)
            d_.rectangle((x - 13, y + 50, x - 2, y + 66), fill=255); d_.rectangle((x + 2, y + 50, x + 13, y + 66), fill=255)
        c_ = np.asarray(m, np.float32) / 255
        rng = np.random.default_rng(30); n = gaussian_filter(rng.normal(0, 1, (H, W)), 1.8)
        return np.clip(c_ * (0.88 + 0.1 * n), 0, 1) * k, np.clip(gaussian_filter(np.roll(c_, 2, 0), 1.4) - c_, 0, 1) * k
    ALL = [(r, c) for r in range(10) for c in range(10) if (r, c) != ONEi]
    cA, bA = man_cov(ALL); cO, bO = man_cov([ONEi])
    def f30(t, d):
        u = ease((t - t1m) / 0.35) if t > t1m else 0.0
        col1 = tuple(int(INK[q] + (T.COBALT[q] - INK[q]) * u) for q in range(3))
        im = press_paper([(cA, bA, INK), (cO, bO, col1)])
        im = drum_over(im, [(box_cov(80, 150, 320, 760) * 0.85, "pink")], seed=30)                              # v6: the ratio on a pink panel
        d_ = ImageDraw.Draw(im)
        d_.text((200, 300), "1", font=ffont("serif", 220), fill=INK, anchor="mm")
        d_.text((200, 440), "IN", font=ffont("mono", 40), fill=INK, anchor="mm")
        d_.text((200, 560), "100", font=ffont("serif", 120), fill=INK, anchor="mm")
        d_.line((140, 640, 260, 640), fill=INK, width=3)
        d_.text((200, 690), "MEN", font=ffont("mono", 30), fill=INK, anchor="mm")
        d_.text((1010, 1000), "NO WORKING M PIGMENT · MEN OF EUROPEAN DESCENT", font=ffont("mono", 28), fill=INK, anchor="mm")
        if t > t1m:
            x = GX0 + ONEi[1] * GDX; y = GY0 + ONEi[0] * GDY + 33
            im = pencil_ring(im.convert("RGBA"), x, y, 48, 62, ease((t - t1m - 0.15) / 0.5), seed=30).convert("RGB")
        return im
    run(30, "diagram", lit(f30, push=0.03, drift=(10, 0)), move=PUSH(1.03), src="ISOTYPE CHART · AFTER NEURATH", scale="wide", extra={"real_share": 0.0, "new_move": "an Isotype chart printed in ink"})

    # ---- 31 a dozen men you know: the twelve men; a lamp falls on one on "at least one"
    lb = page(LABOR); LBf = fit(lb, h=H); LP = T._ground().copy(); lox = (W - LBf.width) // 2; LP.paste(LBf, (lox, 0))
    LP = film_edges(LP, lox, LBf.width)                                              # v5: a contact print, film edges either side
    ONE = (lox + 0.524 * LBf.width, 0.515 * H)                                       # the young man seated in the middle of the front row
    tal = W_("least", 31)
    def f31(t, d):
        im = zoom_to(LP, t, d, 1.0, 1.06, ONE[0], ONE[1])
        if t > tal:
            u = ease((t - tal) / 0.6); r = np.hypot((XX_ - ONE[0]) / 1.0, (YY_ - ONE[1] - 90) / 1.5) / 150
            g = (1 - 0.38 * u) + 0.38 * u * 1.5 * np.exp(-r * r); a = np.asarray(im, np.float32) * g[..., None] * np.array((1.05, 1.0, 0.9)); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
            sc_ = 1.0 + 0.06 * ease(t / d); bx0_, by0_ = zmap(ONE[0] - 120, ONE[1] - 90, ONE[0], ONE[1], sc_); bx1_, by1_ = zmap(ONE[0] + 120, ONE[1] + 230, ONE[0], ONE[1], sc_)
            im = grease_box(im, (bx0_, by0_, bx1_, by1_), ease((t - tal - 0.3) / 0.7))
        return im
    run(31, "portrait", f31, move=PUSH(1.06), src="BRITISH TRADE UNIONISTS · 1926 · LIBRARY OF CONGRESS", scale="wide", extra={"real_share": 1.0})

    # ---- 32 maybe it's you (v2, Sam: never cover a real person with a shape): the others fade to grey; he keeps his warm tone;
    #      on "Maybe it's you" the camera pushes slowly to his face
    tmy = wt("maybe", wt("know", CUT[32])) - CUT[32]
    hx, hy = ONE
    _m = Image.new("L", (W, H), 0); _d = ImageDraw.Draw(_m)                           # taste board N15: the warm tone sits on exactly one man
    _d.ellipse((hx - 34, hy - 46, hx + 34, hy + 40), fill=255); _d.ellipse((hx - 62, hy + 28, hx + 62, hy + 230), fill=255)
    MAN = (np.asarray(_m.filter(ImageFilter.GaussianBlur(5)), np.float32) / 255)[..., None]
    LPa = np.asarray(LP, np.float32); LPg = LPa.mean(-1, keepdims=True)
    WARM = np.array((1.07, 0.99, 0.86), np.float32)
    C31 = (W / 2 + (ONE[0] - W / 2) * (1 - 1 / 1.06), H / 2 + (ONE[1] - H / 2) * (1 - 1 / 1.06))   # where shot 31's camera ended
    def f32(t, d):
        u = ease(t / 1.0)
        rest = LPa * (1 - u) + (LPg * 0.5 + 30) * u                                   # everyone else: grey, a little dimmer
        him = LPa * (1 - u) + LPa * WARM * u * 1.08                         # him: his own photo, warmed
        a = rest * (1 - MAN) + him * MAN
        im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        e = ease((t - tmy) / max(0.5, d - tmy)) if t > tmy else 0.0
        z = 1.06 + 0.04 * ease(t / d) + 1.3 * e ** 1.4
        return cam(im, z, C31[0] + (ONE[0] - C31[0]) * e, C31[1] + (ONE[1] - 10 - C31[1]) * e)
    run(32, "archival", f32, move=PUSH(2.4), src="BRITISH TRADE UNIONISTS · 1926 · LIBRARY OF CONGRESS", scale="medium", extra={"real_share": 1.0, "breath": True, "returns": "the 1926 photo", "adds": "the others go grey; the push to his face"})

    # ================================================================ movement 6: the fold (S33-S55)
    # ---- 33 the geranium from Kendal: real footage; on "turn a pink flower blue" the Dalton-vision line passes once
    f33v = footage(CLIP["ger"], 0.0, CUT[34] - CUT[33]); ttu = W_("turn", 33)
    def f33(t, d):
        im = f33v(t, d)
        if t > ttu: im = T.dv_wipe(im, ease((t - ttu) / 1.4))
        return im
    run(33, "footage", f33, move=LOCKM, src="A PINK GERANIUM · TODAY · PEXELS", scale="close", extra={"real_share": 1.0})

    # ---- 34 the tempting answer (v2, Sam removed the green disc on the eye model): the real geranium photo twice, as two riso
    #      proofs on cream: DAYLIGHT, and the same photo computed with the green light taken out. What the filter idea predicts.
    gw = Image.open(WINBOX).convert("RGB"); gw = gw.crop((int(gw.width * 0.0), int(gw.height * 0.55), int(gw.width * 0.55), int(gw.height * 0.98)))   # the flower box itself
    GA = T.grade(gw).resize((700, int(700 * gw.height / gw.width)), Image.LANCZOS)
    ga = np.asarray(GA, np.float32); GF = Image.fromarray((ga * np.array((1.0, 0.18, 1.0), np.float32)).clip(0, 255).astype(np.uint8))   # green channel taken out
    PA34, PB34 = DS.piece(GA, GA.height, -0.6, border=18, torn="none", seed=341), DS.piece(GF, GF.height, 0.5, border=18, torn="none", seed=342)
    tfi, tgo = W_("filter", 34), W_("green", 34)
    K34 = KeyPrint([(["DAYLIGHT"], 880, 48, 520)], seed=343); K34b = KeyPrint([([("GREEN", "aqua"), "TAKEN", "OUT"], 880, 48, 1400)], seed=344)
    def f34(t, d):
        sc = K.Scene(press_paper([])); ua = ease((t - 0.15) / 0.5); ub = ease((t - tgo) / 0.5) if t > tgo else 0.0
        sc.add(PA34, (520, 480 - 20 * (1 - ua)), z=0.97, lift=0.05 + 0.1 * (1 - ua), alpha=ua)
        if ub > 0: sc.add(PB34, (1400, 480 - 20 * (1 - ub)), z=0.97, lift=0.05 + 0.1 * (1 - ub), alpha=ub)
        im = sc.render(cam=(960, 540, 1.0 + 0.03 * ease(t / d)), lamp=(700, 250, 950, 0.25), t=t, focus=0.97, dof=1.5, dust=0.0)
        im = K34.render([0.3], t, base=im)
        if t > tgo: im = K34b.render([tgo + 0.2, tgo + 0.35, tgo + 0.5], t, base=im)
        return im
    run(34, "object", f34, move=PUSH(1.03), src="A GERANIUM WINDOW BOX · TODAY · UNSPLASH", scale="medium",
        extra={"real_share": 0.75, "returns": "the geranium", "adds": "the photo again with the green light taken out (computed)", "new_move": "a photo proofed twice side by side, once with a drum taken out"})

    # ---- 35 the callback: the 1803 eye with its humour washed blue; the cobalt cross prints again on "That went well"
    EYE = Image.open(KIRT).convert("RGB").crop((40, 100, 2300, 2950)); EYE = T.grade(EYE).resize((714, 900), Image.LANCZOS)
    ea = np.asarray(EYE, np.float32); eg = ea.mean(-1, keepdims=True); E0 = eg + (ea - eg) * 0.28
    VM = Image.new("L", EYE.size, 0); dv_ = ImageDraw.Draw(VM); dv_.ellipse((378 - 232, 504 - 210, 378 + 232, 504 + 210), fill=255); dv_.ellipse((378 - 138, 290 - 72, 378 + 138, 290 + 72), fill=0)
    VM = np.asarray(VM.filter(ImageFilter.GaussianBlur(10)), np.float32)[..., None] / 255.0
    EB = E0 * (1 - VM * 0.8) + (E0 * np.array([86, 128, 206], np.float32) / 255.0 * 1.25) * VM * 0.8
    EYEP = T._ground().copy(); EYEP.paste(Image.fromarray(EB.clip(0, 255).astype(np.uint8)), (960 - 357, 90))
    twl = W_("went", 35)
    def f35(t, d):
        im = lamp(zoom_to(EYEP, t, d, 1.0, 1.05, 981, 594), t, d, 700, 1000, 260)
        if t > twl:
            u = ease((t - twl) / 0.35); x0, y0 = 981 - 150, 594 - 150; dd = ImageDraw.Draw(im)
            dd.line((x0, y0, x0 + 300 * min(1, u * 2), y0 + 300 * min(1, u * 2)), fill=T.COBALT, width=16)
            if u > 0.5: dd.line((x0 + 300, y0, x0 + 300 - 300 * (u - 0.5) * 2, y0 + 300 * (u - 0.5) * 2), fill=T.COBALT, width=16)
        return im
    run(35, "reconstruction", f35, move=PUSH(1.05), src="THE EYE IN SECTION · ENGRAVING BY KIRTLAND · 1803", scale="wide", extra={"real_share": 0.85})

    # ---- 36 (v2, Sam removed the "filter?" page): ch5's three counters come back for Dalton. L and S fill; the M counter
    #      stays empty, and on "never" it goes dark: a black lino block cut into its slot. No filter anywhere.
    tfl, tnt = W_("filtering", 36), W_("never", 36)
    VAL36 = (0.72, 0.0, 0.38)
    def f36(t, d):
        uu = [(t - 0.2) / 0.6, 0.0, (t - 0.5) / 0.6]
        im = grid_counters(VAL36, uu, title="ONE SPOT · DALTON'S EYE", missing="M")
        if t > tnt: im = drum_over(im, [(lino_block(1206, 226, 1394, 854, seed=36) * 0.82 * ease((t - tnt) / 0.4), "black")], seed=36)
        return im
    run(36, "diagram", lit(f36, push=0.04, drift=(10, 0)), move=PUSH(1.04), src=None, scale="medium",
        extra={"real_share": 0.0, "returns": "chapter 5's three counters", "adds": "the M counter empty, then cut dark"})

    # ---- 37 many colours, one pair: real Werner swatches lift off and drop into two pockets
    # v2: clean cells, measured on each plate (column x0-x1, the swatch's rows in plate px); deuteranope side by hue
    def cell(nm, x0, x1, y0, y1, side, name):
        im_ = T.grade(Image.open(WERN[nm]).convert("RGB").crop((x0 + 8, y0 + 8, x1 - 8, y1 - 8))).resize((150, 150), Image.LANCZOS)
        return (side, im_, name)
    BY = lambda yc, s_, base: (int(base + yc[0] / s_), int(base + yc[1] / s_))
    SW = [cell("blues", 1232, 1388, *BY((80, 128), 0.2833, 800), "A", "PRUSSIAN BLUE"),
          cell("blues", 1232, 1388, *BY((338, 386), 0.2833, 800), "A", "ULTRAMARINE"),
          cell("blues", 1232, 1388, *BY((402, 450), 0.2833, 800), "A", "FLAX-FLOWER BLUE"),
          cell("greens", 1258, 1395, *BY((372, 433), 0.3317, 900), "A", "VERDIGRIS GREEN"),
          cell("greens", 1258, 1395, *BY((545, 610), 0.3317, 900), "B", "APPLE GREEN"),
          cell("greens", 1258, 1395, *BY((192, 258), 0.3317, 900), "B", "LEEK GREEN"),
          cell("reds", 560, 762, *BY((178, 232), 0.2894, 900), "B", "SCARLET RED"),
          cell("reds", 560, 762, *BY((405, 460), 0.2894, 900), "B", "IMPERIAL RED"),
          cell("reds", 560, 762, *BY((102, 157), 0.2894, 900), "B", "HYACINTH RED")]
    ORDER = [0, 6, 3, 1, 4, 7, 2, 5, 8]
    POCKET = {"blues": 0, "greens": None, "reds": 1}
    def pocket(seed):
        p = Image.new("RGBA", (420, 300), (0, 0, 0, 0)); d_ = ImageDraw.Draw(p); d_.rounded_rectangle((0, 40, 420, 300), 18, fill=(214, 204, 184, 255))
        d_.line((0, 40, 420, 40), fill=(160, 150, 130, 255), width=4); return p
    def pocket_bars(im, x, y, hl, hs):
        dd = ImageDraw.Draw(im); dd.rectangle((x - 40, y - hl, x - 8, y), fill=(255, 72, 120)); dd.rectangle((x + 8, y - hs, x + 40, y), fill=(60, 110, 200)); return im
    tld = W_("same", 37)                                                              # v2 line F: "...give him the same pair of numbers"
    def f37(t, d):
        sc = K.Scene(T._ground())
        PA, PB = (620, 790), (1300, 790)
        sc.add(pocket(1), PA, z=1.0); sc.add(pocket(2), PB, z=1.0)
        for j, k_ in enumerate(ORDER):
            side, s_, _ = SW[k_]; x0, y0 = 360 + j * 150, 300
            dest = PA if side == "A" else PB
            u = ease((t - tld - 0.12 * j) / 0.5) if t > tld else 0.0
            lift_ = ease((t - 0.3 - 0.05 * j) / 0.4) * 0.3 * (1 - u)
            x = x0 + (dest[0] - 60 + 40 * (j % 3) - x0) * u; y = y0 + (dest[1] - 30 - y0) * u
            sc.add(DS.piece(s_, 120, 0, border=8, torn="none", seed=70 + j, shadow=False), (x, y), z=0.97, lift=0.05 + lift_)
        im = sc.render(cam=(960, 560, 1.0 + 0.06 * ease(t / d)), lamp=(800, 240, 950, 0.38), t=t, focus=0.97, dof=2.5, dust=0.0)
        gb = 0.25 + 0.75 * ease((t - 0.2) / max(0.5, tld + 1.2))                                      # v6: the pocket bars rise through the shot
        pocket_bars(im, PA[0], PA[1] + 110, int(70 * gb), int(30 * gb)); pocket_bars(im, PB[0], PB[1] + 110, int(40 * gb), int(60 * gb))
        return im
    run(37, "document", f37, move=PUSH(1.06), src="WERNER'S NOMENCLATURE OF COLOURS · 1821", scale="wide", extra={"real_share": 0.7})

    # ---- 38 the fold: the row of real swatches folds like a paper fan into one thin line
    tfo = W_("scale", 38) - 0.3; d38_ = CUT[39] - CUT[38]; PAP38 = press_paper([])
    def f38(t, d):
        u = ease((t - tfo) / 1.1) if t > tfo else 0.0
        n = len(ORDER); wid = 160; hgt = int(170 * (1 - u) + 16 * u); pitch = wid * (1 - 0.82 * u)
        sc = K.Scene(PAP38)                                                              # v2: on cream, so the fold line and THE FOLD read
        x_start = 960 - pitch * (n - 1) / 2
        for j, k_ in enumerate(ORDER):
            s_ = SW[k_][1]; sh = 1 - 0.38 * u * (j % 2)                                  # alternate pleats turn away from the lamp
            pc = s_.resize((max(6, int(wid * (1 - 0.8 * u))), max(6, hgt)))
            pc = Image.fromarray((np.asarray(pc, np.float32) * sh).astype(np.uint8))
            sc.add(DS.piece(pc, pc.height, 0, border=max(2, int(8 * (1 - u))), torn="none", seed=90 + j, shadow=False), (x_start + j * pitch, 540), z=0.97, lift=0.06 * (1 - u))
        im = sc.render(cam=(960, 540, 1.0 + 0.05 * ease(t / d)), lamp=(760, 240, 950, 0.38), t=t, focus=0.97, dof=2.0, dust=0.0)
        if u >= 1:                                                                      # v2: the folded strip becomes the fold line, full width
            g = ease((t - tfo - 1.1) / 0.8); half = 140 + (660 - 140) * g; dd = ImageDraw.Draw(im)
            dd.line((960 - half, 540, 960 + half, 540), fill=INK, width=8)
            for xe in (960 - half, 960 + half): dd.line((xe, 522, xe, 558), fill=INK, width=6)
        return K38.render([tfold - 0.25, tfold], t, base=im)
    K38 = KeyPrint([(["THE", ("FOLD", "yellow")], 790, 96)], seed=380)
    tfold = wt("fold", wt("call", CUT[38])) - CUT[38]                                  # "Call it the fold" (not "They fold")
    run(38, "diagram", f38, move=PUSH(1.05), src=None, scale="wide", extra={"real_share": 0.6, "keep_tab": True, "new_move": "a row of real swatches folds like a paper fan"})

    # ---- fold sheet (S39-S42, S50): an engraved line on paper, discs and labels in drum inks
    FX0, FX1, FY = 380, 1540, 560
    def fold_print(line_u=1.0, blue=1.0, red=1.0, grey=1.0, warm=0.0, seed=71):
        m = Image.new("L", (W, H), 0); dr = ImageDraw.Draw(m)
        xe = FX0 + (FX1 - FX0) * line_u; dr.line((FX0, FY, xe, FY), fill=255, width=6)
        for x in (FX0, FX1):
            if xe >= x - 1: dr.line((x, FY - 22, x, FY + 22), fill=255, width=6)
        lit_ = T.cov(m)
        if blue > 0: lit_ = np.maximum(lit_, T.text_cov("BLUE SIDE", ffont("mono", 36), FX0, FY + 260) * blue)
        if red > 0: lit_ = np.maximum(lit_, T.text_cov("RED SIDE", ffont("mono", 36), FX1, FY + 260) * red)
        if grey > 0: lit_ = np.maximum(lit_, T.text_cov("GREY", ffont("mono", 30), 960, FY + 260) * grey)
        ex = {}
        bdisc = disc(FX0, FY - 130, 70) * blue; rdisc = disc(FX1, FY - 130, 70) * red; gdot = disc(960, FY, 22) * grey
        band = box_cov(FX0, FY + 40, FX1, FY + 210, 1.5) * (XX_ <= xe)                    # v6: the scale itself, printed as a colour bar as the line is drawn
        ramp = np.clip((XX_ - FX0) / (FX1 - FX0), 0, 1)
        bl = band * np.clip(1 - ramp * 2, 0, 1); rd = band * np.clip(ramp * 2 - 1, 0, 1); gy = band * (1 - np.abs(ramp * 2 - 1))
        ex["aqua"] = bdisc + bl * 0.9; ex["pink"] = bdisc * 0.58 + rdisc + bl * 0.5 + rd * 0.9; ex["yellow"] = rdisc + rd * 0.8
        ex["black"] = gy * 0.28
        lit_ = np.maximum(lit_, gdot * 0.5)
        im = paper_print(lit_ * 0.95, extra=ex, seed=seed)
        if warm > 0:
            g = (1 - 0.25 * warm) + 0.25 * warm * 1.4 * np.exp(-((XX_ - 0) / 1100) ** 2)
            a = np.asarray(im, np.float32) * g[..., None] * (1 + warm * np.array((0.06, -0.02, -0.16))); im = Image.fromarray(a.clip(0, 255).astype(np.uint8))
        return im
    FOLD = fold_print()
    tb39, tr39, tg39 = W_("blue", 39), W_("red", 39), W_("grey", 39)
    run(39, "diagram", lit(lambda t, d: fold_print(min(1, t / max(1.6, tb39)), ease((t - tb39) / 0.6), ease((t - tr39) / 0.6), ease((t - tg39) / 0.6)), push=0.03, drift=(12, 0)),
        move=PUSH(1.03), src=None, scale="wide", extra={"real_share": 0.0, "keep_tab": True})

    gc = Image.open(GERCUT).convert("RGBA"); GC = gc.resize((380, int(gc.height * 380 / gc.width)), Image.LANCZOS)   # v6: bigger, so its landing reads (gate D19)
    def flower_on(im, x, y, u=1.0, lift_=0.0):
        sc = K.Scene(im); sc.add(GC, (x, y - 60 * (1 - u)), z=0.96, lift=0.05 + lift_ + 0.25 * (1 - u), alpha=min(1, u * 2))
        return sc.render(cam=(960, 540, 1.0), lamp=(700, 260, 950, 0.0), t=0, focus=0.96, dof=0.0, dust=0.0)
    tday = W_("lands", 40)
    BLUEX = FX0 + 180
    run(40, "diagram", lit(lambda t, d: zoom_to(flower_on(FOLD, BLUEX, FY - 20, ease((t - tday) / 0.5)), t, d, 1.0, 1.1, BLUEX, FY), push=0.0, drift=(8, 0)),
        move=PUSH(1.1), src=None, scale="medium", extra={"real_share": 0.5, "keep_tab": True, "returns": "the fold sheet", "adds": "the geranium lands on the blue side"})

    # ---- 41 light a candle: real footage
    f41v = footage(CLIP["candle"], 2.6, CUT[42] - CUT[41])
    run(41, "footage", lambda t, d: f41v(t, d), move=LOCKM, src="A CANDLE · TODAY · ADOBE STOCK", scale="close", extra={"real_share": 1.0})

    # ---- 42 the fold sheet lit warm from the left; the flower crosses the grey to the red side; then only the light shifts
    FOLDW = fold_print(warm=1.0)
    tnu, tdc = W_("nudges", 42), W_("doesn", 42)
    REDX = FX1 - 180
    def f42(t, d):
        u = ease((t - tnu) / max(2.2, tdc - tnu)) if t > tnu else 0.0                    # v6: the flower keeps drifting until "doesn't" (no idle hold)
        if t > tdc:
            w_ = 0.75 + 0.25 * np.cos((t - tdc) * 2.2); base = fold_print(warm=w_) if False else Image.blend(FOLD, FOLDW, float(w_))
        else: base = FOLDW
        im = flower_on(base, BLUEX + (REDX - BLUEX) * u, FY - 20, 1.0, lift_=0.08 * np.sin(np.pi * u))
        return K42.render(tk42, t, base=im)
    KW42 = ["the", "flower", "doesn", "change", "the", "light", "does"]; tk42 = []; tc_ = CUT[42] + tdc - 0.9
    for w_ in KW42: tc_ = wt(w_, tc_); tk42.append(tc_ - CUT[42]); tc_ += 0.05
    K42 = KeyPrint([(["THE", "FLOWER", "DOESN'T", "CHANGE.", "THE", ("LIGHT", "yellow"), "DOES."], 150, 66)], seed=420)
    run(42, "diagram", lit(f42, push=0.03, drift=(12, 0)), move=PUSH(1.03), src=None, scale="wide", extra={"real_share": 0.5, "keep_tab": True})

    # ---- 43-46 the simulation (Brettel/Vienot/Mollon 1997, Machado 2009) on a real geranium photo
    gp = page(GER); GP = T.cover(GER) if hasattr(T, "cover") else fit(gp, w=W)
    GPD = T.dalton_vision(GP)
    CAND = np.array((1.0, 0.80, 0.52), np.float32)                                                 # candlelight: far less blue
    GPC = Image.fromarray((np.asarray(GP, np.float32) * CAND).clip(0, 255).astype(np.uint8)); GPCD = T.dalton_vision(GPC)
    def warm_left(im_a, im_b, u):
        """im_b (candle-lit) spreads in from a flame at the left edge"""
        if u <= 0: return im_a
        m = np.clip((u * 2.6 - XX_ / W * 1.6), 0, 1)[..., None]
        return Image.fromarray((np.asarray(im_a, np.float32) * (1 - m) + np.asarray(im_b, np.float32) * m).astype(np.uint8))
    def flame_glow(im, t, k=1.0):
        fl = 1 + 0.05 * np.sin(t * 7.1) + 0.03 * np.sin(t * 11.3 + 1)
        g = 1 + k * 0.35 * fl * np.exp(-(XX_ / 520) ** 2 - ((YY_ - 700) / 600) ** 2)
        return Image.fromarray((np.asarray(im, np.float32) * g[..., None] * np.array((1.0, 0.93, 0.8))).clip(0, 255).astype(np.uint8))
    run(43, "object", lambda t, d: zoom_to(GP, t, d, 1.0, 1.06, 960, 540), move=PUSH(1.06), src="SIMULATION · BRETTEL, VIENOT & MOLLON 1997 · MACHADO 2009", scale="medium", extra={"real_share": 1.0})
    tcmp = W_("computed", 44)
    def f44(t, d):
        im = zoom_to(GP, t, d, 1.06, 1.16, 960, 540); dvz = zoom_to(GPD, t, d, 1.06, 1.16, 960, 540)       # v6: a fuller push (gate D22)
        if t > tcmp: im = T.dv_wipe(im, ease((t - tcmp) / 1.2), dv=dvz)
        dd = ImageDraw.Draw(im); f_ = ffont("mono", 30)
        if t < tcmp + 0.3: dd.rounded_rectangle((60, 940, 260, 990), 5, fill=T.CREAM); dd.text((80, 948), "TYPICAL", font=f_, fill=INK)
        if t > tcmp + 0.6:
            tx_ = "SIMULATED · NO M"; tw = dd.textlength(tx_, font=f_); dd.rounded_rectangle((W - tw - 100, 940, W - 60, 990), 5, fill=T.CREAM); dd.text((W - tw - 80, 948), tx_, font=f_, fill=INK)
        return im
    run(44, "object", f44, move=PUSH(1.14), src="SIMULATION · BRETTEL, VIENOT & MOLLON 1997 · MACHADO 2009", scale="medium", extra={"real_share": 1.0, "continues": True})
    tlc = W_("light", 45)
    run(45, "object", lambda t, d: flame_glow(warm_left(zoom_to(GPD, t, d, 1.16, 1.21, 960, 540), zoom_to(GPCD, t, d, 1.16, 1.21, 960, 540), ease((t - tlc) / 2.0)), t, ease((t - tlc) / 0.6)),
        move=PUSH(1.14), src="SIMULATION · BRETTEL, VIENOT & MOLLON 1997 · MACHADO 2009", scale="medium", extra={"real_share": 0.9, "continues": True})
    FLC = (int(GP.width * 0.55), int(GP.height * 0.45))
    run(46, "object", lambda t, d: flame_glow(zoom_to(GPCD, t, d, 1.21, 1.40, 960, 540), t, 0.8),
        move=PUSH(1.16), src="SIMULATION · BRETTEL, VIENOT & MOLLON 1997 · MACHADO 2009", scale="close", extra={"real_share": 0.9, "breath": True, "continues": True})

    # ---- 47 the witness: three real pelargoniums from a period plate; the citation prints in; push to the pink one
    pl = page(PELARG); PLf = fit(pl, h=1040); PP = T._ground().copy(); pox = 300; PP.paste(PLf, (pox, 20))
    PINK = (pox + 0.5 * PLf.width, 20 + 0.35 * PLf.height)
    thn = W_("hunt", 47)
    def f47(t, d):
        im = lamp(zoom_to(PP, t, d, 1.0, 1.12, PINK[0], PINK[1]), t, d, 500, 900, 260)
        if t > thn:
            u = ease((t - thn) / 0.4); dd = ImageDraw.Draw(im); col = tuple(int(v * u + 30 * (1 - u)) for v in T.CREAM)
            dd.text((pox + PLf.width + 70, 640), "Hunt, Dulai, Bowmaker & Mollon", font=ffont("serif", 46), fill=col)
            dd.text((pox + PLf.width + 70, 712), "SCIENCE · 1995", font=ffont("mono", 32), fill=col)
        return im
    run(47, "painting", f47, move=PUSH(1.12), src="PELARGONIUMS · FLORICULTURAL CABINET · C. 1840", scale="medium", extra={"real_share": 1.0})

    # ---- 48 that person's words: two panels, day and candle; the words print in as said (IM Fell italic)
    PW, PH_ = 820, 620
    _w = int(W * PH_ / H); _x = (_w - PW) // 2
    PD = GPD.resize((_w, PH_)).crop((_x, 0, _x + PW, PH_)); PC = GPCD.resize((_w, PH_)).crop((_x, 0, _x + PW, PH_))
    tsk, twa, trd48 = W_("sky", 48), W_("washed", 48), W_("red", 48)
    def f48(t, d):
        im = T._ground().copy(); im.paste(PD, (110, 220)); im.paste(PC, (990, 220))
        dd = ImageDraw.Draw(im); ff = ImageFont.truetype(T.FONT["fell_i"], 54); fm = ffont("mono", 28)
        dd.text((110 + PW / 2, 192), "BY DAY", font=fm, fill=T.CREAM, anchor="mm"); dd.text((990 + PW / 2, 192), "BY CANDLELIGHT", font=fm, fill=T.CREAM, anchor="mm")
        if t > tsk: dd.text((110 + PW / 2, 905), "“like the sky”", font=ff, fill=T.CREAM, anchor="mm")
        if t > twa: dd.text((110 + PW / 2, 975), "“a little washed out”", font=ff, fill=T.CREAM, anchor="mm")
        if t > trd48: dd.text((990 + PW / 2, 905), "“red”", font=ff, fill=T.CREAM, anchor="mm")
        return im
    run(48, "object", lit(f48, push=0.03, drift=(10, 0)), move=PUSH(1.03), src="HUNT ET AL. · SCIENCE · 1995", scale="wide", extra={"real_share": 0.7, "voice": True})

    # ---- 49 Dalton's own page by candle: "sky-blue by day" and "astonishingly changed" ring in cobalt
    P49, (pmp,) = compose([(DALTON30, (520, 470, 1600, 830), 1700, (960, 540))])
    def ring_box(phrase):
        pw = _page_seq(DALTON30, (520, 470, 1600, 830), phrase)
        xs = [pmp(w[1], w[2]) for w in pw] + [pmp(w[1] + w[3], w[2] + w[4]) for w in pw]
        return (min(x for x, _ in xs) - 22, min(y for _, y in xs) - 16, max(x for x, _ in xs) + 22, max(y for _, y in xs) + 16)
    RB1, RB2 = ring_box("sky-blue by day"), ring_box("astonishingly changed")
    tdes, tcan = W_("described", 49), W_("candle", 49)
    def f49(t, d):
        im = flame_glow(zoom_to(P49, t, d, 1.0, 1.05, 960, 540), t, 0.6)
        for bx_, tt in ((RB1, tdes), (RB2, tcan)):
            if t > tt:
                u = ease((t - tt) / 0.5); dd = ImageDraw.Draw(im); s_ = 1.0 + 0.05 * ease(t / d)
                x0, y0 = zmap(bx_[0], bx_[1], 960, 540, s_); x1, y1 = zmap(bx_[2], bx_[3], 960, 540, s_)
                dd.arc((x0, y0, x1, y1), -90, -90 + 360 * u, fill=T.COBALT, width=6)
        return im
    run(49, "document", f49, move=PUSH(1.05), src="DALTON · ON THE VISION OF COLOURS · 1798, P. 30", scale="medium", extra={"real_share": 1.0})

    # ---- 50 the limit: the fold line returns, real swatches stacked on it like a map
    tmap = W_("map", 50)
    def f50(t, d):
        sc = K.Scene(FOLD)
        for j, k_ in enumerate(ORDER):
            side, s_, _ = SW[k_]; x = (FX0 + 170) if side == "A" else (FX1 - 170)
            rank = [i for i, kk in enumerate(ORDER) if SW[kk][0] == side].index(j); u = ease((t - 0.2 - 0.12 * j) / 0.4)
            sc.add(DS.piece(s_.resize((90, 90)), 90, 0, border=5, torn="none", seed=80 + j, shadow=False), (x + (rank % 2) * 26 - 13, FY - 80 - rank * 70 - 40 * (1 - u)), z=0.97, lift=0.05 + 0.2 * (1 - u), alpha=min(1, u * 2))
        return sc.render(cam=(960, 520, 1.0 + 0.04 * ease(t / d)), lamp=(800, 240, 950, 0.3), t=t, focus=0.97, dof=2.0, dust=0.0)
    run(50, "diagram", f50, move=PUSH(1.04), src=None, scale="wide", extra={"real_share": 0.5, "keep_tab": True, "returns": "the fold sheet", "adds": "real swatches stacked on each side"})

    # ---- 51 what you see is yours: the simulated print fades ink by ink until only the plate-mark is left
    PMW, PMH = 1100, 700
    SIMP = np.asarray(GPD.resize((int(W * PMH / H), PMH)).crop((0, 0, PMW, PMH)), np.float32) / 255
    CMY = 1 - SIMP
    def f51(t, d):
        g = np.ones((H, W, 3), np.float32) * np.array(PAPER, np.float32) * (0.95 + 0.06 * T.PAPER_TEX[..., None])
        x0, y0 = (W - PMW) // 2, (H - PMH) // 2 - 20
        ky = 1 - ease((t - 0.8) / 1.4); km = 1 - ease((t - 2.0) / 1.4); kc = 1.0                 # v2: the last ink (cyan) holds; no empty plate
        c = CMY * np.array((kc, km, ky), np.float32)
        g[y0:y0 + PMH, x0:x0 + PMW] *= (1 - c)
        sh = np.zeros((H, W), np.float32); sh[y0 - 30:y0 + PMH + 30, x0 - 30:x0 + PMW + 30] = 1
        e_ = gaussian_filter(sh, 3); emb = np.clip(np.gradient(e_, axis=0) + np.gradient(e_, axis=1), -0.3, 0.3)
        g *= (1 + emb[..., None] * 0.9)
        return Image.fromarray(g.clip(0, 255).astype(np.uint8))
    run(51, "reconstruction", lit(f51, push=0.015, drift=(70, 16)), move=MOVE_V["drift"], src="RECONSTRUCTION", scale="wide", extra={"real_share": 0.3, "keep_tab": True, "new_move": "a print fades ink by ink to its last ink"})

    # ---- 52 a geranium in a window: the Dalton-vision line stops halfway
    if os.path.exists(WINBOX):
        WB = T.cover(WINBOX); WBD = T.dalton_vision(WB); tws = W_("window", 52)
        run(52, "place", lambda t, d: T.dv_wipe(zoom_to(WB, t, d, 1.0, 1.05, 960, 540), 0.5 * ease((t - tws) / 1.2), dv=zoom_to(WBD, t, d, 1.0, 1.05, 960, 540)) if t > tws else zoom_to(WB, t, d, 1.0, 1.05, 960, 540),
            move=PUSH(1.05), src="GERANIUMS IN A WINDOW · TODAY", scale="wide", extra={"real_share": 1.0})
    else:
        def f52(t, d):
            im = T._ground().copy(); mono_cap(im, "S52 · WAITING FOR THE WINDOW-BOX PHOTO", 960, 540, 40, col=T.CREAM); return im
        run(52, "place", f52, move=LOCKM, src=None, scale="wide", extra={"real_share": 1.0, "pending": True})

    # ---- 53 verdict: the suspects board; THE CONES is stamped; THE BRAIN waits
    tex = W_("explain", 53)
    BOARD = T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": 1, "q5": 1})
    rx_, ry_ = T.PATH_XY["retina"]
    def f53(t, d):
        im = lamp(zoom_to(BOARD, t, d, 1.35, 1.42, 1500, 520), t, d, 1300, 1600, 380, k=0.4)
        if t > tex:
            u = min(1.0, spring((t - tex) / 0.35, 9, 5)); st = Image.new("RGBA", (460, 120), (0, 0, 0, 0)); sd3 = ImageDraw.Draw(st)
            sd3.rounded_rectangle((6, 6, 454, 114), 10, outline=(255, 72, 150, int(230 * min(1, u * 2))), width=8)
            sd3.text((230, 60), "THE CONES", font=ffont("mono", 52), fill=(255, 72, 150, int(235 * min(1, u * 2))), anchor="mm")
            st = st.rotate(-6, expand=True, resample=Image.BICUBIC).resize((int(st.width * (1.3 - 0.3 * u)), int(st.height * (1.3 - 0.3 * u))))
            x, y = zmap(rx_, ry_ + 105, 1500, 520, 1.35 + 0.07 * ease(t / d)); ia = im.convert("RGBA"); ia.alpha_composite(st, (int(x - st.width / 2), int(y - st.height / 2))); im = ia.convert("RGB")
        return im
    run(53, "reconstruction", f53, move=PUSH(1.42), src=None, scale="wide", extra={"real_share": 0.0, "keep_tab": True})

    # ---- 54 the hinge: three riso threads run from the cones to the optic disc and out of frame into the dark
    DISC = (rox + 0.60 * RT.width, 20 + 0.10 * RT.height)
    rng54 = np.random.default_rng(54)
    PATHS = []
    for k_ in range(3):
        p0 = (FOV[0] - 80 + 80 * k_, FOV[1] + (34 if k_ == 1 else 0)); n = 60
        xs = np.linspace(p0[0], DISC[0], n) + gaussian_filter(rng54.normal(0, 18, n), 4) * np.sin(np.linspace(0, np.pi, n))
        ys = np.linspace(p0[1], DISC[1], n) + gaussian_filter(rng54.normal(0, 18, n), 4) * np.sin(np.linspace(0, np.pi, n))
        xs = np.concatenate([xs, np.linspace(DISC[0], W + 80, 20)]); ys = np.concatenate([ys, np.linspace(DISC[1], -80 + 30 * k_, 20)])
        PATHS.append(list(zip(xs, ys)))
    TH = [(255, 72, 150), (90, 190, 120), (70, 120, 220)]
    tsom = W_("somewhere", 54)
    def f54(t, d):
        im = zoom_to(RP2, t, d, 1.0, 1.04, 960, 540); s_ = 1.0 + 0.04 * ease(t / d)
        for k_, (dr_) in enumerate((L_D, M_D, S_D)):
            x, y = zmap(FOV[0] - 80 + 80 * k_, FOV[1] + (34 if k_ == 1 else 0), 960, 540, s_); im = disc_print(im, x, y, 24, dr_, k=1.0)
        dd = ImageDraw.Draw(im); u = ease((t - tsom + 0.6) / 2.2) if t > tsom - 0.6 else 0.0
        for k_, pth in enumerate(PATHS):
            m = max(2, int(len(pth) * u))
            if u > 0: dd.line([zmap(px, py, 960, 540, s_) for px, py in pth[:m]], fill=TH[k_], width=6, joint="curve")
        return im
    run(54, "object", f54, move=PUSH(1.04), src="A HUMAN RETINA · TODAY · CDC", scale="wide", extra={"real_share": 0.8, "returns": "the real retina of shot 28", "adds": "three riso threads run to the optic disc"})

    # ---- 55 where does that happen? a lantern throws a warm disc; inside it the dark shape from the case board, unlabelled
    # v3 (14 Dec): an Adobe Firefly linocut magic lantern (lantern_v2); its yellow beam opens on "where", the dark '?' printed inside it
    L55 = (0.8, (985, 530), (700, 540)); INK55 = ff_place("ch6_lantern_v2.png", *L55)[0]
    lx55, ly55 = ff_pt((1180, 560), *L55)
    Q55 = T.text_cov("?", ffont("serif", 380), 1480, ly55)
    tw55 = W_("where", 55)
    def f55(t, d):
        u = ease((t - tw55 + 0.3) / 0.5); x1 = lx55 + (1880 - lx55) * u
        cone = Image.new("L", (W, H), 0)
        ImageDraw.Draw(cone).polygon([(lx55, ly55 - 38), (x1, ly55 - 40 - 300 * u), (x1, ly55 + 40 + 300 * u), (lx55, ly55 + 38)], fill=235)
        cone = gaussian_filter(np.asarray(cone, np.float32) / 255, 2.0)
        q = Q55 * ease((t - tw55 - 0.35) / 0.4) * 0.9
        return paper_print(np.maximum(INK55, q), extra={"yellow": cone * (1 - q)}, seed=55)
    run(55, "reconstruction", lit(f55, push=0.03, drift=(10, 0)), move=PUSH(1.03), src="ILLUSTRATION", scale="wide", extra={"real_share": 0.0, "keep_tab": True, "ai": "Adobe Firefly"})


build6()
for it in UL_ITEMS:
    for sh in META["shots"]:
        if sh["t0"] - 1e-3 <= it["t_film"][0] < sh["t0"] + sh["dur"]:
            sh["text"].append({"kind": "underline", "anim": "words", "t_in": round(it["t_film"][0] - sh["t0"], 2), "t_out": round(it["t_film"][1] - sh["t0"], 2),
                               "box": it["box"], "spoken": it["spoken"]}); break
META.update({"film": "WCL-FILM", "rulebook": "v6-2026-12-13", "style_sheet": "v1-2026-12-13", "legacy_plan": False, "chapter": 6})
json.dump({**META, "science": True, "returns_carry": 0.0, "ref_mean_shot": 3.7}, open(f"{OUT}/ch6_meta.json", "w"), indent=1)
print("frames", NF[0], "END", END, "shots", len(META["shots"]))
