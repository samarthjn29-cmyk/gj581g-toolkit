#!/usr/bin/env python3
"""Makeable reference frames for Sam's taste board (13 Dec 2026).

Every frame here is MADE by this script from real public-domain or free material we already hold
(ch6 sources), so each one is proof that we can make it. Sam marks each like / dislike; the marks feed
library/rules/taste/TASTE_BOARD.json.  usage: make_refs.py SRC_DIR FONT_DIR OUT_DIR
"""
import sys, os, json, math
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageOps, ImageChops

SRC, FONTS, OUT = sys.argv[1:4]
os.makedirs(OUT, exist_ok=True)
W, H = 1920, 1080
rng = np.random.default_rng(7)

# ---- palette (WCL drums + paper) ----
PAPER = (242, 234, 216); KEY = (28, 26, 30); PINK = (255, 72, 176); AQUA = (0, 169, 200)
YELLOW = (255, 214, 0); COBALT = (38, 70, 160); NIGHT = (22, 22, 26); WARM = (196, 120, 60)

def F(name, size): return ImageFont.truetype(os.path.join(FONTS, name), size)
SERIF = lambda s: F('fraunces-latin-400-normal.ttf', s)
SERIF_B = lambda s: F('fraunces-latin-600-normal.ttf', s)
SERIF_I = lambda s: F('fraunces-latin-400-italic.ttf', s)
MONO = lambda s: F('ibm-plex-mono-latin-500-normal.ttf', s)
FELL = lambda s: F('fell-italic.ttf', s)

def src(name, mode='RGB'): return Image.open(os.path.join(SRC, name)).convert(mode)

def fit(im, w=W, h=H, cx=0.5, cy=0.5, zoom=1.0):
    """cover-crop im to w x h around (cx, cy) fractions, with extra zoom."""
    s = max(w / im.width, h / im.height) * zoom
    im = im.resize((max(1, int(im.width * s)), max(1, int(im.height * s))), Image.LANCZOS)
    x = int(min(max(cx * im.width - w / 2, 0), im.width - w)); y = int(min(max(cy * im.height - h / 2, 0), im.height - h))
    return im.crop((x, y, x + w, y + h))

