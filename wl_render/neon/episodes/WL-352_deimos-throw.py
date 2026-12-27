# -*- coding: utf-8 -*-
"""WL-352 "What If You Threw a Ball on Mars's Tiny Moon?" -- Apr 3 2027, B slot. Neon kit episode.

Spine: hook (throw a ball on Deimos: it never comes back down) -> escape speed ~5.6 m/s, about a fast run ->
easy throw ~20 m/s, more than 3x -> leaves Deimos for good but stays in orbit around Mars -> even a normal jump
(3.1 m/s takeoff, ~0.5 m jump on Earth) goes ~2.7 km up and takes ~1 h to come down (point-mass Deimos, M 1.48e15 kg,
r 6.2 km; my own integration, so "about"/"over two kilometers"/"about an hour").
"""
SPEC = {
    "id": "WL-352", "slug": "deimos-throw",
    "title": "What If You Threw a Ball on Mars's Tiny Moon? ⚾",
    "lines": ["Throw a ball on Mars's little moon Deimos, and it would never come back down.",
              "Escape speed there is only about five and a half meters per second. That's a fast run.",
              "An easy throw is about twenty meters per second. More than three times faster.",
              "So the ball leaves Deimos for good. But Mars still holds it, and it ends up circling Mars.",
              "Even a normal jump would carry you over two kilometers up, and take about an hour to land.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 0.98,
    "say": {0: "Throw a ball on Mars's little moon, Dye-moss, and it would never come back down.", 3: "So the ball leaves Dye-moss for good. But Mars still holds it, and it ends up circling Mars."},
    "sources": ['NASA Planetary Fact Sheet (Mars satellites): Deimos mean radius 6.2 km, mass 1.48e15 kg, escape velocity 0.0056 km/s',
                '5.6 m/s = 20 km/h (fast run); casual throw ~20 m/s (72 km/h) -> 3.6x',
                'Deimos orbital speed around Mars ~1.35 km/s, so +20 m/s stays bound to Mars: the ball orbits Mars near Deimos',
                'Jump: 3.1 m/s takeoff, point-mass integration -> max height ~2.7 km, ~65 min round trip (idealised; irregular shape and rotation ignored)'],
    "next_tease": "WHY ARE THERE NO STARS IN MOON PHOTOS?",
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


T_THROW0 = CW("ball", 0.0, 0.7)
T_DEI = CW("dymos", S[0], S[0] + 2.3)
T_NEVER = CW("never", S[0], S[0] + 3.6)
T_ESC = CW("escape", S[1], S[1])
T_FIVE = CW("five", S[1], S[1] + 1.7)
T_RUN = CW("fast", S[1], S[1] + 4.6)
T_20 = CW("20", S[2], S[2] + 1.3)
T_THREE = CW("three", S[2], S[2] + 3.6)
T_LEAVE = CW("leaves", S[3], S[3] + 0.5)
T_MARS = CW("mars", S[3] + 2.0, S[3] + 2.6)
T_CIRC = CW("circling", S[3], S[3] + 4.8)
T_JUMP = CW("jump", S[4], S[4] + 0.8)
T_KM = CW("kilometers", S[4], S[4] + 2.5)
T_HOUR = CW("hour", S[4], S[4] + 4.6)

MARS = (230, 110, 70)
ROCKC = (150, 145, 150)
BALL = (255, 255, 255)


def mars(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 1.6, MARS, 0.25 * a)
    fill(c, circle(x, y, r), MARS, a)
    for dx, dy, rx, ry in ((-0.3, -0.1, 0.35, 0.12), (0.2, 0.25, 0.3, 0.09), (0.1, -0.45, 0.2, 0.07)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x + (dx - rx) * r, y + (dy - ry) * r, x + (dx + rx) * r, y + (dy + ry) * r))
        fill(c, o, (170, 70, 50), 0.7 * a)
    fill(c, circle(x, y - r * 0.86, r * 0.16), WHITE, 0.6 * a)


def deimos_ground(c, t, gy=1350, a=1.0):
    """a curved, cratered horizon: Deimos is so small the ground curves away"""
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(-900, gy, W + 900, gy + 2400))
    fill(c, p, (70, 66, 72), a); stroke(c, p, ROCKC, 5, a, 0.6)
    for x, dy, r in ((180, 70, 40), (420, 120, 26), (760, 60, 50), (930, 160, 30)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - r, gy + dy - r * 0.35, x + r, gy + dy + r * 0.35))
        stroke(c, o, ROCKC, 3, 0.7 * a, 0.0, core=False)


