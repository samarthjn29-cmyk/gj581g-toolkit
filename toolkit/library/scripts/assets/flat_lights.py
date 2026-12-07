#!/usr/bin/env python3
"""flat_lights.py: the act 3 light demonstrations as FLAT DIAGRAM CIRCLES on the episode's charcoal (WCL-E02 look system).

  python3 scripts/assets/flat_lights.py three OUT.mp4 [--sec 8]     # I_check: red, green, violet circles appear, then slide to overlap
  python3 scripts/assets/flat_lights.py match OUT.mp4 [--sec 11.2]  # M_identical: red+green overlap (left) vs one yellow circle (right), sides swap late

Why (Sam, 7 Dec 2026: "Yes" to redrawing the two light demonstrations as flat circles): the soft photographic glows were the
blind panel's most-named tell and most of the act's sparse frames. Howtown, Dog vision (about 0:55-2:20) and Vox, Color names
draw colour as flat shapes on one dark ground. Overlaps add light (sRGB values summed and clipped), so red + green reads yellow
and all three read near white: the real additive rule, drawn flat. Hard edges, no glow, no texture; the ground is LOK-009
Warm Graphite #2F2D2C with the faint grid the cone charts use."""
import argparse, os, sys
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, os.path.dirname(__file__))
from _common import W, H, FPS, ease, log

GROUND = (47, 45, 44)
RED, GREEN, VIOLET = np.array([235, 46, 40]), np.array([40, 215, 70]), np.array([70, 60, 245])
YELLOW = np.clip(RED + GREEN, 0, 255)   # exactly what the left pair makes where it overlaps
SS = 2

def ground():
    im = Image.new("RGB", (W, H), GROUND); d = ImageDraw.Draw(im, "RGBA")
    for i in range(0, W + 120, 120): d.line([(i, 0), (i, H)], fill=(255, 255, 255, 14), width=2)
    for j in range(0, H + 120, 120): d.line([(0, j), (W, j)], fill=(255, 255, 255, 14), width=2)
    return np.asarray(im, np.float32)

def disc(cx, cy, r):
    """a hard-edged, anti-aliased disc mask (0..1) at full size"""
    m = Image.new("L", (W * SS, H * SS), 0)
    if r > 0.5: ImageDraw.Draw(m).ellipse([(cx - r) * SS, (cy - r) * SS, (cx + r) * SS, (cy + r) * SS], fill=255)
    return np.asarray(m.resize((W, H), Image.LANCZOS), np.float32)[..., None] / 255

def frame(lights, base):
    """lights: list of (mask, rgb). Where any light falls, the colours ADD (clipped); the charcoal shows elsewhere."""
    add = np.zeros((H, W, 3), np.float32); cover = np.zeros((H, W, 1), np.float32)
    for m, c in lights: add += m * c; cover = np.maximum(cover, m)
    return np.clip(base * (1 - cover) + np.clip(add, 0, 255) * cover, 0, 255).astype(np.uint8)

def render(kind, sec, out):
    base = ground(); n = int(sec * FPS)
    p = __import__("subprocess").Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                                        "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709",
                                        "-color_trc", "bt709", "-movflags", "+faststart", out], stdin=__import__("subprocess").PIPE)
    R0 = 230
    for f in range(n):
        t = f / max(n - 1, 1)
        if kind == "three":
            # red, green, violet pop in one after another (0-0.5), then slide together into the classic overlap (0.6-0.88)
            on = [ease((t - s) / 0.1) for s in (0.00, 0.17, 0.34)]
            m = ease((t - 0.6) / 0.28)
            pos = [(560 + (835 - 560) * m, 450 + (455 - 450) * m), (1360 + (1085 - 1360) * m, 450 + (455 - 450) * m), (960, 800 + (665 - 800) * m)]
            L = [(disc(*pos[i], R0 * on[i]), c) for i, c in enumerate((RED, GREEN, VIOLET))]
        else:
            # left: a red and a green circle laid almost exactly on each other -> yellow; right: one yellow circle of the same value.
            # the pair settles into the overlap over the first second; near the end the two sides swap (Vox side by side).
            on = ease(t / 0.12); k = ease((t - 0.1) / 0.18); sw = ease((t - 0.74) / 0.2)
            xa, xb = 620 + (1300 - 620) * sw, 1300 + (620 - 1300) * sw
            off = 70 * (1 - k) + 6
            L = [(disc(xa - off, 520, R0 * on), RED), (disc(xa + off, 520, R0 * on), GREEN), (disc(xb, 520, R0 * on), YELLOW)]
        p.stdin.write(frame(L, base).tobytes())
    p.stdin.close(); p.wait(); log("wrote", out)

if __name__ == "__main__":
    ap = argparse.ArgumentParser(); ap.add_argument("kind", choices=["three", "match"]); ap.add_argument("out")
    ap.add_argument("--sec", type=float, default=None); a = ap.parse_args()
    render(a.kind, a.sec or {"three": 8.0, "match": 11.2}[a.kind], a.out)
