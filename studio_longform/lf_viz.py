"""Long-form explainer visuals drawn in cairo (used when a beat has viz=... and no photo).

  atom  - an electron cloud with a tiny nucleus at its centre, called out with a label
  repel - two atoms' electron clouds pushing each other apart (what "touch" really is)
  foil  - particles fired at a thin gold foil: nearly all pass straight through, a rare one bounces back

All three are animated from the beat's local time lt and stay readable behind a caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def cloud(c, x, y, R, t, seed=0, col=(0.45, 0.70, 1.0), a=1.0, n=240):
    """A quantum electron cloud: a soft glow plus a shimmer of dots, densest near the middle."""
    _glow(c, x, y, R, col, 0.42 * a)
    _glow(c, x, y, R * 0.55, col, 0.28 * a)
    rng = random.Random(seed)
    for i in range(n):
        rr = R * min(0.98, abs(rng.gauss(0, 0.48)))
        ang = rng.uniform(0, 2 * math.pi) + t * rng.uniform(-0.8, 0.8)
        px, py = x + rr * math.cos(ang), y + rr * math.sin(ang)
        tw_ = 0.5 + 0.5 * math.sin(t * rng.uniform(2, 5) + i)
        c.arc(px, py, rng.uniform(1.6, 3.4), 0, 2 * math.pi)
        c.set_source_rgba(0.80, 0.92, 1.0, (0.25 + 0.55 * tw_) * a); c.fill()


def nucleus(c, x, y, r, a=1.0):
    _glow(c, x, y, r * 7, (1.0, 0.78, 0.35), 0.55 * a)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.86, 0.45, a); c.fill()


def atom(c, lt, dur, key="hour", labels=True):
    cx, cy, R = W / 2, H * 0.42, 330
    cloud(c, cx, cy, R, lt, seed=3)
    nucleus(c, cx, cy, 3.2)
    a = ease_out(prog(lt, 0.8, 1.6)) if labels else 0
    if a > 0:                                                    # call-out ring + label for the nucleus
        c.set_source_rgba(1.0, 0.86, 0.45, 0.9 * a); c.set_line_width(4)
        c.arc(cx, cy, 26, 0, 2 * math.pi); c.stroke()
        c.move_to(cx + 19, cy - 19); c.line_to(cx + 150, cy - 150); c.line_to(cx + 330, cy - 150); c.stroke()
        sc.text(c, "NUCLEUS", cx + 160, cy - 165, 46, sc.HEAD, (1.0, 0.86, 0.45, a))
    b = ease_out(prog(lt, 1.4, 2.2)) if labels else 0
    if b > 0:
        c.set_source_rgba(0.80, 0.92, 1.0, 0.8 * b); c.set_line_width(4)
        c.move_to(cx - R * 0.50, cy + R * 0.42); c.line_to(cx - R * 0.95 - 60, cy + R * 0.55 + 40); c.stroke()
        sc.text(c, "ELECTRON CLOUD", cx - R * 0.95 - 130, cy + R * 0.55 + 90, 40, sc.HEAD, (0.80, 0.92, 1.0, b), align="c")


def repel(c, lt, dur, key="year", labels=True):
    """Two atoms close in, stop short, and push: arrows grow as the gap closes."""
    cy, R = H * 0.42, 250
    q = ease(prog(lt, 0.0, min(2.2, dur * 0.5)))
    gap = lerp(620, 70, q) + 8 * math.sin(lt * 6) * q              # they never reach each other
    xl, xr = W / 2 - R - gap / 2, W / 2 + R + gap / 2
    cloud(c, xl, cy, R, lt, seed=5, col=(0.45, 0.70, 1.0))
    cloud(c, xr, cy, R, lt + 3, seed=9, col=(1.0, 0.62, 0.45))
    nucleus(c, xl, cy, 3.0); nucleus(c, xr, cy, 3.0)
    for x, s in ((xl + R * 0.82, 1), (xr - R * 0.82, -1)):         # the outer electrons: like charges
        for k in ((-1, 0, 1) if labels else ()):
            yy = cy + k * 70
            c.arc(x, yy, 17, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.97, 1.0, 0.9 * q); c.fill()
            c.move_to(x - 8, yy); c.line_to(x + 8, yy); c.set_source_rgba(0.10, 0.15, 0.30, q); c.set_line_width(4); c.stroke()
    f = ease_out(prog(lt, 1.6, 2.6)) if labels else 0
    if f > 0:
        L = 90 + 60 * f
        for x0, s in ((W / 2 - gap / 2 - 30, -1), (W / 2 + gap / 2 + 30, 1)):
            x1 = x0 + s * L
            c.set_source_rgba(1.0, 0.86, 0.45, f); c.set_line_width(10); c.set_line_cap(cairo.LINE_CAP_ROUND)
            c.move_to(x0, cy - 210); c.line_to(x1, cy - 210); c.stroke()
            c.move_to(x1 + s * 24, cy - 210); c.line_to(x1 - s * 4, cy - 228); c.line_to(x1 - s * 4, cy - 192); c.close_path(); c.fill()
        sc.text(c, "PUSH", W / 2, cy - 250, 52, sc.HEAD, (1.0, 0.86, 0.45, f), align="c")


def foil(c, lt, dur, key="week", labels=True):
    """Alpha particles stream at a gold foil (a few atoms thick): they sail through the empty atoms,
    and now and then one hits a nucleus head-on and flies back."""
    fx, top, bot = W * 0.55, H * 0.10, H * 0.78
    cols, rows = 4, 9
    for i in range(cols):
        for j in range(rows):
            x = fx - 60 + 40 * i; y = top + (bot - top) * (j + 0.5) / rows + (20 if i % 2 else 0)
            _glow(c, x, y, 34, (1.0, 0.80, 0.30), 0.16)
            c.arc(x, y, 2.6, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.86, 0.45, 0.95); c.fill()
    if labels:
        sc.text(c, "GOLD FOIL", fx, bot + 60, 40, sc.HEAD, (1.0, 0.86, 0.45, 0.9), align="c")
    rng = random.Random(11)
    period = 1.6
    for k in range(26):
        ph = rng.uniform(0, period); y = rng.uniform(top + 20, bot - 20)
        u = ((lt + ph) % period) / period                                 # 0..1 across the screen
        bounce = (k == 7)                                                 # one in a whole stream comes back
        if bounce and u > 0.5:
            x = lerp(fx - 70, 80, (u - 0.5) * 2); yy = y - 220 * (u - 0.5)
            col = (1.0, 0.35, 0.30)
        else:
            x = lerp(60, W - 60, u); yy = y
            col = (1.0, 0.50, 0.45) if bounce else (0.55, 0.85, 1.0)
        for tr in range(6):                                               # short motion trail
            c.arc(x - (-1 if bounce and u > 0.5 else 1) * tr * 14, yy, 6 - tr * 0.8, 0, 2 * math.pi)
            c.set_source_rgba(*col, 0.85 - tr * 0.13); c.fill()


VIZ = {"atom": atom, "repel": repel, "foil": foil}


def draw(c, name, lt, dur, key, quiet=False):
    """quiet=True: a dimmed, label-free backdrop for beats that carry their own text (equations, titles)."""
    f = VIZ.get(name)
    if not f:
        return
    if quiet:
        c.push_group(); f(c, lt, dur, key, labels=False); c.pop_group_to_source(); c.paint_with_alpha(0.45)
    else:
        f(c, lt, dur, key)
