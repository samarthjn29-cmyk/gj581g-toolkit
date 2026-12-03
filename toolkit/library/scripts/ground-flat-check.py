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
print(f"{bad} plain-ground frames")
