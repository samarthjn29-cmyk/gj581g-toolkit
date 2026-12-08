"""WCL-FILM Gate 1, chapters 2-3 (Sam, 8 Dec 2026 12:29: "Do it here."; built like ch0-1, beats_ch0_1.py).
WCL-FILM Gate 1, chapters 0-1 (Sam, 8 Dec 2026 12:08: "Do gate 1 here").
Beat sheet rows from Sam's paced takes (film_timed_ch2-3.json, lines_timed.py), all in LOK-039 Linocut Press with the
motion-study rules Sam adopted (12:00): 10/s drawing clock + print breath; carved people carry their own objects and a
carved name; places printed over the real old map; chapter cards revealed by a peel (MOT-019, to build).
Sampler gaps fixed in the plan: subjects >= 60% of the height, real evidence or a reverse print every 3-4 shots,
grounds held 10-15 s that build piece by piece (a change on every beat).
Each SHOT: id, start (line index or (line, word)), kind R (real evidence) / M (made print), Visual, Text, Motion, SFX,
Sources, the shot note, and EVENTS [(word, what lands)] placed on the narration's words; every beat lists the events in it.
Row = Beat, Act(chapter), Start, End, (E-G formulas), Spoken, Visual, Text, Motion, Transition, Look, SFX, Music, Texture,
Map, Packaging, Source, Proof file, New flag, Notes."""
import json, os, re
PREV_END, FIRST_ROW = 308.31, 117          # ch0-1 ended at 308.31 s with FILM-116
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "film_timed_ch2-3.json")))
L, W, CH = D["lines"], D["words"], D["chapters"]
norm = lambda t: re.sub(r"[^a-z0-9]", "", t.lower())

def wt(word, after):
    for w, a, b, c in W:
        if a >= after - 1e-6 and norm(w).startswith(norm(word)):
            return a
    raise KeyError((word, after))

M_VIS, R_VIS = "VIS-084, VIS-016", "VIS-084, VIS-016"
MOT = "MOT-018, MOT-013"
LOOK = "LOK-039, LOK-010"
T_LAB, T_CAP = "TXT-009, TXT-010", "TXT-009, TXT-026"
NEW = {"NAR-014": "00_eyes_paced_160wpm.wav (Sam's take, paced to 160 wpm)", "NAR-015": "01_flower_paced_160wpm.wav (fixed take, paced)",
       "MOT-019": "LinoPeel: the sheet peels off the block to reveal the next chapter card (Sam adopted 8 Dec; to build at Gate 2)",
       "TXT-026": "LinoCaption: clean serif words set on the paper (lino_motion S.caption, built 8 Dec)"}

