"""Art-style samples for Sam (29 Nov 2026): six new looks in the LOK-033 palette, our own subjects only.
Each sample is an HTML/SVG page rendered by headless Chrome at 1920x1080."""
import math, random, os, subprocess
F = "/home/claude/gj581g-toolkit/toolkit/library/public/fonts/"
CREAM, INK, ACC = "#F4ECDD", "#1E1A17", "#FF4F2E"
CORAL, PEACH, SAND, BLUSH = "#FF9A7A", "#FFC9A8", "#F2B48C", "#FFD9C2"
BROWN = "#5A3A28"
HEAD = f"""<!doctype html><html><head><meta charset="utf-8"><style>
@font-face{{font-family:Fr;src:url(file://{F}fraunces-latin-600-normal.woff2)}}
@font-face{{font-family:FrI;src:url(file://{F}fraunces-latin-400-italic.woff2)}}
@font-face{{font-family:Mono;src:url(file://{F}ibm-plex-mono-latin-500-normal.woff2)}}
html,body{{margin:0;width:1920px;height:1080px;overflow:hidden;background:{CREAM}}}
.tag{{position:absolute;left:120px;bottom:84px;font:500 22px Mono;letter-spacing:4px;color:{INK};background:{CREAM};padding:6px 12px;border-radius:3px}}
</style></head><body>"""
GRAIN = """<filter id="grain"><feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="3"/>
<feColorMatrix values="0 0 0 0 0.12  0 0 0 0 0.1  0 0 0 0 0.09  0 0 0 0.09 0"/><feComposite in2="SourceGraphic" operator="in"/></filter>
<filter id="paper"><feTurbulence type="fractalNoise" baseFrequency="0.012 0.02" numOctaves="4" seed="7"/>
<feColorMatrix values="0 0 0 0 0.35  0 0 0 0 0.25  0 0 0 0 0.15  0 0 0 0.10 0"/></filter>"""
def page(name, svg, tag):
    html = HEAD + f'<svg width="1920" height="1080" viewBox="0 0 1920 1080" xmlns="http://www.w3.org/2000/svg"><defs>{GRAIN}</defs>{svg}<rect width="1920" height="1080" filter="url(#paper)"/></svg><div class="tag">{tag}</div></body></html>'
    open(f"{name}.html", "w").write(html)
R = random.Random(11)

# 1 RISOGRAPH: two drums (tomato + ink), halftone, misregistered; Newton's beam through a shutter into a prism
def riso():
    dots = lambda id, col, r, step, ang: f'<pattern id="{id}" width="{step}" height="{step}" patternUnits="userSpaceOnUse" patternTransform="rotate({ang})"><circle cx="{step/2}" cy="{step/2}" r="{r}" fill="{col}"/></pattern>'
    d = dots("h1", ACC, 3.2, 9, 15) + dots("h2", INK, 2.6, 8, 45) + dots("h3", ACC, 1.6, 9, 15)
    s = f"<defs>{d}</defs>"
    # ink drum (offset by -6,-4)
    s += '<g transform="translate(-6,-4)" style="mix-blend-mode:multiply">'
    s += f'<rect x="0" y="0" width="760" height="1080" fill="url(#h2)" opacity="0.85"/>'  # the dark room wall
    s += f'<rect x="690" y="0" width="70" height="1080" fill="{INK}"/>'  # shutter
    s += f'<circle cx="725" cy="330" r="9" fill="{CREAM}"/>'
    s += f'<polygon points="1060,640 1220,370 1380,640" fill="none" stroke="{INK}" stroke-width="10" stroke-linejoin="round"/>'
    s += f'<rect x="980" y="640" width="480" height="26" fill="{INK}"/>'
    s += '</g>'
    # tomato drum
    s += '<g style="mix-blend-mode:multiply">'
    s += f'<polygon points="725,322 725,338 1170,500 1150,470" fill="url(#h1)"/>'   # the beam
    for i, op in enumerate((1, .85, .7, .55, .42, .3, .2)):
        a0, a1 = -14 + i * 7.2, -14 + (i + 1) * 7.2
        x, y = 1300, 520
        p = lambda a, L: (x + L * math.cos(math.radians(a)), y + L * math.sin(math.radians(a)))
        q = [p(a0, 0), p(a0, 700), p(a1, 700)]
        s += f'<polygon points="{" ".join(f"{u:.0f},{v:.0f}" for u, v in q)}" fill="url(#h3)" opacity="{op}"/>'
    s += f'<circle cx="1640" cy="230" r="120" fill="url(#h1)"/>'
    s += '</g>'
    s += f'<text x="120" y="190" font-family="Fr" font-size="120" fill="{CREAM}">1666</text>'
    s += f'<text x="126" y="250" font-family="Mono" font-size="26" letter-spacing="5" fill="{CREAM}">A HOLE IN THE SHUTTER</text>'
    page("1_riso", s, "SAMPLE · RISOGRAPH TWO-COLOUR PRINT")

