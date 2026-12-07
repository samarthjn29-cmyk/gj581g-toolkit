"""WCL-E02 act 4 'The speck' rebuilt in the linocut style (session B, 7 Dec 2026; Sam: "Do the rebuild here.").
Same approved Gate 1 beats (gate1_act4/act4_rows.json, 96 beats, 0-244.78 s), words, sources and callbacks as make_act4.py;
the look is LINOCUT_STYLE.md (LOK-039): one cream paper, key ink, saffron for the one thing pointed at, the locked
subject inks (colour study palette B) only where colour is the point, real evidence printed in ink, real pages kept on
the paper, drawn plates with printed titles and 10%+ solid ink, mid-tones carved, mechanisms animated on the words
(lino_motion), the cone colours' first appearance rolled in on 'showed' (K), three reverse prints (L2 Dalton's page: the
turn; O 'Not red. Green.': the peak; W3 'Blue?': the question), the carve sweep once (D, the retina).
Act 4 opens on act 3's last frame (A_speck, the join). Run from library/:
  python3 ../episodes_src/WCL-E02/gate2_act4/make_act4_lino.py [OUT.json]"""
import json, math, os, sys
from PIL import Image, ImageDraw

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "kit"))
from linocut_kit import LinoAct, ACT_HEADER, SAFF, THEME, draw_cone, print_words, INKS, press
from six_channel_kit import SRC

G1 = os.path.join(HERE, "..", "gate1_act4")
LIB = os.path.abspath(os.path.join(HERE, "..", "..", "..", "library"))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(LIB, "src", "episodes", "ep02-act04.json")
WORDS = [[t.rstrip(":"), a_, b_] for t, a_, b_ in json.load(open(os.path.join(HERE, "..", "voice", "04_page_words_script.json")))]
ROWS = [[r[0], "4", r[2], r[3]] for r in json.load(open(os.path.join(G1, "act4_rows.json")))]
A = LinoAct(ROWS, WORDS, "E02-A4")
B, word, cue = A.B, A.word, A.cue
A.reserved = {}
ACT_END = max(v[1] for v in A.BEAT.values())
VOICE_SEC = 244.98
T0 = lambda bid: A.BEAT[bid][0]

rgb = lambda h: tuple(int(h[i:i + 2], 16) for i in (1, 3, 5))
INK, SF, WH, GREY, LGREY = (30, 23, 18), (232, 169, 42), (255, 255, 255), (128, 128, 128), (190, 190, 190)
L_C, M_C, S_C, GER = rgb(INKS["cone_L"]), rgb(INKS["cone_M"]), rgb(INKS["cone_S"]), rgb(INKS["geranium"])
PAPER_TXT = "#EFE6D2"          # words on a reverse (white-line) print
HL = "rgba(232,169,42,0.45)"   # saffron highlighter on real pages
DR = "/tmp/lino_act4/"; os.makedirs(DR, exist_ok=True)


def drawn(name, fn, size=(1920, 1080)):
    c = Image.new("RGB", size, WH); fn(ImageDraw.Draw(c)); p = DR + name + ".png"; c.save(p); return p


def crop16(src_rel, zoom, focus, name):
    """a 16:9 working crop of a real picture for the press (the registered file stays the ground the checks read)"""
    im = Image.open(os.path.join(LIB, src_rel)).convert("RGB")
    W_, H_ = im.size; cw = W_ / zoom; ch = cw * 9 / 16
    if ch > H_ / zoom * 1.0001:
        ch = H_ / zoom; cw = ch * 16 / 9
    cx, cy = focus[0] * W_, focus[1] * H_
    x0 = min(max(cx - cw / 2, 0), W_ - cw); y0 = min(max(cy - ch / 2, 0), H_ - ch)
    p = DR + name + ".png"; im.crop((round(x0), round(y0), round(x0 + cw), round(y0 + ch))).resize((1920, 1080), Image.LANCZOS).save(p)
    return p


def figure_on_paper(src_rel, box, name, max_scale=1.0, target=(1500, 820), y_off=0, x_off=0):
    """a real figure shown whole at its own shape on the paper (never past native resolution): the Designer's rule
    'evidence zoom never goes past the source's native resolution; a scientific figure is shown whole'.
    box = (x0, y0, x1, y1) as fractions of the source. Returns (png path, placement (x0, y0, scale))."""
    im = Image.open(os.path.join(LIB, src_rel)).convert("RGB")
    W_, H_ = im.size
    c = im.crop((round(box[0] * W_), round(box[1] * H_), round(box[2] * W_), round(box[3] * H_)))
    sc = min(max_scale, target[0] / c.width, target[1] / c.height)
    c = c.resize((round(c.width * sc), round(c.height * sc)), Image.LANCZOS)
    bg = Image.new("RGB", (1920, 1080), (255, 255, 255))   # white like the figure's own page: the press prints both as the one paper
    x0, y0 = (1920 - c.width) // 2 + x_off, (1080 - c.height) // 2 + y_off
    bg.paste(c, (x0, y0)); p = DR + name + ".png"; bg.save(p)
    return p, (x0, y0, sc, c.width, c.height)


say = lambda d, text, at, x, y, size=60, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", **o})
rsay = lambda d, text, at, x, y, size=60, **o: A.say(d, text, at, x, y, size=size, **{"face": "headline", "ink": PAPER_TXT, **o})


# ---------------------------------------------------------------- drawings (ink, saffron, subject inks, greys -> carved tints)
def man(d, x, y, s=1.0, fill=INK):
    """one person icon, solid (head + shoulders + body)"""
    r = 22 * s
    d.ellipse((x - r, y - r, x + r, y + r), fill=fill)
    d.rounded_rectangle((x - 30 * s, y + 28 * s, x + 30 * s, y + 110 * s), int(22 * s), fill=fill)


