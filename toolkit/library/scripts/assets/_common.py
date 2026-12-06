"""Shared helpers for the asset-making tools (Sam, 6 Dec 2026: he cannot shoot anything, so Claude makes or gathers every asset).
Simulations work in LINEAR light and convert to sRGB at the end, so mixing is physically right (red + green light on a wall = yellow)."""
import json, os, subprocess, sys
import numpy as np
from PIL import Image

LIB = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
W, H, FPS = 1920, 1080, 30
TEX = os.path.join(LIB, "public/assets/textures/texturelabs")

def srgb2lin(x): x = np.asarray(x, dtype=np.float32); return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)
def lin2srgb(x): x = np.clip(x, 0, 1); return np.where(x <= 0.0031308, x * 12.92, 1.055 * np.power(x, 1 / 2.4) - 0.055)
def hexlin(h): h = h.lstrip("#"); return srgb2lin(np.array([int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)], dtype=np.float32))

def texture(name, size=(W, H), gain=1.0, mono=False):
    """a registered Texturelabs file as a LINEAR image, scaled to fill size (cover)"""
    p = name if os.path.isabs(name) else os.path.join(TEX, name)
    im = Image.open(p).convert("RGB"); w, h = im.size; k = max(size[0] / w, size[1] / h)
    im = im.resize((int(w * k) + 1, int(h * k) + 1), Image.LANCZOS); x0, y0 = (im.width - size[0]) // 2, (im.height - size[1]) // 2
    a = srgb2lin(np.asarray(im.crop((x0, y0, x0 + size[0], y0 + size[1])), dtype=np.float32) / 255) * gain
    if mono: a = np.repeat(a.mean(axis=2, keepdims=True), 3, axis=2)
    return a

def tint_texture(tex, colour_hex, lo=0.55, hi=1.0):
    """use a texture's light and dark as relief on a coloured surface"""
    l = tex.mean(axis=2, keepdims=True); l = (l - l.min()) / max(1e-6, l.max() - l.min())
    return (lo + (hi - lo) * l) * hexlin(colour_hex)

def vignette(strength=0.35, size=(W, H)):
    y, x = np.mgrid[0:size[1], 0:size[0]].astype(np.float32); r = np.hypot((x - size[0] / 2) / (size[0] / 2), (y - size[1] / 2) / (size[1] / 2))
    return (1 - strength * np.clip(r - 0.35, 0, 1) ** 1.6)[..., None]

def soft_tonemap(x, shoulder=0.8):
    """gentle highlight roll-off so two lights adding do not clip to flat white"""
    x = np.maximum(x, 0); return np.where(x < shoulder, x, shoulder + (1 - shoulder) * (1 - np.exp(-(x - shoulder) / (1 - shoulder))))

def grain(shape, amount=0.012, seed=0):
    rng = np.random.default_rng(seed); return rng.normal(0, amount, shape).astype(np.float32)

def to_png(lin, path, g=0.0):
    a = lin2srgb(lin)
    im = Image.fromarray((np.clip(a, 0, 1) * 255 + 0.5).astype(np.uint8)); im.save(path, quality=95)
    edge_check(im, path)

def edge_check(im, name=""):
    """the plain-ground measure of scripts/ground-flat-check.py on a plate's settled frame, before it is registered
    (6 Dec 2026: the three-lights wall failed it only after a 6-minute still run). Leave headroom: the act adds shade."""
    from PIL import ImageFilter
    g = im.convert("L").resize((480, 270)); a = np.asarray(g, float); m = np.zeros_like(a, bool); b = 40
    m[:b, :] = m[-b:, :] = m[:, :b] = m[:, -b:] = True
    sm = np.asarray(g.resize((96, 54)), float); ms = np.zeros_like(sm, bool); ms[:8, :] = ms[-8:, :] = ms[:, :8] = ms[:, -8:] = True
    spread = sm[ms].std(); tex = np.abs(a - np.asarray(g.filter(ImageFilter.GaussianBlur(3)), float))[m].mean()
    flag = "PLAIN" if (tex < 1.0) or (spread < 9 and tex < 2.2) else ("THIN" if tex < 1.3 else "ok")
    log(f"edge check {flag}: spread {spread:.1f} texture {tex:.2f} (PLAIN fails gate2-qa; THIN may fail once shaded) {name}")
    return flag

class VideoOut:
    """frames (linear float arrays) -> h264 mp4, 1920x1080, 30 fps, yuv420p, tagged bt709"""
    def __init__(self, path, fps=FPS):
        os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
        self.p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(fps), "-i", "-",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "16", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-movflags", "+faststart", path],
                                  stdin=subprocess.PIPE)
    def write(self, lin): self.p.stdin.write((np.clip(lin2srgb(lin), 0, 1) * 255 + 0.5).astype(np.uint8).tobytes())
    def close(self): self.p.stdin.close(); self.p.wait()

def ease(t): t = float(np.clip(t, 0, 1)); return t * t * (3 - 2 * t)
def log(*a): print(*a, file=sys.stderr, flush=True)


def smooth_wall(name="Texturelabs_Concrete_198M.jpg", sigma=48, depth=0.10):
    """a smooth painted wall's albedo (0..1, one channel): only the texture's broad unevenness survives, no cracks.
    WCL-E02 act 3 Gate 2 blind panel (6 Dec 2026): the cracked concrete under the lights was a tell ("grunge-wall backdrops")."""
    from scipy.ndimage import gaussian_filter
    l = texture(name).mean(axis=2); l = gaussian_filter(l, sigma); l = (l - l.min()) / (l.max() - l.min() + 1e-6)
    return (0.62 + depth * (l - 0.5)).astype(np.float32)[..., None] * np.array([0.95, 0.94, 0.92], np.float32)