# 2 PAPER-CUT COLLAGE: layered cut paper with soft shadows; an eye whose iris is concentric paper rings
def papercut():
    s = '<defs><filter id="sh" x="-10%" y="-10%" width="130%" height="130%"><feDropShadow dx="6" dy="10" stdDeviation="8" flood-color="#3A2818" flood-opacity="0.35"/></filter></defs>'
    layers = [(SAND, 0.0), (PEACH, 60), (BLUSH, 120), (CORAL, 180)]
    for k, (col, off) in enumerate(layers):  # rolling paper hills
        pts = [(0, 1080)]
        for x in range(0, 1981, 60):
            pts.append((x, 620 + off * 1.3 - 90 * math.sin(x / 260 + k) - 40 * math.sin(x / 97 + k * 2)))
        pts.append((1920, 1080))
        s += f'<polygon points="{" ".join(f"{a:.0f},{b:.0f}" for a, b in pts)}" fill="{col}" filter="url(#sh)"/>'
    # the eye: almond of cream paper
    s += f'<path d="M560,420 Q960,140 1360,420 Q960,700 560,420 Z" fill="{CREAM}" filter="url(#sh)"/>'
    for r, col in ((190, SAND), (160, CORAL), (128, ACC), (92, BROWN), (60, INK)):
        s += f'<circle cx="960" cy="420" r="{r}" fill="{col}" filter="url(#sh)"/>'
    s += f'<circle cx="1000" cy="380" r="22" fill="{CREAM}" filter="url(#sh)"/>'
    s += f'<path d="M520,420 Q960,60 1400,420" fill="none" stroke="{INK}" stroke-width="16" stroke-linecap="round" filter="url(#sh)"/>'
    for i in range(9):  # lashes as paper strips
        t = 0.1 + i * 0.1; x = (1 - t) ** 2 * 520 + 2 * (1 - t) * t * 960 + t * t * 1400; y = (1 - t) ** 2 * 420 + 2 * (1 - t) * t * 60 + t * t * 420
        s += f'<rect x="{x - 6:.0f}" y="{y - 70:.0f}" width="12" height="60" rx="6" fill="{INK}" transform="rotate({(t - .5) * 70:.0f} {x:.0f} {y:.0f})" filter="url(#sh)"/>'
    s += f'<text x="120" y="900" font-family="FrI" font-size="72" fill="{INK}">his own eyes</text>'
    page("2_papercut", s, "SAMPLE · LAYERED PAPER-CUT COLLAGE")

# 3 LINOCUT: carved black on cream, gouge marks; a candle, a prism on a table, light fanning
def linocut():
    s = f'<rect x="0" y="0" width="1920" height="1080" fill="{INK}"/>'
    # carved light: gouge strokes radiating from candle flame
    cx, cy = 620, 470
    for i in range(140):
        a = R.uniform(0, 2 * math.pi); r0 = R.uniform(70, 120); r1 = r0 + R.uniform(80, 520) * (0.6 + 0.4 * abs(math.cos(a)))
        w = R.uniform(4, 11)
        s += f'<line x1="{cx + r0 * math.cos(a):.0f}" y1="{cy + r0 * math.sin(a):.0f}" x2="{cx + r1 * math.cos(a):.0f}" y2="{cy + r1 * math.sin(a):.0f}" stroke="{CREAM}" stroke-width="{w:.1f}" stroke-linecap="round" opacity="{R.uniform(.55, 1):.2f}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="78" fill="{INK}"/>'
    s += f'<path d="M{cx},{cy - 60} C{cx + 34},{cy - 10} {cx + 26},{cy + 40} {cx},{cy + 46} C{cx - 26},{cy + 40} {cx - 34},{cy - 10} {cx},{cy - 60} Z" fill="{ACC}"/>'
    s += f'<rect x="{cx - 40}" y="{cy + 50}" width="80" height="230" fill="{CREAM}"/>'
    for y in range(cy + 70, cy + 280, 26):
        s += f'<line x1="{cx - 34}" y1="{y}" x2="{cx + 30}" y2="{y + 6}" stroke="{INK}" stroke-width="5"/>'
    # table: carved planks
    s += f'<rect x="0" y="770" width="1920" height="310" fill="{CREAM}"/>'
    for y in range(790, 1080, 22):
        x = 0
        while x < 1920:
            L = R.uniform(120, 420)
            s += f'<line x1="{x:.0f}" y1="{y + R.uniform(-3, 3):.0f}" x2="{x + L:.0f}" y2="{y + R.uniform(-3, 3):.0f}" stroke="{INK}" stroke-width="{R.uniform(3, 7):.1f}" stroke-linecap="round"/>'
            x += L + R.uniform(20, 60)
    # prism
    s += f'<polygon points="1180,770 1330,500 1480,770" fill="{CREAM}" stroke="{INK}" stroke-width="12"/>'
    for k in range(6):
        s += f'<line x1="{1215 + k * 22}" y1="{760}" x2="{1330 - 8 + k * 4}" y2="{530 + k * 30}" stroke="{INK}" stroke-width="5"/>'
    for i, op in enumerate((1, .8, .6)):
        s += f'<polygon points="1460,700 1920,{560 + i * 70} 1920,{600 + i * 70}" fill="{ACC}" opacity="{op}"/>'
    page("3_linocut", s, "SAMPLE · LINOCUT, CARVED BLACK ON CREAM")

