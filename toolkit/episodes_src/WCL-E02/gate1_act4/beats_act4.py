"""WCL-E02 act 4 'The speck' (the DNA): Gate 1 beat sheet rows from act4_cuts.json, six-channel way and the E02 look system
(7 Dec 2026): real sources first and full frame (the 1807 note, Dalton's 1798 pages, Hunt's own typed line, a real retina
and X chromosome, real lab and flower footage), every made graphic on the neutral near-black ground (SRC-160, LOK-009 labels,
saffron highlighter, cone colours only on cone shapes), flat Twemoji only, hard cuts by default, slash name chips, no honesty
tags, <= 1 sentence caption per 30 s, no question on screen, no stock under a caption.
Mechanism act: the held MechanismStage (VIS-074) carries the gene page (typical page / Dalton's page = ONE input swapped).
Row = [Beat, Act, Start, End] + [None x3] + [Spoken .. Notes] (H-V). NEW-1..3 are new sources (proposed SRC-161..163).
Act 4 opens on act 3's last frame (the speck plate in LOK-009)."""
import json, os, re, difflib
os.chdir(os.path.dirname(os.path.abspath(__file__)))
C = json.load(open("act4_cuts.json"))
W = json.load(open("act4_words_final.json"))
SC = json.load(open("../story/WCL-E02_script_v6.json"))
LN = json.load(open("act4_lines_final.json"))
_NUM = {"one":"1","two":"2","three":"3","four":"4","five":"5","six":"6","seven":"7","eight":"8","nine":"9","ten":"10","hundred":"100"}
def norm(t):
    n = re.sub(r"[^a-z0-9]", "", t.lower().replace("colour", "color").replace("sceptic", "skeptic").replace("fibres", "fibers"))
    return _NUM.get(n, n)

def w(word, after=0.0, end=False):
    for t, a, b in W:
        if norm(t) == norm(word) and a >= after - 1e-6:
            return f"{(b if end else a):.2f}"
    raise KeyError(word)

# ---- spoken text in the script's own words (whisper -> script word map)
order = [l for l in SC["lines"] if l["scene"] == 4 and l["id"] != "a4-51"]
stoks = []
for l in order:
    stoks += [t for t in re.sub(r"\[[^\]]*\]", " ", l["text"]).split()]
sn = [norm(t) for t in stoks]
wn = [norm(t[0]) for t in W]
sm = difflib.SequenceMatcher(None, wn, sn, autojunk=False)
wmap = {}
for tag, i1, i2, j1, j2 in sm.get_opcodes():
    if tag == "equal" or (tag == "replace" and i2 - i1 == j2 - j1):
        for k in range(i2 - i1): wmap[i1 + k] = stoks[j1 + k]
    elif tag == "replace":
        for k in range(i2 - i1): wmap[i1 + k] = stoks[min(j1 + k, j2 - 1)] if k < j2 - j1 else None
def spoken(s, e):
    out = []
    for i, (t, a, b) in enumerate(W):
        if s - 0.01 <= a < e - 0.01:
            m = wmap.get(i, t)
            if m: out.append(m)
    t = " ".join(out)
    t = re.sub(r"\s+([,.?!;:])", r"\1", t)
    return t.replace("Men have one Women have two", "Men have one X. Women have two").replace("Men have one Women", "Men have one X. Women")

G = "LOK-009, LOK-010"          # made graphics: the near-black ground (SRC-160), headline serif labels
PG = "LOK-036, LOK-027, LOK-010" # a period page on the paper desk
PH = "LOK-010"                  # a real picture or footage, full frame
BK = "SRC-160"
MUS = "MUS-023"
NEW = {"NEW-1": "SRC-161 Twemoji flat set for act 4 (book, printer, eye, hand, gloves, door, brain, man, woman; CC BY 4.0, credit in the description)",
       "NEW-2": "SRC-162 Retina photograph (fundus, NEI via Wikimedia Commons, public domain): to be cleared at Gate 2",
       "NEW-3": "SRC-163 Human X chromosome (NHGRI karyotype photograph, public domain via Wikimedia Commons): to be cleared at Gate 2"}
nf = lambda *k: "; ".join(f"{x}: {NEW[x]}" for x in k)
# kind of each beat for the picture-share count: R real picture / page / typed real words, S stock footage, M made graphic
S = {}
def shot(k, vis, txt, mot, trn, look, tex, src, proof, new, note, beats):
    S[k] = (vis, txt, mot, trn, look, tex, src, proof, new, note, beats)

