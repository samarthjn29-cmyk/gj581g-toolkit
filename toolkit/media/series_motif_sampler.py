#!/usr/bin/env python3
"""Series-motif sampler: candidates A/B/C at two real moments of episode 1 (act 5's opening hinge; the episode's last
frame after act 7), plus the same moments with no motif first, so Sam hears the difference. Motif never under words."""
import subprocess, numpy as np, soundfile as sf, os
C = "/mnt/user-data/uploads/Decked out Data/projects/WCL_E01/clips/"
A5, A7 = C + "WCL-E01_act5_v2c_final_720p.mp4", C + "WCL-E01_act7_v3_final_720p.mp4"
SR = 48000; FONT = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FONTB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
os.makedirs("seg", exist_ok=True)
run = lambda *c: subprocess.run(list(c), check=True, capture_output=True)

def audio(src, s, e):
    run("ffmpeg", "-y", "-ss", str(s), "-to", str(e), "-i", src, "-ac", "2", "-ar", str(SR), "tmp.wav")
    return sf.read("tmp.wav")[0]

def lufs_of(x):
    sf.write("tmp_l.wav", x, SR)
    o = subprocess.run(["ffmpeg", "-nostats", "-i", "tmp_l.wav", "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    return float(o.split("Integrated loudness:")[1].split("I:")[1].split("LUFS")[0])

def place(buf, x, at, g=1.0):
    i = int(at * SR); m = min(len(x), len(buf) - i)
    if m > 0: buf[i:i + m] += x[:m] * g

def mux(name, video_cmd, wav):
    sf.write(f"seg/{name}.wav", np.clip(wav, -1, 1), SR)
    k = max(i for i, a in enumerate(video_cmd) if a == "-i") + 2      # inputs first, then the audio, then output options
    ins, outs = video_cmd[:k], video_cmd[k:]
    vmap = [] if "-map" in outs else ["-map", "0:v"]
    run("ffmpeg", "-y", *ins, "-i", f"seg/{name}.wav", *outs, *vmap, "-map", "1:a", "-c:v", "libx264", "-preset", "veryfast",
        "-crf", "20", "-pix_fmt", "yuv420p", "-r", "30", "-s", "1280x720", "-c:a", "aac", "-b:a", "192k", "-shortest", f"seg/{name}.mp4")

def card(name, l1, l2, dur=2.8):
    esc = lambda s: s.replace(",", r"\,").replace(":", r"\:").replace("'", "’")
    vf = (f"drawtext=fontfile={FONTB}:text='{esc(l1)}':fontcolor=0xF2E8DA:fontsize=46:x=(w-tw)/2:y=h/2-50,"
          f"drawtext=fontfile={FONT}:text='{esc(l2)}':fontcolor=0xF2B233:fontsize=28:x=(w-tw)/2:y=h/2+20,fade=in:0:9,fade=out:st={dur-0.3}:d=0.3")
    mux(name, ["-f", "lavfi", "-i", f"color=c=0x1D3A2E:s=1280x720:d={dur}:r=30", "-vf", vf], np.zeros((int(dur * SR), 2)))

MOT = {k: sf.read(f"motif_{k}.wav")[0] for k in "ABC"}
# loudness: the voice in these acts sits near -16 LUFS; the motif at about -21 LUFS (just under the voice, above the bed)
bed5 = audio(A5, 0.05, 2.05)
GAIN = {k: 10 ** ((-21 - lufs_of(v)) / 20) for k, v in MOT.items()}

HOLD = 4.6                      # act 5 opening: first frame held so the motif plays before "More than 30 years"
def hinge(name, k):
    # audio: the act's music-alone intro (0.05-2.05 s) stretched to HOLD, the motif at 0.35 s, then the act from 2.05 s
    run("ffmpeg", "-y", "-i", "tmp.wav", "-af", f"atempo={2.0/HOLD:.4f}", "tmp_s.wav") if False else None
    sf.write("intro.wav", bed5, SR)
    run("ffmpeg", "-y", "-i", "intro.wav", "-af", f"rubberband=tempo={2.0/HOLD:.4f}", "intro_s.wav")
    intro = sf.read("intro_s.wav")[0]
    rest = audio(A5, 2.05, 9.6)
    out = np.zeros((int((HOLD + 7.55) * SR), 2))
    place(out, intro[: int(HOLD * SR)], 0)
    f = int(0.25 * SR); out[int(HOLD * SR) - f:int(HOLD * SR)] *= np.linspace(1, 0.6, f)[:, None]
    place(out, rest, HOLD)
    if k:
        m = MOT[k] * GAIN[k]
        stop = HOLD + 0.2 - 0.35          # first word at 2.28 s in the act = HOLD + 0.23 here; motif gone by then
        n = int(stop * SR); m = m[:n].copy(); fd = int(0.7 * SR); m[-fd:] *= np.linspace(1, 0, fd)[:, None]
        place(out, m, 0.35)
    vid = ["-i", A5, "-filter_complex",
           f"[0:v]trim=0:0.1,setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLD - 0.1}[a];"
           f"[0:v]trim=2.05:9.6,setpts=PTS-STARTPTS[b];[a][b]concat=n=2:v=1[v]", "-map", "[v]"]
    mux(name, vid[:-2] + ["-map", "[v]"] if False else vid, out)

def ending(name, k):
    s, e = 209.0, 219.1; last_word = 216.04; HOLDE = 4.0
    a = audio(A7, s, e)
    out = np.zeros((int((e - s + HOLDE) * SR), 2)); place(out, a, 0)
    if k: place(out, MOT[k] * GAIN[k], last_word + 0.45 - s)
    fd = int(1.2 * SR); out[-fd:] *= np.linspace(1, 0, fd)[:, None]
    vid = ["-i", A7, "-filter_complex", f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS,tpad=stop_mode=clone:stop_duration={HOLDE}[v]", "-map", "[v]"]
    mux(name, vid, out)

def mux_fix():
    pass

order = []
card("c0", "Series motif sampler", "Episode 1, two real moments: act 5's opening, then the last frame")
order.append("c0")
card("cN", "Without a motif", "how the two moments sound now"); hinge("hN", None); ending("eN", None); order += ["cN", "hN", "eN"]
names = {"A": ("A · Three cones", "glass pluck, Ab C F rising, then Eb left open"),
         "B": ("B · Felt piano", "soft felt piano, F Ab G C: a small question"),
         "C": ("C · Bowed glass", "slow bowed glass, Ab Eb C F: wider, lands home")}
for k in "ABC":
    card("c" + k, *names[k]); hinge("h" + k, k); ending("e" + k, k); order += ["c" + k, "h" + k, "e" + k]
with open("list.txt", "w") as f:
    f.writelines(f"file 'seg/{n}.mp4'\n" for n in order)
run("ffmpeg", "-y", "-f", "concat", "-safe", "0", "-i", "list.txt", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20",
    "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11", "-ar", "48000", "WCL_series_motif_sampler_v1_720p.mp4")
print("done", {k: round(20 * np.log10(g), 1) for k, g in GAIN.items()})
