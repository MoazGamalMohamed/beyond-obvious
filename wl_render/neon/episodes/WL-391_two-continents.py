# -*- coding: utf-8 -*-
"""WL-391 "Why Can Divers Touch Two Tectonic Plates Here?" -- Apr 23 2027, A slot. Neon kit episode.

Spine: hook (a crack in Iceland where divers touch two tectonic plates at once) -> name (Silfra: North American plate
one side, Eurasian plate the other) -> pulling apart ~2 cm/yr, about half as fast as fingernails grow -> filled with
glacier meltwater filtered through lava rock for decades -> visibility > 100 m -> 2-4 °C all year, drysuits.
CORRECTION: slate title said "two continents"; Silfra sits between two tectonic PLATES (both under Iceland), not
two continents, so the voice and title say "tectonic plates". Slug kept.
"""
SPEC = {
    "id": "WL-391", "slug": "two-continents",
    "title": "Why Can Divers Touch Two Tectonic Plates Here? 🤿",
    "lines": ["In Iceland, there's a crack in the ground where divers can touch two tectonic plates at once.",
              "It's called Silfra. On one side, the North American plate. On the other, the Eurasian plate.",
              "They're pulling apart by about two centimeters a year, about half as fast as your fingernails grow.",
              "The crack is filled with glacier meltwater that has filtered through lava rock for decades.",
              "It's so clear you can see more than a hundred meters underwater.",
              "It stays two to four degrees Celsius all year, so divers wear drysuits.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "say": {1: "It's called Sillfra. On one side, the North American plate. On the other, the Eurasian plate."},
    "sources": ["Silfra fissure, Thingvellir National Park, Iceland: rift between the North American and Eurasian plates (Thingvellir NP)",
                "Spreading ~2 cm/yr across the rift (Thingvellir NP; USGS); fingernails grow ~3.5 mm/month (~4 cm/yr)",
                "Water = Langjokull glacier meltwater filtered through porous lava for ~30-100 years; visibility > 100 m; 2-4 °C year-round (Thingvellir NP)"],
    "next_tease": "WHAT IF YOU STOOD UNDER THE TALLEST WATERFALL?",
}

import os, sys, math
import numpy as np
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


T_CRACK = CW("crack", S[0], S[0] + 1.4)
T_TOUCH = CW("touch", S[0], S[0] + 3.2)
T_PLATES = CW("plates", S[0] + 3.0, S[0] + 4.3)
T_NA = CW("north", S[1], S[1] + 2.2)
T_EU = CW("eurasian", S[1] + 3.0, S[1] + 4.6)
T_PULL = CW("pulling", S[2], S[2] + 0.1)
T_CM = CW("centimeters", S[2], S[2] + 1.6)
T_NAIL = CW("fingernails", S[2] + 3.0, S[2] + 4.8)
T_GLAC = CW("glacier", S[3], S[3] + 1.1)
T_LAVA = CW("lava", S[3] + 2.0, S[3] + 3.4)
T_DEC = CW("decades", S[3] + 3.0, S[3] + 4.4)
T_CLEAR = CW("clear", S[4], S[4] + 0.3)
T_HUND = CW("hundred", S[4] + 1.0, S[4] + 2.0)
T_DEG = CW("degrees", S[5], S[5] + 1.0)
T_DRY = CW("dry", S[5] + 2.5, S[5] + 3.9)

NA = CYAN; EU = GOLD; H2O = (90, 230, 220); ROCKC = (70, 60, 90)


def walls(c, t, gap=220, a=1.0, cx=W / 2, top=560, bot=1800):
    """the fissure: two jagged rock walls, North American (left) and Eurasian (right), clear water between"""
    sh = skia.GradientShader.MakeLinear([(0, top), (0, bot)], [col((20, 90, 110)), col((5, 25, 40))])
    c.drawRect(skia.Rect.MakeLTRB(cx - gap / 2 - 40, top, cx + gap / 2 + 40, bot), skia.Paint(Shader=sh))
    for side, colr in ((-1, NA), (1, EU)):
        pts = [(cx + side * gap / 2, top)]
        for i in range(1, 12):
            y = top + (bot - top) * i / 11
            pts.append((cx + side * (gap / 2 + 26 * math.sin(i * 2.1 + side)), y))
        outer = cx + side * (W * 0.75)
        p = poly(*(pts + [(outer, bot), (outer, top)]))
        fill(c, p, ROCKC, 0.95 * a)
        stroke(c, poly(*pts, close=False), colr, 6, a, 0.9)


def diver(c, x, y, t, s=1.0, a=1.0, reach=1.0):
    """a diver hanging upright in the crack, both arms out to the walls"""
    tank = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 30 * s, y - 210 * s, x + 30 * s, y - 90 * s), 20 * s, 20 * s); p = skia.Path(); p.addRRect(tank)
    stroke(c, p, DIM, 4 * s, a, 0.3)
    watt(c, x, y, s, t, a=a, glow=0.3, arm=(x + 140 * s * reach, y - 150 * s))
    c.save(); c.translate(2 * x, 0); c.scale(-1, 1)
    N.character(c, x, y, s, t, a, arm=(x + 140 * s * reach, y - 150 * s))
    c.restore()
    fill(c, poly((x - 26 * s, y), (x - 60 * s, y + 40 * s), (x - 10 * s, y + 40 * s)), H2O, 0.8 * a)   # fins
    fill(c, poly((x + 26 * s, y), (x + 60 * s, y + 40 * s), (x + 10 * s, y + 40 * s)), H2O, 0.8 * a)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 34 * s, y - 252 * s, x + 34 * s, y - 222 * s), 12 * s, 12 * s); m = skia.Path(); m.addRRect(r)
    stroke(c, m, H2O, 4 * s, a, 0.6)                                          # mask
    for i in range(4):
        by = y - 270 * s - ((t * 120 + i * 70) % 300)
        stroke(c, circle(x + 20 * s + 6 * math.sin(t * 3 + i), by, 6 + i % 2 * 3), H2O, 2, 0.6 * a, 0.2)


