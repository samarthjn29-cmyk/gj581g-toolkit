"""WCL-FILM documentary cut v3 (8 Dec 2026, Sam: "go ahead with all these": real footage, depth parallax, labelled AI reconstructions). Based on the v2 cut 0:00-2:21 (8 Dec 2026; Sam: "Let's go with working on points 1 to 8").
Picture: the 26 shots of doc_test.SEQ (map, archive grade, templates, sequence rules), each with ONE camera move timed to
its stressed word, a match cut eye -> window, candle flicker, a two-layer parallax on the Kendal engraving; text laid on
with fades. Sound: Sam's narration (NAR-014 at 0, NAR-015 after the chapter card), period room tone, sparse paper/glass/
candle foley in pauses, MUS-020 Quiet Wonder in the pocket with one drop at the turn and music alone at the end.
Run (v5): REUSE_V4=1 python3 doc_cut5.py OUTDIR VOICE_DIR MUSIC_FILE SFX_DIR"""
import os, sys, json, subprocess, re
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import gaussian_filter
import doc_test as T
import doc_life as L_
import doc_style as DS                                          # v8: cyanotype, collage, hand colouring (Sam, 10 Dec 2026)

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


_SCRIM = None


def _scrim():
    global _SCRIM
    if _SCRIM is None:                                                          # v6 review: a soft dark scrim under every lower third
        a = np.zeros((H, W)); a[790:1010, 40:1040] = 1; a = gaussian_filter(a, 45) * 0.62
        _SCRIM = Image.fromarray(np.dstack([np.zeros((H, W, 3)), a * 255]).astype(np.uint8), "RGBA")
    return _SCRIM


def lower3(title, sub):
    def f(L):
        L.alpha_composite(_scrim()); d = ImageDraw.Draw(L); x, y = 110, 912; c = T.CREAM + (255,)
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
    cx = min(max(cx, vw / 2), plate.width - vw / 2); cy = min(max(cy, vh / 2), plate.height - vh / 2)   # v7: never past the picture's edge (black bars)
    return plate.crop((int(cx - vw / 2), int(cy - vh / 2), int(cx + vw / 2), int(cy + vh / 2))).resize((W, H), Image.LANCZOS)


# v8 motion pass (Sam, 10 Dec 2026: "objects ... just sit idle"; "showing something on screen and then zooming in more on that ...
# reduce that"): the opening was built before D22/D23. Shots listed here keep their picture but change the move; every
# move runs the whole shot (a push that lands and holds is idle after it lands). Checked by doc-gate.sh.
VARY = {"D01": "pan", "D02": "pull", "D07": "tilt", "D09": "pan", "D16": "pan", "D18": "pull", "D21b": "pan", "D22": "tilt",
        "D26": "pan", "D30": "pull", "D32": "pan", "D42": "tilt", "D43": "pan", "D45": "pan", "D46": "pull",
        "D48": "tilt", "D34": "drift", "D50": "pan", "D51": "drift", "D53": "pull", "D59": "pull", "D03": "pan"}
FDRIFT = {"D22", "D34", "D43"}
GLINT = set()                                                                     # light sweeps retired (Sam, 10 Dec 2026)                                                    # v8 gate: light crosses the paper (they read still)
DRIFTL = {"D06", "D10", "D13", "D24", "D38", "D47", "D49", "D54", "D55", "D57", "D58", "D62"}   # held prints drift slowly
CUR = [None]
AMP = {"D22": 2.4, "D43": 2.0, "D45": 2.2}                           # v8 gate: these read still at the standard size
MOVE_V = {"pan": {"kind": "pan", "scale": [1.14, 1.14], "shift_px": [200, 0], "rot": 0}, "tilt": {"kind": "tilt", "scale": [1.14, 1.14], "shift_px": [0, 130], "rot": 0},
          "pull": {"kind": "pull", "scale": [1.16, 1.0], "shift_px": [0, 0], "rot": 0}, "drift": {"kind": "drift", "scale": [1.06, 1.1], "shift_px": [70, 30], "rot": 0}}


def warmpool(im, cx=960, cy=560, r=430, k=0.78):
    """v8 (D20): the jar sits in a pool of warm museum light (the yellow drum), so the print is never one-tone"""
    a = A(im); yy, xx = np.mgrid[:H, :W]; g = np.exp(-((xx - cx) ** 2 + ((yy - cy) * 1.3) ** 2) / (2 * r ** 2))[..., None] * k
    y_ = np.array((236, 196, 52), float); return Image.fromarray((255 - (255 - a) * (1 - g * y_ / 255)).clip(0, 255).astype(np.uint8))


def capt(im, txt, y=1000):
    """v8: a printed mono caption under a words-on-picture shot (D13)"""
    im = im.copy(); ImageDraw.Draw(im).text((960, y), txt, font=T.F("mono", 28), fill=T.CREAM, anchor="mm"); return im


def push(plate, t, dur, s1=1.05, focus=(960, 540), land=None):
    """one push, eased so it settles on the stressed word (land, seconds into the shot) and holds there.
    v8: a shot in VARY takes its listed move instead, across the whole shot"""
    mv = VARY.get(CUR[0]); e = ease(t / dur); k_ = AMP.get(CUR[0], 1.0)
    if mv:
        def at(sc, fx, fy): return cam(plate, sc, W / 2 + (fx - W / 2) * (1 - 1 / sc), H / 2 + (fy - H / 2) * (1 - 1 / sc))
        if mv == "pan": return at(1.14 + 0.04 * (k_ > 1), focus[0] - 100 * k_ + 200 * k_ * e, focus[1])
        if mv == "tilt": return at(1.14 + 0.04 * (k_ > 1), focus[0], focus[1] - 65 * k_ + 130 * k_ * e)
        if mv == "pull": return at(1.16 - 0.16 * e, focus[0], focus[1])
        return at(1.06 + 0.04 * e, focus[0] - 35 * k_ + 70 * k_ * e, focus[1] - 15 * k_ + 30 * k_ * e)
    u = ease(t / (land if land else dur)); sc = 1 + (s1 - 1) * u
    return cam(plate, sc, W / 2 + (focus[0] - W / 2) * (1 - 1 / sc), H / 2 + (focus[1] - H / 2) * (1 - 1 / sc))


