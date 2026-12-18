# -*- coding: utf-8 -*-
"""WL-339 "Why Does the Ground Under You Rise Twice a Day?" -- Mar 28 2027, A slot. Neon kit episode.

Spine: hook (solid ground rises and falls twice a day) -> fact (the rock, up to ~30 cm) -> why (the Moon's
pull is strongest on the near side: tidal force) -> two bulges (toward + away) -> Earth spins through both
(twice a day) -> value (you don't feel it, but GPS corrects for it). Named: Earth tides / tidal force.
"""
SPEC = {
    "id": "WL-339", "slug": "earth-tides",
    "title": "Why Does the Ground Under You Rise Twice a Day?",
    "lines": ['The solid ground under your feet rises and falls twice every day.', 'Not the sea. The rock itself lifts by up to about thirty centimeters.', "The Moon's gravity pulls hardest on the side of Earth facing it.", 'So the whole planet stretches into two slight bulges, one toward the Moon and one away.', 'Earth spins through both bulges, so you ride up twice a day.', 'You never feel it, because everything around you rises too. But GPS has to correct for it.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Solid Earth tide: vertical displacement up to ~30 cm (range ~55 cm at low latitudes); Agnew, Treatise on Geophysics', 'Two bulges from the tidal force (differential lunar gravity) -> semidiurnal cycle', 'IERS Conventions: GNSS station positions are corrected for solid Earth tides'],
    "next_tease": "WHAT IF YOU TRIED TO SURF A TSUNAMI?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_TWICE = CW("twice", S[0], S[0] + 3.4)
T_ROCK = CW("rock", S[1], S[1] + 2.0)
T_CM = CW("centimeters", S[1], S[1] + 3.8)
T_HARD = CW("hardest", S[2], S[2] + 1.8)
T_BULGE = CW("bulges", S[3], S[3] + 2.6)
T_AWAY = CW("away", S[3], S[3] + 4.6)
T_SPIN = CW("spins", S[4], S[4] + 0.5)
T_RIDE = CW("ride", S[4], S[4] + 2.4)
T_GPS = CW("GPS", S[5], S[5] + 3.8)

ROCK = (176, 150, 120)
EARTH = (70, 120, 210)
MOON = (215, 220, 235)


def ground_wave(c, t, amp, a=1.0):
    """the crust: a flat slab whose height bobs with the tide"""
    y = G - amp
    slab = poly((-20, y), (W + 20, y), (W + 20, H), (-20, H))
    fill(c, slab, ROCK, 0.16 * a)
    stroke(c, line((-20, y), (W + 20, y)), ROCK, 6, a, 0.8)
    for i in range(6):
        yy = y + 90 + i * 70
        stroke(c, line((-20, yy), (W + 20, yy)), ROCK, 2, 0.25 * a, 0.2, dash=[30, 24])
    return y


def earth(c, x, y, rx, ry, a=1.0):
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry))
    fill(c, o, EARTH, 0.55 * a); stroke(c, o, (130, 180, 255), 4, a, 0.7)
    # continents hint
    for (dx, dy, r) in ((-0.3, -0.2, 0.28), (0.25, 0.15, 0.22), (0.1, -0.4, 0.14)):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x + dx * rx - r * rx, y + dy * ry - r * ry * 0.7,
                                                      x + dx * rx + r * rx, y + dy * ry + r * ry * 0.7))
        fill(c, p, (90, 180, 110), 0.55 * a)


def moon(c, x, y, r, a=1.0):
    fill(c, circle(x, y, r), MOON, 0.85 * a)
    for (dx, dy, rr) in ((-0.3, -0.2, 0.2), (0.25, 0.25, 0.15), (0.1, -0.45, 0.1)):
        fill(c, circle(x + dx * r, y + dy * r, rr * r), (160, 165, 185), 0.8 * a)


