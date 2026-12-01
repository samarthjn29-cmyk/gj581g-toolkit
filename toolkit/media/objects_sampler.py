#!/usr/bin/env python3
"""Objects sampler: the four new object pieces (CutoutRig in two finishes, Photo25D, ScaleCompare) with the
episode-2 finish (LOK-038: full on Rose Clay pieces, soft on the Forest piece), over an in-house aether bed. 720p, -16 LUFS."""
import subprocess, os
F = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"; FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
run = lambda *c: subprocess.run(list(c), check=True, capture_output=True)
os.makedirs("oseg", exist_ok=True)
esc = lambda s: s.replace("%", "\\%").replace("\\", "\\\\").replace(",", r"\,").replace(":", r"\:").replace("'", "’")

def card(name, title, lines, dur=3.4):
    vf = [f"drawtext=fontfile={FB}:text='{esc(title)}':fontcolor=0xF2E6D8:fontsize=42:x=(w-tw)/2:y=260"]
    for i, l in enumerate(lines):
        vf.append(f"drawtext=fontfile={F}:text='{esc(l)}':fontcolor={'0xF2B233' if i == 0 else '0xA9C2B4'}:fontsize=21:x=(w-tw)/2:y={335 + i * 38}")
    vf.append(f"fade=in:0:8,fade=out:st={dur - 0.3}:d=0.3")
    run("ffmpeg", "-y", "-f", "lavfi", "-i", f"color=c=0x1D3A2E:s=1280x720:d={dur}:r=30", "-vf", ",".join(vf), "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", f"oseg/{name}.mp4")

def piece(name, mode):
    run("bash", "lift.sh", f"objpieces/{name}.mp4", f"objpieces/{name}_lift.mp4", mode)
    run("ffmpeg", "-y", "-i", f"objpieces/{name}_lift.mp4", "-vf", "scale=1280:720,fps=30,format=yuv420p", "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", f"oseg/{name}.mp4")

card("c0", "Objects sampler · episode 2", ["the four new object pieces, with the episode-2 finish", "study: styles/OBJECTS_STUDY_2026-12-01.md"])
card("c1", "CutoutRig · paper finish", ["paper edge and thickness · tilt that eases on landing · shadow lifts, then tightens",
     "a ring on the lens that rides with the object · the letter arrives and pushes the spectacles aside · hanging tag"])
piece("Obj-CutoutRig-Paper", "full")
card("c2", "CutoutRig · print finish", ["one finish for every object in the frame: paper border + halftone", "tags that swing and settle late · a bracket on the seal"])
piece("Obj-CutoutRig-Print", "full")
card("c3", "Photo25D", ["the photo's own subject lifted: near sharp, far slides less and softens",
     "then isolate: the rest dims and greys, the flower stays lit (the Vox move)"])
piece("Obj-Photo25D", "full")
card("c4", "ScaleCompare", ["a ladder of known things down to the subject, one shared centre, a scale bar that rewrites",
     "sizes here are samples: every real size comes from the fact-check"])
piece("Obj-ScaleCompare", "soft")
order = ["c0", "c1", "Obj-CutoutRig-Paper", "c2", "Obj-CutoutRig-Print", "c3", "Obj-Photo25D", "c4", "Obj-ScaleCompare"]
with open("olist.txt", "w") as f:
    f.writelines(f"file 'oseg/{n}.mp4'\n" for n in order)
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "olist.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "ov.mp4")
d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", "ov.mp4"], capture_output=True, text=True).stdout)
run("ffmpeg", "-y", "-stream_loop", "2", "-i", "aether32.wav", "-t", str(d), "-af", f"afade=t=in:d=1.5,afade=t=out:st={d - 2}:d=2", "-ar", "48000", "ob.wav")
run("ffmpeg", "-y", "-i", "ov.mp4", "-i", "ob.wav", "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-shortest", "WCL_ep2_objects_sampler_v1_720p.mp4")
print("done", d)
