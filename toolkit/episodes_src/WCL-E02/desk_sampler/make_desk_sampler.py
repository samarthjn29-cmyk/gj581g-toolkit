"""WCL-E02 act 4 'Evidence Desk' sampler (Sam, 7 Dec 2026: "one signature style of storytelling ... which only our channel do ...
scalable from one video to another"; "Sure go ahead."). One world: a near-black desk from above; real photos, pages and
frames land on it as white-bordered prints; everything we explain is drawn on top in saffron + cream ink; the camera dives
into a print only at the turn; mono-caps exhibit labels, serif words; the 'What we know' list on the desk.
Built from the flat editorial collage sampler (Sam, 7 Dec 2026: "Tell me what kind of single art style would you use";
then "Yes" to a 30 s act 4 sampler). One style for everything: real photographs and footage full frame do the showing; one
flat drawn layer explains (filled shapes, no outlines, no gradients, no textures, no emoji, no engravings); palette
near-black / cream / saffron, cone colours only for cones; headline serif; slides, pops, slow push, hard cuts.
Act 4, 17.41-48.86 s (beats 7-18): D retina photo, E1 DNA drawn flat, E2 the lab clip, E3 the curve, F printer and book
drawn flat, G the saffron list.
Run from library/: python3 ../episodes_src/WCL-E02/desk_sampler/make_desk_sampler.py"""
import json, math, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import Act, SRC, CREAM, SAFFRON, FOREST
LIB = os.path.join(HERE, "..", "..", "..", "library")
T0, T1 = 17.41, 48.86
R = json.load(open(os.path.join(HERE, "..", "gate1_act4", "act4_rows.json")))
ROWS = [[f"FS-{k + 1:02d}", "S", f"{float(r[2]) - T0:.2f}", f"{float(r[3]) - T0:.2f}"] for k, r in enumerate(R[6:18])]
W = [[t.rstrip(":"), a - T0, b - T0] for t, a, b in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json"))) if T0 <= a < T1]
A = Act(ROWS, W, "FS")
B, word = A.B, A.word
A.reserved = {}
INK = "#1A1A1B"
DESK = {"kind": "paper", "tone": "dark", "stock": "desk", "light": {"at": [960, 480], "size": 1250, "strength": 0.45}, "grain": 0.05}
BLACK = DESK   # every shot sits on the one desk
say = lambda d, text, at, x, y, size=64, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", **o})
shapes = lambda d: A.ov(d).setdefault("shapes", [])
rect = lambda x, y, w, h, rr=10: f"M {x + rr} {y} H {x + w - rr} Q {x + w} {y} {x + w} {y + rr} V {y + h - rr} Q {x + w} {y + h} {x + w - rr} {y + h} H {x + rr} Q {x} {y + h} {x} {y + h - rr} V {y + rr} Q {x} {y} {x + rr} {y} Z"
def at(d, t): return round(t - d["start"], 2)
def carrier(beats, sid, why):
    comp, props, ids = A._carrier()
    return A.shot(beats, sid, comp, props, uses=ids, clean=True, themeId="LOK-009", shotType="MEC", shotTypeWhy=why, groundClass="PAPER",
                  groundClassWhy="the Evidence Desk: the one ground of every shot", ground=DESK)
def helix(cx, cy, length, amp, turns, phase, n=80):
    """one strand of a flat double helix as a thick filled ribbon (two offset curves)"""
    pts = [(cx - length / 2 + length * i / n, cy + amp * math.sin(2 * math.pi * turns * i / n + phase)) for i in range(n + 1)]
    return "M " + " L ".join(f"{x:.1f} {y:.1f}" for x, y in pts)

# D · EXHIBIT: the retina lands on the desk as a print, labelled; the saffron ring is ink drawn on the print
RET = ("SRC-162", SRC + "retina_fundus_cdc_phil20465.jpg", [2457, 2005])
def prnt(d, src, w, at_xy, t, tilt, tag=None, crop=None):
    A.need(d, src[0], "VIS-060")
    st = {"srcId": src[0], "file": src[1], "size": src[2], "at": list(at_xy), "w": w, "atSec": at(d, t), "tilt": tilt, "edge": 14}
    if crop: st["crop"] = crop
    if tag: st["tag"] = {"text": tag, "dy": 24}
    A.ov(d).setdefault("stickers", []).append(st)
d = carrier(B(1, 2, 3), "D_retina", "EXHIBIT 1: the real retina photograph lands on the desk as a print")
prnt(d, RET, 980, (960, 520), word("dried") - 0.3, -2.5, tag="EXHIBIT 1 · A LIVING RETINA · CDC", crop=[200, 0, 2057, 2005])
A.pen(d, "ring", [1010, 470], word("cones"), r=200, ry=180)
say(d, "Retina", word("retina"), 120, 120, size=72)

# E1 · DNA drawn flat: a big double helix on 'catch', a speck of it on 'tiny'
e1 = carrier(B(4, 5), "E1_tiny", "DNA as one flat drawn object, big then a speck")
t_big, t_tiny = at(e1, word("catch") - 0.1), at(e1, word("tiny"))
for ph, col in ((0, CREAM), (math.pi, SAFFRON)):
    shapes(e1).append({"d": helix(960, 470, 1300, 150, 2.5, ph), "atSec": t_big, "sec": 0.8, "stroke": col, "width": 34, "untilSec": t_tiny - 0.05})
for i in range(16):
    x = 960 - 650 + 1300 * (i + 0.5) / 16
    y1 = 470 + 150 * math.sin(2 * math.pi * 2.5 * (i + 0.5) / 16); y2 = 470 + 150 * math.sin(2 * math.pi * 2.5 * (i + 0.5) / 16 + math.pi)
    shapes(e1).append({"d": f"M {x:.0f} {min(y1, y2) + 18:.0f} L {x:.0f} {max(y1, y2) - 18:.0f}", "atSec": round(t_big + 0.4, 2), "sec": 0.4, "stroke": "#8C8478", "width": 12, "untilSec": t_tiny - 0.05})
for ph, col in ((0, CREAM), (math.pi, SAFFRON)):
    shapes(e1).append({"d": helix(960, 470, 120, 14, 2.5, ph, n=30), "atSec": t_tiny, "sec": 0.3, "stroke": col, "width": 6})
shapes(e1).append({"d": f"M 840 470 A 120 120 0 1 0 1080 470 A 120 120 0 1 0 840 470 Z", "atSec": round(t_tiny + 0.3, 2), "sec": 0.5, "stroke": SAFFRON, "width": 8})
say(e1, "A tiny amount of DNA", word("tiny"), 960, 800, size=88, align="center")

# E2 · EXHIBIT 2: a frame of today's lab lands as a print, then the camera dives into it (the one dive of the sampler, to show the move)
import subprocess as _sp
FR = os.path.join(LIB, SRC + "lab_instrument_strips_pexels31767911_frame.jpg")
_sp.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "8.5", "-i", os.path.join(LIB, SRC + "lab_instrument_strips_pexels31767911.mp4"), "-frames:v", "1", "-q:v", "2", FR], check=True)
e2a = carrier(B(6), "E2_print", "EXHIBIT 2: a frame of a lab today lands on the desk")
prnt(e2a, ("SRC-166", SRC + "lab_instrument_strips_pexels31767911_frame.jpg", [1920, 1080]), 1100, (960, 520), e2a["start"] + 0.1, 2.0, tag="EXHIBIT 2 · A LAB TODAY")
PIP = ("SRC-166", SRC + "lab_instrument_strips_pexels31767911.mp4", [1920, 1080])
e2 = A.photo_stage(B(7), "E2_lab", *PIP[:2], PIP[2], "inside the print: the clip plays full frame", zoom=1.0, focus=(0.5, 0.5), push=0.0, theme=FOREST,
                   shotType="FTM", shotTypeWhy="present-day footage", groundClass="FTG", groundClassWhy="its own footage")
