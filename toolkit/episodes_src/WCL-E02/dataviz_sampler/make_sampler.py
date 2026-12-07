"""WCL-E02 act 4 data-viz sampler (Sam, 7 Dec 2026: "Can we have better data visualizations and infographics in our
videos? Use different styles to show something."; picked: icon crowd + zoom, numbers over real pictures, annotated real
figure, growth curve + scale). Four segments of act 4's narration (NAR-013), each in one new style, built with VIS-083
DataViz. Scale (the speck beside an everyday object) is left out: the specks' size is not in the fact-checked script.
Run from library/: python3 ../episodes_src/WCL-E02/dataviz_sampler/make_sampler.py"""
import json, os, subprocess, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from six_channel_kit import Act, SRC, CREAM, SAFFRON, FOREST
LIB = os.path.join(HERE, "..", "..", "..", "library")
W = [[t.rstrip(":"), a, b] for t, a, b in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json")))]
SEGS = [("curve", 30.54, 39.26), ("figure", 133.53, 141.07), ("counter", 196.01, 209.50), ("crowd", 209.50, 220.38)]
GAP = 0.6
rows, words, t0, off = [], [], 0.0, {}
for k, (n, a, b) in enumerate(SEGS):
    rows.append([f"SMP-{k + 1:02d}", "S", f"{t0:.2f}", f"{t0 + b - a + (GAP if k < len(SEGS) - 1 else 0):.2f}"])
    off[n] = t0 - a
    words += [[w, x + t0 - a, y + t0 - a] for w, x, y in W if a <= x < b]
    t0 += b - a + GAP
A = Act(rows, words, "SMP")
word = A.word
BLACK = {"kind": "photo", "srcId": "SRC-160", "file": SRC + "made_ground_nearblack.png", "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.0}
GCB = {"of": "act 3 B_yellow (SRC-160)", "why": "the episode's one made-graphic ground for every drawn graphic (look system)"}
# 1 · growth curve: copied the copies
c = A.shot(A.B(1), "S1_curve", "DataViz", lambda r: {"mode": "curve", "steps": 20, "startAtSec": r(word("copied")), "endAtSec": r(word("millions")) + 0.3, "unit": "copies of one stretch of DNA",
           "finalLabel": "Millions", "finalAtSec": r(word("millions"))}, uses=["VIS-083", "SRC-160"], themeId="LOK-009", ground=BLACK, clean=True, callback=GCB)
# 2 · annotated real figure: the real cone map, the green (M) cones ringed
f = A.photo_full(A.B(2), "S2_figure", "SRC-139", SRC + "sabesan2015_plosone_fig2_conemosaics.jpg", [2250, 1537], "FTM",
                 "a real map of one living eye's cones (Sabesan et al. 2015, CC BY): red L, green M, blue S; the green ones ringed", zoom=1.45, focus=(0.5, 1.0), push=0.03, theme=FOREST,
                 callback={"of": "act 3 P_cones", "why": "the one real picture of a living eye's L, M and S cones: here it shows which kind Dalton had none of"})
A.pen(f, "ring", [640, 760], word("two"), r=190, ry=170)
A.say(f, "Green: M cones. Dalton had none.", word("two") + 0.3, 960, 980, size=64, align="center", face="headline")
A.credit(f, "SABESAN ET AL. · PLOS ONE · 2015", x=1800, y=80)
# 3 · numbers over a real picture: the karyotype, the X counted
k = A.shot(A.B(3), "S3_counter", "DataViz", lambda r: {"mode": "counter", "to": 1, "atSec": r(word("men")), "sec": 0.8, "unit": "X chromosome in men", "at": [120, 140], "size": 240, "ink": "#1A1A1B"},
           uses=["VIS-083", "SRC-163"], themeId=FOREST, groundInTheme=True, clean=True,
           ground={"kind": "photo", "srcId": "SRC-163", "file": SRC + "karyotype_male_nhgri_pd.jpg", "size": [3084, 2417], "zoom": 2.0, "focus": [0.9, 0.86], "push": 0.03})
A.pen(k, "ring", [1620, 660], word("x"), r=95, ry=150)
A.say(k, "Women: 2", word("women"), 120, 520, size=110, align="left", face="headline", ink=SAFFRON)
# 4 · icon crowd + zoom: 100 men, 8 lit, drive into the 1
cr = A.shot(A.B(4), "S4_crowd", "DataViz", lambda r: {"mode": "crowd", "total": 100, "cols": 20, "lit": 8, "litAtSec": r(word("eight")), "label": "in 100 men", "labelAtSec": r(word("eight")),
            "focusAtSec": r(word("still")) - 0.6, "focusLabel": "About 1 in 100: Dalton's kind"}, uses=["VIS-083", "SRC-160"], themeId="LOK-009", ground=BLACK, clean=True, callback=GCB)
A.finish({}, len(rows), A.shots[-1]["end"])
# the sampler's narration: the four segments of NAR-013 with 0.6 s between them
mp3 = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_page.mp3")
out = os.path.join(LIB, "public", "episodes", "wcl-e02", "04_dataviz_sampler.wav")
fl = ";".join(f"[0:a]atrim={a}:{b},asetpts=PTS-STARTPTS,apad=pad_dur={GAP if k < 3 else 0}[s{k}]" for k, (_, a, b) in enumerate(SEGS)) + ";" + "".join(f"[s{k}]" for k in range(4)) + "concat=n=4:v=0:a=1[o]"
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", mp3, "-filter_complex", fl, "-map", "[o]", out], check=True)
act = {"finish": {}, "motionBlur": 6, "episodeId": "WCL-E02-dataviz-sampler", "themeId": "LOK-009", "lift": {"id": "LOK-038", "mode": "soft"},
       "note": "Act 4 data-viz sampler, 7 Dec 2026", "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_dataviz_sampler.wav", "atSec": 0.0, "tailSec": 0.5, "fadeOutSec": 0.03},
       "music": [], "audio": [], "beats": A.shots}
act["previewMode"] = True  # a sampler: VIS-083 renders in build mode until Sam picks
json.dump(act, open(os.path.join(LIB, "src", "episodes", "sampler-e02-dataviz.json"), "w"), indent=1, ensure_ascii=False)
print(A.shots[-1]["end"], "s")