shot("A", "VIS-079, VIS-020", "TXT-010", "MOT-001, MOT-013", "TRN-001", "LOK-009, LOK-010", "", BK, "", "",
     "Calm after the peak (the join: frame 0 = act 3's last frame, the speck plate in LOK-009, SRC-079 callback of act 1; push 1.00 -> 1.02, no text, the question was spoken last act). A THE SPECK.",
     [("M", f"Frame 0 is act 3's last frame exactly (`join`); the push carries on from it; no label. On 'speck' {w('spec')} the plate stops moving; a hard cut leaves it.", "SFX-024", {"callback": {"of": "act 3 X_speck (join)", "why": "the frame act 3 ended on: act 4 opens on the very same frame"}, "src": "SRC-079"})])
shot("B", "VIS-072, VIS-016", "TXT-011, TXT-010, TXT-024", "MOT-014, MOT-013", "TRN-001", PG, "TEX-009", "SRC-070", "", "",
     "Calm, the team named (real page: Hunt's citation, SRC-070 callback of act 1, typed on its own card; name device `/ Name`, stamp `/1995`). B WHO.",
     [("R", f"Hard cut; the citation card lands on the desk (`/1995` stamp) on 'same small team' {w('same')}; the title line `The chemistry of John Dalton's color blindness` sits whole.", "SFX-006", {"callback": {"of": "act 1 (Hunt 1995 citation card)", "why": "the same paper the act-1 viewer met as a citation: now its first author is named"}}),
      ("R", f"Two small place chips `LONDON` on 'London' {w('London')} and `CAMBRIDGE` on 'Cambridge' {w('Cambridge')} (DatelineTag, 3-6 frames each); the card drifts 1.00 -> 1.02 (MOT-001).", "SFX-026", {}),
      ("R", f"Slash name chip `/ David Hunt` (MOT-014) on 'David Hunt' {w('David', 8.0)}; the first author's name on the card lit in a flat saffron highlighter (2 s to read).", "SFX-026", {"txt": "TXT-024, TXT-010, TXT-017"})])
shot("C", "VIS-020", "TXT-024, TXT-010, TXT-009", "MOT-002, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm, the viewer's job (a held tile that stays at the corner until beat 78; no question mark on screen). C KEEP ONE NUMBER.",
     [("M", f"KineticLine `KEEP ONE NUMBER` builds on 'one number' {w('number', 11.0)}; near-black ground, headline serif.", "SFX-026", {}),
      ("M", f"The line shrinks to a corner tile `KINDS OF CONE` with one empty slot (a blank circle, no digit, no question mark) on 'kinds of cone' {w('kinds', 14.0)}; it stays there to beat 78. UnwipeExit not used (the tile is the act's held device).", "SFX-026", {})])
shot("D", "VIS-016, VIS-019, VIS-075", "TXT-024, TXT-011, TXT-010", "MOT-001, MOT-013", "TRN-001", PH, "", "", "", nf("NEW-2"),
     "Calm, the sample (a real retina; cutaway into the eye drawing; TODAY photo, no paper). D THE RETINA.",
     [("M", f"Three flat specks (tiny brown dots) sit in a row on the near-black ground; chip `DRIED SPECKS` on 'dried specks' {w('dried')}.", "SFX-026", {"vis": "VIS-020", "src": BK, "look": G}),
      ("R", f"Hard cut to the real retina photograph full frame (NEW-2); stamp `TODAY`; chip `RETINA` on 'retina' {w('retina')}. One slow push (MOT-001).", "SFX-006", {"src": "", "proof": "public/assets/sources/retina_fundus_nei_commons.jpg", "new": nf("NEW-2")}),
      ("R", f"CutawayCallout (VIS-075): the photo stays real; a thin ring on the back of the eye and chip `CONES` on 'cones' {w('combs')}; EyeDiagram (VIS-019) outline slides in beside it showing where the photo sits.", "SFX-026", {"vis": "VIS-075, VIS-019", "src": ""})])
shot("E", "VIS-024, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm, then the mechanism (drawn doubling, one cut-in of today's lab; no stock under a chip but the TODAY tag). E THE COPIES.",
     [("M", f"One thin, faint strand on near-black with a thin ring around it (a magnifier ring shows only blur) on 'the catch' {w('catch')}.", "SFX-026", {"vis": "VIS-020"}),
      ("M", f"Chip `A TINY AMOUNT` on 'tiny amount' {w('tiny')}; the strand stays faint; hold.", "", {"vis": "VIS-020"}),
      ("S", f"Dissolve (TRN-030, the act's 1st: from the drawing to a lab today) into the multichannel pipette (SRC-081) on 'as we said at the start' {w('said')}; tag `TODAY · NOT THE 1995 LAB`; no caption under the clip.", "SFX-006", {"trn": "TRN-030", "vis": "VIS-016", "src": "SRC-081", "look": PH, "txt": "TXT-010"}),
      ("S", f"The clip runs on; no chip, no label (stock never under a caption).", "", {"vis": "VIS-016", "src": "SRC-081", "look": PH, "txt": "TXT-010"}),
      ("M", f"Hard cut back to the strand: it doubles, then the pair doubles (1, 2, 4, 8 strands), chip `PCR` and `x2` on 'copied the copies' {w('copied', 35.0)}; the field fills to a crowd on 'millions' {w('millions')} (ScaleField, VIS-024).", "SFX-026", {"vis": "VIS-024, VIS-020"})])
