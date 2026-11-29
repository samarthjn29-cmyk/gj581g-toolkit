#!/usr/bin/env python3
"""Act 2 'middle' version: music only in places (Sam, 29 Nov 2026: "Do the same for act 2"). Built from the act 2 v2.3 cue sheet
(make_v23.py output, same three tracks, picture, voice, small sounds, break and sweeps); only the explanation cue changes:
'3 what stays the same' (AETHER, 84.45-141 s: the colour-blindness numbers and 'look at what stays the same') drops 17 dB with its
shape (and its small lifts in the gaps) kept, so it sits about 38 dB under the voice. Full music stays on the story (cue 1), the
stockings turn (cue 2) and 'from the inside' (cue 4), as in v2.3.
usage: make_act2_mid.py CUES_V23.json STAND_IN.mov VOICE.wav OUT_DIR   (run from toolkit/library)"""
import json, subprocess, sys, os
cues_in, stand_in, voice, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
c = json.load(open(cues_in))
DROP = -17.0
for x in c["cues"]:
    if x["name"] == "3 what stays the same":
        x["lufs"] += DROP
        x["levels"] = [[t, l + DROP] for t, l in x["levels"]]
json.dump(c, open(f"{out}/cues.json", "w"), indent=1)
r = subprocess.run(["python3", "scripts/mix-cue-bed.py", f"{out}/cues.json", f"{out}/bed.wav"], capture_output=True, text=True, check=True)
lufs = [l for l in r.stdout.splitlines() if "integrated" in l][0].split("integrated")[1].split("LUFS")[0].strip()
r = subprocess.run(["python3", "scripts/mix-act-bed.py", stand_in, voice, f"{out}/act2_mid.mp4", "--bed", f"{out}/bed.wav", "--voice-at", "2.4",
                    "--lufs", lufs, "--fade-in", "0.03", "--fade-out", "0.03", "--break", "114.47:114.87", "--sweep", "26.37,115.06",
                    "--bed-only", f"{out}/bedonly.wav", "--no-pocket"], capture_output=True, text=True, check=True)
print(r.stdout.strip().splitlines()[-1])
