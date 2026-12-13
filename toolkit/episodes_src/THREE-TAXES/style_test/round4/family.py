#!/usr/bin/env python3
"""THREE-TAXES print-family test (13 Dec 2026, Sam picked "Test the full print family").
Five new looks in motion, all on warm paper, all built from real photos, type or exact geometry:
  S  stamp       an engraved revenue stamp for the first tax lands on the page, then a postmark cancels it
  P  silhouette  a person at a window (real photo outline), cut paper lit from behind; dusk comes on
  L  linocut     the Kolkata tram cut in lino: the colour block prints, then the key block lands
  R  riso        the Irish trial as a two-drum risograph chart: 2,000 artists counted in
  M  mezzotint   the lamp before dawn, in velvet blacks; daylight burnishes in from the window
usage: family.py OUTDIR [S|P|L|R|M]
"""
import sys, os, json, subprocess, math
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_test import W, H, FPS, ease, hexc, noise, paper, place, over, XX, YY, F, SRC
import collage as cl
from collage import PAPER, WHITE, INK, VERM, OCHRE, SAGE, SERIF, SERIF_I, SANS

SHOTS = [("S", 4.6), ("P", 4.6), ("L", 4.4), ("R", 4.8), ("M", 4.4)]
RED_D = hexc("#F15060"); TEAL_D = hexc("#00838A")          # riso drums: Bright Red, Teal
RISO_PAPER = hexc("#F1E9D8")


def font(p, s): return ImageFont.truetype(p, s)


