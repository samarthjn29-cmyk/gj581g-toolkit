import sys; sys.path.insert(0, '.')
from frames import ROWS, VIDEOS
from collections import Counter, defaultdict
CH = ['Vox','Johnny Harris','PolyMatter','Search Party','Phil Edwards','Howtown']
AB = {'Vox':'VX','Johnny Harris':'JH','PolyMatter':'PM','Search Party':'SP','Phil Edwards':'PE','Howtown':'HT'}
SHOTS = ['DOC','PER','PLC','MAP','DAT','TXT','MEC','OBJ','FTM','FTA','CRD']
SN = dict(DOC='document/page',PER='person/portrait',PLC='place',MAP='map',DAT='data/chart',TXT='quote/text',MEC='mechanism/diagram/sim',
          OBJ='object',FTM='footage, modern',FTA='footage/photo, archival',CRD='title/turn card',HOST='talking head (host/interview)')
GR = ['MAP','SAT','FTG','PHO','BLR','COL','ART','PAPER','PAGE','GRID','FLAT','BLK']
GN = dict(MAP='map',SAT='satellite/terrain',FTG='footage (own picture full frame)',PHO='place/period photo',BLR='blurred/toned own photo',
          COL='collage of real sources',ART='art/illustration scene',PAPER='paper sheet/desk',PAGE='the page/screen fills the frame',
          GRID='colour field with grid/pattern',FLAT='flat colour, plain',BLK='black/near-black panel')
FAM = dict(MAP='PICTURE',SAT='PICTURE',FTG='PICTURE',PHO='PICTURE',BLR='PICTURE',COL='PICTURE',ART='PICTURE',PAPER='PAPER',PAGE='PAPER',GRID='FIELD',FLAT='FIELD',BLK='BLACK')
ch_of = lambda r: VIDEOS[r[0]][0]
allr = ROWS; nh = [r for r in ROWS if r[2] != 'HOST']
def share(rows, key, cats):
    out = {}
    for c in CH:
        rs = [r for r in rows if ch_of(r) == c]; n = len(rs); cnt = Counter(key(r) for r in rs)
        out[c] = ({k: 100 * cnt[k] / n for k in cats}, n)
    pooled = {k: sum(out[c][0][k] for c in CH) / len(CH) for k in cats}
    lo = {k: min(out[c][0][k] for c in CH) for k in cats}; hi = {k: max(out[c][0][k] for c in CH) for k in cats}
    return out, pooled, lo, hi
def table(title, rows, key, cats, names):
    out, pooled, lo, hi = share(rows, key, cats)
    s = f"\n### {title}\n\n| | " + " | ".join(f"{AB[c]} (n={out[c][1]})" for c in CH) + " | **pooled** | range |\n|---|" + "---|" * (len(CH) + 2) + "\n"
    for k in cats:
        s += f"| {names[k]} | " + " | ".join(f"{out[c][0][k]:.0f}" for c in CH) + f" | **{pooled[k]:.0f}** | {lo[k]:.0f}-{hi[k]:.0f} |\n"
    return s, pooled
md = "## Measured tables (frames every 2 s; shares in % of frames; pooled = mean of the six channels, each weighted equally)\n"
md += f"\nSample: {len(allr)} frames from 12 videos (Vox 1 video). Talking heads: " + ", ".join(f"{AB[c]} {sum(1 for r in allr if ch_of(r)==c and r[2]=='HOST')}" for c in CH) + ".\n"
s, hostp = table('A. Talking heads among all frames', allr, lambda r: 'HOST' if r[2]=='HOST' else 'X', ['HOST'], SN); md += s
s, shotp = table('B. Shot types (talking heads removed: the part comparable with our videos)', nh, lambda r: r[2], SHOTS, SN); md += s
s, grp = table('C. Grounds (talking heads removed)', nh, lambda r: r[3], GR, GN); md += s
s, famp = table('D. Ground families (talking heads removed)', nh, lambda r: FAM[r[3]], ['PICTURE','PAPER','FIELD','BLACK'],
               dict(PICTURE='PICTURE (map, satellite, footage, photo, blur, collage, art)', PAPER='PAPER (sheet, desk, page fills frame)', FIELD='FIELD (flat colour, with or without grid)', BLACK='BLACK panel'))