shot("F", "VIS-060, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", nf("NEW-1"),
     "Calm, the analogy planted (flat Twemoji printer and book on near-black). F THE PHOTOCOPIER.",
     [("M", f"Flat printer icon prints one line onto a sheet on 'photocopier' {w('photocopier')}; chip `ONE LINE` on 'one line' {w('line', 40.0)}.", "SFX-026", {"new": nf("NEW-1")}),
      ("M", f"The flat book opens behind it, a very long book (the pages run off the frame) on 'very, very long book' {w('very', 42.0)}; the sheet leaves with one line marked in saffron.", "SFX-026", {})])
shot("G", "VIS-054, VIS-020", "TXT-024, TXT-010, TXT-009", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", nf("NEW-1"),
     "Calm, the doubt answered in three steps (WhatWeKnow, VIS-054: a held panel `WHOSE DNA` with three slots; slot 1 fills now, slot 2 at beat 26, slot 3 at beat 32). G HOW DO YOU KNOW.",
     [("M", f"Panel `WHOSE DNA` builds with three empty slots on 'skeptic' {w('skeptic')}; saffron chip `A SKEPTIC`.", "SFX-026", {}),
      ("M", f"A flat hand icon hovers above the speck on the bench on 'here's your question' {w('question')}.", "SFX-026", {}),
      ("M", f"The hand reaches toward the speck on 'someone' {w('someone')}.", "", {}),
      ("M", f"The hand freezes mid-air, then lifts away on 'Fair question' {w('Fair')}; hold.", "", {}),
      ("M", f"Slot 1 fills `INSIDE THE EYE` with a flat eye icon on 'inside the eye' {w('inside')}.", "SFX-026", {"mot": "MOT-003, MOT-013"}),
      ("M", f"Flat gloves icon and a flat door icon tick in on 'sterile gloves' {w('sterile')} / 'a fresh room' {w('fresh')} (stagger 0.15 s).", "SFX-026", {}),
      ("M", f"Slot 1 locks lit (saffron) on 'One down' {w('One', 57.0)}; two slots left.", "SFX-015", {"mot": "MOT-003, MOT-013"})])
shot("H", "VIS-054, VIS-017", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm (the second step). H EVERY TIME.",
     [("M", f"Six flat specks in a row, each with its own small pile of strands rising on 'each copying run' {w('each')}.", "SFX-026", {"vis": "VIS-024"}),
      ("M", f"Every pile ends in the same saffron mark on 'same result' {w('same', 62.0)}; chip `SAME RESULT`.", "SFX-026", {"vis": "VIS-024"}),
      ("M", f"Slot 2 locks lit on 'Two down' {w('Two', 64.0)}; one slot left.", "SFX-026", {"vis": "VIS-054"})])
shot("I", "VIS-054, VIS-024", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm, then the sneaky answer (an empty space on the bench; drawn; one new idea per beat). I THE ABSENCE.",
     [("M", f"Slot 3 opens, headed `WHAT THEY DIDN'T FIND` on 'sneakier' {w('sneakier')}; the piles fold flat; one dashed empty space stays on the bench.", "SFX-026", {"vis": "VIS-054"}),
      ("M", f"The dashed space alone, held (calm) on 'what they didn't find' {w('find')}.", "", {"vis": "VIS-054"}),
      ("M", f"A stray flat scrap drifts in and lands on a pile on 'Stray DNA tends to add things' {w('Stray')}.", "SFX-026", {"vis": "VIS-024"}),
      ("M", f"The scrap makes a new bar appear in the pile (a gene that shouldn't be there) on 'show up' {w('show', 76.0)}.", "SFX-026", {"vis": "VIS-024"}),
      ("M", f"The scrap blows away; the bar goes with it, the empty space stays empty on 'vanish' {w('vanish')}.", "SFX-021", {"vis": "VIS-024"}),
      ("M", f"Slot 3 locks lit; chip `AN ABSENCE` on 'absence' {w('absence', 80.0)}; all three slots lit; hold (calm).", "SFX-015", {"vis": "VIS-054"})])
