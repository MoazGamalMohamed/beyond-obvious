# -*- coding: utf-8 -*-
"""WL-369 "Why Is the Hottest Air on Earth So Cold?" -- Apr 12 2027, A slot. Neon kit episode.

Spine: hook (air high above can reach ~2,000 C, yet you'd freeze) -> the thermosphere, ~85-600 km up -> the Sun's
hardest rays make its few molecules fly very fast -> temperature = how fast molecules move, not how many ->
so few hit you that they can't warm you; you'd lose heat to space -> the space station flies through it at ~400 km.
"""
SPEC = {
    "id": "WL-369", "slug": "hottest-cold-air",
    "title": "Why Is the Hottest Air on Earth So Cold? 🌡️",
    "lines": ["High above you, the air can reach two thousand degrees Celsius, yet you'd freeze up there.",
              "It's the thermosphere, from about eighty-five to six hundred kilometers up.",
              "The Sun's strongest rays hit the few gas molecules there, and make them fly incredibly fast.",
              "Temperature measures how fast molecules move, not how many there are.",
              "And there are so few that they barely touch you, so you'd lose heat into space instead.",
              "The space station flies through it every day, about four hundred kilometers up.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Thermosphere ~85 km to ~500-1,000 km (top varies with solar activity); temperatures ~500-2,000 C (NASA SpaceMath; UCAR Center for Science Education)",
                "Heating by solar extreme-UV and X-ray absorption; density ~10^-11 to 10^-12 of sea level at 300-400 km",
                "Temperature is the mean kinetic energy of the molecules; too few collisions to heat an object, which radiates its heat away (NASA)",
                "ISS orbits at ~400-420 km, inside the thermosphere (NASA)"],
    "next_tease": "WHAT IF A RAISIN OF ANTIMATTER TOUCHED EARTH?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_2000 = CW("2", S[0], S[0] + 1.7)
T_FREEZE = CW("freeze", S[0], S[0] + 4.4)
T_THERMO = CW("thermosphere", S[1], S[1] + 0.3)
T_85 = CW("85", S[1], S[1] + 1.6)
T_600 = CW("600", S[1], S[1] + 2.7)
T_RAYS = CW("rays", S[2], S[2] + 0.9)
T_MOL = CW("molecules", S[2], S[2] + 2.4)
T_FAST = CW("fast", S[2], S[2] + 5.2)
T_TEMP = CW("temperature", S[3], S[3])
T_MOVE = CW("move", S[3], S[3] + 1.9)
T_MANY = CW("many", S[3], S[3] + 3.6)
T_FEW = CW("few", S[4], S[4] + 0.5)
T_TOUCH = CW("touch", S[4], S[4] + 1.6)
T_LOSE = CW("lose", S[4], S[4] + 3.0)
T_STATION = CW("station", S[5], S[5] + 0.9)
T_400 = CW("400", S[5], S[5] + 3.8)

HOTC = (255, 90, 70)
FROST = (170, 230, 255)


def frost_watt(c, x, y, s, t, a=1.0, frost=1.0):
    watt(c, x, y, s, t, a, glow=1.0 - 0.6 * frost, fear=0.5 * frost)
    rs = np.random.RandomState(2)
    for i in range(10):                                      # frost crystals on him
        ang = rs.uniform(0, 6.28); r = rs.uniform(40, 120) * s
        cx, cy = x + math.cos(ang) * r * 0.6, y - 130 * s + math.sin(ang) * r
        for k in range(3):
            aa = k * math.pi / 3
            stroke(c, line((cx - math.cos(aa) * 10 * s, cy - math.sin(aa) * 10 * s), (cx + math.cos(aa) * 10 * s, cy + math.sin(aa) * 10 * s)), FROST, 2.5, frost * a, 0.6)


def thermo(c, x, y0, y1, frac, a=1.0):
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 24, y1 - 24, x + 24, y0), 24, 24))
    stroke(c, p, WHITE, 5, a, 0.6)
    fill(c, circle(x, y0 + 30, 50), HOTC, a); stroke(c, circle(x, y0 + 30, 50), WHITE, 5, a, 0.6)
    yy = lerp(y0, y1, frac)
    f = skia.Path(); f.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 12, yy, x + 12, y0 + 20), 12, 12))
    fill(c, f, HOTC, a); glow_blob(c, x, yy, 60, HOTC, 0.5 * a)


