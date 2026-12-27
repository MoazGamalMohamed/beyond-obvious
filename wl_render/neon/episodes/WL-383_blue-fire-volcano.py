# -*- coding: utf-8 -*-
"""WL-383 "Why Does This Volcano Burn Blue at Night?" -- Apr 19 2027, A slot. Neon kit episode.

Spine: hook (a volcano in Indonesia burns with electric-blue flames at night) -> name + twist (Kawah Ijen; the
blue is not lava) -> why (sulfur gas vents out at up to ~600 °C and ignites in air) -> burning sulfur glows blue,
flames up to ~5 m -> some condenses to liquid sulfur that flows downhill still burning ("blue lava" is burning
sulfur) -> value (by day you barely see it; the blue needs the dark). Slate fact checked, no correction needed.
"""
SPEC = {
    "id": "WL-383", "slug": "blue-fire-volcano",
    "title": "Why Does This Volcano Burn Blue at Night? 🔵",
    "lines": ["At night, a volcano in Indonesia burns with electric blue flames.",
              "It's called Kawah Ijen, and the blue isn't lava at all.",
              "Sulfur gas bursts out of cracks at up to six hundred degrees Celsius, and catches fire in the air.",
              "Burning sulfur glows blue, and some of the flames reach five meters tall.",
              "Some of the gas turns into liquid sulfur that runs downhill, still burning, like a river of blue fire.",
              "In daylight you can barely see it. The blue only shows up in the dark.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "say": {1: "It's called Kawa Eejen, and the blue isn't lava at all."},
    "sources": ["Kawah Ijen, East Java, Indonesia: blue flames are burning sulfur gases, not blue lava (Smithsonian GVP; National Geographic 2014, O. Grunewald)",
                "Sulfuric gases emerge from cracks at up to ~600 °C and ignite on contact with air; flames up to ~5 m high (Grunewald / NatGeo 2014)",
                "Some gas condenses into liquid sulfur that flows downhill while still burning -> the 'blue lava' look; the glow is too faint to see in daylight"],
    "next_tease": "WHAT IF A METEORITE CRASHED THROUGH YOUR ROOF?",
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


T_VOLC = CW("volcano", S[0], S[0] + 1.0)
T_BLUE0 = CW("electric", S[0], S[0] + 2.4)
T_LAVA = CW("lava", S[1], S[1] + 2.4)
T_GAS = CW("gas", S[2], S[2] + 0.5)
T_DEG = CW("degrees", S[2], S[2] + 3.0)
T_FIRE = CW("fire", S[2] + 2.0, S[2] + 5.0)
T_BURN = CW("burning", S[3], S[3] + 0.1)
T_GLOW = CW("glows", S[3], S[3] + 0.7)
T_MET = CW("meters", S[3] + 1.5, S[3] + 3.6)
T_LIQ = CW("liquid", S[4], S[4] + 1.4)
T_DOWN = CW("downhill", S[4], S[4] + 2.2)
T_RIVER = CW("river", S[4] + 2.0, S[4] + 4.4)
T_DAY = CW("daylight", S[5], S[5] + 0.3)
T_DARK = CW("dark", S[5] + 1.5, S[5] + 3.4)

BLU = (70, 140, 255); BLU2 = (150, 205, 255); SULF = (240, 226, 90); ROCK = (150, 120, 200)
NIGHT0, NIGHT1 = (14, 10, 40), (3, 3, 12)


def sky(c, t, day=0.0):
    stage(c, t, ground=False)
    if day > 0:
        sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((120, 170, 230), day), col((200, 210, 230), day)])
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))


