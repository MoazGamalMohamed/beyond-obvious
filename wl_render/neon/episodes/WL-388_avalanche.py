# -*- coding: utf-8 -*-
"""WL-388 "What If You Got Caught in an Avalanche?" -- Apr 21 2027, B slot. Neon kit episode (sensitive topic:
fear beat, then the calm true payoff).

Spine: hook (buried: the first 15 minutes decide almost everything) -> moving snow flows like a liquid, then sets
almost like concrete -> you can't dig yourself out -> survival ~9 in 10 if dug out within 15 min, far fewer after
35 min -> beacon, probe, shovel; partners dig each other out -> payoff: most avalanches that catch people are triggered
by the people themselves, so the forecast keeps you safest. Slate's "~90% within 15 min" kept (Swiss curve: ~92% at
18 min, Brugger et al. 2001; Canadian curve falls earlier, Haegeli et al. 2011) -> said as "about ninety percent".
"""
SPEC = {
    "id": "WL-388", "slug": "avalanche",
    "title": "What If You Got Caught in an Avalanche? 🏔️",
    "lines": ["If an avalanche buries you, the first fifteen minutes decide almost everything.",
              "Moving snow flows like a liquid, but the moment it stops, it sets almost like concrete.",
              "You can't dig yourself out. Often you can't even move a hand.",
              "Dug out within fifteen minutes, about ninety percent of people survive. After thirty five minutes, far fewer do.",
              "So in avalanche country, people carry a beacon, a probe and a shovel, and dig each other out fast.",
              "And most avalanches that catch people are set off by those people, so checking the forecast keeps you safest.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": ["Survival vs burial time: ~92% if extricated within 18 min, dropping steeply to ~30% by 35 min (Swiss data, Brugger et al. 2001, Resuscitation); Canadian curve falls earlier (Haegeli et al. 2011, CMAJ)",
                "Avalanche debris sets up hard when it stops; buried victims usually cannot move or dig themselves out (Colorado Avalanche Information Center; avalanche.org)",
                "Standard rescue kit: transceiver (beacon), probe, shovel; companion rescue is the main chance (avalanche.org)",
                "In about 90% of avalanche accidents the slide is triggered by the victim or someone in their group (CAIC / avalanche.org)"],
    "next_tease": "HOW DOES AN EEL MAKE 860 VOLTS?",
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


T_BURY = CW("buries", S[0], S[0] + 0.5)
T_15 = CW("15", S[0], S[0] + 2.2)
T_EVERY = CW("everything", S[0] + 2.0, S[0] + 3.8)
T_FLOW = CW("flows", S[1], S[1] + 0.6)
T_STOP = CW("stops", S[1], S[1] + 3.2)
T_CONC = CW("concrete", S[1] + 3.0, S[1] + 5.0)
T_DIG = CW("dig", S[2], S[2] + 0.4)
T_HAND = CW("hand", S[2] + 2.0, S[2] + 3.0)
T_C15 = CW("15", S[3], S[3] + 0.6)
T_90 = CW("90", S[3], S[3] + 1.8)
T_35 = CW("35", S[3] + 3.0, S[3] + 4.8)
T_FEW = CW("fewer", S[3] + 4.0, S[3] + 6.2)
T_BEACON = CW("beacon", S[4], S[4] + 2.4)
T_PROBE = CW("probe", S[4], S[4] + 3.2)
T_SHOVEL = CW("shovel", S[4], S[4] + 4.0)
T_DIG2 = CW("dig", S[4] + 3.0, S[4] + 4.8)
T_SET = CW("set", S[5], S[5] + 2.2)
T_FORE = CW("forecast", S[5] + 2.0, S[5] + 4.8)

SNOW = (225, 240, 255); ICEB = (120, 190, 255); SAFE = (110, 230, 140)
SURF = 1150


def snowpack(c, t, top=SURF, a=1.0, hard=0.0):
    p = skia.Path(); p.moveTo(-20, top)
    for i in range(1, 13): p.lineTo(-20 + i * 95, top + 10 * math.sin(i * 1.3))
    p.lineTo(W + 20, H); p.lineTo(-20, H); p.close()
    fill(c, p, (40, 55, 90), 0.85 * a)
    stroke(c, poly(*[(-20 + i * 95, top + 10 * math.sin(i * 1.3)) for i in range(13)], close=False), SNOW, 6, a, 0.8)
    if hard > 0:                                                      # concrete-like hatch once it sets
        c.save(); c.clipPath(p, doAntiAlias=True)
        for i in range(-10, 30):
            stroke(c, line((i * 60, top), (i * 60 - 400, top + 400)), DIM, 2, 0.35 * hard * a, 0.0)
        c.restore()


def buried(c, x, y, t, fear=0.0, a=1.0, arm=None):
    c.save(); c.translate(x, y); c.rotate(-80)
    watt(c, 0, 0, 0.9, t, a=a, glow=0.4, fear=fear, arm=arm)
    c.restore()


def stopwatch(c, x, y, r, mins, a=1.0, color=SNOW):
    stroke(c, circle(x, y, r), color, 8, a, 0.6)
    fill(c, poly((x - 26, y - r - 12), (x + 26, y - r - 12), (x + 26, y - r - 40), (x - 26, y - r - 40)), color, 0.8 * a)
    k = clamp(mins / 60.0)
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r + 18, y - r + 18, x + r - 18, y + r - 18), -90, 360 * k)
    stroke(c, p, GOLD if mins <= 15 else RED, 14, a, 1.0)
    text(c, "%02d:00" % int(mins), x, y, r * 0.5, WHITE, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    snowpack(c, t)
    buried(c, 560, 1480, t, 0.5)
    m = 15 * eout(seg(t, 0.0, T_EVERY))
    stopwatch(c, W / 2, 760, 210, m)
    text(c, "FIRST 15 MINUTES", W / 2, 1720, 60, GOLD, seg(t, T_15 - 0.2, T_15 + 0.1))
    cap(c, "BURIED BY SNOW?", t, -0.4, S[1] - 0.08, 300, 100, WHITE)
    cap(c, "THE CLOCK STARTS", t, -0.4, S[1] - 0.08, 428, 96, ICEB)


def slope_pts():
    return (60, 600), (1020, 1500)


def sc_flow(c, t):
    stage(c, t, ground=False)
    (x0, y0), (x1, y1) = slope_pts()
    sh = punch(t, T_STOP, 14)
    with cam(c, 1.0, W / 2, H / 2, sh, t):
        fill(c, poly((x0, y0), (x1, y1), (x1, H), (x0 - 80, H)), (25, 30, 60), 1.0)
        stroke(c, line((x0, y0), (x1, y1)), DIM, 5, 1.0, 0.4)
        stop = seg(t, T_STOP - 0.05, T_STOP + 0.1)
        rs = np.random.RandomState(1)
        for i in range(70):
            u0 = rs.rand(); off = rs.uniform(10, 120)
            speed = 0.35 * (1 - stop)
            tt = min(t, T_STOP)
            u = (u0 + tt * speed) % 1.0 if t < T_STOP else (u0 + T_STOP * 0.35) % 1.0
            u = 0.25 + 0.75 * u if stop > 0 else u
            x = lerp(x0, x1, u); y = lerp(y0, y1, u) - off
            fill(c, circle(x, y, 10 + 4 * rs.rand()), SNOW, 0.85)
        if stop > 0:
            blk = poly((lerp(x0, x1, 0.25), lerp(y0, y1, 0.25) - 130), (x1, y1 - 130), (x1, y1), (lerp(x0, x1, 0.25), lerp(y0, y1, 0.25)))
            fill(c, blk, (150, 160, 180), 0.55 * stop)
            stroke(c, blk, WHITE, 5, stop, 0.6)
            for j in range(8):
                u = 0.3 + j * 0.09
                stroke(c, line((lerp(x0, x1, u), lerp(y0, y1, u) - 120), (lerp(x0, x1, u) + 40, lerp(y0, y1, u) - 20)), DIM, 3, stop, 0.0)
    text(c, "FLOWS LIKE A LIQUID", W / 2, 1640, 58, ICEB, seg(t, T_FLOW - 0.2, T_FLOW + 0.1) * (1 - seg(t, T_STOP, T_STOP + 0.1)))
    if t >= T_STOP:
        text(c, "STOPS... AND SETS", W / 2, 1640, 58, WHITE, seg(t, T_STOP, T_STOP + 0.15))
        text(c, "ALMOST LIKE CONCRETE", W / 2, 1730, 58, RED, seg(t, T_CONC - 0.2, T_CONC + 0.1))
    cap(c, "LIQUID, THEN ROCK", t, S[1], S[2] - 0.08, 330, 96, WHITE)


def sc_stuck(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.6, 560, 1300, 0, t):
        snowpack(c, t, top=1020, hard=1.0)
        hx = 680 + 6 * math.sin(t * 30) * seg(t, T_HAND - 0.4, T_HAND)
        buried(c, 520 + 3 * math.sin(t * 30) * seg(t, T_HAND - 0.4, T_HAND), 1420, t, 0.9, arm=None)
    if t >= T_DIG - 0.1:
        text(c, "CAN'T DIG OUT", W / 2, 1640, 70, RED, seg(t, T_DIG - 0.1, T_DIG + 0.2))
    if t >= T_HAND - 0.2:
        text(c, "CAN'T MOVE A HAND", W / 2, 1740, 54, WHITE, seg(t, T_HAND - 0.2, T_HAND + 0.1), wt_="ExtraBold")
    cap(c, "LOCKED IN PLACE", t, S[2], S[3] - 0.08, 330, 100, WHITE)


def surv(m):
    """survival vs burial minutes (shape after Brugger et al. 2001): ~92% to 18 min, ~30% by 35 min"""
    if m <= 15: return 0.93 - 0.002 * m
    if m <= 35: return lerp(0.90, 0.32, smooth((m - 15) / 20.0))
    return max(0.2, 0.32 - 0.004 * (m - 35))


CX0, CX1, CY0, CY1 = 150, 960, 1350, 650     # chart box: x = minutes 0-60, y = 0-100%


def cx(m): return CX0 + (CX1 - CX0) * m / 60.0
def cy(p): return CY0 + (CY1 - CY0) * p


def sc_curve(c, t):
    stage(c, t, ground=False)
    stroke(c, poly((CX0, CY1 - 20), (CX0, CY0), (CX1 + 20, CY0), close=False), WHITE, 5, 0.9, 0.3)
    for m in (0, 15, 35, 60):
        text(c, "%d" % m, cx(m), CY0 + 50, 36, DIM, 1.0, wt_="ExtraBold")
    text(c, "MINUTES BURIED", W / 2, CY0 + 110, 38, DIM, 1.0, wt_="ExtraBold")
    text(c, "SURVIVAL", CX0 + 30, CY1 - 130, 36, DIM, 1.0, wt_="ExtraBold")
    k = seg(t, S[3] + 0.1, T_FEW + 0.4)
    mm = 60 * k
    for m0, m1, colr in ((0, 15, SAFE), (15, 28, GOLD), (28, 60, RED)):
        if mm <= m0: continue
        p = skia.Path(); e = min(mm, m1); n = max(1, int((e - m0) * 2))
        for i in range(n + 1):
            m = m0 + (e - m0) * i / n
            (p.moveTo if i == 0 else p.lineTo)(cx(m), cy(surv(m)))
        stroke(c, p, colr, 8, 1.0, 1.0)
    fill(c, circle(cx(mm), cy(surv(mm)), 13), WHITE, 1.0)
    fill(c, poly((cx(0), CY0), (cx(15), CY0), (cx(15), CY1), (cx(0), CY1)), SAFE, 0.10 * seg(t, T_C15, T_C15 + 0.3))
    if t >= T_90 - 0.2:
        text(c, "~90%", cx(8), cy(0.93) - 70, 70, SAFE, seg(t, T_90 - 0.2, T_90 + 0.1))
    if t >= T_FEW - 0.2:
        text(c, "FAR FEWER", cx(46), cy(0.28) - 110, 54, RED, seg(t, T_FEW - 0.2, T_FEW + 0.1))
    cap(c, "EVERY MINUTE COUNTS", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def beacon(c, x, y, a):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 60, y - 90, x + 60, y + 90), 26, 26); p = skia.Path(); p.addRRect(r)
    fill(c, p, CYAN, 0.2 * a); stroke(c, p, CYAN, 6, a, 0.8)
    stroke(c, circle(x, y - 20, 26), CYAN, 4, a, 0.4)
    for i in range(3):
        q = skia.Path(); rr = 120 + i * 40; q.addArc(skia.Rect.MakeLTRB(x - rr, y - rr, x + rr, y + rr), -125, 70)
        stroke(c, q, CYAN, 4, a * 0.8, 0.6)


