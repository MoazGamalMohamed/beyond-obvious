# -*- coding: utf-8 -*-
"""WL-403 "Why Is There a Giant Eye in the Sahara?" -- Apr 29 2027, A slot (R). Neon kit episode.

Spine: hook (a bullseye ~40 km wide in the Sahara, easiest to see from space) -> Richat Structure, Mauritania;
astronauts use it as a landmark -> looks like a crater, but no impact evidence -> ~100 million years ago molten rock
pushed the ground up into a dome -> erosion planed the top off, exposing rings of hard and soft rock (sliced onion)
-> hard rings stand as ridges, soft ones wear into valleys: a bullseye made by erosion.
"""
SPEC = {
    "id": "WL-403", "slug": "eye-of-sahara",
    "title": "Why Is There a Giant Eye in the Sahara? 👁️",
    "lines": ["In the Sahara there's a giant bullseye, about 40 kilometers wide, and it's easiest to see from space.",
              "It's the Richat Structure in Mauritania. Astronauts use it as a landmark.",
              "It looks like an asteroid crater, but there's no sign of an impact.",
              "Instead, about 100 million years ago, molten rock pushed the ground up into a dome.",
              "Then wind and water shaved the top off, exposing rings of hard and soft rock, like a sliced onion.",
              "Hard rings stand up as ridges, soft ones wear into valleys. A bullseye, carved by erosion.",
              "Follow for a new what if, every day."],
    "gaps": [0.28, 0.26, 0.26, 0.28, 0.26, 0.28],
    "speed": 1.04,
    "say": {1: "It's the Rishat Structure in Mauritania. Astronauts use it as a landmark."},
    "sources": ["Richat Structure (Guelb er Richat), Adrar, Mauritania: concentric ring structure ~40 km across; a landmark for astronauts (NASA Earth Observatory; ESA) - checked Dec 21 2026",
                "Not an impact: no shock-metamorphic evidence; an eroded, uplifted dome tied to alkaline magmatism ~98-104 million years ago (Matton et al., Journal of African Earth Sciences 2005)",
                "Differential erosion: resistant quartzite layers form ridges (cuestas), softer layers form valleys (NASA Earth Observatory)"],
    "next_tease": "WHAT IF LIGHTNING HIT YOUR PLANE?",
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


T_40 = CW("40", S[0], S[0] + 2.8)
T_SPACE = CW("space", S[0], S[0] + 6.2)
T_MAUR = CW("mauritania", S[1], S[1] + 1.3)
T_ASTRO = CW("astronauts", S[1], S[1] + 2.6)
T_CRATER = CW("crater", S[2], S[2] + 1.0)
T_IMPACT = CW("impact", S[2], S[2] + 3.3)
T_100 = CW("100", S[3], S[3] + 0.8)
T_MOLTEN = CW("molten", S[3], S[3] + 3.3)
T_DOME = CW("dome", S[3], S[3] + 5.2)
T_WIND = CW("wind", S[4], S[4] + 0.1)
T_TOP = CW("top", S[4], S[4] + 1.6)
T_RINGS = CW("rings", S[4], S[4] + 2.9)
T_ONION = CW("onion", S[4], S[4] + 5.9)
T_RIDGE = CW("ridges", S[5], S[5] + 1.2)
T_VALL = CW("valleys", S[5], S[5] + 3.0)
T_EROS = CW("erosion", S[5], S[5] + 5.6)

SAND = (235, 175, 90); SAND2 = (170, 110, 60); HARD = (255, 205, 120); SOFT = (150, 95, 60); MAGMA = (255, 90, 40)


def desert(c, t, a=1.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((40, 24, 22)), col((14, 8, 10))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for i in range(16):                                                 # dune ripples
        y = 180 + i * 110; p = skia.Path(); p.moveTo(-20, y)
        for j in range(12):
            x = j * 100; p.quadTo(x + 50, y - 26 + 10 * math.sin(i + j), x + 100, y)
        stroke(c, p, SAND2, 2, 0.25 * a, 0.2)


def eye(c, cx, cy, R, t, a=1.0, n=9):
    """the Richat bullseye from above: alternating ridge (bright) and valley (dark) rings, slightly off-centre"""
    glow_blob(c, cx, cy, R * 1.4, SAND, 0.18 * a)
    for k in range(n, 0, -1):
        f = k / n; r = R * f
        ox = R * 0.08 * (1 - f); oy = -R * 0.05 * (1 - f)
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(cx + ox - r * 1.05, cy + oy - r * 0.95, cx + ox + r * 1.05, cy + oy + r * 0.95))
        hard = k % 2 == 1
        fill(c, o, HARD if hard else SOFT, (0.30 if hard else 0.55) * a)
        stroke(c, o, HARD if hard else SOFT, max(2, R * (0.018 if hard else 0.008)), a * (1.0 if hard else 0.6), 0.8 if hard else 0.2)
    fill(c, circle(cx + R * 0.08, cy - R * 0.05, R * 0.06), HARD, 0.6 * a)


def sc_hook(c, t):
    desert(c, t)
    z = lerp(1.15, 1.0, eout(seg(t, 0, 2.0)))
    with cam(c, z, W / 2, 1000, 0, t, rot=2 * math.sin(t * 0.3)):
        eye(c, W / 2, 1000, 420, t)
    if t >= T_40 - 0.2:
        dim_arrow(c, W / 2 - 440, W / 2 + 440, 1520, "ABOUT 40 KM", GOLD, seg(t, T_40 - 0.2, T_40 + 0.4), 60)
    text(c, "SEEN FROM ORBIT", W / 2, 470, 46, SAND, seg(t, T_SPACE, T_SPACE + 0.3), wt_="ExtraBold")
    cap(c, "A GIANT EYE IN THE SAHARA", t, -1.0, S[1] - 0.06, 320, 80, WHITE)


def station(c, x, y, s, a=1.0):
    """a generic space station: long truss, four solar wings, a short pressurised module stack"""
    c.save(); c.translate(x, y); c.scale(s, s)
    stroke(c, line((-220, 0), (220, 0)), WHITE, 6 / s, a, 0.6)
    for xx in (-200, -130, 130, 200):
        for sg in (-1, 1):
            pnl = poly((xx - 24, sg * 14), (xx + 24, sg * 14), (xx + 24, sg * 140), (xx - 24, sg * 140))
            fill(c, pnl, CYAN, 0.2 * a); stroke(c, pnl, CYAN, 3 / s, a, 0.5)
    m = poly((-26, -10), (26, -10), (26, 90), (-26, 90)); fill(c, m, WHITE, 0.2 * a); stroke(c, m, WHITE, 3 / s, a, 0.5)
    c.restore()


def sc_space(c, t):
    stage(c, t, ground=False)
    e = skia.Path(); e.addCircle(W / 2, 2600, 1500)
    fill(c, e, (70, 50, 40), 1.0); stroke(c, e, (120, 180, 255), 10, 1, 1.4)
    c.save(); c.clipPath(e, doAntiAlias=True)
    eye(c, 600, 1300, 60, t)
    c.restore()
    k = seg(t, S[1], S[2])
    station(c, lerp(-200, 1250, k), 700, 0.9)
    ring(c, 600, 1300, t, T_MAUR, 120, GOLD, 0.7)
    text(c, "RICHAT STRUCTURE", W / 2, 1520, 58, GOLD, seg(t, S[1] + 0.2, S[1] + 0.5))
    text(c, "MAURITANIA", W / 2, 1600, 46, SAND, seg(t, T_MAUR, T_MAUR + 0.3), wt_="ExtraBold")
    cap(c, "AN ASTRONAUT LANDMARK", t, S[1], S[2] - 0.06, 320, 82, WHITE)


def sc_crater(c, t):
    desert(c, t)
    # left: an impact crater (bowl + raised rim) with an incoming rock
    gy = 1100
    p = skia.Path(); p.moveTo(40, gy); p.lineTo(120, gy); p.quadTo(150, gy - 40, 180, gy - 10)
    p.quadTo(280, gy + 120, 380, gy - 10); p.quadTo(410, gy - 40, 440, gy); p.lineTo(520, gy)
    stroke(c, p, SAND, 6, 1, 0.8)
    k = seg(t, S[2], T_CRATER + 0.3)
    fill(c, circle(lerp(80, 280, k), lerp(620, gy - 60, k), 30), (210, 190, 255), 1 - seg(t, T_CRATER + 0.2, T_CRATER + 0.4))
    text(c, "CRATER?", 280, 1280, 56, WHITE, seg(t, T_CRATER, T_CRATER + 0.3))
    eye(c, 790, 1050, 200, t)
    text(c, "RICHAT", 790, 1320, 56, GOLD, 1.0)
    N.xmark(c, 280, 1050, 150, seg(t, T_IMPACT - 0.1, T_IMPACT + 0.2), 1.0)
    text(c, "NO IMPACT EVIDENCE", W / 2, 1500, 54, RED, seg(t, T_IMPACT, T_IMPACT + 0.3))
    cap(c, "AN ASTEROID HIT?", t, S[2], T_IMPACT - 0.05, 320, 96, WHITE)
    cap(c, "NOPE", t, T_IMPACT, S[3] - 0.06, 320, 120, RED)


LAYERS = 8


def strata(c, t, bulge, cut=None, x0=40, x1=1040, base=1400, th=56, magma=0.0):
    """side cut-away of rock layers; bulge = dome height (px); cut = y above which rock is eroded away"""
    if magma > 0:
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(W / 2 - 260, base - 40, W / 2 + 260, base + 220))
        glow_blob(c, W / 2, base + 80, 300, MAGMA, 0.5 * magma); fill(c, o, MAGMA, 0.6 * magma); stroke(c, o, MAGMA, 5, magma, 1.0)
    if cut is not None:
        c.save(); c.clipRect(skia.Rect.MakeLTRB(0, cut, W, H))
    for k in range(LAYERS):
        y_lo = base - k * th; y_hi = base - (k + 1) * th
        p = skia.Path(); n = 40
        top = []; bot = []
        for i in range(n + 1):
            x = x0 + (x1 - x0) * i / n; u = (x - W / 2) / 420.0
            b = bulge * math.exp(-u * u)
            top.append((x, y_hi - b)); bot.append((x, y_lo - b))
        p.moveTo(*top[0])
        for q in top[1:]: p.lineTo(*q)
        for q in reversed(bot): p.lineTo(*q)
        p.close()
        hard = k % 2 == 0
        fill(c, p, HARD if hard else SOFT, 0.45 if hard else 0.6); stroke(c, p, HARD if hard else SOFT, 3, 0.9, 0.4)
    if cut is not None:
        c.restore()
        stroke(c, line((x0, cut), (x1, cut)), WHITE, 4, 0.9, 0.8, dash=[20, 14], phase=-t * 60)


