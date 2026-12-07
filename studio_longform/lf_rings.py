"""Ring-world visuals for "What If Earth Had Rings Like Saturn?" (WL long-form), drawn in cairo.

The ring has Saturn's proportions scaled to Earth (radii in Earth radii, from Saturn's main rings in
Saturn radii): C ring 1.24-1.53, B ring 1.53-1.95, Cassini division 1.95-2.03, A ring 2.03-2.27
(Encke gap ~2.21). Earth radius R = 6,371 km, so the ring spans ~1,500 km to ~8,100 km altitude.

  ringearth  - real NASA Earth footage with the ring drawn around it (oblique view), optional orbits
  ringsky    - the ring seen from the ground at a given latitude, with real geometry (rectilinear
               camera looking toward the equator), sunlight, Earth's shadow on the ring and the
               horizon. Drawn either over a real landscape photo (over=...) or on a drawn sky.
  ringshadow - side view at the December solstice: sunlight, the tilted ring, its shadow on the
               winter hemisphere (computed: ~6 deg N to ~41 deg N at noon)
  roche      - a moon spirals inside the Roche limit, is stretched by tides and spreads into a ring
  craterbelt - a globe with the band within 30 deg of the equator and 21 craters appearing in it
"""
import math, random, cairo
import numpy as np
from lf_core import W, H, clamp, prog, ease, ease_out, lerp
import lf_scenes as sc

BANDS = [  # (r0, r1, optical opacity) in Earth radii
    (1.24, 1.53, 0.28),   # C ring: faint
    (1.53, 1.95, 0.92),   # B ring: bright, nearly opaque
    (1.95, 2.03, 0.07),   # Cassini division
    (2.03, 2.21, 0.62),   # A ring (inner)
    (2.215, 2.27, 0.55),  # A ring (outer, past the Encke gap)
]
R_IN, R_OUT = 1.24, 2.27
LIT = (0.88, 0.86, 0.81)          # rock and dust in sunlight: Moon grey, slightly warm
DARK = (0.03, 0.04, 0.07)
GOLD = (1.0, 0.86, 0.45)
TEAL = (0.45, 0.88, 0.90)


def _smooth(a, b, x):
    t = clamp((x - a) / (b - a), 0.0, 1.0)
    return t * t * (3 - 2 * t)


def _stars(c, seed=1, n=260, a=1.0, ymax=H):
    rng = random.Random(seed)
    for _ in range(n):
        x, y = rng.uniform(0, W), rng.uniform(0, ymax)
        r = rng.choice((0.8, 1.0, 1.2, 1.6, 2.2))
        c.arc(x, y, r, 0, 2 * math.pi); c.set_source_rgba(1, 1, 1, a * rng.uniform(0.25, 0.9)); c.fill()


# ------------------------------------------------------------------ ringearth
def _ellipse_band(c, cx, cy, r0, r1, sinv, th0, th1, n=180):
    """Elliptical annulus segment (camera elevation v above the ring plane: y scaled by sin v)."""
    ths = np.linspace(th0, th1, n)
    c.move_to(cx + r1 * math.cos(ths[0]), cy + r1 * sinv * math.sin(ths[0]))
    for t in ths[1:]:
        c.line_to(cx + r1 * math.cos(t), cy + r1 * sinv * math.sin(t))
    for t in ths[::-1]:
        c.line_to(cx + r0 * math.cos(t), cy + r0 * sinv * math.sin(t))
    c.close_path()


def _ring_layers(c, cx, cy, Re, sinv, th0, th1, a=1.0):
    rng = random.Random(5)
    for r0, r1, op in BANDS:
        c.set_source_rgba(*LIT, op * 0.85 * a)
        _ellipse_band(c, cx, cy, r0 * Re, r1 * Re, sinv, th0, th1); c.fill()
        # ringlets: thin concentric bands of varying density, the look of Saturn's rings
        k = int((r1 - r0) * 60)
        for i in range(k):
            q0 = r0 + (r1 - r0) * i / k; q1 = q0 + (r1 - r0) / k * 0.6
            s = rng.uniform(-0.35, 0.25) * op
            col = LIT if s > 0 else DARK
            c.set_source_rgba(*col, abs(s) * a)
            _ellipse_band(c, cx, cy, q0 * Re, q1 * Re, sinv, th0, th1, n=90); c.fill()