def deimos(c, x, y, s, a=1.0):
    """potato-shaped little moon"""
    p = skia.Path(); p.moveTo(x - 60 * s, y)
    p.cubicTo(x - 64 * s, y - 34 * s, x - 10 * s, y - 46 * s, x + 30 * s, y - 34 * s)
    p.cubicTo(x + 70 * s, y - 22 * s, x + 72 * s, y + 26 * s, x + 34 * s, y + 36 * s)
    p.cubicTo(x - 10 * s, y + 46 * s, x - 56 * s, y + 34 * s, x - 60 * s, y)
    p.close()
    fill(c, p, (100, 96, 102), a); stroke(c, p, ROCKC, max(2, 4 * s ** 0.3), a, 0.5)


def hookcap(c, t, l1, l2, t1, c2=MARS, px=80):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    mars(c, 800, 760, 220)
    deimos_ground(c, t)
    ta = T_THROW0 + 0.9
    arm = (330 + 60, 1350 - 330) if t < ta else (330 + 110, 1350 - 300)
    watt(c, 330, 1370, 1.0, t, look=0.6, arm=arm)
    if t < ta:
        fill(c, circle(*arm, 16), BALL, 1.0)
    else:
        k = t - ta
        bx, by = arm[0] + 150 * k, arm[1] - 95 * k            # straight and away: no arc back
        glow_blob(c, bx, by, 50, BALL, 0.4); fill(c, circle(bx, by, 16), BALL, 1.0)
        for i in range(1, 6):
            fill(c, circle(bx - 26 * i, by + 17 * i, 16 - 2 * i), BALL, 0.25)
    if t >= T_DEI:
        text(c, "DEIMOS", 330, 1560, 54, ROCKC, seg(t, T_DEI, T_DEI + 0.3))
        text(c, "MARS", 800, 1030, 40, MARS, seg(t, T_DEI, T_DEI + 0.3), wt_="ExtraBold")
    if t >= T_NEVER:
        text(c, "NEVER COMES BACK", W / 2, 1700, 60, GOLD, seg(t, T_NEVER, T_NEVER + 0.3))
    hookcap(c, t, "THROW A BALL", "ON MARS'S TINY MOON", S[1] - 0.1, MARS, 78)


def gauge(c, x, y, r, v, vmax, a=1.0, mark=None):
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180, 180)
    stroke(c, p, DIM, 10, a, 0.3)
    for i in range(0, int(vmax) + 1, 5):
        ang = math.pi + math.pi * i / vmax
        stroke(c, line((x + math.cos(ang) * (r - 26), y + math.sin(ang) * (r - 26)), (x + math.cos(ang) * r, y + math.sin(ang) * r)), WHITE, 4, a, 0.3)
        text(c, str(i), x + math.cos(ang) * (r + 44), y + math.sin(ang) * (r + 44), 34, DIM, a, wt_="ExtraBold")
    if mark is not None:
        ang = math.pi + math.pi * mark / vmax
        stroke(c, line((x + math.cos(ang) * (r - 40), y + math.sin(ang) * (r - 40)), (x + math.cos(ang) * (r + 10), y + math.sin(ang) * (r + 10))), GOLD, 8, a, 0.9)
    ang = math.pi + math.pi * clamp(v / vmax)
    stroke(c, line((x, y), (x + math.cos(ang) * (r - 30), y + math.sin(ang) * (r - 30))), GOLD, 8, a, 0.9)
    fill(c, circle(x, y, 16), WHITE, a)


