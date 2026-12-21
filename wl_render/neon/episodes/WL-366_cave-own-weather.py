# -*- coding: utf-8 -*-
"""WL-366 "What If You Walked Into a Cave With Its Own Clouds?" -- Apr 10 2027, B slot. Neon kit episode.

Spine: hook (Vietnam: a cave so big it has its own clouds and its own jungle) -> Hang Son Doong, ~200 m tall in
places -> a 40-storey skyscraper fits -> where the roof collapsed, sunlight pours in and a jungle grows -> warm cave air
meets cooler outside air: fog and clouds form inside -> found by a local man in 1991, not explored until 2009.
"""
SPEC = {
    "id": "WL-366", "slug": "cave-own-weather",
    "title": "What If You Walked Into a Cave With Its Own Clouds? ☁️",
    "lines": ["In Vietnam, there's a cave so big it has its own clouds, and its own jungle.",
              "It's called Hang Son Doong. In places, it's about two hundred meters tall.",
              "A forty-storey skyscraper could stand inside it.",
              "Where the roof caved in, sunlight pours down, and trees grow taller than houses.",
              "Cave air and outside air meet at different temperatures, and mist rises into real clouds.",
              "A local man found the entrance in 1991, but nobody explored it until 2009.",
              "Follow for a new what if, every day."],
    "say": {1: "It's called Hahng Sun Doong. In places, it's about two hundred meters tall."},
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.08,
    "sources": ["Hang Son Doong, Phong Nha-Ke Bang National Park, Vietnam: main passage up to ~200 m high and ~150 m wide; a 40-storey building would fit (British Cave Research Association 2009 survey; National Geographic 2011)",
                "Two collapsed dolines let in light; a jungle with trees up to ~30 m grows inside (National Geographic)",
                "Temperature difference between cave air and outside air makes mist/clouds inside the cave (Oxalis Adventure / BCRA)",
                "Entrance found by local man Ho Khanh in 1991; explored by the BCRA team in 2009"],
    "next_tease": "WHY IS ONE GLACIER CALLED THE DOOMSDAY GLACIER?",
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


T_VIET = CW("vietnam", S[0], S[0])
T_CLOUD = CW("clouds", S[0], S[0] + 2.9)
T_JUNG = CW("jungle", S[0], S[0] + 4.3)
T_NAME = CW("called", S[1], S[1] + 0.1)
T_200 = CW("200", S[1], S[1] + 2.9)
T_40 = CW("40", S[2], S[2])
T_SKY = CW("skyscraper", S[2], S[2] + 0.6)
T_ROOF = CW("roof", S[3], S[3] + 0.1)
T_SUN = CW("sunlight", S[3], S[3] + 1.2)
T_TREES = CW("trees", S[3], S[3] + 2.6)
T_HOUSE = CW("houses", S[3], S[3] + 3.9)
T_OUT = CW("outside", S[4], S[4] + 0.7)
T_TEMP = CW("temperatures", S[4], S[4] + 2.2)
T_MIST = CW("mist", S[4], S[4] + 3.5)
T_REAL = CW("real", S[4], S[4] + 4.6)
T_1991 = CW("1991", S[5], S[5] + 2.0)
T_NOBODY = CW("nobody", S[5], S[5] + 3.8)
T_2009 = CW("2009", S[5], S[5] + 5.6)

ROCK = (70, 62, 80)
LEAF = (110, 225, 140)
MIST = (210, 230, 245)
SUNC = (255, 220, 130)
FLOOR = 1640


def arch_path(cx, w, top, floor=FLOOR):
    p = skia.Path(); p.moveTo(cx - w / 2, floor)
    p.cubicTo(cx - w / 2 - 30, top + 260, cx - w * 0.3, top, cx, top)
    p.cubicTo(cx + w * 0.3, top, cx + w / 2 + 30, top + 260, cx + w / 2, floor); p.close()
    return p


def cave(c, t, cx=W / 2, w=980, top=540, hole=0.0):
    """the cave in cross-section: rock all round, a huge arched passage; `hole` opens a skylight in the roof"""
    rock = skia.Path(); rock.addRect(skia.Rect.MakeLTRB(-10, 430, W + 10, H + 10))
    ar = arch_path(cx, w, top)
    if hole > 0:
        h = skia.Path(); h.addRect(skia.Rect.MakeLTRB(cx + 40 - 110 * hole, 400, cx + 40 + 110 * hole, top + 60))
        ar = skia.Op(ar, h, skia.kUnion_PathOp)
    rock = skia.Op(rock, ar, skia.kDifference_PathOp)
    fill(c, rock, (34, 30, 42), 1.0)
    stroke(c, ar, ROCK, 6, 1.0, 0.6)
    rs = np.random.RandomState(2)
    for i in range(10):                                      # stalactites hanging from the roof
        x = cx + rs.uniform(-0.38, 0.38) * w; ln = rs.uniform(30, 80)
        yy = top + 30 + (abs(x - cx) / (w / 2)) ** 2 * 300
        if hole > 0 and abs(x - cx - 40) < 120 * hole: continue
        stroke(c, poly((x - 10, yy - 20), (x, yy + ln), (x + 10, yy - 20), close=False), ROCK, 4, 0.9, 0.4)
    stroke(c, line((cx - w / 2 - 20, FLOOR), (cx + w / 2 + 20, FLOOR)), ROCK, 6, 1.0, 0.5)


def cloud_puff(c, x, y, s, a):
    p = N.cloud_path(x, y, s)
    fill(c, p, MIST, 0.18 * a, blur=10); stroke(c, p, MIST, 3, 0.6 * a, 0.6)


def tree(c, x, base, h, a=1.0, t=0.0):
    stroke(c, line((x, base), (x + 4 * math.sin(t), base - h * 0.6)), (170, 130, 90), 6, a, 0.5)
    for (dx, dy, r) in ((0, -0.78, 0.22), (-0.16, -0.62, 0.17), (0.16, -0.64, 0.18), (0, -0.95, 0.15)):
        p = circle(x + dx * h + 3 * math.sin(t * 1.2), base + dy * h, r * h)
        fill(c, p, LEAF, 0.22 * a); stroke(c, p, LEAF, 3.5, a, 0.6)


def jungle(c, t, a=1.0, x0=280, x1=800):
    rs = np.random.RandomState(5)
    for i in range(9):
        x = lerp(x0, x1, i / 8) + rs.uniform(-20, 20)
        tree(c, x, FLOOR, rs.uniform(170, 260), a, t + i)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cave(c, t, hole=1.0)
    fill(c, poly((W / 2 - 70, 470), (W / 2 + 150, 470), (W / 2 + 340, FLOOR), (W / 2 - 200, FLOOR)), SUNC, 0.10)
    jungle(c, t)
    for i in range(3):
        x = 330 + i * 210 + 30 * math.sin(t * 0.5 + i * 2)
        cloud_puff(c, x, 820 + (i % 2) * 130, 0.5, 1.0)
    watt(c, 200, FLOOR, 0.35, t, 1.0)
    if t >= T_VIET:
        text(c, "VIETNAM", W / 2, 1760, 54, LEAF, seg(t, T_VIET, T_VIET + 0.25), wt_="ExtraBold")
    cap(c, "A CAVE WITH ITS OWN CLOUDS", t, -0.4, S[1] - 0.08, 330, 72, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    cave(c, t, W / 2 + 60, 760, 640)
    k = seg(t, T_200 - 0.6, T_200 + 0.3)
    # vertical measure: floor to roof (~200 m)
    x = 120
    if k > 0:
        y1 = lerp(FLOOR, 640, eout(k))
        stroke(c, line((x, FLOOR), (x, y1)), GOLD, 6, 1.0, 0.9)
        for yy in (FLOOR, y1): stroke(c, line((x - 24, yy), (x + 24, yy)), GOLD, 6, 1.0, 0.9)
        stroke(c, line((x + 30, 640), (W / 2 + 60, 640)), GOLD, 2, 0.5 * k, 0.2, dash=[10, 10])
        text(c, "≈ 200 m", 250, 1100, 84, GOLD, seg(k, 0.6, 1.0), rot=-90)
    if t >= T_NAME:
        text(c, "HANG SON DOONG", W / 2 + 60, 1760, 66, LEAF, seg(t, T_NAME, T_NAME + 0.25))
    watt(c, W / 2 + 60, FLOOR, 0.12, t, 1.0, glow=0.6)
    cap(c, "THE BIGGEST CAVE PASSAGE", t, S[1], S[2] - 0.08, 330, 74, WHITE)


def skyscraper(c, x, base, h, w, a, grow):
    hh = h * grow
    b = poly((x - w / 2, base), (x + w / 2, base), (x + w / 2, base - hh), (x - w / 2, base - hh))
    fill(c, b, (30, 60, 90), 0.8 * a); stroke(c, b, CYAN, 5, a, 0.8)
    fl = int(40 * grow)
    for i in range(1, fl):
        y = base - h * i / 40
        stroke(c, line((x - w / 2 + 8, y), (x + w / 2 - 8, y)), CYAN, 1.5, 0.45 * a, 0.1)
    for k in range(1, 4):
        xx = x - w / 2 + w * k / 4
        stroke(c, line((xx, base), (xx, base - hh)), CYAN, 1.5, 0.35 * a, 0.1)
    if grow > 0.98:
        stroke(c, line((x, base - h), (x, base - h - 40)), CYAN, 4, a, 0.8)


def sc_tower(c, t):
    stage(c, t, ground=False)
    cave(c, t, W / 2 + 60, 760, 640)
    # to scale: roof ~200 m = 1000 px (5 px per m); a 40-storey tower ~160 m = 800 px
    g = eout(seg(t, T_40 - 0.2, T_SKY + 0.8))
    skyscraper(c, W / 2 + 60, FLOOR, 800, 190, 1.0, g)
    if t >= T_40:
        text(c, "40 STOREYS", 180, 1260, 52, CYAN, seg(t, T_40, T_40 + 0.25), wt_="ExtraBold")
    if t >= T_SKY + 0.6:
        text(c, "IT FITS", W / 2 + 60, 1760, 76, CYAN, seg(t, T_SKY + 0.6, T_SKY + 0.9))
    cap(c, "A SKYSCRAPER INSIDE", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def house(c, x, base, s, a=1.0):
    p = poly((x - 40 * s, base), (x + 40 * s, base), (x + 40 * s, base - 50 * s), (x, base - 85 * s), (x - 40 * s, base - 50 * s))
    fill(c, p, WHITE, 0.12 * a); stroke(c, p, WHITE, 4, a, 0.6)
    stroke(c, poly((x - 10 * s, base), (x - 10 * s, base - 26 * s), (x + 10 * s, base - 26 * s), (x + 10 * s, base), close=False), WHITE, 3, a, 0.4)


def sc_jungle(c, t):
    stage(c, t, ground=False)
    hole = eout(seg(t, T_ROOF - 0.1, T_ROOF + 0.6))
    cave(c, t, hole=hole)
    ks = seg(t, T_SUN - 0.2, T_SUN + 0.5)
    fill(c, poly((W / 2 + 40 - 110 * hole, 470), (W / 2 + 40 + 110 * hole, 470), (W / 2 + 260, FLOOR), (W / 2 - 180, FLOOR)), SUNC, 0.22 * ks)
    glow_blob(c, W / 2 + 40, FLOOR - 100, 300, SUNC, 0.25 * ks)
    g = seg(t, T_TREES - 0.4, T_TREES + 0.6)
    rs = np.random.RandomState(5)
    for i in range(7):
        x = 300 + i * 85 + rs.uniform(-15, 15)
        tree(c, x, FLOOR, rs.uniform(180, 280) * eout(clamp(g * 1.3 - i * 0.05)), 1.0, t + i)
    hs = seg(t, T_HOUSE - 0.3, T_HOUSE)
    house(c, 880, FLOOR, 1.0, hs)
    if t >= T_HOUSE:
        text(c, "TREES TALLER THAN HOUSES", W / 2, 1760, 54, LEAF, seg(t, T_HOUSE, T_HOUSE + 0.25))
    cap(c, "A JUNGLE UNDERGROUND", t, S[3], S[4] - 0.08, 330, 80, WHITE)


def sc_mist(c, t):
    stage(c, t, ground=False)
    cave(c, t, hole=1.0)
    jungle(c, t, 0.7)
    # outside air pouring in at the skylight, cave air below: mist rises and gathers as clouds under the roof
    ka = seg(t, T_OUT - 0.2, T_OUT + 0.3)
    for i in range(3):
        x = W / 2 - 20 + i * 30
        stroke(c, line((x, 450), (x, 620 + 30 * math.sin(t * 2 + i))), CYAN, 5, ka, 0.9, dash=[20, 14], phase=-t * 60)
    text(c, "OUTSIDE AIR", W / 2 + 270, 520, 40, CYAN, ka, wt_="ExtraBold")
    kb = seg(t, T_TEMP - 0.2, T_TEMP + 0.3)
    text(c, "CAVE AIR", 250, 1180, 44, (255, 170, 110), kb, wt_="ExtraBold")
    km = seg(t, T_MIST - 0.3, T_REAL + 0.6)
    rs = np.random.RandomState(9)
    for i in range(14):
        x = rs.uniform(330, 760); ph = (rs.uniform() + (t - S[4]) * 0.12) % 1.0
        y = lerp(1500, 760, ph)
        cloud_puff(c, x, y, lerp(0.25, 0.6, ph), km * (0.4 + 0.6 * ph))
    if t >= T_REAL:
        text(c, "REAL CLOUDS", W / 2, 1760, 72, MIST, seg(t, T_REAL, T_REAL + 0.25))
    cap(c, "IT MAKES ITS OWN WEATHER", t, S[4], S[5] - 0.08, 330, 74, WHITE)


def sc_found(c, t):
    stage(c, t, ground=False)
    # the jungle hillside with a small dark entrance
    hill = poly((-20, 1300), (300, 1000), (620, 1120), (900, 900), (W + 20, 1000), (W + 20, H), (-20, H))
    fill(c, hill, (20, 40, 30), 1.0); stroke(c, hill, LEAF, 5, 1.0, 0.6)
    ent = skia.Path(); ent.addOval(skia.Rect.MakeLTRB(560, 1150, 720, 1260))
    fill(c, ent, (0, 0, 0), 1.0); stroke(c, ent, ROCK, 4, 1.0, 0.5)
    glow_blob(c, 640, 1205, 140, CYAN, 0.25 * (0.6 + 0.4 * math.sin(t * 3)))
    for i in range(5):
        tree(c, 120 + i * 200 + (60 if i > 2 else 0), 1300 - (i % 2) * 120, 130, 0.8, t + i)
    # the timeline: 1991 -> 2009
    y = 1560
    k = seg(t, T_1991 - 0.2, T_2009 + 0.2)
    stroke(c, line((180, y), (lerp(180, 900, k), y)), GOLD, 6, 1.0, 0.8)
    if t >= T_1991 - 0.2:
        fill(c, circle(180, y, 16), GOLD, 1.0)
        text(c, "1991", 180, y + 70, 58, GOLD, seg(t, T_1991 - 0.2, T_1991 + 0.1))
        text(c, "FOUND", 180, y + 130, 36, WHITE, seg(t, T_1991, T_1991 + 0.3), wt_="ExtraBold")
    if t >= T_2009:
        fill(c, circle(900, y, 16), CYAN, 1.0)
        text(c, "2009", 900, y + 70, 58, CYAN, seg(t, T_2009, T_2009 + 0.25))
        text(c, "EXPLORED", 900, y + 130, 36, WHITE, seg(t, T_2009, T_2009 + 0.3), wt_="ExtraBold")
    if t >= T_NOBODY:
        text(c, "18 YEARS LATER", 540, y - 60, 44, DIM, seg(t, T_NOBODY, T_NOBODY + 0.3), wt_="ExtraBold")
    cap(c, "HIDDEN FOR 18 YEARS", t, S[5], S[6] - 0.02, 330, 82, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_tower), (S[3] - 0.04, sc_jungle),
          (S[4] - 0.04, sc_mist), (S[5] - 0.04, sc_found)]


def cues():
    return sorted([(0.02, "open"), (T_CLOUD, "ding"), (S[1] - 0.04, "cut"), (T_200, "land"), (S[2] - 0.04, "cut"),
                   (T_SKY + 0.6, "ding"), (S[3] - 0.04, "cut"), (T_SUN, "pick"), (S[4] - 0.04, "cut"), (T_REAL, "ding2"),
                   (S[5] - 0.04, "cut"), (T_2009, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "G"), (S[3], S[4], "C"), (S[4], S[5], "Em"), (S[5], END + 1, "Am")],
    riser=(T_SKY - 0.2, T_SKY + 0.6), hush=(T_REAL - 0.1, T_REAL + 0.4),
    sheet=[0.0, T_JUNG + 0.5, T_200 + 0.6, T_SKY + 1.0, T_SUN + 0.4, T_HOUSE + 0.5, T_TEMP + 0.3, T_REAL + 0.5, T_1991 + 0.5, T_2009 + 0.6])