# ---------------------------------------------------------------- S  the tax stamp
def engrave_stamp(scale=2):
    """an intaglio stamp drawn at 2x: guilloche rosette, engraved frame, lettering; returns RGBA at 1x"""
    sw, sh = 560 * scale, 700 * scale
    ink = np.zeros((sh, sw), np.float32)
    lw = max(1, int(1.1 * scale))
    # fine horizontal engraved background
    for y in range(int(70 * scale), int(sh - 70 * scale), int(5 * scale)):
        cv2.line(ink, (int(60 * scale), y), (int(sw - 60 * scale), y), 0.55, 1, cv2.LINE_AA)
    # frame: three nested rules and a wavy guilloche border
    for k, m in enumerate((40, 50, 58)):
        cv2.rectangle(ink, (int(m * scale), int(m * scale)), (int(sw - m * scale), int(sh - m * scale)), 1.0, lw + (1 if k == 0 else 0), cv2.LINE_AA)
    for ph in np.linspace(0, math.pi, 6, endpoint=False):
        pts = []
        per = 2 * (sw + sh - 4 * 66 * scale)
        for s in np.linspace(0, 1, 1400):
            d = s * per; x0, y0, x1, y1 = 66 * scale, 66 * scale, sw - 66 * scale, sh - 66 * scale
            if d < x1 - x0: x, y, nx, ny = x0 + d, y0, 0, 1
            elif d < (x1 - x0) + (y1 - y0): x, y, nx, ny = x1, y0 + d - (x1 - x0), -1, 0
            elif d < 2 * (x1 - x0) + (y1 - y0): x, y, nx, ny = x1 - (d - (x1 - x0) - (y1 - y0)), y1, 0, -1
            else: x, y, nx, ny = x0, y1 - (d - 2 * (x1 - x0) - (y1 - y0)), 1, 0
            a = 5 * scale * math.sin(s * 2 * math.pi * 90 + ph)
            pts.append((x + nx * (a + 7 * scale), y + ny * (a + 7 * scale)))
        cv2.polylines(ink, [np.array(pts, np.int32)], True, 0.9, 1, cv2.LINE_AA)
    # clear a panel for the rosette and lettering
    cx, cy, R = sw // 2, int(sh * 0.47), int(190 * scale)
    cv2.circle(ink, (cx, cy), R + int(14 * scale), 0, -1)
    # guilloche rosette (hypotrochoids, several phases)
    for k in range(14):
        rr, r2, dd = 1.0, 0.27 + 0.004 * k, 0.55
        th = np.linspace(0, 2 * math.pi * 27, 9000)
        x = (rr - r2) * np.cos(th) + dd * np.cos((rr - r2) / r2 * th)
        y = (rr - r2) * np.sin(th) - dd * np.sin((rr - r2) / r2 * th)
        m = max(np.abs(x).max(), np.abs(y).max())
        rot = k * math.pi / 14 / 7
        xr = x * math.cos(rot) - y * math.sin(rot); yr = x * math.sin(rot) + y * math.cos(rot)
        pts = np.stack([cx + xr / m * R, cy + yr / m * R], -1).astype(np.int32)
        cv2.polylines(ink, [pts], False, 0.75, 1, cv2.LINE_AA)
    cv2.circle(ink, (cx, cy), R + int(8 * scale), 1.0, lw + 1, cv2.LINE_AA)
    cv2.circle(ink, (cx, cy), int(R * 0.52), 0, -1)
    cv2.circle(ink, (cx, cy), int(R * 0.52), 1.0, lw + 1, cv2.LINE_AA)
    im = Image.fromarray((ink * 255).astype(np.uint8)); d = ImageDraw.Draw(im)
    def ctext(txt, fnt, y, track=0):
        w_ = sum(fnt.getlength(c) + track for c in txt) - track; x = cx - w_ / 2
        for c in txt: d.text((x, y), c, font=fnt, fill=255); x += fnt.getlength(c) + track
    ctext("time", font(SERIF_I, 120 * scale), cy - 92 * scale)
    # top and bottom bands
    for yb in (int(90 * scale), int(sh - 150 * scale)):
        d.rectangle([int(90 * scale), yb, int(sw - 90 * scale), yb + int(56 * scale)], fill=0)
        d.rectangle([int(90 * scale), yb, int(sw - 90 * scale), yb + int(56 * scale)], outline=255, width=lw + 1)
    ctext("THE FIRST TAX", font(SANS, 30 * scale), 100 * scale, track=6 * scale)
    ctext("ONE EVENING", font(SANS, 30 * scale), sh - 140 * scale, track=6 * scale)
    for (x, y) in ((96, 168), (sw / scale - 136, 168), (96, sh / scale - 236), (sw / scale - 136, sh / scale - 236)):
        d.text((x * scale, y * scale), "1", font=font(SERIF, 64 * scale), fill=255)
    ink = np.asarray(im, np.float32) / 255
    ink = cv2.resize(ink, (560, 700), interpolation=cv2.INTER_AREA)
    # perforated stamp paper
    pm = np.ones((700 + 40, 560 + 40), np.float32); pm[:, :] = 0; pm[10:-10, 10:-10] = 1
    for x in range(10, 560 + 31, 22):
        cv2.circle(pm, (x, 10), 8, 0, -1); cv2.circle(pm, (x, 700 + 29), 8, 0, -1)
    for y in range(10, 700 + 31, 22):
        cv2.circle(pm, (10, y), 8, 0, -1); cv2.circle(pm, (560 + 29, y), 8, 0, -1)
    pm = cv2.GaussianBlur(pm, (0, 0), 0.7)
    rgb = np.ones((740, 600, 3), np.float32) * hexc("#F8F3E6")
    ink2 = np.zeros((740, 600), np.float32); ink2[20:720, 20:580] = ink
    ink2 = ink2 * (0.82 + 0.18 * noise(740, 600, 2, 301, 1))          # intaglio: ink sits a little uneven
    rgb = rgb * (1 - ink2[..., None]) + VERM * 0.92 * ink2[..., None]
    return np.dstack([rgb, pm * 255]).astype(np.float32)


