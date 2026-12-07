"""The linocut kit (LOK-039 Linocut Press; Sam, 7 Dec 2026: "Start the linocut from here itself and start building the
necessary resources to push it for future videos."). Rules: library/rules/LINOCUT_STYLE.md. A LinoAct is the six-channel
Act with the linocut's defaults, so an act generator assembles shots from recipes instead of improvising the look:

    from linocut_kit import LinoAct
    A = LinoAct(rows, words, "E02-A4")
    A.paper_ground()                       # the one ground (cream paper)
    A.evidence(B(1, 2), "D_retina", "SRC-162", src_file, why, colour=True, exhibit="THE RETINA · PHOTOGRAPH")
    A.sweep(B(3), "D_carve", "SRC-162", src_file, at=word("back"), why="the photo becomes its carving")
    A.plate(B(4), "E1_dna", drawn_png, why, shotType="MEC")      # our drawing, printed flat
    A.mark(shot, "ring", (x, y), at, r=200)                       # saffron, carved
    A.know(B(5), "G_know", "WHAT WE KNOW", lines)                 # the list on the paper
    A.sound("roller", at)                                         # the press's own sounds, SFX-030

Honesty (style sheet section 2): evidence() prints a REAL picture through `linocut.py ink` (every pixel keeps its place
and tone order); carve/plate are our explanation and are never labelled as evidence. sweep() shows the real print first
and carves it on screen. Exhibit labels name what the picture is (and a date), never a credit (credits go in the
description: Sam, "No credits on screen")."""
import hashlib, os, subprocess
from six_channel_kit import Act, INKD

THEME = "LOK-039"
PRESS = "VIS-084"           # the linocut press (scripts/assets/linocut.py) as a registered tool
PRINTS = "SRC-167"         # every print the press makes (11_Sources; the real source rides in the ground)
SOUND = "SFX-030"           # LinoPress sound kit (scripts/lino-sfx.py)
LIB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "..", "library"))
OUT = "public/assets/sources/linocut/press/"   # every printed / carved file of every act lands here (hash-named)
PAPER = "public/assets/sources/linocut/paper.jpg"
SAFF = "#E8A92A"
SFX = {"gouge": ("gouge_cut", 3, -16), "roller": ("ink_roller", 2, -18), "lift": ("paper_lift", 2, -18),
       "set": ("paper_set", 2, -14), "thump": ("press_thump", 1, -12)}


def press(mode, src, *flags):
    """run the press once per (mode, source, flags): the output is named by a hash, so a rerun never re-prints and a
    changed source never overwrites an earlier print (Drive copies are never overwritten)"""
    key = hashlib.sha1((mode + "|" + " ".join(flags) + "|").encode() + open(os.path.join(LIB, src), "rb").read()).hexdigest()[:10]
    ext = ".mp4" if mode == "sweep" else ".jpg"
    out = OUT + f"{os.path.splitext(os.path.basename(src))[0]}_{mode}_{key}{ext}"
    if not os.path.exists(os.path.join(LIB, out)):
        os.makedirs(os.path.join(LIB, OUT), exist_ok=True)
        subprocess.run(["python3", "scripts/assets/linocut.py", mode, src, out, *flags], cwd=LIB, check=True)
    return out


# Colours (LINOCUT_STYLE.md 1a; Sam, 7 Dec 2026: "How will you decide on the colors of the various objects in the
# video?"). Shape carries identity, so almost everything is key ink. Saffron marks the ONE thing the narration is
# pointing at in that moment. A subject colour appears only where colour is the point, and the same thing always wears
# the same ink across the series. New subject inks are added here, sampled from the real evidence, never invented.
INKS = {
    "ink": "#1E1712", "saffron": "#E8A92A", "paper": "#EFE6D2",
    # cone inks LOCKED 7 Dec 2026 (Sam: palette B, styles/LINOCUT_COLOUR_STUDY_2026-12-07.md): stepped in value
    # (L dark, M mid) so they stay apart for colour-blind viewers (deutan/protan/tritan, ΔE 19+); every cone also
    # carries its letter L / M / S, so colour is never the only cue. Theme LOK-039 cones match.
    "cone_L": "#9D240B", "cone_M": "#539164", "cone_S": "#154DAE",
    "dalton_sky": "#8EC5EA",    # the sky-blue Dalton saw the geranium as (act 4 W2): always labelled; beside the geranium it
                                # nears it for deutan/protan viewers (ΔE 14-17), which is Dalton's own confusion
    "geranium": "#EB7FAC",      # sampled from geranium_stang (median, 102k px); marks on it in KEY ink, not saffron
    "retina": "from the photo",                                             # photo_blocks / ink --colour: its own block
}
CONE_LETTERS = True             # every cone printed with its letter (Sam, 7 Dec 2026, colour study)
# one subject-ink set per made frame (the cone trio counts as one set); lino-check SUBJECT enforces it
SUBJECT_SETS = {"cones": ("cone_L", "cone_M", "cone_S"), "geranium": ("geranium",)}
# marks on these subjects are key ink: saffron vanishes on them for tritan viewers (ΔE 9 on the geranium pink)
KEY_MARK_ON = ("geranium",)


