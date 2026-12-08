"""v3 grounds (Sam, 8 Dec 2026, "Let's incorporate these in our videos": the seven upgrades; composition study
styles/LINOCUT_COMPOSITION_STUDY_2026-12-08.md). Every made scene has a named light source and depth planes.
NIGHT_* grounds are drawn for the REVERSE press: what is drawn in INK prints as cut paper (light), white prints as the
black block. Day grounds are drawn for the flat press (GREY / LGREY = carved tints, object inks = their own blocks)."""
import math, random
from drawings import INK, GREY, LGREY, WH, SF, WOOD, LEAF, BLUE, SC, SKY

def _rays(d, cx, cy, n, r0, r1, a0=0, a1=360, width=0.035, col=INK, seed=1):
    """light carved as rays from a source: tapered wedges (Vallotton candles, Rembrandt's window)"""
    rnd = random.Random(seed)
    for k in range(n):
        a = math.radians(a0 + (a1 - a0) * (k + rnd.uniform(0.2, 0.8)) / n); ww = width * rnd.uniform(0.6, 1.3)
        rr = r1 * rnd.uniform(0.55, 1.0)
        d.polygon([(cx + r0 * math.cos(a - ww), cy + r0 * math.sin(a - ww)), (cx + rr * math.cos(a), cy + rr * math.sin(a)),
                   (cx + r0 * math.cos(a + ww), cy + r0 * math.sin(a + ww))], fill=col)

