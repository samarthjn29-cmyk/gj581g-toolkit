"""Layered-scene kit (13 Dec 2026, Sam: "Why can't the entire chapter be hero?").
Every shot is assembled from planes at a depth z (1 = the paper the camera focuses on, <1 nearer, >1 further):
parallax when the camera moves, a lamp with real falloff, soft cast shadows from each plane onto the planes behind,
depth of field, haze on far planes, and drifting dust in the light. All in the print family: paper, ink, lamp.

    sc = Scene(ground)                      # ground: HxW RGB at z = 1.0 (or bigger, it is cropped by the camera)
    sc.add(img_rgba, (x, y), z=0.92, lift=0.0)   # lift: how far the plane floats above the paper (bigger shadow)
    frame = sc.render(cam=(cx, cy, zoom), lamp=(lx, ly, radius, strength), t=t)
"""
import numpy as np, cv2
from PIL import Image

W, H = 1920, 1080
_rng = np.random.default_rng(11)
_DUST = [(_rng.uniform(0, W), _rng.uniform(0, H), _rng.uniform(0.6, 2.4), _rng.uniform(-6, 6), _rng.uniform(-10, -2), _rng.uniform(0, 6.28)) for _ in range(70)]
YY, XX = np.mgrid[:H, :W].astype(np.float32)


def rgba(im):
    im = im if isinstance(im, Image.Image) else Image.fromarray(np.asarray(im).astype(np.uint8))
    return np.asarray(im.convert("RGBA"), np.float32) / 255.0


class Scene:
    def __init__(self, ground, haze=(28, 24, 24)):
        self.ground = np.asarray(ground.convert("RGB") if isinstance(ground, Image.Image) else ground, np.float32)
        self.planes = []; self.haze = np.array(haze, np.float32)

    def add(self, im, pos, z=1.0, lift=0.0, scale=1.0, rot=0.0, alpha=1.0):
        """im: PIL RGBA or RGB; pos: centre on the paper (frame px at zoom 1)"""
        a = rgba(im)
        if scale != 1.0 or rot:
            h, w = a.shape[:2]; M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, scale)
            c, s_ = abs(M[0, 0]), abs(M[0, 1]); nw, nh = int(h * s_ + w * c) + 2, int(h * c + w * s_) + 2
            M[0, 2] += nw / 2 - w / 2; M[1, 2] += nh / 2 - h / 2
            a = cv2.warpAffine(a, M, (nw, nh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)
        a[..., 3] *= alpha
        self.planes.append(dict(a=a, pos=pos, z=z, lift=lift)); return self

    def _place(self, a, pos, z, cam):
        cx, cy, zoom = cam
        k = zoom / z                                                           # a nearer plane (z < 1) moves and grows more: parallax
        h, w = a.shape[:2]; px = (pos[0] - cx) * k + W / 2; py = (pos[1] - cy) * k + H / 2
        M = np.float32([[k, 0, px - w * k / 2], [0, k, py - h * k / 2]])
        return cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT)

    def render(self, cam=(W / 2, H / 2, 1.0), lamp=(560, 220, 900, 0.35), t=0.0, focus=1.0, dof=6.0, dust=0.5, warm=(1.04, 1.0, 0.92)):
        cx, cy, zoom = cam
        gh, gw = self.ground.shape[:2]
        Mg = np.float32([[zoom, 0, W / 2 - cx * zoom - (gw - W) / 2 * 0], [0, zoom, H / 2 - cy * zoom]])
        out = cv2.warpAffine(self.ground, Mg, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        lx, ly, lr, ls = lamp
        lxs, lys = (lx - cx) * zoom + W / 2, (ly - cy) * zoom + H / 2         # the lamp sits over the paper
        for p in sorted(self.planes, key=lambda q: -q["z"]):                    # far to near
            a = self._place(p["a"], p["pos"], p["z"], cam)
            al = a[..., 3:4]
            # cast shadow on what is already drawn: offset away from the lamp, softer and bigger the higher the plane floats
            hgt = p["lift"] + max(0.0, 1.0 - p["z"]) * 4.0
            if hgt > 0.001:
                vx, vy = (W / 2 - lxs), (H / 2 - lys); n = max(1.0, np.hypot(vx, vy))
                off = 10 + 120 * hgt; dx, dy = vx / n * off, vy / n * off + 8
                sh = cv2.warpAffine(al[..., 0], np.float32([[1, 0, dx], [0, 1, dy]]), (W, H))
                sh = cv2.GaussianBlur(sh, (0, 0), 5 + 30 * hgt)[..., None] * (0.30 - 0.12 * min(1.0, hgt))
                out = out * (1 - sh)
            rgb = a[..., :3] * 255
            blur = abs(p["z"] - focus) * dof * zoom
            if blur > 0.6:
                rgb = cv2.GaussianBlur(rgb, (0, 0), blur); al = cv2.GaussianBlur(al[..., 0], (0, 0), blur)[..., None]
            if p["z"] > 1.0: rgb = rgb * (1 - min(0.5, (p["z"] - 1) * 1.2)) + self.haze * min(0.5, (p["z"] - 1) * 1.2)
            out = out * (1 - al) + rgb * al
        # the lamp: warm light with falloff, a touch of bloom on the brightest paper
        r = np.hypot(XX - lxs, YY - lys) / (lr * zoom)
        g = (1 - ls) + ls * 1.06 * np.exp(-r * r * 1.5)                         # light falls off; it never blows the paper out
        out = out * g[..., None] * np.array(warm, np.float32)
        if dust > 0:                                                            # dust drifting through the lamp light, out of focus
            d = np.zeros((H, W), np.float32)
            for x0, y0, s, vx, vy, ph in _DUST:
                x = (x0 + vx * t * 6 + 12 * np.sin(t * 0.7 + ph)) % W; y = (y0 + vy * t * 6) % H
                cv2.circle(d, (int(x), int(y)), int(1 + s * 2), float(0.5 + 0.5 * np.sin(t * 1.3 + ph)), -1)
            d = cv2.GaussianBlur(d, (0, 0), 2.2) * np.exp(-r * r * 1.0) * dust
            out = out + d[..., None] * np.array((255, 236, 200), np.float32) * 0.5
        return Image.fromarray(np.clip(out, 0, 255).astype(np.uint8))


def light_cone(src, dst_c, dst_r, col, strength=0.55, spread=0.9):
    """a beam of coloured light from a point src to a disc at dst (centre, radius) through hazy air: returns HxWx3 additive light"""
    sx, sy = src; dx, dy = dst_c
    v = np.array((dx - sx, dy - sy), np.float32); L = np.hypot(*v); v /= L
    px, py = XX - sx, YY - sy; along = px * v[0] + py * v[1]; perp = np.abs(-px * v[1] + py * v[0])
    width = dst_r * np.clip(along / L, 0, 1) * spread + 6
    m = np.clip(1 - perp / width, 0, 1) ** 1.5 * (along > 0) * (along < L) * (0.25 + 0.75 * np.clip(along / L, 0, 1))
    m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 8) * strength * 0.6
    rr = np.hypot(XX - dx, YY - dy); spot = np.clip((dst_r - rr) / 10, 0, 1) * (0.75 + 0.25 * np.clip(1 - rr / dst_r, 0, 1)) * strength   # a lamp's spot has a crisp edge
    return (m + spot)[..., None] * np.array(col, np.float32)
