import sys, os; sys.path.insert(0, '.')
import numpy as np
from PIL import Image
from skimage import color
from frames import ROWS, VIDEOS
D = '/mnt/user-data/uploads/Downloads/'
SHEETS = {'PM1': [(0, 'JHsound_PM1b_0'), (960, 'JHsound_PM1b_960')], 'PM2': [(0, 'JHsound_PM2b_0'), (560, 'JHsound_PM2_560')],
          'SP1': [(0, 'JHsound_SP1b_0'), (448, 'JHsound_SP1_448')], 'SP2': [(0, 'JHsound_SP2_0'), (1029, 'JHsound_SP2_1029')],
          'PE1': [(0, 'JHsound_PE1_0')], 'PE2': [(496, 'JHsound_PE2_496'), (957, 'JHsound_PE2_957')],
          'HT1': [(0, 'JHsound_HT1_0')], 'HT2': [(366, 'JHsound_HT2_366'), (702, 'JHsound_HT2_702')],
          'JHn': [(0, 'JHsound_nukes_0')], 'JHs': [(650, 'JHsound_swiss_650')], 'JHo': [(840, 'JHsound_ocean_840')],
          'VX': [(0, '/tmp/MS_VX_0_s'), (160, '/tmp/MS_VX_160_s'), (266, '/tmp/MS_VX_266_s'), (439, '/tmp/MS_VX_439_s')]}
cache = {}
def tile(v, t):
    t0, name = [s for s in SHEETS[v] if s[0] <= t][-1]
    p = name + '.jpg' if name.startswith('/') else D + name + '_frames.jpg'
    im = cache.setdefault(p, Image.open(p).convert('RGB'))
    k = (t - t0) // 2; r, c = divmod(k, 10)
    return im.crop((c * 192, r * 108 + 24, c * 192 + 192, r * 108 + 108))
def metrics(im):
    a = np.asarray(im.resize((240, 105))) / 255.; lab = color.rgb2lab(a); L = lab[..., 0]; C = np.hypot(lab[..., 1], lab[..., 2])
    ls = np.percentile(L, 95) - np.percentile(L, 5); acc = np.percentile(C, 95); sel = C > 8
    if sel.sum() > 50:
        h = np.arctan2(lab[..., 2], lab[..., 1])[sel]; R = np.hypot(np.cos(h).mean(), np.sin(h).mean()); hsd = np.degrees(np.sqrt(-2 * np.log(max(R, 1e-6))))
    else: hsd = 0.
    flag = 'FLAT' if ls < 35 else 'ONE-TONE' if (hsd < 12 and acc < 30 and ls < 60) else 'NO-ACCENT' if (acc < 25 and ls < 70 and C.mean() >= 6) else 'ok'
    dark = (L < 12).mean()
    return ls, acc, flag, dark
from collections import defaultdict
res = defaultdict(list)
os.makedirs('/tmp/chtiles', exist_ok=True)
for v, t, s, g, a in ROWS:
    im = tile(v, t); res[VIDEOS[v][0]].append(metrics(im) + (s, g))
out = "| channel | frames | median L* spread | median accent (95th pct chroma) | frames with accent >= 30 | frames our check would call dull (FLAT/ONE-TONE/NO-ACCENT) | true darks (L*<12) median |\n|---|---|---|---|---|---|---|\n"
allv = []
for c in ['Vox','Johnny Harris','PolyMatter','Search Party','Phil Edwards','Howtown']:
    r = res[c]; allv += r
    ls = np.median([x[0] for x in r]); ac = np.median([x[1] for x in r]); a30 = 100*np.mean([x[1] >= 30 for x in r]); dull = 100*np.mean([x[2] != 'ok' for x in r]); dk = 100*np.median([x[3] for x in r])
    out += f"| {c} | {len(r)} | {ls:.0f} | {ac:.0f} | {a30:.0f}% | {dull:.0f}% | {dk:.1f}% |\n"
r = allv
out += f"| **all** | {len(r)} | {np.median([x[0] for x in r]):.0f} | {np.median([x[1] for x in r]):.0f} | {100*np.mean([x[1]>=30 for x in r]):.0f}% | {100*np.mean([x[2]!='ok' for x in r]):.0f}% | {100*np.median([x[3] for x in r]):.1f}% |\n"
# dull frames by ground
from collections import Counter
dg = Counter(x[5] for x in r if x[2] != 'ok'); ag = Counter(x[5] for x in r)
out += "\nDull-flagged frames by ground: " + ", ".join(f"{g} {dg[g]}/{ag[g]}" for g in ag) + "\n"
print(out); open('colour_table.md', 'w').write(out)