def probe(c, x, y, a):
    stroke(c, line((x, y - 200), (x, y + 200)), GOLD, 8, a, 0.8)
    for i in range(6): stroke(c, line((x - 14, y - 160 + i * 64), (x + 14, y - 160 + i * 64)), GOLD, 3, a, 0.2)


def shovel(c, x, y, a):
    stroke(c, line((x, y - 200), (x, y + 60)), SNOW, 9, a, 0.6)
    stroke(c, line((x - 40, y - 200), (x + 40, y - 200)), SNOW, 9, a, 0.6)
    bl = poly((x - 70, y + 50), (x + 70, y + 50), (x + 60, y + 200), (x, y + 230), (x - 60, y + 200))
    fill(c, bl, SNOW, 0.25 * a); stroke(c, bl, SNOW, 6, a, 0.7)


def sc_kit(c, t):
    stage(c, t, ground=False)
    dig = seg(t, T_DIG2 - 0.3, T_DIG2 + 0.2)
    for f, x, t0, lab in ((beacon, 220, T_BEACON, "BEACON"), (probe, 540, T_PROBE, "PROBE"), (shovel, 860, T_SHOVEL, "SHOVEL")):
        a = seg(t, t0 - 0.15, t0 + 0.1)
        y = 900 - 30 * back(seg(t, t0 - 0.15, t0 + 0.2)) + 30
        f(c, x, y - 600 * dig, (0.25 + 0.75 * a) * (1 - dig))
        text(c, lab, x, 1180 - 600 * dig, 46, WHITE, a * (1 - dig), wt_="ExtraBold")
    if dig > 0:
        snowpack(c, t, top=1300, a=dig)
        for i, x in enumerate((360, 720)):
            ph = math.sin(t * 8 + i * 2)
            watt(c, x, 1310, 1.0, t, a=dig, look=0.9 if i == 0 else -0.9, arm=(540 + (i * 2 - 1) * (60 + 30 * ph), 1330 + 20 * ph))
        text(c, "PARTNERS DIG FAST", W / 2, 1700, 58, SAFE, dig)
    cap(c, "BEACON, PROBE, SHOVEL", t, S[4], S[5] - 0.08, 330, 80, WHITE)


