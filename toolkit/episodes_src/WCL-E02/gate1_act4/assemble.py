"""Assemble the act 4 audio from Sam's take 04_page.mp3 (drop cut line a4-51; splice the four insert clips) and write
the assembled word times + per-line times. Whole-line cuts only; Sam's audio is untouched (only silence is added at joins)."""
import json, subprocess, numpy as np, os
os.chdir(os.path.dirname(os.path.abspath(__file__)))
U = "/mnt/user-data/uploads/"
SR = 44100
def rd(f):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", U + f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()
take = rd("e0193c27-04_page.mp3")
ins = {"a4-50b": "1f6c92cc-Act_4__after_a4-50.mp3", "a4-12b": "9aca0e69-Act_4__after_a4-12.mp3",
       "a4-13b": "d353e3fb-Act_4__after_a4-13.mp3", "a4-31b": "da7eba28-Act_4__after_a4-31.mp3"}
INW = json.load(open("/tmp/a4/words.json"))
TW = INW["04_page"]
T = json.load(open("act4_take_times.json"))
# manual fixes found in review: a4-64 ends 82.59 (the 'Note,' at 82.46 is a whisper artefact in silence), a4-59 starts 82.91,
# a4-21 ends 117.44 ('gene.'), a4-52 starts 117.88
T["a4-64"][1] = 82.59; T["a4-59"][0] = 82.91; T["a4-21"][1] = 117.44; T["a4-52"][0] = 117.88
json.dump(T, open("act4_take_times.json", "w"), indent=1)
LEAD, TAIL = 0.20, 0.20
def fade(a, n=int(0.012 * SR)):
    a = a.copy(); n = min(n, len(a) // 2)
    a[:n] *= np.linspace(0, 1, n); a[-n:] *= np.linspace(1, 0, n); return a
def sil(s): return np.zeros(int(round(s * SR)), np.float32)
# segments: (first line, last line, silence_after)
SEG = [("a4-01", "a4-50", ("a4-50b", 0.30, 0.50)),
       ("a4-05", "a4-09", ("drop", 0.25, 0.0)),
       ("a4-10", "a4-12", ("a4-12b", 0.35, 0.45)),
       ("a4-13", "a4-13", ("a4-13b", 0.35, 0.45)),
       ("a4-14", "a4-31", ("a4-31b", 0.35, 0.50)),
       ("a4-61", "a4-43", None)]
out = []; pos = 0.0; lines = {}; words = []
def add(a):
    global pos; out.append(a); pos += len(a) / SR
def add_take_span(first, last, segstart_pad):
    # copy take[t0:t1] where t0 = start(first)-LEAD (not before previous line end), t1 = end(last)+TAIL
    t0 = max(T[first][0] - LEAD, 0.0); t1 = min(T[last][1] + TAIL, len(take) / SR)
    a = take[int(t0 * SR):int(t1 * SR)]
    base = pos
    lo = False
    ids = [k for k in T if T[k][2] >= T[first][2] and T[k][3] <= T[last][3] and k != "a4-51"]
    for k in ids:
        lines[k] = [round(base + T[k][0] - t0, 3), round(base + T[k][1] - t0, 3)]
    for w, s, e in TW[T[first][2]:T[last][3] + 1]:
        if w == "Note," and abs(s - 82.46) < 0.01: continue
        words.append([w, round(base + s - t0, 3), round(base + e - t0, 3)])
    add(fade(a))
for first, last, nxt in SEG:
    add_take_span(first, last, 0)
    if nxt is None: break
    key, s1, s2 = nxt
    if key == "drop":
        add(sil(s1)); continue
    add(sil(s1))
    a = rd(ins[key]); base = pos
    iw = INW[key]
    lines[key] = [round(base + iw[0][1], 3), round(base + iw[-1][2], 3)]
    for w, s, e in iw: words.append([w, round(base + s, 3), round(base + e, 3)])
    a = a[:int((iw[-1][2] + 0.15) * SR)]
    add(fade(a)); add(sil(s2))
y = np.concatenate(out)
import soundfile as sf
sf.write("/home/claude/act4_assembled.wav", y, SR)
json.dump(lines, open("act4_lines_final.json", "w"), indent=1)
for i in range(1, len(words)):
    if words[i][0] == "age." and words[i - 1][0] == "page.":  # whisper artefact: the tail of the long 'page' (0.26 s after it)
        words[i - 1][2] = words[i][2]; del words[i]; break
json.dump(words, open("act4_words_final.json", "w"))
print("assembled", round(len(y) / SR, 2), "s;", len(words), "words;", len(lines), "lines")
