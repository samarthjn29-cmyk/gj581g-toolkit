"""Assets for the linocut + real evidence sampler (7 Dec 2026). Run from library/."""
import math, os, subprocess
from PIL import Image, ImageDraw, ImageFont
S = "public/assets/sources/"; O = S + "linocut/"
os.makedirs(O, exist_ok=True)
INK, SAFF, WHITE = (30, 23, 18), (232, 169, 42), (255, 255, 255)
run = lambda *a: subprocess.run(["python3", "scripts/assets/linocut.py", *a], check=True)
run("paper", O + "paper.jpg")
# retina: one 16:9 crop, printed in ink (evidence) and carved (the drawing it becomes)
im = Image.open(S + "retina_fundus_cdc_phil20465.jpg").convert("RGB")
s = 1920 / im.width; im = im.resize((1920, round(im.height * s)), Image.LANCZOS)
y0 = int((im.height - 1080) * 0.48); im.crop((0, y0, 1920, y0 + 1080)).save("/tmp/ret169.png")
run("ink", "/tmp/ret169.png", O + "retina_ink.jpg"); run("carve", "/tmp/ret169.png", O + "retina_carve.jpg")
def plate(draw_fn, name):
    c = Image.new("RGB", (1920, 1080), WHITE); draw_fn(ImageDraw.Draw(c)); c.save("/tmp/" + name + ".png")
    run("flat", "/tmp/" + name + ".png", O + name + ".jpg")
def helix(d):
    for ph, col in ((0, INK), (math.pi, SAFF)):
        pts = [(310 + 1300 * i / 200, 540 + 170 * math.sin(2 * math.pi * 2.5 * i / 200 + ph)) for i in range(201)]
        d.line(pts, fill=col, width=46, joint="curve")
    for i in range(16):
        x = 310 + 1300 * (i + 0.5) / 16; a = 2 * math.pi * 2.5 * (i + 0.5) / 16
        y1, y2 = 540 + 170 * math.sin(a), 540 + 170 * math.sin(a + math.pi)
        d.line([(x, min(y1, y2) + 26), (x, max(y1, y2) - 26)], fill=INK, width=16)
plate(helix, "helix")
def copier(d):
    d.rounded_rectangle((200, 380, 920, 690), 40, fill=INK); d.rounded_rectangle((290, 300, 830, 400), 24, fill=INK)
    d.rectangle((320, 560, 800, 590), fill=WHITE); d.rounded_rectangle((770, 430, 840, 465), 8, fill=SAFF)
    d.rectangle((370, 600, 750, 850), fill=WHITE, outline=INK, width=10); d.rectangle((410, 665, 710, 685), fill=SAFF)
    for k in range(9):
        d.rounded_rectangle((1170, 250 + k * 64, 1740, 300 + k * 64), 8, fill=WHITE, outline=INK, width=9)
    d.rounded_rectangle((1130, 238, 1180, 830), 10, fill=INK)
    d.rectangle((1230, 512, 1650, 530), fill=SAFF)
plate(copier, "copier")
def curve(d):
    L, R, T, B = 620, 1720, 150, 900
    d.line([(L, T), (L, B), (R, B)], fill=INK, width=10)
    pts = [(L + (R - L) * i / 100, B - (B - T) * (2 ** (20 * i / 100) / 2 ** 20)) for i in range(101)]
    d.polygon(pts + [(R, B), (L, B)], fill=SAFF); d.line(pts, fill=INK, width=14)
plate(curve, "curve")
# the lab clip, printed in ink (a real clip: duotone through the ink on the paper, nothing added or removed)
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "8.5", "-t", "6", "-i", S + "lab_instrument_strips_pexels31767911.mp4", "-i", O + "paper.jpg", "-filter_complex",
    "[0]format=gray,format=gbrp,lutrgb=r='30+val*209/255':g='23+val*207/255':b='18+val*192/255'[d];[1]scale=1920:1080,format=gbrp,loop=-1:1[p];[d][p]blend=all_mode=multiply:all_opacity=0.35:shortest=1,format=yuv420p",
    "-an", "-c:v", "libx264", "-crf", "18", "-preset", "veryfast", O + "lab_ink.mp4"], check=True)
print("ok")