def sc_fore(c, t):
    stage(c, t, ground=False)
    # a forecast card with the 5-level danger scale
    x0, x1, y0, y1 = 140, 940, 620, 1260
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x0, y0, x1, y1), 36, 36); p = skia.Path(); p.addRRect(r)
    fill(c, p, BG1, 0.8); stroke(c, p, WHITE, 5, 1.0, 0.5)
    text(c, "AVALANCHE FORECAST", W / 2, y0 + 80, 50, WHITE, 1.0)
    cols = [(110, 230, 140), (255, 230, 80), (255, 160, 60), (255, 76, 86), (60, 40, 40)]
    labs = ["LOW", "MODERATE", "CONSIDERABLE", "HIGH", "EXTREME"]
    for i in range(5):
        yy = y0 + 170 + i * 85
        fill(c, poly((x0 + 60, yy - 30), (x0 + 160, yy - 30), (x0 + 160, yy + 30), (x0 + 60, yy + 30)), cols[i], 0.9 if i < 4 else 0.6)
        if i == 4: stroke(c, poly((x0 + 60, yy - 30), (x0 + 160, yy - 30), (x0 + 160, yy + 30), (x0 + 60, yy + 30)), WHITE, 3, 0.6, 0.2)
        text(c, labs[i], x0 + 380, yy, 40, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_FORE - 0.2:
        a = seg(t, T_FORE - 0.2, T_FORE + 0.1)
        stroke(c, poly((x1 - 150, y0 + 180), (x1 - 110, y0 + 220), (x1 - 40, y0 + 130), close=False), SAFE, 12, a, 1.0)
        text(c, "CHECK IT FIRST", W / 2, 1450, 70, SAFE, a)
    text(c, "MOST ARE SET OFF BY", W / 2, 1600, 48, WHITE, seg(t, T_SET - 0.3, T_SET), wt_="ExtraBold")
    text(c, "THE PEOPLE THEY CATCH", W / 2, 1670, 48, WHITE, seg(t, T_SET - 0.1, T_SET + 0.2), wt_="ExtraBold")
    cap(c, "THE BEST PROTECTION", t, S[5], S[6] - 0.02, 330, 88, SAFE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_flow), (S[2] - 0.04, sc_stuck), (S[3] - 0.04, sc_curve),
          (S[4] - 0.04, sc_kit), (S[5] - 0.04, sc_fore)]


def cues():
    return sorted([(0.02, "open"), (T_15, "ding"), (S[1] - 0.04, "cut"), (T_STOP, "drop"), (S[2] - 0.04, "cut"),
                   (T_HAND, "no"), (S[3] - 0.04, "cut"), (T_90, "ding"), (T_FEW, "drop"), (S[4] - 0.04, "cut"),
                   (T_BEACON, "pick"), (T_PROBE, "pick"), (T_SHOVEL, "pick"), (S[5] - 0.04, "cut"), (T_FORE, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "Em"), (S[3], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_FLOW, T_STOP), hush=(T_STOP - 0.05, T_STOP + 0.6),
    sheet=[0.0, T_15 + 0.5, T_FLOW + 0.4, T_CONC + 0.4, T_HAND + 0.4, T_90 + 0.5, T_FEW + 0.5, T_SHOVEL + 0.4,
           T_DIG2 + 0.5, T_SET + 0.5, T_FORE + 0.5])
