# -*- coding: utf-8 -*-
"""WL-363 "Why Could Footprints on the Moon Last a Million Years?" -- Apr 09 2027, A slot. Neon kit episode.

Spine: hook (Apollo boot prints could still be there in a million years) -> on Earth sand prints vanish in a day ->
the Moon: no wind, rain, oceans or moving plates -> sharp, jagged dust locks the print's edges -> the only eraser:
a slow rain of micrometeorites churning the top layer -> twelve people's prints may outlast every print on Earth.
Slate said "millions of years"; impact-gardening work (Speyerer et al. 2016) suggests the top ~2 cm is churned
faster than once thought, so the voice says "could ... a million years" and the title was softened to match.
"""
SPEC = {
    "id": "WL-363", "slug": "moon-footprints",
    "title": "Why Could Footprints on the Moon Last a Million Years? 👣",
    "lines": ["The footprints astronauts left on the Moon could still be there in a million years.",
              "On Earth, a footprint in the sand is gone in a day. Wind, rain and waves wipe it away.",
              "The Moon has no wind, no rain and no oceans. Not even moving plates to recycle the ground.",
              "Its dust is sharp and jagged, so it locks together and keeps the print's crisp edges.",
              "The only eraser is a slow rain of tiny meteorites, gently churning the top layer.",
              "So twelve people's boot prints may outlast every footprint on Earth today.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["NASA (Apollo 11 bootprint, NSSDC/NASA Science): with no air or water erosion, prints could last ~1 million years or more",
                "Moon: no atmosphere to speak of, no liquid water, no plate tectonics",
                "Lunar regolith grains are angular and unweathered, so they interlock and hold sharp print edges (Apollo soil mechanics, Carrier et al., Lunar Sourcebook 1991)",
                "Micrometeorite 'impact gardening' slowly overturns the top cm of regolith (Speyerer et al. 2016, Nature 538, 215)",
                "12 people walked on the Moon (Apollo 11-17, 1969-1972)"],
    "next_tease": "WHAT IF A GAMMA-RAY BURST HIT EARTH?",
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


T_FOOT = CW("footprints", S[0], S[0])
T_MOON = CW("moon", S[0], S[0] + 1.8)
T_MILL = CW("million", S[0], S[0] + 3.7)
T_SAND = CW("sand", S[1], S[1] + 1.1)
T_GONE = CW("gone", S[1], S[1] + 1.6)
T_WIND = CW("wind", S[1], S[1] + 3.1)
T_WIPE = CW("wipe", S[1], S[1] + 4.5)
T_NW = CW("wind", S[2], S[2] + 0.8)
T_NR = CW("rain", S[2], S[2] + 1.9)
T_NO = CW("oceans", S[2], S[2] + 2.8)
T_PL = CW("plates", S[2], S[2] + 4.7)
T_SHARP = CW("sharp", S[3], S[3] + 0.6)
T_LOCK = CW("locks", S[3], S[3] + 2.5)
T_EDGE = CW("crisp", S[3], S[3] + 4.0)
T_ERASE = CW("eraser", S[4], S[4] + 0.3)
T_METEOR = CW("meteorites", S[4], S[4] + 2.6)
T_CHURN = CW("churning", S[4], S[4] + 4.4)
T_12 = CW("12", S[5], S[5] + 0.1)
T_OUT = CW("outlast", S[5], S[5] + 1.7)
T_EARTH = CW("earth", S[5], S[5] + 3.5)

REG = (200, 205, 215)            # regolith grey
SAND = (240, 200, 120)
SEA = (80, 180, 230)


def sole_path(x, y, s, rot=0.0):
    """an astronaut boot sole outline (toe up): broad toe, waist, rounded heel"""
    p = skia.Path()
    p.moveTo(0, -150); p.cubicTo(60, -150, 74, -100, 70, -40); p.cubicTo(66, 0, 52, 30, 54, 70)
    p.cubicTo(56, 130, 30, 160, 0, 160); p.cubicTo(-30, 160, -56, 130, -54, 70); p.cubicTo(-52, 30, -66, 0, -70, -40)
    p.cubicTo(-74, -100, -60, -150, 0, -150); p.close()
    m = skia.Matrix(); m.setScale(s, s); m.postRotate(rot); m.postTranslate(x, y)
    p.transform(m); return p


def bootprint(c, x, y, s, a=1.0, rot=0.0, color=REG, soft=0.0):
    """the print pressed into dust: outline + ridged tread; `soft` blurs/fades it as it erodes"""
    if a <= 0.003: return
    sp = sole_path(x, y, s, rot)
    fill(c, sp, (10, 12, 18), 0.6 * a)
    stroke(c, sp, color, 5 * s ** 0.5, a * (1 - 0.7 * soft), 0.7)
    c.save(); c.clipPath(sp, doAntiAlias=True)
    c.translate(x, y); c.rotate(rot)
    for k in range(-7, 8):                                   # tread ridges
        yy = k * 20 * s
        stroke(c, line((-80 * s, yy + 6 * s), (0, yy - 6 * s), (80 * s, yy + 6 * s)), color, 4 * s ** 0.5, 0.75 * a * (1 - soft), 0.3)
    c.restore()


def moon_ground(c, t, hz=1000):
    sh = skia.GradientShader.MakeLinear([(0, hz), (0, H)], [col((70, 72, 82)), col((22, 22, 30))])
    c.drawRect(skia.Rect.MakeLTRB(0, hz, W, H), skia.Paint(Shader=sh))
    stroke(c, line((-20, hz), (W + 20, hz)), REG, 4, 0.8, 0.5)
    rs = np.random.RandomState(1)
    for i in range(9):                                       # craters
        cx, cy, r = rs.uniform(40, W - 40), rs.uniform(hz + 60, H - 40), rs.uniform(20, 60)
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - r, cy - r * 0.3, cx + r, cy + r * 0.3))
        stroke(c, p, REG, 3, 0.35, 0.2)