def sc_dome(c, t):
    desert(c, t, 0.5)
    b = 300 * smooth(seg(t, T_MOLTEN, T_DOME + 0.3))
    strata(c, t, b, magma=seg(t, T_MOLTEN - 0.3, T_MOLTEN + 0.2))
    if t >= T_MOLTEN:
        for k in range(3):                                              # pushing arrows
            x = W / 2 + (k - 1) * 160
            stroke(c, line((x, 1480), (x, 1480 - 90 * seg(t, T_MOLTEN, T_MOLTEN + 0.5))), MAGMA, 8, 1, 1.0)
    text(c, "~100 MILLION YEARS AGO", W / 2, 560, 54, GOLD, seg(t, T_100, T_100 + 0.3))
    text(c, "MOLTEN ROCK PUSHES UP", W / 2, 1720, 50, MAGMA, seg(t, T_MOLTEN, T_MOLTEN + 0.3))
    cap(c, "A DOME RISES", t, S[3], S[4] - 0.06, 320, 104, WHITE)


def sc_shave(c, t):
    desert(c, t, 0.5)
    k = seg(t, T_WIND, T_TOP + 0.5)
    cut = lerp(700, 1110, smooth(k))
    if t < T_RINGS - 0.2:
        strata(c, t, 300, cut)
        for i in range(10):                                              # wind streaks
            x = ((t * 700 + i * 137) % 1300) - 100; y = cut - 30 - (i % 4) * 24
            stroke(c, line((x, y), (x + 90, y)), SAND, 3, 0.6, 0.4)
        text(c, "WIND + WATER", W / 2, 1700, 54, SAND, seg(t, T_WIND, T_WIND + 0.3))
    else:
        kk = eout(seg(t, T_RINGS - 0.2, T_RINGS + 0.4))                  # flip to the top view: the cut face = rings
        c.save(); c.translate(W / 2, 1000); c.scale(1, lerp(0.12, 1.0, kk)); c.translate(-W / 2, -1000)
        eye(c, W / 2, 1000, 380, t)
        c.restore()
        text(c, "THE CUT, SEEN FROM ABOVE", W / 2, 1560, 46, SAND, kk, wt_="ExtraBold")
        if t >= T_ONION - 0.3:
            ka = seg(t, T_ONION - 0.3, T_ONION)
            text(c, "LIKE A SLICED ONION", W / 2, 1660, 56, WHITE, ka)
    cap(c, "TOP SHAVED OFF", t, S[4], T_RINGS - 0.25, 320, 100, WHITE)
    cap(c, "RINGS APPEAR", t, T_RINGS - 0.2, S[5] - 0.06, 320, 104, GOLD)