def sc_escape(c, t):
    stage(c, t, ground=False)
    v = 5.6 * eout(seg(t, T_ESC, T_FIVE + 0.6))
    gauge(c, W / 2, 1000, 330, v, 25, 1.0)
    text(c, "%.1f m/s" % v, W / 2, 1120, 100, GOLD, 1.0)
    text(c, "ESCAPE SPEED", W / 2, 1220, 44, WHITE, seg(t, S[1], S[1] + 0.3), wt_="ExtraBold")
    if t >= T_RUN - 0.2:
        b = seg(t, T_RUN - 0.2, T_RUN + 0.2)
        watt(c, 300, 1620, 0.8, t, a=b, walk=t * 16)
        for i in range(3):
            stroke(c, line((180 - i * 20, 1460 + i * 40), (230 - i * 20, 1460 + i * 40)), WHITE, 4, 0.6 * b, 0.3)
        text(c, "= A FAST RUN", 680, 1470, 60, WHITE, b)
        text(c, "(20 km/h)", 680, 1550, 44, DIM, b, wt_="ExtraBold")
    cap(c, "ESCAPE SPEED", t, S[1], S[2] - 0.08, 320, 100, WHITE)


def sc_throw(c, t):
    stage(c, t, ground=False)
    v = lerp(5.6, 20, eout(seg(t, T_20 - 0.4, T_20 + 0.4)))
    gauge(c, W / 2, 1000, 330, v, 25, 1.0, mark=5.6)
    text(c, "%d m/s" % round(v) if v > 6 else "%.1f m/s" % v, W / 2, 1120, 100, GOLD, 1.0)
    text(c, "AN EASY THROW", W / 2, 1220, 44, WHITE, 1.0, wt_="ExtraBold")
    text(c, "ESCAPE", 175, 820, 34, GOLD, 1.0, wt_="ExtraBold")
    if t >= T_THREE - 0.2:
        b = seg(t, T_THREE - 0.2, T_THREE + 0.2)
        text(c, "3.6× TOO FAST", W / 2, 1450, 96, MARS, b, 0.8 + 0.2 * back(b))
        text(c, "TO STAY", W / 2, 1550, 56, WHITE, b)
    cap(c, "NOW THROW IT", t, S[2], S[3] - 0.08, 320, 100, WHITE)


def sc_orbit(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1050; R = 380
    z = lerp(2.6, 1.0, smooth(seg(t, S[3], T_MARS + 0.2)))   # NEW: zoom out from Deimos to the whole Mars system
    th = -1.2 + 0.55 * (t - S[3])
    dx, dy = cx + math.cos(th) * R, cy + math.sin(th) * R * 0.9
    with cam(c, z, lerp(dx, cx, smooth(seg(t, S[3], T_MARS + 0.2))), lerp(dy, cy, smooth(seg(t, S[3], T_MARS + 0.2))), 0, t):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(cx - R, cy - R * 0.9, cx + R, cy + R * 0.9))
        stroke(c, o, ROCKC, 3, 0.6, 0.3, dash=[12, 12])
        mars(c, cx, cy, 150)
        deimos(c, dx, dy, 0.5)
        # the ball: leaves Deimos, then circles Mars on its own, slightly bigger orbit
        k = seg(t, T_LEAVE - 0.2, T_LEAVE + 1.4)
        R2 = R * (1 + 0.12 * eout(k)); th2 = th + 0.25 * eout(k)
        bx, by = cx + math.cos(th2) * R2, cy + math.sin(th2) * R2 * 0.9
        if t >= T_CIRC - 0.3:
            o2 = skia.Path(); o2.addOval(skia.Rect.MakeLTRB(cx - R2, cy - R2 * 0.9, cx + R2, cy + R2 * 0.9))
            stroke(c, o2, BALL, 3, seg(t, T_CIRC - 0.3, T_CIRC + 0.4) * 0.8, 0.5, dash=[20, 14], phase=-t * 60)
        glow_blob(c, bx, by, 30, BALL, 0.5); fill(c, circle(bx, by, 8), BALL, 1.0)
    if t >= T_LEAVE:
        text(c, "LEAVES DEIMOS", W / 2, 1740, 60, WHITE, seg(t, T_LEAVE, T_LEAVE + 0.3))
    if t >= T_CIRC - 0.2:
        text(c, "...BUT ORBITS MARS", W / 2, 1830, 60, MARS, seg(t, T_CIRC - 0.2, T_CIRC + 0.1))
    cap(c, "GONE FOR GOOD", t, S[3], S[4] - 0.08, 320, 100, WHITE)


