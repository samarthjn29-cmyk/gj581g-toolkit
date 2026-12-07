import json, numpy as np
from PIL import Image
from skimage.color import rgb2lab, deltaE_ciede2000
from sklearn.cluster import KMeans
sel=json.load(open("selection.json")); rows=[]
for x in sel:
    im=np.asarray(Image.open(x["file"]).convert("RGB"),float)/255
    h,w=im.shape[:2]; m=int(min(h,w)*0.04); im=im[m:h-m,m:w-m]
    lab=rgb2lab(im); P=lab.reshape(-1,3); rng=np.random.default_rng(0)
    S=P[rng.choice(len(P),min(20000,len(P)),replace=False)]
    km=KMeans(10,n_init=4,random_state=0).fit(S); C=km.cluster_centers_; share=np.bincount(km.labels_,minlength=10)/len(S)
    # merge near clusters (printed ink = flat colour)
    groups=[];
    for i in np.argsort(-share):
        for g in groups:
            if deltaE_ciede2000(C[i][None],C[g[0]][None])[0]<14: g.append(i);break
        else: groups.append([i])
    inks=[]
    for g in groups:
        s=share[g].sum(); c=(C[g]*share[g][:,None]).sum(0)/s; inks.append((s,c))
    inks=[i for i in inks if i[0]>=0.02]; inks.sort(key=lambda t:-t[0])
    chroma=lambda c: float(np.hypot(c[1],c[2]))
    paper=max([i for i in inks if i[1][0]>62] or inks,key=lambda t:t[0]-0.01*chroma(t[1]))
    key=min(inks,key=lambda t:t[1][0])
    others=[i for i in inks if i is not paper and i is not key]
    acc=max(others,key=lambda t:chroma(t[1])) if others else None
    L=lab[...,0]; Cc=np.hypot(lab[...,1],lab[...,2])
    dark=(L<35).mean(); light=(L>70).mean(); mid=1-dark-light
    # accent location: pixels near the accent colour
    loc=None; accshare=0
    if acc is not None:
        d=deltaE_ciede2000(lab,np.broadcast_to(acc[1],lab.shape)); mk=d<12; accshare=mk.mean()
        if mk.any():
            yy,xx=np.nonzero(mk); loc=(round(xx.mean()/mk.shape[1],2),round(yy.mean()/mk.shape[0],2))
    hues=np.degrees(np.arctan2(lab[...,2],lab[...,1]))[Cc>20]%360
    fam=0
    if hues.size: hist=np.histogram(hues,bins=12,range=(0,360))[0]/L.size; fam=int((hist>0.03).sum())
    hx=lambda c: '#%02X%02X%02X'%tuple((np.clip(__import__("skimage.color",fromlist=["lab2rgb"]).lab2rgb(c[None,None,:])[0,0],0,1)*255).round().astype(int))
    rows.append(dict(group=x["group"],title=x["title"],date=x["date_display"],medium=x["medium_display"],id=x["id"],
      inks=len(inks),paper=hx(paper[1]),paper_share=round(paper[0],2),key=hx(key[1]),key_L=round(key[1][0]),key_share=round(key[0],2),
      accent=hx(acc[1]) if acc else None,accent_share=round(accshare,3),accent_chroma=round(chroma(acc[1])) if acc else 0,accent_xy=loc,
      dark=round(dark,2),mid=round(mid,2),light=round(light,2),chromatic=round((Cc>25).mean(),2),hue_families=fam,
      palette=[(hx(c),round(s,2)) for s,c in inks]))
json.dump(rows,open("print_measures.json","w"),indent=1)
import statistics as st
for r in rows: print(f"{r['group'][:10]:10} {r['title'][:26]:26} inks{r['inks']:2} dark{r['dark']:.2f} mid{r['mid']:.2f} light{r['light']:.2f} acc{r['accent_share']:.3f} C{r['accent_chroma']:3} at{r['accent_xy']} hueFam{r['hue_families']} chrom{r['chromatic']}")
for k in ["inks","dark","mid","light","accent_share","hue_families","chromatic"]:
    v=[r[k] for r in rows]; print(k,"median",st.median(v),"range",min(v),max(v))
