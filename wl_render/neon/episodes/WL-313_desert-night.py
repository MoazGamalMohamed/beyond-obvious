# -*- coding: utf-8 -*-
"""WL-313 "Why Does the Desert Freeze at Night?" -- Mar 15 2027, A slot. Neon kit episode.

Spine: hook (the desert that bakes by day can drop below freezing at night) -> swing (some desert days swing by more
than 30 C between noon and dawn) -> why (water vapour is a heat blanket: it absorbs and returns the ground's infrared)
-> desert air is so dry the heat radiates straight to space -> dry sand stores little heat, cools fast -> value (no
clouds, no moisture: clear, dry nights are always the coldest). Named: radiative cooling / greenhouse effect of water
vapour. Sources: NOAA/NWS diurnal temperature range; Sahara winter nights below 0 C (e.g. Tamanrasset, Bilma).
"""
SPEC = {
    "id": "WL-313", "slug": "desert-night",
    "title": "Why Does the Desert Freeze at Night?",
    "lines": [
        "The same desert that bakes by day can drop below freezing at night.",
        "Some desert days swing by more than thirty degrees Celsius between noon and dawn.",
        "The secret is missing water. Humid air works like a blanket, trapping the ground's heat.",
        "Desert air is so dry that the heat radiates straight out to space.",
        "And dry sand stores very little heat, so it cools off fast.",
        "No clouds, no moisture. That's why clear, dry nights are always the coldest.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Deserts have the largest diurnal temperature ranges on Earth, often 20-30+ C (NOAA/NWS; WMO)",
        "Water vapour absorbs and re-emits outgoing infrared (greenhouse effect); in dry, clear air the surface loses heat by radiative cooling",
        "Dry sand has low heat capacity and conductivity, so the surface heats and cools quickly; Sahara winter nights can fall below 0 C",
    ],
    "next_tease": "HOW MUCH DOES THE MILKY WAY WEIGH?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_BAKES = CW("bakes", S[0], S[0] + 1.0)
T_FREEZE = CW("freezing", S[0], S[0] + 2.6)
T_SWING = CW("swing", S[1], S[1] + 1.4)
T_DAWN = CW("dawn", S[1], S[1] + 4.0)
T_WATER = CW("water", S[2], S[2] + 1.4)
T_BLANKET = CW("blanket", S[2], S[2] + 3.6)
T_DRY = CW("dry", S[3], S[3] + 1.0)
T_RADIATE = CW("radiates", S[3], S[3] + 2.0)
T_SAND = CW("sand", S[4], S[4] + 0.6)
T_FAST = CW("fast", S[4], S[4] + 3.0)
T_CLEAR = CW("clear", S[5], S[5] + 2.0)
T_COLD = CW("coldest", S[5], S[5] + 4.0)

SANDC = (230, 180, 100)
SANDD = (120, 85, 45)
HOT = (255, 120, 60)
COLD = (120, 200, 255)
IR = (255, 90, 80)


def sky_tint(c, night):
    """warm day sky that fades to deep night"""
    if night >= 1: return
    p = skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 0), (0, 1400)], [col((60, 110, 190), 0.9 * (1 - night)), col((240, 170, 110), 0.7 * (1 - night))]))
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 1400), p)


def dunes(c, y, t, a=1.0, frost=0.0):
    """three layers of smooth, wind-shaped dunes (long gentle back slope, steep slip face)"""
    for k, (yy, amp, colr, off) in enumerate(((y, 150, SANDD, 0), (y + 130, 110, (170, 125, 65), 170), (y + 250, 80, SANDC, 60))):
        p = skia.Path(); p.moveTo(-60, H + 40); p.lineTo(-60, yy)
        x = -60 - off
        while x < W + 60:
            wdt = 420
            p.cubicTo(x + wdt * 0.45, yy - amp * 0.2, x + wdt * 0.62, yy - amp, x + wdt * 0.7, yy - amp)
            p.cubicTo(x + wdt * 0.78, yy - amp, x + wdt * 0.85, yy - amp * 0.1, x + wdt, yy)
            x += wdt
        p.lineTo(W + 60, H + 40); p.close()
        cc = tuple(int(lerp(v, v * 0.35, frost)) for v in colr)
        fill(c, p, cc, a)
        stroke(c, p, tuple(int(lerp(v, 220, frost * 0.7)) for v in colr), 4, a * (0.6 + 0.4 * frost), 0.3 + frost)


def thermo(c, x, y, frac, color, a=1.0):
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 26, y - 380, x + 26, y), 26, 26)
    fill(c, tube, (30, 36, 70), 0.9 * a); stroke(c, tube, WHITE, 4, a, 0.5)
    c.drawCircle(x, y + 20, 44, skia.Paint(AntiAlias=True, Color=col(color, a)))
    lvl = skia.Path(); lvl.addRoundRect(skia.Rect.MakeLTRB(x - 14, y - 20 - 340 * clamp(frac), x + 14, y + 10), 14, 14)
    fill(c, lvl, color, a)


