#!/usr/bin/env python3
"""Flags sparse frames: small items floating on a big empty ground (Sam's repeated note; 6-channel playbook point 2).
Content = pixels with strong local edges (text, prints, photos, drawings); ground texture is mostly fine-grained and is
suppressed by a 3 px blur first. Measures the height of the box holding 90% of the content and the share of 8x8 cells
that hold content. SPARSE if the content box is under 45% of the height with under 20% of cells, or under 10% of cells hold content. Calibrated on act 2 (3 Dec 2026); a SPARSE frame is a FAIL in preflight.sh (Sam, 3 Dec 2026; channels 7% SPARSE,
CHANNEL_GRAMMAR "Colour, measured"); this docstring said "WARN aid, not a hard gate" until the 3 Dec alignment audit.
usage: frame-fill-check.py DIR_OF_STILLS_OR_TILES"""
import sys,glob,os
import numpy as np
from PIL import Image, ImageFilter
bad=0
for f in sorted(glob.glob(os.path.join(sys.argv[1],'*.jpg'))+glob.glob(os.path.join(sys.argv[1],'*.png'))):
    im=Image.open(f).convert('L').resize((480,270)).filter(ImageFilter.GaussianBlur(1.5))
    a=np.asarray(im,float); gy,gx=np.gradient(a); g=np.hypot(gx,gy)
    mask=g>max(8.0,np.percentile(g,90)*0.6)
    if mask.sum()<50: print(f"SPARSE  box 0%  cells 0%  {os.path.basename(f)}"); bad+=1; continue
    ys=np.where(mask.any(1))[0]; rows=mask.sum(1); c=np.cumsum(rows)/rows.sum()
    y0=np.searchsorted(c,0.05); y1=np.searchsorted(c,0.95); box=(y1-y0)/270
    cells=mask.reshape(270//9,9,480//8,8).any((1,3)).mean()
    flag='SPARSE' if (box<0.45 and cells<0.20) or cells<0.10 else 'ok'; bad+=flag=='SPARSE'
    print(f"{flag:6}  box {box*100:3.0f}%  cells {cells*100:3.0f}%  {os.path.basename(f)}")
n=len(sorted(glob.glob(os.path.join(sys.argv[1],'*.jpg'))+glob.glob(os.path.join(sys.argv[1],'*.png')))) or 1
print(f"{bad} sparse frames")
# act gate measured on the channels (Sam, 6 Dec 2026 late): this check on 713 full-size channel frames at our tile size
# flags 12% pooled, 0-28% by video (Howtown HT3 28%, Search Party SP3 20%); same-topic Vox VX6 Color names 27%, Howtown HT6 14%
# (7 Dec 2026). PASS up to 12%, WARN up to 28%, FAIL above.
r=100*bad/n; v='PASS' if r<=12 else 'WARN' if r<=28 else 'FAIL'
print(f"ACT {v}: {bad}/{n} sparse ({r:.0f}%; channels pooled 12%, 0-28% by video)")
sys.exit(1 if v=='FAIL' else 0)
