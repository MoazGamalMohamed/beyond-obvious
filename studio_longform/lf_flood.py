# -*- coding: utf-8 -*-
"""Flooded-road visuals drawn in cairo (used by topics/flood.py via viz=..., options in vopt={...}).

  roadflood  - night road, headlights, the tarmac disappearing under dark water. vopt level 0..1 raises the water.
  depthscale - the US National Weather Service rule: 15 cm (6 in) of moving water can knock an adult down,
               30 cm (12 in) can carry away most cars, 60 cm (2 ft) can carry away SUVs and pickups. vopt upto=N.
  floatcar   - side cutaway of a car in rising water: weight down, buoyancy up. Every 30 cm (1 ft) of water up the side
               takes about 680 kg (1,500 lb) off the car's weight (NWS/USGS rule of thumb). vopt depth=0..2 (in feet).
  archi      - Archimedes' principle F_b = rho g V (lf_math), and the one-foot rule worked out.
  gripbars   - what's left to hold the road: a 1,500 kg car at 0, 30 and 60 cm of water: 1,500 / 820 / 140 kg
               pressing the tyres; grip = about half of that on a wet road (mu ~ 0.5). vopt upto=N.
  dragpush   - the sideways push of moving water F = (1/2) rho C_d A v^2 (lf_math), worked for 30 cm of water along a
               4.5 m car at 2 and 3 m/s: about 2,700 N and 6,100 N (C_d ~ 1). Water is about 800 times denser than air.
  pushcurve  - push against water speed (quadratic) for 30 cm of water, and the grip line it crosses (~4,000 N).
  washout    - a road that looks shallow, with the tarmac washed out underneath.
  doorpush   - water pressing on a door: F = rho g w d^2 / 2; with 60 cm of water against a 1.1 m door, about 1,900 N,
               like holding up about 200 kg. vopt depth in metres.
  swoc       - the escape sequence taught by cold-water researcher Gordon Giesbrecht: Seatbelt off, Window open,
               Out, Children first. vopt upto=N.
  drownstat  - NWS: more than half of flood drownings happen when a vehicle is driven into flood water.
  turnaround - the road sign: TURN AROUND, DON'T DROWN.
  flrecap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
WATER = (0.16, 0.36, 0.52)
MUD = (0.42, 0.34, 0.22)
RHO, G = 1000.0, 9.81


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


def _wave(c, x0, x1, y, t, amp, a, col=WATER, depth=400, speed=2.0):
    c.new_path(); c.move_to(x0, y)
    for k in range(int((x1 - x0) / 16) + 1):
        xx = x0 + 16 * k
        c.line_to(xx, y + amp * math.sin(t * speed + xx * 0.02) + 0.5 * amp * math.sin(t * 1.3 * speed + xx * 0.05))
    c.line_to(x1, y + depth); c.line_to(x0, y + depth); c.close_path()
    c.set_source_rgba(*col, a); c.fill()


def _car(c, x, y, s, a, col=(0.85, 0.30, 0.25), lights=False, tilt=0.0):
    """Side-view car, (x, y) = middle of the ground line, length about 440*s (stands for 4.5 m)."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    c.new_path()
    c.move_to(-220, -42); c.line_to(-220, -100); c.line_to(-160, -106); c.line_to(-100, -170)
    c.line_to(75, -170); c.line_to(135, -110); c.line_to(215, -98); c.line_to(220, -42); c.close_path()
    c.set_source_rgba(*col, a); c.fill_preserve()
    c.set_source_rgba(0.05, 0.06, 0.10, a); c.set_line_width(5); c.stroke()
    c.new_path(); c.move_to(-85, -155); c.line_to(-20, -155); c.line_to(-20, -112); c.line_to(-135, -112); c.close_path()
    c.move_to(0, -155); c.line_to(65, -155); c.line_to(110, -112); c.line_to(0, -112); c.close_path()
    c.set_source_rgba(0.80, 0.92, 1.0, 0.75 * a); c.fill()
    c.move_to(-10, -108); c.line_to(-10, -46); c.set_source_rgba(0.05, 0.06, 0.10, a); c.set_line_width(3); c.stroke()
    for wx in (-135, 130):
        c.arc(wx, -38, 38, 0, 2 * math.pi); c.set_source_rgba(0.08, 0.08, 0.10, a); c.fill()
        c.arc(wx, -38, 16, 0, 2 * math.pi); c.set_source_rgba(0.75, 0.78, 0.82, a); c.fill()
    if lights:
        g = cairo.LinearGradient(220, -80, 720, -40)
        g.add_color_stop_rgba(0, 1.0, 0.95, 0.75, 0.55 * a); g.add_color_stop_rgba(1, 1.0, 0.95, 0.75, 0.0)
        c.move_to(215, -90); c.line_to(760, -170); c.line_to(760, 40); c.line_to(215, -60); c.close_path()
        c.set_source(g); c.fill()
    c.restore()


