# -*- coding: utf-8 -*-
"""WL-392 "What If You Stood Under the Tallest Waterfall?" -- Apr 23 2027, B slot. Neon kit episode.

Spine: hook (tallest waterfall drops 979 m; in the dry season a lot never reaches the bottom) -> Angel Falls, Venezuela,
about three Eiffel Towers tall (330 m each) -> longest single uninterrupted drop, 807 m -> the falling water is broken
by wind and air into droplets; in the dry season the thin stream turns largely to mist -> payoff: standing under it you
might just feel a fine, cool drizzle. Slate fact checked.
"""
SPEC = {
    "id": "WL-392", "slug": "angel-falls-mist",
    "title": "What If You Stood Under the Tallest Waterfall? 💦",
    "lines": ["The world's tallest waterfall drops nine hundred and seventy nine meters, and in the dry season, a lot of it never reaches the bottom.",
              "It's Angel Falls in Venezuela, almost as tall as three Eiffel Towers stacked up.",
              "Its biggest single drop is eight hundred and seven meters, the longest on Earth.",
              "Falling that far, the water gets torn apart by wind and air into tiny droplets.",
              "When the flow is thin, much of it turns to mist before it lands.",
              "So standing under it, you might just feel a fine, cool drizzle.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": ["Angel Falls (Kerepakupai Meru), Canaima NP, Venezuela: total height 979 m, longest uninterrupted drop 807 m (USGS / World Waterfall Database; Encyclopaedia Britannica)",
                "Eiffel Tower ~330 m; 3 x 330 = 990 m",
                "In the dry season (Dec-Apr) flow is small and much of the water atomises into mist before reaching the base (Britannica)"],
    "next_tease": "WHY IS IT SO HARD TO SWAT A FLY?",
}

import os, sys, math
import numpy as np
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


T_979 = CW("979", S[0], S[0] + 2.0)
T_DRY = CW("dry", S[0] + 3.0, S[0] + 5.0)
T_NEVER = CW("never", S[0] + 5.0, S[0] + 6.9)
T_ANGEL = CW("angel", S[1], S[1] + 0.1)
T_VEN = CW("venezuela", S[1], S[1] + 1.2)
T_EIF = CW("eiffel", S[1] + 2.0, S[1] + 3.8)
T_STACK = CW("stacked", S[1] + 3.0, S[1] + 4.4)
T_807 = CW("807", S[2], S[2] + 1.4)
T_LONG = CW("longest", S[2] + 2.0, S[2] + 3.6)
T_TORN = CW("torn", S[3], S[3] + 1.8)
T_WIND = CW("wind", S[3] + 2.0, S[3] + 3.0)
T_DROPS = CW("droplets", S[3] + 3.5, S[3] + 4.7)
T_THIN = CW("thin", S[4], S[4] + 0.7)
T_MIST = CW("mist", S[4] + 1.5, S[4] + 2.4)
T_DRIZ = CW("drizzle", S[5] + 2.0, S[5] + 3.5)

CLIFF = (120, 200, 140); WATER = (190, 235, 255); MIST = (220, 235, 245)
TOP, BASE = 560, 1735                           # 979 m drawn at 1.2 px per metre
PXM = (BASE - TOP) / 979.0
FX = 470                                         # x of the falling water


def cliff(c, a=1.0, x=FX):
    """a tepui: flat top, sheer face; the falls leave its lip at (x, TOP)"""
    p = poly((-20, TOP - 20), (x + 10, TOP - 20), (x + 6, TOP + 200), (x - 20, TOP + 420), (x - 10, TOP + 700),
             (x - 40, BASE - 200), (x - 10, BASE), (-20, BASE))
    fill(c, p, (25, 50, 40), 0.95 * a)
    stroke(c, poly((-20, TOP - 20), (x + 10, TOP - 20), (x + 6, TOP + 200), (x - 20, TOP + 420), (x - 10, TOP + 700),
                   (x - 40, BASE - 200), (x - 10, BASE), close=False), CLIFF, 5, a, 0.6)
    stroke(c, line((-20, BASE), (W + 20, BASE)), CLIFF, 4, 0.8 * a, 0.4)


def falls(c, t, a=1.0, mist_from=0.62, width=26, x=FX):
    """the ribbon of water: solid at the top, frays into droplets, then mist below mist_from (0..1 of the height)"""
    ym = TOP + (BASE - TOP) * mist_from
    sh = skia.GradientShader.MakeLinear([(0, TOP), (0, ym)], [col(WATER, a), col(WATER, 0.15 * a)])
    c.drawRect(skia.Rect.MakeLTRB(x + 8, TOP - 10, x + 8 + width, ym), skia.Paint(Shader=sh, AntiAlias=True))
    for i in range(5):
        yy = TOP + ((t * 520 + i * 140) % (ym - TOP))
        stroke(c, line((x + 14 + i * 3, yy), (x + 14 + i * 3, yy + 40)), WHITE, 3, 0.7 * a, 0.4)
    rs = np.random.RandomState(2)
    for i in range(90):
        u = (rs.rand() + t * 0.08) % 1.0
        yy = ym + (BASE - ym) * u; xx = x + 20 + math.sin(i * 1.7 + t) * (30 + 160 * u)
        glow_blob(c, xx, yy, 40 + 50 * u, MIST, 0.07 * a)
        fill(c, circle(xx, yy, 3), MIST, 0.6 * a * (1 - u * 0.5))


def eiffel(c, x, base, h, a=1.0):
    """Eiffel Tower silhouette, base centre (x, base), height h"""
    w = h * 0.38
    L = skia.Path()
    L.moveTo(x - w / 2, base); L.cubicTo(x - w * 0.36, base - h * 0.25, x - w * 0.12, base - h * 0.55, x - w * 0.03, base - h * 0.92)
    L.lineTo(x, base - h); L.lineTo(x + w * 0.03, base - h * 0.92)
    L.cubicTo(x + w * 0.12, base - h * 0.55, x + w * 0.36, base - h * 0.25, x + w / 2, base)
    arch = skia.Path(); arch.addArc(skia.Rect.MakeLTRB(x - w * 0.3, base - h * 0.2, x + w * 0.3, base + h * 0.1), 180, 180)
    fill(c, L, GOLD, 0.15 * a); stroke(c, L, GOLD, 3, a, 0.6); stroke(c, arch, GOLD, 3, a, 0.4)
    for f, ww in ((0.2, 0.36), (0.45, 0.2)):
        stroke(c, line((x - w * ww, base - h * f), (x + w * ww, base - h * f)), GOLD, 3, a, 0.4)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cliff(c); falls(c, t)
    watt(c, 820, BASE, 0.3, t, look=-0.8)
    text(c, "979 m", 800, 1100, 110, WATER, 1.0)
    if t >= T_NEVER - 0.2:
        text(c, "MOSTLY MIST", 800, 1500, 54, MIST, seg(t, T_NEVER - 0.2, T_NEVER + 0.1))
    cap(c, "THE TALLEST", t, -0.4, S[1] - 0.08, 300, 104, WHITE)
    cap(c, "WATERFALL", t, -0.4, S[1] - 0.08, 428, 120, WATER)


def sc_eiffel(c, t):
    stage(c, t, ground=False)
    cliff(c, x=300); falls(c, t, mist_from=0.85, x=300)
    hE = 330 * PXM
    for i in range(3):
        a = seg(t, T_EIF - 0.3 + i * 0.25, T_EIF - 0.05 + i * 0.25)
        eiffel(c, 760, BASE - i * hE, hE, a)
    text(c, "3 × 330 m", 760, BASE + 70, 50, GOLD, seg(t, T_STACK - 0.2, T_STACK + 0.1))
    text(c, "ANGEL FALLS", 300, BASE + 70, 50, WATER, seg(t, T_ANGEL - 0.1, T_ANGEL + 0.2))
    text(c, "VENEZUELA", 300, BASE + 130, 38, DIM, seg(t, T_VEN - 0.2, T_VEN + 0.1), wt_="ExtraBold")
    cap(c, "3 EIFFEL TOWERS TALL", t, S[1], S[2] - 0.08, 330, 86, WHITE)


def sc_drop(c, t):
    stage(c, t, ground=False)
    cliff(c); falls(c, t, mist_from=0.88)
    y1 = TOP + 807 * PXM
    k = eout(seg(t, T_807 - 0.3, T_807 + 0.4))
    x = 640
    p = skia.Path(); p.moveTo(x, TOP); p.lineTo(x, TOP + (y1 - TOP) * k)
    p.moveTo(x - 22, TOP); p.lineTo(x + 22, TOP)
    if k > 0.97: p.moveTo(x - 22, y1); p.lineTo(x + 22, y1)
    stroke(c, p, GOLD, 6, 1.0, 0.9)
    text(c, "807 m", 800, (TOP + y1) / 2, 90, GOLD, seg(k, 0.5, 1.0))
    text(c, "IN ONE DROP", 800, (TOP + y1) / 2 + 80, 44, WHITE, seg(k, 0.6, 1.0), wt_="ExtraBold")
    text(c, "LONGEST ON EARTH", 780, 1640, 52, WATER, seg(t, T_LONG - 0.2, T_LONG + 0.1))
    cap(c, "ONE GIANT PLUNGE", t, S[2], S[3] - 0.08, 330, 96, WHITE)


def sc_tear(c, t):
    stage(c, t, ground=False)
    # macro: a column of water tearing into blobs, then droplets, as wind hits it from the side
    k = seg(t, S[3], T_DROPS + 0.4)
    x0 = W / 2
    for i in range(26):
        u = i / 25.0
        y = 560 + u * 1200 + ((t * 160) % 46)
        if u < 0.25:
            fill(c, poly((x0 - 40, y), (x0 + 40, y), (x0 + 40, y + 48), (x0 - 40, y + 48)), WATER, 0.6)
        else:
            br = clamp((u - 0.25) / 0.75 * (0.4 + 1.6 * k))
            n = 1 + int(br * 7)
            for j in range(n):
                dx = (j - (n - 1) / 2) * (24 + 30 * br) + math.sin(t * 3 + i + j) * 10 * br
                r = max(3, 32 * (1 - br) + 4)
                fill(c, circle(x0 + dx + 80 * br * seg(t, T_WIND - 0.3, T_WIND + 0.3), y + 20, r), WATER, 0.75 - 0.3 * br)
    for j in range(4):                                       # wind gusts
        yy = 900 + j * 200; ph = (t * 1.6 + j * 0.3) % 1.0
        stroke(c, line((-40 + ph * 420, yy), (60 + ph * 420, yy)), CYAN, 5, seg(t, T_WIND - 0.3, T_WIND) * (1 - ph), 0.6)
    text(c, "WIND", 140, 860, 50, CYAN, seg(t, T_WIND - 0.3, T_WIND))
    text(c, "TINY DROPLETS", W / 2, 1830, 58, WATER, seg(t, T_DROPS - 0.2, T_DROPS + 0.1))
    cap(c, "TORN APART", t, S[3], S[4] - 0.08, 330, 112, WHITE)


def sc_mist(c, t):
    stage(c, t, ground=False)
    cliff(c)
    m = lerp(0.85, 0.40, eout(seg(t, T_THIN - 0.3, T_MIST + 0.2)))
    falls(c, t, mist_from=m, width=lerp(26, 10, seg(t, T_THIN - 0.3, T_THIN + 0.3)))
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(620, 640, 980, 730), 45, 45); p = skia.Path(); p.addRRect(r)
    stroke(c, p, GOLD, 4, 1.0, 0.6); text(c, "DRY SEASON", 800, 685, 44, GOLD, 1.0, wt_="ExtraBold")
    text(c, "TURNS TO MIST", 790, 1250, 62, MIST, seg(t, T_MIST - 0.2, T_MIST + 0.1))
    cap(c, "WATER INTO MIST", t, S[4], S[5] - 0.08, 330, 100, WHITE)


