"""WCL-FILM Gate 1, chapters 0-1 (Sam, 8 Dec 2026 12:08: "Do gate 1 here").
Beat sheet rows from Sam's paced takes (film_timed_ch0-1.json, lines_timed.py), all in LOK-039 Linocut Press with the
motion-study rules Sam adopted (12:00): 10/s drawing clock + print breath; carved people carry their own objects and a
carved name; places printed over the real old map; chapter cards revealed by a peel (MOT-019, to build).
Sampler gaps fixed in the plan: subjects >= 60% of the height, real evidence or a reverse print every 3-4 shots,
grounds held 10-15 s that build piece by piece (a change on every beat).
Each SHOT: id, start (line index or (line, word)), kind R (real evidence) / M (made print), Visual, Text, Motion, SFX,
Sources, the shot note, and EVENTS [(word, what lands)] placed on the narration's words; every beat lists the events in it.
Row = Beat, Act(chapter), Start, End, (E-G formulas), Spoken, Visual, Text, Motion, Transition, Look, SFX, Music, Texture,
Map, Packaging, Source, Proof file, New flag, Notes."""
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "film_timed_ch0-1.json")))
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
 # ---------------- chapter 0: the man who gave his eyes
 ("F0-A_cut", 0, "M", "SRC-167", "SFX-030", "A carved eye seen side-on fills 65% of the height (cornea bulge, lens, carved-tint jelly); a saffron-edged blade cuts down and the back third lifts away. Quick, not lingering.",
  [("A", "eye block lands"), ("cuts", "blade strokes down (gouge sound)"), ("back", "the back of the eye lifts away right")]),
 ("F0-B_window", 1, "M", "SRC-167", "SFX-030", "The front of the eye, end-on: a carved ring (window) held up by forceps; through it a carved cloth swatch seen only inside the ring; slow push into the ring; held through 'The dead man asked him to' (silence under the line).",
  [("Now", "the ring lands (the window)"), ("holds", "forceps lift it up"), ("looks", "swatch appears inside the ring; camera pushes in"), ("scarlet", "caption 'scarlet' beside the ring + saffron underline (word, never colour alone)"), ("asked", "hold: no new move (the silence line)")]),
 ("F0-C_guess", 3, "M", "SRC-167", "SFX-030", "Ring at left, a big carved saffron question mark lands at right (60% height).",
  [("Make", "ring held left"), ("guess", "saffron '?' presses on (thump)"), ("scarlet", "'?' boils, nothing else moves")]),
 ("F0-D_pin", 4, "M", "SRC-167", "SFX-030", "A carved cork case board fills 80% of the frame; the '?' slides onto it and a saffron pin pins it. The board is the film's tracker (returns at the end of ch1).",
  [("Pin", "the '?' slides onto the board"), ("somewhere", "saffron pin lands"), ("later", "hold")]),
 ("F0-E_dalton", 5, "R", "SRC-004", "SFX-030", "Real portrait (Turner 1834 mezzotint after Lonsdale) printed in ink at left; his own objects carved at his side (a geranium pot and a diary), name JOHN DALTON carved at the foot in a frame. Exhibit label 'JOHN DALTON · 1834' (a mezzotint after Lonsdale: SRC-004 tag).",
  [("dead", "portrait key block pressed on"), ("Dalton", "carved name lands at the foot; geranium and diary land beside him")]),
 ("F0-F_flower", 6, "R", "SRC-013", "SFX-030", "The real pink geranium (Stang) printed in its own colours (colour is the point), full frame; on 'sky' its right half takes a dalton_sky block, labelled 'almost sky-blue (to Dalton, by day)'; left labelled 'pink'.",
  [("pink", "the photo's colour block rolls in (geranium pink, first appearance)"), ("sky", "dalton_sky block rolls over the right half (first appearance), label lands"), ("wanted", "label 'pink' settles under the left half; the right label's saffron underline carves on")]),
 ("F0-G_promise", 7, "M", "SRC-167", "SFX-030", "REVERSE print (1 of 3 in ch0): the title promise cut in white line on the solid block: HE GAVE HIS EYES / TO SCIENCE.",
  [("badly", "the solid block, flowing cuts"), ("gave", "HE GAVE HIS EYES pressed (thump)"), ("science", "TO SCIENCE pressed")]),
 ("F0-H_shelf", 8, "M", "SRC-167, SRC-069", "SFX-030", "A carved museum shelf with a glass jar (two small carved eye remains) fills 60% height; a carved museum label 'REMAINS OF JOHN DALTON'S EYES' (the Science Museum Group record's own title, SRC-069, text only); a ruler carves on beneath: 1844 to 1995, 'about 150 years'.",
  [("never", "the carved museum shelf lands (empty)"), ("eyes", "the jar lands on it"), ("answer", "museum label lands"), ("about", "the ruler carves on left to right"), ("years", "'1844' and '1995' at its ends; 'about 150 years' under it")]),
 ("F0-I_empty", 9, "M", "SRC-167", "SFX-030", "An empty carved block (thick ink border, nothing printed inside) 60% height: olo is never an ink. Label '2025' above; the five people's word as a quote below.",
  [("somewhere", "the empty block presses on"), ("blue", "'2025' above"), ("unprecedented", "'“unprecedented”' below")]),
 ("F0-J_question", 10, "M", "SRC-167", "SFX-030", "REVERSE print (2 of 3): the film's question in white line, two lines, carved frame: WHERE THE COLOUR YOU SEE / IS ACTUALLY MADE (the narration's own words; no question on screen)",
  [("So", "the solid block with flowing cuts fills the frame"), ("Where", "line 1 pressed"), ("screen", "the frame cuts in"), ("made", "line 2 pressed (thump)")]),
 ("F0-K_suspects", 11, "M", "SRC-167", "SFX-030", "Five carved compartments across the frame (Pinterest grid), each filled on its word: flower, light beam, eye with fluid, then two '?'. Labels FLOWER / LIGHT / FLUID under the first three (the case board's words in F1-AB). A saffron arrow carves on toward the last box on 'answer'.",
  [("suspects", "the five boxes press on together"), ("flower", "flower in box 1 + label"), ("light", "beam in box 2 + label"), ("fluid", "eye in box 3 + label"), ("two", "'?' in box 4"), ("further", "'?' in box 5"), ("answer", "saffron arrow carves on")]),
 ("F0-L_flower", 12, "R", "SRC-128", "SFX-030", "Real pink geranium footage printed in the ink with its own colour block (inkclip --colour), full frame, slow push.",
  [("starts", "the footage prints in (colour block, then key)"), ("flower", "hold")]),
 ("F1-CARD", "card", "M", "SRC-167", "SFX-030", "Chapter card revealed by the PEEL (MOT-019, new): the last sheet peels off the block and shows a printed card in a carved frame: '1' / THE FLOWER THAT CHANGED COLOUR. Silence; music-only breath.",
  [("CARD", "peel reveals the chapter card (paper lift sound)")]),
 # ---------------- chapter 1: the flower that changed colour
 ("F1-A_kendal", 13, "R", "SRC-033", "SFX-030", "The real 1760 Cumberland & Westmorland map printed in its own colour and key blocks (the map keeps its paper); a saffron ring carves round Kendal; push in; caption 'KENDAL · AUTUMN 1792' on a paper strip. Exhibit 'CUMBERLAND & WESTMORLAND · BOWEN, 1760'.",
  [("story", "map colour block rolls in"), ("Kendal", "key block pressed; saffron ring carves round Kendal; push starts"), ("autumn", "caption strip 'KENDAL' lands"), ("1792", "'AUTUMN 1792' prints onto the strip")]),
 ("F1-B_window", 14, "M", "SRC-167", "SFX-030", "Dusk room: a carved window (carved-tint panes, solid ink frame) at right; Dalton (26 in 1792) carved from behind at the window, no face (every portrait shows him old), at left (60% height); candle lands and its saffron flame inks in on 'candlelight'; the geranium pot lands on 'geranium' (pink rolls in: its first appearance in ch1); slow push to the flower on 'walked'.",
  [("young", "window lands"), ("Dalton", "carved Dalton pressed on"), ("candlelight", "candle lands; flame inks in"), ("geranium", "geranium rolls in (pink, first in ch1)"), ("walked", "push toward the flower")]),
 ("F1-C_quaker", 15, "R", "SRC-034", "SFX-030", "The real Quaker 'Advices' page on the paper (its own page), saffron highlighter on the plainness line; carved coat button and quill at the page edge.",
  [("Quick", "page lands"), ("Quaker", "highlight sweeps the plainness line"), ("clothes", "carved plain coat swatch lands at the edge"), ("writes", "carved quill lands")]),
 ("F1-D_diary", 16, "R", "SRC-035", "SFX-030", "Real title page of Dalton's 1793 'Meteorological Observations' printed at left; at right a carved diary page whose rows fill one by one (proof states: the same block, marks added on the words).",
  [("50", "title page pressed on"), ("diary", "carved diary page lands"), ("weather", "row 1 cloud marks"), ("single", "rows 2-5 fill (one each drawing)")]),
 ("F1-E_daylight", 17, "R", "SRC-072", "SFX-030", "A second real geranium photo (Cockley) printed in its own colours; a dalton_sky swatch card lands beside it labelled 'sky-blue (to Dalton)'.",
  [("By", "photo prints in"), ("sky", "the sky-blue card lands with its label")]),
 ("F1-F_p30", 18, "R", "SRC-029", "SFX-030", "Dalton 1798 p.30 on the paper; saffron highlighter on 'astonishingly changed' on his words, then on 'red'; quote chip lifted onto the paper beside it.",
  [("Tonight", "page lands"), ("astonishingly", "highlight + quote chip 'astonishingly changed'"), ("red", "second highlight")]),
 ("F1-G_friends", 19, "M", "SRC-167", "SFX-030", "Held ground 14 s, built piece by piece: the geranium block centred; carved friends' heads lean in one by one from the sides; on 'same' they each get a key-ink stamp SAME; one head stays blank, turning.",
  [("granted", "geranium block centred"), ("asks", "friend 1 leans in"), ("right", "friend 2 and 3 lean in"), ("friends", "friend 4"), ("same", "SAME stamps land one per drawing"), ("Only", "one head stays blank and turns"), ("sees", "Dalton's carved face appears at the right edge, matching the blank head")]),
 ("F1-H_brothers", 22, "M", "SRC-167", "SFX-030", "REVERSE print (1 of 3 in ch1), the peak: two carved brothers' faces in white line, Jonathan beside John; music drops out. Quote under them in paper type: “saw it in the same light as myself”.",
  [("brother", "the block, John's face"), ("Jonathan", "Jonathan's face cuts in (thump)"), ("same", "quote line lands under the faces")]),
 ("F1-I_lonsdale", 24, "R", "SRC-036", "SFX-030", "Real title page of Lonsdale's 1874 'Worthies of Cumberland: John Dalton' printed on the paper; a saffron '?' stamp presses on beside it on 'grown'.",
  [("another", "title page lands"), ("biography", "highlight on the title"), ("grown", "saffron '?' stamp")]),
 ("F1-J_stockings", 25, "R", "SRC-037", "SFX-030", "Real period stockings (Rijksmuseum) printed in key ink only (how John saw them), inside a carved shop-window frame; label 'dark drab (to John)'; exhibit 'STOCKINGS OF THE PERIOD' (never his own pair; the museum is named in the description).",
  [("shop", "carved shop window lands"), ("stockings", "the stockings print in (key only)"), ("dark", "label lands")]),
 ("F1-K_p99", 26, "R", "SRC-038", "SFX-030", "Lonsdale 1874 p.99 on the paper, highlighter on the mother's line; quote chip “They're as red as a cherry, John!”; a carved cherry lands beside it (the subject colour stays out: key ink).",
  [("mother", "page lands"), ("red", "highlight on the line + quote chip"), ("cherry", "carved cherry lands")]),
 ("F1-L_three", 27, "M", "SRC-167", "SFX-030", "Three carved figures in a row fill the frame: two brothers squinting at the stockings, the mother with arms folded (deadpan beat, built figure by figure).",
  [("Both", "the stockings block, two brothers"), ("grown", "brother 2 squints"), ("mother", "the mother lands, arms folded"), ("right", "her head tilts (one re-print)")]),
 ("F1-M_grid", 29, "M", "SRC-167", "SFX-030", "Data: a grid of 100 carved men fills the frame (10x10, solid ink); 8 get saffron rings on 'eight' one per drawing; printed number '8 in 100' lands big; caption 'men of European descent'.",
  [("thing", "the 100-man grid presses on"), ("eight", "8 saffron rings, one a drawing"), ("hundred", "'8 in 100' printed"), ("European", "caption lands"), ("trouble", "the 92 un-ringed men drop to a paler carved tint"), ("reds", "two small swatches labelled 'red' / 'green' land under the grid, both key ink")]),
 ("F1-N_you", 30, "R", "SRC-071", "SFX-030", "Real footage of friends under the sky printed in the ink (inkclip), full frame, no caption.",
  [("Maybe", "footage prints in")]),
 ("F1-O_words", 31, "M", "SRC-167", "SFX-030", "Three carved objects in a row with their words printed under them: grass, cherry, sky, each landing on its word.",
  [("never", "the paper, one carved figure facing us at left"), ("names", "a carved block 'same names' lands beside the figure"), ("Grass", "grass + word"), ("cherries", "cherry + word"), ("sky", "sky + word")]),
 ("F1-P_dalton", 32, "R", "SRC-077", "SFX-030", "The real Stephenson 1842 portrait printed in ink (his real face, later in life), name JOHN DALTON carved at the foot; exhibit 'JOHN DALTON · 1842'.",
  [("Dalton", "portrait pressed on"), ("scientist", "carved name lands"), ("enough", "saffron underline carves under the name")]),
 ("F1-Q_manchester", 33, "R", "SRC-009", "SFX-030", "The real 1794 Manchester plan printed (own colour + key blocks); a saffron pin drops on Cross Street area; stamp 'MANCHESTER · 31 OCT 1794' prints at the corner.",
  [("years", "plan prints in"), ("experts", "camera travels"), ("Manchester", "saffron pin drops"), ("October", "date stamp prints"), ("1794", "the stamp settles; camera stops on the pin")]),
 ("F1-R_litphil", 34, "M", "SRC-167", "SFX-030", "A carved hall: rows of listeners from behind (solid ink coats), a lectern; Dalton's carved figure stands up at the front on 'stands'. Title 'LITERARY & PHILOSOPHICAL SOCIETY' carved across the top in a banner.",
  [("stands", "Dalton rises at the lectern"), ("Literary", "the carved banner prints"), ("Lit", "'LIT & PHIL' stamps under the banner")]),
 ("F1-S_p28", 35, "R", "SRC-042", "SFX-030", "Dalton 1798 p.28: the paper's own title 'Extraordinary facts relating to the vision of colours' on its page; highlighter on the title; small label 'read 1794 · printed 1798'.",
  [("reads", "page lands"), ("paper", "highlight on the title"), ("eyes", "label lands")]),
 ("F1-T_p29", 36, "R", "SRC-001", "SFX-030", "Not a second full page (p.28 is just before): p.29 cropped tight at left at its own shape, highlighter on 'white, yellow, or green' then 'Blue, purple, pink, and crimson' (p.29 is running text, no list); at right a carved list grows line by line on the words (proof beside explanation).",
  [("careful", "page lands"), ("colors", "line 1 highlighted"), ("check", "lines 2-3 highlighted")]),
 ("F1-U_laurel", 37, "R", "SRC-014, SRC-015, SRC-002", "SFX-030", "Held ground 15 s: the real laurel leaf and the real sealing-wax stick printed in their own colours side by side (colour is the point), labels 'green' / 'red'; Dalton's p.34 laurel line as a quote chip at top; then a carved '≠' (for you) and '=' (for him) between them.",
  [("laurel", "leaf prints in"), ("wax", "wax prints in"), ("letters", "quote chip from p.34"), ("apart", "carved ≠ with 'to you'"), ("match", "carved = with 'to him' replaces it")]),
 ("F1-V_prism", 39, "R", "SRC-043", "SFX-030", "Held ground 14 s: a real prism photo printed in its own colours (the band on the wall); on 'red end' a key-ink block overprints the red end to near-black; quote “little more than a shade, or defect of light” typed on the paper strip with 'DALTON · 1798 · P. 31'.",
  [("prism", "photo prints in"), ("triangle", "saffron ring on the glass"), ("red", "key-ink overprint darkens the red end"), ("shade", "quote strip lands"), ("Almost", "label 'red end' lands on the darkened end")]),
 ("F1-W_section", 41, "R", "SRC-076", "SFX-030", "THE CARVE SWEEP (MOT-017, once in ch1): the real 1803 eye section printed in ink, then carved into its linocut twin along a gouged edge on 'explanation' (proof, then explanation); the jelly outlined in saffron on 'jelly'.",
  [("explanation", "the sweep starts"), ("hollow", "the carving completes"), ("fluids", "the fluid chambers fill with carved tint, one a drawing"), ("jelly", "saffron outline round the jelly")]),
 ("F1-X_p43", 42, "R", "SRC-003", "SFX-030", "Dalton 1798 p.43 on the paper; highlighter on 'probably some modification of blue'; quote chip.",
  [("guess", "page lands"), ("clear", "small inset of the carved jelly (from F1-W) lands beside the page"), ("tinted", "highlight starts"), ("blue", "quote chip lands")]),
 ("F1-Y_glass", 43, "R", "SRC-014, SRC-015", "SFX-030", "Held ground 13 s: the leaf and wax again (callback to F1-U: the same two things seen through his guessed glass), a carved pane of blue glass (dalton_sky, labelled 'his guessed blue tint') slides over them as an overprint (multiply): both dim toward the same dull tone; labels kept.",
  [("sense", "leaf and wax print in"), ("glass", "the blue pane slides in over them"), ("soaks", "overprint deepens"), ("green", "label 'red & green: duller' prints under both"), ("duller", "labels 'green' / 'red' stay"), ("like", "the two tones match (overprint at full)")]),
 ("F1-Z_wish", 45, "R", "SRC-007", "SFX-030", "Henry 1854 p.25 on the paper, cropped so the 'pale yellow' line is out of frame; highlighter on 'strongly expressed wish'; quote chip.",
  [("tested", "page lands"), ("dies", "highlight on the line"), ("biographer", "exhibit label 'HENRY · 1854 · P. 25' lands"), ("wish", "quote chip")]),
 ("F1-AA_not", 46, "M", "SRC-167", "SFX-030", "Two carved objects: a name tag and a paint tin; each crossed out with two key-ink cuts on 'Not'.",
  [("film", "tag and tin land"), ("names", "tag crossed out"), ("paint", "tin crossed out")]),
 ("F1-AB_board", 47, "M", "SRC-167", "SFX-030", "The case board returns (callback to F0-D: the film's tracker): five carved slots labelled FLOWER, LIGHT, FLUID, CONES, BRAIN; a saffron pin lights FLOWER.",
  [("where", "board with five slots"), ("suspect", "labels land"), ("flower", "saffron pin on FLOWER")]),
 ("F1-AC_newton", 48, "R", "SRC-049", "SFX-030", "The blue pane lifts off; Newton's real portrait (Swaine after Seeman) printed in ink with carved name ISAAC NEWTON at the foot on 'Newton'; exhibit 'ISAAC NEWTON · AFTER ENOCH SEEMAN' (SRC-049 tag).",
  [("tint", "blue pane lifts"), ("know", "a carved silhouette at a window shutter lands at right"), ("leans", "portrait pressed on"), ("Newton", "carved name lands")]),
]

