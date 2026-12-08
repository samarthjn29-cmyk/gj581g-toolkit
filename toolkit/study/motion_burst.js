// Motion study capture (linocut motion study, 8 Dec 2026). Picture only, muted throughout.
// In the built-in browser on a watch page: paste, then window.__mb(NAME, {sheetStep:1, bursts:[0.2,0.5,0.8], burstSec:4}) (not awaited); poll window.__M.
// 1) a frame every sheetStep s (480x270 JPEG q0.7); 2) bursts: every presented frame for burstSec s, played muted at 0.25x
//    (requestVideoFrameCallback gives each frame's mediaTime), 480x270 JPEG q0.8; for boil rate (ones/twos/threes),
//    share of the frame moving, and how one print gives way to the next. Downloads NAME.json to Downloads when done.
window.__mb = async function (NAME, o) {
  o = Object.assign({ sheetStep: 1, bursts: [0.2, 0.5, 0.8], burstSec: 4 }, o || {});
  const M = window.__M = { status: 'start', n: 0, done: false, err: null };
  try {
    const p = document.querySelector('#movie_player');
    let v = document.querySelector('video');
    for (let i = 0; i < 120; i++) {
      v = document.querySelector('video'); if (v) v.muted = true;
      if (p && !p.classList.contains('ad-showing') && v && v.duration > 3) break;
      const s = document.querySelector('.ytp-skip-ad-button,.ytp-ad-skip-button-modern'); if (s) s.click();
      await new Promise(r => setTimeout(r, 1000));
    }
    v.muted = true; try { p.mute(); p.setPlaybackQualityRange('hd1080', 'hd1080'); } catch (e) {}
    await v.play().catch(() => {}); await new Promise(r => setTimeout(r, 3000)); v.pause();
    const dur = v.duration; M.dur = dur;
    const c = document.createElement('canvas'); c.width = 480; c.height = 270; const g = c.getContext('2d');
    const seek = t => new Promise(r => { const h = () => { v.removeEventListener('seeked', h); setTimeout(r, 300); }; v.addEventListener('seeked', h); v.currentTime = t; setTimeout(r, 5000); });
    const sheet = []; M.status = 'sheet';
    for (let t = 0.5; t < dur - 0.3; t += o.sheetStep) { await seek(t); g.drawImage(v, 0, 0, 480, 270); sheet.push([+t.toFixed(2), c.toDataURL('image/jpeg', 0.7)]); M.n = sheet.length; }
    const bursts = []; M.status = 'bursts';
    for (const f of o.bursts) {
      const t0 = Math.max(0.2, Math.min(dur - o.burstSec - 0.3, dur * f)); await seek(t0);
      const fr = []; let stop = false;
      const cb = (now, md) => { if (stop) return; g.drawImage(v, 0, 0, 480, 270); fr.push([+md.mediaTime.toFixed(4), c.toDataURL('image/jpeg', 0.8)]); if (md.mediaTime >= t0 + o.burstSec) { stop = true; v.pause(); } else v.requestVideoFrameCallback(cb); };
      v.requestVideoFrameCallback(cb); v.playbackRate = 0.25; await v.play().catch(() => {});
      const T = Date.now(); while (!stop && Date.now() - T < (o.burstSec * 4 + 8) * 1000) await new Promise(r => setTimeout(r, 200));
      stop = true; v.pause(); v.playbackRate = 1; bursts.push({ t0, frames: fr }); M.burstFrames = fr.length;
    }
    M.status = 'saving';
    const meta = { name: NAME, url: location.href, title: document.title, dur, h: v.videoHeight, q: (p.getPlaybackQuality && p.getPlaybackQuality()) || '' };
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify({ meta, sheet, bursts })], { type: 'application/json' }));
    a.download = NAME + '.json'; document.body.appendChild(a); a.click(); a.remove();
    M.status = 'done'; M.done = true;
  } catch (e) { M.err = String(e); M.status = 'error'; }
};
