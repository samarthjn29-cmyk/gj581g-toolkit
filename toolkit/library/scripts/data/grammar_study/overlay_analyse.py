#!/usr/bin/env python3
"""Overlay study tables (3 Dec 2026, CHANNEL_GRAMMAR "What sits on top"): reads the by-eye per-frame tables
scripts/data/overlay_frames_2026-12-03.csv (156 channel frames, 26 per channel, talking heads excluded) and
scripts/data/overlay_ours_2026-12-03.csv (WCL-E02 acts 1 and 2 look-sheet frames, coded the same way), prints the
markdown tables and writes the bands overlay-check.py uses to scripts/data/overlay_bands_2026-12-03.json.
Definitions (one coder, by eye, at 3x on the 192x108 study cells; ours at 600x338 from the 1920x1080 stills):
  text_elements  separate designed text items on top of the picture (a word group in one box = 1; a title with its
                 subtitle = 1; chart axis labels = 1). Text that belongs to the picture (a page's own print, a sign
                 in the footage, a web page's UI, a channel logo bug) is not counted.
  marks          non-text things laid on top: inset, extra card over a picture, ring, arrow, leader, highlight,
                 pin set (identical pins = 1), badge, icon, bar/ring/column drawn over footage. The shot's subject
                 itself (the page card, the chart on its own ground) is not a mark.
  overlays       text_elements + marks.
  text heights   cap height of the element's main letters as % of frame height (largest and smallest on the frame).
  fill           FULL = the picture, page, footage or drawn scene fills the frame; PILLAR = archive at its own 4:3
                 shape on black; OPEN = drawn/placed subject on its own ground with no box (chart on paper, title on
                 black, cut-outs on a field); CARD = the subject sits in a box/window on a ground (card_share = its
                 area as % of the frame; the largest card when there are several)."""
import csv, json, os, statistics as st, collections, math
HERE = os.path.dirname(os.path.abspath(__file__)); DATA = os.path.dirname(HERE)
ORDER = ['Vox', 'Johnny Harris', 'PolyMatter', 'Search Party', 'Phil Edwards', 'Howtown']
def q(v, p):
    v = sorted(v)
    if not v: return None
    k = (len(v) - 1) * p; f = math.floor(k); c = math.ceil(k)
    return v[f] + (v[c] - v[f]) * (k - f)
def num(x): return float(x) if x not in ('', None) else None
ch = list(csv.DictReader(open(os.path.join(DATA, 'overlay_frames_2026-12-03.csv'))))
ours = list(csv.DictReader(open(os.path.join(DATA, 'overlay_ours_2026-12-03.csv'))))
def summ(rows):
    o = [int(r['overlays']) for r in rows]; t = [int(r['text_elements']) for r in rows]; m = [int(r['marks']) for r in rows]
    b = [int(r['boxed_text']) for r in rows]
    tmin = [num(r['text_min_pct']) for r in rows if num(r['text_min_pct']) is not None]
    tmax = [num(r['text_max_pct']) for r in rows if num(r['text_max_pct']) is not None]
    fill = collections.Counter(r['fill'] for r in rows); n = len(rows)
    cards = [num(r['card_share_pct']) for r in rows if r['fill'] == 'CARD']
    return dict(n=n, ov_med=q(o, .5), ov_p90=q(o, .9), ov_max=max(o), ov0=100 * sum(1 for x in o if x == 0) / n,
                ov_le1=100 * sum(1 for x in o if x <= 1) / n, ov_le2=100 * sum(1 for x in o if x <= 2) / n,
                tx_med=q(t, .5), tx_p90=q(t, .9), mk_med=q(m, .5), mk_p90=q(m, .9), boxed_share=100 * sum(1 for x in b if x) / n,
                with_text=100 * len(tmin) / n, tmin_med=q(tmin, .5), tmin_p10=q(tmin, .1), tmin_min=min(tmin) if tmin else None,
                tmax_med=q(tmax, .5), full=100 * fill['FULL'] / n, pillar=100 * fill['PILLAR'] / n, open=100 * fill['OPEN'] / n,
                card=100 * fill['CARD'] / n, card_med=q(cards, .5), card_min=min(cards) if cards else None, card_n=len(cards))