shot("J", "VIS-072, VIS-029", "TXT-011, TXT-025, TXT-024, TXT-010", "MOT-014, MOT-013", "TRN-001", PG, "TEX-009", "SRC-068", "young1807_v2_p315.jpg", "",
     "Calm, the real note (SRC-068, Young 1807 Lectures vol. 2 p. 315: callback of act 1, the very page; one phrase marked per beat, 2 s to read; name chip text-only, no portrait). J YOUNG'S OWN WORDS.",
     [("R", f"Hard cut; the page lands on the desk; slash chip `/ Thomas Young` and `/1807` stamp on 'Thomas Young' {w('Thomas')}.", "SFX-006", {"callback": {"of": "act 1 (Young 1807 vol. 2 p. 315)", "why": "the guess the viewer heard in act 1 is now read in his own words on the very page"}, "proof": "public/assets/sources/young1807_v2_p315.jpg"}),
      ("R", f"The catalogue entry for Dalton's paper lights as a block (flat saffron highlighter) on 'short note' {w('note')}.", "SFX-017", {}),
      ("R", f"The entry's heading `Dalton` is underlined on 'Dalton's paper' {w('Dalton\'s', 85.0)}.", "", {"mot": "MOT-003, MOT-013"}),
      ("R", f"First phrase marked: `much more simple to suppose the absence or paralysis` on 'much more simple' {w('much')}.", "SFX-017", {}),
      ("R", f"Second phrase marked: `of those fibres of the retina, which` (the comma is Young's) on 'of those fibers' {w('those')}.", "", {}),
      ("R", f"`calculated to perceive red` marked; chip `YOUNG · 1807 · VOL. 2 · P. 315` (TXT-025, the quote verbatim from the page) on 'perceive red' {w('perceive')}.", "SFX-026", {"txt": "TXT-025, TXT-011, TXT-010"})])
shot("K", "VIS-012, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm, the callback to act 3 (the three bars, cone colours only on the cone shapes). K THREE NUMBERS.",
     [("M", f"Three flat bars `L` `M` `S` stand on near-black (ConeTrio, cone colours) on 'here's what the speck showed' {w('showed')}.", "SFX-026", {}),
      ("M", f"Chip `THREE NUMBERS` on 'three numbers' {w('three', 99.0)}; the bars hold, equal height; no motion until the next beat.", "", {})])
shot("L", "VIS-074, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-006", G, "", BK + ", SRC-161", "", nf("NEW-1"),
     "Calm, then the mechanism (the held MechanismStage, VIS-074: the gene page; the frame never moves; ONE input swapped, the page: typical, then Dalton's). The act's one designed turn (PushThrough, TRN-006) grows the stage out of the three bars. L THE GENE PAGE.",
     [("M", f"PushThrough (TRN-006; SFX-020) from the bars into a flat book that opens to one page (stage label `ONE PAGE`) on 'Open that very long book' {w('Open')}.", "SFX-020", {"trn": "TRN-006", "new": nf("NEW-1")}),
      ("M", f"Two slots on the page, `L` then `M`, side by side on a baseline, on 'long wave and middle wave genes' {w('long', 105.0)}.", "SFX-026", {}),
      ("M", f"A flat chromosome bar slides under the slots, labelled `X CHROMOSOME` (the real X comes at beat 79) on 'X chromosome' {w('X', 108.0)}.", "SFX-026", {}),
      ("M", f"Chip `A TYPICAL PAGE` on 'a typical page' {w('typical')}; the page lifts at its edge on 'pops up' {w('pops')}.", "SFX-026", {}),
      ("M", f"Typical page: the L bar rises on 'both rise' {w('both')}.", "", {}),
      ("M", f"The M bar rises beside it on 'M' {w('M,', 116.0)}; the page turns on 'Dalton's page' {w('Dalton\'s', 117.0)} (the one swapped input; chip `DALTON'S PAGE`).", "SFX-016", {}),
      ("M", f"Dalton's page: the L bar rises on 'L rises' {w('rises', 119.0)}.", "SFX-026", {}),
      ("M", f"The M slot stays flat, a dashed cut-line where the bar should be; hold on 'nothing' {w('nothing')}. Typed quote card `a LW but no MW opsin gene is present` (SRC-074, callback of act 1 J) with `HUNT ET AL. · SCIENCE · 1995 · P. 985` lands at the foot of the stage, 3 s to read.", "SFX-005", {"src": "SRC-074, SRC-160", "txt": "TXT-025, TXT-010", "callback": {"of": "act 1 J (Hunt p. 985 line)", "why": "act 1 showed the line before anyone knew what it meant: here it is read at the page where it lands"}})])