def shot_start(s):
    if s == "card": return CH[0]["card"][0]
    return L[s]["start"] if s else 0.0
STARTS = [(sid, round(shot_start(st), 2)) for sid, st, *_ in SHOTS]
END = CH[-1]["voice_end"] + 0.5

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
        ch = 1 if sid.startswith("F1") else 0
        spoken = " ".join(w for w, wa, wb, c in W if a - 0.01 <= wa < b - 0.01) or "(silence)"
        for x_, y_ in (("Kendall", "Kendal"), ("color", "colour"), ("ceiling wax", "sealing-wax"), ("back of a dead", "back off a dead"),
                       ("quaker", "Quaker"), ("Quakers", "Quakers"), ("blue green", "blue-green"), ("sky blue", "sky-blue")):
            spoken = spoken.replace(x_, y_)
        here = [f"{x:.2f} {what}" for x, what in ev_t if a - 0.01 <= x < b - 0.01]
        n = f"[{sid}] " + (note + " | " if k == 0 else "") + ("; ".join(here) if here else "hold: the print breathes (no new move)")
        sources = ", ".join(x for x in ["SRC-167" if kind == "M" or sid in ("F0-E_dalton", "F1-P_dalton", "F1-AC_newton") else "", src] if x)
        sources = ", ".join(dict.fromkeys(s.strip() for s in sources.split(",") if s.strip()))
        mot = MOT + (", MOT-017" if sid == "F1-W_section" else "") + (", MOT-019" if sid == "F1-CARD" else "")
        text = T_CAP if any(q in note for q in ("caption", "label", "quote", "Quote", "Label")) else T_LAB
        new = ", ".join(x for x in (["NAR-014"] if ch == 0 and k == 0 and i == 0 else []) + (["NAR-015"] if sid == "F1-A_kendal" and k == 0 else [])
                        + (["MOT-019"] if sid == "F1-CARD" else []) + (["TXT-026"] if "TXT-026" in text and k == 0 else []))
        beats.append((sid, kind, a, b))
        rows.append([f"FILM-{len(rows) + 1:03d}", str(ch), f"{a:.2f}", f"{b:.2f}", None, None, None, spoken,
                     M_VIS if kind == "M" else R_VIS, text, mot, "TRN-001", LOOK, sfx if k == 0 else "", "", "", "", "", sources,
                     "", new, n])

json.dump(rows, open(os.path.join(HERE, "ch0_1_rows.json"), "w"), indent=1, ensure_ascii=False)
tot = {"R": 0, "M": 0}
for sid, kind, a, b in beats: tot[kind] += b - a
durs = [b - a for _, _, a, b in beats]
holds = sum(1 for r in rows if "hold: the print breathes" in r[21])
print(f"{len(rows)} beats, {len(SHOTS)} shots, {END:.2f} s; real {tot['R']:.0f} s = {100*tot['R']/sum(tot.values()):.0f}%, made {tot['M']:.0f} s; "
      f"beat lengths {min(durs):.2f}-{max(durs):.2f}; beats outside 2.0-3.5: {sum(1 for d in durs if not 2.0 <= d <= 3.5)}; beats with no new move: {holds}")
for r in rows: print(r[0], r[1], r[2], r[3], f"{float(r[3])-float(r[2]):.2f}", r[21][:110])