def postmark():
    s = 2; R = 150 * s; im = Image.new("L", (900 * s, 360 * s), 0); d = ImageDraw.Draw(im)
    cx, cy = 200 * s, 180 * s
    d.ellipse([cx - R, cy - R, cx + R, cy + R], outline=255, width=7 * s)
    d.ellipse([cx - R + 34 * s, cy - R + 34 * s, cx + R - 34 * s, cy + R - 34 * s], outline=255, width=4 * s)
    f1 = font(SANS, 30 * s)
    txt = "· PAID BEFORE IT STARTS ·"
    for i, ch in enumerate(txt):                                         # text round the ring
        a = math.radians(-200 + i * (220 / len(txt)))
        x = cx + (R - 20 * s) * math.cos(a); y = cy + (R - 20 * s) * math.sin(a)
        ci = Image.new("L", (40 * s, 40 * s), 0); ImageDraw.Draw(ci).text((8 * s, 2 * s), ch, font=f1, fill=255)
        ci = ci.rotate(-math.degrees(a) - 90, resample=Image.BICUBIC)
        im.paste(255, (int(x - 20 * s), int(y - 20 * s)), ci)
    f2 = font(SERIF, 64 * s); w_ = f2.getlength("6 p.m."); d.text((cx - w_ / 2, cy - 40 * s), "6 p.m.", font=f2, fill=255)
    for k in range(5):                                                   # wavy cancel lines
        pts = [(x, cy - 100 * s + k * 50 * s + 14 * s * math.sin(x / (40 * s))) for x in range(cx + R + 20 * s, 880 * s, 6)]
        d.line(pts, fill=255, width=7 * s)
    a = np.asarray(im, np.float32) / 255
    a = cv2.resize(a, (900, 360), interpolation=cv2.INTER_AREA)
    a = a * np.clip(0.55 + 0.6 * noise(360, 900, 3, 311, 2), 0, 1)      # a hand stamp never inks evenly
    return np.dstack([np.ones((360, 900, 3)) * INK, a * 235]).astype(np.float32)


