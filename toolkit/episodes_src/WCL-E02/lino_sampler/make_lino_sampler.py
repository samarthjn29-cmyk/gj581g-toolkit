"""WCL-E02 act 4 'linocut + real evidence' sampler (Sam, 7 Dec 2026: "Can't we merge linocut with real evidence?" -> "Do it.").
One paper, one ink set: cream paper, dark ink, saffron. Real evidence is PRINTED in the ink (tone kept, nothing added or
removed: the retina photo, the lab clip); everything we explain is a linocut plate from scripts/assets/linocut.py; the
signature move: a real photo carves itself into its linocut twin (the retina, on 'cones'). Same window as the flat and
Evidence Desk samplers: act 4, 17.41-48.86 s. Assets: lino_sampler/make_assets.py. Run from library/."""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import Act, SRC
LIB = os.path.join(HERE, "..", "..", "..", "library")
T0, T1 = 17.41, 48.86
R = json.load(open(os.path.join(HERE, "..", "gate1_act4", "act4_rows.json")))
ROWS = [[f"LS-{k + 1:02d}", "S", f"{float(r[2]) - T0:.2f}", f"{float(r[3]) - T0:.2f}"] for k, r in enumerate(R[6:18])]
W = [[t.rstrip(":"), a - T0, b - T0] for t, a, b in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json"))) if T0 <= a < T1]
A = Act(ROWS, W, "LS")
B, word = A.B, A.word
A.reserved = {}
L = SRC + "linocut/"
INK, SAFF = "#1E1712", "#E8A92A"
ID = "SRC-167"
plate = lambda f: {"kind": "photo", "srcId": ID, "file": L + f, "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.02}
say = lambda d, text, at, x, y, size=64, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", "ink": INK, "halo": False, "calm": True, **o})
def on_plate(beats, sid, f, why, shotType="MEC"):
    comp, props, ids = A._carrier()
    return A.shot(beats, sid, comp, props, uses=ids + [ID], clean=True, themeId="LOK-009", shotType=shotType, shotTypeWhy=why,
                  groundClass="PAPER", groundClassWhy="the linocut paper: the one ground", ground=plate(f), groundInTheme=True)

# D · the real retina printed in the ink; on 'cones' it carves itself into its linocut twin (the signature move)
d = A.shot(B(1, 2, 3), "D_retina", "LayerStage", {"startSec": -1, "camera": {"pan": 0, "push": 0.03}, "worlds": [
        {"atSec": -1, "srcId": ID, "file": L + "retina_ink.jpg", "size": [1920, 1080], "kind": "image", "zoom": 1.0, "focus": [0.5, 0.5], "light": "none", "why": "the real retina, printed in our ink"},
        {"atSec": round(word("back") - A.BEAT["LS-01"][0], 2), "srcId": ID, "file": L + "retina_carve.jpg", "size": [1920, 1080], "kind": "image", "zoom": 1.0, "focus": [0.5, 0.5],
         "light": "none", "why": "the same photo carved: from proof to explanation"}]},
           uses=["VIS-059", "MOT-016", ID], clean=True, themeId="LOK-009", shotType="FTM", shotTypeWhy="evidence printed, then carved",
           groundClass="FTG", groundClassWhy="its own photograph", ground=plate("retina_ink.jpg"))
A.pen(d, "ring", [1000, 500], word("cones"), r=220, ry=200)

# E1 · DNA: a linocut plate, then the speck of it
e1a = on_plate(B(4), "E1_dna", "helix.jpg", "DNA as a linocut plate")
e1b = on_plate(B(5), "E1_tiny", "helix_tiny.jpg", "the speck of it, ringed in saffron")
say(e1b, "A tiny amount of DNA", word("tiny"), 960, 820, size=88, align="center")

# E2 · the real lab clip, printed in the ink
e2 = A.shot(B(6, 7), "E2_lab", "LayerStage", {"startSec": -1, "camera": {"pan": 0, "push": 0.0}, "worlds": [
        {"atSec": -1, "srcId": ID, "file": L + "lab_ink.mp4", "size": [1920, 1080], "kind": "video", "clipStartSec": 0.0, "zoom": 1.0, "focus": [0.5, 0.5], "light": "none", "why": "a real lab clip, printed in our ink"}]},
            uses=["VIS-059", "MOT-016", ID], clean=True, themeId="LOK-009", shotType="FTM", shotTypeWhy="present-day footage, printed", groundClass="FTG", groundClassWhy="its own footage",
            ground={"kind": "footage", "srcId": ID, "file": L + "lab_ink.mp4", "size": [1920, 1080], "clipStartSec": 0.0, "push": 0.0})

# E3 · the growth curve, carved
e3 = on_plate(B(8), "E3_copies", "curve.jpg", "the doubling as a carved chart", shotType="DAT")
say(e3, "copies of one", word("copied") - 0.1, 120, 200, size=52, lines=["stretch of DNA"])
say(e3, "Millions", word("millions"), 120, 360, size=120, ink=SAFF)

# F · the photocopier and the very long book, carved
f = on_plate(B(9, 10), "F_copier", "copier.jpg", "the analogy carved", shotType="OBJ")
say(f, "One line of a very long book", word("very", 42.0 - T0), 960, 940, size=64, align="center")

# G · the list on the same paper
g = A.shot(B(11, 12), "G_know", "WhatWeKnow", lambda r: {"title": "WHAT WE KNOW · WHOSE DNA", "style": "board", "field": "#EFE6D2", "newPerReturn": 1, "startSec": -0.6,
            "lines": [{"text": "Taken from inside the eye", "atSec": 0.5}]},
           uses=["VIS-054", ID], themeId="LOK-009", shotType="TXT", shotTypeWhy="the case list on the paper", groundClass="PAPER", groundClassWhy="the paper", ground=plate("paper.jpg"), groundInTheme=True, clean=True)

A.finish({"E2_lab": ("dissolve", False, {"durSec": 1.0})}, len(ROWS), A.shots[-1]["end"])
mp3 = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_page.mp3")
out = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_lino_sampler.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-af", f"atrim={T0}:{T1},asetpts=PTS-STARTPTS,afade=t=out:st={T1 - T0 - 0.4}:d=0.4", out], check=True)
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-lino-sampler", "themeId": "LOK-009", "lift": {"id": "LOK-038", "mode": "soft"},
       "note": "Act 4 linocut + real evidence sampler, 7 Dec 2026", "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_lino_sampler.wav", "atSec": 0.0, "tailSec": 0.3, "fadeOutSec": 0.03},
       "music": [], "audio": [], "beats": A.shots}
json.dump(act, open(os.path.join(LIB, "src", "episodes", "sampler-e02-lino.json"), "w"), indent=1, ensure_ascii=False)
print(A.shots[-1]["end"], "s,", len(A.shots), "shots")
