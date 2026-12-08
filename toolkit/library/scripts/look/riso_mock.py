import sys, numpy as np
from PIL import Image
from scipy.optimize import nnls
from scipy.ndimage import gaussian_filter, shift as nshift
# a three-drum riso: KEY black (the linocut block), fluorescent pink, aqua, yellow; inks overprint (multiply), miss register, grain
INKS = {"fluo_pink": (255, 72, 176), "aqua": (94, 200, 229), "yellow": (255, 226, 0)}
BLACK = np.array((40, 36, 40), float)
OFF = {"key": (0, 0), "fluo_pink": (3, -2), "aqua": (-2, 3), "yellow": (2, 1)}
PAPER = np.array((244, 238, 222), float)
names = list(INKS); A = -np.log(np.array([INKS[n] for n in names], float).clip(8, 255) / 255).T
N = 24; g = (np.arange(N) + 0.5) / N * 255
lut = np.zeros((N, N, N, 3))
for i, r in enumerate(g):
    for j, gg in enumerate(g):
        for k, b in enumerate(g):
            y = -np.log((np.array((r, gg, b)) / PAPER).clip(0.05, 1)); lut[i, j, k] = nnls(A, y)[0]
def screen(cov, rng, H, W, fine=0.6):
    n = gaussian_filter(rng.uniform(0, 1, (H, W)), fine); n = (n - n.min()) / np.ptp(n)
    n = np.argsort(np.argsort(n.ravel())).reshape(H, W) / (H * W)                      # flatten to uniform
    return np.clip((cov - n) * 8 + 0.5, 0, 1)
def riso(path, out, seed=1):
    rng = np.random.default_rng(seed)
    im = np.asarray(Image.open(path).convert("RGB"), float); H, W, _ = im.shape
    lum = im.mean(-1)
    key = np.clip((100 - im.max(-1)) / 40, 0, 1)                                               # the carved block: the darks
    rest = im.copy(); rest[key > 0.5] = PAPER                                           # colour drums see the rest
    idx = np.clip((gaussian_filter(rest, (1.2, 1.2, 0)) / 255 * N).astype(int), 0, N - 1)
    D = lut[idx[..., 0], idx[..., 1], idx[..., 2]]
    uneven = lambda: 1 + 0.12 * gaussian_filter(rng.normal(0, 1, (H, W)), 80) / 0.01 * 0.01 * 8
    logo = np.zeros((H, W, 3))
    for c, n in enumerate(names):
        d = nshift(D[..., c], OFF[n], order=1, mode="nearest") * uneven()
        d = d * (1.8 if n == "yellow" else 1.3); cov = np.clip(d / 1.1, 0, 1); n_ = gaussian_filter(rng.uniform(0, 1, (H, W)), 0.8); n_ = (n_ - n_.mean()) / n_.std()
        dots = np.clip(cov * (1 + 0.22 * n_), 0, 1) * (rng.uniform(0, 1, (H, W)) > 0.015 * cov)      # flat field, grain, a few starved specks
        logo -= (dots * 1.0)[..., None] * A[:, c][None, None, :] * np.clip(d.max(), 0, 1.1)
    kd = screen(np.clip(key * uneven() * 1.08, 0, 1), rng, H, W, 0.5)
    o = PAPER * np.exp(logo); o = o * (1 - kd[..., None]) + (o * BLACK / 255) * kd[..., None]
    Image.fromarray(o.clip(0, 255).astype(np.uint8)).save(out, quality=92)
for a, b in zip(sys.argv[1::2], sys.argv[2::2]): riso(a, b)