def sun(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2.2, GOLD, 0.35 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((255, 220, 120), a)))


def moon(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((225, 230, 245), a)))
    c.drawCircle(x + r * 0.45, y - r * 0.2, r * 0.9, skia.Paint(AntiAlias=True, Color=col(BG0, a)))


def ir_arrow(c, x, y0, y1, k, a=1.0, color=IR):
    if k <= 0: return
    ye = lerp(y0, y1, eout(k))
    p = skia.Path(); p.moveTo(x, y0)
    n = 12
    for i in range(1, n + 1):
        u = i / n; p.lineTo(x + 14 * math.sin(u * 18), lerp(y0, ye, u))
    stroke(c, p, color, 5, a, 0.9)
    d = 1 if y1 > y0 else -1
    stroke(c, poly((x - 16, ye - d * 20), (x, ye), (x + 16, ye - d * 20), close=False), color, 5, a, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    n = smooth(seg(t, T_BAKES + 0.4, T_FREEZE + 0.2))
    with cam(c, 1.0, W / 2, 960, punch(t, T_FREEZE, 12, 0.35), t):
        sky_tint(c, n)
        sun(c, 300, lerp(620, 1500, n), 80, 1 - n)
        moon(c, 780, lerp(1400, 600, n), 60, n)
        dunes(c, 1280, t, 1.0, n)
        thermo(c, 900, 1150, lerp(0.92, 0.1, n), (int(lerp(HOT[0], COLD[0], n)), int(lerp(HOT[1], COLD[1], n)), int(lerp(HOT[2], COLD[2], n))))
        if t >= T_FREEZE:
            text(c, "BELOW 0 °C", W / 2, 1640, 74, COLD, seg(t, T_FREEZE, T_FREEZE + 0.3), wt_="Black")
    cap(c, "BAKING DAY, FREEZING NIGHT", t, 0.1, S[1] - 0.08, 300, 74, WHITE)


def sc_swing(c, t):
    stage(c, t, ground=False)
    x0, x1, yb, yt = 170, 930, 1400, 700
    k = seg(t, S[1], S[1] + 1.3)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SWING, 10, 0.3), t):
        stroke(c, line((x0, yb), (x1, yb)), DIM, 4, 1.0, 0.4); stroke(c, line((x0, yb), (x0, yt - 40)), DIM, 4, 1.0, 0.4)
        p = skia.Path()
        for i in range(0, 61):
            u = i / 60; v = 0.5 + 0.45 * math.cos((u - 0.25) * 2 * math.pi)
            (p.moveTo if i == 0 else p.lineTo)(lerp(x0, x1, u), lerp(yb, yt, v))
        stroke(c, p, GOLD, 7, 1.0, 1.0, trim=(0, k))
        text(c, "NOON", lerp(x0, x1, 0.25), yb + 60, 34, DIM, 1.0, wt_="ExtraBold")
        text(c, "DAWN", lerp(x0, x1, 0.75), yb + 60, 34, DIM, 1.0, wt_="ExtraBold")
        if t >= T_SWING:
            a = seg(t, T_SWING, T_SWING + 0.4)
            ya, yz = lerp(yb, yt, 0.95), lerp(yb, yt, 0.05)
            stroke(c, line((x0, ya), (x1, ya)), HOT, 3, a, 0.5, dash=[14, 10])
            stroke(c, line((x0, yz), (x1, yz)), COLD, 3, a, 0.5, dash=[14, 10])
            xa = x1 + 40
            stroke(c, line((xa, ya + 10), (xa, yz - 10)), CYAN, 6, a, 0.9)
            for yy, d in ((ya, 1), (yz, -1)):
                stroke(c, poly((xa - 16, yy + d * 26), (xa, yy + d * 4), (xa + 16, yy + d * 26), close=False), CYAN, 6, a, 0.9)
            text(c, "> 30 °C SWING", W / 2, 1580, 68, CYAN, a, wt_="Black")
    cap(c, "ONE DAY, HUGE SWING", t, S[1], S[2] - 0.08, 300, 88, WHITE)


