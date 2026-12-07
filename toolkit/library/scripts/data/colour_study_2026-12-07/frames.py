"""Colour study test frames: 6 frames x 3 palettes through the toolkit's linocut press (study code, not production)."""
import sys, json, subprocess, os, numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage as ndi
TK="/home/claude/gj581g-toolkit/toolkit"; PRESS=f"{TK}/library/scripts/assets/linocut.py"; SRC=f"{TK}/library/public/assets/sources"
OUT="/home/claude/study/frames"; W,H=1920,1080
KEY=(30,23,18); SAF=(232,169,42); WHITE=(255,255,255)
PAL={"A":{"L":"#C8392B","M":"#4E8F4A","S":"#2F5DA8","tint":None,"letters":False},
     "B":{"L":"#9D240B","M":"#539164","S":"#154DAE","tint":None,"letters":True},
     "C":{"L":"#9D240B","M":"#539164","S":"#154DAE","tint":"#BBA88C","letters":True}}
rgb=lambda h: tuple(int(h[i:i+2],16) for i in (1,3,5))
F=lambda s,b=False: ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSerif{'-Bold' if b else ''}.ttf",s)
M=lambda s: ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",s)
rng=np.random.default_rng(3)
def press(mode,src,dst,*extra):
    subprocess.run(["python3",PRESS,mode,src,dst,"--w","1920",*extra],check=True,capture_output=True)
def roughmask(m,amt=2.5):
    n=ndi.gaussian_filter(rng.normal(0,1,m.shape),2.0)*amt*3
    d=ndi.distance_transform_edt(m)-ndi.distance_transform_edt(~m)
    return (d+n)>0
def add_block(base,mask,hexc,shift=(3,2),strength=0.9):
    m=roughmask(mask); m=np.roll(m,shift,axis=(0,1))
    c=np.array(rgb(hexc),float)
    keyish=base.mean(2)<70
    sel=m&~keyish
    grain=1+ndi.gaussian_filter(rng.normal(0,0.04,m.shape),1)[...,None]
    out=base.copy(); out[sel]=(out[sel]*(1-strength)+ (c*grain[sel]) *strength)
    # colour under key: multiply
    return out
def plate():
    im=Image.new("RGB",(W,H),WHITE); return im,ImageDraw.Draw(im)
def masks(): return {}
def finish(name,pal,plate_im,blocks,tint_mask=None):
    p=f"{OUT}/_{name}_{pal}_plate.png"; plate_im.save(p); o=f"{OUT}/_{name}_{pal}_flat.png"; press("flat",p,o)
    base=np.asarray(Image.open(o).convert("RGB").resize((W,H)),float)
    P=PAL[pal]
    if P["tint"] and tint_mask is not None: base=add_block(base,tint_mask,P["tint"],shift=(-2,3),strength=0.75)
    for k,m in blocks.items(): base=add_block(base,m,P[k] if k in P else k)
    Image.fromarray(np.clip(base,0,255).astype(np.uint8)).save(f"{OUT}/{name}_{pal}.png")

