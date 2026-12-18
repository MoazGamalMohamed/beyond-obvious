# -*- coding: utf-8 -*-
"""WL-341 "Why Do Clouds Sometimes Look Like Ocean Waves?" -- Mar 29 2027, A slot. Neon kit episode.

Spine: hook (a cloud forms a row of breaking waves) -> fact (the air really curls) -> why (fast air sliding
over slow air: wind shear) -> the boundary ripples then curls like surf -> name (Kelvin-Helmholtz
instability; lasts minutes) -> value (same swirls on Jupiter's band edges). Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-341", "slug": "wave-clouds",
    "title": "Why Do Clouds Sometimes Look Like Ocean Waves?",
    "lines": ['Sometimes a cloud forms a perfect row of breaking ocean waves.', "It's not a trick of the eye. The air really is curling over.", 'It happens when a fast layer of air slides over a slower one.', 'Where they rub, the boundary ripples, then curls over like surf.', "It's called the Kelvin-Helmholtz instability, and the waves last only minutes.", "The same swirls show up in Jupiter's cloud bands, too.", 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Kelvin-Helmholtz instability: velocity shear across a density interface; AMS Glossary', 'Kelvin-Helmholtz (fluctus) clouds are short-lived, typically minutes', "KH billows observed at Jupiter's belt/zone boundaries (NASA Juno/Voyager)"],
    "next_tease": "WHAT IF YOU LIVED ON A PLANET WITH NO NIGHT?",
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


T_ROW = CW("row", S[0], S[0] + 2.0)
T_CURL = CW("curling", S[1], S[1] + 2.8)
T_FAST = CW("fast", S[2], S[2] + 1.4)
T_SLOW = CW("slower", S[2], S[2] + 3.0)
T_RIPPLE = CW("ripples", S[3], S[3] + 1.6)
T_SURF = CW("surf", S[3], S[3] + 3.2)
T_KELVIN = CW("Kelvin", S[4], S[4] + 1.0)
T_MIN = CW("minutes", S[4], S[4] + 4.2)
T_JUP = CW("Jupiter", S[5], S[5] + 1.6)

CLOUD = (235, 240, 255)
SKY = (255, 150, 110)


def billow(cx, cy, R, k=1.0):
    """a breaking-wave curl: rises from the left, over the top, spirals in to the right. k = how far it has rolled"""
    p = skia.Path()
    p.moveTo(cx - 2.2 * R, cy + R)
    p.quadTo(cx - 1.4 * R, cy + R, cx - R, cy)
    turns = 0.25 + 1.75 * clamp(k)
    n = 60
    for i in range(n + 1):
        ph = math.pi + 2 * math.pi * turns * i / n
        r = R * (1 - 0.55 * (ph - math.pi) / (3.5 * math.pi))
        p.lineTo(cx + r * math.cos(ph), cy + r * math.sin(ph))
    return p


def billow_row(c, y, R, t, k=1.0, a=1.0, x0=-60, n=5, color=CLOUD):
    sp = 2.9 * R
    for i in range(n):
        cx = x0 + R * 2.2 + i * sp + (t * 18) % sp
        if cx - 2.2 * R > W + 40: continue
        stroke(c, billow(cx, y, R, k), color, 7, a, 0.9)
    stroke(c, line((-40, y + R), (W + 40, y + R)), color, 5, 0.5 * a, 0.6)


def sky(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 1100), (0, 1600)], [col(SKY, 0.0), col(SKY, 0.25)])
    c.drawRect(skia.Rect.MakeLTRB(0, 1100, W, 1600), skia.Paint(Shader=sh))
    hills = poly((-20, 1600), (200, 1480), (420, 1560), (700, 1440), (1100, 1580), (1100, 1920), (-20, 1920))
    fill(c, hills, (12, 16, 36), 1.0); stroke(c, poly((-20, 1600), (200, 1480), (420, 1560), (700, 1440), (1100, 1580), close=False), DIM, 3, 0.7, 0.3)


def arrows(c, y, n, length, color, t, a=1.0, speed=1.0):
    for i in range(n):
        x = ((i / n) * (W + 300) + t * 240 * speed) % (W + 300) - 150
        stroke(c, line((x, y), (x + length, y)), color, 6, a, 0.7)
        fill(c, poly((x + length + 20, y), (x + length - 4, y - 14), (x + length - 4, y + 14)), color, a)


def sc_hook(c, t):
    sky(c, t)
    billow_row(c, 860, 120, t, 1.0, seg(t, 0.05, 0.5))
    if t >= T_ROW:
        text(c, "A ROW OF BREAKING WAVES", W / 2, 1180, 46, CLOUD, seg(t, T_ROW, T_ROW + 0.3))
    cap(c, "WAVES MADE OF CLOUD", t, 0.1, S[1] - 0.08, 330, 80, WHITE)


def sc_fact(c, t):
    sky(c, t)
    k = 0.6 + 0.4 * math.sin((t - S[1]) * 1.6) ** 2
    billow_row(c, 860, 140, t, k, 1.0, n=4)
    if t >= T_CURL:
        text(c, "THE AIR REALLY CURLS", W / 2, 1180, 50, GOLD, seg(t, T_CURL, T_CURL + 0.3))
    cap(c, "NOT A TRICK OF THE EYE", t, S[1], S[2] - 0.08, 330, 72, WHITE)


def sc_layers(c, t):
    stage(c, t, ground=False)
    mid = 960
    fill(c, poly((0, 560), (W, 560), (W, mid), (0, mid)), CYAN, 0.08)
    fill(c, poly((0, mid), (W, mid), (W, 1360), (0, 1360)), GOLD, 0.06)
    stroke(c, line((-20, mid), (W + 20, mid)), CLOUD, 5, 0.9, 0.7)
    if t >= T_FAST - 0.2:
        a = seg(t, T_FAST - 0.2, T_FAST + 0.2)
        arrows(c, 700, 4, 200, CYAN, t, a, 2.2); arrows(c, 830, 4, 200, CYAN, t + 0.3, a, 2.2)
        text(c, "FAST AIR", W / 2, 620, 50, CYAN, a)
    if t >= T_SLOW - 0.2:
        a = seg(t, T_SLOW - 0.2, T_SLOW + 0.2)
        arrows(c, 1090, 5, 70, GOLD, t, a, 0.5); arrows(c, 1220, 5, 70, GOLD, t + 0.5, a, 0.5)
        text(c, "SLOW AIR", W / 2, 1310, 50, GOLD, a)
    cap(c, "FAST OVER SLOW", t, S[2], S[3] - 0.08, 330, 92, WHITE)


def sc_roll(c, t):
    stage(c, t, ground=False)
    mid = 960
    k = seg(t, T_RIPPLE, T_SURF + 0.4)
    if k < 0.35:                                         # ripple phase: a growing sine on the boundary
        amp = 10 + 160 * k
        pth = skia.Path()
        for i in range(181):
            x = -20 + (W + 40) * i / 180
            yy = mid + amp * math.sin(2 * math.pi * x / 360 - t * 2)
            (pth.moveTo if i == 0 else pth.lineTo)(x, yy)
        stroke(c, pth, CLOUD, 6, 1.0, 0.9)
    else:
        billow_row(c, mid - 60, 115, t, (k - 0.35) / 0.65, 1.0, x0=-20, n=4)
    arrows(c, 660, 4, 180, CYAN, t, 0.6, 2.2)
    arrows(c, 1270, 5, 60, GOLD, t, 0.6, 0.5)
    if t >= T_RIPPLE:
        text(c, "WIND SHEAR", W / 2, 1450, 56, GOLD, seg(t, T_RIPPLE, T_RIPPLE + 0.3))
    if t >= T_SURF:
        text(c, "...THEN CURLS LIKE SURF", W / 2, 1530, 44, CLOUD, seg(t, T_SURF, T_SURF + 0.3), wt_="ExtraBold")
    cap(c, "THE BOUNDARY RIPPLES", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def clock(c, x, y, r, t, a=1.0):
    stroke(c, circle(x, y, r), WHITE, 5, a, 0.6)
    ang = -math.pi / 2 + t * 3.0
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8)), GOLD, 5, a, 0.6)
    stroke(c, line((x, y), (x, y - r * 0.5)), WHITE, 5, a, 0.6)


def sc_name(c, t):
    sky(c, t)
    billow_row(c, 1040, 100, t, 1.0, 0.85, n=5)
    if t >= T_KELVIN:
        a = seg(t, T_KELVIN, T_KELVIN + 0.3)
        text(c, "KELVIN–HELMHOLTZ", W / 2, 640, 74, GOLD, a)
        text(c, "INSTABILITY", W / 2, 730, 66, GOLD, seg(t, T_KELVIN + 0.15, T_KELVIN + 0.45))
    if t >= T_MIN - 0.2:
        a = seg(t, T_MIN - 0.2, T_MIN + 0.2)
        clock(c, 330, 1380, 60, t, a)
        text(c, "GONE IN MINUTES", 640, 1380, 48, WHITE, a)
    cap(c, "IT HAS A NAME", t, S[4], S[5] - 0.08, 330, 92, WHITE)


def jupiter(c, x, y, r, t, a=1.0):
    c.save(); c.clipPath(circle(x, y, r), doAntiAlias=True)
    bands = [(200, 170, 130), (235, 215, 180), (180, 120, 90), (240, 225, 195), (190, 140, 100), (230, 210, 175),
             (175, 125, 95), (225, 205, 170)]
    hb = 2 * r / len(bands)
    for i, bc in enumerate(bands):
        fill(c, poly((x - r, y - r + i * hb), (x + r, y - r + i * hb), (x + r, y - r + (i + 1) * hb), (x - r, y - r + (i + 1) * hb)), bc, 0.9 * a)
    for i in (2, 4, 6):                                 # small curls on band edges
        yy = y - r + i * hb
        for j in range(5):
            cx = x - r + 60 + j * (2 * r - 80) / 4 + (t * 20) % 40
            stroke(c, billow(cx, yy - 10, 16, 1.0), (255, 245, 225), 3, 0.9 * a, 0.3)
    fill(c, poly((x + r * 0.2, y + r * 0.3), (x + r * 0.5, y + r * 0.3), (x + r * 0.5, y + r * 0.42), (x + r * 0.2, y + r * 0.42)), (200, 90, 60), 0.0)
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x + r * 0.15, y + r * 0.22, x + r * 0.55, y + r * 0.42))
    fill(c, o, (205, 95, 65), 0.9 * a)
    c.restore()
    stroke(c, circle(x, y, r), (240, 210, 170), 4, a, 0.6)


def sc_value(c, t):
    stage(c, t, ground=False)
    jupiter(c, W / 2, 960, 360, t, seg(t, S[5], S[5] + 0.3))
    if t >= T_JUP:
        text(c, "SAME SWIRLS ON JUPITER", W / 2, 1450, 50, GOLD, seg(t, T_JUP, T_JUP + 0.3))
    cap(c, "NOT JUST ON EARTH", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_layers), (S[3] - 0.04, sc_roll),
          (S[4] - 0.04, sc_name), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_ROW, "ding"), (S[1] - 0.04, "cut"), (T_CURL, "land"), (S[2] - 0.04, "cut"),
                   (T_FAST, "whoosh"), (S[3] - 0.04, "cut"), (T_SURF, "ding"), (S[4] - 0.04, "cut"), (T_KELVIN, "land"),
                   (S[5] - 0.04, "cut"), (T_JUP, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_RIPPLE - 0.3, T_SURF + 0.2), hush=(T_JUP - 0.1, T_JUP + 0.5),
    sheet=[0.0, T_ROW + 0.5, T_CURL + 0.5, T_SLOW + 0.5, T_RIPPLE + 0.4, T_SURF + 0.5, T_MIN + 0.5, T_JUP + 0.6])
