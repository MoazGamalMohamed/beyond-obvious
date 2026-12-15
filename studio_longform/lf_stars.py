# -*- coding: utf-8 -*-
""""You are made of dead stars" visuals drawn in cairo (used by topics/bo_stars.py via viz=..., options in vopt={...}).

  bodymix     - what a human body is made of, by mass (oxygen 65 %, carbon 18 %, hydrogen 10 %, nitrogen 3 %,
                calcium 1.5 %, phosphorus 1 %, the rest 1.5 %). vopt origin=True colours each bar by where the
                element was made (Big Bang vs stars).
  atomcount   - about 7 x 10^27 atoms in a 70 kg body (lf_math), and about 6 in 10 of them are hydrogen.
  fusion      - four hydrogen nuclei fuse into one helium nucleus and a flash of energy: 4 H -> He + energy (lf_math).
  sunburn     - the Sun turns about 600 million tonnes of hydrogen into helium every second: a running counter.
  triplealpha - in a giant star's core (about 100 million degrees) three helium nuclei make one carbon nucleus,
                and one more helium turns carbon into oxygen. vopt step=1 carbon only.
  onion       - a massive star near the end: shells of hydrogen, helium, carbon, oxygen and neon, silicon, and an
                iron core. vopt upto=N shells drawn from the outside in.
  ironwall    - energy released per particle by fusion: it climbs from hydrogen to iron and stops. Iron is the end.
  collapse    - the iron core (about the size of Earth) falls in on itself in under a second to a ball about 20 km
                across, then the outer layers rebound outwards. vopt stage=1 collapse only.
  sntimeline  - supernovas people saw: 1054 (Crab, visible in daylight for 23 days), 1572 (Tycho), 1604 (Kepler),
                1987 (SN 1987A, neutrinos caught on Earth). vopt upto=N.
  origins     - "where your atoms were made": hydrogen = Big Bang; carbon and nitrogen = dying Sun-like stars;
                oxygen and calcium = exploding giant stars; iron = exploding stars of both kinds; gold = colliding
                neutron stars (probably). vopt upto=N.
  newsun      - a gas cloud enriched by dead stars collapses into the Sun and planets, 4.6 billion years ago.
                vopt stage=1 cloud only.
  bloodiron   - one haemoglobin molecule with four iron atoms; about 4 g of iron in an adult, about one small nail.
  safedist    - how close a supernova must be to hurt us (roughly 50 light-years) vs the nearest candidates.
  dsrecap     - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
ORANGE = (1.00, 0.54, 0.30)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
PINK = (1.00, 0.52, 0.66)
VIOLET = (0.70, 0.55, 1.00)
GREY = (0.60, 0.64, 0.72)
WHITE = (0.96, 0.97, 1.00)
BB = (0.55, 0.70, 1.00)            # Big Bang colour
STAR = (1.00, 0.70, 0.30)          # made-in-stars colour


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


def _stars(c, a, lt, seed=3, n=160):
    rnd = random.Random(seed)
    for i in range(n):
        x, y = rnd.random() * W, rnd.random() * H
        r = 0.8 + 1.8 * rnd.random() ** 3
        tw = 0.55 + 0.45 * math.sin(lt * (0.6 + rnd.random()) + i)
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.55 * tw * a); c.fill()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, *col, 0.9 * a); g.add_color_stop_rgba(0.35, *col, 0.35 * a); g.add_color_stop_rgba(1, *col, 0.0)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _nucleus(c, x, y, r, n_p, n_n, a, seed=1):
    """A small ball of protons (red) and neutrons (grey)."""
    rnd = random.Random(seed)
    parts = [RED] * n_p + [GREY] * n_n
    rnd.shuffle(parts)
    k = len(parts)
    rr = r * (0.0 if k == 1 else 0.55)
    for i, col in enumerate(parts):
        ang = 2 * math.pi * i / max(k, 1) + seed
        px, py = x + rr * math.cos(ang) * (0.6 + 0.4 * (i % 2)), y + rr * math.sin(ang) * (0.6 + 0.4 * (i % 2))
        c.arc(px, py, r * (0.55 if k > 1 else 0.9), 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 0.35 * a); c.set_line_width(2); c.stroke()


# ------------------------------------------------------------------ bodymix
BODY = [("OXYGEN", 65.0, "S"), ("CARBON", 18.0, "S"), ("HYDROGEN", 10.0, "B"), ("NITROGEN", 3.0, "S"),
        ("CALCIUM", 1.5, "S"), ("PHOSPHORUS", 1.0, "S"), ("EVERYTHING ELSE", 1.5, "S")]


def bodymix(c, lt, dur, key="hour", labels=True, origin=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.5 * a, lt)
    x0, y0, bw, rh = W * 0.30, H * 0.17, W * 0.50, 92
    if labels: _t(c, "WHAT YOU'RE MADE OF (BY WEIGHT)", W / 2, 110, 46, (*sc.INK, a))
    for i, (name, pct, src) in enumerate(BODY):
        q = ease(prog(lt, 0.3 + 0.35 * i, 1.0 + 0.35 * i))
        if q <= 0: continue
        y = y0 + rh * i
        col = (BB if src == "B" else STAR) if origin else acc
        _rrect(c, x0, y, bw, 62, 14); c.set_source_rgba(*GREY, 0.14 * q); c.fill()
        _rrect(c, x0, y, max(16, bw * pct / 65.0 * q), 62, 14); c.set_source_rgba(*col, 0.9 * q); c.fill()
        if labels:
            _t(c, name, x0 - 30, y + 46, 40, (*sc.INK, q), align="r")
            _t(c, ("%g %%" % pct), x0 + max(16, bw * pct / 65.0 * q) + 22, y + 46, 38, (*col, q), align="l")
    if origin and labels:
        q = ease_out(prog(lt, 2.6, 3.2))
        _rrect(c, W * 0.22, H * 0.86 - 40, 40, 40, 8); c.set_source_rgba(*BB, q); c.fill()
        _t(c, "MADE IN THE BIG BANG", W * 0.22 + 60, H * 0.86 - 6, 32, (*BB, q), align="l")
        _rrect(c, W * 0.56, H * 0.86 - 40, 40, 40, 8); c.set_source_rgba(*STAR, q); c.fill()
        _t(c, "MADE IN STARS", W * 0.56 + 60, H * 0.86 - 6, 32, (*STAR, q), align="l")


# ------------------------------------------------------------------ atomcount
def atomcount(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.5 * a, lt, seed=5)
    rnd = random.Random(9)
    cx, cy = W * 0.30, H * 0.50
    for i in range(220):                                # a swarm of atoms, about 6 in 10 hydrogen (blue)
        ang = rnd.random() * 2 * math.pi; rr = 330 * math.sqrt(rnd.random())
        x = cx + rr * math.cos(ang + 0.05 * lt); y = cy + rr * math.sin(ang + 0.05 * lt) * 0.9
        q = ease_out(prog(lt, 0.2 + i * 0.006, 0.5 + i * 0.006))
        col = BB if i % 10 < 6 else STAR
        c.arc(x, y, 9, 0, 2 * math.pi); c.set_source_rgba(*col, 0.85 * q); c.fill()
    if labels:
        q = ease_out(prog(lt, 0.8, 1.4))
        _t(c, "ATOMS IN ONE 70 KG PERSON", W * 0.70, H * 0.30, 40, (*sc.INK, q))
        _math(c, r"$\approx 7\times10^{27}$", W * 0.70, H * 0.44, 66, acc, q)
        q2 = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "ABOUT 6 IN 10 ARE HYDROGEN", W * 0.70, H * 0.62, 34, (*BB, q2))
        _t(c, "BUT HYDROGEN IS LIGHT: ONLY 10 % OF YOUR WEIGHT", W * 0.70, H * 0.69, 26, (*sc.SUB, q2), font=sc.BODY)


# ------------------------------------------------------------------ fusion
def fusion(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=7)
    cx, cy = W / 2, H * 0.46
    ph = (lt % 5.0) / 5.0
    m = ease(clamp((ph - 0.05) / 0.5, 0, 1))             # four protons squeezing together
    for k in range(4):
        ang = math.pi / 4 + k * math.pi / 2
        d = lerp(330, 0, m)
        if m < 1:
            _nucleus(c, cx + d * math.cos(ang), cy + d * math.sin(ang), 34, 1, 0, a)
    if m >= 1:
        f = clamp((ph - 0.55) / 0.25, 0, 1)
        _glow(c, cx, cy, 120 + 380 * f, GOLD, (1 - f) * a)
        _nucleus(c, cx, cy, 80, 2, 2, a, seed=2)
        if labels: _t(c, "HELIUM", cx, cy + 120, 38, (*sc.INK, a))
    elif labels:
        _t(c, "4 HYDROGEN NUCLEI", cx, cy + 300, 34, (*sc.SUB, a))
    if labels:
        _t(c, "FUSION: SQUEEZE, MERGE, SHINE", W / 2, 110, 46, (*sc.INK, a))
        q = ease_out(prog(lt, 1.2, 1.8))
        _math(c, r"$4\ \mathrm{H}\ \rightarrow\ \mathrm{He}\ +\ \mathrm{energy}$", W / 2, H * 0.84, 50, acc, q)


# ------------------------------------------------------------------ sunburn
def sunburn(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=8)
    cx, cy = W * 0.30, H * 0.50
    _glow(c, cx, cy, 420, ORANGE, a)
    c.arc(cx, cy, 230, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.78, 0.35, a); c.fill()
    for k in range(10):                                  # granules shimmering
        ang = k * 0.63 + 0.3 * math.sin(lt + k)
        c.arc(cx + 130 * math.cos(ang), cy + 120 * math.sin(ang), 40, 0, 2 * math.pi)
        c.set_source_rgba(1.0, 0.62, 0.20, 0.35 * a); c.fill()
    if labels:
        _t(c, "EVERY SECOND, THE SUN FUSES", W * 0.70, H * 0.30, 40, (*sc.INK, a))
        pulse = 1.0 + 0.06 * max(0.0, 1 - (lt % 1.0) * 4)          # a beat every second
        _t(c, "600 MILLION TONNES", W * 0.70, H * 0.46, int(64 * pulse), (*acc, a))
        _t(c, "OF HYDROGEN INTO HELIUM", W * 0.70, H * 0.54, 36, (*sc.INK, a))
        n = 600 * max(1, int(lt))
        _t(c, "SINCE THIS SHOT BEGAN: %s MILLION TONNES" % format(n, ","), W * 0.70, H * 0.64, 26, (*sc.SUB, a), font=sc.BODY)
        q = ease_out(prog(lt, 2.5, 3.1))
        _t(c, "IT HAS BEEN DOING THIS FOR 4.6 BILLION YEARS", W / 2, H * 0.88, 30, (*GOLD, q))


# ------------------------------------------------------------------ triplealpha
def triplealpha(c, lt, dur, key="week", labels=True, step=2):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=4)
    if labels: _t(c, "INSIDE A GIANT STAR: ABOUT 100 MILLION °C", W / 2, 110, 44, (*sc.INK, a))
    y = H * 0.44
    q1 = ease(prog(lt, 0.3, 1.8))
    xs = [W * 0.14, W * 0.24, W * 0.34]
    for k, x in enumerate(xs):
        _nucleus(c, lerp(x, W * 0.47, q1), y + (k - 1) * lerp(70, 0, q1), 36, 2, 2, a * (1 - 0.9 * (q1 >= 1)), seed=k + 3)
    if q1 >= 1:
        _glow(c, W * 0.50, y, 160, GOLD, 0.5 * a)
        _nucleus(c, W * 0.50, y, 74, 6, 6, a, seed=11)
        if labels: _t(c, "CARBON", W * 0.50, y + 140, 42, (*acc, a))
    if labels:
        if q1 < 1: _t(c, "3 HELIUM", W * 0.24, y + 150, 34, (*sc.SUB, a * (1 - q1)))
        q = ease_out(prog(lt, 1.6, 2.2))
        _math(c, r"$3\ \mathrm{He}\ \rightarrow\ \mathrm{C}$", W * 0.50, H * 0.78, 52, acc, q)
    if step >= 2:
        q2 = ease(prog(lt, 2.6, 3.8))
        if q2 > 0:
            _nucleus(c, lerp(W * 0.90, W * 0.62, q2), y, 36, 2, 2, a, seed=21)
            if q2 >= 1:
                _glow(c, W * 0.78, y, 150, CYAN, 0.4 * a)
                _nucleus(c, W * 0.78, y, 82, 8, 8, a, seed=13)
                if labels: _t(c, "OXYGEN", W * 0.78, y + 140, 42, (*CYAN, a))
            if labels:
                _math(c, r"$\mathrm{C}\ +\ \mathrm{He}\ \rightarrow\ \mathrm{O}$", W * 0.78, H * 0.78, 52, CYAN, q2)


# ------------------------------------------------------------------ onion
SHELLS = [("HYDROGEN", (0.95, 0.40, 0.35)), ("HELIUM", (1.0, 0.62, 0.30)), ("CARBON", (1.0, 0.82, 0.35)),
          ("OXYGEN, NEON", (0.55, 0.85, 0.55)), ("SILICON", (0.45, 0.75, 1.0)), ("IRON CORE", (0.62, 0.62, 0.70))]


def onion(c, lt, dur, key="year", labels=True, upto=None):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=12)
    n = upto or len(SHELLS)
    cx, cy, R = W * 0.36, H * 0.52, 390
    for i in range(n):
        q = ease_out(prog(lt, 0.2 + 0.45 * i, 0.8 + 0.45 * i))
        if q <= 0: continue
        name, col = SHELLS[i]
        r = R * (1 - i / len(SHELLS)) * (1 + 0.01 * math.sin(lt * 2 + i))
        c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(*col, 0.92 * q); c.fill_preserve()
        c.set_source_rgba(0, 0, 0, 0.35 * q); c.set_line_width(3); c.stroke()
        if labels:
            ly = H * 0.20 + 108 * i
            c.move_to(cx + r * 0.72, cy - r * 0.69 + 0 * i); c.line_to(W * 0.66, ly - 12)
            c.set_source_rgba(*col, 0.7 * q); c.set_line_width(3); c.stroke()
            _t(c, name, W * 0.67, ly, 42, (*col, q), align="l")
    if labels: _t(c, "A GIANT STAR NEAR THE END", W * 0.36, 90, 40, (*sc.INK, a))


# ------------------------------------------------------------------ ironwall
CURVE = [("H", 1, 0.0), ("He", 4, 7.1), ("C", 12, 7.7), ("O", 16, 8.0), ("Si", 28, 8.4), ("Fe", 56, 8.8),
         ("Ag", 107, 8.55), ("Au", 197, 7.9), ("U", 238, 7.6)]


def ironwall(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1, y0, y1 = W * 0.14, W * 0.86, H * 0.78, H * 0.22
    c.set_source_rgba(*GREY, 0.6 * a); c.set_line_width(4)
    c.move_to(x0, y1 - 20); c.line_to(x0, y0); c.line_to(x1, y0); c.stroke()

    def X(m): return x0 + (x1 - x0) * math.log(m) / math.log(240)

    def Y(e): return y0 - (y0 - y1) * e / 9.0
    q = ease(prog(lt, 0.3, 2.6))
    pts = [(X(m), Y(e)) for _, m, e in CURVE]
    c.move_to(*pts[0])
    for k in range(1, len(pts)):
        if (k - 1) / (len(pts) - 1) > q: break
        c.line_to(*pts[k])
    c.set_source_rgba(*acc, a); c.set_line_width(7); c.stroke()
    for k, (s, m, e) in enumerate(CURVE):
        if k / (len(pts) - 1) > q + 1e-6: break
        col = GOLD if s == "Fe" else sc.INK
        c.arc(*pts[k], 11 if s != "Fe" else 18, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        if labels: _t(c, s.upper(), pts[k][0], pts[k][1] - 30, 34, (*col, a))
    if labels:
        _t(c, "HOW TIGHTLY EACH ATOM'S CORE HOLDS TOGETHER", W / 2, 110, 40, (*sc.INK, a))
        _t(c, "LIGHT ATOMS", x0 + 40, y0 + 50, 28, (*sc.SUB, a), align="l", font=sc.BODY)
        _t(c, "HEAVY ATOMS", x1, y0 + 50, 28, (*sc.SUB, a), align="r", font=sc.BODY)
        q2 = ease_out(prog(lt, 2.8, 3.4))
        fx = X(56)
        _t(c, "FUSING UP TO IRON: ENERGY OUT", (x0 + fx) / 2 + 60, Y(4.5), 32, (*GREEN, q2))
        _t(c, "BEYOND IRON: ENERGY IN", (fx + x1) / 2 + 40, Y(4.5), 32, (*RED, q2))
        c.set_dash([14, 10]); c.move_to(fx, y0); c.line_to(fx, y1 - 10)
        c.set_source_rgba(*GOLD, 0.7 * q2); c.set_line_width(3); c.stroke(); c.set_dash([])


# ------------------------------------------------------------------ collapse
def collapse(c, lt, dur, key="year", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.4))
    _stars(c, 0.4 * a, lt, seed=14)
    cx, cy = W / 2, H * 0.48
    q = ease(prog(lt, 0.8, 2.2))
    r = lerp(300, 22, q)
    if stage >= 2 and lt > 2.4:
        b = ease_out(prog(lt, 2.4, 4.6))
        _glow(c, cx, cy, 200 + 700 * b, (1.0, 0.85, 0.6), (1 - 0.7 * b) * a)
        for k in range(36):
            ang = k * 2 * math.pi / 36
            d0, d1 = 40 + 500 * b, 80 + 620 * b
            c.move_to(cx + d0 * math.cos(ang), cy + d0 * math.sin(ang)); c.line_to(cx + d1 * math.cos(ang), cy + d1 * math.sin(ang))
            c.set_source_rgba(1.0, 0.75, 0.45, 0.8 * (1 - b) * a); c.set_line_width(5); c.stroke()
    c.arc(cx, cy, r, 0, 2 * math.pi); c.set_source_rgba(0.62, 0.62, 0.70, a); c.fill()
    _glow(c, cx, cy, r * 1.6, (0.75, 0.85, 1.0), 0.5 * q * a)
    if labels:
        _t(c, "THE IRON CORE GIVES WAY", W / 2, 100, 46, (*sc.INK, a))
        _t(c, "ABOUT THE SIZE OF EARTH", W * 0.80, H * 0.32, 32, (*sc.SUB, a * (1 - q)))
        q2 = ease_out(prog(lt, 2.0, 2.4))
        _t(c, "ABOUT 20 KM ACROSS", W * 0.80, H * 0.42, 38, (*CYAN, q2 * (1 if stage < 2 else (1 - ease(prog(lt, 3.4, 4.0))))))
        _t(c, "IN LESS THAN A SECOND", W * 0.80, H * 0.48, 30, (*sc.SUB, q2 * (1 if stage < 2 else (1 - ease(prog(lt, 3.4, 4.0))))), font=sc.BODY)
        if stage >= 2:
            q3 = ease_out(prog(lt, 3.0, 3.6))
            _t(c, "THE REST OF THE STAR BLASTS OUTWARDS", W / 2, H * 0.88, 36, (*GOLD, q3))


# ------------------------------------------------------------------ sntimeline
SNE = [("1054", "THE CRAB", "SEEN IN DAYLIGHT FOR 23 DAYS"), ("1572", "TYCHO'S STAR", "A 'NEW STAR' IN CASSIOPEIA"),
       ("1604", "KEPLER'S STAR", "THE LAST ONE SEEN IN OUR GALAXY"), ("1987", "SN 1987A", "NEUTRINOS CAUGHT ON EARTH")]


def sntimeline(c, lt, dur, key="k1000", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SNE[:upto] if upto else SNE
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=16)
    y = H * 0.50
    x0, x1 = W * 0.10, W * 0.90
    q = ease(prog(lt, 0.2, 1.2))
    c.move_to(x0, y); c.line_to(lerp(x0, x1, q), y); c.set_source_rgba(*GREY, 0.7 * a); c.set_line_width(5); c.stroke()
    if labels: _t(c, "EXPLODING STARS PEOPLE SAW", W / 2, 110, 46, (*sc.INK, a))
    for i, (yr, nm, note) in enumerate(rows):
        x = lerp(x0 + 140, x1 - 140, i / 3.0)
        qi = ease_out(prog(lt, 0.8 + 0.6 * i, 1.3 + 0.6 * i))
        if qi <= 0: continue
        _glow(c, x, y, 70 + 10 * math.sin(lt * 3 + i), GOLD, qi)
        c.arc(x, y, 12, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, qi); c.fill()
        if labels:
            up = (i % 2 == 0)
            ty = y - 150 if up else y + 120
            _t(c, yr, x, ty, 62, (*acc, qi))
            _t(c, nm, x, ty + 52, 34, (*sc.INK, qi))
            _t(c, note, x, ty + 92, 22, (*sc.SUB, qi), font=sc.BODY)


# ------------------------------------------------------------------ origins
ORIG = [("HYDROGEN", "THE BIG BANG", BB), ("CARBON, NITROGEN", "DYING SUN-LIKE STARS", PINK),
        ("OXYGEN, CALCIUM", "EXPLODING GIANT STARS", ORANGE), ("IRON", "EXPLODING STARS OF BOTH KINDS", GOLD),
        ("GOLD", "PROBABLY COLLIDING NEUTRON STARS", VIOLET)]


def origins(c, lt, dur, key="million", labels=True, upto=None):
    rows = ORIG[:upto] if upto else ORIG
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=18)
    x0, y0, rh = W * 0.14, H * 0.17, 132
    if labels: _t(c, "WHERE YOUR ATOMS WERE MADE", W / 2, 110, 46, (*sc.INK, a))
    for i, (el, src, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.8 + 0.5 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, W * 0.72, 108, 24); c.set_source_rgba(*col, 0.12 * q); c.fill_preserve()
        c.set_source_rgba(*col, q); c.set_line_width(3); c.stroke()
        _glow(c, x0 + 60, y + 54, 46, col, q)
        if labels:
            _t(c, el, x0 + 120, y + 70, 46, (*col, q), align="l")
            _t(c, src, x0 + W * 0.72 - 40, y + 68, 32, (*sc.INK, q), align="r", font=sc.BODY)


# ------------------------------------------------------------------ newsun
def newsun(c, lt, dur, key="million", labels=True, stage=2):
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=20)
    cx, cy = W / 2, H * 0.50
    rnd = random.Random(21)
    q = ease(prog(lt, 0.8, 3.2)) if stage >= 2 else 0.0
    for i in range(420):                                 # dust and gas, swirling in
        ang = rnd.random() * 2 * math.pi + lt * (0.10 + 0.4 * q)
        r0 = 120 + 520 * math.sqrt(rnd.random())
        rr = lerp(r0, r0 * 0.35 if i % 3 else r0 * 0.9, q)
        x = cx + rr * math.cos(ang); y = cy + rr * math.sin(ang) * lerp(0.8, 0.22, q)
        col = STAR if i % 4 == 0 else (0.55, 0.45, 0.70)
        c.arc(x, y, 3 + 2 * (i % 3), 0, 2 * math.pi); c.set_source_rgba(*col, 0.55 * a); c.fill()
    if q > 0.2:
        f = ease_out(prog(lt, 2.0, 3.4))
        _glow(c, cx, cy, 260 * f, ORANGE, f * a)
        c.arc(cx, cy, 70 * f, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.80, 0.40, f * a); c.fill()
        for k, (rp, sz, col) in enumerate([(200, 10, GREY), (270, 13, (0.9, 0.75, 0.5)), (340, 14, CYAN), (420, 11, RED)]):
            ang = lt * (0.9 - 0.15 * k) + k
            c.arc(cx + rp * math.cos(ang), cy + rp * 0.22 * math.sin(ang), sz * f, 0, 2 * math.pi); c.set_source_rgba(*col, f * a); c.fill()
    if labels:
        _t(c, "A CLOUD SEEDED BY DEAD STARS", W / 2, 100, 44, (*sc.INK, a))
        if stage >= 2:
            q2 = ease_out(prog(lt, 3.0, 3.6))
            _t(c, "THE SUN AND ITS PLANETS: 4.6 BILLION YEARS AGO", W / 2, H * 0.88, 34, (*GOLD, q2))


# ------------------------------------------------------------------ bloodiron
def bloodiron(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.32, H * 0.50
    for k, col in enumerate([(0.85, 0.30, 0.35), (0.95, 0.45, 0.40), (0.80, 0.25, 0.40), (0.95, 0.40, 0.50)]):
        ox, oy = cx + (k % 2 - 0.5) * 210, cy + (k // 2 - 0.5) * 210
        qk = ease_out(prog(lt, 0.2 + 0.2 * k, 0.7 + 0.2 * k))
        c.save(); c.translate(ox, oy); c.rotate(0.4 * k + 0.05 * math.sin(lt + k)); c.scale(1.0, 0.85)
        c.arc(0, 0, 120, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*col, 0.85 * qk * a); c.fill_preserve()
        c.set_source_rgba(0.35, 0.08, 0.12, qk * a); c.set_line_width(5); c.stroke()
        c.save(); c.translate(ox, oy); c.scale(1.0, 0.45); c.arc(0, 0, 48, 0, 2 * math.pi); c.restore()   # the haem disc
        c.set_source_rgba(0.45, 0.10, 0.14, qk * a); c.fill()
        q = ease_out(prog(lt, 0.8 + 0.3 * k, 1.2 + 0.3 * k))
        _glow(c, ox, oy, 60, GOLD, q * (0.8 + 0.2 * math.sin(lt * 3 + k)))
        c.arc(ox, oy, 18, 0, 2 * math.pi); c.set_source_rgba(*GOLD, q); c.fill()
    if labels:
        _t(c, "HAEMOGLOBIN: 4 IRON ATOMS", cx, H * 0.15, 40, (*sc.INK, a))
        _t(c, "EACH ONE HOLDS AN OXYGEN MOLECULE", cx, H * 0.85, 28, (*sc.SUB, a), font=sc.BODY)
        q = ease_out(prog(lt, 2.2, 2.8))
        _t(c, "IRON IN AN ADULT", W * 0.74, H * 0.34, 40, (*sc.INK, q))
        _t(c, "ABOUT 4 GRAMS", W * 0.74, H * 0.47, 70, (*acc, q))
        _t(c, "ROUGHLY ONE SMALL NAIL", W * 0.74, H * 0.56, 32, (*sc.SUB, q), font=sc.BODY)
        q2 = ease_out(prog(lt, 3.2, 3.8))
        _t(c, "EVERY ATOM OF IT: FROM EXPLODING STARS", W * 0.74, H * 0.68, 30, (*GOLD, q2))


# ------------------------------------------------------------------ safedist
def safedist(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.4 * a, lt, seed=24)
    x0, x1, y = W * 0.10, W * 0.90, H * 0.52

    def X(ly): return x0 + (x1 - x0) * ly / 700.0
    c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgba(*GREY, 0.6 * a); c.set_line_width(4); c.stroke()
    c.arc(x0, y, 16, 0, 2 * math.pi); c.set_source_rgba(*CYAN, a); c.fill()
    q = ease(prog(lt, 0.4, 1.4))
    _rrect(c, x0, y - 60, (X(50) - x0) * q, 120, 12); c.set_source_rgba(*RED, 0.35 * a); c.fill()
    if labels:
        _t(c, "HOW CLOSE IS TOO CLOSE?", W / 2, 110, 46, (*sc.INK, a))
        _t(c, "EARTH", x0, y + 110, 30, (*CYAN, a))
        _t(c, "DANGER ZONE: ABOUT 50 LIGHT-YEARS", X(50) + 20, y - 90, 30, (*RED, q), align="l")
        q2 = ease_out(prog(lt, 1.8, 2.4))
        bx = X(550)
        _glow(c, bx, y, 80, RED, q2)
        c.arc(bx, y, 20, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.55, 0.40, q2); c.fill()
        _t(c, "BETELGEUSE", bx, y + 110, 38, (*ORANGE, q2))
        _t(c, "ABOUT 550 LIGHT-YEARS", bx, y + 150, 26, (*sc.SUB, q2), font=sc.BODY)
        q3 = ease_out(prog(lt, 2.8, 3.4))
        _t(c, "WHEN IT GOES: A SHOW, NOT A THREAT", W / 2, H * 0.88, 34, (*GOLD, q3))


# ------------------------------------------------------------------ dsrecap
DSROWS = [("HYDROGEN: THE BIG BANG", "ABOUT 10 % OF YOUR WEIGHT"), ("THE REST: STARS", "FUSED IN THEIR CORES"),
          ("SCATTERED WHEN THEY DIED", "EXPLOSIONS AND GENTLE PUFFS"), ("REBUILT INTO THE SUN, EARTH AND YOU", "4.6 BILLION YEARS AGO")]


def dsrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = DSROWS[:upto] if upto else DSROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    _stars(c, 0.35 * a, lt, seed=26)
    if labels: _t(c, "HOW YOU WERE MADE", x0, y0 - 30, 44, (*sc.INK, a), align="l")
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + 30 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"bodymix": bodymix, "atomcount": atomcount, "fusion": fusion, "sunburn": sunburn, "triplealpha": triplealpha,
       "onion": onion, "ironwall": ironwall, "collapse": collapse, "sntimeline": sntimeline, "origins": origins,
       "newsun": newsun, "bloodiron": bloodiron, "safedist": safedist, "dsrecap": dsrecap}
