#!/usr/bin/env python3
"""Episode-2 look-lift sampler: (1) the finish, NOW vs LIFT side by side on three locked episode-1 passages, with
their own audio; (2) the three new pieces (VIS-074, VIS-075, VIS-021 follow-one) on the Forest dark stage with the
finish, over an in-house aether bed; (3) the measured gap. 720p, -16 LUFS."""
import subprocess, os
F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
run = lambda *c: subprocess.run(list(c), check=True, capture_output=True)
os.makedirs("lseg", exist_ok=True)
esc = lambda s: s.replace("%", "\\%").replace("\\", "\\\\").replace(",", r"\,").replace(":", r"\:").replace("'", "’")

def card(name, title, lines, dur=3.6):
    vf = [f"drawtext=fontfile={FB}:text='{esc(title)}':fontcolor=0xF2E6D8:fontsize=44:x=(w-tw)/2:y=250"]
    for i, l in enumerate(lines):
        col = "0xF2B233" if i == 0 else "0xA9C2B4"
        vf.append(f"drawtext=fontfile={F}:text='{esc(l)}':fontcolor={col}:fontsize=22:x=(w-tw)/2:y={330 + i * 40}")
    vf.append(f"fade=in:0:8,fade=out:st={dur - 0.3}:d=0.3")
    run("ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x1D3A2E:s=1280x720:d={dur}:r=30", "-f", "lavfi", "-t", str(dur), "-i", "anullsrc=r=48000:cl=stereo",
        "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-c:a", "aac", "-shortest", f"lseg/{name}.mp4")

def norm(src, name):
    run("ffmpeg", "-y", "-i", src, "-vf", "scale=1280:720,fps=30,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
        "-c:a", "aac", "-ar", "48000", "-ac", "2", f"lseg/{name}.mp4")

card("c0", "Look-lift sampler · episode 2", ["Part 1: the finish, NOW beside LIFT, on locked episode-1 passages",
     "Part 2: the three new pieces on the Forest dark stage", "Part 3: the measured gap"])
card("c1", "1 · The finish", ["contrast with true darks · accent saturation · soft bloom · edge vignette · grain",
     "a grade on top of the locked acts: nothing else changed"])
for i in (1, 2, 3): norm(f"sp{i}.mp4", f"sp{i}")
card("c2", "2 · New pieces on the dark stage", ["Forest ground · ink lines · colour only on the signal · glow",
     "MechanismStage VIS-074 · CutawayCallout VIS-075 · follow-one ray (VIS-021)", "a lighter finish on top (no contrast curve on the dark ground)"])
# the pieces: finish, scale, join, then the aether bed under them
for p in ("Lift-MechanismStage", "Lift-CutawayCallout", "Lift-RayFollow"):
    run("bash", "lift.sh", f"pieces/{p}.mp4", f"pieces/{p}_lift.mp4", "soft")
with open("plist.txt", "w") as f:
    f.writelines(f"file 'pieces/{p}_lift.mp4'\n" for p in ("Lift-MechanismStage", "Lift-CutawayCallout", "Lift-RayFollow"))
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "plist.txt", "-i", "aether32.wav", "-filter_complex",
    "[0:v]scale=1280:720,fps=30,format=yuv420p[v];[1:a]afade=t=in:d=1.5,afade=t=out:st=28:d=2,volume=6dB[a]", "-map", "[v]", "-map", "[a]",
    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-c:a", "aac", "-ar", "48000", "-ac", "2", "-shortest", "lseg/pieces.mp4")
card("c3", "3 · The gap, measured", ["median frame of 50 per video",
    "contrast   Vox/JH 0.15-0.23   ours now 0.10-0.14   with the finish 0.17-0.18",
    "true darks (share under 12% brightness)   Vox/JH 0.6-12.6%   ours 0-0.3%   finish 0-6%",
    "accent strength (95th pct saturation)   Vox/JH 0.37-0.93   ours 0.24-0.50   finish 0.40-0.89",
    "the finish closes contrast; cream pages still need full accents and the dark stage",
], dur=7.0)
order = ["c0", "c1", "sp1", "sp2", "sp3", "c2", "pieces", "c3"]
with open("llist.txt", "w") as f:
    f.writelines(f"file 'lseg/{n}.mp4'\n" for n in order)
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "llist.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
    "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "WCL_ep2_look_lift_sampler_v1_720p.mp4")
print("done")