shot("M", "VIS-074, VIS-060", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", "",
     "Calm (the same stage held; the callback to F's photocopier). M THE TRAY STAYED EMPTY.",
     [("M", f"The flat printer from beat 15 returns beside the stage and starts a line marked `L` on 'photocopier for one line' {w('photocopier', 124.0)}.", "SFX-026", {"callback": {"of": "F (beat 15)", "why": "the planted analogy is paid off: the very copier that ran on the long-wave gene"}}),
      ("M", f"The `L` line runs into a neat stack on 'fine on the long wave gene' {w('fine')}.", "", {}),
      ("M", f"The stack settles; chip `READABLE` on 'readable' {w('readable')}.", "SFX-026", {}),
      ("M", f"The `M` tray beside it stays empty, dashed, on 'just stayed empty' {w('empty', 130.0)}; hold.", "SFX-005", {})])
shot("N", "VIS-074, VIS-012", "TXT-024, TXT-010, TXT-011", "MOT-014, MOT-013", "TRN-001", G, "", BK, "", "",
     "Peak setup, then calm (the whole act in one frame: two bars stand, one lies flat). N TWO NUMBERS.",
     [("M", f"Hard cut: three bars `L` `M` `S`; L and S stand, M lies flat on 'world built from only two numbers' {w('built')}.", "SFX-026", {"vis": "VIS-012"}),
      ("M", f"Slash chip `/ John Dalton` (text only, no portrait) on 'Dalton's world' {w('world', 136.0)}.", "SFX-026", {"vis": "VIS-012"}),
      ("M", f"Two lit marks `2`, not `3` on 'two, not three' {w('two,', 139.0)}; hold.", "SFX-005", {"vis": "VIS-012", "txt": "TXT-024, TXT-010"})])
shot("O", "VIS-012, VIS-020", "TXT-023, TXT-024, TXT-010", "MOT-011, MOT-013", "TRN-001", G, "", BK + ", SRC-070", "", "",
     "Peak (MUS-023's turn: 'Not red. Green.'; the one crisp move of the act, MOT-011). O NOT RED. GREEN.",
     [("M", f"The old label `RED` (Young's, struck through, as in act 1) hovers over the standing L bar on 'long wave one was gone' {w('gone')}.", "SFX-026", {}),
      ("M", f"The label holds over L on 'the so-called red one' {w('so', 143.0)}.", "", {}),
      ("M", f"The label slides off L onto the empty M slot and turns `GREEN` on 'Not red, green' {w('Not', 144.0)} (ExtremeEase MOT-011); SFX-025 in the pause before 'Not'.", "SFX-025", {"mot": "MOT-011, MOT-013"}),
      ("M", f"The word `DEUTERANOPE` types in once (LetterDrop TXT-023) on 'deuteranope' {w('deuteranope')}.", "SFX-026", {"txt": "TXT-023, TXT-010"}),
      ("M", f"Chip `NO MIDDLE-WAVE PIGMENT` on 'no middle-wave pigment' {w('pigment', 149.0)}; the M slot stays empty; hold.", "SFX-026", {})])
shot("P", "VIS-012, VIS-020", "TXT-024, TXT-010, TXT-011", "MOT-014, MOT-013", "TRN-001", G, "", BK, "", "",
     "Calm, the hold-over paid (Young right about three, wrong about which). P YOUNG WAS RIGHT.",
     [("M", f"Chip `LAST EPISODE` and three flat circles on one retina dot on 'Last episode left one thing to hold' {w('Last')}.", "SFX-026", {}),
      ("M", f"Slash chips `/ Thomas Young` and `/ John Dalton` (text only) side by side on 'whether Young was right about Dalton' {w('whether')}.", "SFX-026", {}),
      ("M", f"The three circles settle, one lifted off the dot on 'right about three, wrong about which one' {w('three', 156.0)}.", "SFX-026", {}),
      ("M", f"The lifted circle slides to the empty M slot on 'his own idea' {w('idea')}.", "SFX-020", {}),
      ("M", f"Three circles complete, chip `THREE KINDS OF CONE` on 'three kinds of cone' {w('three', 160.0)}.", "SFX-026", {})])
