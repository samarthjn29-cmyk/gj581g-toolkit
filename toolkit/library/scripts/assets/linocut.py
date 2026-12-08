#!/usr/bin/env python3
"""Linocut press (Sam, 7 Dec 2026: "Can't we merge linocut with real evidence?" -> "Do it."). Our own, so every video's
pictures come out in one hand: the channel's linocut look is a recipe, not a commission.

Two modes, one paper, one ink set (cream paper #EFE6D2, ink #1E1712, saffron #E8A92A):
  carve  IMAGE OUT  : a picture becomes a carving. Tones are cut into solid ink, gouged mid-tones (parallel cuts that
                      follow the forms, wider cuts where the picture is lighter) and bare paper. For drawn plates and for
                      the 'photo becomes carving' move. NOT for evidence (it changes what is seen).
  ink    IMAGE OUT  : real evidence printed in the channel's ink. Every pixel keeps its place and tone order (a duotone
                      through the ink on the paper, plus paper grain): nothing added or removed. Use on real photos and
                      frames; real pages keep their own paper.
  flat   IMAGE OUT  : a drawn plate (dark = ink, saffron = saffron block, white = paper) printed as two blocks with
                      rough edges and ink speckle, the gouge marks only inside the dark block. A shape painted in a
                      locked subject ink (SUBJECT: cone_L/M/S, geranium; 7 Dec 2026) prints as its own block, 3 px off
                      register, under the key.
usage: linocut.py carve|ink|flat IN.png OUT.png [--block colour] (ink: print only the colour block)
      linocut.py carve|ink|flat IN.png OUT.png [--w 1920] [--seed 7] [--levels 0.30,0.70] [--colour] [--cuts 1.0]
  reverse IMAGE OUT: a white-line print: solid key-ink block with the drawing cut into it (dark lines -> paper lines);
                      saffron / subject shapes print in colour inside the cuts. Turns and big moments only.
  Mid-tones (flat, reverse): a neutral grey area prints as key ink carved with parallel cuts (lighter grey, wider cuts).
Ground: linocut.py paper OUT.png  (the cream paper alone, 1920x1080).
Footage: linocut.py inkclip IN.mp4 OUT.mp4 [--ss S] [--t S]  (real footage printed in the ink, 30 fps, 1080p).

v2 (Sam, 7 Dec 2026: "as the retina is red shouldn't we be using red in the linocut?"):
  --colour  a second block in the picture's OWN colours (k-means of the photo into 3-4 flat print colours, lightened
            like printing ink), printed under the ink with a 3 px misregistration, as a two-block print. For evidence
            (ink) the colours and their places are the photo's own: nothing invented. For carve, the colour block sits
            under the carved key block. Channel rule: the subject's colour appears only where colour is the point.
  --cuts N  strength of the gouge marks (1 = default, 2 = deeply cut).
v3 (7 Dec 2026): cuts are single tapered strokes along the forms (flick cuts at block edges, clearing cuts inside,
  chatter ridges left in cleared paper), edges firm with chips; no pixel speckle, no moire.
  sweep A.jpg B.jpg OUT.mp4 [--sec 1.4] [--lead S] [--hold S]: the signature 'photo becomes carving' move: B is cut into A along a moving
            gouged edge, left to right, as if carved while you watch (30 fps)."""
import sys
import numpy as np
from PIL import Image
from scipy import ndimage as ndi

PAPER = np.array([239, 230, 210], float)
INK = np.array([30, 23, 18], float)
SAFF = np.array([232, 169, 42], float)
# locked subject inks (Sam, 7 Dec 2026, colour study palette B; linocut_kit.INKS): painted straight into a drawn plate,
# flat prints each as its own second block (rough edge, 3 px misregistration, under the key block)
SUBJECT = {"cone_L": (157, 36, 11), "cone_M": (83, 145, 100), "cone_S": (21, 77, 174), "geranium": (235, 127, 172),
           "dalton_sky": (142, 197, 234)}
# object inks (Sam, 8 Dec 2026, v1 notes: "show other things with their color itself instead of using black everywhere"):
# a drawn object prints in its own colour (scarlet cloth and cherries, green leaves, brown wood). Natural colour only,
# never a meaning cue on its own (scarlet and leaf look alike to a deutan: the film's own point; labels carry the name).
OBJECT = {"obj_scarlet": (222, 79, 44), "obj_leaf": (134, 154, 58), "obj_wood": (110, 68, 38), "obj_blue": (68, 137, 204), "obj_jelly": (127, 196, 174)}
SUBJECT.update(OBJECT)
args = sys.argv[1:]
mode = args[0]
opt = lambda k, d: type(d)(args[args.index(k) + 1]) if k in args else d
W = opt("--w", 1920)
rng = np.random.default_rng(opt("--seed", 7))


