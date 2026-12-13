#!/usr/bin/env python3
"""D30-D33: rulebook checks that had no machine check before (Sam, 13 Dec 2026: "Fill the gaps").

D30 real material share (P1)   time share of real shot types (style sheet `real_types`) >= `real_min`
                               (`real_min_science` for chapters whose meta has "science": true).
D31 picture dated (P3, S5)     every real picture shot (grouped by shot id) carries a source label with a year or TODAY;
                               a label year more than 10 years after a year spoken over the shot, with no LATER / TODAY /
                               RECONSTRUCTION marker, is a WARN to check by eye.
D32 registry (L2)              every media file the chapter builder and mix script open is in the asset registry
                               (library/src/registry/registry.json, rebuilt from the Master_Asset_Registry).
D33 shot plan (A2, A3, P5)     every shot carries "job" (its story job), "changes" (what changes in it) and "layers"
                               (the planes it is built from, at least 2 for a picture shot); two shots in a row with the
                               same job FAIL (A3: a shot that repeats the job before it is cut).
                               These come from the approved beat sheet; the builder copies them into META.

usage: rules-check.py META.json [--words W.json] [--builder doc_chN.py[,header.py,...]] [--registry registry.json]
                      [--real-types a,b,c] [--real-min 0.70] [--real-min-science 0.50]
Plan mode (--plan): run on the beat sheet's plan.json BEFORE asking Sam to approve it; D30 uses planned durations, D31
the planned "label", D32 each shot's "files", D33 is strict. plan-merge.py then copies job / changes / layers / real_share
into the builder's META, so the plan is the one source.
A chapter whose beat sheet was approved before 13 Dec 2026 may set META "legacy_plan": true: D33 then only warns.
Exit 1 on any FAIL.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ap = argparse.ArgumentParser()
ap.add_argument("meta")
ap.add_argument("--words")
ap.add_argument("--builder")
ap.add_argument("--mix", help="the chapter's mix script(s), comma-separated: music and sound pass D32 too (rulebook v6, L2)")
ap.add_argument("--plan", action="store_true", help="the file is the beat sheet's plan.json, checked before Sam approves it")
ap.add_argument("--registry", default=os.path.join(HERE, "..", "src", "registry", "registry.json"))
ap.add_argument("--real-types", default="place,document,portrait,painting,object,footage,collage")
ap.add_argument("--real-min", type=float, default=0.70)
ap.add_argument("--real-min-science", type=float, default=0.50)  # Sam, 13 Dec 2026: "Science chapters 50%"
a = ap.parse_args()

m = json.load(open(a.meta))
shots = m["shots"]
REAL = {t.strip() for t in a.real_types.split(",") if t.strip()}
CARDS = {"chapter_card", "quote_card", "card"}
fails, warns = [], []

# ---- D30 real material share
body = [s for s in shots if s["type"] not in CARDS]
tot = sum(s["dur"] for s in body) or 1.0
real = sum(s["dur"] * float(s.get("real_share", 1.0 if s["type"] in REAL else 0.0)) for s in body)
share = real / tot
floor = a.real_min_science if (m.get("science") and a.real_min_science is not None) else a.real_min
line = f"D30 real material {share:.0%} of picture time (floor {floor:.0%}{', science chapter' if m.get('science') else ''})"
if share < floor - 1e-9:
    fails.append(line + ": swap made shots for real pictures, or count a diagram drawn over a real plate with its "
                 "\"real_share\" (0-1)")
else:
    print("  ok " + line)

# ---- D31 every real picture is dated; label year vs spoken year
YEAR = re.compile(r"\b(1[4-9]\d\d|20\d\d)\b")
MARK = re.compile(r"\b(TODAY|LATER|RECONSTRUCTION|AI RECONSTRUCTION|ILLUSTRATION)\b", re.I)
words = json.load(open(a.words)) if a.words else []
by_id = {}
for s in shots:
    by_id.setdefault(s["id"], []).append(s)
for sid, parts in by_id.items():
    if parts[0]["type"] not in REAL or parts[0]["type"] == "collage":
        continue
    labels = [t.get("text", "") for p in parts for t in p.get("text", []) if t.get("kind") == "source_label"]
    labels += [p["label"] for p in parts if p.get("label")]  # plan.json carries the planned label as "label"
    if not any(YEAR.search(l) or MARK.search(l) for l in labels):
        if any(p.get("undated_ok") for p in parts):
            continue
        fails.append(f"D31 {sid} ({parts[0]['type']}) has no dated source label: add the picture's date or TODAY "
                     "(or META undated_ok with the reason, for a picture whose date is unknown)")
        continue
    if words and "t0" in parts[0]:
        t0 = min(p["t0"] for p in parts); t1 = max(p["t0"] + p["dur"] for p in parts)
        spoken = [int(y) for w, ws, we in words if t0 - 1 <= ws <= t1 for y in YEAR.findall(str(w))]
        for l in labels:
            ly = [int(y) for y in YEAR.findall(l)]
            if spoken and ly and not MARK.search(l) and min(ly) > max(spoken) + 10:
                warns.append(f"D31 {sid} label year {min(ly)} is {min(ly) - max(spoken)} years after the year spoken "
                             f"({max(spoken)}): check by eye that the label says it is later (P3)")
if not any(f.startswith("D31") for f in fails):
    print("  ok D31 every real picture carries a dated label")

# ---- D32 registry
if a.plan or a.builder:
    reg = json.load(open(a.registry))["assets"]
    def stem(n): return re.sub(r"\.[^.]+$", "", os.path.basename(n.rstrip("/"))).lower()
    names = {os.path.basename(p.rstrip("/")).lower() for x in reg.values() for p in x.get("paths", []) + [x.get("drive", "")] if p}
    stems = {k: [stem(p) for p in x.get("paths", []) + [x.get("drive", "")] if p] + [x.get("name", "").lower()] for k, x in reg.items()}
    def id_named(f):
        # "<ID>_<rest>.ext" (rulebook v6, L2: library files are named by their ID) passes when the ID has a row and
        # <rest> matches one of that row's file names; so a file can't borrow another asset's ID (SFX-031 room tone vs train, 13 Dec)
        m = re.match(r"^([A-Z]{2,4}-\d{3})_(.+)$", f, re.I)
        if not m or m.group(1).upper() not in reg: return False
        rest = stem(m.group(2)).replace("-", "_")
        return any(rest and (rest in t.replace("-", "_") or t.replace("-", "_") in rest) for t in stems[m.group(1).upper()] if len(t) > 3)
    if a.plan:  # the plan lists each shot's files
        src = "\n".join(f'"{x}"' for sh in shots for x in sh.get("files", []))
    else:
        src = "\n".join(open(b).read() for b in (a.builder + ("," + a.mix if a.mix else "")).split(","))  # builder (+ header it execs) + mix
    # string literals (f-strings too) that end in a media file name; {...} parts become wildcards
    lits = set(re.findall(r"[\"'/}]([\w\-.{}]+\.(?:jpe?g|png|tiff?|webp|mp4|mov|webm|flac|wav|mp3|m4a))\b", src, re.I))
    # Sam's narration takes (NAR rows live on Drive only) and render outputs are not library assets
    outputs = {"act.mp4", "act_audio.wav", "mix.wav", "mix_raw.wav"}
    files = sorted(f for f in lits if not re.match(r"^\d\d_\w*\.(wav|mp3)$", f, re.I) and f.lower() not in outputs
                   and not f.startswith("_") and not re.match(r"^[{}\w]*\}\.\w+$", f) or re.match(r"^[A-Z]{2,4}-\d{3}_", f))
    missing = []
    for f in files:
        if id_named(f):
            continue
        if "{" in f or "}" in f:
            rx = re.compile("^" + ".*".join(re.escape(x) for x in re.split(r"\{[^}]*\}|[{}]", f.lower())) + "$")
            if not any(rx.match(n) for n in names):
                missing.append(f)
        elif f.lower() not in names:
            missing.append(f)
    what = "the plan" if a.plan else " + ".join(b.split("/")[-1] for b in (a.builder + ("," + a.mix if a.mix else "")).split(",")[:2])
    if missing:
        fails.append(f"D32 {len(missing)} of {len(files)} media files in {what} have no registry row "
                     f"(L2): {', '.join(missing[:12])}{' ...' if len(missing) > 12 else ''}. Add them to the "
                     "Master_Asset_Registry, then rebuild registry.json (registry-build.mjs)")
    else:
        print(f"  ok D32 all {len(files)} media files in {what} are registered")
    if a.builder and not a.mix:
        fails.append("D32 MIX= not set: pass the chapter's mix script so its music and sound are checked too (rulebook v6, L2)")
else:
    fails.append("D32 not run: pass BUILDER=<the chapter builder .py> so every file it opens is checked against the registry")

# ---- D33 job / changes / layers per shot
plan_bad, prev_job = [], None
for sid, parts in by_id.items():
    s = parts[0]
    if s["type"] in CARDS:
        continue
    miss = [k for k in ("job", "changes") if not str(s.get(k, "")).strip()]
    lay = s.get("layers") or []
    if len(lay) < 2:
        miss.append("layers (2+)")
    if miss:
        plan_bad.append(f"{sid}: {', '.join(miss)}")
    job = str(s.get("job", "")).strip().lower()
    if job and job == prev_job:
        fails.append(f"D33 {sid} repeats the job of the shot before it ('{job}'): cut it or give it its own job (A3)")
    prev_job = job or prev_job
if plan_bad:
    msg = (f"D33 {len(plan_bad)} shots lack their beat-sheet plan in META (job, what changes, layers; A2, A3, P5): "
           + "; ".join(plan_bad[:8]) + (" ..." if len(plan_bad) > 8 else ""))
    (warns if m.get("legacy_plan") and not a.plan else fails).append(msg + (" [legacy_plan: warning only]" if m.get("legacy_plan") else ""))
elif not any(f.startswith("D33") for f in fails):
    print("  ok D33 every shot has a job, a change and 2+ layers")

for w in warns:
    print("WARN " + w)
for f in fails:
    print("FAIL " + f)
sys.exit(1 if fails else 0)