def flame(c, x, y, h, t, a=1.0, seed=0.0, color=BLU):
    """one flickering flame, base centre (x, y), height h"""
    if a <= 0.003 or h < 4: return
    fl = 1 + 0.10 * math.sin(t * 13 + seed * 7) + 0.06 * math.sin(t * 23 + seed * 3)
    hh = h * fl; w = h * 0.36; sw = math.sin(t * 5 + seed) * w * 0.35
    p = skia.Path()
    p.moveTo(x - w / 2, y)
    p.cubicTo(x - w * 0.75, y - hh * 0.45, x + sw - w * 0.15, y - hh * 0.7, x + sw, y - hh)
    p.cubicTo(x + sw + w * 0.2, y - hh * 0.62, x + w * 0.8, y - hh * 0.4, x + w / 2, y)
    p.close()
    glow_blob(c, x, y - hh * 0.4, h * 0.9, color, 0.22 * a)
    fill(c, p, color, 0.38 * a); stroke(c, p, color, max(2.5, h * 0.03), a, 0.9)
    q = skia.Path(); w2 = w * 0.45; h2 = hh * 0.5
    q.moveTo(x - w2 / 2, y); q.quadTo(x + sw * 0.5, y - h2 * 1.2, x + w2 / 2, y); q.close()
    fill(c, q, BLU2, 0.55 * a)


def volcano(c, a=1.0, glow=1.0, col_=ROCK, day=0.0):
    p = poly((-60, 1560), (380, 900), (450, 935), (560, 950), (650, 925), (720, 900), (1140, 1560), (1140, H), (-60, H))
    fill(c, p, (28, 20, 50) if day < 0.5 else (110, 100, 95), 0.95 * a)
    stroke(c, poly((-60, 1560), (380, 900), (450, 935), (560, 950), (650, 925), (720, 900), (1140, 1560), close=False),
           col_, 5, a, 0.7 * glow)


FL = [(450, 945, 110, 0.0), (560, 958, 150, 1.3), (655, 935, 95, 2.1), (330, 1010, 70, 3.3), (760, 1000, 80, 4.2),
      (500, 1120, 60, 5.0), (620, 1080, 75, 0.7)]


def sc_hook(c, t):
    sky(c, t)
    with cam(c, 1.0 + 0.03 * t, W / 2, 1000, 0, t):
        volcano(c)
        for i, (x, y, h, s) in enumerate(FL):
            flame(c, x, y, h * 1.35, t, 1.0, s)
        k = 1.0
        for i in range(3):                      # blue streams on the flank
            p = skia.Path(); x0 = 470 + i * 70
            p.moveTo(x0, 980); p.cubicTo(x0 - 40, 1120, x0 + 30, 1260, x0 - 20 - i * 30, 1420)
            stroke(c, p, BLU, 7, 0.8 * k, 1.0, dash=[26, 14], phase=-t * 60)
    text(c, "INDONESIA", W / 2, 1640, 44, DIM, seg(t, T_VOLC - 0.2, T_VOLC + 0.2), wt_="ExtraBold")
    cap(c, "A VOLCANO THAT", t, -0.4, S[1] - 0.08, 300, 96, WHITE)
    cap(c, "BURNS BLUE", t, -0.4, S[1] - 0.08, 428, 120, BLU2)


def sc_name(c, t):
    sky(c, t)
    with cam(c, 1.8, 560, 1000, punch(t, T_LAVA, 8), t):
        volcano(c)
        for i, (x, y, h, s) in enumerate(FL[:3]):
            flame(c, x, y, h, t, 1.0, s)
    text(c, "KAWAH IJEN", W / 2, 1450, 80, BLU2, seg(t, S[1] + 0.2, S[1] + 0.5))
    if t >= T_LAVA - 0.2:
        b = seg(t, T_LAVA - 0.2, T_LAVA + 0.1)
        text(c, "LAVA?", W / 2, 1620, 90, RED, b)
        k = seg(t, T_LAVA + 0.1, T_LAVA + 0.4)
        stroke(c, line((W / 2 - 170, 1580), (W / 2 - 170 + 340 * k, 1660)), RED, 12, b, 1.0)
        text(c, "NOT LAVA", W / 2, 1750, 56, WHITE, seg(t, T_LAVA + 0.4, T_LAVA + 0.6), wt_="ExtraBold")
    cap(c, "THE BLUE ISN'T LAVA", t, S[1], S[2] - 0.08, 330, 82, WHITE)