def paper(h, w):
    g = rng.normal(0, 1, (h, w))
    fib = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (0.6, 6))          # long fibres
    blot = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 40)                # uneven sizing
    t = 3.0 * g + 9.0 * fib / (fib.std() + 1e-6) * 0.35 + 6.0 * blot / (blot.std() + 1e-6) * 0.28
    return np.clip(PAPER[None, None, :] + t[..., None], 0, 255)


def ink_texture(mask, h, w):
    """ink that did not fully take: small paper specks inside solid areas, a little more near edges"""
    edge = ndi.distance_transform_edt(mask) < 6
    n = ndi.gaussian_filter(rng.random((h, w)), 1.2)
    holes = (n > np.quantile(n, 0.997)) | (edge & (n > np.quantile(n, 0.992)))
    return mask & ~holes


def rough(mask, amt=2.2):
    """carved edges: displace the mask boundary with low-frequency noise"""
    h, w = mask.shape
    dx = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 3) * amt * 3
    dy = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 3) * amt * 3
    yy, xx = np.mgrid[0:h, 0:w]
    return ndi.map_coordinates(mask.astype(float), [yy + dy, xx + dx], order=1) > 0.5


def gouges(tone, h, w, spacing=11.0):
    """parallel cuts following the forms: angle from the structure tensor of the blurred picture; cut width grows with
    lightness, so mid-tones read as hatching, as on a real block"""
    b = ndi.gaussian_filter(tone, 6)
    gx, gy = ndi.sobel(b, 1), ndi.sobel(b, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(v, 18) for v in (gx * gx, gy * gy, gx * gy))
    th = 0.5 * np.arctan2(2 * jxy, jxx - jyy) + np.pi / 2                    # along the edges, not across them
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    wob = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 8) * 4
    ph = (xx * np.cos(th) + yy * np.sin(th) + wob) / spacing
    s = np.abs(np.sin(np.pi * ph))                                            # 0 at the cut centre
    return s < np.clip((tone - 0.25) * 1.6, 0, 0.95)                          # True = cut away (paper shows)


def grey_areas(src):
    """mid-tone areas of a drawn plate: neutral greys between the key ink and white (Sam, 7 Dec 2026, recommendation 2:
    prints carry ~31% mid-tones; ours were paper and solid ink only). Returns (mask, lightness 0-1)."""
    lumi = (0.299 * src[..., 0] + 0.587 * src[..., 1] + 0.114 * src[..., 2]) / 255
    chroma = src.max(-1) - src.min(-1)
    return (chroma < 18) & (lumi > 0.34) & (lumi < 0.86), lumi


def tint(grey_m, lumi, h, w):
    """a grey area as a carved tint: key ink with straight parallel cuts along the area's long axis (one direction per
    area, slight hand wobble), wider where the grey is lighter, so a 50% grey prints about half ink"""
    if not grey_m.any():
        return grey_m
    lab_, n = ndi.label(grey_m)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    wob = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 10) * 5
    ink = np.zeros_like(grey_m)
    for k in range(1, n + 1):
        m = lab_ == k
        if m.sum() < 40:
            continue
        ys, xs = np.nonzero(m)
        cy, cx = ys.mean(), xs.mean()
        cov = np.cov(np.vstack([xs - cx, ys - cy]))
        ev, evec = np.linalg.eigh(cov)
        a = np.arctan2(evec[1, 1], evec[0, 1])                                # long axis
        u = (-(xx - cx) * np.sin(a) + (yy - cy) * np.cos(a) + wob) / 9.0       # across the cuts
        frac = np.clip((lumi[m].mean() - 0.30) / 0.60, 0.08, 0.92)             # share cut away
        cut = (np.abs(((u % 1.0) - 0.5)) * 2) < frac
        ink |= m & ~cut
    return chips(ink, 0.35) & grey_m