def blend(a, b, u):
    return Image.fromarray((a + (b - a) * u).clip(0, 255).astype(np.uint8))


A = lambda im: np.asarray(im, float)
T.BAKE = False
OLD_END = wt("myself", 133.0 + SHIFT, end=True) + 3.0           # where the v4 opening ended (its frames are reused)
END = wt("newton", 309.0, end=True) + 3.0                       # v5: to "Isaac Newton", then music alone
ONLY = {int(x) for x in os.environ.get("ONLY", "").split(",") if x}       # patch: re-render only these shots
SKIP_T = float(os.environ.get("SKIP_UNTIL", OLD_END if os.environ.get("REUSE_V4") else -1.0))   # resume: shots ending before this are already rendered
S2 = SHIFT
CUT = [0.0, 3.3, 7.2, 9.6, 12.25, 18.9, 22.35, 27.2, 31.4, 40.1, 44.0, 48.9, 52.6, 57.85, 66.85, 69.3, 74.36, 77.46, 81.5, 86.7, 90.55, 92.95, 96.95, 103.55, 106.0, 111.0, 114.1, 117.55, 120.25, 125.4, 127.8, 136.1, OLD_END,
       147.19, 151.67, 154.21, 158.65, 161.58, 167.28, 176.04, 181.1, 184.0, 187.0, 191.6, 199.36, 205.27, 210.35, 216.41, 223.18,
       225.93, 231.4, 237.33, 243.66, 246.11, 249.92, 255.29, 260.94, 264.6, 272.6, 277.88, 283.64, 287.9, 294.45, 300.08, 304.72, END]



def split(i, s_, a, b):
    """v6: shot i of the plan as two segments cut at s_, frame-exact (the two together keep the plan's frame count),
    a and b: dicts of run_seg arguments (kind, render, ...)"""
    ntot = int(round((CUT[i + 1] - CUT[i]) * FPS)); n1 = int(round((s_ - CUT[i]) * FPS))
    run_seg(i, CUT[i], s_, n=n1, **a); run_seg(i, s_, CUT[i + 1], n=ntot - n1, **b)


TAB_SEEN = set()
DV_AT = []                                                                        # v6: Dalton-vision wipe start times (for their sound)


def dv(render, t_wipe, dur=1.1, keep=False):
    """v6: wrap a shot's render with the Dalton-vision wipe starting t_wipe seconds into the shot (v7: its tab only rides
    the line; the film names the device in full once, on the stockings)"""
    def f(t, d):
        return T.dv_wipe(render(t, d), ease((t - t_wipe) / dur), keep=keep)
    return f


def words_at(text, t_from):
    """v6: the time each word of a card is spoken (matched in order after t_from); unspoken words take the previous time"""
    out, last, j = [], t_from, 0
    seq = [(re.sub(r"[^a-z0-9]", "", w.lower()), a) for w, a, b in WORDS if a >= t_from - 0.05]
    for wd in text.split():
        key = re.sub(r"[^a-z0-9]", "", wd.lower())
        hit = next((k for k in range(j, min(j + 6, len(seq))) if seq[k][0] == key), None) if key else None
        if hit is not None: last, j = seq[hit][1], hit + 1
        out.append(last if hit is not None or j > 0 else None)
    first = next((x for x in out if x is not None), t_from)
    return [first if x is None else x for x in out]                                 # unspoken leading words wait for the first spoken one


PHOTO_KINDS = {"painting", "portrait", "object", "place", "document", "map", "footage"}
_EDGE = None


def edge_soft(im):
    """v7 finish: the frame's far corners go a little soft, as through a lens (never where the tab or captions sit:
    overlays are laid on after this)"""
    global _EDGE
    if _EDGE is None:
        r = np.hypot((_xx - W / 2) / (W / 2), (_yy - H / 2) / (H / 2)); _EDGE = (np.clip((r - 0.95) / 0.35, 0, 1) * 0.75)[..., None].astype(np.float32)
    a = np.asarray(im, np.float32); b = cv2.GaussianBlur(a, (0, 0), 3.0)
    return Image.fromarray((a + (b - a) * _EDGE).clip(0, 255).astype(np.uint8))


def arrive_in(im, e):
    """v7: a still arrives over 8 frames: from 34 px low and 3.5% large, out of a soft blur, easing to rest"""
    s = 1 + 0.035 * (1 - e); dy = 34 * (1 - e); M = np.float32([[s, 0, (1 - s) * W / 2], [0, s, (1 - s) * H / 2 + dy]])
    a = cv2.warpAffine(np.asarray(im), M, (W, H), borderMode=cv2.BORDER_REFLECT)
    if e < 1: a = cv2.GaussianBlur(a, (0, 0), 0.1 + 7 * (1 - e))
    return Image.fromarray(a)


def run(i, kind, render, texts=(), move=None, src=None, scale="medium", foley=None, extra=None):
    run_seg(i, CUT[i], CUT[i + 1], kind, render, texts, move, src, scale, foley, extra)


