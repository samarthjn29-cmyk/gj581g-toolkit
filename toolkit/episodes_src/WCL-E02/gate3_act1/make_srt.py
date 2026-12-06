"""WCL-E02 act 1 captions (WCL-E02_act01_en.srt) on Sam's 6 Dec 2026 re-record (01_fragments_v2, used as recorded):
the script's spoken text (story/WCL-E02_script_v5.json, scene 1), each line timed on the new words, then cut into cues of
at most 2 lines x 42 characters exactly as act 2's release script does (gate3_act2/make_release.py)."""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
END = 999.0
NUM = {"Nineteen ninety-five": "1995", "nineteen ninety-five": "1995", "a hundred and fifty": "150"}
S = json.load(open("../story/WCL-E02_script_v5.json"))
L = [l for l in S["lines"] if l["scene"] == 1]
_W = json.load(open("../voice/01_fragments_v2_words.json"))
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())
import difflib
def _toks(t):
    t = re.sub(r"\[[^\]]*\]\s*", "", t)
    for x, y in [("Nineteen ninety-five", "1995"), ("nineteen ninety-five", "1995"), ("a hundred and fifty", "150")]:
        t = t.replace(x, y)
    return [norm(w) for w in t.replace("-", " ").split() if norm(w)]
sc, owner = [], []
for k, l in enumerate(L):
    for w in _toks(l["say"]):
        sc.append(w); owner.append(k)
tk = [norm(w[0]) for w in _W]
tk2 = []
for w in _W:  # the take's hyphenated words count as two, like the script's
    tk2 += [(norm(p), w) for p in w[0].replace("-", " ").split() if norm(p)]
sm = difflib.SequenceMatcher(None, sc, [x[0] for x in tk2], autojunk=False)
span = {}
for blk in sm.get_matching_blocks():
    for q in range(blk.size):
        k = owner[blk.a + q]; w = tk2[blk.b + q][1]
        a0, b0 = span.get(k, (w[1], w[2]))
        span[k] = (min(a0, w[1]), max(b0, w[2]))
lines = [(l["id"], span[k][0], span[k][1], l["say"]) for k, l in enumerate(L) if k in span]
assert len(lines) == len(L), [l["id"] for k, l in enumerate(L) if k not in span]
def clean(t):
    t = re.sub(r"\[[^\]]*\]\s*", "", t)
    for a, b in NUM.items():
        t = t.replace(a, b)
    t = t.replace(" And it starts on the screen in front of you.", "")
    t = t.replace('"He is absent today I hope', '"He is absent today. I hope')
    return re.sub(r"\s+", " ", t).strip()


W = json.load(open("../voice/01_fragments_v2_words.json"))


def chunks(text, maxlen=80):
    # split at sentence ends, then clause breaks, to pieces <= maxlen
    text = text.replace("P. G. Tait", "P.\u00a0G.\u00a0Tait")
    parts = re.split(r'(?<=[.?!…"]) +(?=[A-Z"0-9])', text)
    out = []
    for p in parts:
        while len(p) > maxlen:
            cut = max((m.end() for m in re.finditer(r"[,;:]\s|\.\.\.\s|\s(?=and |but |so |about |with |in |on |to )", p[:maxlen])), default=0)
            if cut < 20:
                cut = p[:maxlen].rfind(" ")
            out.append(p[:cut].strip()); p = p[cut:].strip()
        out.append(p)
    # merge tiny neighbours
    merged = []
    for c in out:
        if merged and len(merged[-1]) + 1 + len(c) <= 40:
            merged[-1] += " " + c
        else:
            merged.append(c)
    return merged


def wrap(c, n=42):
    if len(c) <= n:
        return c
    ok = [i for i, ch in enumerate(c) if ch == " " and i <= n and len(c) - i - 1 <= n]
    best = min(ok or [i for i, ch in enumerate(c) if ch == " "], key=lambda i: abs(i - len(c) / 2))
    a, b = c[:best], c[best + 1:]
    assert len(a) <= n and len(b) <= n, c
    return a + "\n" + b


cues = []
for lid, s, e, t in lines:
    t = clean(t)
    if s >= END:
        continue
    e = min(e, END)
    ws = [x for x in W if x[1] >= s - 0.08 and x[2] <= e + 0.08]
    cs = chunks(t)
    total = sum(len(c) for c in cs)
    acc, t0 = 0, s
    for i, c in enumerate(cs):
        acc += len(c)
        if i == len(cs) - 1:
            t1 = e
        else:
            target = s + (e - s) * acc / total
            # snap to the end of the nearest word
            t1 = min((x[2] for x in ws), key=lambda v: abs(v - target)) if ws else target
        cues.append([round(t0, 2), round(t1, 2), wrap(c)])
        if i < len(cs) - 1:
            nxt = [x[1] for x in ws if x[1] >= t1 - 1e-6]
            t0 = nxt[0] if nxt else t1

US = re.compile(r"\b(color|colors|honor|center|gray|analyze|meter|favorite|neighbor)\b")
for a, b, c in cues:
    for m in US.finditer(c):
        if '"cannot be attributed' not in c and "attributed to color" not in c.replace("\n", " "):
            raise SystemExit(f"US spelling outside a quote: {c!r}")


def ts(x):
    ms = int(round(x * 1000)); h, ms = divmod(ms, 3600000); m, ms = divmod(ms, 60000); s, ms = divmod(ms, 1000)
    return f"{h:02}:{m:02}:{s:02},{ms:03}"


with open("../WCL-E02_act01_en.srt", "w") as f:
    for i, (a, b, c) in enumerate(cues, 1):
        assert b > a, (a, b, c)
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c.replace(chr(160), ' ')}\n\n")
print("cues", len(cues), "last", cues[-1])