def flow(mask_or_tone, sigma=18):
    """stroke direction: along the edges of the forms (structure tensor), as a carver follows the shape"""
    b = ndi.gaussian_filter(mask_or_tone.astype(float), 6)
    gx, gy = ndi.sobel(b, 1), ndi.sobel(b, 0)
    jxx, jyy, jxy = (ndi.gaussian_filter(v, sigma) for v in (gx * gx, gy * gy, gx * gy))
    return 0.5 * np.arctan2(2 * jxy, jxx - jyy) + np.pi / 2


def strokes(region, theta, width, h, w, spacing=12.0, length=(26, 90), keep=1.0, prob=None):
    """v3 (7 Dec 2026): gouge marks as single tapered strokes (lens-shaped, pointed ends, slight curve), seeded on a
    jittered grid and laid along the flow. Replaces the continuous sine cuts, which read as smooth stripes and made
    moire at --cuts 2. region: where strokes may start; width: stroke width in px at each pixel (0 = none).
    Returns the stroke mask."""
    from PIL import ImageDraw
    im = Image.new("L", (w, h), 0); d = ImageDraw.Draw(im)
    ys, xs = np.mgrid[spacing / 2:h:spacing, spacing / 2:w:spacing]
    ys = (ys + rng.uniform(-0.5, 0.5, ys.shape) * spacing).ravel(); xs = (xs + rng.uniform(-0.5, 0.5, xs.shape) * spacing).ravel()
    ok = (ys >= 0) & (ys < h) & (xs >= 0) & (xs < w)
    ys, xs = ys[ok], xs[ok]
    iy, ix = ys.astype(int), xs.astype(int)
    sel = region[iy, ix] & (width[iy, ix] > 0.6) & (rng.random(len(ys)) < (keep if prob is None else prob[iy, ix] * keep))
    s = np.linspace(-1, 1, 11)
    for y, x, a, wd, L, bend in zip(ys[sel], xs[sel], theta[iy[sel], ix[sel]], width[iy[sel], ix[sel]],
                                    rng.uniform(*length, sel.sum()), rng.normal(0, 0.12, sel.sum())):
        wd = wd * rng.uniform(0.7, 1.25)
        c, sn = np.cos(a), np.sin(a)
        px = x + c * s * L / 2 - sn * bend * L * (1 - s * s) / 2
        py = y + sn * s * L / 2 + c * bend * L * (1 - s * s) / 2
        half = wd / 2 * np.sqrt(np.clip(1 - s * s, 0, 1)) ** 0.8               # lens: pointed at both ends
        left = list(zip(px - sn * half, py + c * half)); right = list(zip(px + sn * half, py - c * half))[::-1]
        d.polygon(left + right, fill=255)
    return np.asarray(im) > 127


def chips(mask, amt=1.0):
    """carved edges: a firm line with small chips and nicks, not a fuzzy fringe"""
    h, w = mask.shape
    dx = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 7) * 9 * amt
    dy = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 7) * 9 * amt
    yy, xx = np.mgrid[0:h, 0:w]
    m = ndi.map_coordinates(mask.astype(float), [yy + dy, xx + dx], order=1) > 0.5
    edge = m & (ndi.distance_transform_edt(m) < 3)
    nick = ndi.gaussian_filter(rng.random((h, w)), 2.5)
    m &= ~(edge & (nick > np.quantile(nick, 0.985)))                        # a few small chips out of the edge
    return m


def chatter(ink_m, h, w, reach=70, keep=0.35):
    """ink ridges the gouge left in cleared areas near a block: the tell of a hand-cut block"""
    dist = ndi.distance_transform_edt(~ink_m)
    near = (dist > 6) & (dist < reach)
    theta = flow(ink_m)
    width = np.where(near, 3.2 * (1 - dist / reach), 0)
    return strokes(near, theta, width, h, w, spacing=15, length=(20, 70), keep=keep)


def load(p):
    im = Image.open(p).convert("RGB")
    if im.width != W:
        im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
    return np.asarray(im, float)


def save(rgb, p):
    Image.fromarray(np.clip(rgb, 0, 255).astype(np.uint8)).save(p, quality=93)


