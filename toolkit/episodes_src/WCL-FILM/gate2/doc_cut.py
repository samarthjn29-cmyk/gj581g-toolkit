"""WCL-FILM documentary cut 0:00-2:21 (8 Dec 2026; Sam: "Let's go with working on points 1 to 8").
Picture: the 26 shots of doc_test.SEQ (map, archive grade, templates, sequence rules), each with ONE camera move timed to
its stressed word, a match cut eye -> window, candle flicker, a two-layer parallax on the Kendal engraving; text laid on
with fades. Sound: Sam's narration (NAR-014 at 0, NAR-015 after the chapter card), period room tone, sparse paper/glass/
candle foley in pauses, MUS-020 Quiet Wonder in the pocket with one drop at the turn and music alone at the end.
Run: python3 doc_cut.py OUTDIR VOICE_DIR MUSIC_FILE SFX_DIR"""
import os, sys, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import doc_test as T

FPS, W, H = 30, 1920, 1080
OUT, VDIR, MUSIC, SFX = sys.argv[1:5]; os.makedirs(OUT + "/f", exist_ok=True)
CH1 = 74.40                                                     # chapter 1's narration starts here (card 69.60-74.40: read in full)
SHIFT = CH1 - 71.94
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gate1", "film_timed_ch0-1.json")))
WORDS = [(re.sub(r"[^a-z0-9]", "", w.lower()), a + (SHIFT if a >= 71.0 else 0), b + (SHIFT if a >= 71.0 else 0)) for w, a, b, c in D["words"]]


def wt(word, after=0.0, end=False):
    word = re.sub(r"[^a-z0-9]", "", word.lower())
    for w, a, b in WORDS:
        if a >= after - 1e-6 and w.startswith(word): return b if end else a
    raise KeyError(word)


ease = lambda u: 0.5 - 0.5 * np.cos(np.pi * min(1.0, max(0.0, u)))
FD = 8 / FPS
fade = lambda t, a, b: min(1, max(0, (t - a) / FD)) * min(1, max(0, (b - t) / FD))
RNG = np.random.default_rng(1)
GRAIN = [gaussian_filter(RNG.normal(0, 1, (H, W)), 0.7) for _ in range(12)]
_yy, _xx = np.mgrid[:H, :W]
VIG = (1 - 0.2 * np.clip(np.hypot((_xx - W / 2) / (W / 2), (_yy - H / 2) / (H / 2)) - 0.6, 0, 1) ** 1.5)[..., None]
NF = [0]; META = {"fps": FPS, "shots": []}; FOLEY = []


def emit(fr):
    k = NF[0]; a = np.asarray(fr, float) * VIG + GRAIN[k % 12][..., None] * 5.5
    Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(f"{OUT}/f/{k:05d}.jpg", quality=90); NF[0] += 1


def layer(fn):
    L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); fn(L); return L


def over(im, L, a):
    if a <= 0: return im
    l = L.copy(); l.putalpha(L.split()[-1].point(lambda v: int(v * a))); im = im.copy(); im.paste(l, (0, 0), l); return im


def src_label(text):
    def f(L):
        T.BAKE = True; T.kind_label(L, text); T.BAKE = False
    return layer(f)


def lower3(title, sub):
    def f(L):
        d = ImageDraw.Draw(L); x, y = 110, 912; c = T.CREAM + (255,)
        d.line((x, y - 80, x + 64, y - 80), fill=c, width=4); d.text((x, y - 64), title, font=T.F("serif", 60), fill=c)
        d.text((x, y + 12), sub, font=T.F("mono", 29), fill=c)
    return layer(f)


def name_side(title, sub, tx):
    def f(L):
        d = ImageDraw.Draw(L); c = T.CREAM + (255,)
        d.line((tx, 450, tx + 64, 450), fill=c, width=4); d.text((tx, 468), title, font=T.F("serif", 74), fill=c); d.text((tx, 566), sub, font=T.F("mono", 31), fill=c)
    return layer(f)


def darken_bottom(im):
    a = np.asarray(im, float); yy = np.arange(H)[:, None]; a *= (1 - 0.45 * np.clip((yy - 700) / 380, 0, 1))[..., None]
    return Image.fromarray(a.clip(0, 255).astype(np.uint8))


