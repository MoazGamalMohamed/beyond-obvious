# -*- coding: utf-8 -*-
"""Falling-coin visuals drawn in cairo (used by topics/bo_coin.py via viz=..., options in vopt={...}).

  tower      - a skyscraper (about 380 m to the roof) with a coin falling beside it and a speed read-out.
               vopt mode="vacuum" (no air: speeds up the whole way) | "air" (levels off at about 40 km/h).
  vacfall    - free fall with no air: v = sqrt(2 g h) worked for h = 380 m (lf_math), about 86 m/s = 310 km/h.
  forces     - the coin with its weight (fixed) and the push of the air (grows with speed) until they balance.
  dragtex    - terminal velocity v_t = sqrt(2 m g / (rho C_d A)) worked for a US cent (lf_math), about 40 km/h.
  speedcurve - speed against distance fallen: no air (keeps climbing) vs with air (flat after about 15 m).
               vopt upto=1: the no-air curve only.
  tumble     - the coin flips and flutters like a leaf; an edge-first coin would be faster but can't stay edge-on.
  energy     - energy on arrival: about 9 J with no air vs about 0.15 J with air, each with an everyday comparison.
  moonfeather- Apollo 15 (1971): a hammer and a feather dropped on the Moon land together (no air).
  terminals  - top falling speeds in air: big raindrop, coin, large hailstone, skydiver.
  cubes      - the square-cube rule: double the size, 4 x the area the air pushes on, 8 x the weight.
  haldane    - J. B. S. Haldane (1926): small animals survive falls that large ones do not (paraphrased).
  hazards    - what makes a falling object dangerous: heavy, compact, pointed. Coin vs a steel bolt; hard hats.
  updraft    - wind rising up a skyscraper's wall can push a light coin onto a ledge.
  coinrecap  - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
RED = (1.00, 0.36, 0.28)
CYAN = (0.45, 0.85, 1.00)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
COPPER = (0.80, 0.47, 0.26)
COPPER_D = (0.55, 0.30, 0.16)
STEEL = (0.70, 0.74, 0.80)

G = 9.81
H_ROOF = 380.0                    # m, Empire State Building roof (rounded)
VT = 11.1                         # m/s, terminal speed of a tumbling US cent (~40 km/h, Bloomfield)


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


def _arrow(c, x0, y0, x1, y1, col, a, lw=8, head=26):
    if a <= 0 or (abs(x1 - x0) < 1 and abs(y1 - y0) < 1): return
    c.set_source_rgba(*col, a); c.set_line_width(lw); c.set_line_cap(1)
    c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
    ang = math.atan2(y1 - y0, x1 - x0)
    c.move_to(x1 + 4 * math.cos(ang), y1 + 4 * math.sin(ang))
    c.line_to(x1 - head * math.cos(ang - 0.45), y1 - head * math.sin(ang - 0.45))
    c.line_to(x1 - head * math.cos(ang + 0.45), y1 - head * math.sin(ang + 0.45)); c.close_path(); c.fill()


def coin(c, x, y, r, a, flip=0.0, rot=0.0):
    """A copper coin of radius r; flip (radians) turns it about a horizontal axis (cos -> squashed ellipse)."""
    if a <= 0: return
    k = math.cos(flip)
    sy = max(abs(k), 0.08)
    c.save(); c.translate(x, y); c.rotate(rot)
    # edge thickness shows when it is turned
    th = r * 0.14 * math.sqrt(max(0.0, 1 - k * k))
    if th > 0.5:
        c.save(); c.translate(0, th * (1 if k >= 0 else -1)); c.scale(1, sy)
        c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*COPPER_D, a); c.fill()
        c.rectangle(-r, -0.0, 2 * r, th * (1 if k >= 0 else -1)); c.fill()
    c.save(); c.scale(1, sy); c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(-r, -r, r, r)
    g.add_color_stop_rgba(0, 0.95, 0.66, 0.42, a); g.add_color_stop_rgba(1, *COPPER, a)
    c.set_source(g); c.fill()
    c.save(); c.scale(1, sy); c.arc(0, 0, r * 0.82, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*COPPER_D, 0.7 * a); c.set_line_width(max(1.5, r * 0.05)); c.stroke()
    if sy > 0.45:     # a simple profile on the face
        c.save(); c.scale(1, sy)
        c.arc(-r * 0.05, -r * 0.08, r * 0.30, 0, 2 * math.pi); c.set_source_rgba(*COPPER_D, 0.55 * a); c.fill()
        c.rectangle(-r * 0.28, r * 0.18, r * 0.5, r * 0.28); c.fill()
        c.restore()
    c.restore()


def _tower(c, x, top, base, w, a):
    """A stepped Art-Deco skyscraper silhouette with lit windows."""
    c.set_source_rgba(0.16, 0.18, 0.26, a)
    steps = [(1.0, 0.62), (0.78, 0.20), (0.56, 0.10), (0.36, 0.05)]
    y = base
    for frac_w, frac_h in steps:
        hh = (base - top) * frac_h
        c.rectangle(x - w * frac_w / 2, y - hh, w * frac_w, hh); y -= hh
    c.fill()
    c.rectangle(x - 6, top - 60, 12, 60 + 4); c.fill()       # mast
    for row in range(int((base - top) * 0.6 / 26)):
        yy = base - 24 - row * 26
        for col in range(5):
            xx = x - w * 0.38 + col * w * 0.19
            on = ((row * 7 + col * 13) % 5) < 2
            c.rectangle(xx, yy, w * 0.08, 12)
            c.set_source_rgba(*(GOLD if on else (0.24, 0.27, 0.36)), (0.75 if on else 0.9) * a); c.fill()


# ------------------------------------------------------------------ physics helpers
def v_air(h):
    """speed (m/s) after falling h metres with quadratic drag, terminal speed VT."""
    return VT * math.sqrt(max(0.0, 1 - math.exp(-2 * G * h / (VT * VT))))


def v_vac(h):
    return math.sqrt(2 * G * max(h, 0.0))


def h_air_at(t):
    """distance fallen after t seconds with quadratic drag (closed form)."""
    return VT * VT / G * math.log(math.cosh(G * t / VT))


# ------------------------------------------------------------------ tower
def tower(c, lt, dur, key="cold", labels=True, mode="air", shift=0):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    base, top = H * 0.86, H * 0.12
    tx, tw = W * 0.36 + shift, 260
    _tower(c, tx, top, base, tw, a)
    c.set_source_rgba(0.10, 0.11, 0.16, a); c.rectangle(0, base, W, H - base); c.fill()
    # coin falls: real time scaled so the fall fits the beat
    T = max(dur - 1.0, 3.0)
    f = clamp((lt - 0.6) / T)
    if mode == "vacuum":
        tf = math.sqrt(2 * H_ROOF / G); t = f * tf; h = 0.5 * G * t * t; v = v_vac(h)
    else:
        tf = 36.0; t = f * tf; h = min(h_air_at(t), H_ROOF); v = v_air(h)
    y = lerp(top, base - 16, h / H_ROOF)
    cx = tx + tw / 2 + 70
    coin(c, cx, y, 28, a, flip=(lt * 9 if mode == "air" else 0.3), rot=0.0)
    if labels:
        _t(c, "ABOUT 380 M", tx - tw / 2 - 30, top + 40, 40, (*sc.INK, a), align="r")
        _b(c, "TO THE ROOF", tx - tw / 2 - 30, top + 84, 28, (*sc.SUB, a), align="r")
        col = RED if mode == "vacuum" else CYAN
        _t(c, "NO AIR" if mode == "vacuum" else "WITH AIR", W * 0.70, H * 0.22, 46, (*col, a))
        _t(c, "%d KM/H" % int(round(v * 3.6)), W * 0.70, H * 0.42, 120, (*col, a))
        _b(c, "FALLEN: %d M" % int(round(h)), W * 0.70, H * 0.52, 34, (*sc.SUB, a))
        if mode == "air" and h > 20:
            q = ease_out(prog(h, 20, 40))
            _b(c, "TOP SPEED REACHED", W * 0.70, H * 0.60, 32, (*GOLD, q * a))


# ------------------------------------------------------------------ vacfall
def vacfall(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$v=\sqrt{2\,g\,h}$", 0.30, acc, 76),
            (r"$g\approx 9.8\ \mathrm{m/s^2},\quad h\approx 380\ \mathrm{m}$", 0.48, sc.INK, 40),
            (r"$v\approx\sqrt{2\times 9.8\times 380}\ \mathrm{m/s}\approx 86\ \mathrm{m/s}\approx 310\ \mathrm{km/h}$", 0.61, GOLD, 40))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.1 * k, 0.9 + 1.1 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "A FALL WITH NO AIR", W / 2, H * 0.13, 44, (*sc.INK, a))
        q = ease_out(prog(lt, 3.6, 4.2))
        _math(c, r"$v$: speed at the bottom   $g$: pull of gravity   $h$: height fallen", W / 2, H * 0.76, 28, sc.SUB, q)


# ------------------------------------------------------------------ forces
def forces(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.38, H * 0.46
    s = ease(prog(lt, 0.6, max(dur * 0.7, 2.5)))           # speed as a fraction of the top speed
    coin(c, cx, cy, 90, a, flip=1.05)
    wlen = 230
    _arrow(c, cx, cy + 40, cx, cy + 40 + wlen, RED, a, lw=12, head=34)
    dl = wlen * s * s                                         # drag grows with speed squared
    _arrow(c, cx, cy - 40, cx, cy - 40 - dl, CYAN, a * (1 if dl > 4 else 0), lw=12, head=34)
    # streaks of air rushing past
    for k in range(7):
        xx = cx - 200 + k * 66
        ph = (lt * (1.5 + 5 * s) + k * 0.37) % 1.0
        yy = lerp(cy + 260, cy - 300, ph)
        c.set_source_rgba(*CYAN, 0.25 * a * s); c.set_line_width(3)
        c.move_to(xx, yy); c.line_to(xx, yy - 40 - 80 * s); c.stroke()
    if labels:
        _t(c, "WEIGHT", cx + 40, cy + 40 + wlen - 10, 40, (*RED, a), align="l")
        if dl > 30: _t(c, "AIR PUSHING BACK", cx + 40, cy - 40 - dl + 30, 40, (*CYAN, a), align="l")
        _t(c, "SPEED", W * 0.74, H * 0.26, 40, (*sc.SUB, a))
        _t(c, "%d KM/H" % int(round(40 * s)), W * 0.74, H * 0.40, 110, (*sc.INK, a))
        q = ease_out(prog(s, 0.97, 1.0))
        _t(c, "BALANCED", W * 0.74, H * 0.52, 54, (*GOLD, q * a))
        _b(c, "NO MORE SPEEDING UP: TERMINAL VELOCITY", W * 0.74, H * 0.59, 28, (*GOLD, q * a))


# ------------------------------------------------------------------ dragtex
def dragtex(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = ((r"$v_t=\sqrt{\dfrac{2\,m\,g}{\rho\,C_d\,A}}$", 0.30, acc, 70),
            (r"$m=2.5\ \mathrm{g},\quad A\approx 2.8\ \mathrm{cm^2},\quad \rho\approx 1.2\ \mathrm{kg/m^3},\quad C_d\approx 1.2$", 0.50, sc.INK, 36),
            (r"$v_t\approx 11\ \mathrm{m/s}\approx 40\ \mathrm{km/h}$", 0.62, GOLD, 46))
    for k, (tex, fy, col, fs) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 1.1 * k, 0.9 + 1.1 * k))
        _math(c, tex, W / 2, H * fy, fs, col, q)
    if labels:
        _t(c, "TOP SPEED OF A FALLING US CENT", W / 2, H * 0.12, 42, (*sc.INK, a))
        q = ease_out(prog(lt, 3.6, 4.2))
        _math(c, r"$v_t$: terminal velocity   $m$: mass   $\rho$: air density   $C_d$: shape factor   $A$: area facing the air",
              W / 2, H * 0.75, 26, sc.SUB, q)


# ------------------------------------------------------------------ speedcurve
def speedcurve(c, lt, dur, key="week", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, y1 = W * 0.14, W * 0.86, H * 0.80, H * 0.20
    hmax, vmax = 380.0, 320.0
    c.set_source_rgba(*GREY, a); c.set_line_width(3)
    c.move_to(x0, y1); c.line_to(x0, y0); c.line_to(x1, y0); c.stroke()
    if labels:
        _t(c, "SPEED AS IT FALLS (KM/H)", W / 2, H * 0.12, 42, (*sc.INK, a))
        for v in (0, 100, 200, 300):
            yy = lerp(y0, y1, v / vmax)
            _b(c, str(v), x0 - 18, yy + 10, 26, (*sc.SUB, a), align="r")
        for hh in (0, 100, 200, 300, 380):
            xx = lerp(x0, x1, hh / hmax)
            _b(c, "%d M" % hh, xx, y0 + 40, 26, (*sc.SUB, a))
        _b(c, "DISTANCE FALLEN", W / 2, y0 + 80, 26, (*sc.SUB, a))
    q = ease(prog(lt, 0.4, 2.6))
    for which, col, fn in (("vac", RED, v_vac), ("air", CYAN, v_air)):
        if which == "air" and upto == 1: continue
        qq = q if which == "vac" else ease(prog(lt, 1.6, 3.4))
        if qq <= 0: continue
        c.new_path()
        n = 120
        for i in range(n + 1):
            hh = hmax * (i / n) ** 2 * qq if which == "air" else hmax * (i / n) * qq
            xx = lerp(x0, x1, hh / hmax); yy = lerp(y0, y1, fn(hh) * 3.6 / vmax)
            (c.line_to if i else c.move_to)(xx, yy)
        c.set_source_rgba(*col, a); c.set_line_width(7); c.stroke()
        if labels:
            hh = hmax * qq
            xx = lerp(x0, x1, hh / hmax); yy = lerp(y0, y1, fn(hh) * 3.6 / vmax)
            txt = "NO AIR: ABOUT 310 KM/H" if which == "vac" else "WITH AIR: ABOUT 40 KM/H"
            _t(c, txt, min(xx, x1 - 20), yy - 26, 34, (*col, a * clamp(qq * 3)), align="r")
    if labels and upto != 1:
        qq = ease_out(prog(lt, 3.4, 4.0))
        xx = lerp(x0, x1, 15 / hmax)
        c.set_source_rgba(*GOLD, 0.8 * qq * a); c.set_line_width(2); c.set_dash([8, 8])
        c.move_to(xx, y0); c.line_to(xx, lerp(y0, y1, 0.20)); c.stroke(); c.set_dash([])
        _b(c, "FLAT AFTER ABOUT 15 M", lerp(x0, x1, 0.30), lerp(y0, y1, 0.19), 28, (*GOLD, qq * a), align="l")


# ------------------------------------------------------------------ tumble
def tumble(c, lt, dur, key="year", labels=True, edge=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    # fluttering coin: zigzag path down the left half
    cx0 = W * 0.30
    path = []
    for i in range(60):
        tt = i / 59.0
        path.append((cx0 + 170 * math.sin(tt * 3.0 * math.pi), lerp(H * 0.10, H * 0.82, tt)))
    c.new_path()
    for i, (x, y) in enumerate(path):
        (c.line_to if i else c.move_to)(x, y)
    c.set_source_rgba(*CYAN, 0.25 * a); c.set_line_width(3); c.set_dash([10, 12]); c.stroke(); c.set_dash([])
    f = (lt / max(dur, 4.0) * 1.6) % 1.0
    i = int(f * 59)
    x, y = path[i]
    coin(c, x, y, 46, a, flip=lt * 5.5, rot=0.4 * math.sin(lt * 2))
    if labels:
        _t(c, "FLIPS AND FLUTTERS", cx0, H * 0.92 - 70, 40, (*CYAN, a))
    if edge:
        q = ease_out(prog(lt, 0.8, 1.4))
        ex = W * 0.70
        ey = lerp(H * 0.14, H * 0.70, (lt * 0.5) % 1.0)
        coin(c, ex, ey, 46, q * a, flip=math.pi / 2 - 0.05)
        _arrow(c, ex, ey + 30, ex, ey + 130, ORANGE, q * a, lw=6, head=20)
        if labels:
            _t(c, "EDGE FIRST: ROUGHLY 3 TIMES FASTER", ex, H * 0.80, 34, (*ORANGE, q * a))
            q2 = ease_out(prog(lt, 2.2, 2.8))
            _b(c, "BUT IT CAN'T STAY EDGE-ON: IT FLIPS", ex, H * 0.86, 28, (*GOLD, q2 * a))


# ------------------------------------------------------------------ energy
def energy(c, lt, dur, key="year", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "ENERGY WHEN IT ARRIVES", W / 2, H * 0.12, 44, (*sc.INK, a))
    rows = (("NO AIR", 9.3, RED, "ABOUT 9 J", "LIKE A 1 KG BAG OF SUGAR DROPPED FROM 1 M"),
            ("WITH AIR", 0.15, CYAN, "ABOUT 0.15 J", "LIKE AN APPLE DROPPED FROM 15 CM"))
    x0, x1 = W * 0.22, W * 0.86
    for j, (lab, e, col, num, cmp_) in enumerate(rows):
        y = H * (0.30 + 0.26 * j)
        q = ease(prog(lt, 0.4 + 1.0 * j, 1.4 + 1.0 * j))
        if q <= 0: continue
        bw = max((x1 - x0) * e / 9.3 * q, 10)
        _rrect(c, x0, y, bw, 80, 14); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels:
            _t(c, lab, x0 - 24, y + 56, 40, (*col, q * a), align="r")
            _t(c, num, x0 + bw + 24 if e < 1 else x0 + 24, y + 56, 44, (*(sc.INK if e < 1 else (0.08, 0.06, 0.1)), q * a), align="l")
            _b(c, cmp_, x0, y + 130, 30, (*sc.SUB, q * a), align="l")


# ------------------------------------------------------------------ moonfeather
def moonfeather(c, lt, dur, key="hour", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    c.set_source_rgba(0.55, 0.56, 0.60, a); c.rectangle(0, H * 0.78, W, H * 0.22); c.fill()
    for k in range(9):        # craters
        x = (k * 263) % W; c.save(); c.translate(x + 60, H * 0.84 + (k % 3) * 30); c.scale(1, 0.3)
        c.arc(0, 0, 40 + (k % 4) * 15, 0, 2 * math.pi); c.restore(); c.set_source_rgba(0.42, 0.43, 0.47, a); c.fill()
    # Earth in the black sky
    sc.earth(c, W * 0.82, H * 0.20, 70, lt)
    fall = clamp((lt % 4.0 - 0.6) / 1.4)
    y = lerp(H * 0.30, H * 0.76, fall * fall)
    # hammer
    hx = W * 0.40
    c.set_source_rgba(0.45, 0.30, 0.18, a); c.rectangle(hx - 8, y - 110, 16, 110); c.fill()
    c.set_source_rgba(*STEEL, a); c.rectangle(hx - 44, y - 130, 88, 34); c.fill()
    # feather
    fx = W * 0.58
    c.save(); c.translate(fx, y - 60); c.rotate(-0.3)
    c.move_to(0, 60); c.curve_to(-30, 10, -18, -50, 0, -70); c.curve_to(18, -50, 30, 10, 0, 60)
    c.set_source_rgba(*WHITE, a); c.fill()
    c.set_source_rgba(0.6, 0.6, 0.65, a); c.set_line_width(3); c.move_to(0, 70); c.line_to(0, -66); c.stroke()
    c.restore()
    if labels:
        _t(c, "APOLLO 15, THE MOON, 1971", W / 2, H * 0.12, 44, (*sc.INK, a))
        q = ease_out(prog(fall, 0.95, 1.0))
        _t(c, "SAME TIME", W / 2, H * 0.46, 64, (*GOLD, q * a))


# ------------------------------------------------------------------ terminals
TERM = [("BIG RAINDROP", 30, CYAN), ("A COIN", 40, COPPER), ("LARGE HAILSTONE", 100, WHITE), ("SKYDIVER", 200, ORANGE)]


def terminals(c, lt, dur, key="k1000", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = TERM[:upto] if upto else TERM
    if labels: _t(c, "TOP FALLING SPEED IN AIR (KM/H, ROUGH)", W / 2, H * 0.12, 42, (*sc.INK, a))
    x0, x1 = W * 0.30, W * 0.86
    for j, (lab, v, col) in enumerate(rows):
        y = H * (0.22 + 0.15 * j)
        q = ease(prog(lt, 0.3 + 0.5 * j, 1.1 + 0.5 * j)) if (upto is None or j == len(rows) - 1) else 1.0
        if q <= 0: continue
        bw = (x1 - x0) * v / 200.0 * q
        _rrect(c, x0, y, max(bw, 10), 70, 12); c.set_source_rgba(*col, 0.9 * a); c.fill()
        if labels:
            _t(c, lab, x0 - 24, y + 50, 38, (*sc.INK, q * a), align="r")
            txt = ("%d+" % v) if lab == "LARGE HAILSTONE" else ("ABOUT %d" % v)
            _t(c, txt, x0 + max(bw, 10) + 20, y + 50, 38, (*col, q * a), align="l")


# ------------------------------------------------------------------ cubes
def cubes(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "MAKE IT BIGGER", W / 2, H * 0.12, 44, (*sc.INK, a))
    base = H * 0.62
    for j, n in enumerate((1, 2, 3)):
        q = ease_out(prog(lt, 0.3 + 0.8 * j, 1.0 + 0.8 * j))
        if q <= 0: continue
        s = 70 * n
        x = W * (0.20 + 0.28 * j)
        d = s * 0.35
        # front face, top, side
        c.rectangle(x - s / 2, base - s, s, s); c.set_source_rgba(*COPPER, q * a); c.fill()
        c.move_to(x - s / 2, base - s); c.line_to(x - s / 2 + d, base - s - d); c.line_to(x + s / 2 + d, base - s - d)
        c.line_to(x + s / 2, base - s); c.close_path(); c.set_source_rgba(0.93, 0.62, 0.40, q * a); c.fill()
        c.move_to(x + s / 2, base - s); c.line_to(x + s / 2 + d, base - s - d); c.line_to(x + s / 2 + d, base - d)
        c.line_to(x + s / 2, base); c.close_path(); c.set_source_rgba(*COPPER_D, q * a); c.fill()
        if labels:
            _t(c, "SIZE x%d" % n, x, base + 60, 40, (*sc.INK, q * a))
            _t(c, "AIR GRIP x%d" % (n * n), x, base + 112, 36, (*CYAN, q * a))
            _t(c, "WEIGHT x%d" % (n ** 3), x, base + 160, 36, (*RED, q * a))
    if labels:
        q = ease_out(prog(lt, 3.2, 3.8))
        _b(c, "WEIGHT GROWS FASTER THAN THE AREA THE AIR PUSHES ON", W / 2, H * 0.94 - 60, 30, (*GOLD, q * a))


# ------------------------------------------------------------------ haldane
def haldane(c, lt, dur, key="k1000", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    _rrect(c, W * 0.20, H * 0.18, W * 0.60, H * 0.56, 30); c.set_source_rgba(0.96, 0.93, 0.85, 0.95 * a); c.fill()
    ink = (0.15, 0.12, 0.10)
    if labels:
        _t(c, "J. B. S. HALDANE, 1926", W / 2, H * 0.28, 44, (*ink, a))
        _b(c, "\"On Being the Right Size\"", W / 2, H * 0.35, 34, (*ink, 0.8 * a))
        rows = ("Drop a mouse down a deep mine shaft:", "it lands with a slight shock and walks away.",
                "A much bigger animal would not.")
        for k, s in enumerate(rows):
            q = ease_out(prog(lt, 0.6 + 0.8 * k, 1.2 + 0.8 * k))
            _b(c, s, W / 2, H * (0.47 + 0.07 * k), 36, (*ink, q * a))
        q = ease_out(prog(lt, 3.2, 3.8))
        _b(c, "(paraphrased)", W / 2, H * 0.70, 24, (*ink, 0.6 * q * a))


# ------------------------------------------------------------------ hazards
def _bolt(c, x, y, s, a):
    c.set_source_rgba(*STEEL, a)
    c.rectangle(x - 16 * s, y - 70 * s, 32 * s, 120 * s); c.fill()
    c.move_to(x - 40 * s, y - 70 * s)
    for k in range(6):
        ang = math.pi / 3 * k
        c.line_to(x + 40 * s * math.cos(ang), y - 90 * s + 22 * s * math.sin(ang))
    c.close_path(); c.set_source_rgba(0.55, 0.58, 0.64, a); c.fill()
    c.set_source_rgba(0.45, 0.48, 0.54, a); c.set_line_width(3)
    for k in range(7):
        c.move_to(x - 16 * s, y - 40 * s + k * 13 * s); c.line_to(x + 16 * s, y - 34 * s + k * 13 * s); c.stroke()


def _hardhat(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.arc(0, 0, 90, math.pi, 2 * math.pi); c.close_path(); c.set_source_rgba(*GOLD, a); c.fill()
    _rrect(c, -130, -6, 260, 26, 12); c.fill()
    c.set_source_rgba(0.85, 0.62, 0.15, a); c.rectangle(-12, -88, 24, 84); c.fill()
    c.restore()


def hazards(c, lt, dur, key="million", labels=True, hat=False):
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT MAKES A FALLING THING DANGEROUS", W / 2, H * 0.12, 42, (*sc.INK, a))
    rows = (("HEAVY", False, True), ("COMPACT", False, True), ("POINTED", False, True))
    coin(c, W * 0.58, H * 0.26, 46, a, flip=0.2)
    _bolt(c, W * 0.78, H * 0.30, 0.9, a)
    if labels:
        _b(c, "COIN", W * 0.58, H * 0.38, 28, (*sc.SUB, a)); _b(c, "STEEL BOLT", W * 0.78, H * 0.38, 28, (*sc.SUB, a))
    for k, (lab, coin_ok, bolt_ok) in enumerate(rows):
        q = ease_out(prog(lt, 0.5 + 0.7 * k, 1.1 + 0.7 * k))
        y = H * (0.50 + 0.11 * k)
        if labels: _t(c, lab, W * 0.44, y + 14, 40, (*sc.INK, q * a), align="r")
        for xx, yes in ((W * 0.58, coin_ok), (W * 0.78, bolt_ok)):
            col = RED if yes else GREEN
            _rrect(c, xx - 56, y - 26, 112, 52, 26); c.set_source_rgba(*col, q * a); c.fill()
            _t(c, "YES" if yes else "NO", xx, y + 14, 34, (0.08, 0.06, 0.1, q * a))
    if hat:
        q = ease_out(prog(lt, 2.8, 3.4))
        _hardhat(c, W * 0.14, H * 0.30, 0.8, q * a)
        if labels: _t(c, "WHY BUILDING SITES", W * 0.14, H * 0.38, 32, (*GOLD, q * a)); _t(c, "NEED HARD HATS", W * 0.14, H * 0.42, 32, (*GOLD, q * a))


# ------------------------------------------------------------------ updraft
def updraft(c, lt, dur, key="million", labels=True):
    a = ease_out(prog(lt, 0.0, 0.5))
    base, top = H * 0.88, H * 0.10
    tx, tw = W * 0.40, 300
    _tower(c, tx, top, base, tw, a)
    for k in range(6):
        ph = (lt * 0.6 + k / 6.0) % 1.0
        x = tx + tw / 2 + 40 + 30 * math.sin(k)
        y = lerp(base - 40, top + 160, ph)
        _arrow(c, x + 60, y + 60, x + 20, y - 40, CYAN, 0.55 * a * math.sin(math.pi * ph), lw=5, head=18)
    # coin drifting up and onto a ledge
    f = clamp(lt / max(dur - 1.0, 3.0))
    lx, ly = tx + tw * 0.39 + 10, top + (base - top) * 0.38 - 16
    x = lerp(tx + tw / 2 + 200, lx + 30, ease(f)); y = lerp(top + 260, ly, ease(f)) - 40 * math.sin(math.pi * f)
    coin(c, x, y, 26, a, flip=lt * 4 * (1 - f) + 1.4 * f)
    if labels:
        _t(c, "WIND RUNS UP THE WALL", W * 0.76, H * 0.32, 42, (*CYAN, a))
        q = ease_out(prog(f, 0.85, 1.0))
        _b(c, "A LIGHT COIN CAN END UP ON A LEDGE", W * 0.76, H * 0.40, 30, (*GOLD, q * a))


# ------------------------------------------------------------------ recap
RECROWS = (("NO AIR: ABOUT 310 KM/H", "a fall from the top of a skyscraper, in a vacuum"),
           ("AIR PUSHES BACK", "harder the faster you go, until it balances your weight"),
           ("A COIN TOPS OUT AT ABOUT 40 KM/H", "after only about 15 m, then it flutters"),
           ("IT STINGS, IT DOESN'T KILL", "light, flat and tumbling: about the energy of a flick"))


def crecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = RECROWS[:upto] if upto else RECROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _t(c, "THE COIN FROM THE SKYSCRAPER", x0, y0 - 30, 40, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i)) if (upto is None or i == len(rows) - 1) else a
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
        _b(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l")


VIZ = {"tower": tower, "vacfall": vacfall, "forces": forces, "dragtex": dragtex, "speedcurve": speedcurve,
       "tumble": tumble, "energy": energy, "moonfeather": moonfeather, "terminals": terminals, "cubes": cubes,
       "haldane": haldane, "hazards": hazards, "updraft": updraft, "coinrecap": crecap}
