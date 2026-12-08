# -*- coding: utf-8 -*-
"""Moon visuals drawn in cairo (used by topics/moon.py via viz=..., options in vopt={...}).

  nightsky  - a moonlit landscape; the full Moon fades out, the sky goes dark and the Milky Way appears.
              (Full Moon about magnitude -12.7, Venus at best about -4.9: the Moon is over 1,000 times brighter.)
  beetle    - Dacke et al., Nature 2003: an African dung beetle (Scarabaeus zambesianus) steers by moonlight.
              Moonlit night: it rolls its ball away in a straight line. No moon: its path wanders.
  bary      - Earth and Moon both circle their shared balance point (barycentre), ~4,670 km from Earth's centre,
              about 1,700 km under the surface. Earth's wobble is drawn to scale with Earth's size; the Moon's
              distance is not. vopt gone=True: the Moon disappears and the wobble stops.
  bulge     - the tidal bulges seen from above the North Pole (hugely exaggerated). mode="moon": two bulges in
              line with the Moon. mode="sun": Sun only, bulges less than half as tall (solar tidal force ~46 % of
              the lunar one). mode="lead": Earth's spin drags the bulge ahead of the Moon; the bulge pulls the
              Moon forward (it climbs to a wider orbit) and the Moon pulls back (Earth's spin slows).
  tides     - 15 days of sea level from the two main tides: lunar M2 (period 12.42 h, amplitude 1) plus solar S2
              (12.00 h, amplitude 0.46). Their beat (14.8 days) gives spring and neap tides. mode="today" or
              "nomoon" (S2 alone: about a third of today's spring tides).
  tideclock - high tide on a 12-hour dial, day after day: today it comes ~50 min later each day (the lunar day
              is 24 h 50 min); with the Sun alone it comes at the same time every day.
  coinc     - the coincidence: the Sun is ~400 times wider than the Moon and ~389 times farther away, so both
              look the same size from Earth (not to scale).
  eclipse   - a solar eclipse in the sky. mode="total": the Moon covers the Sun and the corona appears.
              mode="annular": the far-future Moon is too small to cover the Sun (last total eclipse in about
              650 million years, NASA).
  tilt      - Earth's tilt and a graph of tilt against time. mode="now": 22.1 deg to 24.5 deg over a 41,000-year
              cycle. mode="chaos": older moonless models, anywhere from 0 to ~85 deg (Laskar et al. 1993).
              mode="wander": newer moonless models, slower drifts of tens of degrees (Lissauer et al. 2012).
              The moonless curves are illustrations of those ranges, not model output; the panel says so.
  daylen    - length of the day through time: ~21.9 h 620 million years ago (tidal rhythmites, Williams 2000),
              ~23.5 h 70 million years ago (372 days a year, rudist shell, de Winter et al. 2020), 24 h today.
              Future: with the Moon the day keeps lengthening; without it the braking almost stops.
  laser     - lunar laser ranging: a pulse of ~3e17 photons goes up, about one comes back 2.5 s later;
              Apollo 11's reflector panel holds 100 corner cubes; the distance is measured to ~1 mm.
  recede    - the Moon moves 3.8 cm farther every year, about as fast as fingernails grow; since Apollo 11
              (July 1969) that adds up to about 2.2 m.

Every scene animates from the beat's local time lt and leaves the bottom band (y > ~860) free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.78, 0.30)
SUN = (1.00, 0.84, 0.42)
MOONC = (0.90, 0.90, 0.86)
CYAN = (0.36, 0.84, 1.00)
TEAL = (0.24, 0.86, 0.74)
BLUE = (0.42, 0.66, 1.00)
RED = (1.00, 0.42, 0.36)
GREEN = (0.40, 1.00, 0.46)
GREY = (0.60, 0.65, 0.74)
LAND = (0.30, 0.62, 0.38)
SAND = (0.80, 0.68, 0.48)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _arrow(c, x0, y0, x1, y1, col, a, lw=6, head=22):
    if a <= 0: return
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(1)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1 + 4 * math.cos(ang), y1 + 4 * math.sin(ang))
    c.line_to(x1 - head * math.cos(ang - 0.42), y1 - head * math.sin(ang - 0.42))
    c.line_to(x1 - head * math.cos(ang + 0.42), y1 - head * math.sin(ang + 0.42))
    c.close_path(); c.fill()


def _stars(c, seed, n, a, x0=0, y0=0, x1=W, y1=H, rmax=2.2):
    if a <= 0: return
    rng = random.Random(seed)
    for _ in range(n):
        x, y = rng.uniform(x0, x1), rng.uniform(y0, y1)
        r = rng.uniform(0.6, rmax) ** 1.3
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgba(1, 1, 1, a * rng.uniform(0.35, 1.0)); c.fill()


def _moon(c, x, y, r, a=1.0, glow=0.35, phase=None):
    """A full Moon with maria; glow is the halo strength."""
    if a <= 0 or r <= 0: return
    _glow(c, x, y, r * 2.6, (0.85, 0.88, 1.0), glow * a)
    g = cairo.RadialGradient(x - r * 0.3, y - r * 0.3, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.97, 0.97, 0.94, a); g.add_color_stop_rgba(1, 0.74, 0.74, 0.72, a)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    for dx, dy, rx, ry in ((-0.28, -0.30, 0.30, 0.22), (0.05, -0.12, 0.22, 0.18), (0.30, -0.28, 0.16, 0.14),
                           (-0.38, 0.15, 0.22, 0.30), (0.12, 0.30, 0.18, 0.12)):
        c.save(); c.translate(x + dx * r, y + dy * r); c.scale(rx * r, ry * r)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.55, 0.56, 0.58, 0.55 * a); c.fill()
    c.new_path(); c.arc(x + 0.18 * r, y + 0.62 * r, 0.07 * r, 0, 2 * math.pi)        # Tycho
    c.set_source_rgba(1, 1, 1, 0.6 * a); c.fill()
    c.restore()


def _earth(c, x, y, r, a=1.0, spin=0.0, glow=0.35):
    if a <= 0 or r <= 0: return
    _glow(c, x, y, r * 1.35, (0.35, 0.6, 1.0), glow * a)
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 0.30, 0.58, 1.0, a); g.add_color_stop_rgba(1, 0.04, 0.16, 0.42, a)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    c.translate(x, y); c.rotate(spin)
    c.set_source_rgba(*LAND, 0.85 * a)
    for dx, dy, rx, ry in ((-0.30, -0.22, 0.30, 0.22), (0.28, 0.12, 0.26, 0.34), (-0.05, 0.50, 0.20, 0.12),
                           (0.40, -0.45, 0.18, 0.10)):
        c.save(); c.translate(dx * r, dy * r); c.scale(rx * r, ry * r); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.fill()
    c.restore()


def _chip(c, s, a, acc, y=140, size=44):
    """Panel title at the top centre."""
    if a <= 0: return
    _t(c, s, W / 2, y, size, (*sc.INK, a))


def _src(c, s, a, y=192):
    if a <= 0: return
    _t(c, s, W / 2, y, 24, (*sc.SUB, a), font=sc.BODY)


# ------------------------------------------------------------------ nightsky
def _landscape(c, a=1.0, lit=1.0):
    c.new_path(); c.move_to(0, H)
    pts = [(0, 790), (160, 760), (330, 790), (520, 735), (700, 770), (880, 720), (1060, 760), (1240, 742),
           (1420, 780), (1600, 730), (1780, 770), (W, 752)]
    for x, y in pts: c.line_to(x, y)
    c.line_to(W, H); c.close_path()
    c.set_source_rgba(0.03 + 0.05 * lit, 0.04 + 0.06 * lit, 0.07 + 0.08 * lit, a); c.fill()
    # two tree silhouettes (Joshua-tree-like, made of strokes)
    c.set_source_rgba(0.02, 0.02, 0.04, a); c.set_line_cap(1)
    for tx, ty, s in ((420, 760, 1.0), (1500, 748, 0.8)):
        c.set_line_width(16 * s); c.move_to(tx, ty); c.line_to(tx, ty - 150 * s); c.stroke()
        for ang, L in ((-0.8, 90), (0.7, 110), (-0.2, 70), (1.1, 60)):
            c.set_line_width(11 * s)
            bx, by = tx, ty - 120 * s
            ex, ey = bx + math.sin(ang) * L * s, by - math.cos(ang) * L * s
            c.move_to(bx, by); c.line_to(ex, ey); c.stroke()
            c.new_path(); c.arc(ex, ey, 16 * s, 0, 2 * math.pi); c.fill()


def _milkyway(c, a, seed=5):
    if a <= 0: return
    rng = random.Random(seed)
    # soft band
    c.save(); c.translate(W * 0.55, H * 0.40); c.rotate(-0.55)
    for k in range(6):
        g = cairo.LinearGradient(0, -170 + 20 * k, 0, 170 - 20 * k)
        g.add_color_stop_rgba(0, 0.6, 0.65, 0.9, 0); g.add_color_stop_rgba(0.5, 0.75, 0.75, 0.95, 0.06 * a)
        g.add_color_stop_rgba(1, 0.6, 0.65, 0.9, 0)
        c.set_source(g); c.rectangle(-1400, -170 + 20 * k, 2800, 340 - 40 * k); c.fill()
    for _ in range(1600):
        x = rng.uniform(-1300, 1300); y = rng.gauss(0, 70)
        r = rng.uniform(0.5, 1.6)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
        c.set_source_rgba(1, 0.97, 0.92, a * rng.uniform(0.25, 0.9)); c.fill()
    # dust lane
    c.set_source_rgba(0.02, 0.02, 0.05, 0.28 * a)
    c.move_to(-1300, 10)
    for i in range(14):
        x = -1300 + i * 200
        c.curve_to(x + 60, 30 + 20 * math.sin(i), x + 140, -10 + 18 * math.cos(i * 1.3), x + 200, 8)
    c.line_to(1300, 26); c.line_to(-1300, 30); c.close_path(); c.fill()
    c.restore()


def nightsky(c, lt, dur, key="hour", labels=True, mode="fade"):
    gone = 0.0 if mode == "moon" else ease(prog(lt, 1.2, 3.0))
    # sky: moonlit blue-grey -> black
    top = (lerp(0.10, 0.008, gone), lerp(0.15, 0.010, gone), lerp(0.28, 0.030, gone))
    bot = (lerp(0.24, 0.02, gone), lerp(0.30, 0.03, gone), lerp(0.42, 0.06, gone))
    g = cairo.LinearGradient(0, 0, 0, 800)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    _stars(c, 11, 90, 0.5 + 0.5 * gone, y1=740, rmax=2.0)
    _stars(c, 12, 700, 0.9 * gone, y1=740, rmax=1.5)
    _milkyway(c, gone)
    mx, my, mr = W * 0.76, H * 0.25, 64
    _moon(c, mx, my, mr, a=1 - gone, glow=0.55)
    _landscape(c, 1.0, lit=1 - gone)
    if labels:
        a = ease_out(prog(lt, 0.2, 0.7)) * (1 - ease(prog(lt, 1.2, 1.7)))
        _t(c, "THE BRIGHTEST LIGHT OF THE NIGHT", W / 2, 130, 46, (*sc.INK, a))
        _t(c, "FULL MOON: OVER 1,000 TIMES BRIGHTER THAN VENUS", W / 2, 186, 28, (*sc.SUB, a), font=sc.BODY)
        b = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "NO MOON: EVERY NIGHT AS DARK AS A NEW MOON", W / 2, 130, 46, (*sc.INK, b))
        _t(c, "AWAY FROM CITY LIGHTS, THE MILKY WAY TAKES OVER", W / 2, 186, 28, (*sc.SUB, b), font=sc.BODY)


# ------------------------------------------------------------------ beetle (Dacke et al. 2003)
def _beetle(c, x, y, ang, s=1.0, a=1.0):
    """Top view of a dung beetle walking backwards, pushing a ball (ball ahead along ang)."""
    if a <= 0: return
    bx, by = x + math.cos(ang) * 30 * s, y + math.sin(ang) * 30 * s
    c.new_path(); c.arc(bx, by, 22 * s, 0, 2 * math.pi)
    c.set_source_rgba(0.42, 0.30, 0.18, a); c.fill_preserve()
    c.set_source_rgba(0.25, 0.17, 0.10, a); c.set_line_width(2.5); c.stroke()
    c.save(); c.translate(x - math.cos(ang) * 6 * s, y - math.sin(ang) * 6 * s); c.rotate(ang)
    c.set_source_rgba(0.08, 0.08, 0.10, a); c.set_line_width(3 * s); c.set_line_cap(1)
    for k in (-1, 1):
        for off in (-8, 0, 8):
            c.move_to(off * s, 0); c.line_to(off * s + 6 * s, k * 20 * s); c.stroke()
    c.save(); c.scale(16 * s, 11 * s); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.10, 0.10, 0.13, a); c.fill()
    c.restore()


def _wander(seed, n=300, lim=210.0):
    rng = random.Random(seed)
    pts, x, y, ang = [], 0.0, 0.0, -0.3
    for i in range(n):
        ang += rng.gauss(0, 0.14) + 0.02 * math.sin(i / 17.0)
        if math.hypot(x + 40, y) > lim:                  # turn back toward the middle near the rim
            ang += 0.25 * math.sin(math.atan2(-y, -(x + 40)) - ang)
        x += 3.0 * math.cos(ang); y += 3.0 * math.sin(ang)
        pts.append((x, y))
    return pts


WANDER = _wander(4)


def beetle(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    panels = ((W * 0.27, "MOONLIT NIGHT", True), (W * 0.73, "NO MOON", False))
    cy, R = 520, 300
    for cx, lab, lit in panels:
        g = cairo.RadialGradient(cx, cy, 20, cx, cy, R)
        g.add_color_stop_rgba(0, *SAND, 0.55 * a); g.add_color_stop_rgba(1, SAND[0] * 0.5, SAND[1] * 0.5, SAND[2] * 0.5, 0.35 * a)
        c.new_path(); c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source(g); c.fill()
        c.new_path(); c.arc(cx, cy, 34, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.22, 0.12, a); c.fill()   # dung pile
        q = clamp((lt - 0.6) / max(1.0, dur - 1.4), 0.0, 1.0)
        if lit:
            ang = -0.62
            L = 40 + q * (R - 70)
            ex, ey = cx + math.cos(ang) * L, cy + math.sin(ang) * L
            c.set_source_rgba(*GOLD, 0.85 * a); c.set_line_width(5); c.set_dash([14, 10])
            c.move_to(cx + math.cos(ang) * 40, cy + math.sin(ang) * 40); c.line_to(ex, ey); c.stroke(); c.set_dash([])
            _beetle(c, ex - math.cos(ang) * 34, ey - math.sin(ang) * 34, ang, 1.5, a)
            _moon(c, cx + R * 0.80, cy - R * 0.95, 34, a=a, glow=0.5)
        else:
            n = max(2, int(len(WANDER) * q))
            c.set_source_rgba(*RED, 0.85 * a); c.set_line_width(5); c.set_dash([14, 10])
            c.move_to(cx + 40, cy)
            for px, py in WANDER[:n]:
                c.line_to(cx + 40 + px, cy + py)
            c.stroke(); c.set_dash([])
            px, py = WANDER[n - 1]; qx, qy = WANDER[n - 2]
            ang = math.atan2(py - qy, px - qx)
            _beetle(c, cx + 40 + px - math.cos(ang) * 34, cy + py - math.sin(ang) * 34, ang, 1.5, a)
        if labels:
            _t(c, lab, cx, cy + R + 64, 40, (*(GOLD if lit else RED), a))
    if labels:
        _chip(c, "A DUNG BEETLE STEERS BY MOONLIGHT", a, acc, y=110)
        _src(c, "SCARABAEUS ZAMBESIANUS, DACKE ET AL., NATURE 2003", a, y=160)


# ------------------------------------------------------------------ bary: the shared balance point
def bary(c, lt, dur, key="hour", labels=True, gone=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    bx, by, R = W * 0.36, H * 0.47, 190
    off = R * 4670.0 / 6371.0
    per = 6.0
    fade = ease(prog(lt, 1.6, 2.6)) if gone else 0.0
    t_eff = lt if not gone else min(lt, 2.1)
    th = 2 * math.pi * t_eff / per
    # the path Earth's centre traces
    fl = 0.42                                                           # orbit plane seen at a slant
    c.set_source_rgba(*BLUE, 0.45 * a * (1 - fade)); c.set_line_width(3); c.set_dash([10, 10])
    c.save(); c.translate(bx, by); c.scale(1.0, fl); c.new_path(); c.arc(0, 0, off, 0, 2 * math.pi); c.restore()
    c.stroke(); c.set_dash([])
    ex, ey = bx - off * math.cos(th), by - fl * off * math.sin(th)
    _earth(c, ex, ey, R, a=a)
    # Moon on a (not to scale) circle
    D = 700
    mx, my = bx + D * math.cos(th), by + fl * D * math.sin(th)
    _moon(c, mx, my, 52, a=a * (1 - fade), glow=0.4)
    c.set_source_rgba(1, 1, 1, 0.25 * a * (1 - fade)); c.set_line_width(2); c.set_dash([6, 10])
    c.move_to(ex, ey); c.line_to(mx, my); c.stroke(); c.set_dash([])
    # the balance point
    c.set_source_rgba(*GOLD, a); c.set_line_width(5)
    c.move_to(bx - 16, by - 16); c.line_to(bx + 16, by + 16); c.move_to(bx + 16, by - 16); c.line_to(bx - 16, by + 16); c.stroke()
    if labels:
        b = ease_out(prog(lt, 0.8, 1.4)) * (1 - fade)
        _chip(c, "EARTH AND MOON CIRCLE A SHARED BALANCE POINT", a, acc, y=110)
        _t(c, "BALANCE POINT", W * 0.80, H * 0.18, 40, (*GOLD, b))
        _t(c, "~1,700 KM UNDER THE SURFACE", W * 0.80, H * 0.18 + 46, 28, (*sc.SUB, b), font=sc.BODY)
        c.set_source_rgba(*GOLD, 0.7 * b); c.set_line_width(3)
        c.move_to(W * 0.80 - 230, H * 0.18 + 12); c.line_to(bx + 22, by - 20); c.stroke()
        _t(c, "EARTH'S SIZE AND WOBBLE TO SCALE; MOON'S DISTANCE NOT TO SCALE", W / 2, 840, 22, (*sc.SUB, a * 0.9), font=sc.BODY)
        if gone:
            g2 = ease_out(prog(lt, 2.4, 3.0))
            _t(c, "NO MOON: THE WOBBLE STOPS", W * 0.80, H * 0.18 + 10, 44, (*sc.INK, g2))


# ------------------------------------------------------------------ bulge: tidal bulges, top view
def _bulge(c, x, y, r, h, ang, a, col=CYAN):
    """Exaggerated ocean bulge (ellipse) around a disk, long axis along ang."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(r + h, r + h * 0.15)
    c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*col, 0.32 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3); c.stroke()


