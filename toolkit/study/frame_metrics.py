import sys, json, subprocess, numpy as np
def frames(path, N=50):
    d=float(subprocess.run(['ffprobe','-v','error','-show_entries','format=duration','-of','csv=p=0',path],capture_output=True,text=True).stdout)
    out=[]
    for i in range(N):
        t=d*(0.04+0.92*i/(N-1))
        raw=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',path,'-frames:v','1','-vf','scale=192:108','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        if len(raw)<192*108*3: continue
        out.append(np.frombuffer(raw,np.uint8).reshape(108,192,3).astype(float))
    return out
def m(a):
    r,g,b=a[...,0],a[...,1],a[...,2]; L=(0.2126*r+0.7152*g+0.0722*b)/255
    mx=a.max(2); mn=a.min(2); s=np.where(mx>0,(mx-mn)/np.maximum(mx,1),0); V=mx/255
    rg=r-g; yb=0.5*(r+g)-b
    M=np.sqrt(rg.std()**2+yb.std()**2)+0.3*np.sqrt(rg.mean()**2+yb.mean()**2)
    return [L.mean(),L.std(),(L<0.12).mean(),(L>0.85).mean(),M,s.mean(),np.quantile(s,0.95),((s>0.6)&(V>0.5)).mean(),((s>0.5)&(V>0.85)).mean()]
cols=['meanL','contrast','dark','bright','colourful','sat','sat95','vivid','glow']
res={}
for p in sys.argv[1:]:
    A=np.array([m(f) for f in frames(p)])
    o={c:[round(float(np.median(A[:,i])),3),round(float(A[:,i].mean()),3)] for i,c in enumerate(cols)}
    o['darkFrames']=round(float((A[:,0]<0.3).mean()),2); o['vividFrames']=round(float((A[:,7]>0.05).mean()),2); o['glowFrames']=round(float((A[:,8]>0.02).mean()),2)
    res[p.split('/')[-1]]=o; print(p.split('/')[-1], json.dumps(o))