def cam(plate, sc, cx, cy):
    vw, vh = W / sc, H / sc
    return plate.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.LANCZOS)


def push(plate, t, dur, s1=1.05, focus=(960, 540), land=None):
    """one push, eased so it settles on the stressed word (land, seconds into the shot) and holds there"""
    u = ease(t / (land if land else dur)); sc = 1 + (s1 - 1) * u
    return cam(plate, sc, W / 2 + (focus[0] - W / 2) * (1 - 1 / sc), H / 2 + (focus[1] - H / 2) * (1 - 1 / sc))


def blend(a, b, u):
    return Image.fromarray((a + (b - a) * u).clip(0, 255).astype(np.uint8))


A = lambda im: np.asarray(im, float)
T.BAKE = False
SEQ = T.SEQ
CUT = [s[0] + (SHIFT if s[0] >= 71.0 else 0) for s in SEQ]
CUT[2] = 9.6; CUT[4] = 18.9; CUT[5] = 22.35; CUT[9] = 48.9        # cuts moved to phrase breaks so every shot and its text can be read
CUT[11] = 66.85; CUT[12] = 69.30                                # the flower plate from 'Then...'; the card read in full
END = wt("myself", 133.0 + SHIFT, end=True) + 3.0               # music alone after the last word
CUT.append(END)