shot("Q", "VIS-072, VIS-029", "TXT-011, TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-001", PG, "TEX-009", "SRC-002", "dalton1798_p34.jpg", "",
     "Calm (Dalton's own page, SRC-002 p. 34, callback of act 1: the phrase that misled Young; then two scales). Q A FAIR MISS.",
     [("R", f"Hard cut; Dalton's page lands on the desk; `/1798` stamp on 'A fair miss' {w('fair', 163.0)}.", "SFX-006", {"callback": {"of": "act 1 (Dalton 1798 pp. 34)", "why": "the phrase act 1 quoted is read again as the reason Young's guess was fair"}, "proof": "public/assets/sources/dalton1798_p34.jpg"}),
      ("R", f"The phrase `The face of a laurel-leaf ... is a good match to a stick of red sealing-wax` lit (flat saffron highlighter, 2 s to read; p. 34, fact-check 2) on 'pointed him at red' {w('red', 165.0)}.", "SFX-017", {}),
      ("R", f"The page pans to the next lines on 'Hunt's team went back' {w('went')}.", "", {"vis": "VIS-072"}),
      ("M", f"Two flat scales appear over the page (balance, drawn on near-black) on 'They fit this answer' {w('fit')}.", "SFX-026", {"vis": "VIS-020", "look": G, "src": BK + ", SRC-002"}),
      ("M", f"The new diagnosis sits level with, or above, the old one on 'at least as well' {w('least')}; chip `HUNT ET AL. · 1995`.", "SFX-026", {"vis": "VIS-020", "look": G, "src": BK})])
shot("R", "VIS-060, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", nf("NEW-1"),
     "Calm, the tradition folds and the next episode is planted (flat books, empty slot, grey brain; scope line, no claim on screen). R A LONG TRADITION.",
     [("M", f"A row of flat books (the tradition) stands on near-black on 'A long tradition' {w('tradition')}.", "SFX-026", {"new": nf("NEW-1")}),
      ("M", f"The books fold shut; the empty `M` slot stays in front on 'gene that wasn't there' {w('gene', 178.0)}.", "SFX-021", {}),
      ("M", f"A faint grey flat brain outline fades up behind the slot on 'leaving for later' {w('later')}.", "SFX-026", {}),
      ("M", f"Chip `A CONE'S NUMBER · NOT YET A COLOUR` on 'a cone's number isn't a colour' {w('cone\'s')}.", "SFX-026", {}),
      ("M", f"The brain is held; chip `NEXT EPISODE` on 'the next episode' {w('next', 187.0)}.", "SFX-026", {})])
shot("S", "VIS-012, VIS-060", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", "",
     "Calm, the viewer's own cones (the corner tile from beat 5 pays off). S NOW YOU.",
     [("M", f"A big flat eye icon `YOU` fills the frame on 'Now you' {w('Now', 189.0)}.", "SFX-026", {}),
      ("M", f"Three flat cone shapes (`L` `M` `S`, cone colours) appear inside the eye on 'L, M' {w('L,', 191.0)}.", "SFX-026", {"vis": "VIS-012"}),
      ("M", f"The corner tile `KINDS OF CONE` fills its slot with a `3` on 'S cones' {w('S', 193.0)}; chip `PROBABLY` on 'Probably' {w('Probably')}.", "SFX-015", {"vis": "VIS-012"})])
shot("T", "VIS-016, VIS-020", "TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-001", PH, "", "", "", nf("NEW-3"),
     "Calm, the X chromosome (a real picture, full frame, then the 1 X / 2 X figures on near-black). T YOUR X.",
     [("R", f"Hard cut to the real X chromosome photograph full frame (NEW-3); `L` and `M` pinned on it on 'your X chromosome' {w('X', 197.0)}.", "SFX-006", {"proof": "public/assets/sources/x_chromosome_nhgri_commons.jpg", "src": "", "new": nf("NEW-3")}),
      ("R", f"The photograph holds; slow push (MOT-001) on 'Here's why that matters' {w('matters')}.", "", {"src": ""}),
      ("M", f"Flat figures: one man icon with one `X`, one woman icon with two `X`s (flat Twemoji) on 'Men have one X. Women have two' {w('Men')}; chips `1 X` `2 X`.", "SFX-026", {"vis": "VIS-060, VIS-020", "look": G, "src": BK + ", SRC-161", "new": nf("NEW-1")}),
      ("M", f"The two-X figure stays steady; chip `RED-GREEN COLOUR BLINDNESS` on 'red-green colour blindness' {w('red', 204.0)}.", "SFX-026", {"vis": "VIS-060", "look": G, "src": BK + ", SRC-161"}),
      ("M", f"Chip `FAR MORE COMMON IN MEN` on 'far more common in men' {w('common')}; hold.", "SFX-026", {"vis": "VIS-060", "look": G, "src": BK + ", SRC-161"})])
