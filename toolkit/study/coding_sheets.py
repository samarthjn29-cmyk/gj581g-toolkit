#!/usr/bin/env python3
"""Numbered coding sheets for specificity coding: every EVERY-th second of each code, 4x3 grid of 480x270 tiles,
each labelled with its key (CODE_sec). usage: coding_sheets.py REFDIR OUTDIR EVERY CODE [CODE...]"""
import glob, os, sys, json
from PIL import Image, ImageDraw, ImageFont
ref, out, every, codes = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4:]
os.makedirs(out, exist_ok=True)
try: font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 22)
except Exception: font = ImageFont.load_default()
index = {}
for code in codes:
    fs = sorted(glob.glob(f"{ref}/{code}_*.jpg")); keep = []; last = -1e9
    for f in fs:
        t = int(f.rsplit("_", 1)[1][:5])
        if t - last >= every: keep.append((t, f)); last = t
    W, H, cols, rows = 480, 270, 4, 3
    for k in range(0, len(keep), cols * rows):
        g = keep[k:k + cols * rows]; sh = Image.new("RGB", (W * cols, H * rows), "black"); d = ImageDraw.Draw(sh)
        for i, (t, f) in enumerate(g):
            x, y = (i % cols) * W, (i // cols) * H; sh.paste(Image.open(f).resize((W, H)), (x, y))
            lab = f"{code}_{t}"; d.rectangle([x, y, x + 150, y + 28], fill=(0, 0, 0)); d.text((x + 4, y + 2), lab, fill=(255, 230, 0), font=font)
        name = f"{out}/{code}_{k // (cols * rows):02d}.jpg"; sh.save(name, quality=82)
        index[name] = [f"{code}_{t}" for t, _ in g]
json.dump(index, open(f"{out}/index.json", "w"), indent=0)
print(len(index), "sheets")
