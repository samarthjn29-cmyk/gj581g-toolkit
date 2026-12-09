# Device repeats across a long capture (9 Dec 2026): count 5 s frames that look like a reference frame
# (16x9 colour thumbnail, mean abs diff under THR), and list when each device appears, in runs.
import json, sys, io, base64
from PIL import Image
def thumb(u): return list(Image.open(io.BytesIO(base64.b64decode(u.split(',',1)[1]))).convert('RGB').resize((16,9)).get_flattened_data())
def dist(a,b): return sum(abs(x-y) for p,q in zip(a,b) for x,y in zip(p,q))/(len(a)*3)
path=sys.argv[1]; refs=json.loads(sys.argv[2]); THR=float(sys.argv[3]) if len(sys.argv)>3 else 22
d=json.load(open(path)); fr=[(t,thumb(u)) for t,u in d['frames']]; byt={t:th for t,th in fr}
for name,ts in refs.items():
    R=[byt[min(byt,key=lambda x:abs(x-t))] for t in ts]
    hits=[t for t,th in fr if min(dist(th,r) for r in R)<THR]
    runs=[];
    for t in hits:
        if runs and t-runs[-1][1]<=10: runs[-1][1]=t
        else: runs.append([t,t])
    print(f"{name}: {len(hits)} frames ({len(hits)/len(fr):.0%}), {len(runs)} returns:", ' '.join(f"{int(a//60)}:{int(a%60):02d}" for a,b in runs))
