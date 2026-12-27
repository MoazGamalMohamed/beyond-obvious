# -*- coding: utf-8 -*-
"""WL-368 "What If Humans Could Eat Sunlight Like Plants?" -- Apr 11 2027, B slot. Neon kit episode.

Spine: hook (leaf-skin in the sun all day covers only ~2% of your calories) -> plants turn ~1% of sunlight into food ->
1 m2 facing the Sun gets ~5 kWh a day; 1% of that ~43 kcal, about one small cookie -> 2,000 kcal needs ~50 m2 of skin
-> the floor of a small apartment; that is why plants are built like solar panels.
Slate said "a skin area like a tennis court"; with its own numbers (1%, ~5 kWh/m2/day) 2,000 kcal needs ~47 m2,
not a tennis court (~260 m2). Corrected to "about fifty square meters".
"""
SPEC = {
    "id": "WL-368", "slug": "human-photosynthesis",
    "title": "What If Humans Could Eat Sunlight Like Plants? ☀️",
    "lines": ["If your skin made food from sunlight like a leaf, a whole sunny day would cover only about two percent of your calories.",
              "Plants turn only about one percent of sunlight into food.",
              "A square meter of skin facing the Sun all day soaks up about five kilowatt-hours.",
              "One percent of that is around forty calories. About one small cookie.",
              "To get two thousand calories a day, you'd need about fifty square meters of skin.",
              "That's why plants are built like solar panels: wide, flat, and standing still all day.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Typical photosynthetic efficiency of crops/plants in the field ~1% of incident sunlight (Zhu, Long & Ort 2008, Curr Opin Biotech; 1-2%)",
                "Daily solar energy on a sun-facing m2 in a sunny place ~5 kWh (~18 MJ) (NREL solar resource data)",
                "1% of 5 kWh = 0.05 kWh = 43 kcal; 2,000 kcal / 43 kcal ~ 47 m2; 43/2,000 ~ 2%",
                "Small cookie ~40-50 kcal (USDA FoodData Central)"],
    "next_tease": "WHY IS THE HOTTEST AIR ON EARTH SO COLD?",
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


T_LEAF = CW("leaf", S[0], S[0] + 2.4)
T_SUNNY = CW("sunny", S[0], S[0] + 3.6)
T_2 = CW("2", S[0], S[0] + 5.5)
T_CAL = CW("calories", S[0], S[0] + 6.6)
T_PLANT = CW("plants", S[1], S[1])
T_1 = CW("1", S[1], S[1] + 1.1)
T_FOOD = CW("food", S[1], S[1] + 2.6)
T_SQ = CW("square", S[2], S[2] + 0.1)
T_SUN = CW("sun", S[2], S[2] + 1.8)
T_5 = CW("5", S[2], S[2] + 3.9)
T_40 = CW("40", S[3], S[3] + 1.2)
T_COOK = CW("cookie", S[3], S[3] + 3.6)
T_2000 = CW("2", S[4], S[4] + 0.1)
T_50 = CW("50", S[4], S[4] + 2.9)
T_SKIN = CW("skin", S[4], S[4] + 4.2)
T_PANEL = CW("solar", S[5], S[5] + 1.8)
T_WIDE = CW("wide", S[5], S[5] + 3.4)
T_STILL = CW("still", S[5], S[5] + 4.9)

SUNC = (255, 205, 80)
LEAFC = (110, 225, 120)
COOKIE = (220, 160, 90)


def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.4, SUNC, 0.4 * a)
    for i in range(12):
        ang = i * math.pi / 6 + t * 0.3
        stroke(c, line((x + math.cos(ang) * r * 1.2, y + math.sin(ang) * r * 1.2), (x + math.cos(ang) * r * 1.5, y + math.sin(ang) * r * 1.5)), SUNC, 6, a, 0.9)
    fill(c, circle(x, y, r), SUNC, a)


