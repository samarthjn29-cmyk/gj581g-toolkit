# WCL-FILM documentary v5: shots 32-64 (2:22-5:13), exec'd inside doc_cut5.py after its helpers (Sam, 9 Dec 2026:
# "Complete the first 5 mins of the documentary"). Real archive first; perception reconstructions on real pictures;
# diagrams as riso prints; no AI.
KIT_MAP = T.SRC + "kitchin1794_full_3840.jpg"
KENDAL, MANC = (1616, 1254), (1837, 1798)
MAP_INK = (38, 70, 160)                    # v7: cobalt, the film's marking colour (was a deeper saffron)
ROUTE = [KENDAL, (1612, 1340), (1629, 1435), (1649, 1643), (1739, 1735), MANC]       # by Lancaster, Preston and Bolton


def _route_pts(n=120):
    p = np.array(ROUTE, float); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; s = np.linspace(0, d[-1], n)
    return np.c_[np.interp(s, d, p[:, 0]), np.interp(s, d, p[:, 1])]


_FACE = None


def _face():
    global _FACE
    if _FACE is None:                                                               # Dalton's face, Worthington after Allen, 1814
        f = Image.open(T.SRC + "engr/wellcome_V0006489_dalton_worthington_after_allen_1814.jpg").convert("RGB").crop((509, 400, 949, 840)).resize((112, 112), Image.LANCZOS)
        f = T.grade(f); m = Image.new("L", (112, 112), 0); ImageDraw.Draw(m).ellipse((0, 0, 111, 111), fill=255); f.putalpha(m); _FACE = f
    return _FACE


def _pin(im, p, stamp, u, side=(-70, -120)):
    """a portrait chip pinned to a place: a cream ring, the face, a short stem to the point; a year stamp beside it.
    The chip hangs below the point when the point is near the top of the frame (never cut by the edge)"""
    if u <= 0: return im
    L = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = p
    dx, dy = side; dy = -dy if y + dy < 190 else dy; cx, cy = x + dx, y + dy
    d.line((cx, cy, x, y), fill=T.CREAM + (255,), width=4); d.ellipse((x - 7, y - 7, x + 7, y + 7), fill=T.CREAM + (255,))
    d.ellipse((cx - 62, cy - 62, cx + 62, cy + 62), fill=T.CREAM + (255,)); L.paste(_face(), (int(cx - 56), int(cy - 56)), _face())
    if stamp:
        f = T.F("mono", 30); w_ = d.textlength(stamp, font=f)
        d.rounded_rectangle((cx + 72, cy - 22, cx + 72 + w_ + 24, cy + 22), radius=6, fill=(16, 14, 12, 220)); d.text((cx + 84, cy - 17), stamp, font=f, fill=T.CREAM + (255,))
    L.putalpha(L.split()[-1].point(lambda v: int(v * u))); return Image.alpha_composite(im, L)


def _chip(im, p, name, u, sc):
    L = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(L); x, y = p; f = T.F("mono", 24); w_ = d.textlength(name, font=f)
    d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(16, 14, 12, 230)); d.rounded_rectangle((x + 14, y - 18, x + 14 + w_ + 18, y + 18), radius=5, fill=(16, 14, 12, 215))
    d.text((x + 23, y - 13), name, font=f, fill=T.CREAM + (255,)); L.putalpha(L.split()[-1].point(lambda v: int(v * u))); return Image.alpha_composite(im, L)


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
        out = darken_bottom(Image.fromarray((a * (1 - mm) + a * (np.array(MAP_INK) / 255) * mm).clip(0, 255).astype(np.uint8))).convert("RGBA")
        # v7 (channels' maps carry more): a portrait chip pinned to each of Dalton's places, place chips as the route passes
        fr = k / len(pts)
        for name, p, at in (("LANCASTER", ROUTE[2], 0.30), ("PRESTON", ROUTE[3], 0.55), ("BOLTON", ROUTE[4], 0.80)):
            if fr >= at: out = _chip(out, S_(p), name, 1.0, sc)
        out = _pin(out, S_(KENDAL), "/1792", ease((t - 0.3) / 0.5))
        out = _pin(out, S_(MANC), "", ease((t - t_ring - 0.2) / 0.5), side=(110, -110))
        return out.convert("RGB")
    return f, t_ring


