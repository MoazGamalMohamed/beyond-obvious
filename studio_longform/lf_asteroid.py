# -*- coding: utf-8 -*-
""""What if an asteroid hit the ocean?" visuals drawn in cairo (used by topics/asteroid.py via viz=..., vopt={...}).

  beachflash  - a beach at dusk: a flash on the horizon, then a white column rising. vopt plume=True adds the column.
  sizefreq    - how often rocks of each size hit Earth (roughly): 20 m every few decades, 100 m every ~10,000 years,
                1 km every ~500,000 years, 10 km every ~100 million years. vopt upto=N.
  impactenergy- KE = 1/2 m v^2 (lf_math), worked for a 100 m stony asteroid at 17 km/s: about 50 megatons.
  oceanshare  - 71 % of the surface is ocean: of 100 random impacts, about 71 land in water.
  splash      - cross-section of the ocean: the rock enters, a hole opens about 20 times wider than the rock, a
                wall of water rises, collapses, and a central jet shoots up. vopt stage=1 entry and hole only.
  wavelength  - earthquake tsunami (wave hundreds of km long, whole ocean moves) vs impact waves (short, a few km).
  shelfbreak  - short impact waves steepen and break at the edge of the continental shelf, far from the beach.
  eltanin     - Eltanin, 2.5 million years ago: a rock about 1 km or more fell into 5 km deep water and left no
                crater on the sea floor, only a stirred-up layer of debris.
  chicxulub   - 66 million years ago, a 10 km rock hit a shallow sea: first wave about 1.5 km high, waves reach
                most coastlines within 48 hours (Range et al. 2022). vopt stage=1 impact only.
  steamplume  - the impact blasts water into vapour, lifting it into the stratosphere.
  dartorbit   - DART, 2022: Dimorphos' orbit around Didymos went from 11 h 55 min to 11 h 23 min (32 min shorter).
  coastrules  - what to do on a coast: sea pulls back or a warning -> go inland and uphill, waves come in a series,
                wait for the all-clear. vopt upto=N.
  asrecap     - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
SEA = (0.10, 0.32, 0.55)
DEEP = (0.04, 0.12, 0.26)
SAND = (0.80, 0.70, 0.50)
ROCK = (0.45, 0.42, 0.40)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _math(c, tex, x, y, fs, col, a):
    if a <= 0: return
    import lf_math
    es = lf_math.surface(tex, color="#%02X%02X%02X" % tuple(int(v * 255) for v in col), fontsize=fs)
    sw, sh = es.get_width() / 2.0, es.get_height() / 2.0
    c.save(); c.translate(x - sw / 2, y - sh / 2); c.scale(0.5, 0.5)
    c.set_source_surface(es, 0, 0); c.paint_with_alpha(a); c.restore()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, 0.9 * a); g.add_color_stop_rgba(0.35, *col, 0.35 * a); g.add_color_stop_rgba(1, *col, 0.0)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _rock(c, x, y, r, a, rot=0.0, seed=4):
    rnd = random.Random(seed)
    c.save(); c.translate(x, y); c.rotate(rot)
    n = 11
    for i in range(n + 1):
        ang = 2 * math.pi * i / n; rr = r * (0.80 + 0.25 * rnd.random())
        (c.move_to if i == 0 else c.line_to)(rr * math.cos(ang), rr * math.sin(ang))
    c.close_path(); c.set_source_rgba(*ROCK, a); c.fill_preserve()
    c.set_source_rgba(0.2, 0.18, 0.17, a); c.set_line_width(3); c.stroke()
    for k in range(3):
        c.arc(r * 0.3 * math.cos(k * 2.1), r * 0.3 * math.sin(k * 2.1), r * 0.14, 0, 2 * math.pi)
        c.set_source_rgba(0.32, 0.30, 0.29, a); c.fill()
    c.restore()


def _wave_path(c, x0, x1, base, f, lt=0.0, step=8):
    c.move_to(x0, H)
    x = x0
    while x <= x1:
        c.line_to(x, base - f(x)); x += step
    c.line_to(x1, H); c.close_path()


# ------------------------------------------------------------------ beachflash
def beachflash(c, lt, dur, key="cold", labels=True, plume=False):
    a = ease_out(prog(lt, 0.0, 0.6))
    hy = H * 0.52
    g = cairo.LinearGradient(0, 0, 0, hy)
    g.add_color_stop_rgba(0, 0.10, 0.12, 0.28, a); g.add_color_stop_rgba(1, 0.95, 0.55, 0.35, a)
    c.rectangle(0, 0, W, hy); c.set_source(g); c.fill()
    c.rectangle(0, hy, W, H * 0.30); c.set_source_rgba(*SEA, a); c.fill()
    for k in range(6):                                  # glints on the water
        y = hy + 18 + 28 * k
        c.move_to(W * 0.5 - 300 + 30 * k, y); c.line_to(W * 0.5 + 300 - 30 * k, y)
        c.set_source_rgba(1.0, 0.75, 0.5, 0.25 * a * (0.6 + 0.4 * math.sin(lt * 2 + k))); c.set_line_width(3); c.stroke()
    c.move_to(0, H * 0.82)                              # beach
    for i in range(0, W + 60, 60):
        c.line_to(i, H * 0.80 + 10 * math.sin(i * 0.01 + lt * 0.8))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(*SAND, a); c.fill()
    fl = ease_out(prog(lt, 1.0, 1.3)) * (1 - ease(prog(lt, 1.3, 3.0)))
    if fl > 0:
        _glow(c, W * 0.62, hy, 600 * fl + 50, (1.0, 0.95, 0.85), fl)
        c.set_source_rgba(1, 1, 1, 0.35 * fl); c.paint()
    if plume and lt > 1.2:
        q = ease_out(prog(lt, 1.2, 5.0))
        x = W * 0.62
        c.move_to(x - 30, hy); c.curve_to(x - 40, hy - 200 * q, x - 80 - 60 * q, hy - 380 * q, x - 120 * q, hy - 440 * q)
        c.curve_to(x, hy - 520 * q, x + 120 * q, hy - 440 * q, x + 120 * q, hy - 440 * q)
        c.curve_to(x + 80 + 60 * q, hy - 380 * q, x + 40, hy - 200 * q, x + 30, hy); c.close_path()
        c.set_source_rgba(0.95, 0.95, 0.98, 0.85 * a); c.fill()
    if labels and plume:
        q = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "A COLUMN OF WATER AND STEAM", W * 0.30, H * 0.14, 38, (*sc.INK, q))


# ------------------------------------------------------------------ sizefreq
SIZES = [("20 M", "ABOUT EVERY 50 TO 100 YEARS", "EXPLODES HIGH IN THE AIR", 0.12),
         ("100 M", "ABOUT EVERY 10,000 YEARS", "DESTROYS A CITY-SIZED AREA", 0.30),
         ("1 KM", "ABOUT EVERY 500,000 YEARS", "A GLOBAL DISASTER", 0.62),
         ("10 KM", "ABOUT EVERY 100 MILLION YEARS", "THE DINOSAUR KILLER", 1.0)]


def sizefreq(c, lt, dur, key="hour", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SIZES[:upto] if upto else SIZES
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "HOW OFTEN ROCKS THIS BIG HIT EARTH (ROUGHLY)", W / 2, 110, 42, (*sc.INK, a))
    for i, (sz, often, what, f) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
        if q <= 0: continue
        y = H * 0.22 + 175 * i
        _rock(c, W * 0.14, y + 60, 18 + 52 * f * q, q, rot=lt * 0.3 + i, seed=i + 2)
        if labels:
            _t(c, sz, W * 0.24, y + 76, 58, (*acc, q), align="l")
            _t(c, often, W * 0.40, y + 58, 40, (*sc.INK, q), align="l")
            _t(c, what, W * 0.40, y + 100, 28, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ impactenergy
def impactenergy(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x = lerp(W * 0.05, W * 0.24, (lt * 0.15) % 1.0)
    _rock(c, x, H * 0.30, 70, a, rot=lt * 0.5)
    for k in range(5):
        c.move_to(x - 90 - 60 * k, H * 0.30 + (k - 2) * 22); c.line_to(x - 160 - 90 * k, H * 0.30 + (k - 2) * 22)
        c.set_source_rgba(*ORANGE, 0.5 * a / (k + 1)); c.set_line_width(5); c.stroke()
    if labels:
        _t(c, "THE ENERGY OF MOTION", W * 0.62, 110, 44, (*sc.INK, a))
        q = ease_out(prog(lt, 0.4, 1.0))
        _math(c, r"$E=\dfrac{1}{2}\,m\,v^2$", W * 0.62, H * 0.27, 70, acc, q)
        _math(c, r"$m$: mass of the rock   $v$: its speed", W * 0.62, H * 0.40, 28, sc.SUB, q)
        q2 = ease_out(prog(lt, 1.8, 2.4))
        _t(c, "A 100 M ROCK AT 17 KM/S", W * 0.62, H * 0.54, 40, (*sc.INK, q2))
        q3 = ease_out(prog(lt, 2.8, 3.4))
        _t(c, "ABOUT 50 MEGATONS", W * 0.62, H * 0.66, 72, (*acc, q3))
        _t(c, "ABOUT AS MUCH AS THE BIGGEST BOMB EVER TESTED", W * 0.62, H * 0.74, 26, (*sc.SUB, q3), font=sc.BODY)


# ------------------------------------------------------------------ oceanshare
def oceanshare(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.34, H * 0.50, 330
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*SEA, a); c.fill()
    c.save(); c.arc(cx, cy, R, 0, 2 * math.pi); c.clip()
    rnd = random.Random(3)
    land = []
    for k in range(7):                                  # rough continents
        x = cx + rnd.uniform(-R, R) * 0.8; y = cy + rnd.uniform(-R, R) * 0.8
        rot, rr = rnd.random() * 3, rnd.uniform(60, 130)
        land.append((x, y, rot, rr))
        c.save(); c.translate(x, y); c.rotate(rot); c.scale(1.0, 0.6)
        c.arc(0, 0, rr, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.35, 0.55, 0.35, a); c.fill()
    c.restore()

    def on_land(px, py):
        for (x, y, rot, rr) in land:
            dx, dy = px - x, py - y
            u = dx * math.cos(rot) + dy * math.sin(rot); v = -dx * math.sin(rot) + dy * math.cos(rot)
            if (u / rr) ** 2 + (v / (0.6 * rr)) ** 2 <= 1: return True
        return False
    rnd = random.Random(8)
    n = int(100 * ease(prog(lt, 0.6, 3.0)))
    for i in range(n):
        ang = rnd.random() * 2 * math.pi; rr = R * 0.95 * math.sqrt(rnd.random())
        px, py = cx + rr * math.cos(ang), cy + rr * math.sin(ang)
        col = (0.95, 0.75, 0.35) if on_land(px, py) else CYAN
        c.arc(cx + rr * math.cos(ang), cy + rr * math.sin(ang), 8, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    if labels:
        _t(c, "OF EVERY 100 IMPACTS", W * 0.72, H * 0.34, 42, (*sc.INK, a))
        q = ease_out(prog(lt, 2.4, 3.0))
        _t(c, "ABOUT 71 HIT WATER", W * 0.72, H * 0.48, 66, (*CYAN, q))
        _t(c, "BECAUSE 71 % OF EARTH IS OCEAN", W * 0.72, H * 0.56, 28, (*sc.SUB, q), font=sc.BODY)


# ------------------------------------------------------------------ splash
def splash(c, lt, dur, key="week", labels=True, stage=2):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.4))
    sy, fy = H * 0.40, H * 0.80                          # sea surface, sea floor
    cx = W / 2
    # sky + floor
    c.rectangle(0, fy, W, H - fy); c.set_source_rgba(0.30, 0.24, 0.20, a); c.fill()
    hole = ease_out(prog(lt, 1.0, 2.4))
    fall = ease(prog(lt, 2.6, 4.0)) if stage >= 2 else 0.0
    rw = 380 * hole * (1 - 0.6 * fall)                   # half-width of the hole
    rd = 220 * hole * (1 - fall)                          # depth of the hole
    wall = 260 * hole * (1 - fall)

    def surf(x):
        d = abs(x - cx)
        if d < rw: return -rd * (1 - (d / max(rw, 1)) ** 2)
        if d < rw + 220: return wall * math.exp(-((d - rw) / 90.0) ** 2)
        return 8 * math.sin(x * 0.02 + lt * 2)
    c.move_to(0, fy)
    x = 0
    while x <= W:
        c.line_to(x, sy - surf(x)); x += 6
    c.line_to(W, fy); c.close_path()
    g = cairo.LinearGradient(0, sy - 300, 0, fy)
    g.add_color_stop_rgba(0, 0.20, 0.50, 0.75, a); g.add_color_stop_rgba(1, *DEEP, a)
    c.set_source(g); c.fill()
    if lt < 1.1:                                         # the rock coming in
        q = ease(prog(lt, 0.0, 1.0))
        _rock(c, lerp(cx - 500, cx, q), lerp(0, sy, q), 34, a, rot=lt * 2)
    elif lt < 1.6:
        _glow(c, cx, sy, 300 * (1.6 - lt) * 2, (1.0, 0.9, 0.7), a)
    if stage >= 2 and fall > 0.5:                        # central jet when the hole slams shut
        j = ease_out(prog(lt, 3.4, 4.6))
        c.move_to(cx - 40, sy); c.curve_to(cx - 30, sy - 180 * j, cx - 10, sy - 250 * j, cx, sy - 280 * j)
        c.curve_to(cx + 10, sy - 250 * j, cx + 30, sy - 180 * j, cx + 40, sy); c.close_path()
        c.set_source_rgba(0.85, 0.93, 1.0, 0.9 * a); c.fill()
    if labels:
        _t(c, "THE SPLASH, SEEN FROM THE SIDE", W / 2, 90, 42, (*sc.INK, a))
        q = ease_out(prog(lt, 1.6, 2.2)) * (1 - fall)
        _t(c, "A HOLE ABOUT 20 TIMES WIDER THAN THE ROCK", W / 2, sy + 260, 32, (*acc, q))
        _t(c, "SEA FLOOR", W * 0.88, fy + 50, 26, (*sc.SUB, a), font=sc.BODY)
        if stage >= 2:
            q2 = ease_out(prog(lt, 3.6, 4.2))
            _t(c, "THE HOLE SLAMS SHUT AND THROWS UP A JET", W / 2, sy + 260, 32, (*GOLD, q2))


# ------------------------------------------------------------------ wavelength
def wavelength(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    for row, (name, lam, amp, col, note) in enumerate([
            ("EARTHQUAKE TSUNAMI", 1400.0, 26.0, CYAN, "HUNDREDS OF KM LONG: THE WHOLE OCEAN MOVES"),
            ("IMPACT WAVES", 110.0, 60.0, ORANGE, "A FEW KM LONG: THEY LOSE ENERGY FAST")]):
        y = H * (0.36 + 0.30 * row)
        q = ease_out(prog(lt, 0.3 + 1.2 * row, 0.9 + 1.2 * row))
        if q <= 0: continue
        damp = 1.0 if row == 0 else None
        c.move_to(W * 0.08, y)
        x = W * 0.08
        while x <= W * 0.92:
            d = 1.0 if row == 0 else math.exp(-(x - W * 0.08) / 700.0)
            c.line_to(x, y - amp * d * math.sin(2 * math.pi * (x / lam) - lt * 2.0)); x += 4
        c.set_source_rgba(*col, q); c.set_line_width(6); c.stroke()
        if labels:
            _t(c, name, W * 0.08, y - 90, 40, (*col, q), align="l")
            _t(c, note, W * 0.08, y + 105, 28, (*sc.INK, q), align="l", font=sc.BODY)
    if labels: _t(c, "NOT ALL TSUNAMIS ARE THE SAME", W / 2, 100, 44, (*sc.INK, a))


# ------------------------------------------------------------------ shelfbreak
def shelfbreak(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    sy = H * 0.42
    # sea floor: deep ocean on the left, a shelf, then the beach on the right
    c.move_to(0, H * 0.82); c.line_to(W * 0.50, H * 0.82); c.line_to(W * 0.58, H * 0.52); c.line_to(W * 0.86, H * 0.49)
    c.line_to(W, sy - 40); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(0.30, 0.24, 0.20, a); c.fill()
    p = (lt * 0.18) % 1.0
    xw = lerp(W * 0.02, W * 0.66, p)

    def f(x):
        d = x - xw
        steep = 1.0 + 2.5 * clamp((xw - W * 0.52) / (W * 0.08), 0, 1)
        h = 70 * steep * math.exp(-(d / (120 / steep)) ** 2)
        if xw > W * 0.58: h *= max(0.15, 1 - (xw - W * 0.58) / (W * 0.08))
        return h + 6 * math.sin(x * 0.03 + lt * 2)
    _wave_path(c, 0, W * 0.98, sy, f)
    c.set_source_rgba(0.18, 0.45, 0.70, 0.9 * a); c.fill()
    c.move_to(0, H * 0.82); c.line_to(W * 0.50, H * 0.82); c.line_to(W * 0.58, H * 0.52); c.line_to(W * 0.86, H * 0.49)
    c.line_to(W, sy - 40); c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(0.30, 0.24, 0.20, a); c.fill()
    if xw > W * 0.56:                                    # breaking: white foam
        q = clamp((xw - W * 0.56) / (W * 0.06), 0, 1)
        rnd = random.Random(int(lt * 10))
        for k in range(40):
            c.arc(xw + rnd.uniform(-60, 80), sy - rnd.uniform(0, 160) * (1 - 0.5 * q), rnd.uniform(4, 12), 0, 2 * math.pi)
            c.set_source_rgba(1, 1, 1, 0.8 * a); c.fill()
    if labels:
        _t(c, "THE WAVE BREAKS FAR OUT TO SEA", W / 2, 100, 44, (*sc.INK, a))
        _t(c, "DEEP OCEAN", W * 0.20, H * 0.92, 28, (*sc.SUB, a), font=sc.BODY)
        _t(c, "CONTINENTAL SHELF", W * 0.72, H * 0.62, 28, (*sc.SUB, a), font=sc.BODY)
        _t(c, "BEACH", W * 0.95, sy - 70, 28, (*GOLD, a), font=sc.BODY)


# ------------------------------------------------------------------ eltanin
def eltanin(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    sy, fy = H * 0.26, H * 0.80
    g = cairo.LinearGradient(0, sy, 0, fy)
    g.add_color_stop_rgba(0, 0.18, 0.45, 0.70, a); g.add_color_stop_rgba(1, *DEEP, a)
    c.rectangle(0, sy, W, fy - sy); c.set_source(g); c.fill()
    c.rectangle(0, fy, W, H - fy); c.set_source_rgba(0.30, 0.24, 0.20, a); c.fill()
    q = ease(prog(lt, 0.3, 1.6))
    if q < 1:
        _rock(c, W / 2, lerp(-60, sy, q), 30, a, rot=lt)
    else:
        rnd = random.Random(5)                           # debris raining down to the floor
        for k in range(60):
            t = (lt * 0.3 + rnd.random()) % 1.0
            c.arc(W / 2 + rnd.uniform(-400, 400), lerp(sy + 40, fy - 6, t), 3, 0, 2 * math.pi)
            c.set_source_rgba(0.8, 0.7, 0.6, 0.7 * a); c.fill()
        c.rectangle(W / 2 - 500, fy - 14, 1000, 14); c.set_source_rgba(0.55, 0.42, 0.30, a); c.fill()
    if labels:
        _t(c, "ELTANIN: 2.5 MILLION YEARS AGO", W / 2, 90, 44, (*sc.INK, a))
        _t(c, "5 KM OF WATER", W * 0.12, (sy + fy) / 2, 32, (*CYAN, a), align="l")
        c.move_to(W * 0.10, sy + 10); c.line_to(W * 0.10, fy - 10); c.set_source_rgba(*CYAN, a); c.set_line_width(3); c.stroke()
        q2 = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "NO CRATER. JUST A LAYER OF DEBRIS", W / 2, fy + 80, 36, (*GOLD, q2))


# ------------------------------------------------------------------ chicxulub
def chicxulub(c, lt, dur, key="k1000", labels=True, stage=2):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.36, H * 0.52, 340
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*SEA, a); c.fill()
    c.save(); c.arc(cx, cy, R, 0, 2 * math.pi); c.clip()
    for (x, y, rx, ry, rot) in [(-120, -120, 150, 90, 0.4), (60, 120, 110, 150, 0.2), (180, -60, 120, 80, -0.3)]:
        c.save(); c.translate(cx + x, cy + y); c.rotate(rot); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.40, 0.52, 0.32, a); c.fill()
    ix, iy = cx - 40, cy + 10
    if stage >= 2:
        for k in range(4):
            r = ((lt * 0.25 + k * 0.25) % 1.0) * R * 1.6
            c.arc(ix, iy, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.6 * (1 - r / (R * 1.6)) * a); c.set_line_width(5); c.stroke()
    c.restore()
    _glow(c, ix, iy, 80 + 20 * math.sin(lt * 4), ORANGE, a)
    if labels:
        _t(c, "CHICXULUB: 66 MILLION YEARS AGO", W / 2, 90, 44, (*sc.INK, a))
        _t(c, "A ROCK ABOUT 10 KM WIDE", W * 0.74, H * 0.32, 40, (*acc, a))
        _t(c, "INTO A SHALLOW SEA", W * 0.74, H * 0.38, 30, (*sc.SUB, a), font=sc.BODY)
        if stage >= 2:
            q = ease_out(prog(lt, 1.2, 1.8))
            _t(c, "FIRST WAVE: ABOUT 1.5 KM HIGH", W * 0.74, H * 0.52, 40, (*sc.INK, q))
            q2 = ease_out(prog(lt, 2.4, 3.0))
            _t(c, "MOST COASTS HIT WITHIN 48 HOURS", W * 0.74, H * 0.62, 36, (*GOLD, q2))


# ------------------------------------------------------------------ steamplume
def steamplume(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    sy = H * 0.78
    g = cairo.LinearGradient(0, 0, 0, sy)
    g.add_color_stop_rgba(0, 0.02, 0.03, 0.10, a); g.add_color_stop_rgba(1, 0.20, 0.30, 0.50, a)
    c.rectangle(0, 0, W, sy); c.set_source(g); c.fill()
    c.rectangle(0, sy, W, H - sy); c.set_source_rgba(*SEA, a); c.fill()
    for y, lab in [(H * 0.62, "PLANES FLY HERE: ABOUT 10 KM"), (H * 0.30, "STRATOSPHERE: 15 TO 50 KM")]:
        c.set_dash([12, 10]); c.move_to(W * 0.06, y); c.line_to(W * 0.94, y)
        c.set_source_rgba(*GREY, 0.6 * a); c.set_line_width(2); c.stroke(); c.set_dash([])
        if labels: _t(c, lab, W * 0.94, y - 14, 26, (*sc.SUB, a), align="r", font=sc.BODY)
    q = ease_out(prog(lt, 0.3, 4.0))
    rnd = random.Random(2)
    for k in range(70):
        t = rnd.random()
        y = lerp(sy, lerp(sy, H * 0.18, q), t)
        x = W * 0.40 + rnd.uniform(-60, 60) * (1 + 3 * t * q) + 20 * math.sin(lt + k)
        r = 30 + 60 * t * q
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.92, 0.94, 0.98, 0.10 * a); c.fill()
    if labels:
        q2 = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "WATER BLASTED INTO VAPOUR", W * 0.72, H * 0.42, 40, (*sc.INK, q2))
        _t(c, "UP INTO THE STRATOSPHERE", W * 0.72, H * 0.48, 32, (*CYAN, q2))


# ------------------------------------------------------------------ dartorbit
def dartorbit(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.34, H * 0.52
    _rock(c, cx, cy, 120, a, rot=lt * 0.2, seed=7)
    q = ease(prog(lt, 1.5, 3.0))
    rx, ry = lerp(330, 300, q), lerp(140, 128, q)
    c.save(); c.translate(cx, cy); c.scale(1, ry / rx); c.arc(0, 0, rx, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(3); c.stroke()
    ang = lt * 0.9
    mx, my = cx + rx * math.cos(ang), cy + ry * math.sin(ang)
    _rock(c, mx, my, 26, a, rot=lt, seed=9)
    if 1.2 < lt < 1.8:
        _glow(c, mx, my, 120, (1.0, 0.9, 0.7), a)
    if labels:
        _t(c, "DART, 2022: WE MOVED AN ASTEROID", W / 2, 100, 44, (*sc.INK, a))
        _t(c, "DIDYMOS", cx, cy + 190, 30, (*sc.SUB, a), font=sc.BODY)
        _t(c, "ONE TRIP AROUND, BEFORE", W * 0.76, H * 0.34, 32, (*sc.INK, a))
        _t(c, "11 H 55 MIN", W * 0.76, H * 0.42, 60, (*GREY, a))
        q2 = ease_out(prog(lt, 2.0, 2.6))
        _t(c, "AFTER", W * 0.76, H * 0.54, 32, (*sc.INK, q2))
        _t(c, "11 H 23 MIN", W * 0.76, H * 0.62, 60, (*acc, q2))
        _t(c, "32 MINUTES SHORTER", W * 0.76, H * 0.70, 32, (*GOLD, q2))


# ------------------------------------------------------------------ coastrules
RULES = [("THE SEA PULLS BACK, OR A WARNING", "DON'T GO TO LOOK"), ("GO INLAND AND UPHILL", "AS HIGH AND AS FAR AS YOU CAN"),
         ("WAVES COME IN A SERIES", "THE FIRST IS OFTEN NOT THE BIGGEST"), ("WAIT FOR THE ALL-CLEAR", "FROM LOCAL OFFICIALS")]


def coastrules(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = RULES[:upto] if upto else RULES
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF A TSUNAMI IS COMING", x0, y0 - 30, 44, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ asrecap
ASROWS = [("SMALL ROCKS EXPLODE IN THE AIR", "THEY NEVER REACH THE WATER"), ("BIG ONES DIG A HOLE IN THE SEA", "AND THROW UP A WALL OF WATER"),
          ("IMPACT WAVES FADE FAST", "THEY BREAK FAR OUT ON THE SHELF"), ("ONLY GIANTS GO GLOBAL", "AND WE'RE LEARNING TO STOP THEM")]


def asrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = ASROWS[:upto] if upto else ASROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF AN ASTEROID HITS THE OCEAN", x0, y0 - 30, 44, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"beachflash": beachflash, "sizefreq": sizefreq, "impactenergy": impactenergy, "oceanshare": oceanshare,
       "splash": splash, "wavelength": wavelength, "shelfbreak": shelfbreak, "eltanin": eltanin,
       "chicxulub": chicxulub, "steamplume": steamplume, "dartorbit": dartorbit, "coastrules": coastrules,
       "asrecap": asrecap}