def _arrow(c, x0, y0, x1, y1, col, a, lw=10):
    ang = math.atan2(y1 - y0, x1 - x0)
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(cairo.LINE_CAP_ROUND)
    c.move_to(x0, y0); c.line_to(x1 - 20 * math.cos(ang), y1 - 20 * math.sin(ang)); c.stroke()
    c.move_to(x1, y1); c.line_to(x1 - 34 * math.cos(ang - 0.45), y1 - 34 * math.sin(ang - 0.45))
    c.line_to(x1 - 34 * math.cos(ang + 0.45), y1 - 34 * math.sin(ang + 0.45)); c.close_path(); c.fill()


# ------------------------------------------------------------------ roadflood
def roadflood(c, lt, dur, key="cold", labels=True, level=0.6):
    a = ease_out(prog(lt, 0.0, 0.6))
    hy = H * 0.42                                        # horizon
    c.set_source_rgba(0.03, 0.04, 0.08, a); c.rectangle(0, 0, W, hy); c.fill()
    for k in range(40):                                  # rain streaks
        x = (k * 173 + lt * 900) % W; y = (k * 97 + lt * 1400) % H
        c.move_to(x, y); c.line_to(x - 8, y + 40); c.set_source_rgba(0.7, 0.8, 1.0, 0.25 * a); c.set_line_width(2); c.stroke()
    # road in perspective
    c.move_to(W * 0.47, hy); c.line_to(W * 0.53, hy); c.line_to(W * 0.95, H); c.line_to(W * 0.05, H); c.close_path()
    c.set_source_rgba(0.12, 0.12, 0.14, a); c.fill()
    c.rectangle(0, hy, W * 0.47, 6); c.rectangle(W * 0.53, hy, W, 6); c.set_source_rgba(0.06, 0.08, 0.06, a); c.fill()
    for k in range(7):                                   # centre dashes
        f0 = (k / 7.0 + lt * 0.08) % 1.0; f1 = f0 + 0.05
        y0, y1 = lerp(hy, H, f0 ** 2), lerp(hy, H, min(f1, 1) ** 2)
        c.move_to(W / 2 - 3 - 10 * f0, y0); c.line_to(W / 2 + 3 + 10 * f0, y0); c.line_to(W / 2 + 4 + 12 * f1, y1); c.line_to(W / 2 - 4 - 12 * f1, y1); c.close_path()
        c.set_source_rgba(0.95, 0.85, 0.40, 0.8 * a); c.fill()
    # water across the road: a dark sheet that starts partway down and reflects the headlights
    q = ease(prog(lt, 0.3, 2.2)) * level
    wy = lerp(H * 0.62, hy + 8, q)
    c.save(); c.rectangle(0, wy, W, H * 0.80 - wy); c.clip()
    g = cairo.LinearGradient(0, wy, 0, H * 0.8)
    g.add_color_stop_rgba(0, 0.10, 0.16, 0.22, 0.95 * a); g.add_color_stop_rgba(1, 0.05, 0.08, 0.12, 0.95 * a)
    c.rectangle(0, wy, W, H); c.set_source(g); c.fill()
    for k in range(14):                                  # ripples catching the light
        y = wy + 18 + 22 * k; xc = W / 2 + 40 * math.sin(lt * 1.5 + k)
        c.move_to(xc - 120 - 14 * k, y); c.line_to(xc + 120 + 14 * k, y)
        c.set_source_rgba(1.0, 0.95, 0.75, 0.12 * a * (1 - k / 14)); c.set_line_width(3); c.stroke()
    c.restore()
    # headlight glow from below
    g = cairo.RadialGradient(W / 2, H * 1.05, 20, W / 2, H * 1.05, H * 0.6)
    g.add_color_stop_rgba(0, 1.0, 0.95, 0.75, 0.30 * a); g.add_color_stop_rgba(1, 1.0, 0.95, 0.75, 0)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    if labels and lt > 1.6:
        q2 = ease_out(prog(lt, 1.6, 2.2))
        _t(c, "HOW DEEP?", W / 2, H * 0.30, 64, (*GOLD, q2))