def ringearth(c, lt, dur, key="cold", labels=True, elev=9.0, orbits=False, grow=False, scale=0.42,
              clip="clip:earth_spin@20"):
    import lf_media as med
    c.set_source_rgb(0, 0, 0); c.paint()
    _stars(c, seed=9, n=320, a=0.8)
    p = ease(clamp(lt / max(dur, 0.01), 0.0, 1.0))
    z = 1.0 + 0.05 * p                                # draw_clip's own slow push-in
    k = scale
    c.save(); c.translate(W / 2, H / 2); c.scale(k, k); c.translate(-W / 2, -H / 2)
    c.rectangle(0, 0, W, H); c.clip()
    if med.has(clip):
        med.draw_clip(c, clip, lt, dur, seed=3)
    else:
        sc.earth(c, W / 2, H / 2, 476, lt)
    c.restore()
    Re = 476.0 * k * z
    cx, cy = W / 2, H / 2
    sinv = math.sin(math.radians(elev))
    sweep = ease(prog(lt, 0.3, 2.6)) if grow else 1.0
    a = ease_out(prog(lt, 0.0, 0.8)) if grow else 1.0
    if sweep <= 0.001:
        return
    # back half (upper, behind the planet): everything outside the disc only
    c.save()
    c.rectangle(0, 0, W, H); c.arc(cx, cy, Re * 0.995, 0, 2 * math.pi); c.set_fill_rule(cairo.FILL_RULE_EVEN_ODD); c.clip()
    # grows from the left-hand side, sweeping both ways round the planet
    _ring_layers(c, cx, cy, Re, sinv, math.pi, math.pi * (1 + sweep), a)
    c.restore()
    # front half (lower, in front of the planet)
    _ring_layers(c, cx, cy, Re, sinv, math.pi * (1 - sweep), math.pi, a)
    if orbits:
        f = ease_out(prog(lt, 0.8, 1.8))
        c.set_line_width(3)
        for rr, col, lab, side in ((1.065, TEAL, "SPACE STATION · 400 km", -1), (4.17, TEAL, "GPS · 20,000 km", 1)):
            c.set_source_rgba(*col, 0.95 * f)
            if side < 0:
                c.set_line_width(5)                          # just above the planet: front half only
                c.new_sub_path(); c.save(); c.translate(cx, cy); c.scale(rr * Re, rr * Re * sinv + 0.001)
                c.arc(0, 0, 1, 0, math.pi); c.restore(); c.stroke(); c.set_line_width(3)
            else:
                c.set_dash([10, 10])
                c.new_sub_path(); c.save(); c.translate(cx, cy); c.scale(rr * Re, rr * Re * sinv + 0.001)
                c.arc(0, 0, 1, 0, 2 * math.pi); c.restore(); c.stroke(); c.set_dash([])
            if labels:
                if side < 0:
                    sc.text(c, lab, cx, cy + Re + 70, 34, sc.HEAD, (*col, f), align="c")
                else:
                    sc.text(c, lab, cx + rr * Re * 0.70, cy - rr * Re * sinv - 26, 34, sc.HEAD, (*col, f), align="c")
        if labels:
            g = ease_out(prog(lt, 1.6, 2.4))
            sc.text(c, "RING", cx - R_OUT * Re - 30, cy + 2, 38, sc.HEAD, (*GOLD, g), align="r")
            sc.text(c, "1,500 to 8,000 km up", cx - R_OUT * Re - 30, cy + 44, 30, sc.BODY, (*sc.INK, g), align="r")


# ------------------------------------------------------------------ ringsky
def _sun_dir(tod, decl):
    h = math.radians(15.0 * (tod - 12.0)); d = math.radians(decl)
    return np.array([math.cos(d) * math.cos(h), -math.cos(d) * math.sin(h), math.sin(d)])