def sc_hook(c, t):
    stage(c, t, ground=False)
    walls(c, t, 300)
    diver(c, W / 2, 1320, t, 1.0)
    for side, colr in ((-1, NA), (1, EU)):
        ring(c, W / 2 + side * 150, 1170, t, T_TOUCH, 70, colr)
    text(c, "ICELAND", W / 2, 1880, 40, DIM, 1.0, wt_="ExtraBold")
    cap(c, "TOUCH TWO", t, -0.4, S[1] - 0.08, 300, 104, WHITE)
    cap(c, "TECTONIC PLATES", t, -0.4, S[1] - 0.08, 428, 100, H2O)


def sc_names(c, t):
    stage(c, t, ground=False)
    with cam(c, 0.9, W / 2, 1100, 0, t):
        walls(c, t, 300, top=560, bot=2000)
        diver(c, W / 2, 1320, t, 1.0)
    a1 = seg(t, T_NA - 0.2, T_NA + 0.1); a2 = seg(t, T_EU - 0.2, T_EU + 0.1)
    text(c, "NORTH", 170, 820, 56, NA, a1); text(c, "AMERICAN", 170, 890, 56, NA, a1); text(c, "PLATE", 170, 960, 56, NA, a1)
    text(c, "EURASIAN", 910, 820, 56, EU, a2); text(c, "PLATE", 910, 890, 56, EU, a2)
    cap(c, "SILFRA", t, S[1], S[2] - 0.08, 330, 130, H2O)


def sc_speed(c, t):
    stage(c, t, ground=False)
    g = 220 + 90 * eout(seg(t, T_PULL - 0.1, T_CM + 0.4))
    with cam(c, 1.0, W / 2, 900, 0, t):
        walls(c, t, g, top=560, bot=1240)
    for side in (-1, 1):
        x = W / 2 + side * (g / 2 + 70)
        stroke(c, line((x, 900), (x + side * 90, 900)), WHITE, 6, seg(t, T_PULL, T_PULL + 0.3), 0.6)
        stroke(c, poly((x + side * 70, 880), (x + side * 92, 900), (x + side * 70, 920), close=False), WHITE, 6, seg(t, T_PULL, T_PULL + 0.3), 0.6)
    PX = 110                                                     # px per cm: bars to scale
    y1, y2 = 1380, 1580
    k1 = eout(seg(t, T_CM - 0.2, T_CM + 0.3)); k2 = eout(seg(t, T_NAIL - 0.2, T_NAIL + 0.3))
    fill(c, poly((150, y1 - 24), (150 + 2 * PX * k1, y1 - 24), (150 + 2 * PX * k1, y1 + 24), (150, y1 + 24)), H2O, 0.85)
    text(c, "PLATES: ~2 cm A YEAR", W / 2, y1 + 64, 46, H2O, k1, wt_="ExtraBold")
    fill(c, poly((150, y2 - 24), (150 + 4 * PX * k2, y2 - 24), (150 + 4 * PX * k2, y2 + 24), (150, y2 + 24)), PINK, 0.85)
    text(c, "FINGERNAILS: ~4 cm A YEAR", W / 2, y2 + 64, 46, PINK, k2, wt_="ExtraBold")
    cap(c, "PULLING APART", t, S[2], S[3] - 0.08, 330, 108, WHITE)


