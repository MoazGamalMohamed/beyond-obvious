"""Long-form explainer visuals drawn in cairo (used when a beat has viz=... and no photo).

  atom  - an electron cloud with a tiny nucleus at its centre, called out with a label
  repel - two atoms' electron clouds pushing each other apart (what "touch" really is)
  foil  - particles fired at a thin gold foil: nearly all pass straight through, a rare one bounces back
  slice   - one year as a share of the life lived so far, at ages 5, 10, 25 and 50 (Janet's ratio idea)
  logline - ages 5, 10, 20, 40, 80 equally spaced: if felt time is logarithmic, each doubling feels the same
  memdots - remembered events along a life: sparse early, a bump from ~10 to ~30, thin during routine
  friction - two rough skin surfaces sliding: bumps snag at the contact points, which glow as heat
  pulse    - the bomb pulse: carbon-14 in the air nearly doubles by 1963, then fades (mark=<year> reads a cell off it)
  lifespans - how long each kind of cell lasts, log scale from a day to a lifetime (upto=N shows the first N rows)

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


GOLD, BLUE, MUTE = (1.0, 0.86, 0.45), (0.45, 0.70, 1.0), (0.30, 0.38, 0.52)


def year_slice(c, lt, dur, key="week", labels=True):
    """Each row is a whole life so far; the bright end is the latest year."""
    x0, x1 = 470, 1450
    ages = (5, 10, 25, 50)
    if labels:
        sc.text(c, "ONE YEAR, AS A SHARE OF YOUR LIFE", W / 2, 175, 46, sc.HEAD, (*sc.INK, ease_out(prog(lt, 0.0, 0.6))), align="c", track=2)
    for i, age in enumerate(ages):
        y = 300 + i * 150
        a = ease_out(prog(lt, 0.3 + 0.55 * i, 0.9 + 0.55 * i))
        if a <= 0:
            continue
        g = x0 + (x1 - x0) * a
        yr = (x1 - x0) / age
        c.set_source_rgba(*MUTE, 0.9 * a); c.rectangle(x0, y - 28, max(0.0, g - x0 - yr), 56); c.fill()
        c.set_source_rgba(*GOLD, a); c.rectangle(max(x0, g - yr), y - 28, min(yr, g - x0), 56); c.fill()
        for k in range(1, age):                                   # thin year ticks
            if age > 26:
                break
            xx = x0 + (x1 - x0) * k / age
            if xx < g - yr:
                c.set_source_rgba(0.06, 0.08, 0.16, 0.8 * a); c.rectangle(xx - 1.5, y - 28, 3, 56); c.fill()
        if labels:
            sc.text(c, f"AGE {age}", x0 - 40, y + 16, 44, sc.HEAD, (*sc.INK, a), align="r")
            sc.text(c, f"{100 / age:.0f}%", x1 + 40, y + 18, 54, sc.DISP, (*GOLD, a))


def logline(c, lt, dur, key="week", labels=True):
    """Ages on a doubling scale: every arc is one 'equal-feeling' stretch."""
    ages = (5, 10, 20, 40, 80)
    xa, xb, y = 300, 1620, H * 0.50
    xs = [xa + (xb - xa) * i / (len(ages) - 1) for i in range(len(ages))]
    a0 = ease_out(prog(lt, 0.0, 0.6))
    c.set_source_rgba(*sc.INK, 0.85 * a0); c.set_line_width(6); c.move_to(xa - 40, y); c.line_to(xb + 40, y); c.stroke()
    for i, (x, age) in enumerate(zip(xs, ages)):
        c.set_source_rgba(*sc.INK, a0); c.rectangle(x - 3, y - 22, 6, 44); c.fill()
        if labels:
            sc.text(c, f"AGE {age}", x, y + 80, 44, sc.HEAD, (*sc.INK, a0), align="c")
    for i in range(len(ages) - 1):
        f = ease_out(prog(lt, 0.6 + 0.6 * i, 1.3 + 0.6 * i))
        if f <= 0:
            continue
        xm, r = (xs[i] + xs[i + 1]) / 2, (xs[i + 1] - xs[i]) / 2
        c.set_source_rgba(*GOLD, f); c.set_line_width(8); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.new_sub_path(); c.arc(xm, y - 34, r - 14, math.pi, math.pi + math.pi * f); c.stroke()
        if labels:
            yrs = ages[i + 1] - ages[i]
            sc.text(c, f"{yrs} YEARS", xm, y - 34 - r * 0.55, 40, sc.HEAD, (*GOLD, f), align="c")
    if labels:
        b = ease_out(prog(lt, 3.2, 3.9))
        sc.text(c, "EACH STRETCH FEELS THE SAME", W / 2, 205, 48, sc.HEAD, (*sc.INK, b), align="c", track=2)


def _mem_density(age):
    if age < 3:
        return 0.0                                                # almost nothing from infancy
    bump = math.exp(-((age - 20) / 7.5) ** 2)
    return 0.18 + 0.82 * bump if age < 32 else 0.12 + 0.6 * bump


def memdots(c, lt, dur, key="year", labels=True):
    """A life as a timeline; each dot is a remembered event."""
    xa, xb, y = 220, 1700, H * 0.66
    amax = 60
    a0 = ease_out(prog(lt, 0.0, 0.5))
    c.set_source_rgba(*sc.INK, 0.85 * a0); c.set_line_width(5); c.move_to(xa, y); c.line_to(xb, y); c.stroke()
    if labels:
        for age in (0, 10, 20, 30, 40, 50, 60):
            x = xa + (xb - xa) * age / amax
            c.set_source_rgba(*sc.INK, a0); c.rectangle(x - 2.5, y - 14, 5, 28); c.fill()
            sc.text(c, f"{age}", x, y + 64, 40, sc.HEAD, (*sc.SUB, a0), align="c")
        sc.text(c, "AGE", xb + 30, y + 64, 40, sc.HEAD, (*sc.SUB, a0))
    rng = random.Random(4)
    sweep = ease(prog(lt, 0.4, min(dur * 0.6, 3.6)))
    for col in range(amax):
        age = col + 0.5
        x = xa + (xb - xa) * age / amax
        n = int(round(9 * _mem_density(age) + rng.uniform(-1.2, 1.2)))   # draw rng first: same dots every frame
        if age / amax > sweep:
            continue
        hot = 10 <= age <= 30
        for k in range(max(0, n)):
            yy = y - 30 - k * 28
            c.new_sub_path(); c.arc(x, yy, 9, 0, 2 * math.pi)
            c.set_source_rgba(*(GOLD if hot else BLUE), 0.95); c.fill()
    b = ease_out(prog(lt, min(dur * 0.6, 3.6), min(dur * 0.6, 3.6) + 0.7)) if labels else 0
    if b > 0:
        x10, x30 = xa + (xb - xa) * 10 / amax, xa + (xb - xa) * 30 / amax
        c.set_source_rgba(*GOLD, 0.9 * b); c.set_line_width(5)
        c.move_to(x10, y - 330); c.line_to(x10, y - 350); c.line_to(x30, y - 350); c.line_to(x30, y - 330); c.stroke()
        sc.text(c, "MOST MEMORIES", (x10 + x30) / 2, y - 375, 46, sc.HEAD, (*GOLD, b), align="c", track=2)
        sc.text(c, "EACH DOT = A MEMORY", xb, 170, 36, sc.HEAD, (*sc.SUB, b), align="r", track=2)


def friction(c, lt, dur, key="year", labels=True):
    """Two rough skin surfaces (your palms, zoomed in) slide back and forth: bumps snag where they meet,
    and the contact points glow warmer the longer you rub."""
    cy, gap, depth = H * 0.45, 44, 230
    v = math.cos(lt * 2.6)                                          # sliding speed (sign = direction)
    off = 150 * math.sin(lt * 2.6)
    heat = ease(prog(lt, 0.4, max(1.5, dur * 0.75)))
    def surface(y0, s, shift, col, seed):
        R = random.Random(seed); pts = []; x = -320.0
        while x < W + 320:
            pts.append((x + shift, y0 - s * R.uniform(6, 62))); x += R.uniform(40, 80)
        c.move_to(pts[0][0], y0 + s * depth)
        for px, py in pts: c.line_to(px, py)
        c.line_to(pts[-1][0], y0 + s * depth); c.close_path()
        c.set_source_rgb(*col); c.fill_preserve(); c.set_source_rgba(0.35, 0.18, 0.12, 0.9); c.set_line_width(4); c.stroke()
    warm = 0.10 * heat
    surface(cy + gap, 1, 0.0, (0.86, 0.62 - warm, 0.50 - warm), 21)  # lower palm, bumps pointing up
    surface(cy - gap, -1, off, (0.93, 0.72 - warm, 0.60 - warm), 34) # upper palm, bumps pointing down, sliding
    for i, x in enumerate(range(140, W, 210)):                       # contact points: snag, then glow
        flick = 0.5 + 0.5 * math.sin(lt * 9 + i * 1.7)
        a = heat * (0.35 + 0.65 * abs(v)) * (0.55 + 0.45 * flick)
        g = cairo.RadialGradient(x, cy, 0, x, cy, 80 + 50 * heat)
        g.add_color_stop_rgba(0, 1.0, 0.92, 0.55, a); g.add_color_stop_rgba(0.45, 1.0, 0.50, 0.10, 0.75 * a)
        g.add_color_stop_rgba(1, 1.0, 0.30, 0.05, 0.0)
        c.set_source(g); c.arc(x, cy, 130, 0, 2 * math.pi); c.fill()
        R = random.Random(i * 7 + int(lt * 6))                       # a few sparks flying off each snag
        for k in range(3):
            sx, sy = x + R.uniform(-60, 60), cy + R.uniform(-50, 50)
            c.arc(sx, sy, R.uniform(2, 5), 0, 2 * math.pi); c.set_source_rgba(1.0, 0.88, 0.45, a * R.uniform(0.4, 1)); c.fill()
    if not labels:
        return
    f = ease_out(prog(lt, 0.6, 1.4))
    sc.text(c, "YOUR PALMS, ZOOMED IN", W / 2, cy - gap - depth - 40, 46, sc.HEAD, (1, 1, 1, 0.95 * f), align="c")
    h = ease_out(prog(lt, 2.0, 3.0))
    if h > 0:
        sc.text(c, "BUMPS SNAG \u2192 HEAT", W / 2, cy + gap + depth + 80, 54, sc.HEAD, (1.0, 0.82, 0.40, h), align="c")


# ---------------------------------------------------------------- "new body every 7 years" (BO, Jan 2027)
RED = (1.0, 0.48, 0.36)
# Carbon-14 in the air, relative to the pre-1955 level (northern hemisphere, smoothed; Hua et al. 2013/2022).
PULSE = [(1950, 1.00), (1955, 1.01), (1958, 1.12), (1960, 1.22), (1962, 1.45), (1963, 1.80), (1964, 1.90),
         (1965, 1.76), (1966, 1.66), (1968, 1.56), (1970, 1.50), (1975, 1.36), (1980, 1.26), (1985, 1.20),
         (1990, 1.15), (1995, 1.11), (2000, 1.08), (2005, 1.06), (2010, 1.04), (2015, 1.02), (2020, 1.00),
         (2025, 0.99)]


def _pulse_at(yr):
    for (y0, v0), (y1, v1) in zip(PULSE, PULSE[1:]):
        if y0 <= yr <= y1:
            return v0 + (v1 - v0) * (yr - y0) / (y1 - y0)
    return PULSE[-1][1]


def pulse(c, lt, dur, key="week", labels=True, mark=None):
    """The bomb pulse: carbon-14 in the air nearly doubles by 1963, then slowly returns.
    mark=<year>: a cell born that year, read off the curve (its DNA carries that level)."""
    xa, xb, yb, yt = 300, 1640, 880, 300
    X = lambda yr: xa + (xb - xa) * (yr - 1950) / 75.0
    Y = lambda v: yb - (yb - yt) * (v - 0.8) / 1.2
    a0 = ease_out(prog(lt, 0.0, 0.5))
    c.set_source_rgba(*sc.INK, 0.8 * a0); c.set_line_width(4)
    c.move_to(xa, yt - 20); c.line_to(xa, yb); c.line_to(xb + 20, yb); c.stroke()
    c.set_source_rgba(*sc.SUB, 0.55 * a0); c.set_line_width(3); c.set_dash([14, 12])
    c.move_to(xa, Y(1.0)); c.line_to(xb, Y(1.0)); c.stroke(); c.set_dash([])
    if labels:
        for yr in (1950, 1963, 1975, 2000, 2025):
            sc.text(c, str(yr), X(yr), yb + 56, 38, sc.HEAD, (*sc.SUB, a0), align="c")
        sc.text(c, "BEFORE THE TESTS", xb, Y(1.0) + 52, 34, sc.HEAD, (*sc.SUB, a0), align="r", track=2)
        sc.text(c, "CARBON-14 IN THE AIR", xa + 20, yt - 40, 40, sc.HEAD, (*sc.INK, a0), track=2)
    f = ease(prog(lt, 0.4, min(dur * 0.55, 4.0)))
    yr_end = 1950 + 75 * f
    if f > 0:
        c.set_source_rgba(*GOLD, 1.0); c.set_line_width(9); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_join(cairo.LINE_JOIN_ROUND)
        c.move_to(X(1950), Y(1.0))
        yr = 1950.0
        while yr < yr_end:
            yr = min(yr_end, yr + 0.25); c.line_to(X(yr), Y(_pulse_at(yr)))
        c.stroke()
        _glow(c, X(yr_end), Y(_pulse_at(yr_end)), 40, GOLD, 0.8)
    b = ease_out(prog(lt, 1.6, 2.3)) if labels else 0
    if b > 0:
        sc.text(c, "1963: NEARLY DOUBLE", X(1964) + 30, Y(1.90) + 10, 44, sc.HEAD, (*GOLD, b), track=1)
        sc.text(c, "TEST BAN", X(1963), yb - 16, 30, sc.HEAD, (*RED, b), align="c", track=2)
        c.set_source_rgba(*RED, 0.7 * b); c.set_line_width(3); c.move_to(X(1963), yb - 50); c.line_to(X(1963), Y(1.82)); c.stroke()
    if mark and labels:
        m = ease_out(prog(lt, min(dur * 0.55, 4.0) + 0.2, min(dur * 0.55, 4.0) + 0.9))
        if m > 0:
            v = _pulse_at(mark); x, y = X(mark), Y(v)
            c.set_source_rgba(*BLUE, m); c.set_line_width(4); c.set_dash([10, 8])
            c.move_to(x, yb); c.line_to(x, y); c.line_to(xa, y); c.stroke(); c.set_dash([])
            c.new_sub_path(); c.arc(x, y, 16, 0, 2 * math.pi); c.set_source_rgba(*BLUE, m); c.fill()
            sc.text(c, f"A CELL BORN IN {mark}", x + 30, y - 40, 40, sc.HEAD, (*BLUE, m), track=1)


# lifespans on a log time scale: (label, days, colour)  (Sender & Milo 2021; Spalding 2005/2008; Bergmann 2009)
LIFE = [("GUT LINING", 4, BLUE), ("SKIN", 30, BLUE), ("RED BLOOD CELLS", 120, BLUE),
        ("BONE", 3650, GOLD), ("FAT CELLS", 3650, GOLD), ("HEART MUSCLE", None, RED),
        ("BRAIN CORTEX", None, RED), ("EYE LENS CORE", None, RED)]


def lifespans(c, lt, dur, key="year", labels=True, upto=None):
    """How long each kind of cell lasts before it is replaced, on a log scale from a day to a lifetime."""
    xa, xb = 640, 1700
    life = 80 * 365.0
    X = lambda d: xa + (xb - xa) * math.log10(max(d, 1)) / math.log10(life)
    rows = LIFE if upto is None else LIFE[:upto]
    a0 = ease_out(prog(lt, 0.0, 0.5))
    y0, dy = 250, 92
    if labels:
        for d, lab in ((1, "1 DAY"), (30, "1 MONTH"), (365, "1 YEAR"), (3650, "10 YEARS"), (life, "A LIFETIME")):
            x = X(d)
            c.set_source_rgba(*sc.SUB, 0.35 * a0); c.set_line_width(2); c.move_to(x, y0 - 50); c.line_to(x, y0 + dy * len(LIFE) - 40); c.stroke()
            sc.text(c, lab, x, y0 - 70, 30, sc.HEAD, (*sc.SUB, a0), align="c", track=2)
    for i, (lab, d, col) in enumerate(rows):
        y = y0 + i * dy
        a = ease_out(prog(lt, 0.3 + 0.38 * i, 0.9 + 0.38 * i))
        if a <= 0:
            continue
        end = X(d) if d else xb
        c.set_source_rgba(*col, 0.92); c.rectangle(xa, y - 26, (end - xa) * a, 52); c.fill()
        if labels:
            sc.text(c, lab, xa - 30, y + 14, 40, sc.HEAD, (*sc.INK, a), align="r")
            if d is None and a > 0.95:
                sc.text(c, "NEVER OR BARELY REPLACED", xb - 16, y + 12, 28, sc.HEAD, (0.06, 0.08, 0.16, 1.0), align="r", track=1)


VIZ = {"atom": atom, "repel": repel, "foil": foil, "slice": year_slice, "logline": logline, "memdots": memdots,
       "friction": friction, "pulse": pulse, "lifespans": lifespans}


def draw(c, name, lt, dur, key, quiet=False, **opts):
    """quiet=True: a dimmed, label-free backdrop for beats that carry their own text (equations, titles).
    Full scenes from lf_rings are never dimmed (quiet only hides their labels); opts go to the scene."""
    import lf_rings, lf_volcano, lf_vision, lf_gravity, lf_radio, lf_ice, lf_sponge, lf_net, lf_memory, lf_moon, lf_bolt, lf_sunout, lf_tickle, lf_hole, lf_crash, lf_spin, lf_sleep, lf_flood, lf_stars, lf_asteroid, lf_panfire, lf_storm, lf_voice, lf_mercury, lf_coin, lf_hibernate, lf_acid, lf_oxygen, lf_taller, lf_betel, lf_parker, lf_mosq, lf_glass, lf_amazon, lf_cry
    for mod in (lf_rings, lf_volcano, lf_vision, lf_gravity, lf_radio, lf_ice, lf_sponge, lf_net, lf_memory, lf_moon, lf_bolt, lf_sunout, lf_tickle, lf_hole, lf_crash, lf_spin, lf_sleep, lf_flood, lf_stars, lf_asteroid, lf_panfire, lf_storm, lf_voice, lf_mercury, lf_coin, lf_hibernate, lf_acid, lf_oxygen, lf_taller, lf_betel, lf_parker, lf_mosq, lf_glass, lf_amazon, lf_cry):
        if name in mod.VIZ:
            mod.VIZ[name](c, lt, dur, key, labels=not quiet, **opts)
            return
    f = VIZ.get(name)
    if not f:
        return
    if quiet:
        c.push_group(); f(c, lt, dur, key, labels=False); c.pop_group_to_source(); c.paint_with_alpha(0.45)
    else:
        f(c, lt, dur, key, **opts)