def arrow(c, x0, y0, x1, y1, color, w=6, a=1.0):
    stroke(c, line((x0, y0), (x1, y1)), color, w, a, 0.7)
    ang = math.atan2(y1 - y0, x1 - x0); h = 22
    fill(c, poly((x1, y1), (x1 - h * math.cos(ang - 0.45), y1 - h * math.sin(ang - 0.45)),
                 (x1 - h * math.cos(ang + 0.45), y1 - h * math.sin(ang + 0.45))), color, a)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    amp = 140 * math.sin(t * 2.4)
    y = ground_wave(c, t, amp, 1.0)
    stroke(c, line((-20, G), (W + 20, G)), CYAN, 3, 0.7, 0.4, dash=[18, 14])
    N.character(c, W / 2, y, 1.2, t, 1.0)
    if t >= T_TWICE:
        text(c, "UP AND DOWN, TWICE A DAY", W / 2, 700, 46, CYAN, seg(t, T_TWICE, T_TWICE + 0.3))
    cap(c, "THE GROUND RISES", t, 0.1, S[1] - 0.08, 330, 92, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    amp = 110 * math.sin(t * 2.4)
    y = ground_wave(c, t, amp, 1.0)
    stroke(c, line((-20, G), (W + 20, G)), CYAN, 3, 0.7, 0.4, dash=[18, 14])
    N.character(c, 330, y, 1.0, t, 1.0)
    if t >= T_ROCK:
        text(c, "NOT THE SEA: THE SOLID ROCK", W / 2, 640, 44, ROCK, seg(t, T_ROCK, T_ROCK + 0.3))
    if t >= T_CM:
        k = seg(t, T_CM, T_CM + 0.3)
        arrow(c, 760, G, 760, G - 160, GOLD, 7, k)
        text(c, "UP TO", 760, G - 330, 48, WHITE, k)
        text(c, "~30 cm", 760, G - 250, 76, GOLD, k)
    cap(c, "THE ROCK ITSELF LIFTS", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def sc_pull(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.3)
    earth(c, 400, 980, 230, 230, a)
    moon(c, 930, 980, 70, a)
    if t >= T_HARD - 0.2:
        k = seg(t, T_HARD - 0.2, T_HARD + 0.4)
        for (x, ln, lab) in ((630, 200, "STRONG"), (400, 140, ""), (170, 90, "WEAK")):
            arrow(c, x, 980, x + ln * k, 980, GOLD, 7 if ln > 150 else 5, k)
        text(c, "NEAR SIDE: STRONGER", 690, 680, 36, GOLD, k)
        text(c, "FAR SIDE: WEAKER", 260, 1290, 36, DIM, k)
        text(c, "TIDAL FORCE", W / 2, 1420, 64, CYAN, seg(t, T_HARD + 0.3, T_HARD + 0.7))
    text(c, "MOON", 930, 1090, 36, MOON, a)
    cap(c, "THE MOON PULLS UNEVENLY", t, S[2], S[3] - 0.08, 330, 72, WHITE)


def sc_bulge(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, S[3] + 0.2, T_BULGE + 0.3))
    earth(c, 450, 980, 230 + 70 * k, 230 - 26 * k, 1.0)
    stroke(c, circle(450, 980, 230), DIM, 3, 0.8, 0.2, dash=[14, 12])
    moon(c, 960, 980, 60, 1.0)
    if t >= T_BULGE:
        text(c, "TOWARD THE MOON", 760, 760, 34, GOLD, seg(t, T_BULGE, T_BULGE + 0.3))
    if t >= T_AWAY - 0.3:
        text(c, "AND AWAY", 170, 760, 34, GOLD, seg(t, T_AWAY - 0.3, T_AWAY + 0.1))
    text(c, "(EXAGGERATED)", 450, 1300, 30, DIM, seg(t, S[3] + 0.4, S[3] + 0.8), wt_="ExtraBold")
    cap(c, "TWO BULGES", t, S[3], S[4] - 0.08, 330, 92, WHITE)


def sc_spin(c, t):
    stage(c, t, ground=False)
    cx, cy, rx, ry = 450, 980, 300, 204
    earth(c, cx, cy, rx, ry, 1.0)
    moon(c, 960, 980, 60, 1.0)
    ang = -math.pi / 2 + (t - S[4]) * 1.55
    px, py = cx + math.cos(ang) * rx, cy + math.sin(ang) * ry
    N.character(c, px, py, 0.35, t, 1.0)
    c.drawCircle(px, py, 10, skia.Paint(AntiAlias=True, Color=col(GOLD, 1.0)))
    stroke(c, circle(cx, cy, 340), WHITE, 3, 0.35, 0.2, dash=[10, 14])
    if t >= T_RIDE:
        text(c, "2 HIGH TIDES OF ROCK", W / 2, 1380, 50, GOLD, seg(t, T_RIDE, T_RIDE + 0.3))
        text(c, "EVERY ~25 HOURS", W / 2, 1450, 40, WHITE, seg(t, T_RIDE + 0.15, T_RIDE + 0.45), wt_="ExtraBold")
    cap(c, "YOU RIDE UP TWICE A DAY", t, S[4], S[5] - 0.08, 330, 72, WHITE)


def gps(c, x, y, s, a=1.0):
    body = poly((x - 30 * s, y - 30 * s), (x + 30 * s, y - 30 * s), (x + 30 * s, y + 30 * s), (x - 30 * s, y + 30 * s))
    fill(c, body, WHITE, 0.3 * a); stroke(c, body, WHITE, 4, a, 0.6)
    for sx in (-1, 1):
        pan = poly((x + sx * 40 * s, y - 18 * s), (x + sx * 130 * s, y - 18 * s), (x + sx * 130 * s, y + 18 * s),
                   (x + sx * 40 * s, y + 18 * s))
        fill(c, pan, CYAN, 0.35 * a); stroke(c, pan, CYAN, 3, a, 0.5)
        for k in range(1, 4):
            xx = x + sx * (40 + 22.5 * k) * s
            stroke(c, line((xx, y - 18 * s), (xx, y + 18 * s)), CYAN, 2, 0.6 * a, 0.2)


def sc_value(c, t):
    stage(c, t, ground=False)
    amp = 60 * math.sin(t * 2.4)
    y = ground_wave(c, t, amp, 1.0)
    N.character(c, 300, y, 1.0, t, 1.0)
    # a house rising with you
    hx = 560
    hs = poly((hx, y), (hx + 180, y), (hx + 180, y - 150), (hx + 90, y - 230), (hx, y - 150))
    stroke(c, hs, WHITE, 5, 1.0, 0.5)
    if t >= T_GPS - 0.3:
        k = seg(t, T_GPS - 0.3, T_GPS + 0.2)
        gps(c, 900, 600, 0.9, k)
        stroke(c, line((900, 640), (850, y - 10)), CYAN, 3, k, 0.5, dash=[12, 10])
        c.drawCircle(850, y - 10, 12, skia.Paint(AntiAlias=True, Color=col(CYAN, k)))
        text(c, "GPS CORRECTS", 400, 500, 44, CYAN, seg(t, T_GPS, T_GPS + 0.3))
        text(c, "FOR EARTH TIDES", 400, 560, 44, CYAN, seg(t, T_GPS + 0.1, T_GPS + 0.4))
    cap(c, "EVERYTHING RISES WITH YOU", t, S[5], S[6] - 0.02, 330, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_pull), (S[3] - 0.04, sc_bulge),
          (S[4] - 0.04, sc_spin), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_TWICE, "ding"), (S[1] - 0.04, "cut"), (T_CM, "land"), (S[2] - 0.04, "cut"),
                   (T_HARD, "whoosh"), (S[3] - 0.04, "cut"), (T_BULGE, "ding"), (S[4] - 0.04, "cut"), (T_RIDE, "ding"),
                   (S[5] - 0.04, "cut"), (T_GPS, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_HARD - 0.5, T_HARD + 0.3), hush=(T_GPS - 0.1, T_GPS + 0.5),
    sheet=[0.0, T_TWICE + 0.5, T_CM + 0.6, T_HARD + 0.8, T_AWAY + 0.4, T_RIDE + 0.6, T_GPS + 0.6])
