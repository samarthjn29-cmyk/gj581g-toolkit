# Long-documentary capture analysis (WCL-FILM study 1, 9 Dec 2026).
# Input: NAME.json from frame_capture_long.js {dur, frames:[[t,dataURL]], cuts:[[a,b,[[t,diff]]]]}.
# Output (in OUT/NAME/): contact sheets (48 frames each, 8x6, time-stamped), cuts.json, summary.json.
# Cut rule (hand-off 9 Dec): a peak in the 0.25 s difference series of at least THR (14) that is a local maximum,
# with peaks kept at least 0.6 s apart (the larger wins). The time axis is absolute seconds.
import json, sys, os, io, base64, statistics as st
from PIL import Image, ImageDraw, ImageStat

THR, GAP = 14.0, 0.6

def cuts_in(series, thr=THR, gap=GAP):
    pk = []
    for i in range(1, len(series) - 1):
        t, d = series[i]
        if d >= thr and d >= series[i - 1][1] and d >= series[i + 1][1]:
            pk.append([t, d])
    out = []
    for t, d in pk:
        if out and t - out[-1][0] < gap:
            if d > out[-1][1]: out[-1] = [t, d]
        else:
            out.append([t, d])
    return out

def strict(series, cs, ratio=2.0):
    # Moving-camera guard (Fern, 9 Dec): keep a peak only if it is at least RATIO x the median of the
    # 0.25 s differences around it (2 s each side, skipping the neighbours), so camera moves are not cuts.
    idx = {t: i for i, (t, _) in enumerate(series)}; ds = [x for _, x in series]; out = []
    for t, d in cs:
        i = idx[t]; nb = ds[max(0, i - 8):max(0, i - 1)] + ds[i + 2:i + 9]
        if nb and d >= ratio * max(st.median(nb), 1.0): out.append([t, d])
    return out

def shots(a, b, cs):
    edges = [a] + [t for t, _ in cs] + [b]
    return [round(edges[i + 1] - edges[i], 2) for i in range(len(edges) - 1)]

def img(u):
    return Image.open(io.BytesIO(base64.b64decode(u.split(',', 1)[1]))).convert('RGB')

