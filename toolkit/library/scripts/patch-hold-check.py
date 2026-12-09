#!/usr/bin/env python3
"""D18 surround test (Sam, 9 Dec 2026: "Yes" to option C of the colour-science study): the patch must not change at all
while its surround does, or the caption "the patch has not changed" would be false.
Usage: patch-hold-check.py VIDEO_OR_FRAME_DIR x0 y0 x1 y1 R G B [--tol 2]
Samples the inner 60% of the patch box on every frame (a video is read with ffmpeg at its own frame rate) and FAILs if
any frame's mean differs from R G B by more than --tol levels, or its spread exceeds --tol (a gradient or grain on the
patch). Run it on the final render and on the YouTube-bound encode. Exit 1 on FAIL."""
import sys, os, glob, subprocess, numpy as np
from PIL import Image

def frames(src):
    if os.path.isdir(src):
        for p in sorted(glob.glob(os.path.join(src, "*.png")) + glob.glob(os.path.join(src, "*.jpg"))):
            yield os.path.basename(p), np.asarray(Image.open(p).convert("RGB"))
        return
    w, h = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
                                             "stream=width,height", "-of", "csv=p=0", src]).decode().strip().split(","))
    pr = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    i = 0
    while True:
        b = pr.stdout.read(w * h * 3)
        if len(b) < w * h * 3: break
        yield f"frame {i}", np.frombuffer(b, np.uint8).reshape(h, w, 3); i += 1

def main(a):
    tol = float(a[a.index("--tol") + 1]) if "--tol" in a else 2.0
    a = [x for i, x in enumerate(a) if x != "--tol" and (i == 0 or a[i - 1] != "--tol")]
    src, (x0, y0, x1, y1), rgb = a[0], map(int, a[1:5]), np.array(list(map(float, a[5:8])))
    mx, my = (x1 - x0) * 0.2, (y1 - y0) * 0.2
    fails, n = [], 0
    for name, f in frames(src):
        p = f[int(y0 + my):int(y1 - my), int(x0 + mx):int(x1 - mx)].reshape(-1, 3).astype(float); n += 1
        m, s = p.mean(0), p.std(0).max()
        if np.abs(m - rgb).max() > tol or s > tol: fails.append(f"{name}: mean {m.round(1).tolist()} spread {s:.1f}")
    for f in fails[:20]: print("FAIL", f)
    print(f"{src}: {n} frames, {len(fails)} FAIL"); print("PASS" if n and not fails else "FAIL")
    return 1 if fails or not n else 0

if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
