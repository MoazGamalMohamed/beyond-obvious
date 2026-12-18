# -*- coding: utf-8 -*-
"""WL-318 "What If You Rode Venus's Super-Winds?" — Mar 17 2027, B slot. Neon kit episode.

Venus sidereal rotation 243 Earth days (retrograde); cloud-top winds ~100 m/s (~360 km/h) circle the planet in ~4 days, ~60x the rotation rate: atmospheric super-rotation. Driver still debated (thermal tides from solar heating a leading explanation). NASA/ESA Venus Express, JAXA Akatsuki.
"""
SPEC = {
    "id": 'WL-318', "slug": 'venus-winds',
    "title": "What If You Rode Venus's Super-Winds?",
    "lines": [
        'On Venus, the air races around the planet sixty times faster than the planet itself turns.',
        'Venus spins so slowly that one turn takes two hundred and forty three days.',
        'But its cloud tops whip all the way around in just four days.',
        'That means winds of about three hundred and sixty kilometres per hour, nonstop.',
        'Scientists call it super rotation, and they still argue about what drives it.',
        "Ride those clouds and you'd lap a whole planet in under a week.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Venus rotation period 243 Earth days (retrograde)',
        'Cloud-top winds ~100 m/s (~360 km/h), circling the planet in ~4 days (~60x faster than the surface)',
        'Atmospheric super-rotation; leading driver: thermal tides from solar heating (ESA Venus Express, JAXA Akatsuki)',
    ],
    "next_tease": 'WHY IS MERCURY SLOWLY SHRINKING?',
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


T_FAST = CW("faster", S[0], S[0] + 2.6)
T_SLOW = CW("slowly", S[1], S[1] + 0.9)
T_DAYS = CW("days", S[1], S[1] + 2.6)
T_CLOUD = CW("cloud", S[2], S[2] + 0.4)
T_FOUR = CW("four", S[2], S[2] + 2.0)
T_WIND = CW("winds", S[3], S[3] + 0.5)
T_KM = CW("kilometers", S[3], S[3] + 1.6)
T_SUPER = CW("super", S[4], S[4] + 1.0)
T_ARGUE = CW("argue", S[4], S[4] + 2.4)
T_RIDE = CW("ride", S[5], S[5] + 0.1)
T_WEEK = CW("week", S[5], S[5] + 2.4)

VEN = (232, 196, 128); VEN2 = (250, 226, 170); WIND = (255, 240, 200)


def globe(c, cx, cy, r, t, a=1.0, spin=0.0, wind=0.0, marker=True, mk_col=RED):
    glow_blob(c, cx, cy, r * 1.25, VEN, 0.10 * a)
    sh = skia.GradientShader.MakeRadial((cx - r * 0.35, cy - r * 0.35), r * 1.4, [col(VEN2, a), col(VEN, a), col((150, 110, 60), a)], [0.0, 0.6, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); p = skia.Path(); p.addCircle(cx, cy, r); c.clipPath(p, doAntiAlias=True)
    rnd = random.Random(18)
    for j in range(9):
        lat = -1.1 + j * 0.275
        yb = cy + r * math.sin(lat); cl = math.cos(lat)
        for k in range(5):
            l0 = rnd.uniform(0, 2 * math.pi) + wind
            for d in range(10):
                la = l0 + d * 0.06; lb = la + 0.06
                if math.cos(la) > 0 and math.cos(lb) > 0:
                    stroke(c, line((cx + r * cl * math.sin(la), yb), (cx + r * cl * math.sin(lb), yb)), WIND, 5, 0.55 * a * math.cos(la), 0.2)
    c.restore()
    stroke(c, circle(cx, cy, r), VEN2, 3, a, 0.4)
    if marker:
        la = spin
        if math.cos(la) > 0:
            mx = cx + r * 0.95 * math.sin(la); my = cy + r * 0.25
            stroke(c, line((mx, my), (mx, my - 46)), WHITE, 4, a, 0.3)
            fl = poly((mx, my - 46), (mx + 34, my - 36), (mx, my - 26))
            fill(c, fl, mk_col, a)


def arc_arrow(c, cx, cy, rx, ry, a0, a1, color, a=1.0, w=6):
    p = skia.Path()
    n = 40
    for i in range(n + 1):
        th = a0 + (a1 - a0) * i / n
        q = (cx + rx * math.cos(th), cy + ry * math.sin(th))
        p.moveTo(*q) if i == 0 else p.lineTo(*q)
    stroke(c, p, color, w, a, 0.6)
    th = a1; ex, ey = cx + rx * math.cos(th), cy + ry * math.sin(th)
    dx, dy = -rx * math.sin(th), ry * math.cos(th); L = math.hypot(dx, dy); dx, dy = dx / L, dy / L
    hp = poly((ex + dx * 22, ey + dy * 22), (ex - dy * 14 - dx * 6, ey + dx * 14 - dy * 6), (ex + dy * 14 - dx * 6, ey - dx * 14 - dy * 6))
    fill(c, hp, color, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    globe(c, W / 2, 1000, 300, t, 1.0, spin=-0.6 + t * 0.01, wind=t * 1.6)
    th = t * 2.4
    arc_arrow(c, W / 2, 1000, 390, 120, th, th + 1.6, GOLD, seg(t, 0.2, 0.6))
    if t >= T_FAST:
        text(c, "THE AIR LAPS THE PLANET", W / 2, 560, 42, WHITE, seg(t, T_FAST, T_FAST + 0.4), wt_="Black")
        text(c, "60× FASTER THAN IT SPINS", W / 2, 620, 46, GOLD, seg(t, T_FAST + 0.15, T_FAST + 0.55), wt_="Black")
    text(c, "VENUS", W / 2, 1400, 40, VEN2, 1.0, wt_="Black")
    cap(c, "WINDS FASTER THAN A PLANET", t, 0.0, S[1] - 0.08, 300, 58, WHITE)


def sc_slow(c, t):
    stage(c, t, ground=False)
    globe(c, W / 2, 1000, 300, t, 1.0, spin=-0.6 + (t - S[1]) * 0.012, wind=0.0)
    if t >= T_DAYS:
        text(c, "1 TURN = 243 EARTH DAYS", W / 2, 580, 46, WHITE, seg(t, T_DAYS, T_DAYS + 0.4), wt_="Black")
        text(c, "LONGER THAN ITS YEAR (225 DAYS)", W / 2, 640, 32, DIM, seg(t, T_DAYS + 0.3, T_DAYS + 0.7), wt_="ExtraBold")
    if t >= T_SLOW:
        text(c, "SURFACE: CRAWLING", W / 2, 1400, 36, RED, seg(t, T_SLOW, T_SLOW + 0.4), wt_="Black")
    cap(c, "THE PLANET BARELY TURNS", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_clouds(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_CLOUD, S[3])
    globe(c, W / 2, 1000, 300, t, 1.0, spin=-0.6, wind=t * 2.0)
    arc_arrow(c, W / 2, 1000, 390, 120, -math.pi / 2 + 0.01, -math.pi / 2 + 0.01 + 2 * math.pi * 0.98 * eout(k), CYAN, seg(t, T_CLOUD, T_CLOUD + 0.3))
    if t >= T_FOUR:
        text(c, "CLOUD TOPS: 1 LAP = 4 DAYS", W / 2, 580, 46, CYAN, seg(t, T_FOUR, T_FOUR + 0.4), wt_="Black")
    cap(c, "CLOUDS LAP IT IN 4 DAYS", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_speed(c, t):
    stage(c, t, ground=False)
    # two speed bars: Venus cloud winds vs a category-5 hurricane
    k = eout(seg(t, T_WIND, T_KM + 0.4))
    x0 = 170; full = 740
    for i, (lab, v, colr) in enumerate([("VENUS CLOUD WINDS", 360, GOLD), ("CAT 5 HURRICANE", 252, (150, 200, 255))]):
        y = 880 + i * 200
        wv = full * v / 360 * k
        bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x0, y, x0 + max(wv, 1), y + 70), 18, 18)
        fill(c, bp, colr, 0.85 * seg(t, T_WIND, T_WIND + 0.3)); stroke(c, bp, colr, 3, seg(t, T_WIND, T_WIND + 0.3), 0.5)
        text(c, lab, W / 2, y - 34, 32, colr, seg(t, T_WIND, T_WIND + 0.4), wt_="Black")
        lbl = "~360 km/h" if i == 0 else "252+ km/h"
        text(c, lbl, x0 + max(wv, 1) - 90, y + 35, 32, BG1, seg(t, T_KM, T_KM + 0.4), wt_="Black")
    if t >= T_KM:
        text(c, "NONSTOP, ALL YEAR", W / 2, 1400, 40, WHITE, seg(t, T_KM + 0.4, T_KM + 0.8), wt_="Black")
    cap(c, "~360 km/h WINDS", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_super(c, t):
    stage(c, t, ground=False)
    globe(c, 640, 1020, 240, t, 1.0, spin=-0.6, wind=t * 2.0, marker=False)
    # the Sun heating the day side (thermal tides)
    sx, sy = 160, 1020
    glow_blob(c, sx, sy, 140, GOLD, 0.25)
    c.drawCircle(sx, sy, 70, skia.Paint(AntiAlias=True, Color=col(GOLD, 1.0)))
    for i in range(4):
        yy = 940 + i * 55
        stroke(c, line((260, yy), (380, yy)), GOLD, 4, seg(t, T_ARGUE, T_ARGUE + 0.4) * 0.8, 0.4, dash=[16, 10], phase=-t * 80)
    if t >= T_SUPER:
        text(c, "SUPER-ROTATION", W / 2, 580, 64, GOLD, seg(t, T_SUPER, T_SUPER + 0.4), wt_="Black")
    if t >= T_ARGUE:
        text(c, "DRIVER STILL DEBATED", W / 2, 660, 36, WHITE, seg(t, T_ARGUE, T_ARGUE + 0.4), wt_="Black")
        text(c, "LEADING IDEA: SUN-HEATED THERMAL TIDES", W / 2, 1400, 30, DIM, seg(t, T_ARGUE + 0.3, T_ARGUE + 0.7), wt_="ExtraBold")
    cap(c, "SCIENTISTS STILL ARGUE", t, S[4], S[5] - 0.08, 300, 58, WHITE)


def sc_ride(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    globe(c, cx, cy, 280, t, 1.0, spin=-0.6, wind=t * 2.0, marker=False)
    th = -math.pi / 2 + (t - S[5]) * 1.4
    rx, ry = 380, 130

    op = skia.Path(); op.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    stroke(c, op, CYAN, 3, 0.5, 0.3, dash=[12, 10])
    px, py = cx + rx * math.cos(th), cy + ry * math.sin(th)
    watt(c, px, py - 40, 0.35, t, 1.0)
    if t >= T_WEEK:
        text(c, "AROUND A WHOLE PLANET", W / 2, 580, 44, WHITE, seg(t, T_WEEK - 0.3, T_WEEK + 0.1), wt_="Black")
        text(c, "IN UNDER A WEEK", W / 2, 645, 50, GOLD, seg(t, T_WEEK, T_WEEK + 0.4), wt_="Black")
    cap(c, "RIDE THE CLOUDS", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_slow), (S[2] - 0.04, sc_clouds), (S[3] - 0.04, sc_speed),
          (S[4] - 0.04, sc_super), (S[5] - 0.04, sc_ride)]


def cues():
    return sorted([(0.02, "open"), (T_FAST, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_FOUR, "ding"),
                   (S[3] - 0.04, "cut"), (T_KM, "ding"), (S[4] - 0.04, "cut"), (T_SUPER, "ding"), (S[5] - 0.04, "cut"), (T_WEEK, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_CLOUD, T_FOUR + 0.2), hush=(T_SLOW - 0.1, T_SLOW + 0.4),
    sheet=[0.06, T_FAST + 0.7, T_DAYS + 0.8, T_FOUR + 0.6, T_KM + 0.9, T_SUPER + 0.5, T_ARGUE + 0.8,
           T_RIDE + 0.6, T_WEEK + 0.5])
