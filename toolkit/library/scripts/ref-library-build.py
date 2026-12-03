#!/usr/bin/env python3
"""Cuts every classified channel frame (scripts/data/channel_frames_*.csv) out of the study frame sheets into
REF_DIR/<video_code>_<t>.jpg, the library reference-pairs.py draws from. Private study material (Sam, 22 Nov 2026):
never in our videos, never shared. A copy lives on G: (Video Reference Library/REF_frames) so a fresh session can
stage it instead of re-capturing.
usage: ref-library-build.py [SHEET_DIR]   (default /mnt/user-data/uploads/Downloads, the staged frame sheets)"""
import os, sys, glob, csv
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "data", "grammar_study"))
D = (sys.argv[1] if len(sys.argv) > 1 else "/mnt/user-data/uploads/Downloads").rstrip("/") + "/"
REF_DIR = os.environ.get("REF_DIR", "/home/claude/reflib"); os.makedirs(REF_DIR, exist_ok=True)
SHEETS = {'PM1': [(0, 'JHsound_PM1b_0'), (960, 'JHsound_PM1b_960')], 'PM2': [(0, 'JHsound_PM2b_0'), (560, 'JHsound_PM2_560')],
          'SP1': [(0, 'JHsound_SP1b_0'), (448, 'JHsound_SP1_448')], 'SP2': [(0, 'JHsound_SP2_0'), (1029, 'JHsound_SP2_1029')],
          'PE1': [(0, 'JHsound_PE1_0')], 'PE2': [(496, 'JHsound_PE2_496'), (957, 'JHsound_PE2_957')],
          'HT1': [(0, 'JHsound_HT1_0')], 'HT2': [(366, 'JHsound_HT2_366'), (702, 'JHsound_HT2_702')],
          'JHn': [(0, 'JHsound_nukes_0')], 'JHs': [(650, 'JHsound_swiss_650')], 'JHo': [(840, 'JHsound_ocean_840')],
          'VX': [(0, '/tmp/MS_VX_0_s'), (160, '/tmp/MS_VX_160_s'), (266, '/tmp/MS_VX_266_s'), (439, '/tmp/MS_VX_439_s')]}
cache, n, miss = {}, 0, set()
for r in csv.DictReader(open(sorted(glob.glob(os.path.join(HERE, "data", "channel_frames_*.csv")))[-1])):
    v, t = r["video_code"], int(float(r["t_sec"]))
    if v not in SHEETS: miss.add(v); continue
    t0, name = [s for s in SHEETS[v] if s[0] <= t][-1]
    p = name + ".jpg" if name.startswith("/") else D + name + "_frames.jpg"
    if not os.path.exists(p): miss.add(p); continue
    im = cache.setdefault(p, Image.open(p).convert("RGB"))
    k = (t - t0) // 2; rr, c = divmod(k, 10)
    im.crop((c * 192, rr * 108 + 24, c * 192 + 192, rr * 108 + 108)).save(os.path.join(REF_DIR, f"{v}_{t:05d}.jpg"), quality=90)
    n += 1
print(f"{n} reference frames in {REF_DIR}" + (f"; missing: {sorted(miss)}" if miss else ""))