# id, start, kind, sources, sfx, note, events, extra
SHOTS = [
 # ---------------- chapter 2: a hole in the shutter
 ("F2-CARD", "card2", "M", "SRC-167", "SFX-030", "Chapter card revealed by the PEEL (MOT-019): Newton's portrait sheet peels off the block; printed card in a carved frame: '2' / A HOLE IN THE SHUTTER. Silence.",
  [("CARD", "peel reveals the chapter card (paper lift sound)")]),
 ("F2-A_1672", 0, "R", "SRC-058", "SFX-030", "Newton's own 1672 paper ('A New Theory about Light and Colours', Phil. Trans.) on the paper; highlighter on his date 'the beginning of the Year 1666'; a carved stamp '1666' lands beside the page; a carved quill writes on a letter edge (he wrote it years later). Exhibit 'NEWTON · PHIL. TRANS. NO. 80 · 1672 · P. 3075'.",
  [("back", "page lands"), ("1666", "highlight on the 1666 line; '1666' stamp prints"), ("years", "a carved quill and letter edge land at the page's foot (written later)")]),
 ("F2-B_prism", 1, "R", "SRC-058", "SFX-030", "Same page, the camera travels down to his line about procuring a triangular glass prism (highlighter); a carved young Newton's hand (no face: no portrait at 23) holds a carved prism at right, prism in his palm. Same exhibit label (P. 3075).",
  [("23", "camera travels down the page"), ("bought", "carved hand with the prism lands"), ("prism", "highlight on 'Triangular glass-Prisme'")]),
 ("F2-C_room", 2, "M", "SRC-167", "SFX-030", "REVERSE print (1 of 3 in ch2): the dark room is the solid block; a small round hole cut in a carved shutter; one thin white-line beam cuts across the room on 'beam'.",
  [("darkens", "the solid block (the dark room) presses on"), ("hole", "the hole is cut in the shutter (gouge)"), ("lets", "the hole glows: paper shows through it"), ("beam", "one white-line beam carves across")]),
 ("F2-D_band", 3, "M", "SRC-167", "SFX-030", "The beam from F2-C enters a carved prism; a carved band spreads across a carved wall in key-ink tints with labels 'red' / 'violet' at its ends (colour is named, not painted).",
  [("prism", "carved prism lands in the beam"), ("wall", "the carved band spreads across the wall"), ("appears", "the band's tints settle, one band a drawing"), ("Red", "label 'red'"), ("violet", "label 'violet'")]),
 ("F2-E_tempting", 4, "M", "SRC-167", "SFX-030", "A carved card fills the frame: THE USUAL VIEW: “THE GLASS MAKES THE COLOURS” printed in a carved frame, with a carved prism and a white beam turning to a striped beam through it (the tempting answer).",
  [("time", "the card presses on"), ("simple", "carved prism lands in the card"), ("pure", "a plain white beam enters"), ("glass", "the beam leaves striped"), ("colours", "the card's words print")]),
 ("F2-F_crucis", 5, "R", "SRC-058", "SFX-030", "The card flips (re-print) to Newton's own words: his 1672 page with 'Experimentum Crucis' highlighted; exhibit 'NEWTON · PHIL. TRANS. NO. 80 · 1672 · P. 3078'.",
  [("Newton", "the card lifts"), ("other", "the 1672 page lands"), ("crucial", "highlight on 'Experimentum Crucis'")]),
 ("F2-G_board", 6, "R", "SRC-059", "SFX-030", "Held ground 13 s, built on the words: Newton's own drawing of this two-board experiment (Opticks 1704 Plate IV, Fig. 18) printed at left, exhibit 'NEWTON'S DRAWING · OPTICKS · 1704'; at right our carved version: a board with a hole; one ray labelled 'blue' passes through it and travels to a second carved prism; it leaves prism two still labelled 'blue'.",
  [("hole", "board with a hole lands"), ("blue", "one ray labelled 'blue' passes the hole"), ("second", "second prism lands; the ray travels to it"), ("glass", "the ray enters prism two"), ("else", "a dashed carved ray shows the path it 'should' take (a guess)"), ("doesn't", "the ray leaves still 'blue' (label stamps again)")]),
 ("F2-H_obstinate", 8, "R", "SRC-058", "SFX-030", "Newton 1672 p.3082 with 'obstinately retained its colour' highlighted; quote chip on the paper; exhibit 'NEWTON · PHIL. TRANS. NO. 80 · 1672 · P. 3082'; the carved 'blue' ray kept small at the edge.",
  [("colour", "page lands"), ("obstinately", "highlight + quote chip"), ("Whatever", "the small carved ray re-prints, unchanged"), ("Stubborn", "the carved ray grows to fill the page edge (deadpan)"), ("light", "one re-print (a shrug)")]),
 ("F2-J_lens", 10, "M", "SRC-167", "SFX-030", "The band runs backwards: a carved lens lands across the spread band and pulls it to one white point on 'white'.",
  [("backwards", "the band lands"), ("lens", "carved lens lands across it"), ("meet", "the rays bend in toward the point"), ("white", "one white point carves on")]),
 ("F2-K_sort", 11, "M", "SRC-167", "SFX-030", "REVERSE print (2 of 3), the peak: beat of nothing (band and lens side by side), then on 'sorting' the band splits into rays labelled red, orange, yellow, green, blue, violet, filed into carved pigeonholes; then the slots merge back into one beam.",
  [("prism", "band and lens side by side, nothing moves for 0.6 s"), ("sorting", "rays split into pigeonholes, one a drawing"), ("ray", "slots light one by one"), ("spreads", "the slots merge back into one beam")]),
 ("F2-L_wall", 14, "R", "SRC-156", "SFX-030", "Real photo of light thrown through glass onto a wall, a small rainbow, printed in its own colours (colour is the point); a carved 'you' marker lands at its edge.",
  [("ever", "photo prints in"), ("rainbow", "saffron ring round the rainbow"), ("you", "carved 'you' marker lands"), ("half", "a small carved prism icon lands in the corner (the first half)")]),
 ("F2-M_title", 15, "R", "SRC-064", "SFX-030", "Real Opticks 1704 title page printed in ink on the paper; highlighter on OPTICKS; exhibit 'NEWTON · OPTICKS · 1704'.",
  [("Decades", "title page lands"), ("Optics", "highlight on OPTICKS"), ("sentence", "exhibit label lands"), ("easy", "a carved bookmark ribbon drops onto the page")]),
 ("F2-N_p90", 16, "R", "SRC-005", "SFX-030", "Opticks 1704 p.90 on the paper; highlighter on 'For the rays to speak properly are not coloured' (the page's own lower case); quote chip; then a strip of carved rays beside the page turns plain ink on 'no colour'.",
  [("wrote", "page lands"), ("properly", "highlight + quote chip"), ("plain", "label 'strictly: no colour' prints"), ("rays", "carved ray strip lands beside the page"), ("colour", "the rays turn plain key ink")]),
 ("F2-O_power", 17, "R", "SRC-005", "SFX-030", "Same page (callback: the sentence continues on p.90), camera travels to 'a certain power and disposition to stir up a sensation' (lower case as printed); highlighter; each carved ray gets a small saffron arrow (the push).",
  [("All", "camera travels on the page"), ("power", "highlight on the phrase"), ("sensation", "quote chip"), ("push", "saffron arrows land on the rays, one a drawing")]),
 ("F2-P_choose", 18, "M", "SRC-167", "SFX-030", "Held ground 25 s: the geranium block and the laurel leaf (carved, callbacks to ch1's objects) side by side; carved rays hit each; only some bounce back as labelled arrows; then the candle replaces the sun and the short (blue) arrows thin to one (far less blue, not none).",
  [("geranium", "geranium block and leaf land"), ("answer", "a carved sun lands top left"), ("back", "rays hit both; some bounce back as arrows"), ("leaf", "leaf's arrows labelled"), ("another", "geranium's arrows labelled"), ("paints", "a carved paint drop is struck out"), ("Each", "each object's returning arrows get a thin outline"), ("candle", "the sun lifts; a carved candle lands"), ("blue", "the short (blue) arrows thin to one"), ("flower", "the flower's returning arrows thin, one a drawing"), ("choose", "fewer arrows reach the flower")]),
 ("F2-Q_board", 21, "M", "SRC-167", "SFX-030", "The case board returns (callback to F1-AB, the film's tracker): FLOWER and LIGHT get a carved tick each; three slots open.",
  [("Newton's", "board lands"), ("flower", "FLOWER ticked"), ("light", "LIGHT ticked"), ("meets", "a saffron line from LIGHT to the eye slot"), ("looking", "a carved eye lands at the end of the line"), ("Two", "three open slots stay")]),
 ("F2-R_jelly", 23, "M", "SRC-167", "SFX-030", "The cut-away carved eye returns (callback to ch1's carving): blue hatching (dalton_sky, labelled 'his guess') fills the jelly; then two carved closed eyes, side by side, on 'two'.",
  [("blue", "carved eye returns; blue hatching rolls into the jelly"), ("tint", "hatching deepens"), ("arrive", "label 'his guess'"), ("check", "the eye lifts"), ("open", "two carved closed eyes land"), ("two", "hold, dry")]),
 # ---------------- chapter 3: the eye at the window
 ("F3-CARD", "card3", "M", "SRC-167", "SFX-030", "Chapter card revealed by the PEEL: '3' / THE EYE AT THE WINDOW in a carved frame. Silence.",
  [("CARD", "peel reveals the chapter card")]),
 ("F3-A_1844", 25, "R", "SRC-104", "SFX-030", "Real 1854 Manchester & Salford map (Bradshaw) printed in its own colour + key blocks with its own tag 'MAP · BRADSHAW · 1854'; on 'July' the map slides left and the stamp 'MANCHESTER · JULY 1844' prints on the bare paper beside it (never on the map).",
  [("Manchester", "map prints in"), ("July", "map slides left; date stamp prints on the paper beside it"), ("exactly", "push starts")]),
 ("F3-B_atom", 26, "R", "SRC-031", "SFX-030", "Dalton's own 1808 plate of atomic symbols printed on the paper; carved older Dalton (from the 1834 mezzotint: callback to F0-E, the same man at 77) lands at left in front of it; label '77'.",
  [("Dalton", "the 1808 plate lands"), ("77", "carved older Dalton lands"), ("theory", "saffron ring on one atom symbol")]),
 ("F3-C_diary", 27, "M", "SRC-167", "SFX-030", "Callback to F1-D: the same carved diary page; one new line prints in on 'wrote': quote chip “little rain this day” (his lower case, no full stop: Henry pp.198-199).",
  [("evening", "the diary page lands"), ("entry", "the last row fills"), ("Little", "quote chip lands")]),
 ("F3-D_close", 28, "M", "SRC-167", "SFX-030", "The diary closes (the page lifts, a carved cover lands). No body shown. Silence under it.",
  [("Early", "cover lands over the page"), ("collapsed", "hold: the closed diary breathes"), ("doctor", "a carved candle snuffs (its saffron flame lifts)")]),
 ("F3-E_ransome", 29, "M", "SRC-167", "SFX-030", "Joseph Ransome carved full figure, bag in hand (no portrait exists), name JOSEPH RANSOME carved at the foot; on 'start' the opening's carved eye ring lands small beside him (callback to F0-B: he is the surgeon from the start).",
  [("surgeon", "Ransome lands"), ("Ransom", "carved name lands"), ("start", "the small eye ring lands beside him"), ("asked", "his bag opens (re-print)")]),
 ("F3-F_hands", 30, "M", "SRC-167", "SFX-030", "Restrained: carved hands, a cloth, two small shapes on it. Nothing graphic.",
  [("next", "cloth lands"), ("normal", "two small shapes on it"), ("removes", "hands land"), ("properly", "the cloth folds over (re-print)")]),
 ("F3-G_watch", 31, "R", "SRC-079, SRC-075", "SFX-030", "Real watch-glasses (lab photo) and a real 1820 pocket watch (Met) printed side by side in ink; a saffron arc traces the matching curve of both glasses.",
  [("watch", "watch-glasses print in"), ("Small", "label 'watch-glasses'"), ("pocket", "the pocket watch prints in"), ("face", "saffron arc traces both curves")]),
 ("F3-H_p202", 32, "R", "SRC-067", "SFX-030", "Henry 1854, Ransome's account (p.202) on the paper, cropped below its first four lines (phrenology); exhibit 'RANSOME · IN HENRY 1854 · P. 202'; highlighter on 'perfectly pellucid', then on 'also perfectly colourless'; the carved watch-glasses at the edge stay clear (unhatched).",
  [("liquid", "page lands"), ("pellucid", "highlight + chip 'perfectly pellucid'"), ("jelly", "camera travels down the page"), ("colourless", "highlight + chip 'also perfectly colourless'")]),
 ("F3-I_lens", 33, "R", "SRC-047", "SFX-030", "The real Wellcome eye model printed in ink, tagged 'A MODEL OF AN EYE' for the whole shot (never Dalton's eye), its lens ringed in saffron; light carved hatching on the lens labelled 'yellowish'; a small carved 'you' marker (probably yours too); a carved stamp 'NO BLUE' presses on.",
  [("lens", "eye model prints in; saffron ring on its lens"), ("yellowish", "light hatching + label"), ("Normal", "label 'normal at 77'"), ("older", "a second small carved lens beside it, clear (younger)"), ("yours", "small 'you' marker"), ("blue", "'NO BLUE' stamp presses on")]),
 ("F3-J_guess", 34, "M", "SRC-167", "SFX-030", "The case board (callback): the saffron question mark from the opening slides back onto it.",
  [("second", "board lands"), ("guess", "the saffron '?' slides back on")]),
 ("F3-K_window", 35, "M", "SRC-167", "SFX-030", "Compressed replay of F0-A/B (under 60% of its first telling): blade, ring, now with two carved swatches through it labelled 'scarlet' / 'green'.",
  [("cuts", "blade stroke; the back lifts"), ("window", "ring lands"), ("scarlet", "two swatches inside the ring, labels 'scarlet' / 'green'")]),
 ("F3-L_whatif", 36, "M", "SRC-167", "SFX-030", "A dashed carved frame (no words) marks a guess, not what happened: the scarlet swatch greys out to a dull carved tint.",
  [("right", "dashed frame lands (no words)"), ("dull", "scarlet swatch greys out")]),
 ("F3-M_asgreat", 37, "R", "SRC-067", "SFX-030", "The overlay lifts (on 'doesn't'); cut to Henry 1854 p.202 (cropped below its first four lines; exhibit 'RANSOME · IN HENRY 1854 · P. 202') with 'was as great as ever' highlighted; quote chip; the two sharp swatches small beside the page. The peak.",
  [("doesn't", "the grey overlay lifts; both swatches sharp"), ("difference", "page lands"), ("writes", "camera travels to the line"), ("great", "highlight + quote chip")]),
 ("F3-N_street", 38, "M", "SRC-167", "SFX-030", "REVERSE print (1 of 3 in ch3): through the little window, a carved street in white line, unchanged; slow push into it.",
  [("literal", "the window ring lands"), ("eyes", "the street prints inside it"), ("world", "push into the street"), ("did", "hold")]),
 ("F3-O_wrong", 39, "M", "SRC-167", "SFX-030", "Case board: FLUID gets a carved tick, hard.",
  [("theory", "board lands"), ("wrong", "FLUID ticked (thump)"), ("little", "the tick re-prints darker")]),
 ("F3-P_brewster", 40, "M", "SRC-167", "SFX-030", "Two carved figures at a table, one unnamed (the Scottish scientist), a carved candle between them; no name chip for the second man (the narration does not name him).",
  [("talks", "table and Ransome land"), ("Scottish", "the second figure lands"), ("agree", "they lean together (one re-print)")]),
 ("F3-Q_p203", 41, "R", "SRC-067", "SFX-030", "Henry 1854 p.203 on the paper; exhibit 'RANSOME · IN HENRY 1854 · P. 203'; highlighter on 'some deficient sensorial or perceptive power'; quote chip on the paper.",
  [("words", "page lands"), ("sensorial", "highlight starts"), ("peculiarity", "quote chip lands")]),
 ("F3-R_back", 42, "R", "SRC-148", "SFX-030", "Real 1875 eye section (Födisch, Wellcome) printed in ink; on 'sensing' a saffron line runs from the back of the eye out along the optic nerve off the frame, with a carved '?' glyph on the nerve (p.202: the retina showed no peculiarity).",
  [("plain", "the eye section prints in"), ("window", "saffron ring at the front (the window)"), ("sensing", "saffron line out along the optic nerve + carved '?' on the nerve")]),
 ("F3-S_funeral", 43, "M", "SRC-167", "SFX-030", "A long carved line of people in a carved street (solid ink coats), building figure by figure; hold on the crowd for 'Very few of them know'.",
  [("weeks", "the street lands"), ("funeral", "the carved hearse lands"), ("Tens", "the crowd builds, a row per drawing"), ("file", "the line moves one step (stepped)"), ("coffin", "the line reaches the hearse"), ("few", "the crowd drops to a paler tint; the hearse stays solid"), ("taken", "one face in the crowd turns toward us")]),
 ("F3-T_fragments", 45, "M", "SRC-167", "SFX-030", "Small dried fragments, carved, on a plain card (no photo: the 1982 photo is not used); label 'dried, in air'.",
  [("throw", "the card lands"), ("dried", "fragments land on it; label 'dried, in air'"), ("fluid", "a small carved jar of fluid is struck out"), ("fragments", "saffron ring on the fragments")]),
 ("F3-U_shelf", 46, "M", "SRC-167", "SFX-030", "The card travels along a carved shelf: stops labelled 'DALTON HALL' then 'LIT & PHIL'.",
  [("student", "shelf with the card at left"), ("Dalton", "label 'DALTON HALL'; the card stops"), ("Lit", "the card travels on; label 'LIT & PHIL'")]),
 ("F3-V_raids", 47, "M", "SRC-167", "SFX-030", "REVERSE print (2 of 3): search beams over a carved roofline in white line; the little card intact, small.",
  [("narrowly", "roofline block lands"), ("raids", "search beams cut across, one a drawing"), ("sentence", "the card re-prints, intact")]),
 ("F3-W_record", 48, "M", "SRC-167, SRC-069", "SFX-030", "The Science Museum Group record's title typed on a carved museum label (callback to F0-H's label: where the eyes are today): 'REMAINS OF JOHN DALTON’S EYES', with 'MANCHESTER' beneath (no size: unverified).",
  [("Today", "the carved museum label lands"), ("Manchester", "label 'MANCHESTER'"), ("Remains", "the record title prints"), ("eyes", "the label's carved border cuts in")]),
 ("F3-X_board", 49, "M", "SRC-167", "SFX-030", "Case board: FLOWER, LIGHT, FLUID ticked; CONES and BRAIN open (saffron pin moves to CONES).",
  [("Three", "board lands, three ticks"), ("go", "saffron pin moves to CONES")]),
 ("F3-Y_blur", 50, "R", "SRC-149", "SFX-030", "Real 1875 retina-structure plate (Födisch, Wellcome) printed in ink, magnified; on 'nobody' it blurs out of reach (a soft focus pull, the only blur in the chapter).",
  [("guess", "the retina plate prints in, close"), ("sensing", "push in"), ("nobody", "the plate blurs out of reach"), ("check", "hold in the blur")]),
]

