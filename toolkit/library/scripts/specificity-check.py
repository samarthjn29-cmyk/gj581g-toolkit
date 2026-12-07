#!/usr/bin/env python3
"""specificity-check.py ACT.json [--max 10]

Sam, 6 Dec 2026 ("bring them more closer to the six channels"; gap study styles/E02_VISUAL_GAP_STUDY_2026-12-06.md, he
chose "Stock cap + archives"): the channels' modern footage is "own footage" 93% of the time, i.e. footage of the very
event, place, person or thing of the line. Generic stock that only illustrates a word (a pipette, an LED wall, rice, a
phone) filled 43% of WCL-E02 act 1 and 27% of act 2, and no band could see it.

Counts each shot's screen time by what its pictures are, from the registry (scripts/data/registry_values.json):
  stock     every picture source of the shot is a stock-library row (Pexels, Pixabay, Unsplash, Mixkit, Coverr, Videvo)
  specific  at least one picture source is not stock (archive, museum, our own footage or photo, a map, a document)
  none      no picture source (words on a panel, drawn plate, simulation)
A stock shot counts as specific only with  "specific": {"why": "...>= 25 chars: the clip shows the very thing ..."}
(e.g. footage of the actual place today); the Designer checks every such claim on the still.
FAIL when stock time is above --max % of the act (default 20: the channels' median video is ~17% generic picture frames, blind-panel study 6 Dec 2026; Sam: "Stock limit up to 20%"). Prints the stock shots longest first, as the swap list.
"""
import json, os, re, sys

MAX = float(sys.argv[sys.argv.index("--max") + 1]) if "--max" in sys.argv else 20.0
act_path = [a for a in sys.argv[1:] if a.endswith(".json")][0]
HERE = os.path.dirname(os.path.abspath(__file__))
reg = {r[0]: r for r in json.load(open(os.path.join(HERE, "data", "registry_values.json")))["values"][1:] if r}
STOCK = re.compile(r"pexels|pixabay|unsplash|mixkit|coverr|videvo|videezy", re.I)
act = json.load(open(act_path))
MADE = {"SRC-167"}
total = stock = none = 0.0
rows = []
capfails = []
for b in act["beats"]:
    dur = b["end"] - b["start"]
    total += dur
    body = json.dumps({k: v for k, v in b.items() if k not in ("assets", "note")})
    srcs = set(re.findall(r"SRC-\d{3}", body)) | {a for a in b.get("assets", []) if a.startswith("SRC-")}
    if not srcs:
        none += dur
        continue
    # SRC-167 is the linocut press's own prints (our drawings and our prints of registered evidence): made, never stock,
    # though its register row names Pexels for one print's source (7 Dec 2026, act 4 linocut rebuild)
    is_stock = [s not in MADE and bool(STOCK.search(" ".join(str(x) for x in reg.get(s, [])[:5]))) for s in srcs]
    claim = b.get("specific") or {}
    if all(is_stock) and not (isinstance(claim, dict) and len(claim.get("why", "")) >= 25):
        stock += dur
        rows.append((dur, b["id"], sorted(srcs)))
        caps = [l for l in (b.get("overlay") or {}).get("labels", []) if isinstance(l, dict) and l.get("device") not in ("name", "date") and (l.get("size") or 32) >= 30 and len((l.get("text") or "").split()) >= 3]
        if caps:
            capfails.append(f"{b['id']}: caption over stock '{caps[0].get('text','')[:40]}' (stock never under a caption that makes it look specific)")
share = 100 * stock / total if total else 0
print(f"specificity {os.path.basename(act_path)}: generic stock {share:.0f}% of {total:.0f} s (cap {MAX:.0f}%), no picture {100 * none / total:.0f}%")
for dur, sid, srcs in sorted(rows, reverse=True):
    print(f"  stock {dur:5.1f} s  {sid}  {', '.join(srcs)}")
for c in capfails:
    print("FAIL", c)
if capfails and share <= MAX:
    sys.exit(1)
if share > MAX:
    print(f"FAIL: generic stock {share:.0f}% > {MAX:.0f}%: swap the longest stock shots for the very thing (archive, museum, our own footage) or mark a true one 'specific' with its reason")
    sys.exit(1)
print("ok")