def ir_scene(c, t, blanket, t0, label, lcol):
    dunes(c, 1350, t, 1.0, 0.6)
    k = seg(t, t0, t0 + 1.0)
    for x in (250, 540, 830):
        if blanket:
            ir_arrow(c, x, 1300, 880, k)
            ir_arrow(c, x + 60, 880, 1290, seg(t, t0 + 0.9, t0 + 1.8))
        else:
            ir_arrow(c, x, 1300, 760, k)
    if blanket:
        rs = np.random.RandomState(6)
        for i in range(70):
            c.drawCircle(rs.uniform(60, 1020), rs.uniform(800, 900), 9, skia.Paint(AntiAlias=True, Color=col(COLD, 0.7)))
    text(c, label, W / 2, 600, 58, lcol, seg(t, t0 + 0.3, t0 + 0.7), wt_="Black")


def sc_blanket(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_BLANKET, 10, 0.3), t):
        ir_scene(c, t, True, T_WATER, "WATER VAPOR = BLANKET", COLD)
    cap(c, "HUMID AIR TRAPS HEAT", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_dry(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_RADIATE, 10, 0.3), t):
        ir_scene(c, t, False, T_DRY, "RADIATIVE COOLING", IR)
        text(c, "STRAIGHT TO SPACE", W / 2, 690, 44, IR, seg(t, T_RADIATE, T_RADIATE + 0.3), wt_="Black")
    cap(c, "DRY AIR LETS IT ESCAPE", t, S[3], S[4] - 0.08, 300, 84, WHITE)


def sc_sand(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_SAND, T_FAST + 0.3)
    with cam(c, 1.0, W / 2, 960, punch(t, T_FAST, 10, 0.3), t):
        rs = np.random.RandomState(4)
        hc = tuple(int(lerp(HOT[i], COLD[i], k)) for i in range(3))
        for i in range(90):
            gx, gy, gr = rs.uniform(150, 930), rs.uniform(760, 1240), rs.uniform(18, 34)
            c.drawCircle(gx, gy, gr, skia.Paint(AntiAlias=True, Color=col(SANDC, 0.85)))
            c.drawCircle(gx, gy, gr, skia.Paint(AntiAlias=True, Color=col(hc, 0.35 * (1 - k) + 0.1)))
        bar = skia.Path(); bar.addRoundRect(skia.Rect.MakeLTRB(190, 1360, 890, 1420), 30, 30)
        stroke(c, bar, WHITE, 4, 1.0, 0.4)
        lvl = skia.Path(); lvl.addRoundRect(skia.Rect.MakeLTRB(190, 1360, 190 + 700 * (1 - k), 1420), 30, 30)
        fill(c, lvl, hc, 0.9)
        text(c, "HEAT STORED", W / 2, 1490, 40, DIM, 1.0, wt_="ExtraBold")
        if t >= T_FAST:
            text(c, "DRAINS FAST", W / 2, 1580, 64, COLD, seg(t, T_FAST, T_FAST + 0.3), wt_="Black")
    cap(c, "SAND HOLDS LITTLE HEAT", t, S[4], S[5] - 0.08, 300, 84, WHITE)


def sc_night(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_COLD, 12, 0.35), t):
        moon(c, 780, 640, 70, 1.0)
        dunes(c, 1250, t, 1.0, 1.0)
        rs = np.random.RandomState(8)
        for i in range(40):
            fx, fy = rs.uniform(40, 1040), rs.uniform(1260, 1700)
            a = 0.5 + 0.5 * math.sin(t * 5 + i)
            c.drawCircle(fx, fy, 4, skia.Paint(AntiAlias=True, Color=col(WHITE, a * seg(t, T_CLEAR, T_CLEAR + 0.5))))
        if t >= T_CLEAR:
            text(c, "CLEAR + DRY = COLDEST", W / 2, 1000, 60, COLD, seg(t, T_CLEAR, T_CLEAR + 0.3), wt_="Black")
    cap(c, "NOTHING HOLDS THE WARMTH", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_swing), (S[2] - 0.04, sc_blanket), (S[3] - 0.04, sc_dry),
          (S[4] - 0.04, sc_sand), (S[5] - 0.04, sc_night)]


def cues():
    c = [(0.02, "open"), (T_FREEZE, "drop"), (S[1] - 0.04, "cut"), (T_SWING, "ding"), (S[2] - 0.04, "cut"),
         (T_BLANKET, "pick"), (S[3] - 0.04, "cut"), (T_RADIATE, "ding"), (S[4] - 0.04, "cut"), (T_FAST, "pick"),
         (S[5] - 0.04, "cut"), (T_COLD, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "Em"), (S[5], END + 1, "Am")],
    riser=(T_RADIATE - 0.3, T_RADIATE + 0.3), hush=(T_FREEZE - 0.1, T_FREEZE + 0.4),
    sheet=[0.0, T_BAKES + 0.2, T_FREEZE + 0.5, T_SWING + 0.6, T_BLANKET + 0.6, T_RADIATE + 0.6, T_FAST + 0.5,
           T_CLEAR + 0.5, T_COLD + 0.4])
