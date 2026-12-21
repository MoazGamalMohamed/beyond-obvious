# -*- coding: utf-8 -*-
"""Parker Solar Probe visuals drawn in cairo (used by topics/bo_parker.py via viz=..., options in vopt={...}).
All keys start with "pk_" so they never clash with other lf_* modules (lf_viz.draw takes the first match).

  pk_speedo    - a speedometer sweeping to 692,000 km/h. stage=0 needle sweeping, 1 the "192 km EVERY SECOND" readout;
                 shift=px moves it sideways (thumbnail).
  pk_usa       - a map outline of the contiguous US crossed by a streak in under 25 s (timer).
  pk_race      - log-scale speed bars: rifle bullet, Apollo 10, Parker, light. vopt upto=1..3.
  pk_trips     - trip timers: New York to Los Angeles ~20 s, around the Earth ~3.5 min, Earth to Moon ~33 min. upto=N.
  pk_track     - a 100 m running track from Earth to the Sun; Parker passes ~4 m from the Sun.
  pk_orbit     - the Earth's orbit. stage=0 "just aim and let go", 1 the 30 km/s sideways arrow, 2 always falling,
                 always missing (the orbit as a fall that misses).
  pk_energy    - energy bars: to Mars vs to the Sun (55x).
  pk_venus     - shrinking loops around the Sun, one per Venus flyby. vopt upto=N (max 7).
  pk_perihelia - closest distance per year: 24 million km (2018) down to 6.1 million km (2024).
  pk_records   - speed records: Helios 2 (1976) vs Parker (2018 -> 2024).
  pk_fall      - the stretched orbit. stage=0 dropped ball speeding up, 1 the probe falling in, 2 slow far / fast near,
                 3 the same rule for Mercury vs the outer planets.
  pk_heat      - sunlight strength. stage=0 475x the sunlight, 1 the shield front at ~1,370 C.
  pk_shield    - the heat shield cross-section. stage=0 the sandwich (white coat, carbon sheets, foam), 1 "97 % air",
                 2 the whole probe in the shadow of the shield (instruments ~30 C, cooled solar panels).
  pk_shadow    - the probe keeps itself in the shadow; an 8-minute radio delay from Earth.
  pk_corona    - the Sun's layers. stage=0 surface ~5,500 C and corona, 1 corona over 1,000,000 C, 2 Apr 28 2021 the
                 first pass through the corona, 3 the invisible boundary (~13 million km).
  pk_switch    - the solar wind's magnetic field with S-shaped switchbacks.
  pk_parker    - Eugene Parker's timeline: 1958 prediction, 1962 Mariner 2, 2017 the name, 2018 launch. vopt upto=N.
  pk_recap     - recap rows. vopt upto=N.

Every scene animates from the beat's local time lt and leaves the bottom band free for the caption.
"""
import math, random, cairo
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc
from lf_betel import (_t, _b, _rrect, _glow, _arrow, _sky, _star, _earth, _chip, GOLD, ORANGE, RED, CYAN, BLUE, PINK,
                      GREEN, LILAC, GREY, WHITE, DARK)

SUNC = (1.0, 0.70, 0.25)
HOT = (1.0, 0.45, 0.20)


def _sunball(c, x, y, r, a, lt=0.0):
    _glow(c, x, y, r * 2.2, (1.0, 0.62, 0.20), 0.6 * a)
    g = cairo.RadialGradient(x - r * 0.25, y - r * 0.25, r * 0.1, x, y, r)
    g.add_color_stop_rgba(0, 1.0, 0.92, 0.55, a); g.add_color_stop_rgba(1, 1.0, 0.50, 0.12, a)
    c.arc(x, y, r, 0, 2 * math.pi); c.set_source(g); c.fill()


def _probe(c, x, y, s, a, ang=0.0):
    """A small Parker-like probe: white shield disc in front (facing +x after rotation), body and two panels behind."""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    c.set_source_rgba(0.55, 0.58, 0.66, a); c.rectangle(-46, -14, 40, 28); c.fill()
    c.set_source_rgba(0.30, 0.45, 0.80, a); c.rectangle(-40, -40, 22, 20); c.fill(); c.rectangle(-40, 20, 22, 20); c.fill()
    c.save(); c.scale(0.32, 1.0); c.arc(0, 0, 40, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.97, 0.97, 0.95, a); c.fill_preserve(); c.set_source_rgba(0.2, 0.2, 0.25, a); c.set_line_width(2); c.stroke()
    c.restore()


def _bar(c, x, y, w, h, col, a, r=14):
    if w <= 1: return
    _rrect(c, x, y, w, h, r); c.set_source_rgba(*col, a); c.fill()


