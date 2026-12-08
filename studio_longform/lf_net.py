# -*- coding: utf-8 -*-
"""Undersea-cable visuals drawn in cairo (used by topics/cables.py via viz=..., options in vopt={...}).

  map      - the world (Natural Earth land, public domain) with the main undersea cable routes drawn as
             glowing lines (routes simplified by hand from public landing points; not a full cable map).
             mode "live": light pulses run along every route. mode "snap": the routes flash and break, one
             ocean after another, until the map is dark. mode "islands": after the break, the places with no
             land link to anywhere else light up with their names.
  cross    - a deep-sea cable cut open: hair-thin glass fibres in a steel tube, steel wires, a copper layer that
             carries power to the amplifiers, a plastic jacket; about the width of a garden hose.
  share    - how the United States' international capacity is carried: undersea cables vs satellites (0.37 %,
             FCC figure quoted by TeleGeography).
  speed    - 1858 vs 2021: the first Atlantic telegraph cable took about 16 hours to send Queen Victoria's 98 words;
             one modern cable (Dunant, 2021) is built for 250 terabits per second.
  grapnel  - how a cable is repaired: a ship lowers a hook kilometres down, drags it across the seabed, catches
             the cable, hauls it up and splices in spare cable on deck.
  repair   - an illustration of the repair job after every cable breaks: hundreds of breaks, about 60 cable ships
             in the world, in a normal year about 200 repairs.
  baran    - Paul Baran's 1964 drawing (RAND): centralised, decentralised and distributed networks; knock out
             nodes and only the distributed one still holds together.
  cache    - why some videos still play: a copy kept in a building near you vs a server across the ocean.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import json, math, os, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

HERE = os.path.dirname(os.path.abspath(__file__))
CYAN = (0.35, 0.85, 1.00)
GOLD = (1.00, 0.78, 0.30)
RED = (1.00, 0.36, 0.30)
GREEN = (0.40, 0.90, 0.55)
GREY = (0.55, 0.60, 0.68)
LANDC = (0.16, 0.20, 0.27)
STEEL = (0.72, 0.75, 0.80)
COPPER = (0.86, 0.52, 0.28)


def _t(c, s, x, y, size, rgba, align="c", font=None):
    sc.text(c, s, x, y, size, font or sc.HEAD, rgba, align=align)
    c.new_path()


def _glow(c, x, y, r, col, a):
    if a <= 0 or r <= 0: return
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a); g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.new_path(); c.set_source(g); c.arc(x, y, r, 0, 2 * math.pi); c.fill()


def _rrect(c, x, y, w, h, r):
    r = max(0.0, min(r, w / 2, h / 2))
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0); c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi); c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


# ------------------------------------------------------------------ world map
MX0, MX1, LAT0, LAT1 = 40, W - 40, 76.0, -56.0
MY0 = 70
KX = (MX1 - MX0) / 360.0
MY1 = MY0 + (LAT0 - LAT1) * KX


def P(lon, lat, off=0.0):
    return MX0 + (lon + 180.0 + off) * KX, MY0 + (LAT0 - lat) * KX


_LAND = None


def _land():
    global _LAND
    if _LAND is None:
        with open(os.path.join(HERE, "assets", "geo", "world_land.json")) as f:
            _LAND = json.load(f)["rings"]
    return _LAND


def _area(r):
    return abs(sum(r[i][0] * r[i + 1][1] - r[i + 1][0] * r[i][1] for i in range(len(r) - 1))) / 2


def _draw_land(c, a, col=LANDC, hl=None, hla=0.0, hlcol=GOLD):
    """Land in col; rings whose centre falls in one of the hl boxes (lon0, lat0, lon1, lat1) are lit in hlcol."""
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    for r in _land():
        cx = sum(p[0] for p in r) / len(r); cy = sum(p[1] for p in r) / len(r)
        lit = hl and hla > 0 and any(b[0] <= cx <= b[2] and b[1] <= cy <= b[3] for b in hl)
        c.new_path()
        for i, (lon, lat) in enumerate(r):
            x, y = P(lon, max(lat, LAT1 - 4))
            (c.move_to if i == 0 else c.line_to)(x, y)
        c.close_path()
        if lit:
            c.set_source_rgba(*[lerp(col[k], hlcol[k], hla) for k in range(3)], a)
        else:
            c.set_source_rgba(*col, a)
        c.fill_preserve(); c.set_source_rgba(0.42, 0.50, 0.62, 0.35 * a); c.set_line_width(1.2); c.stroke()
    c.restore()


# Main routes as (lon, lat) waypoints; longitudes may run past +-180 (drawn wrapped). Simplified by hand.
ROUTES = [
    # Atlantic
    [(-73.9, 40.6), (-50, 44), (-20, 50), (-5.5, 50.1)],
    [(-76.0, 36.8), (-45, 41), (-15, 46), (-2.0, 46.7)],
    [(-70.5, 41.6), (-40, 50), (-9.8, 52.0)],
    [(-74.0, 39.5), (-40, 42), (-12, 44.5), (-3.0, 43.4)],
    [(-38.5, -3.7), (-30, 10), (-18, 30), (-8.9, 37.9)],
    [(-38.5, -3.7), (-15, -6), (13.2, -8.8)],
    [(-38.5, -3.7), (-15, 0), (9.9, 2.9)],
    [(-80.1, 25.8), (-68, 20), (-58, 12), (-42, 0), (-38.5, -3.7)],
    [(-38.5, -3.7), (-34.5, -10), (-38, -18), (-43.2, -22.9), (-48, -29), (-56.0, -35.2)],
    [(-79.5, 9.0), (-82, 2), (-81, -6), (-76, -15), (-71.6, -33.0)],
    [(-79.9, 9.4), (-80, 15), (-83, 21), (-80.1, 25.8)],
    [(-22.0, 64.0), (-12, 61), (-5.0, 58.0)],
    [(-22.0, 64.0), (-8, 63), (2, 59), (8.2, 56.5)],
    [(-52.7, 47.6), (-35, 54), (-12, 56), (-6.0, 55.2)],
    # Europe, Africa, Middle East
    [(-9.0, 38.7), (-14, 30), (-18, 20), (-17.5, 14.7), (-16, 6), (-5, 3.5), (3.4, 6.4), (7, 1), (9, -5), (13.2, -8.8), (11, -18), (13, -28), (18.4, -33.9)],
    [(5.4, 43.3), (10, 38.5), (20, 35), (29.9, 31.2)],
    [(32.5, 29.9), (34.5, 26.5), (38, 21), (40.5, 17), (43.1, 11.6)],
    [(43.1, 11.6), (52, 13), (62, 16), (72.8, 19.0)],
    [(43.1, 11.6), (55, 10), (68, 7), (79.8, 6.9)],
    [(79.8, 6.9), (88, 5.5), (95, 6), (98.5, 4), (103.8, 1.3)],
    [(80.3, 13.1), (90, 9), (97, 6.5)],
    [(43.1, 11.6), (48, 3), (40.5, -4.0), (43, -13), (39, -20), (35.5, -25.5), (31.0, -29.9), (25, -35.5), (18.4, -33.9)],
    [(72.8, 19.0), (64, 23), (56.4, 25.1)],
    [(56.4, 25.1), (53, 26.5), (50.6, 26.2)],
    [(-1.5, 50.7), (2.0, 51.0)],
    [(1.7, 52.6), (4.6, 52.5)],
    [(-1.4, 57.2), (5.3, 59.3)],
    [(12.6, 55.7), (18, 57.3), (24.9, 60.2)],
    [(2.2, 41.4), (5.4, 43.3)],
    [(12.5, 37.6), (15, 40), (16.8, 41.1)],
    [(28.9, 41.0), (30, 43.2)],
    # Asia, Pacific
    [(103.8, 1.3), (108, 8), (112, 13), (114.2, 22.3)],
    [(114.2, 22.3), (119, 24.5), (121.8, 25.1)],
    [(121.8, 25.1), (126, 27), (131, 31), (139.9, 35.0)],
    [(129.0, 35.1), (130.4, 33.6)],
    [(114.2, 22.3), (118, 18), (120.9, 14.6)],
    [(103.8, 1.3), (105.5, -3), (106.8, -6.1)],
    [(103.8, 1.3), (106, -8), (110, -20), (115.8, -32.0)],
    [(115.8, -32.0), (118, -36), (130, -37), (141, -40), (151.2, -33.9)],
    [(151.2, -33.9), (163, -37), (174.8, -36.8)],
    [(151.2, -33.9), (160, -25), (175, -14), (185, 0), (202.0, 21.3), (241.6, 33.9)],
    [(241.6, 33.9), (210, 38), (180, 40), (155, 37), (139.9, 35.0)],
    [(236.1, 45.2), (200, 50), (165, 44), (140.7, 40.0)],
    [(241.6, 33.9), (210, 24), (180, 17), (144.8, 13.4), (128, 14), (120.9, 14.6)],
    [(151.2, -33.9), (155, -15), (150, 0), (144.8, 13.4), (142, 25), (139.9, 35.0)],
    [(144.8, 13.4), (130, 18), (121.8, 25.1)],
    [(174.8, -36.8), (185, -20), (195, 0), (202.0, 21.3)],
    [(184.8, -21.1), (178.4, -18.1)],
]
LANDINGS = sorted({p for r in ROUTES for p in (r[0], r[-1])})

# Oceans in the order the snap sweeps across them (lon centre of each route decides its moment).
ISLANDS = [  # (name, lon, lat, box lon0, lat0, lon1, lat1, label dx, dy)
    ("BRITAIN", -2.5, 53.5, (-8.5, 49.5, 2.0, 59.5), -150, -10),
    ("IRELAND", -8.0, 53.2, (-10.8, 51.2, -5.8, 55.5), -120, 48),
    ("ICELAND", -18.5, 64.9, (-25, 63, -13, 67), 0, -40),
    ("JAPAN", 138.0, 36.5, (128.5, 30.5, 146.5, 46.0), 105, 0),
    ("TAIWAN", 121.0, 23.7, (119.8, 21.7, 122.2, 25.5), -105, 15),
    ("PHILIPPINES", 122.5, 12.0, (116.5, 4.5, 127.0, 19.5), 150, 20),
    ("INDONESIA", 113.0, -2.0, (95.0, -11.0, 141.0, 6.0), -30, 60),
    ("AUSTRALIA", 134.0, -25.0, (112.0, -44.0, 154.5, -10.5), 0, 0),
    ("NEW ZEALAND", 172.5, -41.0, (165.5, -47.5, 179.0, -34.0), -40, 62),
    ("SRI LANKA", 80.7, 7.8, (79.5, 5.8, 82.0, 10.0), -40, 50),
    ("MADAGASCAR", 46.8, -19.5, (43.0, -26.0, 50.6, -11.8), 120, 0),
    ("HAWAII", -157.0, 20.5, (-161, 18.5, -154, 22.5), 0, -38),
    ("CARIBBEAN", -72.0, 19.0, (-85.0, 17.5, -60.0, 23.5), 0, -44),
]


def _route_path(c, r, off):
    for i, (lon, lat) in enumerate(r):
        x, y = P(lon, lat, off)
        (c.move_to if i == 0 else c.line_to)(x, y)


def _route_len(r):
    return sum(math.hypot(r[i + 1][0] - r[i][0], r[i + 1][1] - r[i][1]) for i in range(len(r) - 1))


def _route_point(r, f):
    L = _route_len(r) * f
    for i in range(len(r) - 1):
        d = math.hypot(r[i + 1][0] - r[i][0], r[i + 1][1] - r[i][1])
        if L <= d or i == len(r) - 2:
            k = clamp(L / max(d, 1e-6), 0, 1)
            return r[i][0] + (r[i + 1][0] - r[i][0]) * k, r[i][1] + (r[i + 1][1] - r[i][1]) * k
        L -= d
    return r[-1]


def _snap_time(r, dur):
    """When this route breaks: oceans go one after another (Atlantic, Indian, Pacific), each over ~1 s."""
    mlon = sum(p[0] for p in r) / len(r)
    order = (mlon + 100) % 360 / 360.0
    return 0.8 + order * max(1.0, dur * 0.45)


def map(c, lt, dur, key="cold", labels=True, mode="live"):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    hla = ease(prog(lt, 1.6, 2.8)) if mode == "islands" else 0.0
    _draw_land(c, a, hl=[b for _, _, _, b, _, _ in ISLANDS], hla=hla, hlcol=(0.95, 0.62, 0.25))
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    c.set_line_cap(cairo.LINE_CAP_ROUND); c.set_line_join(cairo.LINE_JOIN_ROUND)
    for ri, r in enumerate(ROUTES):
        if mode == "live":
            alive, broke = 1.0, 0.0
        elif mode == "snap":
            ts = _snap_time(r, dur)
            alive = 1.0 - clamp((lt - ts) / 0.5, 0, 1)
            broke = clamp((lt - ts) / 0.25, 0, 1)
        else:
            alive, broke = 0.0, 1.0
        for off in (-360.0, 0.0, 360.0):
            if alive > 0:
                _route_path(c, r, off); c.set_source_rgba(*CYAN, 0.16 * a * alive); c.set_line_width(9); c.stroke()
                _route_path(c, r, off); c.set_source_rgba(*CYAN, 0.85 * a * alive); c.set_line_width(2.6); c.stroke()
            if broke > 0:
                # a dark, broken stub: the route stays as a faint dashed ghost, the break marked in red
                _route_path(c, r, off); c.set_source_rgba(*GREY, 0.28 * a * broke); c.set_line_width(1.6)
                c.set_dash([5, 7]); c.stroke(); c.set_dash([])
                mx, my = _route_point(r, 0.5)
                x, y = P(mx, my, off)
                fl = 1.0 if mode != "snap" else (1.0 + 2.5 * math.exp(-max(0.0, lt - _snap_time(r, dur)) * 3.0))
                if mode == "islands": continue
                _glow(c, x, y, 16 * fl, RED, 0.55 * a * broke)
                c.set_source_rgba(*RED, 0.95 * a * broke); c.set_line_width(3)
                c.move_to(x - 7, y - 7); c.line_to(x + 7, y + 7); c.move_to(x + 7, y - 7); c.line_to(x - 7, y + 7); c.stroke()
        if alive > 0:   # pulses of light running along the route
            L = _route_len(r); n = max(1, int(L / 45))
            for k in range(n):
                f = ((lt * 30.0 / max(L, 1.0)) + k / n + ri * 0.137) % 1.0
                lon, lat = _route_point(r, f)
                for off in (-360.0, 0.0, 360.0):
                    x, y = P(lon, lat, off)
                    if MX0 - 20 < x < MX1 + 20:
                        _glow(c, x, y, 9, (0.8, 0.97, 1.0), 0.9 * a * alive)
    for lon, lat in LANDINGS:
        for off in (-360.0, 0.0, 360.0):
            x, y = P(lon, lat, off)
            if MX0 <= x <= MX1:
                c.new_path(); c.arc(x, y, 3.4, 0, 2 * math.pi)
                c.set_source_rgba(*(CYAN if mode == "live" else GREY), 0.9 * a); c.fill()
    c.restore()
    if mode == "islands" and labels:
        for i, (name, lon, lat, box, dx, dy) in enumerate(ISLANDS):
            q = ease_out(prog(lt, 2.0 + 0.22 * i, 2.6 + 0.22 * i))
            if q <= 0: continue
            x, y = P(lon, lat)
            lx, ly = x + dx, y + dy
            if dx or dy:
                c.new_path(); c.set_source_rgba(1, 1, 1, 0.55 * q); c.set_line_width(1.5)
                c.move_to(x, y); c.line_to(lx, ly - 8); c.stroke()
            sz = 30 if name in ("AUSTRALIA",) else 24
            _t(c, name, lx, ly + (8 if dy >= 0 else 0), sz, (1.0, 0.86, 0.62, q))
    if labels and mode == "live":
        q = ease_out(prog(lt, 1.0, 1.6))
        _t(c, "MAIN UNDERSEA CABLE ROUTES (SIMPLIFIED)", MX0 + 20, MY1 + 52, 28, (*sc.SUB, q), align="l")
    if labels and mode == "islands":
        q = ease_out(prog(lt, 1.6, 2.2))
        _t(c, "NO LAND LINK TO ANYWHERE ELSE", MX0 + 20, MY1 + 52, 30, (1.0, 0.70, 0.35, q), align="l")


# ------------------------------------------------------------------ cross: a cable cut open
LAYERS = [  # (outer radius in px, colour, label, sub)
    (300, (0.10, 0.11, 0.13), "PLASTIC JACKET", "keeps the sea out"),
    (232, COPPER, "COPPER", "carries power to the amplifiers"),
    (205, STEEL, "STEEL WIRES", "strength"),
    (112, (0.85, 0.87, 0.90), "STEEL TUBE AND GEL", "protects the fibres"),
]


def cross(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    cx, cy = W * 0.33, H * 0.45
    a = ease_out(prog(lt, 0.0, 0.6))
    for i, (r, col, lab, sub) in enumerate(LAYERS):
        q = ease_out(prog(lt, 0.2 + 0.5 * i, 0.8 + 0.5 * i))
        if q <= 0: continue
        rr = r * (0.85 + 0.15 * q)
        if lab == "STEEL WIRES":
            c.new_path(); c.arc(cx, cy, rr, 0, 2 * math.pi); c.set_source_rgba(0.25, 0.27, 0.30, q); c.fill()
            n = 22; rw = (205 - 118) / 2.0
            for k in range(n):
                ang = 2 * math.pi * k / n
                x, y = cx + (118 + rw) * math.cos(ang) * (0.85 + 0.15 * q), cy + (118 + rw) * math.sin(ang) * (0.85 + 0.15 * q)
                g = cairo.RadialGradient(x - rw * 0.3, y - rw * 0.3, 1, x, y, rw * 0.95)
                g.add_color_stop_rgba(0, 0.95, 0.96, 0.98, q); g.add_color_stop_rgba(1, 0.45, 0.48, 0.52, q)
                c.new_path(); c.set_source(g); c.arc(x, y, rw * 0.92, 0, 2 * math.pi); c.fill()
        else:
            g = cairo.RadialGradient(cx - rr * 0.3, cy - rr * 0.3, rr * 0.1, cx, cy, rr)
            lc = [min(1, v * 1.25) for v in col]
            g.add_color_stop_rgba(0, *lc, q); g.add_color_stop_rgba(1, *col, q)
            c.new_path(); c.set_source(g); c.arc(cx, cy, rr, 0, 2 * math.pi); c.fill()
            if lab == "STEEL TUBE AND GEL":
                c.new_path(); c.arc(cx, cy, rr - 14, 0, 2 * math.pi); c.set_source_rgba(0.95, 0.84, 0.45, 0.85 * q); c.fill()
        if labels:
            ly = H * 0.17 + 118 * i
            _t(c, lab, W * 0.66, ly, 44, (*sc.INK, q), align="l")
            _t(c, sub, W * 0.66, ly + 42, 30, (*sc.SUB, q), align="l", font=sc.BODY)
            ex = cx + (r - 20) * 0.71; ey = cy - (r - 20) * 0.71
            c.new_path(); c.set_source_rgba(1, 1, 1, 0.45 * q); c.set_line_width(2)
            c.move_to(W * 0.66 - 24, ly - 14); c.line_to(ex + 10, ey); c.stroke()
            c.new_path(); c.arc(ex, ey, 6, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, 0.8 * q); c.fill()
    q = ease_out(prog(lt, 2.4, 3.0))
    if q > 0:   # the fibres: glowing points
        pts = [(0, 0)] + [(44 * math.cos(2 * math.pi * k / 6), 44 * math.sin(2 * math.pi * k / 6)) for k in range(6)] \
              + [(80 * math.cos(2 * math.pi * k / 10 + 0.3), 80 * math.sin(2 * math.pi * k / 10 + 0.3)) for k in range(10)]
        for k, (dx, dy) in enumerate(pts):
            fl = 0.7 + 0.3 * math.sin(lt * 6 + k)
            _glow(c, cx + dx, cy + dy, 22, CYAN, 0.6 * q * fl)
            c.new_path(); c.arc(cx + dx, cy + dy, 6, 0, 2 * math.pi); c.set_source_rgba(0.9, 1, 1, q); c.fill()
        if labels:
            ly = H * 0.17 + 118 * 4
            _t(c, "GLASS FIBRES", W * 0.66, ly, 44, (*acc, q), align="l")
            _t(c, "each about as thin as a hair", W * 0.66, ly + 42, 30, (*sc.SUB, q), align="l", font=sc.BODY)
    q = ease_out(prog(lt, 3.4, 4.0))
    if q > 0 and labels:
        y = cy + 330
        c.new_path(); c.set_source_rgba(*acc, q); c.set_line_width(3)
        c.move_to(cx - 300, y); c.line_to(cx + 300, y); c.move_to(cx - 300, y - 14); c.line_to(cx - 300, y + 14)
        c.move_to(cx + 300, y - 14); c.line_to(cx + 300, y + 14); c.stroke()
        _t(c, "ABOUT AS WIDE AS A GARDEN HOSE", cx, y + 50, 34, (*acc, q))


# ------------------------------------------------------------------ share: cables vs satellites
def share(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    x0, x1 = 360, W - 360
    rows = (("UNDERSEA CABLES", 99.63, CYAN), ("SATELLITES", 0.37, GOLD))
    for i, (lab, v, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.4 + 1.2 * i, 1.6 + 1.2 * i))
        if q <= 0: continue
        y = H * 0.24 + 240 * i
        _t(c, lab, x0, y, 54, (*sc.INK, q), align="l")
        bw = (x1 - x0) * v / 100.0 * q
        _rrect(c, x0, y + 30, max(8, bw), 84, 16); c.set_source_rgba(*col, 0.92 * q); c.fill()
        if labels:
            s = "MORE THAN 99%" if i == 0 else "0.37%"
            _t(c, s, x0 + max(8, bw) + (24 if i else -24), y + 92, 46, (*((0.02, 0.05, 0.1) if i == 0 else col), q),
               align="l" if i else "r")
    if labels:
        q = ease_out(prog(lt, 3.0, 3.6))
        _t(c, "SHARE OF U.S. INTERNATIONAL CAPACITY (FCC, VIA TELEGEOGRAPHY)", W / 2, H * 0.24 + 560, 28, (*sc.SUB, q))


# ------------------------------------------------------------------ speed: 1858 vs 2021
MSG = "THE QUEEN DESIRES TO CONGRATULATE THE PRESIDENT UPON THE SUCCESSFUL COMPLETION OF THIS GREAT INTERNATIONAL WORK, IN WHICH THE QUEEN HAS TAKEN THE DEEPEST INTEREST."


def speed(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    # left panel: 1858, one letter at a time
    lx, rx, top = W * 0.07, W * 0.53, H * 0.15
    _t(c, "1858", lx, top + 60, 96, (*GOLD, a), align="l")
    _t(c, "FIRST ATLANTIC TELEGRAPH CABLE", lx, top + 112, 30, (*sc.SUB, a), align="l")
    T1 = max(2.0, dur * 0.5)
    f = clamp((lt - 0.6) / (T1 - 0.6), 0, 1)                 # time-lapse: 16 hours squeezed into the shot
    shown = MSG[:int(len(MSG) * f)]
    words = shown.split(" "); lines, cur = [], ""
    for w in words:
        if len(cur) + len(w) + 1 > 26: lines.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    lines.append(cur)
    for i, ln in enumerate(lines[-6:]):
        _t(c, ln, lx, top + 190 + 48 * i, 34, (0.92, 0.88, 0.78, a), align="l", font=sc.BODY)
    if labels:
        hrs = 16.0 * f
        _t(c, "TIME-LAPSE:  %d H %02d MIN" % (int(hrs), int((hrs % 1) * 60)), lx, top + 480, 30, (*sc.SUB, a), align="l")
    q = ease_out(prog(lt, T1, T1 + 0.6))
    if labels and q > 0:
        _t(c, "98 WORDS: ABOUT 16 HOURS", lx, top + 540, 46, (*GOLD, q), align="l")
    # right panel: 2021, a blur of light
    b = ease_out(prog(lt, T1 + 0.4, T1 + 1.0))
    if b > 0:
        _t(c, "2021", rx, top + 60, 96, (*CYAN, b), align="l")
        _t(c, "ONE MODERN CABLE (DUNANT)", rx, top + 112, 30, (*sc.SUB, b), align="l")
        rng = random.Random(7)
        c.save(); c.rectangle(rx, top + 160, W * 0.40, 300); c.clip()
        for k in range(160):
            y = top + 170 + rng.uniform(0, 280); L = rng.uniform(60, 260); sp = rng.uniform(1800, 3600)
            x = rx + ((lt * sp + rng.uniform(0, 2000)) % (W * 0.40 + L)) - L
            g = cairo.LinearGradient(x, y, x + L, y)
            g.add_color_stop_rgba(0, *CYAN, 0); g.add_color_stop_rgba(1, 0.85, 0.98, 1, 0.85 * b)
            c.new_path(); c.set_source(g); c.set_line_width(rng.uniform(1.5, 4)); c.move_to(x, y); c.line_to(x + L, y); c.stroke()
        c.restore()
        if labels:
            q = ease_out(prog(lt, T1 + 1.0, T1 + 1.6))
            _t(c, "250 TERABITS EVERY SECOND", rx, top + 540, 46, (*CYAN, q), align="l")
            _t(c, "the whole digitized Library of Congress, 3 times a second", rx, top + 586, 25, (*sc.SUB, q),
               align="l", font=sc.BODY)


# ------------------------------------------------------------------ grapnel: how a cable is fixed
def grapnel(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    sea, bed = H * 0.20, H * 0.70
    g = cairo.LinearGradient(0, sea, 0, bed)
    g.add_color_stop_rgba(0, 0.05, 0.22, 0.38, a); g.add_color_stop_rgba(1, 0.01, 0.04, 0.09, a)
    c.new_path(); c.rectangle(80, sea, W - 160, bed - sea + 40); c.set_source(g); c.fill()
    c.new_path(); c.set_source_rgba(0.36, 0.30, 0.22, a)
    c.move_to(80, bed)
    for i in range(61):
        x = 80 + (W - 160) * i / 60; c.line_to(x, bed + 8 * math.sin(i * 0.9) + 4 * math.sin(i * 2.3))
    c.line_to(W - 80, bed + 40); c.line_to(80, bed + 40); c.close_path(); c.fill()
    # the steps: 0 lower, 1 drag, 2 catch, 3 haul, 4 splice
    s1, s2, s3, s4 = dur * 0.18, dur * 0.42, dur * 0.55, dur * 0.80
    shipx = lerp(W * 0.30, W * 0.55, ease(prog(lt, s1, s2)))
    # cable on the bed, with the break
    cab_y = bed - 6
    lift = ease(prog(lt, s3, s4))
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for side in (-1, 1):
        xa = 80 if side < 0 else W - 80
        xb = W * 0.55 + side * 30
        c.move_to(xa, cab_y)
        hx, hy = lerp(xb, shipx + side * 30, lift), lerp(cab_y, sea + 30, lift)
        c.curve_to(lerp(xa, xb, 0.5), cab_y, lerp(xa, hx, 0.85), lerp(cab_y, hy, 0.2), hx, hy)
        c.set_source_rgba(0.02, 0.02, 0.03, a); c.set_line_width(12); c.stroke_preserve()
        c.set_source_rgba(0.55, 0.58, 0.62, a); c.set_line_width(7); c.stroke()
    # rope and hook
    hook_x = shipx if lt < s3 else lerp(W * 0.55, shipx, lift)
    hook_y = lerp(sea + 20, bed - 10, ease(prog(lt, 0.3, s1))) if lt < s3 else lerp(bed - 10, sea + 30, lift)
    c.new_path(); c.set_source_rgba(0.85, 0.80, 0.65, a); c.set_line_width(2.5); c.move_to(shipx, sea - 6); c.line_to(hook_x, hook_y); c.stroke()
    c.new_path(); c.set_source_rgba(0.85, 0.85, 0.9, a); c.set_line_width(5)
    c.arc(hook_x - 12, hook_y, 12, 0, math.pi); c.stroke(); c.arc(hook_x + 12, hook_y, 12, 0, math.pi); c.stroke()
    # ship
    c.new_path(); c.set_source_rgba(0.92, 0.92, 0.95, a)
    c.move_to(shipx - 120, sea - 40); c.line_to(shipx + 140, sea - 40); c.line_to(shipx + 110, sea); c.line_to(shipx - 100, sea); c.close_path(); c.fill()
    c.new_path(); c.set_source_rgba(0.90, 0.30, 0.25, a); c.rectangle(shipx - 60, sea - 78, 90, 38); c.fill()
    c.new_path(); c.set_source_rgba(0.6, 0.7, 0.8, 0.7 * a); c.set_line_width(2); c.move_to(80, sea); c.line_to(W - 80, sea); c.stroke()
    # splice glow
    sp = ease_out(prog(lt, s4, s4 + 0.8))
    if sp > 0:
        _glow(c, shipx, sea - 20, 70, GREEN, 0.6 * sp)
    if labels:
        steps = [("1  LOWER A HOOK", 0.2), ("2  DRAG IT ALONG THE SEABED", s1), ("3  CATCH THE CABLE", s2),
                 ("4  HAUL IT UP", s3), ("5  SPLICE IN SPARE CABLE ON DECK", s4)]
        for i, (lab, t0) in enumerate(steps):
            q = ease_out(prog(lt, t0, t0 + 0.5))
            on = 1.0 if (i == len(steps) - 1 and lt >= t0) or (lt >= t0 and (i + 1 >= len(steps) or lt < steps[i + 1][1])) else 0.45
            _t(c, lab, W - 120, H * 0.12 + 44 * i, 32, (*(acc if on > 0.9 else sc.SUB), q * (0.6 + 0.4 * on)), align="r")
        q = ease_out(prog(lt, 0.5, 1.0))
        _t(c, "KILOMETRES DOWN", 120, (sea + bed) / 2, 30, (*sc.SUB, q), align="l")


# ------------------------------------------------------------------ repair: the size of the job
def repair(c, lt, dur, key="year", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.6))
    _draw_land(c, a * 0.9)
    c.save(); c.rectangle(MX0, MY0, MX1 - MX0, MY1 - MY0); c.clip()
    rng = random.Random(11)
    breaks = []
    for r in ROUTES:
        for f in (0.35, 0.65) if _route_len(r) > 60 else (0.5,):
            breaks.append(_route_point(r, f))
    fixed_upto = clamp((lt - 2.0) / max(1.0, dur - 3.0), 0, 1)
    order = list(range(len(breaks))); rng.shuffle(order)
    for j, k in enumerate(order):
        lon, lat = breaks[k]
        done = j / len(order) < fixed_upto * 0.55   # illustration: about half fixed by the end of the shot
        for off in (-360.0, 0.0, 360.0):
            x, y = P(lon, lat, off)
            if MX0 <= x <= MX1:
                col = GREEN if done else RED
                _glow(c, x, y, 12, col, 0.5 * a)
                c.new_path(); c.arc(x, y, 4, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
    # ships moving between breaks
    for s in range(14):
        k1, k2 = order[(s * 5) % len(order)], order[(s * 5 + 3) % len(order)]
        f = ((lt * 0.08 + s * 0.13) % 1.0)
        lon = lerp(breaks[k1][0], breaks[k2][0], f); lat = lerp(breaks[k1][1], breaks[k2][1], f)
        x, y = P(lon, lat)
        c.new_path(); c.set_source_rgba(1, 1, 1, 0.9 * a)
        c.move_to(x - 8, y - 3); c.line_to(x + 9, y - 3); c.line_to(x + 6, y + 3); c.line_to(x - 6, y + 3); c.close_path(); c.fill()
    c.restore()
    if labels:
        rows = (("HUNDREDS OF BREAKS", RED), ("ABOUT 60 CABLE SHIPS IN THE WORLD", (1, 1, 1)), ("A NORMAL YEAR: ABOUT 200 REPAIRS", GREEN))
        for i, (lab, col) in enumerate(rows):
            q = ease_out(prog(lt, 0.5 + 0.7 * i, 1.1 + 0.7 * i))
            _t(c, lab, MX0 + 30 + 560 * i, MY1 + 52, 28, (*col, q), align="l")


# ------------------------------------------------------------------ baran: three kinds of network
def _net(kind, cx, cy, s):
    rng = random.Random({"c": 1, "d": 2, "x": 3}[kind])
    nodes, edges = [], []
    if kind == "c":
        nodes = [(cx, cy)] + [(cx + s * math.cos(2 * math.pi * k / 14) * rng.uniform(0.75, 1.0),
                               cy + s * math.sin(2 * math.pi * k / 14) * rng.uniform(0.75, 1.0)) for k in range(14)]
        edges = [(0, k) for k in range(1, 15)]
    elif kind == "d":
        hubs = [(cx + s * 0.5 * math.cos(2 * math.pi * k / 4 + 0.4), cy + s * 0.5 * math.sin(2 * math.pi * k / 4 + 0.4)) for k in range(4)]
        nodes = list(hubs)
        for h, (hx, hy) in enumerate(hubs):
            for k in range(4):
                ang = 2 * math.pi * k / 4 + h
                nodes.append((hx + s * 0.38 * math.cos(ang), hy + s * 0.38 * math.sin(ang)))
                edges.append((h, len(nodes) - 1))
        edges += [(0, 1), (1, 2), (2, 3), (3, 0)]
    else:
        n = 4
        for i in range(n):
            for j in range(n):
                nodes.append((cx + s * (i - (n - 1) / 2) * 0.55 + rng.uniform(-10, 10), cy + s * (j - (n - 1) / 2) * 0.55 + rng.uniform(-10, 10)))
        for i in range(n):
            for j in range(n):
                k = i * n + j
                if i + 1 < n: edges.append((k, k + n))
                if j + 1 < n: edges.append((k, k + 1))
                if i + 1 < n and j + 1 < n and (i + j) % 2 == 0: edges.append((k, k + n + 1))
    return nodes, edges


def _components(nn, edges, dead):
    par = list(range(nn))
    def f(x):
        while par[x] != x: par[x] = par[par[x]]; x = par[x]
        return x
    for u, v in edges:
        if u in dead or v in dead: continue
        par[f(u)] = f(v)
    return [f(k) for k in range(nn)]


def baran(c, lt, dur, key="payoff", labels=True):
    acc = sc.pal(key)[1]
    kill = ease(prog(lt, dur * 0.45, dur * 0.55))
    for i, (kind, lab) in enumerate((("c", "CENTRALISED"), ("d", "DECENTRALISED"), ("x", "DISTRIBUTED"))):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.9 + 0.6 * i))
        if q <= 0: continue
        cx, cy = W * (0.2 + 0.3 * i), H * 0.45
        nodes, edges = _net(kind, cx, cy, 210)
        dead = set()
        if kill > 0:
            dead = {0} if kind == "c" else ({0, 2} if kind == "d" else {5, 10})
        comp = _components(len(nodes), edges, dead)
        live = [k for k in range(len(nodes)) if k not in dead]
        big = max(set(comp[k] for k in live), key=lambda r: sum(1 for k in live if comp[k] == r))
        if sum(1 for k in live if comp[k] == big) < 0.5 * len(live): big = -1
        for u, v in edges:
            off = (u in dead or v in dead) and kill > 0
            c.new_path(); c.set_line_width(3)
            c.set_source_rgba(*(RED if off else CYAN), (0.25 if off else 0.75) * q)
            c.move_to(*nodes[u]); c.line_to(*nodes[v]); c.stroke()
        for k, (x, y) in enumerate(nodes):
            if k in dead and kill > 0:
                _glow(c, x, y, 26, RED, 0.6 * q * kill)
                c.new_path(); c.set_source_rgba(*RED, q); c.set_line_width(4)
                c.move_to(x - 10, y - 10); c.line_to(x + 10, y + 10); c.move_to(x + 10, y - 10); c.line_to(x - 10, y + 10); c.stroke()
                continue
            cut = kill > 0 and comp[k] != big
            col = GREY if cut else (acc if kind == "x" and kill > 0 else (1, 1, 1))
            c.new_path(); c.arc(x, y, 10, 0, 2 * math.pi); c.set_source_rgba(*col, q); c.fill()
        if labels:
            _t(c, lab, cx, H * 0.45 + 300, 38, (*sc.INK, q))
            if kill > 0:
                ok = kind == "x"
                _t(c, "STILL CONNECTED" if ok else "BROKEN APART", cx, H * 0.45 + 346, 30, (*(GREEN if ok else RED), q * kill))
    if labels:
        q = ease_out(prog(lt, 0.2, 0.8))
        _t(c, "PAUL BARAN, RAND CORPORATION, 1964", W / 2, H * 0.09, 32, (*sc.SUB, q))


# ------------------------------------------------------------------ cache: why some videos still load
def cache(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    ph = (W * 0.16, H * 0.46); near = (W * 0.42, H * 0.46); far = (W * 0.84, H * 0.46)
    # ocean between near and far
    g = cairo.LinearGradient(W * 0.52, 0, W * 0.74, 0)
    g.add_color_stop_rgba(0, 0.05, 0.25, 0.45, 0); g.add_color_stop_rgba(0.5, 0.05, 0.25, 0.45, 0.55 * a); g.add_color_stop_rgba(1, 0.05, 0.25, 0.45, 0)
    c.new_path(); c.rectangle(W * 0.52, H * 0.22, W * 0.22, H * 0.48); c.set_source(g); c.fill()
    if labels: _t(c, "OCEAN", W * 0.63, H * 0.28, 30, (0.5, 0.75, 1.0, a))
    # phone
    x, y = ph
    _rrect(c, x - 55, y - 100, 110, 200, 18); c.set_source_rgba(0.9, 0.92, 0.96, a); c.fill()
    _rrect(c, x - 45, y - 86, 90, 160, 8); c.set_source_rgba(0.08, 0.12, 0.2, a); c.fill()
    # buildings
    for (bx, by), col in ((near, GREEN), (far, GREY)):
        for k in range(3):
            _rrect(c, bx - 70 + 50 * k, by - 90 + (k % 2) * 30, 40, 180 - (k % 2) * 30, 6); c.set_source_rgba(*col, 0.85 * a); c.fill()
    # packets phone<->near (flowing), near<->far (cut)
    q = ease_out(prog(lt, 0.8, 1.4))
    for k in range(6):
        f = (lt * 0.8 + k / 6) % 1.0
        _glow(c, lerp(ph[0] + 60, near[0] - 80, f), ph[1] + 8 * math.sin(f * 6), 12, CYAN, 0.9 * q)
    c.new_path(); c.set_source_rgba(*CYAN, 0.7 * q); c.set_line_width(3); c.move_to(ph[0] + 60, ph[1]); c.line_to(near[0] - 80, near[1]); c.stroke()
    b = ease_out(prog(lt, 1.8, 2.4))
    c.new_path(); c.set_source_rgba(*GREY, 0.5 * b); c.set_line_width(3); c.set_dash([8, 10])
    c.move_to(near[0] + 90, near[1]); c.line_to(far[0] - 90, far[1]); c.stroke(); c.set_dash([])
    mx = (near[0] + far[0]) / 2
    _glow(c, mx, near[1], 30, RED, 0.6 * b)
    c.new_path(); c.set_source_rgba(*RED, b); c.set_line_width(5)
    c.move_to(mx - 14, near[1] - 14); c.line_to(mx + 14, near[1] + 14); c.move_to(mx + 14, near[1] - 14); c.line_to(mx - 14, near[1] + 14); c.stroke()
    if labels:
        _t(c, "YOU", ph[0], ph[1] + 150, 34, (*sc.INK, a))
        _t(c, "A COPY NEARBY", near[0], near[1] + 150, 34, (*GREEN, q))
        _t(c, "popular videos, kept close", near[0], near[1] + 192, 26, (*sc.SUB, q), font=sc.BODY)
        _t(c, "THE ORIGINAL SERVER", far[0], far[1] + 150, 34, (*GREY, b))
        _t(c, "out of reach", far[0], far[1] + 192, 26, (*sc.SUB, b), font=sc.BODY)


VIZ = {"map": map, "cross": cross, "share": share, "speed": speed, "grapnel": grapnel, "repair": repair,
       "baran": baran, "cache": cache}
