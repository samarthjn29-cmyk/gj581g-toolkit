import sys, itertools, numpy as np; sys.path.insert(0,"scripts"); from cvd import *
from skimage.color import lab2rgb
import warnings; warnings.filterwarnings("ignore")
def mk(L,C,h):
    lab_=np.array([L,C*np.cos(np.radians(h)),C*np.sin(np.radians(h))]); rgb=lab2rgb(lab_[None,None,:])[0,0]
    back=rgb2lab(rgb[None,None,:])[0,0]
    if np.abs(back-lab_).max()>2: return None
    return '#%02X%02X%02X'%tuple((rgb*255).round().astype(int))
fixed={"paper":"#EFE6D2","key":"#1E1712","saffron":"#E8A92A"}
# precompute sims of fixed
def labs(h): return {k:lab(sim(hx2rgb(h),k)) for k in SIMS}
F={n:labs(h) for n,h in fixed.items()}
def cands(hues,Ls,Cs):
    out=[]
    for h in hues:
        for L in Ls:
            for C in Cs:
                x=mk(L,C,h)
                if x: out.append((x,labs(x)))
    return out
Lc=cands([28,35,42],range(35,76,5),[45,55,65])
Mc=cands([130,140,150],range(35,81,5),[35,45,55])
Sc=cands([280,290,300],range(25,66,5),[40,50,60])
print(len(Lc),len(Mc),len(Sc))
d=lambda a,b: float(deltaE_ciede2000(a[None],b[None])[0])
best=[]
for (l,ll),(m,ml),(s,sl) in itertools.product(Lc,Mc,Sc):
    worst=999
    for k in SIMS:
        cols=[ll[k],ml[k],sl[k]]
        for a,b in [(0,1),(0,2),(1,2)]: worst=min(worst,d(cols[a],cols[b]))
        if worst<18: break
        for c in cols:
            for f in F.values(): worst=min(worst,d(c,f[k]))
        if worst<18: break
    if worst>=18: best.append((worst,l,m,s))
best.sort(reverse=True); print(len(best))
for b in best[:12]: print(b, [round(lab(hx2rgb(x))[0]) for x in b[1:]])
import json; json.dump(best[:50],open("search_best.json","w"))