def _frame(lat, hy, hfov, pitch, proj):
    phi = math.radians(lat if abs(lat) > 1e-3 else 1e-3)
    s = -1.0 if lat >= 0 else 1.0                     # face south in the north, north in the south
    O = np.array([math.cos(phi), 0.0, math.sin(phi)])
    e = np.array([0.0, 1.0, 0.0]); nn = np.array([-math.sin(phi), 0.0, math.cos(phi)]); u = O.copy()
    if proj == "pano":
        ppd = W / hfov
        return dict(O=O, u=u, fwdh=s * nn, right=s * e, proj=proj, ppd=ppd, hy=hy * H)
    F = (W / 2) / math.tan(math.radians(hfov / 2))
    p = math.atan((hy * H - H / 2) / F) if pitch is None else math.radians(pitch)
    fwd = math.cos(p) * s * nn + math.sin(p) * u
    cup = math.cos(p) * u - math.sin(p) * s * nn
    return dict(O=O, u=u, fwd=fwd, right=s * e, cup=cup, proj=proj, F=F, ppd=F * math.pi / 180,
                hy=H / 2 + F * math.tan(p))


def _project(fr, X):
    """X (...,3) ECEF points (Earth radii) -> screen x, y, altitude deg, visible mask."""
    V = X - fr["O"]
    nrm = np.linalg.norm(V, axis=-1)
    alt = np.degrees(np.arcsin(np.clip((V @ fr["u"]) / nrm, -1, 1)))
    if fr["proj"] == "pano":
        az = np.degrees(np.arctan2(V @ fr["right"], V @ fr["fwdh"]))
        x = W / 2 + az * fr["ppd"]; y = fr["hy"] - alt * fr["ppd"]
        ok = np.abs(az) < 120
    else:
        vf = V @ fr["fwd"]; ok = vf > 0.02; vf = np.where(ok, vf, 1)
        x = W / 2 + fr["F"] * (V @ fr["right"]) / vf; y = H / 2 - fr["F"] * (V @ fr["cup"]) / vf
        ok = ok & (np.abs(x) < 2e4) & (np.abs(y) < 2e4)
    return x, y, alt, ok


def ring_runs(lat, tod=18.5, decl=15.0, hy=0.70, hfov=160.0, pitch=None, proj="pano", n=720, ringlets=True):
    """The ring as seen from latitude `lat` (deg) looking toward the equator. Returns
    (list of (opacity, lit 0..1, polygon pts), horizon y px, pixels per degree, sun altitude deg)."""
    fr = _frame(lat, hy, hfov, pitch, proj)
    sun = _sun_dir(tod, decl)
    sun_alt = math.degrees(math.asin(float(sun @ fr["u"])))
    lam = np.linspace(-math.pi, math.pi, n + 1)
    ring_dir = np.stack([np.cos(lam), np.sin(lam), np.zeros_like(lam)], -1)
    ps = ring_dir @ sun                                               # Earth's shadow test per longitude
    perp_unit = np.linalg.norm(ring_dir - ps[:, None] * sun[None, :], axis=-1)
    face = 1.0 if (decl >= 0) == (lat >= 0) else 0.35                 # sunlit face or the back of the ring?
    light = (0.12 + 0.88 * min(1.0, abs(math.sin(math.radians(decl))) / 0.40)) * face
    rng = random.Random(5)
    sub = []
    for r0, r1, op in BANDS:
        sub.append((r0, r1, op))
        if ringlets:
            k = max(2, int((r1 - r0) * 40))
            for i in range(k):
                q0 = r0 + (r1 - r0) * i / k; q1 = q0 + (r1 - r0) / k * 0.55
                sub.append((q0, q1, rng.uniform(-0.30, 0.22) * op))
    out = []
    for r0, r1, op in sub:
        rm = 0.5 * (r0 + r1)
        lit = np.where((ps < 0) & (perp_unit * rm < 1.0), 0.0, 1.0)
        x0, y0, a0, k0 = _project(fr, r0 * ring_dir); x1, y1, a1, k1 = _project(fr, r1 * ring_dir)
        vis = k0 & k1 & ((a0 > -3) | (a1 > -3))
        i = 0
        while i < n:
            if not vis[i]:
                i += 1; continue
            j = i
            while j + 1 <= n and vis[j + 1] and lit[j + 1] == lit[i]:
                j += 1
            if j > i:
                pts = [(x1[m], y1[m]) for m in range(i, j + 1)] + [(x0[m], y0[m]) for m in range(j, i - 1, -1)]
                out.append((op, float(lit[i]) * light, pts))
            i = j if j > i else i + 1
    return out, fr["hy"], fr["ppd"], sun_alt