def cone_shape(d,x,y,h,w,fill):
    d.polygon([(x-w//2,y),(x+w//2,y),(x+w//4,y-h),(x-w//4,y-h)],fill=fill); d.ellipse([x-w//2,y-w//3,x+w//2,y+w//3],fill=fill)

def mechanism(pal):
    P=PAL[pal]; im,d=plate(); blocks={k:np.zeros((H,W),bool) for k in "LMS"}
    tint=np.zeros((H,W),bool); tint[640:900,80:1840]=True
    d.text((110,90),"Three kinds of cone",font=F(64,True),fill=KEY)
    seq="LMLLMSLMLMLS"; x0=210
    for i,c in enumerate(seq):
        x=x0+i*135; y=780; h=330 if c!="S" else 270
        m=Image.new("L",(W,H),0); md=ImageDraw.Draw(m); cone_shape(md,x,y,h,82,255); mm=np.asarray(m)>0
        blocks[c]|=mm
        # key outline of each cone (carved edge)
        cone_shape(d,x,y,h,92,KEY); cone_shape(d,x,y,h,74,WHITE)
        if P["letters"]: d.text((x-16,y-150),c,font=M(40),fill=KEY)
    d.rectangle([80,840,1840,852],fill=KEY)
    # saffron ring around one M cone
    x=x0+4*135; d.ellipse([x-95,780-380,x+95,780+60],outline=SAF,width=12)
    d.text((110,950),"RETINA (DRAWN)",font=M(30),fill=KEY)
    finish("1_mechanism",pal,im,blocks,tint)

def chart(pal):
    P=PAL[pal]; im,d=plate(); dat=json.load(open(f"{TK}/library/public/assets/data/ss2000_cone_fundamentals.json"))
    nm=np.array(dat["nm"],float); X=lambda v: 200+(v-390)/(720-390)*1560; Y=lambda v: 900-v*640
    tint=np.zeros((H,W),bool); tint[240:900,200:1760]=True
    d.text((110,70),"How strongly each cone answers",font=F(56,True),fill=KEY)
    d.line([(200,900),(1760,900)],fill=KEY,width=6); d.line([(200,900),(200,240)],fill=KEY,width=6)
    for v in (400,500,600,700): d.text((X(v)-40,920),f"{v} nm",font=M(28),fill=KEY)
    blocks={}
    for c in "LMS":
        y=np.array(dat[c],float); pts=[(X(a),Y(b)) for a,b in zip(nm,y)]
        m=Image.new("L",(W,H),0); ImageDraw.Draw(m).line(pts,fill=255,width=16,joint="curve"); blocks[c]=np.asarray(m)>0
        pk=nm[np.argmax(y)]
        if P["letters"]: d.text((X(pk)-14,Y(1)-70),c,font=M(44),fill=KEY)
    d.line([(X(543),240),(X(543),900)],fill=SAF,width=10)
    d.text((X(543)+16,250),"543 nm",font=M(30),fill=KEY)
    d.text((110,990),"STOCKMAN & SHARPE 2000",font=M(26),fill=KEY)
    finish("2_chart",pal,im,blocks,tint)

def listing(pal):
    P=PAL[pal]; im,d=plate(); blocks={k:np.zeros((H,W),bool) for k in "LMS"}
    tint=np.zeros((H,W),bool); tint[150:930,120:1800]=True
    d.text((200,200),"WHAT WE KNOW",font=M(40),fill=KEY)
    lines=[("L","Long-wave cones answer most to reds"),("M","Dalton had no middle-wave cones"),("S","Short-wave cones are few")]
    for i,(c,t) in enumerate(lines):
        y=330+i*190
        r=np.zeros((H,W),bool); r[y:y+90,200:290]=True; blocks[c]|=r
        d.rectangle([196,y-4,294,y+94],outline=KEY,width=6)
        if P["letters"]: d.text((228,y+18),c,font=M(46),fill=KEY)
        d.text((340,y+8),t,font=F(60),fill=KEY)
        if i==1: d.line([(340,y+100),(1450,y+100)],fill=SAF,width=14)
    finish("3_list",pal,im,blocks,tint)

def photo_frames():
    # real evidence: identical for every palette (own colours / key ink); saffron mark only
    press("ink",f"{SRC}/geranium_stang.jpg",f"{OUT}/_ger.png","--colour")
    press("ink",f"{SRC}/manchester_plan_1794.jpg",f"{OUT}/_map.png")
    press("carve",f"{SRC}/dalton_turner1834.jpg",f"{OUT}/_dal.png")
    for src,name,mark in [("_ger","4_photo",("ring",(980,560,260))),("_map","5_map",("ring",(1010,520,150))),("_dal","6_person",None)]:
        im=Image.open(f"{OUT}/{src}.png").convert("RGB")
        im=im.resize((W,int(im.height*W/im.width))) if src!="_dal" else im.resize((int(im.width*H/im.height),H))
        can=Image.open(f"{OUT}/_ger.png").convert("RGB") if False else None
        bg=Image.new("RGB",(W,H),(239,230,210))
        if src=="_dal":
            bg.paste(im,(160,0)); d=ImageDraw.Draw(bg); d.text((1080,420),"John Dalton",font=F(80,True),fill=KEY)
            d.line([(1080,530),(1560,530)],fill=SAF,width=14); d.text((1080,580),"PORTRAIT, 1834",font=M(30),fill=KEY)
        else:
            bg.paste(im,(0,(H-im.height)//2)); d=ImageDraw.Draw(bg); x,y,r=mark[1]
            d.ellipse([x-r,y-r,x+r,y+r],outline=SAF,width=14)
        bg.save(f"{OUT}/{name}.png")

if __name__=="__main__":
    for p in "ABC": mechanism(p); chart(p); listing(p)
    photo_frames()
