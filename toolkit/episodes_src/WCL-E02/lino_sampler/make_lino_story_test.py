"""Linocut story test (Sam, 7 Dec 2026: "use linocut with animations to tell a story as i am narrating it so it would be
great if the screen shows what i am saying"). The act 4 window 17.41-48.86 s with every move placed on its word:
specks -> the real retina prints in block by block -> push into one speck -> a tiny strand -> the real lab clip ->
one strand copied, copied again, millions -> the photocopier prints one line -> a very, very long book. Run from library/."""
import json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from linocut_kit import LinoAct, ACT_HEADER, SAFF
from six_channel_kit import SRC
T0, T1 = 17.41, 48.86
R = json.load(open(os.path.join(HERE, "..", "gate1_act4", "act4_rows.json")))
ROWS = [[f"LS-{k + 1:02d}", "S", f"{float(r[2]) - T0:.2f}", f"{float(r[3]) - T0:.2f}"] for k, r in enumerate(R[6:18])]
W = [[t.rstrip(":"), a - T0, b - T0] for t, a, b in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json"))) if T0 <= a < T1]
A = LinoAct(ROWS, W, "LS"); B, word = A.B, A.word
A.reserved = {}
INK, SF, WH = (30, 23, 18), (232, 169, 42), (255, 255, 255)
RETINA = SRC + "retina_fundus_cdc_phil20465.jpg"


def speck(d, w, h, k=0):
    pts = [(w / 2 + (w * 0.36 + 9 * math.sin(5 * a + k)) * math.cos(a), h / 2 + (h * 0.34 + 7 * math.cos(3 * a + k)) * math.sin(a)) for a in [i * math.pi / 18 for i in range(36)]]
    d.polygon(pts, fill=INK)


def helix(d, w, h, col2=SF, amp=None, lw=None):
    amp = amp or h * 0.3; lw = lw or max(6, int(h * 0.12)); m = w * 0.08
    for ph, col in ((0, INK), (math.pi, col2)):
        d.line([(m + (w - 2 * m) * i / 120, h / 2 + amp * math.sin(2 * math.pi * 2.5 * i / 120 + ph)) for i in range(121)], fill=col, width=lw, joint="curve")
    for i in range(10):
        x = m + (w - 2 * m) * (i + 0.5) / 10; a = 2 * math.pi * 2.5 * (i + 0.5) / 10
        y1, y2 = h / 2 + amp * math.sin(a), h / 2 + amp * math.sin(a + math.pi)
        d.line([(x, min(y1, y2) + lw * 0.7), (x, max(y1, y2) - lw * 0.7)], fill=INK, width=max(3, lw // 3))


# 1 · specks, then the real retina prints in block by block (its own red, then its key ink); ring on 'cones'
def s1(S, w):
    sp = [S.piece("speck%d" % k, lambda d, ww, hh, k=k: speck(d, ww, hh, k), (230 + 50 * k, 190 + 40 * k)) for k in range(3)]
    for k, (x, y, at) in enumerate([(760, 520, w("dried")), (1010, 470, w("specks")), (1160, 600, w("specks") + 0.25)]):
        S.land(sp[k], at, x, y, sound="set" if k == 0 else None)
        S.lift(sp[k], w("retina") - 0.35, sound="lift" if k == 0 else None)
    col, key = S.photo_blocks("retina", RETINA)
    S.ink_in(col, w("retina"), 0.9)                       # the colour block rolls on
    S.land(key, w("back"), 960, 540, sound="thump")       # the key block is pressed onto it
d = A.motion(B(1, 2, 3), "A_retina", s1, "specks, then the real retina printing in block by block", shotType="FTM")
d["linoColour"] = True
A.exhibit(d, "THE RETINA · PHOTOGRAPH", at=word("back"))
A.mark(d, "ring", [1000, 500], word("cones"), r=220, ry=200)


# 2 · one speck; the camera pushes in; a tiny strand is cut in on 'tiny'
def s2(S, w):
    sp = S.piece("speck_big", lambda d, ww, hh: speck(d, ww, hh, 2), (260, 210))
    S.land(sp, w("speck"), 960, 470)
    S.camera(w("holds"), 1.0, 2.2, 960, 470)
    dna = S.piece("dna_tiny", lambda d, ww, hh: helix(d, ww, hh, amp=hh * 0.3, lw=7), (150, 60))
    S.carve_on(dna, w("tiny") - 0.1, 0.7, 960, 470)
d = A.motion(B(4, 5), "B_speck", s2, "a speck of tissue, pushed into: the DNA in it is tiny")
A.say(d, "A tiny amount of DNA", word("tiny"), 960, 900, size=88, align="center")

# 3 · the real lab, today ('as we said at the start')
A.evidence_clip(B(6), "E2_lab", "SRC-166", "public/assets/sources/lab_instrument_strips_pexels31767911.mp4", "a real lab, printed in our ink", clip_start=8.5, exhibit="A DNA LAB", sound="roller")


# 4 · one strand, copied; the copies copied; millions
def s4(S, w):
    st = S.piece("strand", lambda d, ww, hh: helix(d, ww, hh, col2=INK), (420, 150))             # copies in ink; the one that matters in saffron
    st_s = S.piece("strand_saff", lambda d, ww, hh: helix(d, ww, hh, col2=SF), (420, 150))
    S.carve_on(st, w("copied"), 0.6, 960, 540)
    S.move(st, w("short"), 0.5, s=0.8)                                 # 'short stretches'
    pos2 = [(960, 400), (960, 680)]
    c = S.clone(st, "c1"); S.land(c, w("copied", 1.0), 960, 540, s=0.8); S.move(st, w("copied", 1.0), 0.35, y=400); S.move(c, w("copied", 1.0), 0.35, y=680)
    grid4 = [(620, 400), (1300, 400), (620, 680), (1300, 680)]
    extra = [S.clone(st, "c%d" % k) for k in (2, 3)]
    for p, (x, y), tgt in zip([st, c] + extra, [(960, 400), (960, 680)] * 2, grid4):
        if p in extra:
            S.land(p, w("copies"), x, y, s=0.8, sound=None)
        S.move(p, w("copies"), 0.35, x=tgt[0], y=tgt[1], s=0.62)
    S.events.append((w("copies"), "set"))
    # 'Millions': the sheet fills, row by row, one strand in saffron
    t0 = w("Millions") - 0.15
    k = 0
    for r in range(7):
        for q in range(6):
            if r == 4:                                                             # a clear band for the word "Millions"
                continue
            x, y = 190 + q * 308, 110 + r * 140
            p = S.clone(st_s if (r, q) == (5, 4) else st, "m%d" % k)
            S.land(p, t0 + 0.018 * k, x, y, s=0.62, sound=None); k += 1
    for p in [st, c] + extra:
        S.lift(p, t0, sec=0.15, sound=None)
    S.events.append((t0, "roller"))
d = A.motion(B(7, 8), "C_copies", s4, "one strand copied, the copies copied, millions", shotType="DAT")
A.say(d, "Millions", word("Millions"), 960, 560, size=180, ink=SAFF, align="center")


# 5 · the photocopier prints one line; a very, very long book
def copier(d, w, h):
    d.rounded_rectangle((40, 140, w - 40, h - 60), 36, fill=INK); d.rounded_rectangle((110, 60, w - 110, 160), 22, fill=INK)
    d.rectangle((140, h - 160, w - 140, h - 128), fill=WH); d.rounded_rectangle((w - 170, 200, w - 100, 236), 8, fill=SF)


def sheet(d, w, h, saff=True):
    d.rectangle((14, 14, w - 14, h - 14), outline=INK, width=10)
    for k in range(6):
        y = 50 + k * (h - 90) / 6
        d.rectangle((44, y, w - 44, y + 12), fill=SF if (saff and k == 2) else INK)


def s5(S, w):
    cp = S.piece("copier", copier, (640, 420))
    S.land(cp, w("photocopier"), 760, 400, sound="thump")
    sh = S.piece("sheet", sheet, (420, 300))
    S.land(sh, w("one") - 0.1, 760, 560, s=0.9, sound=None)
    S.move(sh, w("one") - 0.1, 0.6, y=840)                                         # the sheet feeds out, one saffron line
    S.events.append((w("one"), "lift"))
    pg = S.piece("page_edge", lambda d, ww, hh: d.rectangle((10, 10, ww - 10, hh - 10), outline=INK, width=8, fill=WH), (360, 46))
    for k in range(14):                                                           # 'very, very long book': the pages pile up
        p = S.clone(pg, "pg%d" % k)
        S.land(p, w("very") + 0.085 * k, 1500, 1000 - k * 46, sound="set" if k in (0, 7) else None)
d = A.motion(B(9, 10), "D_copier", s5, "a photocopier for one line of a very, very long book", shotType="OBJ")

# 6 · the case list on the paper
g = A.know(B(11, 12), "G_know", "WHAT WE KNOW · WHOSE DNA", [{"text": "Taken from inside the eye", "atSec": 0.5}])
A.sound("set", g["start"] + 0.05)
A.finish({}, len(ROWS), A.shots[-1]["end"])
LIB = os.path.join(HERE, "..", "..", "..", "library")
wav = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_lino_kit_test.wav")
act = {**ACT_HEADER, "finish": {}, "episodeId": "WCL-E02-act04-lino-story", "note": "Linocut story test (word-cued animation), 7 Dec 2026",
       "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_lino_kit_test.wav", "atSec": 0.0, "tailSec": 0.3, "fadeOutSec": 0.03},
       "music": [], "audio": A.audio(), "beats": A.shots}
json.dump(act, open(os.path.join(LIB, "src", "episodes", "sampler-e02-lino-story.json"), "w"), indent=1, ensure_ascii=False)
print(A.shots[-1]["end"], "s,", len(A.shots), "shots,", len(act["audio"]), "sound cues")