def bulge(c, lt, dur, key="week", labels=True, mode="moon"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    ex, ey, r = W * 0.36, H * 0.48, 170
    spin = lt * 0.9
    if mode == "moon":
        _bulge(c, ex, ey, r, 110 * ease_out(prog(lt, 0.4, 1.4)), 0.0, a)
        _earth(c, ex, ey, r, a=a, spin=spin, glow=0.0)
        mx = W * 0.86
        _moon(c, mx, ey, 56, a=a, glow=0.4)
        c.set_source_rgba(1, 1, 1, 0.25 * a); c.set_dash([6, 10]); c.set_line_width(2)
        c.move_to(ex + r + 120, ey); c.line_to(mx - 70, ey); c.stroke(); c.set_dash([])
        if labels:
            _chip(c, "THE MOON PULLS THE OCEANS INTO TWO BULGES", a, acc, y=110)
            b = ease_out(prog(lt, 1.2, 1.8))
            _t(c, "TOWARD THE MOON", ex + r + 40, ey - 200, 32, (*CYAN, b))
            _t(c, "AWAY FROM THE MOON", ex - r - 40, ey - 200, 32, (*CYAN, b))
            _t(c, "THE BULGES HUGELY EXAGGERATED", W / 2, 840, 22, (*sc.SUB, a * 0.9), font=sc.BODY)
    elif mode == "sun":
        h = lerp(110, 110 * 0.46, ease(prog(lt, 0.8, 2.0)))
        _bulge(c, ex, ey, r, h, 0.0, a, col=GOLD)
        _earth(c, ex, ey, r, a=a, spin=spin, glow=0.0)
        sx = W * 0.92
        _glow(c, sx + 60, ey, 260, SUN, 0.55 * a)
        c.new_path(); c.arc(sx + 80, ey, 120, 0, 2 * math.pi); c.set_source_rgba(*SUN, a); c.fill()
        if labels:
            _chip(c, "NO MOON: ONLY THE SUN RAISES TIDES", a, acc, y=110)
            b = ease_out(prog(lt, 1.6, 2.2))
            _t(c, "LESS THAN HALF AS STRONG", ex, ey - r - 120, 34, (*GOLD, b))
            _t(c, "THE BULGES HUGELY EXAGGERATED", W / 2, 840, 22, (*sc.SUB, a * 0.9), font=sc.BODY)
    else:   # lead
        lead = 0.42 * ease_out(prog(lt, 0.5, 1.6))
        mx, my = ex + 640, ey
        _bulge(c, ex, ey, r, 110, -lead, a)
        _earth(c, ex, ey, r, a=a, spin=spin, glow=0.0)
        _moon(c, mx, my, 52, a=a, glow=0.4)
        # spin arrow (counter-clockwise seen from above the North Pole: drawn as going up on the right side)
        c.set_source_rgba(1, 1, 1, 0.8 * a); c.set_line_width(5)
        c.new_path(); c.arc_negative(ex, ey, r + 150, 0.9, -0.2); c.stroke()
        _arrow(c, ex + (r + 150) * math.cos(-0.05), ey + (r + 150) * math.sin(-0.05),
               ex + (r + 150) * math.cos(-0.25), ey + (r + 150) * math.sin(-0.25), (1, 1, 1), 0.8 * a, lw=5)
        # orbit direction of the Moon (also counter-clockwise: up the screen)
        b = ease_out(prog(lt, 1.6, 2.2))
        tipx, tipy = ex + (r + 110) * math.cos(-lead), ey + (r + 110) * math.sin(-lead)
        c.set_source_rgba(*CYAN, 0.5 * b); c.set_line_width(3); c.set_dash([8, 8])
        c.move_to(tipx, tipy); c.line_to(mx, my); c.stroke(); c.set_dash([])
        _arrow(c, mx, my - 70, mx, my - 200, GOLD, b, lw=7)
        d = ease_out(prog(lt, 2.8, 3.4))
        _arrow(c, ex + r * 0.2, ey + r + 70, ex - r * 0.6, ey + r + 70, RED, d, lw=7)
        if labels:
            _chip(c, "EARTH'S SPIN DRAGS THE BULGE AHEAD OF THE MOON", a, acc, y=110)
            _t(c, "BULGE PULLS THE MOON FORWARD:", mx, my - 270, 30, (*GOLD, b))
            _t(c, "IT CLIMBS TO A WIDER ORBIT", mx, my - 232, 30, (*GOLD, b))
            _t(c, "THE MOON PULLS BACK: EARTH'S SPIN SLOWS", ex, ey + r + 140, 30, (*RED, d))


# ------------------------------------------------------------------ tides: M2 + S2 over 15 days
def tides(c, lt, dur, key="week", labels=True, mode="today"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, yc, k = 190, 1750, 510, 140.0
    days = 15.0
    # axes
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(2)
    c.move_to(x0, yc); c.line_to(x1, yc); c.stroke()
    c.move_to(x0, yc - 225); c.line_to(x0, yc + 225); c.stroke()
    if labels:
        for d in (0, 5, 10, 15):
            x = x0 + (x1 - x0) * d / days
            c.move_to(x, yc + 225); c.line_to(x, yc + 237); c.stroke()
            _t(c, "DAY %d" % d, x, yc + 270, 24, (*sc.SUB, a), font=sc.BODY)
        _t(c, "SEA", x0 - 16, yc - 6, 24, (*sc.SUB, a), align="r", font=sc.BODY)
        _t(c, "LEVEL", x0 - 16, yc + 24, 24, (*sc.SUB, a), align="r", font=sc.BODY)

    def path(fn, q):
        n = int(1800 * q)
        if n < 2: return
        c.new_path()
        for i in range(n):
            tt = days * 24.0 * i / 1800.0
            x = x0 + (x1 - x0) * i / 1800.0
            y = yc - k * fn(tt)
            c.move_to(x, y) if i == 0 else c.line_to(x, y)
        c.stroke()

    today = lambda t: math.cos(2 * math.pi * t / 12.42) + 0.46 * math.cos(2 * math.pi * t / 12.0)
    sun = lambda t: 0.46 * math.cos(2 * math.pi * t / 12.0)
    if mode == "today":
        q = ease(prog(lt, 0.4, max(1.6, dur - 1.0)))
        c.set_source_rgba(*CYAN, a); c.set_line_width(3); path(today, q)
        if labels:
            _chip(c, "TODAY'S TIDES: MOON + SUN", a, acc, y=110)
            for d, lab, up in ((0.0, "SPRING TIDE", True), (7.38, "NEAP TIDE", True), (14.77, "SPRING TIDE", True)):
                x = x0 + (x1 - x0) * d / days
                if (x - x0) / (x1 - x0) > q: continue
                bq = ease_out(prog(lt, 0.4 + (max(1.6, dur - 1.0) - 0.4) * d / days, 0.9 + (max(1.6, dur - 1.0) - 0.4) * d / days))
                y = yc - k * (1.46 if lab == "SPRING TIDE" else 0.54) - 30
                _t(c, lab, clamp(x, x0 + 110, x1 - 110), y, 30, (*GOLD, bq))
    else:
        c.set_source_rgba(*CYAN, 0.30 * a); c.set_line_width(2); path(today, 1.0)
        q = ease(prog(lt, 0.6, max(1.8, dur - 1.0)))
        c.set_source_rgba(*GOLD, a); c.set_line_width(4); path(sun, q)
        if labels:
            _chip(c, "NO MOON: TIDES FROM THE SUN ALONE", a, acc, y=110)
            b = ease_out(prog(lt, 1.2, 1.8))
            _t(c, "TODAY", x1 - 60, yc - k * 1.46 - 24, 28, (*CYAN, 0.8 * a), align="r")
            _t(c, "NO SPRING TIDES, NO NEAP TIDES", W / 2, 170, 28, (*sc.SUB, b), font=sc.BODY)
            _t(c, "SUN ONLY: ABOUT A THIRD OF TODAY'S SPRING TIDES", W / 2, 238, 32, (*GOLD, b))
    if labels:
        _t(c, "MAIN LUNAR TIDE (12.42 H) + MAIN SOLAR TIDE (12.00 H, 46 % AS STRONG)", W / 2, 832, 22, (*sc.SUB, a * 0.9), font=sc.BODY)


# ------------------------------------------------------------------ tideclock
def _dial(c, x, y, r, hours, a, col, lab_a):
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi)
    c.set_source_rgba(0.06, 0.09, 0.16, 0.9 * a); c.fill_preserve()
    c.set_source_rgba(1, 1, 1, 0.55 * a); c.set_line_width(5); c.stroke()
    for h in range(12):
        an = h / 12.0 * 2 * math.pi - math.pi / 2
        c.move_to(x + (r - 26) * math.cos(an), y + (r - 26) * math.sin(an))
        c.line_to(x + (r - 8) * math.cos(an), y + (r - 8) * math.sin(an)); c.stroke()
        if lab_a > 0:
            _t(c, str(12 if h == 0 else h), x + (r - 56) * math.cos(an), y + (r - 56) * math.sin(an) + 11, 30, (*sc.SUB, lab_a), font=sc.BODY)
    an = (hours % 12) / 12.0 * 2 * math.pi - math.pi / 2
    _arrow(c, x, y, x + (r - 70) * math.cos(an), y + (r - 70) * math.sin(an), col, a, lw=9, head=30)
    c.new_path(); c.arc(x, y, 12, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def tideclock(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    day = int(clamp((lt - 0.8) / 0.75, 0, 6))
    sm = ease(clamp((lt - 0.8) / 0.75 - day, 0, 1) * 3) if lt > 0.8 and day < 6 else 0.0
    h_today = 6.0 + (day + (sm if day < 6 else 0)) * 50.0 / 60.0
    lx, rx, y, r = W * 0.29, W * 0.71, 500, 250
    _dial(c, lx, y, r, h_today, a, CYAN, a if labels else 0)
    _dial(c, rx, y, r, 6.0, a, GOLD, a if labels else 0)
    if labels:
        _chip(c, "WHEN IS HIGH TIDE?", a, acc, y=110)
        _t(c, "DAY %d" % (day + 1), W / 2, y + 14, 44, (*sc.INK, a))
        _t(c, "TODAY: ABOUT 50 MINUTES LATER EACH DAY", lx, y + r + 70, 30, (*CYAN, a))
        hh = int(h_today); mm = int(round((h_today - hh) * 60)) % 60
        _t(c, "%d:%02d" % (hh, mm), lx, y - r - 30, 40, (*CYAN, a))
        _t(c, "SUN ONLY: SAME TIME EVERY DAY", rx, y + r + 70, 30, (*GOLD, a))


# ------------------------------------------------------------------ coinc: the 400x coincidence
def coinc(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    ox, oy = 150, 520
    sx, Rs = W + 150, 470
    d_s = sx - ox
    th = math.asin(Rs / d_s)
    _glow(c, sx, oy, Rs * 1.5, SUN, 0.5 * a)
    c.new_path(); c.arc(sx, oy, Rs, 0, 2 * math.pi); c.set_source_rgba(*SUN, a); c.fill()
    q = ease(prog(lt, 0.5, 1.6))
    for sgn in (-1, 1):
        L = d_s * math.cos(th)
        c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(2.5)
        c.move_to(ox, oy); c.line_to(ox + L * q * math.cos(th), oy + sgn * L * q * math.sin(th)); c.stroke()
    m = ease_out(prog(lt, 1.4, 2.2))
    d_m = 620
    rm = d_m * math.sin(th)
    _moon(c, ox + d_m, oy - (1 - m) * 500, rm, a=m * a, glow=0.15)
    # eye
    c.save(); c.translate(ox, oy); c.scale(46, 26); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(1, 1, 1, a); c.fill()
    c.new_path(); c.arc(ox + 8, oy, 15, 0, 2 * math.pi); c.set_source_rgba(0.15, 0.35, 0.6, a); c.fill()
    if labels:
        _chip(c, "SAME SIZE IN OUR SKY", a, acc, y=110)
        b = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "THE SUN IS ABOUT 400 TIMES WIDER...", W * 0.30, 790, 36, (*SUN, b))
        d = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "...AND ABOUT 400 TIMES FARTHER AWAY", W * 0.30, 838, 36, (*SUN, d))
        _t(c, "NOT TO SCALE", ox + 10, 196, 24, (*sc.SUB, a), align="l", font=sc.BODY)


# ------------------------------------------------------------------ eclipse
def _corona(c, x, y, r, a, seed=3):
    if a <= 0: return
    _glow(c, x, y, r * 3.2, (0.85, 0.9, 1.0), 0.55 * a)
    _glow(c, x, y, r * 1.7, (1.0, 1.0, 1.0), 0.75 * a)
    rng = random.Random(seed)
    for _ in range(46):
        an = rng.uniform(0, 2 * math.pi); L = r * rng.uniform(1.5, 3.4); w = rng.uniform(0.04, 0.12)
        g = cairo.RadialGradient(x, y, r, x, y, L)
        g.add_color_stop_rgba(0, 1, 1, 1, 0.35 * a); g.add_color_stop_rgba(1, 1, 1, 1, 0)
        c.new_path(); c.move_to(x + r * math.cos(an - w), y + r * math.sin(an - w))
        c.line_to(x + L * math.cos(an), y + L * math.sin(an))
        c.line_to(x + r * math.cos(an + w), y + r * math.sin(an + w)); c.close_path()
        c.set_source(g); c.fill()


def eclipse(c, lt, dur, key="year", labels=True, mode="total"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y, r = W / 2, 470, 170
    rm = r * (1.03 if mode == "total" else 0.86)
    p = ease(prog(lt, 0.3, 2.6))
    mxp = lerp(x - 2.4 * r, x, p)
    cover = 1 - min(1.0, abs(mxp - x) / (r + rm))
    total = mode == "total" and p >= 0.999
    dark = cover ** 3 if mode == "total" else cover ** 3 * 0.55
    # sky
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, lerp(0.30, 0.02, dark), lerp(0.50, 0.03, dark), lerp(0.85, 0.08, dark))
    g.add_color_stop_rgb(1, lerp(0.55, 0.10, dark), lerp(0.70, 0.08, dark), lerp(0.92, 0.14, dark))
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    _stars(c, 21, 120, 0.8 * clamp((dark - 0.8) * 5, 0, 1), rmax=1.8)
    tot_a = ease_out(prog(lt, 2.6, 3.2)) if total else 0.0
    _corona(c, x, y, r, tot_a)
    _glow(c, x, y, r * 2.4, SUN, 0.6 * (1 - dark) * a)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.95, 0.78, a); c.fill()
    c.new_path(); c.arc(mxp, y, rm, 0, 2 * math.pi); c.set_source_rgba(0.03, 0.03, 0.05, a); c.fill()
    # horizon silhouette
    c.new_path(); c.move_to(0, H)
    for px, py in ((0, 880), (300, 850), (650, 880), (1000, 845), (1350, 875), (1700, 850), (W, 870)): c.line_to(px, py)
    c.line_to(W, H); c.close_path(); c.set_source_rgba(0.02, 0.02, 0.03, a); c.fill()
    if labels:
        if mode == "total":
            _chip(c, "TOTAL SOLAR ECLIPSE", a, acc, y=110)
            _t(c, "THE CORONA: THE SUN'S OUTER ATMOSPHERE", W / 2, 166, 30, (*sc.INK, tot_a), font=sc.BODY)
        else:
            _chip(c, "FAR FUTURE: THE MOON IS TOO SMALL TO COVER THE SUN", a, acc, y=110)
            b = ease_out(prog(lt, 2.6, 3.2))
            _t(c, "LAST TOTAL ECLIPSE: IN ABOUT 650 MILLION YEARS (NASA)", W / 2, 166, 30, (*sc.INK, b), font=sc.BODY)


# ------------------------------------------------------------------ tilt
def _tilt_series(mode, n=400):
    """Illustrative tilt (deg) curves. now: real 41,000-yr cycle; chaos / wander: the published ranges."""
    rng = random.Random(9 if mode == "chaos" else 13)
    out = []
    if mode == "now":
        for i in range(n):
            t = i / (n - 1) * 200.0                       # thousand years
            out.append(23.3 + 1.2 * math.sin(2 * math.pi * t / 41.0 + 0.6))
        return out
    lo, hi, step = (2.0, 84.0, 4.6) if mode == "chaos" else (12.0, 38.0, 0.9)
    v, vel = 23.4, 0.0
    for i in range(n):
        vel = 0.86 * vel + rng.gauss(0, step)
        v += vel
        if v < lo: v, vel = lo + (lo - v), abs(vel) * 0.6
        if v > hi: v, vel = hi - (v - hi), -abs(vel) * 0.6
        out.append(v)
    return out


SERIES = {m: _tilt_series(m) for m in ("now", "chaos", "wander")}


def tilt(c, lt, dur, key="k1000", labels=True, mode="now"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    ser = SERIES[mode]
    q = ease(prog(lt, 0.5, max(1.8, dur - 0.8)))
    n = max(2, int(len(ser) * q))
    cur = ser[n - 1]
    # globe
    gx, gy, r = W * 0.22, 500, 190
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(2); c.set_dash([8, 8])
    c.move_to(gx, gy - r - 120); c.line_to(gx, gy + r + 120); c.stroke(); c.set_dash([])
    _earth(c, gx, gy, r, a=a, glow=0.25)
    th = math.radians(cur)
    ax, ay = math.sin(th), -math.cos(th)
    c.set_source_rgba(1, 1, 1, a); c.set_line_width(6); c.set_line_cap(1)
    c.move_to(gx - ax * (r + 110), gy - ay * (r + 110)); c.line_to(gx + ax * (r + 110), gy + ay * (r + 110)); c.stroke()
    c.set_source_rgba(*GOLD, a); c.set_line_width(4)
    c.new_path(); c.arc(gx, gy, r + 70, -math.pi / 2, -math.pi / 2 + th); c.stroke()
    if labels:
        _t(c, "%d°" % round(cur), gx - r - 20, gy - r + 40, 60, (*GOLD, a), align="r")
    # graph
    x0, x1, y0, y1 = 760, 1760, 260, 760
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(2)
    c.move_to(x0, y0); c.line_to(x0, y1); c.line_to(x1, y1); c.stroke()
    Y = lambda d: y1 - (y1 - y0) * d / 90.0
    c.set_source_rgba(*TEAL, 0.22 * a); c.rectangle(x0, Y(24.5), x1 - x0, Y(22.1) - Y(24.5)); c.fill()
    if labels:
        for d in (0, 30, 60, 90):
            _t(c, "%d°" % d, x0 - 16, Y(d) + 10, 24, (*sc.SUB, a), align="r", font=sc.BODY)
        _t(c, "TODAY'S RANGE", x1 - 8, Y(24.5) - 12, 22, (*TEAL, a), align="r", font=sc.BODY)
        span = {"now": "200,000 YEARS", "chaos": "MILLIONS OF YEARS", "wander": "HUNDREDS OF MILLIONS OF YEARS"}[mode]
        _t(c, "TIME: " + span, (x0 + x1) / 2, y1 + 44, 24, (*sc.SUB, a), font=sc.BODY)
    c.set_source_rgba(*(GOLD if mode == "now" else RED), a); c.set_line_width(4)
    c.new_path()
    for i in range(n):
        x = x0 + (x1 - x0) * i / (len(ser) - 1)
        c.move_to(x, Y(ser[i])) if i == 0 else c.line_to(x, Y(ser[i]))
    c.stroke()
    if labels:
        title = {"now": "EARTH'S TILT TODAY: 22.1° TO 24.5°", "chaos": "NO MOON, OLDER MODELS: 0° TO 85°",
                 "wander": "NO MOON, NEWER MODELS: TENS OF DEGREES"}[mode]
        _chip(c, title, a, acc, y=110)
        src = {"now": "ONE FULL NOD EVERY 41,000 YEARS",
               "chaos": "LASKAR ET AL., NATURE 1993 (CURVE ILLUSTRATES THE RANGE)",
               "wander": "LISSAUER ET AL., ICARUS 2012 (CURVE ILLUSTRATES THE RANGE)"}[mode]
        _src(c, src, a, y=166)


# ------------------------------------------------------------------ daylen
def daylen(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, y1 = 220, 1700, 250, 740
    t0, t1 = -700.0, 300.0
    h0, h1 = 20.0, 26.0
    X = lambda t: x0 + (x1 - x0) * (t - t0) / (t1 - t0)
    Y = lambda h: y1 - (y1 - y0) * (h - h0) / (h1 - h0)
    c.set_source_rgba(1, 1, 1, 0.35 * a); c.set_line_width(2)
    c.move_to(x0, y0); c.line_to(x0, y1); c.line_to(x1, y1); c.stroke()
    c.set_dash([6, 8]); c.move_to(X(0), y0); c.line_to(X(0), y1); c.stroke(); c.set_dash([])
    if labels:
        for h in (20, 22, 24, 26):
            _t(c, "%d H" % h, x0 - 16, Y(h) + 10, 24, (*sc.SUB, a), align="r", font=sc.BODY)
        for t, lab in ((-600, "600"), (-400, "400"), (-200, "200")):
            _t(c, lab, X(t), y1 + 36, 24, (*sc.SUB, a), font=sc.BODY)
        _t(c, "MILLION YEARS AGO", X(-400), y1 + 72, 24, (*sc.SUB, a), font=sc.BODY)
        _t(c, "NOW", X(0), y1 + 36, 26, (*sc.INK, a), font=sc.BODY)
        _t(c, "FUTURE", X(150), y1 + 36, 24, (*sc.SUB, a), font=sc.BODY)
    pts = [(-620, 21.9, "21.9 H", "620 MILLION YEARS AGO"), (-70, 23.5, "23.5 H", "DINOSAURS: 372 DAYS A YEAR"),
           (0, 24.0, "24 H", "TODAY")]
    q = ease(prog(lt, 0.4, 2.2))
    c.set_source_rgba(*acc, a); c.set_line_width(5)
    c.new_path(); c.move_to(X(pts[0][0]), Y(pts[0][1]))
    tq = lerp(-620, 0, q)
    for t, h, _, _ in pts[1:]:
        if t <= tq: c.line_to(X(t), Y(h))
        else:
            pt, ph = [(pp[0], pp[1]) for pp in pts if pp[0] < t][-1]
            f = (tq - pt) / (t - pt); c.line_to(X(lerp(pt, t, f)), Y(lerp(ph, h, f))); break
    c.stroke()
    for i, (t, h, lab, sub) in enumerate(pts):
        b = ease_out(prog(lt, 0.4 + 0.8 * i, 0.9 + 0.8 * i))
        if b <= 0: continue
        c.new_path(); c.arc(X(t), Y(h), 11, 0, 2 * math.pi); c.set_source_rgba(*sc.INK, b); c.fill()
        if labels:
            if i < 2:                                    # below the point, clear of the line
                dx = 60 if i == 0 else -40
                _t(c, lab, X(t) + dx, Y(h) + 52, 36, (*acc, b))
                _t(c, sub, X(t) + dx, Y(h) + 82, 22, (*sc.SUB, b), font=sc.BODY)
            else:
                dx = 90 if i == 0 else 0
                _t(c, lab, X(t) + dx, Y(h) - 52, 36, (*acc, b))
                _t(c, sub, X(t) + dx, Y(h) - 22, 22, (*sc.SUB, b), font=sc.BODY)
    f = ease(prog(lt, 2.8, 3.8))
    if f > 0:
        c.set_dash([14, 10]); c.set_line_width(5)
        c.set_source_rgba(*GOLD, a); c.move_to(X(0), Y(24)); c.line_to(X(lerp(0, 290, f)), Y(lerp(24, 25.6, f))); c.stroke()
        c.set_source_rgba(*TEAL, a); c.move_to(X(0), Y(24)); c.line_to(X(lerp(0, 290, f)), Y(lerp(24, 24.3, f))); c.stroke()
        c.set_dash([])
        if labels:
            _t(c, "WITH THE MOON", X(290), Y(25.6) - 22, 28, (*GOLD, f), align="r")
            _t(c, "NO MOON: BRAKING ALMOST STOPS", X(290), Y(24.3) + 66, 26, (*TEAL, f), align="r")
    if labels:
        _chip(c, "THE MOON IS SLOWING EARTH DOWN", a, acc, y=110)
        _src(c, "TIDAL RHYTHMITES (WILLIAMS 2000); FOSSIL SHELL (DE WINTER ET AL. 2020)", a, y=166)


# ------------------------------------------------------------------ laser ranging
def laser(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 31, 160, 0.6 * a, rmax=1.8)
    ex, ey, er = 250, H + 520, 900                     # Earth's limb along the bottom left
    _earth(c, ex, ey, er, a=a, glow=0.25)
    mx, my, mr = W * 0.82, 300, 130
    _moon(c, mx, my, mr, a=a, glow=0.3)
    sx, sy = 560, 752                                 # telescope on the limb
    c.new_path(); c.arc(sx, sy, 16, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    tx, ty = mx - mr * 0.30, my + mr * 0.10           # reflector site
    T = 2.5                                           # real round trip, s
    t = (lt - 0.6) % (T + 0.6)
    go = clamp(t / (T / 2), 0, 1); back = clamp((t - T / 2) / (T / 2), 0, 1)
    if lt > 0.6:
        c.set_line_cap(1)
        if t < T / 2:
            px, py = lerp(sx, tx, go), lerp(sy, ty, go)
            c.set_source_rgba(*GREEN, 0.35 * a); c.set_line_width(4); c.move_to(sx, sy); c.line_to(px, py); c.stroke()
            _glow(c, px, py, 40, GREEN, 0.9 * a)
        elif t < T:
            px, py = lerp(tx, sx, back), lerp(ty, sy, back)
            c.set_source_rgba(*GREEN, 0.20 * a); c.set_line_width(2); c.move_to(tx, ty); c.line_to(px, py); c.stroke()
            _glow(c, px, py, 18, GREEN, 0.9 * a)
            c.new_path(); c.arc(px, py, 4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    # reflector inset: Apollo 11 panel, 10 x 10 corner cubes
    ix, iy, s = 1470, 530, 22
    b = ease_out(prog(lt, 1.2, 1.8))
    if b > 0:
        _rrect(c, ix - 10, iy - 10, 10 * s + 20, 10 * s + 20, 10); c.set_source_rgba(0.75, 0.75, 0.78, b); c.fill()
        for i in range(10):
            for j in range(10):
                c.new_path(); c.arc(ix + s / 2 + i * s, iy + s / 2 + j * s, s * 0.42, 0, 2 * math.pi)
                c.set_source_rgba(0.12, 0.16, 0.26, b); c.fill()
        c.set_source_rgba(1, 1, 1, 0.5 * b); c.set_line_width(2)
        c.move_to(ix + 5 * s, iy - 10); c.line_to(tx, ty + 12); c.stroke()
    if labels:
        _chip(c, "LASERS AT THE MOON", a, acc, y=110)
        _t(c, "APOLLO 11 MIRROR: 100 CORNER CUBES", ix + 5 * s, iy + 10 * s + 52, 26, (*sc.INK, b), font=sc.BODY)
        d = ease_out(prog(lt, 1.8, 2.4))
        _t(c, "SENT: 300,000,000,000,000,000 PHOTONS", 80, 300, 34, (*GREEN, d), align="l")
        _t(c, "BACK: ABOUT 1", 80, 350, 34, (*GREEN, d), align="l")
        e = ease_out(prog(lt, 2.6, 3.2))
        _t(c, "ROUND TRIP: ABOUT 2.5 SECONDS", 80, 420, 30, (*sc.INK, e), align="l", font=sc.BODY)
        _t(c, "DISTANCE MEASURED TO ABOUT 1 MILLIMETRE", 80, 462, 30, (*sc.INK, e), align="l", font=sc.BODY)


# ------------------------------------------------------------------ recede
def recede(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 41, 120, 0.5 * a, y1=420, rmax=1.6)
    ey, ex, er = 290, 230, 110
    _earth(c, ex, ey, er, a=a, glow=0.3)
    drift = 24 * ease(prog(lt, 0.8, dur))
    mx = 1640 + drift
    _moon(c, mx, ey, 32, a=a, glow=0.3)
    c.set_source_rgba(1, 1, 1, 0.5 * a); c.set_line_width(2)
    c.move_to(ex + er + 20, ey + 90); c.line_to(1640, ey + 90); c.stroke()
    if labels:
        _t(c, "384,400 KM", (ex + 1640) / 2, ey + 76, 30, (*sc.SUB, a), font=sc.BODY)
    # ruler: 0-5 cm, 3.8 cm bar
    rx0, ry, cm = 360, 610, 220
    b = ease_out(prog(lt, 0.8, 1.4))
    c.set_source_rgba(0.95, 0.88, 0.60, 0.95 * b); _rrect(c, rx0 - 30, ry - 40, 5 * cm + 60, 110, 10); c.fill()
    c.set_source_rgba(0.15, 0.12, 0.05, b); c.set_line_width(2)
    for mm in range(0, 51):
        x = rx0 + mm * cm / 10.0
        L = 40 if mm % 10 == 0 else (26 if mm % 5 == 0 else 14)
        c.move_to(x, ry - 40); c.line_to(x, ry - 40 + L); c.stroke()
        if mm % 10 == 0 and labels:
            _t(c, "%d" % (mm // 10), x, ry + 40, 26, (0.15, 0.12, 0.05, b), font=sc.BODY)
    if labels:
        _t(c, "CM", rx0 + 5 * cm + 70, ry + 40, 26, (*sc.INK, b), font=sc.BODY, align="l")
    g = ease(prog(lt, 1.4, 2.6))
    c.set_source_rgba(*acc, 0.9 * b); c.rectangle(rx0, ry + 56, 3.8 * cm * g, 22); c.fill()
    if labels:
        _t(c, "3.8 CM FARTHER EVERY YEAR", rx0 + 3.8 * cm * 0.5, ry + 130, 40, (*acc, ease_out(prog(lt, 2.4, 3.0))))
        d = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "ABOUT AS FAST AS YOUR FINGERNAILS GROW", W / 2, 186, 30, (*sc.INK, d), font=sc.BODY)
        _chip(c, "THE MOON IS LEAVING", a, acc, y=130)
        e = ease_out(prog(lt, 3.6, 4.2))
        if e > 0:
            _t(c, "SINCE APOLLO 11 (1969): ABOUT 2.2 METRES", rx0 + 5 * cm + 130, ry - 70, 30, (*GOLD, e), align="r")


VIZ = {"nightsky": nightsky, "beetle": beetle, "bary": bary, "bulge": bulge, "tides": tides, "tideclock": tideclock,
       "coinc": coinc, "eclipse": eclipse, "tilt": tilt, "daylen": daylen, "laser": laser, "recede": recede}
