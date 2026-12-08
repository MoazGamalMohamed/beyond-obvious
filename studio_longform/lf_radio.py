# -*- coding: utf-8 -*-
"""Radioactivity visuals drawn in cairo (used by topics/bo_radioactive.py via viz=..., options in vopt={...}).

  counter   - a body with its decays flashing inside it (gold = potassium-40, teal = carbon-14) and a running
              count at about 7,000 a second. vopt split=True adds the two-source legend.
  decay     - a potassium-40 nucleus (19 protons, 21 neutrons). branch="beta": a neutron turns into a proton and
              an electron shoots out, stopping within millimetres (-> calcium-40). branch="gamma": the nucleus
              swallows one of its own electrons and a gamma ray flies out through the skin (-> argon-40).
  halflife  - potassium-40 left on Earth from its formation 4.5 billion years ago to today, halving every
              1.25 billion years: Earth started with about 12 times today's amount.
  muons     - muon tracks raining down (sped up): about one through a thumbnail a minute, hundreds through a body.
  muonrace  - a muon made 15 km up: without relativity it decays after ~0.7 km; with it, it reaches the ground.
  radon     - a house on uranium-bearing rock: radon gas seeps up through floor cracks and builds up indoors.
              vopt fix=True adds a vent pipe and fan that draw the gas out from under the floor.
  shower    - a cosmic ray (a proton) strikes the upper atmosphere above the curved Earth and sets off a branching
              shower; the hadrons die out high up, the muons keep going to the ground.
  c14       - how carbon-14 is made: a neutron from a shower hits nitrogen-14 (7 p, 7 n), which becomes carbon-14
              (6 p, 8 n) and spits out a proton.
  doses     - everyday doses on a log scale (mSv): a US coast-to-coast flight, a chest X-ray, your own body for a
              year, natural background for a year, a chest CT. vopt upto=N shows the first N rows.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
TEAL = (0.20, 0.82, 0.75)
RED = (1.00, 0.36, 0.30)
BLUE = (0.45, 0.70, 1.00)
VIOLET = (0.78, 0.62, 1.00)
GREY = (0.62, 0.66, 0.74)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _ball(c, x, y, r, col, a=1.0):
    """A shaded sphere (nucleon, electron)."""
    g = cairo.RadialGradient(x - r * 0.35, y - r * 0.35, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, min(1, col[0] + 0.35), min(1, col[1] + 0.35), min(1, col[2] + 0.35), a)
    g.add_color_stop_rgba(1, col[0] * 0.55, col[1] * 0.55, col[2] * 0.55, a)
    c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _num(n):
    return "{:,}".format(int(n))


# ------------------------------------------------------------------ the body outline (front view)
def _body_path(c, x, y, s):
    """A simple standing person, feet at (x, y), height ~ 620*s."""
    c.new_path()
    c.arc(x, y - 560 * s, 58 * s, 0, 2 * math.pi)                                      # head
    _rrect(c, x - 95 * s, y - 490 * s, 190 * s, 260 * s, 60 * s)                         # torso
    for ax in (x + 97 * s, x - 127 * s):                                                # arms
        c.new_sub_path(); _rrect(c, ax, y - 480 * s, 30 * s, 240 * s, 15 * s)
    _rrect(c, x - 88 * s, y - 250 * s, 82 * s, 250 * s, 30 * s)                          # legs
    _rrect(c, x + 6 * s, y - 250 * s, 82 * s, 250 * s, 30 * s)


def _in_body(px, py, x, y, s):
    if (px - x) ** 2 + (py - (y - 560 * s)) ** 2 < (54 * s) ** 2: return True
    if abs(px - x) < 90 * s and y - 485 * s < py < y - 235 * s: return True
    if (abs(px - x - 47 * s) < 36 * s or abs(px - x + 47 * s) < 36 * s) and y - 250 * s < py < y - 10 * s: return True
    if abs(abs(px - x) - 110 * s) < 12 * s and y - 470 * s < py < y - 250 * s: return True
    return False


def _body(c, x, y, s, a=1.0, col=BLUE):
    c.save()
    _body_path(c, x, y, s)
    c.set_source_rgba(col[0] * 0.25, col[1] * 0.3, col[2] * 0.45, 0.55 * a); c.fill_preserve()
    c.set_source_rgba(*col, 0.9 * a); c.set_line_width(5); c.stroke()
    c.restore()


def _flashes(c, lt, x, y, s, rate=60, life=0.3, seed=1, mix=0.57, a=1.0, mask=None):
    """Decay flashes inside the body: rate per second on screen, each fading over `life` seconds."""
    fps = 30.0
    b1 = int(lt * fps)
    for b in range(max(0, b1 - int(life * fps) - 1), b1 + 1):
        rng = random.Random(seed * 100003 + b)
        n = int(rate / fps) + (1 if rng.random() < (rate / fps) % 1 else 0)
        for _ in range(n):
            for _try in range(12):
                px = x + rng.uniform(-130, 130) * s; py = y - rng.uniform(0, 620) * s
                if (mask or _in_body)(px, py, x, y, s): break
            age = lt - b / fps - rng.uniform(0, 1 / fps)
            if age < 0 or age > life: continue
            k = 1 - age / life
            col = GOLD if rng.random() < mix else TEAL
            _glow(c, px, py, (10 + 16 * (1 - k)) * s * 1.6, col, 0.85 * k * a)
            c.new_path(); c.arc(px, py, 3.2 * s * 1.4, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.9, k * a); c.fill()


def counter(c, lt, dur, key="hour", labels=True, split=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    bx, by, s = W * 0.30, H * 0.86, 1.18
    _glow(c, bx, by - 330 * s, 520, BLUE, 0.10 * a)
    _body(c, bx, by, s, a)
    _flashes(c, lt, bx, by, s, rate=70, a=a)
    if not labels: return
    x0 = W * 0.52
    _t(c, "INSIDE YOU, RIGHT NOW", x0, H * 0.20, 40, (*sc.SUB, a), align="l")
    n = 7000 * max(0.0, lt - 0.3)
    _t(c, _num(n), x0, H * 0.20 + 150, 140, (*acc, a), align="l")
    _t(c, "ATOMS HAVE GONE OFF", x0, H * 0.20 + 215, 46, (*sc.INK, a), align="l")
    _t(c, "SINCE THIS SHOT BEGAN", x0, H * 0.20 + 268, 46, (*sc.INK, a), align="l")
    if split:
        for i, (col, lab, val) in enumerate(((GOLD, "POTASSIUM-40", "ABOUT 4,000 A SECOND"), (TEAL, "CARBON-14", "ABOUT 3,000 A SECOND"))):
            q = ease_out(prog(lt, 1.0 + 0.6 * i, 1.6 + 0.6 * i))
            if q <= 0: continue
            yy = H * 0.20 + 370 + 92 * i
            _glow(c, x0 + 18, yy - 14, 30, col, 0.9 * q)
            c.new_path(); c.arc(x0 + 18, yy - 14, 9, 0, 2 * math.pi); c.set_source_rgba(1, 1, 0.9, q); c.fill()
            _t(c, lab, x0 + 60, yy, 40, (*col, q), align="l")
            _t(c, val, x0 + 60, yy + 40, 30, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ decay: one potassium-40 nucleus
def _nucleons(seed=4, Z=19, N=21, r=26):
    """Packed positions for Z protons + N neutrons (golden-angle spiral, shuffled types)."""
    rng = random.Random(seed)
    pts = []
    for i in range(Z + N):
        rr = r * 0.95 * math.sqrt(i + 0.5)
        ang = i * 2.39996
        pts.append((rr * math.cos(ang), rr * math.sin(ang) * 0.96))
    kinds = ["p"] * Z + ["n"] * N; rng.shuffle(kinds)
    order = sorted(range(len(pts)), key=lambda i: -math.hypot(*pts[i]))       # far ones first (painter's order)
    return [(pts[i], kinds[i]) for i in order]


def _nucleus(c, x, y, lt, flip_idx=None, flip_to=None, flip_t=0.0, flash=0.0, r=26, a=1.0):
    nuc = _nucleons(r=r)
    _glow(c, x, y, r * 9, GOLD, (0.22 + 0.6 * flash) * a)
    for i, ((px, py), k) in enumerate(nuc):
        jx = 1.6 * math.sin(lt * 7 + i * 1.3); jy = 1.6 * math.cos(lt * 6 + i * 2.1)
        kk = k
        if flip_idx is not None and i == flip_idx and flip_t > 0.5: kk = flip_to
        col = RED if kk == "p" else GREY
        _ball(c, x + px + jx, y + py + jy, r, col, a)
        if flip_idx is not None and i == flip_idx and 0 < flip_t < 1:
            _glow(c, x + px, y + py, r * 3.2, (1, 1, 0.9), 0.9 * math.sin(flip_t * math.pi) * a)


def decay(c, lt, dur, key="year", labels=True, branch="beta"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    nx, ny = W * 0.30, H * 0.44
    nuc = _nucleons()
    t_ev = 1.4                                                     # the moment it goes off
    if branch == "beta":
        flip_i = next(i for i, (_, k) in enumerate(nuc) if k == "n" and abs(nuc[i][0][0]) < 60 and abs(nuc[i][0][1]) < 60)
        ft = prog(lt, t_ev - 0.3, t_ev + 0.3)
        _nucleus(c, nx, ny, lt, flip_idx=flip_i, flip_to="p", flip_t=ft, flash=math.exp(-6 * max(0, lt - t_ev)) if lt > t_ev else 0, a=a)
        if lt > t_ev:                                              # the electron: fast, then slowing to a stop in a wiggly track
            q = ease_out(prog(lt, t_ev, t_ev + 2.2))
            rng = random.Random(9); pts = [(nx + 150, ny)]
            for k in range(28):
                px, py = pts[-1]
                pts.append((px + 26 - 0.55 * k, py + rng.uniform(-18, 18)))
            m = max(1, int(q * (len(pts) - 1)))
            c.new_path(); c.move_to(*pts[0])
            for p in pts[1:m + 1]: c.line_to(*p)
            c.set_source_rgba(*BLUE, 0.85 * a); c.set_line_width(5); c.set_line_join(1); c.stroke()
            ex, ey = pts[m]
            _glow(c, ex, ey, 40, BLUE, 0.9 * a); _ball(c, ex, ey, 11, BLUE, a)
            if labels:
                b = ease_out(prog(lt, t_ev + 0.6, t_ev + 1.2))
                _t(c, "ELECTRON (BETA PARTICLE)", ex, ey - 60, 36, (*BLUE, b))
                b2 = ease_out(prog(lt, t_ev + 2.2, t_ev + 2.8))
                c.new_path(); c.set_source_rgba(*sc.SUB, b2); c.set_line_width(3)
                c.move_to(nx + 150, ny + 90); c.line_to(ex, ny + 90); c.stroke()
                for xx in (nx + 150, ex): c.move_to(xx, ny + 78); c.line_to(xx, ny + 102); c.stroke()
                _t(c, "STOPS WITHIN A FEW MILLIMETRES", (nx + 150 + ex) / 2, ny + 140, 32, (*sc.SUB, b2))
        name = "POTASSIUM-40" if lt < t_ev + 0.2 else "CALCIUM-40"
        sub = "19 PROTONS · 21 NEUTRONS" if lt < t_ev + 0.2 else "20 PROTONS · 20 NEUTRONS"
        odds = "9 TIMES IN 10"
    else:
        flash = math.exp(-5 * max(0, lt - t_ev)) if lt > t_ev else 0
        _nucleus(c, nx, ny, lt, flash=flash, a=a)
        if lt < t_ev:                                              # one of its own electrons spirals in
            q = prog(lt, 0.2, t_ev)
            ang = 5.5 * q + 0.6; rr = lerp(260, 40, ease(q))
            ex, ey = nx + rr * math.cos(ang), ny + rr * math.sin(ang) * 0.8
            _glow(c, ex, ey, 34, BLUE, 0.8 * a); _ball(c, ex, ey, 10, BLUE, a)
            if labels: _t(c, "ONE OF ITS OWN ELECTRONS FALLS IN", nx + 200, ny - 140, 32, (*BLUE, a * ease_out(prog(lt, 0.3, 0.8)) * (1 - prog(lt, t_ev + 0.6, t_ev + 1.0))), align="l")
        skin = W * 0.70
        c.new_path(); c.set_source_rgba(1.0, 0.72, 0.62, 0.55 * a); c.set_line_width(10)   # the skin, side on
        c.move_to(skin, H * 0.10); c.curve_to(skin - 20, H * 0.35, skin + 20, H * 0.55, skin, H * 0.80); c.stroke()
        if labels:
            _t(c, "INSIDE YOU", skin - 30, H * 0.14, 32, (1.0, 0.78, 0.70, 0.85 * a), align="r")
            _t(c, "OUTSIDE", skin + 30, H * 0.14, 32, (*sc.SUB, 0.85 * a), align="l")
        if lt > t_ev:                                              # gamma ray: a wave packet that keeps going
            head = nx + 120 + 700 * (lt - t_ev)
            tail = max(nx + 120, head - 900)
            c.new_path()
            xx = tail
            while xx <= head:
                env = math.sin(math.pi * (xx - tail) / max(1, head - tail))
                yy = ny + 34 * env * math.sin((xx - head) * 0.11)
                (c.move_to if xx == tail else c.line_to)(xx, yy); xx += 4
            c.set_source_rgba(*VIOLET, 0.95 * a); c.set_line_width(6); c.stroke()
            _glow(c, min(head, W + 50), ny, 70, VIOLET, 0.5 * a)
            if labels:
                b = ease_out(prog(lt, t_ev + 0.5, t_ev + 1.1))
                _t(c, "GAMMA RAY", min(head - 120, W - 260), ny - 70, 44, (*VIOLET, b))
                b2 = ease_out(prog(lt, t_ev + 1.3, t_ev + 1.9))
                _t(c, "PASSES STRAIGHT OUT OF YOUR BODY", skin + 40, ny + 130, 32, (*sc.INK, b2), align="l")
        name = "POTASSIUM-40" if lt < t_ev + 0.2 else "ARGON-40"
        sub = "19 PROTONS · 21 NEUTRONS" if lt < t_ev + 0.2 else "18 PROTONS · 22 NEUTRONS"
        odds = "1 TIME IN 10"
    if labels:
        _t(c, name, nx, H * 0.15, 54, (*acc, a))
        _t(c, sub, nx, H * 0.15 + 48, 30, (*sc.SUB, a))
        _t(c, odds, nx, ny + 250, 40, (*sc.INK, a * ease_out(prog(lt, 0.4, 1.0))))
        for i, (col, lab) in enumerate(((RED, "PROTON"), (GREY, "NEUTRON"))):
            yy = ny + 320 + 0 * i; xx = nx - 170 + 210 * i
            _ball(c, xx, yy - 12, 14, col, a); _t(c, lab, xx + 26, yy, 28, (*sc.SUB, a), align="l")


# ------------------------------------------------------------------ halflife: 4.5 billion years of potassium-40
def halflife(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, yb, yt = 260, W - 200, H * 0.74, H * 0.22
    T, HL = 4.54, 1.248
    q = ease(prog(lt, 0.6, 3.6))
    c.new_path(); c.set_source_rgba(*sc.SUB, 0.8 * a); c.set_line_width(4)
    c.move_to(x0, yt - 20); c.line_to(x0, yb); c.line_to(x1 + 20, yb); c.stroke()
    # area under the decay curve, revealed left to right
    xr = lerp(x0, x1, q)
    c.save(); c.rectangle(x0, 0, max(1, xr - x0), H); c.clip()
    c.new_path(); c.move_to(x0, yb)
    for i in range(201):
        tt = T * i / 200; v = 2 ** (-tt / HL)
        c.line_to(lerp(x0, x1, i / 200), lerp(yb, yt, v))
    c.line_to(x1, yb); c.close_path()
    g = cairo.LinearGradient(0, yt, 0, yb); g.add_color_stop_rgba(0, *acc, 0.75 * a); g.add_color_stop_rgba(1, *acc, 0.15 * a)
    c.set_source(g); c.fill()
    c.restore()
    # half-life ticks
    for k in range(1, 4):
        tt = HL * k
        xx = lerp(x0, x1, tt / T); v = 2 ** (-k)
        b = ease_out(prog(lt, 0.6 + 3.0 * tt / T, 0.9 + 3.0 * tt / T))
        if b <= 0: continue
        c.new_path(); c.set_source_rgba(*sc.INK, 0.6 * b); c.set_line_width(3); c.set_dash([10, 8])
        c.move_to(xx, yb); c.line_to(xx, lerp(yb, yt, v)); c.stroke(); c.set_dash([])
        if labels: _t(c, ("HALF", "A QUARTER", "AN EIGHTH")[k - 1], xx, lerp(yb, yt, v) - 18, 30, (*sc.INK, b))
    if labels:
        _t(c, "POTASSIUM-40 ON EARTH", x0, yt - 60, 44, (*sc.INK, a), align="l")
        _t(c, "HALF-LIFE: 1.25 BILLION YEARS", x1, yt - 60, 40, (*acc, a), align="r")
        _t(c, "EARTH FORMS", x0, yb + 50, 32, (*sc.SUB, a), align="l")
        _t(c, "4.5 BILLION YEARS AGO", x0, yb + 86, 28, (*sc.SUB, a), align="l")
        b = ease_out(prog(lt, 3.6, 4.2))
        _t(c, "TODAY", x1, yb + 50, 32, (*sc.SUB, a), align="r")
        if b > 0:
            yv = lerp(yb, yt, 2 ** (-T / HL))
            c.new_path(); c.arc(x1, yv, 10, 0, 2 * math.pi); c.set_source_rgba(*acc, b); c.fill()
            _t(c, "TODAY: ABOUT 1/12 OF THE START", x1, yv - 90, 36, (*acc, b), align="r")


# ------------------------------------------------------------------ muons: rain from space
def _track(c, x, ytop, ybot, head_y, col, a, w=4):
    c.new_path(); c.move_to(x, max(ytop, head_y - 260)); c.line_to(x, min(ybot, head_y))
    g = cairo.LinearGradient(0, head_y - 260, 0, head_y)
    g.add_color_stop_rgba(0, *col, 0); g.add_color_stop_rgba(1, *col, 0.95 * a)
    c.set_source(g); c.set_line_width(w); c.stroke()


def muons(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    # left: a thumb seen from above, 1 cm^2 marked
    tx, ty = W * 0.27, H * 0.52
    c.save(); c.translate(tx, ty)
    _rrect(c, -110, -170, 220, 380, 100); c.set_source_rgba(0.86, 0.66, 0.54, a); c.fill()
    _rrect(c, -70, -150, 140, 150, 60); c.set_source_rgba(0.98, 0.86, 0.82, a); c.fill_preserve()
    c.set_source_rgba(0.70, 0.50, 0.44, a); c.set_line_width(4); c.stroke()
    c.restore()
    # thumbnail hits: about one a minute, shown sped up (one every ~4 s)
    for k in range(6):
        t0 = 1.2 + 4.0 * k
        if t0 - 0.4 <= lt <= t0 + 0.5:
            hy = lerp(H * 0.05, ty + 60, prog(lt, t0 - 0.4, t0 + 0.1))
            _track(c, tx + 18 - 12 * k, H * 0.05, H * 0.86, hy, acc, a, w=6)
            if lt > t0: _glow(c, tx + 18 - 12 * k, ty - 75, 60, acc, 0.9 * (1 - prog(lt, t0, t0 + 0.5)) * a)
    # right: a whole person, many tracks
    bx, by, s = W * 0.70, H * 0.86, 0.95
    _body(c, bx, by, s, a)
    rng = random.Random(3)
    for k in range(70):
        x = bx + rng.uniform(-150, 150); per = rng.uniform(1.4, 2.6); ph = rng.uniform(0, per)
        hy = lerp(H * 0.02, H * 0.95, ((lt + ph) % per) / (per * 0.35))
        if hy < H * 0.95: _track(c, x, H * 0.02, H * 0.95, hy, BLUE, 0.7 * a, w=3)
    if labels:
        _t(c, "YOUR THUMBNAIL", tx, H * 0.14, 44, (*sc.INK, a))
        _t(c, "ABOUT ONE MUON A MINUTE", tx, H * 0.14 + 46, 32, (*acc, a))
        _t(c, "YOUR WHOLE BODY", bx, H * 0.14, 44, (*sc.INK, a))
        _t(c, "HUNDREDS A MINUTE", bx, H * 0.14 + 46, 32, (*BLUE, a))
        _t(c, "SPED UP", W / 2, H * 0.80, 30, (*sc.SUB, a))


def muonrace(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    ytop, ybot = H * 0.18, H * 0.80
    km = lambda h: lerp(ybot, ytop, h / 15.0)
    ax = W * 0.18
    c.new_path(); c.set_source_rgba(*sc.SUB, 0.8 * a); c.set_line_width(4); c.move_to(ax, ytop - 10); c.line_to(ax, ybot); c.stroke()
    for h in (0, 5, 10, 15):
        c.move_to(ax - 14, km(h)); c.line_to(ax, km(h)); c.stroke()
        if labels: _t(c, "%d KM" % h, ax - 26, km(h) + 12, 30, (*sc.SUB, a), align="r")
    c.new_path(); c.set_source_rgba(0.30, 0.55, 0.35, 0.8 * a); c.rectangle(ax, ybot, W * 0.76, 14); c.fill()   # the ground
    cols = ((W * 0.42, "WITHOUT RELATIVITY", RED, 0.66), (W * 0.74, "WITH RELATIVITY", acc, 15.0))
    q = prog(lt, 0.8, 4.0)
    for x, lab, col, reach in cols:
        h = 15.0 - 15.0 * ease(q)
        dead = 15.0 - h > reach
        hh = max(h, 15.0 - reach) if dead else h
        y = km(hh)
        c.new_path(); c.set_source_rgba(*col, 0.5 * a); c.set_line_width(5); c.set_dash([14, 10])
        c.move_to(x, km(15)); c.line_to(x, y); c.stroke(); c.set_dash([])
        if dead:
            k = prog(lt, 0.8 + (reach / 15.0) * 3.2, 1.4 + (reach / 15.0) * 3.2)
            for j in range(8):
                ang = j * math.pi / 4
                c.new_path(); c.set_source_rgba(*col, (1 - k) * a); c.set_line_width(4)
                c.move_to(x + 18 * math.cos(ang), y + 18 * math.sin(ang)); c.line_to(x + (18 + 50 * k) * math.cos(ang), y + (18 + 50 * k) * math.sin(ang)); c.stroke()
            if labels:
                b = ease_out(prog(lt, 1.6, 2.2))
                _t(c, "GONE AFTER ~0.7 KM", x + 40, y + 12, 34, (*col, b), align="l")
        else:
            _glow(c, x, y, 46, col, 0.9 * a); _ball(c, x, y, 12, col, a)
            if labels and h <= 0.05:
                b = ease_out(prog(lt, 4.0, 4.6))
                _t(c, "REACHES THE GROUND", x + 40, ybot - 20, 34, (*col, b), align="l")
        if labels: _t(c, lab, x, ytop - 40, 36, (*col, a))
    if labels: _t(c, "MADE HERE", ax + 40, km(15) - 16, 30, (*sc.INK, a), align="l")


# ------------------------------------------------------------------ radon: the gas under the floor
def radon(c, lt, dur, key="million", labels=True, fix=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.50                                                  # ground level
    c.new_path(); c.rectangle(0, gy, W, H - gy); c.set_source_rgba(0.30, 0.22, 0.17, a); c.fill()
    c.new_path(); c.rectangle(0, gy + 230, W, H - gy - 230); c.set_source_rgba(0.24, 0.24, 0.27, a); c.fill()   # bedrock
    rng = random.Random(5)
    U = [(rng.uniform(40, W - 40), rng.uniform(gy + 250, H - 30)) for _ in range(46)]
    for (ux, uy) in U:                                             # uranium specks in the rock
        _glow(c, ux, uy, 16, GOLD, (0.35 + 0.25 * math.sin(lt * 3 + ux)) * a)
    hx0, hx1 = W * 0.36, W * 0.70; floor = gy + 170
    c.new_path(); c.rectangle(hx0, gy - 330, hx1 - hx0, 330); c.set_source_rgba(0.90, 0.86, 0.78, a); c.fill()     # house
    c.new_path(); c.move_to(hx0 - 40, gy - 330); c.line_to((hx0 + hx1) / 2, gy - 500); c.line_to(hx1 + 40, gy - 330); c.close_path()
    c.set_source_rgba(0.62, 0.24, 0.20, a); c.fill()
    c.new_path(); c.rectangle(hx0 + 20, gy, hx1 - hx0 - 40, floor - gy); c.set_source_rgba(0.62, 0.60, 0.58, a); c.fill()  # basement
    c.new_path(); c.rectangle(hx0 + 10, floor, hx1 - hx0 - 20, 22); c.set_source_rgba(0.50, 0.50, 0.52, a); c.fill()      # slab
    cracks = (hx0 + 120, hx0 + 330, hx1 - 150)
    for cx in cracks:
        c.new_path(); c.move_to(cx, floor); c.line_to(cx + 8, floor + 8); c.line_to(cx - 4, floor + 14); c.line_to(cx + 4, floor + 22)
        c.set_source_rgba(0.12, 0.12, 0.14, a); c.set_line_width(4); c.stroke()
    for wx in (hx0 + 70, hx1 - 170):                               # windows
        c.new_path(); c.rectangle(wx, gy - 260, 100, 90); c.set_source_rgba(0.55, 0.75, 0.95, a); c.fill()
    # gas puffs: rise from the rock; under the house they come through the cracks and collect in the basement
    vent = fix and lt > 1.2
    build = clamp(prog(lt, 0.4, 5.0) * (1.0 - (ease(prog(lt, 1.6, 4.0)) if fix else 0.0)), 0, 1)
    rng = random.Random(8)
    for i in range(120):
        sx = rng.uniform(40, W - 40); per = rng.uniform(3.0, 5.0); ph = rng.uniform(0, per)
        f = ((lt + ph) % per) / per
        under = hx0 + 20 < sx < hx1 - 20
        if under:
            cx = min(cracks, key=lambda v: abs(v - sx))
            if vent:                                               # drawn sideways to the pipe below the slab
                px = lerp(sx, hx1 - 40, f); py = floor + 40
            elif f < 0.5:
                px = lerp(sx, cx, f / 0.5); py = lerp(H - 40, floor + 10, f / 0.5)
            else:
                px = cx + (sx - cx) * 0.4 * (f - 0.5) + 60 * math.sin(i + lt); py = lerp(floor - 10, gy + 20, (f - 0.5) * 2)
            al = 0.75 * a
        else:
            px = sx + 20 * math.sin(lt + i); py = lerp(H - 40, gy - 200, f)
            al = 0.75 * a * (1 - clamp((gy - py) / 200, 0, 1))      # outdoors: dilutes and blows away
        _glow(c, px, py, 16, (0.70, 1.0, 0.75), al)
    # what collects indoors
    if build > 0:
        c.new_path(); c.rectangle(hx0 + 20, gy, hx1 - hx0 - 40, floor - gy)
        c.set_source_rgba(0.55, 0.95, 0.62, 0.30 * build * a); c.fill()
    if fix:
        b = ease_out(prog(lt, 0.4, 1.0))
        px = hx1 - 40
        c.new_path(); c.set_source_rgba(0.85, 0.88, 0.92, b * a); c.set_line_width(22)
        c.move_to(px, floor + 40); c.line_to(px, gy - 360); c.stroke()
        c.new_path(); c.arc(px, gy - 220, 28, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.34, 0.40, b * a); c.fill()
        for j in range(3):                                          # spinning fan blades
            ang = lt * 9 + j * 2 * math.pi / 3
            c.new_path(); c.move_to(px, gy - 220); c.line_to(px + 24 * math.cos(ang), gy - 220 + 24 * math.sin(ang))
            c.set_source_rgba(0.95, 0.95, 0.98, b * a); c.set_line_width(6); c.stroke()
        for k in range(6):                                          # vented out above the roof
            f = ((lt * 0.8 + k / 6.0) % 1.0)
            _glow(c, px + 30 * math.sin(k + lt), lerp(gy - 380, gy - 560, f), 18, (0.70, 1.0, 0.75), 0.7 * (1 - f) * b * a)
    if labels:
        _t(c, "URANIUM IN THE ROCK", W * 0.18, H - 40, 32, (*GOLD, a))
        _t(c, "RADON GAS", W * 0.14, gy - 60, 36, (0.70, 1.0, 0.75, a))
        b = ease_out(prog(lt, 1.6, 2.2))
        if not fix:
            _t(c, "SEEPS IN THROUGH CRACKS", hx1 + 60, floor + 10, 32, (*sc.INK, b), align="l")
            _t(c, "AND BUILDS UP INDOORS", hx1 + 60, floor + 50, 32, (*sc.INK, b), align="l")
        else:
            _t(c, "A FAN AND A PIPE", hx1 + 60, gy - 220, 34, (*acc, b), align="l")
            _t(c, "VENT IT OUTSIDE", hx1 + 60, gy - 180, 34, (*acc, b), align="l")


# ------------------------------------------------------------------ shower: a cosmic ray hits the atmosphere
def shower(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    R_, cx, cy = 5200, W / 2, H * 0.86 + 5200                       # the curved Earth
    g = cairo.RadialGradient(cx, cy, R_ - 10, cx, cy, R_ + 260)    # atmosphere glow
    g.add_color_stop_rgba(0, 0.30, 0.55, 1.0, 0.55 * a); g.add_color_stop_rgba(1, 0.30, 0.55, 1.0, 0.0)
    c.new_path(); c.arc(cx, cy, R_ + 260, 0, 2 * math.pi); c.set_source(g); c.fill()
    c.new_path(); c.arc(cx, cy, R_, 0, 2 * math.pi)
    g2 = cairo.LinearGradient(0, H * 0.84, 0, H); g2.add_color_stop_rgba(0, 0.10, 0.22, 0.40, a); g2.add_color_stop_rgba(1, 0.04, 0.08, 0.16, a)
    c.set_source(g2); c.fill()
    hx, hy = W * 0.52, H * 0.30                                      # first collision, high up
    t_hit = 1.2
    q = prog(lt, 0.2, t_hit)
    sx, sy = W * 0.80, -60
    px, py = lerp(sx, hx, ease(q)), lerp(sy, hy, ease(q))
    c.new_path(); c.move_to(lerp(sx, hx, max(0, ease(q) - 0.35)), lerp(sy, hy, max(0, ease(q) - 0.35))); c.line_to(px, py)
    c.set_source_rgba(*GOLD, 0.95 * a); c.set_line_width(6); c.stroke()
    if lt < t_hit:
        _glow(c, px, py, 40, GOLD, 0.9 * a)
    else:
        _glow(c, hx, hy, 160, (1, 0.9, 0.7), 0.9 * math.exp(-3 * (lt - t_hit)) * a)
        rng = random.Random(4)

        def br(x, y, ang, depth, t0):
            L = 150 * (0.80 ** depth) * rng.uniform(0.8, 1.2)
            muon = depth >= 4
            ang = clamp(ang, math.pi / 2 - (0.45 if muon else 0.75), math.pi / 2 + (0.45 if muon else 0.75))
            if muon:
                L = (H * 0.86 - y) / max(0.3, math.sin(ang))
            k = prog(lt, t0, t0 + (1.2 if muon else 0.28))
            if k <= 0: return
            x2, y2 = x + L * math.cos(ang) * k, y + L * math.sin(ang) * k
            col = BLUE if muon else (1.0, 0.62, 0.30)
            fade = 1.0 if muon else 1 - 0.6 * prog(lt, t0 + 1.0, t0 + 2.5)
            c.new_path(); c.move_to(x, y); c.line_to(x2, y2)
            c.set_source_rgba(*col, 0.9 * a * fade); c.set_line_width(4 if muon else 5 - depth * 0.7); c.stroke()
            if k >= 1 and not muon:
                for _ in range(2):
                    br(x2, y2, ang + rng.uniform(-0.45, 0.45), depth + 1, t0 + 0.28)
        for i in range(3):
            br(hx, hy, math.pi / 2 + (i - 1) * 0.35, 0, t_hit + 0.05 * i)
    if labels:
        b = ease_out(prog(lt, 0.3, 0.8))
        _t(c, "COSMIC RAY", W * 0.95, H * 0.20, 40, (*GOLD, b), align="r")
        _t(c, "MOSTLY PROTONS FROM DEEP SPACE", W * 0.95, H * 0.20 + 40, 28, (*sc.SUB, b), align="r")
        b2 = ease_out(prog(lt, t_hit + 0.4, t_hit + 1.0))
        _t(c, "HITS THE AIR HIGH UP", hx - 60, hy - 40, 36, (*sc.INK, b2), align="r")
        b3 = ease_out(prog(lt, t_hit + 2.2, t_hit + 2.8))
        _t(c, "MUONS REACH THE GROUND", W * 0.05, H * 0.70, 34, (*BLUE, b3), align="l")


# ------------------------------------------------------------------ c14: nitrogen-14 becomes carbon-14
def _mini_nucleus(c, x, y, Z, N, lt, r=30, a=1.0, seed=2):
    rng = random.Random(seed)
    kinds = ["p"] * Z + ["n"] * N; rng.shuffle(kinds)
    pts = [(r * 0.95 * math.sqrt(i + 0.5) * math.cos(i * 2.39996), r * 0.95 * math.sqrt(i + 0.5) * math.sin(i * 2.39996)) for i in range(Z + N)]
    order = sorted(range(Z + N), key=lambda i: -math.hypot(*pts[i]))
    _glow(c, x, y, r * 7, GOLD, 0.18 * a)
    for i in order:
        _ball(c, x + pts[i][0] + 1.2 * math.sin(lt * 7 + i), y + pts[i][1] + 1.2 * math.cos(lt * 6 + i), r, RED if kinds[i] == "p" else GREY, a)


def c14(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    nx, ny = W * 0.50, H * 0.47
    t_hit = 1.3
    if lt < t_hit:                                                  # incoming neutron
        q = prog(lt, 0.2, t_hit)
        x = lerp(W * 0.06, nx - 150, ease(q))
        _glow(c, x, ny, 40, GREY, 0.6 * a); _ball(c, x, ny, 22, GREY, a)
        if labels: _t(c, "NEUTRON FROM A SHOWER", W * 0.04, ny - 80, 30, (*sc.INK, a * ease_out(prog(lt, 0.3, 0.8))), align="l")
        _mini_nucleus(c, nx, ny, 7, 7, lt, r=34, a=a)
        name, sub = "NITROGEN-14", "7 PROTONS · 7 NEUTRONS"
    else:
        f = math.exp(-5 * (lt - t_hit))
        _glow(c, nx, ny, 140, (1, 0.95, 0.85), 0.8 * f * a)
        _mini_nucleus(c, nx, ny, 6, 8, lt, r=34, a=a, seed=5)
        q = ease_out(prog(lt, t_hit, t_hit + 1.6))                 # the proton it spits out
        px, py = lerp(nx + 150, W * 0.86, q), lerp(ny, ny - 120, q)
        _glow(c, px, py, 40, RED, 0.6 * a); _ball(c, px, py, 22, RED, a)
        if labels: _t(c, "A PROTON FLIES OFF", px, py - 50, 30, (*sc.INK, a * ease_out(prog(lt, t_hit + 0.4, t_hit + 1.0))))
        name, sub = "CARBON-14", "6 PROTONS · 8 NEUTRONS"
        if labels:                                                  # where it goes next: the narration's chain
            for i, w in enumerate(["IN THE AIR", "INTO PLANTS", "INTO YOU"]):
                b = ease_out(prog(lt, t_hit + 2.6 + 0.9 * i, t_hit + 3.1 + 0.9 * i))
                x = W * (0.26 + 0.24 * i)
                _t(c, w, x, H * 0.86, 40, (*(acc if i == 2 else sc.INK), a * b))
                if i < 2:
                    b2 = ease_out(prog(lt, t_hit + 3.0 + 0.9 * i, t_hit + 3.4 + 0.9 * i))
                    _t(c, "→", x + W * 0.12, H * 0.86 + 4, 60, (*sc.SUB, a * b2), font=sc.BODY)
    if labels:
        _t(c, name, nx, H * 0.16, 54, (*acc, a))
        _t(c, sub, nx, H * 0.16 + 48, 30, (*sc.SUB, a))


# ------------------------------------------------------------------ doses: a log scale of everyday radiation
DOSES = [("FLIGHT ACROSS THE US", 0.035, None), ("CHEST X-RAY", 0.1, None), ("YOUR OWN BODY, FOR A YEAR", 0.3, "acc"),
         ("NATURAL BACKGROUND, A YEAR", 3.0, None), ("CHEST CT SCAN", 7.0, None)]


def doses(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0 = 720, W - 160, H * 0.18
    lo, hi = math.log10(0.01), math.log10(20)
    X = lambda v: lerp(x0, x1, (math.log10(v) - lo) / (hi - lo))
    rows = DOSES[:upto] if upto else DOSES
    rh = 104
    yb = y0 + rh * len(DOSES) + 10
    c.new_path(); c.set_source_rgba(*sc.SUB, 0.7 * a); c.set_line_width(3)
    c.move_to(x0, y0 - 20); c.line_to(x0, yb); c.line_to(x1, yb); c.stroke()
    for v, lab in ((0.01, "0.01"), (0.1, "0.1"), (1, "1"), (10, "10")):
        c.new_path(); c.set_source_rgba(*sc.SUB, 0.35 * a); c.set_line_width(2); c.set_dash([6, 8])
        c.move_to(X(v), y0 - 20); c.line_to(X(v), yb); c.stroke(); c.set_dash([])
        if labels: _t(c, lab, X(v), yb + 44, 30, (*sc.SUB, a))
    if labels: _t(c, "MILLISIEVERTS (mSv), LOG SCALE", (x0 + x1) / 2, yb + 92, 30, (*sc.SUB, a))
    for i, (lab, v, hl) in enumerate(rows):
        q = ease_out(prog(lt, 0.4 + 0.55 * i, 1.0 + 0.55 * i))
        if q <= 0: continue
        y = y0 + rh * i
        col = acc if hl else (0.80, 0.86, 0.95)
        _rrect(c, x0, y + 18, max(8, (X(v) - x0) * q), rh - 40, 14); c.set_source_rgba(*col, 0.9 * a * (0.55 + 0.45 * q)); c.fill()
        if labels:
            _t(c, lab, x0 - 30, y + 64, 34, (*(acc if hl else sc.INK), q * a), align="r")
            _t(c, ("%g" % v), X(v) + 16, y + 64, 32, (*col, q * a), align="l")


VIZ = {"counter": counter, "decay": decay, "halflife": halflife, "muons": muons, "muonrace": muonrace,
       "radon": radon, "doses": doses, "shower": shower, "c14": c14}
