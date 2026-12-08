# -*- coding: utf-8 -*-
"""Yellowstone visuals drawn in cairo from real data (used by topics/yellowstone.py via viz=...).

  ashmap    - ash thickness after a super-eruption, on a map of the lower 48 states (equal-area Albers
              projection of Natural Earth state outlines, public domain). Contours are a simplified reading
              of the USGS model (Mastin, Van Eaton & Lowenstern 2014): more than a metre near Yellowstone,
              centimetres in the upper Midwest, millimetres on the coasts. upto=N draws the N thickest only.
  eruptsize - the volume of Yellowstone's three caldera eruptions next to Mount St. Helens 1980, as cubes
              whose edges grow with the cube root of the volume (so the volumes are honest, not the heights).
  eruptline - the three caldera eruptions on a time axis (2.08 Myr, 1.3 Myr, 631 kyr), the gaps between them,
              and how far "average" is from today. lava=True adds the last lava flow (~70,000 years ago).
  hotspot   - the hotspot track: older caldera fields to the south-west along the Snake River Plain, because
              the continent drifts south-west over a fixed plume. ashfall=True adds Ashfall Fossil Beds (Neb.).
  magma     - a cross-section of the crust under Yellowstone: a mostly solid crystal mush with a little melt,
              the gas-rich cap ~3.8 km down (Nature, 2025), the upper and lower reservoirs; gauge=True adds the
              melt meter (under 20% melt today; eruptions need roughly 40% or more).

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import json, math, os, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, ease_out_back, lerp
import lf_scenes as sc

HERE = os.path.dirname(os.path.abspath(__file__))
ASH = (0.80, 0.78, 0.74)
LAVA = (1.00, 0.46, 0.18)
GOLD = (0.96, 0.80, 0.36)
COOL = (0.55, 0.78, 1.00)
YNP = (-110.6, 44.55)       # centre of the Yellowstone caldera (lon, lat)
R_E = 6371.0

_GEO = None
def _geo():
    global _GEO
    if _GEO is None:
        with open(os.path.join(HERE, "assets", "geo", "us48.json")) as f:
            _GEO = json.load(f)
    return _GEO


def albers(lon, lat, lon0=-96.0, lat0=37.5, p1=29.5, p2=45.5):
    """Albers equal-area conic on a sphere (the standard US map projection). Returns km."""
    f1, f2, f0, f = (math.radians(v) for v in (p1, p2, lat0, lat))
    n = (math.sin(f1) + math.sin(f2)) / 2
    C = math.cos(f1) ** 2 + 2 * n * math.sin(f1)
    rho0 = R_E * math.sqrt(C - 2 * n * math.sin(f0)) / n
    rho = R_E * math.sqrt(C - 2 * n * math.sin(f)) / n
    th = n * math.radians(lon - lon0)
    return rho * math.sin(th), rho0 - rho * math.cos(th)


def dest(lon, lat, bearing, d_km):
    """Point d_km from (lon, lat) along a great circle with the given bearing (degrees from north)."""
    p1, l1, th, dl = math.radians(lat), math.radians(lon), math.radians(bearing), d_km / R_E
    p2 = math.asin(math.sin(p1) * math.cos(dl) + math.cos(p1) * math.sin(dl) * math.cos(th))
    l2 = l1 + math.atan2(math.sin(th) * math.sin(dl) * math.cos(p1), math.cos(dl) - math.sin(p1) * math.sin(p2))
    return math.degrees(l2), math.degrees(p2)


class View:
    """Maps lon/lat to screen pixels: Albers km fitted into a screen box, aspect kept."""
    def __init__(self, lon0, lon1, lat0, lat1, box=(110, 150, W - 110, H - 210), center=None):
        pts = [albers(lo, la) for rings in _geo().values() for r in rings for lo, la in r
               if lon0 <= lo <= lon1 and lat0 <= la <= lat1]
        xs, ys = [p[0] for p in pts], [p[1] for p in pts]
        self.x0, self.x1, self.y0, self.y1 = min(xs), max(xs), min(ys), max(ys)
        bx0, by0, bx1, by1 = box
        self.k = min((bx1 - bx0) / (self.x1 - self.x0), (by1 - by0) / (self.y1 - self.y0))
        self.ox = (bx0 + bx1) / 2 - self.k * (self.x0 + self.x1) / 2
        self.oy = (by0 + by1) / 2 + self.k * (self.y0 + self.y1) / 2
        if center:                                   # keep this lon/lat in the middle of the box
            cx, cy = albers(*center)
            self.ox = (bx0 + bx1) / 2 - self.k * cx
            self.oy = (by0 + by1) / 2 + self.k * cy

    def __call__(self, lon, lat):
        x, y = albers(lon, lat)
        return self.ox + self.k * x, self.oy - self.k * y


def _states_path(c, v, only=None):
    for st, rings in _geo().items():
        if only and st not in only:
            continue
        for r in rings:
            x, y = v(*r[0]); c.move_to(x, y)
            for lo, la in r[1:]:
                c.line_to(*v(lo, la))
            c.close_path()


def _map_base(c, v, key, a=1.0, names=None):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.03, 0.05, 0.09); g.add_color_stop_rgb(1, 0.05, 0.07, 0.12)
    c.set_source(g); c.paint()
    _states_path(c, v)
    c.set_source_rgba(0.13, 0.17, 0.23, a); c.fill_preserve()
    c.set_source_rgba(0.42, 0.50, 0.62, 0.55 * a); c.set_line_width(1.3); c.stroke()
    for st, nm in (names or {}).items():
        rings = _geo().get(st)
        if not rings:
            continue
        r = max(rings, key=len)
        lo = sum(p[0] for p in r) / len(r); la = sum(p[1] for p in r) / len(r)
        x, y = v(lo, la)
        sc.text(c, nm, x, y + 10, 26, sc.HEAD, (0.62, 0.70, 0.80, 0.55 * a), align="c", track=3)


def _dot(c, x, y, r, col, a):
    c.new_sub_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()


def _glow(c, x, y, r, col, a):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g); c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _note(c, s, a=1.0):
    sc.text(c, s, W - 96, 132, 24, sc.BODY, (0.70, 0.76, 0.84, 0.75 * a), align="r")


# ------------------------------------------------------------------ ashmap
# (radius km, legend label, fill alpha): a simplified reading of the USGS model's thickness contours for a
# month-long super-eruption. The umbrella cloud spreads ash in a bull's-eye, nudged east by the winds.
ASH_RINGS = [(3000, "ABOUT 1 MM", 0.15), (1650, "ABOUT 1 CM", 0.27), (750, "ABOUT 10 CM", 0.42),
             (330, "MORE THAN 1 M", 0.66)]
CITIES = [("BILLINGS", -108.50, 45.78, "r"), ("DENVER", -104.99, 39.74, "r"), ("SEATTLE", -122.33, 47.61, "r"),
          ("MINNEAPOLIS", -93.27, 44.98, "r"), ("CHICAGO", -87.63, 41.88, "r"), ("NEW YORK", -74.00, 40.71, "l"),
          ("LOS ANGELES", -118.24, 34.05, "r"), ("HOUSTON", -95.37, 29.76, "r"), ("MIAMI", -80.19, 25.76, "l")]


def _ash_ring(v, r_km, n=180):
    pts = []
    for i in range(n):
        b = 360.0 * i / n
        # east of Yellowstone the ash reaches a little farther (prevailing westerlies)
        stretch = 1.0 + 0.10 * math.sin(math.radians(b))
        pts.append(v(*dest(YNP[0], YNP[1], b, r_km * stretch)))
    return pts


def ashmap(c, lt, dur, key="week", labels=True, upto=4, cities=True, spread=True):
    v = View(-125.5, -66.5, 24.0, 49.6, box=(70, 150, 1530, 880))
    _map_base(c, v, key)
    rings = ASH_RINGS[len(ASH_RINGS) - upto:]
    span = max(2.0, dur * 0.55)
    def t0(i):                                 # the thickest ash lands first, the thin veil spreads last
        return 0.2 + 0.25 * (len(rings) - 1 - i)
    c.save(); _states_path(c, v); c.clip()
    for i, (r, lab, fa) in enumerate(rings):
        q = ease_out(prog(lt, t0(i), t0(i) + span)) if spread else 1.0
        if q <= 0:
            continue
        pts = _ash_ring(v, max(5.0, r * q))
        c.new_path(); c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:]]; c.close_path()
        c.set_source_rgba(*ASH, fa); c.fill_preserve()
        c.set_source_rgba(0.95, 0.93, 0.88, 0.55 * min(1.0, q * 1.5)); c.set_line_width(2.0); c.stroke()
    c.restore()
    yx, yy = v(*YNP)
    _glow(c, yx, yy, 60, LAVA, 0.55 + 0.15 * math.sin(lt * 5))
    _dot(c, yx, yy, 9, LAVA, 1.0)
    if not labels:
        return
    a = ease_out(prog(lt, 0.3, 0.9))
    sc.text(c, "YELLOWSTONE", yx - 14, yy - 16, 30, sc.HEAD, (0, 0, 0, 0.7 * a), align="r")
    sc.text(c, "YELLOWSTONE", yx - 16, yy - 18, 30, sc.HEAD, (*LAVA, a), align="r")
    if cities:
        ca = ease_out(prog(lt, span * 0.4, span * 0.4 + 0.8))
        for nm, lo, la, side in CITIES:
            x, y = v(lo, la)
            _dot(c, x, y, 5.5, sc.INK, ca)
            if side == "r":
                sc.text(c, nm, x + 11, y + 8, 22, sc.BODY, (*sc.INK, 0.9 * ca))
            else:
                sc.text(c, nm, x - 11, y + 8, 22, sc.BODY, (*sc.INK, 0.9 * ca), align="r")
    # legend: ash depth swatches, thickest at the top
    la = ease_out(prog(lt, span * 0.5, span * 0.5 + 0.8))
    if la > 0:
        lx, ly = 1580, 330
        sc.text(c, "ASH DEPTH", lx, ly, 34, sc.DISP, (*sc.INK, la), track=2)
        for j, (r, lab, fa) in enumerate(reversed(rings)):
            y = ly + 40 + j * 74
            c.new_path(); c.rectangle(lx, y, 56, 48)
            c.set_source_rgba(0.13, 0.17, 0.23, la); c.fill_preserve()
            for r2, _, fa2 in rings:                 # the map stacks every ring that covers this zone
                if r2 >= r:
                    c.set_source_rgba(*ASH, fa2 * la); c.fill_preserve()
            c.set_source_rgba(0.95, 0.93, 0.88, 0.6 * la); c.set_line_width(2); c.stroke()
            sc.text(c, lab, lx + 74, y + 36, 26, sc.HEAD, (*sc.INK, la))
    _note(c, "Simplified from a USGS model (Mastin et al., 2014)", a)


# ------------------------------------------------------------------ eruptsize
ERUPTIONS = [("MOUNT ST. HELENS", "1980", 1.0, COOL),
             ("MESA FALLS", "1.3 MILLION YEARS AGO", 280.0, GOLD),
             ("LAVA CREEK", "631,000 YEARS AGO", 1000.0, LAVA),
             ("HUCKLEBERRY RIDGE", "2.1 MILLION YEARS AGO", 2500.0, (1.0, 0.30, 0.22))]


def _cube(c, x, y, s, col, a):
    """Isometric-ish cube standing on (x, y) = front-bottom-left corner, edge s."""
    dx, dy = 0.42 * s, -0.30 * s
    def shade(k):
        return (col[0] * k, col[1] * k, col[2] * k, a)
    c.move_to(x, y); c.line_to(x + s, y); c.line_to(x + s, y - s); c.line_to(x, y - s); c.close_path()
    c.set_source_rgba(*shade(0.78)); c.fill()
    c.move_to(x + s, y); c.line_to(x + s + dx, y + dy); c.line_to(x + s + dx, y - s + dy); c.line_to(x + s, y - s); c.close_path()
    c.set_source_rgba(*shade(0.52)); c.fill()
    c.move_to(x, y - s); c.line_to(x + s, y - s); c.line_to(x + s + dx, y - s + dy); c.line_to(x + dx, y - s + dy); c.close_path()
    c.set_source_rgba(*shade(1.0)); c.fill()


def eruptsize(c, lt, dur, key="hour", labels=True, upto=4):
    sc.backdrop(c, key, lt)
    big = 400.0
    unit = big / ERUPTIONS[-1][2] ** (1 / 3)
    sizes = [unit * e[2] ** (1 / 3) for e in ERUPTIONS[:upto]]
    gap = 110
    total = sum(s * 1.42 for s in sizes) + gap * (len(sizes) - 1)
    x = (W - total) / 2
    base = 760
    for i, ((nm, when, vol, col), s) in enumerate(zip(ERUPTIONS, sizes)):
        t0 = 0.3 + i * min(0.9, (dur - 1.5) / max(1, len(sizes)))
        q = ease_out_back(clamp(prog(lt, t0, t0 + 0.7)))
        if q > 0:
            ss = max(1e-3, s * q)
            _cube(c, x, base, ss, col, min(1.0, q))
            if labels:
                a = ease_out(prog(lt, t0 + 0.3, t0 + 0.8))
                cx = x + s * 0.71
                sc.text(c, f"{vol:,.0f} KM³", cx, base + 62, 40, sc.DISP, (*col, a), align="c")
                sc.text(c, nm, cx, base + 104, 26, sc.HEAD, (*sc.INK, a), align="c", track=2)
                sc.text(c, when, cx, base + 136, 22, sc.BODY, (*sc.SUB, a), align="c")
                if i == 0:
                    c.set_source_rgba(*COOL, 0.9 * a); c.set_line_width(3)
                    c.move_to(cx, base - s - 16); c.line_to(cx, base - s - 90); c.stroke()
        x += s * 1.42 + gap
    if labels:
        _note(c, "Erupted volume (USGS). Cube edges scale with the cube root of volume", ease_out(prog(lt, 0.5, 1.2)))


# ------------------------------------------------------------------ eruptline
def eruptline(c, lt, dur, key="million", labels=True, lava=False, average=True):
    sc.backdrop(c, key, lt)
    xa, xb, y = 150, W - 110, 470
    M0, M1 = 2.3, -0.32                     # 2.3 Myr ago on the left ... a little of the future on the right
    def X(myr):
        return xa + (xb - xa) * (M0 - myr) / (M0 - M1)
    a = ease_out(prog(lt, 0.1, 0.7))
    xt = X(0)
    c.new_path(); c.set_source_rgba(*sc.INK, 0.75 * a); c.set_line_width(4); c.move_to(xa, y); c.line_to(xt, y); c.stroke()
    c.set_dash([10, 10]); c.set_source_rgba(*sc.INK, 0.35 * a); c.move_to(xt, y); c.line_to(xb, y); c.stroke(); c.set_dash([])
    for m in (2.0, 1.5, 1.0, 0.5):
        c.move_to(X(m), y); c.line_to(X(m), y + 16); c.stroke()
        sc.text(c, f"{m:g} MILLION", X(m), y + 52, 24, sc.BODY, (*sc.SUB, a), align="c")
    c.set_source_rgba(*GOLD, a); c.set_line_width(4); c.move_to(xt, y - 26); c.line_to(xt, y + 26); c.stroke()
    sc.text(c, "TODAY", xt, y + 56, 28, sc.HEAD, (*GOLD, a), align="c")
    sc.text(c, "FUTURE", (xt + xb) / 2, y - 24, 22, sc.BODY, (*sc.SUB, 0.8 * a), align="c")
    ev = [(2.08, "2.1 MILLION YEARS AGO"), (1.30, "1.3 MILLION"), (0.631, "631,000")]
    for i, (m, lab) in enumerate(ev):
        t0 = 0.6 + i * 0.6
        q = ease_out_back(clamp(prog(lt, t0, t0 + 0.6)))
        if q <= 0:
            continue
        x = X(m)
        _glow(c, x, y, 90 * q, LAVA, 0.55)
        _dot(c, x, y, 16 * q, LAVA, 1.0)
        if labels:
            sc.text(c, lab, x, y - 50, 30, sc.HEAD, (*sc.INK, min(1, q)), align="c")
    def bracket(x0, x1, yb, col, al, lab):
        c.new_path(); c.set_source_rgba(*col, 0.85 * al); c.set_line_width(3)
        c.move_to(x0, yb - 14); c.line_to(x0, yb); c.line_to(x1, yb); c.line_to(x1, yb - 14); c.stroke()
        sc.text(c, lab, (x0 + x1) / 2, yb + 44, 30, sc.HEAD, (*col, al), align="c")
    if labels:
        for i, (m0, m1, lab) in enumerate([(2.08, 1.30, "~800,000 YEARS"), (1.30, 0.631, "~660,000 YEARS")]):
            a2 = ease_out(prog(lt, 2.4 + i * 0.4, 3.0 + i * 0.4))
            if a2 > 0:
                bracket(X(m0) + 22, X(m1) - 22, y + 124, COOL, a2, lab)
        a3 = ease_out(prog(lt, 3.4, 4.0))
        if a3 > 0:
            bracket(X(0.631) + 22, xt, y + 124, GOLD, a3, "631,000 SO FAR")
        if average:
            a4 = ease_out(prog(lt, 4.4, 5.0))
            if a4 > 0:                                   # the average gap (~730,000 yr), counted from Lava Creek
                xm = X(0.631 - 0.725)
                c.new_path(); c.set_dash([10, 8]); c.set_source_rgba(*sc.INK, 0.8 * a4); c.set_line_width(3)
                c.move_to(xm, y - 20); c.line_to(xm, y + 250); c.stroke(); c.set_dash([])
                sc.text(c, "THE \"AVERAGE\" GAP ENDS", xm - 16, y + 236, 28, sc.HEAD, (*sc.INK, a4), align="r")
                sc.text(c, "~90,000 YEARS FROM NOW", xm - 16, y + 272, 28, sc.HEAD, (*sc.INK, a4), align="r")
    if lava:
        al = ease_out(prog(lt, 1.0, 1.8))
        rng = random.Random(8)
        c.new_path()
        for k in range(28):
            m = rng.uniform(0.08, 0.60)
            c.set_source_rgba(*LAVA, 0.55 * al); c.set_line_width(3)
            c.move_to(X(m), y - 8); c.line_to(X(m), y - 26); c.stroke()
        x = X(0.07)
        _dot(c, x, y, 10 * al, (1.0, 0.70, 0.30), al)
        if labels:
            c.new_path(); c.set_source_rgba(1.0, 0.70, 0.30, 0.8 * al); c.set_line_width(2)
            c.move_to(x, y - 14); c.line_to(x, y - 96); c.stroke()
            sc.text(c, "LAST LAVA FLOW · ~70,000 YEARS AGO", x + 20, y - 108, 28, sc.HEAD, (1.0, 0.70, 0.30, al), align="r")


# ------------------------------------------------------------------ hotspot
# Caldera fields of the Yellowstone hotspot track (approximate centres, ages in millions of years:
# USGS / Pierce & Morgan). Older fields lie to the south-west because the continent moved over the plume.
CALDERAS = [("16", -117.9, 42.0), ("14", -116.6, 42.1), ("12", -115.6, 42.45), ("10", -114.6, 42.65),
            ("6", -112.3, 43.75), ("2 TO 0.6", -110.6, 44.55)]


def hotspot(c, lt, dur, key="k1000", labels=True, ashfall=False):
    if ashfall:
        v = View(-124.5, -95.5, 38.5, 48.6, center=(-108.5, 43.6))
    else:
        v = View(-121.5, -104.0, 39.0, 48.6, center=(-113.8, 43.6))
    names = {"ID": "IDAHO", "WY": "WYOMING", "NV": "NEVADA", "OR": "OREGON", "UT": "UTAH"}
    _map_base(c, v, key, names=names)
    n = len(CALDERAS)
    step = min(0.55, (dur * 0.6) / n)
    pts = [v(lo, la) for _, lo, la in CALDERAS]
    shown = 0
    for i, (age, lo, la) in enumerate(CALDERAS):
        t0 = 0.4 + i * step
        q = ease_out(prog(lt, t0, t0 + 0.5))
        if q <= 0:
            continue
        shown = i
        x, y = pts[i]
        young = i == n - 1
        rx, ry = (62, 44) if young else (50, 34)
        c.new_path(); c.save(); c.translate(x, y); c.rotate(math.radians(-28)); c.scale(rx * q, ry * q)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        heat = (i + 1) / n
        col = (lerp(0.55, 1.0, heat), lerp(0.40, 0.46, heat), lerp(0.38, 0.18, heat))
        c.set_source_rgba(*col, 0.35 + 0.35 * heat); c.fill_preserve()
        c.set_source_rgba(*col, 0.95); c.set_line_width(2.5); c.stroke()
        if labels and young:
            sc.text(c, age, x + rx + 14, y - 6, 32, sc.DISP, (*col, q))
            sc.text(c, "YELLOWSTONE", x + rx + 14, y + 26, 24, sc.HEAD, (*col, q))
        elif labels:
            sc.text(c, age, x, y - ry - 14, 30, sc.DISP, (*col, q), align="c")
    if shown >= 1:
        a = ease_out(prog(lt, 0.4 + step, 0.4 + step * n))
        c.new_path(); c.set_source_rgba(1.0, 0.60, 0.30, 0.35 * a); c.set_line_width(26); c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.move_to(*pts[0]); [c.line_to(*p) for p in pts[1:shown + 1]]; c.stroke()
    yx, yy = pts[-1]
    pa = ease_out(prog(lt, 0.4 + step * n, 0.9 + step * n))
    _glow(c, yx, yy, 95, LAVA, (0.45 + 0.15 * math.sin(lt * 4)) * pa)
    if labels:
        sc.text(c, "AGE OF EACH CALDERA FIELD · MILLION YEARS AGO", W / 2, 128, 30, sc.HEAD, (*sc.INK, ease_out(prog(lt, 0.2, 0.8))), align="c", track=2)
        aa = ease_out(prog(lt, dur * 0.55, dur * 0.55 + 0.8))
        if aa > 0:                                      # the continent moves south-west over the plume
            x0, y0 = pts[-1][0] + 150, pts[-1][1] - 190
            x1, y1 = x0 - 170, y0 + 100
            c.new_path(); c.set_source_rgba(*COOL, aa); c.set_line_width(6); c.move_to(x0, y0); c.line_to(x1, y1); c.stroke()
            ang = math.atan2(y1 - y0, x1 - x0)
            c.move_to(x1, y1)
            c.line_to(x1 - 26 * math.cos(ang - 0.45), y1 - 26 * math.sin(ang - 0.45))
            c.line_to(x1 - 26 * math.cos(ang + 0.45), y1 - 26 * math.sin(ang + 0.45)); c.close_path(); c.fill()
            sc.text(c, "THE CONTINENT DRIFTS SOUTH-WEST", x0 + 10, y0 - 14, 26, sc.HEAD, (*COOL, aa))
    if ashfall:
        fx, fy = v(-98.13, 42.42)
        src = pts[2]                                     # Bruneau-Jarbidge field, ~12 Myr
        fa = ease_out(prog(lt, dur * 0.35, dur * 0.35 + 1.4))
        if fa > 0:
            c.new_path(); c.set_source_rgba(*ASH, 0.85); c.set_line_width(4); c.set_dash([14, 10])
            mx, my = (src[0] + fx) / 2, max(src[1], fy) + 90       # arc passes south of the labels
            c.move_to(*src)
            # draw only the first fa of the curve
            N = 40
            for j in range(1, int(N * fa) + 1):
                t = j / N
                x = (1 - t) ** 2 * src[0] + 2 * (1 - t) * t * mx + t * t * fx
                y = (1 - t) ** 2 * src[1] + 2 * (1 - t) * t * my + t * t * fy
                c.line_to(x, y)
            c.stroke(); c.set_dash([])
            if fa >= 1:
                _dot(c, fx, fy, 11, ASH, 1.0)
                if labels:
                    sc.text(c, "ASHFALL FOSSIL BEDS · NEBRASKA", fx + 20, fy + 44, 28, sc.HEAD, (*ASH, 1.0), align="c")
                    sc.text(c, "~1,600 KM FROM THE ERUPTION", fx + 20, fy + 80, 26, sc.HEAD, (*ASH, 0.95), align="c")


# ------------------------------------------------------------------ magma
def magma(c, lt, dur, key="million", labels=True, gauge=False, cap=True):
    g = cairo.LinearGradient(0, 0, 0, H)
    g.add_color_stop_rgb(0, 0.05, 0.07, 0.11); g.add_color_stop_rgb(1, 0.03, 0.03, 0.05)
    c.set_source(g); c.paint()
    x0, x1 = 300, (1480 if gauge else 1760)
    ys = 230                                     # the ground surface
    kz = 11.8                                    # pixels per km of depth (0-50 km fits above the caption band)
    def Y(z):
        return ys + kz * z
    # crust: layered gradient from cool to warm with depth
    cg = cairo.LinearGradient(0, ys, 0, Y(50))
    cg.add_color_stop_rgb(0, 0.30, 0.26, 0.22); cg.add_color_stop_rgb(0.55, 0.26, 0.17, 0.12)
    cg.add_color_stop_rgb(1, 0.34, 0.12, 0.06)
    c.set_source(cg); c.rectangle(x0, ys, x1 - x0, Y(50) - ys); c.fill()
    # mantle-plume heat rising from below
    _glow(c, (x0 + x1) / 2, Y(58), 420, LAVA, 0.55)
    # ground: gentle relief, sky line and steam over the caldera
    c.set_source_rgb(0.09, 0.12, 0.10)
    c.move_to(x0, ys)
    for i in range(61):
        x = x0 + (x1 - x0) * i / 60
        c.line_to(x, ys - 10 - 8 * math.sin(i * 0.7) - 14 * math.exp(-((i - 8) / 5) ** 2) - 14 * math.exp(-((i - 52) / 5) ** 2))
    c.line_to(x1, ys); c.close_path(); c.fill()
    rng = random.Random(5)
    for k in range(5):
        sx = lerp(x0 + 300, x1 - 300, k / 4) + rng.uniform(-40, 40)
        for j in range(5):
            ph = (lt * 0.35 + j / 5 + k * 0.13) % 1.0
            _glow(c, sx + 18 * math.sin(ph * 6 + k), ys - 20 - ph * 110, 26 + 30 * ph, (0.92, 0.94, 0.96), 0.16 * (1 - ph))

    def reservoir(z0, z1, wfrac, melt, seed):
        cx = (x0 + x1) / 2
        hw = (x1 - x0) * wfrac / 2
        top, bot = Y(z0), Y(z1)
        c.new_path(); c.save()
        c.translate(cx, (top + bot) / 2); c.scale(hw, (bot - top) / 2)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.save(); c.clip()
        # crystal mush: packed grey-brown crystals ...
        c.set_source_rgb(0.30, 0.20, 0.16); c.paint()
        r = random.Random(seed)
        for _ in range(int(hw * (bot - top) / 260)):
            px, py = r.uniform(cx - hw, cx + hw), r.uniform(top, bot)
            s = r.uniform(7, 15)
            c.save(); c.translate(px, py); c.rotate(r.uniform(0, math.pi))
            c.move_to(-s, 0); c.line_to(-s * 0.4, -s * 0.6); c.line_to(s * 0.6, -s * 0.5); c.line_to(s, 0.1 * s)
            c.line_to(s * 0.3, s * 0.6); c.line_to(-s * 0.5, s * 0.5); c.close_path(); c.restore()
            sh = r.uniform(0.32, 0.50)
            c.set_source_rgba(sh, sh * 0.82, sh * 0.70, 0.95); c.fill()
        # ... with a little glowing melt in between
        for _ in range(int(hw * (bot - top) / 260 * melt * 2.2)):
            px, py = r.uniform(cx - hw, cx + hw), r.uniform(top, bot)
            tw = 0.6 + 0.4 * math.sin(lt * r.uniform(1.5, 3.0) + px)
            _glow(c, px, py, r.uniform(6, 13), LAVA, 0.85 * tw)
        c.restore()
        c.new_path(); c.save(); c.translate(cx, (top + bot) / 2); c.scale(hw, (bot - top) / 2)
        c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1.0, 0.55, 0.25, 0.55); c.set_line_width(2.5); c.stroke()
        return cx, top, bot, hw

    a1 = ease_out(prog(lt, 0.2, 1.0))
    c.push_group()
    cx, ut, ub, uhw = reservoir(5.0, 17.0, 0.72, 0.18, 3)
    lcx, lt_, lb, lhw = reservoir(20.0, 48.0, 0.86, 0.06, 9)
    c.pop_group_to_source(); c.paint_with_alpha(a1)
    if cap:
        ca = ease_out(prog(lt, 1.0, 1.7))
        yc = Y(3.8)
        c.set_source_rgba(0.75, 0.90, 1.0, 0.85 * ca); c.set_line_width(6)
        c.move_to(cx - uhw * 0.55, yc + 10); c.curve_to(cx - uhw * 0.2, yc - 2, cx + uhw * 0.2, yc - 2, cx + uhw * 0.55, yc + 10)
        c.stroke()
        rng2 = random.Random(2)
        for k in range(26):
            ph = (lt * 0.5 + rng2.random()) % 1.0
            bx = cx + rng2.uniform(-uhw * 0.5, uhw * 0.5)
            _dot(c, bx + 4 * math.sin(ph * 9), yc - ph * (yc - ys - 12), 3.2, (0.85, 0.95, 1.0), 0.6 * ca * (1 - ph))
    # depth axis
    c.set_source_rgba(*sc.INK, 0.65); c.set_line_width(2.5)
    c.move_to(x0 - 30, ys); c.line_to(x0 - 30, Y(50)); c.stroke()
    for z in (0, 10, 20, 30, 40, 50):
        c.move_to(x0 - 42, Y(z)); c.line_to(x0 - 30, Y(z)); c.stroke()
        sc.text(c, f"{z} KM", x0 - 54, Y(z) + 9, 24, sc.BODY, (*sc.SUB, 0.9), align="r")
    if not labels:
        return
    la = ease_out(prog(lt, 0.8, 1.5))
    lx = (x1 - 30) if gauge else (x1 + 0)
    sc.text(c, "UPPER RESERVOIR · ~5 TO 17 KM", cx, (ut + ub) / 2 + 12, 32, sc.HEAD, (*sc.INK, la), align="c", track=2)
    sc.text(c, "LOWER RESERVOIR · ~20 TO 50 KM", lcx, (lt_ + lb) / 2 + 12, 32, sc.HEAD, (*sc.INK, la), align="c", track=2)
    if cap:
        sc.text(c, "GAS-RICH CAP · 3.8 KM DOWN", cx + uhw * 0.58, Y(3.8) + 2, 28, sc.HEAD, (0.75, 0.90, 1.0, ease_out(prog(lt, 1.3, 1.9))))
    sc.text(c, "SOLID CRYSTALS WITH A LITTLE MELT BETWEEN THEM", (x0 + x1) / 2, Y(50) + 46, 26, sc.HEAD, (*LAVA, la), align="c", track=2)
    if gauge:
        gx, gy0, gy1, gw = 1640, 300, 820, 90
        ga = ease_out(prog(lt, 1.6, 2.2))
        c.set_source_rgba(1, 1, 1, 0.10 * ga); c.rectangle(gx, gy0, gw, gy1 - gy0); c.fill()
        c.set_source_rgba(1, 1, 1, 0.55 * ga); c.set_line_width(2); c.rectangle(gx, gy0, gw, gy1 - gy0); c.stroke()
        fill = 0.18 * ease_out(prog(lt, 2.0, 3.4))
        hh = (gy1 - gy0) * fill
        c.set_source_rgba(*LAVA, 0.95 * ga); c.rectangle(gx, gy1 - hh, gw, hh); c.fill()
        yl = gy1 - (gy1 - gy0) * 0.40
        c.set_dash([12, 8]); c.set_source_rgba(1.0, 0.85, 0.40, ga); c.set_line_width(4)
        c.move_to(gx - 20, yl); c.line_to(gx + gw + 20, yl); c.stroke(); c.set_dash([])
        sc.text(c, "MELT", gx + gw / 2, gy0 - 22, 32, sc.DISP, (*sc.INK, ga), align="c")
        sc.text(c, "ERUPTIBLE", gx + gw / 2, yl - 44, 24, sc.HEAD, (1.0, 0.85, 0.40, ga), align="c")
        sc.text(c, "~40%+", gx + gw / 2, yl - 16, 28, sc.HEAD, (1.0, 0.85, 0.40, ga), align="c")
        sc.text(c, "TODAY", gx + gw / 2, gy1 - hh - 44, 24, sc.HEAD, (*LAVA, ga), align="c")
        sc.text(c, "<20%", gx + gw / 2, gy1 - hh - 16, 28, sc.HEAD, (*LAVA, ga), align="c")


VIZ = {"ashmap": ashmap, "eruptsize": eruptsize, "eruptline": eruptline, "hotspot": hotspot, "magma": magma}
