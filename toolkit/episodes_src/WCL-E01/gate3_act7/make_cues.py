"""WCL-E01 act 7: music in places (MUS-016 Singularity, MUS-017 AETHER, MUS-018 CAVERNS; Sam, 29 Nov 2026: "Go with
middle music."), the map in director/ep01-act07_plan.md.
Run from library/:  python3 ../episodes_src/WCL-E01/gate3_act7/make_cues.py  -> src/episodes/ep01-act07.music.json
  1 the remains, Young's guess   0 - 46.6       MUS-016 story (alone 0-2.4 at -26, then -34 under the voice)
  2 the 1995 answer              46.2 - 65.4    MUS-018 the turn (-33), dips under "A hundred and fifty-one years" (phone check lost "151") and "the eye gave an answer"
  3 the name, the list, Kendal   65.1 - 104.4   MUS-016 story (-34), continues the opening's colour
  4 the question, two answers    103.96 - 180.4 MUS-017 near-silent (-53); quiet under "is your red my red?"
  5 the screen cliffhanger       180.08 - 208.0 MUS-018 (-33), dips under "Red, green, and blue." and the question
  6 next to you, live well       207.75 - 234.16 MUS-016 reprise (-35), alone after "live well." (-27)
No riser or sub: SFX-025 is at its episode cap."""
import json, os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "gate1_act7"))
from warp160 import warp  # Sam, 1 Dec 2026: the 160 wpm take; the times below are on the 149 wpm take and are warped
M = "public/music/"
S, A, C = M + "singularity_density_and_time.mp3", M + "aether_density_and_time.mp3", M + "caverns_density_and_time.mp3"
cues = [
    {"name": "1 the remains, Young's guess", "file": S, "from": 20, "at": 0.0, "until": 47.0, "fadeIn": 0.6, "fadeOut": 1.0, "lufs": -34,
     "levels": [[0, -26], [2.1, -26], [2.9, -34], [47.0, -34]]},
    {"name": "2 the 1995 answer", "file": C, "from": 85, "at": 46.2, "until": 65.4, "fadeIn": 0.6, "fadeOut": 0.8, "lufs": -33,
     "levels": [[46.2, -33], [47.0, -33], [47.3, -39], [49.6, -39], [50.2, -33], [59.2, -33], [59.5, -40], [61.6, -40], [61.9, -33], [65.4, -33]]},
    {"name": "3 the name, the list, Kendal", "file": S, "from": 86, "at": 65.1, "until": 104.4, "fadeIn": 0.6, "fadeOut": 0.8, "lufs": -34},
    {"name": "4 the question, two answers", "file": A, "from": 40, "at": 103.96, "until": 180.4, "fadeIn": 0.6, "fadeOut": 0.5, "lufs": -53},
    {"name": "5 the screen cliffhanger", "file": C, "from": 120, "at": 180.08, "until": 208.0, "fadeIn": 0.6, "fadeOut": 0.8, "lufs": -33,
     "levels": [[180.08, -33], [200.2, -33], [200.5, -40], [207.2, -40], [208.0, -36]]},
    {"name": "6 next to you, live well", "file": S, "from": 140, "at": 207.75, "until": 234.16, "fadeIn": 0.8, "fadeOut": 0.03, "lufs": -35,
     "levels": [[207.75, -35], [231.2, -35], [232.0, -27], [234.16, -27]]},
]
for c in cues:
    c["at"], c["until"] = warp(c["at"]), warp(c["until"])
    if "levels" in c:
        c["levels"] = [[warp(t), v] for t, v in c["levels"]]
END = 219.15
cues[-1]["until"] = END
cues[-1]["levels"][-1][0] = END
spec = {"dur": END, "cues": cues,
        "quiet": [[warp(123.3), warp(128.3), -62, 0.3]],
        "events": [],
        "ids": {"cues": ["MUS-016", "MUS-018", "MUS-016", "MUS-017", "MUS-018", "MUS-016"], "events": []}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "src", "episodes", "ep01-act07.music.json")
json.dump(spec, open(out, "w"), indent=1)
print("ok", out)
