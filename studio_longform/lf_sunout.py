# -*- coding: utf-8 -*-
"""Sun-goes-dark visuals drawn in cairo (used by topics/sunout.py via viz=..., options in vopt={...}).

  delay    - the last sunlight still in flight: the Sun goes dark, a light front keeps travelling, a clock runs to
             8 min 20 s (1 AU / c = 499 s). vopt planets=True: the order the lights go out in our sky
             (Moon ~8 min 21 s; Jupiter ~1.5 h; Saturn ~2.5 h; Neptune ~8 h; average distances).
  orbit    - Earth keeps circling a dark Sun (its gravity stays). vopt vanish=True: if the Sun's mass vanished too,
             Earth would keep orbiting for 8 min 20 s (gravity travels at light speed, GW170817), then fly off
             in a straight line.
  budget   - sunlight Earth intercepts (~173,000 TW) vs heat from Earth's interior (~47 TW, Davies & Davies 2010):
             one square of inner heat for every ~3,700 of sunlight.
  cool     - the cooling curve on a log time axis (Stevenson, Caltech; Popular Science): about 15 C now,
             below -18 C in a week, about -73 C in a year, about 30 to 35 K (-240 C) after millions of years.
  ice      - an ocean cross-section: an ice lid forms and thickens; the liquid ocean below stays insulated, a vent
             keeps glowing at the bottom.
  food     - the food web switching off: plants (weeks), plant-eaters, hunters; big trees hang on for decades.
  refuge   - who could keep going: microbes deep in the crust, vent life, people on geothermal / nuclear heat
             (Iceland heats about 9 in 10 homes with geothermal water).
  freeze   - the long cold: a thermometer in kelvin; oxygen freezes at 54 K, nitrogen at 63 K, so the air
             itself snows out above the final ~35 K. vopt calc=True shows the balance: T = (q / sigma)^(1/4).
  photon   - why the Sun can't switch off overnight: energy from the core takes over 100,000 years to work its way
             out (random walk), then 8 minutes to reach us.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
SUN = (1.00, 0.62, 0.20)
ICE = (0.70, 0.88, 1.00)
CYAN = (0.40, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.55, 0.60, 0.68)
EARTHB = (0.25, 0.50, 0.95)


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


def _sun(c, x, y, r, lit):
    """lit 1 = shining, 0 = a dark, faintly red ember of a disc."""
    if lit > 0: _glow(c, x, y, r * 3.0, SUN, 0.55 * lit)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgb(0, lerp(0.16, 1.0, lit), lerp(0.08, 0.92, lit), lerp(0.08, 0.55, lit))
    g.add_color_stop_rgb(1, lerp(0.10, 1.0, lit), lerp(0.05, 0.52, lit), lerp(0.06, 0.12, lit))
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()
    if lit < 1:
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.5, 0.2, 0.15, 0.5 * (1 - lit)); c.set_line_width(3); c.stroke()


def _earth(c, x, y, r, lit, cold=0.0):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    base = (lerp(0.06, EARTHB[0], lit), lerp(0.08, EARTHB[1], lit), lerp(0.14, EARTHB[2], lit))
    if cold > 0:
        base = tuple(lerp(b, i * 0.8, cold) for b, i in zip(base, ICE))
    c.set_source_rgb(*base); c.fill()
    rng = random.Random(4)
    for k in range(5):
        a0 = rng.uniform(0, 6.28); rr = rng.uniform(0.2, 0.6) * r
        cx, cy = x + math.cos(a0) * r * 0.45, y + math.sin(a0) * r * 0.45
        c.new_path(); c.arc(cx, cy, rr * 0.5, 0, 2 * math.pi)
        col = (lerp(0.08, 0.30, lit), lerp(0.10, 0.62, lit), lerp(0.08, 0.30, lit))
        if cold > 0: col = tuple(lerp(cc, 0.92, cold) for cc in col)
        c.set_source_rgb(*col); c.fill()


def _stars(c, a, seed=3, n=160):
    if a <= 0: return
    rng = random.Random(seed)
    for k in range(n):
        x, y, r = rng.uniform(0, W), rng.uniform(0, H * 0.85), rng.uniform(0.8, 2.4)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * rng.uniform(0.3, 0.9)); c.fill()


# ------------------------------------------------------------------ delay: 8 minutes 20 seconds
LIGHTS = [("THE MOON", "8 MIN 21 S"), ("JUPITER", "ABOUT 1.5 HOURS"), ("SATURN", "ABOUT 2.5 HOURS"),
          ("NEPTUNE", "ABOUT 8 HOURS")]


def delay(c, lt, dur, key="cold", labels=True, planets=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if planets:
        if labels:
            _t(c, "AFTER THE SUN GOES DARK, THE LIGHTS IN OUR SKY GO OUT ONE BY ONE", W / 2, 140, 38, (*sc.INK, a))
        x0, y0, rh = W * 0.18, H * 0.28, 130
        for i, (name, when) in enumerate(LIGHTS):
            q = ease_out(prog(lt, 0.5 + 0.7 * i, 1.0 + 0.7 * i))
            if q <= 0: continue
            y = y0 + rh * i
            fade = clamp(1 - prog(lt, 1.2 + 0.7 * i, 2.2 + 0.7 * i))
            _glow(c, x0, y, 50, (1.0, 0.95, 0.8), 0.6 * fade * q)
            c.new_path(); c.arc(x0, y, 24, 0, 2 * math.pi)
            c.set_source_rgba(lerp(0.15, 1, fade), lerp(0.15, 0.95, fade), lerp(0.18, 0.85, fade), q); c.fill()
            if labels:
                _t(c, name, x0 + 70, y + 16, 46, (*sc.INK, q), align="l")
                _t(c, when, W * 0.82, y + 16, 46, (*acc, q), align="r")
        b = ease_out(prog(lt, 3.6, 4.2))
        if b > 0 and labels:
            _t(c, "TIME AFTER THE SUN GOES OUT (AVERAGE DISTANCES)", W / 2, y0 + rh * 4 + 10, 28, (*sc.SUB, b))
        return
    sx, ex, y = 240, W - 260, H * 0.48
    _stars(c, 0.5 * a)
    off = lt > 0.8
    _sun(c, sx, y, 120, 0.0 if off else 1.0)
    _earth(c, ex, y, 46, 1.0)
    # the light still in flight: a bright band moving to Earth after the switch-off
    if off:
        T = max(2.0, dur - 1.6)
        f = clamp((lt - 0.8) / T)
        xa = lerp(sx + 120, ex - 46, f)
        g = cairo.LinearGradient(sx + 120, 0, xa, 0)
        g.add_color_stop_rgba(0, 1.0, 0.7, 0.3, 0.0); g.add_color_stop_rgba(1, 1.0, 0.75, 0.35, 0.0)
        c.rectangle(xa, y - 26, ex - 46 - xa, 52)
        g2 = cairo.LinearGradient(xa, 0, ex, 0)
        g2.add_color_stop_rgba(0, 1.0, 0.82, 0.45, 0.85); g2.add_color_stop_rgba(1, 1.0, 0.82, 0.45, 0.85)
        c.set_source(g2); c.fill()
        _glow(c, xa, y, 60, (1, 0.85, 0.5), 0.8)
        secs = 499 * f
        if labels:
            _t(c, "%d:%02d" % (int(secs // 60), int(secs % 60)), W / 2, y - 140, 110, (*acc, 1))
            _t(c, "THE LAST SUNLIGHT IS STILL ON ITS WAY", W / 2, y + 150, 40, (*sc.INK, ease_out(prog(lt, 1.2, 1.7))))
            if f >= 1:
                _t(c, "THEN: DARK", W / 2, y + 210, 46, (*RED, ease_out(prog(lt, 0.8 + T, 1.2 + T))))
    else:
        c.rectangle(sx + 120, y - 26, ex - 46 - sx - 120, 52); c.set_source_rgba(1.0, 0.82, 0.45, 0.85); c.fill()
    if labels:
        _t(c, "SUN", sx, y + 190, 32, (*sc.SUB, a)); _t(c, "EARTH", ex, y + 110, 32, (*sc.SUB, a))
        _t(c, "150 MILLION KM", (sx + ex) / 2, y + 290, 30, (*sc.SUB, a))


# ------------------------------------------------------------------ orbit: dark Sun, same gravity
def orbit(c, lt, dur, key="hour", labels=True, vanish=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.6 * a, seed=8)
    cx, cy, R = W * 0.42, H * 0.48, 330
    c.set_source_rgba(*sc.INK, 0.18 * a); c.set_line_width(3); c.set_dash([10, 12])
    c.new_path(); c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    w = 0.55
    if not vanish:
        _sun(c, cx, cy, 70, 0.0)
        ang = -math.pi / 2 + w * lt
        _earth(c, cx + R * math.cos(ang), cy + R * math.sin(ang), 34, 0.25)
        if labels:
            q = ease_out(prog(lt, 0.8, 1.3))
            _t(c, "DARK, BUT STILL HERE: SAME MASS, SAME PULL", W / 2, 120, 42, (*sc.INK, q))
            _t(c, "EARTH KEEPS ITS ORBIT", cx, cy + R + 90, 34, (*acc, q))
        return
    t0, tr = 0.8, 2.6                                   # Sun vanishes at t0, Earth feels it at tr
    if lt < t0:
        _sun(c, cx, cy, 70, 1.0)
    elif labels:
        _glow(c, cx, cy, 70, (1, 1, 1), 0.5 * clamp(1 - (lt - t0) / 0.5))
        # gravity's news travelling outward at light speed
        r = min(R * 1.6, (lt - t0) / (tr - t0) * R)
        c.set_source_rgba(*acc, 0.6); c.set_line_width(3); c.new_path(); c.arc(cx, cy, r, 0, 2 * math.pi); c.stroke()
    if lt < tr:
        ang = -math.pi / 2 + w * lt
        ex, ey = cx + R * math.cos(ang), cy + R * math.sin(ang)
    else:
        ang = -math.pi / 2 + w * tr
        ex0, ey0 = cx + R * math.cos(ang), cy + R * math.sin(ang)
        vx, vy = -math.sin(ang) * R * w, math.cos(ang) * R * w
        ex, ey = ex0 + vx * (lt - tr), ey0 + vy * (lt - tr)
        c.set_source_rgba(*acc, 0.7); c.set_line_width(3); c.set_dash([8, 8])
        c.move_to(ex0, ey0); c.line_to(ex0 + vx * 8, ey0 + vy * 8); c.stroke(); c.set_dash([])
    _earth(c, ex, ey, 34, 1.0 if lt < tr else 0.4)
    if labels:
        q = ease_out(prog(lt, t0 + 0.3, t0 + 0.8))
        _t(c, "IF THE SUN VANISHED ENTIRELY", W / 2, 120, 42, (*sc.INK, q))
        q2 = ease_out(prog(lt, tr, tr + 0.5))
        _t(c, "8 MIN 20 S LATER: A STRAIGHT LINE", W / 2, 172, 36, (*acc, q2))
        _t(c, "GRAVITY TRAVELS AT THE SPEED OF LIGHT", W / 2, H * 0.86, 32, (*sc.SUB, q2))


# ------------------------------------------------------------------ budget: sunlight vs Earth's own heat
def budget(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "HEAT REACHING EARTH'S SURFACE", W / 2, 130, 44, (*sc.INK, a))
    # 3,700 small squares of sunlight vs 1 of inner heat
    n, cols, s = 3700, 100, 13
    x0, y0 = W * 0.5 - cols * s / 2, 190
    shown = int(n * ease(prog(lt, 0.3, 2.4)))
    c.set_source_rgba(*SUN, 0.9)
    for k in range(shown):
        c.rectangle(x0 + (k % cols) * s, y0 + (k // cols) * s, s - 3, s - 3)
    c.fill()
    q = ease_out(prog(lt, 2.6, 3.2))
    if q > 0:
        xx, yy = x0 + cols * s + 40, y0 + 36 * s
        c.set_source_rgba(*RED, q); c.rectangle(xx, yy, s - 3, s - 3); c.fill()
        _glow(c, xx + 5, yy + 5, 40, RED, 0.6 * q)
        if labels:
            _t(c, "EARTH'S OWN HEAT", xx - 20, yy + 70, 30, (*RED, q), align="r")
    if labels:
        b = ease_out(prog(lt, 1.0, 1.5))
        _t(c, "SUNLIGHT: ABOUT 3,700 SQUARES", W * 0.28, H * 0.84, 34, (*SUN, b))
        _t(c, "HEAT FROM INSIDE THE EARTH: 1", W * 0.72, H * 0.84, 34, (*RED, q))


# ------------------------------------------------------------------ cool: the cooling curve
POINTS = [(0, 15, "NOW", "15 C"), (1, -18, "1 WEEK", "BELOW -18 C"), (2, -73, "1 YEAR", "ABOUT -73 C"),
          (3, -150, "1,000 YEARS", "COLDER STILL"), (4, -240, "MILLIONS OF YEARS", "ABOUT -240 C")]


def cool(c, lt, dur, key="week", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    pts = POINTS[:upto] if upto else POINTS
    xa, xb, ya, yb = 260, 1580, 230, H * 0.78
    X = lambda i: lerp(xa, xb, i / 4.0)
    Y = lambda tc: lerp(ya, yb, (15 - tc) / 255.0)
    c.set_source_rgba(*sc.INK, 0.5 * a); c.set_line_width(3)
    c.move_to(xa - 40, yb + 20); c.line_to(xb + 40, yb + 20); c.stroke()
    y0 = Y(0)
    c.set_dash([8, 10]); c.set_source_rgba(*CYAN, 0.6 * a); c.move_to(xa - 40, y0); c.line_to(xb + 40, y0); c.stroke(); c.set_dash([])
    if labels: _t(c, "WATER FREEZES (0 C)", xb + 40, y0 - 14, 26, (*CYAN, a), align="r")
    prog_ = ease(prog(lt, 0.4, 0.4 + 0.9 * len(pts)))
    span = prog_ * (len(pts) - 1)
    c.set_source_rgba(*acc, 0.95); c.set_line_width(6)
    for k in range(len(pts) - 1):
        if span <= k: break
        f = clamp(span - k)
        (i0, t0, _, _), (i1, t1, _, _) = pts[k], pts[k + 1]
        c.move_to(X(i0), Y(t0)); c.line_to(lerp(X(i0), X(i1), f), lerp(Y(t0), Y(t1), f)); c.stroke()
    for k, (i, tc, lab, val) in enumerate(pts):
        q = ease_out(prog(lt, 0.4 + 0.9 * k, 0.8 + 0.9 * k))
        if q <= 0: continue
        col = RED if tc > 0 else (ICE if tc > -200 else (0.75, 0.70, 1.0))
        c.new_path(); c.arc(X(i), Y(tc), 14, 0, 2 * math.pi); c.set_source_rgba(*col, q); c.fill()
        if labels:
            _t(c, val, X(i) + 20, Y(tc) - 22, 36, (*col, q), align="l")
            _t(c, lab, X(i), yb + 70, 30, (*sc.INK, q))
    if labels:
        _t(c, "AVERAGE SURFACE TEMPERATURE AFTER THE SUN GOES DARK", W / 2, 130, 38, (*sc.INK, a))
        _t(c, "ESTIMATES: D. STEVENSON, CALTECH (ROUNDED)", W / 2, 178, 26, (*sc.SUB, a))


# ------------------------------------------------------------------ ice: an insulating lid on the ocean
def ice(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    top, bot = H * 0.26, H * 0.86
    g = cairo.LinearGradient(0, top, 0, bot)
    g.add_color_stop_rgba(0, 0.06, 0.22, 0.40, a); g.add_color_stop_rgba(1, 0.01, 0.04, 0.10, a)
    c.rectangle(0, top, W, bot - top); c.set_source(g); c.fill()
    th = 120 * ease(prog(lt, 0.4, 3.0)) + 8
    c.rectangle(0, top, W, th); c.set_source_rgba(*ICE, 0.92 * a); c.fill()
    rng = random.Random(5)
    c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(2)
    for k in range(18):
        x = rng.uniform(0, W); c.move_to(x, top + 4); c.line_to(x + rng.uniform(-40, 40), top + th - 4); c.stroke()
    # sea floor + a hydrothermal vent
    c.rectangle(0, bot, W, H - bot); c.set_source_rgba(0.10, 0.08, 0.07, a); c.fill()
    vx = W * 0.70
    c.move_to(vx - 50, bot); c.line_to(vx - 16, bot - 120); c.line_to(vx + 16, bot - 120); c.line_to(vx + 50, bot); c.close_path()
    c.set_source_rgba(0.18, 0.14, 0.12, a); c.fill()
    for k in range(6):
        yy = bot - 130 - ((lt * 60 + k * 40) % 240)
        c.new_path(); c.arc(vx + math.sin(lt + k) * 20, yy, 26 + k * 3, 0, 2 * math.pi)
        c.set_source_rgba(0.35, 0.32, 0.30, 0.35 * a); c.fill()
    _glow(c, vx, bot - 120, 120, (1.0, 0.45, 0.20), 0.5 * a)
    if labels:
        q = ease_out(prog(lt, 1.0, 1.5))
        _t(c, "ICE LID: KEEPS THE HEAT IN", W * 0.25, top + th + 70, 38, (*ICE, q))
        q2 = ease_out(prog(lt, 1.8, 2.3))
        _t(c, "LIQUID OCEAN BELOW", W * 0.30, (top + bot) / 2 + 60, 42, (*CYAN, q2))
        q3 = ease_out(prog(lt, 2.6, 3.1))
        _t(c, "HOT VENTS STILL RUNNING", vx, bot - 300, 36, (*GOLD, q3))
        _t(c, "THE SKY ABOVE: BELOW FREEZING", W / 2, top - 50, 34, (*sc.SUB, a))


# ------------------------------------------------------------------ food: the food web switches off
FOOD = [("PLANTS + ALGAE", "PHOTOSYNTHESIS STOPS AT ONCE", GREEN), ("PLANT-EATERS", "RUN OUT OF FOOD", GOLD),
        ("HUNTERS", "RUN OUT OF PREY", RED), ("SCAVENGERS", "LAST, UNTIL THE COLD", GREY)]


def food(c, lt, dur, key="year", labels=True, trees=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, rh = W * 0.16, H * 0.18, 150
    for i, (h1, h2, col) in enumerate(FOOD):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.8 + 0.5 * i))
        if q <= 0: continue
        off = ease(prog(lt, 1.6 + 0.6 * i, 2.2 + 0.6 * i))
        cc = tuple(lerp(v, 0.35, off) for v in col)
        y = y0 + rh * i
        _rrect(c, x0, y, 1340, 110, 24); c.set_source_rgba(*cc, 0.20 * q); c.fill_preserve()
        c.set_source_rgba(*cc, q); c.set_line_width(4); c.stroke()
        if labels:
            _t(c, h1, x0 + 40, y + 70, 48, (*cc, q), align="l")
            _t(c, h2, x0 + 1300, y + 68, 32, (*sc.INK, q * (0.4 + 0.6 * off)), align="r")
    if trees and labels:
        q = ease_out(prog(lt, 3.8, 4.3))
        _t(c, "EXCEPT BIG TREES: SUGAR STORES COULD LAST THEM DECADES", W / 2, H * 0.84, 36, (*GREEN, q))


# ------------------------------------------------------------------ refuge: who keeps going
REFUGE = [("MICROBES DEEP IN THE ROCK", "they never needed the Sun"),
          ("LIFE AROUND HOT VENTS", "fed by chemicals from the Earth"),
          ("PEOPLE ON EARTH'S OWN HEAT", "geothermal and nuclear power, deep shelters")]


def refuge(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = REFUGE[:upto] if upto else REFUGE
    x0, y0, rh = W * 0.14, H * 0.22, 170
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 90, 90, 22); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 45, y + 64, 56, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 48, 50, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 94, 32, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ freeze: the air itself snows out
def freeze(c, lt, dur, key="million", labels=True, calc=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    tx, ty0, ty1 = W * 0.22, H * 0.16, H * 0.80
    K = lambda k: lerp(ty1, ty0, k / 300.0)
    _rrect(c, tx - 30, ty0 - 20, 60, ty1 - ty0 + 40, 30); c.set_source_rgba(1, 1, 1, 0.08 * a); c.fill()
    level = lerp(288, 35, ease(prog(lt, 0.4, 3.0)))
    _rrect(c, tx - 18, K(level), 36, ty1 - K(level) + 10, 18); c.set_source_rgba(*CYAN, 0.9 * a); c.fill()
    c.new_path(); c.arc(tx, ty1 + 30, 44, 0, 2 * math.pi); c.set_source_rgba(*CYAN, a); c.fill()
    marks = [(288, "TODAY (15 C)", sc.INK), (273, "WATER FREEZES", ICE), (63, "NITROGEN FREEZES", GOLD),
             (54, "OXYGEN FREEZES", RED), (35, "FINAL: ABOUT 35 K", acc)]
    for k, (kv, lab, col) in enumerate(marks):
        q = ease_out(prog(lt, 0.4 + 0.5 * k, 0.8 + 0.5 * k))
        if q <= 0: continue
        y = K(kv)
        ly = lerp(ty0 + 20, ty1 - 10, k / 4.0)              # labels spread evenly, leader line to the true level
        c.set_source_rgba(*col, q); c.set_line_width(3)
        c.move_to(tx + 34, y); c.line_to(tx + 70, y); c.line_to(tx + 120, ly); c.line_to(tx + 140, ly); c.stroke()
        if labels:
            _t(c, "%d K" % kv, tx + 160, ly + 12, 30, (*sc.SUB, q), align="l")
            _t(c, lab, tx + 260, ly + 12, 36 if k != 4 else 44, (*col, q), align="l")
    if calc and labels:
        q = ease_out(prog(lt, 2.6, 3.2))
        x = W * 0.62
        _rrect(c, x - 40, H * 0.22, 700, 420, 26); c.set_source_rgba(0.04, 0.06, 0.12, 0.92 * q); c.fill_preserve()
        c.set_source_rgba(*acc, 0.7 * q); c.set_line_width(3); c.stroke()
        _t(c, "HEAT OUT = HEAT FROM INSIDE", x + 310, H * 0.22 + 70, 36, (*sc.INK, q))
        import lf_math
        for tex, yy, col in ((r"$T=\left(q/\sigma\right)^{1/4}$", 170, acc), (r"$q\approx 0.09\ \mathrm{W/m^2}$", 262, sc.SUB),
                             (r"$\sigma=5.67\times10^{-8}\ \mathrm{W\,m^{-2}\,K^{-4}}$", 330, sc.SUB)):
            es = lf_math.surface(tex, color="#%02X%02X%02X" % tuple(int(v * 255) for v in col), fontsize=40 if yy == 170 else 26)
            sw, sh = es.get_width() / 2.0, es.get_height() / 2.0
            c.save(); c.translate(x + 310 - sw / 2, H * 0.22 + yy - sh / 2 - 20); c.scale(0.5, 0.5)
            c.set_source_surface(es, 0, 0); c.paint_with_alpha(q); c.restore()
        _t(c, "RESULT: ABOUT 35 K", x + 310, H * 0.22 + 395, 50, (*GOLD, q))


# ------------------------------------------------------------------ photon: the slow way out of the Sun
def photon(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.34, H * 0.50, 360
    _sun(c, cx, cy, R, 1.0)
    c.new_path(); c.arc(cx, cy, R * 0.25, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.85, 0.85 * a); c.fill()
    rng = random.Random(17)
    x, y = cx, cy
    steps = int(260 * ease(prog(lt, 0.4, 3.2)))
    c.move_to(x, y)
    for k in range(steps):
        r = math.hypot(x - cx, y - cy)
        if r > R * 0.97: break
        ang = rng.uniform(0, 2 * math.pi)
        x += math.cos(ang) * 22 + (x - cx) / max(r, 1) * 3.2
        y += math.sin(ang) * 22 + (y - cy) / max(r, 1) * 3.2
        c.line_to(x, y)
    c.set_source_rgba(0.25, 0.10, 0.05, 0.85); c.set_line_width(4); c.stroke()
    _glow(c, x, y, 24, (1, 1, 1), 0.9)
    if labels:
        q = ease_out(prog(lt, 0.6, 1.1))
        _t(c, "FROM THE CORE TO THE SURFACE:", W * 0.62, H * 0.36, 40, (*sc.INK, q), align="l")
        _t(c, "OVER 100,000 YEARS", W * 0.62, H * 0.36 + 70, 64, (*acc, q), align="l")
        q2 = ease_out(prog(lt, 2.0, 2.5))
        _t(c, "FROM THE SURFACE TO YOU:", W * 0.62, H * 0.58, 40, (*sc.INK, q2), align="l")
        _t(c, "8 MINUTES", W * 0.62, H * 0.58 + 70, 64, (*GOLD, q2), align="l")


VIZ = {"delay": delay, "orbit": orbit, "budget": budget, "cool": cool, "ice": ice, "food": food, "refuge": refuge,
       "freeze": freeze, "photon": photon}
