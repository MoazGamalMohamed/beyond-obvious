# -*- coding: utf-8 -*-
"""WL-382 "What If You Watched the Crash That Made the Moon?" -- Apr 18 2027, B slot (R). Neon kit episode.

Spine: hook (~4.5 billion years ago a Mars-sized planet hit the young Earth) -> Theia; the crash melted Earth's
surface into a magma ocean -> debris in orbit gathered into the Moon, in some simulations within hours -> the new
Moon sat at least ~10x closer and looked ~10x wider -> a day lasted about 5 hours -> the Moon still drifts away
~3.8 cm a year.
New for this episode: a 'sky then vs now' shot over Watt (a huge early Moon over the horizon) and a 24 h vs 5 h dial.
Slate fact '~10x closer' kept as 'at least ten times closer' (formation models put it at ~3-6 Earth radii vs ~60 now).
"""
SPEC = {
    "id": "WL-382", "slug": "theia-impact",
    "title": "What If You Watched the Crash That Made the Moon? 🌕",
    "lines": ["About four and a half billion years ago, a planet the size of Mars slammed into the young Earth.",
              "Scientists call it Theia. The crash melted Earth's surface into an ocean of glowing magma.",
              "Debris flew into orbit and clumped into a new world, our Moon. Some simulations say in just hours.",
              "It started at least ten times closer than today, so it looked ten times wider in the sky.",
              "Earth also spun so fast that a whole day lasted about five hours.",
              "The Moon is still drifting away from us, about four centimeters every year.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.05,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Giant-impact hypothesis: Mars-sized Theia hit proto-Earth ~4.5 Gyr ago (Hartmann & Davis 1975; Canup 2012, Science)",
                "Impact left a global magma ocean (Canup 2012; NASA)",
                "Moon may have formed within hours in high-resolution simulations (Kegerreis et al. 2022, ApJL)",
                "Early Moon at ~3-6 Earth radii vs ~60 now -> at least ~10x closer; apparent diameter scales as 1/distance",
                "Early Earth day ~5 h after the impact (Canup 2012; NASA)",
                "Lunar recession ~3.8 cm/yr (Apollo laser ranging, Williams & Boggs)"],
    "next_tease": "WHY DOES THIS VOLCANO BURN BLUE AT NIGHT?",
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


T_MARS = CW("mars", S[0], S[0] + 3.4)
T_SLAM = CW("slammed", S[0], S[0] + 4.0)
T_THEIA = CW("thea", S[1], S[1] + 1.0)
T_MELT = CW("melted", S[1], S[1] + 2.0)
T_MAGMA = CW("magma", S[1], S[1] + 4.6)
T_DEBRIS = CW("debris", S[2], S[2] + 0.2)
T_MOON = CW("moon", S[2], S[2] + 3.4)
T_HOURS = CW("hours", S[2], S[2] + 6.0)
T_TEN = CW("10", S[3], S[3] + 1.2)
T_WIDER = CW("wider", S[3], S[3] + 4.0)
T_SPUN = CW("spun", S[4], S[4] + 0.6)
T_FIVE = CW("5", S[4], CW("five", S[4], S[4] + 3.2))
T_DRIFT = CW("drifting", S[5], S[5] + 1.0)
T_FOUR = CW("4", S[5], S[5] + 2.6)

MAG = (255, 100, 40)
MAGL = (255, 190, 90)
ROCKC = (150, 140, 170)
MOONC = (215, 220, 235)


def proto_earth(c, x, y, r, t, melt=0.0, a=1.0):
    cc = tuple(int(lerp(ROCKC[i], MAG[i], melt)) for i in range(3))
    glow_blob(c, x, y, r * 1.6, MAG, 0.35 * melt * a)
    fill(c, circle(x, y, r), cc, 0.7 * a); stroke(c, circle(x, y, r), MAGL if melt > 0.3 else WHITE, 5, a, 0.6 + melt)
    rs = np.random.RandomState(2)
    for i in range(10):
        ang = rs.uniform(0, 6.28); rr = rs.uniform(0.1, 0.8) * r
        px, py = x + math.cos(ang + t * 0.2) * rr, y + math.sin(ang + t * 0.2) * rr * 0.9
        fill(c, circle(px, py, r * 0.06), MAGL if melt > 0.3 else (110, 100, 130), (0.4 + 0.5 * melt) * a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    # Theia approaches from the upper left and grazes Earth at T_SLAM
    ex, ey, er = 620, 1020, 230
    k = seg(t, 0.0, T_SLAM)
    tx, ty = lerp(220, ex - er * 0.9, ein(k) * 0.9 + 0.1 * k), lerp(700, ey - er * 0.55, ein(k) * 0.9 + 0.1 * k)
    with cam(c, 1.0 + 0.05 * k, ex, ey, punch(t, T_SLAM, 20, 0.6), t):
        proto_earth(c, ex, ey, er, t, seg(t, T_SLAM, T_SLAM + 0.8))
        if t < T_SLAM + 0.15:
            fill(c, circle(tx, ty, er * 0.53), (200, 160, 220), 0.75); stroke(c, circle(tx, ty, er * 0.53), WHITE, 5, 1.0, 0.7)
            text(c, "THEIA", tx, ty + er * 0.53 + 50, 44, (200, 160, 220), 1.0)
        sparks(c, ex - er * 0.8, ey - er * 0.6, t, T_SLAM, 26, MAGL, 420, seed=3, life=0.9)
        ring(c, ex - er * 0.8, ey - er * 0.6, t, T_SLAM, 300, MAGL, 0.7, 10)
    text(c, "≈ 4.5 BILLION YEARS AGO", W / 2, 1450, 60, MAGL, 1.0)
    if t >= T_MARS - 0.1:
        text(c, "A MARS-SIZED PLANET", W / 2, 1550, 52, WHITE, seg(t, T_MARS - 0.1, T_MARS + 0.2))
    cap(c, "THE CRASH THAT MADE THE MOON", t, -0.4, S[1] - 0.08, 330, 64, WHITE)


def sc_magma(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.4, W / 2, 1020, 0, t):
        proto_earth(c, W / 2, 1020, 300, t, 1.0)
        for i in range(14):                                  # bubbling magma
            ang = i * 0.45 + t * 0.1
            x = W / 2 + math.cos(ang) * 230; y = 1020 + math.sin(ang) * 200
            rr = 14 + 8 * math.sin(t * 5 + i)
            stroke(c, circle(x, y, rr), MAGL, 3, 0.7, 0.8)
    if t >= T_THEIA - 0.1:
        text(c, "HIT BY THEIA", W / 2, 1700, 50, (200, 160, 220), seg(t, T_THEIA - 0.1, T_THEIA + 0.2))
    if t >= T_MAGMA - 0.1:
        text(c, "AN OCEAN OF MAGMA", W / 2, 1600, 70, MAG, seg(t, T_MAGMA - 0.1, T_MAGMA + 0.2))
    cap(c, "EARTH MELTS", t, S[1], S[2] - 0.08, 330, 100, WHITE)


def sc_ring(c, t):
    stage(c, t, ground=False)
    ex, ey = W / 2, 1020
    proto_earth(c, ex, ey, 170, t, 0.8)
    k = seg(t, S[2] + 0.1, T_MOON + 0.6)
    rs = np.random.RandomState(5)
    for i in range(220):
        ang = rs.uniform(0, 6.28) + t * rs.uniform(0.3, 0.6)
        rr = rs.uniform(260, 420)
        # clumping: particles pull toward the moon's position as k grows
        mang = t * 0.45
        ang = lerp(ang, mang + rs.uniform(-0.15, 0.15), ein(k) * 0.9)
        rr = lerp(rr, 380, ein(k) * 0.9)
        x, y = ex + math.cos(ang) * rr, ey + math.sin(ang) * rr * 0.35
        fill(c, circle(x, y, 3), MAGL if i % 3 else MOONC, 0.8 * (1 - 0.7 * ein(k)))
    if k > 0.6:
        mang = t * 0.45
        mx, my = ex + math.cos(mang) * 380, ey + math.sin(mang) * 380 * 0.35
        fill(c, circle(mx, my, 60 * seg(k, 0.6, 1.0)), MOONC, 0.9); stroke(c, circle(mx, my, 60 * seg(k, 0.6, 1.0)), WHITE, 4, 1.0, 0.6)
    if t >= T_MOON - 0.1:
        text(c, "OUR MOON IS BORN", W / 2, 1460, 70, MOONC, seg(t, T_MOON - 0.1, T_MOON + 0.2))
    if t >= T_HOURS - 0.1:
        text(c, "MAYBE IN JUST HOURS", W / 2, 1560, 52, MAGL, seg(t, T_HOURS - 0.1, T_HOURS + 0.2))
    cap(c, "DEBRIS BECOMES A MOON", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def sc_sky(c, t):
    stage(c, t)
    # split: THEN (left) huge moon over the horizon, NOW (right) small moon; Watt on each side
    k = eout(seg(t, T_TEN - 0.3, T_WIDER))
    stroke(c, line((W / 2, 480), (W / 2, G)), DIM, 3, 0.6, 0.2, dash=[10, 10])
    fill(c, circle(W * 0.25, 860, lerp(22, 220, k)), MOONC, 0.85); stroke(c, circle(W * 0.25, 860, lerp(22, 220, k)), WHITE, 4, 1.0, 0.6)
    fill(c, circle(W * 0.75, 860, 22), MOONC, 0.85)
    watt(c, W * 0.25, G, 0.7, t, look=-0.3)
    watt(c, W * 0.75, G, 0.7, t, look=-0.3)
    text(c, "THEN", W * 0.25, 560, 50, MAGL, 1.0)
    text(c, "NOW", W * 0.75, 560, 50, CYAN, 1.0)
    if t >= T_TEN - 0.1:
        text(c, "≥ 10× CLOSER", W / 2, 1460, 84, MOONC, seg(t, T_TEN - 0.1, T_TEN + 0.2))
    if t >= T_WIDER - 0.1:
        text(c, "≈ 10× WIDER IN THE SKY", W / 2, 1560, 52, WHITE, seg(t, T_WIDER - 0.1, T_WIDER + 0.2))
    cap(c, "A GIANT IN THE SKY", t, S[3], S[4] - 0.08, 330, 90, WHITE)


def dial(c, x, y, r, hours, t, color, label, a=1.0, speed=1.0):
    stroke(c, circle(x, y, r), color, 6, a, 0.7)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((x + math.cos(ang) * r * 0.85, y + math.sin(ang) * r * 0.85), (x + math.cos(ang) * r, y + math.sin(ang) * r)), color, 3, a, 0.3)
    ang = -math.pi / 2 + t * speed
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8)), color, 6, a, 0.9)
    text(c, label, x, y + r + 70, 56, color, a)