shot("U", "VIS-057, VIS-020", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", "",
     "Peak of numbers, then calm (ZoomNest, VIS-057: 100 men, 8 lit, 1 like Dalton; the numbers are the spoken ones and sourced; one new level per beat). U THE NUMBERS.",
     [("M", f"A grid of 100 flat men; 8 lift on 'eight men in every hundred' {w('eight')}; chip `ABOUT 8 IN 100 MEN` and the narrower `OF EUROPEAN DESCENT`; source line `BIRCH 2012`.", "SFX-005", {"vis": "VIS-057, VIS-020", "txt": "TXT-024, TXT-010, TXT-011"}),
      ("M", f"The grid dims to a thin sliver: chip `0.4% OF WOMEN · OF EUROPEAN DESCENT` (Birch 2012) on 'far rarer' {w('rarer')}.", "SFX-026", {"vis": "VIS-057"}),
      ("M", f"Back to the 100 men; most of the 8 fold back down on 'Dalton's exact kind' {w('exact')}.", "SFX-026", {"vis": "VIS-057"}),
      ("M", f"One man stays up; chip `ABOUT 1 IN 100 MEN` (deuteranopia; source line still to be set from a primary subtype table, not Birch 2012's abstract) on 'rarer still' {w('still')}.", "SFX-026", {"vis": "VIS-057"})])
shot("V", "VIS-057, VIS-060", "TXT-024, TXT-010", "MOT-002, MOT-013", "TRN-001", G, "", BK + ", SRC-161", "", "",
     "Calm, the viewer's circle (a dozen flat men; one outlined; the last beat an empty place). V A DOZEN.",
     [("M", f"A crowd of flat men stands on near-black on 'the men you know' {w('know', 220.0)}.", "SFX-026", {}),
      ("M", f"Twelve counted off in a row; chip `A DOZEN` on 'Pick a dozen' {w('dozen')}.", "SFX-026", {}),
      ("M", f"One of the twelve is ringed in saffron on 'sees some colours differently' {w('differently')}; the ring holds.", "SFX-026", {}),
      ("M", f"The crowd turns away; the ring stays on one man on 'Maybe he's never mentioned it' {w('mentioned')}.", "", {}),
      ("M", f"The frame lands on an empty place in the row on 'Maybe it's you' {w('you', 232.0)}; hold.", "SFX-005", {})])
shot("W", "VIS-072, VIS-016", "TXT-011, TXT-024, TXT-010", "MOT-001, MOT-013", "TRN-001", PG, "TEX-009", "SRC-029", "dalton1798_p30.jpg", "",
     "Calm, the open question (the page where Dalton wrote 'sky-blue by day', SRC-029 p. 30; then the act 1 geranium clip, SRC-128, returning as the question; no caption under the clip). W THE FLOWER.",
     [("R", f"Hard cut; Dalton's p. 30 lands on the desk; `/1798` stamp; `sky-blue by day` lit on 'That still leaves Dalton's flower' {w('flower')}.", "SFX-006", {"proof": "public/assets/sources/dalton1798_p30.jpg"}),
      ("S", f"ColourFlood (TRN-021): the pink of the flower floods in from the page's edge into the geranium clip (SRC-128); a sky-blue swatch held beside it on 'sky blue' {w('sky')}.", "SFX-026", {"trn": "TRN-021", "vis": "VIS-016", "src": "SRC-128", "look": PH, "txt": "TXT-010", "callback": {"of": "act 1 AB_question", "why": "the flower the act-1 question left hanging returns as the question this act ends on"}}),
      ("S", f"The clip holds beside the empty `M` slot (a flat dashed outline on the right) on 'losing the so-called' {w('losing')}; no caption.", "", {"vis": "VIS-016", "src": "SRC-128", "look": PH, "txt": "TXT-010"}),
      ("S", f"Hold on the flower and the empty slot on 'green one turn a pink flower blue' {w('blue?', 242.0)}; push 1.00 -> 1.02; the act ends here.", "", {"vis": "VIS-016", "src": "SRC-128", "look": PH, "txt": "TXT-010"})])

rows = []; kinds = {}
by_shot = {}
for b in C: by_shot.setdefault(b[4], []).append(b)
for shot_id, beats in by_shot.items():
    vis, txt, mot, trn, look, tex, src, proof, new, note, notes = S[shot_id]
    assert len(notes) == len(beats), (shot_id, len(notes), len(beats))
    for k, (bid, s, e, line, _) in enumerate(beats):
        kind, bn, sfx, ov = notes[k]
        kinds[bid] = kind
        n = (note + " " if k == 0 else "") + bn
        if "callback" in ov: n += " CALLBACK " + json.dumps(ov["callback"], ensure_ascii=False)
        rows.append([bid, "4", f"{s:.2f}", f"{e:.2f}", None, None, None, spoken(s, e),
                     ov.get("vis", vis), ov.get("txt", txt), ov.get("mot", mot), ov.get("trn", trn if k == 0 else "TRN-001"),
                     ov.get("look", look), sfx, MUS + (", MUS-010" if bid == "E02-A4-58" else ""), ov.get("tex", tex), "", "",
                     ov.get("src", src), ov.get("proof", proof if k == 0 else ""), ov.get("new", new if k == 0 else ""), n])