# 4 SWISS GEOMETRIC POSTER: grid, circles, spectrum bars, big type
def swiss():
    s = ""
    for x in range(120, 1920, 140):
        s += f'<line x1="{x}" y1="0" x2="{x}" y2="1080" stroke="{INK}" stroke-opacity="0.06"/>'
    s += f'<circle cx="1360" cy="420" r="300" fill="{CORAL}"/>'
    s += f'<circle cx="1520" cy="560" r="200" fill="{ACC}" style="mix-blend-mode:multiply"/>'
    s += f'<circle cx="1200" cy="620" r="120" fill="none" stroke="{INK}" stroke-width="14"/>'
    s += f'<rect x="120" y="120" width="40" height="560" fill="{INK}"/>'
    for i, col in enumerate((ACC, CORAL, SAND, PEACH, BLUSH, BROWN)):
        s += f'<rect x="{220}" y="{480 + i * 34}" width="{740 - i * 90}" height="22" fill="{col}"/>'
    s += f'<text x="210" y="300" font-family="Fr" font-size="210" fill="{INK}" letter-spacing="-6">6 × 1</text>'
    s += f'<text x="216" y="380" font-family="Mono" font-size="28" letter-spacing="6" fill="{INK}">SIX COLOURS · ONE BEAM</text>'
    s += f'<text x="216" y="760" font-family="FrI" font-size="44" fill="{INK}">the band is five times longer than it is wide</text>'
    page("4_swiss", s, "SAMPLE · SWISS GEOMETRIC POSTER")

# 5 WATERCOLOUR + INK BOTANICAL PLATE: a geranium study, wet-edged washes, ink line, specimen labels
def botanical():
    s = '<defs><filter id="wash" x="-20%" y="-20%" width="140%" height="140%"><feTurbulence type="fractalNoise" baseFrequency="0.018" numOctaves="3" seed="5" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="38"/><feGaussianBlur stdDeviation="1.2"/></filter>'
    s += '<filter id="bleed"><feTurbulence type="fractalNoise" baseFrequency="0.05" numOctaves="2" seed="9" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="6"/></filter></defs>'
    # leaves
    def leaf(x, y, r, rot, col):
        n = 72
        pts = [(x + (r + 9 * math.cos(k * 2 * math.pi * 9 / n)) * math.cos(2 * math.pi * k / n), y + 0.82 * (r + 9 * math.cos(k * 2 * math.pi * 9 / n)) * math.sin(2 * math.pi * k / n)) for k in range(n)]
        p = " ".join(f"{a:.0f},{b:.0f}" for a, b in pts)
        out = f'<polygon points="{p}" fill="{col}" opacity="0.55" filter="url(#wash)"/>'
        out += f'<ellipse cx="{x}" cy="{y}" rx="{r * 0.62:.0f}" ry="{r * 0.5:.0f}" fill="none" stroke="#5C4A2A" stroke-width="{r * 0.16:.0f}" opacity="0.35" filter="url(#wash)"/>'
        out += f'<polygon points="{p}" fill="none" stroke="{INK}" stroke-width="2.4" filter="url(#bleed)"/>'
        for k in range(9):
            a = 2 * math.pi * k / 9 + 0.2
            out += f'<line x1="{x}" y1="{y}" x2="{x + r * 0.9 * math.cos(a):.0f}" y2="{y + 0.82 * r * 0.9 * math.sin(a):.0f}" stroke="{INK}" stroke-width="1.4" opacity="0.6" filter="url(#bleed)"/>'
        return out
    s += leaf(820, 760, 150, 10, "#8A8B52") + leaf(1080, 820, 120, 40, "#9A9A5E")
    s += f'<path d="M960,860 C955,700 980,560 960,420" fill="none" stroke="#6F6A3E" stroke-width="10" opacity="0.7" filter="url(#wash)"/>'
    s += f'<path d="M960,860 C955,700 980,560 960,420" fill="none" stroke="{INK}" stroke-width="2.4" filter="url(#bleed)"/>'
    for i in range(14):  # the pink flower head: an outer ring and an inner cluster of florets
        rr, aa = (95, i * 40) if i < 9 else (38, (i - 9) * 72 + 20)
        a = aa + R.uniform(-8, 8); cx = 960 + rr * math.cos(math.radians(a)); cy = 330 + rr * 0.84 * math.sin(math.radians(a))
        for j in range(5):
            b = j * 72 + a; px = cx + 34 * math.cos(math.radians(b)); py = cy + 34 * math.sin(math.radians(b))
            s += f'<circle cx="{px:.0f}" cy="{py:.0f}" r="30" fill="#F28FA0" opacity="0.45" filter="url(#wash)"/>'
        s += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="9" fill="#C24A63" opacity="0.8"/>'
    s += f'<text x="1340" y="300" font-family="FrI" font-size="44" fill="{INK}">Pelargonium zonale</text>'
    s += f'<text x="1340" y="350" font-family="Mono" font-size="22" letter-spacing="3" fill="{INK}">FIG. 1 · BY DAYLIGHT</text>'
    s += f'<line x1="1330" y1="320" x2="1060" y2="320" stroke="{INK}" stroke-width="1.5"/>'
    s += f'<text x="1340" y="770" font-family="Mono" font-size="22" letter-spacing="3" fill="{INK}">FIG. 2 · LEAF</text>'
    s += f'<line x1="1330" y1="762" x2="1180" y2="790" stroke="{INK}" stroke-width="1.5"/>'
    s += f'<rect x="280" y="150" width="1360" height="800" fill="none" stroke="{INK}" stroke-width="2"/>'
    page("5_botanical", s, "SAMPLE · WATERCOLOUR AND INK BOTANICAL PLATE")