e2["props"]["worlds"][0].update({"kind": "video", "clipStartSec": 9.8}); e2["ground"].update({"kind": "footage", "clipStartSec": 9.8, "push": 0.0})

# E3 · the curve, flat, area filled
e3 = A.shot(B(8), "E3_copies", "DataViz", lambda r: {"mode": "curve", "area": 0.4, "steps": 20, "startAtSec": r(word("copied")) - 0.2, "endAtSec": r(word("millions")) + 0.3,
            "unit": "copies of one stretch of DNA", "finalLabel": "Millions", "finalAtSec": r(word("millions"))},
            uses=["VIS-083"], themeId="LOK-009", shotType="DAT", shotTypeWhy="growth curve in ink on the desk", groundClass="PAPER", groundClassWhy="the desk", ground=DESK, clean=True)

# F · the photocopier and the very long book, drawn flat
f = carrier(B(9, 10), "F_copier", "the analogy's two objects drawn flat, set down big")
tp, tb = at(f, word("photocopier") - 0.2), at(f, word("book") - 0.6)
for dd, col in ((rect(220, 380, 700, 300, 40), CREAM), (rect(300, 300, 540, 100, 24), "#CFC6B8"), (rect(320, 560, 500, 26, 8), INK), (rect(780, 440, 60, 30, 8), SAFFRON)):
    shapes(f).append({"d": dd, "atSec": tp, "sec": 0.5, "fill": col})
