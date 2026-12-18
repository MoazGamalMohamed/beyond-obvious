# -*- coding: utf-8 -*-
"""WL-269 "Why Do We Measure Engines in 'Horses'?" — Feb 21 2027, A slot. Neon kit episode.

Spine: hook (we rate engines in horsepower -- literally about horses) -> why1 (1782, James Watt needed to
sell his steam engines) -> why2 (so he measured how hard a real horse could work and made it a unit) ->
fact (1 horsepower ~ 746 watts, the pull of one strong horse) -> value (your car has a whole herd: 100+
horses) -> punch (every engine is still rated against a horse from 240 years ago). Follow + UP NEXT.
Source: James Watt (1782). 1 hp = 550 ft-lbf/s = ~746 W.
"""
SPEC = {
    "id": "WL-269", "slug": "horsepower",
    "title": "Why Do We Measure Engines in \"Horses\"?",
    "lines": [
        "We rate car engines in horsepower, and that is literally about horses.",
        "Back in 1782, James Watt needed to sell his new steam engines.",
        "So he measured how hard a real horse could work, and made it a unit.",
        "One horsepower is about 746 watts, the steady pull of one strong horse.",
        "Your car hides a whole herd under the hood, a hundred horses or more.",
        "Every engine is still scored against a horse from 240 years ago.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Horsepower was coined by James Watt (1782) to market steam engines vs draft horses",
        "He measured a horse's sustained work rate and defined 1 hp = 550 ft-lbf/s",
        "1 hp ~ 746 watts -- the steady output of one strong working horse",
        "A typical car = 100-400 hp, i.e. a 'herd' of 100-400 horses; the unit survives 240+ years on",
    ],
    "next_tease": "CAN YOU FEEL NEUTRINOS?",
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


# ---- cue words ----
T_HP = CW("horses", S[0], S[0] + 2.4)
T_SELL = CW("sell", S[1], S[1] + 2.0)
T_MEAS = CW("measured", S[2], S[2] + 0.9)
T_UNIT = CW("unit", S[2], S[2] + 2.2)
T_WATTS = CW("watts", S[3], S[3] + 1.3)
T_HERD = CW("herd", S[4], S[4] + 1.2)
T_SCORE = CW("scored", S[5], S[5] + 1.5)

HORSEC = (210, 170, 120)
STEAM = (200, 210, 230)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


HORSE_PTS = [(-1.00, -0.30), (-1.15, -0.25), (-1.35, 0.10), (-1.30, 0.42), (-1.18, 0.15), (-1.05, -0.02),
             (-1.00, 0.25), (-0.92, 0.55), (-0.95, 1.05), (-0.82, 1.05), (-0.80, 0.60), (-0.70, 0.40),
             (-0.57, 0.48), (-0.58, 1.05), (-0.46, 1.05), (-0.43, 0.45), (0.40, 0.42), (0.45, 1.05),
             (0.56, 1.05), (0.58, 0.47), (0.70, 0.47), (0.72, 1.05), (0.83, 1.05), (0.82, 0.40),
             (0.95, 0.05), (1.15, -0.45), (1.45, -0.70), (1.56, -0.80), (1.48, -0.98), (1.22, -1.12),
             (1.14, -1.32), (1.04, -1.13), (0.80, -0.85), (0.55, -0.35), (0.00, -0.32), (-0.60, -0.28)]


def horse(c, x, y, s, t, a=1.0, color=HORSEC):
    # side-view horse silhouette (facing right): rump, tail, four legs, arched neck, head, ear
    p = skia.Path(); p.moveTo(x + HORSE_PTS[0][0] * s, y + HORSE_PTS[0][1] * s)
    for u, v in HORSE_PTS[1:]:
        p.lineTo(x + u * s, y + v * s)
    p.close()
    fill(c, p, color, 0.85 * a); stroke(c, p, color, 2, a, 0.3)


def car(c, x, y, s, t, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - s, y - s * 0.35, x + s, y + s * 0.3), 16, 16)
    fill(c, p, (90, 150, 230), 0.4 * a); stroke(c, p, CYAN, 3, a, 0.4)
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.55, y - s * 0.75, x + s * 0.5, y - s * 0.3), 14, 14)
    stroke(c, q, CYAN, 3, a, 0.4)
    c.drawCircle(x - s * 0.5, y + s * 0.35, s * 0.22, skia.Paint(AntiAlias=True, Color=col((40, 48, 86), a)))
    c.drawCircle(x + s * 0.5, y + s * 0.35, s * 0.22, skia.Paint(AntiAlias=True, Color=col((40, 48, 86), a)))
    stroke(c, circle(x - s * 0.5, y + s * 0.35, s * 0.22), CYAN, 3, a, 0.3)
    stroke(c, circle(x + s * 0.5, y + s * 0.35, s * 0.22), CYAN, 3, a, 0.3)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    horse(c, 300, 960, 120, t, seg(t, 0.15, 0.6))
    text(c, "=", W / 2 + 20, 940, 70, WHITE, seg(t, 0.35, 0.7), wt_="Black")
    car(c, 760, 960, 150, t, seg(t, 0.25, 0.65))
    if t >= T_HP:
        text(c, "HORSEPOWER", W / 2, 1320, 48, HORSEC, seg(t, T_HP, T_HP + 0.4), wt_="Black")
    cap(c, "ENGINES RATED IN 'HORSES'", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # Watt + steam engine
    rrect(c, W / 2, 1000, 360, 320, 24, (70, 80, 120), 0.5 * seg(t, S[1] + 0.1, S[1] + 0.5), True, 0, 0)
    rrect(c, W / 2, 1000, 360, 320, 24, CYAN, seg(t, S[1] + 0.1, S[1] + 0.5), False, 4, 0.4)
    # steam puffs
    for i in range(3):
        import math as _m
        ph = (t * 0.6 + i * 0.3) % 1.0
        c.drawCircle(W / 2 + (i - 1) * 60, 820 - ph * 100, 18 * (1 - ph), skia.Paint(AntiAlias=True, Color=col(STEAM, (1 - ph) * 0.5 * seg(t, S[1] + 0.1, S[1] + 0.5))))
    text(c, "STEAM ENGINE", W / 2, 1080, 32, CYAN, seg(t, S[1] + 0.2, S[1] + 0.6), wt_="Black")
    if t >= T_SELL:
        text(c, "JAMES WATT, 1782", W / 2, 680, 44, WHITE, seg(t, T_SELL, T_SELL + 0.4), wt_="Black")
        text(c, "NEEDED A SELLING POINT", W / 2, 740, 30, DIM, seg(t, T_SELL + 0.1, T_SELL + 0.5), wt_="ExtraBold")
    cap(c, "WATT NEEDED TO SELL ENGINES", t, S[1], S[2] - 0.08, 300, 56, WHITE)


def sc_measure(c, t):
    stage(c, t, ground=False)
    # a horse working (turning a wheel / pulling)
    horse(c, 440, 1000, 150, t, seg(t, S[2] + 0.1, S[2] + 0.5))
    if t >= T_MEAS:
        a2 = seg(t, T_MEAS, T_MEAS + 0.4)
        stroke(c, line((620, 960), (820, 960)), HORSEC, 5, a2, 0.3)
        rrect(c, 880, 960, 90, 90, 10, HORSEC, a2, False, 4, 0.4)  # a weight it lifts
        text(c, "W", 880, 960, 40, HORSEC, a2, wt_="Black")
    if t >= T_UNIT:
        text(c, "MEASURE ITS WORK → 1 UNIT", W / 2, 700, 36, WHITE, seg(t, T_UNIT, T_UNIT + 0.4), wt_="Black")
    cap(c, "HE MEASURED A REAL HORSE", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    if t < T_HERD:
        text(c, "1 HP", W / 2, 820, 110, HORSEC, seg(t, S[3] + 0.1, S[3] + 0.5), wt_="Black")
        if t >= T_WATTS:
            text(c, "≈ 746 WATTS", W / 2, 960, 48, WHITE, seg(t, T_WATTS, T_WATTS + 0.4), wt_="Black")
            text(c, "ONE STRONG HORSE", W / 2, 1030, 32, DIM, seg(t, T_WATTS, T_WATTS + 0.4), wt_="ExtraBold")
    else:
        a2 = seg(t, T_HERD, T_HERD + 0.5)
        car(c, W / 2, 760, 170, t, a2)
        # a grid of tiny horses = the herd
        import random as _r
        rnd = _r.Random(269)
        for i in range(18):
            hx = 200 + (i % 6) * 140; hy = 1080 + (i // 6) * 120
            horse(c, hx, hy, 42, t, seg(t, T_HERD + 0.2 + i * 0.015, T_HERD + 0.6 + i * 0.015))
        text(c, "100+ HORSES UNDER THE HOOD", W / 2, 980, 34, HORSEC, seg(t, T_HERD + 0.2, T_HERD + 0.6), wt_="Black")
    cap(c, "1 HP ≈ 746 WATTS", t, S[3], T_HERD - 0.08, 300, 60, WHITE)
    cap(c, "YOUR CAR HIDES A HERD", t, T_HERD, S[6] - 0.02, 300, 58, HORSEC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_why), (S[2] - 0.04, sc_measure), (S[3] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HP, "ding"), (S[1] - 0.04, "cut"), (T_SELL, "ding"), (S[2] - 0.04, "cut"),
         (T_UNIT, "ding"), (S[3] - 0.04, "cut"), (T_WATTS, "land"), (T_HERD, "whoosh")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], END + 1, "G")],
    riser=(T_HERD - 0.3, T_HERD + 0.4), hush=(T_WATTS - 0.1, T_WATTS + 0.4),
    sheet=[0.0, T_HP + 0.4, S[1] + 0.3, T_SELL + 0.4, S[2] + 0.3, T_UNIT + 0.4,
           T_WATTS + 0.4, T_HERD + 0.5, S[5] + 0.3])