def sc_ridges(c, t):
    desert(c, t, 0.5)
    base = 1300
    def hgt(x):                                                         # cuesta-like ridges: steep inner face, gentle outer slope
        u = ((x + 40) / 240.0) % 1.0
        return 40 + 150 * (math.sin(math.pi * u / 0.6) ** 0.8 if u < 0.6 else 0) + 6 * math.sin(x * 0.05)
    p = skia.Path(); p.moveTo(-20, base)
    for i in range(0, W + 41, 6): p.lineTo(i - 20, base - hgt(i - 20))
    p.lineTo(W + 20, base); p.close()
    fill(c, p, SOFT, 0.45); stroke(c, p, SAND, 5, 1, 0.8)
    ka = seg(t, T_RIDGE - 0.2, T_RIDGE + 0.2)
    for r0 in range(-40 + 30, W, 240):                                  # the hard caps that make the ridges
        cp = skia.Path(); first = True
        for i in range(0, 90, 4):
            x = r0 + i; (cp.moveTo if first else cp.lineTo)(x, base - hgt(x)); first = False
        stroke(c, cp, HARD, 10, ka, 1.0)
    text(c, "HARD ROCK: RIDGES", W / 2, 760, 54, HARD, seg(t, T_RIDGE, T_RIDGE + 0.3))
    text(c, "SOFT ROCK: VALLEYS", W / 2, 1420, 54, SOFT if False else (230, 150, 100), seg(t, T_VALL, T_VALL + 0.3))
    eye(c, W / 2, 1640, 120, t, seg(t, T_EROS - 0.4, T_EROS))
    cap(c, "CARVED BY EROSION", t, S[5], S[6] - 0.06, 320, 92, WHITE)