def earth_icon(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2, SEA, 0.3 * a)
    fill(c, circle(x, y, r), (40, 110, 200), a)
    for (dx, dy, rr) in ((-0.3, -0.2, 0.35), (0.25, 0.3, 0.3)):
        fill(c, circle(x + dx * r, y + dy * r, rr * r), (90, 200, 120), a)
    stroke(c, circle(x, y, r), WHITE, 3, 0.6 * a, 0.6)


def sc_hook(c, t):
    stage(c, t, ground=False)
    earth_icon(c, 820, 560, 70)
    moon_ground(c, t)
    bootprint(c, W / 2, 1350, 1.5 + 0.03 * t, 1.0, -12)
    n = int(lerp(0, 1000000, ein(seg(t, T_MOON, T_MILL + 0.5))))
    text(c, "YEAR {:,}".format(n), W / 2, 1720, 72, GOLD, seg(t, T_MOON - 0.2, T_MOON))
    text(c, "STILL HERE?", W / 2, 1810, 48, WHITE, seg(t, T_MILL + 0.4, T_MILL + 0.7), wt_="ExtraBold")
    cap(c, "A MILLION-YEAR FOOTPRINT", t, -0.4, S[1] - 0.08, 330, 76, WHITE)


def sc_beach(c, t):
    stage(c, t, ground=False)
    shore = 1100
    sh = skia.GradientShader.MakeLinear([(0, shore), (0, H)], [col((150, 120, 70)), col((60, 45, 25))])
    c.drawRect(skia.Rect.MakeLTRB(0, shore, W, H), skia.Paint(Shader=sh))
    wash = eout(seg(t, T_WIPE - 0.4, T_WIPE + 0.6))
    soft = seg(t, T_GONE - 0.2, T_WIPE + 0.6)
    bootprint(c, W / 2, 1420, 1.1, 1.0 - wash * 0.95, -8, SAND, soft)
    # the wave sliding up the sand
    wy = lerp(1000, 1700, wash) - 40 * max(0, wash - 0.8) * 5
    wp = skia.Path(); wp.moveTo(0, 900)
    for i in range(23):
        x = i * W / 22; wp.lineTo(x, wy + 18 * math.sin(x / 70 + t * 3))
    wp.lineTo(W, 900); wp.close()
    fill(c, wp, SEA, 0.35); 
    edge = skia.Path(); edge.moveTo(0, wy)
    for i in range(23):
        x = i * W / 22; edge.lineTo(x, wy + 18 * math.sin(x / 70 + t * 3))
    stroke(c, edge, WHITE, 5, 0.9, 0.8)
    kw = seg(t, T_WIND - 0.1, T_WIND + 0.3)
    for i in range(4):                                       # wind streaks
        y = 560 + i * 70; x = ((t * 600 + i * 260) % (W + 300)) - 150
        stroke(c, line((x, y), (x + 170, y)), WHITE, 4, 0.6 * kw, 0.5)
    if t >= T_GONE:
        text(c, "GONE IN A DAY", W / 2, 1800, 70, SAND, seg(t, T_GONE, T_GONE + 0.25))
    cap(c, "ON EARTH: ONE DAY", t, S[1], S[2] - 0.08, 330, 84, WHITE)