def sc_filter(c, t):
    stage(c, t, ground=False)
    # glacier at the top left, porous lava rock, water seeping through into the crack at the right
    gl = poly((-20, 560), (520, 560), (440, 700), (-20, 720))
    fill(c, gl, (220, 240, 255), 0.5); stroke(c, gl, WHITE, 5, 1.0, 0.6)
    text(c, "GLACIER", 220, 640, 50, (30, 40, 70), seg(t, T_GLAC - 0.2, T_GLAC + 0.1))
    rk = poly((-20, 720), (440, 700), (W + 20, 820), (W + 20, 1500), (-20, 1500))
    fill(c, rk, ROCKC, 0.9); stroke(c, rk, (140, 120, 170), 4, 1.0, 0.4)
    rs = np.random.RandomState(6)
    for i in range(60):                                         # pores in the lava
        stroke(c, circle(rs.uniform(30, 1050), rs.uniform(790, 1460), rs.uniform(6, 16)), (140, 120, 170), 2, 0.5, 0.0)
    k = seg(t, S[3] + 0.3, T_DEC + 0.4)
    for j in range(9):
        p = skia.Path(); p.moveTo(80 + j * 45, 720)
        p.cubicTo(300 + j * 40, 900 + j * 20, 500 + j * 30, 1200, 880, 1380 + j * 6)
        stroke(c, p, H2O, 4, 0.8, 0.8, dash=[6, 18], phase=-t * 60, trim=(0, max(0.004, k)))
    fill(c, poly((820, 1500), (980, 1500), (980, 1380), (820, 1380)), H2O, 0.4 * k)
    text(c, "LAVA ROCK", 260, 1330, 56, WHITE, seg(t, T_LAVA - 0.2, T_LAVA + 0.1))
    text(c, "FILTERED FOR DECADES", W / 2, 1640, 58, H2O, seg(t, T_DEC - 0.3, T_DEC))
    cap(c, "NATURE'S FILTER", t, S[3], S[4] - 0.08, 330, 104, WHITE)


def sc_clear(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 560), (0, H)], [col((20, 110, 130)), col((5, 30, 50))])
    c.drawRect(skia.Rect.MakeLTRB(0, 560, W, H), skia.Paint(Shader=sh))
    # perspective tunnel down the crack: lines converge to a far vanishing point
    vx, vy = W / 2, 900
    for side in (-1, 1):
        for y0 in (600, 1800):
            stroke(c, line((W / 2 + side * 560, y0), (vx + side * 40, vy + (y0 - 1200) * 0.08)), DIM, 4, 0.7, 0.3)
    k = eout(seg(t, T_CLEAR - 0.2, T_HUND + 0.4))
    diver(c, W / 2 - 300, 1700, t, 0.7)
    for i, d in enumerate((25, 50, 75, 100)):
        u = 1 - d / 115
        yy = lerp(vy, 1500, u); xx = lerp(vx, W / 2 + 120, u)
        if k > d / 110:
            fill(c, circle(xx, yy, 10 * u + 3), WHITE, 0.9)
            text(c, "%d m" % d, xx + 80 * u + 40, yy, 40 + 26 * u, WHITE, 0.9, wt_="ExtraBold")
    text(c, "100+ m VISIBILITY", W / 2, 680, 62, H2O, seg(t, T_HUND, T_HUND + 0.3))
    cap(c, "CRYSTAL CLEAR", t, S[4], S[5] - 0.08, 330, 110, WHITE)


def sc_cold(c, t):
    stage(c, t, ground=False)
    walls(c, t, 300)
    diver(c, W / 2, 1320, t, 1.0)
    tx, y0, y1 = 860, 1700, 1300
    stroke(c, line((tx, y0), (tx, y1)), WHITE, 26, 1.0, 0.3)
    fill(c, circle(tx, y0 + 22, 30), CYAN, 1.0)
    stroke(c, line((tx, y0), (tx, y0 - 60 * seg(t, S[5], T_DEG))), CYAN, 14, 1.0, 0.8)
    text(c, "2-4 °C", 860, 1220, 70, CYAN, seg(t, T_DEG - 0.2, T_DEG + 0.1))
    text(c, "DRYSUIT", 240, 1460, 50, WHITE, seg(t, T_DRY - 0.2, T_DRY + 0.1))
    cap(c, "ICE COLD, ALL YEAR", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_names), (S[2] - 0.04, sc_speed), (S[3] - 0.04, sc_filter),
          (S[4] - 0.04, sc_clear), (S[5] - 0.04, sc_cold)]


def cues():
    return sorted([(0.02, "open"), (T_TOUCH, "ding"), (S[1] - 0.04, "cut"), (T_NA, "pick"), (T_EU, "pick"),
                   (S[2] - 0.04, "cut"), (T_CM, "ding"), (T_NAIL, "ding2"), (S[3] - 0.04, "cut"), (T_DEC, "land"),
                   (S[4] - 0.04, "cut"), (T_HUND, "land"), (S[5] - 0.04, "cut"), (T_DEG, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "Em")],
    riser=(T_CLEAR, T_HUND), hush=(T_DEG - 0.05, T_DEG + 0.5),
    sheet=[0.0, T_TOUCH + 0.4, T_NA + 0.4, T_EU + 0.4, T_CM + 0.4, T_NAIL + 0.4, T_LAVA, T_DEC + 0.4, T_HUND + 0.5,
           T_DEG + 0.3, T_DRY + 0.3])