# ------------------------------------------------------------------ pk_speedo
def pk_speedo(c, lt, dur, key="cold", labels=True, stage=0, shift=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy, R = W * 0.5 + shift, H * 0.52, H * 0.34
    f = ease(prog(lt, 0.3, 2.2)) if stage == 0 else 1.0
    a0, a1 = math.pi * 0.8, math.pi * 2.2
    c.set_line_cap(1)
    c.arc(cx, cy, R, a0, a1); c.set_source_rgba(*WHITE, 0.15 * a); c.set_line_width(26); c.stroke()
    g = cairo.LinearGradient(cx - R, 0, cx + R, 0)
    g.add_color_stop_rgba(0, *CYAN, a); g.add_color_stop_rgba(0.6, *GOLD, a); g.add_color_stop_rgba(1, *RED, a)
    c.arc(cx, cy, R, a0, lerp(a0, a1, f)); c.set_source(g); c.set_line_width(26); c.stroke()
    for k in range(11):
        an = lerp(a0, a1, k / 10)
        c.move_to(cx + (R - 46) * math.cos(an), cy + (R - 46) * math.sin(an)); c.line_to(cx + (R - 24) * math.cos(an), cy + (R - 24) * math.sin(an))
    c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(4); c.stroke()
    na = lerp(a0, a1, f) + (0.01 * math.sin(lt * 40) if f >= 1 else 0)
    c.move_to(cx, cy); c.line_to(cx + (R - 60) * math.cos(na), cy + (R - 60) * math.sin(na))
    c.set_source_rgba(*WHITE, a); c.set_line_width(10); c.stroke()
    c.arc(cx, cy, 20, 0, 2 * math.pi); c.fill()
    if labels:
        v = int(round(692000 * f / 1000.0)) * 1000
        _t(c, "{:,}".format(v), cx, cy + R * 0.55, 96, (*GOLD, a))
        _t(c, "KM/H", cx, cy + R * 0.55 + 66, 46, (*WHITE, a))
        if stage == 1:
            q = ease_out(prog(lt, 0.6, 1.4))
            _chip(c, "192 KM EVERY SECOND", cx, H * 0.10, CYAN, q, size=44)


# ------------------------------------------------------------------ pk_usa
def pk_usa(c, lt, dur, key="cold", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    xs, xe, ya = W * 0.12, W * 0.88, H * 0.42
    for x, nm in ((xs, "WEST COAST"), (xe, "EAST COAST")):
        c.move_to(x, ya - 90); c.line_to(x, ya + 90); c.set_source_rgba(*CYAN, a); c.set_line_width(6); c.stroke()
        if labels: _t(c, nm, x, ya - 120, 40, (*CYAN, a))
    c.save(); c.set_dash([10, 14]); c.move_to(xs, ya + 130); c.line_to(xe, ya + 130)
    c.set_source_rgba(*WHITE, 0.4 * a); c.set_line_width(3); c.stroke(); c.restore()
    if labels: _b(c, "~4,500 KM", W / 2, ya + 175, 34, (*WHITE, a))
    f = clamp(prog(lt, 0.8, max(2.5, dur * 0.55)))
    xx = lerp(xs, xe, f)
    g = cairo.LinearGradient(xs, 0, max(xx, xs + 1), 0); g.add_color_stop_rgba(0, *GOLD, 0); g.add_color_stop_rgba(1, *GOLD, a)
    c.move_to(xs, ya); c.line_to(xx, ya); c.set_source(g); c.set_line_width(10); c.stroke()
    _glow(c, xx, ya, 60, GOLD, a); _probe(c, xx, ya, 1.2, a)
    if labels:
        _t(c, "{:.0f} SECONDS".format(24 * f) if f < 1 else "UNDER 25 SECONDS", W / 2, H * 0.17, 80, (*GOLD, a))


# ------------------------------------------------------------------ pk_race
RACE = [("RIFLE BULLET", 3240, GREY, "~3,200 KM/H"), ("APOLLO 10 (FASTEST HUMANS)", 39900, CYAN, "~40,000 KM/H"),
        ("PARKER SOLAR PROBE", 692000, GOLD, "692,000 KM/H"), ("LIGHT", 1.079e9, WHITE, "1,080,000,000 KM/H")]


def pk_race(c, lt, dur, key="hour", labels=True, upto=2):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    shown = {1: (0, 2), 2: (0, 1, 2), 3: (0, 1, 2, 3)}[upto]
    new = {1: (0, 2), 2: (1,), 3: (3,)}[upto]
    lo, hi = math.log10(1000), math.log10(2e9)
    x0, wmax = W * 0.10, W * 0.80
    for row, i in enumerate(shown):
        nm, v, col, txt = RACE[i]
        qi = a * ease_out(prog(lt, 0.3, 1.3)) if i in new else a
        y = H * 0.16 + row * H * 0.17
        frac = (math.log10(v) - lo) / (hi - lo)
        _rrect(c, x0, y, wmax, 54, 18); c.set_source_rgba(*WHITE, 0.08 * qi); c.fill()
        _bar(c, x0, y, wmax * frac * qi, 54, col, 0.9 * qi, r=18)
        if labels:
            _t(c, nm, x0, y - 14, 36, (*col, qi), align="l")
            _b(c, txt, x0 + wmax, y - 14, 32, (*WHITE, qi), align="r")
    if labels:
        q = ease_out(prog(lt, 1.2, 2.0))
        msg = {1: "~200x A RIFLE BULLET", 2: "~17x THE FASTEST HUMANS", 3: "LIGHT: STILL 1,500x FASTER"}.get(upto, "")
        _t(c, msg, W / 2, H * 0.84 - (0 if upto < 3 else 30), 52, (*GOLD, q))
        if upto == 3: _b(c, "(BARS ON A LOG SCALE: EACH STEP IS 10x)", W / 2, H * 0.88, 26, (*GREY, q))


# ------------------------------------------------------------------ pk_trips
TRIPS = [("NEW YORK TO LOS ANGELES", "~20 SECONDS", CYAN), ("AROUND THE EARTH", "~3.5 MINUTES", GREEN),
         ("EARTH TO THE MOON", "~33 MINUTES", LILAC)]


def pk_trips(c, lt, dur, key="hour", labels=True, upto=3):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (nm, tt, col) in enumerate(TRIPS[:upto]):
        qi = a if i < upto - 1 else a * ease_out(prog(lt, 0.3, 1.1))
        y = H * 0.20 + i * H * 0.20
        _rrect(c, W * 0.10, y - 64, W * 0.80, 120, 28); c.set_source_rgba(*col, 0.14 * qi); c.fill()
        _t(c, nm, W * 0.14, y + 16, 50, (*WHITE, qi), align="l")
        _t(c, tt, W * 0.86, y + 16, 56, (*col, qi), align="r")
    if upto == 3 and labels:
        q = ease_out(prog(lt, 1.6, 2.4))
        _b(c, "APOLLO ASTRONAUTS: ABOUT 3 DAYS", W * 0.86, H * 0.20 + 2 * H * 0.20 + 70, 30, (*GREY, q), align="r")


# ------------------------------------------------------------------ pk_track
def pk_track(c, lt, dur, key="hour", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    y = H * 0.48
    xe, xs = W * 0.86, W * 0.12            # Earth at right, Sun at left
    c.set_source_rgba(0.75, 0.30, 0.25, 0.85 * a); _rrect(c, xs, y - 34, xe - xs, 68, 30); c.fill()
    c.set_source_rgba(*WHITE, 0.8 * a); c.set_line_width(3)
    for k in range(11):
        x = lerp(xs, xe, k / 10)
        c.move_to(x, y - 34); c.line_to(x, y + 34); c.stroke()
        if labels and k > 0: _b(c, "%d M" % (10 * k), x, y + 76, 26, (*WHITE, 0.8 * a))
    _sunball(c, xs - 40, y, 70, a, lt)
    _earth(c, xe + 40, y, 24, a)
    f = ease(prog(lt, 0.6, max(2.4, dur * 0.5)))
    px = lerp(xe, lerp(xs, xe, 0.04), f)
    _probe(c, px, y - 100, 1.0, a, ang=math.pi)
    c.save(); c.set_dash([6, 8]); c.move_to(px, y - 70); c.line_to(px, y - 34); c.set_source_rgba(*GOLD, a); c.set_line_width(3); c.stroke(); c.restore()
    q = ease_out(prog(lt, dur * 0.5, dur * 0.5 + 0.8))
    if labels:
        _t(c, "SUN", xs - 40, y + 130, 40, (*SUNC, a))
        _t(c, "EARTH", xe + 40, y - 60, 36, (*CYAN, a))
        _t(c, "PARKER: ~4 M FROM THE SUN", W / 2, H * 0.18, 56, (*GOLD, q))
        _b(c, "IF EARTH TO SUN WERE A 100 M TRACK", W / 2, H * 0.78, 34, (*WHITE, a))


# ------------------------------------------------------------------ pk_orbit
def pk_orbit(c, lt, dur, key="week", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.6))
    cx, cy, R = W * 0.42, H * 0.44, H * 0.30
    _sunball(c, cx, cy, 52, a, lt)
    c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*CYAN, 0.35 * a); c.set_line_width(3); c.stroke()
    ang = -math.pi / 2 + lt * 0.35
    ex, ey = cx + R * math.cos(ang), cy + R * math.sin(ang)
    _earth(c, ex, ey, 26, a)
    if stage == 0:
        q = ease_out(prog(lt, 0.5, 1.3))
        _arrow(c, ex, ey + 40, lerp(ex, cx, 0.55), lerp(ey + 40, cy, 0.55), GOLD, q, lw=6)
        if labels: _t(c, "JUST AIM AND LET GO?", W * 0.74, H * 0.24, 54, (*GOLD, q), align="l" if False else "c")
        return
    tx, ty = -math.sin(ang), math.cos(ang)
    q = ease_out(prog(lt, 0.4, 1.2))
    _arrow(c, ex, ey, ex + tx * 190 * q, ey + ty * 190 * q, GOLD, a, lw=8, head=26)
    if labels:
        _t(c, "30 KM EVERY SECOND", W * 0.78, H * 0.22, 50, (*GOLD, q))
        _b(c, "SIDEWAYS, AROUND THE SUN", W * 0.78, H * 0.29, 32, (*WHITE, q))
    if stage == 2:
        q2 = ease_out(prog(lt, 1.0, 1.8))
        _arrow(c, ex, ey, lerp(ex, cx, 0.35), lerp(ey, cy, 0.35), PINK, q2, lw=6)
        if labels:
            _t(c, "ALWAYS FALLING,", W * 0.78, H * 0.50, 48, (*PINK, q2))
            _t(c, "ALWAYS MISSING", W * 0.78, H * 0.58, 48, (*PINK, q2))


# ------------------------------------------------------------------ pk_energy
def pk_energy(c, lt, dur, key="week", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    base = H * 0.76
    for i, (nm, v, col) in enumerate((("TO MARS", 1, RED), ("TO THE SUN", 55, SUNC))):
        q0 = 0
        q = ease_out(prog(lt, 0.3 + 0.8 * i, 1.4 + 0.8 * i))
        x = W * (0.32 + 0.36 * i)
        hgt = (H * 0.50) * v / 55 * q
        _bar(c, x - 90, base - max(hgt, 6), 180, max(hgt, 6), col, 0.9 * a, r=16)
        if labels:
            _t(c, nm, x, base + 60, 44, (*col, a))
            if i == 1: _t(c, "55x THE ENERGY", x, base - hgt - 24, 50, (*GOLD, q))
    if labels:
        _b(c, "ENERGY NEEDED TO GET THERE (NASA)", W / 2, H * 0.08, 34, (*WHITE, a))


# ------------------------------------------------------------------ pk_venus
def pk_venus(c, lt, dur, key="week", labels=True, upto=7):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy = W * 0.40, H * 0.44
    _sunball(c, cx, cy, 34, a, lt)
    Rv = H * 0.34
    c.arc(cx, cy, Rv, 0, 2 * math.pi); c.set_source_rgba(*GOLD, 0.4 * a); c.set_line_width(2); c.stroke()
    vang = math.pi * 0.15
    c.arc(cx + Rv * math.cos(vang), cy + Rv * math.sin(vang), 16, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.88, 0.60, a); c.fill()
    n = int(clamp(prog(lt, 0.3, max(2.5, dur * 0.7))) * upto + 0.999) if upto else 0
    for k in range(n):
        rp = lerp(H * 0.20, 52, k / 6.0)                        # perihelion shrinks
        aa = (Rv + rp) / 2; e = (Rv - rp) / (Rv + rp); bb = aa * math.sqrt(1 - e * e)
        c.save(); c.translate(cx + (aa - rp) * math.cos(vang), cy + (aa - rp) * math.sin(vang)); c.rotate(vang)
        c.scale(aa, bb); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*CYAN, a * (0.25 + 0.75 * (k == n - 1))); c.set_line_width(3 if k == n - 1 else 2); c.stroke()
    if labels:
        _t(c, "VENUS FLYBYS: %d" % n, W * 0.80, H * 0.22, 56, (*GOLD, a))
        _b(c, "EACH ONE LETS PARKER", W * 0.80, H * 0.30, 32, (*WHITE, a))
        _b(c, "FALL CLOSER TO THE SUN", W * 0.80, H * 0.35, 32, (*WHITE, a))
        _b(c, "VENUS", cx + Rv * math.cos(vang) + 30, cy + Rv * math.sin(vang) + 10, 28, (1.0, 0.88, 0.60, a), align="l")


# ------------------------------------------------------------------ pk_perihelia
PERI = [(2018, 24.0), (2019, 24.0), (2020, 14.2), (2021, 8.5), (2024, 6.1)]


def pk_perihelia(c, lt, dur, key="week", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    base = H * 0.74
    for i, (yr, d) in enumerate(PERI):
        q = ease_out(prog(lt, 0.3 + 0.5 * i, 1.0 + 0.5 * i))
        x = W * (0.16 + 0.17 * i)
        hgt = H * 0.52 * d / 25.0 * q
        col = GOLD if i == len(PERI) - 1 else CYAN
        _bar(c, x - 70, base - hgt, 140, max(hgt, 4), col, 0.9 * a, r=14)
        if labels:
            _t(c, str(yr), x, base + 54, 40, (*WHITE, a))
            _t(c, ("%.1f" % d).rstrip("0").rstrip(".") if d < 10 else "%d" % round(d), x, base - hgt - 20, 44, (*col, q))
    if labels:
        _b(c, "CLOSEST DISTANCE TO THE SUN, MILLION KM", W / 2, H * 0.09, 34, (*WHITE, a))


# ------------------------------------------------------------------ pk_records
def pk_records(c, lt, dur, key="week", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    rows = (("HELIOS 2 (1976)", 252000, GREY), ("PARKER (2018)", 343000, CYAN), ("PARKER (2024)", 692000, GOLD))
    for i, (nm, v, col) in enumerate(rows):
        q = ease_out(prog(lt, 0.3 + 0.7 * i, 1.3 + 0.7 * i))
        y = H * 0.22 + i * H * 0.19
        _bar(c, W * 0.10, y, W * 0.72 * v / 692000 * q, 70, col, 0.9 * a, r=20)
        if labels:
            _t(c, nm, W * 0.10, y - 16, 40, (*col, a), align="l")
            _b(c, "~{:,} KM/H".format(int(round(v / 1000.0)) * 1000), W * 0.10 + W * 0.72 * v / 692000 * q + 20, y + 48, 32, (*WHITE, q), align="l")
    if labels:
        _b(c, "SPEED RECORDS FOR HUMAN-MADE OBJECTS", W / 2, H * 0.09, 34, (*WHITE, a))


# ------------------------------------------------------------------ pk_fall
def pk_fall(c, lt, dur, key="year", labels=True, stage=1):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    if stage == 0:
        x = W * 0.30
        for k in range(6):
            yk = H * 0.12 + (k / 5.0) ** 2 * H * 0.62
            c.arc(x, yk, 26, 0, 2 * math.pi); c.set_source_rgba(*GOLD, a * (0.15 + 0.1 * k)); c.fill()
        if labels: _b(c, "FASTER AND FASTER", x + 50, H * 0.74, 30, (*GOLD, a), align="l")
        f = (lt * 0.5) % 1.0
        yb = H * 0.12 + f * f * H * 0.62
        c.arc(x, yb, 30, 0, 2 * math.pi); c.set_source_rgba(*WHITE, a); c.fill()
        if labels:
            _t(c, "NOT FROM ROCKETS.", W * 0.66, H * 0.36, 56, (*WHITE, a))
            _t(c, "FROM FALLING.", W * 0.66, H * 0.46, 64, (*GOLD, ease_out(prog(lt, 0.8, 1.6))))
        return
    cx, cy = W * 0.30, H * 0.44
    _sunball(c, cx, cy, 34, a, lt)
    if stage in (1, 2):
        aa, bb = W * 0.30, H * 0.22
        ox = cx + aa - 60
        c.save(); c.translate(ox, cy); c.scale(aa, bb); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(*CYAN, 0.5 * a); c.set_line_width(3); c.stroke()
        # Kepler: E from mean anomaly
        M = (lt * 0.45) % (2 * math.pi); E = M
        e = (aa - 60) / aa
        for _ in range(8): E = E - (E - e * math.sin(E) - M) / (1 - e * math.cos(E))
        px, py = ox + aa * math.cos(E + math.pi), cy + bb * math.sin(E + math.pi)
        vel = math.sqrt(max(0.0, 2 / max(1e-3, math.hypot(px - cx, py - cy) / aa) - 1))
        _glow(c, px, py, 30 + 25 * vel, GOLD, 0.6 * a)
        _probe(c, px, py, 0.8, a, ang=math.atan2(cy - py, cx - px))
        if labels:
            _b(c, "SPEED", W * 0.80, H * 0.14, 30, (*WHITE, a))
            _rrect(c, W * 0.70, H * 0.17, W * 0.20, 34, 12); c.set_source_rgba(*WHITE, 0.6 * a); c.set_line_width(3); c.stroke()
            _bar(c, W * 0.70, H * 0.17, W * 0.20 * min(1, vel / 3.5), 34, GOLD, a, r=12)
            if stage == 2:
                _t(c, "FAST", cx - 70, cy + 10, 44, (*GOLD, a), align="r")
                _t(c, "SLOW", ox + aa + 10, cy + 10, 44, (*CYAN, a), align="l")
                _b(c, "(NEAR VENUS)", ox + aa + 10, cy + 56, 28, (*GREY, a), align="l")
    else:
        for i, (nm, r, sp, col) in enumerate((("MERCURY", 0.14, 1.0, GREY), ("EARTH", 0.26, 0.42, CYAN),
                                               ("MARS", 0.36, 0.22, RED))):
            R = H * r * 1.25
            c.arc(cx, cy, R, 0, 2 * math.pi); c.set_source_rgba(*col, 0.35 * a); c.set_line_width(2); c.stroke()
            an = lt * sp * 1.6 + i
            c.arc(cx + R * math.cos(an), cy + R * math.sin(an), 10 + 3 * i, 0, 2 * math.pi); c.set_source_rgba(*col, a); c.fill()
        if labels:
            rows = (("MERCURY", "47 KM/S", GREY), ("EARTH", "30 KM/S", CYAN), ("MARS", "24 KM/S", RED))
            for i, (nm, v, col) in enumerate(rows):
                _t(c, nm, W * 0.66, H * 0.26 + i * H * 0.11, 44, (*col, a), align="l")
                _t(c, v, W * 0.92, H * 0.26 + i * H * 0.11, 44, (*WHITE, a), align="r")
            _b(c, "CLOSER TO THE SUN = FASTER", W * 0.79, H * 0.62, 32, (*GOLD, a))


# ------------------------------------------------------------------ pk_heat
def pk_heat(c, lt, dur, key="k1000", labels=True, stage=0):
    _sky(c, lt, 1.0, top=(0.10, 0.04, 0.02), bot=(0.20, 0.08, 0.03))
    a = ease_out(prog(lt, 0.0, 0.5))
    _sunball(c, W * 0.08, H * 0.42, H * 0.42, a, lt)
    if stage == 0:
        for i, (nm, n, col) in enumerate((("ON EARTH", 1, CYAN), ("AT PARKER", 475, GOLD))):
            q = ease_out(prog(lt, 0.3 + 0.8 * i, 1.3 + 0.8 * i))
            y = H * 0.24 + i * H * 0.24
            _t(c, nm, W * 0.52, y, 44, (*col, q), align="l")
            _bar(c, W * 0.52, y + 20, W * 0.40 * (n / 475.0) * q + 8, 56, col, q, r=18)
            _t(c, "%dx" % n, W * 0.94, y, 44, (*WHITE, q), align="r")
        if labels: _b(c, "STRENGTH OF SUNLIGHT", W * 0.72, H * 0.12, 32, (*WHITE, a))
        return
    x, y = W * 0.62, H * 0.42
    c.save(); c.translate(x, y); c.scale(0.35, 1.0); c.arc(0, 0, H * 0.26, 0, 2 * math.pi); c.restore()
    g = cairo.LinearGradient(x - 60, 0, x + 60, 0)
    hot = ease(prog(lt, 0.3, 1.6))
    g.add_color_stop_rgba(0, 1.0, lerp(0.95, 0.55, hot), lerp(0.9, 0.2, hot), a); g.add_color_stop_rgba(1, 0.75, 0.75, 0.78, a)
    c.set_source(g); c.fill()
    if labels:
        T = int(round(1370 * hot / 10.0)) * 10
        _t(c, "{:,} °C".format(T), W * 0.84, H * 0.36, 80, (*HOT, a))
        _b(c, "FRONT OF THE SHIELD", W * 0.84, H * 0.44, 32, (*WHITE, a))


# ------------------------------------------------------------------ pk_shield
def pk_shield(c, lt, dur, key="k1000", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    if stage in (0, 1):
        x0, x1, y0, y1 = W * 0.34, W * 0.52, H * 0.14, H * 0.76
        _sunball(c, -W * 0.05, H * 0.45, H * 0.30, a, lt)
        c.rectangle(x0 - 14, y0, 14, y1 - y0); c.set_source_rgba(0.98, 0.98, 0.96, a); c.fill()          # white coat
        for xx in (x0, x1 - 16): c.rectangle(xx, y0, 16, y1 - y0); c.set_source_rgba(0.22, 0.22, 0.26, a); c.fill()
        c.rectangle(x0 + 16, y0, x1 - x0 - 32, y1 - y0); c.set_source_rgba(0.12, 0.12, 0.14, a); c.fill()
        rng = random.Random(3)
        hole = ease_out(prog(lt, 0.4, 1.4)) if stage == 1 else 0.35
        for _ in range(220):
            px = rng.uniform(x0 + 22, x1 - 22); py = rng.uniform(y0 + 6, y1 - 6)
            c.arc(px, py, rng.uniform(3, 9) * (0.6 + 0.8 * hole), 0, 2 * math.pi); c.set_source_rgba(0.35, 0.38, 0.45, a * (0.4 + 0.5 * hole)); c.fill()
        if labels:
            q = ease_out(prog(lt, 0.6, 1.4))
            for i, (nm, yy, col) in enumerate((("WHITE CERAMIC COAT", H * 0.18, WHITE), ("CARBON SHEETS", H * 0.30, GREY),
                                               ("CARBON FOAM", H * 0.42, LILAC))):
                _arrow(c, W * 0.68, yy - 10, (x0 - 7) if i == 0 else (x1 - 8 if i == 1 else (x0 + x1) / 2 + 40), yy - 10, col, q * 0.8, lw=4, head=16)
                _t(c, nm, W * 0.70, yy, 40, (*col, q), align="l")
            _t(c, "~11 CM THICK", (x0 + x1) / 2, H * 0.84, 46, (*GOLD, a))
            if stage == 1:
                q2 = ease_out(prog(lt, 1.0, 1.8))
                _t(c, "THE FOAM: ~97% AIR", W * 0.78, H * 0.62, 60, (*GOLD, q2))
        return
    # stage 2: the probe in the shield's shadow
    _sunball(c, W * 0.02, H * 0.42, H * 0.30, a, lt)
    sx = W * 0.40
    c.move_to(sx, H * 0.16); c.line_to(W, H * 0.06); c.line_to(W, H * 0.78); c.line_to(sx, H * 0.68); c.close_path()
    c.set_source_rgba(0.02, 0.03, 0.08, 0.6 * a); c.fill()
    c.save(); c.translate(sx, H * 0.42); c.scale(0.25, 1.0); c.arc(0, 0, H * 0.26, 0, 2 * math.pi); c.restore()
    c.set_source_rgba(0.97, 0.96, 0.92, a); c.fill()
    c.set_source_rgba(0.55, 0.58, 0.66, a); c.rectangle(sx + 50, H * 0.34, 200, H * 0.16); c.fill()
    c.set_source_rgba(0.30, 0.45, 0.80, a)
    c.rectangle(sx + 120, H * 0.20, 90, H * 0.12); c.fill(); c.rectangle(sx + 120, H * 0.52, 90, H * 0.12); c.fill()
    if labels:
        _t(c, "~30 °C", sx + 150, H * 0.44, 48, (*CYAN, a))
        _b(c, "INSTRUMENTS, IN THE SHADOW", sx + 150, H * 0.73, 30, (*WHITE, a))
        q = ease_out(prog(lt, 1.2, 2.0))
        _arrow(c, W * 0.66, H * 0.26, sx + 220, H * 0.26, BLUE, q * 0.8, lw=4, head=16)
        _t(c, "SOLAR PANELS", W * 0.68, H * 0.25, 40, (*BLUE, q), align="l")
        _b(c, "COOLED BY ~4 LITRES OF WATER", W * 0.68, H * 0.31, 30, (*WHITE, q), align="l")


# ------------------------------------------------------------------ pk_shadow
def pk_shadow(c, lt, dur, key="k1000", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    _earth(c, W * 0.88, H * 0.36, 40, a)
    _sunball(c, W * 0.06, H * 0.42, H * 0.18, a, lt)
    px, py = W * 0.42, H * 0.42
    wob = 0.25 * math.sin(lt * 1.4) * (1 - ease(prog(lt, dur * 0.4, dur * 0.7)))
    _probe(c, px, py, 1.8, a, ang=math.pi + wob)
    f = (lt * 0.25) % 1.0
    x = lerp(W * 0.86, px + 80, f)
    for k in range(3):
        c.arc(x + k * 26, H * 0.38, 18 + 10 * k, math.pi * 0.7, math.pi * 1.3); c.set_source_rgba(*CYAN, a * 0.7); c.set_line_width(4); c.stroke()
    if labels:
        _t(c, "~8 MINUTES", W * 0.66, H * 0.24, 54, (*CYAN, a))
        _b(c, "FOR A RADIO SIGNAL FROM EARTH", W * 0.66, H * 0.30, 30, (*WHITE, a))
        q = ease_out(prog(lt, dur * 0.4, dur * 0.4 + 0.8))
        _t(c, "IT STEERS ITSELF", W * 0.42, H * 0.70, 56, (*GOLD, q))


# ------------------------------------------------------------------ pk_corona
def pk_corona(c, lt, dur, key="million", labels=True, stage=0):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    cx, cy, R = W * 0.04, H * 0.44, H * 0.34
    rng = random.Random(11)
    for k in range(60):
        an = rng.uniform(-1.2, 1.2); L = rng.uniform(1.4, 2.6) * R
        g = cairo.LinearGradient(cx + R * math.cos(an), cy + R * math.sin(an), cx + L * math.cos(an), cy + L * math.sin(an))
        g.add_color_stop_rgba(0, 1.0, 0.85, 0.6, 0.30 * a); g.add_color_stop_rgba(1, 1.0, 0.85, 0.6, 0)
        c.move_to(cx + R * math.cos(an), cy + R * math.sin(an)); c.line_to(cx + L * math.cos(an + 0.03 * math.sin(lt + k)), cy + L * math.sin(an))
        c.set_source(g); c.set_line_width(rng.uniform(2, 6)); c.stroke()
    _sunball(c, cx, cy, R, a, lt)
    if labels:
        _t(c, "SURFACE", cx + R + 20, cy + 120, 36, (*SUNC, a), align="l")
        _t(c, "~5,500 °C", cx + R + 20, cy + 170, 44, (*WHITE, a), align="l")
        _t(c, "CORONA", W * 0.56, H * 0.14, 44, (1.0, 0.85, 0.6, a))
    if stage >= 1:
        q = ease_out(prog(lt, 0.4, 1.2)) if stage == 1 else 1.0
        if labels: _t(c, "1,000,000+ °C", W * 0.56, H * 0.22, 66, (*HOT, a * q))
    if stage == 2:
        f = ease(prog(lt, 0.4, max(2.2, dur * 0.6)))
        xx = lerp(W * 0.95, cx + R * 1.8, f) if f < 1 else cx + R * 1.8
        _probe(c, xx, H * 0.62, 1.1, a, ang=math.pi)
        if labels: _chip(c, "APRIL 28, 2021: FIRST PASS THROUGH THE CORONA", W * 0.58, H * 0.80, GOLD, ease_out(prog(lt, 1.0, 1.8)), size=36)
    if stage == 3:
        rb = R * 2.0
        c.save(); c.set_dash([14, 12]); c.arc(cx, cy, rb, -1.1, 1.1); c.set_source_rgba(*CYAN, a); c.set_line_width(4); c.stroke(); c.restore()
        _probe(c, cx + rb * 0.92, cy + rb * 0.35, 1.0, a, ang=math.pi)
        if labels:
            _t(c, "THE INVISIBLE BOUNDARY", W * 0.68, H * 0.62, 44, (*CYAN, a))
            _b(c, "~13 MILLION KM ABOVE THE SUN", W * 0.68, H * 0.68, 32, (*WHITE, a))


# ------------------------------------------------------------------ pk_switch
def pk_switch(c, lt, dur, key="million", labels=True):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    _sunball(c, -W * 0.02, H * 0.44, H * 0.22, a, lt)
    for row in range(3):
        y0 = H * (0.24 + 0.17 * row)
        c.move_to(W * 0.18, y0)
        N = 200
        for i in range(N + 1):
            u = i / N; x = lerp(W * 0.18, W * 0.96, u)
            ph = u - 0.12 * lt - row * 0.3
            k = math.exp(-((ph % 0.5) - 0.25) ** 2 / 0.002)
            c.line_to(x - 60 * k * math.sin(math.pi * k), y0 - 70 * k * math.sin(2 * math.pi * k * 0.5))
        c.set_source_rgba(*(CYAN, LILAC, PINK)[row], 0.9 * a); c.set_line_width(5); c.stroke()
    if labels:
        _t(c, "SWITCHBACKS", W * 0.58, H * 0.12, 62, (*GOLD, a))
        _b(c, "S-SHAPED KINKS IN THE SOLAR WIND'S MAGNETIC FIELD", W * 0.58, H * 0.80, 32, (*WHITE, a))


# ------------------------------------------------------------------ pk_parker
EVENTS = [("1958", "PREDICTS THE SOLAR WIND", GOLD), ("1962", "MARINER 2 MEASURES IT", CYAN),
          ("2017", "A PROBE GETS HIS NAME", LILAC), ("2018", "HE WATCHES IT LAUNCH, AGED 91", GREEN)]


def pk_parker(c, lt, dur, key="payoff", labels=True, upto=4):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    n = {1: 1, 2: 2, 3: 4}.get(upto, 4); first_new = {1: 0, 2: 1, 3: 2}.get(upto, 4)
    _t(c, "EUGENE PARKER (1927-2022)", W / 2, H * 0.12, 50, (*WHITE, a))
    for i, (yr, txt, col) in enumerate(EVENTS[:n]):
        d = 0.6 * (i - first_new)
        qi = a if i < first_new else a * ease_out(prog(lt, 0.3 + d, 1.1 + d))
        y = H * 0.24 + i * H * 0.14
        c.arc(W * 0.16, y - 14, 14, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, yr, W * 0.20, y, 54, (*col, qi), align="l")
        _t(c, txt, W * 0.34, y, 44, (*WHITE, qi), align="l")
    if upto == 2 and labels:
        q = ease_out(prog(lt, 1.6, 2.4))
        _chip(c, "HE WAS RIGHT", W * 0.72, H * 0.80, GREEN, q, size=44)


# ------------------------------------------------------------------ pk_recap
RECAP = [("FASTEST THING EVER BUILT: 192 KM/S", GOLD), ("THE SPEED COMES FROM FALLING", CYAN),
         ("11 CM OF SHIELD, MOSTLY AIR", LILAC), ("FIRST THROUGH THE SUN'S ATMOSPHERE", PINK)]


def pk_recap(c, lt, dur, key="payoff", labels=True, upto=4):
    _sky(c, lt, 1.0)
    a = ease_out(prog(lt, 0.0, 0.5))
    for i, (txt, col) in enumerate(RECAP[:upto]):
        qi = a if i < upto - 2 else a * ease_out(prog(lt, 0.3 + 0.8 * (i - max(0, upto - 2)), 0.9 + 0.8 * (i - max(0, upto - 2))))
        y = H * 0.16 + i * H * 0.15
        _rrect(c, W * 0.08, y - 50, W * 0.84, 92, 24); c.set_source_rgba(*col, 0.16 * qi); c.fill()
        c.arc(W * 0.08 + 60, y - 4, 26, 0, 2 * math.pi); c.set_source_rgba(*col, qi); c.fill()
        _t(c, str(i + 1), W * 0.08 + 60, y + 12, 36, (0.05, 0.06, 0.12, qi))
        _t(c, txt, W * 0.08 + 120, y + 14, 42, (*WHITE, qi), align="l")


VIZ = {"pk_speedo": pk_speedo, "pk_usa": pk_usa, "pk_race": pk_race, "pk_trips": pk_trips, "pk_track": pk_track,
       "pk_orbit": pk_orbit, "pk_energy": pk_energy, "pk_venus": pk_venus, "pk_perihelia": pk_perihelia,
       "pk_records": pk_records, "pk_fall": pk_fall, "pk_heat": pk_heat, "pk_shield": pk_shield,
       "pk_shadow": pk_shadow, "pk_corona": pk_corona, "pk_switch": pk_switch, "pk_parker": pk_parker,
       "pk_recap": pk_recap}
