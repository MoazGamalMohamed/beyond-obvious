# -*- coding: utf-8 -*-
"""Earth-stops-spinning visuals drawn in cairo (used by topics/spin.py via viz=..., options in vopt={...}).

  spinspeed - how fast the ground moves: about 1,670 km/h at the equator, 1,180 km/h at 45 degrees, 0 at the poles
              (v = 2 pi R cos(lat) / 23.93 h).
  windbar   - wind speeds: strongest hurricane winds ~300 km/h; record gust 408 km/h (Barrow Island, 1996, WMO);
              speed of sound ~1,225 km/h; the stopped-Earth wind at the equator ~1,670 km/h. vopt upto=N.
  flyeast   - the ground stops, everything loose keeps going east (houses, trees, water, air).
  yearday   - Earth still orbits but no longer turns: one side faces the Sun for six months, then six months of night.
  nocyclone - Coriolis turns winds into spirals; without rotation, no hurricanes (they already never form right on
              the equator, where the effect is zero). vopt off=True shows the stopped case.
  eqbulge   - Earth is about 21 km wider in radius at the equator than at the poles; the oceans bulge about 8 km
              (Esri, Fraczek 2010). vopt drain=True: the water runs to the poles.
  newmap    - schematic: two polar oceans and one continent wrapped around the equator (Esri model, 2010).
  daygrow   - the day is getting longer: ~18.7 h 1.4 billion years ago (Meyers & Malinverno 2018), ~22 h in the
              Devonian (~400 days a year), 24 h now; +1.8 ms per century (Stephenson et al. 2016).
  geosat    - a geostationary satellite still circles every 24 h, so over a stopped Earth it would cross the sky.
  spinrecap - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
SKY = (0.45, 0.80, 1.00)
SEA = (0.18, 0.45, 0.85)
LAND = (0.40, 0.72, 0.42)
RED = (1.00, 0.38, 0.32)
GREY = (0.60, 0.64, 0.72)
SUN = (1.00, 0.84, 0.40)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _rrect(c, x, y, w, h, r):
    r = min(r, w / 2, h / 2)
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _globe(c, x, y, r, a, rot=0.0, lit=None):
    """A simple globe: sea disc, a few drifting land blobs, latitude lines. lit = angle the sunlight comes from."""
    c.save(); c.arc(x, y, r, 0, 2 * math.pi); c.clip()
    c.set_source_rgba(*SEA, a); c.paint()
    for k in range(7):                                  # land patches moving with rot
        ph = (rot + k * 0.9) % (2 * math.pi)
        lx = x + r * math.sin(ph) * 0.95
        ly = y + r * (0.55 * math.sin(k * 2.3))
        if math.cos(ph) < 0: continue
        sx = abs(math.cos(ph))
        c.save(); c.translate(lx, ly); c.scale(max(sx, 0.08), 1.0)
        c.arc(0, 0, r * (0.16 + 0.06 * (k % 3)), 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*LAND, a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.18 * a); c.set_line_width(2)
    for lat in (-60, -30, 0, 30, 60):
        yy = y - r * math.sin(math.radians(lat)); ww = r * math.cos(math.radians(lat))
        c.move_to(x - ww, yy); c.line_to(x + ww, yy); c.stroke()
    if lit is not None:                                 # night side shade
        g = cairo.LinearGradient(x + r * math.cos(lit), y, x - r * math.cos(lit), y)
        g.add_color_stop_rgba(0.0, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.45, 0, 0, 0, 0.0)
        g.add_color_stop_rgba(0.62, 0, 0, 0, 0.75 * a); g.add_color_stop_rgba(1.0, 0, 0, 0, 0.85 * a)
        c.set_source(g); c.paint()
    c.restore()
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(0.85, 0.92, 1.0, 0.6 * a); c.set_line_width(3); c.stroke()


# ------------------------------------------------------------------ spinspeed
def spinspeed(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y, r = W * 0.34, H * 0.52, 300
    _glow(c, x, y, r * 1.4, SKY, 0.12 * a)
    _globe(c, x, y, r, a, rot=lt * 0.6)
    rows = [(0, "1,670 KM/H", "EQUATOR"), (45, "1,180 KM/H", "45 DEGREES: PARIS, MINNEAPOLIS"), (90, "0 KM/H", "THE POLES")]
    for i, (lat, sp, lab) in enumerate(rows):
        q = ease_out(prog(lt, 0.6 + 0.8 * i, 1.2 + 0.8 * i))
        if q <= 0: continue
        yy = y - r * math.sin(math.radians(lat)) + (16 if lat == 90 else 0)
        xx = x + r * math.cos(math.radians(lat))
        ly = (y, y - 170, y - 340)[i]
        c.set_source_rgba(*GOLD, q); c.arc(xx, yy, 10, 0, 2 * math.pi); c.fill()
        c.set_line_width(3); c.move_to(xx + 14, yy); c.line_to(W * 0.56, ly); c.line_to(W * 0.60, ly); c.stroke()
        if labels:
            _t(c, sp, W * 0.62, ly + 12, 56, (*GOLD, q), align="l")
            _t(c, lab, W * 0.62, ly + 52, 26, (*sc.SUB, q), align="l")
    if labels:
        _t(c, "HOW FAST THE GROUND UNDER YOU IS MOVING", W / 2, 120, 40, (*sc.INK, a))


# ------------------------------------------------------------------ windbar
WROWS = [("STRONG HURRICANE", 300, SKY), ("RECORD GUST, 1996", 408, GOLD),
         ("SPEED OF SOUND", 1225, GREY), ("STOPPED EARTH, EQUATOR", 1670, RED)]


def windbar(c, lt, dur, key="week", labels=True, upto=None):
    rows = WROWS[:upto] if upto else WROWS
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, rh, span = W * 0.10, H * 0.24, 140, W * 0.52
    if labels: _t(c, "WIND SPEEDS, KM/H", W / 2, 140, 44, (*sc.INK, a))
    for i, (lab, v, col) in enumerate(rows):
        q = ease(prog(lt, 0.4 + 0.7 * i, 1.2 + 0.7 * i))
        if q <= 0: continue
        y = y0 + rh * i
        if labels: _t(c, lab, x0, y + 40, 34, (*sc.INK, q), align="l")
        bw = span * v / 1670 * q
        _rrect(c, x0 + W * 0.26, y + 6, max(bw, 14), 54, 12); c.set_source_rgba(*col, 0.92); c.fill()
        if labels: _t(c, "{:,}".format(v), x0 + W * 0.26 + bw + 20, y + 50, 44, (*col, q), align="l")


# ------------------------------------------------------------------ flyeast
def flyeast(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.72
    c.set_source_rgba(*LAND, a); c.rectangle(0, gy, W, H - gy); c.fill()
    q = ease(prog(lt, 1.0, 3.2))
    items = [(0.18, "house"), (0.34, "tree"), (0.50, "house"), (0.66, "tree"), (0.80, "house")]
    for i, (fx, kind) in enumerate(items):
        dx = W * 1.1 * q ** 1.6 * (0.8 + 0.1 * i)
        x = W * fx + dx; tilt = 0.8 * q
        c.save(); c.translate(x, gy); c.rotate(tilt * (0.3 + 0.1 * i))
        if kind == "house":
            c.rectangle(-60, -100, 120, 100); c.set_source_rgba(0.95, 0.85, 0.70, a); c.fill()
            c.move_to(-75, -100); c.line_to(0, -160); c.line_to(75, -100); c.close_path(); c.set_source_rgba(*RED, a); c.fill()
        else:
            c.rectangle(-10, -120, 20, 120); c.set_source_rgba(0.45, 0.30, 0.18, a); c.fill()
            c.arc(0, -150, 60, 0, 2 * math.pi); c.set_source_rgba(0.30, 0.62, 0.34, a); c.fill()
        c.restore()
    for k in range(14):                                 # streaks of air
        y = H * 0.20 + 36 * k
        x = (W * (k * 0.37 % 1) + lt * 900) % (W + 400) - 200
        c.set_source_rgba(1, 1, 1, 0.25 * a * q); c.set_line_width(4)
        c.move_to(x, y); c.line_to(x + 220, y); c.stroke()
    if labels:
        _t(c, "THE GROUND STOPS. NOTHING ELSE DOES.", W / 2, 130, 44, (*sc.INK, a))
        b = ease_out(prog(lt, 1.2, 1.7))
        _t(c, "EAST", W * 0.88, H * 0.30, 60, (*GOLD, b))
        c.set_source_rgba(*GOLD, b); c.set_line_width(6)
        c.move_to(W * 0.80, H * 0.36); c.line_to(W * 0.95, H * 0.36); c.stroke()
        c.move_to(W * 0.95, H * 0.36); c.line_to(W * 0.93, H * 0.34); c.line_to(W * 0.93, H * 0.38); c.close_path(); c.fill()


# ------------------------------------------------------------------ yearday
def yearday(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.50, H * 0.54, 300
    _glow(c, cx, cy, 160, SUN, 0.8 * a)
    c.arc(cx, cy, 60, 0, 2 * math.pi); c.set_source_rgba(*SUN, a); c.fill()
    c.set_source_rgba(1, 1, 1, 0.2 * a); c.set_line_width(2); c.set_dash([10, 10])
    c.arc(cx, cy, R, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    th = -math.pi / 2 + lt / max(dur, 1) * 2 * math.pi * 0.9
    ex, ey = cx + R * math.cos(th), cy + R * math.sin(th)
    # stopped Earth: the same side (marked) points one fixed way in space
    _globe(c, ex, ey, 90, a, rot=0.0, lit=math.atan2(cy - ey, cx - ex) if False else None)
    ang = math.atan2(cy - ey, cx - ex)
    g = cairo.LinearGradient(ex + 90 * math.cos(ang), ey + 90 * math.sin(ang), ex - 90 * math.cos(ang), ey - 90 * math.sin(ang))
    g.add_color_stop_rgba(0, 0, 0, 0, 0); g.add_color_stop_rgba(0.5, 0, 0, 0, 0.0); g.add_color_stop_rgba(0.55, 0, 0, 0, 0.75 * a); g.add_color_stop_rgba(1, 0, 0, 0, 0.8 * a)
    c.save(); c.arc(ex, ey, 90, 0, 2 * math.pi); c.clip(); c.set_source(g); c.paint(); c.restore()
    c.set_source_rgba(*RED, a); c.arc(ex - 60, ey, 14, 0, 2 * math.pi); c.fill()     # "you": fixed on the left side
    if labels:
        _t(c, "NO SPIN, STILL IN ORBIT", W / 2, 120, 44, (*sc.INK, a))
        lit = math.cos(ang - math.pi) > 0
        _t(c, "YOU: " + ("DAY" if lit else "NIGHT"), W * 0.84, H * 0.30, 50, (*(GOLD if lit else SKY), a))
        b = ease_out(prog(lt, 1.5, 2.0))
        _t(c, "ONE DAY = ONE YEAR", W * 0.16, H * 0.30, 50, (*GOLD, b))
        _t(c, "SIX MONTHS OF LIGHT, SIX OF DARK", W * 0.16, H * 0.30 + 46, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ nocyclone
def nocyclone(c, lt, dur, key="year", labels=True, off=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    for j, stopped in enumerate((False, True)):
        if off is False and stopped and lt < 2.0: continue
        x, y = W * (0.30 + 0.40 * j), H * 0.52
        q = ease_out(prog(lt, 0.3 + 1.7 * j, 0.9 + 1.7 * j))
        if q <= 0: continue
        for k in range(18):
            ang0 = k * 2 * math.pi / 18
            c.set_source_rgba(*(SKY if not stopped else GREY), 0.85 * q); c.set_line_width(5)
            c.new_path()
            for s in range(30):
                rr = 260 - 8 * s
                twist = (0.06 * s if not stopped else 0.0)
                aa = ang0 + twist + (lt * 0.8 if not stopped else 0)
                px, py = x + rr * math.cos(aa), y + rr * math.sin(aa) * 0.9
                c.line_to(px, py)
            c.stroke()
        if labels:
            _t(c, "SPINNING EARTH" if not stopped else "STOPPED EARTH", x, H * 0.84, 40, (*sc.INK, q))
            _t(c, "AIR SPIRALS IN: A STORM" if not stopped else "AIR FLOWS STRAIGHT IN: NO SPIRAL", x, H * 0.84 + 44, 26, (*sc.SUB, q))
    if labels: _t(c, "WHY STORMS SPIN", W / 2, 120, 44, (*sc.INK, a))


# ------------------------------------------------------------------ bulge
def bulge(c, lt, dur, key="k1000", labels=True, drain=False):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y, r = W * 0.40, H * 0.54, 300
    sq = 1.0 + 0.10 * (1 - (ease(prog(lt, 1.0, 3.0)) if drain else 0))   # exaggerated
    c.save(); c.translate(x, y); c.scale(sq, 1.0 / sq ** 0.2)
    c.arc(0, 0, r, 0, 2 * math.pi); c.set_source_rgba(*SEA, a); c.fill()
    c.arc(0, 0, r * 0.93, 0, 2 * math.pi); c.set_source_rgba(0.55, 0.42, 0.30, a); c.fill()
    c.restore()
    if drain:
        q = ease(prog(lt, 1.0, 3.0))
        for sy in (-1, 1):
            c.save(); c.translate(x, y + sy * r * 0.88); c.scale(1.0, 0.18 + 0.14 * q)
            c.arc(0, 0, r * 0.50, 0, 2 * math.pi); c.restore()
            c.set_source_rgba(*SEA, a * (0.4 + 0.6 * q)); c.fill()
    c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.set_dash([8, 8])
    c.arc(x, y, r, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    if labels:
        _t(c, "EARTH IS FATTER AT THE EQUATOR", W / 2, 120, 44, (*sc.INK, a))
        b = ease_out(prog(lt, 0.8, 1.3))
        _t(c, "~21 KM WIDER IN RADIUS", W * 0.80, H * 0.44, 46, (*GOLD, b))
        _t(c, "OCEANS BULGE ~8 KM", W * 0.80, H * 0.44 + 60, 40, (*SKY, b))
        _t(c, "SHAPE EXAGGERATED", W * 0.80, H * 0.44 + 104, 24, (*sc.SUB, b))
        if drain:
            d = ease_out(prog(lt, 2.6, 3.1))
            _t(c, "NO SPIN: THE WATER RUNS TO THE POLES", W / 2, H * 0.92, 36, (*GOLD, d))


# ------------------------------------------------------------------ newmap
def newmap(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, y0, w, h = W * 0.14, H * 0.20, W * 0.72, H * 0.60
    _rrect(c, x0, y0, w, h, 24); c.set_source_rgba(*SEA, a); c.fill()
    q = ease(prog(lt, 0.5, 2.5))
    band = h * (0.18 + 0.38 * q)
    c.save(); _rrect(c, x0, y0, w, h, 24); c.clip()
    c.new_path(); c.move_to(x0, y0 + h / 2 - band / 2)
    for k in range(41):
        xx = x0 + w * k / 40
        c.line_to(xx, y0 + h / 2 - band / 2 + 18 * math.sin(k * 0.9))
    for k in range(40, -1, -1):
        xx = x0 + w * k / 40
        c.line_to(xx, y0 + h / 2 + band / 2 + 18 * math.sin(k * 1.3 + 1))
    c.close_path(); c.set_source_rgba(*LAND, a); c.fill()
    c.restore()
    if labels:
        _t(c, "THE NEW MAP (SCHEMATIC)", W / 2, 120, 44, (*sc.INK, a))
        b = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "NORTHERN OCEAN", W / 2, y0 + 70, 40, (*sc.INK, b))
        _t(c, "ONE CONTINENT AROUND THE EQUATOR", W / 2, y0 + h / 2 + 14, 42, (*sc.INK, b))
        _t(c, "SOUTHERN OCEAN", W / 2, y0 + h - 40, 40, (*sc.INK, b))
        _t(c, "AFTER ESRI, FRACZEK 2010", x0 + w, y0 + h + 40, 24, (*sc.SUB, b), align="r")


# ------------------------------------------------------------------ daylen
DROWS = [("1.4 BILLION YEARS AGO", 18.7), ("400 MILLION YEARS AGO", 21.9), ("TODAY", 24.0)]


def daylen(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    base, top = H * 0.74, H * 0.26
    if labels: _t(c, "HOW LONG A DAY LASTED", W / 2, 130, 44, (*sc.INK, a))
    for j, (lab, hrs) in enumerate(DROWS):
        x = W * (0.28 + 0.22 * j)
        q = ease(prog(lt, 0.4 + 0.7 * j, 1.2 + 0.7 * j))
        if q <= 0: continue
        bh = (base - top) * hrs / 24.0 * q
        col = tuple(lerp(SKY[i], GOLD[i], j / 2.0) for i in range(3))
        _rrect(c, x - 90, base - bh, 180, bh, 16); c.set_source_rgba(*col, 0.92); c.fill()
        if labels:
            _t(c, ("%.1f H" % hrs) if hrs % 1 else ("%d H" % hrs), x, base - bh - 24, 48, (*col, q))
            _t(c, lab, x, base + 50, 28, (*sc.INK, q))
    if labels:
        q = ease_out(prog(lt, 2.8, 3.3))
        _t(c, "+1.8 MILLISECONDS PER CENTURY", W / 2, base + 120, 38, (*GOLD, q))


# ------------------------------------------------------------------ geosat
def geosat(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x, y, r = W * 0.50, H * 0.55, 140
    for j, stopped in enumerate((False, True)):
        cx = W * (0.28 + 0.44 * j)
        rot = 0.0 if stopped else lt * 0.9
        _globe(c, cx, y, r, a, rot=rot)
        c.set_source_rgba(1, 1, 1, 0.2 * a); c.set_line_width(2); c.set_dash([8, 8]); c.arc(cx, y, 300, 0, 2 * math.pi); c.stroke(); c.set_dash([])
        th = lt * 0.9
        sx, sy = cx + 300 * math.cos(th), y + 300 * math.sin(th) * 0.5
        c.set_source_rgba(*GOLD, a); c.rectangle(sx - 12, sy - 8, 24, 16); c.fill()
        c.rectangle(sx - 40, sy - 3, 22, 6); c.rectangle(sx + 18, sy - 3, 22, 6); c.fill()
        if not stopped:   # the spot under it turns along
            px, py = cx + r * math.cos(th), y + r * math.sin(th) * 0.5
            c.set_source_rgba(*RED, a); c.arc(px, py, 10, 0, 2 * math.pi); c.fill()
            c.set_line_width(2); c.move_to(px, py); c.line_to(sx, sy); c.stroke()
        if labels:
            _t(c, "SPINNING: IT HANGS STILL IN YOUR SKY" if not stopped else "STOPPED: IT CROSSES THE SKY", cx, H * 0.90, 30, (*sc.INK, a))
    if labels: _t(c, "A WEATHER SATELLITE, 36,000 KM UP", W / 2, 120, 42, (*sc.INK, a))


# ------------------------------------------------------------------ spinrecap
SPROWS = [("FIRST SECOND", "everything loose flies east at up to 1,670 km/h"),
          ("FIRST DAY", "supersonic winds, oceans surging east"),
          ("FIRST YEAR", "one day lasts a year, no hurricanes"),
          ("THE LONG RUN", "two polar oceans, one ring-shaped continent")]


def spinrecap(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = SPROWS[:upto] if upto else SPROWS
    x0, y0, rh = W * 0.14, H * 0.18, 150
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "IF EARTH STOPPED SPINNING", x0, y0 - 30, 40, (*sc.INK, a), align="l")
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


VIZ = {"spinspeed": spinspeed, "windbar": windbar, "flyeast": flyeast, "yearday": yearday,
       "nocyclone": nocyclone, "eqbulge": bulge, "newmap": newmap, "daygrow": daylen, "geosat": geosat,
       "spinrecap": spinrecap}