def shot_start(s):
    if s == "card2": return PREV_END
    if s == "card3": return CH[0]["card"][0]
    return L[s]["start"]
STARTS = [(sid, round(shot_start(st), 2)) for sid, st, *_ in SHOTS]
END = CH[-1]["card"][0]                 # the next pair starts with chapter 4's card

def gaps(t0, t1):   # cut candidates: middles of pauses, sentence ends score higher
    out = []
    ws = [w for w in W if t0 - 0.01 <= w[1] < t1]
    for i in range(len(ws) - 1):
        m = round((ws[i][2] + ws[i + 1][1]) / 2, 2)
        sc = ws[i + 1][1] - ws[i][2] + (1.0 if ws[i][0].rstrip('"”').endswith((".", "?", "!")) else 0.3 if ws[i][0].endswith(",") else 0)
        out.append((m, sc))
    return out

def segment(t0, t1):
    if t1 - t0 <= 4.0: return [t1]
    pts = [(t0, 0)] + [c for c in gaps(t0, t1) if t0 + 1.9 < c[0] < t1 - 1.9] + [(t1, 0)]
    best = {0: (0.0, None)}
    for k in range(1, len(pts)):
        opts = [(best[j][0] + pts[k][1], j) for j in best if 2.0 <= pts[k][0] - pts[j][0] <= 3.6]
        if opts: best[k] = max(opts)
    k = len(pts) - 1
    if k not in best:                                       # fall back: even split at the nearest gaps
        n = max(1, round((t1 - t0) / 3.0)); cuts = []
        for i in range(1, n):
            target = t0 + (t1 - t0) * i / n
            c = min(pts[1:-1] or [(target, 0)], key=lambda p: abs(p[0] - target))[0]
            cuts.append(c)
        return sorted(set(cuts)) + [t1]
    out = []
    while k is not None: out.append(pts[k][0]); k = best[k][1]
    return out[::-1][1:]