def sc_day(c, t):
    stage(c, t, ground=False)
    # spinning globes: today's Earth slow, early Earth ~5x faster
    a = seg(t, S[4], S[4] + 0.3)
    dial(c, 300, 900, 180, 24, t, CYAN, "TODAY: 24 h", a, 0.6)
    dial(c, 780, 900, 180, 5, t, MAGL, "THEN: ≈ 5 h", seg(t, T_FIVE - 0.2, T_FIVE + 0.1), 0.6 * 24 / 5)
    if t >= T_SPUN - 0.1:
        text(c, "EARTH SPUN ~5× FASTER", W / 2, 1460, 60, WHITE, seg(t, T_SPUN - 0.1, T_SPUN + 0.2))
    cap(c, "A 5-HOUR DAY", t, S[4], S[5] - 0.08, 330, 100, WHITE)


def sc_drift(c, t):
    stage(c, t, ground=False)
    # Earth left, Moon right inching away; a laser beam bouncing off a reflector
    ex, ey = 200, 1000
    fill(c, circle(ex, ey, 90), (40, 110, 220), 0.9); stroke(c, circle(ex, ey, 90), (140, 200, 255), 4, 1.0, 0.7)
    mx = 700 + 40 * seg(t, S[5], S[6] + 1)
    fill(c, circle(mx, ey, 50), MOONC, 0.9); stroke(c, circle(mx, ey, 50), WHITE, 4, 1.0, 0.6)
    ph = ((t - S[5]) * 1.2) % 1.0
    bx = lerp(ex + 90, mx - 50, 1 - abs(1 - 2 * ph))
    stroke(c, line((ex + 90, ey), (bx, ey)), RED, 4, 0.9, 1.0)
    if t >= T_FOUR - 0.1:
        dim_arrow(c, mx - 50, mx + 90, ey + 150, "≈ 3.8 cm / YEAR", GOLD, seg(t, T_FOUR - 0.1, T_FOUR + 0.4), px=50)
    if t >= T_DRIFT - 0.1:
        text(c, "STILL DRIFTING AWAY", W / 2, 1460, 66, MOONC, seg(t, T_DRIFT - 0.1, T_DRIFT + 0.2))
        text(c, "MEASURED BY LASER SINCE APOLLO", W / 2, 1560, 40, DIM, seg(t, T_DRIFT, T_DRIFT + 0.3), wt_="ExtraBold")
    cap(c, "GOODBYE, SLOWLY", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_magma), (S[2] - 0.04, sc_ring), (S[3] - 0.04, sc_sky),
          (S[4] - 0.04, sc_day), (S[5] - 0.04, sc_drift)]


def cues():
    return sorted([(0.02, "open"), (T_SLAM, "drop"), (S[1] - 0.04, "cut"), (T_MAGMA, "land"), (S[2] - 0.04, "cut"),
                   (T_MOON, "ding"), (S[3] - 0.04, "cut"), (T_WIDER, "ding2"), (S[4] - 0.04, "cut"), (T_FIVE, "land"),
                   (S[5] - 0.04, "cut"), (T_FOUR, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], END + 1, "Dm")],
    riser=(T_SLAM - 0.8, T_SLAM + 0.1), hush=(T_FOUR - 0.1, T_FOUR + 0.5),
    sheet=[0.0, T_SLAM + 0.3, T_MAGMA + 0.6, T_MOON + 0.6, T_HOURS + 0.5, T_WIDER + 0.5, T_FIVE + 0.6, T_FOUR + 0.8])