def shot_S():
    g = cl.ground(11); st = engrave_stamp(); pm = postmark()
    head = cl.type_rgba("the first tax is time", SERIF_I, 64, INK, at=(1150, 300))
    frames = []; dur = SHOTS[0][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        cam = (W / 2, H / 2, 1.0 + 0.04 * e)
        fr = place(g, (W / 2, H / 2), 1.0, cam)
        k = ease((t - 0.45) / 0.22)                                      # the stamp is pressed down hard
        if k > 0:
            sc = 1 + 0.08 * (1 - k); s2 = st.copy(); s2[..., 3] *= min(1, k * 1.6)
            off = 4 + 30 * (1 - k)
            fr = over(fr, place(s2, (720, 545), 1.0 / sc, cam), shadow=(off * 0.5, off, 4 + off * 0.4, 0.30))
        hh = head.copy(); hh[..., 3] *= ease((t - 1.1) / 0.5); fr = over(fr, place(hh, (W / 2, H / 2), 1.02, cam))
        if t >= 2.5:                                                     # the cancel: one hard strike
            p2 = pm.copy(); p2[..., 3] *= min(1, (t - 2.5) / 0.06)
            fr = over(fr, place(p2, (980, 690), 1.0, cam))
        fr = cl.grade(fr, t, (0.35, 0.3), 1.0)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- P  silhouette
def shot_P():
    im = np.asarray(Image.open(SRC("sil_window.jpg")).convert("RGB"), np.float32)
    s = max((H * 1.10) / im.shape[0], (W * 1.10) / im.shape[1]); big = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    yo = (big.shape[0] - int(H * 1.10)) // 2; xo = (big.shape[1] - int(W * 1.10)) // 2
    big = big[yo:yo + int(H * 1.10), xo:xo + int(W * 1.10)]
    L = cv2.GaussianBlur(big.mean(-1), (0, 0), 2.2)
    front = np.clip((62 - L) / 10 + 0.5, 0, 1)                          # person + window frame: crisp black card
    Lm = cv2.GaussianBlur(big.mean(-1), (0, 0), 9)
    mid = np.clip((150 - Lm) / 30 + 0.5, 0, 1) * (1 - front) * 0.8               # trees outside: a second, paler card
    hh, ww = L.shape
    blk = np.dstack([np.ones((hh, ww, 3)) * hexc("#1E1917"), front * 255]).astype(np.float32)
    tre = np.dstack([np.ones((hh, ww, 3)) * hexc("#6F6A52"), np.clip(mid * 1.1, 0, 1) * 255]).astype(np.float32)
    tex = (noise(hh, ww, 2, 401, 1) - 0.5)
    tre[..., :3] *= (1 + tex[..., None] * 0.08)
    frames = []; dur = SHOTS[1][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur); k = ease((t - 0.6) / 3.2)          # day goes to dusk behind her
        cam = (W / 2 - 20 * e, H / 2, 1.0 + 0.05 * e)
        top = hexc("#F4E9CF") * (1 - k) + hexc("#E9A85E") * k; bot = hexc("#F7EFD9") * (1 - k) + hexc("#F2CF8E") * k
        sky = top[None, None] * (1 - (YY / H)[..., None]) + bot[None, None] * (YY / H)[..., None]
        glow = np.exp(-(((XX - W * 0.55) / 900) ** 2 + ((YY - H * 0.55) / 600) ** 2))
        sky = sky * (0.92 + 0.12 * glow[..., None]) * (1 + (noise(H, W, 2, 402, 1)[..., None] - 0.5) * 0.05)
        fr = place(sky.astype(np.float32), (W / 2, H / 2), 1.3, cam)
        tr = tre.copy(); tr[..., :3] = tr[..., :3] * (1 - 0.25 * k) + hexc("#5B3F33") * 0.25 * k
        fr = over(fr, place(tr, (W / 2, H / 2), 1.12, cam), blur=1.2)
        fr = over(fr, place(blk, (W / 2, H / 2), 1.0, cam), shadow=None)
        fr = cl.grade(fr, t, (0.55, 0.5), 0.6)
        fr = cl.label(fr, "an hour before work", t, (120, H - 110), col=hexc("#F2E6CC"), t0=0.8)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- L  linocut
def linocut(rgb, ink=hexc("#2A211C"), period=7.0, seed=501):
    g = cv2.cvtColor(rgb.astype(np.uint8), cv2.COLOR_RGB2GRAY)
    g = cv2.bilateralFilter(g, 9, 40, 9).astype(np.float32) / 255
    g = np.clip((g - 0.08) / 0.84, 0, 1)
    h, w = g.shape
    warp = (noise(h, w, 60, seed, 2) - 0.5) * 10 + (cv2.GaussianBlur(g, (0, 0), 6) - 0.5) * 14   # cuts follow the forms a little
    yy = np.mgrid[:h, :w][0].astype(np.float32)
    line = 0.5 + 0.5 * np.sin((yy + warp) * 2 * math.pi / period)
    tone = 1 - g
    cut = tone > (line * 0.9 + 0.05)                                     # carved lines widen as it gets lighter
    solid = tone > 0.78; clear = tone < 0.16
    inkm = (cut | solid) & ~clear
    gouge = (noise(h, w, 3, seed + 1, 1) > 0.80) & solid & (noise(h, w, 40, seed + 2, 2) > 0.55)   # stray gouge marks in the blacks
    inkm = inkm & ~gouge
    inkm = cv2.morphologyEx(inkm.astype(np.uint8), cv2.MORPH_OPEN, np.ones((2, 2), np.uint8)).astype(np.float32)
    inkm = cv2.GaussianBlur(inkm, (0, 0), 0.6)
    inkm = inkm * (0.85 + 0.15 * noise(h, w, 2, seed + 3, 1))           # pressed ink, slightly patchy
    return inkm


def shot_L():
    tr = np.asarray(Image.open(SRC("Kolkata_Tram.jpg")).convert("RGB"), np.float32)
    s = (H * 1.06) / tr.shape[0]; tr = cv2.resize(tr, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    x0 = (tr.shape[1] - int(W * 1.06)) // 2; tr = tr[:, max(0, x0):max(0, x0) + int(W * 1.06)]
    if tr.shape[1] < int(W * 1.06): tr = cv2.resize(tr, (int(W * 1.06), int(H * 1.06)))
    key = linocut(tr)
    hsv = cv2.cvtColor(tr.astype(np.uint8), cv2.COLOR_RGB2HSV).astype(np.float32)
    blue = ((hsv[..., 0] > 85) & (hsv[..., 0] < 125) & (hsv[..., 1] > 60)).astype(np.float32)
    blue = cv2.morphologyEx(blue, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); blue = cv2.GaussianBlur(blue, (0, 0), 2)
    blue = np.clip((blue - 0.4) * 4, 0, 1) * (0.88 + 0.12 * noise(blue.shape[0], blue.shape[1], 3, 511, 2))
    sky = np.clip((cv2.GaussianBlur(tr.mean(-1), (0, 0), 3) - 205) / 20, 0, 1)                      # pale sky: a second colour block
    h, w = key.shape
    pap = paper(PAPER, 10, 12)[:h, :w] if h <= H + 200 and w <= W + 200 else cv2.resize(paper(PAPER, 10, 12), (w, h))
    frames = []; dur = SHOTS[2][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        c1 = min(1, max(0, (t - 0.5) / 0.08)); c2 = min(1, max(0, (t - 1.5) / 0.08))   # colour block, then key block
        img = pap.copy()
        tint = SAGE * 0.85 + hexc("#2E6F6B") * 0.15
        img = img * (1 - (blue * c1 * 0.9)[..., None] * (1 - tint / 255))
        img = img * (1 - (sky * c1 * 0.55)[..., None] * (1 - OCHRE / 255))
        kk = cv2.warpAffine(key, np.float32([[1, 0, 2], [0, 1, 1]]), (w, h)) * c2      # key prints a hair off register
        img = img * (1 - kk[..., None] * 0.94) + hexc("#2A211C") * kk[..., None] * 0.94
        cam = (W / 2, H / 2, 1.0 + 0.04 * e)
        fr = place(img.astype(np.float32), (W / 2, H / 2), 1.06, cam)
        fr = cl.grade(fr, t, (0.4, 0.3), 0.8)
        fr = cl.label(fr, "Kolkata", t, (120, H - 100), col=INK, t0=2.0)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- R  riso
def riso_layer(mask, seed):
    """a riso drum's ink: flat where solid, grainy dither in the tints, drum texture"""
    h, w = mask.shape
    thr = np.random.default_rng(seed).random((h, w)).astype(np.float32) * 0.9 + 0.05
    dith = (mask > thr).astype(np.float32)
    solid = mask > 0.92
    out = np.where(solid, 1.0, dith) * (0.86 + 0.14 * noise(h, w, 2, seed + 1, 1)) * (0.93 + 0.07 * noise(h, w, 260, seed + 2, 2))
    return cv2.GaussianBlur(out, (0, 0), 0.5)


def shot_R():
    pap = paper(RISO_PAPER, 8, 21)[:H, :W].astype(np.float32)
    cols, rows, cell = 80, 25, 15
    gx0, gy0 = 260, 440
    frames = []; dur = SHOTS[3][1]
    fh = font(F("DMSerifDisplay-Regular.ttf"), 180); fs = font(SANS, 34); fn = font(F("DMSerifDisplay-Regular.ttf"), 180)
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur)
        n = int(2000 * ease((t - 0.5) / 2.6))                              # the artists counted in
        red = np.zeros((H, W), np.float32); teal = np.zeros((H, W), np.float32)
        ti = Image.new("L", (W, H), 0); d = ImageDraw.Draw(ti)
        d.text((250, 150), f"{n:,}", font=fn, fill=255)
        d.text((250 + fn.getlength("2,000") + 40, 250), "artists", font=font(SERIF_I, 110), fill=255)
        teal = np.asarray(ti, np.float32) / 255
        ri = Image.new("L", (W, H), 0); d2 = ImageDraw.Draw(ri)
        for i in range(n):
            r_, c_ = divmod(i, cols); x = gx0 + c_ * cell * 1.2; y = gy0 + r_ * cell * 1.2
            d2.ellipse([x, y, x + cell * 0.82, y + cell * 0.82], fill=255)
        red = np.asarray(ri, np.float32) / 255
        si = Image.new("L", (W, H), 0); d3 = ImageDraw.Draw(si)
        d3.text((262, 920), "€325 A WEEK  ·  CHOSEN BY LOTTERY  ·  IRELAND 2022–2025", font=fs, fill=255)
        sub = np.asarray(si, np.float32) / 255 * ease((t - 1.2) / 0.5)
        band = np.zeros((H, W), np.float32); band[880:1010, 230:1690] = 0.22                # a teal tint band under the line
        tl = riso_layer(np.clip(teal + band, 0, 1), 601); rl = None
        red = np.clip(red + sub, 0, 1)                                                       # the line prints in the red drum over the teal band
        rl = riso_layer(red, 611)
        rl = cv2.warpAffine(rl, np.float32([[1, 0, 3], [0, 1, -2]]), (W, H))                # second drum off register
        img = pap * (1 - tl[..., None] * (1 - TEAL_D / 255)) * (1 - rl[..., None] * (1 - RED_D / 255))
        img = img * (1 - sub[..., None] * 0.0)
        cam = (W / 2, H / 2, 1.0 + 0.03 * e)
        fr = place(img.astype(np.float32), (W / 2, H / 2), 1.0, cam)
        fr = cl.grade(fr, t, (0.4, 0.3), 0.5)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


# ---------------------------------------------------------------- M  mezzotint
def shot_M():
    lp = np.asarray(Image.open(SRC("lamp_cut.png")).convert("RGBA"), np.float32)
    ys, xs = np.where(lp[..., 3] > 10); lp = lp[ys.min():ys.max() + 1, xs.min():xs.max() + 1]
    s = 620 / lp.shape[0]; lp = cv2.resize(lp, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    lh, lw_ = lp.shape[:2]; LX, LY = 1240, 560
    base = np.zeros((H, W), np.float32)                                      # tone map (1 = burnished to paper)
    lum = cv2.cvtColor(lp[..., :3].astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32) / 255
    a = lp[..., 3] / 255
    rock = np.random.default_rng(701).random((H, W)).astype(np.float32)
    rock = cv2.GaussianBlur(rock, (0, 0), 0.8); rock = (rock - rock.min()) / (rock.max() - rock.min())
    hatch = 0.5 + 0.5 * np.sin((XX + YY) * 0.9) * np.sin((XX - YY) * 0.9)  # the rocker's crossed tooth, faint
    frames = []; dur = SHOTS[4][1]
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur); dawn = ease((t - 0.8) / 3.2)
        tone = np.zeros((H, W), np.float32)
        pool = np.exp(-(((XX - LX) / 520) ** 2 + ((YY - LY - 170) / 300) ** 2)) * 0.62
        win = np.clip(1 - XX / (W * 0.75), 0, 1) ** 1.3 * 0.85 * dawn             # daylight from the window, left
        tone = np.maximum(tone, pool); tone = tone + win * (1 - tone)
        y0, x0 = LY - lh // 2, LX - lw_ // 2
        reg = tone[y0:y0 + lh, x0:x0 + lw_]
        lamp_t = np.clip(lum * 1.15, 0, 1)
        tone[y0:y0 + lh, x0:x0 + lw_] = reg * (1 - a) + lamp_t * a
        shade = np.exp(-(((XX - LX) / 210) ** 2 + ((YY - (LY - 230)) / 90) ** 2)) * 0.5
        tone = np.clip(tone + shade, 0, 1)
        cam = (W / 2, H / 2, 1.0 + 0.035 * e)
        tone = place(np.dstack([tone] * 3).astype(np.float32), (W / 2, H / 2), 1.0, cam)[..., 0]
        thr = rock * 0.85 + hatch * 0.15
        ink = np.clip(((1 - tone) ** 0.9 - thr) * 6 + 0.5, 0, 1)                    # velvet grain, burnished highlights
        ink = cv2.GaussianBlur(ink, (0, 0), 0.7) * 0.97
        pap = cl.ground(31)
        fr = pap * (1 - ink[..., None]) + hexc("#1C1714") * ink[..., None]
        fr = cl.grade(fr, t, (0.62, 0.55), 0.3)
        fr = cl.label(fr, "5.30 a.m.", t, (W - 330, 110), col=hexc("#E9DCC2"), t0=0.6)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


FUN = dict(S=shot_S, P=shot_P, L=shot_L, R=shot_R, M=shot_M)


def main():
    out = sys.argv[1]; os.makedirs(out, exist_ok=True); only = sys.argv[2] if len(sys.argv) > 2 else None
    names = [only] if only else [n for n, _ in SHOTS]
    for nm in names:
        frs = FUN[nm](); dur = dict(SHOTS)[nm]
        p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                              "-f", "lavfi", "-i", f"anoisesrc=c=pink:a=0.004:d={dur}", "-shortest",
                              "-c:v", "libx264", "-crf", "17", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "128k",
                              f"{out}/TT_family_{nm}.mp4"], stdin=subprocess.PIPE)
        for fr in frs: p.stdin.write(fr.tobytes())
        p.stdin.close(); p.wait()
        for k in (0.3, 0.85): Image.fromarray(frs[int(len(frs) * k)]).save(f"{out}/family_{nm}_{int(k*100)}.jpg", quality=92)
        print("done", nm, flush=True)



