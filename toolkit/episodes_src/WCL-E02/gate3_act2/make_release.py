"""WCL-E02 act 2 Gate 3 release files (Sam approved 4 Dec 2026).

1. WCL-E02_act02_en.srt: the script's spoken text (British spelling, names as fact-checked: Tait, Frithiof Holmgren),
   timed on Sam's take (word times from ../gate1_act2/act2_words_trimmed.json = 02_shelf_v3 timeline).
   Cues of at most 2 lines x 42 characters, split at sentence/clause breaks, snapped to word boundaries.
   The act ends at 197.95 s; the cut last sentence ("And it starts on the screen in front of you.") is left out.
   Quotes keep their source spelling ("color blindness alone", 2012 paper), as on screen.
2. ../../../library/release/WCL-E02/act02_publish.md: every SRC/MUS/SFX ID in the act, credited from the registry
   mirror (library/scripts/data/registry_values.json). Credits go in the description, never on screen.
"""
import json, re, os
HERE = os.path.dirname(os.path.abspath(__file__))
os.chdir(HERE)
LIB = "../../../library"
END = 189.97  # 6 Dec 2026 re-record (02_shelf_v2), trimmed

lines = []
for row in open("../gate1_act2/act2_lines_timed.md"):
    m = re.match(r"\| (a2-[\w]+) \| ([\d.]+) \| ([\d.]+) \| (.*?) \| .*? \| .*? \|$", row.strip())
    if m:
        lines.append((m.group(1), float(m.group(2)), float(m.group(3)), m.group(4)))
NUM = {"eighteen fifty-five": "1855", "Nineteen eighty-six": "1986"}
FIX = {"First then,": "First, then,", " And it starts on the screen in front of you.": ""}  # 6 Dec: the cut last sentence is not in this act


def clean(t):
    t = re.sub(r"\[[^\]]*\]\s*", "", t)
    for a, b in NUM.items():
        t = t.replace(a, b)
    t = t.replace(" And it starts on the screen in front of you.", "")
    t = t.replace('"He is absent today I hope', '"He is absent today. I hope')
    return re.sub(r"\s+", " ", t).strip()


W = json.load(open("../gate1_act2/act2_words_trimmed.json"))


def chunks(text, maxlen=84):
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
    best = min((i for i, ch in enumerate(c) if ch == " "), key=lambda i: abs(i - len(c) / 2))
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


with open("../WCL-E02_act02_en.srt", "w") as f:
    for i, (a, b, c) in enumerate(cues, 1):
        assert b > a, (a, b, c)
        f.write(f"{i}\n{ts(a)} --> {ts(b)}\n{c.replace(chr(160), ' ')}\n\n")
print("cues", len(cues), "last", cues[-1])

# publish notes
act = json.load(open(f"{LIB}/src/episodes/ep02-act02.json"))
used = sorted(set(re.findall(r"\b(?:SRC|MUS|SFX)-\d{3}\b", json.dumps({k: v for k, v in act.items() if k != "note"}))))
music_ids = {m["id"] for m in act["music"] if "id" in m}
used = [u for u in used if not u.startswith("MUS") or u in music_ids or u == "MUS-011"]
reg = {r[0]: r for r in json.load(open(f"{LIB}/scripts/data/registry_values.json"))["values"][1:] if r}
groups = {"SRC": "Sources used on screen (credit in description, never on screen)", "MUS": "Music", "SFX": "Sound effects"}
out = ["# WCL-E02 act 2 — publish notes (credits for the description)", "",
       'Approved by Sam at Gate 3, 4 Dec 2026 ("Approve"), on act02 v1.', ""]
for g, title in groups.items():
    out += [f"## {title}"]
    for u in used:
        if u.startswith(g):
            r = reg.get(u)
            out.append(f"- {u} · {r[2]} — {r[3] or r[5]}" if r else f"- {u} · NOT IN REGISTRY MIRROR")
    out.append("")
open(f"{LIB}/release/WCL-E02/act02_publish.md", "w").write("\n".join(out))
print("publish ids", len(used), [u for u in used if u not in reg])