def draw_cone(d, x, base_y, which, h=300, w=86, lit=True, letter=True):
    """one photoreceptor cone for a drawn plate (PIL ImageDraw on white), the series' one way of drawing a cone
    (colour study, 7 Dec 2026): the body painted in its locked ink (flat prints it as its own block), a key-ink outline,
    and its letter in key ink so colour is never the only cue. lit=False: outline only (olo: only M is printed).
    which: 'L' | 'M' | 'S'. Returns the body's bounding box."""
    from PIL import ImageFont
    rgb = lambda hx: tuple(int(hx[i:i + 2], 16) for i in (1, 3, 5))
    key, white = rgb(INKS["ink"]), (255, 255, 255)
    def body(pad, fill):
        ww = w + 2 * pad
        d.polygon([(x - ww // 2, base_y), (x + ww // 2, base_y), (x + ww // 4, base_y - h - pad), (x - ww // 4, base_y - h - pad)], fill=fill)
        d.ellipse([x - ww // 2, base_y - ww // 3, x + ww // 2, base_y + ww // 3], fill=fill)
    body(6, key)
    body(0, rgb(ink_of("cone_" + which)) if lit else white)
    if letter:
        fp = next((f for f in ("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",) if os.path.exists(f)), None)
        f = ImageFont.truetype(fp, int(w * 0.5)) if fp else ImageFont.load_default()
        tw = d.textlength(which, font=f)
        # the letter on a small paper disc inside the body, so it reads on dark L and S
        r = int(w * 0.36); cy = base_y - h // 2
        d.ellipse([x - r, cy - r, x + r, cy + r], fill=white)
        d.text((x - tw / 2, cy - w * 0.3), which, font=f, fill=key)
    return (x - w // 2, base_y - h, x + w // 2, base_y + w // 3)


FONT_HEADLINE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "library", "public", "fonts", "fraunces-latin-600-normal.woff2")


def carved_frame(d, box, width=16, fill=None):
    """a hand-cut border around printed words (Pinterest study, 7 Dec 2026: carved poster lettering sits in a rough cut
    frame): four slightly uneven bars, so the press chips their edges like a cut border"""
    import random
    fill = fill or tuple(int(INKS["ink"][i:i + 2], 16) for i in (1, 3, 5))
    x0, y0, x1, y1 = box; r = random.Random(int(x0 + y0 + x1))
    j = lambda: r.uniform(-4, 4)
    d.polygon([(x0 + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y0 + width + j()), (x0 + j(), y0 + width + j())], fill=fill)
    d.polygon([(x0 + j(), y1 - width + j()), (x1 + j(), y1 - width + j()), (x1 + j(), y1 + j()), (x0 + j(), y1 + j())], fill=fill)
    d.polygon([(x0 + j(), y0 + j()), (x0 + width + j(), y0 + j()), (x0 + width + j(), y1 + j()), (x0 + j(), y1 + j())], fill=fill)
    d.polygon([(x1 - width + j(), y0 + j()), (x1 + j(), y0 + j()), (x1 + j(), y1 + j()), (x1 - width + j(), y1 + j())], fill=fill)


def print_words(d, text, xy, size=96, fill=None, frame=False):
    """a title, turn card or big number drawn INTO a plate (PIL ImageDraw on white) in the headline serif, so it is
    printed with the picture (Sam, 7 Dec 2026, recommendation 4). Key ink by default; saffron only for the one number
    that matters. Captions and exhibit labels stay clean text (LinoAct.say / exhibit). Returns the text's bbox."""
    from PIL import ImageFont
    f = ImageFont.truetype(FONT_HEADLINE, size)
    fill = fill or tuple(int(INKS["ink"][i:i + 2], 16) for i in (1, 3, 5))
    d.text(xy, text, font=f, fill=fill)
    bb = d.textbbox(xy, text, font=f)
    if frame:
        pad = int(size * 0.35)
        carved_frame(d, (bb[0] - pad, bb[1] - pad, bb[2] + pad, bb[3] + pad), width=max(10, size // 7), fill=fill)
    return bb


def ink_of(name):
    """the one ink a named thing is printed in; unknown names fail, so a colour is decided once and kept"""
    assert name != "olo", ("olo is never an ink (Sam, 7 Dec 2026): show the empty carved block labelled OLO, the paper's own "
                           "figure as the nearest guess (its own colours), and the cone trio with only cone_M printed")
    assert name in INKS, f"'{name}' has no ink yet: add it to linocut_kit.INKS (sampled from its real evidence) or print it in key ink"
    return INKS[name]


# The act file for a linocut act: "themeId": "LOK-039" and no LiftFinish (LOK-038 adds a contrast curve and vignette
# that would grade the paper); preflight switches to lino-check.py on LOK-039.
ACT_HEADER = {"themeId": THEME, "motionBlur": 6}


def clip_guard(path, start, need, sid):
    """a video world must hold the whole shot from where it starts (Sam, 7 Dec 2026: the kit test's lab clip froze
    on its last frame: a 6.3 s print was started at 8.5 s)"""
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", os.path.join(LIB, path)],
                               capture_output=True, text=True, check=True).stdout)
    assert start + need <= dur + 0.05, f"{sid}: clip {path} is {dur:.2f} s; starting at {start} it cannot cover the {need:.2f} s shot"


class LinoAct(Act):
    def __init__(self, *a, **k):
        super().__init__(*a, **k)
        self.reserved = getattr(self, "reserved", {})
        self._sfx_n = {}

    # ---- grounds
    @staticmethod
    def paper_ground():
        return {"kind": "photo", "srcId": PRINTS, "file": PAPER, "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.0}

    def _stage(self, beats, sid, file, src, why, kind="image", push=0.02, shotType="FTM", ground_class="FTG", clip_start=0.0, uses=(), real=None, **kw):
        w = {"atSec": -1, "srcId": PRINTS if file.startswith(OUT) else src, "file": file, "size": [1920, 1080], "kind": kind, "zoom": 1.0, "focus": [0.5, 0.5], "light": "none", "why": why}
        # the ground the checks read: for evidence, the registered REAL file the print was made from (the screen shows
        # its print, the world above); for plates, the plate itself
        g = {"kind": "footage" if (real or file).endswith(".mp4") else "photo", "srcId": src, "file": real or file, "size": [1920, 1080], "push": push, **({"printed": file} if real else {})}
        if kind == "video":
            w["clipStartSec"] = g["clipStartSec"] = clip_start
        return self.shot(beats, sid, "LayerStage", {"startSec": -1, "vignette": False, "camera": {"pan": 0, "push": push}, "worlds": [w]},
                         uses=["VIS-059", "MOT-016", PRESS, PRINTS, src] + list(uses), clean=True, themeId=THEME, groundInTheme=True,
                         shotType=shotType, shotTypeWhy=why, groundClass=ground_class, groundClassWhy=kw.pop("groundClassWhy", why), ground=g, **kw)

    # ---- recipes
    def evidence(self, beats, sid, src, file, why, colour=False, exhibit=None, push=0.03, shotType="FTM", sound="roller", registered=None, **kw):
        """a REAL photo printed in the channel's ink (linocut.py ink; --colour where colour is the point). 16:9 input."""
        printed = press("ink", file, *(["--colour"] if colour else []))
        d = self._stage(beats, sid, printed, src, why, push=push, shotType=shotType, real=registered or file, **kw)
        d["linoColour"] = colour
        if exhibit:
            self.exhibit(d, exhibit)
        if sound:
            self.sound(sound, d["start"] + 0.05)
        return d

    def evidence_clip(self, beats, sid, src, file, why, clip_start=0.0, exhibit=None, shotType="FTM", sound=None, **kw):
        """real footage printed in the ink (linocut.py inkclip): present-day footage on the channel's paper"""
        need = round(self.BEAT[beats[-1]][1] - self.BEAT[beats[0]][0] + 1.0, 1)
        key = hashlib.sha1(f"{file}|{clip_start}|{need}".encode()).hexdigest()[:10]
        out = OUT + f"{os.path.splitext(os.path.basename(file))[0]}_inkclip_{key}.mp4"
        if not os.path.exists(os.path.join(LIB, out)):
            os.makedirs(os.path.join(LIB, OUT), exist_ok=True)
            subprocess.run(["python3", "scripts/assets/linocut.py", "inkclip", file, out, "--ss", str(clip_start), "--t", str(need)], cwd=LIB, check=True)
        clip_guard(out, 0.0, self.BEAT[beats[-1]][1] - self.BEAT[beats[0]][0], sid)
        d = self._stage(beats, sid, out, src, why, kind="video", push=0.0, shotType=shotType, real=file, clip_start=0.0, **kw)   # the print already starts at clip_start (Sam 7 Dec: E2 froze on its last frame when this was clip_start)
        if exhibit:
            self.exhibit(d, exhibit)
        if sound:
            self.sound(sound, d["start"] + 0.05)
        return d

    def motion(self, beats, sid, build, why, shotType="MEC", **kw):
        """a linocut animation cued to the narration (Sam, 7 Dec 2026: "the screen shows what i am saying"):
        build(S, w) gets a lino_motion.Scene for the shot and w(word, after=None) -> seconds from the shot's start
        (the same word lookup as the act), so every land / carve / move sits on the word it shows. Our drawings only:
        real photos enter through S.photo_blocks (their own blocks, never boiled)."""
        import sys
        sys.path.insert(0, os.path.join(LIB, "scripts", "assets"))
        from lino_motion import Scene
        s0, s1 = self.BEAT[beats[0]][0], self.BEAT[beats[-1]][1]
        reverse = kw.pop("reverse", False)
        if reverse:
            self._reverse_ok(sid)
        if not hasattr(self, "colours_shown"):
            self.colours_shown = set()          # subject inks introduced so far in this act (colour as an event)
        S = Scene(round(s1 - s0 + 0.5, 2), os.path.join(LIB, OUT, "blocks"), reverse=reverse, shown=self.colours_shown)
        w = lambda word, after=None: round(self.word(word, None if after is None else after + s0) - s0, 2)
        build(S, w)
        clip, events = S.render(os.path.join(LIB, OUT), sid, os.path.join(LIB, self._reverse_ground() if reverse else PAPER))
        rel = os.path.relpath(clip, LIB)
        clip_guard(rel, 0.0, s1 - s0, sid)
        d = self._stage(beats, sid, rel, PRINTS, why, kind="video", push=0.0, shotType=shotType, ground_class="PAPER",
                        groundClassWhy="the linocut paper: the one ground", uses=["MOT-018"], **kw)
        d["linoMotion"] = True
        if reverse:
            d["linoReverse"] = True
        last = {}
        for t, kind in events:
            if t - last.get("_", -9) >= 0.4:                      # never two kit sounds within 0.4 s
                self.sound(kind, s0 + t); last["_"] = t
        return d

    def sweep(self, beats, sid, src, file, at, why, colour=False, sec=1.4, exhibit=None, registered=None, **kw):
        """registered: the source's registered file when `file` is a 16:9 working crop of it"""
        """the signature move: the real print is carved into its linocut twin along a gouged edge, starting at `at`
        (on the line that explains the photo). At most once an act (style sheet section 4)."""
        assert not any(x.get("linoSweep") for x in self.shots), f"{sid}: the carve sweep is used once an act"
        fl = ["--colour"] if colour else []
        a, b = press("ink", file, *fl), press("carve", file, *fl)
        s, e = self.BEAT[beats[0]][0], self.BEAT[beats[-1]][1]
        lead, hold = round(at - s, 2), round(e - at - sec + 0.5, 2)
        assert lead >= 0.6 and hold >= 0.8, f"{sid}: the sweep needs >= 0.6 s of the print before it and >= 0.8 s of the carving after"
        key = hashlib.sha1(f"{a}|{b}|{sec}|{lead}|{hold}".encode()).hexdigest()[:10]
        clip = OUT + f"{sid}_sweep_{key}.mp4"
        if not os.path.exists(os.path.join(LIB, clip)):
            subprocess.run(["python3", "scripts/assets/linocut.py", "sweep", a, b, clip, "--sec", str(sec), "--lead", str(lead), "--hold", str(hold)], cwd=LIB, check=True)
        d = self._stage(beats, sid, clip, src, why, kind="video", push=0.0, uses=["MOT-017"], real=registered or file, **kw)
        d["linoColour"] = colour
        d["linoSweep"] = {"atSec": round(lead, 2), "sec": sec}
        if exhibit:
            self.exhibit(d, exhibit, until=at - 0.1)
        self.sound("gouge", at + 0.1, db=-14, dur=sec)
        self.sound("thump", at + sec - 0.05)
        return d

    REVERSE_MAX = 3   # white-line shots an act: turns and big moments only (Sam, 7 Dec 2026, recommendation 1)

    def _reverse_ok(self, sid):
        n = sum(1 for x in self.shots if x.get("linoReverse"))
        assert n < self.REVERSE_MAX, f"{sid}: at most {self.REVERSE_MAX} reverse (white-line) shots an act; keep them for turns and big moments"

    def _reverse_ground(self, quiet="0:0:1920:200,0:840:1920:1080"):
        """the solid-ink ground of a white-line motion shot: a blank block through the press (long clearing cuts only)"""
        from PIL import Image
        src = os.path.join(LIB, OUT, "reverse_blank_src.png")
        if not os.path.exists(src):
            os.makedirs(os.path.dirname(src), exist_ok=True)
            Image.new("RGB", (1920, 1080), (255, 255, 255)).save(src)
        return press("reverse", os.path.relpath(src, LIB), *(["--quiet", quiet] if quiet else []))

    def plate(self, beats, sid, drawn, why, shotType="MEC", mode="flat", colour=False, cuts=1.0, src=PRINTS, push=0.02, sound="set", flags=(), **kw):
        """our own drawing (ink / saffron / white shapes, 1920x1080 png) printed as a linocut plate; or mode='carve' on a
        public-domain engraving / Firefly still (src = its own ID). Never presented as evidence."""
        if mode == "reverse":
            self._reverse_ok(sid)
        out = press(mode, drawn, *(["--colour"] if colour else []), *(["--cuts", str(cuts)] if cuts != 1.0 else []), *flags)
        # a plate is a full-frame picture with words over it: one of the kit's empty carriers (rotated, never twice in a
        # row, max 3 an act: repeat-check) over the plate as the ground, as photo_full does
        comp, props, ids = self._carrier()
        g = {"kind": "photo", "srcId": src, "file": out, "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": push}
        d = self.shot(beats, sid, comp, props, uses=ids + [PRESS, PRINTS] + ([src] if src != PRINTS else []), clean=True, themeId=THEME, groundInTheme=True, shotType=shotType, shotTypeWhy=why,
                      groundClass="PAPER", groundClassWhy="the linocut paper: the one ground", ground=g, **kw)
        if colour:
            d["linoColour"] = True   # lino-check: its second block carries the subject's own colours
        if mode == "reverse":
            d["linoReverse"] = True  # lino-check: a white-line print, solid ink to the edge
        if sound:
            self.sound(sound, d["start"] + 0.05)
        return d

    def know(self, beats, sid, title, lines, newPerReturn=1, start=-0.6, **kw):
        """'What we know' set on the paper (WhatWeKnow board style, the paper colour as its field)"""
        return self.shot(beats, sid, "WhatWeKnow", {"title": title, "style": "board", "field": "paper", "newPerReturn": newPerReturn, "numSize": 32, "startSec": start, "lines": lines},
                         uses=["VIS-054", THEME], themeId=THEME, shotType="TXT", shotTypeWhy="the case list on the paper",
                         groundClass="PAPER", groundClassWhy="the linocut paper: the one ground", ground=self.paper_ground(), groundInTheme=True, clean=True, **kw)

    # ---- what sits on top
    def say(self, d, text, at, x, y, size=64, ink=INKD, halo=False, **o):
        o.setdefault("calm", True)
        return super().say(d, text, at, x, y, size=size, ink=ink, halo=halo, **o)

    def exhibit(self, d, text, at=None, until=None):
        """mono caps exhibit label, lower left: what a real picture is (and its date). Not a credit."""
        import re
        assert not any(w in text.upper() for w in ("PEXELS", "UNSPLASH", "COMMONS", "CDC", "LICENCE", "LICENSE", "©", "PHOTO BY")), f"{d['id']}: exhibit names what it is, credits go in the description"
        # yardstick-check's honesty-tag words (Sam, 6 Dec 2026: "Drop most honesty tags"; honesty goes in the narration)
        assert not re.search(r"\bTODAY\b|\bNOT (THE|DALTON|HIS|HER|A|AN)\b|SIMULAT|ILLUSTRATION", text, re.I), f"{d['id']}: '{text}' is an honesty tag, not an exhibit label"
        self.credit(d, text.upper(), at=at, until=until, x=120, y=990, align="left", ink=INKD)

    def mark(self, sh, kind, at, at_sec, sound=True, **kw):
        """a saffron mark, carved (rough edge, no glow), drawn on with the gouge sound"""
        Act.mark(self, sh, kind, at, at_sec, pen=True, carved=True, **kw)
        if sound:
            self.sound("gouge", at_sec)

    def sound(self, kind, at, db=None, **extra):
        """the press's own sounds (SFX-030), variants rotated so no two in a row are the same file"""
        stem, nv, d0 = SFX[kind]
        i = self._sfx_n.get(kind, 0); self._sfx_n[kind] = i + 1
        self.cue(SOUND, at, d0 if db is None else db, file=f"public/sfx/kit/linocut/{stem}_v{i % nv + 1}.wav", **extra)
