# -*- coding: utf-8 -*-
"""Gravity visuals drawn in cairo (used by topics/gravity.py via viz=..., options in vopt={...}).

  orbits    - mode "moon": today's circular orbit (dashed) and the new one if Earth's pull doubled: an ellipse
              with the far point where the Moon is now and the near point at a third of the distance; the Moon
              runs round it by Kepler's law (fast near Earth). mode "iss": the Space Station's orbit, then its
              fall into the atmosphere once its speed is too low for the new pull (about five minutes).
  arcs      - the same throw today and under double gravity: half as high, half as far, back down sooner.
  sky       - the air above you as a column with the cruising height of airliners and the top of Everest
              marked; under double gravity it squashes to about half its height, sea-level pressure doubles,
              and (stage="heat") the squeezed air heats up like air in a bicycle pump.
  peaks     - mountain heights to scale: Olympus Mons (Mars, 0.38 g), Everest (Earth, 1 g), and the lower
              ceiling a double-gravity Earth would allow.

All numbers on screen are from the topic's fact notes. Every scene animates from local time lt.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
TEAL = (0.30, 0.85, 0.95)
RED = (1.00, 0.40, 0.30)
EARTH = (0.20, 0.45, 0.85)
LAND = (0.25, 0.62, 0.38)
MOON = (0.86, 0.86, 0.82)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _earth(c, x, y, r, a=1.0):
    _glow(c, x, y, r * 1.35, (0.35, 0.6, 1.0), 0.35 * a)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.35, 0.62, 1.0, a); g.add_color_stop_rgba(1, 0.06, 0.18, 0.45, a)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    c.set_source_rgba(*LAND, 0.85 * a)
    for dx, dy, rx, ry in ((-0.3, -0.2, 0.32, 0.22), (0.25, 0.15, 0.28, 0.35), (-0.05, 0.45, 0.2, 0.12)):
        c.save(); c.translate(x + dx * r, y + dy * r); c.scale(rx * r, ry * r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def _moon(c, x, y, r, a=1.0):
    _glow(c, x, y, r * 1.8, (1, 1, 0.9), 0.25 * a)
    c.new_path(); c.set_source_rgba(*MOON, a); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(0.62, 0.62, 0.6, 0.7 * a)
    for dx, dy, rr in ((-0.3, -0.2, 0.22), (0.25, 0.25, 0.18), (0.1, -0.35, 0.12)):
        c.new_path(); c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.fill()


def _dashed_circle(c, x, y, r, col, a, lw=4):
    c.new_path(); c.set_dash([14, 12]); c.set_source_rgba(*col, a); c.set_line_width(lw)
    c.arc(x, y, r, 0, 2 * math.pi); c.stroke(); c.set_dash([])


# ------------------------------------------------------------------ orbits
def _kepler(M, e):
    E = M
    for _ in range(12):
        E -= (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
    return E


def orbits(c, lt, dur, key="week", labels=True, mode="moon"):
    acc = sc.pal(key)[1]
    if mode == "iss":
        return _iss(c, lt, dur, acc, labels)
    ex, ey, R = W * 0.5, H * 0.56, 340                  # Earth; today's Moon distance = R (pixels)
    a0 = ease_out(prog(lt, 0.0, 0.6))
    _dashed_circle(c, ex, ey, R, (1, 1, 1), 0.45 * a0)
    _earth(c, ex, ey, 46, a0)
    e, a = 0.5, 2 * R / 3                                # far point = today's distance, near point = R / 3
    k = ease(prog(lt, 0.9, 1.9))                         # the new ellipse draws itself
    if k > 0:
        c.new_path(); c.set_source_rgba(*acc, 0.9 * k); c.set_line_width(5)
        n = int(120 * k) + 1
        for i in range(n + 1):
            th = 2 * math.pi * i / 120
            rr = a * (1 - e * e) / (1 + e * math.cos(th))
            x, y = ex + rr * math.cos(th + math.pi), ey - rr * math.sin(th + math.pi)
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.stroke()
    # the Moon: on today's circle first, then around the new orbit (one lap every ~2.6 s of screen time)
    if lt < 1.9:
        ang = 0.0
        mx, my = ex + R, ey
    else:
        M = 2 * math.pi * ((lt - 1.9) / 2.6) + math.pi    # start at the far point (where it is now)
        E = _kepler(M % (2 * math.pi), e)
        th = 2 * math.atan2(math.sqrt(1 + e) * math.sin(E / 2), math.sqrt(1 - e) * math.cos(E / 2))
        rr = a * (1 - e * e) / (1 + e * math.cos(th))
        mx, my = ex + rr * math.cos(th + math.pi), ey - rr * math.sin(th + math.pi)
    _moon(c, mx, my, 22, a0)
    if labels:
        b = ease_out(prog(lt, 0.3, 0.9))
        _t(c, "TODAY: 384,000 KM", ex + R + 44, ey + 14, 40, (1, 1, 1, 0.85 * b), align="l")
        k2 = ease_out(prog(lt, 2.0, 2.6))
        px = ex - R / 3
        c.new_path(); c.set_source_rgba(*acc, k2); c.set_line_width(4)
        c.move_to(px - 14, ey); c.line_to(ex - R - 14, ey); c.stroke()
        _t(c, "CLOSEST: ABOUT 130,000 KM", ex - R - 28, ey + 14, 40, (*acc, k2), align="r")
        k3 = ease_out(prog(lt, 3.2, 3.8))
        _t(c, "ONE LAP: ABOUT 10 DAYS, NOT 27", W * 0.5, H * 0.09, 50, (*sc.INK, k3))
        _t(c, "THE MOON WOULD SWING IN TO A THIRD OF ITS DISTANCE", W * 0.5, H * 0.09 + 54, 30, (*sc.SUB, k3))


def _iss(c, lt, dur, acc, labels):
    ex, ey, Re = W * 0.5, H * 1.02, 560                  # a big Earth rising from the bottom
    a0 = ease_out(prog(lt, 0.0, 0.6))
    # atmosphere glow + planet
    _glow(c, ex, ey, Re * 1.12, (0.4, 0.65, 1.0), 0.55 * a0)
    _earth(c, ex, ey, Re, a0)
    ro = Re * 1.22                                       # orbit drawn high so it reads (real: 400 km = 1.06 R)
    _dashed_circle(c, ex, ey, ro, (1, 1, 1), 0.4 * a0)
    t0 = 1.6                                             # gravity doubles
    w = 0.55                                             # angular speed of the drawn orbit (rad/s)
    if lt < t0:
        ang = math.radians(150) - w * lt
        x, y, r = ex + ro * math.cos(ang), ey - ro * math.sin(ang), ro
        trail = []
    else:
        # same speed, twice the pull: integrate the fall in the drawing's own units (pull scaled so the
        # drop to the air takes ~2.4 s of screen time, matching the shape of the real ~5 minute fall)
        ang = math.radians(150) - w * t0
        x, y = ex + ro * math.cos(ang), ey - ro * math.sin(ang)
        v = w * ro
        vx, vy = v * math.sin(ang), v * math.cos(ang)
        k = 2 * (w * w * ro ** 3)                        # doubled pull: GM' = 2 v^2 r
        trail = []; tt = t0; dt = 1 / 60
        while tt < lt:
            dx, dy = x - ex, y - ey; r = math.hypot(dx, dy)
            if r <= Re * 1.035:
                break
            ax, ay = -k * dx / r ** 3, -k * dy / r ** 3
            vx += ax * dt; vy += ay * dt; x += vx * dt; y += vy * dt; tt += dt
            trail.append((x, y))
        r = math.hypot(x - ex, y - ey)
    if trail:
        c.new_path(); c.set_line_width(6)
        for i in range(1, len(trail)):
            f = i / len(trail)
            c.set_source_rgba(1.0, 0.55 + 0.3 * f, 0.2, 0.25 + 0.6 * f)
            c.move_to(*trail[i - 1]); c.line_to(*trail[i]); c.stroke()
    hot = clamp((Re * 1.12 - r) / (Re * 0.08), 0, 1) if lt >= t0 else 0
    if hot > 0:
        _glow(c, x, y, 40 + 50 * hot, (1.0, 0.6, 0.2), 0.8 * hot)
    # station: a little truss with two wings
    c.save(); c.translate(x, y); c.rotate(-ang)
    c.set_source_rgba(0.9, 0.9, 0.95, a0); c.rectangle(-30, -4, 60, 8); c.fill()
    c.set_source_rgba(0.35, 0.5, 0.95, a0)
    for sx in (-34, 24):
        c.rectangle(sx, -22, 10, 44); c.fill()
    c.restore()
    if labels:
        b = ease_out(prog(lt, 0.2, 0.8))
        _t(c, "SPACE STATION, 400 KM UP", W * 0.5, H * 0.13, 46, (*sc.INK, b))
        k2 = ease_out(prog(lt, t0 + 0.2, t0 + 0.8))
        _t(c, "TOO SLOW FOR THE NEW PULL", W * 0.5, H * 0.13 + 58, 34, (*acc, k2))
        k3 = ease_out(prog(lt, t0 + 2.2, t0 + 2.8))
        _t(c, "IN THE THICK AIR IN ABOUT 5 MINUTES", W * 0.5, H * 0.13 + 108, 34, (*RED, k3))


# ------------------------------------------------------------------ arcs
def arcs(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    x0, gy = W * 0.12, H * 0.78
    L = W * 0.74                                         # today's range in pixels
    a0 = ease_out(prog(lt, 0.0, 0.5))
    c.set_source_rgba(1, 1, 1, 0.5 * a0); c.set_line_width(4); c.move_to(80, gy); c.line_to(W - 80, gy); c.stroke()
    T1 = 2.4                                             # today's flight time on screen (s)
    for g, col, lab, dy in ((1, (1, 1, 1), "TODAY", 0), (2, acc, "DOUBLE GRAVITY: HALF AS HIGH, HALF AS FAR", 0)):
        T = T1 / g                                       # time of flight halves... range and height halve
        rng, hgt = L / g, (L / 4) / g * 1.0
        def pos(u):                                      # u = 0..1 along the flight
            return x0 + rng * u, gy - 4 * hgt * u * (1 - u)
        tt = clamp((lt - 0.5) / T, 0, 1)
        c.new_path(); c.set_dash([10, 10] if g == 1 else []); c.set_source_rgba(*col, 0.75 * a0); c.set_line_width(4)
        n = int(60 * tt)
        for i in range(n + 1):
            (c.move_to if i == 0 else c.line_to)(*pos(i / 60))
        c.stroke(); c.set_dash([])
        bx, by = pos(tt)
        _glow(c, bx, by, 30, col, 0.5 * a0)
        c.new_path(); c.set_source_rgba(*col, a0); c.arc(bx, by, 16, 0, 2 * math.pi); c.fill()
        if labels and tt >= 1:
            k = ease_out(prog(lt, 0.5 + T, 1.0 + T))
            _t(c, lab, x0 + rng, gy + 60 + (0 if g == 1 else 60), 34 if g == 2 else 40, (*col, k), align="c" if g == 1 else "l")
    # thrower: a simple figure at the start
    c.set_source_rgba(1, 1, 1, a0); c.set_line_width(8)
    c.new_path(); c.arc(x0 - 40, gy - 170, 22, 0, 2 * math.pi); c.fill()
    c.move_to(x0 - 40, gy - 148); c.line_to(x0 - 40, gy - 70); c.stroke()
    c.move_to(x0 - 40, gy - 70); c.line_to(x0 - 65, gy); c.move_to(x0 - 40, gy - 70); c.line_to(x0 - 15, gy); c.stroke()
    c.move_to(x0 - 40, gy - 130); c.line_to(x0 - 2, gy - 150); c.stroke()


# ------------------------------------------------------------------ sky
def sky(c, lt, dur, key="week", labels=True, stage="squash"):
    acc = sc.pal(key)[1]
    x0, x1, gy, top = W * 0.30, W * 0.70, H * 0.86, H * 0.12
    s = 1 - 0.5 * ease(prog(lt, 0.8, 2.4))               # the column squashes to about half its height
    if stage == "heat":
        s = 0.5
    hgt = (gy - top) * s
    # air: blue gradient fading with height, denser (brighter) as it squashes
    g = cairo.LinearGradient(0, gy, 0, gy - hgt)
    dens = 1 + (1 - s) * 1.6
    g.add_color_stop_rgba(0, 0.45, 0.70, 1.0, min(0.95, 0.42 * dens)); g.add_color_stop_rgba(1, 0.45, 0.70, 1.0, 0.0)
    c.new_path(); c.set_source(g); c.rectangle(x0, gy - hgt, x1 - x0, hgt); c.fill()
    if stage == "heat":                                  # warm tint creeping in
        hk = ease(prog(lt, 0.6, 2.6))
        g2 = cairo.LinearGradient(0, gy, 0, gy - hgt)
        g2.add_color_stop_rgba(0, 1.0, 0.45, 0.2, 0.55 * hk); g2.add_color_stop_rgba(1, 1.0, 0.45, 0.2, 0.0)
        c.new_path(); c.set_source(g2); c.rectangle(x0, gy - hgt, x1 - x0, hgt); c.fill()
    c.set_source_rgba(0.45, 0.35, 0.25, 1); c.rectangle(x0 - 60, gy, x1 - x0 + 120, 24); c.fill()
    # markers: Everest top (8.8 km) and airliner cruising height (11 km) stay where they are
    km = (gy - top) / 40.0                               # the drawing spans ~40 km of today's air
    for alt, name, col in ((8.8, "EVEREST 8.8 KM", (0.85, 0.85, 0.9)), (11, "AIRLINERS 11 KM", GOLD)):
        y = gy - alt * km
        c.set_source_rgba(*col, 0.8); c.set_line_width(3); c.set_dash([10, 8])
        c.move_to(x0 - 40, y); c.line_to(x1 + 40, y); c.stroke(); c.set_dash([])
        if labels:
            _t(c, name, x1 + 60, y + 12, 30, (*col, 0.95), align="l")
    if labels:
        _t(c, "THE AIR ABOVE YOU", x0 - 60, top + 10, 40, (*sc.INK, 1), align="l")
        b = ease_out(prog(lt, 2.2, 2.8)) if stage == "squash" else 1
        _t(c, "AIR PRESSURE AT THE GROUND: x2", W * 0.5, gy + 92, 44, (*acc, b))
        if stage == "squash":
            _t(c, "HALF AS HIGH", x0 - 60, gy - hgt + 16, 36, (*acc, ease_out(prog(lt, 2.2, 2.8))), align="r")
        else:
            hk = ease_out(prog(lt, 1.6, 2.2))
            _t(c, "SQUEEZED AIR HEATS UP", W * 0.5, H * 0.24, 50, (*RED, hk))
            _t(c, "A SIMPLE ESTIMATE: MORE THAN +50 °C AT GROUND LEVEL", W * 0.5, H * 0.24 + 56, 30, (*sc.INK, hk))


# ------------------------------------------------------------------ peaks
def peaks(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    gy = H * 0.82
    km = (H * 0.50) / 22.0                               # 22 km = tallest drawn
    items = [(W * 0.25, 21.9, "OLYMPUS MONS", "MARS, 0.38 g", (0.95, 0.55, 0.35), 470),
             (W * 0.55, 8.8, "EVEREST", "EARTH TODAY, 1 g", (0.85, 0.88, 0.95), 300),
             (W * 0.80, 4.4, "THE TALLEST PEAKS?", "DOUBLE GRAVITY, 2 g", acc, 260)]
    for i, (x, h, name, sub, col, half) in enumerate(items):
        k = ease(prog(lt, 0.3 + 0.7 * i, 1.2 + 0.7 * i))
        if k <= 0:
            continue
        hp = h * km * k
        c.new_path(); c.move_to(x - half, gy)
        if i == 0:                                       # a shield volcano: broad, with a flat summit
            for fx, fy in ((-0.55, 0.62), (-0.2, 0.97), (0.2, 0.97), (0.55, 0.62)):
                c.line_to(x + fx * half, gy - hp * fy)
        else:
            c.line_to(x - half * 0.25, gy - hp * 0.8); c.line_to(x, gy - hp); c.line_to(x + half * 0.3, gy - hp * 0.78)
        c.line_to(x + half, gy); c.close_path()
        if i == 2:
            c.set_dash([14, 10]); c.set_source_rgba(*col, 0.9); c.set_line_width(5); c.stroke_preserve(); c.set_dash([])
            c.set_source_rgba(*col, 0.18); c.fill()
        else:
            g = cairo.LinearGradient(0, gy - hp, 0, gy)
            g.add_color_stop_rgba(0, *col, 0.95); g.add_color_stop_rgba(1, col[0] * 0.4, col[1] * 0.4, col[2] * 0.4, 0.95)
            c.set_source(g); c.fill()
        if labels:
            _t(c, name, x, gy - hp - 70, 36, (*sc.INK, k))
            _t(c, sub, x, gy - hp - 30, 28, (*col, k))
            if i < 2:
                _t(c, "%.1f KM" % h if h < 10 else "ABOUT 22 KM", x, gy + 50, 30, (*sc.SUB, k))
    c.set_source_rgba(1, 1, 1, 0.5); c.set_line_width(4); c.move_to(100, gy); c.line_to(W - 100, gy); c.stroke()
    if labels:
        b = ease_out(prog(lt, 2.8, 3.4))
        _t(c, "STRONGER GRAVITY, LOWER MOUNTAINS", W * 0.5, H * 0.11, 54, (*acc, b))


VIZ = {"orbits": orbits, "arcs": arcs, "sky": sky, "peaks": peaks}