def _sky(c, sun_alt, hy_px):
    if sun_alt > 0:
        top, bot = (0.25, 0.48, 0.80), (0.70, 0.82, 0.95)
    elif sun_alt > -12:
        t = -sun_alt / 12
        top = (lerp(0.20, 0.03, t), lerp(0.28, 0.05, t), lerp(0.55, 0.16, t))
        bot = (lerp(0.98, 0.35, t), lerp(0.62, 0.20, t), lerp(0.40, 0.30, t))
    else:
        top, bot = (0.01, 0.02, 0.06), (0.05, 0.07, 0.15)
    g = cairo.LinearGradient(0, 0, 0, hy_px)
    g.add_color_stop_rgb(0, *top); g.add_color_stop_rgb(1, *bot)
    c.set_source(g); c.rectangle(0, 0, W, H); c.fill()
    if sun_alt < -6:
        _stars(c, seed=4, n=420, a=clamp((-sun_alt - 6) / 8, 0, 1), ymax=hy_px)


def _ground(c, hy_px, sun_alt):
    rng = random.Random(8)
    c.move_to(0, H); c.line_to(0, hy_px)
    x = 0
    while x < W:
        x += rng.uniform(40, 120)
        c.line_to(x, hy_px - rng.uniform(0, 26))
    c.line_to(W, hy_px); c.line_to(W, H); c.close_path()
    k = 0.10 if sun_alt > 0 else 0.03
    c.set_source_rgb(k * 0.8, k * 0.9, k * 1.1); c.fill()


def ringsky(c, lt, dur, key="week", labels=True, lat=30.0, tod=18.6, tod_rate=0.0, decl=15.0, hy=0.72,
            hfov=160.0, pitch=None, proj="pano", photo=False, fade_in=1.2, cam=None, glow=True):
    """The ring from the ground. photo=True: drawn over the beat's photo (only above its horizon)."""
    t = tod + tod_rate * lt
    runs, hy_px, ppd, sun_alt = ring_runs(lat, t, decl, hy, hfov, pitch, proj)
    if not photo:
        _sky(c, sun_alt, hy_px)
    a_all = ease_out(prog(lt, 0.0, fade_in))
    day = sun_alt > 0
    c.save()
    if cam is not None:                                  # follow the photo's camera move
        z, dx, dy = cam
        c.translate((1 - z) * W / 2 + dx, (1 - z) * H / 2 + dy); c.scale(z, z)
    c.push_group()
    for op, lit, pts in runs:
        if op >= 0:
            if lit > 0.02:
                c.set_source_rgba(*LIT, min(1.0, op * (0.45 if day else 0.95) * lit))
            else:
                c.set_source_rgba(*DARK, op * 0.6)
        else:                                            # ringlet gaps: thin darker lanes
            c.set_source_rgba(*DARK, -op * (0.5 if lit > 0.02 else 0.2))
        c.move_to(*pts[0])
        for q in pts[1:]:
            c.line_to(*q)
        c.close_path(); c.fill()
    ring = c.pop_group()
    # sky only, fading out into the haze over the last few degrees above the horizon
    m = cairo.LinearGradient(0, hy_px, 0, hy_px - 7 * ppd)
    m.add_color_stop_rgba(0, 0, 0, 0, 0); m.add_color_stop_rgba(1, 0, 0, 0, a_all)
    if glow and not day:                                 # soft light bloom around the lit ring
        c.save(); c.set_source(ring); c.mask(m); c.restore()
    c.set_source(ring); c.mask(m)
    c.restore()
    if not photo:
        _ground(c, hy_px, sun_alt)


