"""WCL-E01 act 3 v2: music in places (MUS-016 Singularity, MUS-017 AETHER, MUS-018 CAVERNS; ENERGY.md; Sam, 29 Nov 2026).
Run from library/:  python3 ../episodes_src/WCL-E01/gate3_act3v2/make_cues.py  -> src/episodes/ep01-act03-v2.music.json
Times are act seconds (NAR-003 word times + the 2.4 s slate), the same turns as the locked act 3:
  1 the talk   0 - 51.2   MUS-016 story cue, the town's Society and the paper (quote spans stay quiet)
  2 the match  50.7 - 99.8 MUS-017 AETHER, near-silent under the evidence (the page, the colours)
  3 the turn   102.1 - 127.0 MUS-018 CAVERNS, the one turn cue: riser into "what a scientist should", sub hit on the prism
  4 the guess  126.5 - 183.4 MUS-017 again, a second explanation stretch (blue, duller / more alike)
  5 the wish   183.6 - 208.1 MUS-016 reprise from the same place as cue 1, may play alone after "born."
Phone check (29 Nov 2026): "its filled with clear fluids" (108.0-109.2) was lost under CAVERNS, so cue 3 is -37 and 107.7-109.9 is a quiet span.
Tracks build in over their first 20 s, so every cue starts at about 20 s into its track. Music-editor shifts (music-beats.py, report only)
applied: cue 1, 4, 5 `from` (under 0.2 s) and the fade-outs of cues 1-4; cue 2 `from` +4.27 s rejected (not a beat nudge); cue 5 fadeOut stays 0.6."""
import json, os
M = "public/music/"
S, A, C = M + "singularity_density_and_time.mp3", M + "aether_density_and_time.mp3", M + "caverns_density_and_time.mp3"
cues = [
    {"name": "1 the talk", "file": S, "from": 19.85, "at": 0.0, "until": 51.2, "fadeIn": 0.03, "fadeOut": 1.93, "lufs": -34,
     "levels": [[0, -26], [2.0, -26], [2.8, -34], [51.2, -34]]},
    {"name": "2 the match", "file": A, "from": 20.0, "at": 50.7, "until": 99.8, "fadeIn": 0.5, "fadeOut": 1.41, "lufs": -48},
    {"name": "3 the turn", "file": C, "from": 20.0, "at": 102.1, "until": 127.0, "fadeIn": 0.05, "fadeOut": 1.94, "lufs": -37},
    {"name": "4 the guess", "file": A, "from": 89.81, "at": 126.5, "until": 183.4, "fadeIn": 1.5, "fadeOut": 2.17, "lufs": -48},
    {"name": "5 the wish", "file": S, "from": 19.85, "at": 183.6, "until": 208.1, "fadeIn": 0.5, "fadeOut": 0.6, "lufs": -35,
     "levels": [[183.6, -35], [206.7, -35], [207.08, -27], [208.1, -27]]},
]
spec = {"dur": 208.1, "cues": cues,
        "quiet": [[85.45, 88.85, -50, 0.3], [107.7, 109.9, -50, 0.3], [129.4, 131.9, -50, 0.3], [165.4, 171.3, -50, 0.4],
                  [180.95, 183.5, -55, 0.06], [192.6, 194.6, -50, 0.3]],
        "events": [{"name": "riser", "file": "public/sfx/kit/riser_turn_act3_v1.wav", "at": 99.6, "lufs": -30},
                   {"name": "hit SFX-025", "file": "public/sfx/kit/mechanical/sub_impact_v1.wav", "at": 102.1, "lufs": -29}],
        "ids": {"cues": ["MUS-016", "MUS-017", "MUS-018", "MUS-017", "MUS-016"], "events": ["MUS-015", "SFX-025"]}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "src", "episodes", "ep01-act03-v2.music.json")
json.dump(spec, open(out, "w"), indent=1)
print("ok", out)