def colour_block(src, k=4):
    """the picture's own colours as k flat print colours (k-means in RGB on a sample), lightened like ink on paper"""
    h, w = src.shape[:2]
    sm = ndi.gaussian_filter(src, (3, 3, 0))
    pix = sm.reshape(-1, 3)[rng.choice(h * w, min(h * w, 20000), replace=False)]
    cen = pix[rng.choice(len(pix), k, replace=False)].copy()
    for _ in range(12):
        lab = np.argmin(((pix[:, None, :] - cen[None]) ** 2).sum(-1), 1)
        cen = np.array([pix[lab == j].mean(0) if (lab == j).any() else cen[j] for j in range(k)])
    full = np.argmin(((sm.reshape(-1, 3)[:, None, :] - cen[None]) ** 2).sum(-1), 1).reshape(h, w)
    full = ndi.median_filter(full, 5)
    cen = np.clip(cen * 0.75 + PAPER * 0.25 + 18, 0, 255)                    # printing ink is lighter than the photo
    blk = cen[full]
    blk = np.roll(blk, (3, 2), (0, 1))                                         # misregistration of the second block
    return blk


def sweep(a, b, outp, sec=1.4, fps=30, lead=0.0, hold=0.0):
    import subprocess, tempfile, os
    A_ = np.asarray(Image.open(a).convert("RGB"), float); B_ = np.asarray(Image.open(b).convert("RGB"), float)
    h, w = A_.shape[:2]; n = int(sec * fps)
    yy, xx = np.mgrid[0:h, 0:w].astype(float)
    edge_noise = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (12, 2)) * 60 + ndi.gaussian_filter(rng.normal(0, 1, (h, w)), (40, 6)) * 90
    td = tempfile.mkdtemp()
    for i in range(n):
        p = (i + 1) / n; p = p * p * (3 - 2 * p)
        front = -200 + p * (w + 400) - 0.25 * (yy - h / 2)
        m = (xx + edge_noise) < front
        f = np.where(m[..., None], B_, A_)
        Image.fromarray(f.astype(np.uint8)).save(f"{td}/f{i:03d}.png")
    # lead / hold: A held before and B held after the cut, so the clip can be one world of a shot (no world change mid-move)
    pad = f"tpad=start_mode=clone:start_duration={lead}:stop_mode=clone:stop_duration={hold}"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-framerate", str(fps), "-i", f"{td}/f%03d.png", "-vf", pad, "-c:v", "libx264", "-crf", "16", "-pix_fmt", "yuv420p", outp], check=True)


if mode == "paper":
    save(paper(1080, 1920), args[1]); sys.exit()
if mode == "inkclip":
    # real footage printed in the ink (the clip's own tone order, every pixel in place, paper multiplied under it):
    # inkclip IN.mp4 OUT.mp4 [--ss S] [--t S]  (Sam's honesty rule: nothing added or removed). Paper from --paper or a fresh sheet.
    import subprocess, tempfile
    pp = tempfile.mktemp(suffix=".jpg"); save(paper(1080, 1920), pp)
    lut = "lutrgb=r='%d+val*%d/255':g='%d+val*%d/255':b='%d+val*%d/255'" % (INK[0], PAPER[0] - INK[0], INK[1], PAPER[1] - INK[1], INK[2], PAPER[2] - INK[2])
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(opt("--ss", 0.0)), *(["-t", str(opt("--t", 0.0))] if "--t" in args else []), "-i", args[1], "-loop", "1", "-i", pp,
                    "-filter_complex", f"[0]scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,format=gray,format=gbrp,{lut}[d];[1]format=gbrp[p];[d][p]blend=all_mode=multiply:all_opacity=0.35:shortest=1,format=yuv420p",
                    "-an", "-r", "30", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", args[2]], check=True); sys.exit()
if mode == "sweep":
    sweep(args[1], args[2], args[3], opt("--sec", 1.4), lead=opt("--lead", 0.0), hold=opt("--hold", 0.0)); sys.exit()
src = load(args[1]); h, w = src.shape[:2]
lum = (0.299 * src[..., 0] + 0.587 * src[..., 1] + 0.114 * src[..., 2]) / 255
out = paper(h, w)

COLOUR = "--colour" in args
if COLOUR:
    out = out * colour_block(src, k=6 if mode == "ink" else 4) / 255.0                                       # the colour block, multiplied into the paper
BLOCK = opt("--block", "")
if mode == "ink" and BLOCK == "colour":                    # one block of a two-block print: the picture's own colours only
    out = paper(h, w) * colour_block(src, k=6) / 255.0
    save(out, args[2]); sys.exit()
