import sys; sys.path.insert(0,'.')
import numpy as np
from colour_channels import ROWS, VIDEOS, tile
from skimage import color
from PIL import Image
import glob
def m(im):
    a=np.asarray(im.convert('RGB').resize((240,135)))/255.; lab=color.rgb2lab(a); L=lab[...,0]; C=np.hypot(lab[...,1],lab[...,2])
    ls=np.percentile(L,95)-np.percentile(L,5); acc=np.percentile(C,95); sel=C>8
    if sel.sum()>50:
        h=np.arctan2(lab[...,2],lab[...,1])[sel]; R=np.hypot(np.cos(h).mean(),np.sin(h).mean()); hsd=np.degrees(np.sqrt(-2*np.log(max(R,1e-6))))
        hue=int((np.degrees(np.arctan2(np.sin(h).mean(),np.cos(h).mean()))%360)//60)
    else: hsd,hue=0.,None
    mL=L.mean(); band='dark' if mL<35 else 'light' if mL>65 else 'mid'
    fam=f"{band}/{'neutral' if hue is None or C.mean()<6 else hue}"
    return ls,acc,hsd,C.mean(),band,fam
def old(x): ls,acc,hsd,cm=x[:4]; return 'FLAT' if ls<35 else 'ONE-TONE' if (hsd<12 and acc<30 and ls<60) else 'NO-ACCENT' if (acc<25 and ls<70 and cm>=6) else 'ok'
def new(x): ls,acc,hsd,cm=x[:4]; return 'FLAT' if (ls<35 and acc<30) else 'ONE-TONE' if (hsd<12 and acc<30 and ls<60) else 'NO-ACCENT' if (acc<25 and ls<70 and cm>=6) else 'ok'
ch={}
for v,t,s,g,a in ROWS: ch.setdefault(v,[]).append(m(tile(v,t)))
from collections import Counter
for name,f in [('old',old),('new',new)]:
    tot=Counter(); 
    for v,xs in ch.items(): tot.update(f(x) for x in xs)
    print(name,'channels',tot)
# act-level checks per video (sequence)
for v,xs in ch.items():
    bands={x[4] for x in xs}; fams=[x[5] for x in xs]; run=worst=1
    for a,b in zip(fams,fams[1:]): run=run+1 if a==b else 1; worst=max(worst,run)
    acc=np.mean([x[1]>=30 for x in xs])
    print(v, sorted(bands), 'worst run',worst,'accent share %.2f'%acc, 'new dull %.2f'%np.mean([new(x)!='ok' for x in xs]))
# our sheets
def tiles(p):
    im=Image.open(p); W,H=im.size; cw=W//4; out=[]
    for r in range(H//300):
        for c in range(4):
            t=im.crop((c*cw,r*300,c*cw+cw,r*300+270))
            if t.convert('L').getextrema()[1]>20: out.append(t)
    return out
for p in ['/home/claude/toolkit/toolkit/library/qa/WCL-E02-act02/look_sheet_v_before_colour.jpg','/home/claude/toolkit/toolkit/library/qa/WCL-E02-act02/look_sheet.jpg','/home/claude/toolkit/toolkit/library/qa/WCL-E02-act01/look_sheet.jpg']:
    xs=[m(t) for t in tiles(p)]
    print(p.split('/')[-2:], len(xs),'old',Counter(old(x) for x in xs),'new',Counter(new(x) for x in xs), 'acc%.2f'%np.mean([x[1]>=30 for x in xs]))
