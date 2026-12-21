# -*- coding: utf-8 -*-
"""WL-379 "Why Does One Lake Hold a Fifth of the World's Fresh Water?" -- Apr 17 2027, A slot (R). Neon kit episode.

Spine: hook (one Siberian lake holds about a fifth of Earth's unfrozen surface fresh water) -> Lake Baikal is over
1.6 km deep, the deepest lake (to-scale: two of the tallest buildings stacked barely poke out) -> more water than
all five North American Great Lakes combined -> why so deep: a rift where the continent is pulling apart, still
widening -> oldest lake, ~25 million years -> drain it, and every river on Earth would need ~8 months to refill it.
New for this episode: a to-scale depth cutaway with two 828 m towers stacked inside, and a 'world's rivers' refill clock.
Slate facts kept: 1,642 m; ~25 million yr; ~23,600 km³ = ~20% of unfrozen surface fresh water; rift still widening.
"""
SPEC = {
    "id": "WL-379", "slug": "lake-baikal",
    "title": "Why Does One Lake Hold a Fifth of the World's Fresh Water? 💧",
    "lines": ["One lake in Siberia holds about a fifth of all the liquid fresh water on Earth's surface.",
              "Lake Baikal is over one point six kilometers deep, the deepest lake in the world.",
              "It holds more water than all five Great Lakes of North America, combined.",
              "Why so deep? It fills a crack where the continent is slowly pulling apart, and the crack is still widening.",
              "It's also the oldest lake on Earth, about twenty five million years old.",
              "Drain it, and every river on the planet would need about eight months to fill it back up.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Lake Baikal: max depth 1,642 m; volume ~23,600 km³ ≈ 20% of the world's unfrozen surface fresh water; ~25 million years old (UNESCO World Heritage listing 754)",
                "Great Lakes combined volume ~22,700 km³ (US EPA)",
                "Baikal Rift Zone: active continental rift, widening a few mm per year (GPS; Calais et al. 1998)",
                "Total river discharge to the oceans ~37,000 km³/yr (Dai & Trenberth 2002) -> 23,600/37,000 ≈ 0.64 yr ≈ 8 months",
                "Tallest building 828 m; 2 x 828 = 1,656 m vs 1,642 m"],
    "next_tease": "WHAT IF EARTH STOPPED MOVING AROUND THE SUN?",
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


T_FIFTH = CW("fifth", S[0], S[0] + 2.0)
T_FRESH = CW("fresh", S[0], S[0] + 3.4)
T_DEEP = CW("deep", S[1], S[1] + 2.4)
T_DEEPEST = CW("deepest", S[1], S[1] + 3.6)
T_MORE = CW("more", S[2], S[2] + 0.6)
T_GREAT = CW("great", S[2], S[2] + 1.8)
T_COMB = CW("combined", S[2], S[2] + 3.4)
T_CRACK = CW("crack", S[3], S[3] + 1.6)
T_APART = CW("apart", S[3], S[3] + 3.2)
T_WIDEN = CW("widening", S[3], S[3] + 5.4)
T_OLD = CW("oldest", S[4], S[4] + 0.8)
T_25 = CW("25", S[4], S[4] + 2.0)
T_DRAIN = CW("drain", S[5], S[5] + 0.2)
T_RIVER = CW("river", S[5], S[5] + 1.4)
T_EIGHT = CW("eight", S[5], S[5] + 2.8)

LAKE = (40, 170, 220)
LAKEL = (120, 220, 255)
ROCK = (130, 120, 150)


def sc_hook(c, t):
    stage(c, t, ground=False)
    # 5 water drops = all liquid surface fresh water; one is Baikal
    for i in range(5):
        x = 160 + i * 190; y = 1000 + 10 * math.sin(t * 2 + i)
        hi = i == 2
        d = skia.Path(); d.moveTo(x, y - 140); d.cubicTo(x + 90, y - 20, x + 80, y + 80, x, y + 80); d.cubicTo(x - 80, y + 80, x - 90, y - 20, x, y - 140)
        fill(c, d, LAKEL if hi else DIM, 0.55 if hi else 0.22); stroke(c, d, LAKEL if hi else DIM, 5, 1.0, 1.0 if hi else 0.3)
        if hi:
            glow_blob(c, x, y, 200, LAKEL, 0.25 + 0.1 * math.sin(t * 3))
            text(c, "BAIKAL", x, y + 150, 44, LAKEL, 1.0)
    text(c, "1 LAKE ≈ 1/5", W / 2, 640, 110, LAKEL, 1.0)
    text(c, "OF EARTH'S LIQUID SURFACE FRESH WATER", W / 2, 1360, 40, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_FRESH:
        text(c, "SIBERIA, RUSSIA", W / 2, 1450, 44, DIM, seg(t, T_FRESH, T_FRESH + 0.3), wt_="ExtraBold")
    cap(c, "ONE LAKE, A FIFTH", t, -0.4, S[1] - 0.08, 330, 90, WHITE)


def tower(c, x, y, h, a=1.0, color=WHITE):
    w = h * 0.16
    pts = [(-w / 2, 0), (-w / 2, -h * 0.30), (-w * 0.38, -h * 0.30), (-w * 0.38, -h * 0.52), (-w * 0.25, -h * 0.52),
           (-w * 0.25, -h * 0.72), (-w * 0.12, -h * 0.72), (-w * 0.04, -h), (w * 0.04, -h), (w * 0.12, -h * 0.72),
           (w * 0.25, -h * 0.72), (w * 0.25, -h * 0.52), (w * 0.38, -h * 0.52), (w * 0.38, -h * 0.30), (w / 2, -h * 0.30), (w / 2, 0)]
    p = poly(*[(x + px, y + py) for px, py in pts])
    fill(c, p, color, 0.18 * a); stroke(c, p, color, 4, a, 0.5)


def sc_depth(c, t):
    stage(c, t, ground=False)
    # to-scale cutaway: 0.7 px per m. Surface at y=560 -> bottom 1642 m at y=560+1149
    sy, pm = 560, 0.7
    k = eout(seg(t, S[1] + 0.1, T_DEEP + 0.4))
    by = sy + 1642 * pm * k
    basin = skia.Path(); basin.moveTo(0, sy); basin.lineTo(W, sy); basin.lineTo(W, sy + 60)
    basin.cubicTo(W - 60, by, 720, by, 560, by); basin.cubicTo(400, by, 180, by - 80, 0, sy + 200); basin.close()
    sh = skia.GradientShader.MakeLinear([(0, sy), (0, by + 1)], [col(LAKE, 0.6), col((5, 30, 70), 0.9)])
    c.drawPath(basin, skia.Paint(Shader=sh, AntiAlias=True))
    stroke(c, basin, LAKEL, 4, 1.0, 0.6)
    # depth arrow
    if k > 0.05:
        stroke(c, line((700, sy), (700, by - 8)), GOLD, 4, 1.0, 0.8)
        text(c, "%s m" % format(int(round(1642 * k)), ","), 820, min(by - 40, 1300), 60, GOLD, 1.0)
    # two 828 m towers stacked, at the same scale
    if t >= T_DEEPEST - 0.6:
        a = seg(t, T_DEEPEST - 0.6, T_DEEPEST - 0.1)
        tower(c, 560, sy + 1642 * pm, 828 * pm, a)
        tower(c, 560, sy + 1642 * pm - 828 * pm, 828 * pm, a)
        text(c, "2 × 828 m", 380, 960, 38, WHITE, a, wt_="ExtraBold")
        text(c, "TOWERS", 380, 1010, 38, WHITE, a, wt_="ExtraBold")
    if t >= T_DEEPEST:
        text(c, "THE DEEPEST LAKE", W / 2, 1830, 60, LAKEL, seg(t, T_DEEPEST, T_DEEPEST + 0.3))
    cap(c, "1.6 km DEEP", t, S[1], S[2] - 0.08, 330, 100, WHITE)


def sc_great(c, t):
    stage(c, t, ground=False)
    # volume cubes to scale (side ∝ cube root of volume): Great Lakes five + Baikal one
    vols = [("SUPERIOR", 12100), ("MICHIGAN", 4920), ("HURON", 3540), ("ONTARIO", 1640), ("ERIE", 480)]
    base = 1250
    k = seg(t, S[2] + 0.1, T_GREAT + 0.3)
    x = 80
    for i, (nm, v) in enumerate(vols):
        a_ = 5.3 * v ** (1 / 3) * 0.9
        ki = clamp(k * 5 - i)
        cube(c, x, base, a_, t, ki, 0.8, color=CYAN, w=4, shine=False)
        text(c, nm, x + a_ / 2 + 10, base + 50 + (i % 2) * 40, 26, CYAN, ki, wt_="ExtraBold")
        x += a_ + a_ * 0.42 * 0.9 + 6
    kb = seg(t, T_COMB - 0.5, T_COMB)
    ab = 5.3 * 23600 ** (1 / 3) * 0.9
    cube(c, W / 2 - ab / 2 - 50, 760, ab * eout(kb), t, kb, 1.0, color=LAKEL, w=6)
    if kb > 0:
        text(c, "BAIKAL ≈ 23,600 km³", W / 2, 820, 50, LAKEL, kb)
    text(c, "ALL 5 GREAT LAKES ≈ 22,700 km³", W / 2, 1440, 44, CYAN, seg(t, T_GREAT, T_GREAT + 0.3), wt_="ExtraBold")
    if t >= T_COMB:
        text(c, "BAIKAL WINS", W / 2, 1560, 80, WHITE, seg(t, T_COMB, T_COMB + 0.3))
    cap(c, "MORE THAN 5 GREAT LAKES", t, S[2], S[3] - 0.08, 330, 74, WHITE)


def sc_rift(c, t):
    stage(c, t, ground=False)
    # two crust blocks pulling apart, the lake filling the gap
    k = seg(t, T_CRACK - 0.3, T_WIDEN + 0.8)
    gap = 120 + 140 * k + 6 * math.sin(t * 2)
    cx, top, bot = W / 2, 900, 1500
    L_ = poly((0, top), (cx - gap / 2, top), (cx - gap / 2 + 60, bot), (0, bot))
    R_ = poly((W, top), (cx + gap / 2, top), (cx + gap / 2 - 60, bot), (W, bot))
    for p in (L_, R_):
        fill(c, p, ROCK, 0.35); stroke(c, p, ROCK, 5, 1.0, 0.5)
    fill(c, poly((cx - gap / 2 + 4, top + 30), (cx + gap / 2 - 4, top + 30), (cx + gap / 2 - 58, bot - 4), (cx - gap / 2 + 58, bot - 4)), LAKE, 0.7)
    for d in (-1, 1):
        ax = cx + d * (gap / 2 + 150)
        stroke(c, line((ax, 800), (ax + d * 140, 800)), GOLD, 7, seg(t, T_APART - 0.3, T_APART), 1.0)
        fill(c, poly((ax + d * 160, 800), (ax + d * 130, 780), (ax + d * 130, 820)), GOLD, seg(t, T_APART - 0.3, T_APART))
    if t >= T_CRACK - 0.1:
        text(c, "A RIFT: THE CONTINENT SPLITTING", W / 2, 1620, 46, WHITE, seg(t, T_CRACK - 0.1, T_CRACK + 0.2), wt_="ExtraBold")
    if t >= T_WIDEN - 0.1:
        text(c, "STILL WIDENING", W / 2, 1720, 72, GOLD, seg(t, T_WIDEN - 0.1, T_WIDEN + 0.2))
    cap(c, "IT FILLS A CRACK", t, S[3], S[4] - 0.08, 330, 96, WHITE)


def sc_old(c, t):
    stage(c, t, ground=False)
    # a time bar: 25 million years, with 'most lakes: < 100,000 yr' as a sliver
    X0, X1, y = 120, 960, 1100
    k = eout(seg(t, S[4] + 0.1, T_25 + 0.4))
    fill(c, poly((X0, y - 40), (X0 + (X1 - X0) * k, y - 40), (X0 + (X1 - X0) * k, y + 40), (X0, y + 40)), LAKEL, 0.5)
    stroke(c, poly((X0, y - 40), (X1, y - 40), (X1, y + 40), (X0, y + 40)), LAKEL, 4, 1.0, 0.6)
    fill(c, poly((X0, y + 90), (X0 + 4, y + 90), (X0 + 4, y + 130), (X0, y + 130)), WHITE, seg(t, T_25, T_25 + 0.3))
    text(c, "MOST LAKES: UNDER 100,000 YEARS", W / 2, y + 190, 38, DIM, seg(t, T_25, T_25 + 0.3), wt_="ExtraBold")
    if t >= T_OLD - 0.1:
        text(c, "THE OLDEST LAKE", W / 2, 760, 70, LAKEL, seg(t, T_OLD - 0.1, T_OLD + 0.2))
    if t >= T_25 - 0.1:
        text(c, "≈ 25 MILLION YEARS", W / 2, 880, 70, WHITE, seg(t, T_25 - 0.1, T_25 + 0.2))
    cap(c, "OLDER THAN MOST MOUNTAINS", t, S[4], S[5] - 0.08, 330, 70, WHITE)


def sc_refill(c, t):
    stage(c, t, ground=False)
    # empty basin refilling from many river lines; month counter to 8
    sy, by = 900, 1500
    basin = skia.Path(); basin.moveTo(80, sy); basin.cubicTo(200, by, 880, by, 1000, sy)
    stroke(c, basin, ROCK, 6, 1.0, 0.5)
    k = seg(t, T_RIVER - 0.2, T_EIGHT + 1.4)
    lv = by - 30 - (by - 30 - sy) * k * 0.95
    c.save(); c.clipPath(basin, doAntiAlias=True)
    fill(c, poly((0, lv), (W, lv), (W, by + 10), (0, by + 10)), LAKE, 0.6)
    c.restore()
    for i in range(9):
        ang = math.radians(200 + i * 17)
        x0, y0 = W / 2 + math.cos(ang) * 560, 880 + math.sin(ang) * 380
        p = skia.Path(); p.moveTo(x0, y0); p.quadTo((x0 + W / 2) / 2 + 40 * math.sin(i), (y0 + 900) / 2, W / 2 + (i - 4) * 60, 920)
        stroke(c, p, LAKEL, 3, seg(t, T_RIVER - 0.2, T_RIVER + 0.2) * 0.8, 0.6, dash=[14, 10], phase=-t * 80)
    months = 8 * k
    text(c, ("1 MONTH" if int(months + 0.001) == 1 else "%d MONTHS" % int(months + 0.001)), W / 2, 1660, 90, GOLD, seg(t, T_RIVER, T_RIVER + 0.3))
    text(c, "ALL OF EARTH'S RIVERS", W / 2, 1760, 44, LAKEL, seg(t, T_RIVER, T_RIVER + 0.3), wt_="ExtraBold")
    cap(c, "8 MONTHS TO REFILL", t, S[5], S[6] - 0.02, 330, 90, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_depth), (S[2] - 0.04, sc_great), (S[3] - 0.04, sc_rift),
          (S[4] - 0.04, sc_old), (S[5] - 0.04, sc_refill)]


def cues():
    return sorted([(0.02, "open"), (T_FIFTH, "ding"), (S[1] - 0.04, "cut"), (T_DEEPEST, "land"), (S[2] - 0.04, "cut"),
                   (T_COMB, "ding2"), (S[3] - 0.04, "cut"), (T_WIDEN, "land"), (S[4] - 0.04, "cut"), (T_25, "ding"),
                   (S[5] - 0.04, "cut"), (T_EIGHT, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "F"), (S[1], S[2], "Am"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "F")],
    riser=(T_DEEPEST - 0.8, T_DEEPEST + 0.1), hush=(T_EIGHT - 0.1, T_EIGHT + 0.5),
    sheet=[0.0, T_FRESH + 0.6, T_DEEP + 0.6, T_DEEPEST + 0.6, T_COMB + 0.6, T_WIDEN + 0.6, T_25 + 0.6, T_EIGHT + 0.6, T_EIGHT + 2.0])