def zips(c, t, n, x0, y0, x1, y1, speed, color, seed=1, a=1.0, tail=0.0, r=7):
    """gas molecules bouncing in a box; speed in px/s"""
    rs = np.random.RandomState(seed)
    for i in range(n):
        px, py = rs.uniform(x0, x1), rs.uniform(y0, y1); ang = rs.uniform(0, 6.28)
        vx, vy = math.cos(ang) * speed, math.sin(ang) * speed
        def pos(tt):
            w, h = x1 - x0, y1 - y0
            X = (px - x0 + vx * tt) % (2 * w); Y = (py - y0 + vy * tt) % (2 * h)
            return x0 + (X if X < w else 2 * w - X), y0 + (Y if Y < h else 2 * h - Y)
        x, y = pos(t)
        if tail > 0:
            xt, yt = pos(t - tail)
            if abs(xt - x) < 200 and abs(yt - y) < 200:
                stroke(c, line((xt, yt), (x, y)), color, r * 0.8, 0.5 * a, 0.6)
        fill(c, circle(x, y, r), color, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    zips(c, t, 9, 60, 440, 1020, 1000, 700, HOTC, 3, 1.0, 0.05)
    thermo(c, 880, 1500, 760, 0.92 + 0.03 * math.sin(t * 4))
    text(c, "≈ 2,000 °C", 880, 640, 70, HOTC, 1.0)
    fr = seg(t, T_FREEZE - 0.3, T_FREEZE + 0.4)
    frost_watt(c, 380, 1600, 1.6, t, 1.0, 0.35 + 0.65 * fr)
    if t >= T_FREEZE:
        text(c, "YET YOU'D FREEZE", 380, 1740, 56, FROST, seg(t, T_FREEZE, T_FREEZE + 0.25))
    cap(c, "THE HOTTEST AIR ON EARTH", t, -0.4, S[1] - 0.08, 330, 76, WHITE)


Y0, Y1 = 1700, 600                       # altitude bar: 0 km at Y0, 600 km at Y1 (to scale, 1.83 px per km)
def ya(km): return lerp(Y0, Y1, km / 600.0)


def sc_layers(c, t):
    stage(c, t, ground=False)
    x = 260
    stroke(c, line((x, Y0), (x, Y1)), WHITE, 5, 1.0, 0.5)
    for km in range(0, 601, 100):
        stroke(c, line((x - 16, ya(km)), (x + 16, ya(km))), WHITE, 3, 0.8, 0.2)
        text(c, "%d km" % km, x - 110, ya(km), 34, DIM, 1.0, wt_="ExtraBold")
    lay = [(0, 12, "TROPOSPHERE (WEATHER)", CYAN), (12, 50, "STRATOSPHERE", (150, 200, 255)), (50, 85, "MESOSPHERE", (170, 150, 255))]
    for a0, a1, nm, cc in lay:
        b = poly((x + 30, ya(a0)), (x + 140, ya(a0)), (x + 140, ya(a1)), (x + 30, ya(a1)))
        fill(c, b, cc, 0.5)
    for i, (a0, a1, nm, cc) in enumerate(lay):
        text(c, nm, 700, ya(0) - 40 - i * 60, 34, cc, 1.0, wt_="ExtraBold")
    k = eout(seg(t, T_85 - 0.2, T_600 + 0.4))
    top = lerp(85, 600, k)
    tb = poly((x + 30, ya(85)), (x + 140, ya(85)), (x + 140, ya(top)), (x + 30, ya(top)))
    fill(c, tb, HOTC, 0.45); stroke(c, tb, HOTC, 4, 1.0, 0.9)
    if t >= T_THERMO:
        text(c, "THERMOSPHERE", 720, ya(340), 64, HOTC, seg(t, T_THERMO, T_THERMO + 0.25))
        text(c, "≈ 85-600 km UP", 720, ya(340) + 80, 46, WHITE, seg(t, T_600, T_600 + 0.25), wt_="ExtraBold")
    cap(c, "WHERE IS IT?", t, S[1], S[2] - 0.08, 330, 96, WHITE)


def sun(c, x, y, r, t):
    glow_blob(c, x, y, r * 2.4, GOLD, 0.45)
    fill(c, circle(x, y, r), GOLD, 1.0)


def sc_rays(c, t):
    stage(c, t, ground=False)
    sun(c, 140, 560, 90, t)
    k = seg(t, T_RAYS - 0.2, T_RAYS + 0.4)
    for i in range(5):
        ph = (t * 1.4 + i / 5) % 1.0
        x0, y0 = 200, 620; x1, y1 = 200 + 900, 620 + 700 * (i - 2) / 4 + 500
        stroke(c, line((lerp(x0, x1, ph), lerp(y0, y1, ph)), (lerp(x0, x1, ph + 0.08), lerp(y0, y1, ph + 0.08))), (200, 160, 255), 6, k, 1.2)
    sp = lerp(120, 900, seg(t, T_MOL, T_FAST + 0.3))
    zips(c, t, 10, 120, 780, 980, 1500, sp, HOTC, 7, 1.0, 0.05)
    if t >= T_MOL:
        text(c, "FEW MOLECULES", W / 2, 1620, 52, HOTC, seg(t, T_MOL, T_MOL + 0.25), wt_="ExtraBold")
    if t >= T_FAST:
        text(c, "FLYING INCREDIBLY FAST", W / 2, 1720, 58, WHITE, seg(t, T_FAST, T_FAST + 0.25))
    cap(c, "SUNLIGHT HEATS THEM", t, S[2], S[3] - 0.08, 330, 82, WHITE)


def box(c, x0, y0, x1, y1, color):
    stroke(c, poly((x0, y0), (x1, y0), (x1, y1), (x0, y1)), color, 5, 1.0, 0.6)


def sc_compare(c, t):
    stage(c, t, ground=False)
    box(c, 60, 640, 520, 1300, CYAN); box(c, 560, 640, 1020, 1300, HOTC)
    zips(c, t, 140, 76, 656, 504, 1284, 60, CYAN, 4, 0.9, 0.0, 6)
    zips(c, t, 5, 576, 656, 1004, 1284, 900, HOTC, 5, 1.0, 0.05, 9)
    text(c, "SEA LEVEL", 290, 580, 46, CYAN, 1.0, wt_="ExtraBold"); text(c, "THERMOSPHERE", 790, 580, 46, HOTC, 1.0, wt_="ExtraBold")
    if t >= T_MOVE:
        text(c, "SLOW, CROWDED", 290, 1370, 40, CYAN, seg(t, T_MOVE, T_MOVE + 0.25), wt_="ExtraBold")
        text(c, "FAST, ALMOST EMPTY", 790, 1370, 40, HOTC, seg(t, T_MOVE, T_MOVE + 0.25), wt_="ExtraBold")
    if t >= T_TEMP:
        text(c, "TEMPERATURE = SPEED", W / 2, 1540, 70, GOLD, seg(t, T_TEMP, T_TEMP + 0.25))
    if t >= T_MANY:
        text(c, "NOT HOW MANY", W / 2, 1640, 54, WHITE, seg(t, T_MANY, T_MANY + 0.25))
    cap(c, "WHAT HEAT REALLY IS", t, S[3], S[4] - 0.08, 330, 82, WHITE)


def sc_freeze(c, t):
    stage(c, t, ground=False)
    zips(c, t, 4, 60, 500, 1020, 1500, 900, HOTC, 11, 1.0, 0.05)
    fr = seg(t, T_LOSE - 0.3, T_LOSE + 0.8)
    x, y = W / 2, 1300
    frost_watt(c, x, y, 1.8, t, 1.0, fr)
    for i in range(8):                                       # heat glowing away from him into space
        ang = i * math.pi / 4 + 0.3; ph = (t * 0.7 + i * 0.13) % 1.0
        r0 = 230 + 260 * ph
        cx, cy = x, y - 230
        stroke(c, line((cx + math.cos(ang) * r0, cy + math.sin(ang) * r0), (cx + math.cos(ang) * (r0 + 50), cy + math.sin(ang) * (r0 + 50))), (255, 150, 90), 5, (1 - ph) * seg(t, T_LOSE - 0.2, T_LOSE + 0.2), 0.9)
    if t >= T_TOUCH:
        text(c, "ALMOST NO HITS", W / 2, 1460, 56, HOTC, seg(t, T_TOUCH, T_TOUCH + 0.25))
    if t >= T_LOSE:
        text(c, "YOUR HEAT ESCAPES", W / 2, 1560, 60, FROST, seg(t, T_LOSE, T_LOSE + 0.25))
    cap(c, "TOO THIN TO WARM YOU", t, S[4], S[5] - 0.08, 330, 80, WHITE)


def station(c, x, y, s, a=1.0, rot=0.0):
    """a space station: long truss, four pairs of solar wings, modules in the middle, radiators"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    stroke(c, line((-260, 0), (260, 0)), WHITE, 6, a, 0.6)
    for xx in (-230, -160, 160, 230):
        for d in (-1, 1):
            p = poly((xx - 26, d * 12), (xx + 26, d * 12), (xx + 26, d * 130), (xx - 26, d * 130))
            fill(c, p, (60, 100, 190), 0.5 * a); stroke(c, p, GOLD, 3, a, 0.7)
            stroke(c, line((xx, d * 12), (xx, d * 130)), GOLD, 2, 0.6 * a, 0.2)
    mod = poly((-30, -60), (30, -60), (30, 60), (-30, 60))
    fill(c, mod, WHITE, 0.25 * a); stroke(c, mod, WHITE, 4, a, 0.6)
    for d in (-1, 1):
        m2 = poly((-90, d * 14 - 18), (90, d * 14 - 18), (90, d * 14 + 18), (-90, d * 14 + 18))
        stroke(c, m2, WHITE, 3, 0.8 * a, 0.4)
    c.restore()


def sc_iss(c, t):
    stage(c, t, ground=False)
    # Earth's curve at the bottom, the station drifting across above it
    ex, ey, r = W / 2, 3400, 1900
    fill(c, circle(ex, ey, r), (30, 80, 170), 0.9)
    glow_blob(c, ex, ey - r, 600, CYAN, 0.3)
    stroke(c, circle(ex, ey, r + 40), CYAN, 4, 0.7, 0.9)
    stroke(c, circle(ex, ey, r + 360), HOTC, 3, 0.6, 0.4, dash=[16, 14], phase=-t * 40)
    ang = math.radians(-90 - 18 + (t - S[5]) * 4)
    sx, sy = ex + math.cos(ang) * (r + 360), ey + math.sin(ang) * (r + 360)
    station(c, sx, sy, 0.8, 1.0, math.degrees(ang) + 90)
    zips(c, t, 5, 60, 600, 1020, 1300, 800, HOTC, 13, 0.7, 0.04, 6)
    if t >= T_STATION:
        text(c, "SPACE STATION", W / 2, 760, 56, WHITE, seg(t, T_STATION, T_STATION + 0.25))
    if t >= T_400:
        text(c, "≈ 400 km UP", W / 2, 860, 70, HOTC, seg(t, T_400, T_400 + 0.25))
    cap(c, "INSIDE THE HOT AIR", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_layers), (S[2] - 0.04, sc_rays), (S[3] - 0.04, sc_compare),
          (S[4] - 0.04, sc_freeze), (S[5] - 0.04, sc_iss)]


def cues():
    return sorted([(0.02, "open"), (T_FREEZE, "no"), (S[1] - 0.04, "cut"), (T_600, "land"), (S[2] - 0.04, "cut"),
                   (T_FAST, "pick"), (S[3] - 0.04, "cut"), (T_TEMP, "ding"), (S[4] - 0.04, "cut"), (T_LOSE, "ding2"),
                   (S[5] - 0.04, "cut"), (T_400, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=(T_TEMP - 0.8, T_TEMP + 0.1), hush=(T_FREEZE - 0.1, T_FREEZE + 0.4),
    sheet=[0.0, T_FREEZE + 0.5, T_THERMO + 0.5, T_600 + 0.6, T_MOL + 0.4, T_FAST + 0.5, T_MOVE + 0.4, T_MANY + 0.5, T_TOUCH + 0.4, T_LOSE + 0.6, T_400 + 0.5])
