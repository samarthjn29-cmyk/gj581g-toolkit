#!/usr/bin/env python3
"""Acts 4 and 5, music in places (Sam, 29 Nov 2026: "Do the middle music for all acts."). Sound-only remix of the locked acts with the
three Audio Library picks; picture, voice and small sounds as locked (act-audio.py raw sound + the 720p picture). Pattern as acts 1-3:
full music on the story, the turn and the ending (Singularity story/reprise, CAVERNS turn), near-silent (about 35-40 dB under the voice,
AETHER at -53 LUFS) under the explanation and the evidence; the old sheet's quiet spans only where they fall in full-music stretches.
 act 4: 0-67 story (Singularity) | 66.5-78 the old belief (near-silent) | 77.4-88.4 'Newton suspects it's the other way round' + the crucial
        experiment (CAVERNS, full) | 87.8-178.2 the test, 'It doesn't', sorting, the quotes (near-silent) | 177.9-215.7 letter, Hooke, 'So where is it?' (Singularity)
 act 5: 0-33 Opticks (Singularity, dips under the two quotes) | 32-101 rays, flower, leaf, candle (near-silent) | 103.6-130.8 seven colours (Singularity)
        | 130.5-141.6 'Here's why all this matters for Dalton' (CAVERNS, dip under his quote) | 141-156.6 (near-silent) | 156.2-166.3 'Someone has to open it.' (Singularity)
usage: make_act45_mid.py 4|5 TRACKS_DIR RAW_SOUND.wav PICTURE.mp4 VOICE OUT_DIR   (run from toolkit/library)"""
import json, subprocess, sys, os
act, trk, raw, pic, voice, out = sys.argv[1:7]
os.makedirs(out, exist_ok=True)
T = lambda n: f"{trk}/{n}.mp3"
def cue(name, track, frm, at, until, lufs, fi, fo, levels=None):
    d = {"name": name, "file": T(track), "from": frm, "at": at, "until": until, "fadeIn": fi, "fadeOut": fo, "lufs": lufs}
    if levels: d["levels"] = levels
    return d
END4 = [[177.9, -35], [196.8, -35], [197.2, -39], [198.9, -39], [199.4, -35], [205.8, -35], [206.0, -38.5], [207.6, -38.5], [208.0, -35], [212.7, -35], [213.9, -27], [215.7, -27]]
END5 = [[156.2, -35], [162.2, -35], [162.6, -38.5], [163.3, -38.5], [163.5, -35], [164.54, -27], [166.34, -27]]
if act == "4":
    spec = {"dur": 215.7, "quiet": [], "events": [], "ids": {"cues": ["MUS-007", "MUS-012", "MUS-013", "MUS-014"], "events": []},
            "cues": [cue("1 back to Newton", "Singularity", 20, 0.0, 67.3, -34, 0.6, 1.2, [[0, -26], [2.0, -26], [2.9, -34], [67.3, -34]]),
                     cue("2 the old belief", "AETHER", 40, 66.5, 78.0, -53, 0.8, 0.5),
                     cue("3 the crucial experiment", "CAVERNS", 85, 77.4, 88.4, -33, 0.5, 0.8),
                     cue("4 the test and the sorting", "AETHER", 60, 87.8, 178.2, -53, 0.8, 0.6),
                     cue("5 the letter and the question", "Singularity", 140, 177.9, 215.7, -35, 1.0, 1.0, END4)]}
    sweeps, vat = "", "2.4"
else:
    spec = {"dur": 166.34, "events": [], "ids": {"cues": ["MUS-007", "MUS-012", "MUS-013", "MUS-014"], "events": []},
            "quiet": [[16.04, 18.98, -62, 0.3], [26.54, 31.76, -62, 0.3], [123.36, 126.76, -50, 0.2], [136.85, 140.01, -62, 0.3]],
            "cues": [cue("1 the book", "Singularity", 20, 0.0, 33.0, -34, 0.6, 1.0, [[0, -26], [1.6, -26], [2.5, -34], [33.0, -34]]),
                     cue("2 rays, things and candles", "AETHER", 40, 32.16, 100.8, -53, 0.6, 0.3),
                     cue("3 seven colours", "Singularity", 60, 103.61, 130.79, -34, 0.6, 0.6),
                     cue("4 Dalton's knowledge", "CAVERNS", 85, 130.49, 141.6, -33, 0.6, 0.8),
                     cue("5 the tinted jelly", "AETHER", 40, 141.0, 156.6, -53, 0.6, 0.5),
                     cue("6 someone has to open it", "Singularity", 140, 156.2, 166.34, -35, 0.8, 0.03, END5)]}
    spec["sweeps"] = [[73.3, 0.8], [144.05, 0.7]]
    sweeps = "73.3:0.8,144.05:0.7"
json.dump(spec, open(f"{out}/cues.json", "w"), indent=1)
r = subprocess.run(["python3", "scripts/mix-cue-bed.py", f"{out}/cues.json", f"{out}/bed.wav"], capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-1500:])
lufs = [l for l in r.stdout.splitlines() if "integrated" in l][0].split("integrated")[1].split("LUFS")[0].strip()
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", raw, "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "pcm_s16le", f"{out}/stand_in.mov"], check=True)
cmd = ["python3", "scripts/mix-act-bed.py", f"{out}/stand_in.mov", voice, f"{out}/act{act}_mid.mp4", "--bed", f"{out}/bed.wav", "--voice-at", "2.4",
       "--lufs", lufs, "--fade-in", "0.03", "--fade-out", "0.03", "--no-pocket", "--bed-only", f"{out}/bedonly.wav"]
if sweeps: cmd += ["--sweep", sweeps]
r = subprocess.run(cmd, capture_output=True, text=True)
if r.returncode: sys.exit(r.stderr[-1500:])
print(act, r.stdout.strip().splitlines()[-1])