def night_room(candle=(1500, 600), table_y=820, panels=True):
    """NIGHT (reverse): a dark room lit by one candle. Rays fan from the flame; the table edge and the panel lines are
    lit only near the candle (cuts thin away from it)."""
    cx, cy = candle
    def f(d, w, h):
        _rays(d, cx, cy, 34, 40, 620, width=0.05, seed=4)
        d.ellipse((cx - 70, cy - 70, cx + 70, cy + 70), fill=INK)
        d.rectangle((0, table_y, w, table_y + 10), fill=INK)                       # table edge catching the light
        for k in range(26):                                                       # table-top cuts, thicker near the candle
            y = table_y + 24 + k * 10
            if y > h: break
            x0 = max(0, cx - 900 + k * 10); x1 = min(w, cx + 900 - k * 10)
            d.line([(x0, y), (x1, y)], fill=INK, width=max(1, 6 - k // 4))
        if panels:
            for x in range(60, w, 300):
                dist = abs(x + 120 - cx) / w; wd = max(1, int(7 - dist * 12))
                d.rectangle((x, 80, x + 240, table_y - 80), outline=INK, width=wd)
        if cy + 30 < table_y: d.rectangle((cx - 14, cy + 30, cx + 14, table_y), fill=INK)   # the candle
    return f

def day_room(vp=(1300, 470), window=(1460, 120, 1800, 640), light_floor=True, posts=True):
    """DAY (flat): a room in one-point perspective: back wall tint, side wall darker, floorboards converging to the
    vanishing point, a window as the light source with its light laid across the floor; dark near posts cut by both
    edges frame the view (Hiroshige's room)."""
    vx, vy = vp
    def f(d, w, h):
        d.rectangle((0, 0, w, h), fill=LGREY)
        bw = (520, 140, 1760, 700)                                                # back wall
        d.rectangle(bw, fill=WH)
        for x in range(bw[0], bw[2], 46): d.line([(x, bw[1]), (x, bw[3])], fill=LGREY, width=6)
        d.polygon([(0, 0), (bw[0], bw[1]), (bw[0], bw[3]), (0, h)], fill=GREY)      # side wall
        d.polygon([(0, h), (bw[0], bw[3]), (bw[2], bw[3]), (w, h)], fill=WOOD)      # floor
        for k in range(-12, 13):                                                  # boards converge to the vp
            x = vx + k * 150
            d.line([(vx + k * 34, bw[3]), (x, h)], fill=INK, width=4)
        x0, y0, x1, y1 = window
        d.rectangle(window, fill=SKY, outline=INK, width=18)
        d.line([((x0 + x1) / 2, y0), ((x0 + x1) / 2, y1)], fill=INK, width=12); d.line([(x0, (y0 + y1) / 2), (x1, (y0 + y1) / 2)], fill=INK, width=12)
        if light_floor:                                                           # the window's light on the floor
            d.polygon([(x0 - 80, bw[3] + 10), (x1 - 40, bw[3] + 10), (x1 - 380, h), (x0 - 900, h)], fill=(232, 214, 160))
        d.rectangle((0, 0, w, 40), fill=INK)
        if posts:                                                                 # near frame: posts cut by the edges
            d.rectangle((0, 0, 70, h), fill=INK); d.rectangle((w - 60, 0, w, h), fill=INK); d.rectangle((0, 0, w, 60), fill=INK)
    return f

def desk(lamp=(300, 120)):
    """DAY/LAMP (flat): a desk top in perspective filling the lower 80%, a dark wall above, a pool of lamplight where
    the page lies; the corners fall to solid ink (the dark mass is the room)."""
    lx, ly = lamp
    def f(d, w, h):
        d.rectangle((0, 0, w, h), fill=INK)
        d.polygon([(0, 260), (w, 220), (w, h), (0, h)], fill=WOOD)
        for k in range(14): d.line([(0, 300 + k * 60), (w, 250 + k * 66)], fill=INK, width=3)
        for r, c in ((980, GREY), (760, LGREY)):                                  # the lamp's pool, carved in steps;
            d.ellipse((900 - r * 1.25, 640 - r * 0.62, 900 + r * 1.25, 640 + r * 0.62), fill=c)   # the wood shows in the light
        d.ellipse((900 - 700, 640 - 330, 900 + 700, 640 + 330), fill=WOOD)
        for k in range(9): d.line([(240, 360 + k * 70), (1560, 330 + k * 74)], fill=LGREY, width=4)
        _rays(d, lx, ly, 10, 30, 260, 20, 80, width=0.03, col=LGREY, seed=2)
        d.rectangle((0, 0, w, 200), fill=INK)
    return f

def meadow():
    """DAY (flat), three planes: sky (blue, dominant), far hills (leaf), near grass blades huge and cut by the bottom
    edge; sun upper right with carved rays."""
    def f(d, w, h):
        d.rectangle((0, 0, w, h), fill=SKY)
        _rays(d, 1660, 150, 18, 90, 520, width=0.04, col=WH, seed=6); d.ellipse((1590, 80, 1730, 220), fill=WH)
        for k in range(6): d.arc((200 + k * 90, 120 + k * 8, 900 - k * 30, 260 + k * 4), 190, 350, fill=WH, width=6)
        pts = [(0, 640)] + [(x, 600 - 60 * math.sin(x / 260)) for x in range(0, w + 40, 40)] + [(w, h), (0, h)]
        d.polygon(pts, fill=LEAF)
        for k in range(30): d.line([(k * 70, 700), (k * 70 + 40, 680)], fill=INK, width=3)
        rnd = random.Random(9)
        for k in range(46):                                                       # near blades, huge, cut by the edge
            x = rnd.uniform(-40, w + 40); top = rnd.uniform(720, 900); lean = rnd.uniform(-60, 60)
            d.polygon([(x - 26, h), (x + lean, top), (x + 26, h)], fill=INK if k % 3 else LEAF)
    return f

def newton_dark(hole=(120, 380), prism=(980, 560)):
    """NIGHT (reverse): Newton's darkened room: one beam from a hole in the shutter to the prism (the light IS the
    subject)."""
    def f(d, w, h):
        hx, hy = hole; px, py = prism
        d.polygon([(hx, hy - 16), (px - 40, py - 46), (px - 40, py + 20), (hx, hy + 16)], fill=INK)
        d.rectangle((hx - 30, hy - 40, hx + 6, hy + 40), fill=INK)
        for k in range(10): d.line([(0, 820 + k * 26), (w, 800 + k * 28)], fill=INK, width=max(1, 5 - k // 2))
    return f

def board_dark():
    """NIGHT (reverse): the case board fills the frame and bleeds off both sides; five slots cut as white frames; lit
    from a lamp at the top."""
    def f(d, w, h):
        _rays(d, 960, -80, 20, 60, 700, 30, 150, width=0.03, seed=8)
        for k in range(5):
            x = -40 + k * 410
            d.rectangle((x, 260, x + 360, 900), outline=INK, width=14)
    return f

def cabinet_dark(light=(960, -60)):
    """NIGHT (reverse): a museum cabinet in perspective, shelves converging, lit from a lamp above: the jar's shelf
    nearest the light."""
    def f(d, w, h):
        _rays(d, light[0], light[1], 16, 60, 760, 40, 140, width=0.03, seed=3)
        vx, vy = 960, 470
        for y in (260, 560, 860):
            d.line([(0, y + (y - vy) * 0.25), (w, y + (y - vy) * 0.25)], fill=INK, width=10)
        for x in (0, w):
            for y in (260, 560, 860): d.line([(x, y + (y - vy) * 0.25), (vx + (x - vx) * 0.55, vy + (y - vy) * 0.55)], fill=INK, width=5)
        d.rectangle((40, 40, w - 40, h - 40), outline=INK, width=6)
    return f

def lamp_dark(x=960):
    """NIGHT (reverse): a modern lab bench under one hanging lamp (2025): a cone of light down to the bench."""
    def f(d, w, h):
        _rays(d, x, 110, 26, 30, 820, 58, 122, width=0.022, seed=5)
        d.rectangle((x - 4, 0, x + 4, 110), fill=INK); d.polygon([(x - 90, 120), (x + 90, 120), (x + 50, 70), (x - 50, 70)], fill=INK)
        d.rectangle((0, 900, w, 914), fill=INK)
        for k in range(8): d.line([(x - 700 + k * 6, 940 + k * 18), (x + 700 - k * 6, 940 + k * 18)], fill=INK, width=4 - k // 3)
    return f
