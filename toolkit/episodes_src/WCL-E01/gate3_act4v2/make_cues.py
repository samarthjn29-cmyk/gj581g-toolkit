"""WCL-E01 act 4 v2: music in places (MUS-016 Singularity, MUS-017 AETHER, MUS-018 CAVERNS; Sam, 29 Nov 2026: "Go with middle music.").
Run from library/:  python3 ../episodes_src/WCL-E01/gate3_act4v2/make_cues.py  -> src/episodes/ep01-act04-v2.music.json
Same cue map Sam approved in the locked act 4 v4 middle mix (soundbed_test/cues/act4_mid_cues.json), now on the registered files:
  1 back to Newton          0 - 67.3    MUS-016 story cue (alone 0-2.0 at -26, then -34 under the voice)
  2 the old belief          66.5 - 78.0 MUS-017 near-silent (-53)
  3 the crucial experiment  77.4 - 88.4 MUS-018 the turn ("Newton suspects it's the other way round")
  4 the test and sorting    87.8 - 178.2 MUS-017 near-silent (the test, "It doesn't.", the sorting room, the quotes)
  5 the letter, the question 177.9 - 215.7 MUS-016 reprise, dips under the quotes, alone for the end hold
New in v2 (Gate 2 approved 29 Nov): the act's one punch, set-up "...into something else." (103.28) then "It doesn't." (104.77-104.93):
  riser MUS-015 (2.5 s) ending on 104.93, sub SFX-025 at 104.93 on the I2 picture pop (beat hitSec 6.2 = 98.73 + 6.2);
  the bed drops further for the breath before the punch (103.6-104.9).
Phone check (29 Nov 2026): 'but' 56.78, 'round' 79.30, 'crucis' 84.06 and 'blue' 102.38 were lost on a phone speaker:
  cue 1 dips to -40 over 56.6-57.1, CAVERNS -33 -> -36 with a -44 dip over "crucis" (83.95-84.7), riser -30 -> -38 and started 0.5 s into its file at 102.93, after "blue" (a cue, not an event)."""
import json, os
M = "public/music/"
S, A, C = M + "singularity_density_and_time.mp3", M + "aether_density_and_time.mp3", M + "caverns_density_and_time.mp3"
END = [[177.9, -35], [196.8, -35], [197.2, -39], [198.9, -39], [199.4, -35], [205.8, -35], [206.0, -38.5], [207.6, -38.5], [208.0, -35],
       [212.7, -35], [213.9, -27], [215.7, -27]]
cues = [
    {"name": "1 back to Newton", "file": S, "from": 20, "at": 0.0, "until": 67.3, "fadeIn": 0.6, "fadeOut": 1.2, "lufs": -34,
     "levels": [[0, -26], [2.0, -26], [2.9, -34], [56.3, -34], [56.6, -40], [57.1, -40], [57.4, -34], [67.3, -34]]},
    {"name": "2 the old belief", "file": A, "from": 40, "at": 66.5, "until": 78.0, "fadeIn": 0.8, "fadeOut": 0.5, "lufs": -53},
    {"name": "3 the crucial experiment", "file": C, "from": 85, "at": 77.4, "until": 88.4, "fadeIn": 0.5, "fadeOut": 0.8, "lufs": -36,
     "levels": [[77.4, -36], [83.7, -36], [83.95, -44], [84.7, -44], [84.95, -36], [88.4, -36]]},
    {"name": "4 the test and the sorting", "file": A, "from": 60, "at": 87.8, "until": 178.2, "fadeIn": 0.8, "fadeOut": 0.6, "lufs": -53},
    {"name": "5 the letter and the question", "file": S, "from": 140, "at": 177.9, "until": 215.7, "fadeIn": 1.0, "fadeOut": 1.0, "lufs": -35,
     "levels": END},
    # the riser as a cue so it can start 0.5 s into its file: after "blue" (102.42-102.7), its top on the hit at 104.93
    {"name": "riser MUS-015", "file": "public/sfx/kit/riser_turn_act3_v1.wav", "from": 0.5, "at": 102.93, "until": 104.93,
     "fadeIn": 0.15, "fadeOut": 0.03, "lufs": -38},
]
spec = {"dur": 215.7, "cues": cues,
        "quiet": [[103.6, 104.9, -62, 0.2]],
        "events": [{"name": "hit SFX-025", "file": "public/sfx/kit/mechanical/sub_impact_v1.wav", "at": 104.93, "lufs": -29}],
        "ids": {"cues": ["MUS-016", "MUS-017", "MUS-018", "MUS-017", "MUS-016", "MUS-015"], "events": ["SFX-025"]}}
out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "..", "library", "src", "episodes", "ep01-act04-v2.music.json")
json.dump(spec, open(out, "w"), indent=1)
print("ok", out)
