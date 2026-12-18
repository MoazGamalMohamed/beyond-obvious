# -*- coding: utf-8 -*-
"""WL-286 "What If You Fell Into a Volcano?" — Mar 1 2027, B slot. Neon kit episode.

Spine: hook (fall into a volcano and you would NOT sink into the lava) -> fact (molten rock is nearly 3x denser
than your body) -> picture (like a cork on water, you'd land on top and stay there) -> name (buoyancy, the
rule that floats ships) -> extra (lava is also far thicker than honey; it won't swallow you like in movies)
-> value (the real danger is the heat, over 1,000 C). Follow + UP NEXT. Kept non-graphic: a test dummy.
Sources: USGS Volcano Hazards: basaltic lava density ~2.6-2.8 g/cm^3 (molten), eruption temperature
~1,100-1,200 C; viscosity of basaltic lava ~10^2-10^3 Pa s vs honey ~10 Pa s; human body ~1.0 g/cm^3.
"""
SPEC = {
    "id": "WL-286", "slug": "lava-float",
    "title": "What If You Fell Into a Volcano?",
    "lines": [
        "Fall into a volcano, and you wouldn't sink into the lava.",
        "Molten rock is nearly three times denser than your body.",
        "So like a cork on water, you'd land on top and stay there.",
        "That's buoyancy, the same rule that keeps a ship afloat.",
        "Lava is also far thicker than honey. It won't swallow you like in the movies.",
        "The real danger is the heat, over a thousand degrees Celsius.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "USGS: molten basalt ~2.6-2.8 g/cm^3; human body ~1.0 g/cm^3 -> nearly 3x denser",
        "Archimedes' principle (buoyancy): a less dense object floats on a denser fluid",
        "Basaltic lava viscosity ~10^2-10^3 Pa s, far above honey (~10 Pa s)",
        "USGS: basaltic eruption temperatures ~1,100-1,200 C",
    ],
    "next_tease": "WHY DO OCTOPUSES HAVE BLUE BLOOD?",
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


T_SINK = CW("sink", S[0], S[0] + 2.0)
T_THREE = CW("three", S[1], S[1] + 1.2)
T_DENSER = CW("denser", S[1], S[1] + 2.0)
T_CORK = CW("cork", S[2], S[2] + 0.6)
T_TOP = CW("top", S[2], S[2] + 2.4)
T_BUOY = CW("buoyancy", S[3], S[3] + 0.1)
T_SHIP = CW("ship", S[3], S[3] + 2.4)
T_HONEY = CW("honey", S[4], S[4] + 1.6)
T_MOVIES = CW("movies", S[4], S[4] + 3.6)
T_HEAT = CW("heat", S[5], S[5] + 1.0)
T_THOUS = CW("thousand", S[5], S[5] + 2.0)

LAVA = (255, 110, 40)
LAVAH = (255, 200, 80)
ROCK = (70, 60, 70)
DUMMY = (230, 200, 120)


def lava_pool(c, y, t, a=1.0, x0=-20, x1=W + 20):
    p = skia.Path(); p.moveTo(x0, y)
    for xx in range(int(x0), int(x1) + 30, 30):
        p.lineTo(xx, y + 9 * math.sin(xx * 0.02 + t * 2.4))
    p.lineTo(x1, H + 20); p.lineTo(x0, H + 20); p.close()
    sh = skia.GradientShader.MakeLinear([(0, y), (0, y + 500)], [col(LAVAH, a), col(LAVA, a), col((150, 30, 20), a)])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    glow_blob(c, W / 2, y, 600, LAVA, 0.25 * a)
    # crust cracks
    for i in range(6):
        xx = 80 + i * 180 + 30 * math.sin(i * 7)
        stroke(c, line((xx, y + 40 + 20 * i % 60), (xx + 70, y + 70 + 10 * i % 50)), (120, 40, 20), 4, 0.6 * a, 0.0)


def crater(c, y, a=1.0):
    for s in (-1, 1):
        p = skia.Path(); p.moveTo(W / 2 + s * 620, y + 60); p.lineTo(W / 2 + s * 460, y - 420)
        p.lineTo(W / 2 + s * 380, y - 440); p.lineTo(W / 2 + s * 330, y + 10); p.close()
        fill(c, p, ROCK, a); stroke(c, p, (140, 120, 130), 3, a, 0.2)


def dummy(c, x, y, ang, s, a=1.0):
    """a crash-test dummy lying/standing; (x, y) = center of torso"""
    c.save(); c.translate(x, y); c.rotate(ang)
    pa = skia.Paint(AntiAlias=True, Color=col(DUMMY, a))
    c.drawRoundRect(skia.Rect.MakeXYWH(-26 * s, -50 * s, 52 * s, 100 * s), 18 * s, 18 * s, pa)
    c.drawCircle(0, -78 * s, 24 * s, pa)
    for sx in (-1, 1):
        c.drawRoundRect(skia.Rect.MakeXYWH(sx * 30 * s - 9 * s, -44 * s, 18 * s, 80 * s), 9 * s, 9 * s, pa)
        c.drawRoundRect(skia.Rect.MakeXYWH(sx * 13 * s - 10 * s, 46 * s, 20 * s, 90 * s), 10 * s, 10 * s, pa)
    # crash-test target marks
    for (u, v) in ((0, -78), (0, 0)):
        c.drawCircle(u * s, v * s, 10 * s, skia.Paint(AntiAlias=True, Color=col((30, 30, 40), a)))
        c.drawCircle(u * s, v * s, 5 * s, skia.Paint(AntiAlias=True, Color=col(DUMMY, a)))
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    ly = 1180
    lava_pool(c, ly, t, 1.0)
    text(c, "LAVA LAKE", 200, ly + 120, 34, (120, 30, 20), 1.0, wt_="Black")
    # dummy falls, lands ON the surface
    k = seg(t, 0.0, max(0.5, T_SINK - 0.2))
    y = lerp(620, ly - 36, ein(k))
    ang = 90 * smooth(seg(t, T_SINK - 0.4, T_SINK + 0.2))
    dummy(c, W / 2, y, ang, 1.6, 1.0)
    if t >= T_SINK:
        text(c, "NO SINKING", W / 2, 1480, 80, WHITE, seg(t, T_SINK, T_SINK + 0.3), 0.8 + 0.2 * back(seg(t, T_SINK, T_SINK + 0.3)))
        ring(c, W / 2, ly - 30, t, T_SINK, 200, LAVAH, 0.55)
    cap(c, "YOU WOULDN'T SINK", t, 0.0, S[1] - 0.08, 300, 70, WHITE)


def sc_density(c, t):
    stage(c, t, ground=False)
    base = 1340
    gl = seg(t, S[1], S[1] + 0.5)
    hb = 150 * eout(seg(t, S[1], S[1] + 0.6))
    hl = 150 * 2.7 * eout(seg(t, T_THREE - 0.2, T_THREE + 0.5))
    for x, h, cc, lab, val in ((330, hb, DUMMY, "YOUR BODY", "1.0 g/cm³"), (750, hl, LAVA, "MOLTEN ROCK", "2.7 g/cm³")):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 110, base - h, x + 110, base), 14, 14)
        fill(c, p, cc, 0.35 * gl); stroke(c, p, cc, 5, gl, 0.8)
        text(c, lab, x, base + 60, 36, cc, gl, wt_="Black")
        if h > 10:
            text(c, val, x, base - h - 50, 40, WHITE, gl, wt_="Black")
    if t >= T_DENSER:
        text(c, "~3× DENSER", W / 2, 600, 84, LAVAH, seg(t, T_DENSER, T_DENSER + 0.3), 0.8 + 0.2 * back(seg(t, T_DENSER, T_DENSER + 0.3)))
    cap(c, "LAVA IS HEAVIER THAN YOU", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_cork(c, t):
    stage(c, t, ground=False)
    # left: cork on water; right: dummy on lava
    g = seg(t, S[2], S[2] + 0.4)
    wy = 1060
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(60, wy, 500, 1400)); fill(c, p, (60, 130, 230), 0.5 * g)
    stroke(c, line((60, wy), (500, wy)), (120, 190, 255), 4, g, 0.6)
    bob = 6 * math.sin(t * 3)
    cp = skia.Path(); cp.addRoundRect(skia.Rect.MakeXYWH(220, wy - 50 + bob, 120, 80), 18, 18)
    fill(c, cp, (200, 150, 90), g); stroke(c, cp, (240, 200, 140), 3, g, 0.3)
    text(c, "CORK ON WATER", 280, 1460, 34, CYAN, g, wt_="Black")
    c.save(); c.clipRect(skia.Rect.MakeLTRB(580, 0, 1020, H))
    lava_pool(c, wy, t, g, 580, 1020)
    c.restore()
    gd = seg(t, T_CORK, T_CORK + 0.4)
    dummy(c, 800, wy - 32 + bob, 90, 0.9, gd)
    text(c, "YOU ON LAVA", 800, 1460, 34, LAVAH, gd, wt_="Black")
    if t >= T_TOP:
        text(c, "YOU'D STAY ON TOP", W / 2, 760, 58, WHITE, seg(t, T_TOP, T_TOP + 0.4), wt_="Black")
    cap(c, "LIKE A CORK", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_buoy(c, t):
    stage(c, t, ground=False)
    wy = 1100
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-20, wy, W + 20, H + 20)); fill(c, p, (60, 130, 230), 0.45)
    stroke(c, line((-20, wy), (W + 20, wy)), (120, 190, 255), 4, 1.0, 0.6)
    # ship hull silhouette
    g = seg(t, T_SHIP - 0.3, T_SHIP + 0.2)
    h = skia.Path(); h.moveTo(260, wy - 70); h.lineTo(820, wy - 70); h.lineTo(760, wy + 50); h.lineTo(320, wy + 50); h.close()
    fill(c, h, (200, 210, 230), 0.9 * g); stroke(c, h, WHITE, 4, g, 0.4)
    cab = skia.Path(); cab.addRect(skia.Rect.MakeLTRB(480, wy - 160, 660, wy - 70)); fill(c, cab, (200, 210, 230), 0.9 * g)
    stroke(c, cab, WHITE, 3, g, 0.3)
    # buoyant force arrow
    ga = seg(t, T_BUOY, T_BUOY + 0.4)
    stroke(c, line((W / 2, wy + 300), (W / 2, wy + 80)), GOLD, 8, ga, 1.0)
    text(c, "^", W / 2, wy + 70, 70, GOLD, ga, wt_="Black")
    text(c, "BUOYANCY", W / 2, 700, 84, GOLD, ga, wt_="Black")
    text(c, "ARCHIMEDES' PRINCIPLE", W / 2, 790, 36, WHITE, seg(t, T_BUOY + 0.3, T_BUOY + 0.7), wt_="ExtraBold")
    cap(c, "WHAT FLOATS SHIPS", t, S[3], S[4] - 0.08, 300, 72, WHITE)