def run(i, kind, render, texts=(), move=None, src=None, scale="medium", foley=None):
    t0, t1 = CUT[i], CUT[i + 1]; dur = t1 - t0
    sl = src_label(src) if src else None
    meta_t = [{"kind": "source_label", "text": src, "t_in": 0, "t_out": dur, "box": [1100, 58, 1824, 110], "anim": "none"}] if src else []
    for (L, a, b, kk, txt, box) in texts: meta_t.append({"kind": kk, "text": txt, "t_in": a, "t_out": b, "box": box, "anim": "fade"})
    for k in range(int(round(dur * FPS))):
        t = k / FPS; fr = render(t, dur)
        if sl: fr = over(fr, sl, 1.0)
        for (L, a, b, kk, txt, box) in texts: fr = over(fr, L, fade(t, a, b))
        emit(fr)
    META["shots"].append({"id": f"D{i:02d}", "type": kind, "scale": scale, "dur": round(dur, 3), "t0": round(t0, 3),
                          "move": move or {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, "text": meta_t})
    if foley: FOLEY.append((t0, foley))
    print(f"D{i:02d} {kind:15s} {t0:7.2f}-{t1:7.2f}", flush=True)


PUSH = lambda s1: {"kind": "push", "scale": [1, s1], "shift_px": [0, 0], "rot": 0}
LOCK = None


def doc_shot(i, path, phrase, label, line_w, tilt, hl_word, s1=1.05, scale="medium", crop=None):
    """DOCUMENT: push to the line; the highlighter wipes on as the narrator reaches the quoted words"""
    mk = T.MARK; T.MARK = (255, 255, 255); a0 = A(T.DOCUMENT(path, phrase, "", line_w, crop=crop, tilt=tilt)); T.MARK = mk
    a1 = A(T.DOCUMENT(path, phrase, "", line_w, crop=crop, tilt=tilt))
    diff = np.abs(a1 - a0).sum(-1) > 12; ys, xs = np.nonzero(diff); x0, x1 = xs.min(), xs.max(); yc = ys.mean()
    tw = hl_word - CUT[i]
    def f(t, d):
        p = ease((t - tw) / 1.3); m = (diff & (_xx <= x0 + (x1 - x0) * p))[..., None]
        return push(Image.fromarray(np.where(m, a1, a0).clip(0, 255).astype(np.uint8)), t, d, s1, ((x0 + x1) / 2, yc))
    run(i, "document", f, move=PUSH(s1), src=label, scale=scale, foley="page"); META["shots"][-1]["page"] = os.path.basename(path)


def build():
    S = T.SRC; E = S + "engr/"; P = S + "paint/"
    # 0 ARCHIVE: the 1803 eye; push ends on the pupil, where the next shot's window opens (match cut)
    eye = darken_bottom(T.PLACE(S + "eye_section_kirtland_hooper1803_wellcome.jpg", (150, 250, 2250, 1500), "", "", "", (0.5, 0.4)))
    PUP = (960, 380)
    run(0, "place", lambda t, d: push(eye, t, d, 1.08, PUP), [(lower3("Manchester, July 1844", "THE EYES OF THE DEAD MAN"), 0.4, 3.0, "lower_third", "Manchester, July 1844", [110, 832, 900, 960])],
        PUSH(1.08), "ENGRAVING · KIRTLAND, 1803", "wide")
    # 1 RECONSTRUCTION: the window, entering where the pupil was, settling to centre; scarlet prints on 'scarlet'
    w0, w1 = A(T.R_window2(False)), A(T.R_window2(True)); pad = np.pad(w0, ((200, 200), (0, 0), (0, 0)), mode="reflect"); pad1 = np.pad(w1, ((200, 200), (0, 0), (0, 0)), mode="reflect")   # reflect, never edge (edge smears into stripes)
    ts = wt("scarlet", 7.0) - CUT[1]
    def win(t, d):
        dy = (540 - PUP[1]) * (1 - ease(t / 1.4)); a = pad + (pad1 - pad) * ease((t - ts) / 0.5)
        y0 = int(200 + dy); return Image.fromarray(a[y0:y0 + H].clip(0, 255).astype(np.uint8))
    run(1, "reconstruction", win, move={"kind": "drift", "scale": [1, 1], "shift_px": [0, 160], "rot": 0}, src="RECONSTRUCTION", scale="close")
    doc_shot(2, S + "henry1854_p25.jpg", "in conformity with his strongly expressed wish", "HENRY, MEMOIRS OF DALTON · 1854", 1100, -1.2, wt("asked", 10.0))
    # 3 QUOTE
    T.BAKE = True; card = A(T.QUOTE(["Does the scarlet", "still look scarlet to him?"], kicker="MAKE YOUR GUESS")); blank = A(T.QUOTE([" "])); T.BAKE = False
    run(3, "quote_card", lambda t, d: blend(blank, card, fade(t, 0.15, d - 0.2)))
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "Does the scarlet still look scarlet to him?", "t_in": 0.15, "t_out": CUT[4] - CUT[3] - 0.2, "box": [560, 380, 1360, 700], "anim": "fade", "spoken": True})
    por = T.PORTRAIT(S + "dalton_turner1834.jpg", None, "", "", "")
    run(4, "portrait", lambda t, d: push(por, t, d, 1.07, (680, 330), land=wt("dalton", 19.5) - CUT[4] + 0.6),
        [(name_side("John Dalton", "1766 – 1844", 1185), 0.42, CUT[5] - CUT[4] - 0.3, "lower_third", "John Dalton 1766 – 1844", [1185, 440, 1640, 610])], PUSH(1.07), "MEZZOTINT · C. TURNER, 1834", "medium")
    st = [A(T.R_split3(k)) for k in range(4)]
    sched = [wt("pink", 21.6), wt("sky", 22.0), wt("day", 24.0)]
    def flw(t, d):
        a = st[0]
        for k, ts_ in enumerate(sched):
            u = ease((t - (ts_ - CUT[5])) / 0.5)
            if u > 0: a = st[k] + (st[k + 1] - st[k]) * u
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    run(5, "reconstruction", flw, src="RECONSTRUCTION", scale="close")
    META["shots"][-1]["text"].append({"kind": "print_label", "text": "to you / to him", "t_in": sched[2] - CUT[5], "t_out": CUT[6] - CUT[5], "box": [500, 910, 1420, 990], "anim": "print"})
    em = T.OBJECT(Image.open(T.EYE_MODEL).convert("RGBA").crop((206, 81, 1920, 1278)).resize((1371, 958)), "")
    run(6, "object", lambda t, d: push(em, t, d, 1.07, (980, 300), land=wt("eyes", 28.0) - CUT[6] + 0.8), move=PUSH(1.07), src="A MODEL OF AN EYE · WELLCOME COLLECTION", scale="medium", foley="glass")
    jar = T.R_jar3()
    run(7, "reconstruction", lambda t, d: push(jar, d - t, d, 1.06, (960, 560)), move={"kind": "pull", "scale": [1.06, 1], "shift_px": [0, 0], "rot": 0}, src="RECONSTRUCTION", scale="medium")
    o0, o1 = A(T.R_olo(False)), A(T.R_olo(True)); tb = wt("blue", 43.0) - CUT[8]
    run(8, "reconstruction", lambda t, d: blend(o0, o1, ease((t - tb) / 0.6)), src="RECONSTRUCTION · AN APPROXIMATION", scale="close")
    T.BAKE = True; q = A(T.QUOTE(["Where is the colour you see", "actually made?"], kicker="THE QUESTION")); T.BAKE = False
    run(9, "quote_card", lambda t, d: blend(blank, q, fade(t, 0.15, d - 0.2)))
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "Where is the colour you see actually made?", "t_in": 0.15, "t_out": CUT[10] - CUT[9] - 0.2, "box": [500, 380, 1420, 700], "anim": "fade", "spoken": True})
    sus = [A(T.R_suspects3(k)) for k in range(6)]
    th = [wt("flower", 60.0), wt("light", 61.0), wt("fluid", 61.5), wt("two", 63.0), wt("more", 63.5)]   # one card per spoken suspect
    def susf(t, d):
        tt = CUT[10] + t; n = sum(1 for x in th if tt >= x)
        return blend(sus[n - 1], sus[n], ease((tt - th[n - 1]) / 0.4)) if n else Image.fromarray(sus[0].astype(np.uint8))
    run(10, "diagram", susf, src="RECONSTRUCTION · THE SUSPECTS", scale="wide")
    pl = T.PAINTING(E + "wellcome_V0044440_pelargonium_three.jpg", (100, 150, 2025, 2500), "", (0.5, 0.25))
    run(11, "painting", lambda t, d: push(pl, t, d, 1.06, (700, 260)), move=PUSH(1.06), src="PELARGONIUMS · COLOURED ENGRAVING, 1830s", scale="close")
    T.BAKE = True; chap = A(T.CHAPTER("CHAPTER 1", "The flower that changed colour", "KENDAL · 1792")); T.BAKE = False
    run(12, "chapter_card", lambda t, d: blend(blank, chap, fade(t, 0.2, d - 0.3)))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter 1 The flower that changed colour Kendal 1792", "t_in": 0.2, "t_out": CUT[13] - CUT[12] - 0.3, "box": [380, 380, 1540, 720], "anim": "fade"})
    # 13 MAP: push in to Kendal; the ring draws as he says 'Kendal'
    tk = wt("kendall", 73.0) - CUT[13]
    def mapf(t, d):
        z = 0.62 + 0.38 * ease(t / (tk + 0.6)); r = ease((t - tk) / 0.9)
        x = 1990 + (2000 - 1990); y = 3700 - 260 * (1 - ease(t / (tk + 0.6)))
        return T.MAPSHOT((x, y), r, z)
    run(13, "map", mapf, move={"kind": "push", "scale": [1.0, 1.61], "shift_px": [0, 0], "rot": 0}, src="BOWEN, MAP OF CUMBERLAND & WESTMORLAND · 1760", scale="wide", foley="paper")
    # 14 PLACE: Kendal from the castle, two-layer parallax (foreground ruins drift past the valley)
    kda = A(T.cover(E + "allom1833_kendal_from_the_castle_rose_ia.jpg", None, (0.5, 0.55), 1.12, size=(W + 60, H)))
    fg = np.zeros((H, W + 60)); fg[:, :330] = 1; fg[:, 1420:] = 1; fg[760:, :] = 1; fg = gaussian_filter(fg, 25)[..., None]
    def kendf(t, d):
        u = ease(t / d); b0, f0 = int(14 * u), int(48 * u)                            # the valley drifts 14 px, the ruins 48 px
        a = A(T.grade(Image.fromarray(np.zeros((2, 2, 3), np.uint8)))) if False else None
        fr = kda[:, b0:b0 + W] * (1 - fg[:, b0:b0 + W]) + kda[:, f0:f0 + W] * fg[:, f0:f0 + W]
        return darken_bottom(Image.fromarray(fr.clip(0, 255).astype(np.uint8)))
    run(14, "place", kendf, [(lower3("Kendal, Westmorland", "AUTUMN 1792"), 0.5, CUT[15] - CUT[14] - 0.35, "lower_third", "Kendal, Westmorland autumn 1792", [110, 832, 900, 960])],
        {"kind": "drift", "scale": [1, 1], "shift_px": [48, 0], "rot": 0}, "ENGRAVING · KENDAL FROM THE CASTLE, 1833", "wide")
    yd = T.PORTRAIT(E + "wellcome_V0006489_dalton_worthington_after_allen_1814.jpg", (250, 200, 1550, 1700), "", "", "", x=960)
    run(15, "portrait", lambda t, d: push(yd, t, d, 1.06, (960, 360), land=wt("dalton", 79.0 + SHIFT) - CUT[15] + 0.5), move=PUSH(1.06), src="ENGRAVING · AFTER J. ALLEN, 1814", scale="medium")
    cands = [A(T.R_candle3(f)) for f in (0.96, 1.0, 1.04)]
    def candf(t, d):
        v = 0.5 + 0.35 * np.sin(t * 7.1) + 0.15 * np.sin(t * 13.7 + 1)               # a slow, uneven flicker
        k = min(2, max(0, v * 2)); i0 = int(k); u = k - i0
        return blend(cands[i0], cands[min(2, i0 + 1)], u)
    run(16, "reconstruction", candf, src="RECONSTRUCTION", scale="medium", foley="candle")
    qmp = A(T.cover(E + "met744469_quakers_meeting_1809.jpg", (60, 60, 2340, 1720), size=(W + 160, H)))
    run(17, "painting", lambda t, d: Image.fromarray(qmp[:, int(140 * ease(t / d)):int(140 * ease(t / d)) + W].clip(0, 255).astype(np.uint8)),
        move={"kind": "drift", "scale": [1, 1], "shift_px": [140, 0], "rot": 0}, src="QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809", scale="wide")
    doc_shot(18, S + "quaker_advices1802_p130_plainness_ia.jpg", "all extravagancy in colour and fashion", "QUAKER ADVICES · 1802", 1300, -1.2, wt("plain", 92.0 + SHIFT), 1.05, "medium")
    doc_shot(19, S + "henry1854_p199.jpg", "added the word day, which was the last word that was traced by his tremulous pen", "HENRY, MEMOIRS OF DALTON · 1854 · HIS LAST ENTRY", 1150, 0.6, wt("every", 100.0 + SHIFT), 1.05, "close")
    d0, d1 = A(T.R_day3(False)), A(T.R_day3(True)); tsky = wt("sky", 105.0 + SHIFT) - CUT[20]
    run(20, "reconstruction", lambda t, d: blend(d0, d1, ease((t - tsky) / 0.6)), src="RECONSTRUCTION", scale="close")
    doc_shot(21, S + "dalton1798_p30.jpg", "it was astonishingly changed", "DALTON, MEMOIRS OF THE LIT. & PHIL. · 1798", 1250, -1.2, wt("astonishingly", 111.0 + SHIFT), 1.05, "medium")
    r0, r1 = A(T.R_red(False)), A(T.R_red(True)); trd = wt("red", 115.0 + SHIFT) - CUT[22]
    run(22, "reconstruction", lambda t, d: blend(r0, r1, ease((t - trd) / 0.5)), src="RECONSTRUCTION", scale="close")
    zf = T.PAINTING(P + "cma543981_zoffany_dutton_family_1772.jpg", (1300, 900, 3100, 2000), "", (0.5, 0.4))
    run(23, "painting", lambda t, d: push(zf, t, d, 1.06, (900, 420)), move=PUSH(1.06), src="PERIOD SCENE · ZOFFANY, 1772", scale="close")
    T.BAKE = True; q2 = A(T.QUOTE(["So who's right", "about this flower?"])); T.BAKE = False
    run(24, "quote_card", lambda t, d: blend(blank, q2, fade(t, 0.12, d - 0.2)))
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "So who's right about this flower?", "t_in": 0.12, "t_out": CUT[25] - CUT[24] - 0.2, "box": [600, 400, 1320, 680], "anim": "fade", "spoken": True})
    cp = T.R_compare()
    run(25, "reconstruction", lambda t, d: push(cp, t, d, 1.04, (960, 480)), move=PUSH(1.04), src="RECONSTRUCTION", scale="wide")
    T.BAKE = True; q3 = A(T.QUOTE(["\u201c\u2026 except my brother who saw it", "in the same light as myself.\u201d"], "JOHN DALTON \u00b7 1798", size=76, italic=True)); T.BAKE = False
    tq = wt("jonathan", 131.0 + SHIFT) - CUT[26]
    run(26, "quote_card", lambda t, d: blend(blank, q3, fade(t, tq, d - 0.2)))
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "except my brother who saw it in the same light as myself John Dalton 1798", "t_in": tq, "t_out": CUT[27] - CUT[26] - 0.2, "box": [420, 380, 1500, 700], "anim": "fade"})