def sc_drizzle(c, t):
    stage(c, t)
    rs = np.random.RandomState(8)
    for i in range(80):                                       # fine, slow drizzle
        x = rs.rand() * W; y = 480 + ((rs.rand() * 900 + t * (90 + 40 * rs.rand())) % 820)
        stroke(c, line((x, y), (x - 2, y + 14)), MIST, 2.5, 0.65, 0.4)
    glow_blob(c, W / 2, 600, 700, MIST, 0.10)
    watt(c, W / 2, G, 1.5, t, look=0.0, arm=(W / 2 + 150, G - 330 + 6 * math.sin(t * 2)))
    text(c, "A FINE, COOL DRIZZLE", W / 2, 1520, 64, MIST, seg(t, T_DRIZ - 0.3, T_DRIZ))
    cap(c, "STANDING UNDER IT", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_eiffel), (S[2] - 0.04, sc_drop), (S[3] - 0.04, sc_tear),
          (S[4] - 0.04, sc_mist), (S[5] - 0.04, sc_drizzle)]


def cues():
    return sorted([(0.02, "open"), (T_979, "ding"), (S[1] - 0.04, "cut"), (T_STACK, "land"), (S[2] - 0.04, "cut"),
                   (T_807, "ding2"), (S[3] - 0.04, "cut"), (T_WIND, "pick"), (S[4] - 0.04, "cut"), (T_MIST, "ding"),
                   (S[5] - 0.04, "cut"), (T_DRIZ, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "G"), (S[1], S[2], "C"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "Dm"), (S[5], END + 1, "C")],
    riser=(T_EIF - 0.8, T_STACK), hush=(T_DRIZ - 0.1, T_DRIZ + 0.5),
    sheet=[0.0, T_NEVER + 0.4, T_EIF + 0.3, T_STACK + 0.5, T_807 + 0.6, T_LONG + 0.4, T_WIND + 0.3, T_DROPS + 0.4,
           T_MIST + 0.4, T_DRIZ + 0.4])