# ------------------------------------------------------------------ ringshadow
def ringshadow(c, lt, dur, key="year", labels=True, decl=-23.44):
    """Side view at a solstice (Sun on the left). The ring lies in the equatorial plane, tipped by the
    axial tilt, so its sunward half shades a band of the winter hemisphere. The band is computed by
    tracing sunlight past the ring onto the sphere (about 6-41 deg at the December solstice, at noon)."""
    c.set_source_rgb(0.02, 0.03, 0.07); c.paint()
    _stars(c, seed=2, n=200, a=0.6)
    cx, cy, R = W * 0.60, H * 0.53, 235.0
    tilt = math.radians(-decl)                         # north pole tipped away from the Sun (left)
    n_ax = np.array([math.sin(tilt), math.cos(tilt)])  # screen coords with y up
    e_ax = np.array([math.cos(tilt), -math.sin(tilt)])

    def S(v):
        return cx + v[0] * R, cy - v[1] * R
    a0 = ease_out(prog(lt, 0.0, 0.8))
    # shadow band latitudes (noon): trace rays from the sunward ring onto the sphere
    lats = []
    for rr in (R_IN, R_OUT):
        P = -rr * e_ax; y = P[1]
        if abs(y) < 1:
            Hh = np.array([-math.sqrt(1 - y * y), y]); lats.append(math.degrees(math.asin(float(Hh @ n_ax))))
    la, lb = (lats + [0, 0])[:2]
    # sunlight: rays stop at the ring or at the planet
    f = ease(prog(lt, 0.2, 1.6))
    for k in range(13):
        yu = -1.15 + k * 2.3 / 12                       # height in Earth radii (y up)
        x_end = -math.sqrt(1 - yu * yu) if abs(yu) < 1 else 3.0
        rr = yu / (-e_ax[1]) if e_ax[1] != 0 else 99   # where this ray meets the sunward ring
        if R_IN <= rr <= R_OUT:
            x_end = -rr * e_ax[0]
        if x_end > 2.9:
            x_end = 2.9
        x0 = (40 - cx) / R
        xe = x0 + (x_end - x0) * f
        c.set_source_rgba(1.0, 0.85, 0.45, 0.45 * f); c.set_line_width(3)
        c.move_to(*S(np.array([x0, yu]))); c.line_to(*S(np.array([xe, yu]))); c.stroke()
    if labels:
        sc.text(c, "SUNLIGHT", 60, cy - R * 1.30, 40, sc.HEAD, (*GOLD, f))
    # Earth: day side (left) lit, night side (right) dark
    g = cairo.LinearGradient(cx - R, 0, cx + R, 0)
    g.add_color_stop_rgb(0, 0.22, 0.48, 0.80); g.add_color_stop_rgb(0.46, 0.13, 0.32, 0.58)
    g.add_color_stop_rgb(0.54, 0.03, 0.05, 0.10); g.add_color_stop_rgb(1, 0.02, 0.03, 0.06)
    c.set_source(g); c.arc(cx, cy, R, 0, 2 * math.pi); c.fill()
    # shadow: the strip between the two latitude circles on the day side, plus the shaded air gap
    g2 = ease(prog(lt, 1.6, 2.8))
    if g2 > 0 and lats:
        c.save(); c.arc(cx, cy, R, 0, 2 * math.pi); c.clip()
        c.rectangle(0, 0, cx, H); c.clip()
        sa, sb = math.sin(math.radians(la)), math.sin(math.radians(lb))
        q = [S(sa * n_ax - 2 * e_ax), S(sa * n_ax + 2 * e_ax), S(sb * n_ax + 2 * e_ax), S(sb * n_ax - 2 * e_ax)]
        c.move_to(*q[0]); [c.line_to(*p) for p in q[1:]]; c.close_path()
        c.set_source_rgba(0.0, 0.0, 0.02, 0.62 * g2); c.fill()
        c.restore()
        P0, P1 = -R_IN * e_ax, -R_OUT * e_ax
        H0 = np.array([-math.sqrt(1 - P0[1] ** 2), P0[1]]); H1 = np.array([-math.sqrt(1 - P1[1] ** 2), P1[1]])
        c.move_to(*S(P0)); c.line_to(*S(H0))
        for th in np.linspace(math.atan2(H0[1], H0[0]), math.atan2(H1[1], H1[0]), 24):
            c.line_to(*S(np.array([math.cos(th), math.sin(th)])))
        c.line_to(*S(P1)); c.close_path()
        c.set_source_rgba(0.0, 0.0, 0.02, 0.45 * g2); c.fill()
    # axis
    c.set_source_rgba(1, 1, 1, 0.55 * a0); c.set_line_width(3); c.set_dash([8, 8])
    p1, p2 = S(-1.3 * n_ax), S(1.3 * n_ax); c.move_to(*p1); c.line_to(*p2); c.stroke(); c.set_dash([])
    # the ring, edge-on, both sides
    for side in (-1, 1):
        for r0, r1, op in BANDS:
            q0, q1 = S(side * r0 * e_ax), S(side * r1 * e_ax)
            c.set_source_rgba(*LIT, 0.35 + 0.6 * op); c.set_line_width(12); c.set_line_cap(cairo.LINE_CAP_BUTT)
            c.move_to(*q0); c.line_to(*q1); c.stroke()
    if labels:
        h = ease_out(prog(lt, 0.6, 1.4))
        nx, ny = S(1.36 * n_ax); sx, sy = S(-1.36 * n_ax)
        sc.text(c, "NORTH: WINTER", nx + 20, ny, 38, sc.HEAD, (*sc.INK, h))
        sc.text(c, "SOUTH: SUMMER", sx + 20, sy + 30, 38, sc.HEAD, (*sc.SUB, h))
        rx, ry = S(R_OUT * e_ax)
        sc.text(c, "RING", rx + 20, ry + 40, 38, sc.HEAD, (*sc.INK, h))
        if g2 > 0:
            ex, ey = S(-R_OUT * e_ax)
            sc.text(c, "THE RING'S SHADOW", ex - 10, ey - 70, 42, sc.HEAD, (*GOLD, g2), align="c")
            sc.text(c, f"about {round(la)}° N to {round(lb)}° N", ex - 10, ey - 24, 34, sc.BODY, (*sc.INK, g2), align="c")


