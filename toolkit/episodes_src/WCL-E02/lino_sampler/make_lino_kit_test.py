"""Linocut kit test (7 Dec 2026, session A): the act 4 sampler window (17.41-48.86 s) rebuilt ONLY from the new
resources: LOK-039 theme, linocut_kit recipes (evidence / sweep / plate / evidence_clip / know / mark / sound), press v3
gouges and the SFX-030 sound kit. Proves the kit before act 4 is rebuilt. Run from library/."""
import json, math, os, subprocess, sys
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from linocut_kit import LinoAct, ACT_HEADER, SAFF
from six_channel_kit import SRC
T0, T1 = 17.41, 48.86
R = json.load(open(os.path.join(HERE, "..", "gate1_act4", "act4_rows.json")))
ROWS = [[f"LK-{k + 1:02d}", "S", f"{float(r[2]) - T0:.2f}", f"{float(r[3]) - T0:.2f}"] for k, r in enumerate(R[6:18])]
W = [[t.rstrip(":"), a - T0, b - T0] for t, a, b in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json"))) if T0 <= a < T1]
A = LinoAct(ROWS, W, "LK"); B, word = A.B, A.word
A.reserved = {}
DR = "/tmp/lino_draw/"; os.makedirs(DR, exist_ok=True)
INK, SF, WH = (30, 23, 18), (232, 169, 42), (255, 255, 255)
def drawn(name, fn):
    c = Image.new("RGB", (1920, 1080), WH); fn(ImageDraw.Draw(c)); p = DR + name + ".png"; c.save(p); return p
def helix(d, x0=310, x1=1610, amp=170, w=46, cy=540):
    for ph, col in ((0, INK), (math.pi, SF)):
        d.line([(x0 + (x1 - x0) * i / 200, cy + amp * math.sin(2 * math.pi * 2.5 * i / 200 + ph)) for i in range(201)], fill=col, width=w, joint="curve")
    for i in range(16):
        x = x0 + (x1 - x0) * (i + 0.5) / 16; a = 2 * math.pi * 2.5 * (i + 0.5) / 16
        y1, y2 = cy + amp * math.sin(a), cy + amp * math.sin(a + math.pi)
        d.line([(x, min(y1, y2) + w * 0.6), (x, max(y1, y2) - w * 0.6)], fill=INK, width=max(6, w // 3))
def tiny(d):
    helix(d, 900, 1020, 14, 6, 470); d.ellipse((860, 400, 1060, 540), outline=SF, width=10)
def curve(d):
    # doubling as bars, each twice the last (1, 2, 4 ... 512): a chart a carver would cut, dense enough to read at a glance
    L, Rr, T, Bb = 560, 1760, 140, 920
    d.line([(L, T), (L, Bb), (Rr, Bb)], fill=INK, width=14)
    n = 10; bw = (Rr - L - 40) / n
    for i in range(n):
        h = max(10, (Bb - T - 20) * 2 ** i / 2 ** (n - 1)); x = L + 30 + i * bw
        d.rectangle((x, Bb - h, x + bw * 0.72, Bb - 8), fill=SF if i == n - 1 else INK)
def copier(d):
    d.rounded_rectangle((200, 380, 920, 690), 40, fill=INK); d.rounded_rectangle((290, 300, 830, 400), 24, fill=INK)
    d.rectangle((320, 560, 800, 590), fill=WH); d.rounded_rectangle((770, 430, 840, 465), 8, fill=SF)
    d.rectangle((370, 600, 750, 850), fill=WH, outline=INK, width=12); d.rectangle((410, 665, 710, 685), fill=SF)
    for k in range(9):
        d.rounded_rectangle((1170, 250 + k * 64, 1740, 300 + k * 64), 8, fill=WH, outline=INK, width=10)
    d.rounded_rectangle((1130, 238, 1180, 830), 10, fill=INK); d.rectangle((1230, 512, 1650, 530), fill=SF)

ret = "/tmp/lino/ret169.png"
# D · the real retina printed in its own red, then carved on 'back' (the signature move); a carved ring on 'cones'
d = A.sweep(B(1, 2, 3), "D_retina", "SRC-162", ret, at=word("back"), colour=True, why="the real retina printed, then carved: proof, then explanation", exhibit="THE RETINA · PHOTOGRAPH", registered=SRC + "retina_fundus_cdc_phil20465.jpg")
A.mark(d, "ring", [1000, 500], word("cones"), r=220, ry=200)
e1 = A.plate(B(4), "E1_dna", drawn("helix", helix), "DNA as a linocut plate")
e1b = A.plate(B(5), "E1_tiny", drawn("tiny", tiny), "the speck of it, ringed in saffron")
e1b["linoSparse"] = "the point is how small the DNA sample is: a speck on empty paper"
A.say(e1b, "A tiny amount of DNA", word("tiny"), 960, 820, size=88, align="center")
e2 = A.evidence_clip(B(6, 7), "E2_lab", "SRC-166", "public/assets/sources/lab_instrument_strips_pexels31767911.mp4", "a real lab clip, printed in our ink", clip_start=8.5, exhibit="A DNA LAB", sound="roller")
e3 = A.plate(B(8), "E3_copies", drawn("curve", curve), "the doubling as a carved chart", shotType="DAT")
A.say(e3, "Millions", word("millions"), 120, 360, size=120, ink=SAFF)
f = A.plate(B(9, 10), "F_copier", drawn("copier", copier), "the analogy carved", shotType="OBJ")
A.mark(f, "underline", [1230, 560], word("line", 23.5), to=[1650, 560])
g = A.know(B(11, 12), "G_know", "WHAT WE KNOW · WHOSE DNA", [{"text": "Taken from inside the eye", "atSec": 0.5}])
A.sound("set", g["start"] + 0.05)
A.finish({}, len(ROWS), A.shots[-1]["end"])
LIB = os.path.join(HERE, "..", "..", "..", "library")
wav = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_lino_kit_test.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", os.path.join(LIB, "public/episodes/wcl-e02/04_page.mp3"), "-af", f"atrim={T0}:{T1},asetpts=PTS-STARTPTS,afade=t=out:st={T1 - T0 - 0.4}:d=0.4", wav], check=True)
act = {**ACT_HEADER, "finish": {}, "episodeId": "WCL-E02-act04-lino-kit", "note": "Linocut kit test, 7 Dec 2026",
       "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_lino_kit_test.wav", "atSec": 0.0, "tailSec": 0.3, "fadeOutSec": 0.03},
       "music": [], "audio": A.audio(), "beats": A.shots}
json.dump(act, open(os.path.join(LIB, "src", "episodes", "sampler-e02-lino-kit.json"), "w"), indent=1, ensure_ascii=False)
print(A.shots[-1]["end"], "s,", len(A.shots), "shots,", len(act["audio"]), "sound cues")