rows, beats = [], []
for i, (sid, t0) in enumerate(STARTS):
    t1 = STARTS[i + 1][1] if i + 1 < len(STARTS) else END
    shot = SHOTS[i]; _, st, kind, src, sfx, note, events = shot[:7]
    cuts = [t0] + segment(t0, t1)
    ev_t, after = [], t0 - 0.3
    for word, what in events:                                  # each event's word is looked for after the one before it
        if word == "CARD": ev_t.append((t0 + 0.1, what)); continue
        try: x = wt(word, after); ev_t.append((x, what)); after = x + 0.01
        except KeyError: ev_t.append((t0, what + " [word not found]"))
    for k in range(len(cuts) - 1):
        a, b = cuts[k], cuts[k + 1]
        ch = int(sid[1])
        spoken = " ".join(w for w, wa, wb, c in W if a - 0.01 <= wa < b - 0.01) or "(silence)"
        for x_, y_ in (("Kendall", "Kendal"), ("color", "colour"), ("ceiling wax", "sealing-wax"), ("back of a dead", "back off a dead"),
                       ("quaker", "Quaker"), ("Quakers", "Quakers"), ("the item", "the atom"), ("lens is yellow", "lenses yellow"), ("Ransom ", "Ransome "), ("Ransom,", "Ransome,"), ("Lit and Fill", "Lit and Phil"), ("Optics", "Opticks"), ("candle light", "candlelight"), ("blue green", "blue-green"), ("sky blue", "sky-blue")):
            spoken = spoken.replace(x_, y_)
        here = [f"{x:.2f} {what}" for x, what in ev_t if a - 0.01 <= x < b - 0.01]
        n = f"[{sid}] " + (note + " | " if k == 0 else "") + ("; ".join(here) if here else "hold: the print breathes (no new move)")
        sources = ", ".join(x for x in ["SRC-167" if kind == "M" or sid in ("F3-B_atom",) else "", src] if x)
        sources = ", ".join(dict.fromkeys(s.strip() for s in sources.split(",") if s.strip()))
        mot = MOT + "" + (", MOT-019" if sid.endswith("CARD") else "")
        text = T_CAP if any(q in note for q in ("caption", "label", "quote", "Quote", "Label")) else T_LAB
        new = ", ".join(x for x in (["NAR-016"] if sid == "F2-A_1672" and k == 0 else []) + (["NAR-017"] if sid == "F3-A_1844" and k == 0 else []) + (["TXT-026"] if "TXT-026" in text and k == 0 else []))
        beats.append((sid, kind, a, b))
        rows.append([f"FILM-{len(rows) + FIRST_ROW:03d}", str(ch), f"{a:.2f}", f"{b:.2f}", None, None, None, spoken,
                     M_VIS if kind == "M" else R_VIS, text, mot, "TRN-001", LOOK, sfx if k == 0 else "", "", "", "", "", sources,
                     "", new, n])

json.dump(rows, open(os.path.join(HERE, "ch2_3_rows.json"), "w"), indent=1, ensure_ascii=False)
tot = {"R": 0, "M": 0}
for sid, kind, a, b in beats: tot[kind] += b - a
durs = [b - a for _, _, a, b in beats]
holds = sum(1 for r in rows if "hold: the print breathes" in r[21])
print(f"{len(rows)} beats, {len(SHOTS)} shots, {END:.2f} s; real {tot['R']:.0f} s = {100*tot['R']/sum(tot.values()):.0f}%, made {tot['M']:.0f} s; "
      f"beat lengths {min(durs):.2f}-{max(durs):.2f}; beats outside 2.0-3.5: {sum(1 for d in durs if not 2.0 <= d <= 3.5)}; beats with no new move: {holds}")
for r in rows: print(r[0], r[1], r[2], r[3], f"{float(r[3])-float(r[2]):.2f}", r[21][:110])