def run_seg(i, t0, t1, kind, render, texts=(), move=None, src=None, scale="medium", foley=None, extra=None, n=None):
    """one shot between any two times (v4: a shot of the plan may be split into a wide and a detail insert)"""
    dur = t1 - t0; tab_once = False
    if src and src.startswith("RECONSTRUCTION") and kind in ("reconstruction", "diagram") and not (extra or {}).get("keep_tab"):
        ch_ = 0 if t0 < 69.3 else 1                                                  # v7: a riso print's tab once per chapter
        if ch_ in TAB_SEEN: tab_once = True
        else: TAB_SEEN.add(ch_)
    sl = src_label(src) if src and not tab_once else None
    riso = kind in ("reconstruction", "diagram") and not (extra or {}).get("keep_tab") and not (src or "").startswith("AI"); last_fr = None
    arrive = (kind in PHOTO_KINDS and kind != "footage" and abs(t0 - CUT[i]) < 1e-6 and not (extra or {}).get("detail_of") and not (extra or {}).get("continues")
              and (move or {}).get("kind") != "reveal")   # v14 Dec: the same picture continuing never re-arrives (Sam: "starting over")                             # v7: a still arrives (rise, settle, de-blur)
    meta_t = [{"kind": "source_label", "text": src, "t_in": 0, "t_out": dur, "box": [1100, 58, 1824, 110], "anim": "none"}] if src and not tab_once else []
    for (L, a, b, kk, txt, box) in texts: meta_t.append({"kind": kk, "text": txt, "t_in": a, "t_out": b, "box": box, "anim": "fade"})
    sid = f"D{i:02d}" + ("b" if (extra or {}).get("detail_of") else ""); CUR[0] = sid
    if sid in VARY and (move or {}).get("kind") == "push":
        move = dict(MOVE_V[VARY[sid]]); move["shift_px"] = [int(v * AMP.get(sid, 1.0)) for v in move["shift_px"]]
    if sid in DRIFTL and (move or {}).get("kind", "locked") == "locked":
        r0 = render; move = MOVE_V["drift"]
        render = lambda t, d, r0=r0: cam(r0(t, d), 1.06 + 0.04 * ease(t / d), 925 + 70 * ease(t / d), 525 + 30 * ease(t / d))
    if sid in FDRIFT:                                                           # v9: replaces the retired light sweeps with a real camera drift
        r2_ = render; move = {"kind": "drift", "scale": [1.0, 1.08], "shift_px": [130, 50], "rot": 0}
        render = lambda t, d, r2_=r2_: cam(r2_(t, d), 1.0 + 0.08 * ease(t / d), 895 + 130 * ease(t / d), 515 + 50 * ease(t / d))
    if sid in GLINT:
        r1_ = render; lo_ = sid != "D34"                                         # D34: a band of lamplight crosses the whole table
        render = lambda t, d, r1_=r1_, lo_=lo_: L_.glint(r1_(t, d), (0, 0, W, H), t, period=2.0 if not lo_ else 2.4, width=260 if not lo_ else 170, strength=0.5 if lo_ else 0.28, lit_only=lo_)
    for k in range(n if n is not None else int(round(dur * FPS))):
        if (i not in ONLY) if ONLY else (t1 <= SKIP_T + 1e-3): NF[0] += 1; continue   # v5: frame already made (resume / patch)
        t = k / FPS
        if riso and k % 2 and last_fr is not None: fr = last_fr                       # v7: riso prints move on twos
        else: fr = render(t, dur); last_fr = fr
        if kind in PHOTO_KINDS: fr = edge_soft(fr)
        if arrive and k < 8: fr = arrive_in(fr, ease((k + 1) / 8))
        if sl: fr = over(fr, sl, 1.0)
        for (L, a, b, kk, txt, box) in texts: fr = over(fr, L, fade(t, a, b))
        emit(fr)
    META["shots"].append({**(extra or {}), **({"tab_once": True} if tab_once else {}), "id": f"D{i:02d}" + ("b" if (extra or {}).get("detail_of") else ""), "type": kind, "scale": scale, "dur": round(dur, 3), "t0": round(t0, 3),
                          "move": move or {"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, "text": meta_t})
    if foley: FOLEY.append((t0, foley))
    print(f"D{i:02d} {kind:15s} {t0:7.2f}-{t1:7.2f}", flush=True)


PUSH = lambda s1: {"kind": "push", "scale": [1, s1], "shift_px": [0, 0], "rot": 0}
LOCK = None


TOPDARK = (0.38 + 0.62 * np.clip((_yy - 120) / 110, 0, 1))[..., None]          # v6 review: the source tab never sits on type


def doc_shot(i, path, phrase, label, line_w, tilt, hl_word, s1=1.05, scale="medium", crop=None, isolate=False, wipe=1.3, go=True):
    """DOCUMENT: push to the line; the highlighter wipes on as the narrator reaches the quoted words, line by line
    (v6 review); isolate: the rest of the page sinks back (blurred, dimmed) so only the quoted line reads"""
    mk = T.MARK; T.MARK = (255, 255, 255); a0 = A(T.DOCUMENT(path, phrase, "", line_w, crop=crop, tilt=tilt)); T.MARK = mk
    a1 = A(T.DOCUMENT(path, phrase, "", line_w, crop=crop, tilt=tilt))
    diff = np.abs(a1 - a0).sum(-1) > 12; ys, xs = np.nonzero(diff); x0, x1 = xs.min(), xs.max(); yc = ys.mean()
    from scipy.ndimage import label as _lab                                         # v7: one highlighted line = one connected bar
    lab_, nl_ = _lab(diff); lines, LM = [], []
    for j in range(1, nl_ + 1):
        ys_, xs_ = np.nonzero(lab_ == j)
        if len(ys_) < 200: continue
        lines.append((ys_.min(), ys_.max(), xs_.min(), xs_.max())); LM.append(j)
    order = sorted(range(len(lines)), key=lambda q: (lines[q][0] // 25, lines[q][2])); lines = [lines[q] for q in order]; LM = [LM[q] for q in order]
    tot = sum(l[3] - l[2] for l in lines)
    if isolate:
        band = np.zeros((H, W)); band[max(0, ys.min() - 26):ys.max() + 26] = 1; band = gaussian_filter(band, 10)[..., None]
        soft = lambda a: np.asarray(Image.fromarray(a.clip(0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(5)), float) * 0.35
        a0, a1 = a0 * band + soft(a0) * (1 - band), a1 * band + soft(a1) * (1 - band)
    tw = hl_word - CUT[i]
    U = np.zeros((H, W)); rng_ = np.random.default_rng(i)                          # v7: a cobalt pencil underline, not a yellow bar
    for (r0, r1, c0, c1), j in zip(lines, LM):
        sub = (lab_ == j)[r0:r1 + 1]; cols = np.arange(c0, c1 + 1)                          # the bar's own bottom edge, column by column
        bot = np.array([r0 + (np.nonzero(sub[:, x_])[0].max() if sub[:, x_].any() else r1 - r0) for x_ in cols], float)
        bot = gaussian_filter(bot, 25) - 0.22 * np.array([(np.ptp(np.nonzero(sub[:, x_])[0]) if sub[:, x_].any() else 0) for x_ in cols])
        xs_ = np.arange(c0 - 4, c1 + 6); ys_ = np.interp(xs_, cols, bot) + np.cumsum(rng_.normal(0, 0.25, len(xs_))).clip(-3, 3)
        for x_, y_ in zip(xs_, ys_):
            if 0 <= x_ < W: U[int(y_) - 2:int(y_) + 3, x_] = 1
    U = gaussian_filter(U, 0.8) * (0.75 + 0.25 * gaussian_filter(rng_.uniform(0, 1, (H, W)), 1.2)); U = np.clip(U * 1.3, 0, 0.92)
    a0c = a0.copy()
    def f(t, d):
        done = ease((t - tw) / wipe) * tot; m = np.zeros((H, W))
        for (r0, r1, c0, c1) in lines:
            if done <= 0: break
            w_ = c1 - c0 + 10; m[r0 - 6:r1 + 8, c0 - 4:c0 - 4 + int(min(done, w_))] = 1; done -= w_
        u_ = (U * m)[..., None]
        im = Image.fromarray((a0c * (1 - u_) + np.array(T.COBALT, float) * u_).clip(0, 255).astype(np.uint8))
        return Image.fromarray((np.asarray(push(im, t, d, s1, ((x0 + x1) / 2, yc)), float) * TOPDARK).astype(np.uint8))
    if not go: return f                                                              # v7: the render, for a held rebuild
    run(i, "document", f, move=PUSH(s1), src=label, scale=scale, foley="page"); META["shots"][-1]["page"] = os.path.basename(path)



# ---------------------------------------------------------------- v3 additions
import onnxruntime as ort, cv2
DEPTH = ort.InferenceSession("/home/claude/depth/model.onnx")
MK = "/home/claude/mk/"; AI = T.SRC + "ai/"


def depth_of(img):
    """relative depth (1 = near) of a plate, from Depth Anything V2 small"""
    a = np.asarray(img.convert("RGB").resize((518, 294)), np.float32) / 255
    a = (a - [0.485, 0.456, 0.406]) / [0.229, 0.224, 0.225]
    d = DEPTH.run(None, {"pixel_values": a.transpose(2, 0, 1)[None].astype(np.float32)})[0][0]
    d = cv2.resize(d, (W, H)); d = (d - np.percentile(d, 2)) / max(1e-6, np.percentile(d, 98) - np.percentile(d, 2))
    return gaussian_filter(np.clip(d, 0, 1), 3).astype(np.float32)


def parallax(plate, depth, t, dur, dx=26, dy=0, s1=1.04):
    """2.5D: near things drift further than far ones (camera slides and pushes a little); one move"""
    u = ease(t / dur); sc = 1 + (s1 - 1) * u
    yy, xx = np.mgrid[:H, :W].astype(np.float32)
    mx = (xx - W / 2) / sc + W / 2 + (dx * (u - 0.5)) * (0.25 + depth)
    my = (yy - H / 2) / sc + H / 2 + (dy * (u - 0.5)) * (0.25 + depth)
    return Image.fromarray(cv2.remap(np.asarray(plate), mx.astype(np.float32), my.astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT))


def footage(clip, start, dur, crop_y=0.5, vertical=False):
    """real moving footage (Mixkit Free License only), cropped to 16:9, graded gently toward the archive's warmth"""
    vf = (f"crop=iw:iw*9/16:0:(ih-iw*9/16)*{crop_y}," if vertical else "") + "scale=1920:1080,fps=30,eq=saturation=0.82:contrast=1.03,colorchannelmixer=rr=1.03:bb=0.94"
    n = int(round(dur * FPS)) + 2
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(start), "-i", MK + clip, "-vf", vf, "-frames:v", str(n), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True, check=True).stdout
    fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W, 3)
    return lambda t, d: Image.fromarray(fr[min(len(fr) - 1, int(t * FPS))])


def ai_plate(name, caption):
    """AI reconstruction (Recraft v4.1, labelled, last resort): printed through the riso drums, captioned in ink on its own paper"""
    im = T.ai_riso(name); d = ImageDraw.Draw(im); f = T.F("mono", 28); w_ = d.textlength(caption, font=f)
    d.rounded_rectangle((W / 2 - w_ / 2 - 18, 968, W / 2 + w_ / 2 + 18, 1014), radius=6, fill=(236, 228, 210)); d.text((W / 2 - w_ / 2, 974), caption, font=f, fill=(40, 34, 30))
    return im


def cap(i, box): META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": CUT[i + 1] - CUT[i], "box": box, "anim": "print"})


FOLEY_AT = []                                                                     # v4: sounds placed at an exact time


def build():
    S = T.SRC; E = S + "engr/"; P = S + "paint/"; T.BAKE = False                  # v7: tabs are laid on by run_seg only
    eye = darken_bottom(T.PLACE(S + "eye_section_kirtland_hooper1803_wellcome.jpg", (150, 250, 2250, 1500), "", "", "", (0.5, 0.4)))
    run(0, "place", lambda t, d: push(eye, t, d, 1.06, (960, 380)), [(lower3("Manchester, July 1844", "THE EYES OF THE DEAD MAN"), 0.4, CUT[1] - 0.35, "lower_third", "Manchester, July 1844", [110, 832, 900, 960])],
        PUSH(1.06), "ENGRAVING · KIRTLAND, 1803", "wide")
    sg = ai_plate("surgeon_v41.png", "THE SURGEON LOOKS THROUGH THE EYE"); sgd = depth_of(sg)
    run(1, "reconstruction", lambda t, d: parallax(sg, sgd, t, d, 30, 0, 1.05), move={"kind": "push", "scale": [1, 1.05], "shift_px": [30, 0], "rot": 0}, src="AI RECONSTRUCTION", scale="wide"); cap(1, [600, 960, 1320, 1016])
    w0, w1 = A(T.R_window2(False)), A(T.R_window2(True)); ts = wt("scarlet", 7.0) - CUT[2]
    run(2, "reconstruction", lambda t, d: push(blend(w0, w1, ease((t - ts) / 0.5)), t, d, 1.04, (960, 470)), move=PUSH(1.04), src="RECONSTRUCTION", scale="close"); cap(2, [600, 975, 1320, 1015])
    doc_shot(3, S + "henry1854_p25.jpg", "in conformity with his strongly expressed wish", "DALTON'S BIOGRAPHY · W. HENRY, 1854", 1100, -1.2, wt("asked", 10.0), isolate=True)
    blank = A(T.QUOTE([])); T.BAKE = True
    cards = {4: (T.QUOTE(["Does the scarlet", "still look scarlet to him?"], kicker="MAKE YOUR GUESS"), "Does the scarlet still look scarlet to him?", True),
             12: (T.QUOTE(["Where is the colour you see", "actually made?"], kicker="THE QUESTION"), "Where the colour you see, right now, on this screen, is actually made.", True),
             15: (T.CHAPTER("CHAPTER 1", "The flower that changed colour", "KENDAL · 1792"), "Chapter 1 The flower that changed colour Kendal 1792", False),
             29: (T.QUOTE(["So who's right", "about this flower?"]), "So who's right about this flower?", True),
             31: (T.QUOTE(["“… except my brother who saw it", "in the same light as myself.”"], "JOHN DALTON · 1798", size=76, italic=True), "except my brother who saw it in the same light as myself John Dalton 1798", False)}
    T.BAKE = False
    WCARD = {4: (["Does the scarlet", "still look scarlet to him?"], dict(kicker="MAKE YOUR GUESS")),
             12: (["Where the colour you see,", "right now, on this screen,", "is actually made."], dict(kicker="THE QUESTION")),   # v7: the words as spoken
             29: (["So who's right", "about this flower?"], {}),         # v8: over the flower itself (D21: words on a picture)
             31: (["\u201c\u2026 except my brother who saw it", "in the same light as myself.\u201d"], dict(attrib="JOHN DALTON \u00b7 1798", size=80, font="fell_i"))}
    def card(i, a_=0.15, b_=0.2):
        """v6: the card's words arrive as they are spoken (QUOTE_WORDS); Dalton's own words in IM Fell"""
        c, txt, spoken = cards[i]; dur = CUT[i + 1] - CUT[i]; b = dur - b_
        lines, kw = WCARD[i]; wl = " ".join(lines); tws = words_at(wl, CUT[i] + a_)
        tws = [max(CUT[i] + a_, tw - 0.08) for tw in tws]; t_last = max(tws) + 0.3
        def f(t, d):
            ta = CUT[i] + t; out = 1 - ease((t - b) / 0.2) if t > b else 1.0
            rv = [ease((ta - tw) / 0.3) * out for tw in tws]
            return T.QUOTE_WORDS(lines, rv, attrib_u=ease((ta - t_last) / 0.4) * out, **kw)
        if i == 29:                                                                # v8 (D21): the question sits on the faint split flower
            fl_ = cam(Image.fromarray(st[1].clip(0, 255).astype(np.uint8)), 1.2, 960, 520)
            f0 = f; f = lambda t, d, f0=f0: capt(Image.fromarray(np.maximum(A(f0(t, d)), A(cam(fl_, 1.0 + 0.06 * ease(t / d), 960, 540)) * 0.42).astype(np.uint8)), "THE FLOWER, TWO WAYS")
            run(i, "reconstruction", f, move=MOVE_V["drift"], src="RECONSTRUCTION", extra={"keep_tab": True})
            META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": CUT[i + 1] - CUT[i], "box": [600, 980, 1320, 1020], "anim": "print"})
        else: run(i, "quote_card", f)
        META["shots"][-1]["text"].append({"kind": "quote_card" if i != 29 else "pull_quote", "text": txt, "t_in": t_last - CUT[i], "t_out": b, "box": [300, 380, 1620, 720], "anim": "words", "spoken": True})
    card(4)
    por = T.PORTRAIT(S + "dalton_turner1834.jpg", None, "", "", "")
    por = DS.wash(por, [(DS.mask_ellipse(por.size, (612, 292, 812, 500), 8), (228, 174, 146)),                                   # v8: hand-coloured (face,
                        (DS.mask_poly(por.size, [(622, 802), (780, 800), (784, 962), (626, 966)], 9), (228, 174, 146)),           #  hand,
                        (DS.mask_poly(por.size, [(360, 960), (400, 600), (580, 540), (660, 500), (880, 500), (1060, 580), (1040, 1000), (360, 1000)], 34), (74, 62, 52), "ink")], strength=0.82)   #  coat)
    run(5, "portrait", lambda t, d: push(por, t, d, 1.07, (680, 330), land=wt("dalton", 19.5) - CUT[5] + 0.6),
        [(name_side("John Dalton", "1766 – 1844", 1185), 0.42, CUT[6] - CUT[5] - 0.3, "lower_third", "John Dalton 1766 – 1844", [1185, 440, 1640, 610])], PUSH(1.07), "MEZZOTINT · C. TURNER, 1834", "medium")
    st = [A(T.R_split3(k)) for k in range(4)]; sched = [wt("pink", 21.6), wt("sky", 22.0), wt("day", 24.0)]
    def flw(t, d):
        a = st[0]
        for k, ts_ in enumerate(sched):
            u = ease((t - (ts_ - CUT[6])) / 0.5)
            if u > 0: a = st[k] + (st[k + 1] - st[k]) * u
        return Image.fromarray(a.clip(0, 255).astype(np.uint8))
    run(6, "reconstruction", flw, src="RECONSTRUCTION", scale="close"); cap(6, [500, 910, 1420, 990])
    em = T.OBJECT(Image.open(T.EYE_MODEL).convert("RGBA").crop((206, 81, 1920, 1278)).resize((1371, 958)), "")
    SPL7 = 29.6                                                                   # v4 detail insert: the eyepiece, on "science"
    run_seg(7, CUT[7], SPL7, "object", lambda t, d: push(em, t, d, 1.04, (980, 300)), move=PUSH(1.04), src="A MODEL OF AN EYE · WELLCOME COLLECTION", scale="medium", foley="glass", extra={"src_file": "eye_model"})
    run_seg(7, SPL7, CUT[8], "object", lambda t, d: cam(em, 2.5 + 0.12 * ease(t / d), 790, 215), move=PUSH(1.05), src="A MODEL OF AN EYE · WELLCOME COLLECTION", scale="detail", extra={"detail_of": "eye_model"})
    jar = warmpool(T.R_jar3(dry=True))                                                      # v8: dried fragments, as chapter 3 says ("dried, in air, not in any fluid")
    jar_c = cam(warmpool(T.R_jar3(dry=True, caption=False)), 2.0, 960, 740); dj = ImageDraw.Draw(jar_c)   # the close prints its own caption once                                # v6: close on the eyes, named in print
    dj.text((960, 930), "The remains of John Dalton\u2019s eyes", font=T.F("serif", 52), fill=T.CREAM, anchor="mm"); dj.text((960, 995), "KEPT IN A JAR SINCE 1844", font=T.F("mono", 28), fill=T.CREAM, anchor="mm")
    split(8, 35.9, dict(kind="reconstruction", render=lambda t, d: push(jar, d - t, d, 1.04, (960, 560)), move={"kind": "pull", "scale": [1.04, 1], "shift_px": [0, 0], "rot": 0}, src="RECONSTRUCTION", scale="medium", extra={"keep_tab": True}),
          dict(kind="reconstruction", render=lambda t, d: push(jar_c, t, d, 1.05, (960, 520)), move=PUSH(1.05), src="RECONSTRUCTION", scale="close", extra={"keep_tab": True}))
    META["shots"][-2]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": META["shots"][-2]["dur"], "box": [560, 900, 1360, 1012], "anim": "print"})
    cap(8, [700, 968, 1220, 1014]); META["shots"][-1]["text"][-1]["t_out"] = META["shots"][-1]["dur"]
    fg = Image.open(S + "fong2025_sciadv_fig1_ccby.jpg").convert("RGB"); fg = fg.resize((1140, int(fg.height * 1140 / fg.width)), Image.LANCZOS)
    fgb = T._lay(T._ground(), Image.merge("RGBA", (*fg.split(), Image.new("L", fg.size, 255))), (960, 575))
    run(9, "document", lambda t, d: Image.fromarray((np.asarray(push(fgb, t, d, 1.08, (680, 800)), float) * TOPDARK).astype(np.uint8)), move=PUSH(1.08), src="FONG ET AL., SCIENCE ADVANCES · 2025 · CC BY", scale="medium", foley="page")   # v7: the 2025 experiment itself, not a stock lab
    o0, o1 = A(T.R_olo(False)), A(T.R_olo(True)); tb = wt("blue", 43.0) - CUT[10]
    run(10, "reconstruction", lambda t, d: blend(o0, o1, ease((t - tb) / 0.6)), src="RECONSTRUCTION · AN APPROXIMATION", scale="close"); cap(10, [520, 810, 1400, 930])
    run(11, "footage", footage("4257.mp4", 0.5, CUT[12] - CUT[11]), src="FOOTAGE", scale="close")
    card(12)
    th = [wt("flower", 60.0), wt("light", 61.0), wt("fluid", 61.5), wt("two", 63.0), wt("more", 63.5)]
    SUS_SPAN = (0.5, 1.4, 0.5, 0.9, 0.9)            # the light travels; the rest print in (animated diagram, improvement 3)
    def susf(t, d):
        tt = CUT[13] + t
        return T.R_path({k: ease((tt - a) / s_) for k, a, s_ in zip(("flower", "light", "fluid", "q4", "q5"), th, SUS_SPAN)})
    run(13, "diagram", susf, src="RECONSTRUCTION · THE SUSPECTS", scale="wide"); cap(13, [160, 730, 1760, 812])
    pl = T.PAINTING(E + "wellcome_V0044440_pelargonium_three_nonum.jpg", (100, 150, 2025, 2500), "", (0.5, 0.25))
    run(14, "painting", lambda t, d: push(pl, t, d, 1.06, (700, 260)), move=PUSH(1.06), src="PELARGONIUMS · COLOURED ENGRAVING, 1830s", scale="close")
    PASS = {"aqua": 0.15, "pink": 0.5, "black": 0.85}                              # v4 chapter card: the print run (improvement 7)
    run(15, "chapter_card", lambda t, d: T.CHAPTER_PRINT(1, "The flower that changed colour", "KENDAL · 1792", {k: ease((t - a) / 0.3) for k, a in PASS.items()}))
    META["shots"][-1]["text"].append({"kind": "chapter_card", "text": "Chapter one The flower that changed colour Kendal 1792", "t_in": 1.0, "t_out": CUT[16] - CUT[15], "box": [250, 330, 1760, 720], "anim": "print"})
    for k, a in PASS.items(): FOLEY_AT.append((CUT[15] + a, ("paper_handle_v1", "paper_sheet_v1", "paper_sheet_v2")[list(PASS).index(k)], -14))
    tk = wt("kendall", 73.0) - CUT[16]
    def mapf(t, d):
        z = 0.62 + 0.38 * ease(t / (tk + 0.6)); r = ease((t - tk) / 0.9); y = 3700 - 260 * (1 - ease(t / (tk + 0.6)))
        return T.MAPSHOT((1990, y), r, z)
    run(16, "map", mapf, move={"kind": "push", "scale": [1.0, 1.61], "shift_px": [0, 0], "rot": 0}, src="BOWEN, MAP OF CUMBERLAND & WESTMORLAND · 1760", scale="wide", foley="paper")
    kd = T.cover(E + "allom1833_kendal_from_the_castle_rose_ia.jpg", None, (0.5, 0.55), 1.06); kdd = depth_of(kd)
    run(17, "place", lambda t, d: darken_bottom(parallax(kd, kdd, t, d, 40, 0, 1.03)), [(lower3("Kendal, Westmorland", "AUTUMN 1792"), 0.5, CUT[18] - CUT[17] - 0.35, "lower_third", "Kendal, Westmorland autumn 1792", [110, 832, 900, 960])],
        {"kind": "drift", "scale": [1, 1.03], "shift_px": [40, 0], "rot": 0}, "ENGRAVING · KENDAL FROM THE CASTLE, 1833", "wide")
    dc = ai_plate("dalton_candle_v41.png", "DALTON AND THE GERANIUM, 1792"); dcd = depth_of(dc)
    run(18, "reconstruction", lambda t, d: T.candle_flicker(parallax(dc, dcd, t, d, -34, 0, 1.06), t, 1270, 300), move={"kind": "push", "scale": [1, 1.06], "shift_px": [34, 0], "rot": 0}, src="AI RECONSTRUCTION", scale="wide", foley="candle"); cap(18, [640, 960, 1280, 1016])
    run(19, "footage", footage("1186.mp4", 6.0, CUT[20] - CUT[19], crop_y=0.62, vertical=True), src="FOOTAGE · GERANIUMS TODAY", scale="close")   # no Dalton vision: this salmon geranium would go cream, his pink one looked sky blue
    yd = T.PORTRAIT(E + "wellcome_V0006489_dalton_worthington_after_allen_1814.jpg", (250, 200, 1550, 1700), "", "", "", x=960)
    fig_y = np.maximum(DS.mask_ellipse(yd.size, (720, 180, 960, 500), 8), DS.mask_poly(yd.size, [(600, 660), (740, 500), (940, 460), (1000, 380), (1040, 520), (1300, 660), (1320, 1040), (640, 1040)], 8))
    yd = DS.wash(yd, [(DS.mask_ellipse(yd.size, (770, 236, 920, 462), 7), (228, 174, 146)),                                       # v8: hand-coloured (face,
                      (DS.mask_poly(yd.size, [(750, 400), (840, 390), (850, 560), (760, 570)], 9), (228, 174, 146)),               #  hand at his cheek,
                      (DS.mask_poly(yd.size, [(1130, 860), (1262, 856), (1266, 962), (1134, 966)], 9), (228, 174, 146)),           #  hand on the chair,
                      (DS.mask_poly(yd.size, [(600, 660), (740, 500), (940, 460), (1000, 380), (1040, 520), (1300, 660), (1320, 1040), (640, 1040)], 16), (112, 92, 66), "ink"),   #  coat,
                      (DS.mask_poly(yd.size, [(560, 70), (1370, 70), (1370, 1030), (560, 1030)], 20) * (1 - fig_y), (178, 184, 164))], strength=0.75)   #  the wall)
    run(20, "portrait", lambda t, d: push(yd, t, d, 1.05, (960, 360)), move=PUSH(1.05), src="ENGRAVING · AFTER J. ALLEN, 1814", scale="medium")
    qm = T.cover(E + "met744469_quakers_meeting_1809.jpg", (60, 60, 2340, 1720)); qmd = depth_of(qm)
    SPL21 = CUT[21] + 2.4                                                          # v4 detail insert: the plain hats ("plain words"); wide holds 2.4 s (D2)
    run_seg(21, CUT[21], SPL21, "painting", lambda t, d: parallax(qm, qmd, t, d, 30, 0, 1.03), move={"kind": "drift", "scale": [1, 1.03], "shift_px": [30, 0], "rot": 0}, src="QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809", scale="wide", extra={"src_file": "quakers"})
    run_seg(21, SPL21, CUT[22], "painting", lambda t, d: cam(qm, 2.3 + 0.1 * ease(t / d), 1450, 840), move=PUSH(1.04), src="QUAKERS' MEETING · ROWLANDSON & PUGIN, 1809", scale="detail", extra={"detail_of": "quakers"})
    mp = T.grade(Image.open(S + "dalton1793_meteorological_title.jpg").convert("RGB")); mp = mp.resize((int(mp.width * 1180 / mp.height), 1180), Image.LANCZOS)
    mp = Image.merge("RGBA", (*mp.split(), Image.new("L", mp.size, 255))).rotate(-1.2, expand=True, resample=Image.BICUBIC)
    mt = T._lay(T._ground(), mp, (960, 620))                                         # v7: the book as an object, a sheet on the dark
    run(22, "object", lambda t, d: Image.fromarray((np.asarray(push(mt, t, d, 1.06, (960, 380)), float) * TOPDARK).astype(np.uint8)), move=PUSH(1.06), src="DALTON, METEOROLOGICAL OBSERVATIONS · 1793", scale="close", foley="page")
    wt91 = T.cover(S + "dalton1834_meteorological_1791_table_ia.jpg", (90, 330, 1410, 1072))       # v7: his own weather table, not rain
    run(23, "document", lambda t, d: Image.fromarray((np.asarray(push(wt91, t, d, 1.05, (900, 560)), float) * TOPDARK).astype(np.uint8)), move=PUSH(1.05), src="DALTON'S WEATHER TABLES · KENDAL, 1791", scale="close", foley="page")
    d0, d1 = A(T.R_day3(False)), A(T.R_day3(True)); tsky = wt("sky", 105.0 + S2) - CUT[24]
    run(24, "reconstruction", lambda t, d: blend(d0, d1, ease((t - tsky) / 0.6)), src="RECONSTRUCTION", scale="close"); cap(24, [560, 975, 1360, 1015])
    run(25, "footage", footage("3458.mp4", 3.0, CUT[26] - CUT[25], crop_y=0.42, vertical=True), src="FOOTAGE", scale="close")
    pg26 = doc_shot(26, S + "dalton1798_p30.jpg", "it was astonishingly changed", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1250, -1.2, wt("astonishingly", 111.0 + S2), 1.05, "medium", go=False)
    # v8 (D19: the page read like the weather tables before it): his words cut from the page, laid beside the flower they describe
    d26 = CUT[27] - CUT[26]; pgx = pg26(d26 * 0.97, d26).convert("RGB")
    p26a = DS.piece(pgx.crop((230, 455, 1720, 560)), 110, -1.2, border=10, torn="none", seed=21); p26b = DS.piece(pgx.crop((215, 565, 905, 655)), 104, 1.0, border=10, torn="none", seed=22)
    gc26 = T._rgba(S + "geranium_stang_flowerhead_cutout.png", 520); card26 = Image.new("RGB", (620, 620), (236, 229, 211)); card26.paste(gc26, (50, 50), gc26)
    p26g = DS.piece(card26, 470, -3.0, seed=23)
    G26 = T._ground(); tas = wt("astonishingly", 111.0 + S2) - CUT[26]
    def f26(t, d):
        bg = G26.copy()
        for k_, (p_, a_, b_, ti) in enumerate(((p26g, (-400, 560), (430, 560), 0.0), (p26a, (2500, 420), (1180, 430), 0.3), (p26b, (2500, 600), (1010, 610), max(0.7, tas - 0.3)))):
            if t < ti: continue
            u = ease((t - ti) / 0.7); af = max(0.0, t - ti - 0.7); sg = 1 if k_ % 2 == 0 else -1
            T._lay(bg, p_, (a_[0] + (b_[0] - a_[0]) * u + sg * 9 * af, a_[1] + (b_[1] - a_[1]) * u - 3 * af))
        return bg
    run(26, "collage", f26, move={"kind": "locked", "scale": [1, 1], "shift_px": [0, 0], "rot": 0}, src="DALTON'S FIRST PAPER · MANCHESTER, 1798 · A GERANIUM", scale="medium", foley="paper",
        extra={"build": [0.0, 0.3, round(max(0.7, tas - 0.3), 2)]})
    r0, r1 = A(T.R_red(False)), A(T.R_red(True)); trd = wt("red", 115.0 + S2) - CUT[27]
    run(27, "reconstruction", lambda t, d: blend(r0, r1, ease((t - trd) / 0.5)), src="RECONSTRUCTION", scale="close"); cap(27, [700, 975, 1220, 1015])
    fr_ = ai_plate("friends_v41.png", "HE ASKS HIS FRIENDS"); frd = depth_of(fr_)
    run(28, "reconstruction", lambda t, d: parallax(fr_, frd, t, d, 30, 0, 1.05), move={"kind": "push", "scale": [1, 1.05], "shift_px": [30, 0], "rot": 0}, src="AI RECONSTRUCTION", scale="wide"); cap(28, [740, 960, 1180, 1016])
    card(29, 0.12, 0.2)
    tjo = wt("jonathan", 131.0 + S2) - CUT[30] - 0.15                                # v6 review: Jonathan's flower prints in on his name
    cp0, cp1 = A(T.R_compare(0.0)), A(T.R_compare(1.0))
    run(30, "reconstruction", lambda t, d: push(blend(cp0, cp1, ease((t - tjo) / 0.5)), t, d, 1.04, (960, 480)), move=PUSH(1.04), src="RECONSTRUCTION", scale="wide"); cap(30, [400, 800, 1720, 930])
    card(31, 0.15, 0.2)


exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "doc_ext5.py")).read())


build()
build_ext()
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
put(voice, load(os.path.join(VDIR, "01_flower_paced_160wpm.mp3"), 0, wt("newton", 309.0, end=True) - CH1 + 0.6), CH1)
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
for t, fn, g in FOLEY_AT:
    a = load(KIT + fn + ".wav")[:int(0.9 * SR)]; a[-int(0.15 * SR):] *= np.linspace(1, 0, int(0.15 * SR))[:, None]; put(fx, a, t, g); placed.append((round(t, 2), fn))
print("foley", placed)
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "doc_amb6.py")).read())       # v6 sound world
act = voice + fx
from scipy.io import wavfile
wavfile.write(f"{OUT}/act_audio.wav", SR, act.astype(np.float32)); wavfile.write(f"{OUT}/voice.wav", SR, voice.astype(np.float32))
if not os.environ.get("NOENC"): subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-framerate", str(FPS), "-i", f"{OUT}/f/%05d.jpg", "-i", f"{OUT}/act_audio.wav", "-t", f"{NF[0] / FPS:.3f}",
                "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", f"{OUT}/act.mp4"], check=True)
brk_a = wt("blue", 106.5 + SHIFT, end=True) + 0.1; brk_b = wt("tonight", 107.0 + SHIFT) - 0.05
last = wt("newton", 309.0, end=True)
json.dump({"break": [brk_a, brk_b], "lift": last, "end": END, "frames": NF[0]}, open(f"{OUT}/mixplan.json", "w"))
print("BREAK", brk_a, brk_b, "LIFT", last, "END", END)
