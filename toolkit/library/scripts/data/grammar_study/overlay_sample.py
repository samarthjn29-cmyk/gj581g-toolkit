#!/usr/bin/env python3
"""Overlay study (3 Dec 2026): draws the stratified frame sample for "What sits on top" and makes the by-eye coding
sheets. 26 frames per channel (156), talking heads (HOST) excluded, allocated across shot types in proportion to the
channel's own non-host frames (at least one per type it uses), evenly spaced in time inside each type.
Each tile is the full 192x108 cell of the study frame sheet (the frame's whole height, so text heights are a share of
the real frame), upscaled 3x, with a ruler at its left: minor tick every 1% of frame height, long tick every 5%.
usage: overlay_sample.py OUT_DIR   -> OUT_DIR/sample.csv, OUT_DIR/sheet_NN.png"""
import csv, glob, os, sys, collections
from PIL import Image, ImageDraw
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.abspath(os.path.join(HERE, "..", "..", ".."))
sys.path.insert(0, os.path.join(LIB, "scripts"))
OUT = sys.argv[1] if len(sys.argv) > 1 else "/tmp/ovl"; os.makedirs(OUT, exist_ok=True)
D = "/mnt/user-data/uploads/Downloads/"
SHEETS = {'PM1': [(0, 'JHsound_PM1b_0'), (960, 'JHsound_PM1b_960')], 'PM2': [(0, 'JHsound_PM2b_0'), (560, 'JHsound_PM2_560')],
          'SP1': [(0, 'JHsound_SP1b_0'), (448, 'JHsound_SP1_448')], 'SP2': [(0, 'JHsound_SP2_0'), (1029, 'JHsound_SP2_1029')],
          'PE1': [(0, 'JHsound_PE1_0')], 'PE2': [(496, 'JHsound_PE2_496'), (957, 'JHsound_PE2_957')],
          'HT1': [(0, 'JHsound_HT1_0')], 'HT2': [(366, 'JHsound_HT2_366'), (702, 'JHsound_HT2_702')],
          'JHn': [(0, 'JHsound_nukes_0')], 'JHs': [(650, 'JHsound_swiss_650')], 'JHo': [(840, 'JHsound_ocean_840')],
          'VX': [(0, '/tmp/MS_VX_0_s'), (160, '/tmp/MS_VX_160_s'), (266, '/tmp/MS_VX_266_s'), (439, '/tmp/MS_VX_439_s')]}
PER = 26
rows = [r for r in csv.DictReader(open(os.path.join(LIB, "scripts", "data", "channel_frames_2026-12-03.csv"))) if r["shot_type"] != "HOST"]
by = collections.defaultdict(list)
for r in rows: by[r["channel"]].append(r)
pick = []
for ch, rs in sorted(by.items()):
    c = collections.Counter(r["shot_type"] for r in rs)
    alloc = {s: 1 for s in c}
    while sum(alloc.values()) < PER:  # largest remainder on proportional share
        s = max(c, key=lambda s: (c[s] * PER / len(rs) - alloc[s]) if alloc[s] < c[s] else -99)
        alloc[s] += 1
    for s, k in alloc.items():
        cand = sorted([r for r in rs if r["shot_type"] == s], key=lambda r: (r["video_code"], float(r["t_sec"])))
        idx = sorted({round(i * (len(cand) - 1) / max(1, k - 1)) if k > 1 else len(cand) // 2 for i in range(k)})
        pick += [cand[i] for i in idx]
cache = {}
def tile(r):
    v, t = r["video_code"], int(float(r["t_sec"]))
    t0, name = [s for s in SHEETS[v] if s[0] <= t][-1]
    p = name + ".jpg" if name.startswith("/") else D + name + "_frames.jpg"
    im = cache.setdefault(p, Image.open(p).convert("RGB"))
    k = (t - t0) // 2; rr, c = divmod(k, 10)
    return im.crop((c * 192, rr * 108, c * 192 + 192, rr * 108 + 108))
with open(os.path.join(OUT, "sample.csv"), "w", newline="") as f:
    w = csv.writer(f); w.writerow(["id", "channel", "video_code", "video", "t_sec", "shot_type", "ground"])
    for i, r in enumerate(pick): w.writerow([f"O{i:03d}", r["channel"], r["video_code"], r["video"], r["t_sec"], r["shot_type"], r["ground"]])
S, RW, COLS, ROWS = 3, 40, 2, 4
for n0 in range(0, len(pick), COLS * ROWS):
    sh = Image.new("RGB", (COLS * (192 * S + RW + 10), ROWS * (108 * S + 26)), (40, 40, 40)); d = ImageDraw.Draw(sh)
    for j, r in enumerate(pick[n0:n0 + COLS * ROWS]):
        cx, cy = (j % COLS) * (192 * S + RW + 10), (j // COLS) * (108 * S + 26)
        sh.paste(tile(r).resize((192 * S, 108 * S), Image.LANCZOS), (cx + RW, cy + 22))
        H = 108 * S
        for p in range(0, 101):
            y = cy + 22 + H - p * H / 100
            L = 30 if p % 10 == 0 else 20 if p % 5 == 0 else 8
            d.line((cx + RW - L, y, cx + RW - 1, y), fill=(255, 255, 0) if p % 5 == 0 else (160, 160, 160))
        d.text((cx + 2, cy + 4), f"O{n0 + j:03d} {r['video_code']} t={r['t_sec']} {r['shot_type']}/{r['ground']}", fill=(255, 255, 255))
    sh.save(os.path.join(OUT, f"sheet_{n0 // (COLS * ROWS):02d}.png"))
print(len(pick), "frames;", collections.Counter(r["channel"] for r in pick))
