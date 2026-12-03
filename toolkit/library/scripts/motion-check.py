#!/usr/bin/env python3
"""Joins and motion against the six channels (motion and transitions study, 3 Dec 2026; Sam: "Follow the channels").
Measured: four channels join 93-99% of shots with plain hard cuts (PolyMatter and Howtown 75%, the rest slow
dissolves); 1-4 kinds of join per 230 s; dissolves 0.8-2.2 s; designed transitions 0-0.4 per 10 s; grounds held
10-35 s. Our WCL-E02 act 1: 27% hard cuts, 13 kinds, 1.35 designed transitions per 10 s.
Bands for one act (reads transitionIn / transition on each shot; "cut", "lens" or none = hard cut):
  hard cuts >= 75% of joins                                         FAIL below
  kinds of join (cut counts as one) <= 4                            FAIL above
  designed (non-cut, non-dissolve) joins <= 1 per 30 s, and only on shots marked "turn": true   WARN / FAIL above 1 per 20 s
  dissolve duration 0.8-2.2 s (transition.durSec)                   WARN outside
  dissolves 1-3 per act (world changes)                             WARN above 3
  at least one held stretch of >= 10 s on one ground (consecutive shots that keep the ground, or one shot)   WARN if none
usage: motion-check.py ACT.json      exit 1 on FAIL"""
import json, sys
act = json.load(open(sys.argv[1])); beats = act["beats"]
dur = max(b["end"] for b in beats) - min(b["start"] for b in beats)
joins = beats[1:]; n = len(joins)
kind = lambda b: (b.get("transitionIn") or "cut").replace("lens", "cut")
kinds = sorted({kind(b) for b in joins}); cuts = sum(kind(b) == "cut" for b in joins)
diss = [b for b in joins if kind(b) == "dissolve"]
designed = [b for b in joins if kind(b) not in ("cut", "dissolve")]
fails, warns = [], []
if n and cuts / n < 0.75: fails.append(f"hard cuts {cuts}/{n} ({100*cuts//n}%) of joins, channels 75-99%")
if len(kinds) > 4: fails.append(f"{len(kinds)} kinds of join ({', '.join(kinds)}), channels 1-4")
rate = len(designed) / (dur / 30)
if len(designed) > dur / 20: fails.append(f"{len(designed)} designed transitions in {dur:.0f} s (channels at most ~1 per 30 s)")
elif rate > 1: warns.append(f"{len(designed)} designed transitions in {dur:.0f} s, more than 1 per 30 s")
for b in designed:
    if not b.get("turn"): warns.append(f"designed transition '{kind(b)}' into {b['id']} is not on an act turn (mark the shot \"turn\": true or cut)")
for b in diss:
    d = (b.get("transition") or {}).get("durSec", 0)
    if not 0.8 <= d <= 2.2: warns.append(f"dissolve into {b['id']} is {d} s (channels 0.8-2.2 s)")
if len(diss) > 3: warns.append(f"{len(diss)} dissolves (channels 1-3 per act, for world changes)")
gk = lambda b: json.dumps(b.get("ground") or (b.get("props") or {}).get("ground"), sort_keys=True)
best, run_s, prev = 0, 0, None
for b in beats:
    g = gk(b); d = b["end"] - b["start"]
    run_s = run_s + d if (g == prev and g != "null") else d; prev = g; best = max(best, run_s)
if best < 10: warns.append(f"no background held 10 s or more (longest {best:.1f} s; channels hold 10-35 s and change one piece at a time)")
print(f"joins {n}: hard cuts {cuts} ({100*cuts//max(n,1)}%), dissolves {len(diss)}, designed {len(designed)}; kinds {kinds}; longest held background {best:.1f} s")
for w in warns: print("WARN:", w)
for f in fails: print("FAIL:", f)
sys.exit(1 if fails else 0)