# 6 TEA-TONED CYANOTYPE PHOTOGRAM: sun print in warm browns; leaves and a prism laid on the paper, light around them
def cyanotype():
    s = '<defs><radialGradient id="sun" cx="0.5" cy="0.5" r="0.75"><stop offset="0" stop-color="#7A4E34"/><stop offset="1" stop-color="#3E271A"/></radialGradient>'
    s += '<filter id="soft"><feGaussianBlur stdDeviation="3"/></filter><filter id="edge"><feTurbulence type="fractalNoise" baseFrequency="0.03" numOctaves="3" seed="2" result="n"/><feDisplacementMap in="SourceGraphic" in2="n" scale="22"/></filter></defs>'
    s += f'<rect x="150" y="90" width="1620" height="900" fill="url(#sun)" filter="url(#edge)"/>'  # the exposed sheet, brushed edges
    def frond(x, y, L, rot):
        out = f'<g transform="rotate({rot} {x} {y})" filter="url(#soft)" fill="#EAD8C0" opacity="0.92">'
        out += f'<rect x="{x - 3}" y="{y - L}" width="6" height="{L}"/>'
        for k in range(1, 15):
            yy = y - L * k / 15; w = 70 * (1 - k / 16)
            out += f'<ellipse cx="{x - w / 2 - 4}" cy="{yy}" rx="{w / 2}" ry="10" transform="rotate(-25 {x} {yy})"/><ellipse cx="{x + w / 2 + 4}" cy="{yy}" rx="{w / 2}" ry="10" transform="rotate(25 {x} {yy})"/>'
        return out + "</g>"
    s += frond(520, 900, 600, -12) + frond(760, 960, 520, 18) + frond(1500, 940, 560, 8)
    s += f'<polygon points="1000,780 1150,500 1300,780" fill="#D9C2A4" opacity="0.9" filter="url(#soft)"/>'
    s += f'<polygon points="1060,760 1150,590 1240,760" fill="#9C7556" opacity="0.8" filter="url(#soft)"/>'
    s += f'<text x="200" y="160" font-family="Mono" font-size="22" letter-spacing="4" fill="#EAD8C0">SUNLIGHT · 20 MINUTES</text>'
    page("6_cyanotype", s, "SAMPLE · TEA-TONED CYANOTYPE SUN PRINT")

for f in (riso, papercut, linocut, swiss, botanical, cyanotype):
    f()
CH = "/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell"
for n in sorted(x for x in os.listdir(".") if x.endswith(".html")):
    subprocess.run([CH, "--no-sandbox", "--hide-scrollbars", "--allow-file-access-from-files", f"--screenshot={os.path.abspath(n[:-5] + '.png')}",
                    "--window-size=1920,1080", "--virtual-time-budget=3000", "file://" + os.path.abspath(n)], capture_output=True, timeout=120)
print(sorted(x for x in os.listdir(".") if x.endswith(".png")))
