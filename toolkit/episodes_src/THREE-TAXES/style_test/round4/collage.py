#!/usr/bin/env python3
"""THREE-TAXES style test, round 2 (13 Dec 2026): "Paper & type".
Sam: frame B (the drawn room) is not our style; find the style Claude is best at.
The answer: no hand-drawn scenes. Real photographs cut out and printed in two inks (warm black halftone over one
spot colour), laid on warm paper with cut-paper colour shapes and big editorial type. Everything is either a real
photo, a typeset word, or a flat cut shape, which is what code does precisely and can do for any subject.
  A place    Cambridge at sunset: the sun (cut paper) sinks behind the spires, the stone's ink cools
  B room     the guitar in the corner; the lamp comes on, the room warms, the guitar throws a shadow
  C quote    Woolf, underlined word by word, the typewriter nearer the camera
  D idea     "three taxes: time, headroom and permission", each tag laid down on its word (shows diagrams)
usage: collage.py OUTDIR [A|B|C|D]
"""
import sys, os, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import build_test as bt
from build_test import W, H, FPS, ease, hexc, noise, paper, place, over, XX, YY, F, SRC

PAPER = hexc("#ECE2CB"); WHITE = hexc("#F7F1E2"); KRAFT = hexc("#C8A27A")
INK = hexc("#272120"); VERM = hexc("#D2462F"); OCHRE = hexc("#E2A43A"); SAGE = hexc("#7E9C8C")
SHOTS = [("A", 3.6), ("B", 4.2), ("C", 8.3), ("D", 5.0)]
QUOTE = bt.QUOTE; Q0, QW = bt.Q0, bt.QW
SERIF = F("InstrumentSerif-Regular.ttf"); SERIF_I = F("InstrumentSerif-Italic.ttf"); SANS = F("BricolageGrotesque.ttf")
TAX_LINE = "I think survival charges us three taxes: time, headroom and permission."
D0, DW = 0.35, 0.375


# ---------------------------------------------------------------- print treatments
def duo(rgb, alpha, spot, cell=6.0, lift=0.0, gain=1.0, spot_amt=0.85, margin=10, seed=1):
    """two-ink print: warm-black halftone (45 deg) over a flat spot-colour screen, slightly off register,
    on a white paper margin cut by hand around the subject. returns RGBA float32"""
    h, w = alpha.shape
    g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    g = np.clip((g - 0.04) / 0.92 * gain + lift, 0, 1)
    c = (1 - g) ** 1.15                                              # ink coverage
    yy, xx = np.mgrid[:h, :w].astype(np.float32)
    ca, sa = math.cos(math.radians(45)), math.sin(math.radians(45))
    u = (xx * ca - yy * sa) / cell; v = (xx * sa + yy * ca) / cell
    d = np.hypot(u - np.floor(u) - 0.5, v - np.floor(v) - 0.5) * cell
    r = np.sqrt(np.clip(c, 0, 1)) * cell * 0.66
    dots = np.clip(r - d + 0.5, 0, 1)
    dots = np.maximum(dots, np.clip((c - 0.82) * 6, 0, 1))          # solid blacks
    s = np.clip(c * 1.35 - 0.05, 0, 1) * spot_amt
    s = cv2.warpAffine(s, np.float32([[1, 0, 3], [0, 1, 2]]), (w, h), borderMode=cv2.BORDER_REPLICATE)   # off register
    s = cv2.GaussianBlur(s, (0, 0), 0.7)
    out = WHITE[None, None] * (1 - s[..., None] * (1 - spot / 255.0))
    out = out * (1 - dots[..., None] * 0.93) + INK * dots[..., None] * 0.93
    a_in = cv2.GaussianBlur(alpha.astype(np.float32), (0, 0), 0.8)
    if margin:
        wob = (noise(h, w, 18, seed, 2) - 0.5) * margin * 0.9
        dist = cv2.distanceTransform((alpha < 0.5).astype(np.uint8), cv2.DIST_L2, 5)
        a_out = np.clip(margin + wob - dist + 0.5, 0, 1)
        a_out = np.maximum(a_out, a_in)
    else:
        a_out = a_in
    out = WHITE * (1 - a_in[..., None]) + out * a_in[..., None]
    out = out * (1 + (noise(h, w, 2, seed + 7, 1)[..., None] - 0.5) * 0.06)
    return np.dstack([np.clip(out, 0, 255), a_out * 255]).astype(np.float32)


