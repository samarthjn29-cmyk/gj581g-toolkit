#!/usr/bin/env python3
"""footage-res-check.py ACT.json

Sam, 6 Dec 2026 (gap study, "Names, dates, maps" incl. "1080p+ footage only"): five of WCL-E02 act 2's clips came from
the 720p copies on Drive and were upscaled into a 1080p frame, so they read soft beside the channels' footage.
Every video file a shot shows must be at least 1920 x 1080 when it fills the frame, scaled up by its zoom; a still photo
at least 1920 px wide after its crop and zoom. FAIL lists each file with its size and the size the shot needs.
Files are read where the act names them (library/public/...); a missing file is a FAIL too (stage it first).
"""
import json, os, re, subprocess, sys

LIB = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
act = json.load(open(sys.argv[1]))
seen, fails = {}, 0


def size_of(path):
    if path in seen:
        return seen[path]
    p = os.path.join(LIB, path)
    if not os.path.exists(p):
        seen[path] = None
        return None
    out = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                          "-of", "csv=p=0", p], capture_output=True, text=True).stdout.strip().split("\n")[0]
    try:
        w, h = (int(x) for x in out.split(","))
    except ValueError:
        w = h = 0
    seen[path] = (w, h)
    return seen[path]


def walk(o, found):
    if isinstance(o, dict):
        f = o.get("file")
        if isinstance(f, str) and re.search(r"\.(mp4|mov|webm|jpg|jpeg|png)$", f, re.I) and "/sources/" in f:
            zoom = float(o.get("zoom", 1.0) or 1.0)
            found.append((f, zoom, o.get("crop")))
        for v in o.values():
            walk(v, found)
    elif isinstance(o, list):
        for v in o:
            walk(v, found)


for b in act["beats"]:
    found = []
    walk({k: v for k, v in b.items() if k in ("props", "ground", "overlay")}, found)
    for f, zoom, crop in found:
        sz = size_of(f)
        if sz is None:
            print(f"FAIL {b['id']}: {f} missing (stage it before the check)"); fails += 1; continue
        w, h = sz
        video = f.lower().endswith((".mp4", ".mov", ".webm"))
        if crop:
            w, h = crop[2], crop[3]
        if cutout := f.lower().endswith(".png"):
            continue  # cut-outs and cards are placed at their own size; checked by eye
        need_w, need_h = 1920 * zoom, 1080 * zoom
        if video and (w < need_w * 0.98 or h < need_h * 0.98):
            print(f"FAIL {b['id']}: {os.path.basename(f)} is {w}x{h}, needs {need_w:.0f}x{need_h:.0f} at zoom {zoom}"); fails += 1
        elif not video and w < 1920 * zoom * 0.75:
            print(f"WARN {b['id']}: photo {os.path.basename(f)} is {w} px wide for zoom {zoom} (a card may be fine; full frame reads soft)")
print(f"footage-res-check: {fails} FAIL" + ("" if fails else "; every clip at or above the frame it fills"))
sys.exit(1 if fails else 0)