# ------------------------------------------------------------------ depthscale
DEPTHS = [(15, "6 IN", "CAN KNOCK AN ADULT DOWN"), (30, "12 IN", "CAN CARRY AWAY MOST CARS"), (60, "2 FT", "CAN CARRY AWAY SUVS AND TRUCKS")]


def depthscale(c, lt, dur, key="hour", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = DEPTHS[:upto] if upto else DEPTHS
    a = ease_out(prog(lt, 0.0, 0.5))
    gy, px = H * 0.80, 7.0                               # 7 px per cm
    x0 = W * 0.12
    c.rectangle(x0 - 20, gy - 75 * px, 40, 75 * px); c.set_source_rgba(*GREY, 0.20 * a); c.fill()
    for cm in range(0, 76, 5):
        y = gy - cm * px
        c.move_to(x0 - 20, y); c.line_to(x0 + (20 if cm % 15 else 40), y); c.set_source_rgba(*GREY, a); c.set_line_width(3); c.stroke()
    top = max(d for d, _, _ in rows)
    q = ease(prog(lt, 0.3, 0.3 + 0.9 * len(rows)))
    lvl = top * q
    _wave(c, x0 - 20, W * 0.92, gy - lvl * px, lt, 6, 0.85 * a, depth=lvl * px)
    for j, (cm, imp, lab) in enumerate(rows):
        qj = ease_out(prog(lt, 0.3 + 0.9 * j + 0.5, 0.3 + 0.9 * j + 1.0))
        if qj <= 0: continue
        y = gy - cm * px
        c.move_to(x0 + 40, y); c.line_to(W * 0.90, y); c.set_source_rgba(*acc, qj); c.set_line_width(3); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
        if labels:
            _t(c, "%d CM" % cm, x0 + 70, y - 14, 46, (*acc, qj), align="l")
            _t(c, imp, x0 + 260, y - 14, 30, (*sc.SUB, qj), align="l")
            _t(c, lab, W * 0.90, y - 14, 38, (*sc.INK, qj), align="r")
    if labels:
        _t(c, "MOVING WATER", W / 2, 110, 46, (*sc.INK, a))
        _t(c, "US NATIONAL WEATHER SERVICE", W / 2, 158, 26, (*sc.SUB, a), font=sc.BODY)


# ------------------------------------------------------------------ floatcar
def floatcar(c, lt, dur, key="week", labels=True, depth=1.0):
    """depth in feet (0, 1, 2): each foot up the side takes ~680 kg off the car's weight."""
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy, s = H * 0.78, 1.6
    ft_px = 30.48 * 3.2                                   # 1 ft at this scale
    c.set_source_rgba(0.12, 0.12, 0.14, a); c.rectangle(0, gy, W, H - gy); c.fill()
    q = ease(prog(lt, 0.3, 2.0))
    d = depth * q
    lift = 0.0 if depth < 1.9 else 40 * ease(prog(lt, 2.2, 3.2)) * (1 + 0.2 * math.sin(lt * 2))
    _car(c, W * 0.46, gy - lift, s, a)
    if d > 0:
        _wave(c, 0, W, gy - d * ft_px, lt, 6, 0.72 * a, depth=d * ft_px + 4)
    kg_left = max(1500 - 680 * d, 140)
    # arrows: weight down, buoyancy up
    cx = W * 0.46
    wl = 260 * kg_left / 1500
    _arrow(c, cx - 60, gy - 360, cx - 60, gy - 360 + max(wl, 40), RED, a)
    if d > 0.05:
        bl = 260 * (680 * d) / 1500
        _arrow(c, cx + 60, gy - 220, cx + 60, gy - 220 - bl, CYAN, a)
    if labels:
        _t(c, "WEIGHT LEFT: %s KG" % format(int(round(kg_left / 10.0) * 10), ","), W * 0.74, H * 0.24, 48, (*RED, a), align="l")
        if d > 0.05:
            _t(c, "WATER LIFTS: %s KG" % format(int(round(min(680 * d, 1360) / 10.0) * 10), ","), W * 0.74, H * 0.32, 40, (*CYAN, a), align="l")
        _t(c, "WATER: %d CM" % int(round(30 * d)), W * 0.74, H * 0.40, 36, (*sc.SUB, a), align="l")
        _t(c, "A 1,500 KG CAR", W * 0.07, H * 0.12, 40, (*sc.INK, a), align="l")


# ------------------------------------------------------------------ archi
def archi(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$F_b=\rho\,g\,V$", 0.30, acc, 72),
            (r"$30\ \mathrm{cm\ of\ water}:\ V\approx 0.7\ \mathrm{m^3}\ \mathrm{pushed\ aside}$", 0.50, sc.INK, 40),
            (r"$\rho\,V\approx 1000\ \mathrm{kg/m^3}\times 0.7\ \mathrm{m^3}\approx 700\ \mathrm{kg}$", 0.64, GOLD, 40))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.1 * k, 0.9 + 1.1 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "ARCHIMEDES: WATER PUSHES UP WITH THE WEIGHT IT MOVES ASIDE", W / 2, H * 0.14, 38, (*sc.INK, a))
        q = ease_out(prog(lt, 3.6, 4.2))
        _t(c, "ABOUT 1,500 LB PER FOOT OF WATER (NWS)", W / 2, H * 0.74, 32, (*CYAN, q))
        _math(c, r"$F_b$: upward push   $\rho$: water density   $g$: gravity   $V$: water pushed aside", W / 2, H * 0.82, 26, sc.SUB, q)


