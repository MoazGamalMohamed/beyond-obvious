# -*- coding: utf-8 -*-
"""Crash visuals drawn in cairo (used by topics/bo_crash.py via viz=..., options in vopt={...}).

  drop10    - a car held three storeys up: hitting a wall at 50 km/h is the same speed change as falling
              about 10 m (h = v^2 / 2g with v = 13.9 m/s, g = 9.81 m/s^2 gives 9.8 m).
  vsquare   - the equation h = v^2 / 2g and the 50 km/h line worked out (lf_math, never typed unicode).
  storeys   - the same equation for 30, 50, 100 and 130 km/h: 3.5 m, 9.8 m, 39 m, 66 m (about 3 m a storey).
              vopt upto=N shows the first N rows.
  crumple   - a car front folding by 0.6 m during a crash that lasts about a tenth of a second.
  gscale    - average deceleration for the same 50 km/h stop over different distances, a = v^2 / 2d:
              0.9 m (crumple zone + belt stretch) about 11 g, 0.6 m (the car itself) about 16 g,
              5 cm (an unbelted head into the dashboard) about 200 g. Stapp's 46 g peak and a fighter pilot's
              9 g for comparison. vopt upto=N.
  threehits - the three collisions of every crash: the car, the body, the organs inside the body. vopt upto=N.
  backseat  - an unbelted 75 kg back-seat passenger stopped by the seat in front over about 25 cm:
              about 39 g, roughly 40 times body weight, about 3 tonnes pushing on whoever sits there.
  sledrun   - John Paul Stapp, 10 Dec 1954: 1,017 km/h to a stop in about 1.4 s, peak about 46 g.
  stretch   - the whole idea of crash safety: the same speed change spread over more distance and time.
  pedrisk   - WHO: a pedestrian's risk of death from a car front rises about 4.5 times from 50 to 65 km/h;
              every 1 % increase in mean speed raises the risk of a fatal crash by about 4 %.
  crecap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
PINK = (1.00, 0.52, 0.66)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
G = 9.81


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


def _car(c, x, y, s, a, col=CYAN, squash=0.0, flip=False):
    """Side-view car, (x, y) = middle of the ground line, s = scale (length about 420*s).
    squash 0..1 shortens the front (right side) by up to 0.6 m-equivalent (about 60 px * s)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.scale(-s if flip else s, s)
    f = 60 * squash
    c.new_path()
    c.move_to(-210, -40); c.line_to(-210, -95); c.line_to(-150, -100); c.line_to(-95, -165)
    c.line_to(70 - f * 0.3, -165); c.line_to(130 - f * 0.6, -105)
    c.line_to(205 - f, -95 + 8 * squash); c.line_to(210 - f, -40)
    c.close_path(); c.set_source_rgba(*col, 0.92 * a); c.fill_preserve()
    c.set_source_rgba(0.05, 0.06, 0.10, a); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-80, -150); c.line_to(-20, -150); c.line_to(-20, -108); c.line_to(-130, -108); c.close_path()
    c.move_to(0, -150); c.line_to(60 - f * 0.3, -150); c.line_to(105 - f * 0.5, -108); c.line_to(0, -108); c.close_path()
    c.set_source_rgba(0.80, 0.92, 1.0, 0.75 * a); c.fill()
    if squash > 0.02:   # folded bonnet lines
        c.set_source_rgba(0.05, 0.06, 0.10, a); c.set_line_width(3)
        for k in range(3):
            xx = 150 - f + 18 * k
            c.move_to(xx, -98); c.line_to(xx + 10, -70); c.line_to(xx, -44); c.stroke()
    for wx in (-130, 125 - f * 0.4):
        c.arc(wx, -38, 36, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.08, 0.10, a); c.fill()
        c.arc(wx, -38, 15, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.78, 0.82, a); c.fill()
    c.restore()


