# -*- coding: utf-8 -*-
"""Kitchen-sponge visuals drawn in cairo (used by topics/bo_sponge.py via viz=..., options in vopt={...}).

  cube     - one sugar-cube-sized piece of a used sponge (1 cm3) and the bacteria counted in its most crowded
             spots (up to 54 billion, Cardinale et al. 2017) against the people on Earth (about 8 billion).
  home     - a sponge cut open: water, food scraps, warmth and a huge inside surface; bacteria spread along the
             pore walls as the shot runs.
  census   - the 2017 study: 14 used sponges, 362 kinds of bacteria, and the families that dominated
             (share of DNA reads). vopt top10=True: the ten commonest kinds, five of them close relatives of
             species that can cause infections (risk group 2).
  swabs    - NSF 2011: share of 22 homes where each item carried coliform bacteria (kitchen vs bathroom).
  dense    - bacteria per gram of human stool (~90 billion, Sender et al. 2016) vs the sponge's crowded spots
             (up to 54 billion per cm3).
  double   - one bacterium doubling every 20 minutes (ideal lab conditions): a field fills in minutes.
  regrow   - log-scale illustration: the microwave kills 99.99999 %, the survivors double about once an hour and
             are back to the starting crowd in about a day.
  smell    - the molecule behind the musty smell of damp laundry and sponges (4-methyl-3-hexenoic acid), made by
             Moraxella osloensis, which also shrugs off drying and UV better than E. coli (Kubota et al. 2012).
  fixes    - what actually works, as a checklist. vopt upto=N shows the first N rows.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

YEL = (1.00, 0.80, 0.24)
SPONGE = (0.98, 0.78, 0.25)
GREEN = (0.45, 0.86, 0.45)
TEAL = (0.20, 0.82, 0.75)
RED = (1.00, 0.40, 0.34)
BLUE = (0.45, 0.70, 1.00)
GREY = (0.62, 0.66, 0.74)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    r = max(0.0, min(r, w / 2, h / 2))
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _bug(c, x, y, L, ang, col, a=1.0):
    """One rod-shaped bacterium (capsule) of length L, drawn with a soft highlight."""
    if a <= 0: return
    r = L * 0.28
    c.save(); c.translate(x, y); c.rotate(ang)
    c.new_path(); c.arc(-L / 2 + r, 0, r, math.pi / 2, 3 * math.pi / 2); c.arc(L / 2 - r, 0, r, -math.pi / 2, math.pi / 2); c.close_path()
    g = cairo.LinearGradient(0, -r, 0, r)
    g.add_color_stop_rgba(0, min(1, col[0] + 0.3), min(1, col[1] + 0.3), min(1, col[2] + 0.3), a)
    g.add_color_stop_rgba(1, col[0] * 0.6, col[1] * 0.6, col[2] * 0.6, a)
    c.set_source(g); c.fill()
    c.restore()


def _big(n):
    if n >= 1e9: return "%s BILLION" % ("{:,.0f}".format(n / 1e9))
    if n >= 1e6: return "%s MILLION" % ("{:,.0f}".format(n / 1e6))
    return "{:,}".format(int(n))


# ------------------------------------------------------------------ cube: one cubic centimetre vs the planet
def _cube(c, cx, cy, s, a, lt):
    """An isometric sponge cube (side s px) with pores on its three faces."""
    dx, dy = s * 0.87, s * 0.5
    top = [(cx, cy - s), (cx + dx, cy - s + dy), (cx, cy - s + 2 * dy), (cx - dx, cy - s + dy)]
    left = [(cx - dx, cy - s + dy), (cx, cy - s + 2 * dy), (cx, cy + 2 * dy), (cx - dx, cy + dy)]
    right = [(cx, cy - s + 2 * dy), (cx + dx, cy - s + dy), (cx + dx, cy + dy), (cx, cy + 2 * dy)]
    for face, k in ((left, 0.78), (right, 0.62), (top, 1.0)):
        c.new_path(); c.move_to(*face[0])
        for p in face[1:]: c.line_to(*p)
        c.close_path(); c.set_source_rgba(SPONGE[0] * k, SPONGE[1] * k, SPONGE[2] * k, a); c.fill_preserve()
        c.set_source_rgba(0.25, 0.17, 0.05, 0.9 * a); c.set_line_width(3); c.stroke()
    rng = random.Random(5)
    for face, k in ((left, 0.78), (right, 0.62), (top, 1.0)):
        (x0, y0), (x1, y1), (x2, y2), (x3, y3) = face
        for _ in range(26):
            u, v = rng.uniform(0.1, 0.9), rng.uniform(0.1, 0.9)
            px = x0 + (x1 - x0) * u + (x3 - x0) * v; py = y0 + (y1 - y0) * u + (y3 - y0) * v
            r = rng.uniform(4, 13) * s / 300
            c.new_path(); c.save(); c.translate(px, py); c.scale(1.0, 0.65 if face is top else 1.0)
            c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(0.32 * k, 0.21 * k, 0.06 * k, 0.85 * a); c.fill()


def cube(c, lt, dur, key="cold", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy, s = W * 0.27, H * 0.40, 220
    _glow(c, cx, cy, 420, YEL, 0.10 * a)
    _cube(c, cx, cy, s, a, lt)
    rng = random.Random(9)                       # bacteria swarming over the cube, multiplying as the count runs
    n = int(lerp(10, 220, ease(prog(lt, 0.4, 3.4))))
    for i in range(n):
        ang = rng.uniform(0, 2 * math.pi); rr = rng.uniform(0.2, 1.05) * s
        x = cx + rr * math.cos(ang) * 1.05 + 4 * math.sin(lt * 3 + i); y = cy + rr * math.sin(ang) * 0.95 + 4 * math.cos(lt * 2.6 + i)
        _bug(c, x, y, rng.uniform(14, 22), ang + lt * 0.4 * rng.uniform(-1, 1), (GREEN, TEAL, BLUE)[i % 3], 0.85 * a)
    if not labels: return
    _t(c, "ONE CUBIC CENTIMETRE", cx, cy + s + 90, 38, (*sc.INK, a))
    _t(c, "ABOUT THE SIZE OF A SUGAR CUBE", cx, cy + s + 136, 28, (*sc.SUB, a))
    x0 = W * 0.53
    q = ease(prog(lt, 0.4, 3.0))
    _t(c, "BACTERIA PER CM³, MOST CROWDED SPOTS", x0, H * 0.20, 38, (*sc.SUB, a), align="l")
    _t(c, "UP TO " + _big(54e9 * q), x0, H * 0.20 + 112, 96, (*acc, a), align="l")
    b = ease_out(prog(lt, 3.0, 3.8))
    if b <= 0: return
    # bars: bacteria in one cm3 vs people on Earth, same scale
    yb = H * 0.20 + 200; bw = W - 160 - x0
    for i, (lab, v, col) in enumerate((("BACTERIA, 1 CM³ AT THAT DENSITY", 54.0, acc), ("PEOPLE ON EARTH", 8.2, BLUE))):
        y = yb + 120 * i
        _rrect(c, x0, y + 34, max(10, bw * v / 54.0 * ease_out(prog(lt, 3.0 + 0.4 * i, 4.0 + 0.4 * i))), 54, 14)
        c.set_source_rgba(*col, 0.9 * b); c.fill()
        _t(c, lab, x0, y + 20, 30, (*sc.INK, b), align="l")
        _t(c, ("54 BILLION", "8.2 BILLION")[i], x0 + bw, y + 20, 30, (*col, b), align="r")
    d = ease_out(prog(lt, 4.6, 5.2))
    if d > 0:
        _t(c, "MORE THAN SIX TIMES AS MANY", x0, yb + 330, 48, (*acc, d), align="l")


# ------------------------------------------------------------------ home: why a sponge is perfect for them
def _sponge_slab(c, x, y, w, h, a, seed=3):
    _rrect(c, x, y, w, h, 34); c.set_source_rgba(*SPONGE, a); c.fill_preserve()
    c.set_source_rgba(0.35, 0.24, 0.07, a); c.set_line_width(4); c.stroke()
    rng = random.Random(seed); holes = []
    for _ in range(46):
        r = rng.uniform(16, 46); hx = rng.uniform(x + r + 12, x + w - r - 12); hy = rng.uniform(y + r + 12, y + h - r - 12)
        if any((hx - px) ** 2 + (hy - py) ** 2 < (r + pr + 8) ** 2 for px, py, pr in holes): continue
        holes.append((hx, hy, r))
    for hx, hy, r in holes:
        g = cairo.RadialGradient(hx, hy - r * 0.2, r * 0.2, hx, hy, r)
        g.add_color_stop_rgba(0, 0.25, 0.16, 0.04, a); g.add_color_stop_rgba(1, 0.55, 0.38, 0.10, a)
        c.new_path(); c.arc(hx, hy, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    return holes


def home(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    x, y, w, h = W * 0.08, H * 0.16, W * 0.46, H * 0.60
    holes = _sponge_slab(c, x, y, w, h, a)
    # bacteria colonising the pore rims, more and more as the shot runs
    rng = random.Random(11)
    grow = ease(prog(lt, 0.8, max(1.2, dur - 0.5)))
    for i, (hx, hy, r) in enumerate(holes):
        k = int(18 * grow * rng.uniform(0.4, 1.0))
        for j in range(k):
            t = rng.uniform(0, 2 * math.pi)
            _bug(c, hx + (r - 5) * math.cos(t), hy + (r - 5) * math.sin(t), 11, t + math.pi / 2, (GREEN, TEAL)[(i + j) % 2], 0.9 * a)
    # drips of water and crumbs falling in
    for i in range(7):
        ph = (lt * 0.7 + i / 7) % 1
        xx = x + w * (0.12 + 0.12 * i); yy = y - 70 + 120 * ph
        c.new_path(); c.save(); c.translate(xx, yy); c.scale(1, 1.4); c.arc(0, 0, 9, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.55, 0.80, 1.0, 0.8 * a * (1 - ph)); c.fill()
    if not labels: return
    x0 = W * 0.60
    rows = (("WATER", "it stays damp for hours"), ("FOOD", "crumbs, grease and juices"),
            ("WARMTH", "room temperature, all day"), ("SPACE", "a maze of pores and walls"))
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.6 + 0.9 * i, 1.2 + 0.9 * i))
        if q <= 0: continue
        yy = H * 0.20 + 150 * i
        _rrect(c, x0, yy - 10, 18, 84, 9); c.set_source_rgba(*acc, q); c.fill()
        _t(c, h1, x0 + 44, yy + 34, 54, (*sc.INK, q), align="l")
        _t(c, h2, x0 + 44, yy + 74, 30, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ census: what the 2017 study found
FAMILIES = [("MORAXELLACEAE", 36.0, YEL), ("WEEKSELLACEAE", 21.9, TEAL), ("PSEUDOMONADACEAE", 9.6, BLUE),
            ("EVERYTHING ELSE", 32.5, GREY)]


def census(c, lt, dur, key="week", labels=True, top10=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if top10:
        _t(c, "THE 10 COMMONEST KINDS IN THE SPONGES", W / 2, H * 0.17, 46, (*sc.INK, a))
        tw_, gap = 140, 26; x0 = W / 2 - (10 * tw_ + 9 * gap) / 2
        rg2 = {0, 2, 3, 6, 8}                            # which five is not the point: the count is
        for i in range(10):
            q = ease_out(prog(lt, 0.3 + 0.18 * i, 0.8 + 0.18 * i))
            if q <= 0: continue
            hot = i in rg2 and lt > 2.6
            col = RED if hot else (0.80, 0.86, 0.95)
            xx = x0 + i * (tw_ + gap); yy = H * 0.30
            _rrect(c, xx, yy, tw_, 240, 22); c.set_source_rgba(*col, (0.22 if not hot else 0.35) * q); c.fill_preserve()
            c.set_source_rgba(*col, 0.9 * q); c.set_line_width(4); c.stroke()
            rng = random.Random(30 + i)
            for j in range(7):
                _bug(c, xx + tw_ / 2 + rng.uniform(-38, 38), yy + 120 + rng.uniform(-70, 70), 30, rng.uniform(0, 3.14), col, q)
        b = ease_out(prog(lt, 2.8, 3.4))
        if b > 0 and labels:
            _t(c, "5 OF THE TOP 10: CLOSE RELATIVES OF GERMS", W / 2, H * 0.30 + 400, 48, (*RED, b))
            _t(c, "THAT CAN CAUSE INFECTIONS (RISK GROUP 2)", W / 2, H * 0.30 + 456, 34, (*sc.SUB, b))
        return
    cx, cy, R0, R1 = W * 0.30, H * 0.47, 290, 170
    q = ease(prog(lt, 0.4, 2.6)); ang = -math.pi / 2; tot = 0
    for lab, v, col in FAMILIES:
        a0 = -math.pi / 2 + 2 * math.pi * tot / 100; tot += v
        a1 = -math.pi / 2 + 2 * math.pi * min(tot, 100 * q) / 100
        if a1 > a0:
            c.new_path(); c.arc(cx, cy, R0, a0, a1); c.arc_negative(cx, cy, R1, a1, a0); c.close_path()
            c.set_source_rgba(*col, 0.92 * a); c.fill()
    for i in range(4):                                   # thin separators
        pass
    if not labels: return
    _t(c, "362", cx, cy + 10, 110, (*acc, a))
    _t(c, "KINDS OF BACTERIA", cx, cy + 62, 30, (*sc.SUB, a))
    x0 = W * 0.58
    _t(c, "14 USED KITCHEN SPONGES, DNA SEQUENCED", x0, H * 0.20, 36, (*sc.SUB, a), align="l")
    for i, (lab, v, col) in enumerate(FAMILIES):
        b = ease_out(prog(lt, 0.8 + 0.5 * i, 1.3 + 0.5 * i))
        if b <= 0: continue
        yy = H * 0.20 + 110 + 110 * i
        _rrect(c, x0, yy - 40, 44, 44, 10); c.set_source_rgba(*col, b); c.fill()
        _t(c, lab, x0 + 70, yy, 44, (*sc.INK, b), align="l")
        _t(c, "%.0f %%" % v, W - 160, yy, 44, (*col, b), align="r")
    _t(c, "SHARE OF DNA READS (CARDINALE ET AL., 2017)", x0, H * 0.20 + 580, 26, (*sc.SUB, a), align="l")


# ------------------------------------------------------------------ swabs: NSF household germ study
SWABS = [("DISH SPONGES AND RAGS", 75, True), ("KITCHEN SINKS", 45, True), ("KITCHEN COUNTERTOPS", 32, True),
         ("TOOTHBRUSH HOLDERS", 27, False), ("CUTTING BOARDS", 18, True), ("BATHROOM TAP HANDLES", 9, False)]


def swabs(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, rh = 760, W - 220, H * 0.20, 98
    if labels:
        _t(c, "HOMES WHERE IT CARRIED COLIFORM BACTERIA", x0, y0 - 50, 36, (*sc.SUB, a), align="l")
    yb = y0 + rh * len(SWABS)
    for v in (0, 25, 50, 75, 100):
        X = lerp(x0, x1, v / 100)
        c.new_path(); c.set_source_rgba(*sc.SUB, 0.3 * a); c.set_line_width(2); c.set_dash([6, 8])
        c.move_to(X, y0); c.line_to(X, yb); c.stroke(); c.set_dash([])
        if labels: _t(c, "%d%%" % v, X, yb + 40, 28, (*sc.SUB, a))
    for i, (lab, v, kitchen) in enumerate(SWABS):
        q = ease_out(prog(lt, 0.4 + 0.45 * i, 1.0 + 0.45 * i))
        if q <= 0: continue
        y = y0 + rh * i; col = acc if kitchen else BLUE
        _rrect(c, x0, y + 16, max(8, (x1 - x0) * v / 100 * q), rh - 36, 12); c.set_source_rgba(*col, 0.9 * q); c.fill()
        if labels:
            _t(c, lab, x0 - 30, y + 62, 34, (*(acc if i == 0 else sc.INK), q), align="r")
            _t(c, ("%d%%+" if i == 0 else "%d%%") % v, x0 + (x1 - x0) * v / 100 * q + 16, y + 62, 32, (*col, q), align="l")
    if labels:
        b = ease_out(prog(lt, 3.4, 4.0))
        for j, (lab, col) in enumerate((("KITCHEN", acc), ("BATHROOM", BLUE))):
            xx = x0 + 260 * j
            _rrect(c, xx, yb + 80, 34, 34, 8); c.set_source_rgba(*col, b); c.fill()
            _t(c, lab, xx + 50, yb + 108, 30, (*sc.INK, b), align="l")
        _t(c, "NSF INTERNATIONAL, 22 HOMES, 2011", x1, yb + 108, 26, (*sc.SUB, b), align="r")


# ------------------------------------------------------------------ dense: as crowded as ...
def dense(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = (("HUMAN STOOL", "about 90 billion per gram", 90.0, GREY), ("SPONGE, MOST CROWDED SPOTS", "up to 54 billion per cubic centimetre", 54.0, acc))
    x0, x1 = 300, W - 300
    for i, (h1, h2, v, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.4 + 1.0 * i, 1.4 + 1.0 * i))
        if q <= 0: continue
        y = H * 0.24 + 250 * i
        _t(c, h1, x0, y, 52, (*sc.INK, q), align="l")
        _t(c, h2, x0, y + 48, 32, (*sc.SUB, q), align="l", font=sc.BODY)
        bw = (x1 - x0) * v / 90.0 * q
        _rrect(c, x0, y + 78, max(10, bw), 70, 18); c.set_source_rgba(*col, 0.9 * q); c.fill()
        rng = random.Random(40 + i)                       # packed bugs inside the bar
        c.save(); _rrect(c, x0, y + 78, max(10, bw), 70, 18); c.clip()
        for k in range(int(260 * v / 90.0)):
            _bug(c, x0 + rng.uniform(0, x1 - x0), y + 113 + rng.uniform(-28, 28), 16, rng.uniform(0, 3.14), (1, 1, 1), 0.28 * q)
        c.restore()
    b = ease_out(prog(lt, 2.6, 3.2))
    if b > 0 and labels:
        _t(c, "THE SAME LEAGUE", W / 2, H * 0.24 + 560, 64, (*acc, b))


# ------------------------------------------------------------------ double: exponential growth
def double(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.4))
    gens = clamp((lt - 0.6) / max(0.5, (dur - 1.6) / 10.0), 0, 10)
    g = int(gens); n = 2 ** g
    cols, rows = 32, 32
    cw = 17; x0, y0 = W * 0.12, H * 0.14
    rng = random.Random(3); order = list(range(cols * rows)); rng.shuffle(order)
    # grow outward from the centre: sort cells by distance to centre
    order = sorted(range(cols * rows), key=lambda k: (k % cols - cols / 2) ** 2 + (k // cols - rows / 2) ** 2 + rng.random() * 6)
    frac = gens - g
    for idx in range(min(n * 2, cols * rows)):
        k = order[idx]; i, j = k % cols, k // cols
        al = 1.0 if idx < n else ease_out(frac)
        if al <= 0: continue
        _bug(c, x0 + i * cw + cw / 2, y0 + j * cw + cw / 2, 15, ((i * 7 + j * 3) % 6) * 0.5, GREEN, al * a)
    if not labels: return
    xr = W * 0.56
    _t(c, "ONE BACTERIUM, DOUBLING", xr, H * 0.22, 44, (*sc.INK, a), align="l")
    _t(c, "EVERY 20 MINUTES (IDEAL LAB CONDITIONS)", xr, H * 0.22 + 50, 30, (*sc.SUB, a), align="l")
    mins = int(20 * gens)
    _t(c, "%d MIN" % mins, xr, H * 0.22 + 200, 110, (*acc, a), align="l")
    _t(c, "{:,}".format(n), xr, H * 0.22 + 330, 110, (*sc.INK, a), align="l")
    _t(c, "BACTERIA", xr, H * 0.22 + 386, 36, (*sc.SUB, a), align="l")


# ------------------------------------------------------------------ regrow: zap, then the comeback
def regrow(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, yb, yt = 300, W - 200, H * 0.76, H * 0.16
    L0, L1 = 0.0, 12.0                                   # log10 bacteria on the y axis
    Y = lambda lg: lerp(yb, yt, (lg - L0) / (L1 - L0))
    T = 30.0                                             # hours on the x axis (-6 .. 24)
    X = lambda hr: lerp(x0, x1, (hr + 6) / T)
    c.new_path(); c.set_source_rgba(*sc.SUB, 0.8 * a); c.set_line_width(4)
    c.move_to(x0, yt - 10); c.line_to(x0, yb); c.line_to(x1 + 10, yb); c.stroke()
    for lg, lab in ((0, "1"), (3, "1,000"), (6, "1 MILLION"), (9, "1 BILLION"), (12, "1 TRILLION")):
        c.new_path(); c.set_source_rgba(*sc.SUB, 0.3 * a); c.set_line_width(2); c.set_dash([6, 8])
        c.move_to(x0, Y(lg)); c.line_to(x1, Y(lg)); c.stroke(); c.set_dash([])
        if labels: _t(c, lab, x0 - 20, Y(lg) + 12, 28, (*sc.SUB, a), align="r")
    for hr in (0, 6, 12, 18, 24):
        if labels: _t(c, "%dh" % hr, X(hr), yb + 40, 28, (*sc.SUB, a))
    start, kill = 11.0, 7.0                              # ~100 billion in the sponge; 99.99999 % = 7 orders of ten
    td = 1.0                                             # illustration: survivors double about once an hour
    q = ease(prog(lt, 0.5, max(1.0, dur - 1.5)))
    hr_now = lerp(-6, 24, q)
    c.new_path(); first = True
    for i in range(301):
        hr = lerp(-6, 24, i / 300)
        if hr > hr_now: break
        lg = start if hr < 0 else min(start, start - kill + hr / td * math.log10(2))
        if first: c.move_to(X(hr), Y(lg)); first = False
        else: c.line_to(X(hr), Y(lg))
        if hr < 0 and lerp(-6, 24, (i + 1) / 300) >= 0:
            c.line_to(X(0), Y(start - kill))
    c.set_source_rgba(*acc, a); c.set_line_width(7); c.stroke()
    if not labels: return
    _t(c, "BACTERIA IN ONE SPONGE (LOG SCALE)", x0, yt - 40, 32, (*sc.INK, a), align="l")
    b = ease_out(prog(lt, lerp(0.5, dur - 1.5, 6 / 30), lerp(0.5, dur - 1.5, 6 / 30) + 0.5))
    if b > 0:
        _t(c, "MICROWAVE:", X(0) + 26, Y(start - kill) + 20, 34, (*RED, b), align="l")
        _t(c, "99.99999% KILLED", X(0) + 26, Y(start - kill) + 60, 34, (*RED, b), align="l")
    d = ease_out(prog(lt, dur - 1.6, dur - 1.0))
    if d > 0:
        _t(c, "BACK IN ABOUT A DAY", X(24), Y(start) - 40, 40, (*acc, d), align="r")
    _t(c, "ILLUSTRATION: SURVIVORS DOUBLING ABOUT ONCE AN HOUR", x1, yb + 92, 26, (*sc.SUB, a), align="r")


# ------------------------------------------------------------------ smell: the molecule
def smell(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    # skeletal formula of 4-methyl-3-hexenoic acid: HOOC-CH2-CH=C(CH3)-CH2-CH3
    cx, cy, L = W * 0.33, H * 0.48, 120
    pts = [(cx - 2.5 * L * 0.87, cy + L * 0.25)]
    for k in range(5):
        x, y = pts[-1]; pts.append((x + L * 0.87, y + (-L * 0.5 if k % 2 == 0 else L * 0.5)))
    q = ease(prog(lt, 0.3, 2.0))
    nseg = 5 * q
    c.set_line_cap(1); c.set_line_join(1)
    for k in range(5):
        f = clamp(nseg - k, 0, 1)
        if f <= 0: continue
        (xa, ya), (xb, yb) = pts[k], pts[k + 1]
        c.new_path(); c.move_to(xa, ya); c.line_to(lerp(xa, xb, f), lerp(ya, yb, f))
        c.set_source_rgba(*sc.INK, a); c.set_line_width(9); c.stroke()
        if k == 2 and f >= 1:                            # the C3=C4 double bond (inner line)
            nx, ny = -(yb - ya), (xb - xa); nl = math.hypot(nx, ny); nx, ny = nx / nl * 20, ny / nl * 20
            c.new_path(); c.move_to(lerp(xa, xb, 0.15) + nx, lerp(ya, yb, 0.15) + ny); c.line_to(lerp(xa, xb, 0.85) + nx, lerp(ya, yb, 0.85) + ny)
            c.set_source_rgba(*sc.INK, a); c.set_line_width(9); c.stroke()
    b = ease_out(prog(lt, 1.8, 2.4))
    if b > 0:
        x3, y3 = pts[3]                                   # methyl branch on C4 (an upper vertex: points up)
        c.new_path(); c.move_to(x3, y3); c.line_to(x3, y3 - L * 0.95); c.set_source_rgba(*sc.INK, b); c.set_line_width(9); c.stroke()
        x0_, y0_ = pts[0]                                 # the acid group: C(=O)OH on the left end
        c.new_path(); c.move_to(x0_, y0_); c.line_to(x0_ - L * 0.87, y0_ - L * 0.5); c.stroke()
        c.new_path(); c.move_to(x0_ - 10, y0_ + 6); c.line_to(x0_ - 10, y0_ + L * 0.85)
        c.move_to(x0_ + 10, y0_ + 6); c.line_to(x0_ + 10, y0_ + L * 0.85); c.set_source_rgba(*RED, b); c.stroke()
        _t(c, "O", x0_, y0_ + L * 0.85 + 50, 56, (*RED, b), font=sc.BODY)
        _t(c, "HO", x0_ - L * 0.87 - 40, y0_ - L * 0.5 + 18, 56, (*RED, b), align="r", font=sc.BODY)
    for i in range(6):                                   # smell wisps rising
        ph = (lt * 0.5 + i / 6) % 1
        xx = cx - 300 + 120 * i; yy = cy - 200 - 220 * ph
        c.new_path(); c.move_to(xx, yy + 60)
        for k in range(12):
            c.line_to(xx + 18 * math.sin(k * 0.9 + lt * 2 + i), yy + 60 - k * 10)
        c.set_source_rgba(*GREEN, 0.5 * (1 - ph) * a * b); c.set_line_width(5); c.stroke()
    if not labels: return
    x0 = W * 0.60
    _t(c, "4-METHYL-3-HEXENOIC ACID", x0, H * 0.22, 46, (*acc, a), align="l")
    _t(c, "the musty smell of damp laundry", x0, H * 0.22 + 50, 32, (*sc.SUB, a), align="l", font=sc.BODY)
    rows = (("MADE BY", "Moraxella osloensis"), ("SURVIVES DRYING", "far better than E. coli"), ("SURVIVES UV", "longer than E. coli too"))
    for i, (h1, h2) in enumerate(rows):
        d = ease_out(prog(lt, 2.4 + 0.7 * i, 3.0 + 0.7 * i))
        if d <= 0: continue
        yy = H * 0.22 + 170 + 120 * i
        _t(c, h1, x0, yy, 40, (*sc.INK, d), align="l")
        _t(c, h2, x0, yy + 44, 32, (*sc.SUB, d), align="l", font=sc.BODY)


# ------------------------------------------------------------------ fixes: what works
FIXES = [("SWAP IT ABOUT ONCE A WEEK", "the study's own advice"),
         ("SQUEEZE IT OUT, LET IT DRY", "bacteria need water to grow"),
         ("DISHWASHER, WITH THE DRYING CYCLE", "killed 99.9998% in a USDA test"),
         ("MICROWAVE IT ONLY SOAKING WET", "a dry sponge can catch fire"),
         ("RAW MEAT JUICE? PAPER TOWEL", "don't feed the sponge"),
         ("WIPE COUNTERS WITH A CLEAN CLOTH", "not with the sponge")]


def fixes(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = FIXES[:upto] if upto else FIXES
    x0, y0, rh = W * 0.14, H * 0.12, 120
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 70, 70, 16); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        k = ease_out(prog(lt, 0.5 + 0.6 * i, 0.9 + 0.6 * i))
        if k > 0:                                        # the tick draws itself
            c.new_path(); c.move_to(x0 + 16, y + 36)
            p1 = (x0 + 30, y + 52); p2 = (x0 + 56, y + 18)
            if k < 0.5: c.line_to(lerp(x0 + 16, p1[0], k * 2), lerp(y + 36, p1[1], k * 2))
            else: c.line_to(*p1); c.line_to(lerp(p1[0], p2[0], (k - 0.5) * 2), lerp(p1[1], p2[1], (k - 0.5) * 2))
            c.set_source_rgba(*acc, q); c.set_line_width(9); c.set_line_cap(1); c.stroke()
        if labels:
            _t(c, h1, x0 + 110, y + 42, 46, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 110, y + 84, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"cube": cube, "home": home, "census": census, "swabs": swabs, "dense": dense, "double": double,
       "regrow": regrow, "smell": smell, "fixes": fixes}