def paper(w=W, h=H, col=PAPER, amt=10):
    n = rng.normal(0, 1, (h // 2, w // 2)).astype(np.float32)
    n = np.array(Image.fromarray(((n * 40) + 128).clip(0, 255).astype(np.uint8)).resize((w, h), Image.BICUBIC).filter(ImageFilter.GaussianBlur(1.2)), np.float32) - 128
    fib = rng.normal(0, 1, (h, w)).astype(np.float32) * 3
    a = np.array(col, np.float32)[None, None, :] + (n[..., None] * amt / 40) + fib[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def grain(im, amt=7):
    a = np.array(im, np.float32); a += rng.normal(0, amt, a.shape[:2])[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))

def vignette(im, k=0.35):
    y, x = np.mgrid[0:im.height, 0:im.width]; d = np.sqrt(((x - im.width / 2) / (im.width / 2)) ** 2 + ((y - im.height / 2) / (im.height / 2)) ** 2)
    m = (1 - k * np.clip(d - 0.35, 0, 1) ** 1.5)[..., None]
    return Image.fromarray((np.array(im, np.float32) * m).clip(0, 255).astype(np.uint8))

def level(g, lo=16, hi=240):
    a = np.array(g, np.float32); p1, p99 = np.percentile(a, 1), np.percentile(a, 99)
    a = (a - p1) / max(1, p99 - p1); return Image.fromarray((lo + a.clip(0, 1) * (hi - lo)).astype(np.uint8))

def ink(ground, mask, col, opacity=1.0):
    """multiply an ink colour through mask (L, 255 = full ink) onto ground."""
    g = np.array(ground, np.float32) / 255; m = np.array(mask, np.float32)[..., None] / 255 * opacity
    c = np.array(col, np.float32)[None, None, :] / 255
    out = g * (1 - m) + g * c * m
    return Image.fromarray((out * 255).clip(0, 255).astype(np.uint8))

def rough(mask, amt=1.6):
    """ink-edge breakup: blur + noise + threshold."""
    a = np.array(mask.filter(ImageFilter.GaussianBlur(amt)), np.float32)
    a += rng.normal(0, 26, a.shape); return Image.fromarray(((a > 128) * 255).astype(np.uint8))

def speckle(mask, density=0.05):
    a = np.array(mask, np.float32); holes = rng.random(a.shape) < density
    holes = np.array(Image.fromarray((holes * 255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3))) > 0
    a[holes] *= 0.25; return Image.fromarray(a.astype(np.uint8))

def halftone(g, cell=9, angle=15):
    """classic dot screen of an L image -> L mask (255 = ink)."""
    g = np.array(g, np.float32) / 255; h, w = g.shape
    y, x = np.mgrid[0:h, 0:w].astype(np.float32); t = math.radians(angle)
    u = (x * math.cos(t) + y * math.sin(t)) / cell; v = (-x * math.sin(t) + y * math.cos(t)) / cell
    du = (u - np.round(u)); dv = (v - np.round(v)); d = np.sqrt(du ** 2 + dv ** 2)
    dark = 1 - g; r = np.sqrt(dark / math.pi) * 1.05
    return Image.fromarray(((d < r) * 255).astype(np.uint8))

def text(d, xy, s, font, fill, anchor='la', spacing=8):
    d.multiline_text(xy, s, font=font, fill=fill, anchor=anchor, spacing=spacing)

def tab(im, s, dark=True):
    """mono caps source tab, quiet, top right (W10)."""
    d = ImageDraw.Draw(im); f = MONO(19); tw = d.textlength(s, font=f)
    x1, y0 = W - 54, 46; x0 = x1 - tw - 28
    d.rectangle((x0, y0, x1, y0 + 34), fill=(20, 20, 22) if dark else (232, 222, 200))
    d.text((x0 + 14, y0 + 7), s, font=f, fill=(225, 218, 200) if dark else (60, 56, 52))
    return im

def shadow_paste(base, im, xy, off=(14, 18), blur=18, alpha=110):
    sh = Image.new('L', base.size, 0); ImageDraw.Draw(sh).rectangle((xy[0] + off[0], xy[1] + off[1], xy[0] + off[0] + im.width, xy[1] + off[1] + im.height), fill=alpha)
    sh = sh.filter(ImageFilter.GaussianBlur(blur)); base = ink(base, sh, (0, 0, 0)); base.paste(im, xy); return base

def wobble_line(d, pts, col, width=6, amp=1.6, seed=0):
    r = np.random.default_rng(seed); out = []
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        n = max(2, int(math.hypot(x1 - x0, y1 - y0) / 6))
        for i in range(n):
            t = i / n; out.append((x0 + (x1 - x0) * t + r.normal(0, amp), y0 + (y1 - y0) * t + r.normal(0, amp)))
    out.append(pts[-1])
    for i, (a, b) in enumerate(zip(out, out[1:])):
        d.line((a, b), fill=col, width=max(2, int(width + 1.5 * math.sin(i / 7))))

def ring(d, box, col, width=6, seed=1):
    r = np.random.default_rng(seed); cx, cy = (box[0] + box[2]) / 2, (box[1] + box[3]) / 2; rx, ry = (box[2] - box[0]) / 2, (box[3] - box[1]) / 2
    pts = []
    for i in range(0, 400):
        t = i / 360 * 2 * math.pi - 0.4; k = 1 + 0.04 * math.sin(3 * t) + r.normal(0, 0.004)
        pts.append((cx + rx * k * math.cos(t), cy + ry * k * math.sin(t)))
    for i, (a, b) in enumerate(zip(pts, pts[1:])): d.line((a, b), fill=col, width=int(width + 2 * math.sin(i / 50)))

def underline(d, x0, x1, y, col=COBALT, width=7, seed=2):
    wobble_line(d, [(x0, y), (x1, y + 3)], col, width, 1.0, seed)

def misreg(mask, dx, dy): return ImageChops.offset(mask, dx, dy)

FR = {}  # id -> dict(meta)
def save(fid, im, **meta):
    im = grain(im, meta.pop('grain', 6))
    im.save(os.path.join(OUT, f'{fid}.jpg'), quality=90); FR[fid] = meta; print('made', fid)

men = src('SRC-194_labormen_1926_loc.jpg', 'L')
ger = src('SRC-195_geranium_window_box.jpg')
dal = src('SRC-191_dalton1798_p31.jpg')
gal = src('SRC-190_galton1892_fingerprints_plate.jpg')
joh = src('SRC-189_johnson1755_v2_p0090.jpg'); joh2 = src('SRC-189_johnson1755_v2_p0091.jpg')
kar = src('karyo_xy.png', 'L')

# ===================== A. Archive and documents =====================
# R01 one man kept warm, the rest fall to grey (archive spotlight without covering anyone)
b = level(fit(men, cx=0.52, cy=0.45, zoom=1.08)).convert('RGB')
gray = ImageOps.colorize(ImageOps.grayscale(b), (20, 20, 24), (98, 98, 100))
warm = ImageOps.colorize(ImageOps.grayscale(b), (40, 24, 12), (255, 236, 200))
m = Image.new('L', (W, H), 0); ImageDraw.Draw(m).ellipse((1090, 110, 1300, 930), fill=255); m = m.filter(ImageFilter.GaussianBlur(28))
im = Image.composite(warm, gray, m); im = vignette(im, 0.5); tab(im, 'BRITISH LABOURMEN · NEW YORK · 1926')
d = ImageDraw.Draw(im); text(d, (110, 880), 'Maybe it’s you.', SERIF_I(74), (245, 236, 214))
save('R01', im, family='archive', title='One face kept warm, the rest fall to grey', how='Real 1926 photo; tone mask only, nobody covered; slow push to the face', precedent='Search Party / Vox: isolate one person in a group photo', real=0.95)

# R02 document close-up, straight, cobalt underline on the read words, key line in our type
pg = level(ImageOps.grayscale(fit(dal, 1160, 1080, cx=0.5, cy=0.42, zoom=1.0)))
pg = ImageOps.colorize(pg, (34, 28, 24), PAPER)
im = paper(col=(30, 28, 30), amt=6); im = shadow_paste(im, pg, (90, 0), off=(18, 0), blur=26)
d = ImageDraw.Draw(im)
underline(d, 300, 900, 632, width=7)
text(d, (1330, 360), 'Dalton,\n1798:', SERIF_B(70), (240, 232, 214))
text(d, (1330, 560), '“that part of the image\nwhich others call red\nappears to me little more\nthan a shade”', FELL(40), (214, 206, 190), spacing=14)
tab(im, 'DALTON · EXTRAORDINARY FACTS · 1798 · P. 31')
save('R02', im, family='document', title='Page straight, underline drawn as the words are read', how='Real 1798 page, levelled; cobalt hand line; key words set beside it', precedent='Vox / Johnny Harris document highlight', real=0.85)

# R03 two-page spread with a cobalt pencil ring around one entry
sp = Image.new('RGB', (joh.width * 2, joh.height), PAPER); sp.paste(joh, (0, 0)); sp.paste(joh2.resize(joh.size), (joh.width, 0))
sp = fit(sp, cx=0.5, cy=0.18, zoom=1.9); sp = ImageOps.colorize(level(ImageOps.grayscale(sp)), (40, 32, 26), (236, 226, 204))
im = vignette(sp, 0.55); d = ImageDraw.Draw(im); ring(d, (1080, 760, 1330, 1010), COBALT, 7)
tab(im, 'JOHNSON · A DICTIONARY OF THE ENGLISH LANGUAGE · 1755', dark=False)
save('R03', im, family='document', title='Pencil ring on the real page, one letter in the margin', how='Real 1755 spread, close crop; cobalt ring and margin note, drawn on', precedent='Johnny Harris marker-on-document', real=0.9)

# R04 macro detail crop with shallow depth of field
dt = fit(gal, cx=0.38, cy=0.36, zoom=3.2)
blur = dt.filter(ImageFilter.GaussianBlur(9)); y = np.linspace(-1, 1, H)[:, None] * np.ones((1, W))
m = Image.fromarray((np.clip(1 - np.abs(y + 0.05) * 1.6, 0, 1) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(30))
im = Image.composite(dt, blur, m); im = ImageOps.colorize(level(ImageOps.grayscale(im)), (36, 26, 20), (246, 236, 214)); im = vignette(im, 0.45)
tab(im, 'GALTON · FINGER PRINTS · 1892', dark=False)
save('R04', im, family='document', title='Macro on a real plate, focus falling off', how='Real 1892 plate, 3x crop, depth-of-field band', precedent='Phil Edwards / Howtown close detail', real=1.0)

# R05 key line as big type over the dimmed real page
bg = ImageOps.colorize(level(ImageOps.grayscale(fit(joh, cx=0.4, cy=0.3, zoom=2.4))), (12, 12, 14), (70, 66, 60)).filter(ImageFilter.GaussianBlur(2))
im = vignette(bg, 0.5); d = ImageDraw.Draw(im)
text(d, (150, 330), 'Stray DNA can add a gene.', SERIF_B(96), (246, 238, 220))
text(d, (150, 470), 'It can’t easily delete one.', SERIF_B(96), PINK)
save('R05', im, family='type', title='The key line written on screen, over the real page', how='Our type (Fraunces) over a dimmed real page', precedent='Vox / Polymatter kinetic key line', real=0.5)

# ===================== B. Linocut =====================
def gouge_ground(w, h, col_bg, col_ink, step=11, seed=3):
    """carved background: wavy horizontal gouge strokes left in ink."""
    r = np.random.default_rng(seed); im = Image.new('RGB', (w, h), col_bg); d = ImageDraw.Draw(im)
    for y in range(0, h, step):
        x = -20
        while x < w:
            L = r.integers(60, 220); th = r.integers(2, 5); yy = y + r.normal(0, 1.2)
            d.line((x, yy, x + L, yy + r.normal(0, 2)), fill=col_ink, width=int(th)); x += L + r.integers(8, 40)
    return im

def lino_mask(g, thr, blur=2.2, rough_amt=1.4):
    a = g.filter(ImageFilter.GaussianBlur(blur)); m = a.point(lambda v: 255 if v < thr else 0); return speckle(rough(m, rough_amt), 0.015)

# R06 linocut of the real geranium photo: solid key, gouge-line midtones, pink block
gf = fit(ger, cx=0.77, cy=0.72, zoom=2.0); g = np.array(ImageOps.grayscale(gf).filter(ImageFilter.GaussianBlur(2.5)), np.float32)
hsv = np.array(gf.convert('HSV'), np.float32); pinkm = ((((hsv[..., 0] > 200) | (hsv[..., 0] < 12)) & (hsv[..., 1] > 60)) * 255).astype(np.uint8)
pinkm = rough(Image.fromarray(pinkm).filter(ImageFilter.MaxFilter(7)).filter(ImageFilter.MinFilter(3)), 2.5)
yy = np.mgrid[0:H, 0:W][0].astype(np.float32); wave = yy + 4 * np.sin(np.mgrid[0:H, 0:W][1] / 90.0)
stripe = (np.mod(wave, 12) / 12.0)  # 0..1 across each gouge line
tone = np.clip((g - 40) / 150, 0, 1)  # 0 dark .. 1 light
keyink = (stripe > tone * 0.95) & (tone < 0.9)
keym = speckle(rough(Image.fromarray((keyink * 255).astype(np.uint8)), 0.9), 0.01)
im = paper(); im = ink(im, keym, KEY, 0.93); im = ink(im, speckle(pinkm, 0.02), PINK, 0.95)
tab(im, 'A WINDOW BOX · TODAY · PHOTO, PRINTED AS LINO', dark=False)
save('R06', im, family='linocut', title='Real photo cut as a linocut: solid blacks, gouge-line greys, one pink block', how='Real geranium photo -> key block with carved line tones + pink block', precedent='Linocut animation study (8 Dec): reduction prints in motion', real=0.7)

# R07 linocut type card: carved letters, uneven ink
im = paper(); m = Image.new('L', (W, H), 0); d = ImageDraw.Draw(m)
d.text((W / 2, H / 2 - 30), 'THE FOLD', font=F('archivo-latin-800-normal.ttf', 250), fill=255, anchor='mm')
m = speckle(rough(m, 2.4), 0.04)
carve = gouge_ground(W, H, (0, 0, 0), (255, 255, 255), 16, 9); cm = ImageOps.grayscale(carve).point(lambda v: 255 if v > 128 else 0)
blockm = Image.new('L', (W, H), 0); ImageDraw.Draw(blockm).rectangle((140, 250, W - 140, 790), fill=255); blockm = rough(blockm, 3)
bg = ImageChops.subtract(blockm, ImageChops.multiply(cm, blockm)); bg = ImageChops.subtract(bg, m)
im = ink(im, bg, COBALT, 0.95); d = ImageDraw.Draw(im)
text(d, (W / 2, 880), 'two numbers instead of three', SERIF_I(46), (60, 52, 48), anchor='mm')
save('R07', im, family='linocut', title='Key word as a carved lino block', how='Type knocked out of a carved block, gouge marks left in', precedent='Linocut title plates (letterpress-free)', real=0.0)

# R08 linocut diagram: the two X chromosomes carved, M band missing
k = kar.crop((int(kar.width * 0.66), int(kar.height * 0.05), int(kar.width * 0.86), int(kar.height * 0.25)))
k = k.resize((int(k.width * 1.4), int(k.height * 1.4)), Image.LANCZOS)
im = gouge_ground(W, H, (34, 30, 30), (58, 52, 50), 12, 4); km = lino_mask(k, 120, 3, 2)
lay = Image.new('L', (W, H), 0); lay.paste(km, (W // 2 - k.width // 2, H // 2 - k.height // 2 - 20))
im = ink(Image.new('RGB', (W, H), (255, 255, 255)), Image.new('L', (W, H), 0), KEY); im = gouge_ground(W, H, NIGHT, (48, 44, 44), 12, 4)
yl = Image.new('RGB', (W, H), PAPER); im = Image.composite(yl, im, lay)
d = ImageDraw.Draw(im); text(d, (W // 2, 900), 'the long book, folded up', SERIF_I(50), (226, 218, 200), anchor='mm')
tab(im, 'CHROMOSOMES · LIGHT MICROSCOPE · TODAY')
save('R08', im, family='linocut', title='Real chromosome printed as a lino block on a carved night', how='Real karyotype cut-out as the block; labels in our type', precedent='Linocut motion study: carved ground, one bright block', real=0.6)

# ===================== C. Riso =====================
def riso_two(g, c1, c2, off=(5, -3), cell=7):
    g = level(g); m1 = halftone(g, cell, 15); m2 = halftone(ImageOps.autocontrast(g.point(lambda v: min(255, v * 1.25))), cell, 75)
    im = paper(); im = ink(im, misreg(m2, *off), c2, 0.9); im = ink(im, m1, c1, 0.9); return im

# R09 two-drum riso of the 1926 photo
im = riso_two(fit(men, cx=0.5, cy=0.42, zoom=1.05), KEY, AQUA, (6, -4), 5)
tab(im, 'BRITISH LABOURMEN · 1926', dark=False)
save('R09', im, family='riso', title='Archive photo printed in two riso drums, slightly off-register', how='Real photo -> key + aqua halftone, 6 px misregistration', precedent='Riso print family (Three Taxes round 3; WCL night scenes)', real=0.9)

# R10 riso chart: 1 in 100 as dots, one in cobalt, two drums
im = paper(); dm = Image.new('L', (W, H), 0); d = ImageDraw.Draw(dm)
for i in range(100):
    r_, c_ = divmod(i, 20); x = 420 + c_ * 56; y = 330 + r_ * 70
    if i != 57: d.ellipse((x - 19, y - 19, x + 19, y + 19), fill=255)
im = ink(im, misreg(rough(dm, 1.2), 4, 3), AQUA, 0.85); im = ink(im, rough(dm, 1.2), KEY, 0.25)
d = ImageDraw.Draw(im); x = 420 + 17 * 56; y = 330 + 2 * 70; d.ellipse((x - 21, y - 21, x + 21, y + 21), fill=PINK)
text(d, (420, 150), 'about 1 man in 100', SERIF_B(80), KEY); text(d, (420, 760), 'has no working M cone', SERIF_I(48), (80, 72, 66))
save('R10', im, family='riso', title='Number as a riso dot chart, one dot in pink', how='Drawn dots, two drums, misregistered; no figures of people', precedent='Isotype-style counts (Vox, Polymatter) in print form', real=0.0)

# R11 riso overprint: big pink type multiplied over a grey photo
g = level(ImageOps.grayscale(fit(ger, cx=0.3, cy=0.5, zoom=1.2)))
im = paper(); im = ink(im, halftone(g, 6, 45), KEY, 0.75)
tm = Image.new('L', (W, H), 0); ImageDraw.Draw(tm).text((W / 2, H / 2), 'pink?', font=SERIF_B(420), fill=255, anchor='mm')
im = ink(im, misreg(rough(tm, 1.5), 7, 5), PINK, 0.85)
save('R11', im, family='riso', title='Fluorescent pink type overprinted on a grey photo', how='Real photo in key halftone; pink drum word multiplied on top', precedent='Riso overprint (WCL drums)', real=0.6)

# R12 colour separation: the photo split into its three drums, mid-print
gf = fit(ger, cx=0.75, cy=0.7, zoom=1.6); a = np.array(gf, np.float32) / 255
cm = Image.fromarray(((1 - a[..., 0]) * 255).astype(np.uint8)); mm = Image.fromarray(((1 - a[..., 1]) * 255).astype(np.uint8)); ym = Image.fromarray(((1 - a[..., 2]) * 255).astype(np.uint8))
im = paper(); third = W // 3
layers = [(halftone(ImageOps.invert(ym), 7, 0), YELLOW), (halftone(ImageOps.invert(mm), 7, 45), PINK), (halftone(ImageOps.invert(cm), 7, 75), AQUA)]
for i, (lm, col) in enumerate(layers):
    keep = Image.new('L', (W, H), 0); ImageDraw.Draw(keep).rectangle((i * third, 0, W, H), fill=255)
    im = ink(im, ImageChops.multiply(lm, keep), col, 0.85)
d = ImageDraw.Draw(im)
for i, s in enumerate(['yellow', '+ pink', '+ aqua']): text(d, (i * third + 40, 980), s, MONO(30), (40, 36, 34))
save('R12', im, family='riso', title='A real photo built up drum by drum (colour separation)', how='Real photo separated into yellow, pink and aqua screens, revealed left to right', precedent='Colour separation plates (style pool)', real=0.8)

# R13 halftone dot breakup: push into the real plate until the dots show
dt = fit(gal, cx=0.62, cy=0.62, zoom=5.0); g = level(ImageOps.grayscale(dt))
im = paper(col=(244, 238, 224)); im = ink(im, halftone(g, 16, 20), KEY, 0.92)
im = ink(im, misreg(halftone(g, 16, 70), 5, 3), PINK, 0.35)
save('R13', im, family='riso', title='Push in until the print breaks into dots', how='Real 1892 plate at 5x, screen made visible', precedent='Halftone push-in (WCL ch5 shot 7, approved)', real=0.9)

# ===================== D. Diagrams and type =====================
# R14 Swiss grid L M S, M empty and unlit
im = paper(col=(236, 230, 214)); d = ImageDraw.Draw(im)
for x in (240, 760, 1280):
    d.line((x, 140, x, 940), fill=(190, 180, 166), width=2)
cols = [PINK, None, AQUA]; labels = ['L', 'M', 'S']; vals = [0.72, 0, 0.38]
for i, (x, c, l, v) in enumerate(zip((240, 760, 1280), cols, labels, vals)):
    text(d, (x + 20, 150), l, SERIF_B(150), KEY if c else (196, 188, 176))
    d.rectangle((x + 30, 400, x + 400, 900), outline=(60, 56, 52) if c else (200, 192, 180), width=4)
    if c:
        hm_ = Image.new('L', (W, H), 0); ImageDraw.Draw(hm_).rectangle((x + 34, 900 - int(496 * v), x + 396, 896), fill=255)
        im = ink(im, rough(hm_, 1.2), c, 0.9); d = ImageDraw.Draw(im)
text(d, (760 + 60, 600), 'never there', SERIF_I(54), (170, 160, 150))
save('R14', im, family='diagram', title='Swiss grid counters, one slot empty and unlit', how='Our grid and type; drum inks; recall of ch5 key image', precedent='Swiss grid (WCL ch5, approved)', real=0.0)

# R15 hand-inked diagram: three curves with wobble and ink texture on cream
im = paper(); d = ImageDraw.Draw(im)
wobble_line(d, [(200, 900), (1720, 900)], KEY, 5, 0.8, 11); wobble_line(d, [(200, 900), (200, 180)], KEY, 5, 0.8, 12)
for mu, sd, col, sd_ in ((560, 120, AQUA, 21), (1030, 170, (60, 150, 80), 22), (1180, 180, PINK, 23)):
    pts = [(x, 900 - 620 * math.exp(-((x - mu) / sd) ** 2 / 2)) for x in range(220, 1700, 18)]
    wobble_line(d, pts, col, 8, 1.4, sd_)
text(d, (560, 220), 'S', SERIF_B(60), AQUA, anchor='ma'); text(d, (1000, 200), 'M', SERIF_B(60), (60, 150, 80), anchor='ma'); text(d, (1230, 200), 'L', SERIF_B(60), PINK, anchor='ma')
text(d, (200, 940), 'shorter waves', MONO(26), (70, 64, 58)); text(d, (1720, 940), 'longer waves', MONO(26), (70, 64, 58), anchor='ra')
save('R15', im, family='diagram', title='Diagram drawn with a hand line, not a coded line', how='Varied line weight and wobble, drum colours, cream paper', precedent='Hand-inked diagrams (WCL ch5 v4c, approved)', real=0.0)

# ===================== E. Other print looks =====================
# R16 cyanotype of the real geranium
g = level(ImageOps.grayscale(fit(ger, cx=0.77, cy=0.7, zoom=2.2)))
im = ImageOps.colorize(ImageOps.invert(g), (16, 44, 110), (226, 238, 246)); im = ImageOps.colorize(g, (14, 40, 104), (214, 230, 240))
edge = Image.new('L', (W, H), 255); ImageDraw.Draw(edge).rectangle((70, 60, W - 70, H - 60), fill=0); edge = rough(edge.filter(ImageFilter.GaussianBlur(14)), 6)
im = Image.composite(paper(), im, edge)
save('R16', im, family='print', title='Cyanotype of a real photo, brushed edges', how='Real photo as a sun print; brushed paper margin', precedent='Cyanotype (WCL W6, Newton optics)', real=0.8)

# R17 contact sheet strip with grease-pencil box
im = paper(col=(28, 26, 26), amt=4); d = ImageDraw.Draw(im)
crops = [(0.18, 0.4), (0.33, 0.35), (0.48, 0.36), (0.62, 0.32), (0.8, 0.36)]
for i, (cx, cy) in enumerate(crops):
    fr = level(fit(men, 330, 420, cx=cx, cy=cy, zoom=2.4)).convert('RGB'); x = 110 + i * 345; y = 310
    im.paste(fr, (x, y)); d.text((x + 6, y + 430), f'{11 + i}A', font=MONO(22), fill=(230, 160, 40))
for x in range(60, W, 46):
    d.rounded_rectangle((x, 250, x + 24, 280), 4, fill=(232, 226, 210)); d.rounded_rectangle((x, 780, x + 24, 810), 4, fill=(232, 226, 210))
wob = Image.new('RGBA', (W, H)); dw = ImageDraw.Draw(wob); ring(dw, (790, 270, 1170, 770), (226, 40, 40), 9, 4)
im.paste(wob, (0, 0), wob)
save('R17', im, family='document', title='Contact sheet, one frame boxed in red grease pencil', how='Crops of the real photo as film frames; red box (allowed: it is the archive’s own mark)', precedent='Contact print (WCL ch6 S31, kept)', real=0.9)

# R18 mezzotint night: the geranium in the dark, light from the left
g = level(ImageOps.grayscale(fit(ger, cx=0.77, cy=0.72, zoom=2.4)))
y, x = np.mgrid[0:H, 0:W]; light = np.clip(1.45 - np.hypot((x - 760) / 1000, (y - 560) / 760), 0, 1) ** 1.2
a = np.array(g, np.float32) / 255 * light; dots = rng.random((H, W)) < (1 - a) ** 0.8
im = Image.fromarray(np.where(dots, 18, 0).astype(np.uint8) + (a * 230).astype(np.uint8)).convert('RGB')
im = ImageOps.colorize(ImageOps.grayscale(im), (10, 10, 14), (250, 226, 186))
save('R18', im, family='print', title='Mezzotint: the same flower at night, lit from the left', how='Real photo as a mezzotint dot field with one light', precedent='Mezzotint (Three Taxes round 3)', real=0.8)

json.dump(FR, open(os.path.join(OUT, 'refs.json'), 'w'), indent=1)
print(len(FR), 'frames')