md += s
s, accp = table('E. Strong accent in frame (all frames)', allr, lambda r: 'Y' if r[4] else 'N', ['Y'], dict(Y='strong saturated accent')); md += s
# per shot type ground use (pooled over frames, all channels)
md += "\n### F. Which ground each shot type sits on (all non-host frames pooled; n = frames; channels that use it)\n\n| shot type | n | grounds (% of that shot type) | channels |\n|---|---|---|---|\n"
pershot = {}
for k in SHOTS:
    rs = [r for r in nh if r[2] == k]
    if not rs: continue
    cnt = Counter(r[3] for r in rs); n = len(rs)
    pershot[k] = {g: 100 * cnt[g] / n for g in cnt}
    gs = ", ".join(f"{GN[g]} {100*v/n:.0f}" for g, v in cnt.most_common())
    chs = Counter(AB[ch_of(r)] for r in rs)
    md += f"| {SN[k]} | {n} | {gs} | " + ", ".join(f"{c} {v}" for c, v in chs.most_common()) + " |\n"
# runs: ground holds & distinct grounds per sheet (by video and contiguous 2 s samples)
seqs = defaultdict(list)
for r in sorted(ROWS, key=lambda r: (r[0], r[1])): seqs[r[0]].append(r)
holds = defaultdict(list); distinct = defaultdict(list); mapgap = defaultdict(list)
for v, rs in seqs.items():
    c = VIDEOS[v][0]
    # split into passages where gap > 4 s
    pas = [[rs[0]]]
    for a, b in zip(rs, rs[1:]):
        (pas[-1].append(b) if b[1] - a[1] <= 4 else pas.append([b]))
    for p in pas:
        run = 1
        for a, b in zip(p, p[1:]):
            if b[3] == a[3]: run += 1
            else: holds[c].append(run * 2); run = 1
        holds[c].append(run * 2)
        dur = (p[-1][1] - p[0][1] + 2) / 60
        distinct[c].append((len({x[3] for x in p}), dur))
md += "\n### G. Ground hold and variety\n\n| channel | median hold of one ground (s) | longest hold (s) | distinct grounds per minute | map or satellite frames |\n|---|---|---|---|---|\n"
import statistics as st
hold_p = []; dpm_p = []; map_p = []
for c in CH:
    h = sorted(holds[c]); dpm = sum(d for d, _ in distinct[c]) / sum(m for _, m in distinct[c])
    rs = [r for r in nh if ch_of(r) == c]; mp = 100 * sum(r[3] in ('MAP','SAT') or r[2]=='MAP' for r in rs) / len(rs)
    hold_p.append(st.median(h)); dpm_p.append(dpm); map_p.append(mp)
    md += f"| {c} | {st.median(h):.0f} | {max(h)} | {dpm:.1f} | {mp:.0f}% |\n"
md += f"| **pooled** | {st.mean(hold_p):.0f} | | {st.mean(dpm_p):.1f} | {st.mean(map_p):.0f}% |\n"
open('tables.md', 'w').write(md)
import json
json.dump(dict(shot=shotp, ground=grp, family=famp, accent=accp['Y'], host=hostp['HOST'], pershot=pershot,
               hold=st.mean(hold_p), dpm=st.mean(dpm_p), map=st.mean(map_p),
               family_by_channel={c: share(nh, lambda r: FAM[r[3]], ['PICTURE','PAPER','FIELD','BLACK'])[0][c][0] for c in CH},
               shot_by_channel={c: share(nh, lambda r: r[2], SHOTS)[0][c][0] for c in CH}), open('measured.json', 'w'), indent=1)
print(md)
