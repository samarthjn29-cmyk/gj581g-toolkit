// Full-size frame capture for the reference library (gap study, 6 Dec 2026: "Stronger yardstick").
// In the built-in browser on a watch page: paste, then window.__full(STEP, NAME) (not awaited); poll window.__F.
// Muted throughout; asks the player for 1080p; one 1280x720 JPEG (q 0.85) every STEP s; skips ads;
// when done downloads NAME.json ([[t, dataURL, playerQuality], ...]) to the browser's download folder.
window.__full = async function (STEP, NAME) {
  const F = window.__F = { n: 0, status: 'start', done: false, err: null };
  try {
    const p = document.querySelector('#movie_player');
    let v = document.querySelector('video');
    for (let i = 0; i < 180; i++) {
      v = document.querySelector('video'); if (v) v.muted = true;
      if (!p.classList.contains('ad-showing') && v && v.duration > 60) break;
      const s = document.querySelector('.ytp-skip-ad-button,.ytp-ad-skip-button-modern'); if (s) s.click();
      await new Promise(r => setTimeout(r, 1000));
    }
    v.muted = true; try { p.mute(); p.setPlaybackQualityRange('hd1080', 'hd1080'); } catch (e) {}
    await v.play().catch(() => {}); await new Promise(r => setTimeout(r, 4000)); v.pause();
    const dur = v.duration; F.dur = dur; F.status = 'sampling';
    const c = document.createElement('canvas'); c.width = 1280; c.height = 720; const g = c.getContext('2d');
    const seek = t => new Promise(r => { const h = () => { v.removeEventListener('seeked', h); setTimeout(r, 400); }; v.addEventListener('seeked', h); v.currentTime = t; setTimeout(r, 6000); });
    const out = [];
    for (let t = 1; t < dur - 1; t += STEP) {
      await seek(t);
      if (p.classList.contains('ad-showing')) { t -= STEP; await new Promise(r => setTimeout(r, 2000)); const s = document.querySelector('.ytp-skip-ad-button,.ytp-ad-skip-button-modern'); if (s) s.click(); continue; }
      g.drawImage(v, 0, 0, 1280, 720);
      out.push([t, c.toDataURL('image/jpeg', 0.85), (p.getPlaybackQuality && p.getPlaybackQuality()) || '', v.videoHeight]);
      F.n = out.length; F.t = t;
    }
    F.status = 'saving';
    const a = document.createElement('a'); a.href = URL.createObjectURL(new Blob([JSON.stringify(out)], { type: 'application/json' }));
    a.download = NAME + '.json'; document.body.appendChild(a); a.click(); a.remove(); await new Promise(r => setTimeout(r, 20000)); // a 50-70 MB download can take a minute to land in Downloads; stage only after it appears (6 Dec 2026)
    F.status = 'done'; F.done = true;
  } catch (e) { F.err = String(e); F.status = 'error'; }
};
