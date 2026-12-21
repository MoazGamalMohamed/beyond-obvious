# -*- coding: utf-8 -*-
"""Betelgeuse-supernova visuals drawn in cairo (used by topics/betelgeuse.py via viz=..., options in vopt={...}).
All keys start with "bg_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  bg_orion    - Orion in a starry sky, Betelgeuse in the shoulder. vopt stage=0 normal (red star pointed out),
                1 the star glows and pulses ("any time in ~100,000 years"), 2 supernova flash, 3 the flash fades and
                leaves a gap; shift=px moves it sideways (thumbnail).
  bg_light    - light crossing 550 light years. stage=0 a teaser (light "left long ago"), 1 the distance line,
                2 the departure date (~1470s, Leonardo), 3 "it might already be gone".
  bg_size     - Betelgeuse vs the Sun. stage=0 mass (15-20 Suns) and a dot for the Sun, 1 planet orbits out to Mars inside it.
  bg_core     - onion layers in the core. stage=0 young giant burning fast (10 million vs 4.6 billion years),
                1 the layers H, He, C, O, ..., 2 the core collapses to a ~20 km ball.
  bg_neutrino - neutrinos vs light. stage=0 neutrinos fly out through the star and the Earth, 1 the race (neutrinos
                hours ahead), 2 underground detectors flash and SNEWS sends the alert.
  bg_bright   - brightness ladder: Venus, Betelgeuse supernova, half Moon, full Moon. vopt upto=N.
  bg_day      - a daytime blue sky with the Sun and the new star.
  bg_safe     - danger zone. stage=0 "no", 1 X-rays and gamma rays vs the ozone layer, 2 the 25-50 ly danger ring,
                3 Betelgeuse at 550 ly, far outside it.
  bg_history  - guest stars on a timeline: 1006, 1054, 1572, 1604, then 1987A. vopt upto=0..5.
  bg_dim      - the Great Dimming light curve (late 2019 - spring 2020). stage=0 the dip, 1 the dust cloud and recovery.
  bg_elements - elements flying out of the blast (O, C, Si, Ca, Fe). stage=0 scattered, 1 they gather into a person.
  bg_recap    - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
BETEL = (1.00, 0.45, 0.28)
CYAN = (0.45, 0.85, 1.00)
BLUE = (0.36, 0.62, 1.00)
PINK = (1.00, 0.56, 0.62)
GREEN = (0.55, 0.92, 0.45)
LILAC = (0.72, 0.65, 1.00)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
SKYD = (0.03, 0.04, 0.10)
DARK = (0.05, 0.06, 0.12)

_rng = random.Random(1572)
STARS = [(_rng.random(), _rng.random() * 0.80, _rng.random() ** 3, _rng.random() * 6.28) for _ in range(260)]


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _b(c, s, x, y, size, rgba, align="c"):
    _t(c, s, x, y, size, rgba, align=align, font=sc.BODY)


def _rrect(c, x, y, w, h, r):
    r = max(0.1, min(r, w / 2, h / 2))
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


def _sky(c, lt, a=1.0, top=SKYD, bot=(0.06, 0.07, 0.18)):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgba(0, *top, a); g.add_color_stop_rgba(1, *bot, a)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    for (x, y, m, ph) in STARS:
        tw = 0.55 + 0.45 * math.sin(lt * 2.2 + ph)
        c.arc(x * W, y * H, 0.8 + 2.2 * m, 0, 2 * math.pi); c.set_source_rgba(*WHITE, a * (0.25 + 0.6 * m) * tw); c.fill()


def _star(c, x, y, r, col, a):
    _glow(c, x, y, r * 4.5, col, 0.5 * a)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    c.arc(x, y, r * 0.45, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * a); c.fill()


def _spikes(c, x, y, L, col, a, rot=0.0):
    c.set_line_cap(1)
    for i in range(4):
        ang = rot + i * math.pi / 2
        g = cairo.LinearGradient(x, y, x + L * math.cos(ang), y + L * math.sin(ang))
        g.add_color_stop_rgba(0, *col, a); g.add_color_stop_rgba(1, *col, 0)
        c.set_source(g); c.set_line_width(5)
        c.move_to(x, y); c.line_to(x + L * math.cos(ang), y + L * math.sin(ang)); c.stroke()


def _earth(c, x, y, r, a):
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.20, 0.45, 0.95, a); c.fill()
    c.set_source_rgba(0.35, 0.78, 0.40, a)
    for (dx, dy, rr) in ((-0.3, -0.2, 0.35), (0.25, 0.15, 0.30), (0.1, -0.45, 0.2)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.fill()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.7, 0.85, 1, 0.6 * a); c.set_line_width(3); c.stroke()


def _sun(c, x, y, r, a):
    _glow(c, x, y, r * 3.0, GOLD, 0.6 * a)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.88, 0.45, a); c.fill()


def _chip(c, s, x, y, col, a, size=40):
    w = len(s) * size * 0.62 + 60
    _rrect(c, x - w / 2, y - size * 0.95, w, size * 1.55, size * 0.6); c.set_source_rgba(*col, 0.20 * a); c.fill()
    _rrect(c, x - w / 2, y - size * 0.95, w, size * 1.55, size * 0.6); c.set_source_rgba(*col, 0.85 * a); c.set_line_width(3); c.stroke()
    _t(c, s, x, y + size * 0.32, size, (*WHITE, a))


# ------------------------------------------------------------------ bg_orion
# Orion as seen from the northern hemisphere: Betelgeuse upper left, Rigel lower right.
ORION = {"Meissa": (0.50, 0.02, 0.45), "Betelgeuse": (0.30, 0.14, 1.0), "Bellatrix": (0.70, 0.20, 0.7),
         "Alnitak": (0.43, 0.52, 0.65), "Alnilam": (0.50, 0.50, 0.65), "Mintaka": (0.57, 0.48, 0.6),
         "Saiph": (0.37, 0.90, 0.6), "Rigel": (0.74, 0.86, 0.95)}
LINES = [("Meissa", "Betelgeuse"), ("Meissa", "Bellatrix"), ("Betelgeuse", "Alnitak"), ("Bellatrix", "Mintaka"),
         ("Alnitak", "Alnilam"), ("Alnilam", "Mintaka"), ("Alnitak", "Saiph"), ("Mintaka", "Rigel")]
COLS = {"Betelgeuse": BETEL, "Rigel": (0.70, 0.82, 1.0), "Bellatrix": (0.78, 0.86, 1.0)}


def bg_orion(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _sky(c, lt)
    ox, oy, s = W * 0.5 + shift - H * 0.32, H * 0.08, H * 0.64
    P = {k: (ox + v[0] * s, oy + v[1] * s) for k, v in ORION.items()}
    a = ease_out(prog(lt, 0.0, 0.8))
    # flash/fade timeline
    flash = 0.0
    if stage == 2: flash = ease_out(prog(lt, 0.4, 1.4))
    gone = stage == 3
    la = a * (0.30 if stage == 2 else 0.45)
    c.set_line_width(3); c.set_source_rgba(0.6, 0.7, 1.0, la)
    for p, q in LINES:
        if gone and "Betelgeuse" in (p, q):
            c.save(); c.set_dash([10, 12]); c.set_source_rgba(0.6, 0.7, 1.0, la * 0.6)
            c.move_to(*P[p]); c.line_to(*P[q]); c.stroke(); c.restore(); c.set_source_rgba(0.6, 0.7, 1.0, la); continue
        c.move_to(*P[p]); c.line_to(*P[q]); c.stroke()
    for k, (x, y) in P.items():
        if k == "Betelgeuse": continue
        _star(c, x, y, 5 + 6 * ORION[k][2], COLS.get(k, WHITE), a)
    bx, by = P["Betelgeuse"]
    if stage == 0:
        _star(c, bx, by, 13, BETEL, a)
        q = ease_out(prog(lt, 1.0, 1.8))
        c.arc(bx, by, 46 + 4 * math.sin(lt * 3), 0, 2 * math.pi); c.set_source_rgba(*BETEL, 0.9 * q); c.set_line_width(4); c.stroke()
        if labels: _t(c, "BETELGEUSE", bx - 70, by + 8, 50, (*BETEL, q), align="r")
    elif stage == 1:
        pulse = 0.5 + 0.5 * math.sin(lt * 2.4)
        _glow(c, bx, by, 120 + 40 * pulse, BETEL, 0.55 * a)
        _star(c, bx, by, 15 + 3 * pulse, BETEL, a)
        q = ease_out(prog(lt, 0.8, 1.6))
        if labels:
            _t(c, "ANY TIME IN THE NEXT", bx - 90, by - 12, 40, (*WHITE, q), align="r")
            _t(c, "~100,000 YEARS", bx - 90, by + 44, 56, (*GOLD, q), align="r")
    elif stage == 2:
        r = 14 + 40 * flash
        _glow(c, bx, by, 160 + 420 * flash, (1.0, 0.95, 0.85), 0.9 * a)
        _spikes(c, bx, by, 120 + 360 * flash, (1, 1, 1), 0.8 * a * flash, rot=0.15)
        _star(c, bx, by, r, (1.0, 0.97, 0.90), a)
        # a faint shadow-casting wash over the whole sky
        c.rectangle(0, 0, W, H); c.set_source_rgba(0.9, 0.92, 1.0, 0.08 * flash); c.fill()
    else:  # stage 3: fading, then a gap
        f = 1.0 - ease(prog(lt, 0.3, max(1.0, dur * 0.65)))
        if f > 0.01:
            _glow(c, bx, by, 60 + 260 * f, (1.0, 0.92, 0.80), 0.8 * a * f)
            _star(c, bx, by, 6 + 22 * f, (1.0, 0.95, 0.88), a * f)
        g = ease_out(prog(lt, dur * 0.55, dur * 0.55 + 1.0))
        c.save(); c.set_dash([12, 10]); c.arc(bx, by, 40, 0, 2 * math.pi)
        c.set_source_rgba(*WHITE, 0.6 * g); c.set_line_width(3); c.stroke(); c.restore()
        if labels: _t(c, "A GAP IN ORION", bx - 70, by + 14, 46, (*WHITE, g), align="r")
    if labels and stage in (0, 1):
        q = ease_out(prog(lt, 1.4, 2.2))
        rx, ry = P["Rigel"]
        _b(c, "ORION", ox + s * 0.5, oy + s * 1.08, 40, (0.75, 0.82, 1.0, 0.7 * q))


# ------------------------------------------------------------------ bg_light
def bg_light(c, lt, dur, key="hour", labels=True, stage=1):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    y = H * 0.40
    xb, xe = W * 0.12, W * 0.88
    _star(c, xb, y, 18, BETEL, a)
    _earth(c, xe, y, 34, a)
    if labels:
        _t(c, "BETELGEUSE", xb, y - 70, 40, (*BETEL, a))
        _t(c, "EARTH", xe, y - 70, 40, (*CYAN, a))
    c.save(); c.set_dash([6, 14]); c.set_source_rgba(*WHITE, 0.35 * a); c.set_line_width(3)
    c.move_to(xb + 40, y); c.line_to(xe - 50, y); c.stroke(); c.restore()
    # a pulse of light travelling
    sp = (lt * 0.12) % 1.0 if stage in (0, 1) else min(1.0, lt * 0.12 + 0.2)
    px = lerp(xb + 40, xe - 50, sp)
    _glow(c, px, y, 50, (1.0, 0.95, 0.80), 0.9 * a)
    c.arc(px, y, 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a); c.fill()
    if stage == 0:
        q = ease_out(prog(lt, 0.8, 1.6))
        _t(c, "THE LIGHT YOU SEE", W / 2, H * 0.62, 50, (*WHITE, q))
        _t(c, "LEFT LONG AGO", W / 2, H * 0.71, 60, (*GOLD, q))
        return
    q = ease_out(prog(lt, 0.5, 1.3))
    _t(c, "~550 LIGHT YEARS", W / 2, y + 90, 60, (*GOLD, q))
    if stage == 1:
        q2 = ease_out(prog(lt, 1.2, 2.0))
        _b(c, "LIGHT TAKES ABOUT 5 1/2 CENTURIES", W / 2, y + 170, 42, (*WHITE, q2))
        return
    # timeline: left ~1470s -> arrives today
    ty = H * 0.66
    q2 = ease_out(prog(lt, 0.6, 1.4))
    c.set_source_rgba(*WHITE, 0.6 * q2); c.set_line_width(4); c.move_to(xb, ty); c.line_to(xe, ty); c.stroke()
    for x, lab, col in ((xb, "LEFT: ~1470s", BETEL), (xe, "ARRIVES: TODAY", CYAN)):
        c.arc(x, ty, 12, 0, 2 * math.pi); c.set_source_rgba(*col, q2); c.fill()
        _t(c, lab, x, ty + 60, 40, (*col, q2), align="l" if x == xb else "r")
    if stage == 2:
        q3 = ease_out(prog(lt, 1.4, 2.2))
        _b(c, "LEONARDO DA VINCI: A YOUNG PAINTER", xb, ty + 112, 36, (*WHITE, q3), align="l")
    else:
        q3 = ease_out(prog(lt, 1.0, 1.8))
        _t(c, "IT MIGHT ALREADY BE GONE", W / 2, H * 0.20, 56, (*PINK, q3))


# ------------------------------------------------------------------ bg_size
def bg_size(c, lt, dur, key="hour", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.8))
    cx, cy = W * 0.40, H * 0.40
    if stage == 0:
        R = H * 0.28 * (0.9 + 0.1 * ease_out(prog(lt, 0.0, 1.2)))
        g = cairo.RadialGradient(cx - R * 0.3, cy - R * 0.3, R * 0.1, cx, cy, R)
        g.add_color_stop_rgba(0, 1.0, 0.70, 0.45, a); g.add_color_stop_rgba(1, 0.80, 0.22, 0.12, a)
        _glow(c, cx, cy, R * 1.5, BETEL, 0.4 * a)
        c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source(g); c.fill()
        sx = W * 0.80
        _sun(c, sx, cy, 18, a)
        if labels:
            _t(c, "BETELGEUSE", cx, cy + R + 70, 44, (*BETEL, a))
            _t(c, "THE SUN", sx, cy + 80, 40, (*GOLD, a))
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "15-20x", sx, cy - 150, 72, (*GOLD, q))
            _b(c, "THE SUN'S MASS", sx, cy - 95, 36, (*WHITE, q))
        return
    # stage 1: the Sun at the centre, orbits drawn, then Betelgeuse's surface sweeping out past Mars
    orb = [("MERCURY", 0.39, GREY), ("VENUS", 0.72, GOLD), ("EARTH", 1.0, CYAN), ("MARS", 1.52, RED)]
    k = H * 0.18
    cx = W * 0.5
    grow = ease(prog(lt, 1.2, max(2.4, dur * 0.6)))
    Rb = k * 2.1 * grow
    if Rb > 1:
        g = cairo.RadialGradient(cx, cy, 0, cx, cy, Rb)
        g.add_color_stop_rgba(0, 1.0, 0.62, 0.38, 0.55 * a); g.add_color_stop_rgba(1, 0.85, 0.25, 0.14, 0.40 * a)
        c.arc(cx, cy, Rb, 0, 2 * math.pi); c.set_source(g); c.fill()
        c.arc(cx, cy, Rb, 0, 2 * math.pi); c.set_source_rgba(*BETEL, 0.9 * a); c.set_line_width(4); c.stroke()
    for i, (nm, r, col) in enumerate(orb):
        q = ease_out(prog(lt, 0.2 + 0.2 * i, 0.8 + 0.2 * i))
        c.arc(cx, cy, r * k, 0, 2 * math.pi); c.set_source_rgba(*col, 0.7 * q); c.set_line_width(2.5); c.stroke()
        ang = -0.6 + i * 0.55 + lt * 0.15 / r
        c.arc(cx + r * k * math.cos(ang), cy + r * k * math.sin(ang), 7, 0, 2 * math.pi); c.set_source_rgba(*col, q); c.fill()
        if labels:
            lx = cx + r * k * math.cos(-0.25 - 0.32 * i); ly = cy + r * k * math.sin(-0.25 - 0.32 * i)
            _b(c, nm, lx + 10, ly - 8, 26, (*col, q), align="l")
    _sun(c, cx, cy, 5, a)
    if labels:
        _t(c, "THE SUN", cx, cy + 40, 26, (*GOLD, a))
        q2 = ease_out(prog(lt, dur * 0.6, dur * 0.6 + 0.8))
        _t(c, "ITS SURFACE: PAST MARS", W * 0.94, H * 0.12, 46, (*BETEL, q2), align="r")


# ------------------------------------------------------------------ bg_core
LAYERS = [("H", (0.55, 0.75, 1.0)), ("He", (0.60, 0.95, 0.80)), ("C", (0.85, 0.85, 0.55)),
          ("O", (1.0, 0.70, 0.40)), ("Si", (1.0, 0.50, 0.35)), ("Fe", (0.75, 0.40, 0.45))]


def bg_core(c, lt, dur, key="hour", labels=True, stage=1):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.8))
    cx, cy = W * 0.36, H * 0.42
    R = H * 0.33
    if stage == 0:
        # fuel gauges: young big star burns fast
        _glow(c, cx, cy, R * 1.2, BETEL, 0.5 * a)
        c.arc(cx, cy, R * 0.75, 0, 2 * math.pi); c.set_source_rgba(*BETEL, 0.85 * a); c.fill()
        flick = 0.5 + 0.5 * math.sin(lt * 9)
        _glow(c, cx, cy, R * 0.4, (1, 0.9, 0.6), (0.5 + 0.3 * flick) * a)
        rows = [("BETELGEUSE", "~10 MILLION YEARS OLD", BETEL, 0.92), ("OUR SUN", "4.6 BILLION YEARS OLD", GOLD, 0.45)]
        for i, (nm, age, col, used) in enumerate(rows):
            y = H * 0.22 + i * H * 0.24
            q = ease_out(prog(lt, 0.6 + 0.6 * i, 1.4 + 0.6 * i))
            _t(c, nm, W * 0.62, y, 44, (*col, q), align="l")
            _b(c, age, W * 0.62, y + 50, 32, (*WHITE, q), align="l")
            bw = W * 0.30
            _rrect(c, W * 0.62, y + 72, bw, 30, 15); c.set_source_rgba(*WHITE, 0.15 * q); c.fill()
            f = used * ease_out(prog(lt, 1.2 + 0.6 * i, 2.6 + 0.6 * i))
            _rrect(c, W * 0.62, y + 72, bw * f, 30, 15); c.set_source_rgba(*col, q); c.fill()
        q = ease_out(prog(lt, 2.6, 3.4))
        _b(c, "BAR = FUEL USED", W * 0.62, H * 0.22 + 2 * H * 0.24 - 20, 30, (*GREY, q), align="l")
        return
    if stage == 1:
        n = len(LAYERS)
        for i, (el, col) in enumerate(LAYERS):
            q = ease_out(prog(lt, 0.2 + 0.35 * i, 0.8 + 0.35 * i))
            r = R * (1.0 - i / n)
            c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*col, 0.85 * q); c.fill()
            c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*DARK, 0.6 * q); c.set_line_width(3); c.stroke()
            if labels:
                ly = cy - r + R / n * 0.5 + 14
                _t(c, el, cx, ly, 34 if i < n - 1 else 30, (0.05, 0.06, 0.12, q))
        q = ease_out(prog(lt, 2.6, 3.4))
        if labels:
            _t(c, "LAYERS, LIKE AN ONION", W * 0.62, H * 0.30, 48, (*WHITE, q), align="l")
            _b(c, "HEAVIER ELEMENTS DEEPER IN", W * 0.62, H * 0.38, 36, (*GOLD, q), align="l")
            _b(c, "IRON AT THE CENTRE: THE END", W * 0.62, H * 0.46, 36, (*PINK, q), align="l")
        return
    # stage 2: collapse
    f = ease(prog(lt, 0.6, 1.6))
    n = len(LAYERS)
    for i, (el, col) in enumerate(LAYERS):
        r = R * (1.0 - i / n)
        if i == n - 1: r = lerp(r, 10, f)
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*col, 0.85 * a * (1 if i == n - 1 else 1 - 0.4 * f)); c.fill()
    for k in range(16):
        ang = k * math.pi / 8
        r0, r1 = R * 0.62, R * 0.62 - R * 0.40 * f
        _arrow(c, cx + r0 * math.cos(ang), cy + r0 * math.sin(ang), cx + max(r1, 30) * math.cos(ang),
               cy + max(r1, 30) * math.sin(ang), WHITE, 0.7 * a * (1 - abs(f - 0.5) * 1.2), lw=4, head=14)
    _glow(c, cx, cy, 60 + 60 * f, (1, 1, 1), f * a)
    q = ease_out(prog(lt, 1.6, 2.4))
    if labels:
        _t(c, "LESS THAN A SECOND", W * 0.62, H * 0.30, 50, (*WHITE, q), align="l")
        _t(c, "CORE: ~20 KM WIDE", W * 0.62, H * 0.40, 50, (*GOLD, q), align="l")


# ------------------------------------------------------------------ bg_neutrino
def bg_neutrino(c, lt, dur, key="week", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    sx, sy = W * 0.16, H * 0.40
    R = H * 0.20
    c.arc(sx, sy, R, 0, 2 * math.pi); c.set_source_rgba(*BETEL, 0.75 * a); c.fill()
    _glow(c, sx, sy, 50, (1, 1, 1), a)
    rng = random.Random(7)
    if stage == 0:
        ex, ey = W * 0.80, H * 0.40
        _earth(c, ex, ey, 90, a)
        for i in range(70):
            y0 = sy + (rng.random() - 0.5) * H * 0.5
            sp = rng.uniform(0.25, 0.40)
            x = sx + ((lt * sp + rng.random()) % 1.0) * (W * 0.98 - sx)
            yy = lerp(sy, y0, (x - sx) / (W - sx))
            c.arc(x, yy, 4, 0, 2 * math.pi); c.set_source_rgba(*CYAN, 0.85 * a); c.fill()
        q = ease_out(prog(lt, 0.8, 1.6))
        if labels:
            _t(c, "NEUTRINOS", W * 0.50, H * 0.14, 54, (*CYAN, q))
            _b(c, "STRAIGHT THROUGH THE STAR, THE EARTH, AND YOU", W * 0.50, H * 0.72, 36, (*WHITE, q))
        return
    if stage == 1:
        # race lanes
        L0, L1 = sx + R + 20, W * 0.90
        tN = ease_out(prog(lt, 0.4, 2.0)); tL = ease(prog(lt, 1.6, max(3.5, dur * 0.85))) * 0.65
        for y, lab, col, f in ((H * 0.30, "NEUTRINOS", CYAN, tN), (H * 0.52, "LIGHT", (1.0, 0.95, 0.75), tL)):
            c.set_source_rgba(*WHITE, 0.25 * a); c.set_line_width(2); c.move_to(L0, y + 30); c.line_to(L1, y + 30); c.stroke()
            x = lerp(L0, L1, f)
            _glow(c, x, y, 40, col, a); c.arc(x, y, 10, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
            if labels: _t(c, lab, L0, y - 30, 38, (*col, a), align="l")
        c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(4); c.move_to(L1, H * 0.22); c.line_to(L1, H * 0.60); c.stroke()
        _earth(c, L1 + 50, H * 0.41, 34, a)
        q = ease_out(prog(lt, 2.2, 3.0))
        if labels: _t(c, "NEUTRINOS WIN BY HOURS", W * 0.55, H * 0.72, 52, (*GOLD, q))
        return
    # stage 2: detectors flash, SNEWS alert
    names = ["JAPAN", "ANTARCTICA", "ITALY", "CANADA", "CHINA"]
    for i, nm in enumerate(names):
        x = W * (0.37 + 0.135 * i); y = H * 0.50
        q = ease_out(prog(lt, 0.3 + 0.25 * i, 0.8 + 0.25 * i))
        _rrect(c, x - 100, y - 85, 200, 170, 22); c.set_source_rgba(0.12, 0.14, 0.24, q); c.fill()
        _rrect(c, x - 100, y - 85, 200, 170, 22); c.set_source_rgba(*CYAN, 0.5 * q); c.set_line_width(3); c.stroke()
        fl = q * (0.6 + 0.4 * math.sin(lt * 10 + i))
        _glow(c, x, y, 95, CYAN, fl)
        for k in range(12):
            rr = random.Random(i * 31 + k)
            if math.sin(lt * 7 + k * 1.7 + i) > 0.3:
                c.arc(x + rr.uniform(-75, 75), y + rr.uniform(-60, 60), 5, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, q); c.fill()
        if labels: _b(c, nm, x, y + 130, 30, (*WHITE, q))
    q = ease_out(prog(lt, 1.8, 2.5))
    _rrect(c, W * 0.40, H * 0.10, W * 0.50, 110, 26); c.set_source_rgba(*RED, 0.25 * q); c.fill()
    _rrect(c, W * 0.40, H * 0.10, W * 0.50, 110, 26); c.set_source_rgba(*RED, q); c.set_line_width(4); c.stroke()
    if labels:
        _t(c, "SNEWS ALERT: LOOK AT ORION", W * 0.65, H * 0.10 + 72, 44, (*WHITE, q))
        _b(c, "UNDERGROUND DETECTORS", W * 0.64, H * 0.30, 36, (*CYAN, ease_out(prog(lt, 0.3, 1.0))))


# ------------------------------------------------------------------ bg_bright
BRIGHT = [("VENUS", 0.30, (1.0, 0.95, 0.80)), ("BETELGEUSE SUPERNOVA", 0.62, (1.0, 0.92, 0.80)),
          ("HALF MOON", 0.62, LILAC), ("FULL MOON", 0.85, WHITE)]


def bg_bright(c, lt, dur, key="week", labels=True, upto=3):
    _sky(c, lt, 1.0)
    for i, (nm, b, col) in enumerate(BRIGHT[:upto]):
        q = ease_out(prog(lt, 0.3 + 0.7 * i, 1.0 + 0.7 * i))
        x = W * (0.20 + 0.30 * i)
        y = H * 0.40
        if nm == "HALF MOON":
            _glow(c, x, y, 140, LILAC, 0.4 * q)
            c.arc(x, y, 60, -math.pi / 2, math.pi / 2); c.close_path(); c.set_source_rgba(*WHITE, q); c.fill()
            c.arc(x, y, 60, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 0.25 * q); c.set_line_width(2); c.stroke()
        else:
            _glow(c, x, y, 60 + 300 * b * b, col, 0.75 * q)
            _spikes(c, x, y, 60 + 200 * b, col, 0.7 * q)
            c.arc(x, y, 6 + 10 * b, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, q); c.fill()
        if labels:
            hl = BETEL if i == 1 else WHITE
            _t(c, nm if i != 1 else "SUPERNOVA", x, y + 190, 42, (*hl, q))
            if i == 1: _b(c, "A SINGLE POINT", x, y + 240, 32, (*WHITE, q))
    q = ease_out(prog(lt, 0.3 + 0.7 * upto, 1.0 + 0.7 * upto))
    if labels and upto >= 3:
        _t(c, "AS BRIGHT AS THE HALF MOON", W / 2, H * 0.14, 50, (*GOLD, q))


# ------------------------------------------------------------------ bg_day
def bg_day(c, lt, dur, key="week", labels=True):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.22, 0.50, 0.90); g.add_color_stop_rgb(1, 0.62, 0.82, 0.98)
    c.rectangle(0, 0, W, H); c.set_source(g); c.fill()
    a = ease_out(prog(lt, 0.0, 0.8))
    _glow(c, W * 0.82, H * 0.16, 360, (1, 1, 0.9), 0.9 * a)
    c.arc(W * 0.82, H * 0.16, 70, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.95, a); c.fill()
    # ground silhouette
    c.move_to(0, H * 0.78)
    for i in range(41):
        x = i * W / 40
        c.line_to(x, H * 0.76 - 30 * math.sin(i * 0.7) - 18 * math.sin(i * 1.9))
    c.line_to(W, H); c.line_to(0, H); c.close_path(); c.set_source_rgba(0.10, 0.18, 0.16, 1); c.fill()
    q = ease_out(prog(lt, 0.8, 1.8))
    x, y = W * 0.30, H * 0.30
    tw = 0.85 + 0.15 * math.sin(lt * 4)
    _glow(c, x, y, 110, (1, 1, 1), 0.9 * q * tw)
    _spikes(c, x, y, 90, (1, 1, 1), 0.8 * q * tw)
    c.arc(x, y, 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, q); c.fill()
    if labels:
        q2 = ease_out(prog(lt, 1.6, 2.4))
        _t(c, "VISIBLE IN DAYLIGHT", x, y + 150, 50, (1, 1, 1, q2))
        _b(c, "FOR WEEKS, MAYBE MONTHS", x, y + 205, 36, (1, 1, 1, q2))
        _t(c, "THE SUN", W * 0.82, H * 0.16 + 140, 36, (0.10, 0.18, 0.30, a))


# ------------------------------------------------------------------ bg_safe
def bg_safe(c, lt, dur, key="year", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    if stage == 0:
        _earth(c, W / 2, H * 0.36, 120, a)
        q = ease_out(prog(lt, 0.6, 1.3))
        _rrect(c, W / 2 - 330, H * 0.58, 660, 120, 30); c.set_source_rgba(*GREEN, 0.20 * q); c.fill()
        _rrect(c, W / 2 - 330, H * 0.58, 660, 120, 30); c.set_source_rgba(*GREEN, q); c.set_line_width(4); c.stroke()
        if labels: _t(c, "WOULD IT HURT US? NO.", W / 2, H * 0.58 + 80, 50, (*WHITE, q))
        return
    if stage == 1:
        ex, ey = W * 0.70, H * 0.40
        _earth(c, ex, ey, 120, a)
        oz = ease_out(prog(lt, 0.4, 1.0))
        c.arc(ex, ey, 150, 0, 2 * math.pi); c.set_source_rgba(*CYAN, 0.55 * oz); c.set_line_width(14); c.stroke()
        for i in range(9):
            y = H * 0.16 + i * H * 0.06
            f = (lt * 0.5 + i * 0.13) % 1.0
            x0 = W * 0.06 + f * W * 0.42
            col = LILAC if i % 2 else PINK
            c.set_source_rgba(*col, 0.8 * a); c.set_line_width(4)
            c.move_to(x0, y)
            for k in range(10): c.line_to(x0 + k * 14, y + (12 if k % 2 else -12))
            c.stroke()
        if labels:
            q = ease_out(prog(lt, 0.8, 1.5))
            _t(c, "X-RAYS, GAMMA RAYS", W * 0.26, H * 0.10, 42, (*PINK, q))
            _t(c, "OZONE LAYER", ex, ey + 210, 40, (*CYAN, q))
            _b(c, "UP CLOSE, IT COULD BE STRIPPED", ex, ey + 255, 30, (*WHITE, q))
        return
    # stages 2-3: a map with Earth at the centre, danger ring of 25-50 ly; Betelgeuse at 550 ly far right
    ex, ey = (W * 0.30 if stage == 2 else W * 0.14), H * 0.40
    scale = (W * 0.80) / 550.0  # px per light year
    _earth(c, ex, ey, 22, a)
    q = ease_out(prog(lt, 0.3, 1.1))
    for r, al in ((50, 0.20), (25, 0.35)):
        c.arc(ex, ey, r * scale * 2.4 if stage == 2 else r * scale, 0, 2 * math.pi)
        c.set_source_rgba(*RED, al * q); c.fill()
    rr = 50 * scale * (2.4 if stage == 2 else 1.0)
    c.arc(ex, ey, rr, 0, 2 * math.pi); c.set_source_rgba(*RED, 0.9 * q); c.set_line_width(3); c.stroke()
    if labels:
        _t(c, "DANGER ZONE", ex + rr + 20, ey - 30, 40, (*RED, q), align="l")
        _b(c, "~25-50 LIGHT YEARS", ex + rr + 20, ey + 20, 32, (*WHITE, q), align="l")
    if stage == 3:
        bx = ex + 550 * scale
        q2 = ease_out(prog(lt, 0.8, 1.6))
        c.save(); c.set_dash([8, 12]); c.set_source_rgba(*WHITE, 0.5 * q2); c.set_line_width(3)
        c.move_to(ex + 30, ey + 120); c.line_to(bx, ey + 120); c.stroke(); c.restore()
        _star(c, bx, ey, 16, BETEL, q2)
        if labels:
            _t(c, "BETELGEUSE", bx, ey - 70, 40, (*BETEL, q2), align="r")
            _t(c, "~550 LIGHT YEARS", (ex + bx) / 2, ey + 175, 46, (*GOLD, q2))
            q3 = ease_out(prog(lt, 1.8, 2.6))
            _t(c, "MORE THAN 10x FARTHER", W / 2, H * 0.12, 52, (*GREEN, q3))


# ------------------------------------------------------------------ bg_history
EVENTS = [("1006", "BRIGHTER THAN VENUS", GOLD), ("1054", "SEEN BY DAY FOR 23 DAYS", ORANGE),
          ("1572", "TYCHO'S STAR", CYAN), ("1604", "KEPLER'S STAR", LILAC), ("1987", "SN 1987A, NEXT-DOOR GALAXY", PINK)]


def bg_history(c, lt, dur, key="k1000", labels=True, upto=5):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    x0, x1, y = W * 0.08, W * 0.92, H * 0.48
    if upto == 0:
        # a scroll with the "guest star" idea
        _rrect(c, W * 0.28, H * 0.16, W * 0.44, H * 0.50, 30); c.set_source_rgba(0.93, 0.86, 0.68, 0.92 * a); c.fill()
        _star(c, W * 0.5, H * 0.34, 12, (1, 1, 0.9), a * (0.6 + 0.4 * math.sin(lt * 3)))
        if labels:
            _t(c, "GUEST STARS", W * 0.5, H * 0.52, 58, (0.30, 0.16, 0.08, a))
            _b(c, "A NEW STAR APPEARS, THEN LEAVES", W * 0.5, H * 0.59, 32, (0.30, 0.16, 0.08, a))
        return
    c.set_source_rgba(*WHITE, 0.5 * a); c.set_line_width(4); c.move_to(x0, y); c.line_to(x1, y); c.stroke()
    yr0, yr1 = 1000, 2000
    for yr in (1000, 1250, 1500, 1750, 2000):
        x = lerp(x0, x1, (yr - yr0) / (yr1 - yr0))
        c.move_to(x, y - 10); c.line_to(x, y + 10); c.stroke()
        _b(c, str(yr), x, y + 50, 26, (*GREY, a))
    for i, (yr, lab, col) in enumerate(EVENTS[:upto]):
        q = a if i < upto - 1 else ease_out(prog(lt, 0.4, 1.2))
        x = lerp(x0, x1, (int(yr) - yr0) / (yr1 - yr0))
        up = i % 2 == 0
        ty = (y - 300 if i == 4 else y - 170) if up else y + 150
        c.set_source_rgba(*col, q); c.set_line_width(3); c.move_to(x, y); c.line_to(x, ty + (40 if up else -60)); c.stroke()
        _star(c, x, y, 10, col, q)
        if labels:
            al = "l" if x < W * 0.6 else "r"
            _t(c, yr, x, ty, 48, (*col, q), align=al)
            _b(c, lab, x, ty + 42, 28, (*WHITE, q), align=al)
    if upto >= 4:
        xa = lerp(x0, x1, (1604 - yr0) / (yr1 - yr0)); xb = lerp(x0, x1, (2000 - yr0) / (yr1 - yr0))
        q = ease_out(prog(lt, 1.0, 1.8))
        c.set_source_rgba(*PINK, 0.25 * q); c.rectangle(xa + 12, y - 8, xb - xa - 12, 16); c.fill()
        if labels: _t(c, "400+ YEARS: NONE IN OUR GALAXY SEEN BY EYE", W / 2, y + 290, 40, (*PINK, q))


# ------------------------------------------------------------------ bg_dim
def bg_dim(c, lt, dur, key="million", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    gx0, gx1, gy0, gy1 = W * 0.10, W * 0.62, H * 0.16, H * 0.68
    c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3)
    c.move_to(gx0, gy0); c.line_to(gx0, gy1); c.line_to(gx1, gy1); c.stroke()
    if labels:
        _b(c, "BRIGHTNESS", gx0, gy0 - 22, 28, (*WHITE, a), align="l")
        for lab, fx in (("SEP 2019", 0.05), ("FEB 2020", 0.52), ("MAY 2020", 0.95)):
            _b(c, lab, lerp(gx0, gx1, fx), gy1 + 44, 26, (*GREY, a))

    def val(u):  # 1 = normal, dips to ~0.4 in mid-Feb 2020
        return 1.0 - 0.6 * math.exp(-((u - 0.52) / 0.16) ** 2)
    end = ease(prog(lt, 0.4, max(2.0, dur * 0.6))) * (0.55 if stage == 0 else 1.0)
    if stage == 1: end = 0.55 + 0.45 * ease(prog(lt, 0.3, max(2.0, dur * 0.6)))
    c.set_source_rgba(*BETEL, a); c.set_line_width(6); c.set_line_join(1)
    N = 80
    for i in range(int(N * end) + 1):
        u = i / N
        x = lerp(gx0, gx1, u); yv = lerp(gy1, gy0 + 20, val(u))
        (c.move_to if i == 0 else c.line_to)(x, yv)
    c.stroke()
    q = ease_out(prog(lt, 1.6, 2.4))
    if stage == 0 and labels:
        _t(c, "LESS THAN HALF", gx1 + 40, H * 0.36, 50, (*PINK, q), align="l")
        _b(c, "ITS USUAL BRIGHTNESS", gx1 + 40, H * 0.43, 34, (*WHITE, q), align="l")
    if stage == 1:
        sx, sy = W * 0.82, H * 0.40
        _star(c, sx, sy, 70, BETEL, a)
        # a dust cloud drifting in front of the lower half
        for k in range(18):
            rr = random.Random(k)
            dx = rr.uniform(-110, 60) + 12 * math.sin(lt + k); dy = rr.uniform(10, 120)
            c.arc(sx + dx, sy + dy, rr.uniform(34, 64), 0, 2 * math.pi); c.set_source_rgba(0.30, 0.22, 0.20, 0.45 * a); c.fill()
        if labels:
            _t(c, "A DUST CLOUD", sx, sy - 170, 44, (*WHITE, q))
            _b(c, "BACK BY SPRING 2020", sx, sy + 240, 32, (*GREEN, q))


# ------------------------------------------------------------------ bg_elements
ELEMS = [("O", "OXYGEN", CYAN), ("C", "CARBON", GREY), ("Si", "SILICON", LILAC), ("Ca", "CALCIUM", WHITE),
         ("Fe", "IRON", ORANGE)]


def bg_elements(c, lt, dur, key="payoff", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.7))
    cx, cy = W * 0.22, H * 0.40
    _glow(c, cx, cy, 160, (1, 0.9, 0.75), 0.7 * a)
    n = len(ELEMS)
    for i, (sym, nm, col) in enumerate(ELEMS):
        ang = -0.9 + i * 0.45
        if stage == 0:
            f = ease_out(prog(lt, 0.2 + 0.25 * i, 1.6 + 0.25 * i))
            x = cx + f * W * 0.42 * math.cos(ang); y = cy + f * H * 0.42 * math.sin(ang) * 0.75
        else:
            tx, ty = W * 0.76, H * (0.16 + 0.12 * i)
            f = ease(prog(lt, 0.4 + 0.2 * i, 1.8 + 0.2 * i))
            sx0 = cx + W * 0.42 * math.cos(ang); sy0 = cy + H * 0.42 * math.sin(ang) * 0.75
            x = lerp(sx0, tx - 120, f); y = lerp(sy0, ty, f)
        c.arc(x, y, 44, 0, 2 * math.pi); c.set_source_rgba(*col, 0.9 * a); c.fill()
        _t(c, sym, x, y + 14, 38, (0.05, 0.06, 0.12, a))
        if labels and stage == 0: _b(c, nm, x + 60, y + 10, 28, (*WHITE, a), align="l")
    if stage == 1:
        q = ease_out(prog(lt, 1.6, 2.6))
        px, foot = W * 0.88, H * 0.74
        hh = H * 0.56
        c.set_source_rgba(*WHITE, q); c.arc(px, foot - hh + 40, 40, 0, 2 * math.pi); c.fill()
        c.set_line_width(30); c.set_line_cap(1)
        c.move_to(px, foot - hh + 90); c.line_to(px, foot - hh * 0.45); c.stroke()
        c.move_to(px, foot - hh * 0.45); c.line_to(px - 45, foot); c.move_to(px, foot - hh * 0.45); c.line_to(px + 45, foot); c.stroke()
        c.move_to(px, foot - hh + 110); c.line_to(px - 80, foot - hh * 0.55); c.move_to(px, foot - hh + 110); c.line_to(px + 80, foot - hh * 0.55); c.stroke()
        if labels:
            use = {"O": "THE AIR YOU BREATHE", "C": "EVERY CELL", "Si": "ROCKY PLANETS", "Ca": "BONES", "Fe": "BLOOD"}
            for i, (sym, nm, col) in enumerate(ELEMS):
                _b(c, use[sym], W * 0.76 - 190, H * (0.16 + 0.12 * i) + 10, 30, (*col, q), align="r")
            _t(c, "MADE IN STARS", W * 0.40, H * 0.72, 54, (*GOLD, q))


# ------------------------------------------------------------------ bg_recap
RECAP = [("A GIANT STAR NEAR THE END OF ITS LIFE", BETEL), ("NEUTRINOS FIRST, THEN A HALF-MOON STAR", CYAN),
         ("TOO FAR TO HURT US. ITS LIGHT IS CENTURIES OLD", GREEN), ("ITS ATOMS BUILD NEW WORLDS", GOLD)]


def bg_recap(c, lt, dur, key="payoff", labels=True, upto=4):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3 + 0.8 * (i - max(0, upto - 2)), 0.9 + 0.8 * (i - max(0, upto - 2))))
        y = H * 0.16 + i * H * 0.15
        _rrect(c, W * 0.08, y - 50, W * 0.84, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.08 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.08 + 60, y + 12, 36, (0.05, 0.06, 0.12, qi))
        _t(c, txt, W * 0.08 + 120, y + 14, 42, (*WHITE, qi), align="l")


VIZ = {"bg_orion": bg_orion, "bg_light": bg_light, "bg_size": bg_size, "bg_core": bg_core, "bg_neutrino": bg_neutrino,
       "bg_bright": bg_bright, "bg_day": bg_day, "bg_safe": bg_safe, "bg_history": bg_history, "bg_dim": bg_dim,
       "bg_elements": bg_elements, "bg_recap": bg_recap}
