#!/usr/bin/env python3
"""Episode repeat check (Sam, 4 Dec 2026: "Make sure that you only repeat an asset if it has some purpose which only that
asset can fulfil. I don't think the 6 channels we have studied repeat their footage.").

Found when WCL-E02 act 1 v6 reused six of act 2's pictures (the gel-bench and microscope clips, the cathedral drone shot,
the sub-pixel photo, the museum column, Young's 1807 page) and repeat-check.mjs, which looks inside one act only, passed it.

Rule (TOOLBOX hard rule 7): every source file appears in ONE shot of the whole episode. A ground held across consecutive
shots counts once. A second use is allowed only when
  - the shot carries "callback": {"of": "<shot id it returns to>", "why": "<the purpose only this asset can serve>"}
    with a reason of at least 25 characters (the story returns to this very object, page or person, and says so), and the
    source is NOT stock (Pexels, Pixabay, Unsplash, Mixkit, Coverr, Videvo/Videezy): any lab, street or sky clip can be
    replaced by another, so stock never has a purpose only it can serve; or
  - the shot carries "join": "<act and shot it matches>": the exact frame shared across an act join (the last shot of one
    act and the first of the next), stock included.
Archive, documents, portraits and real objects may return under a callback; stock footage and stock photos never repeat.

usage: python3 scripts/episode-repeat-check.py src/episodes/epXX-actYY.json
  Checks the given act against every other act of the same episode (src/episodes/epXX-act*.json). Repeats whose shots all
  sit in other, already locked acts are listed as INFO, not failures (fix them only if Sam asks; a locked act is frozen).
Exit 1 on any FAIL. Run by preflight.sh."""
import glob, json, os, re, sys

STOCK = re.compile(r"pexels|pixabay|unsplash|mixkit|coverr|videvo|videezy", re.I)
FILE = re.compile(r"public/assets/sources/([^\"']+)")

act_path = sys.argv[1]
base = os.path.basename(act_path)
m = re.match(r"(ep\d+)-act\d+\.json$", base)
if not m:
    sys.exit(f"episode-repeat-check: {base} is not an epXX-actYY.json act file")
acts = sorted(glob.glob(os.path.join(os.path.dirname(act_path), m.group(1) + "-act[0-9][0-9].json")))


def files_of(b):
    """source files a shot shows (props, ground, overlay), cut-outs folded onto their parent picture"""
    out = set()
    for f in FILE.findall(json.dumps(b)):
        f = re.sub(r"_(cutout|cutout_full|clipping|halftone|halftone_full|trace|rev|page|line)(?=\.)", "", f)
        f = re.sub(r"\.(png|webm)$", ".jpg", f) if "_cutout" in f else f
        out.add(f)
    return out


uses = {}  # file -> [(act, shot index, shot)]
for ap in acts:
    a = json.load(open(ap))
    prev = set()
    for i, b in enumerate(a["beats"]):
        fs = files_of(b)
        for f in fs:
            if f in prev:  # a ground (or picture) held across consecutive shots counts once
                continue
            uses.setdefault(f, []).append((os.path.basename(ap), i, b))
        prev = fs

fails, infos = [], []
for f, us in sorted(uses.items()):
    if len(us) < 2:
        continue
    stock = bool(STOCK.search(f))
    where = ", ".join(f"{ap.replace('.json', '')}:{b['id']}" for ap, _, b in us)
    for ap, _, b in us[1:]:
        cb, jn = b.get("callback"), b.get("join")
        ok = bool(jn) or (isinstance(cb, dict) and len(str(cb.get("why", ""))) >= 25 and cb.get("of") and not stock
                          and not str(cb.get("why", "")).upper().startswith(("PENDING", "TODO", "TBD")))
        if ok:
            continue
        mine = ap == base or any(ap0 == base for ap0, _, _ in us)
        why = ("stock never repeats (any clip of this kind would do)" if stock and not jn else
               "no callback {of, why >= 25 chars} naming the purpose only this asset serves" if not isinstance(cb, dict) else
               "callback reason missing or too short")
        line = f"{f}: {where} -> {b['id']} in {ap}: {why}" + ("" if ap == base else f" (that act is locked: change the shot in {base})")
        (fails if mine else infos).append(line)

print(f"Episode repeat check {base} ({len(acts)} acts of {m.group(1)}): {len(fails)} FAIL, {len(infos)} INFO (locked acts)")
for x in fails:
    print("  FAIL", x)
for x in infos:
    print("  INFO", x)
sys.exit(1 if fails else 0)