def main(path, out):
    name = os.path.basename(path).rsplit('.', 1)[0]
    d = json.load(open(path)); dur = d['dur']
    od = os.path.join(out, name); os.makedirs(od, exist_ok=True)
    # contact sheets
    W, H, per = 240, 135, 48
    ims = [(t, img(u)) for t, u in d['frames']]
    for k in range(0, len(ims), per):
        g = ims[k:k + per]; sh = Image.new('RGB', (W * 8, (H + 18) * 6), 'black'); dr = ImageDraw.Draw(sh)
        for i, (t, im) in enumerate(g):
            x, y = (i % 8) * W, (i // 8) * (H + 18)
            sh.paste(im.resize((W, H)), (x, y)); dr.text((x + 4, y + H + 3), f"{int(t // 60)}:{int(t % 60):02d}", fill=(255, 255, 0))
        sh.save(f'{od}/sheet{k // per:02d}.jpg', quality=80)
    # per-frame stats on the 5 s grid: luminance, dark share, saturation, grid change to the next sample
    small = [(t, im.resize((64, 36)).convert('L')) for t, im in ims]
    grid = []
    for i, (t, im) in enumerate(ims):
        hsv = im.resize((96, 54)).convert('HSV'); s = ImageStat.Stat(hsv).mean[1] / 255
        L = small[i][1]; px = list(L.get_flattened_data()); lum = sum(px) / len(px) / 255; dark = sum(p < 40 for p in px) / len(px)
        ch = None
        if i + 1 < len(small):
            q = list(small[i + 1][1].get_flattened_data()); ch = sum(abs(a - b) for a, b in zip(px, q)) / len(px)
        grid.append({'t': t, 'lum': round(lum, 3), 'dark': round(dark, 3), 'sat': round(s, 3), 'chg5': None if ch is None else round(ch, 1)})
    # cuts per window
    wins = []
    for a, b, ser in d['cuts']:
        ta, tb = a * dur, min(b * dur, dur - 1)
        cs0 = cuts_in(ser); cs = strict(ser, cs0); sh = shots(ta, tb, cs)
        diffs = [x for _, x in ser]
        wins.append({'win': [a, b], 'from': round(ta, 1), 'to': round(tb, 1), 'n_peaks_rule': len(cs0), 'n_cuts': len(cs),
                     'mean_shot': round((tb - ta) / (len(cs) + 1), 2), 'median_shot': round(st.median(sh), 2) if sh else None,
                     'longest_shot': max(sh) if sh else None, 'shots': sh, 'cuts': cs,
                     'diff_median': round(st.median(diffs), 1) if diffs else None})
    json.dump(wins, open(f'{od}/cuts.json', 'w'))
    json.dump({'name': name, 'dur': dur, 'frames': len(ims), 'grid': grid}, open(f'{od}/summary.json', 'w'))
    for w in wins:
        print(name, w['win'], f"{w['from']}-{w['to']}s rule={w['n_peaks_rule']} cuts={w['n_cuts']} mean={w['mean_shot']} median={w['median_shot']} longest={w['longest_shot']} diffmed={w['diff_median']}")
    print(name, 'sheets', (len(ims) + per - 1) // per)

if __name__ == '__main__':
    out = sys.argv[1]
    for p in sys.argv[2:]: main(p, out)

# ---- whole-runtime profile (added 9 Dec): ground class per 5 s frame, held runs, per-tenth table ----
def ground(g):
    if g['dark'] >= 0.6: return 'dark'
    if g['lum'] >= 0.62 and g['sat'] <= 0.18: return 'paper'
    return 'picture'

def profile(od):
    s = json.load(open(f'{od}/summary.json')); gr = s['grid']; dur = s['dur']
    for g in gr: g['ground'] = ground(g)
    # held: the picture 5 s later differs by under HELD (mean grey diff on 64x36), i.e. same shot, still or slow move
    HELD = 4.0; runs = []; cur = None
    for g in gr:
        h = g['chg5'] is not None and g['chg5'] < HELD
        if h:
            cur = cur or [g['t'], g['t']]; cur[1] = g['t'] + 5
        elif cur:
            runs.append(cur); cur = None
    if cur: runs.append(cur)
    tenths = []
    for k in range(10):
        a, b = k * dur / 10, (k + 1) * dur / 10; seg = [g for g in gr if a <= g['t'] < b]
        n = max(len(seg), 1)
        tenths.append({'tenth': k + 1, 'from': round(a), 'held': round(sum(1 for g in seg if g['chg5'] is not None and g['chg5'] < HELD) / n, 2),
                       'dark': round(sum(g['ground'] == 'dark' for g in seg) / n, 2), 'paper': round(sum(g['ground'] == 'paper' for g in seg) / n, 2),
                       'chg5_med': round(st.median([g['chg5'] for g in seg if g['chg5'] is not None] or [0]), 1)})
    longest = sorted([[round(b - a), round(a)] for a, b in runs], reverse=True)[:8]
    allg = {k: round(sum(g['ground'] == k for g in gr) / len(gr), 2) for k in ('dark', 'paper', 'picture')}
    held = round(sum(1 for g in gr if g['chg5'] is not None and g['chg5'] < HELD) / len(gr), 2)
    res = {'ground_share': allg, 'held_share': held, 'held_runs_20s_plus': sum(1 for a, b in runs if b - a >= 20),
           'longest_held_runs_[len,start]': longest, 'tenths': tenths}
    json.dump(res, open(f'{od}/profile.json', 'w'), indent=1)
    return res

if __name__ == '__main__' and os.environ.get('PROFILE'):
    for p in sys.argv[2:]:
        od = os.path.join(sys.argv[1], os.path.basename(p).rsplit('.', 1)[0]); r = profile(od)
        print(os.path.basename(od), r['ground_share'], 'held', r['held_share'], '20s+ runs', r['held_runs_20s_plus'], r['longest_held_runs_[len,start]'])
        for t in r['tenths']: print('  ', t)