# ------------------------------------------------------------------ roche
def roche(c, lt, dur, key="hour", labels=True):
    c.set_source_rgb(0.02, 0.03, 0.07); c.paint()
    _stars(c, seed=6, n=220, a=0.6)
    px, py, Rp = W * 0.40, H * 0.50, 120.0
    RL = 2.6 * Rp                                         # Roche limit (drawn scale)
    g = cairo.RadialGradient(px - 40, py - 40, 10, px, py, Rp)
    g.add_color_stop_rgb(0, 0.22, 0.48, 0.78); g.add_color_stop_rgb(1, 0.04, 0.10, 0.22)
    c.set_source(g); c.arc(px, py, Rp, 0, 2 * math.pi); c.fill()
    c.set_source_rgba(*GOLD, 0.85); c.set_line_width(4); c.set_dash([14, 12])
    c.new_sub_path(); c.arc(px, py, RL, 0, 2 * math.pi); c.stroke(); c.set_dash([])
    if labels:
        sc.text(c, "ROCHE LIMIT", px, py - RL - 26, 40, sc.HEAD, (*GOLD, 0.95), align="c")
    T1 = min(3.2, dur * 0.40)                             # spiral in
    T2 = T1 + min(1.4, dur * 0.18)                        # stretched by tides
    rng = random.Random(3)
    if lt < T2:
        q = clamp(lt / T1, 0, 1)
        rad = lerp(RL * 1.75, RL * 0.88, ease(q))
        ang = lerp(-0.25, 1.9, q) * math.pi + (lt - T1) * 0.9 * (lt > T1)
        mx, my = px + rad * math.cos(ang), py + rad * math.sin(ang)
        st = ease(clamp((lt - T1) / (T2 - T1), 0, 1))
        c.save(); c.translate(mx, my); c.rotate(ang); c.scale(1 + 1.3 * st, max(1e-3, 1 - 0.35 * st))
        c.arc(0, 0, 34, 0, 2 * math.pi); c.set_source_rgb(0.72, 0.70, 0.66); c.fill()
        for k in range(5):
            c.arc(rng.uniform(-18, 18), rng.uniform(-18, 18), rng.uniform(3, 7), 0, 2 * math.pi)
            c.set_source_rgba(0.5, 0.48, 0.45, 0.9); c.fill()
        c.restore()
        if labels and st > 0:
            sc.text(c, "TIDES STRETCH IT", mx + 60, my + 70, 36, sc.HEAD, (*sc.INK, st))
    else:
        q = ease(clamp((lt - T2) / max(0.5, dur - T2 - 0.5), 0, 1))
        ang0 = 1.9 * math.pi + (T2 - T1) * 0.9
        for k in range(420):
            r = RL * 0.88 * (1 + rng.gauss(0, 0.05) * (0.3 + q))
            spread = rng.uniform(-1, 1) * (0.15 + q * math.pi)
            w = 1.0 / (r / RL) ** 1.5
            a = ang0 + spread + (lt - T2) * 0.9 * w
            x, y = px + r * math.cos(a), py + r * math.sin(a)
            c.arc(x, y, rng.uniform(1.5, 4.0), 0, 2 * math.pi)
            c.set_source_rgba(0.80, 0.78, 0.74, 0.9); c.fill()
        if labels:
            sc.text(c, "A NEW RING", px + RL + 40, py + 10, 44, sc.HEAD, (*sc.INK, ease_out(clamp(q * 2, 0, 1))))