if mode == "ink":
    # duotone (or, with --colour, the key block over the colour block): tone order kept exactly; paper grain shows through
    t = np.clip((lum - np.quantile(lum, 0.01)) / (np.quantile(lum, 0.99) - np.quantile(lum, 0.01) + 1e-6), 0, 1)
    d = (1 - t) ** (1.1 if not COLOUR else 1.6)                                 # with colour, the ink carries only the darks
    out = out * (1 - d[..., None]) + INK[None, None, :] * d[..., None]
elif mode == "carve":
    lo, hi = (float(v) for v in (opt("--levels", "0.30,0.70").split(",")))
    cuts = opt("--cuts", 1.0)
    t = ndi.gaussian_filter(lum, 1.6)
    t = (t - np.quantile(t, 0.02)) / (np.quantile(t, 0.98) - np.quantile(t, 0.02) + 1e-6)
    det = t - ndi.gaussian_filter(t, 22)                                         # local contrast: vessels, edges become cuts
    t = np.clip(0.45 * t + 0.5 + 3.2 * det - 0.22, 0, 1)
    t = ndi.gaussian_filter(t, 2.0)                                              # v3: no pixel speckle; the cuts carry the tone
    block = chips(ndi.binary_closing(ndi.binary_opening(t < hi, iterations=2), iterations=2))
    lab, n = ndi.label(block); sz = ndi.sum(block, lab, range(1, n + 1)); block &= np.isin(lab, 1 + np.flatnonzero(sz >= 60))
    theta = flow(t, 48)                                                          # calm runs of parallel cuts
    tone = np.clip((t - lo) / (hi - lo), 0, 1)                                   # 0 = solid, 1 = nearly cleared
    # coverage of the cuts follows the tone: a stroke clears about L*w*0.6 px, one seed per spacing^2
    width = np.where(block, (3.0 + 5.0 * tone) * min(cuts, 2.0) ** 0.5, 0)
    cut = strokes(block, theta, width, h, w, spacing=10.0, length=(40, 130), prob=np.clip(tone * 0.42 * cuts ** 0.5, 0, 1) * (tone > 0.06))
    m = block & ~cut
    m |= chatter(block, h, w, reach=34, keep=0.10 * cuts)
    m = ink_texture(m, h, w)
    out[m] = out[m] * 0.08 + INK * 0.92
elif mode == "flat":
    dist = lambda c: np.sqrt(((src - c[None, None, :]) ** 2).sum(-1))
    cuts = opt("--cuts", 1.0)
    grey_m, lumi = grey_areas(src)
    ink_m = chips(dist(INK) < 90)
    subj = {k: chips(dist(np.array(c, float)) < 40, 0.7) & ~ink_m for k, c in SUBJECT.items()}   # before saffron: pink
    sf_m = chips(dist(SAFF) < 80, 0.7) & ~ink_m
    for m_ in subj.values():
        sf_m &= ~m_
    # v3: flick cuts in from the inside edge of every ink block (short, across the edge), and a sparse field of long
    # clearing cuts deep inside big blocks; chatter ridges left in the cleared paper next to the blocks
    din = ndi.distance_transform_edt(ink_m)
    lab_t, n_t = ndi.label(ink_m)
    thick = ndi.maximum(din, lab_t, range(1, n_t + 1)) if n_t else []
    thin = np.isin(lab_t, 1 + np.flatnonzero(np.asarray(thick) < 12)) if n_t else np.zeros_like(ink_m)
    calm = ndi.binary_dilation(thin, iterations=50)                         # lettering stays clean (recommendation 4)
    th_edge = flow(ink_m) + np.pi / 2                                         # across the edge
    rim = (din > 4) & (din < 26)
    flick = strokes(rim, th_edge, np.where(rim, 3.0 + 1.5 * cuts, 0), h, w, spacing=17 / cuts ** 0.5, length=(14, 34), keep=0.55)
    deep = din > 60
    clear = strokes(deep, flow(ink_m, 40), np.where(deep, 2.2 * cuts, 0), h, w, spacing=26 / cuts ** 0.5, length=(40, 140), keep=0.22 * cuts)
    CALM = "--calm" in args                                                   # printed words: ink edge and grain, no cuts
    if CALM:
        thin |= True; calm |= True
    ink_m = ink_m & ~((flick | clear) & (din > 3) & ~thin)
    solid = ink_m | sf_m | np.any(list(subj.values()), axis=0)
    enclosed = ndi.binary_fill_holes(solid) & ~solid          # paper held inside a block (a cone's letter disc): no chatter
    subj_any = np.any(list(subj.values()), axis=0) if subj else np.zeros_like(ink_m)
    calm |= ndi.binary_dilation(sf_m | subj_any, iterations=50)              # marks and colour blocks stay clean
    ink_m |= chatter(ink_m, h, w, reach=44, keep=0.14 * cuts) & ~sf_m & ~subj_any & ~ndi.binary_dilation(enclosed, iterations=3) & ~calm
    ink_m = ink_texture(ink_m, h, w)
    sf_m = ink_texture(sf_m, h, w)
    out[sf_m] = out[sf_m] * 0.15 + SAFF * 0.85
    for k, m_ in subj.items():          # the subject block: its own plate, slightly off register, printed before the key
        if m_.any():
            m_ = ink_texture(np.roll(m_, (3, 2), (0, 1)), h, w) & ~sf_m
            out[m_] = out[m_] * 0.12 + np.array(SUBJECT[k], float) * 0.88
    out[ink_m] = out[ink_m] * 0.08 + INK * 0.92
    mid = ink_texture(tint(grey_m & ~ink_m, lumi, h, w), h, w)            # mid-tones: key ink, carved in lines
    out[mid] = out[mid] * 0.08 + INK * 0.92
