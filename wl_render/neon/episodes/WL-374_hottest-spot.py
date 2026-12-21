# -*- coding: utf-8 -*-
"""WL-374 "What If You Stood on the Hottest Ground on Earth?" -- Apr 14 2027, B slot (R). Neon kit episode.

Spine: hook (the hottest ground ever measured from space: 70.7 °C, Lut Desert, Iran) -> hot enough to cook an
egg on the surface (egg white sets ~62-65 °C) -> the hottest patch: Gandom Beryan, a black lava plateau, the name
means 'toasted wheat' -> why: dark rock soaks up sunlight, no water, no shade -> record: hottest place on Earth in
5 of the 7 years studied -> payoff/value: weather thermometers sit in the shade ~2 m up, so the ground you stand
on can be far hotter than the forecast.
New for this episode: a thermal-camera 'switch' (the neon desert flips to a false-colour heat map with a scale bar).
Slate fact kept: 70.7 °C, MODIS 2005 (Mildrexler et al. 2011). Slate line "even bacteria are scarce" dropped (not
well sourced). Later re-analysis (Zhao et al. 2021) reported up to ~80.8 °C; not used on screen.
"""
SPEC = {
    "id": "WL-374", "slug": "hottest-spot",
    "title": "What If You Stood on the Hottest Ground on Earth? 🏜️",
    "lines": ["The hottest ground ever measured from space hit seventy point seven degrees Celsius, in the Lut Desert of Iran.",
              "That's hot enough to cook an egg, right on the rock.",
              "The hottest patch is a black lava plateau. Its name, Gandom Beryan, means toasted wheat.",
              "Dark stone soaks up sunlight, and there's no water and no shade to cool it down.",
              "Satellites found it was the hottest place on Earth in five of the seven years they checked.",
              "Weather stations measure air temperature, in the shade. The ground under your feet can be far hotter.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "say": {2: "The hottest patch is a black lava plateau. Its name, Gandome Berian, means toasted wheat."},
    "sources": ["Max land-surface temperature 70.7 °C, Lut Desert, 2005 (MODIS; Mildrexler, Zhao & Running 2011, BAMS)",
                "Lut hottest in 5 of 7 years 2003-2009 (Mildrexler et al. 2011; NASA Earth Observatory 'Hottest Spot on Earth?')",
                "Gandom Beryan ('toasted wheat'), dark lava plateau in the Lut (NASA Earth Observatory)",
                "Egg white sets at ~62-65 °C",
                "Air temperature is measured ~1.25-2 m above ground in a shaded screen (WMO guide No. 8)"],
    "next_tease": "WHY DO CATS' EYES GLOW IN THE DARK?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SPACE = CW("space", S[0], S[0] + 1.8)
T_70 = CW("70", S[0], S[0] + 2.8)
T_LUT = CW("lut", S[0], S[0] + 5.0)
T_EGG = CW("egg", S[1], S[1] + 1.4)
T_ROCK = CW("rock", S[1], S[1] + 2.4)
T_BLACK = CW("black", S[2], S[2] + 1.0)
T_NAME = CW("name", S[2], S[2] + 2.4)
T_WHEAT = CW("wheat", S[2], S[2] + 4.8)
T_DARK = CW("dark", S[3], S[3] + 0.3)
T_WATER = CW("water", S[3], S[3] + 2.6)
T_SHADE = CW("shade", S[3], S[3] + 3.4)
T_HOTP = CW("hottest", S[4], S[4] + 1.6)
T_FIVE = CW("five", S[4], S[4] + 3.0)
T_SEVEN = CW("seven", S[4], S[4] + 3.6)
T_AIR = CW("air", S[5], S[5] + 1.4)
T_FEET = CW("feet", S[5], S[5] + 3.2)
T_FAR = CW("far", S[5], S[5] + 3.6)

SAND = (255, 170, 90)
LAVA = (110, 90, 120)
HEAT = [(40, 40, 160), (120, 40, 200), (230, 40, 120), (255, 110, 40), (255, 220, 80), (255, 255, 220)]


def heatcol(v):
    v = clamp(v) * (len(HEAT) - 1); i = min(int(v), len(HEAT) - 2); f = v - i
    return tuple(int(lerp(HEAT[i][j], HEAT[i + 1][j], f)) for j in range(3))


def dunes(c, t, a=1.0, thermal=0.0, y0=1150):
    """layered desert: dune ridges and a dark plateau; thermal 0..1 swaps to false-colour heat"""
    layers = [(y0, 60, 0.004, 0.45), (y0 + 170, 80, 0.006, 0.6), (y0 + 360, 70, 0.005, 0.85)]
    for j, (yy, amp, fr, hv) in enumerate(layers):
        p = skia.Path(); p.moveTo(-20, H + 20)
        for i in range(41):
            x = -20 + (W + 40) * i / 40
            p.lineTo(x, yy - amp * (0.5 + 0.5 * math.sin(x * fr * 6.28 / 6 + j * 1.3)))
        p.lineTo(W + 20, H + 20); p.close()
        cc = tuple(int(lerp(SAND[k], heatcol(hv)[k], thermal)) for k in range(3))
        fill(c, p, cc, (0.18 + 0.1 * j) * a)
        q = skia.Path()
        for i in range(41):
            x = -20 + (W + 40) * i / 40
            yv = yy - amp * (0.5 + 0.5 * math.sin(x * fr * 6.28 / 6 + j * 1.3))
            (q.moveTo if i == 0 else q.lineTo)(x, yv)
        stroke(c, q, cc, 5, a, 0.8)


def sunburst(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.6, (255, 200, 80), 0.35 * a)
    fill(c, circle(x, y, r), (255, 210, 90), a)
    for i in range(12):
        th = i * math.pi / 6 + t * 0.3
        stroke(c, line((x + math.cos(th) * r * 1.3, y + math.sin(th) * r * 1.3), (x + math.cos(th) * r * 1.7, y + math.sin(th) * r * 1.7)), (255, 210, 90), 6, a, 0.8)


def sat(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = poly((-30, -24), (30, -24), (30, 24), (-30, 24))
    fill(c, body, DIM, a); stroke(c, body, WHITE, 3 / s, a, 0.5)
    for d in (-1, 1):
        pnl = poly((d * 40, -18), (d * 130, -18), (d * 130, 18), (d * 40, 18))
        fill(c, pnl, CYAN, 0.4 * a); stroke(c, pnl, CYAN, 3 / s, a, 0.6)
        stroke(c, line((d * 30, 0), (d * 40, 0)), WHITE, 3 / s, a, 0.3)
    fill(c, circle(0, 34, 10), WHITE, a)
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    sunburst(c, 860, 640, 70, t)
    # thermal switch: the desert flips to a heat map as the satellite scans
    th = smooth(seg(t, T_SPACE - 0.3, T_SPACE + 0.5)) if t > 0.3 else 0.0
    th = max(th, 0.0)
    dunes(c, t, 1.0, th)
    sx = 300 + 40 * math.sin(t * 0.6)
    sat(c, sx, 600, 0.9)
    beam = poly((sx - 10, 640), (sx + 10, 640), (sx + 220, 1180), (sx - 220, 1180))
    fill(c, beam, CYAN, 0.10 + 0.05 * math.sin(t * 6))
    # heat scale bar
    for i in range(30):
        fill(c, poly((120 + i * 28, 1820), (148 + i * 28, 1820), (148 + i * 28, 1850), (120 + i * 28, 1850)), heatcol(i / 29), th)
    text(c, "COOL", 140, 1780, 30, DIM, th, wt_="ExtraBold"); text(c, "HOT", 940, 1780, 30, DIM, th, wt_="ExtraBold")
    text(c, "70.7 °C", W / 2, 860, 120, (255, 240, 200), 1.0, 0.95 + 0.05 * math.sin(t * 3))
    text(c, "THE GROUND ITSELF", W / 2, 965, 48, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_LUT - 0.1:
        text(c, "LUT DESERT, IRAN", W / 2, 1680, 56, SAND, seg(t, T_LUT - 0.1, T_LUT + 0.2))
    cap(c, "EARTH'S HOTTEST GROUND", t, -0.4, S[1] - 0.08, 330, 76, WHITE)


def egg(c, x, y, s, k, t, a=1.0):
    """fried egg: white spreads and goes opaque as it cooks (k 0..1)"""
    p = skia.Path()
    for i in range(37):
        th = 2 * math.pi * i / 36
        rr = s * (1 + 0.12 * math.sin(th * 3 + 1) + 0.08 * math.sin(th * 5))
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(th) * rr * 1.25, y + math.sin(th) * rr * 0.75)
    p.close()
    fill(c, p, WHITE, (0.25 + 0.65 * k) * a); stroke(c, p, WHITE, 5, a, 0.6)
    fill(c, circle(x + s * 0.1, y - s * 0.1, s * 0.38), GOLD, a); stroke(c, circle(x + s * 0.1, y - s * 0.1, s * 0.38), (255, 230, 150), 4, a, 0.6)
    for i in range(3):
        ph = (t * 0.8 + i / 3) % 1.0
        xx = x - s + i * s
        stroke(c, line((xx, y - s * 0.9 - ph * 120), (xx + 10 * math.sin(t * 5 + i), y - s * 0.9 - ph * 120 - 40)), WHITE, 4, (1 - ph) * 0.6 * k * a, 0.4)


def sc_egg(c, t):
    stage(c, t, ground=False)
    rock = poly((80, 1500), (240, 1180), (860, 1140), (1010, 1480), (1000, 1700), (90, 1720))
    fill(c, rock, LAVA, 0.55); stroke(c, rock, (180, 150, 190), 6, 1.0, 0.5)
    k = smooth(seg(t, T_EGG - 0.2, T_ROCK + 0.8))
    egg(c, W / 2, 1360, 150, k, t)
    # thermometer gauge: 63 °C mark vs 70.7 °C
    gx = 140
    stroke(c, line((gx, 1040), (gx, 520)), WHITE, 4, 0.6, 0.2)
    for v, lab, cc in ((63, "EGG WHITE SETS ≈ 63 °C", WHITE), (70.7, "THE ROCK: 70.7 °C", RED)):
        y = 1040 - (v - 50) / 30 * 520
        stroke(c, line((gx - 20, y), (gx + 20, y)), cc, 5, seg(t, S[1], S[1] + 0.3), 0.6)
        text(c, lab, gx + 30 + 330, y, 48, cc, seg(t, S[1] + (0.0 if v > 70 else 0.4), S[1] + (0.3 if v > 70 else 0.7)), wt_="ExtraBold")
    cap(c, "IT COOKS AN EGG", t, S[1], S[2] - 0.08, 330, 90, WHITE)


def sc_plateau(c, t):
    stage(c, t, ground=False)
    # aerial/oblique: black plateau with a wheat-ear motif
    plat = poly((60, 1500), (200, 1180), (880, 1160), (1020, 1480))
    fill(c, plat, (30, 26, 40), 0.9); stroke(c, plat, (180, 150, 190), 6, seg(t, S[2], S[2] + 0.4), 0.7)
    for i in range(18):
        x = 140 + (i % 6) * 150 + 30 * math.sin(i); y = 1240 + (i // 6) * 80
        fill(c, circle(x, y, 10 + 5 * (i % 3)), (70, 60, 80), 0.8)
    if t >= T_BLACK:
        text(c, "BLACK LAVA PLATEAU", W / 2, 1640, 56, (200, 170, 220), seg(t, T_BLACK, T_BLACK + 0.3))
    if t >= T_NAME - 0.1:
        a = seg(t, T_NAME - 0.1, T_NAME + 0.2)
        text(c, "GANDOM BERYAN", W / 2, 640, 84, SAND, a)
    if t >= T_WHEAT - 0.2:
        a = seg(t, T_WHEAT - 0.2, T_WHEAT + 0.1)
        text(c, "= 'TOASTED WHEAT'", W / 2, 740, 56, GOLD, a)
        # wheat ear
        cx, cy = W / 2, 960
        stroke(c, line((cx, cy + 150), (cx, cy - 120)), GOLD, 5, a, 0.5)
        for j in range(5):
            yy = cy - 90 + j * 40
            for d in (-1, 1):
                g = skia.Path(); g.addOval(skia.Rect.MakeLTRB(cx + d * 6 - 16 + d * 14, yy - 28, cx + d * 6 + 16 + d * 14, yy + 6))
                fill(c, g, (200, 120, 40), 0.6 * a); stroke(c, g, GOLD, 4, a, 0.6)
    cap(c, "THE BLACK HEART", t, S[2], S[3] - 0.08, 330, 90, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    sunburst(c, 220, 560, 60, t)
    # sunlight arrows pouring into a dark slab; reflected arrows almost none
    slab = poly((100, 1300), (980, 1300), (980, 1460), (100, 1460))
    th = smooth(seg(t, T_DARK, T_SHADE + 0.6))
    fill(c, slab, tuple(int(lerp(40, heatcol(0.9)[k], th)) for k in range(3)), 0.85); stroke(c, slab, (180, 150, 190), 5, 1.0, 0.5)
    for i in range(7):
        ph = ((t - S[3]) * 0.9 + i / 7) % 1.0
        x0, y0 = 300 + i * 100, 640
        x1, y1 = x0 + 120, 1290
        px, py = lerp(x0, x1, ph), lerp(y0, y1, ph)
        stroke(c, line((px - 30, py - 160), (px, py)), GOLD, 6, 0.9 * seg(t, S[3], S[3] + 0.3), 0.8)
    # crossed-out water drop and tree
    for x, kind, tt in ((300, "drop", T_WATER), (780, "tree", T_SHADE)):
        if t < tt - 0.2: continue
        a = seg(t, tt - 0.2, tt + 0.1); y = 1640
        if kind == "drop":
            d = skia.Path(); d.moveTo(x, y - 70); d.cubicTo(x + 50, y - 10, x + 45, y + 40, x, y + 40); d.cubicTo(x - 45, y + 40, x - 50, y - 10, x, y - 70)
            stroke(c, d, CYAN, 6, a, 0.7)
        else:
            stroke(c, line((x, y + 40), (x, y - 10)), (170, 120, 80), 8, a, 0.4)
            stroke(c, circle(x, y - 50, 50), (120, 220, 120), 6, a, 0.6)
        stroke(c, line((x - 70, y - 80), (x + 70, y + 60)), RED, 8, a, 0.8)
        text(c, "NO WATER" if kind == "drop" else "NO SHADE", x, y + 120, 42, WHITE, a, wt_="ExtraBold")
    cap(c, "DARK ROCK, FULL SUN", t, S[3], S[4] - 0.08, 330, 84, WHITE)


def sc_record(c, t):
    stage(c, t, ground=False)
    # 7 yearly trophies: 5 lit gold, 2 dim
    yrs = ["2003", "2004", "2005", "2006", "2007", "2008", "2009"]
    win = [1, 1, 0, 1, 1, 0, 1]                 # order illustrative (no year labels): 5 of 7 years
    for i, y in enumerate(yrs):
        x = 120 + i * 140
        ki = seg(t, S[4] + 0.2 + i * 0.25, S[4] + 0.45 + i * 0.25)
        h = 260 if win[i] else 140
        lit = win[i] and t >= T_FIVE - 0.2
        cc = GOLD if lit else DIM
        b = poly((x - 45, 1300), (x + 45, 1300), (x + 45, 1300 - h * ki), (x - 45, 1300 - h * ki))
        fill(c, b, cc, 0.35 if lit else 0.15); stroke(c, b, cc, 5, max(ki, 0.01), 0.8 if lit else 0.2)
        if win[i]:
            text(c, "LUT", x, 1300 - h * ki - 40, 30, cc, ki, wt_="ExtraBold")
    if t >= T_FIVE - 0.1:
        b = seg(t, T_FIVE - 0.1, T_FIVE + 0.2)
        text(c, "HOTTEST ON EARTH", W / 2, 640, 66, GOLD, b)
        text(c, "5 OF 7 YEARS", W / 2, 750, 90, WHITE, b, 0.9 + 0.1 * back(b))
    text(c, "SATELLITE SURVEY, 2003-2009", W / 2, 1400, 36, DIM, seg(t, S[4], S[4] + 0.3), wt_="ExtraBold")
    cap(c, "A REPEAT CHAMPION", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_feet(c, t):
    stage(c, t)
    # a weather-station box on a pole (in shade) vs the ground: two readings
    x = 760
    stroke(c, line((x, G), (x, G - 380)), WHITE, 6, 1.0, 0.4)
    box = poly((x - 70, G - 380), (x + 70, G - 380), (x + 70, G - 480), (x - 70, G - 480))
    fill(c, box, WHITE, 0.2); stroke(c, box, WHITE, 5, 1.0, 0.5)
    for j in range(4):
        stroke(c, line((x - 60, G - 400 - j * 22), (x + 60, G - 400 - j * 22)), WHITE, 3, 0.6, 0.2)
    roof = poly((x - 90, G - 480), (x + 90, G - 480), (x, G - 540))
    stroke(c, roof, WHITE, 5, 1.0, 0.4)
    watt(c, 320, G, 1.0, t, look=0.4)
    k = smooth(seg(t, T_FEET - 0.3, T_FAR + 0.4))
    glow_blob(c, 320, G + 20, 260, RED, 0.5 * k)
    stroke(c, line((-20, G), (W + 20, G)), heatcol(0.5 + 0.45 * k), 8, 1.0, 1.0)
    if t >= T_AIR - 0.2:
        a = seg(t, T_AIR - 0.2, T_AIR + 0.1)
        text(c, "AIR, IN SHADE", x, G - 640, 44, CYAN, a, wt_="ExtraBold")
        text(c, "~2 m UP", x, G - 580, 38, DIM, a, wt_="ExtraBold")
    if t >= T_FEET - 0.1:
        a = seg(t, T_FEET - 0.1, T_FEET + 0.2)
        text(c, "THE GROUND", 320, G + 100, 50, RED, a)
        text(c, "CAN BE FAR HOTTER", W / 2, G + 230, 60, WHITE, seg(t, T_FAR, T_FAR + 0.3))
    cap(c, "CHECK THE GROUND", t, S[5], S[6] - 0.02, 330, 90, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_egg), (S[2] - 0.04, sc_plateau), (S[3] - 0.04, sc_why),
          (S[4] - 0.04, sc_record), (S[5] - 0.04, sc_feet)]


def cues():
    return sorted([(0.02, "open"), (T_70, "ding"), (S[1] - 0.04, "cut"), (T_ROCK, "land"), (S[2] - 0.04, "cut"),
                   (T_WHEAT, "ding2"), (S[3] - 0.04, "cut"), (T_SHADE, "no"), (S[4] - 0.04, "cut"), (T_FIVE, "ding"),
                   (S[5] - 0.04, "cut"), (T_FAR, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "G"), (S[1], S[2], "C"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_FIVE - 0.8, T_FIVE + 0.1), hush=(T_FAR - 0.1, T_FAR + 0.5),
    sheet=[0.0, T_LUT + 0.6, T_ROCK + 0.6, T_WHEAT + 0.6, T_SHADE + 0.6, T_SEVEN + 0.8, T_AIR + 0.5, T_FAR + 0.6])