def icon(c, kind, x, y, t, a=1.0):
    if kind == "wind":
        for i in range(3):
            p = skia.Path(); p.moveTo(x - 70, y - 30 + i * 30); p.lineTo(x + 30 - i * 15, y - 30 + i * 30)
            p.quadTo(x + 70 - i * 15, y - 50 + i * 30, x + 46 - i * 15, y - 66 + i * 30)
            stroke(c, p, WHITE, 6, a, 0.6)
    elif kind == "rain":
        N.cloud(c, x, y - 20, t, a, 0.32)
        for i in range(4):
            stroke(c, line((x - 50 + i * 32, y + 30), (x - 58 + i * 32, y + 62)), SEA, 5, a, 0.6)
    elif kind == "ocean":
        for i in range(3):
            p = skia.Path(); p.moveTo(x - 80, y - 30 + i * 30)
            for k in range(1, 9): p.lineTo(x - 80 + k * 20, y - 30 + i * 30 + 10 * math.sin(k * 1.6 + t * 3))
            stroke(c, p, SEA, 6, a, 0.6)
    else:                                                    # plates: two blocks pushing past each other
        for d in (-1, 1):
            b = poly((x + d * 8, y - 40), (x + d * 80, y - 40), (x + d * 80, y + 40), (x + d * 8, y + 40))
            fill(c, b, (150, 110, 80), 0.4 * a); stroke(c, b, (220, 170, 120), 5, a, 0.6)
            stroke(c, line((x + d * 40, y - 60 * d), (x + d * 40, y - 90 * d)), WHITE, 4, a, 0.5)


def xx(c, x, y, r, k):
    if k <= 0: return
    stroke(c, line((x - r, y - r), (x + r, y + r)), RED, 12, 1.0, 1.3, trim=(0, max(0.003, seg(k, 0, .5))))
    if k > 0.5: stroke(c, line((x + r, y - r), (x - r, y + r)), RED, 12, 1.0, 1.3, trim=(0, max(0.003, seg(k, .5, 1))))


