"""Beat_Sheet rows 409-494 (H-V) after act 7 Gate 2: the ID columns are re-read from the built act file so Registry_Check
counts what the act really uses; changed shots get a 'Gate 2:' line. Writes act7_rows_gate2.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "library")
rows = json.load(open(os.path.join(HERE, "..", "gate1_act7", "act7_rows.json")))
act = json.load(open(os.path.join(LIB, "src", "episodes", "ep01-act07.json")))
shot_of = {b: s for s in act["beats"] for b in s["beats"]}
CHANGED = {"A_title_manchester": "A0 and A1 are one shot on act 6's plate (no jump at a cut)",
           "B1_sensing": "EyeDiagram plate (act 6 callback): the front clear, the question at the sensing part (Sam, 30 Nov 2026: fewer textbook pages)",
           "C_young_guess": "C1 and C2 are one ConeTrio shot: the three lights appear on 'Three' (no page; Sam, 30 Nov 2026: fewer textbook pages)",
           "E2_answer": "CinemaFX flare on 'answer' (the crack of light)",
           "F1_name": "pieces: the 1834 portrait and two colour pieces (a duotone turned the geranium cut-out black)",
           "F2_daltonism": "LetterDrop (TXT-023) is the picture",
           "G_list": "Gate 3 (Sam, 1 Dec 2026: the carousel 'just not giving enough information ... colors also feel very dim'): a bright list on the abstract rise plate, NAMED AFTER JOHN DALTON: the dalton (1 Da, weighs atoms) and daltonism as accents on their words, Dalton's law, the lunar crater Dalton, John Dalton Street",
           "I1_newton": "a new geranium photo (SRC-072, Sam asked to change it) with Newton's answer in chips, CinemaFX dolly and dust (no page; p.90 stays once, in L2)",
           "H_kendal": "CinemaFX candle rays, dust and flicker (texture; Sam, 30 Nov 2026)",
           "K1_diary": "TimelineRail: the weather diary 1787 to 1844 (act 2's diary; no page)",
           "K2_instruments": "FootagePlate: a weather station today (Sam: more video backgrounds)",
           "P1_next_to_you": "FootagePlate: friends on the grass under one sky (Sam: more video backgrounds)",
           "L1_made_fresh": "keyword shot on the softened screenprint bloom with a CinemaFX dolly (no component draws the eye that colours the flower)",
           "L2_lean": "the p.90 card on its washed page",
           "N1_sunlight": "PageStage spotlight on Fig. 18",
           "N2_screen": "CinemaFX dolly 8% into the sub-pixels (FootagePlate push is capped at 3%)",
           "P1_next_to_you": "FootagePlate: friends on the grass under one sky (SRC-071; Sam: more video backgrounds)"}
out = []
for r in rows:
    s = shot_of[r[0]]
    a = s["assets"]
    pick = lambda pre: ", ".join(x for x in a if x.startswith(pre))
    first = s["beats"][0] == r[0]
    note = r[21] + (f" Gate 2: {CHANGED[s['id']]}." if first and s["id"] in CHANGED else "")
    vis = pick("VIS-") or ("TXT-023" if s["component"] == "LetterDrop" else "TXT-024")
    t0, t1 = float(r[2]), float(r[3])
    sfx = ", ".join(dict.fromkeys(c["id"] for c in act["audio"] if t0 - 0.2 <= c["atSec"] < t1 - 0.2 and c["id"].startswith("SFX-")))
    out.append([r[0], r[1], r[2], r[3], None, None, None, r[7], vis, pick("TXT-"), pick("MOT-"),
                r[11] if r[11] in a or r[11] == "TRN-001" else (next((x for x in a if x.startswith("TRN-") and x != "TRN-001"), "TRN-001") if first else "TRN-001"),
                pick("LOK-"), sfx, r[14], pick("TEX-"), pick("MAP-"), "", pick("SRC-"), "" if s["id"] in ("B1_sensing", "C_young_guess", "I1_newton", "K1_diary", "K2_instruments", "P1_next_to_you") else r[19], r[20], note])
json.dump(out, open(os.path.join(HERE, "act7_rows_gate2.json"), "w"), indent=1, ensure_ascii=False)
print(len(out))