def _person(c, x, y, h, a, col=(0.95, 0.92, 0.88), lean=0.0):
    """Simple seated/standing figure, feet at (x, y), height h, lean in radians (forward = +)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(lean)
    c.set_source_rgba(*col, a); c.set_line_width(h * 0.07); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(0, 0); c.line_to(0, -h * 0.55); c.stroke()
    c.move_to(0, -h * 0.45); c.line_to(h * 0.22, -h * 0.30); c.stroke()
    c.arc(0, -h * 0.70, h * 0.13, 0, 2 * math.pi); c.fill()
    c.restore()


# ------------------------------------------------------------------ drop10
def drop10(c, lt, dur, key="cold", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.80; bx = W * 0.30; fh = 160          # three storeys of 160 px stand for about 10 m
    for k in range(3):                              # building
        y = gy - fh * (k + 1)
        _rrect(c, bx - 170, y, 340, fh, 6); c.set_source_rgba(0.20, 0.22, 0.32, 0.9 * a); c.fill_preserve()
        c.set_source_rgba(*GREY, a); c.set_line_width(3); c.stroke()
        for j in range(3):
            c.rectangle(bx - 135 + 95 * j, y + 40, 60, 70); c.set_source_rgba(1.0, 0.85, 0.45, 0.55 * a); c.fill()
    c.set_source_rgba(*GREY, a); c.set_line_width(4); c.move_to(W * 0.05, gy); c.line_to(W * 0.95, gy); c.stroke()
    # height marker
    q = ease_out(prog(lt, 0.6, 1.4))
    mx = bx + 240
    c.set_source_rgba(*GOLD, a * q); c.set_line_width(4)
    c.move_to(mx, gy); c.line_to(mx, gy - 3 * fh * q); c.stroke()
    for yy in (gy, gy - 3 * fh * q):
        c.move_to(mx - 20, yy); c.line_to(mx + 20, yy); c.stroke()
    if labels: _t(c, "10 M", mx + 90, gy - 1.5 * fh + 18, 64, (*GOLD, q))
    # car dropping from the roof, then a car hitting a wall on the right
    fall = ease(prog(lt, 1.6, 2.6)) if lt < dur - 0.2 else 1.0
    cy = gy - 3 * fh - 10 + (3 * fh) * (fall ** 2) * 0.999
    c.rectangle(bx - 330, gy - 3 * fh - 8, 160, 8); c.set_source_rgba(*GREY, a); c.fill()   # ledge
    _car(c, bx - 250, min(cy, gy), 0.55, a, col=acc, squash=0.8 if fall >= 0.999 else 0.0)
    wx = W * 0.86
    c.rectangle(wx, gy - 260, 40, 260); c.set_source_rgba(*GREY, a); c.fill()
    drive = ease(prog(lt, 1.6, 2.6))
    _car(c, lerp(W * 0.55, wx - 0.55 * 210, drive), gy, 0.55, a, col=PINK, squash=0.8 if drive >= 0.999 else 0.0)
    if labels:
        _t(c, "SAME HIT", W / 2, 150, 60, (*sc.INK, a))
        b = ease_out(prog(lt, 2.8, 3.3))
        _t(c, "FALLING 10 M", bx - 120, gy + 70, 40, (*acc, b))
        _t(c, "A WALL AT 50 KM/H", W * 0.72, gy + 70, 40, (*PINK, b))


# ------------------------------------------------------------------ vsquare
def vsquare(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$h=\dfrac{v^2}{2g}$", 0.30, acc, 70),
            (r"$v=50\ \mathrm{km/h}=13.9\ \mathrm{m/s}$", 0.50, sc.INK, 40),
            (r"$h=\dfrac{(13.9\ \mathrm{m/s})^2}{2\times 9.81\ \mathrm{m/s^2}}\approx 9.8\ \mathrm{m}$", 0.64, GOLD, 40))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.1 * k, 0.9 + 1.1 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "HOW HIGH YOU'D FALL TO REACH THAT SPEED", W / 2, H * 0.14, 40, (*sc.INK, a))
        q = ease_out(prog(lt, 3.6, 4.1))
        _t(c, "h: HEIGHT   v: SPEED   g: GRAVITY", W / 2, H * 0.78, 28, (*sc.SUB, q))


# ------------------------------------------------------------------ storeys
SROWS = [(30, "ONE STOREY"), (50, "THREE STOREYS"), (100, "THIRTEEN STOREYS"), (130, "TWENTY-TWO STOREYS")]


def storeys(c, lt, dur, key="hour", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SROWS[:upto] if upto else SROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "THE FALL HIDING IN EACH SPEED", W / 2, 140, 44, (*sc.INK, a))
    base, top = H * 0.74, H * 0.24
    hmax = (130 / 3.6) ** 2 / (2 * G)
    for j, (kmh, lab) in enumerate(rows):
        h = (kmh / 3.6) ** 2 / (2 * G)
        x = W * (0.22 + 0.19 * j)
        q = ease(prog(lt, 0.4 + 0.7 * j, 1.2 + 0.7 * j))
        if q <= 0: continue
        bh = max((base - top) * h / hmax * q, 10)
        col = tuple(lerp(CYAN[i], RED[i], j / 3.0) for i in range(3))
        _rrect(c, x - 80, base - bh, 160, bh, 14); c.set_source_rgba(*col, 0.92); c.fill()
        if labels:
            _t(c, "%d KM/H" % kmh, x, base + 56, 40, (*sc.INK, q))
            _t(c, "%s M" % (("%.1f" % h) if h < 10 else ("%d" % round(h))), x, base - bh - 24, 40, (*col, q))
            _t(c, lab, x, base + 96, 24, (*sc.SUB, q))
    if labels and not upto:
        q = ease_out(prog(lt, 3.6, 4.1))
        _t(c, "DOUBLE THE SPEED, FOUR TIMES THE FALL", W / 2, 205, 36, (*GOLD, q))


# ------------------------------------------------------------------ crumple
def crumple(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.66; wx = W * 0.76
    c.rectangle(wx, gy - 330, 50, 330); c.set_source_rgba(*GREY, a); c.fill()
    c.set_source_rgba(*GREY, a); c.set_line_width(4); c.move_to(W * 0.08, gy); c.line_to(W * 0.92, gy); c.stroke()
    q = ease(prog(lt, 0.8, 2.6))                     # slow motion: 0.1 s stretched over ~1.8 s
    s = 1.0
    come = ease(prog(lt, 0.0, 0.8))
    _car(c, lerp(W * 0.10 + 210, wx - 210 * s, come) + 60 * s * q, gy, s, a, col=acc, squash=q)
    if q > 0.02:
        c.set_source_rgba(*GOLD, a); c.set_line_width(4)
        x0, x1 = wx - 60 * s * q, wx
        c.move_to(x0, gy + 40); c.line_to(x1, gy + 40); c.stroke()
    if labels:
        _t(c, "A CRASH IN SLOW MOTION", W / 2, 140, 44, (*sc.INK, a))
        ms = int(round(100 * q))
        _t(c, "%d MS" % ms, W * 0.22, 260, 72, (*GOLD, a))
        _t(c, "FRONT FOLDS UP TO ~0.6 M", W * 0.62, gy + 100, 34, (*GOLD, ease_out(prog(lt, 1.6, 2.1))))
        _t(c, "THE WHOLE CRASH: ABOUT 0.1 S", W / 2, gy + 160, 36, (*sc.SUB, ease_out(prog(lt, 2.8, 3.3))))


# ------------------------------------------------------------------ gscale
GROWS = [("FIGHTER PILOT, HARD TURN", 9.0, GREY),
         ("YOU, BELTED: ~0.9 M TO STOP", (50 / 3.6) ** 2 / (2 * 0.9) / G, GREEN),
         ("THE CAR ITSELF: 0.6 M", (50 / 3.6) ** 2 / (2 * 0.6) / G, CYAN),
         ("STAPP'S ROCKET SLED, PEAK", 46.0, GOLD),
         ("HEAD INTO DASHBOARD: 5 CM", (50 / 3.6) ** 2 / (2 * 0.05) / G, RED)]


def gscale(c, lt, dur, key="week", labels=True, upto=None):
    rows = GROWS[:upto] if upto else GROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, rh = W * 0.10, H * 0.22, 118
    if labels:
        _t(c, "THE SAME 50 KM/H STOP, IN G", W / 2, 140, 44, (*sc.INK, a))
        _math(c, r"$a=\dfrac{v^2}{2d}$", W * 0.86, 150, 40, GOLD, a)
    span = W * 0.50
    for i, (lab, gv, col) in enumerate(rows):
        q = ease(prog(lt, 0.4 + 0.6 * i, 1.1 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        bw = span * math.log10(1 + gv) / math.log10(1 + 200) * q
        if labels: _t(c, lab, x0, y + 40, 32, (*sc.INK, q), align="l")
        _rrect(c, x0 + W * 0.30, y + 6, max(bw, 14), 50, 12); c.set_source_rgba(*col, 0.92); c.fill()
        if labels: _t(c, "%d G" % round(gv), x0 + W * 0.30 + bw + 20, y + 46, 40, (*col, q), align="l")
    if labels and (not upto or upto >= len(GROWS)):
        q = ease_out(prog(lt, 0.6 + 0.6 * len(rows), 1.1 + 0.6 * len(rows)))
        _t(c, "LOGARITHMIC BARS   d: STOPPING DISTANCE", x0, y0 + rh * len(rows) + 20, 26, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ threehits
HITS = [("1", "THE CAR HITS THE WALL", "the car stops in about a tenth of a second"),
        ("2", "YOU HIT THE CAR", "your body is still doing 50 km/h"),
        ("3", "YOUR ORGANS HIT YOU", "brain against skull, heart against ribs")]


def threehits(c, lt, dur, key="year", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = HITS[:upto] if upto else HITS
    x0, y0, rh = W * 0.14, H * 0.22, 170
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "EVERY CRASH IS THREE CRASHES", x0, y0 - 40, 44, (*sc.INK, a), align="l")
    for i, (n, h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.7 * i, 0.8 + 0.7 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 100, 100, 24); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, n, x0 + 50, y + 72, 62, (*acc, q))
        if labels:
            _t(c, h1, x0 + 140, y + 52, 50, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 140, y + 98, 32, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ backseat
def backseat(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.70
    c.set_source_rgba(*GREY, a); c.set_line_width(4); c.move_to(W * 0.10, gy); c.line_to(W * 0.90, gy); c.stroke()
    for sx, lab, col in ((W * 0.62, "FRONT", GREEN), (W * 0.36, "BACK", RED)):
        _rrect(c, sx - 20, gy - 260, 40, 260, 14); c.set_source_rgba(0.30, 0.32, 0.42, a); c.fill()
        _rrect(c, sx - 20, gy - 40, 150, 40, 10); c.fill()
    _person(c, W * 0.62 + 60, gy - 40, 220, a, col=GREEN, lean=0.0)
    q = ease(prog(lt, 1.0, 1.9))
    _person(c, W * 0.36 + 60 + 170 * q, gy - 40, 220, a, col=RED, lean=0.6 * q)
    if labels:
        _t(c, "AN UNBELTED BACK-SEAT PASSENGER", W / 2, 140, 44, (*sc.INK, a))
        b = ease_out(prog(lt, 2.0, 2.5))
        _t(c, "75 KG AT 50 KM/H", W * 0.30, 250, 40, (*sc.SUB, b))
        _t(c, "STOPPED IN ~25 CM", W * 0.70, 250, 40, (*sc.SUB, b))
        d = ease_out(prog(lt, 2.8, 3.3))
        _t(c, "ABOUT 40 TIMES BODY WEIGHT", W / 2, gy + 90, 56, (*GOLD, d))
        _t(c, "ABOUT 3 TONNES INTO THE SEAT IN FRONT", W / 2, gy + 140, 30, (*sc.SUB, d))


# ------------------------------------------------------------------ sledrun
def sledrun(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y = W * 0.12, W * 0.88, H * 0.56
    c.set_source_rgba(*GREY, a); c.set_line_width(6); c.move_to(x0, y + 30); c.line_to(x1, y + 30); c.stroke()
    q = ease(prog(lt, 0.6, 2.6))
    sx = lerp(x0 + 40, x1 - 120, q)
    _rrect(c, sx - 80, y - 50, 160, 80, 16); c.set_source_rgba(*acc, 0.92 * a); c.fill()
    _person(c, sx, y - 50, 110, a, col=(0.95, 0.92, 0.88), lean=0.0)
    for k in range(4):                                # exhaust streaks while accelerating
        if q < 0.7:
            c.set_source_rgba(*GOLD, 0.5 * a * (1 - q)); c.set_line_width(6)
            c.move_to(sx - 90, y - 40 + 20 * k); c.line_to(sx - 90 - 120 * (1 - q), y - 40 + 20 * k); c.stroke()
    if labels:
        _t(c, "JOHN PAUL STAPP, 10 DECEMBER 1954", W / 2, 140, 40, (*sc.INK, a))
        b = ease_out(prog(lt, 1.0, 1.5))
        _t(c, "1,017 KM/H", W * 0.30, 300, 64, (*GOLD, b))
        d = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "TO ZERO IN ABOUT 1.4 S", W * 0.70, 300, 44, (*sc.INK, d))
        e = ease_out(prog(lt, 3.2, 3.7))
        _t(c, "PEAK: ABOUT 46 G", W / 2, H * 0.74, 56, (*RED, e))


# ------------------------------------------------------------------ stretch
def stretch(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = [("WITHOUT CRUMPLE ZONE OR BELT", 0.05, RED), ("CRUMPLE ZONE", 0.6, CYAN), ("CRUMPLE ZONE + BELT + AIRBAG", 0.9, GREEN)]
    x0 = W * 0.12; span = W * 0.62
    if labels:
        _t(c, "SAME SPEED CHANGE. MORE DISTANCE. FEWER G.", W / 2, 140, 44, (*sc.INK, a))
    for i, (lab, d, col) in enumerate(rows):
        q = ease(prog(lt, 0.4 + 0.8 * i, 1.4 + 0.8 * i))
        if q <= 0: continue
        y = H * 0.28 + 150 * i
        if labels: _t(c, lab, x0, y, 32, (*sc.INK, q), align="l")
        _rrect(c, x0, y + 20, max(span * d / 0.9 * q, 12), 46, 12); c.set_source_rgba(*col, 0.92); c.fill()
        gv = (50 / 3.6) ** 2 / (2 * d) / G
        if labels: _t(c, ("%d CM" % round(d * 100)) + ":  %d G" % round(gv), x0 + span + 40, y + 58, 38, (*col, q), align="l")


# ------------------------------------------------------------------ pedrisk
def pedrisk(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "A PEDESTRIAN HIT BY A CAR FRONT", W / 2, 140, 44, (*sc.INK, a))
        _t(c, "WORLD HEALTH ORGANIZATION", W / 2, 190, 26, (*sc.SUB, a))
    base, top = H * 0.72, H * 0.30
    for j, (lab, v, col) in enumerate((("50 KM/H", 1.0, CYAN), ("65 KM/H", 4.5, RED))):
        x = W * (0.36 + 0.28 * j)
        q = ease(prog(lt, 0.5 + 0.8 * j, 1.4 + 0.8 * j))
        if q <= 0: continue
        h = (base - top) * v / 4.5 * q
        _rrect(c, x - 100, base - h, 200, max(h, 30), 18); c.set_source_rgba(*col, 0.92); c.fill()
        if labels: _t(c, lab, x, base + 56, 40, (*sc.INK, q))
    if labels:
        q = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "RISK OF DEATH: ABOUT 4.5 TIMES HIGHER", W / 2, top - 40, 46, (*GOLD, q))
        r = ease_out(prog(lt, 3.4, 3.9))
        _t(c, "+1% AVERAGE SPEED  =  ABOUT +4% FATAL CRASHES", W / 2, base + 120, 32, (*sc.SUB, r))


# ------------------------------------------------------------------ crecap
CROWS = [("50 KM/H IS A 10 M FALL", "the fall hides in the square of the speed"),
         ("A CRASH LASTS A TENTH OF A SECOND", "and every crash is three crashes"),
         ("DISTANCE IS SAFETY", "crumple zones, belts and airbags buy centimetres"),
         ("SMALL SPEEDS, BIG FALLS", "30 km/h is one storey, 50 is three")]


def crecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = CROWS[:upto] if upto else CROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT 50 KM/H REALLY MEANS", x0, y0 - 30, 40, (*sc.INK, a), align="l")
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


VIZ = {"drop10": drop10, "vsquare": vsquare, "storeys": storeys, "crumple": crumple, "gscale": gscale,
       "threehits": threehits, "backseat": backseat, "sledrun": sledrun, "stretch": stretch,
       "pedrisk": pedrisk, "crecap": crecap}
