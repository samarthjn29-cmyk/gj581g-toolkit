"""v4 devices proof (8 Dec 2026): parallax room + DALTON holding the carved geranium + the brayer ink swap pink -> sky.
Run from toolkit/library: python3 scripts/assets/v4_devices_demo.py OUT_DIR  (writes stills at 4 moments + an mp4)."""
import os, sys
import numpy as np
from PIL import Image
sys.path.insert(0, os.path.join(os.getcwd(), "scripts", "assets"))
from lino_motion import Scene, SUBJECT_C
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
SRC = "public/assets/sources/"; PAPER = SRC + "linocut/paper.jpg"
PINK, SKY = SUBJECT_C[3], SUBJECT_C[4]
S = Scene(7.0, os.path.join(OUT, "blocks"))
room = S.ground("room", SRC + "engr/met788227_the_breakfast_1813.jpg", crop=(1150, 180, 2200, 770), press_mode="plate")
S.layer(room, 0.33); S.land(room, 0.0, 960, 540, s=1.03, sound=None)
d = S.dalton("dalton", height=820)
S.layer(d, 1.0); S.land(d, 0.2, 1260, 1080 - 410 + 30)
ger = S.figure("ger_key", SRC + "engr/wellcome_V0044440_pelargonium_three.jpg", (956, 1211, 1955, 2592), 300, mode="ink", colour=False)
pink = S.reink(ger, PINK, "ger_pink"); sky = S.reink(ger, SKY, "ger_sky")
hx, hy = S.at_hand(d, 1260, 1080 - 410 + 30)
gx, gy = hx + 20, hy - 120
for p in (pink, sky): S.layer(p, 1.0)
S.colour_in(pink, 1.0, 0.7, gx, gy)
S.ink_swap(pink, sky, 3.6, 0.9)
S.drift(0.0, 6.5, 60)
mp4, ev = S.render(OUT, "v4_devices_demo", PAPER)
print(mp4, ev)
import subprocess
for t in (0.9, 2.5, 4.0, 6.0):
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", str(t), "-i", mp4, "-frames:v", "1", os.path.join(OUT, f"demo_{t:.1f}.jpg")], check=True)
