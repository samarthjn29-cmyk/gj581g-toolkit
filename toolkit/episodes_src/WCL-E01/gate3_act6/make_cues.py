"""WCL-E01 act 6: music in places (MUS-016 Singularity, MUS-017 AETHER, MUS-018 CAVERNS; Sam, 29 Nov 2026: "Go with
middle music."), the map in director/ep01-act06_plan.md.
Run from library/:  python3 ../episodes_src/WCL-E01/gate3_act6/make_cues.py  -> src/episodes/ep01-act06.music.json
  1 the famous old man      0 - 21.47      MUS-016 story (alone 0-2.4 at -26, then -34 under the voice)
  2 his death, the exam     21.0 - 85.3    MUS-017 near-silent (-53): respect, the words carry it
  3 the window, the guess   84.93 - 121.6  MUS-018 the turn (-33), dips under "It doesn't." and Ransome's words
  4 the verdict, Brewster   121.37 - 163.0 MUS-017 near-silent, quiet under the p.203 sentence
  5 the funeral, it waits   162.67 - 184.40 MUS-016 reprise, alone from the last word
No riser or sub: SFX-025 is at its episode cap; SFX-005 thump on 'No blue.' is in the act file."""
import json, os
M = "public/music/"
S, A, C = M + "singularity_density_and_time.mp3", M + "aether_density_and_time.mp3", M + "caverns_density_and_time.mp3"
cues = [
    {"name": "1 the famous old man", "file": S, "from": 20, "at": 0.0, "until": 21.9, "fadeIn": 0.6, "fadeOut": 1.0, "lufs": -34,
     "levels": [[0, -26], [2.1, -26], [2.9, -34], [21.9, -34]]},
    {"name": "2 his death, the examination", "file": A, "from": 40, "at": 21.0, "until": 85.3, "fadeIn": 0.6, "fadeOut": 0.4, "lufs": -53},
    {"name": "3 the window, the guess", "file": C, "from": 85, "at": 84.93, "until": 121.6, "fadeIn": 0.6, "fadeOut": 0.8, "lufs": -33,
     "levels": [[84.93, -33], [106.3, -33], [106.5, -40], [107.4, -40], [107.7, -33], [110.4, -33], [110.6, -40], [111.9, -40], [112.2, -33], [121.6, -33]]},
    {"name": "4 the verdict, Brewster", "file": A, "from": 120, "at": 121.37, "until": 163.0, "fadeIn": 0.6, "fadeOut": 0.5, "lufs": -53},
    {"name": "5 the funeral, it waits", "file": S, "from": 140, "at": 162.67, "until": 184.40, "fadeIn": 0.8, "fadeOut": 0.03, "lufs": -35,
     "levels": [[162.67, -35], [181.5, -35], [182.3, -27], [184.40, -27]]},
]
spec = {"dur": 184.40, "cues": cues,
        "quiet": [[138.2, 144.1, -62, 0.3]],
        "events": [],
        "ids": {"cues": ["MUS-016", "MUS-017", "MUS-018", "MUS-017", "MUS-016"], "events": []}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "src", "episodes", "ep01-act06.music.json")
json.dump(spec, open(out, "w"), indent=1)
print("ok", out)