def crack_path():
    return poly((380, 1500), (470, 1380), (430, 1300), (520, 1200), (490, 1120), (540, 1060), close=False)


def sc_gas(c, t):
    sky(c, t)
    fill(c, poly((0, 1080), (480, 1040), (560, 1060), (W, 1020), (W, H), (0, H)), (30, 22, 52), 1.0)
    stroke(c, poly((0, 1080), (480, 1040), (560, 1060), (W, 1020), close=False), ROCK, 5, 1.0, 0.6)
    stroke(c, crack_path(), SULF, 6, 0.9, 1.0)
    ign = seg(t, T_FIRE - 0.15, T_FIRE + 0.2)
    for i in range(7):                       # gas wisps rising out of the crack
        ph = (t * 0.7 + i / 7) % 1.0
        x = 520 + math.sin(ph * 6 + i) * 40 + (i - 3) * 14; y = 1040 - ph * 520
        a = seg(t, T_GAS - 0.2, T_GAS + 0.2) * (1 - ph) * (1 - 0.8 * ign)
        stroke(c, circle(x, y, 18 + ph * 40), SULF, 4, a, 0.6, dash=[10, 10], phase=t * 40)
    flame(c, 520, 1045, 520 * ign, t, ign, 0.4)
    flame(c, 420, 1050, 300 * ign, t, ign * 0.9, 1.9)
    flame(c, 640, 1040, 260 * ign, t, ign * 0.9, 2.8)
    ring(c, 520, 800, t, T_FIRE, 260, BLU2)
    # thermometer
    tx, ty0, ty1 = 900, 1500, 1120
    a = seg(t, S[2] + 0.1, S[2] + 0.4)
    stroke(c, line((tx, ty0), (tx, ty1)), WHITE, 26, a, 0.3)
    fill(c, circle(tx, ty0 + 20, 30), RED, a)
    lv = eout(seg(t, S[2] + 0.4, T_DEG))
    stroke(c, line((tx, ty0), (tx, ty0 - (ty0 - ty1) * lv)), RED, 14, a, 0.8)
    if t >= T_DEG - 0.3:
        text(c, "UP TO", tx - 10, ty1 - 130, 38, WHITE, seg(t, T_DEG - 0.3, T_DEG), wt_="ExtraBold")
        text(c, "600 °C", tx - 30, ty1 - 70, 64, SULF, seg(t, T_DEG - 0.3, T_DEG))
    text(c, "SULFUR GAS", 300, 1640, 52, SULF, a)
    if t >= T_FIRE:
        text(c, "+ AIR = FIRE", 300, 1720, 46, BLU2, seg(t, T_FIRE, T_FIRE + 0.25))
    cap(c, "HOT SULFUR GAS", t, S[2], S[3] - 0.08, 330, 100, WHITE)


PX_M = 150  # px per metre in the to-scale shot