def meter(c, x, y, w, h, frac, a=1.0, color=LEAFC, label=None):
    """a battery-style meter: how much of your daily food the sun covered"""
    b = skia.Path(); b.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x, y, x + w, y + h), 18, 18))
    stroke(c, b, WHITE, 6, a, 0.6)
    cap_ = skia.Path(); cap_.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + w, y + h * 0.3, x + w + 24, y + h * 0.7), 6, 6))
    fill(c, cap_, WHITE, a)
    if frac > 0:
        f = skia.Path(); f.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + 10, y + 10, x + 10 + (w - 20) * frac, y + h - 10), 10, 10))
        fill(c, f, color, a)


def leaf(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    p = skia.Path(); p.moveTo(0, -120); p.cubicTo(80, -80, 80, 60, 0, 120); p.cubicTo(-80, 60, -80, -80, 0, -120); p.close()
    fill(c, p, LEAFC, 0.25 * a); stroke(c, p, LEAFC, 5, a, 0.8)
    stroke(c, line((0, -110), (0, 150)), LEAFC, 4, a, 0.6)
    for k in range(4):
        yy = -70 + k * 45
        for d in (-1, 1): stroke(c, line((0, yy), (d * 45, yy - 30)), LEAFC, 3, 0.7 * a, 0.3)
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=True)
    sun(c, 860, 600, 90, t)
    watt(c, 360, G, 1.5, t, 1.0, look=0.6)
    for i in range(6):                                       # sunlight arriving on Watt
        ph = (t * 0.8 + i / 6) % 1.0
        x0, y0 = 780, 660; x1, y1 = 420, 1000
        stroke(c, line((lerp(x0, x1, ph), lerp(y0, y1, ph)), (lerp(x0, x1, ph + 0.06), lerp(y0, y1, ph + 0.06))), SUNC, 5, 0.9, 0.9)
    leaf(c, 470, 1040, 0.35, seg(t, T_LEAF - 0.2, T_LEAF + 0.2), 30)
    fr = 0.02 * seg(t, T_SUNNY, T_2 + 0.3)
    meter(c, 140, 1420, 760, 130, max(0.02 * seg(t, 0, 0.2), fr))
    text(c, "2% OF YOUR DAILY FOOD", W / 2, 1650, 58, LEAFC, 1.0)
    cap(c, "A WHOLE DAY OF SUN = 2%", t, -0.4, S[1] - 0.08, 330, 76, WHITE)


def sc_leaf(c, t):
    stage(c, t, ground=False)
    leaf(c, W / 2, 1050, 2.2, 1.0, -20)
    k = seg(t, S[1], T_1 + 0.6)
    for i in range(10):                                      # 100 units of light in (10 arrows of 10)
        x = 140 + i * 90; ph = (t * 0.9 + i * 0.1) % 1.0
        y = lerp(480, 820, ph)
        stroke(c, line((x, y), (x, y + 60)), SUNC, 5, 0.9 * (1 - ph * 0.5), 0.9)
    if t >= T_1:
        a = seg(t, T_1, T_1 + 0.25)
        text(c, "≈ 1%", W / 2, 1450, 130, LEAFC, a, 0.8 + 0.2 * back(seg(t, T_1, T_1 + 0.3)))
        text(c, "OF SUNLIGHT BECOMES FOOD", W / 2, 1570, 50, WHITE, seg(t, T_FOOD - 0.2, T_FOOD + 0.1), wt_="ExtraBold")
    cap(c, "LEAVES ARE NOT EFFICIENT", t, S[1], S[2] - 0.08, 330, 76, WHITE)


