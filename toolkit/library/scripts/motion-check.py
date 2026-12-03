#!/usr/bin/env python3
"""Joins and motion against the six channels (motion and transitions study, 3 Dec 2026; Sam: "Follow the channels").
Measured: four channels join 93-99% of shots with plain hard cuts (PolyMatter and Howtown 75%, the rest slow
dissolves); 1-4 kinds of join per 230 s; dissolves 0.8-2.2 s; designed transitions 0-0.4 per 10 s (dissolves included;
designed effects other than dissolves at most 0.3 per 10 s, Howtown); grounds held 10-35 s. Our WCL-E02 act 1: 27% hard
cuts, 13 kinds, 1.35 designed transitions per 10 s.
Bands for one act (reads transitionIn on each shot, as Episode.tsx does; none or "cut" = hard cut):
  hard cuts >= 75% of joins                                         FAIL below
  kinds of join (cut counts as one) <= 4                            FAIL above
  designed (non-cut, non-dissolve) joins: only on shots marked "turn": true, at most 1 per 30 s      FAIL otherwise
  "turn": true marks the act's real turns: at most 2 besides the act's first shot                   FAIL above
  dissolve duration 0.8-2.2 s (transition.durSec)                   FAIL outside (no channel dissolves outside it)
  dissolves 1-3 per act (world changes)                             WARN above 3, FAIL above 0.4 per 10 s (PolyMatter)
  white flash (transitionIn "flash") at most 1 per act              FAIL above
  rhythmic burst (3+ shots in a row each 0.6 s or shorter, or a "static" burst) at most 1 per act, 1-4 s long   FAIL above 1, WARN over 4 s
  at least one held stretch of >= 10 s on one ground (consecutive shots that keep the ground, or one shot)   WARN if none
Alignment audit, 3 Dec 2026 (ALIGNMENT_AUDIT_2026-12-03.md): "lens" (TRN-017 LensSettle, a cut that settles through a
lens) is a designed join, not a plain hard cut, so it no longer counts toward the hard-cut share; "turn": true on every
shot no longer excuses designed transitions; a designed transition off a turn is a FAIL (CHANNEL_GRAMMAR "Joins and
motion" rule 1: "only on an act turn"); dissolve length outside 0.8-2.2 s and designed rate over 1 per 30 s are FAILs
because no measured channel goes there (a WARN is kept for "outside the pooled band but inside one channel's range").
usage: motion-check.py ACT.json      exit 1 on FAIL"""
import json, os, sys

act = json.load(open(sys.argv[1]))
M = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "channel_grammar_bands.json")))["motion"]
# one entry per shot (beats of one shot share "shot"; the first beat of a shot carries its join)
shots, seen = [], set()
for b in act["beats"]:
    sid = b.get("shot") or b["id"]
    if sid in seen:
        shots[-1] = {**shots[-1], "end": b["end"]}
        continue
    seen.add(sid); shots.append(dict(b))
dur = max(b["end"] for b in shots) - min(b["start"] for b in shots)
joins = shots[1:]; n = len(joins)
kind = lambda b: b.get("transitionIn") or "cut"
kinds = sorted({kind(b) for b in joins}); cuts = sum(kind(b) == "cut" for b in joins)
diss = [b for b in joins if kind(b) == "dissolve"]
designed = [b for b in joins if kind(b) not in ("cut", "dissolve")]
fails, warns = [], []
if n and cuts / n < M["hard_cut_share_min"]: fails.append(f"hard cuts {cuts}/{n} ({100*cuts//n}%) of joins, channels 75-99%")
if len(kinds) > M["join_kinds_max"]: fails.append(f"{len(kinds)} kinds of join ({', '.join(kinds)}), channels 1-4")
if len(designed) > dur / 30: fails.append(f"{len(designed)} designed transitions in {dur:.0f} s (band at most 1 per 30 s; no channel above 0.3 per 10 s)")
turns = [b for b in shots[1:] if b.get("turn")]
if len(turns) > 2: fails.append(f"{len(turns)} shots marked \"turn\" besides the first ({', '.join(b['id'] for b in turns)}); an act has 1-2 real turns (its BUT / THEREFORE hinge and its closing question)")
for b in designed:
    if not b.get("turn"): fails.append(f"designed transition '{kind(b)}' into {b['id']} is not on an act turn (mark the shot \"turn\": true or cut)")
for b in diss:
    d = (b.get("transition") or {}).get("durSec", 1.5)  # Episode.tsx Dissolve default 1.5 s
    if not M["dissolve_sec"][0] <= d <= M["dissolve_sec"][1]: fails.append(f"dissolve into {b['id']} is {d} s (channels 0.8-2.2 s)")
if len(diss) > dur / 25: fails.append(f"{len(diss)} dissolves in {dur:.0f} s (above PolyMatter's 0.4 per 10 s)")
elif len(diss) > M["dissolves_per_act_max"]: warns.append(f"{len(diss)} dissolves (pooled 1-3 per act, for world changes; PolyMatter runs up to 0.4 per 10 s: name it)")
flashes = [b for b in joins if kind(b) == "flash"]
if len(flashes) > M["flashes_per_act_max"]: fails.append(f"{len(flashes)} white flashes ({', '.join(b['id'] for b in flashes)}); at most 1 per act, where the story jumps")
bursts, run = [], []
for b in shots + [{"start": 0, "end": 99, "id": "-"}]:
    if b["end"] - b["start"] <= 0.6: run.append(b)
    else:
        if len(run) >= 3: bursts.append(run)
        run = []
bursts += [[b] for b in joins if kind(b) == "static"]
if len(bursts) > M["bursts_per_act_max"]: fails.append(f"{len(bursts)} rhythmic bursts ({'; '.join(r[0]['id'] + '..' + r[-1]['id'] for r in bursts)}); at most 1 per act")
for r in bursts:
    L = r[-1]["end"] - r[0]["start"]
    if L > 4: warns.append(f"burst {r[0]['id']}..{r[-1]['id']} runs {L:.1f} s (channels 1-4 s)")
gk = lambda b: json.dumps(b.get("ground") or (b.get("props") or {}).get("ground"), sort_keys=True)
best, run_s, prev = 0, 0, None
for b in shots:
    g = gk(b); d = b["end"] - b["start"]
    run_s = run_s + d if (g == prev and g != "null") else d; prev = g; best = max(best, run_s)
if best < M["held_ground_sec_min"]: warns.append(f"no background held 10 s or more (longest {best:.1f} s; channels hold 10-35 s and change one piece at a time)")
print(f"joins {n}: hard cuts {cuts} ({100*cuts//max(n,1)}%), dissolves {len(diss)}, designed {len(designed)}, turns marked {len(turns)}, flashes {len(flashes)}, bursts {len(bursts)}; kinds {kinds}; longest held background {best:.1f} s")
for w in warns: print("WARN:", w)
for f in fails: print("FAIL:", f)
sys.exit(1 if fails else 0)
