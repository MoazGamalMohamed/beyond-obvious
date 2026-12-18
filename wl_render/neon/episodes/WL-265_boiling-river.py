# -*- coding: utf-8 -*-
"""WL-265 "Why Is the Boiling River Boiling?" — Feb 19 2027, A slot. Neon kit episode.

Spine: hook (a river in the Amazon hot enough to cook you) -> fact (parts reach ~86 C, near boiling) ->
twist (no volcano for hundreds of miles) -> why (rain sinks deep, is heated by hot rock, rises along a
fault) -> value (geothermal, not volcanic -- just deep water and Earth's own heat). Follow + UP NEXT.
Source: Ruzo, "The Boiling River" (2016). The Shanay-timpishka (Mayantuyacu, Peru) reaches ~86 C, in
places near 100 C; fault-fed hydrothermal system, nearest volcano hundreds of km away.
"""
SPEC = {
    "id": "WL-265", "slug": "boiling-river",
    "title": "Why Is the Boiling River Boiling?",
    "lines": [
        "Deep in the Amazon runs a river hot enough to cook you alive.",
        "Parts of it reach nearly boiling, around eighty-six degrees Celsius.",
        "But there is no volcano for hundreds of miles around.",
        "Rain sinks deep into the Earth, where the rock itself is scorching.",
        "It rises along a fault and surfaces, steaming, in the jungle.",
        "No magma needed, just deep water and the planet's own heat.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "The Shanay-timpishka ('Boiling River', Mayantuyacu, Peru) reaches ~86 C, near 100 C in spots",
        "Hot enough to cook animals that fall in; studied by geoscientist Andres Ruzo (2016)",
        "No volcano nearby -- nearest is hundreds of km away; it is NOT a magmatic system",
        "Fault-fed geothermal: rainwater percolates deep, is heated by Earth's gradient, rises along a fault",
    ],
    "next_tease": "A FROG THAT FREEZES SOLID?",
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
T_COOK = CW("cook", S[0], S[0] + 1.9)
T_DEG = CW("Celsius", S[1], S[1] + 2.2)
T_NOVOLC = CW("volcano", S[1 + 1], S[2] + 0.9)
T_SINK = CW("sinks", S[3], S[3] + 0.8)
T_SCORCH = CW("scorching", S[3], S[3] + 2.1)
T_FAULT = CW("fault", S[4], S[4] + 0.9)
T_HEAT = CW("heat", S[5], S[5] + 1.8)

HOT = (255, 120, 70)
STEAM = (210, 220, 235)
ROCKC = (150, 130, 110)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def river(c, y, t, a=1.0, steam=True):
    import math as _m
    p = skia.Path(); p.moveTo(-20, y)
    for xx in range(0, int(W) + 40, 40):
        p.lineTo(xx, y + 14 * _m.sin(xx * 0.012 + t * 2.0))
    p.lineTo(W + 20, y + 120); p.lineTo(-20, y + 120); p.close()
    fill(c, p, HOT, 0.5 * a)
    stroke(c, p, HOT, 3, a, 0.5)
    if steam:
        for i in range(6):
            sx = 150 + i * 160; ph = (t * 0.6 + i * 0.3) % 1.0
            text(c, "~", sx, y - 40 - ph * 120, 40, STEAM, (1 - ph) * 0.5 * a, wt_="Black")


def thermo(c, x, y, frac, t, a=1.0):
    rrect(c, x, y, 54, 320, 27, (60, 68, 100), 0.9 * a, True, 0, 0)
    c.drawCircle(x, y + 190, 46, skia.Paint(AntiAlias=True, Color=col(HOT, a)))
    hh = 300 * frac
    rrect(c, x, y + 160 - hh / 2, 30, hh, 15, HOT, a, True, 0, 0)


def volcano(c, x, y, s, t, a=1.0):
    p = skia.Path(); p.moveTo(x - s, y); p.lineTo(x - s * 0.3, y - s); p.lineTo(x + s * 0.3, y - s)
    p.lineTo(x + s, y); p.close()
    fill(c, p, ROCKC, 0.5 * a); stroke(c, p, ROCKC, 3, a, 0.4)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    river(c, 1040, t, seg(t, 0.15, 0.6))
    if t >= T_COOK:
        text(c, "HOT ENOUGH TO COOK YOU", W / 2, 760, 46, HOT, seg(t, T_COOK, T_COOK + 0.4), wt_="Black")
        text(c, "IN THE AMAZON JUNGLE", W / 2, 1320, 34, DIM, seg(t, T_COOK + 0.1, T_COOK + 0.5), wt_="ExtraBold")
    cap(c, "A RIVER THAT COOKS YOU ALIVE", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    river(c, 1180, t, 1.0)
    thermo(c, 300, 760, seg(t, S[1] + 0.2, T_DEG + 0.3) * 0.9, t, seg(t, S[1] + 0.1, S[1] + 0.5))
    if t >= T_DEG:
        a2 = seg(t, T_DEG, T_DEG + 0.4)
        text(c, "~86 °C", 640, 820, 90, HOT, a2, wt_="Black")
        text(c, "NEARLY BOILING", 640, 920, 36, DIM, a2, wt_="ExtraBold")
    cap(c, "PARTS REACH ~86 °C", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_twist(c, t):
    stage(c, t, ground=False)
    volcano(c, W / 2, 1080, 220, t, seg(t, S[2] + 0.1, S[2] + 0.5))
    if t >= T_NOVOLC:
        a2 = seg(t, T_NOVOLC, T_NOVOLC + 0.4)
        xx, yy, s = W / 2, 980, 180
        stroke(c, line((xx - s, yy - s * 0.8), (xx + s, yy + s * 0.8)), RED, 12, a2, 0.6)
        stroke(c, line((xx - s, yy + s * 0.8), (xx + s, yy - s * 0.8)), RED, 12, a2, 0.6)
        text(c, "NO VOLCANO FOR MILES", W / 2, 1320, 44, RED, a2, wt_="Black")
    cap(c, "YET NO VOLCANO ANYWHERE NEAR", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # cross-section: surface river, rain sinking, hot deep rock, rising fault
    stroke(c, line((80, 820), (1000, 820)), (90, 150, 110), 4, seg(t, S[3] + 0.1, S[3] + 0.5), 0.3)
    rrect(c, W / 2, 1180, 940, 440, 24, ROCKC, 0.2 * seg(t, S[3] + 0.1, S[3] + 0.5), True, 0, 0)
    if t >= T_SINK:
        # downward rain arrows (left)
        a2 = seg(t, T_SINK, T_SINK + 0.5)
        for i in range(3):
            xx = 240 + i * 70
            stroke(c, line((xx, 860), (xx, 1120)), CYAN, 4, a2, 0.3, dash=[8, 10])
        text(c, "RAIN SINKS", 300, 760, 30, CYAN, a2, wt_="Black")
    if t >= T_SCORCH:
        a3 = seg(t, T_SCORCH, T_SCORCH + 0.4)
        text(c, "SCORCHING ROCK", W / 2, 1200, 36, HOT, a3, wt_="Black")
        text(c, "EARTH'S OWN HEAT", W / 2, 1260, 28, DIM, a3, wt_="ExtraBold")
    if t >= T_FAULT:
        a4 = seg(t, T_FAULT, T_FAULT + 0.5)
        # rising fault (right): upward hot arrows
        for i in range(3):
            xx = 720 + i * 60
            stroke(c, line((xx, 1120), (xx, 850)), HOT, 5, a4, 0.4)
        text(c, "RISES UP A FAULT", 790, 760, 30, HOT, a4, wt_="Black")
    cap(c, "RAIN SINKS, THEN RISES SCALDING", t, S[3], S[5] - 0.08, 300, 56, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    river(c, 1040, t, 1.0)
    if t >= T_HEAT:
        a2 = seg(t, T_HEAT, T_HEAT + 0.4)
        text(c, "GEOTHERMAL,", W / 2, 720, 52, HOT, a2, wt_="Black")
        text(c, "NOT VOLCANIC", W / 2, 800, 52, GOLD, a2, wt_="Black")
    cap(c, "JUST DEEP WATER & EARTH'S HEAT", t, S[5], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_twist), (S[3] - 0.04, sc_why),
          (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_COOK, "ding"), (S[1] - 0.04, "cut"), (T_DEG, "land"), (S[2] - 0.04, "cut"),
         (T_NOVOLC, "cut"), (S[3] - 0.04, "cut"), (T_FAULT, "whoosh"), (S[5] - 0.04, "cut"), (T_HEAT, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "Dm"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_FAULT - 0.3, T_FAULT + 0.4), hush=(T_NOVOLC - 0.1, T_NOVOLC + 0.4),
    sheet=[0.0, T_COOK + 0.4, S[1] + 0.3, T_DEG + 0.4, T_NOVOLC + 0.4, S[3] + 0.3,
           T_SCORCH + 0.4, T_FAULT + 0.4, T_HEAT + 0.4])
