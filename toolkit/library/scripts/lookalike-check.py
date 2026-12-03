#!/usr/bin/env python3
"""Look-alike frames (3 Dec 2026, act 2 gap review: the same Britain map at the same framing four times in 70 s, which
the repeat check let through because the clean base map is a registered base layer). The channels hold a ground across
consecutive shots and change it by builds, and when they return to a map or a place they move the camera (a new region,
a push in, a wider view). This compares the look-sheet stills of shots that are NOT next to each other: two frames whose
small greyscale and colour thumbnails differ by less than THRESH look alike.
  WARN  a pair of non-adjacent shots look alike
  FAIL  three or more non-adjacent shots share one look (a look returns more than once without the camera moving)
Maps are also compared by camera (from the act JSON when given): two non-adjacent shots on the same base map whose
framings differ by less than 1.6x in zoom and a quarter of the frame in centre look alike (a map return must move to
a new region, push in or pull wide, as Johnny Harris and Search Party do).
usage: lookalike-check.py QA_DIR [ACT.json]   (reads QA_DIR/look_sheet_frames/index.json)   exit 1 on FAIL"""
import json, os, sys
import numpy as np
from PIL import Image
qa = sys.argv[1]; THRESH = float(os.environ.get("LOOKALIKE_THRESH", 0.06))
idx = json.load(open(os.path.join(qa, "look_sheet_frames", "index.json")))
order, frames = [], {}
for t, fr, path, sid in idx:
    if sid not in frames: order.append(sid); frames[sid] = []
    im = Image.open(path).convert("RGB")
    g = np.asarray(im.convert("L").resize((48, 27)), float) / 255.
    c = np.asarray(im.resize((12, 7)), float) / 255.
    frames[sid].append((g - g.mean(), c))
pos = {s: i for i, s in enumerate(order)}
def dist(a, b):
    return 0.6 * np.abs(a[0] - b[0]).mean() + 0.4 * np.abs(a[1] - b[1]).mean()
pairs = []
for i, s in enumerate(order):
    for u in order[i + 2:]:
        d = min(dist(x, y) for x in frames[s] for y in frames[u])
        if d < THRESH: pairs.append((s, u, d))
# maps by camera
if len(sys.argv) > 2:
    act = json.load(open(sys.argv[2])); cams = {}
    for b in act["beats"]:
        p = b.get("props") or {}; g = b.get("ground") or p.get("ground") or {}
        if p.get("cams"):
            base = json.dumps(p.get("base", {}).get("bbox")); views = [(c["center"], c["zoom"]) for c in p["cams"]]
        elif g.get("kind") == "map" and g.get("center"):
            base = json.dumps((g.get("base") or {}).get("bbox")); views = [(g["center"], g["zoom"])]
        else: continue
        cams[b["id"]] = (base, views)
    ids = [s for s in order if s in cams]
    for i, s in enumerate(ids):
        for u in ids[i + 1:]:
            if abs(pos.get(s, 0) - pos.get(u, 0)) < 2 or cams[s][0] != cams[u][0]: continue
            close = any(max(za, zb) / min(za, zb) < 1.6 and np.hypot(ca[0] - cb[0], ca[1] - cb[1]) * min(za, zb) < 480
                        for ca, za in cams[s][1] for cb, zb in cams[u][1])
            if close and not any(s in (a, b) and u in (a, b) for a, b, _ in pairs): pairs.append((s, u, 0.0))
# group look-alikes
groups = []
for s, u, d in pairs:
    for g in groups:
        if s in g or u in g: g.update((s, u)); break
    else: groups.append({s, u})
fails = [g for g in groups if len(g) >= 3]
for s, u, d in pairs: print(f"WARN look-alike: {s} ~ {u} (difference {d:.3f}; the camera should move: new region, push in, wider view)")
for g in fails: print(f"FAIL one look returns {len(g)} times: {', '.join(sorted(g, key=pos.get))}")
print(f"look-alike: {len(pairs)} pairs, {len(fails)} groups of 3+; {'FAIL' if fails else 'ok'}")
sys.exit(1 if fails else 0)
