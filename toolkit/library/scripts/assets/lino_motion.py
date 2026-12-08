"""lino_motion.py -- linocut animation that tells the story as Sam narrates it (Sam, 7 Dec 2026: "What i want is to use
linocut with animations to tell a story as i am narrating it so it would be great if the screen shows what i am
saying."). Every move is placed on a word of the narration, so the screen shows what is being said when it is said.

One shot = one Scene on the one paper. Its pieces are printed ONCE through the press (linocut.py), each in a few
variants, and moved per frame:
  piece(name, draw|image, size)   our drawing printed as a flat linocut block (ink + saffron), cut out of the paper
  photo_blocks(name, image)       a REAL photo as its two print blocks: its own colour block and its key ink
                                  (the colour-block reveal: the photo prints in front of you; nothing added)
  clone(piece)                    the same block printed again (copies of a strand cost nothing)
Moves (t = seconds from the shot's start; use the word times the kit passes in):
  land(p, t, x, y)        the block is pressed onto the paper (quick settle, 'paper_set' / 'press_thump' sound)
  carve_on(p, t, sec)     the block is cut in along a gouged edge, left to right ('gouge_cut')
  ink_in(p, t, sec)       a block inked in place, slowly ('ink_roller')
  move(p, t, sec, x, y, scale, rot)   eased travel (puppetry)
  lift(p, t)              the block lifts off ('paper_lift')
  camera(t, sec, zoom, cx, cy)        a push into a point of the sheet
Boil: every block cycles its printed variants so a still block looks hand-printed and alive; set boil=0 for a block that
must stay dead still (a real photo's blocks never boil: they are evidence).
Drawing clock (linocut motion study, 8 Dec 2026; project styles/LINOCUT_MOTION_STUDY_2026-12-08.md): hand-made print
animation holds every drawing an EVEN number of frames (Webber 12 drawings/s, Lisa Decker 10/s, Kruus 8/s; ours was a
1/3/4-frame mix). Every piece's position, boil and reveal now step together on one clock (`clock`, default 10 drawings a
second = a new drawing every 3rd frame at 30 fps); only the camera glides on every frame (The Sacrifice: the pan runs on
ones while the figures step). Print breath: each new drawing the paper swaps grain and every boiling block shifts by
up to 1 px, as a re-pulled print does (references change 8-15% of the picture per drawing; ours changed 1-4%);
`breath=False` turns it off. caption(): clean words set on the paper (captions stay clean, never pressed).
Output: an mp4 (30 fps, 1920x1080) + the sound events [(t, kind)] for LinoAct.sound().
Run as a library: from lino_motion import Scene (scripts/assets on sys.path)."""
import hashlib, json, math, os, subprocess, tempfile, zlib
import numpy as np
from PIL import Image, ImageFilter, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
PRESS = os.path.join(HERE, "linocut.py")
PAPER = np.array([239, 230, 210.])
INK_C, SAFF_C, WHITE = (30, 23, 18), (232, 169, 42), (255, 255, 255)
SUBJECT_C = [(157, 36, 11), (83, 145, 100), (21, 77, 174), (235, 127, 172), (142, 197, 234)]   # linocut_kit.INKS subject inks
SUBJECT_N = ["cone_L", "cone_M", "cone_S", "geranium", "dalton_sky"]
OBJECT_C = [(222, 79, 44), (134, 154, 58), (110, 68, 38), (68, 137, 204), (127, 196, 174)]           # linocut.OBJECT: scarlet, leaf, wood (8 Dec 2026)
DALTON_HAND = (0.14, 0.50)     # the raised hand's fingertips in dalton_stephenson_V0001449_bust_noglass.png (x, y fraction)
INK_EXTRA = {"drab": (92, 80, 62), "cherry": (178, 24, 42), "red": (186, 40, 30)}   # v4 two-ink pulls: Dalton's dark, the mother's cherry, the candle red
FONTS = {"headline": os.path.join(HERE, "..", "..", "public", "fonts", "fraunces-latin-600-normal.woff2"),
         "mono": os.path.join(HERE, "..", "..", "public", "fonts", "jetbrains-mono-latin-500-normal.woff2")}
ease = lambda u: 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, u)))
out_back = lambda u: 1 + 2.2 * (u - 1) ** 3 + 1.2 * (u - 1) ** 2 if 0 <= u <= 1 else (0 if u < 0 else 1)


def _press(mode, src_png, out, *flags):
    subprocess.run(["python3", PRESS, mode, src_png, out, *flags], check=True, cwd=HERE)


