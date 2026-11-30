"""WCL-E01 act 5 v2: music in places (MUS-016 Singularity, MUS-017 AETHER, MUS-018 CAVERNS; Sam, 29 Nov 2026: "Go with middle music.").
Run from library/:  python3 ../episodes_src/WCL-E01/gate3_act5v2/make_cues.py  -> src/episodes/ep01-act05-v2.music.json
Same cue map Sam approved in the locked act 5 v5 middle mix (soundbed_test/cues/act5_mid_cues.json), now on the registered files.
The v2 rework moved no voice or cue time; the new linocut shot I0 (82.40-85.60) sits inside cue 2's near-silent stretch.
  1 the book                 0 - 33.0      MUS-016 story cue (alone 0-1.6 at -26, then -34 under the voice), quiet under the two Opticks quotes
  2 rays, things and candles 32.16 - 100.8 MUS-017 near-silent (-53)
  3 seven colours            103.61 - 130.79 MUS-016 (enters on the prism into the strip), quiet under "It's tidy..."
  4 Dalton's knowledge       130.49 - 141.6 MUS-018 the turn ("Here's why all this matters for Dalton"), quiet under his p.29 quote
  5 the tinted jelly         141.0 - 156.6 MUS-017 near-silent
  6 someone has to open it   156.2 - 166.34 MUS-016 reprise, dip under "open it", alone for the last 1.8 s
No riser or sub in act 5: SFX-025 is at its episode cap (acts 1, 3, 4)."""
import json, os
M = "public/music/"
S, A, C = M + "singularity_density_and_time.mp3", M + "aether_density_and_time.mp3", M + "caverns_density_and_time.mp3"
cues = [
    {"name": "1 the book", "file": S, "from": 20, "at": 0.0, "until": 33.0, "fadeIn": 0.6, "fadeOut": 1.0, "lufs": -34,
     "levels": [[0, -26], [1.6, -26], [2.5, -34], [33.0, -34]]},
    {"name": "2 rays, things and candles", "file": A, "from": 40, "at": 32.16, "until": 100.8, "fadeIn": 0.6, "fadeOut": 0.3, "lufs": -53},
    {"name": "3 seven colours", "file": S, "from": 60, "at": 103.61, "until": 130.79, "fadeIn": 0.6, "fadeOut": 0.6, "lufs": -34},
    {"name": "4 Dalton's knowledge", "file": C, "from": 85, "at": 130.49, "until": 141.6, "fadeIn": 0.6, "fadeOut": 0.8, "lufs": -33},
    {"name": "5 the tinted jelly", "file": A, "from": 40, "at": 141.0, "until": 156.6, "fadeIn": 0.6, "fadeOut": 0.5, "lufs": -53},
    {"name": "6 someone has to open it", "file": S, "from": 140, "at": 156.2, "until": 166.34, "fadeIn": 0.8, "fadeOut": 0.03, "lufs": -35,
     "levels": [[156.2, -35], [162.2, -35], [162.6, -38.5], [163.3, -38.5], [163.5, -35], [164.54, -27], [166.34, -27]]},
]
spec = {"dur": 166.34, "cues": cues,
        "quiet": [[16.04, 18.98, -62, 0.3], [26.54, 31.76, -62, 0.3], [123.36, 126.76, -50, 0.2], [136.85, 140.01, -62, 0.3]],
        "events": [],
        "ids": {"cues": ["MUS-016", "MUS-017", "MUS-016", "MUS-018", "MUS-017", "MUS-016"], "events": []}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "src", "episodes", "ep01-act05-v2.music.json")
json.dump(spec, open(out, "w"), indent=1)
print("ok", out)
