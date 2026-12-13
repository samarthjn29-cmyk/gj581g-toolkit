import sys, numpy as np, cv2
from PIL import Image
src, out, x0, y0, x1, y1 = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:7])
im = cv2.imread(src); m = np.zeros(im.shape[:2], np.uint8); bg = np.zeros((1, 65), np.float64); fg = np.zeros((1, 65), np.float64)
cv2.grabCut(im, m, (x0, y0, x1 - x0, y1 - y0), bg, fg, 8, cv2.GC_INIT_WITH_RECT)
a = np.where((m == 1) | (m == 3), 255, 0).astype(np.uint8)
a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))
n, lab, st, _ = cv2.connectedComponentsWithStats(a); k = 1 + np.argmax(st[1:, 4]); a = np.where(lab == k, 255, 0).astype(np.uint8)
a = cv2.GaussianBlur(a, (0, 0), 1.0)
rgba = np.dstack([cv2.cvtColor(im, cv2.COLOR_BGR2RGB), a]); ys, xs = np.where(a > 10)
Image.fromarray(rgba[ys.min():ys.max() + 1, xs.min():xs.max() + 1]).save(out)