def sc_square(c, t):
    stage(c, t, ground=False)
    # the Sun crosses the sky over a 1 m x 1 m patch; the energy counter runs to ~5 kWh
    k = seg(t, S[2], T_5 + 0.4)
    ang = math.pi * (1 - k)
    sx, sy = W / 2 + math.cos(ang) * 400, 1000 - math.sin(ang) * 420
    stroke(c, skia.Path().addArc(skia.Rect.MakeLTRB(W / 2 - 400, 580, W / 2 + 400, 1420), 180, 180), DIM, 3, 0.6, 0.2, dash=[10, 12])
    sun(c, sx, sy, 50, t)
    sq = poly((340, 1060), (740, 1060), (800, 1260), (280, 1260))
    fill(c, sq, (200, 160, 130), 0.35); stroke(c, sq, (255, 200, 170), 5, 1.0, 0.8)
    stroke(c, line((sx, sy), (540, 1160)), SUNC, 4, 0.6, 0.8, dash=[14, 12], phase=-t * 60)
    text(c, "1 m² OF SKIN", W / 2, 1340, 48, (255, 200, 170), seg(t, T_SQ, T_SQ + 0.25), wt_="ExtraBold")
    kwh = 5.0 * seg(t, T_SUN - 0.2, T_5 + 0.3)
    text(c, "≈ %.1f kWh" % kwh, W / 2, 1540, 110, SUNC, seg(t, T_SUN - 0.4, T_SUN - 0.1))
    text(c, "IN ONE SUNNY DAY", W / 2, 1650, 48, WHITE, seg(t, T_5, T_5 + 0.3), wt_="ExtraBold")
    cap(c, "ONE SQUARE METER", t, S[2], S[3] - 0.08, 330, 90, WHITE)


def cookie(c, x, y, r, a=1.0, bite=0.0):
    p = circle(x, y, r)
    if bite > 0:
        bp = circle(x + r * 0.85, y - r * 0.6, r * 0.45 * bite); p = skia.Op(p, bp, skia.kDifference_PathOp)
    fill(c, p, COOKIE, 0.35 * a); stroke(c, p, COOKIE, 7, a, 0.9)
    rs = np.random.RandomState(3)
    for i in range(7):
        ang = rs.uniform(0, 6.28); rr = rs.uniform(0.15, 0.7) * r
        fill(c, circle(x + math.cos(ang) * rr, y + math.sin(ang) * rr, r * 0.08), (90, 55, 35), a)


