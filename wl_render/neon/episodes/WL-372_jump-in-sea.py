# -*- coding: utf-8 -*-
"""WL-372 "What If Everyone on Earth Jumped Into the Sea?" -- Apr 13 2027, B slot (W). Neon kit episode.

Spine: hook (all 8 billion of us jump in at once: the sea rises just over a micrometre) -> more than fifty times
thinner than one hair (macro zoom to a hair's cross-section) -> but we're not small: squeezed together we'd fill a
cube about 800 m tall, nearly as tall as the tallest building -> the ocean is 360 million km² wide, so the cube
spreads into an invisible film -> payoff: the tide moves the sea about a million times more, twice a day.
Numbers corrected from the slate: slate said ~1.5 µm. 8.1e9 people x 0.05-0.062 m³ (average body mass incl. children
~50 kg; adults ~62 kg, Walpole et al. 2012) = 4.0-5.0e8 m³; / 3.61e14 m² of ocean = 1.1-1.4 µm -> "just over one
micrometre". Cube side (4-5e8 m³)^(1/3) = 740-790 m -> "about 800 m", tallest building 828 m.
New for this episode: a macro camera dive from the whole ocean down to a hair's width (zoom x10,000 in steps).
"""
SPEC = {
    "id": "WL-372", "slug": "jump-in-sea",
    "title": "What If Everyone on Earth Jumped Into the Sea? 🏊",
    "lines": ["If all eight billion of us jumped into the sea at once, it would rise just over one micrometer.",
              "That's more than fifty times thinner than a single hair.",
              "But we're not small. Squeeze everyone together, and we'd fill a cube about eight hundred meters tall.",
              "Nearly as tall as the tallest building on Earth.",
              "The ocean is just that big. Three hundred sixty million square kilometers turn our cube into an invisible film.",
              "The tide lifts the sea a million times more, twice a day.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["World population ~8.1 billion (UN WPP 2024)",
                "Average adult body mass ~62 kg (Walpole et al., BMC Public Health 2012); density ~1,000 kg/m³ -> 0.05-0.062 m³ per person incl. children",
                "Ocean surface area ~3.61e14 m² = 361 million km² (NOAA) -> rise 1.1-1.4 µm",
                "Human hair ~50-100 µm thick (typ. ~70 µm) -> >50x the rise",
                "Cube of 4-5e8 m³ -> 740-790 m on a side; tallest building 828 m",
                "Ocean tides typically ~1-2 m range -> ~a million times 1 µm"],
    "next_tease": "WHY DOES A TINY MOON SPRAY WATER INTO SPACE?",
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


T_JUMP = CW("jumped", S[0], S[0] + 1.8)
T_RISE = CW("rise", S[0], S[0] + 3.6)
T_MICRO = CW("micro", S[0], S[0] + 4.6)
T_FIFTY = CW("50", S[1], S[1] + 1.0)
T_HAIR = CW("hair", S[1], S[1] + 2.4)
T_SQZ = CW("squeeze", S[2], S[2] + 1.2)
T_CUBE = CW("cube", S[2], S[2] + 3.2)
T_800 = CW("800", S[2] + 2.0, S[2] + 3.8)
T_TALL = CW("tallest", S[3], S[3] + 1.2)
T_BIG = CW("big", S[4], S[4] + 1.0)
T_KM = CW("kilometers", S[4], S[4] + 3.8)
T_FILM = CW("film", S[4], S[4] + 5.6)
T_TIDE = CW("tide", S[5], S[5] + 0.3)
T_MILL = CW("million", S[5], S[5] + 1.6)

SEA = (40, 140, 230)
SEAL = (120, 210, 255)
HAIRC = (220, 170, 110)
PPL = (255, 214, 150)


def water(c, t, y, a=1.0, amp=10):
    p = skia.Path(); p.moveTo(-20, H + 20)
    for i in range(61):
        x = -20 + (W + 40) * i / 60
        p.lineTo(x, y + amp * math.sin(x / 70 + t * 2.4) + amp * 0.4 * math.sin(x / 31 - t * 3))
    p.lineTo(W + 20, H + 20); p.close()
    sh = skia.GradientShader.MakeLinear([(0, y), (0, H)], [col(SEA, 0.55 * a), col((5, 20, 60), 0.9 * a)])
    c.drawPath(p, skia.Paint(Shader=sh, AntiAlias=True))
    q = skia.Path()
    for i in range(61):
        x = -20 + (W + 40) * i / 60
        yy = y + amp * math.sin(x / 70 + t * 2.4) + amp * 0.4 * math.sin(x / 31 - t * 3)
        (q.moveTo if i == 0 else q.lineTo)(x, yy)
    stroke(c, q, SEAL, 5, a, 0.8)


def diver(c, x, y, s, k, a=1.0):
    """a tiny stick-figure person mid-dive; k 0 = standing, 1 = head-first"""
    c.save(); c.translate(x, y); c.rotate(180 * k); c.scale(s, s)
    fill(c, circle(0, -42, 9), PPL, a)
    stroke(c, line((0, -32), (0, -6)), PPL, 5, a, 0.4)
    stroke(c, line((0, -6), (-8, 14)), PPL, 5, a, 0.4); stroke(c, line((0, -6), (8, 14)), PPL, 5, a, 0.4)
    stroke(c, line((0, -28), (-10, -56)), PPL, 4, a, 0.4); stroke(c, line((0, -28), (10, -56)), PPL, 4, a, 0.4)
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    wy = 1120
    water(c, t, wy)
    # a line of people on a long pier leaping in, rippling from left to right
    stroke(c, line((30, 1072), (1050, 1072)), (200, 170, 130), 8, 1.0, 0.4)
    for px_ in range(60, 1050, 140):
        stroke(c, line((px_, 1072), (px_, 1180)), (200, 170, 130), 6, 0.8, 0.2)
    for i in range(22):
        x = 60 + i * 42
        cyc = 2.6                                     # wave after wave of jumpers, so the hook never empties
        tl = (t + 1.0) % cyc
        d = clamp((tl - 0.2 - i * 0.03) / 0.9)
        jy = 1060 - 170 * math.sin(math.pi * min(d, 1.0)) + 140 * max(0, d - 0.5) * 2 * (d > 0.5)
        if d >= 1.0:
            t0 = t - tl + 0.2 + i * 0.03 + 0.9
            ring(c, x, wy, t, t0, 40, SEAL, 0.6, 4)
            continue
        diver(c, x + 40 * d, min(jy, wy + 10) if d > 0 else 1058, 1.0, smooth(d), 1.0)
    text(c, "8,100,000,000 PEOPLE", W / 2, 1360, 60, PPL, 1.0)
    # the gauge: a ruler with a mark that refuses to move
    rx = 960
    stroke(c, line((rx, 760), (rx, 1020)), WHITE, 4, 0.8, 0.4)
    for j in range(6):
        stroke(c, line((rx - 18, 760 + j * 52), (rx, 760 + j * 52)), WHITE, 3, 0.7, 0.2)
    if t >= T_RISE:
        b = seg(t, T_RISE, T_RISE + 0.3)
        text(c, "SEA LEVEL:", W / 2, 1470, 46, WHITE, b, wt_="ExtraBold")
    if t >= T_MICRO - 0.1:
        b = seg(t, T_MICRO - 0.1, T_MICRO + 0.2)
        text(c, "+ JUST OVER 1 µm", W / 2, 1560, 84, CYAN, b, 0.9 + 0.1 * back(b))
    cap(c, "EVERYONE JUMPS IN AT ONCE", t, -0.4, S[1] - 0.08, 330, 70, WHITE)


def sc_hair(c, t):
    """macro dive: a hair's cross-section next to a 1 µm water film, both at the same scale"""
    stage(c, t, ground=False)
    # scale: 9 px per micrometre -> hair 70 µm = 630 px wide; the film 1.2 µm ~ 11 px
    z = lerp(0.18, 1.0, eout(seg(t, S[1] - 0.04, S[1] + 0.9)))
    with cam(c, z, W / 2, 1100, 0, t):
        sy = 1240
        # the sea surface before (dashed) and after (solid cyan film) at true scale
        stroke(c, line((-300, sy), (W + 300, sy)), DIM, 3, 0.8, 0.2, dash=[14, 10])
        fill(c, poly((-300, sy), (W + 300, sy), (W + 300, sy - 11), (-300, sy - 11)), CYAN, 0.9)
        # the hair lying on the water, seen end-on (a cuticle-scaled disc)
        hx, hy, hr = W / 2, sy - 11 - 315, 315
        fill(c, circle(hx, hy, hr), HAIRC, 0.35 * seg(t, S[1] + 0.2, T_HAIR))
        stroke(c, circle(hx, hy, hr), HAIRC, 7, seg(t, S[1] + 0.2, T_HAIR), 0.8)
        stroke(c, circle(hx, hy, hr * 0.32), HAIRC, 4, 0.6 * seg(t, S[1] + 0.2, T_HAIR), 0.5)
    if t >= T_HAIR - 0.2:
        b = seg(t, T_HAIR - 0.2, T_HAIR + 0.2)
        text(c, "ONE HAIR ≈ 70 µm", W / 2, 1470, 54, HAIRC, b)
    if t >= T_FIFTY:
        b = seg(t, T_FIFTY, T_FIFTY + 0.3)
        text(c, "THE RISE ≈ 1 µm ↑", 760, 1290, 40, CYAN, b, wt_="ExtraBold")
        text(c, "50× THINNER", W / 2, 1580, 72, CYAN, b)
    cap(c, "THINNER THAN A HAIR", t, S[1], S[2] - 0.08, 330, 84, WHITE)


def tower(c, x, y, h, a=1.0, color=DIM):
    """a stepped supertall skyscraper silhouette with a spire, base centre (x, y), total height h"""
    w = h * 0.16
    pts = [(-w / 2, 0), (-w / 2, -h * 0.30), (-w * 0.38, -h * 0.30), (-w * 0.38, -h * 0.52), (-w * 0.25, -h * 0.52),
           (-w * 0.25, -h * 0.72), (-w * 0.12, -h * 0.72), (-w * 0.04, -h), (w * 0.04, -h), (w * 0.12, -h * 0.72),
           (w * 0.25, -h * 0.72), (w * 0.25, -h * 0.52), (w * 0.38, -h * 0.52), (w * 0.38, -h * 0.30), (w / 2, -h * 0.30), (w / 2, 0)]
    p = poly(*[(x + px, y + py) for px, py in pts])
    fill(c, p, color, 0.25 * a); stroke(c, p, color, 4, a, 0.5)


def sc_cube(c, t):
    stage(c, t)
    # scale 0.75 px per m. ground at G; cube ~790 m, building 828 m
    a_side = 790 * 0.75 * eout(seg(t, S[2] - 0.04, T_CUBE + 0.4))      # 0.9 px per m, so it fits the frame
    cube(c, 60, G, a_side, t, 1.0, 1.0, color=PPL, w=6)
    if t >= T_TALL - 0.3:
        tower(c, 975, G, 828 * 0.75, seg(t, T_TALL - 0.3, T_TALL), WHITE)
        text(c, "828 m", 975, G + 60, 40, WHITE, seg(t, T_TALL - 0.3, T_TALL), wt_="ExtraBold")
    # dots inside the cube: everyone
    if a_side > 40:
        rs = np.random.RandomState(4)
        for i in range(120):
            fx, fy = rs.rand(), rs.rand()
            fill(c, circle(60 + fx * a_side, G - fy * a_side, 3), WHITE, 0.5 * seg(t, T_CUBE, T_CUBE + 0.4))
    if t >= T_800 - 0.1:
        b = seg(t, T_800 - 0.1, T_800 + 0.3)
        text(c, "≈ 800 m", 60 + a_side / 2 + a_side * 0.19, G - a_side * 1.24 - 70, 66, PPL, b)
        text(c, "EVERY HUMAN, SQUEEZED", W / 2, G + 160, 50, PPL, b)
    cap(c, "8 BILLION OF US = ONE CUBE", t, S[2], S[4] - 0.08, 330, 66, WHITE)


def sc_ocean(c, t):
    stage(c, t, ground=False)
    gx, gy, gr = W / 2, 1020, 360
    fill(c, circle(gx, gy, gr), (30, 90, 190), 0.7)
    for (dx, dy, rx, ry) in ((-0.4, -0.3, 0.22, 0.3), (0.3, -0.45, 0.2, 0.16), (0.32, 0.15, 0.16, 0.3)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(gx + (dx - rx) * gr, gy + (dy - ry) * gr, gx + (dx + rx) * gr, gy + (dy + ry) * gr))
        fill(c, o, (90, 170, 110), 0.75)
    stroke(c, circle(gx, gy, gr), SEAL, 5, 1.0, 0.8)
    # the cube, a speck, melts into a film wrapping the whole globe
    k = smooth(seg(t, T_KM, T_FILM + 0.3))
    cs = 60 * (1 - k)
    cube(c, gx - cs / 2, gy - gr - 30 + cs * 0.2, cs, t, 1.0 - k, 1.0, color=PPL, w=4)
    if k > 0:
        stroke(c, circle(gx, gy, gr + 6), CYAN, 3, k * (0.6 + 0.4 * math.sin(t * 6)), 1.2, trim=(0, k))
    if t >= T_KM - 0.6:
        b = seg(t, T_KM - 0.6, T_KM - 0.2)
        text(c, "OCEAN: 361 MILLION km²", W / 2, 1500, 56, SEAL, b)
    if t >= T_FILM:
        text(c, "→ A FILM YOU CAN'T SEE", W / 2, 1590, 50, CYAN, seg(t, T_FILM, T_FILM + 0.3), wt_="ExtraBold")
    cap(c, "THE OCEAN IS THAT BIG", t, S[4], S[5] - 0.08, 330, 80, WHITE)


def sc_tide(c, t):
    stage(c, t, ground=False)
    # harbour wall with a tide gauge; water rises ~ a metre and falls
    k = 0.5 - 0.5 * math.cos((t - S[5]) * 1.6)
    wy = lerp(1350, 1050, k)
    wall = poly((60, 700), (240, 700), (240, H), (60, H))
    fill(c, wall, DIM, 0.25); stroke(c, wall, DIM, 4, 1.0, 0.4)
    for j in range(8):
        yy = 1000 + j * 50
        stroke(c, line((240, yy), (280 if j % 2 == 0 else 262, yy)), WHITE, 4, 0.8, 0.3)
    text(c, "1 m", 340, 1025, 36, WHITE, 1.0, wt_="ExtraBold")
    water(c, t, wy, 1.0, 14)
    if t >= T_TIDE:
        b = seg(t, T_TIDE, T_TIDE + 0.3)
        text(c, "THE TIDE: ~1 m", 680, 800, 56, SEAL, b)
    if t >= T_MILL:
        b = seg(t, T_MILL, T_MILL + 0.3)
        text(c, "≈ 1,000,000× MORE", 680, 890, 50, CYAN, b)
        text(c, "TWICE A DAY", 680, 960, 40, WHITE, b, wt_="ExtraBold")
    cap(c, "THE TIDE WINS, EASILY", t, S[5], S[6] - 0.02, 330, 78, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_hair), (S[2] - 0.04, sc_cube),
          (S[4] - 0.04, sc_ocean), (S[5] - 0.04, sc_tide)]


def cues():
    return sorted([(0.02, "open"), (T_MICRO, "ding"), (S[1] - 0.04, "cut"), (T_FIFTY, "land"), (S[2] - 0.04, "cut"),
                   (T_800, "drop"), (T_TALL, "ding2"), (S[4] - 0.04, "cut"), (T_FILM, "ding"),
                   (S[5] - 0.04, "cut"), (T_MILL, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(T_800 - 0.8, T_800 + 0.1), hush=(T_MILL - 0.1, T_MILL + 0.5),
    sheet=[0.0, T_MICRO + 0.6, T_HAIR + 0.6, T_FIFTY + 0.8, T_800 + 0.6, T_TALL + 0.6, T_KM + 0.4, T_FILM + 0.6, T_MILL + 0.8])
