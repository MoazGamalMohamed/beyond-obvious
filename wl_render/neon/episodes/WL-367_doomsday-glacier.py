# -*- coding: utf-8 -*-
"""WL-367 "Why Is One Glacier Called the Doomsday Glacier?" -- Apr 11 2027, A slot. Neon kit episode (fear beat,
calm end).

Spine: hook (an Antarctic glacier nicknamed Doomsday, about the size of Great Britain) -> Thwaites, losing ~50 billion
tonnes a year -> warm ocean water melts it from below -> on its own ~65 cm of sea level -> it is a cork holding back
more ice -> calm payoff: it plays out over centuries, and how much we warm the planet still decides how fast.
"""
SPEC = {
    "id": "WL-367", "slug": "doomsday-glacier",
    "title": "Why Is One Glacier Called the Doomsday Glacier? 🧊",
    "lines": ["One glacier in Antarctica is nicknamed the Doomsday Glacier, and it's about the size of Great Britain.",
              "It's called Thwaites, and it's losing about fifty billion tonnes of ice every year.",
              "Warm ocean water is sneaking underneath, melting it from below.",
              "On its own, it holds enough ice to raise sea levels by about sixty-five centimeters.",
              "And it acts like a cork, holding back even more ice behind it.",
              "But this plays out over centuries, and how much we warm the planet still decides how fast.",
              "Follow for a new what if, every day."],
    "say": {1: "It's called Thwaits, and it's losing about fifty billion tonnes of ice every year."},
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Thwaites Glacier, West Antarctica: ~192,000 km2, roughly the size of Great Britain (~209,000 km2) or Florida (International Thwaites Glacier Collaboration, ITGC)",
                "Ice loss ~50 billion tonnes per year; ~4% of global sea-level rise (ITGC / NASA)",
                "Warm Circumpolar Deep Water melts the ice from below at the grounding line (Schmidt et al. 2023, Nature; Davis et al. 2023, Nature)",
                "Holds ~65 cm of sea-level equivalent; buttresses neighbouring West Antarctic ice (ITGC; Rignot et al.)",
                "Collapse timescale: centuries; rate depends on future warming (IPCC AR6 WG1 ch. 9; ITGC)"],
    "next_tease": "WHAT IF HUMANS COULD EAT SUNLIGHT?",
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


T_DOOM = CW("doomsday", S[0], S[0] + 2.8)
T_SIZE = CW("size", S[0], S[0] + 5.2)
T_BRIT = CW("britain", S[0], S[0] + 6.1)
T_THW = CW("thwaites", S[1], S[1] + 0.4)
T_50 = CW("50", S[1], S[1] + 2.3)
T_YEAR = CW("year", S[1], S[1] + 4.5)
T_WARM = CW("warm", S[2], S[2])
T_UNDER = CW("underneath", S[2], S[2] + 1.5)
T_BELOW = CW("below", S[2], S[2] + 3.5)
T_RAISE = CW("raise", S[3], S[3] + 2.1)
T_65 = CW("65", S[3], S[3] + 3.7)
T_CORK = CW("cork", S[4], S[4] + 0.8)
T_BACK = CW("back", S[4], S[4] + 1.9)
T_CENT = CW("centuries", S[5], S[5] + 1.4)
T_PLAN = CW("planet", S[5], S[5] + 3.7)
T_FAST = CW("fast", S[5], S[5] + 5.2)

ICE = (200, 235, 255)
SEAC = (40, 90, 160)
WARMW = (255, 140, 80)
SEA_Y = 1150


def sea(c, t, y=SEA_Y, a=1.0):
    sh = skia.GradientShader.MakeLinear([(0, y), (0, H)], [col(SEAC, 0.8 * a), col((6, 14, 30), 0.95 * a)])
    c.drawRect(skia.Rect.MakeLTRB(0, y, W, H), skia.Paint(Shader=sh))
    p = skia.Path()
    for i in range(61):
        x = -20 + (W + 40) * i / 60; yy = y + 6 * math.sin(x / 50 + t * 2)
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    stroke(c, p, CYAN, 4, 0.8 * a, 0.7)


