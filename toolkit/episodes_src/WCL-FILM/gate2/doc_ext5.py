# WCL-FILM documentary v5: shots 32-64 (2:22-5:13), exec'd inside doc_cut5.py after its helpers (Sam, 9 Dec 2026:
# "Complete the first 5 mins of the documentary"). Real archive first; perception reconstructions on real pictures;
# diagrams as riso prints; no AI.
KIT_MAP = T.SRC + "kitchin1794_full_3840.jpg"
KENDAL, MANC = (1616, 1254), (1837, 1798)
MAP_INK = (214, 120, 20)                   # deeper saffron: the pale highlighter disappears on this map's yellowed paper
ROUTE = [KENDAL, (1612, 1340), (1629, 1435), (1649, 1643), (1739, 1735), MANC]       # by Lancaster, Preston and Bolton


def _route_pts(n=120):
    p = np.array(ROUTE, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]


def map_route():
    """the 1794 map: the route from Kendal to Manchester draws itself in the highlighter, then the map pushes in and rings
    Manchester (through-line map; earlier rings stay)"""
    full = T.grade(Image.open(KIT_MAP).convert("RGB")); pts = _route_pts()
    t_draw0, t_draw1 = wt("two", 192.0) - CUT[43], wt("experts", 194.5) - CUT[43] + 0.3
    t_push0 = t_draw1 + 0.2; t_ring = wt("manchester", 196.0) - CUT[43]
    c0, c1 = np.array([1650.0, 1530.0]), np.array([1815.0, 1765.0])
    def f(t, d):
        u = ease((t - t_push0) / max(0.5, t_ring + 0.9 - t_push0)); sc = 1.55 + 0.75 * u; c = c0 + (c1 - c0) * u
        vw, vh = W / sc, H / sc; x0, y0 = c[0] - vw / 2, c[1] - vh / 2
        im = full.crop((int(x0), int(y0), int(x0 + vw), int(y0 + vh))).resize((W, H), Image.LANCZOS)
        S_ = lambda p: ((p[0] - x0) * sc, (p[1] - y0) * sc)
        m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
        k = int(len(pts) * ease((t - t_draw0) / (t_draw1 - t_draw0)))
        for i in range(0, max(0, k - 1), 2): dm.line([S_(pts[i]), S_(pts[i + 1])], fill=255, width=13)
        def ring(p, r_u, r=46):
            if r_u <= 0: return
            cx, cy = S_(p); R = r * sc
            q = [(cx + R * np.cos(a) * (1 + 0.04 * np.sin(3 * a)), cy + R * 0.8 * np.sin(a)) for a in np.linspace(-2.0, -2.0 + 2 * np.pi * 1.06 * r_u, 90)]
            dm.line(q, fill=255, width=12, joint="curve")
        ring(KENDAL, 1.0); ring(MANC, ease((t - t_ring) / 0.8), 58)
        mm = (np.asarray(m, float) / 255 * 0.92)[..., None]; a = np.asarray(im, float)
        return darken_bottom(Image.fromarray((a * (1 - mm) + a * (np.array(MAP_INK) / 255) * mm).clip(0, 255).astype(np.uint8)))
    return f, t_ring