# ------------------------------------------------------------------ gripbars
GRIP = [(0, 1500), (30, 820), (60, 140)]


def gripbars(c, lt, dur, key="year", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = GRIP[:upto] if upto else GRIP
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT'S LEFT PRESSING THE TYRES ON THE ROAD", W / 2, 120, 44, (*sc.INK, a))
    base, top = H * 0.74, H * 0.24
    for j, (cm, kg) in enumerate(rows):
        x = W * (0.28 + 0.22 * j)
        q = ease(prog(lt, 0.4 + 0.7 * j, 1.2 + 0.7 * j))
        if q <= 0: continue
        bh = (base - top) * kg / 1500 * q
        col = tuple(lerp(GREEN[i], RED[i], j / 2.0) for i in range(3))
        _rrect(c, x - 90, base - max(bh, 10), 180, max(bh, 10), 14); c.set_source_rgba(*col, 0.92); c.fill()
        if labels:
            _t(c, "%s KG" % format(kg, ","), x, base - max(bh, 10) - 24, 44, (*col, q))
            _t(c, "%d CM OF WATER" % cm, x, base + 56, 34, (*sc.INK, q))
    if labels and not upto:
        q = ease_out(prog(lt, 2.8, 3.4))
        _t(c, "GRIP ON A WET ROAD: ABOUT HALF OF THAT", W / 2, H * 0.92, 32, (*GOLD, q))


# ------------------------------------------------------------------ dragpush
def _drag(v, depth=0.3, length=4.5, cd=1.0):
    return 0.5 * RHO * cd * depth * length * v * v


def dragpush(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$F=\dfrac{1}{2}\,\rho\,C_d\,A\,v^2$", 0.28, acc, 66),
            (r"$A=0.3\ \mathrm{m}\times 4.5\ \mathrm{m}=1.35\ \mathrm{m^2},\quad C_d\approx 1$", 0.47, sc.INK, 38),
            (r"$v=2\ \mathrm{m/s}:\ F\approx 2700\ \mathrm{N}\qquad v=3\ \mathrm{m/s}:\ F\approx 6100\ \mathrm{N}$", 0.60, GOLD, 40))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.1 * k, 0.9 + 1.1 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "THE SIDEWAYS PUSH OF MOVING WATER", W / 2, H * 0.12, 42, (*sc.INK, a))
        q = ease_out(prog(lt, 3.6, 4.2))
        _math(c, r"$F$: push   $\rho$: density   $C_d$: shape factor   $A$: area facing the flow   $v$: water speed", W / 2, H * 0.76, 26, sc.SUB, q)
        _t(c, "WATER IS ABOUT 800 TIMES DENSER THAN AIR", W / 2, H * 0.84, 30, (*CYAN, q))


