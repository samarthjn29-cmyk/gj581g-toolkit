#!/usr/bin/env python3
"""What is behind the subject, measured against the six channels (rules/CHANNEL_GRAMMAR.md, 3 Dec 2026).
Each shot of the act gets a shot type and a ground class (scripts/grammar.py). The act must sit where the channels sit:

  1. Ground families by screen time (bands from 571 measured channel frames, talking heads removed):
       PICTURE (map, satellite, footage, photo, blur, collage, art)  pooled 66%   band 51-81
       PAPER   (paper sheet/desk, the page filling the frame)          pooled 20%   band  5-35
       FIELD   (flat colour, with or without grid; the theme canvas)    pooled  4%   band  0-19
       BLACK   (near-black panel)                                      pooled  9%   band  0-24
     PASS inside the band; WARN outside it but inside one channel's own range (say which channel you imitate);
     FAIL outside both.
  2. Each shot's ground is one the channels use for that shot type (grammar table F): PASS if measured (>= 5% of that
     type's frames), WARN if only one study example attests it (named), FAIL if no channel does it.
  3. A colour field holds one shot and hands back to a picture (PolyMatter's red chart field, Search Party's panel):
     FIELD twice in a row is a FAIL.
  4. Variety: the channels change ground class 1.4-7.6 times a minute (pooled 4.4; PolyMatter 1.4 ... Phil Edwards 7.6);
     under 1.4 is a FAIL (one ground carries the act), over 7.6 a WARN.
  5. Ground claims are verified (grammar.ground_check, alignment audit 3 Dec 2026): a picture ground must point at a
     registered, Active real source and file (not a texture, not a flat image); a collage counts as a picture only when
     3+ registered sources cover half the frame or more; a groundClass override needs groundClassWhy and cannot claim a
     picture the spec cannot back. A failed claim is a FAIL and the shot is counted as what it really shows.
  6. Overrides are listed; more than a third of the shots overridden is a WARN (the grammar is read from the component).
usage: ground-mix-check.py ACT.json      exit 1 on any FAIL"""
import os
import json, sys
from grammar import BANDS, shots, band_verdict, FAMILY, SHOT_NAMES, GROUND_NAMES, ground_check, overridden

act = json.load(open(sys.argv[1])); S = shots(act)
total = sum(s[4] for s in S) or 1
fails, warns = [], []
seen, ov = set(), []
for b in act["beats"]:
    sid = b.get("shot") or b.get("id")
    if sid in seen: continue
    seen.add(sid)
    for p in ground_check(b)[1]: fails.append(f"{sid}: {p}")
    if overridden(b): ov.append(f"{sid} ({', '.join(overridden(b))})")
print(f"overrides: {len(ov)} of {len(S)} shots" + (": " + "; ".join(ov) if ov else ""))
if len(ov) * 3 > len(S): warns.append(f"{len(ov)} of {len(S)} shots override the grammar's own reading; each needs its reason and the Designer checks it on the still")
for sid, comp, st, gc, sec in S:
    att = BANDS["attested"].get(st, {}); stud = BANDS["attested_study"].get(st, {})
    if st == "ILL": verdict = "ILL"           # drawn plates: counted against the ~15% drawn share (TOOLBOX hard rule 4)
    elif gc in att: verdict = "ok"
    elif gc in stud: verdict = "WARN"; warns.append(f"{sid}: {SHOT_NAMES[st]} on {GROUND_NAMES[gc]} is attested once only: {stud[gc]}")
    else:
        verdict = "FAIL"
        fails.append(f"{sid}: {SHOT_NAMES[st]} on {GROUND_NAMES[gc]}: no channel does this; they use "
                     + ", ".join(f"{GROUND_NAMES[g]} {v:.0f}%" for g, v in sorted(att.items(), key=lambda x: -x[1])))
    print(f"{verdict:5} {FAMILY[gc]:8} {gc:5} {st:4} {sid:16} {comp or '-':20} {sec:5.1f}s")