def cutpaper(mask, col, seed=3, rag=2.5, tex=0.07):
    """flat coloured paper cut along mask, with a slightly ragged edge and paper tooth"""
    h, w = mask.shape
    m = cv2.GaussianBlur(mask.astype(np.float32), (0, 0), 1.5) + (noise(h, w, 6, seed, 2) - 0.5) * rag * 0.12
    a = np.clip((m - 0.5) * 4 + 0.5, 0, 1)
    rgb = col[None, None] * (1 + (noise(h, w, 2, seed + 1, 1)[..., None] - 0.5) * tex + (noise(h, w, 200, seed + 2, 2)[..., None] - 0.5) * 0.05)
    return np.dstack([np.clip(rgb, 0, 255), a * 255]).astype(np.float32)


def type_rgba(text, font, size, col=INK, track=0, w=W, h=H, at=(0, 0)):
    fnt = ImageFont.truetype(font, size); im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x, y = at
    if track == 0: d.text((x, y), text, font=fnt, fill=tuple(int(c) for c in col) + (255,))
    else:
        for ch in text: d.text((x, y), ch, font=fnt, fill=tuple(int(c) for c in col) + (255,)); x += fnt.getlength(ch) + track
    a = np.asarray(im, np.float32).copy()
    a[..., 3] *= (0.9 + 0.1 * noise(h, w, 2, 91, 1))                  # letterpress: ink a touch uneven
    return a


def ground(seed=1):
    return paper(PAPER, 9, seed)[:H, :W].astype(np.float32)