def sc_cookie(c, t):
    stage(c, t, ground=False)
    k = back(seg(t, T_COOK - 0.4, T_COOK))
    sun(c, W / 2, 1000, lerp(120, 0, seg(t, S[3], T_40)) + 0.01, t, 1.0 - seg(t, T_40 - 0.3, T_40))   # the day's sunlight shrinks
    cookie(c, W / 2, 1000, lerp(50, 230, max(0.0, k)), seg(t, T_40 - 0.3, T_40))                          # ... into a cookie
    text(c, "1% OF 5 kWh", W / 2, 600, 56, SUNC, seg(t, S[3], S[3] + 0.25), wt_="ExtraBold")
    if t >= T_40:
        a = seg(t, T_40, T_40 + 0.25)
        text(c, "≈ 40 kcal", W / 2, 700, 96, WHITE, a)
    if t >= T_COOK:
        text(c, "ABOUT ONE SMALL COOKIE", W / 2, 1400, 60, COOKIE, seg(t, T_COOK, T_COOK + 0.25))
    cap(c, "A WHOLE DAY'S SUN", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def sc_area(c, t):
    stage(c, t, ground=False)
    # to scale, seen from above: 50 squares of 1 m (a 10 x 5 m patch, 92 px per m) and Watt seen from above
    ppm = 92; x0, y0 = W / 2 - 5 * ppm, 820
    k = seg(t, T_50 - 0.6, T_SKIN + 0.2)
    n = int(50 * k)
    for i in range(50):
        r_, q = divmod(i, 10)
        x = x0 + q * ppm; y = y0 + r_ * ppm
        sq = poly((x + 3, y + 3), (x + ppm - 3, y + 3), (x + ppm - 3, y + ppm - 3), (x + 3, y + ppm - 3))
        if i < n:
            fill(c, sq, (255, 200, 170), 0.35); stroke(c, sq, (255, 200, 170), 3, 0.9, 0.5)
        else:
            stroke(c, sq, DIM, 2, 0.3, 0.1)
    dim_arrow(c, x0, x0 + 10 * ppm, y0 + 5 * ppm + 60, "10 m", WHITE, seg(t, T_SKIN, T_SKIN + 0.5), 44)
    # Watt from above: head + shoulders, ~0.45 m wide
    hx, hy = x0 + 0.5 * ppm, y0 - 40
    fill(c, skia.Path().addOval(skia.Rect.MakeLTRB(hx - 0.23 * ppm, hy - 0.12 * ppm, hx + 0.23 * ppm, hy + 0.12 * ppm)), WHITE, 0.9)
    fill(c, circle(hx, hy, 0.1 * ppm), WHITE, 1.0)
    text(c, "YOU", hx + 70, hy, 36, WHITE, 1.0, wt_="ExtraBold")
    text(c, "2,000 kcal A DAY", W / 2, 580, 60, GOLD, seg(t, T_2000 - 0.1, T_2000 + 0.2))
    if t >= T_50:
        text(c, "≈ 50 m² OF SKIN", W / 2, 1550, 84, (255, 200, 170), seg(t, T_50, T_50 + 0.25))
    cap(c, "HOW MUCH SKIN?", t, S[4], S[5] - 0.08, 330, 92, WHITE)


def panel(c, x, y, w, h, a=1.0):
    p = poly((x, y), (x + w, y - h * 0.3), (x + w, y + h * 0.7), (x, y + h))
    fill(c, p, (40, 70, 140), 0.6 * a); stroke(c, p, CYAN, 4, a, 0.7)
    for k in range(1, 4):
        stroke(c, line((x + w * k / 4, y - h * 0.3 * k / 4), (x + w * k / 4, y + h - h * 0.3 * k / 4)), CYAN, 2, 0.5 * a, 0.2)


def sc_panels(c, t):
    stage(c, t, ground=True)
    sun(c, 880, 600, 70, t)
    # a tree: trunk + flat wide layers of leaves, next to a row of solar panels
    tx = 300
    stroke(c, line((tx, G), (tx, 880)), (170, 130, 90), 12, 1.0, 0.5)
    for i, (w, y) in enumerate(((440, 900), (360, 820), (260, 750))):
        a = seg(t, T_WIDE - 0.3 + i * 0.1, T_WIDE + i * 0.1)
        for j in range(int(w / 70)):
            leaf(c, tx - w / 2 + 35 + j * 70, y, 0.28, 0.4 + 0.6 * a, 90 + 10 * math.sin(t + j))
    pa = seg(t, T_PANEL - 0.2, T_PANEL + 0.2)
    for i in range(3):
        panel(c, 620 + i * 130, 1120, 110, 100, pa)
    if t >= T_PANEL:
        text(c, "LEAVES = SOLAR PANELS", W / 2, 1450, 60, LEAFC, seg(t, T_PANEL, T_PANEL + 0.25))
    if t >= T_STILL:
        text(c, "WIDE, FLAT, STANDING STILL", W / 2, 1560, 46, WHITE, seg(t, T_STILL - 0.4, T_STILL - 0.1), wt_="ExtraBold")
    cap(c, "WHY YOU HAVE A MOUTH", t, S[5], S[6] - 0.02, 330, 78, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_leaf), (S[2] - 0.04, sc_square), (S[3] - 0.04, sc_cookie),
          (S[4] - 0.04, sc_area), (S[5] - 0.04, sc_panels)]


def cues():
    return sorted([(0.02, "open"), (T_2, "no"), (S[1] - 0.04, "cut"), (T_1, "ding"), (S[2] - 0.04, "cut"),
                   (T_5, "land"), (S[3] - 0.04, "cut"), (T_COOK, "ding2"), (S[4] - 0.04, "cut"), (T_50, "ding"),
                   (S[5] - 0.04, "cut"), (T_PANEL, "pick")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_50 - 0.8, T_50 + 0.1), hush=(T_2 - 0.1, T_2 + 0.4),
    sheet=[0.0, T_2 + 0.5, T_1 + 0.6, T_FOOD + 0.4, T_SUN + 0.6, T_5 + 0.5, T_COOK + 0.4, T_50 + 0.5, T_SKIN + 0.5, T_PANEL + 0.5, T_STILL + 0.3])
