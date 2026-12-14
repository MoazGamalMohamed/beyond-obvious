# -*- coding: utf-8 -*-
"""Black-hole visuals drawn in cairo (used by topics/blackhole.py via viz=..., options in vopt={...}).

Numbers are computed from r_s = 2GM/c^2 (Schwarzschild radius) and rounded on screen:
  Earth mass -> 9 mm; 1 Sun -> 3 km; 10 Suns -> 30 km; Sgr A* (about 4 million Suns) -> about 12 million km
  (a fifth of Mercury's orbit); M87* (6.5 billion Suns) -> about 130 AU (several times Neptune's orbit).

  hole     - a black hole with its glowing disk, the bright photon ring, and the far side of the disk bent up
             over the top by gravity. vopt spin=True adds the brighter approaching side.
  sizes    - horizon sizes on one ladder. vopt upto=N shows the first N rows.
  formula  - r_s = 2GM/c^2 and the rule of thumb: about 3 km of horizon radius per Sun of mass.
  tidal    - spaghettification: the pull on your feet beats the pull on your head. vopt big=True: at a giant
             black hole the two pulls are almost equal at the horizon.
  tear     - where a 10-Sun black hole tears a person apart (~1,700 km out, where the head-to-foot difference
             reaches about 100 g) versus where its horizon is (30 km).
  clocks   - your watch ticks normally as you fall; seen from outside you slow, redden and fade at the edge.
  swap     - replace the Sun with a black hole of the same mass: Earth's orbit doesn't change.
  inside   - the longest you could last between the horizon and the centre: 10 Suns < 1/1000 s, Sgr A* about
             a minute, M87* about a day (pi G M / c^3).
  nearest  - the nearest known black hole, Gaia BH1, about 1,560 light-years away (Gaia, 2022).
  recap    - the payoff list. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
FIRE = (1.00, 0.55, 0.20)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
VIOL = (0.70, 0.62, 1.00)
GREY = (0.60, 0.64, 0.72)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _arrow(c, x0, y0, x1, y1, col, a, q=1.0, lw=6):
    if a <= 0 or q <= 0: return
    x1, y1 = lerp(x0, x1, q), lerp(y0, y1, q)
    c.new_path(); c.set_source_rgba(*col, a); c.set_line_width(lw)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0); hl = min(28, 0.5 * math.hypot(x1 - x0, y1 - y0) + 8)
    c.move_to(x1, y1)
    c.line_to(x1 - hl * math.cos(ang - 0.45), y1 - hl * math.sin(ang - 0.45))
    c.line_to(x1 - hl * math.cos(ang + 0.45), y1 - hl * math.sin(ang + 0.45))
    c.close_path(); c.fill()


def _stars(c, a, seed=7, n=220):
    rng = random.Random(seed)
    for _ in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.86), rng.uniform(0.8, 2.4)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * rng.uniform(0.3, 0.9)); c.fill()


def _disk(c, cx, cy, R, lt, a, spin=False, front=True):
    """Thin accretion disk seen almost edge-on, drawn as hot ellipses. front=False draws only the back half.
    spin=True brightens the left (approaching) side."""
    t0, t1 = (0.0, math.pi) if front else (math.pi, 2 * math.pi)
    for k in range(26):
        rr = R * (1.25 + 1.6 * k / 25.0)
        heat = 1 - k / 25.0
        col = (1.0, lerp(0.45, 0.92, heat), lerp(0.15, 0.70, heat))
        for half in range(8):
            u0, u1 = t0 + (t1 - t0) * half / 8.0, t0 + (t1 - t0) * (half + 1) / 8.0
            boost = (1.02 - 0.45 * math.cos((u0 + u1) / 2)) if spin else 1.0
            flick = 0.85 + 0.15 * math.sin(lt * 3 + k * 1.7 + half)
            c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.0, 0.16); c.arc(0, 0, rr, u0, u1); c.restore()
            c.set_source_rgba(*col, clamp(a * (0.25 + 0.55 * heat) * flick * boost)); c.set_line_width(5); c.stroke()


def _lensed(c, cx, cy, R, lt, a):
    """The far side of the disk, bent up over the top (and a faint image under the bottom)."""
    for k in range(18):
        rr = R * (1.15 + 1.1 * k / 17.0)
        heat = 1 - k / 17.0
        col = (1.0, lerp(0.45, 0.92, heat), lerp(0.15, 0.70, heat))
        c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.0, 0.92); c.arc(0, 0, rr, math.pi, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, a * (0.10 + 0.32 * heat)); c.set_line_width(4); c.stroke()
        c.new_path(); c.save(); c.translate(cx, cy); c.scale(1.0, 0.92); c.arc(0, 0, rr * 0.9, 0.15 * math.pi, 0.85 * math.pi); c.restore()
        c.set_source_rgba(*col, a * 0.05 * heat); c.set_line_width(3); c.stroke()


def draw_hole(c, cx, cy, R, lt, a, spin=False):
    _glow(c, cx, cy, R * 4.2, FIRE, 0.18 * a)
    _disk(c, cx, cy, R, lt, a, spin, front=False)
    _lensed(c, cx, cy, R, lt, a)
    c.new_path(); c.arc(cx, cy, R * 1.04, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.85, 0.6, 0.9 * a); c.set_line_width(4); c.stroke()
    c.new_path(); c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, a); c.fill()
    _disk(c, cx, cy, R, lt, a, spin, front=True)


# ------------------------------------------------------------------ hole: the hero shot
def hole(c, lt, dur, key="cold", labels=True, spin=False, names=False):
    a = ease_out(prog(lt, 0.0, 0.8))
    _stars(c, 0.6 * a)
    R = 150 * (1 + 0.04 * lt)
    draw_hole(c, W / 2, H * 0.44, R, lt, a, spin)
    if names and labels:
        q = ease_out(prog(lt, 1.0, 1.5))
        _arrow(c, W * 0.70, H * 0.16, W / 2 + R * 0.75, H * 0.44 - R * 0.75, GOLD, q, 1.0, lw=3)
        _t(c, "PHOTON RING: LIGHT CIRCLING THE HOLE", W * 0.70, H * 0.14, 30, (*GOLD, q), align="l")
        q2 = ease_out(prog(lt, 1.8, 2.3))
        _arrow(c, W * 0.18, H * 0.74, W / 2 - R * 2.0, H * 0.44 + 18, FIRE, q2, 1.0, lw=3)
        _t(c, "HOT GAS SWIRLING IN", W * 0.06, H * 0.79, 30, (*FIRE, q2), align="l")
        q3 = ease_out(prog(lt, 2.6, 3.1))
        _arrow(c, W * 0.26, H * 0.10, W / 2 - R * 0.9, H * 0.44 - R * 1.25, VIOL, q3, 1.0, lw=3)
        _t(c, "THE FAR SIDE, BENT INTO VIEW", W * 0.06, H * 0.08, 30, (*VIOL, q3), align="l")
        q4 = ease_out(prog(lt, 3.4, 3.9))
        _t(c, "THE SHADOW: NOTHING COMES BACK OUT", W / 2, H * 0.44 + R * 1.75, 30, (*sc.INK, q4))


# ------------------------------------------------------------------ sizes: horizon ladder
SIZES = [("THE EARTH, SQUEEZED", "9 MM", "a marble", 0.009),
         ("THE SUN", "3 KM", "a small town", 3e3),
         ("10 SUNS", "30 KM", "a big city", 3e4),
         ("SAGITTARIUS A*, OUR GALAXY'S CENTRE", "12 MILLION KM", "a fifth of Mercury's orbit", 1.27e10),
         ("M87*, 6.5 BILLION SUNS", "130 AU", "several times Neptune's orbit", 1.92e13)]


def sizes(c, lt, dur, key="hour", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = SIZES[:upto] if upto else SIZES
    if labels: _t(c, "HOW BIG IS THE EDGE? (HORIZON RADIUS)", W * 0.08, H * 0.12, 40, (*sc.INK, a), align="l")
    x0, bwmax = W * 0.44, W * 0.48
    lo, hi = math.log10(0.009), math.log10(1.92e13)
    for i, (name, val, like, m) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
        if q <= 0: continue
        y = H * 0.22 + 120 * i
        f = 0.06 + 0.94 * (math.log10(m) - lo) / (hi - lo)
        _rrect(c, x0, y, bwmax, 56, 18); c.set_source_rgba(1, 1, 1, 0.06 * q); c.fill()
        _rrect(c, x0, y, bwmax * f * ease(prog(lt, 0.4 + 0.6 * i, 1.2 + 0.6 * i)), 56, 18)
        c.set_source_rgba(*(acc if i < 3 else GOLD), 0.9 * q); c.fill()
        if labels:
            _t(c, name, x0 - 30, y + 30, 32, (*sc.INK, q), align="r")
            _t(c, "%s: %s" % (val, like), x0 - 30, y + 66, 26, (*sc.SUB, q), align="r", font=sc.BODY)
    if labels and len(rows) > 2:
        q = ease_out(prog(lt, 0.3 + 0.6 * len(rows), 0.8 + 0.6 * len(rows)))
        _t(c, "BARS ON A LOGARITHMIC SCALE", x0, H * 0.22 + 120 * len(rows) + 10, 26, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ formula: r_s = 2GM/c^2
def formula(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    import lf_math
    rows = ((r"$r_s=\dfrac{2GM}{c^2}$", 0.30, acc, 64), (r"$M=1\ \mathrm{Sun}\ \Rightarrow\ r_s\approx 3\ \mathrm{km}$", 0.52, sc.INK, 40))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.0 * k, 0.9 + 1.0 * k))
        if q <= 0: continue
        es = lf_math.surface(tex, color="#%02X%02X%02X" % tuple(int(v * 255) for v in col), fontsize=fs)
        sw, sh = es.get_width() / 2.0, es.get_height() / 2.0
        c.save(); c.translate(W / 2 - sw / 2, H * fy - sh / 2); c.scale(0.5, 0.5)
        c.set_source_surface(es, 0, 0); c.paint_with_alpha(q); c.restore()
    if labels:
        q = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "THE SIZE OF THE POINT OF NO RETURN", W / 2, H * 0.14, 40, (*sc.INK, a))
        _t(c, "TWICE THE MASS, TWICE THE SIZE", W / 2, H * 0.68, 46, (*GOLD, q))
        _t(c, "G: GRAVITY CONSTANT   M: MASS   c: SPEED OF LIGHT", W / 2, H * 0.76, 26, (*sc.SUB, q))


# ------------------------------------------------------------------ tidal: spaghettification
def _person(c, x, y, h, a, stretch=1.0, col=(0.95, 0.92, 0.88)):
    """A little astronaut lying head-left, feet toward the hole (right); stretch lengthens and thins the body."""
    L = h * stretch; th = 1.0 / math.sqrt(stretch)
    c.save(); c.translate(x, y)
    hr = 34 * th ** 0.5
    c.new_path(); c.arc(-L * 0.5 - hr, 0, hr, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.new_path(); c.save(); c.translate(-L * 0.5 - hr + 8, 0); c.scale(0.55, 0.75); c.arc(0, 0, hr, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.25, 0.45, 0.75, a); c.fill()                                    # visor
    c.set_source_rgba(*col, a)
    _rrect(c, -L * 0.5, -40 * th, L * 0.50, 80 * th, 24 * th); c.fill()                # torso
    for s_ in (-1, 1):
        _rrect(c, -L * 0.44, s_ * 52 * th - 11 * th, L * 0.36, 22 * th, 11 * th); c.fill()       # arms
        _rrect(c, -0.02 * L, s_ * 20 * th - 13 * th, L * 0.52, 26 * th, 13 * th); c.fill()       # legs
    c.set_source_rgba(0.85, 0.35, 0.30, a); _rrect(c, -L * 0.30, -10 * th, 26, 20 * th, 6); c.fill()   # badge
    c.restore()


def tidal(c, lt, dur, key="week", labels=True, big=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    hx, hy = W * 0.86, H * 0.45
    R = 110 if not big else 900
    c.new_path(); c.arc(hx + (0 if not big else 820), hy, R, 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, a); c.fill_preserve()
    c.set_source_rgba(1.0, 0.8, 0.5, 0.8 * a); c.set_line_width(4); c.stroke()
    q = ease(prog(lt, 0.8, 3.2))
    st = 1.0 if big else 1.0 + 2.4 * q
    px = W * 0.38 + (0 if big else 140 * q)
    _person(c, px, hy, 220, a, stretch=st)
    if labels:
        L = 220 * st
        head_x, feet_x = px - L * 0.5 - 30, px + L * 0.05 + L * 0.45
        hp, fp = (120, 120 * 1.0002) if big else (90, 90 + 260 * q)
        _arrow(c, head_x, hy - 120, head_x + hp, hy - 120, CYAN, a, 1.0)
        _arrow(c, feet_x - 40, hy + 120, feet_x - 40 + fp, hy + 120, RED, a, 1.0)
        _t(c, "PULL ON YOUR HEAD", head_x, hy - 150, 32, (*CYAN, a), align="l")
        _t(c, "PULL ON YOUR FEET", feet_x - 40, hy + 180, 32, (*RED, a), align="l")
        b = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "ALMOST EXACTLY EQUAL: YOU FEEL NOTHING" if big else "THE DIFFERENCE STRETCHES YOU",
           W * 0.40, H * 0.16, 46, ((GREEN if big else GOLD) + (b,)))
        if not big: _t(c, "PHYSICISTS REALLY CALL IT SPAGHETTIFICATION", W * 0.40, H * 0.16 + 50, 28, (*sc.SUB, b))


# ------------------------------------------------------------------ tear: where you're torn apart
def tear(c, lt, dur, key="week", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "A BLACK HOLE OF 10 SUNS", W / 2, H * 0.12, 42, (*sc.INK, a))
    cx, cy, km = W * 0.14, H * 0.48, (W * 0.78) / 1900.0
    q = ease(prog(lt, 0.4, 1.8))
    r1 = 1740 * km * q
    c.new_path(); c.arc(cx, cy, r1, -0.35, 0.35); c.line_to(cx, cy); c.close_path(); c.set_source_rgba(*RED, 0.18 * a); c.fill()
    c.new_path(); c.arc(cx, cy, r1, -0.35, 0.35); c.set_source_rgba(*RED, a); c.set_line_width(5); c.stroke()
    c.new_path(); c.arc(cx, cy, max(4, 30 * km), 0, 2 * math.pi); c.set_source_rgba(0, 0, 0, a); c.fill_preserve()
    c.set_source_rgba(1.0, 0.85, 0.6, a); c.set_line_width(3); c.stroke()
    _glow(c, cx, cy, 60, FIRE, 0.4 * a)
    if labels:
        q2 = ease_out(prog(lt, 1.6, 2.1))
        _t(c, "TORN APART HERE: ABOUT 1,700 KM OUT", cx + r1 * 0.55, cy - 140, 38, (*RED, q2))
        _t(c, "HEAD-TO-FOOT PULL DIFFERENCE ABOUT 100 G", cx + r1 * 0.55, cy - 95, 26, (*sc.SUB, q2))
        q3 = ease_out(prog(lt, 2.4, 2.9))
        _arrow(c, cx + 180, cy + 150, cx + 14, cy + 10, GOLD, q3, 1.0, lw=4)
        _t(c, "THE EDGE: 30 KM", cx + 190, cy + 170, 38, (*GOLD, q3), align="l")
        _t(c, "YOU NEVER REACH IT IN ONE PIECE", cx + 190, cy + 215, 28, (*sc.INK, q3), align="l")


# ------------------------------------------------------------------ clocks: inside view vs outside view
def _clock(c, x, y, r, ang, a, col):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.08 * a); c.fill_preserve()
    c.set_source_rgba(*col, a); c.set_line_width(5); c.stroke()
    for k in range(12):
        t = k * math.pi / 6
        c.move_to(x + 0.82 * r * math.sin(t), y - 0.82 * r * math.cos(t)); c.line_to(x + 0.95 * r * math.sin(t), y - 0.95 * r * math.cos(t))
    c.stroke()
    c.set_line_width(7); c.move_to(x, y); c.line_to(x + 0.75 * r * math.sin(ang), y - 0.75 * r * math.cos(ang)); c.stroke()


def clocks(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    # your own watch: steady
    _clock(c, W * 0.27, H * 0.42, 150, lt * 2.0, a, GREEN)
    # seen from outside: slows to a stop and reddens
    tau = 1 - math.exp(-lt / 1.6)
    ang = 2.0 * 1.6 * tau
    red = clamp(lt / 4.0)
    col = (lerp(0.95, 1.0, red), lerp(0.95, 0.25, red), lerp(0.95, 0.20, red))
    _clock(c, W * 0.73, H * 0.42, 150, ang, a * (1 - 0.75 * red), col)
    if labels:
        _t(c, "YOUR WATCH, AS YOU FALL", W * 0.27, H * 0.71, 36, (*sc.INK, a))
        _t(c, "TICKS NORMALLY", W * 0.27, H * 0.76, 32, (*GREEN, a))
        _t(c, "YOUR WATCH, SEEN BY A FRIEND FAR AWAY", W * 0.73, H * 0.71, 36, (*sc.INK, a))
        b = ease_out(prog(lt, 1.5, 2.0))
        _t(c, "SLOWER, REDDER, DIMMER, THEN GONE", W * 0.73, H * 0.76, 32, (*RED, b))


# ------------------------------------------------------------------ swap: the Sun as a black hole
def swap(c, lt, dur, key="payoff", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, seed=3)
    cx, cy, R = W * 0.5, H * 0.45, 300
    c.new_path(); c.save(); c.translate(cx, cy); c.scale(1, 0.55); c.arc(0, 0, R, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, 0.25 * a); c.set_line_width(3); c.set_dash([10, 10]); c.stroke(); c.set_dash([])
    m = ease(prog(lt, 1.0, 2.0))
    _glow(c, cx, cy, 200 * (1 - m), GOLD, 0.8 * a * (1 - m))
    c.new_path(); c.arc(cx, cy, lerp(70, 10, m), 0, 2 * math.pi)
    c.set_source_rgba(lerp(1.0, 0.0, m), lerp(0.85, 0.0, m), lerp(0.35, 0.0, m), a); c.fill()
    if m > 0.9:
        c.new_path(); c.arc(cx, cy, 11, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.8, 0.5, a); c.set_line_width(2); c.stroke()
    ang = lt * 0.9
    ex, ey = cx + R * math.cos(ang), cy + R * 0.55 * math.sin(ang)
    c.new_path(); c.arc(ex, ey, 22, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.6, 1.0, a); c.fill()
    if labels:
        _t(c, "THE SUN" if m < 0.5 else "A BLACK HOLE OF THE SAME MASS (6 KM ACROSS)", cx, cy - 110, 34, (*sc.INK, a))
        _t(c, "EARTH", ex, ey - 36, 28, (*sc.SUB, a))
        b = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "SAME MASS, SAME PULL, SAME ORBIT", cx, H * 0.82, 46, (*GREEN, b))


# ------------------------------------------------------------------ inside: the last moments
def inside(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "LONGEST YOU COULD LAST INSIDE THE EDGE", W / 2, H * 0.13, 42, (*sc.INK, a))
    rows = [("10 SUNS", "LESS THAN 1/1000 OF A SECOND", 0.06, RED),
            ("SAGITTARIUS A*", "ABOUT A MINUTE", 0.45, acc),
            ("M87*", "ABOUT A DAY", 0.95, GOLD)]
    for i, (n, v, f, col) in enumerate(rows):
        q = ease(prog(lt, 0.4 + 0.8 * i, 1.2 + 0.8 * i))
        if q <= 0: continue
        y = H * 0.25 + 170 * i; x0, bw = W * 0.30, W * 0.60
        _rrect(c, x0, y, bw, 70, 20); c.set_source_rgba(1, 1, 1, 0.06 * q); c.fill()
        _rrect(c, x0, y, max(30, bw * f * q), 70, 20); c.set_source_rgba(*col, 0.9); c.fill()
        if labels:
            _t(c, n, x0 - 30, y + 50, 40, (*sc.INK, q), align="r")
            _t(c, v, x0, y + 120, 32, (*col, q), align="l")
    if labels:
        b = ease_out(prog(lt, 3.0, 3.5))
        _t(c, "BAR LENGTHS NOT TO SCALE", W * 0.90, H * 0.80, 24, (*sc.SUB, b), align="r")


# ------------------------------------------------------------------ nearest: Gaia BH1
def nearest(c, lt, dur, key="payoff", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.5 * a, seed=11)
    x0, x1, y = W * 0.12, W * 0.86, H * 0.50
    q = ease(prog(lt, 0.5, 2.2))
    c.set_source_rgba(1, 1, 1, 0.6 * a); c.set_line_width(4); c.set_dash([16, 12])
    c.move_to(x0, y); c.line_to(lerp(x0, x1, q), y); c.stroke(); c.set_dash([])
    c.new_path(); c.arc(x0, y, 26, 0, 2 * math.pi); c.set_source_rgba(0.35, 0.6, 1.0, a); c.fill()
    if q >= 1:
        b = ease_out(prog(lt, 2.2, 2.7))
        draw_hole(c, x1, y, 34, lt, b)
    if labels:
        _t(c, "US", x0, y + 70, 32, (*sc.INK, a))
        b = ease_out(prog(lt, 2.2, 2.7))
        _t(c, "GAIA BH1: THE NEAREST KNOWN BLACK HOLE", x1, y - 120, 34, (*GOLD, b), align="r")
        _t(c, "ABOUT 1,560 LIGHT-YEARS", (x0 + x1) / 2, y - 30, 44, (*sc.INK, b))
        _t(c, "FOUND BY THE GAIA SPACE TELESCOPE, 2022", (x0 + x1) / 2, y + 90, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ recap
ROWS = [("SMALL BLACK HOLE", "torn into spaghetti long before the edge"),
        ("GIANT BLACK HOLE", "you cross the edge and feel nothing"),
        ("FROM OUTSIDE", "you freeze, redden and fade at the edge"),
        ("INSIDE", "every path leads to the centre")]


def recap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = ROWS[:upto] if upto else ROWS
    x0, y0, rh = W * 0.14, H * 0.16, 150
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"hole": hole, "sizes": sizes, "formula": formula, "tidal": tidal, "tear": tear, "clocks": clocks,
       "swap": swap, "inside": inside, "nearest": nearest, "recap": recap}