build()
json.dump(META, open(f"{OUT}/doc_cut_meta.json", "w"), indent=1)

# ---------------------------------------------------------------- sound
SR = 48000; N = int(END * SR) + SR


def load(p, start=0.0, dur=None):
    args = ["ffmpeg", "-loglevel", "error", "-y", "-ss", str(start)] + (["-t", str(dur)] if dur else []) + ["-i", p, "-ac", "2", "-ar", str(SR), "-f", "f32le", "-"]
    return np.frombuffer(subprocess.run(args, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()


def put(dst, a, t, gain_db=0.0):
    i = int(t * SR); m = min(len(a), len(dst) - i)
    if m > 0: dst[i:i + m] += a[:m] * 10 ** (gain_db / 20)


voice = np.zeros((N, 2), np.float32)
put(voice, load(os.path.join(VDIR, "00_eyes_paced_160wpm.mp3")), 0.0)
put(voice, load(os.path.join(VDIR, "01_flower_paced_160wpm.mp3"), 0, wt("theres", 136.5 + SHIFT) - CH1 - 0.15), CH1)
fx = np.zeros((N, 2), np.float32)
room = load(os.path.join(SFX, "SFX-014_room_tone_mk3080.wav"))
reps = int(np.ceil(N / len(room))) + 1; room = np.tile(room, (reps, 1))[:N]
fx += room * 10 ** (-24 / 20)                                       # room tone, far under everything (kit files ~ -20 LUFS)
KIT = os.path.join(SFX, "SFX-028_PixabayFoleyKit/pixabay/")
FILE = {"page": ["page_flip_v1", "paper_sheet_v1", "page_flip_v2", "paper_handle_v1", "page_flip_v3", "paper_sheet_v2", "page_turn_single"],
        "glass": ["glass_clink"], "paper": ["paper_rustle_v1"], "candle": None}
pauses = []
ws = sorted((a, b) for _, a, b in WORDS)
for (a1, b1), (a2, b2) in zip(ws, ws[1:]):
    if a2 - b1 >= 0.35: pauses.append((b1 + 0.05, a2 - 0.05))
used = 0; placed = []
for t0, kind in FOLEY:
    pz = [p for p in pauses if p[0] >= t0 - 0.05 and p[0] < t0 + 2.5]
    if not pz: continue
    t = pz[0][0]
    if kind == "candle": a = load(os.path.join(SFX, "SFX-013_candle_strike_mk2590.wav")); g = -16
    else:
        fl = FILE[kind]; a = load(KIT + fl[used % len(fl)] + ".wav"); used += 1; g = -12 if kind != "glass" else -16
    room_ = pz[0][1] - t; a = a[:int(max(0.3, room_ + 0.6) * SR)]
    a[-int(0.1 * SR):] *= np.linspace(1, 0, int(0.1 * SR))[:, None]
    put(fx, a, t, g); placed.append((round(t, 2), kind))
print("foley", placed)
act = voice + fx
from scipy.io import wavfile
wavfile.write(f"{OUT}/act_audio.wav", SR, act.astype(np.float32)); wavfile.write(f"{OUT}/voice.wav", SR, voice.astype(np.float32))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", f"{OUT}/act_audio.wav", "-t", f"{NF[0] / FPS:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/act.mp4"], check=True)
brk_a = wt("blue", 106.5 + SHIFT, end=True) + 0.1; brk_b = wt("tonight", 107.0 + SHIFT) - 0.05
last = wt("myself", 133.0 + SHIFT, end=True)
json.dump({"break": [brk_a, brk_b], "lift": last, "end": END, "frames": NF[0]}, open(f"{OUT}/mixplan.json", "w"))
print("BREAK", brk_a, brk_b, "LIFT", last, "END", END)
