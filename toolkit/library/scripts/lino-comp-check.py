"""LC checks from styles/LINOCUT_COMPOSITION_STUDY_2026-12-08.md (33 relief prints, 8 Dec 2026).
usage: lino_comp_check.py FRAME.png [FRAME.png ...] [--sparse=a.png,b.png] [--reverse=c.png]
Runs on look-sheet frames of MADE picture shots (not real pages/photos, not text cards)."""
import sys, numpy as np
from PIL import Image
from scipy import ndimage as nd
BANDS=dict(empty_max=0.25, solid_min=0.12, solid_max=0.60)
def otsu(g):
    h,_=np.histogram(g,256,(0,1)); p=h/h.sum(); w=np.cumsum(p); m=np.cumsum(p*np.arange(256))
    return np.argmax((m[-1]*w-m)**2/(w*(1-w)+1e-9))/255
def measure(p):
    im=Image.open(p).convert("RGB"); im.thumbnail((900,900)); a=np.asarray(im)/255.; H,W,_=a.shape; a=a[int(H*.02):int(H*.98),int(W*.02):int(W*.98)]; H,W,_=a.shape
    g=a@[.299,.587,.114]; ink=g<min(otsu(g),0.62); solid=nd.binary_opening(ink,iterations=3)
    cells=ink[:H//10*10,:W//10*10].reshape(10,H//10,10,W//10).mean((1,3))
    ys,xs=np.nonzero(solid) if solid.any() else (np.array([H/2]),np.array([W/2]))
    b=max(3,int(min(H,W)*.03)); strips=[ink[:b].mean(),ink[-b:].mean(),ink[:,:b].mean(),ink[:,-b:].mean()]
    return dict(empty=(cells<.04).mean(), solid=solid.mean(), cy=ys.mean()/H, bleed=sum(s>.15 for s in strips))
args=[x for x in sys.argv[1:] if not x.startswith("--")]
flag=lambda n: set(sum([x.split("=",1)[1].split(",") for x in sys.argv[1:] if x.startswith(f"--{n}=")],[]))
sparse,reverse=flag("sparse"),flag("reverse")
fails=0; bleeds=0
for p in args:
    m=measure(p); issues=[]
    if m["empty"]>BANDS["empty_max"] and p.split("/")[-1] not in sparse: issues.append(f"LC1 FILL empty {m['empty']:.0%} > 25%")
    if m["solid"]<BANDS["solid_min"]: issues.append(f"LC4 DARK solid {m['solid']:.0%} < 12%")
    if m["solid"]>BANDS["solid_max"] and p.split("/")[-1] not in reverse: issues.append(f"LC4 DARK solid {m['solid']:.0%} > 60% (fine only on a reverse shot)")
    bleeds+=m["bleed"]>=2; fails+=bool(issues)
    print(("FAIL " if issues else "PASS ")+p.split("/")[-1], "; ".join(issues))
n=len(args)
print(f"\nLC3 CROP: {bleeds}/{n} frames cut by 2+ edges (target: half of made scene shots; prints 51%)")
print(f"SUMMARY: {n-fails}/{n} pass LC1+LC4")
sys.exit(1 if fails else 0)