def sc_tall(c, t):
    sky(c, t)
    gy = 1560
    stroke(c, line((-20, gy), (W + 20, gy)), ROCK, 5, 0.9, 0.6)
    k = eout(seg(t, S[3] - 0.04, T_MET))
    flame(c, 640, gy, 5 * PX_M * k, t, 1.0, 0.2)
    watt(c, 260, gy, 1.02, t, look=0.6)                     # ~1.7 m at 150 px/m
    text(c, "1.7 m", 260, gy + 60, 40, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_MET - 0.3:
        kk = seg(t, T_MET - 0.3, T_MET + 0.3)
        p = skia.Path(); x = 930
        p.moveTo(x, gy); p.lineTo(x, gy - 5 * PX_M * eout(kk))
        p.moveTo(x - 20, gy); p.lineTo(x + 20, gy)
        if kk > 0.95: p.moveTo(x - 20, gy - 5 * PX_M); p.lineTo(x + 20, gy - 5 * PX_M)
        stroke(c, p, BLU2, 5, 1.0, 0.9)
        text(c, "5 m", x - 10, gy - 5 * PX_M * 0.5, 64, BLU2, seg(kk, 0.6, 1.0), rot=-90)
    text(c, "BURNING SULFUR = BLUE LIGHT", W / 2, 1700, 42, BLU2, seg(t, T_GLOW, T_GLOW + 0.3), wt_="ExtraBold")
    cap(c, "FLAMES 5 m TALL", t, T_BURN - 0.05, S[4] - 0.08, 330, 100, WHITE)


def sc_river(c, t):
    sky(c, t)
    pan = eout(seg(t, S[4], S[5] - 0.3))
    with cam(c, 1.25, 540 + 120 * pan, 700 + 440 * pan, 0, t):
        volcano(c)
        for i, (x, y, h, s) in enumerate(FL[:3]):
            flame(c, x, y, h, t, 1.0, s)
        p = skia.Path(); p.moveTo(560, 960)
        p.cubicTo(520, 1100, 640, 1220, 600, 1360); p.cubicTo(570, 1460, 700, 1520, 760, 1640)
        k = seg(t, T_LIQ - 0.1, T_DOWN + 0.6)
        stroke(c, p, BLU, 26, 0.5, 1.2, trim=(0, max(0.004, k)))
        stroke(c, p, BLU2, 8, 1.0, 1.0, dash=[30, 18], phase=-t * 120, trim=(0, max(0.004, k)))
        for j in range(5):
            u = 0.15 + j * 0.17
            if k > u:
                m = skia.PathMeasure(p, False); pos, _ = m.getPosTan(m.getLength() * u)
                flame(c, pos.x(), pos.y(), 46, t, 1.0, j)
    text(c, "LIQUID SULFUR", W / 2, 1720, 66, SULF, seg(t, T_LIQ, T_LIQ + 0.3))
    text(c, "STILL BURNING", W / 2, 1805, 52, BLU2, seg(t, T_DOWN, T_DOWN + 0.3))
    cap(c, "A RIVER OF", t, S[4], S[5] - 0.08, 300, 96, WHITE)
    cap(c, "BLUE FIRE", t, T_RIVER - 0.05, S[5] - 0.08, 428, 120, BLU2)


def sc_day(c, t):
    night = seg(t, T_DAY + 0.5, T_DARK)
    sky(c, t, day=1 - night)
    with cam(c, 1.0, W / 2, 1000, 0, t):
        volcano(c, day=1 - night)
        for i, (x, y, h, s) in enumerate(FL):
            flame(c, x, y, h, t, 0.06 + 0.94 * night, s)
    if night < 0.5:
        fill(c, circle(860, 520, 70), (255, 240, 170), 1 - 2 * night)
    text(c, "DAY: BARELY VISIBLE", W / 2, 1640, 52, WHITE, seg(t, T_DAY, T_DAY + 0.3) * (1 - seg(night, 0.0, 0.45)), wt_="ExtraBold")
    text(c, "NIGHT: ELECTRIC BLUE", W / 2, 1640, 58, BLU2, seg(night, 0.55, 1.0))
    cap(c, "THE BLUE NEEDS THE DARK", t, S[5], S[6] - 0.02, 330, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_gas), (S[3] - 0.04, sc_tall),
          (S[4] - 0.04, sc_river), (S[5] - 0.04, sc_day)]


def cues():
    return sorted([(0.02, "open"), (T_BLUE0, "ding"), (S[1] - 0.04, "cut"), (T_LAVA, "no"), (S[2] - 0.04, "cut"),
                   (T_FIRE, "land"), (S[3] - 0.04, "cut"), (T_MET, "ding"), (S[4] - 0.04, "cut"), (T_RIVER, "ding2"),
                   (S[5] - 0.04, "cut"), (T_DARK, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "Dm"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_GAS + 0.2, T_FIRE), hush=(T_LAVA - 0.05, T_LAVA + 0.5),
    sheet=[0.0, T_BLUE0 + 0.5, T_LAVA + 0.7, T_DEG + 0.3, T_FIRE + 0.6, T_MET + 0.6, T_RIVER + 0.5, T_DAY + 0.2, T_DARK + 0.4])
