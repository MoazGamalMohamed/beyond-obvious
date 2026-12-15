# -*- coding: utf-8 -*-
"""Pan-fire visuals drawn in cairo (used by topics/bo_panfire.py via viz=..., options in vopt={...}).

  panfire   - a pan of oil burning on a stove (side view). vopt cup=True: a cup on a long pole tips water in;
              blast=True: the fireball rises to the ceiling (our own drawing, never real footage).
  temps     - a thermometer from 0 to 450 C: water boils 100, frying about 180, smoke from about 230,
              oil can ignite by itself at roughly 400. vopt upto=N.
  sinks     - a glass of oil with a drop of water sinking through it: water 1.00 kg/L, oil about 0.92 kg/L.
              vopt stage=1 shows the layers only.
  burst     - cross-section of the pan: the water layer under the oil flashes to steam and the bubble blows the
              oil upward as burning droplets. vopt stage=1: the trapped water only.
  expand    - one litre of water -> about 1,700 litres of steam; one cup (0.25 L) -> about 400 L, more than a
              bathtub. vopt upto=1: the litre only.
  surface   - one big drop of oil vs the same oil split into tiny droplets: about 1,000 times the surface.
              vopt stage=1: the single drop.
  triangle  - the fire triangle (heat, fuel, oxygen). vopt more=True: water on oil adds air to the fuel.
  twofires  - water on wood (soaks up heat: about 2.3 million joules per kilo boiled away, fire out) vs water on
              oil (fireball). vopt upto=1 shows the wood fire only.
  leiden    - the Leidenfrost effect: a drop skating on a hot pan on its own thin layer of steam (1756).
              vopt stage=1: the drop only.
  boilover  - an oil tank fire: a hot layer creeps down to the water at the bottom, which flashes and throws the
              oil out of the tank. vopt stage=1: the hot layer creeping down.
  pfrules   - what fire services say: never water / heat off + lid / leave it until cool / get out and call.
              vopt upto=N.
  wetchem   - a wet-chemical (Class K / Class F) extinguisher turning the oil surface into a soapy foam layer.
  pfrecap   - recap rows. vopt upto=N.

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
OIL = (0.93, 0.74, 0.28)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
STEEL = (0.42, 0.45, 0.52)
WHITE = (0.96, 0.97, 1.00)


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


def _flames(c, cx, base, width, height, lt, a, seed=1, n=9):
    """A row of flickering flame tongues standing on y = base."""
    if a <= 0 or height <= 0: return
    rnd = random.Random(seed)
    for k in range(n):
        ph = rnd.uniform(0, 6.28); sp = rnd.uniform(5, 9)
        x = cx - width / 2 + width * (k + 0.5) / n + 6 * math.sin(lt * 3 + ph)
        h = height * (0.55 + 0.45 * abs(math.sin(lt * sp * 0.5 + ph))) * rnd.uniform(0.7, 1.1)
        w = width / n * 1.3
        for col, s, al in ((RED, 1.0, 0.55), (ORANGE, 0.75, 0.75), (GOLD, 0.45, 0.95)):
            c.new_path()
            c.move_to(x - w * s / 2, base)
            c.curve_to(x - w * s / 2, base - h * s * 0.5, x - w * s * 0.1, base - h * s * 0.7, x + 4 * math.sin(lt * 7 + ph), base - h * s)
            c.curve_to(x + w * s * 0.1, base - h * s * 0.7, x + w * s / 2, base - h * s * 0.5, x + w * s / 2, base)
            c.close_path(); c.set_source_rgba(*col, al * a); c.fill()


def _stove(c, cx, y, a):
    """Hob + burner flame, top surface at y."""
    _rrect(c, cx - 420, y, 840, 70, 10); c.set_source_rgba(0.18, 0.19, 0.24, a); c.fill()
    c.set_source_rgba(*GREY, 0.5 * a); c.set_line_width(3); c.move_to(cx - 420, y + 2); c.line_to(cx + 420, y + 2); c.stroke()
    for k in range(7):
        x = cx - 120 + 40 * k
        c.move_to(x - 10, y); c.line_to(x, y - 22); c.line_to(x + 10, y); c.close_path()
        c.set_source_rgba(0.35, 0.55, 1.0, 0.8 * a); c.fill()


def _pan(c, cx, y, a, oil=True, hot=0.0):
    """Pan sitting at y (its base). Returns the oil surface y."""
    w, h = 420, 90
    c.new_path(); c.move_to(cx - w / 2 - 20, y - h); c.line_to(cx - w / 2 + 10, y); c.line_to(cx + w / 2 - 10, y)
    c.line_to(cx + w / 2 + 20, y - h)
    c.set_source_rgba(*STEEL, a); c.set_line_width(14); c.set_line_join(cairo.LINE_JOIN_ROUND); c.stroke()
    _rrect(c, cx + w / 2 + 16, y - h - 6, 300, 22, 10); c.set_source_rgba(0.12, 0.12, 0.14, a); c.fill()   # handle
    if oil:
        top = y - 45
        c.new_path(); c.move_to(cx - w / 2 + 2, top); c.line_to(cx + w / 2 - 2, top); c.line_to(cx + w / 2 - 14, y - 8)
        c.line_to(cx - w / 2 + 14, y - 8); c.close_path()
        col = (lerp(OIL[0], 1.0, hot), lerp(OIL[1], 0.55, hot), lerp(OIL[2], 0.2, hot))
        c.set_source_rgba(*col, 0.92 * a); c.fill()
        return top
    return y - 8


# ------------------------------------------------------------------ panfire
def panfire(c, lt, dur, key="cold", labels=True, cup=False, blast=False):
    c.save(); c.translate(W * 0.46, H * 0.70); c.scale(1.45, 1.45); c.translate(-W * 0.46, -H * 0.66)
    _panfire(c, lt, dur, key, labels, cup, blast)
    c.restore()


def _panfire(c, lt, dur, key, labels, cup, blast):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, sy = W * 0.46, H * 0.70
    # kitchen wall + ceiling line
    c.set_source_rgba(*GREY, 0.25 * a); c.set_line_width(3); c.move_to(0, H * 0.10); c.line_to(W, H * 0.10); c.stroke()
    _stove(c, cx, sy, a)
    top = _pan(c, cx, sy - 24, a, hot=1.0)
    tb = 0.0
    if blast:
        tb = prog(lt, 1.6 if cup else 0.4, (1.6 if cup else 0.4) + 1.6)
    fire_h = 150 + 40 * math.sin(lt * 2)
    _flames(c, cx, top + 4, 400, fire_h * (1 - 0.6 * ease(tb)), lt, a)
    if cup:   # pole + cup tipping in from the left, at a distance
        q = ease(prog(lt, 0.4, 1.4))
        px, py = cx - 250, top - 260
        c.set_source_rgba(0.55, 0.42, 0.30, a); c.set_line_width(12)
        c.move_to(px - 600, py + 60); c.line_to(px, py); c.stroke()
        c.save(); c.translate(px, py); c.rotate(-1.9 * q)
        _rrect(c, -30, -70, 60, 80, 8); c.set_source_rgba(*WHITE, 0.9 * a); c.fill()
        c.restore()
        if 0.7 < q and tb <= 0.05:
            for k in range(10):
                f = ((lt * 2.2 + k / 10) % 1.0)
                c.arc(lerp(px + 40, cx - 60, f), lerp(py + 10, top, f) + 40 * f * f, 9, 0, 2 * math.pi)
                c.set_source_rgba(*WATER, 0.9 * a); c.fill()
        if labels and tb <= 0.05:
            _t(c, "ONE CUP OF WATER", px - 110, py - 80, 44, (*CYAN, a * q))
    if tb > 0:   # fireball: bright core rising to the ceiling, then rolling
        e = ease_out(tb)
        fy = lerp(top, H * 0.24, e)
        r = lerp(60, 420, e)
        _glow(c, cx, fy, r * 1.6, RED, a * 0.8)
        _glow(c, cx, fy, r * 1.1, ORANGE, a)
        _glow(c, cx, fy + r * 0.2, r * 0.7, GOLD, a)
        rnd = random.Random(3)
        for k in range(60):
            ang = rnd.uniform(-math.pi, 0); d = rnd.uniform(0.2, 1.2) * r
            c.arc(cx + math.cos(ang) * d * 1.2, fy + math.sin(ang) * d * 0.8 + r * 0.3, rnd.uniform(4, 10), 0, 2 * math.pi)
            c.set_source_rgba(*GOLD, 0.8 * a * (1 - 0.4 * tb)); c.fill()
        c.set_source_rgba(*ORANGE, 0.35 * a * e); c.rectangle(0, H * 0.10 - 6, W, 12); c.fill()
        if labels:
            _t(c, "CEILING", W * 0.88, H * 0.10 - 18, 30, (*sc.SUB, a * e))
    if labels and not cup and tb <= 0:
        _t(c, "PAN OF OIL ON FIRE", cx, sy + 140, 40, (*sc.INK, a))


# ------------------------------------------------------------------ temps
TROWS = [(100, "WATER BOILS", CYAN), (180, "FRYING", GOLD), (230, "OIL STARTS TO SMOKE", ORANGE),
         (400, "OIL CAN CATCH FIRE BY ITSELF", RED)]


def temps(c, lt, dur, key="hour", labels=True, upto=None):
    rows = TROWS[:upto] if upto else TROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y0, y1 = W * 0.30, H * 0.78, H * 0.14          # 0 C at y0, 450 C at y1
    Y = lambda d: lerp(y0, y1, d / 450.0)
    _rrect(c, x - 26, y1 - 20, 52, y0 - y1 + 40, 26); c.set_source_rgba(0.16, 0.17, 0.24, a); c.fill_preserve()
    c.set_source_rgba(*GREY, a); c.set_line_width(3); c.stroke()
    c.arc(x, y0 + 40, 50, 0, 2 * math.pi); c.set_source_rgba(*RED, a); c.fill()
    top = rows[-1][0]
    lev = lerp(20, top, ease(prog(lt, 0.3, 1.8)))
    c.rectangle(x - 12, Y(lev), 24, y0 + 20 - Y(lev)); c.set_source_rgba(*RED, a); c.fill()
    for d in range(0, 451, 50):
        c.set_source_rgba(*GREY, 0.7 * a); c.set_line_width(2)
        c.move_to(x - 60, Y(d)); c.line_to(x - 32, Y(d)); c.stroke()
        _b(c, "%d°" % d, x - 74, Y(d) + 9, 24, (*sc.SUB, a), align="r")
    for i, (d, lab, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.5 + 0.35 * i, 1.0 + 0.35 * i))
        if q <= 0: continue
        c.set_source_rgba(*col, q * a); c.set_line_width(4)
        c.move_to(x + 34, Y(d)); c.line_to(x + 140, Y(d)); c.stroke()
        c.arc(x + 34, Y(d), 7, 0, 2 * math.pi); c.fill()
        if labels:
            _t(c, ("ABOUT %d°C" if d not in (100,) else "%d°C") % d, x + 160, Y(d) + 14, 44, (*col, q), align="l")
            _b(c, lab, x + 480, Y(d) + 12, 32, (*sc.INK, q), align="l")


# ------------------------------------------------------------------ sinks
def sinks(c, lt, dur, key="week", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, gx0, gx1, gy0, gy1 = W * 0.40, W * 0.40 - 230, W * 0.40 + 230, H * 0.20, H * 0.76
    oil_top = gy0 + 120
    c.rectangle(gx0, oil_top, gx1 - gx0, gy1 - oil_top); c.set_source_rgba(*OIL, 0.75 * a); c.fill()
    q = ease(prog(lt, 0.4, 2.4)) if stage >= 2 else 0.0
    if stage >= 2:
        pool = clamp((q - 0.75) / 0.25, 0, 1)
        if pool > 0:
            c.rectangle(gx0 + 4, gy1 - 50 * pool, gx1 - gx0 - 8, 50 * pool); c.set_source_rgba(*WATER, 0.95 * a); c.fill()
        if q < 1.0:
            dy = lerp(gy0 - 40, gy1 - 30, q)
            c.arc(cx, dy, 34 * (1 - 0.5 * pool), 0, 2 * math.pi); c.set_source_rgba(*WATER, a); c.fill()
            if q > 0.25:
                c.set_source_rgba(*CYAN, 0.6 * a); c.set_line_width(4)
                for k in range(3):
                    c.move_to(cx - 20 + 20 * k, dy - 50); c.line_to(cx - 20 + 20 * k, dy - 90); c.stroke()
    c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(6)
    c.move_to(gx0, gy0); c.line_to(gx0, gy1); c.line_to(gx1, gy1); c.line_to(gx1, gy0); c.stroke()
    if labels:
        x2 = gx1 + 90
        _t(c, "OIL", x2, oil_top + 70, 52, (*OIL, a), align="l")
        _b(c, "ABOUT 0.92 KG PER LITRE", x2, oil_top + 118, 30, (*sc.INK, a), align="l")
        if stage >= 2:
            k = ease_out(prog(lt, 1.6, 2.2))
            _t(c, "WATER", x2, gy1 - 60, 52, (*CYAN, k), align="l")
            _b(c, "1.00 KG PER LITRE: HEAVIER, SO IT SINKS", x2, gy1 - 14, 30, (*sc.INK, k), align="l")


# ------------------------------------------------------------------ burst
def burst(c, lt, dur, key="year", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, by = W * 0.45, H * 0.74
    w = 900
    # pan cross-section
    c.set_source_rgba(*STEEL, a); c.set_line_width(18)
    c.move_to(cx - w / 2, by - 260); c.line_to(cx - w / 2 + 30, by); c.line_to(cx + w / 2 - 30, by); c.line_to(cx + w / 2, by - 260); c.stroke()
    for k in range(9):   # burner below
        x = cx - 200 + 50 * k
        c.move_to(x - 14, by + 60); c.line_to(x, by + 22); c.line_to(x + 14, by + 60); c.close_path()
        c.set_source_rgba(0.35, 0.55, 1.0, 0.8 * a); c.fill()
    oil_top = by - 150
    g = ease(prog(lt, 0.8, 2.6)) if stage >= 2 else 0.0
    # oil body, pushed up in the middle by the steam bubble
    c.new_path(); c.move_to(cx - w / 2 + 22, oil_top)
    x = cx - w / 2 + 22
    while x <= cx + w / 2 - 22:
        d = (x - cx) / 300.0
        c.line_to(x, oil_top - 240 * g * math.exp(-d * d)); x += 8
    c.line_to(cx + w / 2 - 34, by - 10); c.line_to(cx - w / 2 + 34, by - 10); c.close_path()
    c.set_source_rgba(1.0, 0.62, 0.22, 0.9 * a); c.fill()
    # water layer at the bottom, or the growing steam bubble
    if g <= 0.02:
        c.rectangle(cx - 300, by - 46, 600, 36); c.set_source_rgba(*WATER, a); c.fill()
        if labels: _t(c, "TRAPPED WATER", cx, by - 70, 36, (*CYAN, a))
    else:
        r = lerp(40, 230, g)
        c.save(); c.translate(cx, by - 10 - r * 0.9); c.scale(1.3, 1.0)
        c.arc(0, 0, r, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.92, 0.95, 1.0, 0.85 * a); c.fill()
        if labels: _t(c, "STEAM", cx, by - 10 - r * 0.9 + 16, 48, (0.15, 0.25, 0.45, a))
        rnd = random.Random(7)
        for k in range(70):   # oil thrown upward as burning droplets
            ang = rnd.uniform(-2.6, -0.55); sp = rnd.uniform(250, 700)
            tt = g * 1.2
            px = cx + math.cos(ang) * sp * tt
            py = oil_top - 120 * g + math.sin(ang) * sp * tt + 180 * tt * tt
            col = GOLD if k % 3 else RED
            c.arc(px, py, rnd.uniform(5, 11), 0, 2 * math.pi); c.set_source_rgba(*col, a * clamp(g * 3, 0, 1)); c.fill()
        if labels:
            k = ease_out(prog(lt, 2.0, 2.6))
            _t(c, "OIL THROWN UP AS DROPLETS", cx, H * 0.12, 44, (*GOLD, k))
    if labels:
        _b(c, "OIL ABOUT 400°C", cx + w / 2 + 40, oil_top + 30, 30, (*ORANGE, a), align="l")


# ------------------------------------------------------------------ expand
def expand(c, lt, dur, key="year", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    # left: a one-litre carton-sized cube; right: a cube with 1,700x the volume (side x 11.9)
    s1 = 40
    q = ease(prog(lt, 0.4, 2.2))
    cx1, cy = W * 0.20, H * 0.70
    c.rectangle(cx1 - s1 / 2, cy - s1, s1, s1); c.set_source_rgba(*WATER, a); c.fill()
    if labels:
        _t(c, "1 LITRE OF WATER", cx1, cy + 60, 36, (*CYAN, a))
    side = s1 * (1700 ** (1 / 3.0))     # about 476 px
    sd = lerp(s1, side, q)
    cx2 = W * 0.56
    _rrect(c, cx2 - sd / 2, cy - sd, sd, sd, 6); c.set_source_rgba(0.92, 0.95, 1.0, 0.30 * a); c.fill_preserve()
    c.set_source_rgba(*WHITE, 0.85 * a); c.set_line_width(3); c.stroke()
    if labels:
        _t(c, "%s LITRES OF STEAM" % sc.fmt(round(lerp(1, 1700, q))), cx2, cy + 60, 44, (*sc.INK, a * clamp(q * 3, 0, 1)))
        k = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "ABOUT 1,700 TIMES BIGGER", cx2, cy - sd - 30, 44, (*GOLD, k))
    if upto is None:
        k = ease_out(prog(lt, 2.6, 3.3))
        x3, y3 = W * 0.86, H * 0.36
        _rrect(c, x3 - 44, y3 - 60, 88, 100, 12); c.set_source_rgba(*WHITE, 0.9 * k * a); c.fill()
        if labels:
            _t(c, "ONE CUP", x3, y3 + 90, 40, (*sc.INK, k))
            _b(c, "0.25 L  ->  ABOUT 400 L", x3, y3 + 136, 30, (*CYAN, k))
            _b(c, "MORE THAN A BATHTUB", x3, y3 + 178, 30, (*GOLD, k))


# ------------------------------------------------------------------ surface
def surface(c, lt, dur, key="k1000", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    lx, cy = W * 0.26, H * 0.46
    R = 150
    c.arc(lx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*OIL, 0.9 * a); c.fill()
    _flames(c, lx, cy - R + 20, 180, 60, lt, a * 0.8, n=5)
    if labels:
        _t(c, "ONE DROP", lx, cy + R + 70, 44, (*sc.INK, a))
        _b(c, "BURNS ONLY WHERE IT TOUCHES AIR", lx, cy + R + 116, 28, (*sc.SUB, a))
    if stage >= 2:
        q = ease_out(prog(lt, 0.6, 2.2))
        rx = W * 0.68
        rnd = random.Random(11)
        for k in range(420):
            ang = rnd.uniform(0, 6.283); d = math.sqrt(rnd.uniform(0, 1)) * 300 * q
            x, y = rx + math.cos(ang) * d, cy + math.sin(ang) * d * 0.75
            c.arc(x, y, 4.5, 0, 2 * math.pi); c.set_source_rgba(*(GOLD if k % 4 else ORANGE), a * q); c.fill()
        if q > 0.6:
            _glow(c, rx, cy, 360, ORANGE, a * 0.35 * (q - 0.6) / 0.4)
        if labels:
            k = ease_out(prog(lt, 1.8, 2.4))
            _t(c, "SAME OIL, TINY DROPLETS", rx, cy + R + 70, 44, (*sc.INK, k))
            _t(c, "ABOUT 1,000 TIMES THE SURFACE", rx, cy + R + 124, 40, (*GOLD, k))
        sc.red_arrow(c, W * 0.47, cy, 0, lt, size=110) if q > 0.05 else None


# ------------------------------------------------------------------ triangle
def triangle(c, lt, dur, key="k1000", labels=True, more=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, r = W * 0.42, H * 0.50, 270
    pts = [(cx + r * math.cos(-math.pi / 2 + k * 2 * math.pi / 3), cy + r * math.sin(-math.pi / 2 + k * 2 * math.pi / 3)) for k in range(3)]
    labs = [("HEAT", RED), ("OXYGEN", CYAN), ("FUEL", GOLD)]
    for i in range(3):
        q = ease_out(prog(lt, 0.3 + 0.4 * i, 0.8 + 0.4 * i))
        (x0, y0), (x1, y1) = pts[i], pts[(i + 1) % 3]
        c.set_source_rgba(*acc, a * q); c.set_line_width(14); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(x0, y0); c.line_to(lerp(x0, x1, q), lerp(y0, y1, q)); c.stroke()
    _flames(c, cx, cy + 90, 200, 150, lt, a * ease_out(prog(lt, 1.2, 1.8)), n=6)
    if labels:
        offs = [(0, -40), (90, 50), (-90, 50)]
        for i, ((x, y), (lab, col)) in enumerate(zip(pts, labs)):
            q = ease_out(prog(lt, 0.4 + 0.4 * i, 0.9 + 0.4 * i))
            _t(c, lab, x + offs[i][0], y + offs[i][1] + 14, 52, (*col, q), align="c" if i == 0 else ("l" if i == 1 else "r"))
    if more:
        k = ease_out(prog(lt, 0.8, 1.4))
        _glow(c, pts[1][0], pts[1][1], 160 + 20 * math.sin(lt * 4), CYAN, a * k * 0.7)
        if labels:
            _t(c, "WATER ON OIL: MORE AIR, NOT LESS", W * 0.42, H * 0.12, 44, (*CYAN, k))


# ------------------------------------------------------------------ twofires
def twofires(c, lt, dur, key="million", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    # left: logs; water cools them, flames shrink, steam drifts
    lx, by = W * 0.27, H * 0.66
    for k, (dx, ang) in enumerate(((-60, 0.25), (60, -0.25), (0, 0.0))):
        c.save(); c.translate(lx + dx, by - 20 - 20 * (k == 2)); c.rotate(ang)
        _rrect(c, -150, -22, 300, 44, 20); c.set_source_rgba(0.45, 0.30, 0.18, a); c.fill(); c.restore()
    cool = ease(prog(lt, 1.0, 3.0))
    _flames(c, lx, by - 40, 260, 200 * (1 - cool), lt, a, n=6)
    if cool > 0:
        rnd = random.Random(5)
        for k in range(18):
            yy = by - 60 - ((lt * 40 + k * 30) % 300)
            c.arc(lx - 120 + rnd.uniform(0, 240), yy, rnd.uniform(16, 30), 0, 2 * math.pi)
            c.set_source_rgba(0.9, 0.93, 1.0, 0.25 * a * cool); c.fill()
        for k in range(8):
            f = ((lt * 1.8 + k / 8) % 1.0)
            c.arc(lx - 90 + 25 * k, lerp(H * 0.20, by - 60, f), 8, 0, 2 * math.pi); c.set_source_rgba(*WATER, 0.8 * a * (1 - cool * 0.5)); c.fill()
    if labels:
        _t(c, "WOOD + WATER", lx, H * 0.80, 44, (*sc.INK, a))
        k = ease_out(prog(lt, 2.4, 3.0))
        _t(c, "SOAKS UP HEAT: FIRE OUT", lx, H * 0.80 + 50, 34, (*GREEN, k))
        _b(c, "BOILING 1 KG OF WATER: ABOUT 2.3 MILLION JOULES", lx, H * 0.14, 28, (*CYAN, a))
    if upto is None:
        q = ease_out(prog(lt, 0.3, 0.8))
        rx = W * 0.72
        c.set_source_rgba(*GREY, 0.4 * a); c.set_line_width(3); c.move_to(W * 0.50, H * 0.18); c.line_to(W * 0.50, H * 0.84); c.stroke()
        top = _pan(c, rx, by + 20, a * q, hot=1.0)
        e = ease_out(prog(lt, 1.0, 2.4))
        _glow(c, rx, lerp(top, H * 0.36, e), lerp(60, 260, e), ORANGE, a * q)
        _glow(c, rx, lerp(top, H * 0.36, e), lerp(40, 150, e), GOLD, a * q)
        if labels:
            _t(c, "OIL + WATER", rx, H * 0.80, 44, (*sc.INK, q))
            _t(c, "STEAM SPRAYS THE FUEL: FIREBALL", rx, H * 0.80 + 50, 34, (*RED, ease_out(prog(lt, 2.4, 3.0))))


# ------------------------------------------------------------------ leiden
def leiden(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, py = W * 0.45, H * 0.62
    c.rectangle(cx - 600, py, 1200, 40); c.set_source_rgba(*STEEL, a); c.fill()
    g = cairo.LinearGradient(0, py, 0, py + 40); g.add_color_stop_rgba(0, 1.0, 0.45, 0.2, 0.6 * a); g.add_color_stop_rgba(1, 1.0, 0.45, 0.2, 0.0)
    c.rectangle(cx - 600, py, 1200, 40); c.set_source(g); c.fill()
    zoom = 1.0 if stage < 2 else lerp(1.0, 2.6, ease(prog(lt, 0.6, 2.0)))
    dx = 380 * math.sin(lt * 0.9)
    r = 40 * zoom
    gap = 6 * zoom if stage >= 2 else 4
    x = cx + dx / zoom
    c.save(); c.translate(x, py - gap - r * 0.75); c.scale(1.15, 0.75)
    c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.set_source_rgba(*WATER, 0.95 * a); c.fill()
    if stage >= 2:
        k = ease_out(prog(lt, 1.6, 2.2))
        c.rectangle(x - r * 1.1, py - gap, r * 2.2, gap); c.set_source_rgba(*WHITE, 0.75 * a * k); c.fill()
        for j in range(6):   # steam escaping at the rim
            s = ((lt * 2 + j / 6) % 1.0)
            side = -1 if j % 2 else 1
            c.arc(x + side * (r * 1.15 + 40 * s), py - gap - 10 * s, 6 + 6 * s, 0, 2 * math.pi)
            c.set_source_rgba(*WHITE, 0.5 * a * k * (1 - s)); c.fill()
        if labels:
            _t(c, "A THIN LAYER OF STEAM", x, py + 100, 40, (*sc.INK, k))
            _b(c, "THE LEIDENFROST EFFECT (1756)", x, py + 146, 30, (*GOLD, k))
    elif labels:
        _t(c, "PAN ABOVE ABOUT 200°C", cx, py + 110, 40, (*ORANGE, a))


# ------------------------------------------------------------------ boilover
def boilover(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, ty0, ty1, tw = W * 0.42, H * 0.34, H * 0.78, 560
    fill_top = ty0 + 30
    hot = ease(prog(lt, 0.4, 3.2)) if stage == 1 else 1.0
    c.rectangle(cx - tw / 2, fill_top, tw, ty1 - fill_top); c.set_source_rgba(0.30, 0.22, 0.12, a); c.fill()
    hl = lerp(fill_top, ty1 - 60, hot)                   # bottom of the hot layer
    c.rectangle(cx - tw / 2, fill_top, tw, hl - fill_top); c.set_source_rgba(0.85, 0.40, 0.15, 0.75 * a); c.fill()
    wl = 50
    e = ease_out(prog(lt, 0.4, 2.0)) if stage >= 2 else 0.0
    if e <= 0:
        c.rectangle(cx - tw / 2, ty1 - wl, tw, wl); c.set_source_rgba(*WATER, a); c.fill()
    c.set_source_rgba(*GREY, a); c.set_line_width(10)
    c.move_to(cx - tw / 2, ty0); c.line_to(cx - tw / 2, ty1); c.line_to(cx + tw / 2, ty1); c.line_to(cx + tw / 2, ty0); c.stroke()
    _flames(c, cx, fill_top, tw - 40, 150 if e <= 0 else 0, lt, a, n=10)
    if stage == 1 and labels:
        _t(c, "HOT LAYER CREEPING DOWN", cx + tw / 2 + 50, (fill_top + hl) / 2 + 14, 36, (*ORANGE, a), align="l")
        _t(c, "WATER", cx + tw / 2 + 50, ty1 - 14, 36, (*CYAN, a), align="l")
        c.set_source_rgba(*ORANGE, a); c.set_line_width(4)
        c.move_to(cx + tw / 2 - 30, hl - 60); c.line_to(cx + tw / 2 - 30, hl - 10); c.stroke()
    if e > 0:
        _glow(c, cx, lerp(ty0, H * 0.10, e), lerp(150, 520, e), RED, a)
        _glow(c, cx, lerp(ty0, H * 0.14, e), lerp(100, 380, e), ORANGE, a)
        _glow(c, cx, lerp(ty0, H * 0.18, e), lerp(60, 220, e), GOLD, a)
        rnd = random.Random(9)
        for k in range(80):
            ang = rnd.uniform(-math.pi + 0.15, -0.15); sp = rnd.uniform(300, 900)
            px = cx + math.cos(ang) * sp * e; py = ty0 + math.sin(ang) * sp * e * 0.6 + 260 * e * e
            c.arc(px, py, rnd.uniform(5, 10), 0, 2 * math.pi); c.set_source_rgba(*GOLD, 0.85 * a); c.fill()
        if labels:
            k = ease_out(prog(lt, 1.6, 2.2))
            _t(c, "BOILOVER", cx + tw / 2 + 60, ty1 - 40, 64, (*RED, k), align="l")


# ------------------------------------------------------------------ pfrules
RROWS = [("NEVER WATER", "and don't take risks for a pan", RED, "x"),
         ("HEAT OFF, LID ON", "a metal lid or a baking sheet takes the oxygen", GREEN, "v"),
         ("LEAVE IT TO COOL", "don't lift the lid, don't carry the pan", GREEN, "v"),
         ("TOO BIG? GET OUT", "close the door, call the fire service", GOLD, "!")]


def _mark(c, kind, x, y, s, col, a):
    c.set_source_rgba(*col, a); c.set_line_width(s * 0.16); c.set_line_cap(cairo.LINE_CAP_ROUND)
    if kind == "x":
        c.move_to(x - s / 2, y - s / 2); c.line_to(x + s / 2, y + s / 2); c.move_to(x + s / 2, y - s / 2); c.line_to(x - s / 2, y + s / 2); c.stroke()
    elif kind == "v":
        c.move_to(x - s / 2, y); c.line_to(x - s / 8, y + s * 0.4); c.line_to(x + s / 2, y - s * 0.45); c.stroke()
    else:
        c.move_to(x, y - s / 2); c.line_to(x, y + s * 0.15); c.stroke()
        c.arc(x, y + s * 0.45, s * 0.09, 0, 2 * math.pi); c.fill()


def pfrules(c, lt, dur, key="payoff", labels=True, upto=None):
    rows = RROWS[:upto] if upto else RROWS
    x0, y0, rh = W * 0.16, H * 0.16, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHAT FIRE SERVICES SAY", x0, y0 - 20, 40, (*sc.INK, a), align="l")
    for i, (h1, h2, col, kind) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.8 + 0.5 * i)) if i == len(rows) - 1 else 1.0 * a
        if q <= 0: continue
        y = y0 + 40 + rh * i
        _rrect(c, x0, y, 96, 96, 22); c.set_source_rgba(*col, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*col, q); c.set_line_width(4); c.stroke()
        _mark(c, kind, x0 + 48, y + 48, 46, col, q)
        if labels:
            _t(c, h1, x0 + 140, y + 50, 52, (*sc.INK, q), align="l")
            _b(c, h2, x0 + 140, y + 92, 30, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ wetchem
def wetchem(c, lt, dur, key="payoff", labels=True):
    c.save(); c.translate(W * 0.50, H * 0.70); c.scale(1.35, 1.35); c.translate(-W * 0.50, -H * 0.66)
    _wetchem(c, lt, dur, key, labels)
    c.restore()


def _wetchem(c, lt, dur, key, labels):
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, sy = W * 0.50, H * 0.70
    _stove(c, cx, sy, a)
    top = _pan(c, cx, sy - 24, a, hot=0.6)
    foam = ease(prog(lt, 1.2, 3.0))
    _flames(c, cx, top + 4, 400, 140 * (1 - foam), lt, a)
    # nozzle spraying a fine mist from the upper left
    nx, ny = cx - 560, H * 0.24
    _rrect(c, nx - 140, ny - 26, 150, 52, 14); c.set_source_rgba(*RED, a); c.fill()
    if lt > 0.6:
        rnd = random.Random(2)
        for k in range(70):
            f = ((lt * 1.4 + k / 70) % 1.0)
            x = lerp(nx + 20, cx + rnd.uniform(-180, 180), f); y = lerp(ny, top - 10, f)
            c.arc(x, y, 4, 0, 2 * math.pi); c.set_source_rgba(*WHITE, 0.7 * a * (1 - foam * 0.6)); c.fill()
    if foam > 0:
        rnd = random.Random(4)
        for k in range(90):
            x = cx - 190 + rnd.uniform(0, 380); y = top - rnd.uniform(0, 26) * foam
            c.arc(x, y, rnd.uniform(8, 16) * foam, 0, 2 * math.pi); c.set_source_rgba(0.97, 0.97, 0.94, 0.95 * a); c.fill()
    if labels:
        k = ease_out(prog(lt, 2.4, 3.0))
        _t(c, "A LAYER OF SOAPY FOAM", cx, H * 0.88 - 40, 44, (*sc.INK, k))
        _b(c, "WET-CHEMICAL EXTINGUISHER (CLASS K / CLASS F)", cx, H * 0.12, 30, (*GOLD, a))


# ------------------------------------------------------------------ pfrecap
PROWS = [("OIL AT ABOUT 400°C", "four times water's boiling point"),
         ("WATER SINKS UNDER IT", "heavier than oil, straight to the hot metal"),
         ("1,700 TIMES BIGGER AS STEAM", "one cup, a bathtub of steam, blasting upward"),
         ("A CLOUD OF FUEL", "tiny droplets, all the air they want: fireball")]


def pfrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = PROWS[:upto] if upto else PROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "WHY ONE CUP MAKES A FIREBALL", x0, y0 - 30, 40, (*sc.INK, a), align="l")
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


VIZ = {"panfire": panfire, "temps": temps, "sinks": sinks, "burst": burst, "expand": expand, "surface": surface,
       "triangle": triangle, "twofires": twofires, "leiden": leiden, "boilover": boilover, "pfrules": pfrules,
       "wetchem": wetchem, "pfrecap": pfrecap}
