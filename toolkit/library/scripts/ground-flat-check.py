#!/usr/bin/env python3
"""Flags frames whose ground reads as plain colour (Sam, 3 Dec 2026: "It still seems like we are using the solid backgrounds").
Measures the frame's outer band (where the ground shows): tonal spread (std of a 96px-wide downscale) and fine texture
(mean |image - blur|). A ground reads as plain when both are low. usage: ground-flat-check.py STILLS_DIR [--spread 9 --texture 2.2]"""
import sys,glob,os
import numpy as np
from PIL import Image, ImageFilter
d=sys.argv[1]; SP=float(sys.argv[sys.argv.index('--spread')+1]) if '--spread' in sys.argv else 9.0
TX=float(sys.argv[sys.argv.index('--texture')+1]) if '--texture' in sys.argv else 2.2
bad=0
for f in sorted(glob.glob(os.path.join(d,'*.jpg'))+glob.glob(os.path.join(d,'*.png'))):
    im=Image.open(f).convert('L').resize((480,270))
    a=np.asarray(im,float); m=np.zeros_like(a,bool); b=40
    m[:b,:]=m[-b:,:]=m[:,:b]=m[:,-b:]=True
    small=np.asarray(im.resize((96,54)),float); ms=np.zeros_like(small,bool); ms[:8,:]=ms[-8:,:]=ms[:,:8]=ms[:,-8:]=True
    spread=small[ms].std(); tex=np.abs(a-np.asarray(im.filter(ImageFilter.GaussianBlur(3)),float))[m].mean()
    flag='PLAIN' if (tex<1.0) or (spread<SP and tex<TX) else 'ok'  # a vignette alone gives spread, not material
    bad+=flag=='PLAIN'; print(f"{flag:5} spread {spread:5.1f} texture {tex:4.2f}  {os.path.basename(f)}")
n=len(sorted(glob.glob(os.path.join(d,'*.jpg'))+glob.glob(os.path.join(d,'*.png')))) or 1
print(f"{bad} plain-ground frames")
# act gate measured on the channels (Sam, 6 Dec 2026 late: "recalibrate on full-size channel frames"): this same check on
# 713 full-size frames of 7 channel videos (REFLIB VX4 VX5 SP3 SP5 PM4 PE4 HT3, scaled to our 480x270 tiles) flags
# 11% pooled, 0-29% by video (Howtown HT3 29%, Search Party SP3 21%). Same-topic colour videos (7 Dec 2026): Vox VX6 Color names 42%,
# Howtown HT6 Dog vision 22% (their dark graphic ground reads plain). PASS up to the pooled 11%, WARN up to one video's 42%.
r=100*bad/n; v='PASS' if r<=11 else 'WARN' if r<=42 else 'FAIL'
print(f"ACT {v}: {bad}/{n} plain ({r:.0f}%; channels pooled 11%, 0-42% by video incl. same-topic Vox Color names)")
sys.exit(1 if v=='FAIL' else 0)