def ice_sheet(c, t, a=1.0, front=820, k_calve=0.0):
    """side view: the ice sheet rises inland (left), flows down to a floating shelf that ends in a cliff"""
    p = skia.Path(); p.moveTo(-20, 1500); p.lineTo(-20, 720)
    p.cubicTo(200, 730, 500, 860, 700, 1060); p.lineTo(front, 1090); p.lineTo(front, SEA_Y + 80)
    p.lineTo(620, SEA_Y + 90); p.cubicTo(500, 1300, 300, 1420, -20, 1500); p.close()
    fill(c, p, ICE, 0.22 * a); stroke(c, p, ICE, 5, a, 0.9)
    for i in range(5):                                       # crevasses / flow lines
        x = 120 + i * 130
        stroke(c, line((x, 760 + i * 60), (x + 40, 800 + i * 64)), ICE, 3, 0.5 * a, 0.3)
    if k_calve > 0:                                          # an iceberg breaking off and drifting
        bx = front + 20 + 160 * k_calve; by = SEA_Y - 40 + 30 * k_calve
        b = poly((bx, by), (bx + 90, by - 10), (bx + 110, by + 110), (bx - 10, by + 120))
        fill(c, b, ICE, 0.25 * a); stroke(c, b, ICE, 4, a, 0.8)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sea(c, t)
    ice_sheet(c, t, 1.0, 820, seg(t, 0.2, 4.0))
    if t >= T_DOOM:
        text(c, "THE DOOMSDAY GLACIER", W / 2, 560, 60, ICE, seg(t, T_DOOM, T_DOOM + 0.25))
    if t >= T_SIZE:
        a = seg(t, T_SIZE, T_SIZE + 0.25)
        text(c, "≈ 192,000 km²", W / 2, 1640, 84, CYAN, a)
        text(c, "ABOUT THE SIZE OF GREAT BRITAIN", W / 2, 1740, 44, WHITE, seg(t, T_BRIT - 0.1, T_BRIT + 0.2), wt_="ExtraBold")
    text(c, "ANTARCTICA", W / 2, 440, 44, DIM, 1.0 - seg(t, T_DOOM - 0.3, T_DOOM), wt_="ExtraBold")
    cap(c, "ONE GLACIER, ONE NICKNAME", t, -0.4, S[1] - 0.08, 330, 74, WHITE)


def sc_loss(c, t):
    stage(c, t, ground=False)
    sea(c, t, 1250)
    # the ice cliff, chunks falling off it
    cliff = poly((-20, 620), (560, 640), (600, 1340), (-20, 1340))
    fill(c, cliff, ICE, 0.2); stroke(c, cliff, ICE, 5, 1.0, 0.9)
    rs = np.random.RandomState(4)
    for i in range(12):
        t0 = S[1] + i * 0.4 + rs.uniform(0, 0.3)
        if t < t0: continue
        k = clamp((t - t0) / 0.9)
        x = 600 + rs.uniform(10, 90) + 120 * k; y = lerp(940 + rs.uniform(0, 250), 1260, ein(k))
        s = rs.uniform(30, 60)
        b = poly((x - s / 2, y - s / 2), (x + s / 2, y - s / 2), (x + s / 2, y + s / 2), (x - s / 2, y + s / 2))
        fill(c, b, ICE, 0.3); stroke(c, b, ICE, 3, 1.0 - 0.5 * seg(k, 0.9, 1.0), 0.8)
    n = int(lerp(0, 50, seg(t, T_50 - 0.6, T_50 + 0.4)))
    text(c, "%d BILLION" % n, 810, 640, 70, CYAN, seg(t, T_50 - 0.6, T_50 - 0.3))
    text(c, "TONNES OF ICE", 830, 730, 46, WHITE, seg(t, T_50, T_50 + 0.3), wt_="ExtraBold")
    text(c, "EVERY YEAR", 830, 800, 46, WHITE, seg(t, T_YEAR - 0.1, T_YEAR + 0.2), wt_="ExtraBold")
    if t >= T_THW:
        text(c, "THWAITES GLACIER", W / 2, 1720, 64, ICE, seg(t, T_THW, T_THW + 0.25))
    cap(c, "IT'S SHRINKING FAST", t, S[1], S[2] - 0.08, 330, 82, WHITE)


def sc_under(c, t):
    stage(c, t, ground=False)
    sea(c, t, 900)
    bed = poly((-20, 1700), (300, 1560), (600, 1620), (900, 1500), (W + 20, 1540), (W + 20, H), (-20, H))
    fill(c, bed, (70, 55, 50), 0.9); stroke(c, bed, (180, 140, 110), 4, 1.0, 0.5)
    text(c, "BEDROCK", 200, 1800, 40, (180, 140, 110), 1.0, wt_="ExtraBold")
    melt = seg(t, T_UNDER, T_BELOW + 0.6)
    # ice resting on the bedrock on the left, floating on the right; its underside thins as warm water gets in
    under = skia.Path(); under.moveTo(-20, 1620)
    under.cubicTo(300, 1570 - 60 * melt, 600, 1360 - 120 * melt, W + 20, 1230 - 80 * melt)
    icep = skia.Path(under); icep.lineTo(W + 20, 860); icep.lineTo(-20, 760); icep.close()
    fill(c, icep, ICE, 0.2); stroke(c, icep, ICE, 5, 1.0, 0.9)
    k = seg(t, T_WARM - 0.1, T_UNDER + 0.4)
    for i in range(3):
        y = 1500 - i * 70 + (0 if i else 0)
        x1 = lerp(W, 280 + i * 120, eout(k))
        stroke(c, line((W + 20, y + 60), (x1, y - 40 * i + 40)), WARMW, 7, 0.9, 1.0, dash=[30, 18], phase=t * 90)
    if t >= T_WARM:
        text(c, "WARM OCEAN WATER", 760, 1820, 50, WARMW, seg(t, T_WARM, T_WARM + 0.25))
    if t >= T_BELOW:
        text(c, "MELTING FROM BELOW", W / 2, 640, 60, ICE, seg(t, T_BELOW, T_BELOW + 0.25))
    cap(c, "THE ATTACK FROM UNDERNEATH", t, S[2], S[3] - 0.08, 330, 70, WHITE)