def sc_thick(c, t):
    stage(c, t, ground=False)
    # two drips: honey runs, lava barely moves
    g = seg(t, S[4], S[4] + 0.4)
    for x, cc, lab, spd in ((320, (250, 190, 60), "HONEY", 1.0), (760, LAVA, "LAVA", 0.08)):
        L = 80 + 520 * min(1.0, spd * max(0.0, t - S[4]) / 2.0)
        p = skia.Path(); p.moveTo(x - 60, 640); p.lineTo(x + 60, 640); p.lineTo(x + 26, 640 + L); p.quadTo(x, 640 + L + 50, x - 26, 640 + L); p.close()
        fill(c, p, cc, 0.85 * g); stroke(c, p, cc, 4, g, 0.8)
        text(c, lab, x, 1360, 44, cc, g, wt_="Black")
    if t >= T_HONEY:
        text(c, "100× – 1000× THICKER", W / 2, 1460, 46, WHITE, seg(t, T_HONEY, T_HONEY + 0.4), wt_="Black")
    if t >= T_MOVIES:
        text(c, "NOT LIKE THE MOVIES", W / 2, 1540, 40, RED, seg(t, T_MOVIES, T_MOVIES + 0.4), wt_="Black")
    cap(c, "THICKER THAN HONEY", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_heat(c, t):
    stage(c, t, ground=False)
    lava_pool(c, 1250, t, 1.0)
    glow_blob(c, W / 2, 1100, 700, LAVA, 0.25 * seg(t, T_HEAT, T_HEAT + 0.6))
    for i in range(7):
        x = 160 + i * 125
        ph = ((t * 0.7 + i * 0.29) % 1.0)
        p = skia.Path(); p.moveTo(x, 1220 - ph * 500)
        for k in range(1, 8):
            p.lineTo(x + 18 * math.sin(k * 1.6 + t * 3 + i), 1220 - ph * 500 - k * 30)
        stroke(c, p, LAVAH, 4, 0.6 * (1 - ph), 0.8)
    if t >= T_THOUS:
        text(c, "1,100 °C+", W / 2, 820, 120, LAVAH, seg(t, T_THOUS, T_THOUS + 0.3), 0.8 + 0.2 * back(seg(t, T_THOUS, T_THOUS + 0.3)))
    cap(c, "THE HEAT IS THE DANGER", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_density), (S[2] - 0.04, sc_cork), (S[3] - 0.04, sc_buoy),
          (S[4] - 0.04, sc_thick), (S[5] - 0.04, sc_heat)]


def cues():
    c = [(0.02, "open"), (T_SINK, "land"), (S[1] - 0.04, "cut"), (T_DENSER, "ding"), (S[2] - 0.04, "cut"),
         (S[3] - 0.04, "cut"), (T_BUOY, "ding2"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_THOUS, "drop")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Dm"), (S[2], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "Am")],
    riser=(T_THREE - 0.4, T_DENSER + 0.2), hush=(T_BUOY - 0.1, T_BUOY + 0.4),
    sheet=[0.06, 1.2, T_SINK + 0.5, T_DENSER + 0.5, T_TOP + 0.5, T_SHIP + 0.5, T_HONEY + 0.8, T_MOVIES + 0.5,
           T_THOUS + 0.6])
