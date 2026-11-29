#!/usr/bin/env python3
"""Act 1 sound-only remix with Sam's three Audio Library picks (29 Nov 2026: "Do the act 1."). Picture and raw sound are the locked
v6's (act-audio.py on ep01-act01-v2.json + the v6 picture); only the bed changes. One track per mood, cue times and levels from
ep01-act01-v2.music.json (+5 / +2 / +4 / +0 dB so the bed sits 14-20 dB under the voice):
  1 the evening -> Singularity from 20 s | 2 the evidence -> AETHER from 40 s | 3 the question -> CAVERNS from 85 s | 4 the wait -> Singularity from 140 s
Needs (not in git): the tracks in TRACKS, the act's voice wav, the raw sound wav, the v6 720p picture.
usage: make_act1_set.py TRACKS_DIR RAW_SOUND.wav PICTURE.mp4 OUT_DIR   (run from toolkit/library)"""
import json, subprocess, sys, os
trk, raw, pic, out = sys.argv[1:5]
os.makedirs(out, exist_ok=True)
c = json.load(open("src/episodes/ep01-act01-v2.music.json"))
for x, (n, f0, up) in zip(c["cues"], [("Singularity", 20, 5), ("AETHER", 40, 2), ("CAVERNS", 85, 4), ("Singularity", 140, 0)]):
    x["file"] = f"{trk}/{n}.mp3"; x["from"] = f0; x.pop("filter", None)
    x["lufs"] += up; x["levels"] = [[t, l + up] for t, l in x["levels"]]
json.dump(c, open(f"{out}/cues.json", "w"), indent=1)
r = subprocess.run(["python3", "scripts/mix-cue-bed.py", f"{out}/cues.json", f"{out}/bed.wav"], capture_output=True, text=True, check=True)
lufs = r.stdout.strip().splitlines()[-1].split("integrated")[1].split("LUFS")[0].strip()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", f"{out}/stand_in.mov"], check=True)
r = subprocess.run(["python3", "scripts/mix-act-bed.py", f"{out}/stand_in.mov", "public/episodes/wcl-e01/01_flower_screen_paced.wav", f"{out}/act1_set.mp4",
                    "--bed", f"{out}/bed.wav", "--voice-at", "0.8", "--lufs", lufs, "--fade-in", "0.03", "--fade-out", "0.03",
                    "--sweep", "33.86:0.8", "--no-pocket", "--bed-only", f"{out}/bedonly.wav"], capture_output=True, text=True, check=True)
print(r.stdout.strip().splitlines()[-1])
