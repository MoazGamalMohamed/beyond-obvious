# -*- coding: utf-8 -*-
"""Lightning visuals drawn in cairo (used by topics/bo_lightning.py via viz=..., options in vopt={...}).

  bolt     - anatomy of a flash: a stepped leader creeps down from the cloud, the ground sends a streamer up,
             they touch and the bright return stroke fires; vopt strokes=True replays several strokes down the
             same channel (why lightning flickers).
  heat     - the air in the channel: about 50,000 F, several times hotter than the Sun's surface (about 10,000 F,
             NWS); the air bursts outward and that shock is thunder.
  count    - flash-to-bang: light arrives at once, sound covers 1 km in about 3 s (NOAA: seconds / 3 = km).
             vopt reach=True: bolts can land 10-15 miles (16-24 km) from the storm (NWS), far past where the rain is.
  gap      - the tire myth to scale: a bolt that has just crossed kilometres of air versus a few centimetres of
             rubber.
  car      - a hard-topped metal car hit on the roof: the current runs over the metal shell, down to the wheels and
             into the ground; the cabin stays dark. vopt tires=True stamps the myth; vopt soft=True shows a soft-top
             (no metal roof: no protection).
  faraday  - Faraday's 1836 foil-lined room: sparks outside, his electroscope inside shows nothing.
  plane    - an airliner is struck about once or twice a year (NWS); current enters at the nose, runs along the
             conducting skin and leaves from the tail.
  ground   - why a tree is the worst shelter: the strike spreads through the ground in rings; ground current
             causes the most lightning deaths and injuries (NWS). vopt herd=True shows a herd caught by it.
  repeat   - "never strikes twice": the Empire State Building, about 23 strikes a year on average (NWS).
  odds     - US lightning victims (CDC, 2006-2025): almost 90 % survive; 517 deaths over 20 years; leisure
             activities nearly two-thirds of deaths, work about 20 %.
  rules    - the payoff checklist. vopt upto=N shows the first N rows.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

GOLD = (1.00, 0.76, 0.24)
BOLT = (0.80, 0.88, 1.00)
VIOL = (0.70, 0.62, 1.00)
CYAN = (0.45, 0.85, 1.00)
RED = (1.00, 0.38, 0.32)
GREEN = (0.45, 0.86, 0.50)
GREY = (0.60, 0.64, 0.72)
DARK = (0.05, 0.06, 0.12)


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


def _channel(x0, y0, x1, y1, seed, n=26, jag=0.09):
    """A jagged lightning channel from (x0, y0) to (x1, y1) as a list of points."""
    rng = random.Random(seed)
    L = math.hypot(x1 - x0, y1 - y0)
    nx, ny = -(y1 - y0) / L, (x1 - x0) / L
    pts, off = [], 0.0
    for i in range(n + 1):
        f = i / n
        off = off * 0.55 + rng.uniform(-1, 1) * L * jag * 0.5
        o = off * math.sin(math.pi * f) if 0 < i < n else 0
        pts.append((lerp(x0, x1, f) + nx * o, lerp(y0, y1, f) + ny * o))
    return pts


def _branches(pts, seed, k=5):
    rng = random.Random(seed + 99)
    out = []
    for j in range(k):
        i = rng.randint(3, len(pts) - 6)
        x, y = pts[i]
        ang = math.atan2(pts[i + 1][1] - y, pts[i + 1][0] - x) + rng.choice((-1, 1)) * rng.uniform(0.4, 0.9)
        ln = rng.uniform(60, 160)
        out.append((i, _channel(x, y, x + math.cos(ang) * ln, y + math.sin(ang) * ln, seed + j, n=8, jag=0.2)))
    return out


def _stroke_path(c, pts, upto=1.0):
    m = max(1, int(round((len(pts) - 1) * clamp(upto))))
    c.move_to(*pts[0])
    for p in pts[1:m + 1]:
        c.line_to(*p)


def _draw_bolt(c, pts, a, width=6, upto=1.0, branches=(), col=BOLT):
    """Bolt with a wide soft glow, a mid halo and a white core."""
    if a <= 0: return
    c.set_line_join(1); c.set_line_cap(1)
    for w, al in ((width * 7, 0.10), (width * 3, 0.28), (width, 1.0)):
        _stroke_path(c, pts, upto)
        for i, br in branches:
            if i / (len(pts) - 1) < upto:
                c.move_to(*br[0])
                for p in br[1:]: c.line_to(*p)
        cc = (1, 1, 1) if w == width else col
        c.set_source_rgba(*cc, al * a); c.set_line_width(w); c.stroke()


def _cloud(c, cx, cy, s, a, dark=True):
    rng = random.Random(int(cx) + 3)
    for i in range(9):
        x = cx + rng.uniform(-1, 1) * 260 * s
        y = cy + rng.uniform(-0.4, 0.4) * 60 * s
        r = rng.uniform(70, 120) * s
        g = cairo.RadialGradient(x, y - r * 0.3, r * 0.1, x, y, r)
        base = (0.22, 0.24, 0.32) if dark else (0.55, 0.58, 0.66)
        g.add_color_stop_rgba(0, base[0] + 0.12, base[1] + 0.12, base[2] + 0.12, a)
        g.add_color_stop_rgba(1, base[0], base[1], base[2], a)
        c.new_path(); c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _ground(c, y, a, col=(0.10, 0.13, 0.12)):
    c.rectangle(0, y, W, H - y); c.set_source_rgba(*col, a); c.fill()
    c.set_source_rgba(*sc.INK, 0.35 * a); c.set_line_width(3); c.move_to(0, y); c.line_to(W, y); c.stroke()


def _flash(c, a):
    if a <= 0: return
    c.rectangle(0, 0, W, H); c.set_source_rgba(0.85, 0.90, 1.0, 0.22 * a); c.fill()


# ------------------------------------------------------------------ bolt: leader, streamer, return stroke
def bolt(c, lt, dur, key="cold", labels=True, strokes=False):
    acc = sc.pal(key)[1]
    gy = H * 0.80
    a = ease_out(prog(lt, 0.0, 0.5))
    _ground(c, gy, a)
    _cloud(c, W * 0.5, 170, 1.4, a)
    pts = _channel(W * 0.50, 240, W * 0.56, gy, 21)
    brs = _branches(pts, 21, 6)
    # stepped leader: faint, creeping down in steps
    lead = prog(lt, 0.6, 3.0)
    stepped = math.floor(lead * 9) / 9.0
    if lead > 0 and lead < 1.0 or (lead >= 1.0 and lt < 3.3):
        _draw_bolt(c, pts, 0.35 * a, width=3, upto=stepped * 0.88, branches=brs, col=VIOL)
    # upward streamer from a pole on the ground
    px = W * 0.56
    c.set_source_rgba(*GREY, a); c.rectangle(px - 6, gy - 140, 12, 140); c.fill()
    st = prog(lt, 2.4, 3.0)
    if 0 < st and lt < 3.3:
        c.set_source_rgba(*VIOL, 0.8); c.set_line_width(4); c.move_to(px, gy - 140); c.line_to(px - 8, gy - 140 - 70 * st); c.stroke()
    # return stroke(s)
    times = [3.1] + ([3.1 + 0.9 * k for k in range(1, 4)] if strokes else [])
    fl = 0.0
    for t0 in times:
        fl = max(fl, clamp(1 - (lt - t0) / 0.45) if lt >= t0 else 0)
    after = 0.25 if lt > 3.1 else 0
    if fl > 0 or after:
        _draw_bolt(c, pts, max(fl, after), width=7, branches=brs)
        _flash(c, fl)
        _glow(c, px, gy - 140, 160, BOLT, 0.5 * fl)
    if labels:
        q = ease_out(prog(lt, 1.0, 1.5))
        if lt < 3.1:
            _t(c, "1  A FAINT LEADER STEPS DOWN", W * 0.08, 380, 38, (*VIOL, q), align="l")
        q2 = ease_out(prog(lt, 2.4, 2.8))
        if lt < 3.1:
            _t(c, "2  THE GROUND REACHES UP", W * 0.62, gy - 200, 38, (*VIOL, q2), align="l")
        q3 = ease_out(prog(lt, 3.1, 3.5))
        _t(c, "3  THEY TOUCH: THE RETURN STROKE" if not strokes else "SEVERAL STROKES, ONE CHANNEL",
           W * 0.08, 380 if lt >= 3.1 else -100, 42, (*acc, q3), align="l")
        if strokes and lt > 3.6:
            n = sum(1 for t0 in times if lt >= t0)
            _t(c, "STROKE %d" % n, W * 0.08, 440, 36, (*sc.INK, q3), align="l")


# ------------------------------------------------------------------ heat: hotter than the Sun's surface
def heat(c, lt, dur, key="hour", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels: _t(c, "TEMPERATURE OF THE AIR IN A LIGHTNING CHANNEL", W / 2, 150, 42, (*sc.INK, a))
    base, top = H * 0.78, H * 0.26
    vals = [("SUN'S SURFACE", 10000, GOLD), ("LIGHTNING", 50000, BOLT)]
    for j, (lab, v, col) in enumerate(vals):
        x = W * (0.35 + 0.30 * j)
        q = ease(prog(lt, 0.4 + 1.0 * j, 1.6 + 1.0 * j))
        if q <= 0: continue
        h = (base - top) * v / 50000.0 * q
        _rrect(c, x - 120, base - h, 240, max(h, 40), 20); c.set_source_rgba(*col, 0.92); c.fill()
        if j == 1: _glow(c, x, base - h, 220, BOLT, 0.35 * q)
        if labels:
            _t(c, "ABOUT %s F" % format(v, ","), x, base - h - 30, 50, (*col, q))
            _t(c, lab, x, base + 60, 36, (*sc.INK, q))
    b = ease_out(prog(lt, 2.8, 3.3))
    if b > 0 and labels:
        _t(c, "ABOUT 5 TIMES HOTTER", W * 0.35, H * 0.46, 48, (*acc, b))
        _t(c, "NATIONAL WEATHER SERVICE FIGURES, ROUNDED", W / 2, 200, 26, (*sc.SUB, b))


# ------------------------------------------------------------------ count: flash to bang
def count(c, lt, dur, key="hour", labels=True, reach=False):
    acc = sc.pal(key)[1]
    gy = H * 0.70
    a = ease_out(prog(lt, 0.0, 0.5))
    _ground(c, gy, a)
    xa, xb = 260, 1700
    sx = xa                                                   # the storm, left
    _cloud(c, sx + 80, 230, 1.0, a)
    if reach:
        _cloud(c, sx + 80, 230, 1.0, a)
        for i in range(14):                                   # rain under the storm only
            x = sx - 120 + i * 30
            c.set_source_rgba(0.55, 0.65, 0.85, 0.45 * a); c.set_line_width(2)
            yy = 320 + ((lt * 400 + i * 37) % 120)
            c.move_to(x, yy); c.line_to(x - 6, yy + 24); c.stroke()
    km = 16.0 if reach else 10.0
    X = lambda d: xa + (xb - xa) * d / km
    for d in range(0, int(km) + 1, 2 if reach else 1):
        x = X(d)
        c.set_source_rgba(*sc.INK, 0.8 * a); c.rectangle(x - 2, gy - 10, 4, 20); c.fill()
        if labels: _t(c, "%d" % d, x, gy + 52, 32, (*sc.SUB, a))
    if labels: _t(c, "DISTANCE FROM THE FLASH (KM)", xb, gy + 96, 26, (*sc.SUB, a), align="r")
    if not reach:
        # flash at t=0.6, sound front moves at 1 km / 3 s (sped up x4 on screen)
        t0 = 0.6
        pts = _channel(sx + 80, 300, sx + 110, gy, 5, n=14)
        fl = clamp(1 - (lt - t0) / 0.5) if lt >= t0 else 0
        _draw_bolt(c, pts, max(fl, 0.2 if lt > t0 else 0), width=5)
        _flash(c, fl)
        sp = 4.0
        secs = max(0.0, (lt - t0) * sp)
        dkm = min(km, secs / 3.0)
        if lt > t0:
            xr = X(dkm)
            for k in range(3):
                c.set_source_rgba(*acc, 0.8 - 0.25 * k); c.set_line_width(5 - k)
                c.arc(X(0) + 20, gy, max(1, xr - X(0) - 18 * k), -math.pi / 2, 0); c.stroke()
            if labels:
                _t(c, "%d s" % int(secs), W * 0.80, 200, 96, (*acc, 1))
                _t(c, "SINCE THE FLASH", W * 0.80, 250, 30, (*sc.SUB, 1))
                _t(c, "THE THUNDER HAS TRAVELLED %.0f KM" % math.floor(dkm), W * 0.80, 300, 30, (*sc.INK, 1))
        b = ease_out(prog(lt, 3.0, 3.6))
        if b > 0 and labels:
            _t(c, "COUNT THE SECONDS, DIVIDE BY 3 = KILOMETRES", W / 2, 130, 40, (*GOLD, b))
    else:
        b = ease_out(prog(lt, 0.8, 1.6))
        x1 = X(1.5)
        c.set_source_rgba(0.55, 0.65, 0.85, 0.35 * b); c.rectangle(X(0) - 40, gy - 6, x1 - X(0) + 40, 12); c.fill()
        if labels: _t(c, "RAIN", (X(0) + x1) / 2, gy - 30, 30, (0.6, 0.75, 1, b))
        q = ease_out(prog(lt, 1.6, 2.4))
        if q > 0:
            xr0, xr1 = X(16 * 0.6), X(16 * 0.95)
            c.set_source_rgba(*RED, 0.22 * q); c.rectangle(xr0, gy - 6, xr1 - xr0, 12); c.fill()
            pts = _channel(sx + 160, 240, X(14.5), gy, 8, n=30, jag=0.05)
            fl = clamp(1 - (lt - 2.4) / 0.6) if lt > 2.4 else 0
            _draw_bolt(c, pts, max(fl, 0.25 if lt > 2.4 else 0), width=5, upto=ease(prog(lt, 1.8, 2.4)))
            _flash(c, fl)
            if labels:
                _t(c, "\"BOLT FROM THE BLUE\": 16 TO 24 KM AWAY", (xr0 + xr1) / 2, gy - 40, 34, (*RED, q))
                _t(c, "UNDER A CLEAR SKY, FAR FROM THE RAIN", W / 2, 130, 40, (*sc.INK, ease_out(prog(lt, 2.8, 3.4))))


# ------------------------------------------------------------------ gap: kilometres of air vs centimetres of rubber
def gap(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    # left: the bolt's journey
    x = W * 0.30
    top, bot = 150, H * 0.80
    _cloud(c, x, top + 20, 0.8, a)
    pts = _channel(x, top + 60, x + 20, bot, 13, n=30, jag=0.05)
    _draw_bolt(c, pts, a, width=5, upto=ease(prog(lt, 0.2, 1.2)))
    if labels:
        q = ease_out(prog(lt, 0.8, 1.3))
        c.set_source_rgba(*acc, q); c.set_line_width(3)
        c.move_to(x - 120, top + 60); c.line_to(x - 120, bot); c.stroke()
        _t(c, "ABOUT 5 KM", x - 140, (top + bot) / 2, 46, (*acc, q), align="r")
        _t(c, "OF AIR", x - 140, (top + bot) / 2 + 50, 34, (*sc.SUB, q), align="r")
    # right: a tire cross-section, with the same scale bar
    q = ease_out(prog(lt, 1.6, 2.2))
    if q > 0:
        tx, ty = W * 0.70, H * 0.48
        c.new_path(); c.arc(tx, ty, 220, 0, 2 * math.pi); c.set_source_rgba(0.12, 0.12, 0.14, q); c.fill()
        c.new_path(); c.arc(tx, ty, 140, 0, 2 * math.pi); c.set_source_rgba(*GREY, q); c.fill()
        c.new_path(); c.arc(tx, ty, 60, 0, 2 * math.pi); c.set_source_rgba(0.3, 0.32, 0.36, q); c.fill()
        if labels:
            c.set_source_rgba(*GOLD, q); c.set_line_width(4)
            c.move_to(tx + 140, ty + 250); c.line_to(tx + 220, ty + 250); c.stroke()
            _t(c, "A FEW CENTIMETRES OF RUBBER", tx, ty + 310, 36, (*GOLD, q))
    b = ease_out(prog(lt, 2.8, 3.4))
    if b > 0 and labels:
        _t(c, "IF 5 KM OF AIR DIDN'T STOP IT, 2 CM OF RUBBER WON'T", W / 2, 110, 40, (*sc.INK, b))


# ------------------------------------------------------------------ car: the metal shell carries the current
def _car(c, x, y, s, a, soft=False):
    c.save(); c.translate(x, y); c.scale(s, s)
    # body
    c.move_to(-300, 40); c.line_to(-300, -20); c.curve_to(-290, -50, -250, -60, -200, -62)
    if not soft:
        c.line_to(-130, -140); c.line_to(110, -140); c.line_to(190, -62)
    else:
        c.line_to(-130, -62); c.line_to(190, -62)
    c.line_to(270, -55); c.curve_to(300, -50, 310, -20, 310, 10); c.line_to(310, 40); c.close_path()
    c.set_source_rgba(0.62, 0.66, 0.74, a); c.fill_preserve()
    c.set_source_rgba(0.15, 0.17, 0.22, a); c.set_line_width(5); c.stroke()
    if not soft:
        c.move_to(-110, -126); c.line_to(-20, -126); c.line_to(-20, -66); c.line_to(-165, -66); c.close_path()
        c.move_to(0, -126); c.line_to(100, -126); c.line_to(160, -66); c.line_to(0, -66); c.close_path()
        c.set_source_rgba(0.20, 0.26, 0.36, a); c.fill()
    else:   # fabric top folded down
        c.move_to(150, -62); c.curve_to(170, -96, 230, -96, 250, -60); c.set_source_rgba(0.2, 0.2, 0.24, a); c.fill()
    # people inside
    for hx in (-60, 60):
        c.new_path(); c.arc(hx, -92, 20, 0, 2 * math.pi); c.set_source_rgba(0.98, 0.84, 0.72, a); c.fill()
    for wx in (-190, 200):
        c.new_path(); c.arc(wx, 44, 52, 0, 2 * math.pi); c.set_source_rgba(0.10, 0.10, 0.12, a); c.fill()
        c.new_path(); c.arc(wx, 44, 24, 0, 2 * math.pi); c.set_source_rgba(*GREY, a); c.fill()
    c.restore()


def car(c, lt, dur, key="week", labels=True, tires=False, soft=False):
    acc = sc.pal(key)[1]
    gy = H * 0.74
    a = ease_out(prog(lt, 0.0, 0.5))
    _ground(c, gy, a, col=(0.12, 0.13, 0.15))
    cx, s = W * 0.5, 1.45
    cy = gy - 96 * s / 1.45 * 1.0 - 4
    _car(c, cx, cy, s, a, soft=soft)
    t0 = 1.0
    roof_y = cy - (140 if not soft else 62) * s
    hit = (cx + 20 * s, roof_y) if not soft else (cx - 60 * s, cy - 92 * s)
    pts = _channel(hit[0] - 120, -20, hit[0], hit[1], 31, n=20)
    fl = clamp(1 - (lt - t0) / 0.5) if lt >= t0 else 0
    if lt >= t0 - 0.3:
        _draw_bolt(c, pts, max(fl, 0.3), width=6, upto=ease(prog(lt, t0 - 0.3, t0)))
    _flash(c, fl)
    if lt > t0 and not soft:
        # current: dots running over the shell to the wheels, then into the ground
        path = [(cx + 20 * s, roof_y), (cx + 110 * s, roof_y), (cx + 190 * s, cy - 62 * s), (cx + 300 * s, cy - 20 * s),
                (cx + 300 * s, cy + 30 * s), (cx + 200 * s, cy + 96 * s)]
        path2 = [(cx + 20 * s, roof_y), (cx - 130 * s, roof_y), (cx - 200 * s, cy - 62 * s), (cx - 295 * s, cy - 20 * s),
                 (cx - 295 * s, cy + 30 * s), (cx - 190 * s, cy + 96 * s)]
        for pth in (path, path2):
            c.set_source_rgba(*CYAN, 0.55); c.set_line_width(10); c.set_line_join(1)
            c.move_to(*pth[0])
            for p in pth[1:]: c.line_to(*p)
            c.stroke()
            segs = list(zip(pth[:-1], pth[1:]))
            Ls = [math.hypot(b[0] - a_[0], b[1] - a_[1]) for a_, b in segs]
            tot = sum(Ls)
            for k in range(10):
                d = ((lt - t0) * 600 + k * tot / 10) % tot
                for (p0, p1), Lk in zip(segs, Ls):
                    if d <= Lk:
                        f = d / Lk
                        _glow(c, lerp(p0[0], p1[0], f), lerp(p0[1], p1[1], f), 22, (1, 1, 1), 0.9); break
                    d -= Lk
        for wx in (cx - 190 * s, cx + 200 * s):           # into the ground
            for k in range(3):
                r = 40 + ((lt - t0) * 160 + k * 60) % 180
                c.set_source_rgba(*CYAN, 0.5 * (1 - r / 220)); c.set_line_width(3)
                c.save(); c.translate(wx, gy); c.scale(1, 0.25); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
        if labels:
            q = ease_out(prog(lt, t0 + 0.6, t0 + 1.1))
            _t(c, "THE CURRENT RUNS OVER THE METAL SHELL", W / 2, 140, 42, (*CYAN, q))
            _t(c, "INSIDE: NO CURRENT THROUGH THE PEOPLE", W / 2, 192, 32, (*sc.INK, q))
            if tires:
                q2 = ease_out(prog(lt, t0 + 1.8, t0 + 2.3))
                _rrect(c, W * 0.06, H * 0.22, 470, 200, 22); c.set_source_rgba(0.06, 0.08, 0.14, 0.94 * q2); c.fill_preserve()
                c.set_source_rgba(*RED, q2); c.set_line_width(4); c.stroke()
                _t(c, "MYTH:", W * 0.06 + 30, H * 0.22 + 64, 40, (*RED, q2), align="l")
                _t(c, "THE RUBBER TIRES", W * 0.06 + 30, H * 0.22 + 122, 36, (*sc.INK, q2), align="l")
                _t(c, "SAVE YOU", W * 0.06 + 30, H * 0.22 + 172, 36, (*sc.INK, q2), align="l")
                c.set_source_rgba(*RED, q2); c.set_line_width(7)
                c.move_to(W * 0.06 + 24, H * 0.22 + 186); c.line_to(W * 0.06 + 446, H * 0.22 + 86); c.stroke()
    if lt > t0 and soft:
        _glow(c, hit[0], hit[1], 130, RED, 0.6)
        if labels:
            q = ease_out(prog(lt, t0 + 0.5, t0 + 1.0))
            _t(c, "NO METAL ROOF, NO SHELL", W / 2, 140, 44, (*RED, q))
            _t(c, "SOFT-TOPS, MOTORBIKES, BIKES: NO PROTECTION", W / 2, 192, 32, (*sc.INK, q))


# ------------------------------------------------------------------ faraday: the foil room
def faraday(c, lt, dur, key="week", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.80
    _ground(c, gy, a, col=(0.12, 0.11, 0.10))
    x0, x1, y0 = W * 0.30, W * 0.70, H * 0.22
    # the room: foil-covered walls
    g = cairo.LinearGradient(x0, 0, x1, 0)
    for k, v in enumerate((0.70, 0.86, 0.66, 0.84, 0.70)):
        g.add_color_stop_rgba(k / 4.0, v, v * 0.98, v * 0.92, a)
    c.rectangle(x0, y0, x1 - x0, gy - y0); c.set_source(g); c.fill()
    c.rectangle(x0 + 30, y0 + 30, x1 - x0 - 60, gy - y0 - 30); c.set_source_rgba(0.08, 0.08, 0.10, a); c.fill()
    # Faraday, inside, with an electroscope (two leaves that would spread if charged)
    fx, fy = W * 0.44, gy
    c.set_source_rgba(0.85, 0.80, 0.72, a); c.new_path(); c.arc(fx, fy - 240, 30, 0, 2 * math.pi); c.fill()
    c.rectangle(fx - 30, fy - 205, 60, 150); c.set_source_rgba(0.18, 0.20, 0.30, a); c.fill()
    c.rectangle(fx - 26, fy - 55, 18, 55); c.rectangle(fx + 8, fy - 55, 18, 55); c.fill()
    ex, ey = W * 0.58, gy - 120
    c.rectangle(ex - 60, ey, 120, 120); c.set_source_rgba(0.35, 0.28, 0.20, a); c.fill()
    c.new_path(); c.arc(ex, ey - 70, 46, 0, 2 * math.pi); c.set_source_rgba(0.7, 0.85, 0.95, 0.25 * a); c.fill_preserve()
    c.set_source_rgba(0.8, 0.9, 1.0, 0.7 * a); c.set_line_width(3); c.stroke()
    c.set_source_rgba(*GOLD, a); c.set_line_width(4)
    c.move_to(ex, ey - 130); c.line_to(ex, ey - 80); c.stroke()
    c.move_to(ex, ey - 80); c.line_to(ex - 4, ey - 40); c.move_to(ex, ey - 80); c.line_to(ex + 4, ey - 40); c.stroke()
    # sparks outside
    for k in range(6):
        t0 = 1.0 + 0.55 * k
        fl = clamp(1 - (lt - t0) / 0.35) if lt >= t0 else 0
        if fl <= 0: continue
        side = k % 2
        sx = x0 - 220 if side == 0 else x1 + 220
        pts = _channel(sx, y0 + 60 + 70 * (k % 3), x0 if side == 0 else x1, y0 + 160 + 90 * (k % 4), 40 + k, n=10, jag=0.25)
        _draw_bolt(c, pts, fl, width=4)
        _glow(c, pts[-1][0], pts[-1][1], 90, BOLT, 0.6 * fl)
    if labels:
        q = ease_out(prog(lt, 0.4, 0.9))
        _t(c, "FARADAY, 1836: A ROOM LINED WITH METAL FOIL", W / 2, 120, 40, (*sc.INK, q))
        q2 = ease_out(prog(lt, 2.4, 2.9))
        _t(c, "INSIDE: NO CHARGE", ex, ey - 200, 34, (*GREEN, q2))
        _t(c, "LEAVES STAY CLOSED", ex, ey - 160, 26, (*sc.SUB, q2))


# ------------------------------------------------------------------ plane: in at the nose, out at the tail
def _plane(c, x, y, s, a):
    c.save(); c.translate(x, y); c.scale(s, s)
    c.move_to(-420, 0); c.curve_to(-420, -34, -380, -44, -330, -44); c.line_to(300, -44); c.line_to(400, -150)
    c.line_to(440, -150); c.line_to(410, -40); c.curve_to(430, -20, 430, 20, 400, 30); c.line_to(-330, 36)
    c.curve_to(-390, 36, -420, 24, -420, 0); c.close_path()
    c.set_source_rgba(0.88, 0.90, 0.94, a); c.fill_preserve(); c.set_source_rgba(0.2, 0.22, 0.3, a); c.set_line_width(4); c.stroke()
    c.move_to(-60, 10); c.line_to(80, 10); c.line_to(-40, 150); c.line_to(-110, 150); c.close_path()
    c.set_source_rgba(0.75, 0.78, 0.84, a); c.fill()
    for k in range(16):
        c.new_path(); c.arc(-290 + k * 34, -16, 7, 0, 2 * math.pi); c.set_source_rgba(0.25, 0.32, 0.45, a); c.fill()
    c.restore()


def plane(c, lt, dur, key="k1000", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    _cloud(c, W * 0.25, 160, 1.2, a)
    _cloud(c, W * 0.85, 1000, 1.0, 0.7 * a)
    px, py, s = W * 0.52, H * 0.50, 1.25
    _plane(c, px, py + math.sin(lt * 1.2) * 6, s, a)
    t0 = 1.2
    nose = (px - 420 * s, py)
    tail = (px + 430 * s, py - 150 * s)
    pin = _channel(W * 0.12, 0, nose[0], nose[1], 51, n=14)
    pout = _channel(tail[0], tail[1], tail[0] + 160, H * 0.95, 52, n=14)
    fl = clamp(1 - (lt - t0) / 0.6) if lt >= t0 else 0
    if lt > t0 - 0.3:
        _draw_bolt(c, pin, max(fl, 0.3), width=6, upto=ease(prog(lt, t0 - 0.3, t0)))
        _draw_bolt(c, pout, max(fl, 0.3), width=6, upto=ease(prog(lt, t0, t0 + 0.3)))
        _flash(c, fl)
    if lt > t0:
        L = tail[0] - nose[0]
        for k in range(12):
            f = ((lt - t0) * 0.8 + k / 12.0) % 1.0
            x = nose[0] + L * f
            y = py - 44 * s if x > px + 300 * s else py - 44 * s
            if x > px + 300 * s:
                y = lerp(py - 44 * s, tail[1], (x - (px + 300 * s)) / (tail[0] - (px + 300 * s)))
            _glow(c, x, y, 20, CYAN, 0.9)
    if labels:
        q = ease_out(prog(lt, t0 + 0.6, t0 + 1.1))
        _t(c, "IN AT THE NOSE, ALONG THE SKIN, OUT AT THE TAIL", W / 2, 120, 40, (*CYAN, q))
        q2 = ease_out(prog(lt, t0 + 1.6, t0 + 2.1))
        _t(c, "AN AIRLINER IS HIT ABOUT ONCE OR TWICE A YEAR", W / 2, H * 0.80, 38, (*acc, q2))


# ------------------------------------------------------------------ ground: current spreading from a tree
def _tree(c, x, gy, s, a):
    c.save(); c.translate(x, gy); c.scale(s, s)
    c.rectangle(-18, -260, 36, 260); c.set_source_rgba(0.30, 0.20, 0.12, a); c.fill()
    for (dx, dy, r) in ((0, -330, 120), (-90, -280, 90), (90, -280, 90), (0, -420, 80)):
        c.new_path(); c.arc(dx, dy, r, 0, 2 * math.pi); c.set_source_rgba(0.12, 0.30, 0.16, a); c.fill()
    c.restore()


def _deer(c, x, gy, s, a, down=False):
    c.save(); c.translate(x, gy); c.scale(s, s)
    if down:   # lying on its side: body, legs out sideways, head on the ground
        c.save(); c.scale(1.4, 0.6); c.new_path(); c.arc(0, -50, 45, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.45, 0.38, 0.32, a); c.fill()
        c.set_line_width(9); c.set_line_cap(1)
        for lx in (-40, -20, 20, 40):
            c.move_to(lx, -14); c.line_to(lx + 34, 0); c.stroke()
        c.new_path(); c.arc(78, -12, 18, 0, 2 * math.pi); c.fill()
        c.move_to(84, -26); c.line_to(110, -58); c.line_to(118, -50); c.line_to(94, -20); c.close_path(); c.fill()
    else:
        c.save(); c.scale(1.4, 0.7); c.new_path(); c.arc(0, -100, 45, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(0.45, 0.38, 0.32, a); c.fill()
        for lx in (-45, -25, 25, 45):
            c.rectangle(lx - 5, -80, 10, 80); c.fill()
        c.move_to(55, -110); c.line_to(90, -150); c.line_to(105, -140); c.line_to(75, -95); c.close_path(); c.fill()
    c.restore()


def ground(c, lt, dur, key="million", labels=True, herd=False):
    acc = sc.pal(key)[1]
    gy = H * 0.66
    a = ease_out(prog(lt, 0.0, 0.5))
    _ground(c, gy, a, col=(0.12, 0.16, 0.10))
    tx = W * 0.30
    _tree(c, tx, gy, 0.9, a)
    t0 = 1.0
    pts = _channel(tx - 60, -10, tx, gy - 380, 61, n=14)
    fl = clamp(1 - (lt - t0) / 0.5) if lt >= t0 else 0
    if lt > t0 - 0.3:
        _draw_bolt(c, pts, max(fl, 0.25), width=6, upto=ease(prog(lt, t0 - 0.3, t0)))
        _flash(c, fl)
    if lt > t0:
        for k in range(5):
            r = 60 + ((lt - t0) * 280 + k * 140) % 700
            al = 0.7 * (1 - r / 760)
            c.set_source_rgba(*CYAN, al); c.set_line_width(4)
            c.save(); c.translate(tx, gy + 6); c.scale(1, 0.18); c.arc(0, 0, r, 0, 2 * math.pi); c.restore(); c.stroke()
    if herd:
        down = lt > t0 + 0.6
        for k in range(6):
            _deer(c, tx + 220 + k * 150, gy + 10 + (k % 2) * 40, 0.9, a, down=down)
        if labels:
            q = ease_out(prog(lt, t0 + 1.0, t0 + 1.5))
            _t(c, "NORWAY, 2016: 323 REINDEER, ONE STORM", W / 2, 130, 42, (*acc, q))
            _t(c, "THE CURRENT RAN THROUGH THE GROUND, AND THROUGH THEM", W / 2, 182, 30, (*sc.INK, q))
    else:
        px = tx + 360
        c.set_source_rgba(0.98, 0.84, 0.72, a); c.new_path(); c.arc(px, gy - 170, 22, 0, 2 * math.pi); c.fill()
        c.rectangle(px - 22, gy - 146, 44, 90); c.set_source_rgba(0.30, 0.40, 0.70, a); c.fill()
        c.rectangle(px - 40, gy - 56, 14, 56); c.rectangle(px + 26, gy - 56, 14, 56); c.fill()
        if labels:
            q = ease_out(prog(lt, t0 + 0.8, t0 + 1.3))
            _t(c, "SHELTERING UNDER A TREE", px, gy - 230, 32, (*RED, q))
            q2 = ease_out(prog(lt, t0 + 1.6, t0 + 2.1))
            _t(c, "GROUND CURRENT: THE CAUSE OF MOST", W / 2, 130, 42, (*acc, q2))
            _t(c, "LIGHTNING DEATHS AND INJURIES", W / 2, 182, 42, (*acc, q2))


# ------------------------------------------------------------------ repeat: Empire State Building
def repeat(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    gy = H * 0.82
    _ground(c, gy, a, col=(0.08, 0.09, 0.14))
    bx = W * 0.30
    # stepped tower silhouette
    c.set_source_rgba(0.20, 0.22, 0.30, a)
    for (w, h) in ((300, 300), (220, 520), (150, 640), (90, 700), (40, 760), (8, 820)):
        c.rectangle(bx - w / 2, gy - h, w, h); c.fill()
    top = (bx, gy - 820)
    n = 23
    T = max(3.0, dur - 1.0)
    shown = int(n * clamp((lt - 0.6) / T * 1.6))
    for k in range(n):
        tk = 0.6 + k * T / 1.6 / n
        fl = clamp(1 - (lt - tk) / 0.25) if lt >= tk else 0
        if fl > 0:
            pts = _channel(top[0] + random.Random(k).uniform(-300, 300), -20, top[0], top[1], 70 + k, n=12)
            _draw_bolt(c, pts, fl, width=4)
            _flash(c, 0.5 * fl)
    # tally
    gx, gy0 = W * 0.55, H * 0.30
    for k in range(min(shown, n)):
        x = gx + (k % 8) * 80; y = gy0 + (k // 8) * 100
        c.set_source_rgba(*BOLT, 0.95)
        c.move_to(x + 10, y); c.line_to(x - 12, y + 40); c.line_to(x + 4, y + 40); c.line_to(x - 8, y + 76)
        c.line_to(x + 22, y + 28); c.line_to(x + 6, y + 28); c.line_to(x + 20, y); c.close_path(); c.fill()
    if labels:
        _t(c, "%d" % min(shown, n), gx + 300, gy0 + 380, 110, (*acc, a))
        _t(c, "STRIKES IN AN AVERAGE YEAR", gx + 300, gy0 + 430, 34, (*sc.INK, a))
        _t(c, "EMPIRE STATE BUILDING", bx, gy + 60, 30, (*sc.SUB, a))


# ------------------------------------------------------------------ odds: who gets hit (CDC)
def odds(c, lt, dur, key="million", labels=True):
    acc = sc.pal(key)[1]
    a = ease_out(prog(lt, 0.0, 0.5))
    if labels:
        _t(c, "PEOPLE STRUCK BY LIGHTNING IN THE US", W / 2, 140, 42, (*sc.INK, a))
        _t(c, "CDC, 2006 TO 2025", W / 2, 190, 28, (*sc.SUB, a))
    # 10 x 10 grid of people: 90 survive, 10 die
    x0, y0, st = W * 0.12, H * 0.27, 56
    for k in range(100):
        q = ease_out(prog(lt, 0.3 + 0.012 * k, 0.6 + 0.012 * k))
        if q <= 0: continue
        x = x0 + (k % 10) * st; y = y0 + (k // 10) * st
        col = GREEN if k < 90 else RED
        c.new_path(); c.arc(x, y - 10, 9, 0, 2 * math.pi); c.set_source_rgba(*col, q); c.fill()
        c.rectangle(x - 8, y + 2, 16, 20); c.fill()
    if labels:
        q = ease_out(prog(lt, 1.8, 2.3))
        _t(c, "ALMOST 9 IN 10 SURVIVE", x0 + 4.5 * st, y0 + 10 * st + 30, 38, (*GREEN, q))
    # right: what they were doing when killed
    q2 = ease(prog(lt, 2.4, 3.6))
    if q2 > 0:
        rx, ry, bw = W * 0.56, H * 0.32, 640
        for j, (lab, v, col) in enumerate((("LEISURE: FISHING, BOATING, GOLF, WALKING", 0.64, acc), ("AT WORK", 0.20, GREY))):
            y = ry + j * 170
            _rrect(c, rx, y, bw, 70, 16); c.set_source_rgba(1, 1, 1, 0.07); c.fill()
            _rrect(c, rx, y, max(40, bw * v * q2), 70, 16); c.set_source_rgba(*col, 0.92); c.fill()
            if labels:
                _t(c, "%s" % ("NEARLY 2 IN 3" if j == 0 else "ABOUT 1 IN 5"), rx + bw, y + 50, 38, (*sc.INK, q2), align="r")
                _t(c, lab, rx, y + 120, 28, (*sc.SUB, q2), align="l")
        if labels: _t(c, "OF THE DEATHS:", rx, ry - 40, 32, (*sc.INK, q2), align="l")


# ------------------------------------------------------------------ rules: payoff checklist
RULES = [("HARD-TOP CAR OR BUILDING", "a metal shell or a building with wiring and plumbing"),
         ("WINDOWS UP, HANDS IN YOUR LAP", "stay off the door frame and metal parts"),
         ("NEVER UNDER A TREE", "the strike spreads out through the ground"),
         ("COUNT THE SECONDS", "seconds / 3 = kilometres; thunder heard = in range"),
         ("WAIT 30 MINUTES", "after the last thunder before going back out")]


def rules(c, lt, dur, key="payoff", labels=True, upto=None):
    acc = sc.pal(key)[1]
    rows = RULES[:upto] if upto else RULES
    x0, y0, rh = W * 0.14, H * 0.14, 140
    for i, (h1, h2) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.6 * i, 0.8 + 0.6 * i))
        if q <= 0: continue
        y = y0 + rh * i
        _rrect(c, x0, y, 86, 86, 20); c.set_source_rgba(*acc, 0.18 * q); c.fill_preserve()
        c.set_source_rgba(*acc, q); c.set_line_width(4); c.stroke()
        _t(c, str(i + 1), x0 + 43, y + 62, 54, (*acc, q))
        if labels:
            _t(c, h1, x0 + 130, y + 46, 48, (*sc.INK, q), align="l")
            _t(c, h2, x0 + 130, y + 90, 30, (*sc.SUB, q), align="l", font=sc.BODY)


VIZ = {"bolt": bolt, "heat": heat, "count": count, "gap": gap, "car": car, "faraday": faraday, "plane": plane,
       "ground": ground, "repeat": repeat, "odds": odds, "rules": rules}
