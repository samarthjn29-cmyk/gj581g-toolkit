"""ch6: build timeline_ch6.json from the two takes' word times (13 Dec 2026).
Word gaps over 0.6 s become 0.55 s (Sam: long pauses; rulebook R1). Planned breaths (meta breath: S19, S22, S32, S46)
are set to the length in BREATH instead (may add silence). EDITS per take, in take time: [start, end, new_len] = the gap
start..end is replaced by new_len s of room tone. Apply the same edits to the wavs (check against silencedetect first)."""
import json
KEEP, MAXG, JOIN = 0.55, 0.6, 0.6
BREATH = {('it?', 'Nothing.'): 1.0, ('one.', 'Not'): 1.3, ('red.', 'Green.'): 0.7, ('know.', 'Maybe'): 0.9, ('red.', 'For'): 0.9}
L = json.load(open('/tmp/ch6/work/line_times.json'))
out_w, out_l, edits, off = [], [], {}, 0.0
for take, wf in (('06a_speck', '/tmp/ch6/06a_words.json'), ('06b_fold', '/tmp/ch6/06b_words.json')):
    W = json.load(open(wf)); es = []
    for (w0, a0, b0), (w1, a1, b1) in zip(W, W[1:]):
        g = a1 - b0; new = BREATH.get((w0, w1))
        if new is None and g > MAXG: new = KEEP
        if new is not None and abs(new - g) > 0.02: es.append((round(b0, 3), round(a1, 3), new))
    edits[take] = es
    def tm(t):
        r = 0.0
        for a, b, n in es:
            if t >= b: r += (b - a) - n
            elif t > a: r += max(0.0, (t - a) - n)
        return t - r
    for w, a, b in W: out_w.append([w, round(tm(a) + off, 3), round(tm(b) + off, 3)])
    for k, (tk, a, b) in L.items():
        if tk == take: out_l.append([k, round(tm(a) + off, 3), round(tm(b) + off, 3)])
    off = round(tm(W[-1][2]) + off + JOIN, 3)
    print(take, 'edits', len(es), 'net', round(sum(n - (b - a) for a, b, n in es), 2), 's')
out_l.sort(key=lambda x: x[1])
json.dump({'words': out_w, 'lines': out_l, 'edits': edits, 'join': JOIN}, open('timeline_ch6.json', 'w'))
print('voice ends', out_w[-1][2], 'lines', len(out_l))
