# -*- coding: utf-8 -*-
"""Pool-of-mercury visuals drawn in cairo (used by topics/mercurypool.py via viz=..., options in vopt={...}).

  hgpool     - a person and a pool of liquid mercury. vopt stage="fall" (dropping in), "float" (lying on top),
               "stand" (standing, sunk only to the shins), "push" (a weight needed to push them under).
  densbar    - density in g/cm3: water 1.0, you about 1.0, steel 7.9, lead 11.3, mercury 13.5, gold 19.3.
               vopt upto=N.
  floaters   - what floats on mercury: a bowling ball, a brick, a steel ball, a lead weight; a gold bar sinks.
  flop       - a belly flop: water vs mercury, the same fall, about 13 times the push from the liquid.
  beads      - water wets a hand; mercury beads up and rolls off (surface tension about 6-7 times water's).
  coldtouch  - at the same temperature mercury draws heat from skin roughly 2.5 times as fast as water
               (thermal effusivity: about 4,000 vs 1,600 W s^0.5 m^-2 K^-1), so it feels colder.
  vapour     - a pool in a closed room: invisible vapour rising, a gauge against the safety limit (hundreds of
               times over). vopt stage=1: the pool only.
  routes     - three ways in: skin (barely), swallowing (almost none absorbed), breathing vapour (about 80%).
  hatter     - a top hat: felt-making with mercury compounds and the hatters' tremors (19th century).
  almaden    - the Almaden mine in Spain: about 2,000 years of mining, closed 2003.
  fountain   - the 1937 mercury fountain (Alexander Calder), now behind glass.
  poolweight - a small pool (2 m x 3 m x 1 m) of mercury weighs about 81 tonnes: about 13 elephants.
  hgrules    - a mercury spill: don't touch, don't vacuum, open windows and leave, call for help. vopt upto=N.
  hgrecap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
CYAN = (0.45, 0.85, 1.00)
WATER = (0.35, 0.65, 1.00)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
SILVER = (0.80, 0.83, 0.88)
STEEL = (0.50, 0.53, 0.60)
WHITE = (0.96, 0.97, 1.00)
SKIN = (0.93, 0.74, 0.60)
SHIRT = (1.00, 0.54, 0.30)
VIOLET = (0.73, 0.63, 1.00)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _b(c, s, x, y, size, rgba, align="c"):
    _t(c, s, x, y, size, rgba, align=align, font=sc.BODY)


def _rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, 0.9 * a); g.add_color_stop_rgba(0.35, *col, 0.35 * a); g.add_color_stop_rgba(1, *col, 0.0)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _arrow(c, x0, y0, x1, y1, col, a, lw=6, head=22):
    if a <= 0: return
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(1)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1 + 4 * math.cos(ang), y1 + 4 * math.sin(ang))
    c.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    c.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); c.close_path(); c.fill()


def _person(c, x, y, s, a, rot=0.0, arms=0.0):
    """A simple figure, feet at (x, y) when upright, height about 340*s. rot rotates around the hips."""
    if a <= 0: return
    c.save(); c.translate(x, y - 160 * s); c.rotate(rot); c.scale(s, s)
    c.set_line_cap(1)
    c.set_source_rgba(0.20, 0.24, 0.40, a); c.set_line_width(30)
    c.move_to(-14, 0); c.line_to(-22, 160); c.move_to(14, 0); c.line_to(22, 160); c.stroke()      # legs
    _rrect(c, -40, -130, 80, 140, 30); c.set_source_rgba(*SHIRT, a); c.fill()                    # body
    c.set_source_rgba(*SKIN, a); c.set_line_width(22)
    for sd in (-1, 1):                                                                           # arms
        ang = math.radians(100 - 140 * arms) if sd > 0 else math.radians(80 + 140 * arms)
        c.move_to(sd * 36, -110); c.line_to(sd * 36 + 110 * math.cos(ang) * sd * sd, -110 + 110 * math.sin(ang)); c.stroke()
    c.arc(0, -170, 38, 0, 2 * math.pi); c.set_source_rgba(*SKIN, a); c.fill()                   # head
    c.arc(0, -178, 40, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(0.24, 0.16, 0.12, a); c.fill()
    c.restore()


def _pool(c, x0, x1, y, depth, lt, a, ripple=0.0, cx=None):
    """Liquid mercury from y down by depth: a bright, mirror-like metal surface."""
    g = cairo.LinearGradient(0, y, 0, y + depth)
    g.add_color_stop_rgba(0, 0.92, 0.94, 0.97, a); g.add_color_stop_rgba(0.25, 0.62, 0.66, 0.72, a)
    g.add_color_stop_rgba(1, 0.30, 0.32, 0.38, a)
    c.new_path(); c.move_to(x0, y)
    n = 80
    for i in range(n + 1):
        x = lerp(x0, x1, i / n)
        d = abs(x - (cx if cx is not None else (x0 + x1) / 2))
        yy = y + ripple * 14 * math.sin(d * 0.04 - lt * 6) * math.exp(-d / 500.0)
        c.line_to(x, yy)
    c.line_to(x1, y + depth); c.line_to(x0, y + depth); c.close_path(); c.set_source(g); c.fill()
    for k in range(6):                                   # moving highlights
        hx = x0 + 10 + ((k * 0.17 + lt * 0.03) % 1.0) * (x1 - x0 - 140)
        c.set_source_rgba(1, 1, 1, 0.55 * a); c.set_line_width(4)
        c.move_to(hx, y + 10 + 6 * k); c.line_to(hx + 120, y + 10 + 6 * k); c.stroke()
    # pool walls
    c.set_source_rgba(*STEEL, a); c.set_line_width(10)
    c.move_to(x0, y - 40); c.line_to(x0, y + depth); c.line_to(x1, y + depth); c.line_to(x1, y - 40); c.stroke()


# ------------------------------------------------------------------ hgpool
def hgpool(c, lt, dur, key="cold", labels=True, stage="float"):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y, depth = W * 0.12, W * 0.88, H * 0.62, H * 0.24
    cx = W * 0.5
    if stage == "fall":
        f = ease(prog(lt, 0.3, 1.6))
        py = lerp(H * 0.12, y + 10, f * f)
        hit = prog(lt, 1.5, 3.5)
        _pool(c, x0, x1, y, depth, lt, a, ripple=(1 - hit) if hit > 0 else 0.0, cx=cx)
        if hit <= 0:
            _person(c, cx, py, 0.9, a, rot=0.3 * f, arms=0.8)
        else:
            _person(c, cx, y + lerp(26, 120, ease(prog(lt, 1.5, 2.3))), 0.9, a, rot=math.pi / 2 * ease(prog(lt, 1.5, 2.3)), arms=0.0)
            if labels:
                q = ease_out(prog(lt, 2.0, 2.6))
                _t(c, "NO SPLASH IN. NO SINKING.", W / 2, H * 0.22, 60, (*SILVER, q * a))
    elif stage == "float":
        _pool(c, x0, x1, y, depth, lt, a, ripple=0.2, cx=cx)
        bob = 4 * math.sin(lt * 1.5)
        _person(c, cx, y + 120 + bob, 0.9, a, rot=math.pi / 2, arms=0.0)
        if labels:
            _t(c, "LYING ON TOP", W / 2, H * 0.22, 60, (*SILVER, a))
            _b(c, "only about 7% of you below the surface", W / 2, H * 0.22 + 60, 36, (*sc.INK, a))
    elif stage == "stand":
        _person(c, cx, y + 70, 1.1, a, rot=0.03 * math.sin(lt * 1.3), arms=0.25)
        _pool(c, x0, x1, y, depth, lt, a, ripple=0.1, cx=cx)
        if labels:
            q = ease_out(prog(lt, 0.6, 1.2))
            _arrow(c, cx + 220, y - 60, cx + 70, y + 5, GOLD, q * a)
            _t(c, "SUNK TO YOUR SHINS", cx + 240, y - 80, 52, (*GOLD, q * a), align="l")
    else:   # push
        _pool(c, x0, x1, y, depth, lt, a, ripple=0.1, cx=cx)
        _person(c, cx, y + 120, 0.9, a, rot=math.pi / 2, arms=0.0)
        q = ease_out(prog(lt, 0.4, 1.2))
        wy = lerp(H * 0.05, y - 215, q)
        _rrect(c, cx - 170, wy, 340, 140, 16); c.set_source_rgba(0.25, 0.27, 0.33, a); c.fill()
        if labels:
            _t(c, "ABOUT 900 KG", cx, wy + 92, 64, (*GOLD, a))
            _b(c, "the push needed to hold a grown-up under", W / 2, H * 0.92 - 70, 34, (*sc.INK, q * a))


# ------------------------------------------------------------------ densbar
DROWS = [("WATER", 1.0, WATER), ("YOU", 1.0, SKIN), ("STEEL", 7.9, STEEL), ("LEAD", 11.3, GREY),
         ("MERCURY", 13.5, SILVER), ("GOLD", 19.3, GOLD)]


def densbar(c, lt, dur, key="hour", labels=True, upto=None):
    rows = DROWS[:upto] if upto else DROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, yb, bw, gap = W * 0.12, H * 0.76, 170, 90
    scale = (H * 0.52) / 20.0
    for i, (lab, d, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.2 + 0.3 * i, 0.9 + 0.3 * i))
        x = x0 + i * (bw + gap); h = d * scale * q
        _rrect(c, x, yb - h, bw, max(h, 4), 12); c.set_source_rgba(*col, a); c.fill()
        if labels:
            _t(c, lab, x + bw / 2, yb + 55, 38, (*col, q * a))
            _t(c, ("%.1f" % d), x + bw / 2, yb - h - 20, 44, (*sc.INK, q * a))
    if labels:
        _b(c, "DENSITY, GRAMS PER CUBIC CENTIMETRE", x0, H * 0.14, 30, (*sc.SUB, a), align="l")
    if any(r[0] == "MERCURY" for r in rows):
        ym = yb - 13.5 * scale
        q = ease_out(prog(lt, 2.0, 2.6))
        c.set_dash([16, 12]); c.set_source_rgba(*SILVER, q * a); c.set_line_width(4)
        c.move_to(x0 - 20, ym); c.line_to(x0 + 6 * (bw + gap), ym); c.stroke(); c.set_dash([])
        if labels: _b(c, "lighter than mercury: floats", x0, ym - 20, 30, (*SILVER, q * a), align="l")


# ------------------------------------------------------------------ floaters
def floaters(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    y = H * 0.58
    _pool(c, W * 0.06, W * 0.94, y, H * 0.26, lt, a, ripple=0.0)
    items = [("BOWLING BALL", "ball", (0.25, 0.35, 0.80)), ("BRICK", "brick", (0.70, 0.30, 0.22)),
             ("STEEL BALL", "ball", STEEL), ("LEAD WEIGHT", "brick", GREY), ("GOLD BAR", "gold", GOLD)]
    for i, (lab, kind, col) in enumerate(items):
        q = ease_out(prog(lt, 0.3 + 0.35 * i, 0.9 + 0.35 * i))
        x = W * (0.15 + 0.175 * i)
        if kind == "gold":
            yy = lerp(y - 160, y + 150, ease(prog(lt, 2.0, 3.4)))
            _rrect(c, x - 70, yy - 30, 140, 60, 8); c.set_source_rgba(*col, a * q); c.fill()
            if labels: _t(c, "SINKS", x, y + 230, 38, (*GOLD, q * a))
        elif kind == "ball":
            r = 70; yy = y - r * 0.4 + 3 * math.sin(lt * 2 + i)
            c.arc(x, yy, r, 0, 2 * math.pi); c.set_source_rgba(*col, a * q); c.fill()
        else:
            _rrect(c, x - 80, y - 60 + 3 * math.sin(lt * 2 + i), 160, 80, 6); c.set_source_rgba(*col, a * q); c.fill()
        if labels: _t(c, lab, x, y - 150, 34, (*sc.INK, q * a))


# ------------------------------------------------------------------ flop
def flop(c, lt, dur, key="week", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (lab, col, k) in enumerate((("WATER", WATER, 1), ("MERCURY", SILVER, 13))):
        x0 = W * (0.08 + 0.46 * i); x1 = x0 + W * 0.38; y = H * 0.56
        if i == 0:
            g = cairo.LinearGradient(0, y, 0, y + 200); g.add_color_stop_rgba(0, *WATER, 0.8 * a); g.add_color_stop_rgba(1, 0.1, 0.2, 0.5, a)
            c.rectangle(x0, y, x1 - x0, 200); c.set_source(g); c.fill()
        else:
            _pool(c, x0, x1, y, 200, lt, a, ripple=0.3)
        f = ease(prog(lt, 0.3, 1.3))
        _person(c, (x0 + x1) / 2, lerp(H * 0.16, y + 80, f * f), 0.6, a, rot=math.pi / 2, arms=0.0)
        hq = ease_out(prog(lt, 1.3, 2.2))
        if labels:
            _t(c, lab, (x0 + x1) / 2, H * 0.12, 50, (*col, a))
            _t(c, "1x" if k == 1 else "ABOUT 13x", (x0 + x1) / 2, y + 140, 70 if k > 1 else 54, (*(GOLD if k > 1 else WHITE), hq * a))
    if labels:
        _b(c, "push from the liquid at the moment you hit it", W / 2, H * 0.86 - 40, 32, (*sc.INK, a))


# ------------------------------------------------------------------ beads
def beads(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (lab, col) in enumerate((("WATER: SPREADS AND WETS", WATER), ("MERCURY: BEADS AND ROLLS OFF", SILVER))):
        cx = W * (0.28 + 0.44 * i); y = H * 0.56
        # a flat hand / skin surface
        _rrect(c, cx - 320, y, 640, 90, 40); c.set_source_rgba(*SKIN, a); c.fill()
        if i == 0:
            c.save(); c.translate(cx, y); c.scale(1.0, 0.18); c.arc(0, 0, 200, math.pi, 2 * math.pi); c.restore()
            c.set_source_rgba(*WATER, 0.8 * a); c.fill()
        else:
            rnd = random.Random(5)
            for k in range(7):
                r = rnd.uniform(16, 42); x = cx - 220 + 70 * k + ((lt * 60 * (1 + k % 3)) % 120)
                c.arc(x, y - r * 0.9, r, 0, 2 * math.pi)
                g = cairo.RadialGradient(x - r * 0.3, y - r * 1.2, 2, x, y - r * 0.9, r)
                g.add_color_stop_rgba(0, 1, 1, 1, a); g.add_color_stop_rgba(1, 0.45, 0.48, 0.55, a); c.set_source(g); c.fill()
        if labels: _t(c, lab, cx, H * 0.30, 44, (*col, a))
    if labels:
        q = ease_out(prog(lt, 1.6, 2.2))
        _t(c, "YOU'D CLIMB OUT DRY", W / 2, H * 0.80, 60, (*GOLD, q * a))


# ------------------------------------------------------------------ coldtouch
def coldtouch(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = [("WATER", 1.0, WATER), ("MERCURY", 2.5, SILVER)]
    x0, y0 = W * 0.18, H * 0.30
    for i, (lab, k, col) in enumerate(rows):
        y = y0 + 220 * i
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 1.4 + 0.6 * i))
        wmax = W * 0.6
        _rrect(c, x0 + 260, y - 40, wmax * (k / 2.5) * q, 80, 16); c.set_source_rgba(*col, a); c.fill()
        for j in range(int(3 + 8 * (k / 2.5))):          # heat leaving the hand
            f = ((lt * (0.4 + k / 3) + j / 10.0) % 1.0)
            c.arc(x0 + 300 + f * wmax * (k / 2.5) * q, y + 60 + 10 * math.sin(j), 6, 0, 2 * math.pi)
            c.set_source_rgba(*ORANGE, (1 - f) * a); c.fill()
        if labels: _t(c, lab, x0 + 230, y + 16, 50, (*col, a), align="r")
    if labels:
        _b(c, "HOW FAST IT PULLS HEAT FROM YOUR SKIN", x0, y0 - 110, 32, (*sc.SUB, a), align="l")
        q = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "SAME TEMPERATURE, FEELS FAR COLDER", W / 2, H * 0.80, 50, (*CYAN, q * a))


# ------------------------------------------------------------------ vapour
def vapour(c, lt, dur, key="k1000", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    rx0, rx1, ry0, ry1 = W * 0.08, W * 0.58, H * 0.12, H * 0.82
    c.set_source_rgba(*GREY, 0.7 * a); c.set_line_width(6); c.rectangle(rx0, ry0, rx1 - rx0, ry1 - ry0); c.stroke()
    _pool(c, rx0 + 60, rx1 - 60, ry1 - 150, 140, lt, a, ripple=0.05)
    if stage >= 2:
        q = ease(prog(lt, 0.4, 2.5))
        rnd = random.Random(8)
        for k in range(90):
            ph = rnd.uniform(0, 1); x = rnd.uniform(rx0 + 70, rx1 - 70)
            f = (ph + lt * 0.08) % 1.0
            yy = lerp(ry1 - 160, ry0 + 40, f * q)
            c.arc(x + 20 * math.sin(lt + k), yy, 7, 0, 2 * math.pi); c.set_source_rgba(*VIOLET, 0.45 * q * a * (1 - 0.6 * f)); c.fill()
        # gauge
        gx, gy, gr = W * 0.78, H * 0.48, 220
        c.arc(gx, gy, gr, math.pi, 2 * math.pi); c.set_source_rgba(0.16, 0.17, 0.24, a); c.set_line_width(40); c.stroke()
        c.arc(gx, gy, gr, math.pi, math.pi * 1.02); c.set_source_rgba(*GREEN, a); c.stroke()
        c.arc(gx, gy, gr, math.pi * 1.02, math.pi * 2); c.set_source_rgba(*RED, 0.7 * a); c.stroke()
        ang = math.pi + math.pi * 0.97 * q + 0.02 * math.sin(lt * 7)
        c.set_source_rgba(*WHITE, a); c.set_line_width(8); c.move_to(gx, gy); c.line_to(gx + gr * 0.9 * math.cos(ang), gy + gr * 0.9 * math.sin(ang)); c.stroke()
        if labels:
            _b(c, "SAFE LIMIT", gx - gr - 10, gy + 50, 28, (*GREEN, a))
            _t(c, "HUNDREDS OF TIMES", gx, gy + 110, 46, (*RED, q * a))
            _b(c, "over the safety limit", gx, gy + 160, 32, (*sc.INK, q * a))
    if labels:
        _t(c, "A CLOSED ROOM", (rx0 + rx1) / 2, ry0 - 26, 40, (*sc.INK, a))


# ------------------------------------------------------------------ routes
def routes(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = [("TOUCHING IT", "very little gets through skin", 0.06, GREEN),
            ("SWALLOWING IT", "almost none absorbed by the gut", 0.03, GREEN),
            ("BREATHING ITS VAPOUR", "about 80% absorbed by the lungs", 0.80, RED)]
    x0, y0 = W * 0.12, H * 0.22
    for i, (h1, h2, v, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.7 * i, 1.0 + 0.7 * i))
        y = y0 + 190 * i
        _t(c, h1, x0, y, 50, (*sc.INK, q * a), align="l")
        _b(c, h2, x0, y + 46, 30, (*sc.SUB, q * a), align="l")
        bx = W * 0.58; bw = W * 0.30
        _rrect(c, bx, y - 36, bw, 50, 14); c.set_source_rgba(0.16, 0.17, 0.24, q * a); c.fill()
        _rrect(c, bx, y - 36, max(bw * v * q, 10), 50, 14); c.set_source_rgba(*col, q * a); c.fill()


# ------------------------------------------------------------------ hatter
def hatter(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.36, H * 0.50
    wob = 4 * math.sin(lt * 14) * ease(prog(lt, 1.5, 2.5))    # the tremor
    c.save(); c.translate(cx + wob, cy)
    _rrect(c, -150, -300, 300, 300, 20); c.set_source_rgba(0.12, 0.12, 0.14, a); c.fill()
    c.rectangle(-150, -90, 300, 50); c.set_source_rgba(0.55, 0.15, 0.15, a); c.fill()
    c.save(); c.scale(1.0, 0.22); c.arc(0, 0, 280, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.12, 0.12, 0.14, a); c.fill()
    c.restore()
    if labels:
        _t(c, "FELT HATS, 1800s", W * 0.70, H * 0.30, 52, (*GOLD, a))
        q = ease_out(prog(lt, 0.8, 1.4))
        _b(c, "mercury compounds used to make the felt", W * 0.70, H * 0.30 + 60, 32, (*sc.INK, q * a))
        q2 = ease_out(prog(lt, 1.6, 2.2))
        _b(c, "years of fumes: shaking hands,", W * 0.70, H * 0.30 + 130, 32, (*sc.INK, q2 * a))
        _b(c, "shyness, irritability", W * 0.70, H * 0.30 + 175, 32, (*sc.INK, q2 * a))
        _t(c, "\"MAD AS A HATTER\"", W * 0.70, H * 0.30 + 270, 50, (*VIOLET, q2 * a))


# ------------------------------------------------------------------ almaden
def almaden(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y = W * 0.10, W * 0.90, H * 0.56
    c.set_source_rgba(*GREY, a); c.set_line_width(6); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    q = ease(prog(lt, 0.3, 2.4))
    c.set_source_rgba(*RED, a); c.set_line_width(26); c.move_to(x0 + 40, y); c.line_to(lerp(x0 + 40, x1 - 40, q), y); c.stroke()
    if labels:
        _t(c, "ROMAN TIMES", x0 + 40, y - 50, 40, (*sc.INK, a), align="l")
        _t(c, "2003: CLOSED", x1 - 40, y - 50, 40, (*sc.INK, ease_out(prog(lt, 2.2, 2.8)) * a), align="r")
        _t(c, "ALMADEN, SPAIN", W / 2, H * 0.22, 64, (*GOLD, a))
        _b(c, "the world's biggest mercury mine: about 2,000 years", W / 2, H * 0.22 + 60, 34, (*sc.INK, a))
        _b(c, "now a museum and a World Heritage site", W / 2, y + 90, 32, (*sc.SUB, ease_out(prog(lt, 2.6, 3.2)) * a))


# ------------------------------------------------------------------ fountain
def fountain(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, yb = W * 0.42, H * 0.76
    c.save(); c.translate(cx, yb); c.scale(1.0, 0.22); c.arc(0, 0, 320, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.12, 0.12, 0.16, a); c.fill()
    c.save(); c.translate(cx, yb - 10); c.scale(1.0, 0.18); c.arc(0, 0, 280, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*SILVER, a); c.fill()
    # metal plates with mercury running down
    c.set_source_rgba(*STEEL, a); c.set_line_width(14)
    c.move_to(cx, yb); c.line_to(cx, yb - 420); c.stroke()
    for k, (dx, dy, w) in enumerate(((-120, -180, 220), (90, -300, 200), (-60, -400, 160))):
        c.move_to(cx + dx - w / 2, yb + dy - 20); c.line_to(cx + dx + w / 2, yb + dy + 20); c.stroke()
        for j in range(5):
            f = ((lt * 0.9 + j / 5.0 + k * 0.3) % 1.0)
            c.arc(cx + dx + w / 2 + 6, yb + dy + 20 + f * (-dy - 20), 6, 0, 2 * math.pi)
            c.set_source_rgba(*SILVER, a); c.fill()
        c.set_source_rgba(*STEEL, a)
    # glass case
    c.set_source_rgba(*CYAN, 0.35 * a); c.set_line_width(5); c.rectangle(cx - 360, yb - 520, 720, 560); c.stroke()
    c.set_source_rgba(*CYAN, 0.06 * a); c.rectangle(cx - 360, yb - 520, 720, 560); c.fill()
    if labels:
        _t(c, "MERCURY FOUNTAIN, 1937", W * 0.78, H * 0.30, 48, (*GOLD, a))
        _b(c, "by Alexander Calder", W * 0.78, H * 0.30 + 56, 32, (*sc.INK, a))
        _b(c, "now kept behind glass", W * 0.78, H * 0.30 + 104, 32, (*CYAN, ease_out(prog(lt, 1.2, 1.8)) * a))


# ------------------------------------------------------------------ poolweight
def poolweight(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    # a small pool in perspective, 2 x 3 x 1 m
    x0, y0 = W * 0.08, H * 0.40
    _pool(c, x0, x0 + 520, y0 + 60, 220, lt, a)
    if labels:
        _b(c, "2 m x 3 m, 1 m deep", x0 + 260, y0 + 340, 32, (*sc.SUB, a))
        q = ease_out(prog(lt, 0.6, 1.2))
        _t(c, "ABOUT 81 TONNES", x0 + 260, y0 - 40, 58, (*SILVER, q * a))
    # elephants (rounded blobs) appearing one by one
    for k in range(13):
        q = ease_out(prog(lt, 1.2 + 0.12 * k, 1.5 + 0.12 * k))
        if q <= 0: continue
        ex = W * 0.56 + (k % 5) * 150; ey = H * 0.30 + (k // 5) * 150
        c.save(); c.translate(ex, ey); c.scale(q, q)
        c.save(); c.scale(1.0, 0.7); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*GREY, a); c.fill()
        c.arc(55, -20, 32, 0, 2 * math.pi); c.fill()
        c.set_line_width(14); c.set_line_cap(1); c.move_to(80, -10); c.curve_to(95, 20, 90, 40, 100, 50); c.stroke()
        for lx in (-35, -10, 15, 35):
            c.rectangle(lx - 8, 25, 16, 35); c.fill()
        c.restore()
    if labels:
        q = ease_out(prog(lt, 2.8, 3.4))
        _t(c, "= ABOUT 13 ELEPHANTS", W * 0.56 + 300, H * 0.78, 48, (*GOLD, q * a))


# ------------------------------------------------------------------ hgrules / hgrecap
RROWS = [("DON'T TOUCH IT", "and keep children and pets away"),
         ("NEVER VACUUM OR SWEEP", "it breaks it into droplets and spreads the vapour"),
         ("OPEN WINDOWS, LEAVE", "close the door to the rest of the home"),
         ("CALL FOR ADVICE", "poison centre or local health authority")]
CROWS = [("13.5 TIMES HEAVIER THAN WATER", "you'd lie on top, sunk to your shins standing"),
         ("A HARD LANDING", "about 13 times the push of a belly flop"),
         ("IT WON'T STICK", "you'd climb out dry, and very cold"),
         ("THE AIR IS THE DANGER", "the vapour, not the liquid, is what poisons")]


def _rows(c, lt, title, rows, upto, key):
    acc = sc.pal(key)[1]
    rows = rows[:upto] if upto else rows
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, title, x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i)) if (upto is None or i == len(rows) - 1) else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


def hgrules(c, lt, dur, key="payoff", labels=True, upto=None):
    _rows(c, lt, "IF MERCURY EVER SPILLS", RROWS, upto, key)


def hgrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    _rows(c, lt, "A FALL INTO MERCURY", CROWS, upto, key)


VIZ = {"hgpool": hgpool, "densbar": densbar, "floaters": floaters, "flop": flop, "beads": beads,
       "coldtouch": coldtouch, "vapour": vapour, "routes": routes, "hatter": hatter, "almaden": almaden,
       "fountain": fountain, "poolweight": poolweight, "hgrules": hgrules, "hgrecap": hgrecap}
