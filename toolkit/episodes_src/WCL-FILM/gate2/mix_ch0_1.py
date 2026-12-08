"""WCL-FILM Gate 3 mix, opening + chapter 1: Sam's paced narration (NAR-014 at 0, NAR-015 at the end of the ch1
card) + the linocut press kit (SFX-030) on the picture's events, thinned to the kit's rules (never two within 0.4 s,
press_thump at most 2 a chapter, at most 30 cues a chapter, about one shot in two), then -16 LUFS / -1.5 dBTP.
Run from toolkit/library: python3 ../episodes_src/WCL-FILM/gate2/mix_ch0_1.py OUT_DIR VOICE_DIR"""
import json, os, subprocess, sys
import numpy as np
from scipy.io import wavfile

OUT, VOICE = sys.argv[1], sys.argv[2]
SR = 48000
plan = json.load(open(os.path.join(OUT, "plan.json")))
END = plan[-1]["t1"] + 0.0
KIT = "public/sfx/kit/linocut/"
FILES = {"set": ["paper_set_v1", "paper_set_v2"], "thump": ["press_thump_v1"], "gouge": ["gouge_cut_v1", "gouge_cut_v2", "gouge_cut_v3"],
         "roller": ["ink_roller_v1", "ink_roller_v2"], "lift": ["paper_lift_v1", "paper_lift_v2"]}
GAIN = {"set": -9, "thump": -7, "gouge": -12, "roller": -14, "lift": -9}       # under the voice (kit files are -20 LUFS)


def load(p):
    tmp = "/tmp/_mixload.wav"
    subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", p, "-ac", "2", "-ar", str(SR), tmp], check=True)
    sr, a = wavfile.read(tmp); a = a.astype(np.float32) / (32768 if a.dtype == np.int16 else 1)
    return a if a.ndim == 2 else np.stack([a, a], 1)


n = int((END + 0.5) * SR)
voice = np.zeros((n, 2), np.float32)
for rec, at in (("00_eyes_paced_160wpm.wav", 0.0), ("01_flower_paced_160wpm.wav", 71.94)):
    a = load(os.path.join(VOICE, rec)); i = int(at * SR); voice[i:i + len(a)] += a[:n - i]

# words: never put a kit sound right on a spoken word's onset (within 0.12 s)
D = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gate1", "film_timed_ch0-1.json")))
onsets = np.array([w[1] for w in D["words"]])

cues = []
for p in plan:
    evs = sorted(p["events"])
    for k, (t, kind) in enumerate(evs):
        if not (p["t0"] <= t < p["t1"] - 0.1):
            continue
        cues.append([t, kind, p["sid"], k])
chosen, last, per_ch, thumps, shots_with = [], -9, {0: 0, 1: 0}, {0: 0, 1: 0}, set()
for t, kind, sid, k in sorted(cues):
    ch = 1 if sid.startswith("F1") else 0
    if t - last < 0.4 or per_ch[ch] >= 30:
        continue
    if kind != "lift" and sid in shots_with and kind != "thump":       # mostly one cue a shot (the first), plus thumps
        continue
    if kind == "thump":
        if thumps[ch] >= 2: kind = "set"
        else: thumps[ch] += 1
    if np.any(np.abs(onsets - t) < 0.12) and kind in ("gouge", "roller"):
        continue
    chosen.append((t, kind)); last = t; per_ch[ch] += 1; shots_with.add(sid)

fx = np.zeros((n, 2), np.float32)
for i, (t, kind) in enumerate(chosen):
    a = load(KIT + FILES[kind][i % len(FILES[kind])] + ".wav") * 10 ** (GAIN[kind] / 20)
    j = int(t * SR); m = min(len(a), n - j); fx[j:j + m] += a[:m]

mix = voice + fx
raw = os.path.join(OUT, "mix_raw.wav"); wavfile.write(raw, SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
# two-pass loudnorm to -16 LUFS integrated, true peak -1.5
r = subprocess.run(["ffmpeg", "-hide_banner", "-i", raw, "-af", "loudnorm=I=-16:TP=-1.5:LRA=11:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
js = json.loads(r[r.rfind("{"):r.rfind("}") + 1])
af = (f"loudnorm=I=-16:TP=-1.5:LRA=11:measured_I={js['input_i']}:measured_TP={js['input_tp']}:measured_LRA={js['input_lra']}:"
      f"measured_thresh={js['input_thresh']}:offset={js['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-i", raw, "-af", af, "-ar", str(SR), os.path.join(OUT, "mix.wav")], check=True)
json.dump(chosen, open(os.path.join(OUT, "cues.json"), "w"))
print(f"{len(chosen)} cues ({per_ch}), thumps {thumps}")
