"""Same burst metrics as motion_burst_analyse.py, on one of OUR mp4s (linocut motion study, 8 Dec 2026).
python3 motion_burst_local.py VIDEO.mp4 [t0 t1 ...]  (4-s windows at each t)"""
import subprocess, sys, json
import numpy as np
v = sys.argv[1]; ts = [float(x) for x in sys.argv[2:]] or [5, 15, 25]
out = []
for t0 in ts:
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-ss", str(t0), "-t", "4", "-i", v, "-vf", "scale=160:90,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
    g = np.frombuffer(raw, np.uint8).reshape(-1, 90, 160).astype(float)
    share = np.array([(np.abs(g[i] - g[i - 1]) > 14).mean() for i in range(1, len(g))]); md = np.array([np.abs(g[i] - g[i - 1]).mean() for i in range(1, len(g))])
    new = (md > 1.2) | (share > 0.004); runs, r = [], 1
    for n in new:
        if n: runs.append(r); r = 1
        else: r += 1
    runs.append(r)
    out.append({"t0": t0, "frames": len(g), "new_drawing_share": round(float(new.mean()), 2), "hold_runs_1to6plus": np.bincount(np.clip(runs, 1, 6))[1:].tolist(),
                "moving_share_median": round(float(np.median(share[new])) if new.any() else 0, 3), "moving_share_p90": round(float(np.percentile(share[new], 90)) if new.any() else 0, 3)})
print(json.dumps(out, indent=0))
