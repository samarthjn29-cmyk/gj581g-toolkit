import re
FR = [3459, 5265, 6243, 6471, 4990, 5532, 6575]   # frames per act (30 fps)
ts = re.compile(r"(\d+):(\d+):(\d+),(\d+)")
def to_ms(m): h, mi, s, ms = map(int, m.groups()); return ((h * 60 + mi) * 60 + s) * 1000 + ms
def fmt(ms): h, r = divmod(ms, 3600000); m, r = divmod(r, 60000); s, r = divmod(r, 1000); return f"{h:02}:{m:02}:{s:02},{r:03}"
out, n, off = [], 0, 0.0
for i in range(1, 8):
    blocks = re.split(r"\n\s*\n", open(f"srt/{i}.srt", encoding="utf-8-sig").read().replace("\r", "").strip())
    for b in blocks:
        lines = b.split("\n"); k = next(j for j, l in enumerate(lines) if "-->" in l)
        a, z = [to_ms(m) for m in ts.finditer(lines[k])]
        assert z <= FR[i - 1] / 30 * 1000, (i, lines[k])
        n += 1
        out.append(f"{n}\n{fmt(a + round(off))} --> {fmt(z + round(off))}\n" + "\n".join(lines[k + 1:]))
    off += FR[i - 1] / 30 * 1000
open("WCL-E01_full_en.srt", "w", encoding="utf-8").write("\n\n".join(out) + "\n")
print(n, "cues; episode", off / 1000, "s")