def sc_level(c, t):
    stage(c, t, ground=False)
    # to scale: Watt stands 1.7 m tall = 260 px (153 px per m), so 65 cm = 99 px
    floor = 1500; ppm = 260 / 1.7
    pier = poly((140, floor), (940, floor), (940, floor + 40), (140, floor + 40))
    fill(c, pier, (90, 80, 70), 0.8); stroke(c, pier, (200, 180, 150), 4, 1.0, 0.5)
    k = eout(seg(t, T_RAISE, T_65 + 0.5))
    wy = floor - 0.65 * ppm * k
    sh = skia.GradientShader.MakeLinear([(0, wy), (0, H)], [col(SEAC, 0.7), col((6, 14, 30), 0.9)])
    c.drawRect(skia.Rect.MakeLTRB(0, wy, W, H), skia.Paint(Shader=sh))
    stroke(c, line((0, wy), (W, wy)), CYAN, 5, 1.0, 0.9)
    watt(c, 420, floor, 260 / 250.0, t, 1.0)
    # the ruler
    rx = 700
    stroke(c, line((rx, floor), (rx, floor - 1.0 * ppm)), WHITE, 5, 1.0, 0.5)
    for cm in range(0, 101, 10):
        y = floor - cm / 100 * ppm
        stroke(c, line((rx, y), (rx + (40 if cm % 50 == 0 else 22), y)), WHITE, 3, 0.8, 0.2)
    text(c, "1 m", rx - 70, floor - ppm, 40, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_65:
        a = seg(t, T_65, T_65 + 0.25)
        stroke(c, line((rx - 30, floor - 0.65 * ppm), (rx + 60, floor - 0.65 * ppm)), GOLD, 6, a, 1.0)
        text(c, "+65 cm", rx + 170, floor - 0.65 * ppm, 70, GOLD, a)
    text(c, "THWAITES ALONE", W / 2, 1000, 60, ICE, seg(t, S[3], S[3] + 0.4))
    cap(c, "SEA LEVEL: +65 cm", t, S[3], S[4] - 0.08, 330, 88, WHITE)


def sc_cork(c, t):
    stage(c, t, ground=False)
    # a bottle on its side: the neck is the glacier mouth, Thwaites is the cork, inland ice fills the bottle
    cx, cy = 460, 1080
    b = skia.Path()
    b.moveTo(780, cy - 70); b.lineTo(860, cy - 70); b.lineTo(860, cy + 70); b.lineTo(780, cy + 70)
    b.cubicTo(700, cy + 70, 680, cy + 250, 560, cy + 250); b.lineTo(120, cy + 250); b.cubicTo(80, cy + 250, 80, cy - 250, 120, cy - 250)
    b.lineTo(560, cy - 250); b.cubicTo(680, cy - 250, 700, cy - 70, 780, cy - 70)
    fill(c, b, ICE, 0.10); stroke(c, b, WHITE, 6, 1.0, 0.7)
    push = 14 * max(0, math.sin(t * 3)) * seg(t, T_BACK - 0.2, T_BACK + 0.3)
    for i in range(6):
        x = 160 + (i % 3) * 140 + push; y = cy - 120 + (i // 3) * 220
        stroke(c, line((x, y), (x + 90, y)), ICE, 5, 0.8, 0.8)
        stroke(c, line((x + 70, y - 16), (x + 90, y), (x + 70, y + 16)), ICE, 5, 0.8, 0.8)
    ck = poly((800 + push * 0.3, cy - 66), (900 + push * 0.3, cy - 76), (900 + push * 0.3, cy + 76), (800 + push * 0.3, cy + 66))
    fill(c, ck, CYAN, 0.5 * seg(t, T_CORK - 0.2, T_CORK + 0.1) + 0.2); stroke(c, ck, CYAN, 5, 1.0, 0.9)
    text(c, "THWAITES", 850, cy - 150, 44, CYAN, seg(t, T_CORK, T_CORK + 0.25), wt_="ExtraBold")
    if t >= T_BACK:
        text(c, "MORE ICE BEHIND IT", 400, cy + 340, 56, ICE, seg(t, T_BACK, T_BACK + 0.25))
    cap(c, "THE CORK IN THE BOTTLE", t, S[4], S[5] - 0.08, 330, 76, WHITE)


def sc_calm(c, t):
    stage(c, t, ground=False)
    # an hourglass for "centuries" + a warming dial that sets how fast the sand runs
    hx, hy = 330, 1000
    hg = skia.Path(); hg.moveTo(hx - 130, hy - 260); hg.lineTo(hx + 130, hy - 260); hg.lineTo(hx + 12, hy); hg.lineTo(hx + 130, hy + 260)
    hg.lineTo(hx - 130, hy + 260); hg.lineTo(hx - 12, hy); hg.close()
    stroke(c, hg, WHITE, 6, 1.0, 0.7)
    k = seg(t, S[5], END) * 0.5
    top = poly((hx - 130 * (1 - k), hy - 260 * (1 - k)), (hx + 130 * (1 - k), hy - 260 * (1 - k)), (hx + 10, hy - 6), (hx - 10, hy - 6))
    fill(c, top, ICE, 0.6)
    bot = poly((hx - 130 * k ** 0.5, hy + 260 - 200 * k), (hx + 130 * k ** 0.5, hy + 260 - 200 * k), (hx + 130, hy + 258), (hx - 130, hy + 258))
    fill(c, bot, ICE, 0.6)
    stroke(c, line((hx, hy), (hx, hy + 250)), ICE, 3, 0.7, 0.5, dash=[8, 10], phase=-t * 40)
    if t >= T_CENT:
        text(c, "CENTURIES", hx, hy + 360, 60, ICE, seg(t, T_CENT, T_CENT + 0.25))
    # the dial
    dx, dy, r = 790, 1000, 170
    stroke(c, circle(dx, dy, r), WHITE, 5, 1.0, 0.6)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(dx - r + 22, dy - r + 22, dx + r - 22, dy + r - 22), 150, 240)
    stroke(c, arc, CYAN, 12, 0.8, 0.8)
    ang = math.radians(150 + 240 * (0.5 + 0.35 * math.sin(t * 1.2)) * seg(t, T_PLAN - 0.4, T_PLAN + 0.2) + 0.0)
    stroke(c, line((dx, dy), (dx + math.cos(ang) * r * 0.75, dy + math.sin(ang) * r * 0.75)), GOLD, 7, 1.0, 0.9)
    fill(c, circle(dx, dy, 14), GOLD, 1.0)
    text(c, "SLOWER", dx - 120, dy + 200, 34, CYAN, 1.0, wt_="ExtraBold"); text(c, "FASTER", dx + 120, dy + 200, 34, WARMW, 1.0, wt_="ExtraBold")
    if t >= T_PLAN:
        text(c, "HOW MUCH WE WARM", dx, dy + 360, 46, GOLD, seg(t, T_PLAN, T_PLAN + 0.25), wt_="ExtraBold")
    if t >= T_FAST:
        text(c, "STILL UP TO US", W / 2, 1700, 70, WHITE, seg(t, T_FAST, T_FAST + 0.25))
    cap(c, "NOT OVERNIGHT", t, S[5], S[6] - 0.02, 330, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_loss), (S[2] - 0.04, sc_under), (S[3] - 0.04, sc_level),
          (S[4] - 0.04, sc_cork), (S[5] - 0.04, sc_calm)]


def cues():
    return sorted([(0.02, "open"), (T_SIZE, "ding"), (S[1] - 0.04, "cut"), (T_50, "land"), (S[2] - 0.04, "cut"),
                   (T_BELOW, "pick"), (S[3] - 0.04, "cut"), (T_65, "ding"), (S[4] - 0.04, "cut"), (T_CORK, "pick"),
                   (S[5] - 0.04, "cut"), (T_FAST, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[3], "F"), (S[3], S[4], "Em"), (S[4], S[5], "G"), (S[5], END + 1, "C")],
    riser=(T_65 - 0.8, T_65 + 0.1), hush=(T_CENT - 0.1, T_CENT + 0.4),
    sheet=[0.0, T_SIZE + 0.5, T_BRIT + 0.6, T_50 + 0.6, T_YEAR + 0.4, T_UNDER + 0.6, T_BELOW + 0.4, T_65 + 0.6, T_BACK + 0.5, T_CENT + 0.5, T_FAST + 0.4])
