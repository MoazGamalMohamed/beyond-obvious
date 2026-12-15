# -*- coding: utf-8 -*-
"""Hibernation visuals drawn in cairo (used by topics/hibernate.py via viz=..., options in vopt={...}).

  hbbed      - a bedroom window with falling snow, a sleeper, and a calendar flipping from November to March.
  hbanimals  - three hibernators: black bear, arctic ground squirrel, fat-tailed dwarf lemur. vopt pick=0|1|2 highlights one.
  hbtemp     - body temperatures: you 37 C, a hibernating bear about 31-35 C, an arctic ground squirrel about -3 C.
               vopt upto=N.
  hbdials    - a ground squirrel turning itself down: heartbeat 200 -> under 10 a minute, breaths, energy use.
  hbfuel     - the energy sum for a sleeping human: about 1,600 kcal a day normally, about 400 at a quarter;
               15 kg of body fat holds about 115,000 kcal -> roughly 290 days (lf_math). Rough, best case.
  hbheart    - a heartbeat trace that turns chaotic as the body cools below about 28 C.
  hbbone     - bone lost over six months: astronaut in orbit (about 1% a month) vs hibernating bear (very little).
  hbarousal  - a winter of body temperature in a ground squirrel: long cold dips broken by short warm-ups.
  hbsynapse  - brain-cell connections that shrink back in torpor and regrow within hours of warming up.
  hbcool     - how cold doctors (and one survivor) have taken a human body: 37, 33, about 20, 13.7 C.
  hbmouse    - a mouse put into a torpor-like state by switching on a group of brain cells (2020) or by ultrasound (2023).
  hbship     - a ship to Mars with the crew asleep in pods: less food, water and room needed.
  hbrecap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

ICE = (0.62, 0.86, 1.00)
GOLD = (1.00, 0.78, 0.30)
ORANGE = (1.00, 0.56, 0.30)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.55)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
BEAR = (0.36, 0.25, 0.18)
SQUIRREL = (0.78, 0.58, 0.36)
LEMUR = (0.68, 0.66, 0.62)
BLANKET = (0.30, 0.42, 0.72)
SKIN = (0.93, 0.74, 0.60)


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


def _math(c, tex, x, y, fs, col, a):
    if a <= 0: return
    import lf_math
    es = lf_math.surface(tex, color="#%02X%02X%02X" % tuple(int(v * 255) for v in col), fontsize=fs)
    sw, sh = es.get_width() / 2.0, es.get_height() / 2.0
    c.save(); c.translate(x - sw / 2, y - sh / 2); c.scale(0.5, 0.5)
    c.set_source_surface(es, 0, 0); c.paint_with_alpha(a); c.restore()


def _circ(c, x, y, r, col, a):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def _ell(c, x, y, rx, ry, col, a, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(rx, ry); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, a); c.fill()


def _snow(c, lt, a, x0=0, y0=0, w=W, h=H, n=70, seed=3):
    rng = random.Random(seed)
    for _ in range(n):
        x = x0 + rng.random() * w; sp = 30 + rng.random() * 50; r = 2 + rng.random() * 3
        y = y0 + ((rng.random() * h + lt * sp) % h)
        _circ(c, x + 8 * math.sin(lt + x), y, r, WHITE, 0.7 * a)


# ------------------------------------------------------------------ icons
def bear(c, x, y, s, a, sleep=True):
    """curled-up sleeping bear, centred at (x, y)."""
    _ell(c, x, y, 150 * s, 90 * s, BEAR, a)
    _circ(c, x - 120 * s, y - 20 * s, 62 * s, BEAR, a)
    _circ(c, x - 150 * s, y - 72 * s, 20 * s, BEAR, a); _circ(c, x - 96 * s, y - 76 * s, 20 * s, BEAR, a)
    _ell(c, x - 168 * s, y - 6 * s, 26 * s, 20 * s, (0.55, 0.42, 0.32), a)
    _circ(c, x - 186 * s, y - 14 * s, 7 * s, (0.1, 0.07, 0.05), a)
    c.set_source_rgba(0.1, 0.07, 0.05, a); c.set_line_width(4 * s)
    if sleep:
        c.move_to(x - 140 * s, y - 32 * s); c.line_to(x - 120 * s, y - 30 * s); c.stroke()
    else:
        _circ(c, x - 132 * s, y - 34 * s, 6 * s, (0.1, 0.07, 0.05), a)


def squirrel(c, x, y, s, a):
    """a ground squirrel curled into a ball with its tail over its head."""
    _circ(c, x, y, 70 * s, SQUIRREL, a)
    c.save(); c.translate(x, y)
    c.move_to(40 * s, 50 * s); c.curve_to(120 * s, 20 * s, 90 * s, -90 * s, -10 * s, -80 * s)
    c.curve_to(30 * s, -50 * s, 50 * s, 0, 20 * s, 40 * s); c.close_path()
    c.set_source_rgba(0.62, 0.44, 0.26, a); c.fill(); c.restore()
    _circ(c, x - 40 * s, y - 10 * s, 30 * s, (0.86, 0.68, 0.46), a)
    c.set_source_rgba(0.15, 0.1, 0.05, a); c.set_line_width(3 * s)
    c.move_to(x - 56 * s, y - 16 * s); c.line_to(x - 40 * s, y - 14 * s); c.stroke()


def lemur(c, x, y, s, a):
    """a small lemur asleep in a tree hollow, its fat tail wrapped round."""
    c.save(); c.translate(x, y)
    c.arc(0, 0, 110 * s, 0, 2 * math.pi); c.set_source_rgba(0.24, 0.17, 0.12, a); c.fill()
    _ell(c, 0, 10 * s, 70 * s, 55 * s, LEMUR, a)
    _circ(c, -40 * s, -30 * s, 34 * s, LEMUR, a)
    _circ(c, -50 * s, -34 * s, 10 * s, (0.95, 0.95, 0.92), a)
    c.set_source_rgba(0.15, 0.12, 0.1, a); c.set_line_width(3 * s)
    c.move_to(-56 * s, -34 * s); c.line_to(-44 * s, -34 * s); c.stroke()
    c.move_to(50 * s, 40 * s); c.curve_to(100 * s, 30 * s, 90 * s, -60 * s, 30 * s, -40 * s)
    c.set_source_rgba(0.55, 0.52, 0.48, a); c.set_line_width(26 * s); c.set_line_cap(1); c.stroke()
    c.restore()


def sleeper(c, x, y, s, a):
    """a person asleep under a blanket, head on the left."""
    _rrect(c, x - 260 * s, y - 10 * s, 520 * s, 60 * s, 18 * s); c.set_source_rgba(0.85, 0.85, 0.9, a); c.fill()
    _rrect(c, x - 300 * s, y - 40 * s, 120 * s, 50 * s, 22 * s); c.set_source_rgba(0.92, 0.92, 0.96, a); c.fill()
    _circ(c, x - 230 * s, y - 52 * s, 44 * s, SKIN, a)
    c.arc(x - 230 * s, y - 64 * s, 46 * s, math.pi * 1.05, math.pi * 1.95); c.set_source_rgba(0.25, 0.18, 0.14, a); c.fill()
    c.set_source_rgba(0.2, 0.15, 0.12, a); c.set_line_width(3 * s)
    c.move_to(x - 252 * s, y - 50 * s); c.line_to(x - 236 * s, y - 48 * s); c.stroke()
    c.move_to(x - 190 * s, y - 20 * s); c.curve_to(x - 60 * s, y - 90 * s, x + 120 * s, y - 90 * s, x + 250 * s, y - 20 * s)
    c.line_to(x + 250 * s, y + 10 * s); c.line_to(x - 190 * s, y + 10 * s); c.close_path()
    c.set_source_rgba(*BLANKET, a); c.fill()


# ------------------------------------------------------------------ hbbed
MONTHS = ["NOVEMBER", "DECEMBER", "JANUARY", "FEBRUARY", "MARCH"]


def hbbed(c, lt, dur, key="cold", labels=True, shift=0):
    if shift:
        c.save(); c.translate(shift, 0); hbbed(c, lt, dur, key, labels); c.restore(); return
    a = ease_out(prog(lt, 0.0, 0.5))
    wx, wy, ww, wh = W * 0.58, H * 0.12, 520, 400
    c.rectangle(wx, wy, ww, wh); c.set_source_rgba(0.08, 0.12, 0.22, a); c.fill()
    c.save(); c.rectangle(wx, wy, ww, wh); c.clip(); _snow(c, lt, a, wx, wy, ww, wh, n=40); c.restore()
    c.set_source_rgba(0.35, 0.30, 0.26, a); c.set_line_width(14); c.rectangle(wx, wy, ww, wh); c.stroke()
    c.move_to(wx + ww / 2, wy); c.line_to(wx + ww / 2, wy + wh); c.move_to(wx, wy + wh / 2); c.line_to(wx + ww, wy + wh / 2); c.stroke()
    _circ(c, wx + ww * 0.78, wy + wh * 0.22, 30, (0.95, 0.95, 0.85), a)
    # bed
    c.set_source_rgba(0.35, 0.26, 0.20, a); c.rectangle(W * 0.08, H * 0.66, 700, 40); c.fill()
    c.rectangle(W * 0.08, H * 0.50, 30, 200); c.fill()
    sleeper(c, W * 0.08 + 360, H * 0.64, 1.0, a)
    # zzz
    for k in range(3):
        ph = (lt * 0.5 + k / 3) % 1
        _t(c, "z", W * 0.08 + 150 + 40 * k + 30 * ph, H * 0.48 - 80 * ph, 40 + 14 * k, (*WHITE, a * math.sin(math.pi * ph)))
    # calendar
    i = min(int(lt / max(dur, 4.0) * 5.5), 4)
    cx, cy = W * 0.20, H * 0.14
    if labels:
        _rrect(c, cx - 140, cy, 280, 180, 16); c.set_source_rgba(0.96, 0.95, 0.92, a); c.fill()
        c.rectangle(cx - 140, cy, 280, 50); c.set_source_rgba(*RED, a); c.fill()
        _t(c, MONTHS[i], cx, cy + 124, 40, (0.15, 0.12, 0.12, a))


# ------------------------------------------------------------------ hbanimals
ANIMALS = (("BLACK BEAR", "UP TO 7 MONTHS IN A DEN"), ("ARCTIC GROUND SQUIRREL", "ABOUT 8 MONTHS UNDERGROUND"),
           ("FAT-TAILED DWARF LEMUR", "A PRIMATE: UP TO 7 MONTHS IN A TREE"))


def hbanimals(c, lt, dur, key="hour", labels=True, pick=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    for j in range(3):
        q = ease_out(prog(lt, 0.3 + 0.6 * j, 0.9 + 0.6 * j))
        if q <= 0: continue
        x = W * (0.20 + 0.30 * j); y = H * 0.44
        dim = 1.0 if pick is None or pick == j else 0.35
        _rrect(c, x - 270, H * 0.16, 540, H * 0.60, 30)
        c.set_source_rgba(1, 1, 1, 0.05 * q * dim); c.fill_preserve()
        c.set_source_rgba(*(GOLD if pick == j else GREY), 0.6 * q * dim); c.set_line_width(4); c.stroke()
        if j == 0: bear(c, x + 40, y, 1.0, q * dim)
        elif j == 1: squirrel(c, x, y, 1.4, q * dim)
        else: lemur(c, x, y, 1.2, q * dim)
        if labels:
            _t(c, ANIMALS[j][0], x, H * 0.66, 34, (*WHITE, q * dim))
            _b(c, ANIMALS[j][1], x, H * 0.71, 24, (*GOLD, q * dim))


# ------------------------------------------------------------------ hbtemp
TEMPS = (("YOU", 37, ORANGE), ("HIBERNATING BEAR", 33, GOLD), ("ARCTIC GROUND SQUIRREL", -3, ICE))


def hbtemp(c, lt, dur, key="hour", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = TEMPS[:upto] if upto else TEMPS
    if labels: _t(c, "BODY TEMPERATURE", W / 2, H * 0.12, 44, (*WHITE, a))
    lo, hi = -10.0, 40.0
    y0, y1 = H * 0.78, H * 0.22
    yz = lerp(y0, y1, (0 - lo) / (hi - lo))
    if labels:
        c.set_source_rgba(*ICE, 0.5 * a); c.set_line_width(2); c.set_dash([8, 8])
        c.move_to(W * 0.12, yz); c.line_to(W * 0.88, yz); c.stroke(); c.set_dash([])
        _b(c, "WATER FREEZES: 0 C", W * 0.12, yz - 12, 24, (*ICE, a), align="l")
    for j, (lab, tc, col) in enumerate(rows):
        x = W * (0.30 + 0.20 * j)
        q = ease(prog(lt, 0.4 + 0.8 * j, 1.6 + 0.8 * j)) if (upto is None or j == len(rows) - 1) else 1.0
        _rrect(c, x - 30, y1 - 20, 60, y0 - y1 + 40, 30); c.set_source_rgba(1, 1, 1, 0.12 * a); c.fill()
        _circ(c, x, y0 + 40, 50, col, a)
        top = lerp(y0, lerp(y0, y1, (tc - lo) / (hi - lo)), q)
        c.rectangle(x - 18, top, 36, y0 + 20 - top); c.set_source_rgba(*col, a); c.fill()
        if labels:
            _t(c, "%d C" % tc if tc >= 0 else "MINUS %d C" % -tc, x, top - 24, 40, (*col, q * a))
            _b(c, lab, x, y0 + 130, 26, (*WHITE, q * a))


# ------------------------------------------------------------------ hbdials
def _dial(c, x, y, r, frac, col, a):
    c.set_source_rgba(1, 1, 1, 0.12 * a); c.set_line_width(22)
    c.arc(x, y, r, math.pi * 0.75, math.pi * 2.25); c.stroke()
    c.set_source_rgba(*col, a); c.arc(x, y, r, math.pi * 0.75, math.pi * (0.75 + 1.5 * max(frac, 0.01))); c.stroke()


def hbdials(c, lt, dur, key="week", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    k = ease(prog(lt, 0.8, max(dur * 0.6, 3.0)))
    rows = (("HEARTBEAT", 200, 8, "A MINUTE"), ("BREATHS", 60, 2, "A MINUTE"), ("ENERGY USE", 100, 3, "% OF NORMAL"))
    if labels: _t(c, "A GROUND SQUIRREL TURNS ITSELF DOWN", W / 2, H * 0.12, 42, (*WHITE, a))
    for j, (lab, v0, v1, unit) in enumerate(rows):
        x = W * (0.22 + 0.28 * j); y = H * 0.46
        v = lerp(v0, v1, k)
        _dial(c, x, y, 150, v / v0, ORANGE if k < 0.5 else ICE, a)
        if labels:
            _t(c, "%d" % round(v), x, y + 30, 90, (*WHITE, a))
            _b(c, unit, x, y + 80, 26, (*GREY, a))
            _t(c, lab, x, y + 220, 36, (*GOLD, a))


# ------------------------------------------------------------------ hbfuel
def hbfuel(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$t=\dfrac{E_{\mathrm{fat}}}{P}$", 0.28, acc, 70),
            (r"$E_{\mathrm{fat}}\approx 15\ \mathrm{kg}\times 7700\ \mathrm{kcal/kg}\approx 115\,000\ \mathrm{kcal}$", 0.47, sc.INK, 38),
            (r"$P\approx \frac{1}{4}\times 1600\ \mathrm{kcal/day}\approx 400\ \mathrm{kcal/day}$", 0.58, sc.INK, 38),
            (r"$t\approx 290\ \mathrm{days}$", 0.70, GOLD, 50))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.0 * k, 0.9 + 1.0 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "HOW LONG COULD YOUR FAT LAST? (ROUGH, BEST CASE)", W / 2, H * 0.12, 40, (*WHITE, a))
        q = ease_out(prog(lt, 4.2, 4.8))
        _math(c, r"$t$: time   $E_{\mathrm{fat}}$: energy stored in body fat   $P$: energy used per day", W / 2, H * 0.80, 26, sc.SUB, q)


# ------------------------------------------------------------------ hbheart
def hbheart(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    k = ease(prog(lt, 0.5, max(dur * 0.7, 3.0)))
    temp = lerp(37, 26, k)
    x0, x1, y = W * 0.10, W * 0.66, H * 0.46
    c.new_path()
    n = 400
    for i in range(n + 1):
        f = i / n; x = lerp(x0, x1, f)
        local = lerp(37, 26, clamp(k - (1 - f) * 0.3))      # newest beats on the right
        if local > 28:
            ph = (f * 8 + lt * 0.0) % 1.0
            yy = y - (160 if 0.48 < ph < 0.52 else (-40 if 0.53 < ph < 0.56 else 0)) + 10 * math.sin(ph * 6.28)
        else:
            yy = y + 50 * math.sin(f * 90 + lt * 7) * math.sin(f * 23 + 1.3)
        (c.line_to if i else c.move_to)(x, yy)
    c.set_source_rgba(*(GREEN if temp > 28 else RED), a); c.set_line_width(5); c.stroke()
    # thermometer
    tx = W * 0.82
    _rrect(c, tx - 30, H * 0.18, 60, H * 0.52, 30); c.set_source_rgba(1, 1, 1, 0.12 * a); c.fill()
    _circ(c, tx, H * 0.74, 50, ORANGE if temp > 28 else ICE, a)
    top = lerp(H * 0.70, H * 0.22, (temp - 20) / 20.0)
    c.rectangle(tx - 18, top, 36, H * 0.72 - top); c.set_source_rgba(*(ORANGE if temp > 28 else ICE), a); c.fill()
    if labels:
        _t(c, "%d C" % round(temp), tx, top - 24, 48, (*WHITE, a))
        _t(c, "A HUMAN HEART AS THE BODY COOLS", W * 0.38, H * 0.14, 40, (*WHITE, a))
        q = ease_out(prog(temp, 28.5, 27.5)) if temp < 28.5 else 0.0
        _t(c, "BELOW ABOUT 28 C: THE RHYTHM CAN FAIL", W * 0.38, H * 0.72, 40, (*RED, q * a))


# ------------------------------------------------------------------ hbbone
def hbbone(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "BONE LOST IN SIX MONTHS OF NOT MOVING", W / 2, H * 0.12, 42, (*WHITE, a))
    rows = (("ASTRONAUT IN ORBIT", 6.0, RED, "ABOUT 6 %"), ("HIBERNATING BEAR", 0.4, GREEN, "ALMOST NONE"))
    x0, x1 = W * 0.34, W * 0.86
    for j, (lab, v, col, txt) in enumerate(rows):
        y = H * (0.32 + 0.22 * j)
        q = ease(prog(lt, 0.4 + 0.9 * j, 1.4 + 0.9 * j))
        if q <= 0: continue
        bw = max((x1 - x0) * v / 7.0 * q, 12)
        _rrect(c, x0, y, bw, 80, 14); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels:
            _t(c, lab, x0 - 24, y + 54, 36, (*WHITE, q * a), align="r")
            _t(c, txt, x0 + bw + 24, y + 54, 40, (*col, q * a), align="l")
    if labels:
        q = ease_out(prog(lt, 2.6, 3.2))
        _b(c, "ASTRONAUTS: ABOUT 1 % OF HIP BONE A MONTH (NASA)", W / 2, H * 0.80, 28, (*GREY, q * a))


# ------------------------------------------------------------------ hbarousal
def _tb(f):
    """body temperature (C) of a ground squirrel through one winter, f in 0..1 (illustrative)."""
    if f < 0.06: return lerp(37, 3, f / 0.06)
    if f > 0.94: return lerp(3, 37, (f - 0.94) / 0.06)
    ph = ((f - 0.06) / 0.88 * 9) % 1.0
    return 37.0 if ph > 0.95 else 2.0 + 2 * math.sin(f * 30)


def hbarousal(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, y1 = W * 0.12, W * 0.88, H * 0.74, H * 0.24
    c.set_source_rgba(*GREY, a); c.set_line_width(3)
    c.move_to(x0, y1); c.line_to(x0, y0); c.line_to(x1, y0); c.stroke()
    q = ease(prog(lt, 0.3, max(dur * 0.6, 3.0)))
    c.new_path()
    n = 600
    for i in range(int(n * q) + 1):
        f = i / n
        (c.line_to if i else c.move_to)(lerp(x0, x1, f), lerp(y0, y1, _tb(f) / 40.0))
    c.set_source_rgba(*ICE, a); c.set_line_width(4); c.stroke()
    if labels:
        _t(c, "ONE WINTER IN A GROUND SQUIRREL (ILLUSTRATIVE)", W / 2, H * 0.12, 40, (*WHITE, a))
        _b(c, "37 C", x0 - 14, lerp(y0, y1, 37 / 40.0) + 8, 26, (*GREY, a), align="r")
        _b(c, "0 C", x0 - 14, y0 + 8, 26, (*GREY, a), align="r")
        _b(c, "AUTUMN", x0, y0 + 40, 26, (*GREY, a), align="l"); _b(c, "SPRING", x1, y0 + 40, 26, (*GREY, a), align="r")
        q2 = ease_out(prog(lt, 2.6, 3.2))
        _t(c, "WARM-UPS EVERY WEEK OR TWO: THEY USE MOST OF THE ENERGY", W / 2, H * 0.84, 32, (*GOLD, q2 * a))


# ------------------------------------------------------------------ hbsynapse
def hbsynapse(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    k = 0.5 + 0.5 * math.cos(lt * 2 * math.pi / max(dur, 6.0) * 1.0)    # 1 = full connections
    rng = random.Random(5)
    cells = [(W * (0.22 + 0.56 * rng.random()), H * (0.22 + 0.48 * rng.random())) for _ in range(9)]
    for i, (x, y) in enumerate(cells):
        for j, (x2, y2) in enumerate(cells):
            if j <= i or math.hypot(x2 - x, y2 - y) > 520: continue
            ex, ey = lerp(x, x2, 0.5 * k), lerp(y, y2, 0.5 * k)
            c.set_source_rgba(*GOLD, 0.7 * a); c.set_line_width(4)
            c.move_to(x, y); c.line_to(ex, ey); c.stroke()
            c.move_to(x2, y2); c.line_to(lerp(x2, x, 0.5 * k), lerp(y2, y, 0.5 * k)); c.stroke()
        _circ(c, x, y, 26, (0.95, 0.6, 0.85), a)
    if labels:
        _t(c, "COLD: CONNECTIONS SHRINK" if k < 0.5 else "WARM: THEY GROW BACK", W / 2, H * 0.12, 44, (*(ICE if k < 0.5 else GOLD), a))
        _b(c, "BRAIN CELLS OF A HIBERNATING GROUND SQUIRREL", W / 2, H * 0.80, 28, (*GREY, a))


# ------------------------------------------------------------------ hbcool
COOL = ((37, "NORMAL", WHITE), (33, "COOLING TO PROTECT THE BRAIN", ORANGE),
        (20, "SOME HEART OPERATIONS", GOLD), (13.7, "ANNA BAGENHOLM, 1999: SURVIVED", ICE))


def hbcool(c, lt, dur, key="k1000", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = COOL[:upto] if upto else COOL
    if labels: _t(c, "HOW COLD A HUMAN BODY HAS BEEN TAKEN", W / 2, H * 0.12, 42, (*WHITE, a))
    x = W * 0.20; y0, y1 = H * 0.80, H * 0.22
    _rrect(c, x - 30, y1 - 20, 60, y0 - y1 + 40, 30); c.set_source_rgba(1, 1, 1, 0.12 * a); c.fill()
    for j, (tc, lab, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.7 * j, 0.8 + 0.7 * j)) if (upto is None or j == len(rows) - 1) else 1.0
        y = lerp(y0, y1, (tc - 10) / 28.0)
        c.set_source_rgba(*col, q * a); c.set_line_width(3); c.move_to(x + 40, y); c.line_to(x + 140, y); c.stroke()
        _circ(c, x, y, 14, col, q * a)
        if labels:
            _t(c, ("%.1f C" % tc) if tc % 1 else ("%d C" % tc), x + 160, y + 14, 44, (*col, q * a), align="l")
            _b(c, lab, x + 340, y + 12, 30, (*WHITE, q * a), align="l")


# ------------------------------------------------------------------ hbmouse
def _mouse(c, x, y, s, a, glow=0.0):
    _ell(c, x, y, 120 * s, 70 * s, (0.75, 0.75, 0.78), a)
    _circ(c, x - 110 * s, y - 20 * s, 50 * s, (0.78, 0.78, 0.80), a)
    _circ(c, x - 100 * s, y - 70 * s, 26 * s, (0.92, 0.75, 0.78), a)
    _circ(c, x - 140 * s, y - 24 * s, 6 * s, (0.1, 0.1, 0.1), a)
    c.move_to(x + 110 * s, y + 10 * s); c.curve_to(x + 200 * s, y + 40 * s, x + 220 * s, y - 40 * s, x + 280 * s, y - 10 * s)
    c.set_source_rgba(0.92, 0.75, 0.78, a); c.set_line_width(6 * s); c.stroke()
    if glow > 0:
        g = cairo.RadialGradient(x - 100 * s, y - 40 * s, 0, x - 100 * s, y - 40 * s, 60 * s)
        g.add_color_stop_rgba(0, *GOLD, glow * a); g.add_color_stop_rgba(1, *GOLD, 0)
        c.arc(x - 100 * s, y - 40 * s, 60 * s, 0, 2 * math.pi); c.set_source(g); c.fill()


def hbmouse(c, lt, dur, key="k1000", labels=True, sound=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    k = ease(prog(lt, 1.0, 3.0))
    _mouse(c, W * 0.40, H * 0.50, 1.6, a, glow=(0.5 + 0.5 * math.sin(lt * 4)) * k)
    if sound:
        for r in range(3):
            ph = (lt * 0.8 + r / 3) % 1
            c.set_source_rgba(*ICE, (1 - ph) * a * k); c.set_line_width(4)
            c.arc(W * 0.40 - 160, H * 0.50 - 64, 40 + 120 * ph, math.pi * 1.1, math.pi * 1.6); c.stroke()
    if labels:
        _t(c, "ULTRASOUND ON THE BRAIN (2023)" if sound else "SWITCH ON A FEW BRAIN CELLS (2020)", W / 2, H * 0.12, 42, (*WHITE, a))
        _t(c, "BODY TEMPERATURE: %d C" % round(lerp(37, 34 if sound else 25, k)), W * 0.74, H * 0.40, 44, (*ICE, a), align="c")
        _b(c, "HOURS TO DAYS, THEN IT WAKES UP FINE", W * 0.74, H * 0.47, 28, (*GOLD, k * a))


# ------------------------------------------------------------------ hbship
def hbship(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    _circ(c, W * 0.12, H * 0.70, 90, (0.25, 0.45, 0.85), a)
    _circ(c, W * 0.88, H * 0.26, 60, (0.80, 0.40, 0.25), a)
    f = (lt / max(dur, 6.0)) % 1.0
    x = lerp(W * 0.18, W * 0.80, ease(f)); y = lerp(H * 0.64, H * 0.32, ease(f))
    c.save(); c.translate(x, y); c.rotate(-0.45)
    _rrect(c, -170, -50, 340, 100, 40); c.set_source_rgba(0.85, 0.87, 0.92, a); c.fill()
    for k in range(3):
        _rrect(c, -120 + k * 90, -28, 70, 56, 20); c.set_source_rgba(0.35, 0.55, 0.85, a); c.fill()
        _circ(c, -100 + k * 90, 0, 12, SKIN, a)
    c.move_to(-170, -30); c.line_to(-230, 0); c.line_to(-170, 30); c.close_path(); c.set_source_rgba(*ORANGE, a * (0.6 + 0.4 * math.sin(lt * 20))); c.fill()
    c.restore()
    if labels:
        _t(c, "TO MARS, ASLEEP", W / 2, H * 0.12, 44, (*WHITE, a))
        q = ease_out(prog(lt, 1.2, 1.8))
        _b(c, "LESS FOOD, WATER, AIR AND ROOM TO CARRY", W / 2, H * 0.84, 32, (*GOLD, q * a))


# ------------------------------------------------------------------ recap
RECROWS = (("ANIMALS TURN THEMSELVES DOWN", "heartbeat, breathing and energy use drop to a sliver"),
           ("YOUR FAT COULD LAST MONTHS", "if your body worked like a bear's"),
           ("BUT A HUMAN HEART FAILS WHEN COLD", "and bones and muscles waste away"),
           ("SCIENCE IS GETTING CLOSER", "mice put into torpor; cooling already saves lives"))


def hbrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = RECROWS[:upto] if upto else RECROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, "IF HUMANS COULD HIBERNATE", x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i)) if (upto is None or i == len(rows) - 1) else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


VIZ = {"hbbed": hbbed, "hbanimals": hbanimals, "hbtemp": hbtemp, "hbdials": hbdials, "hbfuel": hbfuel,
       "hbheart": hbheart, "hbbone": hbbone, "hbarousal": hbarousal, "hbsynapse": hbsynapse, "hbcool": hbcool,
       "hbmouse": hbmouse, "hbship": hbship, "hbrecap": hbrecap}
