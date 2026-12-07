#!/usr/bin/env python3
"""look-system-check.py: does an act keep the episode's one look?

  python3 scripts/look-system-check.py ACT.json [ACT2.json ...] [--look ../episodes_src/WCL-E02/look_system.json]
  (without --look it reads episodes_src/<episode>/look_system.json from the act's episodeId)

Why (Sam, 7 Dec 2026: "streamline the process"): act 3 drifted from acts 1-2 (sans captions, navy and graph-paper charts,
glossy emoji) and it was only found at Gate 2, after four render-and-panel rounds. The channels hold one look per video
(Vox, Color names; Howtown, Dog vision: one dark ground for every graphic). The episode's look is written once
(episodes_src/<EP>/look_system.json, from the project page styles/E02_LOOK_SYSTEM_*.md) and every act is checked against it at
Gate 1 (plan-check) and Gate 2 (preflight), before anything is rendered.

Checks, per act:
  1  every caption and label is in one of the episode's caption faces (mono source lines excepted);
  2  every person's name uses the episode's name device and style;
  3  every made graphic (a shot whose ground class is a graphic ground) uses the episode's graphic theme;
  4  no retired source is used.
FAIL on any miss; prints the shot and what it should be."""
import json, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
import os
look_f = sys.argv[sys.argv.index("--look") + 1] if "--look" in sys.argv else None
if not look_f and args:   # found from the act's episodeId (WCL-E02-act03 -> episodes_src/WCL-E02/look_system.json)
    ep = json.load(open(args[0])).get("episodeId", "").split("-act")[0]
    look_f = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "episodes_src", ep, "look_system.json")
    if not os.path.exists(look_f):
        print(f"look-system: no look system for {ep or 'this episode'} yet (write episodes_src/{ep}/look_system.json at Gate 0)"); sys.exit(0)
L = json.load(open(look_f)); acts = [a for a in args if a != look_f]
fails = 0
for act in acts:
    d = json.load(open(act)); n = 0
    for b in d["beats"]:
        labs = (b.get("overlay") or {}).get("labels", [])
        for l in labs:
            face = l.get("face") or "mono"   # Label: no face = the mono source line
            if l.get("device") == "name":
                want = L["name_device"]
                if l.get("deviceStyle", "block") != want.get("deviceStyle", "block"):
                    print(f"FAIL {act.split('/')[-1]} {b['id']}: name '{l.get('text')}' style {l.get('deviceStyle', 'block')}, episode uses {want.get('deviceStyle')}"); n += 1
            elif face != "mono" and face not in L["caption_faces"]:
                print(f"FAIL {act.split('/')[-1]} {b['id']}: caption '{l.get('text')}' in {face}, episode face is {L['caption_faces']}"); n += 1
        if b.get("groundClass") in L["graphic_grounds"] and b.get("themeId") != L["graphic_theme"]:
            print(f"FAIL {act.split('/')[-1]} {b['id']}: made graphic on {b.get('themeId')}, episode graphic ground is {L['graphic_theme']}"); n += 1
        blob = json.dumps(b)
        for rid, why in L.get("retired_sources", {}).items():
            if f'"{rid}"' in blob: print(f"FAIL {act.split('/')[-1]} {b['id']}: uses {rid} ({why})"); n += 1
    print(f"look-system {act.split('/')[-1]}: {'ok' if n == 0 else f'{n} FAIL'}"); fails += n
sys.exit(1 if fails else 0)