def sc_jump(c, t):
    stage(c, t, ground=False)
    gy = 1650
    deimos_ground(c, t, gy)
    # height ruler: 0 .. 3 km over 1100 px
    def hy(km): return gy - 1100 * km / 3.0
    x = 880
    stroke(c, line((x, gy), (x, hy(3))), DIM, 4, 1.0, 0.3)
    for km in (1, 2):
        stroke(c, line((x - 20, hy(km)), (x + 20, hy(km))), WHITE, 4, 1.0, 0.3)
        text(c, "%d km" % km, x + 90, hy(km), 38, DIM, 1.0, wt_="ExtraBold")
    k = seg(t, T_JUMP, T_KM + 0.6)
    h = 2.7 * math.sin(math.pi / 2 * eout(k))
    wy = hy(h)
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        watt(c, 420, wy if t >= T_JUMP else gy, 0.7, t, look=0.4)
    if t >= T_JUMP:
        stroke(c, line((420, gy), (420, wy + 10)), GOLD, 3, 0.5, 0.3, dash=[10, 12])
    if t >= T_KM - 0.2:
        b = seg(t, T_KM - 0.2, T_KM + 0.2)
        stroke(c, line((x - 30, hy(2.7)), (x + 30, hy(2.7))), GOLD, 6, b, 0.8)
        text(c, "≈ 2.7 km UP", 600, hy(2.7) + 40 if False else 860, 64, GOLD, b)
    if t >= T_HOUR - 0.3:
        b = seg(t, T_HOUR - 0.3, T_HOUR + 0.1)
        text(c, "≈ 1 HOUR TO LAND", 600, 950, 56, WHITE, b)
    cap(c, "ONE NORMAL JUMP", t, S[4], S[5] - 0.02, 320, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_escape), (S[2] - 0.04, sc_throw), (S[3] - 0.04, sc_orbit), (S[4] - 0.04, sc_jump)]


def cues():
    return sorted([(0.02, "open"), (T_THROW0 + 0.9, "pick"), (T_NEVER, "ding"), (S[1] - 0.04, "cut"), (T_FIVE, "ding"),
                   (S[2] - 0.04, "cut"), (T_THREE, "land"), (S[3] - 0.04, "cut"), (T_CIRC, "ding2"), (S[4] - 0.04, "cut"),
                   (T_KM, "ding"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "G"), (S[3], S[4], "C"), (S[4], END + 1, "Am")],
    riser=(T_THREE - 0.8, T_THREE + 0.1), hush=(T_HOUR - 0.1, T_HOUR + 0.4),
    sheet=[0.0, T_DEI + 0.5, T_NEVER + 0.5, T_FIVE + 0.8, T_RUN + 0.5, T_20 + 0.5, T_THREE + 0.5, T_LEAVE + 0.6, T_CIRC + 0.6, T_JUMP + 0.6, T_KM + 0.6, T_HOUR + 0.6])
