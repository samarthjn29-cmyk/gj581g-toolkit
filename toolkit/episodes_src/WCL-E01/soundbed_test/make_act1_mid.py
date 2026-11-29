#!/usr/bin/env python3
"""Act 1 'middle' version: music only in places (Sam, 29 Nov 2026: "Sure." to the middle comparison after "would it be better to
have music in certain places?"). Built from the current act 1 remix cue sheet (make_act1_set.py output) with the same three tracks,
picture and raw sound; only the bed levels change, after the Johnny Harris model (23 Nov study): full music on the story (0-26 s), the
turn (the question and the promise, 48.7-57 s) and the ending (88 s on, unchanged); near-silent (about 38-40 dB under the voice) under
the evidence (26-49 s) and the Dalton build (58-87.5 s), returning in the gap after '151 years'.
usage: make_act1_mid.py CUES_SET.json STAND_IN.mov VOICE.wav OUT_DIR   (run from toolkit/library)"""
import json, subprocess, sys, os
cues_in, stand_in, voice, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
c = json.load(open(cues_in))
c1, c2, c3, c4 = c["cues"]
# 2 the evidence: near-silent (was -35)
c2["lufs"] = -53
c2["levels"] = [[26.15, -53], [35.75, -53], [35.95, -49], [37.45, -49], [37.8, -53], [49.1, -53]]
# 3 the question: full on the turn, near-silent through the build, back for 'Along the way'
c3["lufs"] = -31.5
c3["levels"] = [[48.7, -31.5], [56.8, -31.5], [58.1, -55], [87.4, -55], [88.1, -33.5], [89.1, -33.5], [89.15, -37]]
# the evidence is already near-silent: drop the dip under 'astonishingly changed'
c["quiet"] = [q for q in c["quiet"] if not (q[0] == 29.9)]
json.dump(c, open(f"{out}/cues.json", "w"), indent=1)
r = subprocess.run(["python3", "scripts/mix-cue-bed.py", f"{out}/cues.json", f"{out}/bed.wav"], capture_output=True, text=True, check=True)
lufs = r.stdout.strip().splitlines()[-1].split("integrated")[1].split("LUFS")[0].strip()
r = subprocess.run(["python3", "scripts/mix-act-bed.py", stand_in, voice, f"{out}/act1_mid.mp4",
                    "--bed", f"{out}/bed.wav", "--voice-at", "0.8", "--lufs", lufs, "--fade-in", "0.03", "--fade-out", "0.03",
                    "--sweep", "33.86:0.8", "--no-pocket", "--bed-only", f"{out}/bedonly.wav"], capture_output=True, text=True, check=True)
print(r.stdout.strip().splitlines()[-1])