elif mode == "reverse":
    # white-line print (Sam, 7 Dec 2026, recommendation 1): the block is solid key ink and the drawing is CUT into it,
    # so dark drawn lines print as paper lines on black; saffron and subject-ink shapes print in their colour inside the
    # cut areas; mid greys print as a carved tint. For turns and big moments (at most 3 an act: LinoAct.plate).
    dist = lambda c: np.sqrt(((src - c[None, None, :]) ** 2).sum(-1))
    cuts = opt("--cuts", 1.0)
    grey_m, lumi = grey_areas(src)
    line_m = chips(dist(INK) < 90, 0.6)                                      # drawn lines -> cut away (paper)
    subj = {k: chips(dist(np.array(c, float)) < 40, 0.6) & ~line_m for k, c in SUBJECT.items()}
    sf_m = chips(dist(SAFF) < 80, 0.6) & ~line_m
    for m_ in subj.values():
        sf_m &= ~m_
    colour = sf_m | np.any(list(subj.values()), axis=0)
    ink_m = ~(line_m | colour | ndi.binary_dilation(grey_m, iterations=1))
    # the cleared lines get a firm cut edge; big solid areas keep a few long clearing cuts and chatter, as on a block
    # big solid areas get long sweeping cuts that flow in one gentle direction across the block (Pinterest study,
    # 7 Dec 2026: white-line prints fill their black with directional gouge marks that carry motion)
    deep = ndi.distance_transform_edt(ink_m) > 40
    field = ndi.gaussian_filter(rng.normal(0, 1, (h, w)), 160)
    theta = 0.35 * np.sin(np.linspace(0, 2.2 * np.pi, w))[None, :] + field / (np.abs(field).max() + 1e-6) * 0.6
    quiet = np.zeros((h, w), bool)                       # --quiet x0:y0:x1:y1,...  clean black where words will sit (Designer, act 4)
    for r_ in (opt("--quiet", "") or "").split(","):
        if r_:
            x0q, y0q, x1q, y1q = (int(float(v) * w / 1920) for v in r_.split(":")); quiet[y0q:y1q, x0q:x1q] = True
    deep &= ~ndi.binary_dilation(quiet, iterations=60)   # strokes start well outside, so none reach in
    clear = strokes(deep, theta, np.where(deep, 2.6 * cuts, 0), h, w, spacing=30 / cuts ** 0.5, length=(120, 300), keep=0.14 * cuts)
    clear &= ~quiet
    ink_m &= ~clear
    ink_m = ink_texture(ink_m, h, w)
    out[sf_m] = out[sf_m] * 0.15 + SAFF * 0.85
    for k, m_ in subj.items():
        if m_.any():
            out[m_] = out[m_] * 0.12 + np.array(SUBJECT[k], float) * 0.88
    out[ink_m] = out[ink_m] * 0.08 + INK * 0.92
    mid = ink_texture(tint(grey_m, lumi, h, w), h, w)
    out[mid] = out[mid] * 0.08 + INK * 0.92
else:
    sys.exit("mode: carve | ink | flat | reverse | paper")
save(out, args[2])