_SPECK = {}
def _speck(shape, key):
    """a fixed field of carved flecks (0..1) per piece: blobs, not pixels, so the change reads as cut marks"""
    k = (shape, key)
    if k not in _SPECK:
        rng = np.random.default_rng(zlib.crc32(key.encode()))
        h, w = shape; sm = rng.random((max(2, h // 14), max(2, w // 14)))
        _SPECK[k] = np.asarray(Image.fromarray((sm * 255).astype(np.uint8)).resize((w, h), Image.NEAREST), float) / 255
    return _SPECK[k]


class Piece:
    def __init__(self, name, variants, blend="normal", boil=8):
        self.name, self.v, self.blend, self.boil = name, variants, blend, boil     # variants: list of RGBA uint8 arrays
        self.keys = []          # (t, {x, y, s, r, a}) keyframes, eased between
        self.reveal = None      # (t0, sec, kind) carve_on / ink_in
        self.land_t = None
        self.depth = 0.0        # parallax (v4): 1 = near layer moves the full drift, 0 = does not move
        self.h, self.w = variants[0].shape[:2]

    def state(self, t):
        if not self.keys or t < self.keys[0][0]:
            return None
        prev = self.keys[0]
        for k in self.keys[1:]:
            if t < k[0]:
                if not k[1].get("_travel", True):                     # a jump (land, carve): hold until its time
                    return dict(prev[1])
                u = ease((t - prev[0]) / max(1e-6, k[0] - prev[0]))
                return {q: prev[1][q] + (k[1][q] - prev[1][q]) * u for q in "xysra"}
            prev = k
        return dict(prev[1])


class Scene:
    def __init__(self, dur, cache, fps=30, seed=7, reverse=False, shown=None, clock=10, breath=True):
        """reverse: a white-line shot on a solid ink ground (pieces print as cut paper lines). shown: the set of
        subject inks already introduced earlier in the act (LinoAct passes one set per act): a subject colour's
        FIRST appearance in an act must roll in on its word with colour_in (Sam, 7 Dec 2026, recommendation 5)"""
        self.dur, self.fps, self.cache = dur, fps, cache
        self.reverse = reverse
        self.shown = shown if shown is not None else set()
        self.pieces, self.events, self.cam = [], [], []
        self.drifts = []        # parallax travel (v4): (t, sec, dx, dy)
        self.spec = []          # what defines the render (hashed for the cache)
        self.seed = seed
        self.clock, self.breath = clock, breath
        os.makedirs(cache, exist_ok=True)

    # ---------------------------------------------------------------- printing the blocks (once each)
    def _printed(self, key, make_src, mode, flags, n):
        out, files = [], []
        for k in range(n):
            h = hashlib.sha1(f"{key}|{mode}|{flags}|{k}|{'rev' if self.reverse else ''}".encode()).hexdigest()[:12]
            p = os.path.join(self.cache, f"{h}.png")
            if not os.path.exists(p):
                src = make_src()
                with tempfile.TemporaryDirectory() as td:
                    sp = os.path.join(td, "s.png"); src.save(sp); op = os.path.join(td, "o.jpg")
                    _press(mode, sp, op, "--w", str(src.width), "--seed", str(self.seed * 100 + k), *flags)
                    im = np.asarray(Image.open(op).convert("RGB"), float)
                # cut the print out of its paper: only ink (darker than paper) or saffron counts as printed; the block's own
                # paper never comes along (a pale box showed behind the tiny strand on a 2.2x push, 7 Dec 2026)
                lum = im.mean(-1)
                ink_a = np.clip((PAPER.mean() - lum - 45) / 35, 0, 1)
                saff_a = np.clip((70 - np.sqrt(((im - np.array(SAFF_C, float)) ** 2).sum(-1))) / 30, 0, 1)
                # subject-ink blocks (cone inks, geranium pink: colour study 7 Dec 2026) are printed too, light or dark
                subj_a = np.max([np.clip((70 - np.sqrt(((im - np.array(c, float)) ** 2).sum(-1))) / 30, 0, 1) for c in SUBJECT_C + OBJECT_C + list(INK_EXTRA.values())], axis=0)
                alpha = np.maximum(np.maximum(ink_a, saff_a), subj_a)
                if self.reverse:                                   # white-line shot: the key ink prints as cut paper lines
                    k_ = np.clip(ink_a - np.maximum(saff_a, subj_a), 0, 1)[..., None]
                    im = im * (1 - k_) + PAPER[None, None, :] * k_
                Image.fromarray(np.dstack([im, alpha * 255]).astype(np.uint8), "RGBA").save(p)
            out.append(np.asarray(Image.open(p).convert("RGBA")))
            files.append(os.path.basename(p))
        self._last_files = files
        return out

    def piece(self, name, draw, size, variants=3, boil=8, cuts=1.0, calm=False, blend="normal"):
        """blend="multiply": an overprint (Pinterest study, 7 Dec 2026): a see-through ink laid over another makes a third
        colour where they cross, as two printing inks do (for colour-mixing explanations)"""
        """draw(d, w, h) draws ink / saffron / white shapes on a white canvas of `size`"""
        w, h = size
        def make():
            c = Image.new("RGB", (w, h), WHITE); draw(ImageDraw.Draw(c), w, h); return c
        src_key = hashlib.sha1(make().tobytes()).hexdigest()
        flags = (("--cuts", str(cuts)) if cuts != 1 else ()) + (("--calm",) if calm else ())
        p = Piece(name, self._printed(src_key, make, "flat", flags, variants), blend=blend, boil=boil)
        a = np.asarray(make(), float)
        p.subject = {k for k, c in zip(SUBJECT_N, SUBJECT_C) if (np.sqrt(((a - np.array(c, float)) ** 2).sum(-1)) < 40).mean() > 0.002}
        self.pieces.append(p); self.spec.append(["piece", name, src_key, variants, boil, self.reverse, blend]); return p

    def words(self, name, text, size=96, font="headline", variants=2, boil=6, frame=False):
        """printed words (Sam, 7 Dec 2026, recommendation 4): a title, turn card or big number set in the channel's
        headline serif (Fraunces 600) and pulled through the press, so the type has the ink's edge and grain.
        Captions and exhibit labels stay clean Remotion text."""
        f = ImageFont.truetype(FONTS[font], size)
        x0, y0, x1, y1 = ImageDraw.Draw(Image.new("RGB", (8, 8))).textbbox((0, 0), text, font=f)
        pad = int(size * 0.35); w, h = x1 - x0 + 2 * pad, y1 - y0 + 2 * pad
        if frame:
            pad2 = int(size * 0.75); w, h = x1 - x0 + 2 * pad2, y1 - y0 + 2 * pad2
            def draw(d, w_, h_):
                d.text((pad2 - x0, pad2 - y0), text, font=f, fill=INK_C)
                bw = max(10, size // 7); m = int(size * 0.2)
                for box in ((m, m, w_ - m, m + bw), (m, h_ - m - bw, w_ - m, h_ - m), (m, m, m + bw, h_ - m), (w_ - m - bw, m, w_ - m, h_ - m)):
                    d.rectangle(box, fill=INK_C)
            q = self.piece(name, draw, (w, h), variants=variants, boil=boil, calm=True); q.maker = "words"; return q
        q = self.piece(name, lambda d, w_, h_: d.text((pad - x0, pad - y0), text, font=f, fill=INK_C), (w, h), variants=variants, boil=boil, calm=True)
        q.no_shadow = True; q.maker = "words"; return q                          # printed words sit IN the paper, no cast shadow

    def colour_in(self, p, t, sec, x=960, y=540, s=1.0):
        """a subject colour arrives: rolled on, on the word that names it, with the roller sound (first appearance of
        a subject ink in an act must use this; later appearances may land or move normally)"""
        self.ink_in(p, t, sec, x, y, s, sound="roller"); p.entry = (t, "colour")

    def caption(self, name, text, size=40, font="headline", colour=INK_C, max_w=1500, bg=False):
        """clean words on the paper (motion study, 8 Dec 2026: The Sacrifice sets one short line of small serif on the
        paper under the picture; editorial prints set words on the margin, never over busy cuts). Not pressed, never
        boils or breathes. Wraps to max_w; returns a piece to land / lift like any other."""
        f = ImageFont.truetype(FONTS[font], size); dd = ImageDraw.Draw(Image.new("RGB", (8, 8)))
        lines, cur = [], ""
        for wd in text.split():
            t2 = (cur + " " + wd).strip()
            if dd.textlength(t2, font=f) > max_w and cur: lines.append(cur); cur = wd
            else: cur = t2
        lines.append(cur)
        lh = int(size * 1.3); w = int(max(dd.textlength(l, font=f) for l in lines)) + 8; h = lh * len(lines) + 8
        if bg: w, h = w + int(size * 0.9), h + int(size * 0.4)          # bg: a strip of the paper under the words (clean ground on a map or photo)
        im = Image.new("RGBA", (w, h), tuple(int(v) for v in PAPER) + (255,) if bg else (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        for k, l in enumerate(lines):
            d.text(((w - dd.textlength(l, font=f)) / 2, (h - lh * len(lines)) / 2 + k * lh), l, font=f, fill=tuple(colour) + (255,))
        p = Piece(name, [np.asarray(im)], boil=0); p.caption = True
        self.pieces.append(p); self.spec.append(["caption", name, text, size, font, tuple(colour), bg]); return p

    def photo_blocks(self, name, image_path, size=(1920, 1080), fit="cover", crop=None):
        """a REAL photo as its two print blocks (colour, then key ink); they never boil (evidence stays still).
        fit="contain": the picture keeps its own shape inside `size` (a page on the paper; the rest of the block is
        bare paper, not printed); crop=(x0, y0, x1, y1) in the image's own px first. After the call, p.fit_map(x, y)
        maps image px to block px (add the block's land position minus half its size for screen px)."""
        src_w, src_h = Image.open(image_path).size
        cx0, cy0, cx1, cy1 = crop or (0, 0, src_w, src_h)
        cw, ch = cx1 - cx0, cy1 - cy0
        s = (max if fit == "cover" else min)(size[0] / cw, size[1] / ch)
        nw, nh = round(cw * s), round(ch * s)
        ox, oy = (size[0] - nw) // 2, (size[1] - nh) // 2
        def make():
            im = Image.open(image_path).convert("RGB").crop((cx0, cy0, cx1, cy1)).resize((nw, nh), Image.LANCZOS)
            c = Image.new("RGB", size, WHITE); c.paste(im, (ox, oy)); return c
        key = hashlib.sha1(open(image_path, "rb").read()).hexdigest() + (f"|{size}|{fit}|{crop}" if (fit != "cover" or crop or tuple(size) != (1920, 1080)) else "")
        col = self._printed(key + "c", make, "ink", ("--block", "colour"), 1)[0].copy()
        col[..., 3] = 255                                                       # the colour block is a full sheet, multiplied
        if fit != "cover":                                                      # only the picture's own area is printed
            col[..., 3] = 0; col[max(0, oy):oy + nh, max(0, ox):ox + nw, 3] = 255
        key_ink = self._printed(key + "k", make, "ink", (), 1)[0].copy()
        lum = key_ink[..., :3].astype(float).mean(-1)
        key_ink[..., 3] = (np.clip((PAPER.mean() - lum) / (PAPER.mean() - 24), 0, 1) * 255).astype(np.uint8)
        key_ink[..., :3] = np.array(INK_C, np.uint8)
        if fit != "cover":
            outside = np.ones(key_ink.shape[:2], bool); outside[max(0, oy):oy + nh, max(0, ox):ox + nw] = False; key_ink[outside, 3] = 0
        a = Piece(name + "_colour", [col], blend="multiply", boil=0); b = Piece(name + "_key", [key_ink], boil=0)
        a.fit_map = b.fit_map = lambda x, y: (ox + (x - cx0) * s, oy + (y - cy0) * s)
        a.subject = b.subject = set()
        self.pieces += [a, b]; self.spec.append(["photo", name, key]); return a, b

    # ---------------------------------------------------------------- v2 frame upgrades (Sam, 8 Dec 2026, all four chosen)
    def ground(self, name, image_path=None, draw=None, crop=None, levels="0.12,0.48", colour=True, variants=3, boil=4,
               proof=False, press_mode=None, quiet=None):
        """FULL FRAMES: a carved scene behind the shot (room, street, sky, desk), so no made shot is one drawing on bare
        paper. Either a public-domain period engraving carved through the press (image_path + crop, cover-fit to
        1920x1080; CARVED FROM REAL ENGRAVINGS), or our own scene drawing (draw(d, w, h) with greys the flat press cuts
        into line tints). Lies under every other piece; a full opaque sheet. proof=True also returns a pale first proof
        state (see proof_in)."""
        if image_path:
            def make():
                im = Image.open(image_path).convert("RGB")
                if crop: im = im.crop(crop)
                s = max(1920 / im.width, 1080 / im.height); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
                ox, oy = (im.width - 1920) // 2, (im.height - 1080) // 2
                im = im.crop((ox, oy, ox + 1920, oy + 1080))
                if press_mode == "reverse":                    # calm the plate's aquatint grain so the white lines read clean
                    from PIL import ImageFilter, ImageOps
                    im = ImageOps.autocontrast(im.filter(ImageFilter.MedianFilter(7)), cutoff=2)
                return im
            key = hashlib.sha1(open(image_path, "rb").read()).hexdigest() + f"|{crop}"
            mode, flags = "carve", ("--levels", levels) + (("--colour",) if colour is True else ())
        else:
            def make():
                c = Image.new("RGB", (1920, 1080), WHITE); draw(ImageDraw.Draw(c), 1920, 1080); return c
            key = hashlib.sha1(make().tobytes()).hexdigest(); mode, flags = "flat", ()
        if press_mode == "plate" and image_path:         # the period plate AS IT IS (Sam, 8 Dec 2026: "I like these old paintings and if we can
            a_ = np.asarray(make(), float) / 255           # use them as it is anywhere then we should"): its own hand colouring printed on our paper
            a_ = np.clip((a_ - 0.5) * 1.1 + 0.5, 0, 1); lum = a_.mean(-1, keepdims=True); a_ = np.clip(lum + (a_ - lum) * 1.25, 0, 1)
            paper = np.asarray(Image.open(os.path.join(HERE, "..", "..", "public", "assets", "sources", "linocut", "paper.jpg")).convert("RGB").resize((1920, 1080)), float)
            v = np.dstack([np.clip(a_ * paper, 0, 255), np.full((1080, 1920), 255.)]).astype(np.uint8)
            p = Piece(name, [v], boil=0); p.subject = set(); p.is_ground = True
            self.pieces.insert(0, p); self.spec.append(["plate", name, key])
            if not proof: return p
            q = Piece(name + "_proof1", [(v.astype(float) * [0.3, 0.3, 0.3, 1] + np.r_[PAPER, 0] * [0.7, 0.7, 0.7, 0]).astype(np.uint8)], boil=0)
            q.subject = set(); q.is_ground = True; self.pieces.insert(0, q); self.spec.append(["proof1", name]); return p, q
        if press_mode == "reverse":                      # a white-line scene: the whole sheet is the cut block
            mode, flags = "reverse", (("--quiet", quiet) if quiet else ())
        rv, self.reverse = self.reverse, False
        raw = self._printed(key + "|ground", make, mode, flags, variants)
        self.reverse = rv
        # a ground is the whole printed sheet (its own paper grain, colour block and cuts), fully opaque
        vs = [np.dstack([np.asarray(Image.open(os.path.join(self.cache, f)).convert("RGB")), np.full((1080, 1920), 255, np.uint8)])
              for f in self._last_files]
        if colour == "own" and image_path:               # the carved key over the plate's own hand colouring (Sam, 8 Dec 2026: more colour)
            src = np.asarray(make(), float) / 255
            lum = src.mean(-1, keepdims=True); src = np.clip(lum + (src - lum) * 1.6, 0, 1)
            tintc = 0.42 + 0.58 * src                                            # printed light, like a colour block under the key
            vs = [np.dstack([np.clip(v[..., :3].astype(float) * tintc, 0, 255), v[..., 3]]).astype(np.uint8) for v in vs]
            self.spec.append(["ownc", name])
        p = Piece(name, vs, boil=boil); p.subject = set(); p.is_ground = True
        self.pieces.insert(0, p); self.spec.append(["ground", name, key, mode, flags, variants, boil])
        if not proof:
            return p
        pale = []                                       # first proof state: the key block pulled pale, as a light first pull
        for v in vs:
            a = v.astype(float); a[..., :3] = a[..., :3] * 0.32 + PAPER[None, None, :] * 0.68
            pale.append(a.astype(np.uint8))
        q = Piece(name + "_proof1", pale, boil=boil); q.subject = set(); q.is_ground = True
        self.pieces.insert(0, q); self.spec.append(["proof1", name])
        return p, q

    def figure(self, name, image_path, crop, height, mirror=False, mode="ink", colour=True, variants=2, boil=4, levels="0.12,0.48", mask_path=None, trim_left=0.0):
        """CARVED FROM REAL ENGRAVINGS (Sam, 8 Dec 2026: "We can draw the characters in a much better way"): a person cut
        out of a public-domain period plate (rembg mask of the crop), printed through the press in the key ink over the
        plate's own colours (mode ink --colour; carve for a cut look), standing on the scene as a cut-out. height: px on
        screen. Never a likeness of a named person: the figure is a period figure."""
        im = Image.open(image_path).convert("RGB").crop(crop)
        if mirror: im = im.transpose(Image.FLIP_LEFT_RIGHT)
        s = height / im.height; im = im.resize((max(1, round(im.width * s)), height), Image.LANCZOS)
        key = hashlib.sha1(open(image_path, "rb").read()).hexdigest()[:16] + f"|{crop}|{height}|{mirror}"
        mp = os.path.join(self.cache, "mask_" + hashlib.sha1(key.encode()).hexdigest()[:12] + ".png")
        if mask_path:                                    # a hand-checked mask saved beside the source (v4: Dalton's raised hand)
            mk = Image.open(mask_path).convert("L").crop(crop)
            if mirror: mk = mk.transpose(Image.FLIP_LEFT_RIGHT)
            mk.resize(im.size, Image.LANCZOS).save(mp)
        if not os.path.exists(mp):
            from rembg import remove, new_session
            if not hasattr(Scene, "_rembg"): Scene._rembg = new_session("u2net")
            remove(im, session=Scene._rembg, only_mask=True).save(mp)
        from scipy import ndimage as ndi
        m = np.asarray(Image.open(mp).convert("L"), float) / 255
        if trim_left: m[:, :int(m.shape[1] * trim_left)] = 0           # drop a neighbour the cut caught at the left
        lab, nl = ndi.label(m > 0.5)                                    # cleanliness study CL2: no stray fragments of neighbours
        if nl > 1:
            sz = ndi.sum(m > 0.5, lab, range(1, nl + 1)); m = m * np.isin(lab, 1 + np.where(sz >= 0.05 * sz.max())[0])
        m = ndi.gaussian_filter((m > 0.5).astype(float), 1.0)
        out = []
        for k in range(variants):
            h_ = hashlib.sha1(f"fig|{key}|{mode}|{colour}|{levels}|{k}".encode()).hexdigest()[:12]
            p = os.path.join(self.cache, f"{h_}.png")
            if not os.path.exists(p) and mode == "own":      # the plate's own hand colouring, printed on our paper (multiply), a touch richer
                a_ = np.asarray(im, float) / 255
                a_ = np.clip((a_ - 0.5) * 1.18 + 0.5, 0, 1)
                lum = a_.mean(-1, keepdims=True); a_ = np.clip(lum + (a_ - lum) * 1.45, 0, 1)
                Image.fromarray((a_ * PAPER[None, None, :]).astype(np.uint8)).save(p)
            if not os.path.exists(p):
                with tempfile.TemporaryDirectory() as td:
                    src = Image.new("RGB", im.size, WHITE); src.paste(im, (0, 0), Image.fromarray((m * 255).astype(np.uint8)))
                    sp = os.path.join(td, "s.png"); src.save(sp); op = os.path.join(td, "o.jpg")
                    fl = ["--w", str(im.width), "--seed", str(self.seed * 100 + k)] + (["--colour"] if colour else []) + (["--levels", levels] if mode == "carve" else [])
                    _press(mode, sp, op, *fl)
                    Image.open(op).convert("RGB").save(p)
            rgb = np.asarray(Image.open(p).convert("RGB"))
            out.append(np.dstack([rgb, (m * 255).astype(np.uint8)]))
        q = Piece(name, out, boil=boil); q.subject = set(); self.pieces.append(q)
        self.spec.append(["figure", name, key, mode, colour, variants, levels, trim_left, "nofrag"]); return q

    def proof_in(self, full, pale, t_pale, t_full, sec=1.0):
        """PROOF STATES: the print builds state by state: the pale first pull is pressed at t_pale, then the full key
        block is rolled over it at t_full along the gouged edge (roller sound)."""
        self.land(pale, t_pale, 960, 540, sound="set")
        self.ink_in(full, t_full, sec, 960, 540, sound="roller")

    def cutout(self, p, px=12, colour=None):
        """a drawing laid over a carved ground is cut out with a paper border (as a cut-paper print laid on the scene),
        so the object reads against busy cuts. Rough edge, done once per printed variant."""
        from scipy import ndimage as ndi
        col = np.array(colour if colour is not None else PAPER, float)
        out = []
        for k, v in enumerate(p.v):
            a = v.astype(float); al = a[..., 3] / 255
            pad = px + 4
            big = np.zeros((a.shape[0] + 2 * pad, a.shape[1] + 2 * pad, 4)); big[pad:-pad, pad:-pad] = a
            alb = big[..., 3] / 255
            yy, xx = np.mgrid[-px:px + 1, -px:px + 1]; disk = (xx ** 2 + yy ** 2) <= px * px
            halo = ndi.binary_fill_holes(ndi.binary_dilation(alb > 0.3, structure=disk))     # the whole silhouette is backed by paper
            rng = np.random.default_rng(k + 11)
            halo = ndi.binary_opening(halo | (ndi.binary_dilation(halo, iterations=2) & (rng.random(halo.shape) < 0.35)), iterations=1)
            base = np.zeros_like(big); base[..., :3] = col; base[..., 3] = halo * 255.
            al2 = alb[..., None]
            rgb = big[..., :3] * al2 + base[..., :3] * (1 - al2)
            out.append(np.dstack([rgb, np.maximum(base[..., 3], big[..., 3])]).astype(np.uint8))
        p.v = out; p.h, p.w = out[0].shape[:2]; self.spec.append(["cutout", p.name, px])
        return p

    def block_of(self, p, name=None, margin=40):
        """BLOCK BESIDE ITS PRINT: the carved lino block that printed `p`: mirrored, its raised (printing) parts inked
        black-brown, the cut-away parts the bare lino, on a bevelled block. Land it beside the print."""
        a = p.v[0].astype(float); al = a[..., 3] / 255
        al = al[:, ::-1]
        h, w = al.shape; H, W = h + 2 * margin, w + 2 * margin
        LINO, BEVEL, INKED = np.array([139, 118, 92.]), np.array([96, 80, 62.]), np.array([24, 19, 16.])
        rgb = np.zeros((H, W, 3)) + LINO
        rng = np.random.default_rng(5)
        rgb += rng.normal(0, 5, (H, W, 1))                                    # the lino's grain
        rgb[:10] = rgb[-10:] = BEVEL; rgb[:, :10] = rgb[:, -10:] = BEVEL       # bevelled edge
        inner = rgb[margin:margin + h, margin:margin + w]
        inner[:] = inner * (1 - al[..., None]) + INKED * al[..., None]
        sheen = np.clip(1 - np.abs(np.linspace(-1, 1, W))[None, :] * 0.25, 0.75, 1)   # a soft sheen of wet ink
        rgb = rgb * sheen[..., None]
        q = Piece(name or p.name + "_block", [np.dstack([np.clip(rgb, 0, 255), np.full((H, W), 255.)]).astype(np.uint8)], boil=0)
        q.subject = set(); self.pieces.append(q); self.spec.append(["block", q.name, p.name, margin]); return q

    def clone(self, p, name=None):
        q = Piece(name or p.name + "+", p.v, p.blend, p.boil); self.pieces.append(q); self.spec.append(["clone", q.name, p.name]); return q

    # ---------------------------------------------------------------- moves
    def _key(self, p, t, travel=True, sec=None, **st):
        base = p.state(t) or {"x": 960, "y": 540, "s": 1.0, "r": 0.0, "a": 1.0}
        if p.keys and sec is not None:                     # hold where it was until t, then travel for sec
            p.keys.append((t, dict(base)))
            t = t + sec
        k = {**base, **st, "_travel": travel}
        p.keys.append((round(t, 3), k)); p.keys.sort(key=lambda kv: kv[0])
        self.spec.append(["key", p.name, round(t, 3), {q: round(v, 2) for q, v in st.items()}])

    def land(self, p, t, x, y, s=1.0, r=0.0, sound="set"):
        self._key(p, t, travel=False, x=x, y=y, s=s, r=r, a=1.0); p.land_t = t
        if getattr(p, "entry", None) is None or t < p.entry[0]: p.entry = (t, "land")
        if sound: self.events.append((t, sound))

    def carve_on(self, p, t, sec, x, y, s=1.0, r=0.0):
        self._key(p, t, travel=False, x=x, y=y, s=s, r=r, a=1.0); p.reveal = (t, sec, "carve")
        if getattr(p, "entry", None) is None or t < p.entry[0]: p.entry = (t, "carve")
        self.events.append((t, "gouge"))

    def ink_in(self, p, t, sec, x=960, y=540, s=1.0, sound="roller"):
        self._key(p, t, travel=False, x=x, y=y, s=s, r=0.0, a=1.0); p.reveal = (t, sec, "ink")
        if getattr(p, "entry", None) is None or t < p.entry[0]: p.entry = (t, "ink")
        if sound: self.events.append((t, sound))

    def move(self, p, t, sec, **st):
        self._key(p, t, sec=sec, **st)

    def lift(self, p, t, sec=0.3, sound="lift"):
        self._key(p, t, sec=sec, a=0.0)
        if sound: self.events.append((t, sound))

    def peel(self, t, sec, sheet_path, sound="lift"):
        """MOT-019 LinoPeel (Sam, 8 Dec 2026: chapter turns reveal the next card by peeling the sheet off the block):
        `sheet_path` (the last frame of the shot before) covers the frame at t and is peeled off from the bottom-right
        corner along a straight fold, its back showing as a curling flap, uncovering this shot; steps on the drawing
        clock like every piece. Chapter turns only (max 10 per episode)."""
        self.peel_spec = (t, sec, sheet_path)
        self.spec.append(["peel", t, sec, hashlib.sha1(open(sheet_path, "rb").read()).hexdigest()[:12]])
        if sound: self.events.append((t, sound))

    def _peel(self, canvas, t):
        t0, sec, path = self.peel_spec
        if t >= t0 + sec:
            return canvas
        if not hasattr(self, "_sheet"):
            self._sheet = np.asarray(Image.open(path).convert("RGB").resize((1920, 1080)), float)
            yy, xx = np.mgrid[0:1080, 0:1920].astype(float)
            self._n = np.array([0.8, 0.6]); self._proj = xx * 0.8 + yy * 0.6; self._xx, self._yy = xx, yy
        if t < t0:
            return self._sheet.copy()
        u = ease((t - t0) / sec)
        dmax = 1920 * 0.8 + 1080 * 0.6
        d = dmax * (1 - u) - 8
        sd = self._proj - d                                     # > 0: peeled (the card shows)
        out = canvas.copy()
        cover = sd <= 0
        out[cover] = self._sheet[cover]
        # the flap: the peeled part of the sheet folded back over the line (its back: plain paper, shaded at the fold)
        rx, ry = self._xx - 2 * sd * 0.8, self._yy - 2 * sd * 0.6     # reflected point for sd < 0
        flap = (sd < 0) & (-sd <= d) & (rx >= 0) & (rx < 1920) & (ry >= 0) & (ry < 1080)
        if flap.any():
            back = PAPER * 0.93
            shade = np.clip(1 - 0.22 * np.exp(sd[flap] / 60), 0.7, 1)[:, None]          # darker near the fold
            out[flap] = back[None, :] * shade
        sh = (sd > 0) & (sd < 70) & (d > 0)                     # the flap's shadow on the card
        out[sh] = out[sh] * (1 - 0.28 * (1 - sd[sh] / 70))[:, None]
        edge = flap & (sd > -3)
        out[edge] = out[edge] * 0.6
        return out

    # ---------------------------------------------------------------- v4 devices (Sam, 8 Dec 2026 16:41: "Apply them")
    def layer(self, p, depth):
        """PARALLAX (upgrade 5): put a piece on a depth layer: 1.0 = the near layer (moves the full drift), 0.33 = the
        room/sky behind (a third). A ground on a layer moves too: land it at s >= 1 + 2*|drift|*depth/1920 so no edge shows
        (drift() checks this at render)."""
        p.depth = float(depth); self.spec.append(["depth", p.name, round(depth, 3)]); return p

    def drift(self, t, sec, dx, dy=0.0):
        """PARALLAX: the camera slides sideways through the layers (Within Motion / Johnny Harris): every piece moves
        -dx*depth over sec, eased; runs on every frame like the camera. Calm limits (director table): one drift a shot,
        near layer 6-14 px/s, never in the same second as a camera push."""
        assert abs(dx) / max(sec, 1e-6) <= 16 and abs(dy) / max(sec, 1e-6) <= 16, "drift faster than 16 px/s on the near layer"
        for t0, s0, zz, _x, _y in self.cam:
            assert not (t0 < t + sec and t < t0 + s0), "a drift and a camera push overlap"
        self.drifts.append((t, sec, dx, dy)); self.spec.append(["drift", t, sec, dx, dy])

    def _drift(self, t):
        dx = dy = 0.0
        for t0, sec, x, y in self.drifts:
            u = ease((t - t0) / sec) if t >= t0 else 0
            dx += x * u; dy += y * u
        return dx, dy

    def reink(self, p, rgb, name=None, subject=None, cut=0.6):
        """TWO-INK PRINT (upgrade 2): the SAME block printed again in another ink: same cuts, same grain, same size;
        only the ink changes. rgb: the new ink (e.g. SUBJECT_C[4] dalton_sky). The printed texture of the first pull is
        kept (darker cuts stay darker) so it reads as one block, two pulls."""
        ink = np.array(rgb, float); out = []
        for v in p.v:
            a = v.astype(float); m = a[..., 3] > 128
            lum = a[..., :3].mean(-1)
            lo, hi = (np.percentile(lum[m], 5), np.percentile(lum[m], 95)) if m.any() else (0, 255)
            l = np.clip((lum - lo) / max(1, hi - lo), 0, 1)[..., None]           # 0 = the key's ink, 1 = its cut-away paper
            cut = np.clip((l - 0.45) / 0.55, 0, 1) * cut                          # cut lines print pale: the same cuts, new ink
            rgb_ = ink[None, None, :] * (1 - cut) + PAPER[None, None, :] * cut
            out.append(np.dstack([rgb_, a[..., 3]]).astype(np.uint8))
        q = Piece(name or p.name + "_reink", out, blend=p.blend, boil=p.boil); q.ink = tuple(int(c) for c in rgb)
        q.subject = set(subject) if subject is not None else {k for k, c in zip(SUBJECT_N, SUBJECT_C) if np.linalg.norm(ink - np.array(c, float)) < 40}
        self.pieces.append(q); self.spec.append(["reink", q.name, p.name, tuple(int(c) for c in rgb), cut]); return q

    def ink_swap(self, a, b, t, sec=0.9, roller=True):
        """THE SIGNATURE MOVE: the brayer rolls across block `a` and it prints again as `b` (a reink of the same block)
        on the word. b is inked in along the roller's edge from left to right; a lifts away when the roller has passed.
        Both must be landed at the same place (b is placed where a is at t)."""
        st = a.state(t) or {"x": 960, "y": 540, "s": 1.0}
        self.__dict__.setdefault("touch", set()).add(tuple(sorted((a.name, b.name))))     # two pulls of one block overlap by design
        self.ink_in(b, t, sec, st["x"], st["y"], st["s"], sound="roller")
        b.entry = (t, "colour")
        self._key(a, t + sec, travel=False, a=0.0)
        if roller:
            hh = int(a.h * st["s"] * 1.08); ww = int(hh * 0.9)
            br = self._brayer(b, hh)
            x_from = st["x"] - a.w * st["s"] / 2 - ww * 0.2; x_to = st["x"] + a.w * st["s"] / 2 + ww * 0.6
            self._key(br, t - 0.12, travel=False, x=x_from, y=st["y"] + hh * 0.06, s=1.0, r=0.0, a=1.0)
            self._key(br, t + sec, travel=True, x=x_to, y=st["y"] + hh * 0.06, s=1.0, r=0.0, a=1.0)
            self._key(br, t + sec + 0.25, travel=True, x=x_to + 260, y=st["y"] + hh * 0.06, s=1.0, r=0.0, a=0.0)
        return b

    def _brayer(self, b, hh):
        """a printmaker's roller seen from above, its drum wet with b's ink; printed through the press once per size"""
        inkc = getattr(b, "ink", INK_C)
        w = int(hh * 0.9)
        def draw(d, W, H):                                   # drum (axis vertical) wet with the ink, the yoke and a handle trailing back
            dw = W * 0.34
            d.rounded_rectangle([W * 0.05, H * 0.02, W * 0.05 + dw, H * 0.98], radius=int(dw * 0.45), fill=inkc, outline=INK_C, width=max(4, W // 30))
            d.line([W * 0.05 + dw * 0.28, H * 0.08, W * 0.05 + dw * 0.28, H * 0.92], fill=WHITE, width=max(3, W // 45))   # the drum's wet shine
            ax = W * 0.05 + dw / 2
            d.line([ax, H * 0.02, W * 0.62, H * 0.5], fill=INK_C, width=max(6, W // 16))                                # yoke arms meet
            d.line([ax, H * 0.98, W * 0.62, H * 0.5], fill=INK_C, width=max(6, W // 16))
            d.rounded_rectangle([W * 0.6, H * 0.44, W * 0.98, H * 0.56], radius=int(H * 0.05), fill=INK_C)               # the handle
        p = self.piece(f"brayer_{w}_{inkc}", draw, (w, hh), variants=2, boil=6)
        p.subject = set()
        return p

    def dalton(self, name, height=560, mirror=False, paler=False, mode="ink"):
        """DALTON (upgrade 1): the one figure the viewer follows, carved from J. Stephenson's etching of John Dalton
        holding a glass to the light (Wellcome V0001449, public domain, drawn from life; SRC-177), with the glass painted
        out so his raised hand can hold what the shot needs. Profile facing left. mirror=True + paler=True = Jonathan.
        Shots where it acts carry the ILLUSTRATION tag. Hand position (fraction of the piece): DALTON_HAND.
        The bust is cut flat at its foot: land it so its bottom edge sits at or below the frame (y >= 1080 - height/2)."""
        src = os.path.join(HERE, "..", "..", "public", "assets", "sources", "dalton_stephenson_V0001449_bust_noglass.png")
        w_, h_ = Image.open(src).size
        p = self.figure(name, src, (0, 0, w_, h_), height, mirror=mirror, mode=mode, colour=False,
                        mask_path=src.replace(".png", "_mask.png"))
        if paler:
            p.v = [np.dstack([(v[..., :3].astype(float) * 0.62 + PAPER[None, None, :] * 0.38), v[..., 3]]).astype(np.uint8) for v in p.v]
            self.spec.append(["paler", name])
        p.hand = ((1 - DALTON_HAND[0]) if mirror else DALTON_HAND[0], DALTON_HAND[1])
        return p

    def at_hand(self, fig, x, y):
        """screen point of the figure's raised hand when the figure is landed at (x, y) at scale 1"""
        return x + (fig.hand[0] - 0.5) * fig.w, y + (fig.hand[1] - 0.5) * fig.h

    # ---------------------------------------------------------------- v4.2 (Sam, 8 Dec 2026: linocut animation study A-G adopted)
    def metamorph(self, a, b, t, sec=0.8, x=None, y=None, s=None):
        """METAMORPHOSIS (Webber, Dehisce): block a breaks into carved flecks while block b is cut in, fleck by fleck, in
        its place (motif links: the eye's front becomes the window, the jelly takes its tint)."""
        st = a.state(t) or {"x": 960, "y": 540, "s": 1.0}
        self._key(b, t, travel=False, x=st["x"] if x is None else x, y=st["y"] if y is None else y, s=st["s"] if s is None else s, r=0.0, a=1.0)
        b.reveal = (t, sec, "speck"); a.vanish = (t, sec)
        if getattr(b, "entry", None) is None: b.entry = (t, "colour" if b.subject else "land")
        self.__dict__.setdefault("touch", set()).add(tuple(sorted((a.name, b.name))))
        self.events.append((t, "gouge")); self.spec.append(["metamorph", a.name, b.name, t, sec])

    def black_breath(self, sec=0.6):
        """A BLACK BREATH before a new place (Hattin 26 s, The Sacrifice 124 s): the shot opens on black for `sec`"""
        p = Piece("breath", [np.dstack([np.zeros((1080, 1920, 3)) + np.array(INK_C, float), np.full((1080, 1920), 255.)]).astype(np.uint8)], boil=0)
        p.subject = set(); p.is_ground = False; self.pieces.append(p); p.breath = True
        self._key(p, 0.0, travel=False, x=960, y=540, s=1.0, r=0.0, a=1.0); self._key(p, sec, travel=False, a=0.0)
        self.spec.append(["breath", sec]); return p

    def move_in(self, t, sec, sheet_path, kind="slide", sound="lift"):
        """PRINT MOVES at big turns only (Hattin): kind "slide" = the next print slides in from the right over the last,
        its paper edge throwing a dark shadow; kind "tear" = the last print tears away along a ragged edge, right to left,
        showing this one under it. `sheet_path` = the last frame of the shot before."""
        self.move_spec = (t, sec, sheet_path, kind)
        self.spec.append(["move_in", t, sec, kind, hashlib.sha1(open(sheet_path, "rb").read()).hexdigest()[:12]])
        if sound: self.events.append((t, sound))

    def _move_in(self, canvas, t):
        t0, sec, path, kind = self.move_spec
        if t >= t0 + sec: return canvas
        if not hasattr(self, "_msheet"):
            self._msheet = np.asarray(Image.open(path).convert("RGB").resize((1920, 1080)), float)
            rng = np.random.default_rng(3); self._rag = np.interp(np.arange(1080), np.linspace(0, 1080, 60), rng.normal(0, 1, 60).cumsum() * 9)
        if t < t0: return self._msheet.copy()
        u = ease((t - t0) / sec); out = self._msheet.copy()
        if kind == "slide":
            bx = int(round(1920 * (1 - u)))
            if bx < 1920:
                out[:, bx:] = canvas[:, :1920 - bx]
                sh = np.clip(np.arange(60) / 60, 0, 1)[None, :, None]            # the new sheet's edge shadows the old print
                x0 = max(0, bx - 60); out[:, x0:bx] = out[:, x0:bx] * (0.55 + 0.45 * sh[:, 60 - (bx - x0):])
                if bx + 6 <= 1920: out[:, bx:bx + 6] = PAPER * 0.97
        else:                                                                    # tear: the old sheet is ripped away right to left
            edge = 1920 * (1 - u) + self._rag[:, None]
            xx = np.arange(1920)[None, :]
            gone = xx >= edge; out[gone] = canvas[gone]
            fib = (xx >= edge - 10) & (xx < edge)
            out[fib] = PAPER * 0.92
        return out

    def mat(self, captions=(), hole=(64, 44, 1856, 866), cap_y=932, size=34, tint=None, cap_colour=None):
        """THE PRINT ON ITS PAPER (study B, E): a paper mat over the picture with a window, a faint plate mark around it,
        and the caption as one small serif line in the margin under the picture (Hattin, The Sacrifice). captions:
        [(t, text), ...]; each replaces the last. Call LAST in a shot so it sits on top of every piece."""
        paper = np.asarray(Image.open(os.path.join(HERE, "..", "..", "public", "assets", "sources", "linocut", "paper.jpg")).convert("RGB").resize((1920, 1080)), float)
        a = np.full((1080, 1920), 255.); x0, y0, x1, y1 = hole; a[y0:y1, x0:x1] = 0
        rgb = paper.copy()
        if tint is not None:                                                    # a coloured or dark mat (v4.2c backgrounds)
            g = paper.mean(-1, keepdims=True) / 230.0; rgb = np.clip(np.array(tint, float) * (0.9 + 0.1 * g), 0, 255)
        for d, k in ((10, 0.90), (11, 0.93)):                                   # the plate mark pressed into the paper
            rgb[y0 - d, x0 - d:x1 + d] *= k; rgb[y1 + d - 1, x0 - d:x1 + d] *= k; rgb[y0 - d:y1 + d, x0 - d] *= k; rgb[y0 - d:y1 + d, x1 + d - 1] *= k
        m = Piece("mat", [np.dstack([rgb, a]).astype(np.uint8)], boil=0); m.subject = set(); m.is_mat = True; m.hole = hole
        self.pieces.append(m); self._key(m, 0.0, travel=False, x=960, y=540, s=1.0, r=0.0, a=1.0)
        self.spec.append(["mat", hole])
        caps = []
        for k, (t, text) in enumerate(captions):
            c = self.caption(f"cap{k}", text, size=size, font="headline", colour=cap_colour or INK_C, max_w=1500)
            c.on_mat = True; self._key(c, t, travel=False, x=960, y=cap_y, s=1.0, r=0.0, a=1.0)
            if k + 1 < len(captions): self._key(c, captions[k + 1][0], travel=False, a=0.0)
            caps.append(c)
        return m, caps

    def camera(self, t, sec, zoom, cx, cy):
        self.cam.append((t, sec, zoom, cx, cy)); self.spec.append(["cam", t, sec, zoom, cx, cy])

    # ---------------------------------------------------------------- render
    def _cam(self, t):
        z, cx, cy = 1.0, 960, 540
        for t0, sec, zz, x, y in self.cam:
            u = ease((t - t0) / sec) if t >= t0 else 0
            z, cx, cy = z + (zz - z) * u, cx + (x - cx) * u, cy + (y - cy) * u
        return z, cx, cy

    def frame(self, t, paper_img):
        tc = t
        if self.clock:                                                          # one drawing clock for every piece
            tc = math.floor(t * self.clock + 1e-6) / self.clock
        k_draw = int(round(tc * self.clock)) if self.clock else int(t * self.fps)
        if self.breath and not self.reverse and isinstance(paper_img, list):
            canvas = paper_img[k_draw % len(paper_img)].copy()
        else:
            canvas = (paper_img[0] if isinstance(paper_img, list) else paper_img).copy()
        t_real, t = t, tc
        over = [q for q in self.pieces if getattr(q, "is_mat", False)] + [q for q in self.pieces if getattr(q, "on_mat", False)]   # mat first, then the words on it
        for p in self.pieces:
            if p in over: continue
            st = p.state(t)
            if not st or st["a"] <= 0.01:
                continue
            k = 0 if p.boil <= 0 else (k_draw % len(p.v) if self.clock else int(t * p.boil) % len(p.v))
            arr = p.v[k]
            s = st["s"]
            if p.land_t is not None and 0 <= t - p.land_t < 0.2:             # pressed down: a 3% settle
                s *= 1 + 0.03 * (1 - out_back((t - p.land_t) / 0.2))
            im = Image.fromarray(arr, "RGBA")
            if abs(s - 1) > 1e-3 or abs(st["r"]) > 0.05:
                im = im.resize((max(1, round(p.w * s)), max(1, round(p.h * s))), Image.BICUBIC)
                if abs(st["r"]) > 0.05: im = im.rotate(st["r"], resample=Image.BICUBIC, expand=True)
            a = np.asarray(im, float)
            alpha = a[..., 3] / 255 * st["a"]
            if p.reveal and t < p.reveal[0] + p.reveal[1]:                     # carve-on / ink-in: a gouged edge travels across
                u = ease((t - p.reveal[0]) / p.reveal[1])
                hh, ww = alpha.shape
                yy, xx = np.mgrid[0:hh, 0:ww].astype(float)
                rng = np.random.default_rng(hash(p.name) % 2 ** 32)
                wob = np.interp(yy, np.linspace(0, hh, 40), rng.normal(0, 1, 40).cumsum() * (8 if p.reveal[2] == "carve" else 3))
                if p.reveal[2] == "speck":                                     # metamorphosis: the new block is cut in fleck by fleck
                    alpha = alpha * (_speck(alpha.shape, p.name) < u)
                else:
                    alpha = alpha * ((xx + wob) < u * (ww + 60) - 30)
            if getattr(p, "vanish", None) and t >= p.vanish[0]:                  # ... while the old one breaks into flecks
                u2 = ease((t - p.vanish[0]) / p.vanish[1])
                alpha = alpha * (_speck(alpha.shape, p.name + "v") >= u2)
            x0, y0 = round(st["x"] - a.shape[1] / 2), round(st["y"] - a.shape[0] / 2)
            if p.depth and self.drifts:                                          # parallax: near layers travel further
                ddx, ddy = self._drift(t_real); x0 -= round(ddx * p.depth); y0 -= round(ddy * p.depth)
            if self.breath and p.boil > 0:                                       # a re-pulled print sits up to 1 px off
                hh_ = zlib.crc32(f"{p.name}|{k_draw}".encode()) & 0xffff; x0 += (hh_ % 3) - 1; y0 += ((hh_ // 3) % 3) - 1
            X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(1920, x0 + a.shape[1]), min(1080, y0 + a.shape[0])
            if X1 <= X0 or Y1 <= Y0:
                continue
            if getattr(p, "shadow", 0) and p.blend != "multiply":               # v4.2c foreground: a soft contact shadow, so a
                pad, ox, oy = 34, 9, 13                                          # paper piece sits ON its ground instead of floating
                sh = Image.fromarray((np.pad(alpha, pad) * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(11))
                sh = np.asarray(sh, float) / 255 * p.shadow
                sx0, sy0 = x0 - pad + ox, y0 - pad + oy
                SX0, SY0, SX1, SY1 = max(0, sx0), max(0, sy0), min(1920, sx0 + sh.shape[1]), min(1080, sy0 + sh.shape[0])
                if SX1 > SX0 and SY1 > SY0:
                    canvas[SY0:SY1, SX0:SX1] *= (1 - sh[SY0 - sy0:SY1 - sy0, SX0 - sx0:SX1 - sx0, None] * 0.75)
            src = a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, :3]; al = alpha[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, None]
            dst = canvas[Y0:Y1, X0:X1]
            if p.blend == "multiply":
                canvas[Y0:Y1, X0:X1] = dst * (1 - al) + dst * src / 255 * al
            else:
                canvas[Y0:Y1, X0:X1] = dst * (1 - al) + src * al
        if getattr(self, "peel_spec", None):
            canvas = self._peel(canvas, t)
        z, cx, cy = self._cam(t_real)                                            # the camera glides on every frame
        if z > 1.001:
            w, h = 1920 / z, 1080 / z
            x0 = min(max(cx - w / 2, 0), 1920 - w); y0 = min(max(cy - h / 2, 0), 1080 - h)
            im = Image.fromarray(canvas.astype(np.uint8)).crop((round(x0), round(y0), round(x0 + w), round(y0 + h))).resize((1920, 1080), Image.BICUBIC)
            canvas = np.asarray(im, float)
        for p in over:                                                           # the mat and its margin caption never move with the camera
            st = p.state(t)
            if not st or st["a"] <= 0.01: continue
            a = p.v[0].astype(float); al = a[..., 3:] / 255 * st["a"]
            x0, y0 = round(st["x"] - a.shape[1] / 2), round(st["y"] - a.shape[0] / 2)
            X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(1920, x0 + a.shape[1]), min(1080, y0 + a.shape[0])
            canvas[Y0:Y1, X0:X1] = canvas[Y0:Y1, X0:X1] * (1 - al[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]) + a[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0, :3] * al[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
        if getattr(self, "overgrain", None) is not None:                         # v4.2f: ONE PAPER over everything, paintings included
            canvas = canvas * self.overgrain
        if getattr(self, "move_spec", None):
            canvas = self._move_in(canvas, t_real if False else t)
        return np.asarray(canvas).astype(np.uint8)

    def check_colour_events(self):
        """colour as an event: each subject ink new to the act first appears by colour_in, on its word"""
        first = {}
        for p in self.pieces:
            for k in getattr(p, "subject", ()):
                e = getattr(p, "entry", None)
                if e and (k not in first or e[0] < first[k][0]):
                    first[k] = (e[0], e[1], p.name)
        for k, (t, kind, nm) in sorted(first.items(), key=lambda kv: kv[1][0]):
            if k not in self.shown:
                assert kind == "colour", (f"{nm}: {k} first appears in this act at {t:.2f}s by '{kind}'; a subject colour's first "
                                          f"appearance rolls in on its word: S.colour_in(piece, t, sec, ...)")
                self.shown.add(k)

    def render(self, out_dir, name, paper_path):
        """renders once per spec (hash-named): returns (mp4 path, events)"""
        self.check_colour_events()
        h = hashlib.sha1(json.dumps([self.dur, self.spec, self.clock, self.breath, 2], default=str).encode()).hexdigest()[:10]
        out = os.path.join(out_dir, f"{name}_motion_{h}.mp4")
        if not os.path.exists(out):
            paper = np.asarray(Image.open(paper_path).convert("RGB").resize((1920, 1080)), float)
            if self.breath and not self.reverse:                                 # the paper's grain changes each drawing
                paper = [paper, np.roll(paper, (7, 11), (0, 1)), np.roll(paper[:, ::-1], (3, -5), (0, 1))]
            n = int(round(self.dur * self.fps))
            ff = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "1920x1080", "-r", str(self.fps), "-i", "-",
                                   "-c:v", "libx264", "-crf", "17", "-preset", "veryfast", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
            for i in range(n):
                ff.stdin.write(self.frame(i / self.fps, paper).tobytes())
            ff.stdin.close(); ff.wait()
        return out, sorted(self.events)
