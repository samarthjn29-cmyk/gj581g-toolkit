#!/usr/bin/env python3
"""Act 3 sound-only remix with Sam's three Audio Library picks (29 Nov 2026: "Do the same for act 2 and then move on to act 3."),
in two versions so he can compare the patterns: 'set' = a bed all the way through (levels of the locked act 3 cue sheet), 'mid' = music
only in places (near-silent under the evidence and the explanation, full on the story, the turn and the wish). Picture and raw sound
are the locked v7's (act-audio.py on ep01-act03.json + the v7 720p picture); only the bed changes.
  1 the talk (0-51.2 s)   Singularity from 20 s      story
  2 the match (50.7-99.8) CAVERNS from 85 s          evidence (laurel leaf and wax, the prism)
  3 the guess (102.1-183.4) AETHER from 40 s         the turn (riser 99.6, hit 102.1) then the explanation
  4 the wish (183.6-208.1) Singularity from 140 s    reprise
The act-3 mixes use no sweeps or breaks; the voice sits at 2.4 s. usage: make_act3_set.py set|mid TRACKS_DIR RAW_SOUND.wav PICTURE.mp4 OUT_DIR
(run from toolkit/library)"""
import json, subprocess, sys, os
mode, trk, raw, pic, out = sys.argv[1:6]
os.makedirs(out, exist_ok=True)
c = json.load(open("src/episodes/ep01-act03.music.json"))
c1, c2, c3, c4 = c["cues"]
for x, (n, f0) in zip(c["cues"], [("Singularity", 20), ("CAVERNS", 85), ("AETHER", 40), ("Singularity", 140)]):
    x["file"] = f"{trk}/{n}.mp3"; x["from"] = f0; x.pop("filter", None)
if mode == "set":
    c3["lufs"] += 2; c3["levels"] = [[t, l + 2] for t, l in c3["levels"]]   # measured gap 25.5 dB -> about 23 (explanation target 18-24)
if mode == "mid":
    c2["lufs"] = -53; c2["levels"] = None
    c3["lufs"] = -33
    c3["levels"] = [[102.1, -33], [109.5, -33], [110.5, -57], [177.4, -57], [178.2, -35], [183.4, -35]]
    c["quiet"] = [q for q in c["quiet"] if q[0] in (192.6,)]
json.dump(c, open(f"{out}/cues.json", "w"), indent=1)
r = subprocess.run(["python3", "scripts/mix-cue-bed.py", f"{out}/cues.json", f"{out}/bed.wav"], capture_output=True, text=True, check=True)
lufs = [l for l in r.stdout.splitlines() if "integrated" in l][0].split("integrated")[1].split("LUFS")[0].strip()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", f"{out}/stand_in.mov"], check=True)
r = subprocess.run(["python3", "scripts/mix-act-bed.py", f"{out}/stand_in.mov", "public/episodes/wcl-e01/03_talk_paced_149wpm_even.wav", f"{out}/act3_{mode}.mp4",
                    "--bed", f"{out}/bed.wav", "--voice-at", "2.4", "--lufs", lufs, "--fade-in", "0.03", "--fade-out", "0.03",
                    "--no-pocket", "--bed-only", f"{out}/bedonly.wav"], capture_output=True, text=True, check=True)
print(mode, r.stdout.strip().splitlines()[-1])
