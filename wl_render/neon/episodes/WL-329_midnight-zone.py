# -*- coding: utf-8 -*-
"""WL-329 "Why Does the Ocean Have a Zone Sunlight Never Reaches?" — Mar 23 2027, A slot. Neon kit episode.

Spine: hook (below ~1 km the ocean is black forever) -> sunlight fades exponentially, gone by ~1 km -> the
midnight (bathypelagic) zone holds most of the ocean's volume -> not empty: animals make their own light ->
~3 in 4 glow (bioluminescence; Martini & Haddock 2017) -> value: Earth's biggest habitat is lit only by its
residents. Follow + UP NEXT.
"""
SPEC = {'id': 'WL-329', 'slug': 'midnight-zone', 'title': 'Why Does the Ocean Have a Zone Sunlight Never Reaches?', 'lines': ['Below about one kilometre, the ocean is pitch black, forever.', "Sunlight fades with every metre, and a kilometre down, it's gone.", 'Scientists call it the midnight zone, and it holds most of the ocean.', "But it isn't empty. Down there, the animals make their own light.", "About three in four animals down there can glow. It's called bioluminescence.", 'The biggest home on Earth is lit only by the creatures living in it.', 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['NOAA ocean zones: sunlight (epipelagic) 0-200 m, twilight (mesopelagic) 200-1000 m, midnight (bathypelagic) below ~1000 m: no sunlight', "Mean ocean depth ~3,700 m, so most of the ocean's volume lies below 1 km in permanent darkness", 'Martini & Haddock, Sci. Rep. 7, 45750 (2017): ~76% of observed water-column animals are bioluminescent'], 'next_tease': 'WHAT IF YOU WERE ANT-SIZED AND FELL OFF A TOWER?'}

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


T_BLACK = CW("pitch", S[0], S[0] + 1.6)
T_FADE = CW("fades", S[1], S[1] + 0.5)
T_GONE = CW("gone", S[1], S[1] + 2.6)
T_MID = CW("midnight", S[2], S[2] + 1.3)
T_MOST = CW("most", S[2], S[2] + 2.6)
T_OWN = CW("light", S[3], S[3] + 2.6)
T_GLOW = CW("glow", S[4], S[4] + 1.6)
T_BIO = CW("called", S[4], S[4] + 2.2)
T_BIG = CW("biggest", S[5], S[5] + 0.3)
T_LIT = CW("lit", S[5], S[5] + 1.8)

SEA = (40, 120, 220)
TEAL = (70, 235, 210)
X0, X1, YT, YB = 250, 830, 560, 1500        # ocean column on screen
M2Y = lambda m: YT + (YB - YT) * min(1.0, m / 3700.0) ** 0.62   # depth (m) -> y, stretched so the top bands read


def column(c, a=1.0, lit=1.0):
    """the water column: bright at the surface, black by 1 km (sunlight falls off exponentially)"""
    n = 60
    for i in range(n):
        y0 = YT + (YB - YT) * i / n; y1 = YT + (YB - YT) * (i + 1) / n
        # invert M2Y to get depth at this band
        f = (i + 0.5) / n; m = 3700.0 * f ** (1 / 0.62)
        k = math.exp(-m / 140.0) * lit
        colr = (int(8 + 40 * k), int(14 + 110 * k), int(30 + 200 * k))
        c.drawRect(skia.Rect.MakeLTRB(X0, y0, X1, y1 + 1), skia.Paint(Color=col(colr, a)))
    r = skia.Rect.MakeLTRB(X0, YT, X1, YB); p = skia.Path(); p.addRect(r)
    stroke(c, p, (90, 150, 230), 3, 0.8 * a, 0.3)
    # surface waves
    w = skia.Path(); w.moveTo(X0, YT)
    for xx in range(X0, X1 + 1, 10):
        w.lineTo(xx, YT - 6 * math.sin(xx * 0.05))
    stroke(c, w, (150, 210, 255), 4, a, 0.6)


def depth_tick(c, m, label, color, a):
    y = M2Y(m)
    stroke(c, line((X0 - 30, y), (X1 + 30, y)), color, 3, a, 0.4, dash=[12, 10])
    text(c, label, X0 - 120, y, 30, color, a, wt_="ExtraBold")


def jelly(c, x, y, s, t, a=1.0, color=TEAL):
    glow_blob(c, x, y, 90 * s, color, 0.18 * a)
    p = skia.Path(); p.moveTo(x - 60 * s, y)
    p.cubicTo(x - 60 * s, y - 80 * s, x + 60 * s, y - 80 * s, x + 60 * s, y)
    for i in range(6):
        xa = x + 60 * s - (i + 0.5) * 20 * s
        p.quadTo(xa, y + 12 * s, xa - 10 * s, y)
    p.close()
    fill(c, p, color, 0.22 * a); stroke(c, p, color, 4, a, 0.9)
    for i in range(5):
        xx = x - 40 * s + i * 20 * s; q = skia.Path(); q.moveTo(xx, y + 4 * s)
        for j in range(1, 13):
            q.lineTo(xx + 8 * s * math.sin(j * 0.7 + t * 3 + i), y + 4 * s + j * 11 * s)
        stroke(c, q, color, 2.5, 0.8 * a, 0.6)


def angler(c, x, y, s, t, a=1.0):
    """side-view anglerfish facing right: round body, huge jaw with teeth, glowing lure on a stalk"""
    body = (120, 140, 190)
    p = skia.Path()
    p.moveTo(x + 95 * s, y - 10 * s)                                   # upper lip
    p.cubicTo(x + 60 * s, y - 95 * s, x - 70 * s, y - 95 * s, x - 100 * s, y - 20 * s)   # back
    p.lineTo(x - 165 * s, y - 60 * s); p.lineTo(x - 150 * s, y); p.lineTo(x - 165 * s, y + 60 * s)  # tail
    p.lineTo(x - 100 * s, y + 20 * s)
    p.cubicTo(x - 60 * s, y + 95 * s, x + 70 * s, y + 100 * s, x + 110 * s, y + 25 * s)  # belly to lower jaw
    p.lineTo(x + 40 * s, y + 8 * s)                                      # mouth gape
    p.close()
    fill(c, p, body, 0.25 * a); stroke(c, p, body, 4, a, 0.5)
    for i in range(5):                                                   # teeth
        tx = x + 50 * s + i * 11 * s
        stroke(c, poly((tx, y + 12 * s - i * 2 * s), (tx + 5 * s, y + 30 * s), (tx + 10 * s, y + 13 * s - i * 2 * s), close=False), WHITE, 2.5, a, 0.3)
    c.drawCircle(x + 45 * s, y - 35 * s, 9 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    st = skia.Path(); st.moveTo(x + 10 * s, y - 72 * s)
    lx, ly = x + 120 * s + 6 * math.sin(t * 2), y - 120 * s
    st.quadTo(x + 60 * s, y - 175 * s, lx, ly)
    stroke(c, st, body, 3, a, 0.4)
    pulse = 0.7 + 0.3 * math.sin(t * 5)
    glow_blob(c, lx, ly, 70 * s, (120, 255, 230), 0.35 * a * pulse)
    c.drawCircle(lx, ly, 11 * s, skia.Paint(AntiAlias=True, Color=col((190, 255, 240), a)))


def lantern(c, x, y, s, a=1.0, flip=1):
    p = skia.Path(); p.moveTo(x + 30 * s * flip, y)
    p.cubicTo(x + 10 * s * flip, y - 14 * s, x - 20 * s * flip, y - 12 * s, x - 30 * s * flip, y)
    p.lineTo(x - 44 * s * flip, y - 12 * s); p.lineTo(x - 44 * s * flip, y + 12 * s); p.lineTo(x - 30 * s * flip, y)
    p.cubicTo(x - 20 * s * flip, y + 12 * s, x + 10 * s * flip, y + 14 * s, x + 30 * s * flip, y)
    stroke(c, p, (140, 160, 210), 2.5, a, 0.3)
    for i in range(4):
        c.drawCircle(x + (18 - i * 11) * s * flip, y + 6 * s, 3.2 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    column(c, 1.0, 1.0)
    depth_tick(c, 1000, "1 km", RED, 1.0)
    a = 1.0
    text(c, "1 km DOWN:", W / 2, M2Y(1000) + 110, 46, WHITE, a, wt_="Black")
    text(c, "TOTAL DARKNESS", W / 2, M2Y(1000) + 170, 46, RED, a, wt_="Black")
    if t >= T_BLACK:
        text(c, "FOREVER", W / 2, M2Y(2600), 62, WHITE, seg(t, T_BLACK + 0.4, T_BLACK + 0.8), wt_="Black")
    cap(c, "THE OCEAN'S BLACK ZONE", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_fade(c, t):
    stage(c, t, ground=False)
    column(c, 1.0, 1.0)
    # sunbeams: bright at the surface, gone by ~1 km
    k = seg(t, T_FADE - 0.2, T_GONE)
    for i in range(5):
        bx = X0 + 90 + i * 100
        ybot = YT + (M2Y(1000) - YT) * eout(k)
        sh = skia.GradientShader.MakeLinear([(0, YT), (0, M2Y(1000))], [col((255, 235, 150), 0.55), col((255, 235, 150), 0.0)])
        bp = skia.Path(); bp.moveTo(bx - 14, YT); bp.lineTo(bx + 14, YT); bp.lineTo(bx + 34, ybot); bp.lineTo(bx - 6, ybot); bp.close()
        c.drawPath(bp, skia.Paint(AntiAlias=True, Shader=sh))
    depth_tick(c, 200, "200 m", GOLD, seg(t, T_FADE + 0.2, T_FADE + 0.6))
    text(c, "SUNLIGHT FADING", X1 - 150, M2Y(200) - 34, 26, GOLD, seg(t, T_FADE + 0.2, T_FADE + 0.6), wt_="ExtraBold")
    if t >= T_GONE:
        depth_tick(c, 1000, "1 km", RED, seg(t, T_GONE - 0.2, T_GONE + 0.2))
        text(c, "SUNLIGHT: GONE", W / 2, M2Y(1000) + 80, 46, RED, seg(t, T_GONE, T_GONE + 0.4), wt_="Black")
    cap(c, "SUNLIGHT FADES OUT", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_zone(c, t):
    stage(c, t, ground=False)
    column(c, 1.0, 1.0)
    depth_tick(c, 200, "200 m", GOLD, 1.0)
    depth_tick(c, 1000, "1 km", RED, 1.0)
    text(c, "SUNLIGHT ZONE", W / 2, (YT + M2Y(200)) / 2, 30, WHITE, seg(t, S[2], S[2] + 0.3), wt_="ExtraBold")
    text(c, "TWILIGHT ZONE", W / 2, (M2Y(200) + M2Y(1000)) / 2, 30, (170, 190, 230), seg(t, S[2] + 0.1, S[2] + 0.4), wt_="ExtraBold")
    if t >= T_MID:
        a = seg(t, T_MID, T_MID + 0.35)
        text(c, "MIDNIGHT ZONE", W / 2, M2Y(1900), 56, CYAN, a, 0.85 + 0.15 * back(a), wt_="Black")
        text(c, "below 1 km", W / 2, M2Y(1900) + 64, 32, DIM, a, wt_="ExtraBold")
    if t >= T_MOST:
        a = seg(t, T_MOST, T_MOST + 0.4)
        y0, y1 = M2Y(1000) + 8, YB - 8
        stroke(c, line((X1 + 22, y0), (X1 + 40, y0), (X1 + 40, y1), (X1 + 22, y1)), GOLD, 5, a, 0.8)
        text(c, "= MOST OF THE OCEAN", W / 2, M2Y(3000), 42, GOLD, a, 0.85 + 0.15 * back(a), wt_="Black")
    cap(c, "THE MIDNIGHT ZONE", t, S[2], S[3] - 0.08, 300, 66, CYAN)


def creatures(c, t, t0, a=1.0):
    jelly(c, 280, 960, 1.3, t, a * seg(t, t0, t0 + 0.4))
    angler(c, 640, 1250, 1.6, t, a * seg(t, t0 + 0.25, t0 + 0.7))
    for i, (lx, ly, fl) in enumerate([(780, 900, -1), (860, 960, -1), (300, 1420, 1), (420, 1480, 1)]):
        lantern(c, lx + 30 * math.sin(t * 0.8 + i), ly, 1.3, a * seg(t, t0 + 0.4 + 0.1 * i, t0 + 0.8 + 0.1 * i), fl)


def sc_glow(c, t):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeLTRB(0, 520, W, 1560), skia.Paint(Color=col((2, 4, 12), 0.85)))
    creatures(c, t, T_OWN - 0.6)
    if t >= T_GLOW:
        text(c, "~3 IN 4 ANIMALS GLOW", W / 2, 640, 50, TEAL, seg(t, T_GLOW, T_GLOW + 0.4), wt_="Black")
    if t >= T_BIO:
        text(c, "BIOLUMINESCENCE", W / 2, 1640, 58, CYAN, seg(t, T_BIO, T_BIO + 0.4), wt_="Black")
    cap(c, "THEY MAKE THEIR OWN LIGHT", t, S[3], S[5] - 0.08, 300, 60, TEAL)


def sc_value(c, t):
    stage(c, t, ground=False)
    column(c, 1.0, 1.0)
    rs = np.random.RandomState(4)
    for i in range(70):
        m = 1050 + rs.rand() * 2600
        x = X0 + 20 + rs.rand() * (X1 - X0 - 40); y = M2Y(m)
        g = seg(t, T_BIG + 0.03 * i, T_BIG + 0.3 + 0.03 * i) * (0.6 + 0.4 * math.sin(t * 4 + i))
        c.drawCircle(x, y, 4 + 3 * rs.rand(), skia.Paint(AntiAlias=True, Color=col(TEAL if i % 3 else CYAN, g)))
    depth_tick(c, 1000, "1 km", RED, 0.8)
    if t >= T_LIT:
        text(c, "LIT ONLY BY ITS RESIDENTS", W / 2, 1640, 46, TEAL, seg(t, T_LIT, T_LIT + 0.4), wt_="Black")
    cap(c, "EARTH'S BIGGEST HOME", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fade), (S[2] - 0.04, sc_zone), (S[3] - 0.04, sc_glow), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (S[1] - 0.04, "cut"), (T_GONE, "drop"), (S[2] - 0.04, "cut"), (T_MID, "ding"),
         (S[3] - 0.04, "cut"), (T_GLOW, "ding2"), (S[5] - 0.04, "cut"), (T_LIT, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Dm"), (S[3], S[5], "F"), (S[5], END + 1, "C")],
    riser=(T_FADE, T_GONE), hush=(T_GONE - 0.05, T_GONE + 0.5),
    sheet=[0.05, T_BLACK + 0.9, T_FADE + 0.8, T_GONE + 0.5, T_MID + 0.5, T_MOST + 0.6,
           T_GLOW + 0.5, T_BIO + 0.6, T_LIT + 0.5])