shapes(f).append({"d": rect(380, 600, 380, 230, 6), "atSec": round(tp + 0.7, 2), "sec": 0.6, "fill": "#FFFFFF"})          # the copy sliding out
shapes(f).append({"d": rect(420, 660, 300, 14, 4), "atSec": round(tp + 1.1, 2), "sec": 0.3, "fill": SAFFRON})              # its one line
for k in range(9):                                                                                                        # a very long book: a tall stack of pages
    shapes(f).append({"d": rect(1180, 250 + k * 62, 560, 54, 8), "atSec": round(tb + 0.05 * k, 2), "sec": 0.35, "fill": CREAM if k % 2 else "#E6DCCB"})
shapes(f).append({"d": rect(1150, 240, 40, 570, 10), "atSec": tb, "sec": 0.4, "fill": SAFFRON})
shapes(f).append({"d": rect(1230, 518, 420, 14, 4), "atSec": round(tp + 1.1, 2), "sec": 0.3, "fill": SAFFRON})            # the same line in the book
say(f, "One line of a very long book", word("very", 42.0 - T0), 960, 930, size=64, align="center")

# G · the saffron list (the new 'What we know' board)
g = A.shot(B(11, 12), "G_know", "WhatWeKnow", lambda r: {"title": "WHAT WE KNOW · WHOSE DNA", "style": "board", "newPerReturn": 1, "startSec": -0.6, "lines": [
            {"text": "Taken from inside the eye", "atSec": 0.5}]},
           uses=["VIS-054"], themeId="LOK-009", shotType="TXT", shotTypeWhy="the case list written on the desk", groundClass="PAPER", groundClassWhy="the desk", ground=DESK, clean=True)

A.finish({"E2_lab": ("push", True, {"focus": [960, 520]})}, len(ROWS), A.shots[-1]["end"])
mp3 = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_page.mp3")
out = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_desk_sampler.wav")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-af", f"atrim={T0}:{T1},asetpts=PTS-STARTPTS,afade=t=out:st={T1 - T0 - 0.4}:d=0.4", out], check=True)
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-desk-sampler", "themeId": "LOK-009", "lift": {"id": "LOK-038", "mode": "soft"},
       "note": "Act 4 Evidence Desk sampler, 7 Dec 2026", "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_desk_sampler.wav", "atSec": 0.0, "tailSec": 0.3, "fadeOutSec": 0.03},
       "music": [], "audio": [], "beats": A.shots}
json.dump(act, open(os.path.join(LIB, "src", "episodes", "sampler-e02-desk.json"), "w"), indent=1, ensure_ascii=False)
print(A.shots[-1]["end"], "s,", len(A.shots), "shots")
