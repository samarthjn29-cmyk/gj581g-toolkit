import numpy as np, itertools
from colorspacious import cspace_convert
from skimage.color import rgb2lab, deltaE_ciede2000
def hx2rgb(h): return np.array([int(h[i:i+2],16) for i in (1,3,5)])/255
SIMS={"normal":None,"deutan":"deuteranomaly","protan":"protanomaly","tritan":"tritanomaly"}
def sim(rgb,kind):
    if SIMS[kind] is None: return rgb
    return np.clip(cspace_convert(rgb,{"name":"sRGB1+CVD","cvd_type":SIMS[kind],"severity":100},"sRGB1"),0,1)
def lab(rgb): return rgb2lab(np.asarray(rgb,float).reshape(1,1,3))[0,0]
def table(pal,pairs=None):
    names=list(pal); out={}
    for k in SIMS:
        L={n:lab(sim(hx2rgb(pal[n]),k)) for n in names}
        for a,b in (pairs or itertools.combinations(names,2)):
            out[(k,a,b)]=(float(deltaE_ciede2000(L[a][None],L[b][None])[0]), abs(L[a][0]-L[b][0]))
    return out