def sc_follow(c, t):
    desert(c, t)
    with cam(c, 1.0 + 0.04 * (t - S[6]), W / 2, 1000, 0, t):
        eye(c, W / 2, 1000, 420, t)
    cap(c, "THE EYE OF THE SAHARA", t, S[6], END, 320, 84, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_space), (S[2] - 0.04, sc_crater), (S[3] - 0.04, sc_dome),
          (S[4] - 0.04, sc_shave), (S[5] - 0.04, sc_ridges), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_40, "ding"), (S[1] - 0.04, "cut"), (T_MAUR, "ding2"), (S[2] - 0.04, "cut"),
                   (T_IMPACT, "no"), (S[3] - 0.04, "cut"), (T_DOME, "land"), (S[4] - 0.04, "cut"), (T_RINGS - 0.2, "land"),
                   (S[5] - 0.04, "cut"), (T_EROS, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "Dm"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], S[6], "F"), (S[6], END + 1, "Am")],
    riser=(T_TOP, T_RINGS - 0.2), hush=(T_IMPACT - 0.1, T_IMPACT + 0.5),
    sheet=[0.0, T_40 + 0.6, T_MAUR + 0.4, T_ASTRO + 0.6, T_CRATER + 0.4, T_IMPACT + 0.5, T_MOLTEN + 0.3, T_DOME + 0.4,
           T_WIND + 0.5, T_RINGS + 0.5, T_ONION + 0.4, T_RIDGE + 0.3, T_VALL + 0.4, S[6] + 0.8])
