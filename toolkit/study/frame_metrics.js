window.__metrics2=async function(N){
  const v=document.querySelector('video'); v.muted=true; v.pause();
  const p=document.querySelector('#movie_player');
  if(p.classList.contains('ad-showing')) return 'ad';
  const W=192,H=108,c=document.createElement('canvas'); c.width=W;c.height=H; const g=c.getContext('2d',{willReadFrequently:true});
  const seek=(t)=>new Promise(r=>{const h=()=>{v.removeEventListener('seeked',h); setTimeout(r,250);}; v.addEventListener('seeked',h); v.currentTime=t; setTimeout(r,5000);});
  const D=v.duration, out=[];
  for(let i=0;i<N;i++){ const t=D*(0.04+0.92*i/(N-1)); await seek(t); if(p.classList.contains('ad-showing')) continue;
    g.drawImage(v,0,0,W,H); const d=g.getImageData(0,0,W,H).data; const n=W*H;
    let sL=0,sL2=0,dark=0,bright=0,vivid=0,glow=0,sRG=0,sRG2=0,sYB=0,sYB2=0,sS=0; const S=[];
    for(let k=0;k<n;k++){const r=d[4*k],gg=d[4*k+1],b=d[4*k+2]; const L=(0.2126*r+0.7152*gg+0.0722*b)/255;
      sL+=L;sL2+=L*L; if(L<0.12)dark++; if(L>0.85)bright++;
      const mx=Math.max(r,gg,b),mn=Math.min(r,gg,b); const s=mx?(mx-mn)/mx:0, V=mx/255; sS+=s; S.push(s);
      if(s>0.6&&V>0.5)vivid++; if(s>0.5&&V>0.85)glow++;
      const rg=r-gg, yb=0.5*(r+gg)-b; sRG+=rg;sRG2+=rg*rg;sYB+=yb;sYB2+=yb*yb;}
    const mL=sL/n, sdL=Math.sqrt(Math.max(0,sL2/n-mL*mL)); const mrg=sRG/n,myb=sYB/n; const sdrg=Math.sqrt(Math.max(0,sRG2/n-mrg*mrg)), sdyb=Math.sqrt(Math.max(0,sYB2/n-myb*myb));
    const M=Math.sqrt(sdrg*sdrg+sdyb*sdyb)+0.3*Math.sqrt(mrg*mrg+myb*myb); S.sort((a,b)=>a-b);
    out.push([+t.toFixed(1),+mL.toFixed(3),+sdL.toFixed(3),+(dark/n).toFixed(3),+(bright/n).toFixed(3),+M.toFixed(1),+(sS/n).toFixed(3),+S[Math.floor(n*0.95)].toFixed(3),+(vivid/n).toFixed(4),+(glow/n).toFixed(4)]);
  }
  return JSON.stringify(out);
};
'ok'