# ------------------------------------------------------------------ pushcurve
def pushcurve(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, y1 = W * 0.16, W * 0.84, H * 0.78, H * 0.20
    vmax, fmax = 4.0, 12000.0
    c.set_source_rgba(*GREY, a); c.set_line_width(3)
    c.move_to(x0, y1); c.line_to(x0, y0); c.line_to(x1, y0); c.stroke()
    if labels:
        for v in range(0, 5):
            _t(c, "%d M/S" % v, x0 + (x1 - x0) * v / vmax, y0 + 46, 26, (*sc.SUB, a))
        for f in (0, 4000, 8000, 12000):
            _t(c, format(f, ","), x0 - 20, y0 - (y0 - y1) * f / fmax + 10, 26, (*sc.SUB, a), align="r")
        _t(c, "PUSH ON A CAR IN 30 CM OF WATER (NEWTONS)", W / 2, 110, 40, (*sc.INK, a))
    gy_ = y0 - (y0 - y1) * 4000 / fmax                  # grip line, 820 kg * g * 0.5
    q0 = ease_out(prog(lt, 0.3, 0.9))
    c.move_to(x0, gy_); c.line_to(x1, gy_); c.set_source_rgba(*GREEN, q0); c.set_line_width(4); c.set_dash([16, 10]); c.stroke(); c.set_dash([])
    if labels: _t(c, "GRIP LEFT: ABOUT 4,000 N", x1, gy_ - 18, 30, (*GREEN, q0), align="r")
    q = ease(prog(lt, 0.8, 3.0))
    c.new_path()
    n = 60
    for i in range(int(n * q) + 1):
        v = vmax * i / n
        x = x0 + (x1 - x0) * v / vmax; y = y0 - (y0 - y1) * min(_drag(v), fmax) / fmax
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.set_source_rgba(*RED, a); c.set_line_width(7); c.stroke()
    if labels and q >= 1:
        vx = math.sqrt(4000 / (0.5 * RHO * 1.35))
        x = x0 + (x1 - x0) * vx / vmax
        q2 = ease_out(prog(lt, 3.0, 3.6))
        c.arc(x, gy_, 14, 0, 2 * math.pi); c.set_source_rgba(*GOLD, q2); c.fill()
        _t(c, "THE CAR STARTS TO SLIDE: ABOUT 2.4 M/S", x + 30, gy_ + 70, 32, (*GOLD, q2), align="l")
        _t(c, "A JOG", x + 30, gy_ + 112, 26, (*sc.SUB, q2), align="l", font=sc.BODY)


# ------------------------------------------------------------------ washout
def washout(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    wy = H * 0.46
    c.set_source_rgba(0.10, 0.11, 0.13, a)              # road on both sides
    c.rectangle(0, wy + 30, W * 0.32, 60); c.rectangle(W * 0.68, wy + 30, W * 0.32, 60); c.fill()
    q = ease(prog(lt, 1.0, 2.4))
    # the hole under the water: ground cut away
    c.new_path(); c.move_to(W * 0.32, wy + 30); c.line_to(W * 0.32, wy + 90)
    c.curve_to(W * 0.40, wy + 90 + 260 * q, W * 0.60, wy + 90 + 260 * q, W * 0.68, wy + 90)
    c.line_to(W * 0.68, wy + 30); c.close_path(); c.set_source_rgba(*MUD, 0.0); c.fill()
    c.rectangle(0, wy + 90, W, H - wy - 90); c.set_source_rgba(*MUD, a); c.fill()
    c.new_path(); c.move_to(W * 0.32, wy + 90); c.curve_to(W * 0.40, wy + 90 + 260 * q, W * 0.60, wy + 90 + 260 * q, W * 0.68, wy + 90)
    c.close_path(); c.set_source_rgba(0.05, 0.10, 0.16, a); c.fill()
    c.rectangle(W * 0.32, wy + 30, W * 0.36, 60); c.set_source_rgba(0.05, 0.10, 0.16, a * q); c.fill()
    _wave(c, 0, W, wy, lt, 5, 0.55 * a, depth=60)
    if labels:
        _t(c, "WHAT THE SURFACE HIDES", W / 2, 110, 46, (*sc.INK, a))
        _t(c, "LOOKS LIKE 20 CM", W * 0.16, wy - 40, 34, (*GOLD, a))
        q2 = ease_out(prog(lt, 2.4, 3.0))
        _t(c, "ROAD WASHED AWAY", W / 2, wy + 270, 40, (*RED, q2))


# ------------------------------------------------------------------ doorpush
def doorpush(c, lt, dur, key="k1000", labels=True, depth=0.6):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, w, h = W * 0.20, H * 0.20, 520, 560          # the door (1.1 m wide, ~1.2 m tall), seen from outside
    _rrect(c, x0, y0, w, h, 30); c.set_source_rgba(0.85, 0.30, 0.25, a); c.fill_preserve()
    c.set_source_rgba(0.05, 0.06, 0.10, a); c.set_line_width(6); c.stroke()
    _rrect(c, x0 + 40, y0 + 30, w - 80, h * 0.40, 20); c.set_source_rgba(0.80, 0.92, 1.0, 0.7 * a); c.fill()
    q = ease(prog(lt, 0.3, 2.0))
    dpx = h * (depth / 1.2) * q
    c.save(); c.rectangle(x0 - 60, y0 + h - dpx, w + 120, dpx); c.clip()
    _wave(c, x0 - 60, x0 + w + 60, y0 + h - dpx, lt, 5, 0.75 * a, depth=dpx + 10)
    c.restore()
    for k in range(5):                                   # pressure arrows grow with depth
        yy = y0 + h - dpx + (k + 0.5) * dpx / 5
        L = 30 + 110 * (k + 0.5) / 5
        if dpx > 20:
            _arrow(c, x0 - 40 - L, yy, x0 - 10, yy, CYAN, a * 0.9, lw=7)
    F = RHO * G * 1.1 * depth * depth / 2
    if labels:
        _t(c, "WATER PRESSING ON A DOOR", W / 2, 110, 44, (*sc.INK, a))
        q2 = ease_out(prog(lt, 1.8, 2.4))
        _math(c, r"$F=\dfrac{\rho\,g\,w\,d^2}{2}$", W * 0.70, H * 0.34, 56, acc, q2)
        _t(c, "%d CM OF WATER, 1.1 M WIDE DOOR" % int(round(depth * 100)), W * 0.70, H * 0.50, 32, (*sc.INK, q2))
        _t(c, "ABOUT %s N" % format(int(round(F, -2)), ","), W * 0.70, H * 0.60, 56, (*GOLD, q2))
        _t(c, "LIKE HOLDING UP %d KG" % int(round(F / G, -1)), W * 0.70, H * 0.68, 34, (*sc.SUB, q2))
        _math(c, r"$w$: door width   $d$: water depth", W * 0.70, H * 0.76, 26, sc.SUB, q2)


# ------------------------------------------------------------------ swoc
SWOC = [("SEATBELT", "OFF"), ("WINDOW", "OPEN, WHILE IT STILL WORKS"), ("OUT", "THROUGH THE WINDOW"), ("CHILDREN", "FIRST, OLDEST HELPS")]


def swoc(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SWOC[:upto] if upto else SWOC
    x0, y0, rh = W * 0.16, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF THE CAR IS IN THE WATER", x0, y0 - 30, 44, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, h1[0], x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


# ------------------------------------------------------------------ drownstat
def drownstat(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, r = W * 0.36, H * 0.52, 260
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*GREY, 0.25 * a); c.fill()
    q = ease(prog(lt, 0.4, 2.0))
    c.move_to(cx, cy); c.arc(cx, cy, r, -math.pi / 2, -math.pi / 2 + 2 * math.pi * 0.55 * q); c.close_path()
    c.set_source_rgba(*RED, 0.9 * a); c.fill()
    if labels:
        _t(c, "FLOOD DROWNINGS", W / 2, 110, 46, (*sc.INK, a))
        q2 = ease_out(prog(lt, 2.0, 2.6))
        _t(c, "MORE THAN HALF:", W * 0.60, H * 0.44, 48, (*RED, q2), align="l")
        _t(c, "SOMEONE DROVE", W * 0.60, H * 0.52, 48, (*sc.INK, q2), align="l")
        _t(c, "INTO FLOOD WATER", W * 0.60, H * 0.60, 48, (*sc.INK, q2), align="l")
        _t(c, "US NATIONAL WEATHER SERVICE", W * 0.60, H * 0.68, 26, (*sc.SUB, q2), align="l", font=sc.BODY)


# ------------------------------------------------------------------ turnaround
def turnaround(c, lt, dur, key="payoff", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    s = 0.9 + 0.1 * ease_out(prog(lt, 0.0, 0.8))
    cx, cy = W / 2, H * 0.46
    c.save(); c.translate(cx, cy); c.scale(s, s)
    c.move_to(0, -300); c.line_to(300, 0); c.line_to(0, 300); c.line_to(-300, 0); c.close_path()
    c.set_source_rgba(1.0, 0.82, 0.20, a); c.fill_preserve(); c.set_source_rgba(0.05, 0.05, 0.05, a); c.set_line_width(14); c.stroke()
    c.restore()
    c.rectangle(cx - 10, cy + 270 * s, 20, H * 0.30); c.set_source_rgba(*GREY, a); c.fill()
    _t(c, "TURN", cx, cy - 60, 92, (0.05, 0.05, 0.05, a))
    _t(c, "AROUND", cx, cy + 30, 72, (0.05, 0.05, 0.05, a))
    _t(c, "DON'T DROWN", cx, cy + 110, 56, (0.05, 0.05, 0.05, a))


# ------------------------------------------------------------------ flrecap
FLROWS = [("30 CM CAN FLOAT A CAR", "EVERY 30 CM TAKES ABOUT 680 KG OFF ITS WEIGHT"),
          ("A JOG-SPEED CURRENT CAN PUSH IT", "THE PUSH GROWS WITH THE SPEED SQUARED"),
          ("YOU CAN'T SEE THE ROAD", "IT MAY NOT EVEN BE THERE"),
          ("IF YOU'RE IN: SEATBELT, WINDOW, OUT", "CHILDREN FIRST. DON'T WAIT FOR THE DOOR")]


def flrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = FLROWS[:upto] if upto else FLROWS
    x0, y0, rh = W * 0.12, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT A FLOODED ROAD REALLY MEANS", x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 46, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"roadflood": roadflood, "depthscale": depthscale, "floatcar": floatcar, "archi": archi, "gripbars": gripbars,
       "dragpush": dragpush, "pushcurve": pushcurve, "washout": washout, "doorpush": doorpush, "swoc": swoc,
       "drownstat": drownstat, "turnaround": turnaround, "flrecap": flrecap}