def build_ext():
    S = T.SRC; E = S + "engr/"; PP = S + "paint/"
    # 32-37: the stockings
    doc_shot(32, S + "lonsdale1874_title.jpg", "JOHN DALTON", "LONSDALE, WORTHIES OF CUMBERLAND · 1874", 430, 0.8, wt("biography", 143.0), 1.05, "medium")   # v6 review: smaller, the title clear of the tab
    sh = T.cover(E + "met788230_boot_shoe_shop_1813.jpg", (190, 170, 2210, 1306)); shd = depth_of(sh)      # v6 review: no plate border; no wipe here
    run(33, "painting", lambda t, d: parallax(sh, shd, t, d, 34, 0, 1.04), move={"kind": "drift", "scale": [1, 1.04], "shift_px": [34, 0], "rot": 0}, src="A SHOP · ENGRAVING, 1813", scale="wide")
    s0, s1 = A(T.R_stockings("drab", 0.0)), A(T.R_stockings("drab", 1.0)); tdk = wt("dark", 153.0) - CUT[34] - 0.5
    run(34, "reconstruction", lambda t, d: push(blend(s0, s1, ease((t - tdk) / 0.6)), t, d, 1.04, (960, 500)), move=PUSH(1.04), src="RECONSTRUCTION", scale="medium"); cap(34, [700, 960, 1220, 1016])
    doc_shot(35, S + "lonsdale1874_p99.jpg", "They're as red as a cherry, John", "LONSDALE, WORTHIES OF CUMBERLAND · 1874", 1150, -0.8, wt("cherry", 156.5) - 0.6, 1.05, "close")
    stc = T.R_stockings("compare")
    run(36, "reconstruction", lambda t, d: push(stc, t, d, 1.03, (960, 470)), move=PUSH(1.03), src="RECONSTRUCTION", scale="wide", extra={"src_file": "stk"}); cap(36, [740, 960, 1180, 1016])
    sm = 164.55                                                                     # v6 review: no Zoffany (not Quaker); the two pairs close up
    split(37, sm, dict(kind="reconstruction", render=lambda t, d: cam(stc, 1.7 + 0.08 * ease(t / d), 1400, 520), move=PUSH(1.05), src="RECONSTRUCTION", scale="close", extra={"src_file": "stk"}),
          dict(kind="reconstruction", render=lambda t, d: cam(stc, 1.7 + 0.08 * ease(t / d), 520, 520), move=PUSH(1.05), src="RECONSTRUCTION", scale="detail", extra={"detail_of": "stk"}))
    for s_ in META["shots"][-2:]: s_["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": s_["dur"], "box": [560, 900, 1360, 990], "anim": "print"})
    # 38-42: not rare; the same names
    tg, t8 = wt("rare", 169.0) - CUT[38], wt("eight", 170.3) - CUT[38]
    run(38, "diagram", lambda t, d: T.R_grid8(ease((t - tg + 1.2) / 1.6), ease((t - t8) / 0.6)), src="RECONSTRUCTION · 8 IN 100", scale="wide"); cap(38, [500, 905, 1420, 955])
    run(39, "footage", dv(footage("4263.mp4", 0.0, CUT[40] - CUT[39]), 1.6), src="FOOTAGE · A LONDON STREET TODAY", scale="wide"); DV_AT.append(CUT[39] + 1.6)   # v6 review: red buses in frame, no jump
    wr = T.cover(S + "werner1821_reds_getty_ia.jpg", (420, 1150, 2420, 2275))
    run(40, "object", dv(lambda t, d: push(wr, t, d, 1.05, (960, 540)), 0.5, 1.0), move=PUSH(1.05), src="WERNER'S NOMENCLATURE OF COLOURS · 1821", scale="close", foley="page"); DV_AT.append(CUT[40] + 0.5)
    tw = [wt("grass", 184.2), wt("cherries", 185.0), wt("sky", 185.7)]
    run(41, "reconstruction", lambda t, d: T.R_names([ease((CUT[41] + t - a + 0.15) / 0.35) for a in tw]), src="RECONSTRUCTION", scale="wide"); cap(41, [560, 880, 1360, 920])
    dg = T.PORTRAIT(S + "wellcome_V0001449_dalton_etching_glass.jpg", (300, 450, 2050, 2450), "", "", "", h=1000, x=960)
    run(42, "portrait", lambda t, d: push(T.anim_bend(dg, T.GLASS_ARM, T.GLASS_PIVOT, -4.5 * ease((t - 0.4) / (d - 0.8)), 560, 780), t, d, 1.05, (960, 420)), move=PUSH(1.05), src="ETCHING · JOHN DALTON · WELLCOME COLLECTION", scale="medium")
    # 43-46: to the experts
    mf, t_ring = map_route()
    run(43, "map", mf, [(lower3("Manchester", "31 OCTOBER 1794"), t_ring + 0.2, CUT[44] - CUT[43] - 0.35, "lower_third", "Manchester 31 October 1794", [110, 832, 900, 960])],
        {"kind": "push", "scale": [1.0, 1.48], "shift_px": [0, 0], "rot": 0}, "KITCHIN, MAP OF NORTHERN ENGLAND · 1794", "wide", foley="paper")
    ri = T.cover(E + "met398722_surrey_institution_1809.jpg", (130, 560, 2270, 1764)); rid = depth_of(ri)
    sl44 = wt("lit", 203.3) - 0.3                                                   # v6 detail: the audience, on "the Lit and Phil"
    rv = lambda im, t: Image.fromarray((np.asarray(im, float) * (0.05 + 0.95 * ease(t / 1.1))).astype(np.uint8))   # lights come up
    LEC = "A LECTURE OF THE PERIOD · SURREY INSTITUTION, LONDON, 1809"               # v6 review: a stand-in, labelled as one; no Lit & Phil lower third
    split(44, sl44, dict(kind="painting", render=lambda t, d: rv(parallax(ri, rid, t, d, 26, 0, 1.03), t),
                         move={"kind": "reveal", "scale": [1, 1.03], "shift_px": [26, 0], "rot": 0}, src=LEC, scale="wide", extra={"src_file": "surrey"}),
          dict(kind="painting", render=lambda t, d: cam(ri, 2.2 + 0.1 * ease(t / d), 760, 760), move=PUSH(1.05), src=LEC, scale="detail", extra={"detail_of": "surrey"}))
    doc_shot(45, S + "dalton1798_p28.jpg", "Vision of Colours", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1150, -0.6, wt("eyes", 208.5) - 0.4, 1.05, "medium")
    wg = T.cover(S + "werner1821_greens_getty_ia.jpg", (790, 1975, 2610, 2999))      # v6 review: a period colour list, not a modern love letter
    run(46, "object", lambda t, d: Image.fromarray((np.asarray(push(wg, t, d, 1.06, (960, 600)), float) * TOPDARK).astype(np.uint8)), move=PUSH(1.06), src="WERNER'S NOMENCLATURE OF COLOURS · 1821 · GREENS", scale="close", foley="page")
    # 47-52: his examples
    tl, tx = wt("laurel", 218.5) - CUT[47], wt("wax", 221.5) - CUT[47]
    run(47, "reconstruction", lambda t, d: T.R_leafwax(1.0, ease((t - tx + 0.6) / 0.5)), src="RECONSTRUCTION", scale="wide"); cap(47, [520, 960, 1400, 1016])
    wx = T.OBJECT(T._rgba(T.WAX, 760), "")
    run(48, "object", lambda t, d: push(wx, t, d, 1.05, (960, 540)), move=PUSH(1.05), src="PHOTOGRAPH · RED SEALING WAX", scale="close")
    lw0, lw1 = A(T.R_leafwax(1, 1, 0.0, "HIS EXAMPLE: A LEAF AND RED SEALING WAX")), A(T.word_under(T.R_leafwax(1, 1, 1.0, "HIS EXAMPLE: A LEAF AND RED SEALING WAX"), "to him, a match", 960, 830, 56)); thm = wt("him", 229.5) - CUT[49] - 0.2
    run(49, "reconstruction", lambda t, d: blend(lw0, lw1, ease((t - thm) / 0.7)), src="RECONSTRUCTION", scale="medium"); cap(49, [600, 960, 1320, 1016])
    pr = T.cover(S + "prism_evies.jpg"); prd = depth_of(pr)
    sb = 234.4                                                                      # v6 detail: the band, on "throws colours on a wall"
    split(50, sb, dict(kind="object", render=lambda t, d: parallax(pr, prd, t, d, 24, 0, 1.04), move={"kind": "push", "scale": [1, 1.04], "shift_px": [24, 0], "rot": 0}, src="PHOTOGRAPH · A PRISM", scale="medium", extra={"src_file": "prism"}),
          dict(kind="object", render=dv(lambda t, d: cam(pr, 2.0 + 0.08 * ease(t / d), 760, 800), 0.4), move=PUSH(1.04), src="PHOTOGRAPH · A PRISM", scale="detail", extra={"detail_of": "prism"})); DV_AT.append(sb + 0.4)
    doc_shot(51, S + "dalton1798_p31.jpg", "little more than a shade, or defect of light", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1250, 0.6, wt("shade", 240.0) - 0.5, 1.05, "close")
    sp0, sp1 = A(T.R_spectrum(0.0)), A(T.R_spectrum(1.0))
    run(52, "reconstruction", lambda t, d: blend(sp0, sp1, ease((t - 0.2) / 0.8)), src="RECONSTRUCTION", scale="wide"); cap(52, [520, 880, 1400, 920])
    # 53-58: the explanation
    eysrc = T.grade(Image.open(E + "wellcome_V0008056EB_eye_seven_figures.jpg").convert("RGB"))
    EYE_SRC, EYE_R = (1437.0, 834.0), 145.6                                         # the plate's eyeball (source px)
    def f53(t, d):                                                                  # v6 match cut: ends with the eyeball at (900,500), r 290 = R_eye
        k = (290 / EYE_R) / (1.08 - 0.08 * ease(t / d)); x0 = EYE_SRC[0] - 900 / k; y0 = EYE_SRC[1] - 500 / k
        return eysrc.crop((int(x0), int(y0), int(x0 + W / k), int(y0 + H / k))).resize((W, H), Image.LANCZOS)
    run(53, "painting", f53, move={"kind": "push", "scale": [1, 1.08], "shift_px": [0, 0], "rot": 0}, src="ENGRAVING · THE EYE, 1800s · WELLCOME COLLECTION", scale="medium", foley="page")
    tfl, tjl = wt("fluids", 250.3) - CUT[54], wt("jelly", 252.5) - CUT[54]
    run(54, "diagram", lambda t, d: T.R_eye(ease((t - tfl + 0.6) / 0.8), ease((t - tjl) / 0.7), 0.0), src="RECONSTRUCTION · THE EYE", scale="wide"); cap(54, [600, 980, 1320, 1020])
    ttn = wt("tinted", 259.8) - CUT[55]
    run(55, "diagram", lambda t, d: T.R_eye(1.0, 0.0, ease((t - ttn + 0.1) / 0.6), close=True), src="RECONSTRUCTION · THE EYE", scale="close"); cap(55, [600, 980, 1320, 1020])
    doc_shot(56, S + "dalton1798_p43.jpg", "probably some modification of blue", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1250, -0.6, wt("modification", 261.5) - 0.5, 1.05, "close")
    tgl = wt("glass", 268.5) - CUT[57]
    run(57, "reconstruction", lambda t, d: T.R_blueglass(np.clip((t - tgl + 1.6) / 2.8, 0, 1)), src="RECONSTRUCTION · THROUGH BLUE GLASS", scale="wide"); cap(57, [560, 960, 1360, 1016])
    tdl = wt("duller", 275.5) - CUT[58]
    run(58, "reconstruction", lambda t, d: T.R_blueglass(np.clip((t - tdl + 0.6) / 0.9, 0, 1), close=True, lab=np.clip((t - tdl + 0.6) / 0.9, 0, 1)), src="RECONSTRUCTION · THROUGH BLUE GLASS", scale="close"); cap(58, [560, 960, 1360, 1016])
    # 59-64: the wish, the question, Newton
    ds = T.PORTRAIT(S + "dalton_stephenson1842_litphil_wellcome.jpg", (80, 120, 1180, 1350), "", "", "", h=1000, x=960)
    jr = T.R_jar3(); s59 = CUT[60] - 2.42                                 # v6 review: shorter portrait; the jar returns on "asks for his eyes"
    split(59, s59, dict(kind="portrait", render=lambda t, d: cam(ds, 1.12, 960, 483 + 112 * ease(t / d)), move={"kind": "tilt", "scale": [1.12, 1.12], "shift_px": [0, 112], "rot": 0}, src="ENGRAVING · J. STEPHENSON, 1842", scale="medium"),
          dict(kind="reconstruction", render=lambda t, d: push(jr, t, d, 1.04, (960, 560)), move=PUSH(1.04), src="RECONSTRUCTION", scale="medium"))
    META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": META["shots"][-1]["dur"], "box": [560, 900, 1360, 1012], "anim": "print"})
    hl = ["\u201chis strongly expressed wish\u201d"]; htw = [max(CUT[60] + 0.12, x - 0.08) for x in words_at(hl[0], CUT[60] + 0.1)]; hlast = max(htw) + 0.3
    def f60(t, d):
        ta = CUT[60] + t; out = 1 - ease((t - (d - 0.2)) / 0.2) if t > d - 0.2 else 1.0
        return T.QUOTE_WORDS(hl, [ease((ta - x) / 0.3) * out for x in htw], attrib="WILLIAM HENRY, HIS BIOGRAPHER \u00b7 1854", size=84, font="fell_i", attrib_u=ease((ta - hlast) / 0.4) * out)
    run(60, "quote_card", f60)
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "his strongly expressed wish William Henry his biographer 1854", "t_in": hlast - CUT[60], "t_out": CUT[61] - CUT[60] - 0.2, "box": [300, 380, 1620, 720], "anim": "words", "spoken": True})
    allp = A(T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": 1, "q5": 1}))
    s61 = wt("not", 291.0) - 0.25; nl = ["Not colour names.", "Not paint."]         # v6 review: the words get a picture of their own
    ntw = [max(s61 + 0.1, x - 0.08) for x in words_at(" ".join(nl), s61)]; nlast = max(ntw) + 0.3
    def f61b(t, d):
        ta = s61 + t; out = 1 - ease((t - (d - 0.2)) / 0.2) if t > d - 0.2 else 1.0
        return T.QUOTE_WORDS(nl, [ease((ta - x) / 0.3) * out for x in ntw], size=96)
    split(61, s61, dict(kind="diagram", render=lambda t, d: push(Image.fromarray(allp.astype(np.uint8)), t, d, 1.03, (960, 500)), move=PUSH(1.03), src="RECONSTRUCTION · THE SUSPECTS", scale="wide"),
          dict(kind="quote_card", render=f61b))
    META["shots"][-2]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": META["shots"][-2]["dur"], "box": [160, 730, 1760, 812], "anim": "print"})
    META["shots"][-1]["text"].append({"kind": "quote_card", "text": "Not colour names. Not paint.", "t_in": nlast - s61, "t_out": META["shots"][-1]["dur"] - 0.2, "box": [300, 380, 1620, 720], "anim": "words", "spoken": True})
    onlyf = A(T.R_path({"flower": 1})); tfs = wt("first", 297.5) - CUT[62]
    def f62(t, d):
        u = ease((t - tfs) / 0.8); return blend(allp, allp * 0.4 + onlyf * 0.6, u)      # v6 review: no push; the others dim
    run(62, "diagram", f62, src="RECONSTRUCTION · THE SUSPECTS", scale="wide"); cap(62, [160, 730, 1760, 812])
    nx = T.cover(E + "wellcome_V0004278_newton_optical_experiments.jpg", (150, 167, 2238, 1341)); nxd = depth_of(nx)      # v6 review: no plate margins
    run(63, "painting", lambda t, d: parallax(T.anim_beam(nx, t), nxd, t, d, -26, 0, 1.04), move={"kind": "drift", "scale": [1, 1.04], "shift_px": [26, 0], "rot": 0}, src="NEWTON'S OPTICAL EXPERIMENTS · ENGRAVING · WELLCOME COLLECTION", scale="wide")
    nw = T.cover(PP + "wellcome_thornhill_newton_oil.jpg", (330, 300, 2070, 2400), (0.5, 0.32))
    tn = wt("isaac", 309.5) - CUT[64]
    run(64, "portrait", lambda t, d: push(nw, t, d, 1.07, (960, 400), land=tn + 0.6),
        [(lower3("Isaac Newton", "1643 – 1727"), tn + 0.2, CUT[65] - CUT[64] - 0.35, "lower_third", "Isaac Newton 1643 – 1727", [110, 832, 900, 960])],
        PUSH(1.07), "OIL PAINTING · AFTER J. THORNHILL · WELLCOME COLLECTION", "medium")