by = {c: summ([r for r in ch if r['channel'] == c]) for c in ORDER}
pool = summ(ch)
mean = {k: sum(by[c][k] for c in ORDER) / 6 for k in ('full', 'pillar', 'open', 'card', 'ov0', 'ov_le1', 'ov_le2', 'boxed_share')}
act = {a: summ([r for r in ours if r['act'] == a]) for a in sorted(set(r['act'] for r in ours))}
f = lambda x, d=1: '-' if x is None else (f"{x:.{d}f}".rstrip('0').rstrip('.') if d else f"{x:.0f}")
print("| | " + " | ".join(ORDER) + " | **pooled** | " + " | ".join(act) + " |")
print("|---" * (8 + len(act)) + "|")
rowsdef = [("frames", 'n', 0), ("overlays per frame, median", 'ov_med', 1), ("overlays per frame, 90th pct", 'ov_p90', 1), ("most on one frame", 'ov_max', 0),
           ("frames with nothing on top %", 'ov0', 0), ("frames with 0-1 overlays %", 'ov_le1', 0), ("frames with 0-2 overlays %", 'ov_le2', 0),
           ("text elements, median", 'tx_med', 1), ("text elements, 90th pct", 'tx_p90', 1), ("marks, median", 'mk_med', 1), ("marks, 90th pct", 'mk_p90', 1),
           ("frames with a boxed chip/pill/tag %", 'boxed_share', 0), ("frames with any text %", 'with_text', 0),
           ("smallest text, median (% of frame height)", 'tmin_med', 1), ("smallest text, 10th pct", 'tmin_p10', 1), ("smallest text seen", 'tmin_min', 1),
           ("largest text, median", 'tmax_med', 1), ("FULL bleed %", 'full', 0), ("archive at its own 4:3 (PILLAR) %", 'pillar', 0), ("OPEN (subject on its own ground) %", 'open', 0),
           ("CARD (boxed subject on a ground) %", 'card', 0), ("card size when a card is used, median % of frame", 'card_med', 0), ("smallest card %", 'card_min', 0)]
for lab, k, d in rowsdef:
    print(f"| {lab} | " + " | ".join(f(by[c][k], d) for c in ORDER) + f" | **{f(pool[k], d)}** | " + " | ".join(f(act[a][k], d) for a in act) + " |")
print("\nchannel means of shares:", {k: round(v, 1) for k, v in mean.items()})
# bands: the channels' 90th percentile and median, pooled over 156 frames (26 per channel, equal weight)
bands = {
    "measured_on": "2026-12-03", "max_age_days": 35,
    "source": "CHANNEL_GRAMMAR 'What sits on top': 156 channel frames (26 per channel, stratified by shot type, talking heads excluded), by eye; scripts/data/overlay_frames_2026-12-03.csv",
    "overlays_per_shot": {"median": pool['ov_med'], "p90": pool['ov_p90'], "max_seen": pool['ov_max'],
                          "rule": "WARN above the median, FAIL above the 90th percentile (counted at the shot's busiest moment)"},
    "act_median_overlays_max": pool['ov_p90'] / 2 if pool['ov_med'] < 1 else pool['ov_med'] + 1,
    "text_elements_per_shot": {"median": pool['tx_med'], "p90": pool['tx_p90']},
    "min_text_cap_pct": {"median_of_smallest": pool['tmin_med'], "p10": pool['tmin_p10'],
                         "gate_cap_px_1080": 22, "gate_font_px_1080": 32,
                         "why": "phone legibility: a 6.1-inch phone shows the 1080p frame about 64 mm tall; 22 px caps = 2.0% of the height = about 1.3 mm, the smallest size the channels set their own designed words (median of each frame's smallest text 2.5%; captions and datelines 2.5-3%). Credit lines under 2% exist (Howtown micrograph credits, Vox photo credits) but carry nothing the viewer must read."},
    "full_bleed_share": {"pooled": pool['full'], "channel_mean": mean['full'], "with_pillar": pool['full'] + pool['pillar'],
                         "ch_min": min(by[c]['full'] for c in ORDER), "ch_max": max(by[c]['full'] for c in ORDER)},
    "card_share": {"median_when_used": pool['card_med'], "min_seen": pool['card_min'], "frames_pct": pool['card'],
                   "ch_max_pct": max(by[c]['card'] for c in ORDER)},
    "per_channel": by, "pooled": pool, "ours": act,
}
json.dump(bands, open(os.path.join(DATA, 'overlay_bands_2026-12-03.json'), 'w'), indent=1, default=float)
