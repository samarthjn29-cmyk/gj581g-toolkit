"""Glitch check at each act join of a WAV: click (sample-step spike), level profile, silence gap."""
import sys, numpy as np, soundfile as sf
path = sys.argv[1]
y, SR = sf.read(path, dtype="float64")
bounds = np.load("bounds.npy")
db = lambda s: 20 * np.log10(np.sqrt(np.mean(s ** 2)) + 1e-12)
bad = 0
for k, b in enumerate(bounds, 1):
    w = y[b - SR // 2: b + SR // 2]
    step = np.abs(np.diff(w, axis=0)).max(1)
    ref = np.percentile(step, 99.9)
    jstep = step[SR // 2 - 48: SR // 2 + 48].max()          # +-1 ms around the join
    m = np.abs(w).max(1) > 10 ** (-70 / 20)
    # longest digital-silence run touching the join
    lo = SR // 2
    while lo > 0 and not m[lo - 1]: lo -= 1
    hi = SR // 2
    while hi < len(m) and not m[hi]: hi += 1
    gap = (hi - lo) / SR * 1000
    prof = [round(db(w[j:j + 2400])) for j in range(SR // 2 - 6 * 2400, SR // 2 + 6 * 2400, 2400)]
    click = jstep > max(3 * ref, 0.02)
    bad += click
    print(f"join {k}->{k+1} @ {b/SR:8.3f}s  step@join {jstep:.4f} (window p99.9 {ref:.4f}) {'CLICK' if click else 'ok'}"
          f"  silence {gap:5.1f} ms  50ms-levels {prof}")
print("RESULT:", "FAIL" if bad else "PASS")
