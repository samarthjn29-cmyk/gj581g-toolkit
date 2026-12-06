#!/usr/bin/env python3
"""unpack a frame_capture_full.js JSON into REFDIR/<CODE>_<sec:05d>.jpg (1280x720); prints counts and heights."""
import json, sys, base64, os, collections
src, code, out = sys.argv[1], sys.argv[2], sys.argv[3]
os.makedirs(out, exist_ok=True)
arr = json.load(open(src)); hs = collections.Counter()
for row in arr:
    t, u = row[0], row[1]; hs[row[3] if len(row) > 3 else '?'] += 1
    open(os.path.join(out, f"{code}_{int(t):05d}.jpg"), "wb").write(base64.b64decode(u.split(",", 1)[1]))
print(code, len(arr), "frames", dict(hs))
