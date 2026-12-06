#!/usr/bin/env python3
"""Gate 1 blind panel frames: planned source pictures as 16:9 frames, before anything is built (Sam, 6 Dec 2026: "streamline the process").

  python3 scripts/gate1-panel-frames.py PLAN.tsv OUT_DIR
  python3 scripts/blind-panel-trials.py QA_DIR PANEL_DIR --ours OUT_DIR      then brief a fresh blind judge as at Gate 2

PLAN.tsv: one planned shot per line: file<TAB>zoom<TAB>focus_x<TAB>focus_y<TAB>caption (zoom, focus and caption optional; caption
is the planned words on screen, drawn plain and white as they would sit, so a planned label is judged too). Videos: give a frame
grab. Why: the second Gate 2 panel (WCL-E02 act 3, 6 Dec 2026) found our frames 24 of 24, and every tell it named (boxed tags,
cream engravings, a made wall) was already in the Gate 1 plan; a whole render and preflight cycle was spent finding it out."""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
FONT = os.path.join(os.path.dirname(__file__), "..", "public", "fonts", "archivo-latin-800-normal.woff2")   # TXT-001, the caption face

def frame(path, zoom=1.0, fx=0.5, fy=0.5):
    im = Image.open(path).convert("RGB"); k = max(W / im.width, H / im.height) * zoom
    im = im.resize((round(im.width * k), round(im.height * k)), Image.LANCZOS)
    x0 = min(max(0, round(fx * im.width - W / 2)), im.width - W); y0 = min(max(0, round(fy * im.height - H / 2)), im.height - H)
    return im.crop((x0, y0, x0 + W, y0 + H))

def main(plan, out):
    os.makedirs(out, exist_ok=True)
    try: font = ImageFont.truetype(FONT, 64)
    except OSError: font = ImageFont.load_default()
    for i, line in enumerate(l for l in open(plan) if l.strip() and not l.startswith("#")):
        c = line.rstrip("\n").split("\t") + [""] * 5
        im = frame(c[0], float(c[1] or 1), float(c[2] or 0.5), float(c[3] or 0.5))
        if c[4]:
            d = ImageDraw.Draw(im); w = d.textlength(c[4], font=font)
            d.text(((W - w) / 2, 880), c[4], font=font, fill="white", stroke_width=3, stroke_fill=(0, 0, 0))
        im.save(os.path.join(out, f"plan_{i + 1:02d}.jpg"), quality=90)
    print(f"{i + 1} planned frames in {out}")

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