def sc_none(c, t):
    stage(c, t, ground=False)
    items = [("wind", "NO WIND", T_NW, 300, 720), ("rain", "NO RAIN", T_NR, 780, 720),
             ("ocean", "NO OCEANS", T_NO, 300, 1180), ("plates", "NO MOVING PLATES", T_PL, 780, 1180)]
    for kind, nm, t0, x, y in items:
        a = seg(t, S[2] - 0.04, S[2] + 0.3)
        icon(c, kind, x, y, t, a)
        xx(c, x, y, 110, seg(t, t0 - 0.1, t0 + 0.3))
        text(c, nm, x, y + 170, 46, WHITE, seg(t, t0 - 0.1, t0 + 0.2), wt_="ExtraBold")
    moon_ground(c, t, 1560)
    bootprint(c, W / 2, 1760, 0.6, 1.0, -10)
    cap(c, "ON THE MOON: NOTHING", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def grain(c, x, y, r, sharp, rs, color, a=1.0, rot=0.0):
    n = 7 if sharp else 24
    p = skia.Path()
    for i in range(n):
        ang = i / n * 2 * math.pi + rot
        rr = r * (rs.uniform(0.45, 1.15) if sharp else rs.uniform(0.92, 1.0))
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
    p.close()
    fill(c, p, color, 0.25 * a); stroke(c, p, color, 3, a, 0.5)


def sc_grains(c, t):
    stage(c, t, ground=False)
    # left: rounded Earth sand rolls apart; right: jagged Moon dust interlocks
    text(c, "EARTH SAND", 270, 560, 46, SAND, 1.0, wt_="ExtraBold")
    text(c, "MOON DUST", 810, 560, 46, REG, 1.0, wt_="ExtraBold")
    stroke(c, line((540, 640), (540, 1500)), DIM, 3, 0.5, 0.2, dash=[10, 10])
    rs = np.random.RandomState(3)
    for i in range(16):
        r_, q = divmod(i, 4)
        x = 140 + q * 88 + 30 * math.sin(t * 2 + i) * seg(t, T_LOCK, T_LOCK + 0.5); y = 760 + r_ * 150 + 20 * math.sin(t * 2.4 + i)
        grain(c, x, y, 38, False, rs, SAND)
    k = eout(seg(t, T_LOCK - 0.3, T_LOCK + 0.5))
    rs2 = np.random.RandomState(8)
    for i in range(16):
        r_, q = divmod(i, 4)
        x = 680 + q * lerp(90, 68, k) + rs2.uniform(-10, 10); y = 800 + r_ * lerp(150, 92, k)
        grain(c, x, y, 52, True, rs2, REG, 1.0, rs2.uniform(0, 6))
    if t >= T_SHARP:
        text(c, "SHARP, JAGGED", 810, 1440, 52, REG, seg(t, T_SHARP, T_SHARP + 0.25))
    if t >= T_LOCK:
        text(c, "THEY LOCK TOGETHER", W / 2, 1620, 64, GOLD, seg(t, T_LOCK, T_LOCK + 0.25))
    if t >= T_EDGE:
        text(c, "CRISP EDGES STAY", W / 2, 1720, 50, WHITE, seg(t, T_EDGE, T_EDGE + 0.25), wt_="ExtraBold")
    cap(c, "DUST LIKE BROKEN GLASS", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def sc_meteor(c, t):
    stage(c, t, ground=False)
    hz = 1240
    # cross-section of the print in the dust: the side walls slowly slump as tiny impacts churn the top
    soft = 0.6 * seg(t, T_METEOR, S[5] - 0.2)
    sh = skia.GradientShader.MakeLinear([(0, hz), (0, H)], [col((80, 82, 92)), col((28, 28, 36))])
    wall = 50 + 180 * soft
    p = skia.Path(); p.moveTo(0, hz); p.lineTo(300, hz); p.lineTo(300 + wall * 0.4, hz + 90 * (1 - 0.35 * soft))
    p.lineTo(780 - wall * 0.4, hz + 90 * (1 - 0.35 * soft)); p.lineTo(780, hz); p.lineTo(W, hz); p.lineTo(W, H); p.lineTo(0, H); p.close()
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    top = skia.Path(); top.moveTo(-10, hz); top.lineTo(300, hz); top.lineTo(300 + wall * 0.4, hz + 90 * (1 - 0.35 * soft))
    top.lineTo(780 - wall * 0.4, hz + 90 * (1 - 0.35 * soft)); top.lineTo(780, hz); top.lineTo(W + 10, hz)
    stroke(c, top, REG, 5, 1.0, 0.7)
    text(c, "THE PRINT, SIDE VIEW", W / 2, 1560, 40, DIM, 1.0, wt_="ExtraBold")
    rs = np.random.RandomState(4)
    for i in range(60):                                      # micrometeorites: tiny fast streaks
        t0 = S[4] + rs.uniform(0, 6.0); x = rs.uniform(60, W - 60)
        if t0 <= t <= t0 + 0.4:
            k = (t - t0) / 0.3
            y = lerp(500, hz, clamp(k))
            stroke(c, line((x - 60 * (1 - clamp(k)) - 40, y - 80), (x - 60 * (1 - clamp(k)), y)), GOLD, 4, 1.0, 1.0)
            if k >= 1: sparks(c, x, hz, t, t0 + 0.3, 6, GOLD, 60, i, 0.1 + 0.2)
    n = int(lerp(0, 1000000, seg(t, T_METEOR, S[5] - 0.2)))
    text(c, "YEAR {:,}".format(n), W / 2, 1720, 64, GOLD, seg(t, T_ERASE, T_ERASE + 0.3))
    if t >= T_METEOR:
        text(c, "TINY METEORITES", W / 2, 640, 58, GOLD, seg(t, T_METEOR, T_METEOR + 0.25))
    cap(c, "THE ONLY ERASER", t, S[4], S[5] - 0.08, 330, 88, WHITE)


def sc_twelve(c, t):
    stage(c, t, ground=False)
    moon_ground(c, t, 1100)
    earth_icon(c, 860, 620, 80)
    for i in range(12):                                      # one print for each moonwalker
        r_, q = divmod(i, 6)
        x = 130 + q * 164; y = 1300 + r_ * 300
        bootprint(c, x, y, 0.55, back(seg(t, T_12 + i * 0.05, T_12 + i * 0.05 + 0.3)) * 1.0, -10 + (i % 2) * 20)
    if t >= T_12:
        text(c, "12 MOONWALKERS", W / 2, 1000, 64, GOLD, seg(t, T_12, T_12 + 0.25))
    if t >= T_EARTH:
        text(c, "OUTLAST EARTH'S PRINTS", W / 2, 1830, 54, WHITE, seg(t, T_EARTH - 0.3, T_EARTH), wt_="ExtraBold")
    cap(c, "BUILT TO LAST", t, S[5], S[6] - 0.02, 330, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_beach), (S[2] - 0.04, sc_none), (S[3] - 0.04, sc_grains),
          (S[4] - 0.04, sc_meteor), (S[5] - 0.04, sc_twelve)]


def cues():
    return sorted([(0.02, "open"), (T_MILL, "ding"), (S[1] - 0.04, "cut"), (T_GONE, "no"), (S[2] - 0.04, "cut"),
                   (T_NW, "pick"), (T_NR, "pick"), (T_NO, "pick"), (T_PL, "pick"), (S[3] - 0.04, "cut"), (T_LOCK, "land"),
                   (S[4] - 0.04, "cut"), (T_METEOR, "ding"), (S[5] - 0.04, "cut"), (T_OUT, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "Em"), (S[5], END + 1, "C")],
    riser=(T_OUT - 0.8, T_OUT + 0.1), hush=(T_GONE - 0.1, T_GONE + 0.4),
    sheet=[0.0, T_MILL + 0.6, T_GONE + 0.5, T_WIPE + 0.6, T_NO + 0.4, T_PL + 0.6, T_LOCK + 0.6, T_EDGE + 0.5, T_METEOR + 0.5, T_CHURN + 0.6, T_12 + 0.6, T_EARTH + 0.4])