def build_ext():
    S = T.SRC; E = S + "engr/"; PP = S + "paint/"
    # 32-37: the stockings
    doc_shot(32, S + "lonsdale1874_title.jpg", "JOHN DALTON", "LONSDALE, WORTHIES OF CUMBERLAND · 1874", 430, 0.8, wt("biography", 143.0), 1.05, "medium")   # v6 review: smaller, the title clear of the tab
    sh = T.cover(E + "met788230_boot_shoe_shop_1813.jpg", (190, 170, 2210, 1306)); shd = depth_of(sh)      # v6 review: no plate border; no wipe here
    run(33, "painting", lambda t, d: parallax(sh, shd, t, d, 34, 0, 1.04), move={"kind": "drift", "scale": [1, 1.04], "shift_px": [34, 0], "rot": 0}, src="A SHOP · ENGRAVING, 1813", scale="wide")
    # v7: 34-37 are one held build (the channels hold a ground 10-35 s, adding a thing every 2-5 s): John's view first
    # (Dalton vision), the wipe back to true red on "opens", the 1812 cherry on "cherry", both sons' view again, then the
    # pair split down the middle: his mother's red and the sons' olive (Sam, 9 Dec 2026: "Do 4,5,6,8 and 9 too")
    c0 = CUT[34]; TB = {"dv0": wt("opens", 154.5) - c0, "cherry": wt("cherry", 157.0) - c0 - 0.3, "dv1": wt("both", 159.0) - c0, "split": wt("pair", 163.3) - c0}
    def tlayer(txt, font, x, y):
        return layer(lambda L: ImageDraw.Draw(L).text((x, y), txt, font=font, fill=T.CREAM + (255,), anchor="mm"))
    qw = ["\u201cThey\u2019re", "as", "red", "as", "a", "cherry,", "John.\u201d"]; qt = words_at(" ".join(qw), 156.0)
    fq = T.F("fell_i", 58); dq = ImageDraw.Draw(Image.new("L", (10, 10))); xs_, x_ = [], 960 - dq.textlength(" ".join(qw), font=fq) / 2
    for w_ in qw: xs_.append(x_); x_ += dq.textlength(w_ + " ", font=fq)
    QL = [(layer(lambda L, w_=w_, x0=x0: ImageDraw.Draw(L).text((x0, 860), w_, font=fq, fill=T.CREAM + (255,), anchor="lm")), tq - c0 - 0.08) for w_, x0, tq in zip(qw, xs_, qt)]
    q_end = TB["dv1"] - 0.1
    LABS = [(tlayer("to John: a sensible dark colour", T.F("serif_i", 52), 760, 860), wt("dark", 153.0) - c0 - 0.3, TB["dv0"] - 0.1),
            (tlayer("HIS MOTHER \u00b7 AS TOLD BY LONSDALE, 1874", T.F("mono", 24), 960, 930), max(qt) - c0 + 0.3, q_end),
            (tlayer("to John and Jonathan", T.F("serif_i", 50), 420, 860), TB["split"] + 0.4, 99),
            (tlayer("to his mother", T.F("serif_i", 50), 1300, 860), wt("mother", 164.5) - c0 - 0.1, 99)]
    def fsb(t, d):
        im = T.STOCK_BUILD(t, TB)
        for L, a_, b_ in LABS: im = over(im, L, min(ease((t - a_) / 0.35), 1 - ease((t - b_) / 0.3)))
        for L, a_ in QL: im = over(im, L, min(ease((t - a_) / 0.3), 1 - ease((t - q_end) / 0.3)))
        return push(im, t, d, 1.05, (900, 520))
    FOLEY_AT.append((c0 + TB["cherry"] + 0.45, "paper_sheet_v2", -20))            # v7: the cherry lands
    run_seg(34, CUT[34], CUT[38], "reconstruction", fsb, move=PUSH(1.05), src="RECONSTRUCTION · PERIOD STOCKINGS, AN 1812 CHERRY", scale="medium", extra={"keep_tab": True, "build": sorted(TB.values())})
    META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": CUT[38] - CUT[34], "box": [200, 820, 1720, 960], "anim": "print"})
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
    _d0, _d1 = wt("two", 192.0), wt("experts", 194.5) + 0.3                          # v7: a soft paper tap as each place chip lands
    for at in (0.30, 0.55, 0.80): FOLEY_AT.append((_d0 + at * (_d1 - _d0), "paper_handle_v2", -24))
    run(43, "map", mf, [(lower3("Manchester", "31 OCTOBER 1794"), t_ring + 0.2, CUT[44] - CUT[43] - 0.35, "lower_third", "Manchester 31 October 1794", [110, 832, 900, 960])],
        {"kind": "push", "scale": [1.0, 1.48], "shift_px": [0, 0], "rot": 0}, "KITCHIN, MAP OF NORTHERN ENGLAND · 1794", "wide", foley="paper")
    ri = T.cover(E + "wellcome_V0018951_king_street_manchester_ralston1823.jpg", (40, 120, 2300, 1391)); rid = depth_of(ri)
    sl44 = wt("lit", 203.3) - 0.3                                                   # v7: Manchester itself (the 1823 King Street of
    rv = lambda im, t: Image.fromarray((np.asarray(im, float) * (0.05 + 0.95 * ease(t / 1.1))).astype(np.uint8))   # Dr White, a founder), lights up
    LEC = "PERIOD SCENE · KING STREET, MANCHESTER · J. RALSTON, 1823"
    split(44, sl44, dict(kind="painting", render=lambda t, d: rv(parallax(ri, rid, t, d, 26, 0, 1.03), t),
                         move={"kind": "reveal", "scale": [1, 1.03], "shift_px": [26, 0], "rot": 0}, src=LEC, scale="wide", extra={"src_file": "kingst"}),
          dict(kind="painting", render=lambda t, d: cam(ri, 2.0 + 0.1 * ease(t / d), 1071, 810), move=PUSH(1.05), src=LEC, scale="detail", extra={"detail_of": "kingst"}))
    doc_shot(45, S + "dalton1798_p28.jpg", "Vision of Colours", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1150, -0.6, wt("eyes", 208.5) - 0.4, 1.05, "medium")
    wg = T.cover(S + "werner1821_greens_getty_ia.jpg", (790, 1975, 2610, 2999))      # v6 review: a period colour list, not a modern love letter
    tdark = lambda im: Image.fromarray((np.asarray(im, float) * TOPDARK).astype(np.uint8))
    WER = "WERNER'S NOMENCLATURE OF COLOURS · 1821"
    # v7: a burst on "one by one" (the channels' rare rhythmic punctuation: ~8 cuts at ~0.14 s), through Werner's four plates
    BW = [("reds", (260, 1000, 1160, 1506)), ("blues", (885, 800, 1785, 1306)), ("yellows", (442, 870, 1342, 1376)), ("greens", (919, 900, 1819, 1406)),
          ("reds", (260, 1900, 1160, 2406)), ("blues", (885, 1700, 1785, 2206)), ("yellows", (442, 1700, 1342, 2206)), ("greens", (919, 1950, 1819, 2456))]
    bur = [tdark(T.cover(S + f"werner1821_{p}_getty_ia.jpg", b)) for p, b in BW]
    n46 = int(round((CUT[47] - CUT[46]) * FPS)); sb0, sb1 = 212.85, 214.0; nb0 = int(round((sb0 - CUT[46]) * FPS)); nb = int(round((sb1 - sb0) * FPS))
    run_seg(46, CUT[46], sb0, "object", lambda t, d: tdark(push(wg, t, d, 1.05, (960, 600))), move=PUSH(1.05), src=WER + " · GREENS", scale="medium", foley="page", n=nb0)
    run_seg(46, sb0, sb1, "burst", lambda t, d: bur[min(len(bur) - 1, int(t / (sb1 - sb0) * len(bur)))], src=WER, scale="close", n=nb, extra={"burst": True})
    wex = T.cover(S + "werner1821_greens_getty_ia.jpg", (1200, 1980, 2480, 2700))     # "examples anyone can check": his animal, plant, mineral
    run_seg(46, sb1, CUT[47], "object", lambda t, d: tdark(push(wex, t, d, 1.05, (900, 540))), move=PUSH(1.05), src=WER + " · GREENS", scale="close", n=n46 - nb0 - nb)
    # 47-52: his examples
    tl, tx = wt("laurel", 218.5) - CUT[47], wt("wax", 221.5) - CUT[47]
    run(47, "reconstruction", lambda t, d: T.R_leafwax(1.0, ease((t - tx + 0.6) / 0.5)), src="RECONSTRUCTION", scale="wide", extra={"keep_tab": True}); cap(47, [520, 960, 1400, 1016])
    wx = T.OBJECT(T._rgba(T.WAX, 760), "")
    run(48, "object", lambda t, d: push(wx, t, d, 1.05, (960, 540)), move=PUSH(1.05), src="PHOTOGRAPH · RED SEALING WAX", scale="close")
    lw0, lw1 = A(T.R_leafwax(1, 1, 0.0, "HIS EXAMPLE: A LEAF AND RED SEALING WAX")), A(T.word_under(T.R_leafwax(1, 1, 1.0, "HIS EXAMPLE: A LEAF AND RED SEALING WAX"), "to him, a match", 960, 830, 56)); thm = wt("him", 229.5) - CUT[49] - 0.2
    run(49, "reconstruction", lambda t, d: blend(lw0, lw1, ease((t - thm) / 0.7)), src="RECONSTRUCTION", scale="medium", extra={"keep_tab": True}); cap(49, [600, 960, 1320, 1016])
    pr = T.cover(S + "prism_evies.jpg"); prd = depth_of(pr)
    sb = 234.4                                                                      # v6 detail: the band, on "throws colours on a wall"
    split(50, sb, dict(kind="object", render=lambda t, d: parallax(pr, prd, t, d, 24, 0, 1.04), move={"kind": "push", "scale": [1, 1.04], "shift_px": [24, 0], "rot": 0}, src="PHOTOGRAPH · A PRISM", scale="medium", extra={"src_file": "prism"}),
          dict(kind="object", render=dv(lambda t, d: cam(pr, 2.0 + 0.08 * ease(t / d), 760, 800), 0.4), move=PUSH(1.04), src="PHOTOGRAPH · A PRISM", scale="detail", extra={"detail_of": "prism"})); DV_AT.append(sb + 0.4)
    # v7: the real page, then the same words rebuilt clean on the same ground (channels: the source, then the rebuild)
    pg = doc_shot(51, S + "dalton1798_p31.jpg", "little more than a shade, or defect of light", "", 1250, 0.6, wt("shade", 240.0) - 0.5, 1.05, "close", go=False)
    sp0, sp1 = A(T.R_spectrum(0.0)), A(T.R_spectrum(1.0)); trb = CUT[52] - CUT[51] - 0.5
    def f51(t, d):
        if t < trb: return pg(t, d)
        u = ease((t - trb) / 0.7); p = A(pg(trb, d)); p = A(Image.fromarray(p.astype(np.uint8)).filter(ImageFilter.GaussianBlur(float(6 * u)))) * (1 - 0.7 * u)
        sp = sp0 + (sp1 - sp0) * ease((t - trb - 0.9) / 0.8)
        return Image.fromarray((p * (1 - u) + sp * u).clip(0, 255).astype(np.uint8))
    run_seg(51, CUT[51], CUT[53], "reconstruction", f51, move=PUSH(1.05), src="DALTON'S FIRST PAPER, 1798 · ITS SPECTRUM REBUILT", scale="medium", foley="page", extra={"keep_tab": True, "build": [CUT[52] - CUT[51] - 3.0, trb]})
    META["shots"][-1]["page"] = "dalton1798_p31.jpg"; META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": trb, "t_out": CUT[53] - CUT[51], "box": [520, 880, 1400, 920], "anim": "print"})
    # 53-58: the explanation
    # v7: the suspects board returns (channels' running list), Dalton's suspect ringed: the fluid
    brd0 = A(T.R_path({"flower": 1, "light": 1, "fluid": 1, "q4": 1, "q5": 1})); brd1 = brd0 * 0.68 + A(T.R_path({"fluid": 1})) * 0.32       # v8 (D20): the others dim, never to grey
    def f53(t, d):
        u = ease((t - 0.4) / 0.7); im = Image.fromarray((brd0 + (brd1 - brd0) * u).astype(np.uint8)); dr = ImageDraw.Draw(im)
        r_ = ease((t - 0.9) / 0.9)
        if r_ > 0:
            ex, ey = T.PATH_XY["eye"]; pts_ = [(ex + 235 * np.cos(a_), ey + 215 * np.sin(a_)) for a_ in np.linspace(-2.2, -2.2 + 2 * np.pi * 1.04 * r_, 80)]
            dr.line(pts_, fill=(255, 226, 0), width=9, joint="curve")
        if t > 1.6:
            f_ = T.F("mono", 28); tx = "DALTON'S SUSPECT, 1794"; tw_ = dr.textlength(tx, font=f_); ex, ey = T.PATH_XY["eye"]
            al = int(255 * ease((t - 1.6) / 0.4)); L = Image.new("RGBA", (W, H), (0, 0, 0, 0)); dl_ = ImageDraw.Draw(L)
            dl_.rounded_rectangle((ex - tw_ / 2 - 14, ey - 290, ex + tw_ / 2 + 14, ey - 246), radius=6, fill=(242, 234, 216, al)); dl_.text((ex - tw_ / 2, ey - 284), tx, font=f_, fill=(40, 34, 30, al))
            im = Image.alpha_composite(im.convert("RGBA"), L).convert("RGB")
        return push(im, t, d, 1.06, (1090, 470))
    FOLEY_AT.append((CUT[53] + 0.9, "pen_stroke_v1", -20))                         # v7: the suspect is ringed
    run(53, "diagram", f53, move=PUSH(1.06), src="RECONSTRUCTION · THE SUSPECTS", scale="medium"); cap(53, [160, 730, 1760, 812])
    tfl, tjl = wt("fluids", 250.3) - CUT[54], wt("jelly", 252.5) - CUT[54]
    run(54, "diagram", lambda t, d: T.R_eye(ease((t - tfl + 0.6) / 0.8), ease((t - tjl) / 0.7), 0.0), src="RECONSTRUCTION · THE EYE", scale="wide"); cap(54, [600, 980, 1320, 1020])
    ttn = wt("tinted", 259.8) - CUT[55]
    run(55, "diagram", lambda t, d: T.R_eye(1.0, 0.0, ease((t - ttn + 0.1) / 0.6), close=True), src="RECONSTRUCTION · THE EYE", scale="close"); cap(55, [600, 980, 1320, 1020])
    doc_shot(56, S + "dalton1798_p43.jpg", "probably some modification of blue", "DALTON'S FIRST PAPER · MANCHESTER, 1798", 1250, -0.6, wt("modification", 261.5) - 0.5, 1.05, "close")
    tgl = wt("glass", 268.5) - CUT[57]
    run(57, "reconstruction", lambda t, d: T.R_blueglass(np.clip((t - tgl + 1.6) / 2.8, 0, 1)), src="RECONSTRUCTION · THROUGH BLUE GLASS", scale="wide", extra={"keep_tab": True}); cap(57, [560, 960, 1360, 1016])
    tdl = wt("duller", 275.5) - CUT[58]
    run(58, "reconstruction", lambda t, d: T.R_blueglass(np.clip((t - tdl + 0.6) / 0.9, 0, 1), close=True, lab=np.clip((t - tdl + 0.6) / 0.9, 0, 1)), src="RECONSTRUCTION · THROUGH BLUE GLASS", scale="close", extra={"keep_tab": True}); cap(58, [560, 960, 1360, 1016])
    # 59-64: the wish, the question, Newton
    ds = T.PORTRAIT(S + "dalton_stephenson1842_litphil_wellcome.jpg", (80, 120, 1180, 1350), "", "", "", h=1000, x=960)
    jr = capt(cam(warmpool(T.R_jar3(dry=True, caption=False), cy=880, r=300), 2.6, 960, 840), "HIS EYES, TO BE EXAMINED AFTER HE DIES", y=930); s59 = CUT[60] - 2.42                                 # v6 review: shorter portrait; the jar returns on "asks for his eyes"
    split(59, s59, dict(kind="portrait", render=lambda t, d: cam(ds, 1.12, 960, 483 + 112 * ease(t / d)), move={"kind": "tilt", "scale": [1.12, 1.12], "shift_px": [0, 112], "rot": 0}, src="ENGRAVING · J. STEPHENSON, 1842", scale="medium"),
          dict(kind="reconstruction", render=lambda t, d: push(jr, t, d, 1.04, (960, 560)), move=PUSH(1.04), src="RECONSTRUCTION", scale="medium", extra={"keep_tab": True}))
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
    bc61 = Image.fromarray(allp.astype(np.uint8)).crop((0, 230, W, 830)).resize((int(W * 0.78), int(600 * 0.78)), Image.LANCZOS)   # v9 review: the board, smaller, below the words
    mk61 = Image.new("L", bc61.size, 0); ImageDraw.Draw(mk61).rectangle((60, 40, bc61.width - 60, bc61.height - 40), fill=255); mk61 = mk61.filter(ImageFilter.GaussianBlur(40))
    b61 = T._ground().convert("RGB"); b61.paste(bc61, ((W - bc61.width) // 2, 600), mk61)   # v9 review: the board slides down, below the words (top rows are plain ground)
    low61 = lambda t, d: cam(b61, 1.0 + 0.05 * ease(t / d), 960, 560)
    split(61, s61, dict(kind="diagram", render=lambda t, d: cam(Image.fromarray(allp.astype(np.uint8)), 1.45, 760 + 420 * ease(t / d), 520), move={"kind": "pan", "scale": [1.45, 1.45], "shift_px": [420, 0], "rot": 0}, src="RECONSTRUCTION · THE SUSPECTS", scale="wide"),   # v8 (D19): along the board, not the whole board again
          dict(kind="diagram", render=lambda t, d: Image.fromarray(np.maximum(A(f61b(t, d)), A(low61(t, d)) * 0.8).astype(np.uint8)),
               move=MOVE_V["drift"], src="RECONSTRUCTION · THE SUSPECTS", extra={"keep_tab": True}))        # v8 (D21): the words on the dimmed board, not a bare card
    META["shots"][-2]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": META["shots"][-2]["dur"], "box": [160, 730, 1760, 812], "anim": "print"})
    META["shots"][-1]["text"].append({"kind": "print_label", "text": "caption", "t_in": 0, "t_out": META["shots"][-1]["dur"], "box": [600, 980, 1320, 1020], "anim": "print"})
    META["shots"][-1]["text"].append({"kind": "pull_quote", "text": "Not colour names. Not paint.", "t_in": nlast - s61, "t_out": META["shots"][-1]["dur"] - 0.2, "box": [300, 380, 1620, 720], "anim": "words", "spoken": True})
    onlyf = A(T.R_path({"flower": 1})); tfs = wt("first", 297.5) - CUT[62]
    def f62(t, d):
        u = ease((t - tfs) / 0.8); return warmpool(blend(allp, allp * 0.66 + onlyf * 0.34, u), 560, 470, 230, 0.7 * u)   # v8 (D20): light gathers on the flower as it is singled out      # v6 review: no push; the others dim
    run(62, "diagram", f62, src="RECONSTRUCTION · THE SUSPECTS", scale="wide", extra={"returns": "board", "adds": "the flower singled out, the others dim"}); cap(62, [160, 730, 1760, 812])
    # v8: Newton's plate prints as a cyanotype (the film's style for Newton's optics)
    nx = T.cover(E + "wellcome_V0004278_newton_optical_experiments.jpg", (150, 167, 2238, 1341)); nxd = depth_of(nx)      # v6 review: no plate margins
    run(63, "painting", DS.cy(lambda t, d: parallax(T.anim_beam(nx, t), nxd, t, d, -26, 0, 1.04)), move={"kind": "drift", "scale": [1, 1.04], "shift_px": [26, 0], "rot": 0}, src="NEWTON'S OPTICAL EXPERIMENTS · ENGRAVING, AS A CYANOTYPE · WELLCOME COLLECTION", scale="wide")
    nw = T.cover(PP + "wellcome_thornhill_newton_oil.jpg", (330, 300, 2070, 2400), (0.5, 0.32))
    tn = wt("isaac", 309.5) - CUT[64]
    run(64, "portrait", lambda t, d: push(nw, t, d, 1.07, (960, 400), land=tn + 0.6),
        [(lower3("Isaac Newton", "1643 – 1727"), tn + 0.2, CUT[65] - CUT[64] - 0.35, "lower_third", "Isaac Newton 1643 – 1727", [110, 832, 900, 960])],
        PUSH(1.07), "OIL PAINTING · AFTER J. THORNHILL · WELLCOME COLLECTION", "medium")