# ------------------------------------------------------------------ craterbelt
def craterbelt(c, lt, dur, key="million", labels=True):
    c.set_source_rgb(0.02, 0.03, 0.07); c.paint()
    _stars(c, seed=12, n=200, a=0.5)
    cx, cy, R = W * 0.50, H * 0.48, 330.0
    g = cairo.RadialGradient(cx - 90, cy - 90, 20, cx, cy, R)
    g.add_color_stop_rgb(0, 0.20, 0.42, 0.62); g.add_color_stop_rgb(1, 0.03, 0.08, 0.16)
    c.set_source(g); c.arc(cx, cy, R, 0, 2 * math.pi); c.fill()
    c.save(); c.arc(cx, cy, R, 0, 2 * math.pi); c.clip()
    b = ease_out(prog(lt, 0.2, 1.0))
    yb = R * math.sin(math.radians(30))
    c.set_source_rgba(*GOLD, 0.22 * b); c.rectangle(cx - R, cy - yb, 2 * R, 2 * yb); c.fill()
    c.set_line_width(2)
    for la in (-60, -30, 0, 30, 60):
        y = cy - R * math.sin(math.radians(la))
        c.set_source_rgba(1, 1, 1, 0.30 if la else 0.6); c.set_dash([] if la else [10, 8])
        c.move_to(cx - R, y); c.line_to(cx + R, y); c.stroke()
    c.set_dash([])
    for lo in (-60, -30, 0, 30, 60):
        c.save(); c.translate(cx, cy); c.scale(max(1e-3, abs(math.sin(math.radians(lo)))) * R, R)
        c.new_sub_path(); c.arc(0, 0, 1, 0, 2 * math.pi); c.restore()
        c.set_source_rgba(1, 1, 1, 0.12); c.stroke()
    c.restore()
    rng = random.Random(21)
    shown = 0
    for k in range(21):
        la = rng.uniform(-28, 28); xo = rng.uniform(-0.9, 0.9)
        y = cy - R * math.sin(math.radians(la)); half = math.sqrt(max(0.0, R * R - (y - cy) ** 2))
        x = cx + xo * half * 0.92
        t0 = 1.2 + k * min(0.12, (dur - 2.5) / 21)
        a = ease_out(prog(lt, t0, t0 + 0.25))
        if a <= 0:
            continue
        shown += 1
        c.new_sub_path(); c.arc(x, y, 11 * (0.6 + 0.4 * a), 0, 2 * math.pi)
        c.set_source_rgba(1.0, 0.45, 0.30, a); c.fill()
        c.new_sub_path(); c.arc(x, y, 20, 0, 2 * math.pi); c.set_source_rgba(1.0, 0.45, 0.30, 0.35 * a); c.set_line_width(3); c.stroke()
    if labels:
        sc.text(c, "30° N", cx + R + 24, cy - yb + 12, 36, sc.HEAD, (*GOLD, b))
        sc.text(c, "30° S", cx + R + 24, cy + yb + 12, 36, sc.HEAD, (*GOLD, b))
        sc.text(c, "EQUATOR", cx - R - 24, cy + 12, 36, sc.HEAD, (*sc.INK, b), align="r")
        sc.text(c, f"{shown} CRATERS", cx, cy + R + 80, 50, sc.DISP, (1.0, 0.55, 0.40, ease_out(prog(lt, 1.2, 1.6))), align="c")


VIZ = {"ringearth": ringearth, "ringsky": ringsky, "ringshadow": ringshadow, "roche": roche, "craterbelt": craterbelt}