print()
SAME_TOPIC = {}
try:
    _ep = json.load(open([q for q in sys.argv[1:] if q.endswith('.json')][0])).get("episodeId", "").split("-act")[0]
    _lf = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "episodes_src", _ep, "look_system.json")
    _ls = json.load(open(_lf)) if os.path.exists(_lf) else {}
    SAME_TOPIC = _ls.get("same_topic_bands", {})
    # Sam's per-act decision on the drawn share (WCL-E02 act 4 Gate 1, 7 Dec 2026: "Accept 76.5%"): an act override band
    # {family: [lo, hi, "who decided, when, in his words"]}; a share inside it is a WARN naming the decision, never a silent pass
    _aid = json.load(open([q for q in sys.argv[1:] if q.endswith('.json')][0])).get("episodeId", "")
    ACT_OVERRIDE = _ls.get("act_overrides", {}).get(_aid, {})
except Exception: ACT_OVERRIDE = {}
for fam, band in BANDS["family"].items():
    share = 100 * sum(s[4] for s in S if FAMILY[s[3]] == fam) / total
    v = band_verdict(share, band)
    line = f"{fam:8} {share:5.1f}% of screen time (channels pooled {band['pooled']:.0f}%, band {band['lo']:.0f}-{band['hi']:.0f}, one channel {band['ch_min']:.0f}-{band['ch_max']:.0f}): {v}"
    # same-topic bands (7 Dec 2026): an episode's look system may carry channel videos ON ITS OWN TOPIC, measured the same way;
    # a share outside the six-channel band but inside a same-topic video's measured share is a WARN that names that video.
    st = SAME_TOPIC.get(fam)
    if v == "FAIL" and st and share <= st[1]:
        v = "WARN"; line = line[: line.rfind(":")] + f": WARN (same-topic: {st[2]})"
    ov_ = ACT_OVERRIDE.get(fam)
    if v == "FAIL" and ov_ and ov_[0] <= share <= ov_[1]:
        v = "WARN"; line = line[: line.rfind(":")] + f": WARN (act override: {ov_[2]})"
    print(line)
    if v == "FAIL": fails.append(line)
    elif v == "WARN": warns.append(line)
A_SHOT = {x['id']: x for x in json.load(open([q for q in sys.argv[1:] if q.endswith('.json')][0]))['beats']}
for a, b in zip(S, S[1:]):
    if FAMILY[a[3]] == FAMILY[b[3]] == "FIELD":
        # same-topic study (7 Dec 2026): Vox, Color names, about 0:50-2:00, and Howtown, Dog vision, about 0:55-2:20, hold ONE dark
        # graphic ground across a run of chart shots. Two data shots on the same graphic ground in a row are a held chart build: WARN.
        same = A_SHOT.get(a[0], {}); nxt = A_SHOT.get(b[0], {})
        if same.get("shotType") == nxt.get("shotType") == "DAT" and same.get("themeId") == nxt.get("themeId"):
            warns.append(f"one graphic ground held across two chart shots: {a[0]} -> {b[0]} (Vox Color names, Howtown Dog vision)")
        else: fails.append(f"colour field twice in a row: {a[0]} -> {b[0]}")
changes = sum(1 for a, b in zip(S, S[1:]) if a[3] != b[3]); per_min = changes / (total / 60)
gpm = BANDS["grounds_per_minute"]
line = f"ground changes {per_min:.1f} a minute (channels {gpm['ch_min']}-{gpm['ch_max']}, pooled {gpm['pooled']})"
print(line)
if per_min < gpm["ch_min"]: fails.append(line)
elif per_min > gpm["ch_max"]: warns.append(line + ": busier than any channel; they hold a ground and change it by builds")
for w in warns: print("WARN:", w)
for f in fails: print("FAIL:", f)
print(f"ground mix: {len(S)} shots, {len(fails)} FAIL, {len(warns)} WARN; {'FAIL' if fails else 'ok'}")
sys.exit(1 if fails else 0)