def grade(fr, t, light=(0.30, 0.25), strength=1.0):
    r = np.hypot((XX - W * light[0]) / W, (YY - H * light[1]) / H)
    fr = fr * (0.86 + 0.20 * np.exp(-r * r * 2.2) * strength)[..., None]
    gr = (np.random.default_rng(int(t * FPS) + 5).random((H // 2, W // 2)).astype(np.float32) - 0.5)
    return fr + cv2.resize(gr, (W, H))[..., None] * 6


def lay(t, t0, dur=0.42):
    """a piece laid onto the page: settles from slightly above (scale, shadow) while it fades in"""
    k = ease((t - t0) / dur); return k, 1 + 0.035 * (1 - k), 6 + 22 * (1 - k)


def shade_shadow(rgba, k, off):
    return (off * 0.6, off, 5 + off * 0.3, 0.30 * k)


def label(fr, text, t, at, col=INK, size=26, t0=0.4):
    a = type_rgba(text.upper(), SANS, size, col, track=4, at=at)
    a[..., 3] *= ease((t - t0) / 0.5) * 0.9
    return over(fr, a)


# ---------------------------------------------------------------- A  Cambridge
def shot_A():
    im, a = bt.cambridge()
    warm = duo(im, a, OCHRE, cell=6.5, gain=1.05, margin=9, seed=11)
    cool = duo(im, a, SAGE, cell=6.5, gain=0.95, lift=-0.04, margin=9, seed=11)
    g = ground(2)
    sun_m = np.zeros((560, 560), np.uint8); cv2.circle(sun_m, (280, 280), 250, 1, -1)
    sun = cutpaper(sun_m, VERM, 21)
    word = type_rgba("Cambridge", SERIF, 300, INK, w=W + 200, h=420, at=(40, 10))
    frames = []; dur = SHOTS[0][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        cam = (W / 2, H / 2, 1.0 + 0.05 * e)
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        fr = over(fr, place(sun, (1290, 330 + 190 * e), 1.35, cam), shadow=(8, 12, 10, 0.18))
        fr = over(fr, place(word, (W / 2 + 140, 250), 1.15, cam))
        k = ease((t - 0.6) / 2.6)                                        # the stone's warm ink drains away
        bld = warm * (1 - k) + cool * k
        fr = over(fr, place(bld, (W / 2, H / 2 + 40), 1.0, cam), shadow=(10, 14, 9, 0.28))
        fr = grade(fr, t, (0.66, 0.25 + 0.15 * e), 1.0 - 0.5 * k)
        fr = label(fr, "Cambridge · October 1928", t, (110, H - 96), col=WHITE)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- B  the guitar in the corner
def shot_B():
    g = ground(3)
    corner = np.zeros((H + 200, W + 200), np.uint8); corner[:, 1240:] = 1
    wallR = cutpaper(corner, hexc("#E0D2B5"), 31, rag=1.5)
    fl = np.zeros((420, W + 260), np.uint8); fl[40:] = 1
    edge = (noise(420, W + 260, 30, 33, 2) - 0.5) * 30
    fl = ((np.arange(420)[:, None] + edge) > 50).astype(np.uint8)
    floor = cutpaper(fl, KRAFT, 34, rag=3)
    gt = np.asarray(Image.open(SRC("GuitareClassique5.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(gt[..., 3] > 10); gt = gt[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 700 / gt.shape[0]; gt = cv2.resize(gt, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    gt = np.pad(gt, ((24, 24), (24, 24), (0, 0)))                         # room for the paper margin
    guitar = duo(gt[..., :3], gt[..., 3] / 255, OCHRE, cell=5.5, gain=1.1, lift=0.05, margin=10, seed=41)
    lp = np.asarray(Image.open(SRC("lamp_cut.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(lp[..., 3] > 10); lp = lp[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 470 / lp.shape[0]; lp = cv2.resize(lp, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    lamp_off = duo(lp[..., :3], lp[..., 3] / 255, SAGE, cell=5.5, gain=0.8, margin=9, seed=51)
    lamp_on = duo(lp[..., :3], lp[..., 3] / 255, OCHRE, cell=5.5, gain=(1.0 if os.environ.get('ROOM') == 'page' else 1.15), lift=(0.0 if os.environ.get('ROOM') == 'page' else 0.08), margin=9, seed=51)
    tb = np.zeros((300, 520), np.uint8); tb[0:34, :] = 1; tb[34:, 40:70] = 1; tb[34:, 450:480] = 1
    table = cutpaper(tb, SAGE * 0.62 + INK * 0.38, 61, rag=1.5)
    title = type_rgba("the guitar in the corner", SERIF_I, 92, INK, at=(120, 96))
    PAGE = os.environ.get('ROOM') == 'page'                              # v2 (Sam 13 Dec): objects on the plain page, no cut-paper wall or floor
    LX, LY = (1440, 680) if PAGE else (1480, 520)                        # lamp centre
    cone = np.zeros((H, W), np.float32)
    pts = np.array([[LX - 150, LY - 120], [LX + 160, LY - 120], [LX + 620, H], [LX - 900, H]], np.int32)
    cv2.fillPoly(cone, [pts], 1.0); cone = cv2.GaussianBlur(cone, (0, 0), 40)
    pool = np.exp(-(((XX - LX + 120) / 900) ** 2 + ((YY - LY + 60) / 520) ** 2) * 1.6)
    glow = np.exp(-(((XX - LX) / 420) ** 2 + ((YY - LY + 40) / 330) ** 2))         # warm light on the wall around the shade
    sg = np.zeros(lp.shape[:2], np.float32); sg[: int(lp.shape[0] * 0.36)] = 1; sg *= lp[..., 3] / 255
    sg = cv2.GaussianBlur(sg, (0, 0), 3)
    shade_glow = np.dstack([np.ones_like(sg)[..., None] * np.array([70, 48, 8], np.float32), sg * 255]).astype(np.float32)
    frames = []; dur = SHOTS[1][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        on = ease((t - 0.9) / 0.35)                                      # the lamp comes on at 0.9 s
        cam = (W / 2 + 30 * e, H / 2, 1.0 + 0.04 * e)
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        if not PAGE: fr = over(fr, place(wallR, (W / 2, H / 2), 1.0, cam))
        fr = over(fr, place(title, (W / 2, H / 2), 1.02, cam))
        gp = place(guitar, (860, 655), 0.96, cam)
        sh = cv2.warpAffine(gp[..., 3] / 255, np.float32([[1, -0.12, -40], [0, 1, 6]]), (W, H))      # cast away from the lamp
        sh = cv2.GaussianBlur(sh, (0, 0), 7) * 0.34 * on
        fr = fr * (1 - sh[..., None])
        if not PAGE:
            fr = over(fr, place(floor, (W / 2, H - 150), 0.98, cam))
            fr = over(fr, place(table, (LX, 870), 0.97, cam), shadow=(6, 10, 6, 0.25))
        else:                                                            # a soft contact shadow where each object stands on the page
            cs = np.exp(-(((XX - 900) / 190) ** 2 + ((YY - 1036) / 12) ** 2)) * 0.32 + np.exp(-(((XX - LX) / 150) ** 2 + ((YY - 1004) / 12) ** 2)) * 0.35
            fr = fr * (1 - cs[..., None])
        fr = over(fr, gp, shadow=(8, 12, 8, 0.22 + 0.08 * on))
        lpic = lamp_off * (1 - on) + lamp_on * on
        fr = fr * (1 + (glow * 0.34 * on)[..., None] * np.array([0.06, -0.04, -0.30]))           # the wall warms round the lamp
        fr = over(fr, place(lpic, (LX, LY + 87), 0.97, cam), shadow=(8, 10, 7, 0.24))
        sh_ = place(shade_glow, (LX, LY + 87), 0.97, cam); fr = fr + sh_[..., :3] * (sh_[..., 3:4] / 255) * on * (0.35 if PAGE else 1.0)
        # light: before, the room sits in blue-hour ink; after, warm light falls from the shade
        dusk = np.array([0.70, 0.74, 0.82], np.float32)
        warmth = 1 + (cone * 0.16 + pool * 0.16)[..., None] * np.array([1.0, 0.85, 0.55], np.float32)
        tint = dusk * (1 - on) + warmth * on
        fr = fr * tint if tint.ndim == 3 else fr * tint[None, None]
        fr = grade(fr, t, (0.77, 0.45), (0.4 + 0.45 * on) if PAGE else (0.4 + 0.8 * on))
        fr = label(fr, "c. 1950", t, (126, 214), col=INK, size=24, t0=0.2)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- C  Woolf
def quote_layout(fnt, words, maxw=1060, x0=170):
    lines = [[]]; x = 0
    for wd in words:
        ww = fnt.getlength(wd + " ")
        if x + ww > maxw and lines[-1]: lines.append([]); x = 0
        lines[-1].append(wd); x += ww
    return lines


def shot_C():
    g = ground(4)
    words = QUOTE.split(" "); LEAD = 0.25
    wt = [(Q0 + i * QW - LEAD, Q0 + (i + 1) * QW - 0.04 - LEAD) for i in range(len(words))]
    size = 84; fnt = ImageFont.truetype(SERIF_I, size); lines = quote_layout(fnt, words)
    lh = int(size * 1.34); y0 = H // 2 - lh * len(lines) // 2 - 40; x0 = 170
    ink = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(ink); asc, _ = fnt.getmetrics()
    pos = []; i = 0
    for li, ln in enumerate(lines):
        x = x0; y = y0 + li * lh
        for wd in ln:
            d.text((x, y), wd, font=fnt, fill=tuple(int(c) for c in INK) + (255,))
            pos.append((x, y, fnt.getlength(wd), y + asc + 10)); x += fnt.getlength(wd + " "); i += 1
    ink = np.asarray(ink, np.float32).copy(); ink[..., 3] *= (0.9 + 0.1 * noise(H, W, 2, 92, 1))
    tw = np.asarray(Image.open(SRC("typewriter_cut.png")).convert("RGBA"), np.float32)[:, :1300]
    ys, xs = np.where(tw[..., 3] > 10); tw = tw[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 600 / tw.shape[1]; tw = cv2.resize(tw, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    typew = duo(tw[..., :3], tw[..., 3] / 255, VERM, cell=5.5, gain=1.05, lift=0.06, spot_amt=0.55, margin=10, seed=71)
    boxes = [dict(word=w_, box=[int(p[0]), int(p[1]), int(p[0] + p[2]), int(p[3] + 6)], t0=round(a_, 3), t1=round(b_, 3))
             for w_, p, (a_, b_) in zip(words, pos, wt)]
    frames = []; dur = SHOTS[2][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        cam = (W / 2, H / 2, 1.0 + 0.035 * e)
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        ul = np.zeros((H, W), np.float32)
        for k_, ((x, y, ww, base), (ts, te)) in enumerate(zip(pos, wt)):
            p = ease((t - ts) / max(0.05, te - ts))
            if p > 0:
                xe = x + ww * p
                pts = np.array([[xx, base + 2.5 * math.sin(xx * 0.021 + k_)] for xx in np.arange(x - 4, xe + 1, 3)], np.int32)
                if len(pts) > 1: cv2.polylines(ul, [pts], False, 1.0, 9, cv2.LINE_AA)
        ul = cv2.GaussianBlur(ul, (0, 0), 0.7) * (0.88 + 0.12 * noise(H, W, 3, 93, 1))
        ulp = place(np.dstack([np.zeros((H, W, 3)), ul * 255]).astype(np.float32), (W / 2, H / 2), 1.0, cam)[..., 3] / 255
        fr = fr * (1 - ulp[..., None]) + VERM * ulp[..., None]          # the vermilion line sits under the ink
        fr = over(fr, place(ink, (W / 2, H / 2), 1.0, cam))
        fr = over(fr, place(typew, (1590, 800), 0.86, cam), shadow=(12, 16, 10, 0.28))
        fr = grade(fr, t, (0.35, 0.35), 1.0)
        fr = label(fr, "Virginia Woolf · A Room of One's Own · 1929", t, (x0, y0 + lh * len(lines) + 34))
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames, boxes


# ---------------------------------------------------------------- D  three taxes
def shot_D():
    g = ground(5)
    tr = np.asarray(Image.open(SRC("Kolkata_Tram.jpg")).convert("RGB"), np.float32)
    s = 800 / tr.shape[1]; tr = cv2.resize(tr, None, fx=s, fy=s, interpolation=cv2.INTER_AREA)
    m = np.zeros(tr.shape[:2], np.float32); m[14:-14, 14:-14] = 1                # a straight print, white border
    tram = duo(tr, m, SAGE, cell=4.6, gain=1.0, lift=0.12, spot_amt=0.95, margin=0, seed=81)
    tram[..., 3] = 255                                                          # the white border is part of the print
    words = TAX_LINE.replace(":", "").replace(",", "").replace(".", "").split(" ")
    wt = {w_: D0 + i * DW for i, w_ in enumerate(words)}
    tags = []
    for j, (wd, col) in enumerate((("time", VERM), ("headroom", OCHRE), ("permission", SAGE))):
        fnt = ImageFont.truetype(SERIF, 96); tw_ = int(fnt.getlength(wd)) + 90
        mk = np.zeros((150, tw_), np.uint8); mk[:, :] = 1
        tag = cutpaper(mk, col, 101 + j, rag=3)
        tim = Image.fromarray(np.zeros((150, tw_, 4), np.uint8)); dd = ImageDraw.Draw(tim)
        dd.text((45, 12), wd, font=fnt, fill=tuple(int(c) for c in (WHITE if j == 0 else INK)) + (255,))
        tag = over(tag[..., :3], np.asarray(tim, np.float32)) if False else tag
        ti = np.asarray(tim, np.float32); a_ = ti[..., 3:4] / 255
        tag[..., :3] = tag[..., :3] * (1 - a_) + ti[..., :3] * a_
        tags.append((tag, wt[wd] - 0.12, 1140 + tw_ / 2 - 20, 410 + j * 190))
    head = type_rgba("three taxes", SERIF_I, 110, INK, at=(1120, 150))
    rule = np.zeros((H, W), np.float32); frames = []; dur = SHOTS[3][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        cam = (W / 2, H / 2, 1.0 + 0.03 * e)
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        fr = over(fr, place(tram, (560, 560), 0.95, cam), shadow=(10, 14, 9, 0.26))
        hk = ease((t - (wt["three"] - 0.15)) / 0.4)
        hh = head.copy(); hh[..., 3] *= hk
        fr = over(fr, place(hh, (W / 2, H / 2), 1.0, cam))
        for tag, t0, x, y in tags:
            k, sc, off = lay(t, t0)
            if k <= 0: continue
            tg = tag.copy(); tg[..., 3] *= k
            p = place(tg, (x, y), 1.0 / sc, cam)
            fr = over(fr, p, shadow=(off * 0.5, off, 5 + off * 0.35, 0.26))
        fr = grade(fr, t, (0.45, 0.3), 1.0)
        fr = label(fr, "Kolkata", t, (180, 890))
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); only = sys.argv[2] if len(sys.argv) > 2 else None
    fa = shot_A() if only in (None, "A") else []
    fb = shot_B() if only in (None, "B") else []
    fc, boxes = shot_C() if only in (None, "C") else ([], [])
    fd = shot_D() if only in (None, "D") else []
    if only:
        for i, fr in enumerate((fa + fb + fc + fd)[::10]):
            Image.fromarray(fr).save(f"{out}/collage_{only}_{i:02d}.jpg", quality=90)
        return
    meta = dict(film="THREE-TAXES", look="collage", fps=FPS, shots=[]); tt = 0
    t0c = SHOTS[0][1] + SHOTS[1][1]
    for nm, d in SHOTS:
        sh = dict(id=nm, t0=round(tt, 3), dur=d, text=[])
        if nm == "C":
            xs = [b["box"] for b in boxes]
            sh["text"].append(dict(kind="underline", spoken=QUOTE, colour=[int(c) for c in VERM],
                                   box=[min(b[0] for b in xs) - 10, min(b[1] for b in xs), max(b[2] for b in xs) + 10, max(b[3] for b in xs) + 14],
                                   t_in=0.0, t_out=d, words=boxes))
        meta["shots"].append(sh); tt += d
    json.dump(meta, open(f"{out}/collage_meta.json", "w"), indent=1)
    words = QUOTE.split(" ")
    wj = [[w_, round(t0c + Q0 + i * QW, 3), round(t0c + Q0 + (i + 1) * QW - 0.04, 3)] for i, w_ in enumerate(words)]
    json.dump(wj, open(f"{out}/collage_words.json", "w"))
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={tt}", "-shortest",
                          "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                          f"{out}/TT_style_collage.mp4"], stdin=subprocess.PIPE)
    for fr in fa + fb + fc + fd: p.stdin.write(fr.tobytes())
    p.stdin.close(); p.wait()
    for nm, fl, k in (("A", fa, 0.8), ("B", fb, 0.8), ("C", fc, 0.85), ("D", fd, 0.9)):
        Image.fromarray(fl[int(len(fl) * k)]).save(f"{out}/collage_{nm}.jpg", quality=92)
    print("done")


if __name__ == "__main__":
    main()
