#!/usr/bin/env python3
"""Blind panel sheets: each trial is 6 picture frames (S/G/D codes) in a 3x2 grid labelled A-F, five from five
different channel videos and one of ours (OA*), position random. The key stays in answer_key.json (never shown to
the panel). usage: blind_panel.py FINAL_JSON REFDIR OUTDIR N_TRIALS SEED"""
import json, random, sys, os
from PIL import Image, ImageDraw, ImageFont
final, ref, out, n, seed = json.load(open(sys.argv[1])), sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
random.seed(seed); os.makedirs(out, exist_ok=True)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 34)
pic = [k for k, (s, d) in final.items() if s in "SGD"]
ours = [k for k in pic if k.startswith("OA")]; theirs = [k for k in pic if not k.startswith("OA")]
random.shuffle(ours); key = {}
def path(k):
    c, t = k.rsplit("_", 1); return f"{ref}/{c}_{int(t):05d}.jpg"
for i in range(n):
    o = ours[i % len(ours)]; vids = set(); picks = []
    for k in random.sample(theirs, len(theirs)):
        v = k.split("_")[0]
        if v not in vids: vids.add(v); picks.append(k)
        if len(picks) == 5: break
    tiles = picks + [o]; random.shuffle(tiles)
    W, H = 640, 360; sh = Image.new("RGB", (W * 3, H * 2), "black"); d = ImageDraw.Draw(sh)
    for j, k in enumerate(tiles):
        x, y = (j % 3) * W, (j // 3) * H; sh.paste(Image.open(path(k)).convert("RGB").resize((W, H)), (x, y))
        d.rectangle([x, y, x + 46, y + 44], fill=(0, 0, 0)); d.text((x + 10, y + 3), "ABCDEF"[j], fill=(255, 255, 255), font=font)
    sh.save(f"{out}/trial_{i+1:02d}.jpg", quality=85)
    key[f"trial_{i+1:02d}"] = {"odd": "ABCDEF"[tiles.index(o)], "tiles": tiles}
json.dump(key, open(f"{out}/answer_key.json", "w"), indent=1)
print(n, "trials;", len(ours), "of our picture frames,", len(theirs), "channel picture frames")