def helix(d, x0=310, x1=1610, amp=170, w=46, cy=540):
    for ph, col in ((0, INK), (math.pi, SF)):
        d.line([(x0 + (x1 - x0) * i / 200, cy + amp * math.sin(2 * math.pi * 2.5 * i / 200 + ph)) for i in range(201)], fill=col, width=w, joint="curve")
    for i in range(16):
        x = x0 + (x1 - x0) * (i + 0.5) / 16; a = 2 * math.pi * 2.5 * (i + 0.5) / 16
        y1, y2 = cy + amp * math.sin(a), cy + amp * math.sin(a + math.pi)
        d.line([(x, min(y1, y2) + w * 0.6), (x, max(y1, y2) - w * 0.6)], fill=INK, width=max(6, w // 3))


def curve(d):
    L, Rr, T, Bb = 560, 1760, 140, 920
    d.rectangle((L - 40, T - 40, Rr + 40, Bb + 40), fill=INK)              # the chart cut into one solid block
    n = 10; bw = (Rr - L - 40) / n
    for i in range(n):
        h = max(14, (Bb - T - 20) * 2 ** i / 2 ** (n - 1)); x = L + 30 + i * bw
        d.rectangle((x, Bb - h, x + bw * 0.72, Bb - 8), fill=SF if i == n - 1 else WH)


def copier(d):
    d.rounded_rectangle((200, 380, 920, 690), 40, fill=INK); d.rounded_rectangle((290, 300, 830, 400), 24, fill=INK)
    d.rectangle((320, 560, 800, 590), fill=WH); d.rounded_rectangle((770, 430, 840, 465), 8, fill=SF)
    d.rectangle((370, 600, 750, 850), fill=WH, outline=INK, width=12); d.rectangle((410, 665, 710, 685), fill=SF)
    for k in range(9):
        d.rounded_rectangle((1170, 250 + k * 64, 1740, 300 + k * 64), 8, fill=GREY if k % 2 else WH, outline=INK, width=10)
    d.rounded_rectangle((1130, 238, 1180, 830), 10, fill=INK); d.rectangle((1230, 512, 1650, 530), fill=SF)


def citation(d):
    d.rectangle((0, 50, 1920, 200), fill=INK)                             # the journal's masthead band, solid
    print_words(d, "SCIENCE", (120, 72), size=90, fill=WH)
    d.rectangle((1440, 50, 1920, 200), fill=GREY)
    print_words(d, "The chemistry of", (150, 260), size=92)
    print_words(d, "John Dalton's", (150, 375), size=92)
    print_words(d, "color blindness", (150, 490), size=92)
    print_words(d, "Hunt, Dulai, Bowmaker, Mollon", (150, 690), size=72)
    print_words(d, "1995 · Vol. 267 · pp. 984-988", (150, 800), size=48)
    d.rectangle((1380, 250, 1780, 880), fill=GREY)                         # the page's text column, as a carved tint
    for k in range(9):
        d.rectangle((1420, 290 + k * 64, 1740, 320 + k * 64), fill=INK)


def task_card(d):
    print_words(d, "Keep one", (120, 330), size=130)
    print_words(d, "number.", (120, 480), size=130)
    d.rounded_rectangle((1010, 260, 1670, 820), 30, fill=INK)              # the card: solid ink, the words cut into it
    print_words(d, "Kinds of cone:", (1090, 330), size=72, fill=WH)
    d.ellipse((1250, 520, 1430, 700), fill=WH)                             # the empty slot, cut out of the block
    d.ellipse((1272, 542, 1408, 678), fill=LGREY)


def balance(d):
    d.rectangle((0, 860, 1920, 1080), fill=INK)                              # the bench it stands on, solid
    d.rectangle((935, 150, 985, 760), fill=INK); d.rectangle((420, 240, 1500, 285), fill=INK)
    d.polygon([(860, 820), (1060, 820), (960, 740)], fill=INK); d.rectangle((700, 820, 1220, 860), fill=INK)
    d.line([(520, 260), (520, 470)], fill=INK, width=10); d.line([(1400, 260), (1400, 470)], fill=INK, width=10)
    d.chord((220, 280, 820, 700), 0, 180, fill=L_C); d.line([(220, 490), (820, 490)], fill=INK, width=12)
    d.chord((1100, 280, 1700, 700), 0, 180, fill=M_C); d.line([(1100, 490), (1700, 490)], fill=INK, width=12)
    print_words(d, "L", (500, 560), size=70, fill=WH); print_words(d, "M", (1378, 560), size=70, fill=WH)


def crowd(n, cols, sp, s, lit=(), lit_fill=SF, dy=0):
    def fn(d):
        rows = math.ceil(n / cols); x0 = 960 - (cols - 1) * sp / 2; y0 = 540 + dy - (rows - 1) * sp * 1.3 / 2 - 55 * s
        for k in range(n):
            man(d, x0 + (k % cols) * sp, y0 + (k // cols) * sp * 1.3, s, lit_fill if k in lit else INK)
    return fn


def eye(d, w, h):
    cx, cy = w / 2, h / 2
    d.ellipse((cx - w * 0.47, cy - h * 0.30, cx + w * 0.47, cy + h * 0.30), fill=INK)          # almond, solid
    d.ellipse((cx - w * 0.43, cy - h * 0.24, cx + w * 0.43, cy + h * 0.24), fill=WH)
    d.ellipse((cx - h * 0.22, cy - h * 0.22, cx + h * 0.22, cy + h * 0.22), fill=GREY)          # iris: carved tint
    d.ellipse((cx - h * 0.10, cy - h * 0.10, cx + h * 0.10, cy + h * 0.10), fill=INK)          # pupil


def brain(d, w, h):
    """a brain seen from the side: cerebrum (carved tint), folds cut as wavy lines, cerebellum and stem solid"""
    d.chord((20, 20, w - 20, h - 40), 150, 390, fill=GREY)
    d.ellipse((20, 20, w - 20, h - 90), fill=GREY)
    d.ellipse((w * 0.58, h * 0.55, w * 0.88, h * 0.85), fill=INK)                 # cerebellum
    d.polygon([(w * 0.5, h * 0.7), (w * 0.6, h * 0.7), (w * 0.58, h - 6), (w * 0.5, h - 6)], fill=INK)   # stem
    import random
    rr = random.Random(4)
    for k in range(9):
        y = h * 0.12 + k * h * 0.07; x = w * 0.08 + abs(k - 4) * w * 0.03
        pts = []
        while x < w * 0.92 - abs(k - 4) * w * 0.03:
            pts.append((x, y + rr.uniform(-18, 18))); x += rr.uniform(28, 46)
        if len(pts) > 1:
            d.line(pts, fill=INK, width=10, joint="curve")
    d.ellipse((20, 20, w - 20, h - 90), outline=INK, width=14)


def book(d, w, h):
    d.rounded_rectangle((20, 20, w - 20, h - 20), 26, fill=INK)
    d.rectangle((60, 60, w - 90, h - 60), fill=INK)
    d.rectangle((w - 80, 40, w - 40, h - 40), fill=WH)
    print_words(d, "DNA", (110, h / 2 - 70), size=120, fill=WH)


def page_lines(d, w, h, slots=True):
    d.rectangle((0, 0, w, h), fill=WH); d.rectangle((0, 0, w - 1, h - 1), outline=INK, width=14)
    d.rectangle((0, 0, 70, h), fill=INK)                                    # the book's spine edge
    for k in range(9):
        y = 50 + k * 64
        if 3 <= k <= 5:
            continue
        d.rectangle((110, y, w - 60, y + 26), fill=INK)


def gene_strip(fill, letter):
    def fn(d, w, h):
        d.rounded_rectangle((6, 6, w - 6, h - 6), 14, fill=fill); d.rounded_rectangle((6, 6, w - 6, h - 6), 14, outline=INK, width=8)
        d.ellipse((w / 2 - 40, h / 2 - 40, w / 2 + 40, h / 2 + 40), fill=INK)         # a solid disc; its letter is clean type laid on top
                                                                                       # (a cut letter showed the page through it: Designer, rev 3)
    return fn


def slot(d, w, h):
    for x in range(10, w - 10, 34):
        d.rectangle((x, 8, x + 18, 20), fill=SF); d.rectangle((x, h - 20, x + 18, h - 8), fill=SF)
    for y in range(10, h - 10, 34):
        d.rectangle((8, y, 20, y + 18), fill=SF); d.rectangle((w - 20, y, w - 8, y + 18), fill=SF)


def floor(S, y=880):
    """a solid key-ink floor the objects stand on (prints carry ~16% solid ink; recommendation 3)"""
    f_ = S.piece("floor", lambda d_, W_, H_: (d_.rectangle((0, 18, W_, H_), fill=INK), [d_.rectangle((x, 0, x + 60, 22), fill=INK) for x in range(0, W_, 140)]), (1920, 1080 - y + 20), variants=2)
    S.land(f_, 0.0, 960, y + (1080 - y + 20) / 2, sound=None)
    return f_


def cone_piece(which, lit=True, h=420, w=130):
    return lambda d, W_, H_: draw_cone(d, W_ // 2, H_ - w // 3 - 10, which, h=h, w=w, lit=lit)


def geranium(d):
    for k in range(9):
        a = 2 * math.pi * k / 9; cx, cy = 620 + 170 * math.cos(a), 470 + 150 * math.sin(a)
        d.ellipse((cx - 115, cy - 105, cx + 115, cy + 105), fill=GER)
        d.ellipse((cx - 115, cy - 105, cx + 115, cy + 105), outline=INK, width=8)
    d.ellipse((560, 410, 680, 530), fill=INK)
    d.line([(620, 640), (620, 1080)], fill=INK, width=26)
    d.chord((220, 720, 620, 960), 180, 360, fill=INK); d.chord((620, 760, 1020, 1000), 180, 360, fill=INK)


# ================================================================ A · THE SPECK (join): act 3's last frame exactly, old look kept
a = A.shot(B(1), "A_speck", "EngravingPlate", {"scene": "speck", "caption": False, "labels": False, "startSec": -6}, uses=["VIS-078", "VIS-079"], themeId="LOK-009",
           shotType="MEC", shotTypeWhy="the speck plate, held from act 3 (the join; acts 1-3 stay in the old look)", clean=True, join="ep02-act03:X_speck",
           callback={"of": "act 3 X_speck", "why": "the frame act 3 ended on: act 4 opens on the very same frame, so the join is seamless"})
a["dullExempt"] = "act 3's locked last frame (the join); Sam exempted it with the real pages, 7 Dec 2026 act 4 Gate 2 card"
a["linoJoin"] = "act 3's locked last frame in the old look (LINOCUT_STYLE: act 4 opens on the speck plate as the join)"

# ================================================================ B1 · WHERE: London | Cambridge, real photographs printed in ink
b1 = A.evidence(B(2, 3), "B1_places", "SRC-164", SRC + "ucl_cambridge_diptych.jpg", "the team's two cities as real photographs side by side, printed in ink (Search Party place photos)",
                uses=["SRC-165"], push=0.02)
rsay(b1, "London", word("london"), 120, 920, size=80)
rsay(b1, "Cambridge", word("cambridge"), 1800, 920, size=80, align="right")

# ================================================================ B · WHO: the paper's citation, printed, the first author underlined
b = A.plate(B(4), "B_who", drawn("citation", citation), "the paper itself as a printed citation, the masthead solid, the first author underlined (Phil Edwards source card)", shotType="DOC")
A.need(b, "SRC-070")
A.mark(b, "underline", [150, 770], word("david", 8.5), to=[470, 770])

# ================================================================ C · KEEP ONE NUMBER: the viewer's task, a card with an empty slot
c = A.plate(B(5, 6), "C_task", drawn("task", task_card), cuts=0.45, why= "the viewer's task printed: a solid card with the words cut in, one empty slot to fill at the end (Search Party words; Phil Edwards object)", shotType="TXT")
A.mark(c, "ring", [1340, 610], word("kinds", 14.0) + 0.4, r=120, ry=120)

# ================================================================ D · THE RETINA: the real photograph in its own red, carved on 'back' (the sweep, once)
ret = crop16(SRC + "retina_fundus_cdc_phil20465.jpg", 1.0, (0.5, 0.48), "ret169")
d = A.sweep(B(7, 8, 9), "D_retina", "SRC-162", ret, at=word("back"), colour=True, why="the real retina printed in its own colours, then carved: proof, then explanation",
            exhibit="THE RETINA · PHOTOGRAPH", registered=SRC + "retina_fundus_cdc_phil20465.jpg")
A.mark(d, "ring", [1000, 500], word("cones"), r=220, ry=200)
for lb in A.ov(d).get("labels", []):
    if "RETINA" in str(lb.get("text", "")):
        lb["ink"] = PAPER_TXT                      # Designer: key ink on the dark photo was unreadable


# ================================================================ E1 · A TINY AMOUNT: the DNA big, then a speck of it, ringed (motion on the words)
def e1_build(S, w):
    big = S.piece("helix", lambda d_, W_, H_: helix(d_, 40, W_ - 40, 150, 40, H_ // 2), (1500, 420))
    S.ink_in(big, w("catch") - 0.2, 0.7, 960, 520)
    S.lift(big, w("tiny") - 0.6, 0.35)
    small = S.piece("speck", lambda d_, W_, H_: helix(d_, 10, W_ - 10, 14, 7, H_ // 2), (150, 60))
    S.land(small, w("tiny"), 760, 540)
    ring = S.piece("ring", lambda d_, W_, H_: d_.ellipse((10, 10, W_ - 10, H_ - 10), outline=SF, width=12), (300, 220))
    S.carve_on(ring, w("tiny") + 0.3, 0.5, 760, 540)
    S.camera(w("tiny") + 0.2, 2.0, 1.12, 760, 540)


e1 = A.motion(B(10, 11), "E1_tiny", e1_build, "DNA printed big, then the speck of it set down and ringed: how little there is (Phil Edwards object; one idea)", shotType="OBJ")
e1["linoSparse"] = "the point is how small the DNA sample is: a speck on empty paper after the strand lifts"
say(e1, "A tiny amount", word("tiny"), 1060, 440, size=96, lines=["of DNA"])

# ================================================================ E2 · TODAY: the real lab clip printed in ink
e2 = A.evidence_clip(B(12, 13), "E2_lab", "SRC-166", "public/assets/sources/lab_instrument_strips_pexels31767911.mp4", "tube strips set into a lab instrument today, printed in our ink, no words on it",
                     clip_start=8.5, exhibit="A DNA LAB", sound="roller",
                     callback={"of": "act 1 L_copies", "why": "'as we said at the start' sends the viewer back to the copying act 1 described; a fresh clip of that copying"})

# ================================================================ E3 · COPIES OF COPIES: doubling as a carved chart
e3 = A.plate(B(14), "E3_copies", drawn("curve", curve), "the doubling as a carved bar chart on a tinted field, the last bar in saffron (PolyMatter chart)", shotType="DAT")
say(e3, "Millions", word("millions"), 120, 360, size=130, ink=SAFF)

# ================================================================ F · THE PHOTOCOPIER: the analogy carved, the copied line underlined
f = A.plate(B(15, 16), "F_copier", drawn("copier", copier), "the analogy carved: a copier and a very long book (Phil Edwards objects)", shotType="OBJ")
A.mark(f, "underline", [1230, 560], word("line", 41.0), to=[1650, 560])
say(f, "A very long book", word("very", 42.0), 1440, 920, size=64, align="center")

# ================================================================ G-H · HOW DO YOU KNOW: 'What we know' on the paper, two answers ticked
g0 = T0("E02-A4-17")
r_ = lambda t: round(t - g0, 2)
g = A.know(B(*range(17, 27)), "G_know", "WHOSE DNA", [
    {"text": "Taken from inside the eye"},
    {"text": "Sterile gloves, a fresh room", "atSec": r_(word("sterile")), "tickAtSec": r_(word("one", 57.0))},
    {"text": "A different piece each run", "atSec": r_(word("each", 59.0))},
    {"text": "Same result, every time", "atSec": r_(word("same", 62.0)), "tickAtSec": r_(word("two", 64.0))}], newPerReturn=3)
g["props"]["field"] = "paper"     # Designer: the saffron field broke saffron-for-marks; the case list sits on the paper


def know_stage(d):
    """the case list's own stage on the paper (Designer's taste question 1, preflight look-alike): a cut border and a
    solid panel with a sample tube cut into it in white line, the list on the clear paper at the left"""
    from linocut_kit import carved_frame
    carved_frame(d, (50, 50, 1870, 1030), width=26)
    d.rectangle((1450, 110, 1810, 970), fill=INK)
    d.rounded_rectangle((1570, 210, 1690, 760), 50, fill=WH); d.rounded_rectangle((1592, 232, 1668, 740), 38, fill=INK)
    d.rectangle((1550, 190, 1710, 236), fill=WH)
    for k, (x, y) in enumerate(((1630, 690), (1614, 640), (1646, 610))):
        d.ellipse((x - 9 + 2 * k, y - 9, x + 9 + 2 * k, y + 9), fill=WH)
    d.ellipse((1595, 800, 1665, 870), fill=SF)                                  # the speck, ringed in the act's saffron
    d.ellipse((1610, 815, 1650, 855), fill=INK)


g_print = press("flat", drawn("know_stage", know_stage))
g["ground"] = {"kind": "photo", "srcId": "SRC-167", "file": g_print, "size": [1920, 1080], "zoom": 1.0, "focus": [0.5, 0.5], "push": 0.0}
for t_ in (word("sterile"), word("each", 59.0), word("same", 62.0)):
    A.sound("set", t_)


# ================================================================ I · THE ABSENCE: piles of found copies; a stray copy turns up in the empty slot, then goes
def i_build(S, w):
    copy = S.piece("copy", lambda d_, W_, H_: d_.rounded_rectangle((4, 4, W_ - 4, H_ - 4), 10, fill=INK), (440, 62), variants=3)
    for k, x in enumerate((410, 910)):
        for j in range(7):
            q = S.clone(copy, f"pile{k}_{j}")
            S.land(q, w("sneakier") + 0.12 * j + 0.3 * k, x, 790 - j * 66, sound=None if j else "set")
    sl = S.piece("slot", slot, (460, 530))
    S.carve_on(sl, w("find"), 0.6, 1470, 560)
    stray = S.clone(copy, "stray")
    S.land(stray, w("show", 75.0 - T0("E02-A4-27")), 1470, 600)
    S.lift(stray, w("vanish"), 0.4)


i_ = A.motion(B(*range(27, 33)), "I_absence", i_build, "the argument printed and moved on the words: piles of copies, a stray copy that comes and goes, the empty slot that stays (Howtown flat)")
say(i_, "What they didn't find", word("find") - 0.4, 960, 920, size=64, align="center", until=word("stray") - 0.1)
say(i_, "Stray DNA adds things", word("stray"), 960, 920, size=64, align="center", until=word("vanish") - 0.1)
say(i_, "An absence is hard to fake", word("absence", 80.0), 960, 910, size=72, align="center")

# ================================================================ J · YOUNG'S OWN WORDS: his 1807 page on the paper, each phrase lit
j = A.page_full(B(33, 34, 35, 36, 37, 38), "J_young", "SRC-068", SRC + "young1807_v2_p315.jpg", [2262, 3074], [1040, 1960], [(0, 2470), (word("much") - 0.6, 2580)],
                highlights=[([1210, 2602, 735, 44], word("much")), ([1088, 2648, 817, 44], word("those"))],
                ground=A.paper_ground(), themeId=THEME, groundInTheme=True, uses=["TXT-017"], groundClass="PAPER", groundClassWhy="the real page on the linocut paper: a document on its sheet",
                shotTypeWhy="Young's own page on the paper, each phrase lit as it is read (Howtown lit phrase; Vox highlighter)",
                callback={"of": "act 1 H_young / act 2 X_note", "why": "the guess the viewer has heard about twice is now read whole, in his own words, on the very page"})
j["props"]["markColor"] = HL
A.name_chip(j, "Thomas Young", None, word("thomas") + 0.1, until=word("much") - 0.2, look="modern", x=1400, y=60)
A.ov(j)["labels"][-1]["deviceStyle"] = "slash"; A.ov(j)["labels"][-1]["size"] = 56
A.sound("set", j["start"] + 0.05)


# ================================================================ K · THREE NUMBERS: the three cones roll in on 'showed' (the act's first cone colours)
def k_build(S, w):
    floor(S, 840)
    for i, c_ in enumerate("LMS"):
        p = S.piece("cone" + c_, cone_piece(c_, h=430, w=150), (220, 560))
        S.colour_in(p, w("showed") + 0.3 * i, 0.6, 560 + i * 400, 580)
    t = S.words("three", "Three numbers", size=110, frame=True)
    S.land(t, w("three", 99.5 - T0("E02-A4-39")), 960, 150)


k = A.motion(B(39, 40), "K_three", k_build, "three cones roll in, one per kind, on 'showed': act 3's three numbers (PolyMatter chart; colour as an event)", shotType="DAT",
             callback={"of": "act 3 S_numbers", "why": "act 3's three numbers, now as the three cones the gene page builds: the same three, one per cone kind"})


# ================================================================ L1 · THE GENE PAGE: a page of the long book opens; L and M rise
def l1_build(S, w):
    pg = S.piece("page", lambda d_, W_, H_: page_lines(d_, W_, H_), (1300, 620))
    S.ink_in(pg, w("open", 0) - 0.1, 0.8, 960, 560)
    lg = S.piece("geneL", gene_strip(L_C, "L"), (300, 120), calm=True); mg = S.piece("geneM", gene_strip(M_C, "M"), (300, 120), calm=True)
    S.land(lg, w("both") - 0.2, 760, 600); S.land(mg, w("both"), 1160, 600)
    S.move(lg, w("both") + 0.3, 0.6, y=440); S.move(mg, w("m", 116.0 - T0("E02-A4-41")), 0.6, y=440)
    S.camera(w("open", 0), 6.0, 1.04, 960, 560)


l1 = A.motion(B(*range(41, 47)), "L1_page", l1_build, "the genome as a very long book: one page opens and its L and M genes rise (mechanism in its world)")
say(l1, "On the X chromosome", word("x", 108.0), 960, 110, size=60, align="center", until=word("typical") - 0.2)
say(l1, "A typical page", word("typical"), 960, 110, size=60, align="center", until=word("both") + 0.85)
say(l1, "L", word("both") + 0.95, 742, 358, size=56, align="center", ink=PAPER_TXT, calm=True)
say(l1, "M", word("m", 116.0) + 0.65, 1187, 362, size=56, align="center", ink=PAPER_TXT, calm=True)


# ================================================================ L2 · DALTON'S PAGE (the turn, reverse print): L rises; M's place stays empty
def l2_build(S, w):
    pg = S.piece("page", lambda d_, W_, H_: (d_.rectangle((0, 0, W_, H_), fill=WH), d_.rectangle((0, 0, W_ - 1, H_ - 1), outline=INK, width=12),
                                             [d_.rectangle((60, 60 + k * 62, W_ - 60, 82 + k * 62), fill=INK) for k in range(9) if not 4 <= k <= 6]), (1300, 620))
    S.land(pg, 0.0, 960, 560, sound=None)
    lg = S.piece("geneL", gene_strip(L_C, "L"), (300, 120), calm=True); S.land(lg, 0.1, 760, 600, sound=None)
    S.move(lg, w("rises", 0), 0.6, y=440)
    sl = S.piece("slotM", slot, (320, 140)); S.carve_on(sl, w("nothing") - 0.2, 0.6, 1160, 440)


l2 = A.motion(B(*range(47, 53)), "L2_dalton", l2_build, "Dalton's page as a white-line print: the same page, L rises, M's place stays empty (the act's turn)", reverse=True)
rsay(l2, "Dalton's page", l2["start"] + 0.1, 960, 110, size=64, align="center", until=word("rises", 119.0) + 0.6)
say(l2, "L", word("rises", 119.0) + 0.7, 760, 440 - 44, size=56, align="center", ink="#1E1712", calm=True, until=word("nothing") + 1.1)   # key ink on the disc the white-line print turns to paper
A.pquote(l2, [(160, 885, [("“a", word("nothing") + 1.2), ("LW", word("nothing") + 1.2), ("but", word("nothing") + 1.2), ("no", word("nothing") + 1.2, True), ("MW", word("nothing") + 1.2, True),
                           ("opsin", word("nothing") + 1.2), ("gene", word("nothing") + 1.2), ("is", word("nothing") + 1.2), ("present”", word("nothing") + 1.2)])],
         "HUNT ET AL. · SCIENCE · 1995 · P. 985", (160, 968), size=50, ink=PAPER_TXT, mark=SAFF, until=word("photocopier", 124.0) - 0.2)
A.need(l2, "SRC-074", "SRC-070")
A.ov(l2)["quotes"][-1]["sourceSize"] = 34
rsay(l2, "L: copied", word("photocopier", 124.0), 960, 110, size=60, align="center", until=word("trade") - 0.2)
rsay(l2, "M: empty", word("trade"), 960, 110, size=64, align="center")
l2["turn"] = True

# ================================================================ N · TWO NUMBERS: a real map of one living eye's cones, the green ringed
nf, NPL = figure_on_paper(SRC + "sabesan2015_plosone_fig2_conemosaics.jpg", (0.04, 0.69, 0.765, 0.995), "sabesan", max_scale=1.15, target=(1700, 700), y_off=-60)
n = A.evidence(B(53, 54, 55), "N_two", "SRC-139", nf, "a real map of one living eye's cones (Sabesan et al. 2015, CC BY) printed in its own colours; the green ones ringed: Dalton had none",
               colour=True, registered=SRC + "sabesan2015_plosone_fig2_conemosaics.jpg", exhibit="A LIVING EYE'S CONES · 2015",
               callback={"of": "act 3 P_cones", "why": "the one real picture of a living eye's L, M and S cones: here it shows which kind Dalton had none of"})
A.mark(n, "ring", [NPL[0] + NPL[3] * 0.17, NPL[1] + NPL[4] * 0.45], word("two", 138.5), r=150, ry=140)
say(n, "Green: M cones. Dalton had none.", word("two", 138.5) + 0.3, 960, 930, size=64, align="center")


# ================================================================ O · NOT RED. GREEN. (the peak, reverse print): the empty M takes the label
def o_build(S, w):
    for i, c_ in enumerate("LMS"):
        p = S.piece("o" + c_, cone_piece(c_, lit=c_ != "M", h=430, w=150), (220, 560))
        S.land(p, 0.0, 560 + i * 400, 640, sound=None)
    full = S.piece("oM2", cone_piece("M", h=430, w=150), (220, 560))
    S.ink_in(full, w("green", 145.0 - T0("E02-A4-56")), 0.5, 960, 640)
    nr = S.words("notred", "Not red.", size=110); S.land(nr, w("not", 144.5 - T0("E02-A4-56")), 520, 200)
    gr = S.words("green", "Green.", size=140); S.land(gr, w("green", 145.0 - T0("E02-A4-56")), 1220, 200)


o = A.motion(B(56, 57, 58, 59, 60), "O_green", o_build, "the act's peak as a white-line print: the empty middle cone fills in green as the label changes (Vox labelled chart)", shotType="DAT", reverse=True)
rsay(o, "Deuteranope", word("deuteranope"), 960, 920, size=72, align="center")
o["hitSec"] = round(word("green", 145.0) - o["start"], 2)


# ================================================================ P · YOUNG WAS RIGHT: three cones, right about three, wrong about which
def p_build(S, w):
    floor(S, 720)
    for i, c_ in enumerate("LMS"):
        p = S.piece("p" + c_, cone_piece(c_, h=380, w=140), (210, 500))
        S.land(p, w("last", 0) + 0.25 * i, 760 + i * 200, 470, r=(1 - i) * 22)   # fanned from one point, like a hand of cards


p = A.motion(B(61, 62, 63, 64, 65), "P_young", p_build, "Young's three kinds as three printed cones set down one by one (Howtown flat)")
rsay(p, "Right about three", word("three", 156.5), 960, 880, size=72, align="center", until=word("wrong", 157.5) + 1.2)
rsay(p, "Wrong about which", word("wrong", 157.5) + 1.25, 960, 880, size=72, align="center", until=word("three", 160.5) - 0.2)
rsay(p, "Three kinds of cone", word("three", 160.5), 960, 880, size=80, align="center")

# ================================================================ Q1 · A FAIR MISS: Dalton's own p. 34, the sealing-wax line underlined
Q1 = A.photo_full(B(66, 67, 68), "Q1_dalton", "SRC-002", SRC + "dalton1798_p34.jpg", [1920, 2934], "DOC",
                  "Dalton's own 1798 page full frame on the paper, the line that pointed Young at red underlined (Howtown lit phrase)", zoom=2.05, focus=(0.66, 0.47), push=0.03,
                  theme=THEME, ground_class="FTG", groundClassWhy="the page itself, full frame",
                  callback={"of": "act 1 (Dalton 1798 p. 34)", "why": "his own laurel-leaf and sealing-wax line is the reason Young's guess was fair"})
A.mark(Q1, "path", [0, 0], word("pointed"), d="M 260 520 L 1660 520", width=10, drawSec=2.0)

# ================================================================ Q2 · AT LEAST AS WELL: a carved balance, the two answers level
q2 = A.plate(B(69, 70), "Q2_scales", drawn("balance", balance), "a carved balance, the new answer as heavy as the old (Phil Edwards flat object)", shotType="OBJ")
rsay(q2, "Green missing fits as well", word("least") - 0.3, 960, 920, size=64, align="center")


# ================================================================ R · A LONG TRADITION: a closed book, then the brain for next time
def r_build(S, w):
    floor(S, 760)
    bk = S.piece("book", book, (760, 520)); S.land(bk, w("tradition"), 960, 460)
    S.lift(bk, w("later") - 0.4, 0.35)
    br = S.piece("brain", brain, (760, 560)); S.ink_in(br, w("later"), 0.7, 960, 460)


r_ = A.motion(B(71, 72, 73, 74, 75), "R_next", r_build, "the tradition as one closed book, then the brain set down for the next episode (Phil Edwards objects)", shotType="OBJ")
rsay(r_, "Contradicted by a missing gene", word("contradicted"), 960, 920, size=64, align="center", until=word("later") - 0.4)
rsay(r_, "Next episode", word("next", 187.0), 960, 920, size=72, align="center")


# ================================================================ S · NOW YOU: your eye, your three cones; the task's slot fills with 3
def s_build(S, w):
    ey = S.piece("eye", eye, (860, 520)); S.land(ey, w("now", 0) - 0.1, 520, 470)
    t0 = T0("E02-A4-76")
    for i, c_ in enumerate("LMS"):
        p = S.piece("s" + c_, cone_piece(c_, h=200, w=80), (120, 270))
        S.land(p, w(c_.lower(), (191.5 if c_ != "S" else 193.5) - t0), 1130 + i * 220, 860)
    card = S.piece("card", lambda d_, W_, H_: (d_.rounded_rectangle((0, 0, W_, H_), 30, fill=INK), d_.ellipse((W_ / 2 - 100, 170, W_ / 2 + 100, 370), fill=WH)), (560, 460))
    S.land(card, 0.0, 1350, 380, sound=None)
    three = S.words("three", "3", size=170); S.land(three, w("s", 193.5 - t0) + 0.2, 1350, 400)


s_ = A.motion(B(76, 77, 78), "S_you", s_build, "the viewer's own eye, their three cones, and C's card back with its slot filled: the task paid", shotType="OBJ")
s_["callbackTask"] = {"of": "C_task", "why": "the empty slot the viewer was asked to keep is filled: the task planted at the start is paid"}

# ================================================================ T1 · YOUR X: a real karyotype printed in ink, the X ringed, the count over it
kf, KPL = figure_on_paper(SRC + "karyotype_male_nhgri_pd.jpg", (0.0, 0.0, 1.0, 1.0), "karyotype", max_scale=1.0, target=(1200, 960), y_off=10, x_off=300)
t1 = A.evidence(B(79, 80, 81, 82, 83), "T1_karyotype", "SRC-163", kf, "a real karyotype photograph printed in ink, the X ringed, the count set over it (numbers over real pictures)",
                registered=SRC + "karyotype_male_nhgri_pd.jpg")
A.exhibit(t1, "A MAN'S CHROMOSOMES", until=word("x", 198.0) - 0.1)
t1["linoSparse"] = "a karyotype is 46 small chromosomes on a white field: the real picture is shown whole, as it is"
A.mark(t1, "ring", [KPL[0] + KPL[3] * 0.895, KPL[1] + KPL[4] * 0.885], word("x", 198.0), r=150, ry=100, until=word("women", 203.0) - 0.2)
say(t1, "Men: 1 X", word("men", 201.5), 90, 470, size=96, until=word("women", 203.0) - 0.1)
say(t1, "Women: 2", word("women", 203.0), 90, 470, size=96)


# ================================================================ U · THE NUMBERS: 100 men printed, 8 roll in saffron, then the camera finds Dalton's kind
def u_build(S, w):
    grid = S.piece("crowd", lambda d_, W_, H_: crowd(100, 20, 84, 0.62, dy=-90)(d_), (1920, 1080), variants=2, calm=True)
    S.land(grid, 0.0, 960, 540, sound=None)
    lit = [3, 17, 26, 44, 58, 63, 81, 95]
    hot = S.piece("lit", lambda d_, W_, H_: crowd(100, 20, 84, 0.62, lit=lit, dy=-90)(d_), (1920, 1080), variants=1, calm=True)
    S.ink_in(hot, w("eight"), 0.9, 960, 540)
    S.camera(w("dalton's", 215.0 - T0("E02-A4-84")) - 0.2, 2.2, 1.5, 960 + (44 % 20 - 9.5) * 84, 540 - 90 + (44 // 20 - 2) * 84 * 1.3 + 80)


u = A.motion(B(84, 85, 86, 87), "U_numbers", u_build, "100 men printed, 8 roll in, the camera drives into one (Sam's data-viz pick: icon crowd + zoom)", shotType="DAT")
say(u, "8 in 100 men · Birch 2012", word("eight") + 0.3, 960, 930, size=56, align="center", until=word("women", 213.0) - 0.2)
say(u, "Women: about 0.4%", word("women", 213.0), 960, 930, size=60, align="center", until=word("dalton's", 215.0) - 0.2)
say(u, "About 1 in 100: Dalton's kind", word("dalton's", 215.0), 960, 925, size=64, align="center")


# ================================================================ V · A DOZEN: twelve men, one lit; maybe it's you
def v_build(S, w):
    grid = S.piece("dozen", lambda d_, W_, H_: crowd(12, 4, 205, 1.05, dy=75)(d_), (1920, 1080), variants=2, calm=True)
    S.land(grid, w("men", 0), 960, 560)
    one = S.piece("one", lambda d_, W_, H_: man(d_, W_ / 2, 40, 1.05, SF), (120, 180), variants=2, calm=True)
    x0 = 960 - 1.5 * 205; y0 = 540 + 75 - 205 * 1.3 - 55 * 1.05                         # crowd()'s own row origin
    S.ink_in(one, w("differently"), 0.6, x0 + 2 * 205, y0 + 205 * 1.3 + 90 - 40 + 1.05 * 40 + 4)
    t = S.words("pick", "Pick a dozen", size=64, frame=True); S.land(t, w("dozen"), 960, 150)
    y = S.words("you", "Maybe it's you", size=64, frame=True); S.lift(t, w("you", 232.5 - T0("E02-A4-88")) - 0.4, 0.3); S.land(y, w("you", 232.5 - T0("E02-A4-88")), 960, 150)


v = A.motion(B(88, 89, 90, 91, 92), "V_dozen", v_build, "twelve men printed, one rolls in saffron: the odds made personal (Anton unit grid)", shotType="DAT")
say(v, "63%", word("differently") + 0.5, 1640, 420, size=120, align="center")
say(v, "odds one is", word("differently") + 0.7, 1640, 640, size=52, align="center", lines=["colour-blind"])

# ================================================================ W1 · DALTON'S FLOWER: his p. 30 on the paper, 'sky-blue by day' lit
W1 = A.page_full(B(93), "W1_page", "SRC-029", SRC + "dalton1798_p30.jpg", [1920, 2934], [700, 1800], [(0, 640)],
                 highlights=[([745, 598, 372, 50], word("flower") - 0.2)], ground=A.paper_ground(), themeId=THEME, groundInTheme=True,
                 groundClass="PAPER", groundClassWhy="the real page on the linocut paper: a document on its sheet",
                 shotTypeWhy="Dalton's own page on the paper, the flower's colour lit (Howtown lit phrase)",
                 callback={"of": "act 1 (Dalton 1798 p. 30)", "why": "the page where he wrote the flower looked sky-blue by day: the question this act ends on"})
W1["props"]["markColor"] = HL

# ================================================================ W2 · THE GERANIUM: the real pink zonal geranium in its own colours; the sky-blue he saw beside it
gf = crop16(SRC + "geranium_stang.jpg", 1.1, (0.5, 0.45), "geranium")
w2 = A.evidence(B(94, 95), "W2_geranium", "SRC-013", gf, "a real pink zonal geranium printed in its own colours, the sky-blue Dalton saw beside it (colour is the point)",
                colour=True, registered=SRC + "geranium_stang.jpg",
                callback={"of": "episode 1 / act 1 geranium", "why": "Dalton's own flower returns as the question this act ends on; it is the one flower of the story"})
sky = drawn("sky_card", lambda d_: (d_.rectangle((0, 0, 1920, 1080), fill=WH), d_.rounded_rectangle((60, 60, 520, 620), 18, fill=WH, outline=INK, width=12),
                                    d_.rectangle((110, 110, 470, 470), fill=rgb(INKS["dalton_sky"])), print_words(d_, "What Dalton", (110, 495), size=46), print_words(d_, "saw", (110, 548), size=46)))
sky_print = press("flat", sky)
SKY_CARD = "public/assets/sources/linocut/press/sky_card_print.png"
Image.open(os.path.join(LIB, sky_print)).convert("RGB").crop((40, 40, 540, 640)).save(os.path.join(LIB, SKY_CARD))
A.ov(w2).setdefault("stickers", []).append({"srcId": "SRC-167", "file": SKY_CARD, "size": [500, 600], "at": [1600, 470], "w": 380,
                                           "atSec": round(word("sky", 238.5) - w2["start"], 2), "shape": "solid", "edge": 0, "object": True})   # a printed swatch laid beside the photo, not the subject
A.need(w2, "VIS-060")
A.sound("roller", word("sky", 238.5))

# ================================================================ W3 · BLUE? (reverse print): the flower carved white-line, the question printed
w3 = A.plate(B(96), "W3_question", drawn("geranium_plate", geranium), "the geranium cut as a white-line print, the question held for the next act", mode="reverse", shotType="MEC", flags=("--quiet", "1080:300:1780:560"))
rsay(w3, "Sky blue,", word("pink", 243.5), 1420, 420, size=110, align="center", lines=["to him"])
w3["turn"] = True

# ---------------------------------------------------------------- joins: hard cuts; the reverse prints are the act's turns
# Sam, Gate 2 (7 Dec 2026): "Hold 2 s of silence" after the closing question before act 5
HOLD = 2.0
A.finish({}, len(ROWS), ACT_END)
A.shots[-1]["end"] = ACT_END = round(ACT_END + HOLD, 2)
A.shots[-1]["holdWhy"] = "Sam, Gate 2, 7 Dec 2026: 'Hold 2 s of silence' after the closing question"
audio = A.audio()
music = [{"id": "MUS-023", "at": 0.0, "until": ACT_END, "shots": "A-W3", "underVoiceDb": "pocket"},
         {"id": "MUS-010", "at": word("not", 144.5) - 0.3, "shots": "O", "note": "the act's turn: 'Not red. Green.'"}]
act = {**ACT_HEADER, "finish": {}, "episodeId": "WCL-E02-act04",
       "note": "Act 4 of WCL-E02 'The speck', rebuilt in linocut (LOK-039), 7 Dec 2026, session B. Gate 1 approved 7 Dec; narration NAR-013 04_page (Sam's takes).",
       "voice": {"id": "NAR-013", "file": "public/episodes/wcl-e02/04_page.mp3", "atSec": 0.0, "tailSec": round(ACT_END - VOICE_SEC, 2) if ACT_END > VOICE_SEC else 0.0, "fadeOutSec": 0.03},
       "music": music, "audio": audio, "beats": A.shots}
json.dump(act, open(OUT, "w"), indent=1, ensure_ascii=False)
print(len(A.shots), "shots,", sum(len(x["beats"]) for x in A.shots), "beats,", A.shots[-1]["end"], "s;", len(audio), "sounds ->", OUT)
