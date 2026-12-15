# -*- coding: utf-8 -*-
""""What if a solar storm like 1859 hit tonight?" visuals drawn in cairo (used by topics/solarstorm.py via viz=...).

  carrington - Carrington's projection screen: the Sun's disc with a sunspot group; vopt flare=True: two white
               kernels flash out of the spots (1 Sep 1859, about 5 minutes).
  arrivals   - what reaches Earth when: light ~8 min 20 s; a typical storm cloud (CME) 1-3 days; 1859: ~17.6 h.
               vopt upto=N.
  cmespeed   - v = d / t worked out (lf_math): 150 million km / 17.6 h ~ 2,400 km/s; London to New York
               (~5,600 km) in under 3 s.
  telegraph  - a telegraph key and wire with storm sparks; vopt sky=True: the battery unplugged, messages
               still go through (Boston-Portland, about two hours).
  ovalmap    - Earth seen from above the North Pole with the aurora oval: normal ring near the Arctic Circle;
               vopt wide=True grows it toward the tropics (1859: Cuba, Hawaii).
  shield     - Earth's magnetic bubble deflecting the solar wind; vopt south=True: a south-pointing cloud field
               joins ours and energy pours in over the poles (magnetic reconnection).
  tonight    - tonight's effects checklist: aurora overhead / GPS errors + radio fade-out / satellites dragged
               down (Feb 2022: about 38 Starlinks) / the grid under strain. vopt upto=N.
  gic        - a power line between two substations; the shaking field drives a current through the ground and
               the line (geomagnetically induced current). vopt upto=1: the field change only.
  transformer- a big transformer heating up as storm current saturates its core; vopt upto=1 hides the
               "hundreds of tonnes / more than a year to build" tags.
  quebec     - 13 Mar 1989: grid collapse in about 90 s, about 6 million people, about 9 hours.
  nearmiss   - Earth's orbit, the 23 Jul 2012 storm cloud crossing it about a week behind Earth.
               vopt stage=1: the launch only.
  stodds     - estimates for a Carrington-class storm: about 1 % to about 12 % per decade.
  warning    - Sun -> L1 (1.5 million km) -> Earth: coronagraph launch alert 1-3 days, L1 field check
               15-60 minutes. vopt upto=1: the coronagraph only.
  ssrecap    - recap rows. vopt upto=N.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_sunout import _t, _rrect, _glow, _sun, _earth, _stars

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.38, 0.32)
CYAN = (0.45, 0.85, 1.00)
GREEN = (0.45, 0.95, 0.60)
PINK = (1.00, 0.52, 0.78)
GREY = (0.60, 0.64, 0.72)
BLUE = (0.35, 0.55, 1.00)
WHITE = (0.97, 0.97, 1.00)


def _b(c, s, x, y, size, rgba, align="c"):
    _t(c, s, x, y, size, rgba, align=align, font=sc.BODY)


def _math(c, tex, x, y, fs, col, a):
    if a <= 0: return
    import lf_math
    es = lf_math.surface(tex, color="#%02X%02X%02X" % tuple(int(v * 255) for v in col), fontsize=fs)
    sw, sh = es.get_width() / 2.0, es.get_height() / 2.0
    c.save(); c.translate(x - sw / 2, y - sh / 2); c.scale(0.5, 0.5)
    c.set_source_surface(es, 0, 0); c.paint_with_alpha(a); c.restore()


def _curtain(c, cx, y, w, h, lt, a, seed=1):
    """A hanging aurora curtain: green bottom fading to red top, rippling."""
    if a <= 0: return
    rnd = random.Random(seed)
    n = 60
    for k in range(n):
        f = k / (n - 1)
        x = cx - w / 2 + w * f
        yy = y + 30 * math.sin(f * 7 + lt * 0.8 + seed) + 14 * math.sin(f * 19 - lt * 1.3)
        hh = h * (0.6 + 0.4 * math.sin(f * 11 + lt * 0.6 + seed))
        g = cairo.LinearGradient(0, yy - hh, 0, yy)
        g.add_color_stop_rgba(0, 0.95, 0.30, 0.40, 0.0)
        g.add_color_stop_rgba(0.45, 0.85, 0.30, 0.45, 0.18 * a)
        g.add_color_stop_rgba(0.85, 0.35, 1.0, 0.55, 0.55 * a)
        g.add_color_stop_rgba(1, 0.35, 1.0, 0.55, 0.0)
        c.rectangle(x, yy - hh, w / n + 2, hh); c.set_source(g); c.fill()


# ------------------------------------------------------------------ carrington
def carrington(c, lt, dur, key="hour", labels=True, flare=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.32, H * 0.46, 330
    # the projection screen: a pale card with the drawn disc
    _rrect(c, cx - 420, cy - 400, 840, 800, 24); c.set_source_rgba(0.93, 0.90, 0.80, 0.95 * a); c.fill()
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0.98, 0.94, 0.78, a); c.fill_preserve()
    c.set_source_rgba(0.35, 0.28, 0.20, a); c.set_line_width(3); c.stroke()
    rnd = random.Random(6)
    sx, sy = cx + 70, cy - 60
    for k in range(9):                                     # the sunspot group
        r = rnd.uniform(8, 30)
        x, y = sx + rnd.uniform(-110, 110), sy + rnd.uniform(-55, 55)
        c.arc(x, y, r * 1.6, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.45, 0.35, 0.55 * a); c.fill()
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.18, 0.14, 0.12, a); c.fill()
    c.set_source_rgba(0.35, 0.28, 0.20, 0.5 * a); c.set_line_width(2)    # pencil grid
    for k in (-1, 0, 1):
        c.move_to(cx - R, cy + k * R * 0.5); c.line_to(cx + R, cy + k * R * 0.5); c.stroke()
    if flare:
        q = prog(lt, 0.8, 2.6)
        b = math.sin(math.pi * clamp(q, 0, 1))
        for (dx, dy) in ((-40, -20), (60, 30)):
            x, y = sx + dx + 80 * q, sy + dy - 20 * q
            _glow(c, x, y, 120 * b + 10, (1, 1, 1), a * b)
            c.arc(x, y, 18 * b + 2, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * b); c.fill()
        if labels:
            k = ease_out(prog(lt, 1.0, 1.6))
            _t(c, "1 SEPTEMBER 1859", cx + 500, cy - 120, 56, (*GOLD, k), align="l")
            _b(c, "TWO POINTS OF WHITE LIGHT", cx + 500, cy - 60, 32, (*sc.INK, k), align="l")
            _b(c, "ABOUT 5 MINUTES", cx + 500, cy - 16, 32, (*sc.SUB, k), align="l")
    elif labels:
        _t(c, "SUNSPOTS", cx + 500, cy - 80, 56, (*sc.INK, a), align="l")
        _b(c, "DRAWN BY HAND, 1859", cx + 500, cy - 24, 30, (*sc.SUB, a), align="l")


# ------------------------------------------------------------------ arrivals
AROWS = [("LIGHT FROM THE FLARE", "ABOUT 8 MINUTES", 8 / 60.0, GOLD),
         ("A TYPICAL STORM CLOUD", "1 TO 3 DAYS", 48.0, CYAN),
         ("THE 1859 STORM CLOUD", "ABOUT 17.6 HOURS", 17.6, RED)]


def arrivals(c, lt, dur, key="week", labels=True, upto=None):
    rows = AROWS[:upto] if upto else AROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = W * 0.16, W * 0.86
    _sun(c, x0 - 70, H * 0.46, 60, a)
    _earth(c, x1 + 70, H * 0.46, 40, a)
    if labels:
        _b(c, "150 MILLION KM", (x0 + x1) / 2, H * 0.16, 30, (*sc.SUB, a))
    for i, (lab, tt, hours, col) in enumerate(rows):
        y = H * 0.28 + 150 * i
        q = ease(prog(lt, 0.3 + 0.4 * i, 2.0 + 0.4 * i))
        c.set_source_rgba(*GREY, 0.35 * a); c.set_line_width(3); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
        x = lerp(x0, x1, q)
        c.set_source_rgba(*col, a); c.set_line_width(8); c.move_to(x0, y); c.line_to(x, y); c.stroke()
        _glow(c, x, y, 34, col, a); c.arc(x, y, 12, 0, 2 * math.pi); c.fill()
        if labels:
            _t(c, lab, x0, y - 26, 40, (*col, a), align="l")
            _t(c, tt, x1, y - 26, 40, (*sc.INK, ease_out(prog(lt, 1.6 + 0.4 * i, 2.2 + 0.4 * i))), align="r")


# ------------------------------------------------------------------ cmespeed
def cmespeed(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _math(c, r"$v = \frac{d}{t} = \frac{150\,000\,000\ \mathrm{km}}{17.6\ \mathrm{h}} \approx 2400\ \mathrm{km/s}$",
          W / 2, H * 0.28, 64, (0.96, 0.97, 1.0), a)
    q = ease(prog(lt, 1.2, 3.6))
    x0, x1, y = W * 0.18, W * 0.82, H * 0.60
    c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(4); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    for x in (x0, x1):
        c.arc(x, y, 14, 0, 2 * math.pi); c.set_source_rgba(*acc, a); c.fill()
    x = lerp(x0, x1, q)
    _glow(c, x, y, 60, ORANGE, a * (1 if q < 1 else 0.4)); c.arc(x, y, 14, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    if labels:
        _t(c, "LONDON", x0, y + 70, 44, (*sc.INK, a))
        _t(c, "NEW YORK", x1, y + 70, 44, (*sc.INK, a))
        _b(c, "ABOUT 5,600 KM", W / 2, y - 30, 30, (*sc.SUB, a))
        _t(c, "UNDER 3 SECONDS", W / 2, y + 150, 64, (*acc, ease_out(prog(lt, 3.6, 4.2))))


# ------------------------------------------------------------------ telegraph
def telegraph(c, lt, dur, key="week", labels=True, sky=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if sky:
        _curtain(c, W / 2, H * 0.36, W * 1.1, 260, lt, a * 0.8, seed=3)
    bx, by = W * 0.36, H * 0.66
    _rrect(c, bx - 260, by, 520, 60, 10); c.set_source_rgba(0.42, 0.28, 0.16, a); c.fill()     # wooden base
    c.set_source_rgba(0.80, 0.62, 0.30, a); c.set_line_width(14)                                   # brass lever
    tap = 0.5 + 0.5 * math.sin(lt * 9) if sky else 0.0
    c.move_to(bx - 200, by - 20); c.line_to(bx + 160, by - 50 + 18 * tap); c.stroke()
    c.arc(bx + 170, by - 52 + 18 * tap, 26, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.12, 0.10, a); c.fill()
    c.arc(bx - 200, by - 20, 18, 0, 2 * math.pi); c.set_source_rgba(0.80, 0.62, 0.30, a); c.fill()
    # wire to the poles
    c.set_source_rgba(*GREY, a); c.set_line_width(4)
    c.move_to(bx + 260, by + 20); c.curve_to(W * 0.62, by - 40, W * 0.74, H * 0.30, W * 0.98, H * 0.26); c.stroke()
    for px in (W * 0.70, W * 0.90):
        c.rectangle(px - 6, H * 0.28, 12, by + 60 - H * 0.28); c.set_source_rgba(0.42, 0.28, 0.16, a); c.fill()
    # battery jar
    jx = bx - 420
    _rrect(c, jx - 50, by - 90, 100, 150, 14); c.set_source_rgba(0.55, 0.70, 0.80, 0.55 * a); c.fill()
    if labels: _b(c, "BATTERY", jx, by + 100, 28, (*sc.SUB, a))
    if sky:
        q = ease(prog(lt, 0.3, 1.0))
        c.set_source_rgba(*RED, a * q); c.set_line_width(8)
        c.move_to(jx - 50, by - 120); c.line_to(jx + 50, by - 40); c.move_to(jx + 50, by - 120); c.line_to(jx - 50, by - 40); c.stroke()
        if labels:
            k = ease_out(prog(lt, 1.0, 1.6))
            _t(c, "UNPLUGGED", jx, by - 150, 40, (*RED, k))
            _t(c, "STILL SENDING", W * 0.70, H * 0.74, 56, (*GREEN, k))
            _b(c, "BOSTON TO PORTLAND, ABOUT 2 HOURS", W * 0.70, H * 0.74 + 46, 28, (*sc.INK, k))
    else:   # sparks
        rnd = random.Random(int(lt * 12))
        for k in range(14):
            x = bx + rnd.uniform(-150, 200); y = by - rnd.uniform(40, 160)
            c.set_source_rgba(*GOLD, a * rnd.uniform(0.4, 1.0)); c.set_line_width(3)
            c.move_to(x, y); c.line_to(x + rnd.uniform(-30, 30), y + rnd.uniform(-30, 30)); c.stroke()
        _glow(c, bx + 100, by - 80, 120 + 30 * math.sin(lt * 20), GOLD, a * 0.5)
        if labels:
            _t(c, "SPARKS FROM THE WIRES", W * 0.70, H * 0.74, 52, (*GOLD, a))


# ------------------------------------------------------------------ ovalmap
def ovalmap(c, lt, dur, key="year", labels=True, wide=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, a * 0.6)
    cx, cy, R = W * 0.40, H * 0.47, 380
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.22, 0.42, a); c.fill()
    rnd = random.Random(12)                                  # blobs of land
    for k in range(14):
        ang = rnd.uniform(0, 6.28); d = rnd.uniform(0.15, 0.85) * R
        c.save(); c.translate(cx + math.cos(ang) * d, cy + math.sin(ang) * d); c.rotate(ang); c.scale(1.6, 0.8)
        c.arc(0, 0, rnd.uniform(30, 70), 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.20, 0.42, 0.28, 0.9 * a); c.fill()
    c.arc(cx, cy, R * 0.12, 0, 2 * math.pi); c.set_source_rgba(0.92, 0.95, 1.0, 0.9 * a); c.fill()    # Arctic ice
    # latitude rings: colatitude 23.5 deg (Arctic Circle) and 70 deg (20 N)
    ring = lambda colat: R * colat / 90.0
    c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(2); c.set_dash([10, 10])
    for colat in (23.5, 70):
        c.arc(cx, cy, ring(colat), 0, 2 * math.pi); c.stroke()
    c.set_dash([])
    g = ease(prog(lt, 0.6, 3.0)) if wide else 0.0
    rr = ring(lerp(22, 68, g))
    for k in range(3):
        c.arc(cx, cy, rr + 6 * math.sin(lt * 2 + k), 0, 2 * math.pi)
        c.set_source_rgba(*GREEN, (0.55 - 0.15 * k) * a); c.set_line_width(26 - 7 * k); c.stroke()
    c.arc(cx, cy, rr + 22, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.35, 0.45, 0.35 * a); c.set_line_width(10); c.stroke()
    if labels:
        _b(c, "ARCTIC CIRCLE", cx + ring(23.5) * 0.7 + 10, cy - ring(23.5) * 0.7 - 10, 24, (*sc.SUB, a), align="l")
        if wide:
            k = ease_out(prog(lt, 2.6, 3.2))
            _t(c, "1859: SEEN FROM CUBA AND HAWAII", W * 0.79, H * 0.42, 44, (*GREEN, k))
            _b(c, "ABOUT 20° FROM THE EQUATOR", W * 0.79, H * 0.42 + 46, 30, (*sc.INK, k))
        else:
            _t(c, "NORMAL: A RING AROUND THE POLE", W * 0.79, H * 0.42, 40, (*GREEN, a))


# ------------------------------------------------------------------ shield
def shield(c, lt, dur, key="year", labels=True, south=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, a * 0.5, seed=5)
    ex, ey, er = W * 0.62, H * 0.48, 80
    comp = ease(prog(lt, 0.5, 2.0))
    # dipole field lines, squashed on the Sun side (left) when the cloud arrives
    for k in range(1, 6):
        L = 110 + 70 * k
        for sgn in (-1, 1):
            c.new_path()
            for i in range(61):
                th = math.pi * i / 60.0
                r = L * math.sin(th) ** 2
                x = r * math.sin(th) * sgn
                y = -r * math.cos(th)
                if sgn < 0: x *= (1 - 0.35 * comp)
                else: x *= (1 + 0.25 * comp)
                (c.move_to if i == 0 else c.line_to)(ex + x, ey + y)
            c.set_source_rgba(*BLUE, (0.55 - 0.06 * k) * a); c.set_line_width(4); c.stroke()
    _earth(c, ex, ey, er, a)
    # solar wind / storm cloud arriving from the left
    rnd = random.Random(2)
    for k in range(90):
        y = rnd.uniform(H * 0.10, H * 0.86)
        x = ((rnd.uniform(0, 1) + lt * 0.35) % 1.0) * (ex - 380)
        stop = ex - 420 * (1 - 0.35 * comp)
        if x < stop:
            c.arc(x, y, 4, 0, 2 * math.pi); c.set_source_rgba(*ORANGE, 0.7 * a); c.fill()
    if south:
        q = ease_out(prog(lt, 1.2, 2.4))
        for sgn in (-1, 1):   # energy funnels in over the poles
            _glow(c, ex, ey + sgn * (er + 18), 70 * q + 10, GREEN, a * q)
        if labels:
            _t(c, "CLOUD FIELD POINTS SOUTH: THE DOOR OPENS", W * 0.46, H * 0.12, 44, (*GREEN, q))
    elif labels:
        _t(c, "EARTH'S MAGNETIC SHIELD", W * 0.46, H * 0.12, 48, (*CYAN, a))
    if labels:
        _b(c, "FROM THE SUN", W * 0.10, H * 0.88, 28, (*ORANGE, a))


# ------------------------------------------------------------------ tonight
TROWS = [("AURORA OVERHEAD", "far from the poles", GREEN),
         ("GPS ERRORS, RADIO FADE-OUT", "the upper atmosphere is scrambled", CYAN),
         ("SATELLITES DRAGGED DOWN", "Feb 2022: a small storm, about 38 lost", PINK),
         ("THE POWER GRID UNDER STRAIN", "storm currents in long wires", GOLD)]


def tonight(c, lt, dur, key="year", labels=True, upto=None):
    rows = TROWS[:upto] if upto else TROWS
    x0, y0, rh = W * 0.14, H * 0.16, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF 1859 HIT TONIGHT", x0, y0 - 20, 40, (*sc.INK, a), align="l")
    for i, (h1, h2, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.8 + 0.5 * i)) if i == len(rows) - 1 else a
        if q <= 0: continue
        y = y0 + 40 + rh * i
        _rrect(c, x0, y, 96, 96, 22); c.set_source_rgba(*col, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*col, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 48, y + 68, 56, (*col, q))
        if labels:
            _t(c, h1, x0 + 140, y + 50, 52, (*sc.INK, q), align="l")
            _b(c, h2, x0 + 140, y + 92, 30, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ gic
def gic(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.70
    c.rectangle(0, gy, W, H - gy); c.set_source_rgba(0.20, 0.16, 0.12, a); c.fill()
    # rippling field above
    for k in range(5):
        y = H * 0.14 + 34 * k
        c.new_path()
        for i in range(0, W + 1, 20):
            c.line_to(i, y + 18 * math.sin(i * 0.008 + lt * 3 + k))
        c.set_source_rgba(*GREEN, 0.35 * a); c.set_line_width(3); c.stroke()
    if labels: _t(c, "THE MAGNETIC FIELD SHAKES", W / 2, H * 0.12, 44, (*GREEN, a))
    if upto == 1: return
    q = ease_out(prog(lt, 0.3, 1.0))
    sx0, sx1 = W * 0.14, W * 0.86
    for i, x in enumerate((sx0, W * 0.38, W * 0.62, sx1)):   # pylons
        c.set_source_rgba(*GREY, a * q); c.set_line_width(6)
        c.move_to(x - 40, gy); c.line_to(x, gy - 260); c.line_to(x + 40, gy); c.stroke()
        c.move_to(x - 70, gy - 220); c.line_to(x + 70, gy - 220); c.stroke()
    c.set_source_rgba(*GREY, a * q); c.set_line_width(4)
    c.move_to(sx0, gy - 220)
    for x0, x1 in ((sx0, W * 0.38), (W * 0.38, W * 0.62), (W * 0.62, sx1)):
        c.curve_to(lerp(x0, x1, 0.3), gy - 170, lerp(x0, x1, 0.7), gy - 170, x1, gy - 220)
    c.stroke()
    for x in (sx0, sx1):   # substations
        _rrect(c, x - 60, gy - 90, 120, 90, 8); c.set_source_rgba(0.35, 0.38, 0.45, a * q); c.fill()
    f = ease(prog(lt, 1.2, 2.2))
    if f > 0:  # current loop: up through the line, back through the ground
        ph = (lt * 0.5) % 1.0
        for k in range(14):
            u = (k / 14 + ph) % 1.0
            x = lerp(sx0, sx1, u)
            c.arc(x, gy - 220 + 50 * math.sin(math.pi * ((u * 3) % 1.0)) * 1.0, 7, 0, 2 * math.pi)
            c.set_source_rgba(*acc, a * f); c.fill()
            c.arc(lerp(sx1, sx0, u), gy + 60, 7, 0, 2 * math.pi); c.set_source_rgba(*ORANGE, a * f); c.fill()
        if labels:
            _t(c, "STORM CURRENT", W / 2, gy - 260, 40, (*acc, f))
            _b(c, "THROUGH THE GROUND, INTO THE GRID", W / 2, gy + 130, 30, (*ORANGE, f))


# ------------------------------------------------------------------ transformer
def transformer(c, lt, dur, key="k1000", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, by = W * 0.40, H * 0.78
    heat = ease(prog(lt, 0.6, 3.0))
    col = (lerp(0.40, 0.85, heat), lerp(0.44, 0.30, heat), lerp(0.50, 0.20, heat))
    _rrect(c, cx - 300, by - 380, 600, 380, 18); c.set_source_rgba(*col, a); c.fill()
    for k in range(9):   # cooling fins
        x = cx - 270 + 66 * k
        c.rectangle(x, by - 360, 22, 330); c.set_source_rgba(0, 0, 0, 0.18 * a); c.fill()
    for k in range(3):   # bushings
        x = cx - 160 + 160 * k
        c.rectangle(x - 16, by - 520, 32, 140); c.set_source_rgba(0.85, 0.85, 0.80, a); c.fill()
        for j in range(5):
            c.arc(x, by - 500 + 26 * j, 30, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.55, 0.40, a); c.fill()
    if heat > 0.2:
        _glow(c, cx, by - 190, 360, RED, a * 0.35 * heat)
        for k in range(10):   # heat shimmer
            yy = by - 400 - ((lt * 60 + k * 30) % 200)
            c.arc(cx - 200 + 44 * k, yy, 10, 0, 2 * math.pi); c.set_source_rgba(1, 0.6, 0.4, 0.25 * a * heat); c.fill()
    if labels:
        _t(c, "CORE SATURATES, OVERHEATS", W * 0.76, H * 0.30, 44, (*RED, ease_out(prog(lt, 1.6, 2.2))))
        if upto is None:
            k = ease_out(prog(lt, 0.4, 1.0))
            _t(c, "HUNDREDS OF TONNES", W * 0.76, H * 0.48, 48, (*sc.INK, k))
            _t(c, "OFTEN MORE THAN A YEAR", W * 0.76, H * 0.60, 44, (*GOLD, k))
            _b(c, "TO BUILD A NEW ONE", W * 0.76, H * 0.60 + 44, 30, (*sc.SUB, k))


# ------------------------------------------------------------------ quebec
def quebec(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "QUEBEC, 13 MARCH 1989", W / 2, H * 0.16, 52, (*sc.INK, a))
    rnd = random.Random(8)
    off = ease(prog(lt, 1.0, 2.0))
    for k in range(260):   # city lights going dark
        x, y = rnd.uniform(W * 0.08, W * 0.92), rnd.uniform(H * 0.24, H * 0.50)
        lit = 1.0 if rnd.uniform(0, 1) > off else 0.08
        c.arc(x, y, rnd.uniform(2, 5), 0, 2 * math.pi); c.set_source_rgba(1.0, 0.82, 0.45, lit * a); c.fill()
    vals = [("ABOUT 90 SECONDS", "to collapse"), ("ABOUT 6 MILLION", "people without power"), ("ABOUT 9 HOURS", "until it came back")]
    for i, (v, s) in enumerate(vals):
        q = ease_out(prog(lt, 1.8 + 0.5 * i, 2.3 + 0.5 * i))
        x = W * (0.2 + 0.3 * i)
        if labels:
            _t(c, v, x, H * 0.66, 52, (*acc, q))
            _b(c, s, x, H * 0.66 + 46, 30, (*sc.INK, q))


# ------------------------------------------------------------------ nearmiss
def nearmiss(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, a * 0.5, seed=7)
    cx, cy, R = W * 0.42, H * 0.50, 330
    _sun(c, cx, cy, 52, a)
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(3); c.stroke()
    th_hit = -0.25                                          # where the cloud crosses the orbit
    th_e = th_hit - 2 * math.pi * 7 / 365.0 * 3.0 * (1 if stage >= 2 else 0) - 0.02
    # Earth is drawn a little ahead along the orbit (exaggerated: one week of travel)
    ex, ey = cx + R * math.cos(th_e - 0.6), cy + R * math.sin(th_e - 0.6)
    _earth(c, ex, ey, 30, a)
    q = ease(prog(lt, 0.4, 2.4))
    hx, hy = cx + R * math.cos(th_hit), cy + R * math.sin(th_hit)
    px, py = lerp(cx, hx, q), lerp(cy, hy, q)
    c.save(); c.translate(px, py); c.rotate(th_hit)
    c.arc(0, 0, 40 + 50 * q, -0.8, 0.8); c.set_source_rgba(*ORANGE, 0.85 * a); c.set_line_width(22); c.stroke(); c.restore()
    if labels:
        _t(c, "23 JULY 2012", W * 0.80, H * 0.22, 52, (*ORANGE, a))
        _b(c, "AS STRONG AS 1859", W * 0.80, H * 0.22 + 46, 30, (*sc.INK, a))
        if stage >= 2:
            k = ease_out(prog(lt, 2.4, 3.0))
            _t(c, "MISSED BY ABOUT A WEEK", W * 0.80, H * 0.60, 48, (*GREEN, k))
            _b(c, "EARTH HAD ALREADY MOVED ON", W * 0.80, H * 0.60 + 46, 30, (*sc.INK, k))
            _b(c, "EARTH", ex, ey + 70, 28, (*CYAN, a))


# ------------------------------------------------------------------ stodds
def stodds(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0 = W * 0.12, H * 0.30
    if labels:
        _t(c, "CHANCE OF ANOTHER 1859, EACH DECADE", W / 2, H * 0.16, 44, (*sc.INK, a))
    for i, (lab, p) in enumerate((("LOW ESTIMATES", 0.01), ("HIGH ESTIMATES", 0.12))):
        y = y0 + 230 * i
        q = ease_out(prog(lt, 0.4 + 0.6 * i, 1.4 + 0.6 * i))
        n = 100
        for k in range(n):   # 100 dots, the risky ones lit
            x = x0 + (k % 25) * 40; yy = y + (k // 25) * 40
            hot = k < round(p * 100)
            c.arc(x, yy, 14, 0, 2 * math.pi)
            c.set_source_rgba(*(RED if hot else GREY), (1.0 if hot else 0.30) * q * a); c.fill()
        if labels:
            _t(c, ("ABOUT 1 IN 100" if i == 0 else "ABOUT 1 IN 10"), x0 + 25 * 40 + 40, y + 74, 48, (*acc, q), align="l")


# ------------------------------------------------------------------ warning
def warning(c, lt, dur, key="payoff", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, a * 0.5, seed=9)
    sx, ex, y = W * 0.10, W * 0.90, H * 0.48
    _sun(c, sx, y, 70, a); _earth(c, ex, y, 44, a)
    lx = lerp(ex, sx, 0.10)                                 # L1, schematic (really 1 % of the way)
    # coronagraph: an eye with an occulting disc near Earth's side
    q1 = ease_out(prog(lt, 0.3, 0.9))
    _rrect(c, ex - 230, y - 200, 120, 60, 10); c.set_source_rgba(*GREY, a * q1); c.fill()
    c.arc(ex - 170, y - 170, 18, 0, 2 * math.pi); c.set_source_rgba(0.1, 0.1, 0.15, a * q1); c.fill()
    if labels:
        _t(c, "SEES THE CLOUD LEAVE", ex - 170, y - 260, 36, (*CYAN, q1))
        _b(c, "1 TO 3 DAYS' NOTICE", ex - 170, y - 226, 28, (*sc.INK, q1))
    cloud = ease(prog(lt, 0.5, 3.5))
    cxp = lerp(sx + 100, lx - 20, cloud)
    c.arc(cxp, y, 40 + 40 * cloud, -1.0, 1.0); c.set_source_rgba(*ORANGE, 0.8 * a); c.set_line_width(20); c.stroke()
    if upto is None:
        q2 = ease_out(prog(lt, 1.0, 1.6))
        _rrect(c, lx - 30, y - 30, 60, 60, 8); c.set_source_rgba(*GOLD, a * q2); c.fill()
        c.rectangle(lx - 90, y - 10, 60, 20); c.rectangle(lx + 30, y - 10, 60, 20); c.set_source_rgba(*BLUE, a * q2); c.fill()
        if labels:
            _t(c, "L1: 1.5 MILLION KM OUT", lx, y + 110, 40, (*GOLD, q2))
            _b(c, "CHECKS THE CLOUD'S FIELD", lx, y + 150, 28, (*sc.INK, q2))
            _t(c, "15 TO 60 MINUTES' WARNING", W / 2, H * 0.84, 52, (*GREEN, ease_out(prog(lt, 2.0, 2.6))))
            _b(c, "(DISTANCES NOT TO SCALE)", W / 2, H * 0.14, 24, (*sc.SUB, q2))


# ------------------------------------------------------------------ ssrecap
SROWS = [("THE SKY", "auroras over most of the world"), ("MAPS AND RADIO", "GPS errors, radio fade-outs"),
         ("SATELLITES", "dragged down by swelling air"), ("THE GRID", "a race against the Sun, with a warning")]


def ssrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SROWS[:upto] if upto else SROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF 1859 HIT TONIGHT", x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


VIZ = {"carrington": carrington, "arrivals": arrivals, "cmespeed": cmespeed, "telegraph": telegraph,
       "ovalmap": ovalmap, "shield": shield, "tonight": tonight, "gic": gic, "transformer": transformer,
       "quebec": quebec, "nearmiss": nearmiss, "stodds": stodds, "warning": warning, "ssrecap": ssrecap}