# ---------------------------------------------------------------- P2  silhouette from a real archive photo (v2, 13 Dec)
def shot_P2():
    """Woman in silhouette in front of a window, Duluth Normal School (DPLA via Wikimedia Commons).
    Three cards from the real photo: the figure and window frame (black card), the trees outside (printed in two inks),
    the sky (a lit paper glow). The light behind turns from day to dusk."""
    src = np.asarray(Image.open(SRC("dl/duluth_1280.jpg")).convert("RGB"), np.float32)[60:1570, 60:1240]
    th = H * 1.04; s = th / src.shape[0]
    im = cv2.resize(src, None, fx=s, fy=s, interpolation=cv2.INTER_CUBIC)
    hh, ww = im.shape[:2]
    L = im.mean(-1); Ls = cv2.GaussianBlur(L, (0, 0), 1.6)
    thr = np.where(np.arange(hh)[:, None] < hh * 0.445, 78.0, 44.0)                  # upper tracery is sunlit grey; the figure below is near black
    front = np.clip((thr - Ls) / 8 + 0.5, 0, 1)
    front = cv2.morphologyEx((front > 0.5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)).astype(np.float32)
    front = np.clip(cv2.GaussianBlur(front, (0, 0), 1.2) * 1.6 - 0.3, 0, 1)
    n_, lab, st_, _ = cv2.connectedComponentsWithStats((front > 0.5).astype(np.uint8))
    keep = [i for i in range(1, n_) if st_[i, 4] > 4000]                     # the figure and the window frame; drop dark islands in the pines
    fk = np.isin(lab, keep).astype(np.float32)
    front = front * cv2.dilate(fk, np.ones((5, 5), np.uint8))
    front = cv2.GaussianBlur(cv2.dilate((front > 0.5).astype(np.uint8), np.ones((7, 7), np.uint8)).astype(np.float32), (0, 0), 1.0)   # swallow the photo's grey edge pixels
    # what lies behind the black card is painted in from its surroundings, so the cards can move apart without seams
    win = cv2.morphologyEx((front < 0.5).astype(np.uint8), cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    filled = cv2.inpaint(im.astype(np.uint8), (front > 0.2).astype(np.uint8) * 255, 9, cv2.INPAINT_TELEA).astype(np.float32)
    Lf = cv2.GaussianBlur(filled.mean(-1), (0, 0), 1.6)
    skym = np.clip((Lf - 172) / 10 + 0.5, 0, 1)
    wm = cv2.dilate(win, np.ones((31, 31), np.uint8)).astype(np.float32)        # only inside the window opening
    wm = cv2.GaussianBlur(wm, (0, 0), 2)
    skym = skym * wm
    trees = np.clip(1 - skym / np.maximum(wm, 1e-3), 0, 1) * wm
    im = filled
    blk = np.dstack([np.ones((hh, ww, 3)) * hexc("#1C1714"), front * 255]).astype(np.float32)
    tdu = cl.duo(im, trees, OCHRE, cell=4.5, gain=1.0, lift=0.05, spot_amt=0.6, margin=0, seed=421)
    tdu[..., 3] = trees * 255
    # the room around the window: the same warm black, edge to edge
    frames = []; dur = SHOTS[1][1]
    WX = W * 0.60                                                            # window sits right of centre
    for f in range(int(dur * FPS)):
        t = f / FPS; e = ease(t / dur); k = ease((t - 0.5) / 3.4)
        cam = (W / 2 + 25 * e, H / 2, 1.0 + 0.045 * e)
        fr = np.ones((H, W, 3), np.float32) * hexc("#1C1714")
        fr = fr * (1 + (noise(H, W, 2, 431, 1)[..., None] - 0.5) * 0.10)
        top = hexc("#F3E8CF") * (1 - k) + hexc("#EBA866") * k; bot = hexc("#F6EEDA") * (1 - k) + hexc("#F3D08F") * k
        yy = np.linspace(0, 1, hh)[:, None, None]
        sky = (top * (1 - yy) + bot * yy) * np.ones((hh, ww, 1))
        sky = sky * (1 + (noise(hh, ww, 2, 432, 1)[..., None] - 0.5) * 0.05)
        skyc = np.dstack([sky, skym * 255]).astype(np.float32)
        fr = over(fr, place(skyc, (WX, H / 2), 1.06, cam))
        td = tdu.copy(); td[..., :3] = td[..., :3] * (1 - 0.30 * k) + hexc("#6B3E2C") * 0.30 * k   # trees go to dusk
        fr = over(fr, place(td, (WX, H / 2), 1.03, cam), blur=0.6)
        fr = over(fr, place(blk, (WX, H / 2), 1.0, cam))
        glow = np.exp(-(((XX - WX) / 520) ** 2 + ((YY - H * 0.45) / 520) ** 2))         # light spills into the room
        fr = fr + (glow * 26 * (0.6 + 0.6 * k))[..., None] * np.array([1.0, 0.75, 0.45])
        fr = cl.grade(fr, t, (0.6, 0.45), 0.4)
        fr = cl.label(fr, "an hour before work", t, (130, H - 130), col=hexc("#E9DCC2"), t0=0.8)
        fr = cl.label(fr, "Duluth, Minnesota · archive photograph", t, (130, H - 92), col=hexc("#9C8E78"), size=20, t0=1.0)
        frames.append(np.clip(fr, 0, 255).astype(np.uint8))
    return frames


FUN["P2"] = shot_P2
SHOTS.append(("P2", 4.6))


if __name__ == "__main__":
    main()
