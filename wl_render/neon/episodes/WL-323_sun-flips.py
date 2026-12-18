# -*- coding: utf-8 -*-
"""WL-323 "Why Does the Sun Flip Its Poles Every 11 Years?" — Mar 20 2027, A slot. Neon kit episode.

Solar cycle (~11 yr): differential rotation (equator ~25 d, poles ~35 d) winds the field (Babcock-Leighton dynamo); sunspot number peaks at solar maximum, when the polar fields reverse. Full magnetic (Hale) cycle ~22 yr. Most recent reversal around solar maximum 2024 (NASA).
"""
SPEC = {
    "id": 'WL-323', "slug": 'sun-flips',
    "title": 'Why Does the Sun Flip Its Poles Every 11 Years?',
    "lines": [
        "Every eleven years, the Sun's north and south magnetic poles swap places.",
        'The Sun spins faster at its equator than at its poles.',
        'That stretches its magnetic field lines tighter and tighter, like a wound up rubber band.',
        'The tangles burst through the surface as sunspots, which peak at solar maximum.',
        'Right then, the poles flip. It takes twenty two years to get back where they started.',
        'Our star runs on a clock, and sunspots show the time.',
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        '~11-year solar cycle; polar magnetic fields reverse near solar maximum (NASA)',
        'Differential rotation: ~25 days at the equator, ~35 days near the poles',
        'Babcock-Leighton dynamo: wound field lines emerge as sunspots',
        'Full magnetic (Hale) cycle ~22 years; latest flip around the 2024 solar maximum',
    ],
    "next_tease": "WHAT IF YOU BREATHED ANCIENT EARTH'S AIR?",
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SWAP = CW("swap", S[0], S[0] + 3.6)
T_FASTER = CW("faster", S[1], S[1] + 1.2)
T_POLES1 = CW("poles", S[1], S[1] + 2.6)
T_STRETCH = CW("stretches", S[2], S[2] + 0.3)
T_RUBBER = CW("rubber", S[2], S[2] + 3.4)
T_SPOTS = CW("sunspots", S[3], S[3] + 2.0)
T_MAX = CW("maximum", S[3], S[3] + 3.4)
T_FLIP = CW("flip", S[4], S[4] + 1.0)
T_GET = CW("back", S[4], S[4] + 3.4)
T_CLOCK = CW("clock", S[5], S[5] + 1.2)

SUN1 = (255, 214, 90); SUN2 = (255, 140, 40); FIELD = (255, 240, 180)


def sun_disk(c, cx, cy, r, a=1.0):
    glow_blob(c, cx, cy, r * 1.5, SUN2, 0.28 * a)
    sh = skia.GradientShader.MakeRadial((cx, cy), r, [col((255, 245, 200), a), col(SUN1, a), col(SUN2, a)], [0.0, 0.6, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))


def poles(c, cx, cy, r, a, flip):
    # flip 0 -> N on top, 1 -> N at bottom (labels slide round the limb)
    th = math.pi * flip
    for lab, base, colr in (("N", -math.pi / 2, CYAN), ("S", math.pi / 2, RED)):
        ang = base + th
        x, y = cx + (r + 70) * math.cos(ang), cy + (r + 70) * math.sin(ang)
        c.drawCircle(x, y, 40, skia.Paint(AntiAlias=True, Color=col(colr, a)))
        text(c, lab, x, y + 2, 48, BG1, a, wt_="Black")


def dipole(c, cx, cy, r, a, flip=0.0):
    for k in (1.4, 1.9, 2.6):
        for sd in (-1, 1):
            p = skia.Path()
            for i in range(41):
                th = -1.2 + 2.4 * i / 40
                rr = r * k * math.cos(th) ** 2
                if rr < r: rr = r
                q = (cx + sd * rr * math.cos(th), cy + rr * math.sin(th))
                p.moveTo(*q) if i == 0 else p.lineTo(*q)
            stroke(c, p, FIELD, 3, 0.55 * a, 0.5)


def meridians(c, cx, cy, r, a, shear):
    c.save(); cp = skia.Path(); cp.addCircle(cx, cy, r); c.clipPath(cp, doAntiAlias=True)
    for m in range(10):
        lon0 = -math.pi + m * 2 * math.pi / 10
        p = skia.Path(); first = True; last = None
        for i in range(161):
            lat = -1.45 + 2.9 * i / 160
            lon = lon0 + shear * (math.cos(lat) ** 2)
            if math.cos(lon) < 0.03:
                first = True; continue
            q = (cx + r * math.cos(lat) * math.sin(lon), cy - r * math.sin(lat))
            if first or (last and abs(q[0] - last[0]) > 60): p.moveTo(*q); first = False
            else: p.lineTo(*q)
            last = q
        stroke(c, p, (140, 50, 10), 4, 0.75 * a, 0.0)
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 260
    dipole(c, cx, cy, r, 1.0)
    sun_disk(c, cx, cy, r)
    poles(c, cx, cy, r, 1.0, smooth(seg(t, T_SWAP - 0.1, T_SWAP + 0.9)))
    if t >= T_SWAP:
        text(c, "NORTH AND SOUTH SWAP", W / 2, 540, 48, GOLD, seg(t, T_SWAP, T_SWAP + 0.4), wt_="Black")
    cap(c, "THE SUN FLIPS", t, 0.0, S[1] - 0.08, 300, 70, WHITE)


def sc_diff(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 300
    sun_disk(c, cx, cy, r)
    meridians(c, cx, cy, r, 1.0, 1.1 * seg(t, T_FASTER - 0.3, T_POLES1 + 1.0))
    if t >= T_FASTER:
        text(c, "EQUATOR: 1 TURN ≈ 25 DAYS", W / 2, 540, 40, GOLD, seg(t, T_FASTER, T_FASTER + 0.4), wt_="Black")
    if t >= T_POLES1:
        text(c, "POLES: ≈ 35 DAYS", W / 2, 1420, 40, WHITE, seg(t, T_POLES1, T_POLES1 + 0.4), wt_="Black")
    cap(c, "UNEVEN SPIN", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_wind(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 300
    sun_disk(c, cx, cy, r)
    meridians(c, cx, cy, r, 1.0, 1.1 + 2.6 * seg(t, T_STRETCH, T_RUBBER + 0.6))
    if t >= T_STRETCH:
        text(c, "MAGNETIC FIELD LINES WIND UP", W / 2, 540, 40, FIELD, seg(t, T_STRETCH, T_STRETCH + 0.4), wt_="Black")
    if t >= T_RUBBER:
        text(c, "LIKE A WOUND RUBBER BAND", W / 2, 1420, 38, WHITE, seg(t, T_RUBBER, T_RUBBER + 0.4), wt_="Black")
    cap(c, "TWISTED TIGHTER", t, S[2], S[3] - 0.08, 300, 70, WHITE)


SPOTS = [(-0.35, 0.25, 0.07), (-0.15, 0.3, 0.05), (0.3, -0.25, 0.08), (0.45, -0.2, 0.05), (0.05, -0.3, 0.06), (-0.4, -0.22, 0.05)]


def sc_spots(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 320
    sun_disk(c, cx, cy, r)
    for i, (u, v, s) in enumerate(SPOTS):
        g = seg(t, T_SPOTS - 0.2 + i * 0.15, T_SPOTS + 0.2 + i * 0.15)
        x, y = cx + u * r, cy + v * r
        c.drawCircle(x, y, s * r * g, skia.Paint(AntiAlias=True, Color=col((90, 30, 10), g)))
        c.drawCircle(x, y, s * r * 0.55 * g, skia.Paint(AntiAlias=True, Color=col((30, 8, 4), g)))
        if i % 2 == 0 and g > 0:
            lp = skia.Path(); lp.moveTo(x - s * r * 1.2, y); lp.cubicTo(x - s * r, y - s * r * 4, x + s * r * 2.6, y - s * r * 4, x + s * r * 2.4, y)
            stroke(c, lp, FIELD, 4, 0.7 * g, 0.7)
    if t >= T_MAX:
        text(c, "SOLAR MAXIMUM", W / 2, 540, 60, GOLD, seg(t, T_MAX, T_MAX + 0.4), wt_="Black")
    if t >= T_SPOTS:
        text(c, "TANGLES BURST OUT AS SUNSPOTS", W / 2, 1420, 36, WHITE, seg(t, T_SPOTS, T_SPOTS + 0.4), wt_="Black")
    cap(c, "SUNSPOTS PEAK", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_flip(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 260
    dipole(c, cx, cy, r, 1.0)
    sun_disk(c, cx, cy, r)
    for i, (u, v, s) in enumerate(SPOTS[:3]):
        c.drawCircle(cx + u * r, cy + v * r, s * r, skia.Paint(AntiAlias=True, Color=col((90, 30, 10), 1.0)))
    f = smooth(seg(t, T_FLIP - 0.1, T_FLIP + 0.8)) + smooth(seg(t, T_GET - 0.2, T_GET + 0.8))
    poles(c, cx, cy, r, 1.0, f)
    if t >= T_FLIP:
        text(c, "FLIP: EVERY ~11 YEARS", W / 2, 540, 44, GOLD, seg(t, T_FLIP, T_FLIP + 0.4), wt_="Black")
    if t >= T_GET:
        text(c, "BACK TO START: ~22 YEARS (HALE CYCLE)", W / 2, 1440, 34, WHITE, seg(t, T_GET, T_GET + 0.4), wt_="Black")
    cap(c, "THE POLES FLIP", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_clock(c, t):
    stage(c, t, ground=False)
    x0, x1, yb, hh = 110, 970, 1200, 380
    k = seg(t, S[5], T_CLOCK + 1.0)
    stroke(c, line((x0, yb), (x1, yb)), DIM, 3, 1.0, 0.3)
    p = skia.Path()
    for i in range(101):
        u = i / 100.0
        yr = 2008 + 22 * u
        v = math.sin(math.pi * (yr - 2008) / 11.0) ** 2
        q = (x0 + (x1 - x0) * u, yb - hh * v)
        p.moveTo(*q) if i == 0 else p.lineTo(*q)
    stroke(c, p, GOLD, 7, 1.0, 0.8, trim=(0, k))
    for yr in (2008, 2019, 2030):
        x = x0 + (x1 - x0) * (yr - 2008) / 22.0
        text(c, str(yr), x, yb + 40, 30, DIM, 1.0, wt_="ExtraBold")
    xm = x0 + (x1 - x0) * (2024 - 2008) / 22.0
    if k > 0.73:
        text(c, "2024: FLIP", xm, yb - hh - 50, 32, CYAN, seg(t, T_CLOCK, T_CLOCK + 0.4), wt_="Black")
        c.drawCircle(xm, yb - hh * math.sin(math.pi * 16 / 11.0) ** 2, 12, skia.Paint(AntiAlias=True, Color=col(CYAN, 1.0)))
    text(c, "SUNSPOT NUMBER", W / 2, 640, 40, WHITE, seg(t, S[5], S[5] + 0.4), wt_="Black")
    cap(c, "A STAR ON A CLOCK", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_diff), (S[2] - 0.04, sc_wind), (S[3] - 0.04, sc_spots),
          (S[4] - 0.04, sc_flip), (S[5] - 0.04, sc_clock)]


def cues():
    return sorted([(0.02, "open"), (T_SWAP, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (S[3] - 0.04, "cut"),
                   (T_MAX, "ding"), (S[4] - 0.04, "cut"), (T_FLIP, "ding"), (S[5] - 0.04, "cut"), (T_CLOCK, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[3], "Am"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_STRETCH, T_RUBBER + 0.4), hush=(T_FLIP - 0.1, T_FLIP + 0.4),
    sheet=[0.06, T_SWAP + 1.0, T_POLES1 + 0.6, T_RUBBER + 0.6, T_MAX + 0.6, T_GET + 1.0, T_CLOCK + 1.4])
