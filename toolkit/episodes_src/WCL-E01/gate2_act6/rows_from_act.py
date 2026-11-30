"""Beat_Sheet rows 338-408 (columns H-V) after Gate 2: the ID columns (Visual .. Source) are re-read from the built
act file, so the sheet's Registry_Check counts what the act really uses (Gate 2 merged D2 into D, moved beat 20 to E1,
merged I2/J/L into one LensDive shot and re-cast transitions; see director/ep01-act06_brief.md). Spoken, music, proof
and the Gate 1 notes are kept; changed shots get a 'Gate 2:' line. Writes act6_rows_gate2.json."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
LIB = os.path.join(HERE, "..", "..", "..", "library")
rows = json.load(open(os.path.join(HERE, "..", "gate1_act6", "act6_rows.json")))
act = json.load(open(os.path.join(LIB, "src", "episodes", "ep01-act06.json")))
shot_of = {b: s for s in act["beats"] for b in s["beats"]}
CHANGED = {"N_brewster_book": "N1 and N2 are one PageStage book shot (pp.202-203)", "A_manchester": "PageStage pan (page variety, Sam 30 Nov)", "D_ransome": "PageStage lift; D2 merged in", "E1_next_day": "PageStage pan; takes beat 20", "E2_in_situ": "PageStage clip on a colour field", "F_pellucid": "PageStage pan", "G_lens": "PageStage spotlight; TRN-023 iris", "I1_second_eye": "PageStage lift; TRN-017", "P_funeral": "PageStage clip; TRN-011 band", "C2_last_line": "PageStage book pp.198-199 on the dark desk","D_ransome": "D2 merged in (the wish strip lands on the Ransome page; a one-beat page broke the 4 s rule); ground a washed blur of p.199",
           "E1_next_day": "takes beat 20 so p.201 stays 5.5 s; TRN-020 page turn from p.199",
           "E2_in_situ": "beats 21-22, TRN-007 slide (never two page turns in a row); ground a washed blur of p.202",
           "I2_window": "I2, J and L are one LensDive shot (no cut on a held stage)",
           "B_famous": "TRN-026 torn paper (plan to portrait)", "C1_evening": "TRN-024 light leak into candlelight; linocut without the prism",
           "C2_last_line": "TRN-007 slide", "G_lens": "TRN-023 iris out of the eye", "K_wrong": "TRN-007 slide", "N1_brewster": "TRN-017 lens settle",
           "P_funeral": "TRN-011 band", "O_window": "TRN-004 canvas pan (TRN-007 at its episode cap)", "Q_waits": "TRN-024 light leak (a jump in time)", "A0_title": "stays cream (LOK-033): act 5 v2c ends cream"}
# IDs on screen for only part of a shot count only on the beats they show in (stickers; the I2 quote chips)
WIN = {}
for sh in act["beats"]:
    ov = sh.get("overlay", {})
    for st in ov.get("stickers", []):
        a0 = sh["start"] + st["atSec"]
        a1 = sh["start"] + st.get("untilSec", sh["end"] - sh["start"])
        for i in (st["srcId"], "VIS-060"):
            lo, hi = WIN.get((sh["id"], i), (a0, a1))
            WIN[(sh["id"], i)] = (min(lo, a0), max(hi, a1))
    for q in ov.get("quotes", []):
        ws = [w["atSec"] for l in q["lines"] for w in l["words"]]
        a0, a1 = sh["start"] + min(ws), sh["start"] + q.get("untilSec", sh["end"] - sh["start"])
        WIN[(sh["id"], "TXT-025")] = (a0, a1)
        if sh["component"] == "LensDive":
            WIN[(sh["id"], "SRC-067")] = (a0, a1)
out = []
for r in rows:
    bid = r[0]
    sh = shot_of[bid]
    s, e = next((a_, b_) for x_, a_, b_ in sh["beatTimes"] if x_ == bid)  # Gate 3 moved four cuts
    first = sh["beats"][0] == bid
    A = [x for x in sh["assets"] if (sh["id"], x) not in WIN or (WIN[(sh["id"], x)][0] < e - 0.15 and WIN[(sh["id"], x)][1] > s + 0.15)]
    pick = lambda pre: ", ".join(x for x in A if x.startswith(pre))
    vis = ", ".join(x for x in A if x.startswith("VIS-"))
    trn = next((x for x in A if x.startswith("TRN-") and x != "TRN-001"), "TRN-001") if first else "TRN-001"
    if sh["transitionIn"] == "cut" and first:
        trn = "TRN-001"
    sfx = []
    for c in act["audio"]:
        if s - 0.2 <= c["atSec"] < e - 0.2 + (0.2 if bid == "E01-A6-71" else 0):
            if c["id"] not in sfx:
                sfx.append(c["id"])
    note = r[21]
    if first and sh["id"] in CHANGED:
        note = f"Gate 2 ({sh['id']}): {CHANGED[sh['id']]}. " + note
    nr = list(r)
    nr[2], nr[3] = f"{s:.2f}", f"{e:.2f}"
    nr[8] = vis
    nr[9] = pick("TXT-")
    nr[10] = pick("MOT-")
    nr[11] = trn
    nr[12] = pick("LOK-")
    nr[13] = ", ".join(sfx)
    nr[15] = pick("TEX-")
    nr[16] = pick("MAP-")
    nr[18] = pick("SRC-")
    nr[21] = note
    out.append(nr)
json.dump(out, open(os.path.join(HERE, "act6_rows_gate2.json"), "w"), indent=1, ensure_ascii=False)
print(len(out), "rows")
