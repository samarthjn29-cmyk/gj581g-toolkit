#!/bin/bash
# WCL-FILM v4 session A: re-download the six new references (SRC-177..182) and remake the Dalton bust + mask.
# Run from toolkit/library. Needs: pip install --break-system-packages "rembg[cpu]"
set -e
S=public/assets/sources; W=https://iiif.wellcomecollection.org/image; Z=full/2400,/0/default.jpg; UA="Mozilla/5.0 (gj581g)"
mkdir -p $S/engr
curl -sfA "$UA" -o $S/wellcome_V0001449_dalton_etching_glass.jpg $W/V0001449/$Z
curl -sfA "$UA" -o $S/engr/wellcome_V0044440_pelargonium_three.jpg $W/V0044440/$Z
curl -sfA "$UA" -o $S/engr/wellcome_V0007819ER_specimen_jars.jpg $W/V0007819ER/$Z
curl -sfA "$UA" -o $S/engr/wellcome_V0008056EB_eye_seven_figures.jpg $W/V0008056EB/$Z
curl -sfA "$UA" -o $S/engr/cma380086_brookshaw_cherries_1812.jpg https://openaccess-cdn.clevelandart.org/2020.168/2020.168_print.jpg
curl -sfA "$UA" -o $S/engr/cma101583_stockings_1790.jpg https://openaccess-cdn.clevelandart.org/1920.314/1920.314_print.jpg
python3 - <<'P'
import numpy as np
from PIL import Image, ImageDraw
from scipy import ndimage as ndi
from rembg import remove, new_session
S='public/assets/sources/'
a=np.asarray(Image.open(S+'wellcome_V0001449_dalton_etching_glass.jpg').convert('RGB')).copy()
bg=a[1000:1100,700:800].reshape(-1,3); rng=np.random.default_rng(1); y0,y1,x0,x1=1120,1482,555,735
a[y0:y1,x0:x1]=bg[rng.integers(0,len(bg),(y1-y0)*(x1-x0))].reshape(y1-y0,x1-x0,3)
im=Image.fromarray(a).crop((470,1060,1760,1960)); im.save(S+'dalton_stephenson_V0001449_bust_noglass.png')
W,H=im.size; rm=np.asarray(remove(im,session=new_session('u2net'),only_mask=True),float)/255>0.5
g=np.asarray(im.convert('L'),float); f=W/600
def P(pts):
    q=Image.new('L',(W,H),0); ImageDraw.Draw(q).polygon([(x*f,y*f) for x,y in pts],fill=255); return np.asarray(q)>0
hp=P([(22,198),(55,194),(122,204),(142,240),(150,300),(172,330),(180,419),(75,419),(64,330),(18,250)])
hand=ndi.binary_opening(ndi.binary_fill_holes(ndi.binary_closing((g<140)&hp,structure=np.ones((23,23)))),structure=np.ones((5,5)))
m=(rm&~P([(185,335),(300,335),(300,419),(185,419)]))|hand
lab,n=ndi.label(m); sz=ndi.sum(m,lab,range(1,n+1)); m=ndi.binary_fill_holes(np.isin(lab,1+np.where(sz>15000)[0]))
Image.fromarray((m*255).astype(np.uint8)).save(S+'dalton_stephenson_V0001449_bust_noglass_mask.png')
print('Dalton bust + mask remade; check the mask on a green preview before use')
P
