# -*- coding: utf-8 -*-
"""Amazon what-if visuals drawn in cairo (used by topics/amazon.py via viz=..., options in vopt={...}).
All keys start with "az_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  az_map     - South America. stage=0 the forest (~5.5 million km2), 1 the forest gone overnight, 2 the flying river:
               Atlantic air over the forest, turned south by the Andes. shift=px moves it sideways (thumbnail).
  az_count   - ~390 billion trees, ~16,000 species, ~50 trees per person.
  az_life    - roughly one in ten known species: jaguar, river dolphin, frog, insect silhouettes.
  az_tree    - one tree. stage=0 the tree, 1 roots -> trunk -> leaves -> vapour, 2 "~1,000 litres a day" + bathtubs.
  az_rivers  - stage=0 vapour column "up to ~20 billion tonnes a day", 1 + the Amazon River "~17 billion".
  az_recycle - rain hopping west across the forest. stage=0 the hops, 1 + "a quarter to a half is recycled".
  az_season  - month strip Jul-Jan. stage=0 forest rain starts ~Oct, ocean winds ~Dec-Jan; 1 + clouds from trees.
  az_seeds   - forest particles (scents, spores, pollen) seeding cloud droplets.
  az_dust    - Atlantic map. stage=0 Sahara dust plume, ~28 million tonnes a year; 1 + phosphorus top-up.
  az_heat    - stage=0 forest vs bare land water cycle, 1 model outcome (less rain, longer dry season, hotter),
               2 the 2023 drought: Rio Negro at Manaus, lowest level on record.
  az_cities  - the Rio de la Plata basin downwind. stage=0 cities, 1 + "~70 % of its water from Amazon vapour".
  az_farm    - icons: soybeans, maize, coffee, cattle (upto=3 shows first 4), upto=4 + hydropower "~60 %".
  az_carbon  - stored carbon (~150-200 billion t) vs a year of fossil carbon (~10 billion t).
  az_oxygen  - the oxygen myth: made by day vs used, net ~ zero.
  az_tip     - a gauge. stage=0 cleared so far (~1/6), 1 + the warning zone (1/5-1/4), 2 + "3/4 losing resilience".
  az_savanna - forest -> drier, fire -> scrubby grassland.
  az_source  - south-east Amazon: carbon out > carbon in (aircraft measurements, 2021).
  az_hope    - stage=0 clearing in Brazil's Amazon falling 2023-2024, 1 Indigenous lands + regrowth.
  az_recap   - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_betel import (_t, _b, _rrect, _glow, _arrow, _sky, _chip, GOLD, ORANGE, RED, CYAN, BLUE, PINK,
                      GREEN, LILAC, GREY, WHITE, DARK)

LEAF = (0.22, 0.62, 0.30)
LEAF2 = (0.36, 0.78, 0.40)
DRY = (0.66, 0.50, 0.30)
SAND = (0.86, 0.74, 0.50)
OCEAN = (0.05, 0.14, 0.26)
LAND = (0.20, 0.24, 0.20)
VAPOUR = (0.70, 0.90, 1.00)
INK = (0.05, 0.06, 0.10)
BARK = (0.45, 0.30, 0.18)

# ------------------------------------------------------------------ geography (lon, lat), simplified outlines
SAM = [(-77, 8), (-72, 12), (-63, 10.7), (-60, 8.5), (-52, 5), (-50, 0), (-44, -2.5), (-35, -5), (-35, -9),
       (-39, -13), (-40, -20), (-44, -23), (-48, -26), (-53, -33), (-58, -34.5), (-57, -38), (-62, -39),
       (-65, -42), (-68, -50), (-69, -55), (-73, -53), (-75, -46), (-73, -38), (-71.5, -30), (-70.5, -18),
       (-76, -14), (-81, -6), (-80, -2), (-78, 1), (-77, 4)]
FOREST = [(-75, -1), (-72, 3), (-66, 5), (-60, 4.5), (-54, 3), (-50, 1), (-48, -2), (-47, -6), (-50, -10),
          (-56, -12), (-62, -13), (-68, -12), (-74, -9), (-77, -4)]
ANDES = [(-77, 6), (-78, 1), (-77, -5), (-75, -11), (-71, -17), (-69, -24), (-70, -31), (-71, -38), (-72, -45)]
FLOW = [(-34, -2), (-46, -3), (-58, -4), (-68, -6), (-70, -12), (-64, -18), (-60, -24), (-57, -30)]
PLATA = [(-65, -17), (-58, -15), (-52, -15), (-47, -17), (-46, -22), (-50, -29), (-56, -34.5), (-60, -34.5),
         (-63, -30), (-65, -24)]
AFRICA = [(-17, 15), (-17, 21), (-13, 28), (-6, 35.8), (10, 37), (11, 33), (20, 31), (32, 31), (34, 28),
          (38, 18), (43, 12), (51, 12), (42, -1), (40, -10), (35, -25), (20, -35), (18, -30), (12, -17),
          (13, -6), (9, 4), (-8, 4.5), (-13, 8)]
CITIES = [("SÃO PAULO", -46.6, -23.5), ("ASUNCIÓN", -57.6, -25.3), ("BUENOS AIRES", -58.4, -34.6)]


def _proj(lon, lat, s, ox, oy, lon0=-82.0, lat0=13.0):
    return ox + (lon - lon0) * s, oy + (lat0 - lat) * s


def _poly(c, pts, s, ox, oy, **kw):
    for i, (lo, la) in enumerate(pts):
        x, y = _proj(lo, la, s, ox, oy, **kw)
        (c.move_to if i == 0 else c.line_to)(x, y)
    c.close_path()


def _line(c, pts, s, ox, oy, frac=1.0, **kw):
    """Polyline through pts, drawn up to fraction frac of its length; returns the end point."""
    xy = [_proj(lo, la, s, ox, oy, **kw) for lo, la in pts]
    seg = [math.hypot(xy[i + 1][0] - xy[i][0], xy[i + 1][1] - xy[i][1]) for i in range(len(xy) - 1)]
    L = sum(seg) * clamp(frac, 0, 1); c.move_to(*xy[0]); end = xy[0]
    for i, d in enumerate(seg):
        if L <= 0: break
        u = min(1.0, L / d) if d else 1.0
        end = (lerp(xy[i][0], xy[i + 1][0], u), lerp(xy[i][1], xy[i + 1][1], u)); c.line_to(*end); L -= d
    return end, xy


def _bg(c, lt, a=1.0):
    _sky(c, lt, a, top=(0.02, 0.05, 0.07), bot=(0.03, 0.10, 0.12))


def _canopy(c, x, y, r, col, a):
    """A round tree crown made of overlapping blobs."""
    if a <= 0: return
    c.set_source_rgba(*col, a)
    for dx, dy, rr in ((0, 0, 1.0), (-0.75, 0.25, 0.72), (0.75, 0.25, 0.72), (-0.35, -0.45, 0.7), (0.4, -0.4, 0.7)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.fill()


def _tree(c, x, base, h, a, col=LEAF2):
    c.set_source_rgba(*BARK, a)
    c.move_to(x - h * 0.05, base); c.line_to(x - h * 0.025, base - h * 0.75); c.line_to(x + h * 0.025, base - h * 0.75)
    c.line_to(x + h * 0.05, base); c.close_path(); c.fill()
    _canopy(c, x, base - h * 0.80, h * 0.26, col, a)


def _cloud(c, x, y, r, a, col=(0.88, 0.93, 1.0)):
    if a <= 0: return
    c.set_source_rgba(*col, a)
    for dx, dy, rr in ((0, 0, 1.0), (-0.9, 0.25, 0.7), (0.9, 0.25, 0.75), (-0.4, -0.35, 0.75), (0.45, -0.3, 0.7)):
        c.arc(x + dx * r, y + dy * r, rr * r, 0, 2 * math.pi); c.fill()


def _rain(c, x, y, w, h, lt, a, col=CYAN):
    if a <= 0: return
    c.set_source_rgba(*col, 0.8 * a); c.set_line_width(3); c.set_line_cap(1)
    for k in range(int(w / 22)):
        yy = y + ((lt * 300 + k * 53) % h)
        xx = x + k * 22 + 6 * math.sin(k)
        c.move_to(xx, yy); c.line_to(xx - 6, yy + 22); c.stroke()


def _wisp(c, x, y, lt, a, k=0, h=160):
    """Rising vapour: a wavy fading line."""
    if a <= 0: return
    ph = (lt * 0.6 + k * 0.37) % 1.0
    c.set_line_width(4); c.set_line_cap(1)
    c.move_to(x, y)
    for i in range(1, 21):
        u = i / 20
        c.line_to(x + 12 * math.sin(u * 6 + lt * 2 + k), y - h * u)
    g = cairo.LinearGradient(x, y, x, y - h)
    g.add_color_stop_rgba(0, *VAPOUR, 0.0); g.add_color_stop_rgba(0.3 + 0.4 * ph, *VAPOUR, 0.7 * a)
    g.add_color_stop_rgba(1, *VAPOUR, 0.0); c.set_source(g); c.stroke()


# ------------------------------------------------------------------ az_map
def az_map(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    s, ox, oy = 12.0, W * 0.38 - 290 + shift, H * 0.05
    _poly(c, SAM, s, ox, oy); c.set_source_rgba(*LAND, a); c.fill_preserve()
    c.set_source_rgba(0.55, 0.65, 0.60, 0.6 * a); c.set_line_width(2); c.stroke()
    gone = ease(prog(lt, 0.6, 2.6)) if stage == 1 else 0.0
    fcol = tuple(lerp(LEAF[i], DRY[i], gone) for i in range(3))
    _poly(c, FOREST, s, ox, oy); c.set_source_rgba(*fcol, a); c.fill()
    rng = random.Random(7)
    _poly(c, FOREST, s, ox, oy); c.save(); c.clip()
    for _ in range(170):
        lo, la = rng.uniform(-78, -46), rng.uniform(-14, 6)
        x, y = _proj(lo, la, s, ox, oy); r = rng.uniform(6, 12)
        col = LEAF2 if gone < 0.5 else (0.52, 0.38, 0.22)
        c.arc(x, y, r * (1 - 0.55 * gone), 0, 2 * math.pi); c.set_source_rgba(*col, 0.55 * a); c.fill()
    c.restore()
    _line(c, ANDES, s, ox, oy); c.set_source_rgba(0.85, 0.80, 0.72, 0.75 * a); c.set_line_width(9); c.stroke()
    if stage == 2:
        f = ease(prog(lt, 0.4, 3.4))
        end, xy = _line(c, FLOW, s, ox, oy, f)
        c.set_source_rgba(*VAPOUR, 0.30 * a); c.set_line_width(34); c.set_line_cap(1); c.set_line_join(1); c.stroke()
        end, xy = _line(c, FLOW, s, ox, oy, f)
        c.set_source_rgba(*VAPOUR, 0.95 * a); c.set_line_width(9); c.stroke()
        if f > 0.05:
            j = max(1, min(len(xy) - 1, int(f * (len(xy) - 1) + 0.999)))
            p0 = xy[j - 1]; ang = math.atan2(end[1] - p0[1], end[0] - p0[0])
            _arrow(c, end[0] - 30 * math.cos(ang), end[1] - 30 * math.sin(ang), end[0] + 6 * math.cos(ang),
                   end[1] + 6 * math.sin(ang), VAPOUR, a, lw=9, head=34)
    if labels:
        tx = W * 0.70 + shift
        if stage == 0:
            _t(c, "~5.5 MILLION KM²", tx, H * 0.30, 72, (*GREEN, a))
            _b(c, "OF RAINFOREST, ACROSS 9 COUNTRIES", tx, H * 0.36, 36, (*WHITE, a))
            q = ease_out(prog(lt, 1.2, 2.0))
            _b(c, "BIGGER THAN THE WHOLE EU", tx, H * 0.46, 40, (*GOLD, q))
        elif stage == 1:
            q = ease_out(prog(lt, 2.2, 3.0))
            _t(c, "TONIGHT: GONE", tx, H * 0.34, 72, (*ORANGE, q))
        else:
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "A FLYING RIVER", tx + 40, H * 0.46, 66, (*VAPOUR, q))
            _b(c, "WATER VAPOUR, CARRIED BY THE WIND", tx + 40, H * 0.52, 34, (*WHITE, q))
            q2 = ease_out(prog(lt, 2.4, 3.2))
            _b(c, "THE ANDES TURN IT SOUTH", tx + 40, H * 0.62, 38, (*GOLD, q2))
            ax, ay = _proj(-34, -2, s, ox, oy)
            _b(c, "FROM THE ATLANTIC", ax + 20, ay + 60, 30, (*VAPOUR, a), align="l")
            px, py = _proj(-73, -20, s, ox, oy)
            _b(c, "ANDES", px - 20, py, 30, (*SAND, a), align="r")


# ------------------------------------------------------------------ az_count
def az_count(c, lt, dur, key="hour", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    rng = random.Random(390)
    n = 260
    for i in range(n):                                   # a field of tiny trees filling in
        q = ease_out(prog(lt, 0.2 + i * 0.008, 0.6 + i * 0.008))
        x = W * 0.06 + (i % 26) * W * 0.034 + rng.uniform(-6, 6)
        y = H * 0.50 + (i // 26) * 30 + rng.uniform(-4, 4)
        col = (lerp(0.20, 0.50, rng.random()), lerp(0.55, 0.85, rng.random()), lerp(0.25, 0.45, rng.random()))
        _canopy(c, x, y, 11, col, q * a)
    if labels:
        _t(c, "~390 BILLION TREES", W / 2, H * 0.18, 88, (*GREEN, a))
        q = ease_out(prog(lt, 1.2, 2.0))
        _b(c, "~50 FOR EVERY PERSON ALIVE", W / 2, H * 0.27, 42, (*WHITE, q))
        q2 = ease_out(prog(lt, 2.4, 3.2))
        _t(c, "~16,000 TREE SPECIES", W / 2, H * 0.38, 56, (*GOLD, q2))


# ------------------------------------------------------------------ az_life
def _jaguar(c, x, y, s, a):
    c.set_source_rgba(0.95, 0.70, 0.30, a)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.save(); c.scale(1.0, 0.45); c.arc(0, 0, 120, 0, 2 * math.pi); c.restore(); c.fill()
    c.arc(118, -40, 42, 0, 2 * math.pi); c.fill()
    for lx in (-80, -40, 50, 90):
        _rrect(c, lx - 12, 20, 24, 80, 10); c.fill()
    c.move_to(-115, -10); c.curve_to(-180, -20, -190, -90, -150, -110); c.set_line_width(16); c.stroke()
    c.set_source_rgba(0.25, 0.15, 0.08, a)
    for sx, sy in ((-60, -20), (-20, 5), (20, -25), (60, 0), (-90, 10), (0, -38), (40, 22), (80, -30)):
        c.arc(sx, sy, 9, 0, 2 * math.pi); c.fill()
    c.restore()


def _dolphin(c, x, y, s, a):
    c.set_source_rgba(1.0, 0.62, 0.70, a)
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-130, 10); c.curve_to(-60, -60, 80, -55, 130, 0); c.curve_to(150, 10, 180, 15, 190, 22)
    c.curve_to(150, 25, 120, 30, 100, 30); c.curve_to(20, 50, -80, 40, -130, 10); c.close_path(); c.fill()
    c.move_to(-130, 10); c.line_to(-175, -25); c.line_to(-160, 10); c.line_to(-175, 45); c.close_path(); c.fill()
    c.set_source_rgba(*INK, a); c.arc(100, -5, 6, 0, 2 * math.pi); c.fill()
    c.restore()


def _frog(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(0.20, 0.55, 1.0, a)
    c.save(); c.scale(1.0, 0.7); c.arc(0, 0, 60, 0, 2 * math.pi); c.restore(); c.fill()
    for ex in (-30, 30):
        c.arc(ex, -40, 18, 0, 2 * math.pi); c.fill()
    for lx, ly in ((-70, 30), (70, 30), (-45, 45), (45, 45)):
        c.arc(lx, ly, 14, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*INK, a)
    for ex in (-30, 30):
        c.arc(ex, -40, 8, 0, 2 * math.pi); c.fill()
    c.restore()


def _bug(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.set_source_rgba(*GOLD, a)
    c.save(); c.scale(0.7, 1.0); c.arc(0, 0, 50, 0, 2 * math.pi); c.restore(); c.fill()
    c.arc(0, -60, 22, 0, 2 * math.pi); c.fill()
    c.set_line_width(6)
    for k in (-1, 1):
        for j in (-20, 5, 30):
            c.move_to(k * 30, j); c.line_to(k * 70, j + 15 * k * 0 + 10); c.stroke()
        c.move_to(k * 8, -78); c.line_to(k * 30, -115); c.stroke()
    c.restore()


def az_life(c, lt, dur, key="hour", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    xs = [W * 0.14, W * 0.38, W * 0.62, W * 0.86]
    for i, (fn, s) in enumerate(((_jaguar, 1.0), (_dolphin, 1.0), (_frog, 1.1), (_bug, 1.0))):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
        fn(c, xs[i], H * 0.52 + 10 * math.sin(lt * 1.5 + i), s, q * a)
        if labels:
            _b(c, ("JAGUAR", "RIVER DOLPHIN", "POISON FROG", "INSECTS, MANY UNNAMED")[i], xs[i], H * 0.72, 32, (*WHITE, q * a))
    if labels:
        _t(c, "ROUGHLY 1 IN 10 KNOWN SPECIES", W / 2, H * 0.16, 72, (*GREEN, a))
        _b(c, "LIVE IN THE AMAZON", W / 2, H * 0.23, 38, (*WHITE, a))


# ------------------------------------------------------------------ az_tree
def az_tree(c, lt, dur, key="hour", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    gx, base = W * 0.36, H * 0.84
    c.rectangle(0, base, W, H - base); c.set_source_rgba(0.16, 0.11, 0.07, a); c.fill()
    for k, dx in enumerate((-160, -70, 40, 140)):                     # roots
        c.move_to(gx, base); c.curve_to(gx + dx * 0.4, base + 30, gx + dx * 0.8, base + 50, gx + dx, base + 90)
        c.set_source_rgba(*BARK, a); c.set_line_width(10); c.stroke()
    _tree(c, gx, base, 720, a)
    if stage >= 1:
        f = ease(prog(lt, 0.3, 2.6))
        y = lerp(base + 70, base - 560, f)                              # water drop climbing the trunk
        c.arc(gx, y, 14, 0, 2 * math.pi); c.set_source_rgba(*CYAN, a * (1 if f < 0.98 else 0)); c.fill()
        c.move_to(gx, base + 70); c.line_to(gx, y); c.set_source_rgba(*CYAN, 0.5 * a); c.set_line_width(6); c.stroke()
        q = ease_out(prog(lt, 2.2, 3.0))
        for k in range(9):
            _wisp(c, gx - 220 + k * 55, base - 700, lt, q * a, k, h=200)
        if labels:
            _b(c, "ROOTS DRINK", gx + 210, base + 60, 32, (*CYAN, a), align="l")
            q1 = ease_out(prog(lt, 1.0, 1.8))
            _b(c, "UP THE TRUNK", gx + 60, base - 300, 32, (*CYAN, q1), align="l")
            _t(c, "VAPOUR OUT OF THE LEAVES", gx, H * 0.06, 46, (*VAPOUR, q))
    if stage >= 2 and labels:
        q = ease_out(prog(lt, 0.2, 1.0))
        _t(c, "~1,000 LITRES", W * 0.76, H * 0.32, 80, (*VAPOUR, q))
        _b(c, "A DAY, FROM ONE BIG TREE", W * 0.76, H * 0.39, 36, (*WHITE, q))
        for k in range(5):                                             # five bathtubs
            qk = ease_out(prog(lt, 1.0 + 0.3 * k, 1.5 + 0.3 * k))
            bx = W * 0.76 - 360 + k * 148; by = H * 0.50
            _rrect(c, bx, by, 128, 64, 24); c.set_source_rgba(*WHITE, 0.85 * qk); c.fill()
            _rrect(c, bx + 10, by + 8, 108, 28, 12); c.set_source_rgba(*CYAN, qk); c.fill()
            for fx in (bx + 18, bx + 110): c.rectangle(fx - 4, by + 60, 8, 16); c.fill()
        _b(c, "≈ 5 BATHTUBS", W * 0.76, H * 0.65, 36, (*GOLD, ease_out(prog(lt, 2.4, 3.0))))
    if stage == 0 and labels:
        _t(c, "FOLLOW ONE TREE", W * 0.72, H * 0.40, 64, (*GREEN, ease_out(prog(lt, 0.8, 1.6))))


# ------------------------------------------------------------------ az_rivers
def az_rivers(c, lt, dur, key="week", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    base = H * 0.68; top = H * 0.22; full = base - top
    rows = [("RIVER IN THE SKY", "UP TO ~20 BILLION TONNES A DAY", 20.0, VAPOUR, W * 0.33)]
    if stage >= 1: rows.append(("AMAZON RIVER", "~17 BILLION TONNES A DAY", 17.0, BLUE, W * 0.67))
    for i, (name, val, v, col, x) in enumerate(rows):
        q = ease(prog(lt, 0.3 if i == 0 or stage == 0 else 0.4, 2.0))
        if i == 0 and stage >= 1: q = 1.0
        h = full * v / 20.0 * q
        _rrect(c, x - 110, base - h, 220, h, 18); c.set_source_rgba(*col, 0.85 * a); c.fill()
        if i == 0:
            for k in range(5):
                _wisp(c, x - 80 + k * 40, base - h - 10, lt, a * q, k, h=110)
        if labels:
            _t(c, name, x, base + 56, 44, (*col, a))
            _b(c, val, x, base + 100, 32, (*WHITE, a * ease_out(prog(lt, 1.2, 1.8)) if (i == 1 or stage == 0) else a))
    if labels and stage >= 1:
        q = ease_out(prog(lt, 2.2, 3.0))
        _t(c, "THE SKY RIVER CAN CARRY MORE", W / 2, H * 0.12, 56, (*GOLD, q))


# ------------------------------------------------------------------ az_recycle
def az_recycle(c, lt, dur, key="week", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    gy = H * 0.72
    c.rectangle(0, gy, W * 0.16, H - gy); c.set_source_rgba(*OCEAN, a); c.fill()
    c.rectangle(W * 0.16, gy, W * 0.84, H - gy); c.set_source_rgba(0.08, 0.20, 0.10, a); c.fill()
    for k in range(22):
        _canopy(c, W * 0.19 + k * W * 0.037, gy - 18, 26, LEAF2 if k % 2 else LEAF, a)
    hops = [W * 0.08, W * 0.30, W * 0.50, W * 0.70, W * 0.90]
    f = prog(lt, 0.3, 4.2) * (len(hops) - 1)
    for i in range(len(hops) - 1):
        u = ease(clamp(f - i, 0, 1))
        if u <= 0: continue
        x0, x1 = hops[i], hops[i + 1]
        c.move_to(x0, gy - 40)
        for j in range(1, 31):
            v = j / 30 * u
            c.line_to(lerp(x0, x1, v), gy - 40 - 260 * math.sin(math.pi * v))
        c.set_source_rgba(*VAPOUR, 0.8 * a); c.set_line_width(5); c.set_dash([14, 10]); c.stroke(); c.set_dash([])
        if u > 0.6:
            cx = (x0 + x1) / 2
            _cloud(c, cx, gy - 330, 54, a * ease_out(clamp((u - 0.6) / 0.3, 0, 1)))
        if u >= 1:
            _rain(c, x1 - 70, gy - 260, 140, 200, lt, a)
    if labels:
        _b(c, "ATLANTIC", hops[0], gy + 60, 32, (*CYAN, a))
        _t(c, "RAIN, RISE, RAIN AGAIN", W / 2, H * 0.10, 60, (*VAPOUR, a))
        _arrow(c, W * 0.40, H * 0.18, W * 0.60, H * 0.18, WHITE, 0.6 * a, lw=4, head=18)
        _b(c, "WEST", W * 0.64, H * 0.19, 30, (*WHITE, 0.7 * a), align="l")
        if stage >= 1:
            q = ease_out(prog(lt, 0.4, 1.2))
            _t(c, "1/4 TO 1/2 OF THE RAIN", W / 2, gy + 110, 52, (*GOLD, q))
            _b(c, "COMES FROM THE FOREST ITSELF", W / 2, gy + 160, 34, (*WHITE, q))


# ------------------------------------------------------------------ az_season
MONTHS = ["JUL", "AUG", "SEP", "OCT", "NOV", "DEC", "JAN"]


def az_season(c, lt, dur, key="year", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    x0, x1, y = W * 0.10, W * 0.90, H * 0.62
    step = (x1 - x0) / (len(MONTHS) - 1)
    c.move_to(x0, y); c.line_to(x1, y); c.set_source_rgba(*GREY, a); c.set_line_width(4); c.stroke()
    for i, m in enumerate(MONTHS):
        c.arc(x0 + i * step, y, 8, 0, 2 * math.pi); c.set_source_rgba(*GREY, a); c.fill()
        if labels: _b(c, m, x0 + i * step, y + 56, 32, (*WHITE, a))
    xr = x0 + 3 * step; xo = x0 + 5.5 * step
    q1 = ease_out(prog(lt, 0.4, 1.2))
    _cloud(c, xr, y - 200, 56, q1 * a); _rain(c, xr - 60, y - 160, 120, 140, lt, q1 * a)
    q2 = ease_out(prog(lt, 1.2, 2.0))
    _arrow(c, x1 + 40, y - 300, xo + 60, y - 260, CYAN, q2 * a, lw=8, head=28)
    if labels:
        _t(c, "RAINS START (FOREST)", xr, y - 300, 40, (*GREEN, q1 * a))
        _b(c, "OCEAN WINDS ARRIVE", xo, y - 140, 32, (*CYAN, q2 * a))
        q3 = ease_out(prog(lt, 2.0, 2.8))
        c.move_to(xr, y + 110); c.line_to(xo, y + 110); c.set_source_rgba(*GOLD, q3 * a); c.set_line_width(5); c.stroke()
        _t(c, "2-3 MONTHS EARLIER", (xr + xo) / 2, y + 170, 46, (*GOLD, q3 * a))
        _t(c, "SOUTHERN AMAZON", W / 2, H * 0.10, 56, (*WHITE, a))
    if stage >= 1:
        q = ease_out(prog(lt, 0.3, 1.5))
        for k in range(7):
            _wisp(c, xr - 150 + k * 50, y - 20, lt, q * a, k, h=150)
        if labels:
            _b(c, "TREES BUILD THE FIRST CLOUDS (NASA, 2017)", W / 2, H * 0.17, 34, (*VAPOUR, q * a))


# ------------------------------------------------------------------ az_seeds
def az_seeds(c, lt, dur, key="year", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    gy = H * 0.80
    for k in range(14):
        _canopy(c, W * 0.04 + k * W * 0.072, gy, 50, LEAF2 if k % 2 else LEAF, a)
    rng = random.Random(12)
    kinds = [(GOLD, "POLLEN"), (PINK, "SPORES"), (LILAC, "SCENTS")]
    for i in range(60):
        col = kinds[i % 3][0]
        x = rng.uniform(W * 0.05, W * 0.95)
        rise = (lt * 0.12 + rng.random()) % 1.0
        y = gy - 60 - rise * (gy - H * 0.30)
        c.arc(x + 10 * math.sin(lt + i), y, 5 + 2 * (i % 2), 0, 2 * math.pi); c.set_source_rgba(*col, a * (1 - rise * 0.3)); c.fill()
        if rise > 0.7:                                                 # a droplet forms around it
            c.arc(x + 10 * math.sin(lt + i), y, 14 + 18 * (rise - 0.7), 0, 2 * math.pi)
            c.set_source_rgba(*VAPOUR, 0.35 * a); c.fill()
    if labels:
        _t(c, "THE FOREST MAKES THE SEEDS FOR ITS RAINDROPS", W / 2, H * 0.10, 52, (*VAPOUR, a))
        for i, (col, name) in enumerate(kinds):
            x = W * (0.30 + 0.20 * i)
            c.arc(x - 70, H * 0.19 - 8, 10, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
            _b(c, name, x - 50, H * 0.19, 32, (*WHITE, a), align="l")


# ------------------------------------------------------------------ az_dust
def az_dust(c, lt, dur, key="year", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    kw = dict(lon0=-88.0, lat0=40.0)
    s, ox, oy = 10.4, W * 0.04, H * 0.03
    for pts in (SAM, AFRICA):
        _poly(c, pts, s, ox, oy, **kw); c.set_source_rgba(*LAND, a); c.fill()
    _poly(c, FOREST, s, ox, oy, **kw); c.set_source_rgba(*LEAF, a); c.fill()
    sx, sy = _proj(5, 22, s, ox, oy, **kw)                              # the Sahara
    c.save(); c.translate(sx, sy); c.scale(1.6, 0.6); c.arc(0, 0, 150, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(*SAND, 0.55 * a); c.fill()
    f = ease(prog(lt, 0.4, 3.0))
    fx, fy = _proj(-60, -2, s, ox, oy, **kw)
    rng = random.Random(28)
    for i in range(160):
        u = rng.random() * f
        x = lerp(sx - 60, fx, u) + rng.uniform(-40, 40) * (1 - 0.4 * u)
        y = lerp(sy, fy, u) + rng.uniform(-50, 50) + 60 * math.sin(math.pi * u) * -1
        c.arc(x, y, rng.uniform(2, 4.5), 0, 2 * math.pi); c.set_source_rgba(*SAND, 0.8 * a); c.fill()
    if labels:
        _b(c, "SAHARA", sx, sy - 110, 34, (*SAND, a))
        _b(c, "AMAZON", fx - 40, fy + 90, 34, (*GREEN, a))
        q = ease_out(prog(lt, 2.0, 2.8))
        _t(c, "~28 MILLION TONNES OF DUST A YEAR", W * 0.68, H * 0.66, 46, (*SAND, q))
    if stage >= 1 and labels:
        q = ease_out(prog(lt, 0.3, 1.1))
        _chip(c, "PHOSPHORUS: ~22,000 TONNES A YEAR", W * 0.68, H * 0.76, GOLD, q, size=34)


# ------------------------------------------------------------------ az_heat
def az_heat(c, lt, dur, key="k1000", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 2:
        _drought(c, lt, a, labels); return
    gy = H * 0.70
    # left: forest; right: bare land
    c.rectangle(0, gy, W / 2, H - gy); c.set_source_rgba(0.08, 0.20, 0.10, a); c.fill()
    c.rectangle(W / 2, gy, W / 2, H - gy); c.set_source_rgba(0.40, 0.28, 0.16, a); c.fill()
    for k in range(9):
        _tree(c, W * 0.05 + k * W * 0.05, gy, 300, a)
    _rain(c, W * 0.05, H * 0.16, W * 0.40, 160, lt, a)
    _cloud(c, W * 0.25, H * 0.15, 70, a); _cloud(c, W * 0.12, H * 0.17, 50, a)
    for k in range(8):
        _wisp(c, W * 0.06 + k * W * 0.055, gy - 280, lt, a, k, h=120)
    _rain(c, W * 0.58, H * 0.26, W * 0.30, 120, lt, 0.4 * a)
    _cloud(c, W * 0.74, H * 0.22, 46, 0.5 * a)
    c.move_to(W * 0.60, gy + 40); c.line_to(W * 0.96, gy + 70)
    c.set_source_rgba(*CYAN, 0.7 * a); c.set_line_width(8); c.stroke()               # runoff
    _glow(c, W * 0.86, H * 0.12, 120, GOLD, 0.6 * a)
    if labels:
        _b(c, "FOREST: WATER GOES BACK UP", W * 0.25, gy + 70, 32, (*GREEN, a))
        _b(c, "BARE LAND: IT RUNS AWAY", W * 0.75, gy + 130, 32, (*ORANGE, a))
    if stage >= 1 and labels:
        q = ease_out(prog(lt, 0.3, 1.1))
        rows = [("MUCH LESS RAIN", CYAN), ("A LONGER DRY SEASON", GOLD), ("SEVERAL DEGREES HOTTER", RED)]
        _rrect(c, W * 0.54, H * 0.36, W * 0.42, H * 0.30, 24); c.set_source_rgba(*INK, 0.85 * q); c.fill()
        _b(c, "CLIMATE MODELS, NO FOREST:", W * 0.75, H * 0.42, 30, (*WHITE, q))
        for i, (s, col) in enumerate(rows):
            qi = ease_out(prog(lt, 0.6 + 0.4 * i, 1.2 + 0.4 * i))
            _t(c, s, W * 0.75, H * 0.50 + i * H * 0.055, 42, (*col, qi))


def _drought(c, lt, a, labels):
    gx, top, base = W * 0.30, H * 0.18, H * 0.82
    c.rectangle(gx - 40, top, 80, base - top); c.set_source_rgba(*GREY, 0.25 * a); c.fill()
    for i in range(0, 11):
        y = lerp(base, top, i / 10)
        c.move_to(gx + 40, y); c.line_to(gx + 60, y); c.set_source_rgba(*GREY, a); c.set_line_width(3); c.stroke()
    lvl = lerp(0.75, 0.12, ease(prog(lt, 0.3, 3.0)))
    c.rectangle(gx - 40, lerp(base, top, lvl), 80, base - lerp(base, top, lvl)); c.set_source_rgba(*BLUE, a); c.fill()
    _b(c, "NORMAL", gx - 70, lerp(base, top, 0.75) + 10, 30, (*WHITE, a), align="r")
    c.move_to(gx - 60, lerp(base, top, 0.75)); c.line_to(gx + 60, lerp(base, top, 0.75))
    c.set_source_rgba(*WHITE, 0.7 * a); c.set_line_width(2); c.set_dash([8, 6]); c.stroke(); c.set_dash([])
    if labels:
        _t(c, "RIO NEGRO AT MANAUS", W * 0.66, H * 0.30, 56, (*WHITE, a))
        _b(c, "OCTOBER 2023", W * 0.66, H * 0.36, 34, (*GREY, a))
        q = ease_out(prog(lt, 2.4, 3.2))
        _t(c, "LOWEST IN 120+ YEARS OF RECORDS", W * 0.66, H * 0.48, 48, (*ORANGE, q))
        q2 = ease_out(prog(lt, 3.4, 4.2))
        _b(c, "RIVER DOLPHINS DIED IN OVERHEATED LAKES", W * 0.66, H * 0.58, 34, (*PINK, q2))


# ------------------------------------------------------------------ az_cities
def az_cities(c, lt, dur, key="cold", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    s, ox, oy = 12.0, W * 0.38 - 290, H * 0.05
    _poly(c, SAM, s, ox, oy); c.set_source_rgba(*LAND, a); c.fill()
    _poly(c, FOREST, s, ox, oy); c.set_source_rgba(*LEAF, a); c.fill()
    if stage >= 1:
        q = ease_out(prog(lt, 0.3, 1.2))
        _poly(c, PLATA, s, ox, oy); c.set_source_rgba(*GOLD, 0.30 * q); c.fill_preserve()
        c.set_source_rgba(*GOLD, 0.9 * q); c.set_line_width(3); c.stroke()
        f = ease(prog(lt, 0.5, 2.5))
        _line(c, FLOW, s, ox, oy, f); c.set_source_rgba(*VAPOUR, 0.8 * a); c.set_line_width(8); c.set_line_cap(1); c.stroke()
    for name, lo, la in CITIES:
        x, y = _proj(lo, la, s, ox, oy)
        pulse = 1 + 0.25 * math.sin(lt * 3 + lo)
        c.arc(x, y, 11 * pulse, 0, 2 * math.pi); c.set_source_rgba(*WHITE, a); c.fill()
        if labels:
            if name == "ASUNCIÓN": _b(c, name, x - 24, y + 10, 30, (*WHITE, a), align="r")
            else: _b(c, name, x + 24, y + 10, 30, (*WHITE, a), align="l")
    if labels:
        tx = W * 0.72
        if stage == 0:
            q = ease_out(prog(lt, 0.8, 1.6))
            _t(c, "THOUSANDS OF KM AWAY", tx, H * 0.30, 60, (*GOLD, q))
            _b(c, "CITIES THAT DEPEND ON FOREST RAIN", tx, H * 0.36, 34, (*WHITE, q))
        else:
            q = ease_out(prog(lt, 2.0, 2.8))
            _t(c, "~70%", tx + 60, H * 0.26, 110, (*GOLD, q))
            _b(c, "OF THE RIO DE LA PLATA BASIN'S WATER", tx + 60, H * 0.33, 32, (*WHITE, q))
            _b(c, "COMES FROM AMAZON VAPOUR (2010 STUDY)", tx + 60, H * 0.37, 32, (*WHITE, q))


# ------------------------------------------------------------------ az_farm
def _bean(c, x, y, a):
    c.set_source_rgba(*GOLD, a)
    for dx in (-26, 0, 26):
        c.save(); c.translate(x + dx, y); c.scale(0.8, 1.0); c.arc(0, 0, 22, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgba(*LEAF2, a); c.move_to(x - 50, y + 40); c.curve_to(x - 10, y + 10, x + 10, y + 10, x + 50, y + 40)
    c.set_line_width(8); c.stroke()


def _maize(c, x, y, a):
    c.save(); c.translate(x, y); c.rotate(0.3)
    c.set_source_rgba(1.0, 0.82, 0.30, a)
    c.save(); c.scale(0.45, 1.0); c.arc(0, 0, 70, 0, 2 * math.pi); c.restore(); c.fill()
    c.set_source_rgba(0.85, 0.65, 0.20, a)
    for i in range(-3, 4):
        for j in (-1, 0, 1):
            c.arc(j * 11, i * 17, 4, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*LEAF2, a)
    for k in (-1, 1):
        c.move_to(0, 70); c.curve_to(k * 50, 40, k * 60, -10, k * 40, -50); c.curve_to(k * 30, 10, k * 10, 40, 0, 70); c.fill()
    c.restore()


def _coffee(c, x, y, a):
    c.set_source_rgba(*WHITE, a)
    _rrect(c, x - 45, y - 30, 90, 80, 14); c.fill()
    c.arc(x + 52, y + 8, 20, -math.pi / 2, math.pi / 2); c.set_line_width(9); c.stroke()
    c.set_source_rgba(0.35, 0.20, 0.10, a); c.rectangle(x - 38, y - 24, 76, 14); c.fill()
    for k in range(3):
        _wisp(c, x - 25 + k * 25, y - 40, 0.5 + k, a, k, h=60)


def _cow(c, x, y, a):
    c.set_source_rgba(*WHITE, a)
    _rrect(c, x - 70, y - 30, 140, 70, 30); c.fill()
    _rrect(c, x + 50, y - 55, 50, 50, 16); c.fill()
    for lx in (-55, -25, 25, 50):
        c.rectangle(x + lx - 6, y + 30, 12, 40); c.fill()
    c.set_source_rgba(*INK, a)
    for sx, sy, r in ((-30, -5, 16), (15, 10, 12)):
        c.arc(x + sx, y + sy, r, 0, 2 * math.pi); c.fill()


def _dam(c, x, y, a):
    c.set_source_rgba(*GREY, a)
    c.move_to(x - 90, y + 60); c.line_to(x - 60, y - 60); c.line_to(x + 60, y - 60); c.line_to(x + 90, y + 60)
    c.close_path(); c.fill()
    c.set_source_rgba(*BLUE, a); c.rectangle(x - 160, y - 40, 100, 100); c.fill()
    c.set_source_rgba(*GOLD, a); c.move_to(x + 10, y - 40); c.line_to(x - 10, y); c.line_to(x + 10, y)
    c.line_to(x - 10, y + 40); c.set_line_width(6); c.stroke()


def az_farm(c, lt, dur, key="k1000", labels=True, upto=3):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    items = [(_bean, "SOYBEANS"), (_maize, "MAIZE"), (_coffee, "COFFEE"), (_cow, "CATTLE"), (_dam, "HYDROPOWER")]
    n = 4 if upto <= 3 else 5
    for i in range(n):
        fn, name = items[i]
        x = W * (0.14 + 0.18 * i)
        if upto <= 3:
            q = ease_out(prog(lt, 0.3 + 0.5 * i, 0.9 + 0.5 * i))
        else:
            q = a if i < 4 else ease_out(prog(lt, 0.4, 1.2))
        fn(c, x, H * 0.48, q * a)
        if labels: _b(c, name, x, H * 0.66, 34, (*WHITE, q * a))
    if labels:
        if upto <= 3:
            _t(c, "ONE OF EARTH'S BIGGEST FARM REGIONS", W / 2, H * 0.16, 56, (*GOLD, a))
        else:
            q = ease_out(prog(lt, 1.0, 1.8))
            _t(c, "~60% OF BRAZIL'S POWER: HYDRO", W / 2, H * 0.16, 56, (*CYAN, q))
            _b(c, "LESS RAIN, EMPTIER DAMS", W / 2, H * 0.23, 36, (*WHITE, q))


# ------------------------------------------------------------------ az_carbon
def az_carbon(c, lt, dur, key="k1000", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    base = H * 0.70
    f = ease(prog(lt, 0.3, 2.0))
    h1 = (base - H * 0.22) * f
    _rrect(c, W * 0.22, base - h1, 260, h1, 18); c.set_source_rgba(*LEAF2, 0.9 * a); c.fill()
    q = ease_out(prog(lt, 1.6, 2.4))
    h2 = (base - H * 0.22) * 10 / 175 * q
    _rrect(c, W * 0.62, base - h2, 260, h2, 12); c.set_source_rgba(*GREY, 0.9 * a); c.fill()
    if labels:
        _t(c, "150-200 BILLION TONNES", W * 0.22 + 130, base + 56, 40, (*GREEN, a))
        _b(c, "CARBON IN THE FOREST", W * 0.22 + 130, base + 100, 30, (*WHITE, a))
        _t(c, "~10 BILLION TONNES", W * 0.62 + 130, base + 56, 40, (*GREY, q))
        _b(c, "FOSSIL CARBON, ONE YEAR", W * 0.62 + 130, base + 100, 30, (*WHITE, q))
        q2 = ease_out(prog(lt, 2.8, 3.6))
        _t(c, "MORE THAN 10 YEARS OF EMISSIONS", W / 2, H * 0.12, 56, (*GOLD, q2))


# ------------------------------------------------------------------ az_oxygen
def az_oxygen(c, lt, dur, key="k1000", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    q0 = ease_out(prog(lt, 0.2, 1.0))
    _t(c, "\"20% OF THE WORLD'S OXYGEN\"", W / 2, H * 0.14, 60, (*WHITE, q0)) if labels else None
    q1 = ease_out(prog(lt, 1.4, 1.9))
    if labels and q1 > 0:                                              # a strike through the myth
        c.move_to(W * 0.20, H * 0.12); c.line_to(lerp(W * 0.20, W * 0.80, q1), H * 0.12)
        c.set_source_rgba(*RED, a); c.set_line_width(8); c.stroke()
        _chip(c, "MYTH", W / 2, H * 0.24, RED, q1, size=40)
    base = H * 0.74; top = H * 0.36
    f = ease(prog(lt, 2.0, 3.4))
    for i, (name, col) in enumerate((("MADE BY PLANTS (DAY)", GREEN), ("USED BY PLANTS, ANIMALS, MICROBES", ORANGE))):
        x = W * (0.32 + 0.36 * i)
        h = (base - top) * (1.0 if i == 0 else 0.97) * f
        _rrect(c, x - 120, base - h, 240, h, 16); c.set_source_rgba(*col, 0.85 * a); c.fill()
        if labels: _b(c, name, x, base + 46, 30, (*WHITE, a))
    if labels:
        q = ease_out(prog(lt, 3.6, 4.4))
        _t(c, "NET: CLOSE TO ZERO", W / 2, base + 110, 46, (*GOLD, q))


# ------------------------------------------------------------------ az_tip
def az_tip(c, lt, dur, key="million", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy, R = W * 0.36, H * 0.70, 340
    def ang(v): return math.pi + math.pi * v / 0.5                       # 0 .. 50 % across the half dial
    c.arc(cx, cy, R, math.pi, 2 * math.pi); c.set_source_rgba(*GREY, 0.25 * a); c.set_line_width(46); c.stroke()
    if stage >= 1:
        q = ease_out(prog(lt, 0.3, 1.0)) if stage == 1 else a
        c.arc(cx, cy, R, ang(0.20), ang(0.25)); c.set_source_rgba(*RED, 0.85 * q); c.set_line_width(46); c.stroke()
    f = ease(prog(lt, 0.3, 2.0)) if stage == 0 else 1.0
    v = 0.17 * f
    c.arc(cx, cy, R, math.pi, ang(v)); c.set_source_rgba(*ORANGE, a); c.set_line_width(46); c.stroke()
    nx, ny = cx + (R - 60) * math.cos(ang(v)), cy + (R - 60) * math.sin(ang(v))
    c.move_to(cx, cy); c.line_to(nx, ny); c.set_source_rgba(*WHITE, a); c.set_line_width(8); c.stroke()
    c.arc(cx, cy, 18, 0, 2 * math.pi); c.fill()
    if labels:
        for t, lab in ((0.0, "0%"), (0.25, "25%"), (0.5, "50%")):
            _b(c, lab, cx + (R + 70) * math.cos(ang(t)), cy + (R + 70) * math.sin(ang(t)) + 12, 30, (*GREY, a))
        _t(c, "AMAZON FOREST CLEARED", cx, cy + 90, 40, (*WHITE, a))
        tx = W * 0.76
        _t(c, "~1/6 SO FAR", tx, H * 0.30, 60, (*ORANGE, a))
        if stage >= 1:
            q = ease_out(prog(lt, 0.8, 1.6)) if stage == 1 else a
            _t(c, "WARNING ZONE: 1/5 TO 1/4", tx, H * 0.42, 46, (*RED, q))
            _b(c, "WHERE SCIENTISTS FEAR A TIPPING POINT", tx, H * 0.48, 30, (*WHITE, q))
        if stage >= 2:
            q = ease_out(prog(lt, 0.4, 1.2))
            _rrect(c, tx - 330, H * 0.56, 660, 150, 24); c.set_source_rgba(*INK, 0.85 * q); c.fill()
            _t(c, "> 3/4 OF THE FOREST", tx, H * 0.62, 50, (*GOLD, q))
            _b(c, "LOSING RESILIENCE SINCE THE EARLY 2000s", tx, H * 0.67, 30, (*WHITE, q))


# ------------------------------------------------------------------ az_savanna
def az_savanna(c, lt, dur, key="million", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    gy = H * 0.76
    panels = [("RAINFOREST", LEAF2, 9, 1.0), ("DRIER, MORE FIRES", (0.60, 0.62, 0.30), 5, 0.75),
              ("SCRUBBY GRASSLAND", DRY, 2, 0.5)]
    for i, (name, col, n, hs) in enumerate(panels):
        q = ease_out(prog(lt, 0.3 + 1.0 * i, 1.0 + 1.0 * i))
        x0 = W * (0.03 + 0.33 * i); w = W * 0.30
        _rrect(c, x0, H * 0.20, w, gy - H * 0.20 + 40, 22); c.set_source_rgba(*INK, 0.6 * q); c.fill()
        c.rectangle(x0, gy, w, 40); c.set_source_rgba(*(0.10, 0.20, 0.10) if i == 0 else (0.40, 0.30, 0.16), q); c.fill()
        for k in range(n):
            _tree(c, x0 + w * (k + 0.5) / n, gy, 260 * hs, q, col)
        if i == 2:
            c.set_source_rgba(0.80, 0.70, 0.35, q)
            for k in range(30):
                gx = x0 + 10 + k * (w - 20) / 30
                c.move_to(gx, gy); c.line_to(gx + 4, gy - 30 - 10 * math.sin(k)); c.set_line_width(3); c.stroke()
        if i == 1:
            for k in range(3):
                fx = x0 + w * (0.2 + 0.3 * k); fl = 40 + 12 * math.sin(lt * 9 + k)
                c.move_to(fx - 20, gy); c.curve_to(fx - 20, gy - fl, fx, gy - fl * 1.4, fx, gy - fl * 1.6)
                c.curve_to(fx, gy - fl * 1.4, fx + 20, gy - fl, fx + 20, gy); c.close_path()
                c.set_source_rgba(1.0, 0.55, 0.15, q * 0.9); c.fill()
        if labels: _t(c, name, x0 + w / 2, H * 0.17, 38, (*WHITE, q))
        if i < 2: _arrow(c, x0 + w + 4, H * 0.48, x0 + w + W * 0.03 - 4, H * 0.48, GOLD, a * q, lw=5, head=16)


# ------------------------------------------------------------------ az_source
def az_source(c, lt, dur, key="million", labels=True):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    # a small plane flying a sampling loop over the forest
    gy = H * 0.80
    for k in range(16):
        _canopy(c, W * 0.03 + k * W * 0.064, gy, 44, LEAF if k % 3 else DRY, a)
    px = lerp(-120, W + 120, (lt * 0.08) % 1.0); py = H * 0.20
    c.set_source_rgba(*WHITE, a)
    _rrect(c, px - 60, py - 10, 120, 22, 10); c.fill()
    c.move_to(px - 10, py); c.line_to(px - 40, py - 40); c.line_to(px + 5, py); c.close_path(); c.fill()
    c.move_to(px - 50, py); c.line_to(px - 66, py - 22); c.line_to(px - 44, py); c.close_path(); c.fill()
    base = H * 0.66
    f = ease(prog(lt, 0.6, 2.4))
    for i, (name, col, v) in enumerate((("CARBON ABSORBED", GREEN, 0.6), ("CARBON RELEASED", ORANGE, 0.9))):
        x = W * (0.34 + 0.32 * i); h = 300 * v * f
        _rrect(c, x - 110, base - h, 220, h, 16); c.set_source_rgba(*col, 0.85 * a); c.fill()
        if labels: _b(c, name, x, base + 44, 30, (*WHITE, a))
    if labels:
        _t(c, "SOUTH-EAST AMAZON", W / 2, H * 0.30, 52, (*WHITE, a))
        _b(c, "AIR SAMPLES FROM SMALL PLANES (2021 STUDY)", W / 2, H * 0.35, 30, (*GREY, a))
        _b(c, "(SKETCH: RELEASE NOW BIGGER THAN UPTAKE)", W / 2, base + 90, 26, (*GREY, a))


# ------------------------------------------------------------------ az_hope
def az_hope(c, lt, dur, key="payoff", labels=True, stage=0):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.6))
    if stage == 0:
        vals = [("2021", 1.00), ("2022", 0.89), ("2023", 0.69), ("2024", 0.48)]   # shape of INPE PRODES (rounded)
        base = H * 0.76; full = H * 0.44
        for i, (yr, v) in enumerate(vals):
            q = ease(prog(lt, 0.3 + 0.4 * i, 1.0 + 0.4 * i))
            x = W * (0.24 + 0.17 * i); h = full * v * q
            col = ORANGE if i < 2 else GREEN
            _rrect(c, x - 70, base - h, 140, h, 14); c.set_source_rgba(*col, 0.85 * a); c.fill()
            if labels: _b(c, yr, x, base + 46, 34, (*WHITE, a))
        if labels:
            _t(c, "FOREST CLEARED PER YEAR, BRAZIL'S AMAZON", W / 2, H * 0.14, 48, (*WHITE, a))
            q = ease_out(prog(lt, 2.4, 3.2))
            _t(c, "FALLING FAST", W * 0.80, H * 0.30, 50, (*GREEN, q))
            _b(c, "(INPE, ROUNDED)", W / 2, base + 96, 26, (*GREY, a))
    else:
        gy = H * 0.76
        c.rectangle(0, gy, W, H - gy); c.set_source_rgba(0.10, 0.18, 0.10, a); c.fill()
        g = ease(prog(lt, 0.4, 3.4))
        for k in range(10):                                            # regrowth from saplings to trees
            _tree(c, W * 0.56 + k * W * 0.044, gy, lerp(60, 300, clamp(g * 1.3 - k * 0.04, 0, 1)), a)
        for k in range(7):
            _tree(c, W * 0.06 + k * W * 0.052, gy, 320, a, LEAF)
        c.move_to(W * 0.48, H * 0.18); c.line_to(W * 0.48, gy); c.set_source_rgba(*GREY, 0.4 * a)
        c.set_line_width(3); c.set_dash([10, 10]); c.stroke(); c.set_dash([])
        if labels:
            _t(c, "INDIGENOUS LANDS", W * 0.24, H * 0.22, 46, (*GREEN, a))
            _b(c, "FAR LESS CLEARING", W * 0.25, H * 0.28, 32, (*WHITE, a))
            q = ease_out(prog(lt, 1.6, 2.4))
            _t(c, "LEFT ALONE, IT GROWS BACK", W * 0.74, H * 0.22, 46, (*GOLD, q))
            _b(c, "WITHIN DECADES", W * 0.74, H * 0.28, 32, (*WHITE, q))


# ------------------------------------------------------------------ az_recap
RECAP = [("TREES PUMP RIVERS OF WATER INTO THE SKY", VAPOUR), ("THE FOREST STARTS ITS OWN RAINY SEASON", GREEN),
         ("ITS RAIN FEEDS FARMS, CITIES AND DAMS", GOLD), ("LOSING IT: LESS RAIN, NOT LESS OXYGEN", ORANGE),
         ("MOST OF IT IS STILL STANDING", GREEN)]


def az_recap(c, lt, dur, key="payoff", labels=True, upto=5):
    _bg(c, lt)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3 + 0.8 * (i - max(0, upto - 2)), 0.9 + 0.8 * (i - max(0, upto - 2))))
        y = H * 0.14 + i * H * 0.145
        _rrect(c, W * 0.08, y - 50, W * 0.84, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.08 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.08 + 60, y + 12, 36, (*INK, qi))
        _t(c, txt, W * 0.08 + 120, y + 14, 42, (*WHITE, qi), align="l")


VIZ = {"az_map": az_map, "az_count": az_count, "az_life": az_life, "az_tree": az_tree, "az_rivers": az_rivers,
       "az_recycle": az_recycle, "az_season": az_season, "az_seeds": az_seeds, "az_dust": az_dust,
       "az_heat": az_heat, "az_cities": az_cities, "az_farm": az_farm, "az_carbon": az_carbon,
       "az_oxygen": az_oxygen, "az_tip": az_tip, "az_savanna": az_savanna, "az_source": az_source,
       "az_hope": az_hope, "az_recap": az_recap}
