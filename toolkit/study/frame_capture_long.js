// Long-documentary capture (WCL-FILM study, 9 Dec 2026). In the built-in browser on a watch page: paste, then
// window.__cap3(STEP, NAME, WINS) (not awaited); poll window.__F. Muted throughout; one 480x270 JPEG every STEP s over
// the whole video, plus frame-difference series at 0.25 s inside each window [a,b] (fractions of the runtime) to find
// cuts; downloads NAME.json {dur, frames:[[t,dataURL]], cuts:[[a,b,[[t,diff]]]]} to the browser's download folder.
window.__cap3 = async function (STEP, NAME, WINS) {
  const F = window.__F = { n: 0, status: 'start', done: false, err: null, cuts: [] };
  try {
    const p = document.querySelector('#movie_player'); let v;
    for (let i = 0; i < 180; i++) {
      v = document.querySelector('video'); if (v) { v.muted = true; v.volume = 0; }
      if (!p.classList.contains('ad-showing') && v && v.duration > 60) break;
      if (p.classList.contains('ad-showing') && v && v.paused) v.play().catch(() => {});   // 9 Dec: a paused pre-roll never counts down
      const s = document.querySelector('.ytp-skip-ad-button,.ytp-ad-skip-button-modern'); if (s) s.click();
      await new Promise(r => setTimeout(r, 1000));
    }
    v.muted = true; try { p.mute(); p.setPlaybackQualityRange('hd720', 'hd720'); } catch (e) {}
    await v.play().catch(() => {}); await new Promise(r => setTimeout(r, 3000)); v.pause();
    const dur = v.duration; F.dur = dur; F.status = 'sampling';
    const c = document.createElement('canvas'); c.width = 480; c.height = 270; const g = c.getContext('2d');
    const s2 = document.createElement('canvas'); s2.width = 64; s2.height = 36; const g2 = s2.getContext('2d', { willReadFrequently: true });
    const seek = t => new Promise(r => { const h = () => { v.removeEventListener('seeked', h); setTimeout(r, 250); }; v.addEventListener('seeked', h); v.currentTime = t; setTimeout(r, 5000); });
    const out = window.__OUT = [];   // 9 Dec: kept in the page, so a dropped download can be retried from window.__BLOB
    for (let t = 1; t < dur - 1; t += STEP) {
      await seek(t);
      if (p.classList.contains('ad-showing')) { t -= STEP; await new Promise(r => setTimeout(r, 2000)); const s = document.querySelector('.ytp-skip-ad-button,.ytp-ad-skip-button-modern'); if (s) s.click(); continue; }
      g.drawImage(v, 0, 0, 480, 270); out.push([t, c.toDataURL('image/jpeg', 0.7)]); F.n = out.length; F.t = t;
    }
    F.status = 'cuts';
    for (const [a, b] of WINS) {
      let prev = null; const lst = [];
      for (let t = a * dur; t < Math.min(b * dur, dur - 1); t += 0.25) {
        await seek(t); g2.drawImage(v, 0, 0, 64, 36); const d = g2.getImageData(0, 0, 64, 36).data; const gr = new Float32Array(64 * 36);
        for (let i = 0; i < gr.length; i++) gr[i] = (d[4 * i] + d[4 * i + 1] + d[4 * i + 2]) / 3;
        if (prev) { let s = 0; for (let i = 0; i < gr.length; i++) s += Math.abs(gr[i] - prev[i]); lst.push([+t.toFixed(2), +(s / gr.length).toFixed(1)]); }
        prev = gr;
      }
      F.cuts.push([a, b, lst]);
    }
    F.status = 'saving';
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify({ dur, frames: out, cuts: F.cuts })], { type: 'application/json' }));
    window.__BLOB = a.href; a.download = NAME + '.json'; document.body.appendChild(a); a.click(); a.remove(); await new Promise(r => setTimeout(r, 15000));
    F.status = 'done'; F.done = true;
  } catch (e) { F.err = String(e); F.status = 'error'; }
};
