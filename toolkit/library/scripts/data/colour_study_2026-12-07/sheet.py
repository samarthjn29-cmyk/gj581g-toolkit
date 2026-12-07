import sys, json, numpy as np; sys.path.insert(0,"scripts"); from cvd import *
from PIL import Image, ImageDraw, ImageFont
import warnings; warnings.filterwarnings("ignore")
sys.argv=["x"]; import importlib.util
spec=importlib.util.spec_from_file_location("fr","scripts/frames.py"); fr=importlib.util.module_from_spec(spec); spec.loader.exec_module(fr)
def simimg(im,k):
    a=np.asarray(im.convert("RGB"),float)/255
    return Image.fromarray((sim(a,k)*255).astype(np.uint8)) if k!="normal" else im.convert("RGB")
res={}
for pal in "ABC":
    P=fr.PAL[pal]
    for f in ["1_mechanism","2_chart","3_list"]:
        im=Image.open(f"frames/{f}_{pal}.png").convert("RGB").resize((640,360))
        a=np.asarray(im,float)/255; Y=(0.2126*a[...,0]+0.7152*a[...,1]+0.0722*a[...,2])
        r={"luma_spread":round(float(np.percentile(Y,97)-np.percentile(Y,3)),2)}
        for k in SIMS:
            s=np.asarray(simimg(im,k),float)/255; lab_=rgb2lab(s)
            cols={}
            for c in "LMS":
                tgt=lab(sim(hx2rgb(P[c]),k)); dd=deltaE_ciede2000(rgb2lab(sim(a,k) if k!="normal" else a),np.broadcast_to(tgt,lab_.shape)) if False else None
            # region means: pixels printed nearest each ink in normal vision
            labN=rgb2lab(a); near={}
            for c in "LMS":
                dn=deltaE_ciede2000(labN,np.broadcast_to(lab(hx2rgb(P[c])),labN.shape)); near[c]=dn<15
            means={c:lab_[near[c]].mean(0) for c in "LMS" if near[c].sum()>50}
            for x,y in [("L","M"),("M","S"),("L","S")]:
                if x in means and y in means: r[f"{k}_{x}{y}"]=round(float(deltaE_ciede2000(means[x][None],means[y][None])[0]),1)
        res[f"{f}_{pal}"]=r; print(f,pal,r)
json.dump(res,open("frame_measures.json","w"),indent=1)
# comparison sheet: rows A/B/C, cols mechanism x4 visions + chart normal + chart deutan
tw,th=480,270; cols=[("1_mechanism",k) for k in SIMS]+[("2_chart","normal"),("2_chart","deutan")]
sheet=Image.new("RGB",(80+tw*len(cols),60+th*3+10),(250,247,240)); d=ImageDraw.Draw(sheet); fnt=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",22)
for j,(f,k) in enumerate(cols): d.text((90+j*tw,20),f"{f[2:]} · {k}",font=fnt,fill=(30,23,18))
for i,pal in enumerate("ABC"):
    d.text((25,60+i*th+th//2),pal,font=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf",44),fill=(30,23,18))
    for j,(f,k) in enumerate(cols):
        sheet.paste(simimg(Image.open(f"frames/{f}_{pal}.png").resize((tw-8,th-8)),k),(80+j*tw,60+i*th))
sheet.save("palette_comparison.jpg",quality=88)
# all six frames for the recommended palette, plus list frames A/B/C
s2=Image.new("RGB",(tw*3,th*2),(250,247,240))
for n,f in enumerate(["1_mechanism_C","2_chart_C","3_list_C","4_photo","5_map","6_person"]):
    s2.paste(Image.open(f"frames/{f}.png").resize((tw-6,th-6)),((n%3)*tw,(n//3)*th))
s2.save("six_frames_C.jpg",quality=88)