assert len(rows) == len(C)

# ---- limit-fix pass (Registry_Check, 7 Dec): headroom left after acts 1-3 (VIS-012 0, VIS-020 4, VIS-072 7, VIS-029 3, TXT-011 10,
# SFX-017 0, SFX-015 1, SFX-005 0, SRC-070 0, SRC-128 2, VIS-079 0). Swaps use uncapped assets with the same job.
def _swap(cell, a, b):
    parts = [x.strip() for x in cell.split(",") if x.strip()]
    out = []
    for x in parts:
        y = b if x == a else x
        if y and y not in out: out.append(y)
    return ", ".join(out)
kinetic_keep = {"E02-A4-05", "E02-A4-06", "E02-A4-10"}
txt011_keep = {"E02-A4-02", "E02-A4-03", "E02-A4-33", "E02-A4-54", "E02-A4-62", "E02-A4-66", "E02-A4-93"}
sfx015_keep = {"E02-A4-23"}
sfx005_to_025 = {"E02-A4-48"}
for r in rows:
    b = r[0]
    n = int(b.split("-")[-1])
    V, T, SF, SR = 8, 9, 13, 18
    # pages: PageStage -> SourcePageStory / ArchivalScanCard; ContrastCallout out (MarkerHighlight does the marking)
    if r[V].startswith("VIS-072"):
        if 33 <= n <= 38 or n == 68: r[V] = _swap(r[V], "VIS-072", "VIS-051")
    r[V] = _swap(r[V], "VIS-029", "")
    if "VIS-051" in r[V] and ("VIS-029" in r[V] or 33 <= n <= 38 or 66 <= n <= 68):
        r[T] = _swap(r[T], "TXT-010", "TXT-010, TXT-017") if "TXT-017" not in r[T] and n not in (33,) else r[T]
    if b != "E02-A4-01" and "VIS-020" in r[V] and b not in kinetic_keep: r[V] = _swap(r[V], "VIS-020", "VIS-059")
    r[V] = _swap(r[V], "VIS-012", "VIS-059")
    if b == "E02-A4-01": r[V] = "VIS-078, VIS-059"; r[SR] = ""
    if b == "E02-A4-96": r[V] = "VIS-080"
    if b not in txt011_keep: r[T] = _swap(r[T], "TXT-011", "")
    if r[SF] == "SFX-017": r[SF] = "SFX-016"
    if r[SF] == "SFX-015" and b not in sfx015_keep: r[SF] = "SFX-026"
    if r[SF] == "SFX-005": r[SF] = "SFX-025" if b in sfx005_to_025 else "SFX-026"
    if 56 <= n <= 60: r[SR] = ", ".join(x for x in [y.strip() for y in r[SR].split(",")] if x and x != "SRC-070")
    if b in ("E02-A4-94", "E02-A4-95"): r[15] = ""
    if b == "E02-A4-67": r[T] = "TXT-024, TXT-010, TXT-017"
    if b == "E02-A4-96": r[21] = "Hold on the engraved flower (the act-1 plate) and the empty slot on 'green one turn a pink flower blue' 244.40; push 1.00 -> 1.02; the act ends here."
    if b == "E02-A4-96": r[SR] = ""; r[15] = ""
    n_ = r[21]
    for a_, b_ in (("ConeTrio, cone colours", "LayerStage, cone colours"), ("(ConeTrio", "(LayerStage"), ("ContrastCallout", "MarkerHighlight"),
                   ("SFX-017", "SFX-016"), ("ZZZZ", "ZZZZ")):
        n_ = n_.replace(a_, b_)
    r[21] = n_

json.dump(rows, open("act4_rows.json", "w"), indent=1, ensure_ascii=False)
json.dump(kinds, open("act4_kinds.json", "w"), indent=1)
tot = {"R": 0, "S": 0, "M": 0}
for r in rows: tot[kinds[r[0]]] += float(r[3]) - float(r[2])
T = sum(tot.values())
print(len(rows), "rows;", " ".join(f"{k} {v:.1f} s = {100*v/T:.1f}%" for k, v in tot.items()))
for r in rows: print(r[0], r[2], r[3], "|", r[7][:70])
