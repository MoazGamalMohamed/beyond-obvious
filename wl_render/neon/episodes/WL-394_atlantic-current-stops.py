# -*- coding: utf-8 -*-
"""WL-394 "What If the Atlantic's Giant Current Stopped?" -- Apr 24 2027, B slot. Neon kit episode (fear beat, then
the calm true payoff).

Spine: hook (a giant Atlantic current carries heat north, and it's slowing) -> name + loop (AMOC: warm water north at the
surface, cools, sinks near Greenland, returns south deep) -> its heat helps keep NW Europe milder than the same latitude
in Canada -> if it shut down, parts of NW Europe could cool by several °C and rain belts would shift -> IPCC AR6: very
likely to weaken this century -> payoff: an abrupt collapse before 2100 is judged unlikely (medium confidence), and
cutting emissions lowers the risk. Slate fact checked; "collapse timing debated" kept as the IPCC wording.
"""
SPEC = {
    "id": "WL-394", "slug": "atlantic-current-stops",
    "title": "What If the Atlantic's Giant Current Stopped? 🌊",
    "lines": ["A giant current in the Atlantic carries heat north, and it's slowing down.",
              "It's called the AMOC. Warm water flows north, sinks near Greenland, and returns south, deep down.",
              "That heat helps keep northwest Europe milder than places just as far north in Canada.",
              "If the current shut down, parts of northwest Europe could cool by several degrees Celsius, and rain belts would shift.",
              "The UN climate panel says it will very likely weaken this century.",
              "But a sudden collapse before 2100 is judged unlikely, and cutting emissions lowers the risk.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.04,
    "say": {1: "It's called the A mock. Warm water flows north, sinks near Greenland, and returns south, deep down.",
            5: "But a sudden collapse before twenty one hundred is judged unlikely, and cutting emissions lowers the risk."},
    "sources": ["AMOC (Atlantic Meridional Overturning Circulation): warm upper-ocean flow north, deep-water formation in the Nordic/Labrador seas, deep return flow south (IPCC AR6 WG1 Ch.9)",
                "AMOC heat transport contributes to NW Europe's mild climate relative to same-latitude Canada (Rhines et al.; Met Office)",
                "Shutdown scenarios: NW Europe cooling of several °C, southward shift of tropical rain belts (Jackson et al. 2015, Climate Dynamics)",
                "IPCC AR6 SPM: AMOC very likely to decline over the 21st century; medium confidence there will not be an abrupt collapse before 2100"],
    "next_tease": "WHY DOES THE GIANT SQUID HAVE SUCH HUGE EYES?",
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


T_HEAT = CW("heat", S[0], S[0] + 2.2)
T_SLOW = CW("slowing", S[0] + 2.5, S[0] + 3.6)
T_WARM = CW("warm", S[1], S[1] + 1.8)
T_SINK = CW("sinks", S[1] + 2.5, S[1] + 3.6)
T_SOUTH = CW("south", S[1] + 4.0, S[1] + 4.9)
T_EUR = CW("europe", S[2], S[2] + 1.4)
T_CAN = CW("canada", S[2] + 3.0, S[2] + 5.0)
T_SHUT = CW("shut", S[3], S[3] + 0.6)
T_COOL = CW("cool", S[3] + 2.5, S[3] + 3.4)
T_RAIN = CW("rain", S[3] + 5.0, S[3] + 6.0)
T_LIKELY = CW("likely", S[4], S[4] + 2.4)
T_COLL = CW("collapse", S[5], S[5] + 0.5)
T_UNL = CW("unlikely", S[5] + 2.0, S[5] + 2.9)
T_CUT = CW("cutting", S[5] + 3.5, S[5] + 4.4)

WARMC = (255, 120, 70); COLD = (80, 140, 255); SEA = (12, 30, 70); SAFE = (110, 230, 140)
SX0, SX1, SY0, SY1 = 90, 990, 760, 1460          # ocean cross-section box: south (left) -> north (right)


def ocean_box(c, t, flow=1.0, a=1.0, labels=True):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(SX0, SY0, SX1, SY1), 30, 30); p = skia.Path(); p.addRRect(r)
    fill(c, p, SEA, 0.9 * a); stroke(c, p, DIM, 4, 0.7 * a, 0.3)
    loop = skia.Path()
    loop.moveTo(SX0 + 90, SY0 + 110); loop.lineTo(SX1 - 160, SY0 + 110)
    loop.quadTo(SX1 - 70, SY0 + 110, SX1 - 70, SY0 + 260); loop.lineTo(SX1 - 70, SY1 - 200)
    loop.quadTo(SX1 - 70, SY1 - 90, SX1 - 180, SY1 - 90); loop.lineTo(SX0 + 90, SY1 - 90)
    m = skia.PathMeasure(loop, False); Lp = m.getLength()
    ph = t * 120 * flow
    stroke(c, loop, WHITE, 3, 0.15 * a, 0.0)
    for i in range(int(Lp / 46)):                               # moving dashes coloured warm -> cold along the loop
        u = ((i * 46 + ph) % Lp)
        pos, tan = m.getPosTan(u)
        k = clamp((u - Lp * 0.38) / (Lp * 0.25))
        cc = tuple(int(lerp(WARMC[j], COLD[j], k)) for j in range(3))
        stroke(c, line((pos.x() - tan.x() * 12, pos.y() - tan.y() * 12), (pos.x() + tan.x() * 12, pos.y() + tan.y() * 12)), cc, 9, a, 0.8)
    if labels:
        text(c, "SOUTH", SX0 + 90, SY1 + 50, 38, DIM, a, wt_="ExtraBold")
        text(c, "NORTH", SX1 - 90, SY1 + 50, 38, DIM, a, wt_="ExtraBold")
    return loop


def sc_hook(c, t):
    stage(c, t, ground=False)
    sp = 1.0 - 0.6 * seg(t, T_SLOW - 0.2, T_SLOW + 0.8)
    ocean_box(c, t, sp)
    text(c, "HEAT GOES NORTH →", W / 2, SY0 + 200, 50, WARMC, seg(t, T_HEAT - 0.2, T_HEAT + 0.1))
    if t >= T_SLOW - 0.2:
        text(c, "SLOWING DOWN", W / 2, 1640, 70, RED, seg(t, T_SLOW - 0.2, T_SLOW + 0.1))
    cap(c, "THE ATLANTIC'S", t, -0.4, S[1] - 0.08, 300, 100, WHITE)
    cap(c, "GIANT CURRENT", t, -0.4, S[1] - 0.08, 428, 104, WARMC)


def sc_loop(c, t):
    stage(c, t, ground=False)
    ocean_box(c, t, 1.0)
    text(c, "WARM, NEAR THE SURFACE", W / 2, SY0 + 200, 44, WARMC, seg(t, T_WARM - 0.2, T_WARM + 0.1), wt_="ExtraBold")
    text(c, "SINKS", SX1 - 260, (SY0 + SY1) / 2, 50, WHITE, seg(t, T_SINK - 0.2, T_SINK + 0.1))
    text(c, "NEAR GREENLAND", SX1 - 280, (SY0 + SY1) / 2 + 60, 34, DIM, seg(t, T_SINK, T_SINK + 0.3), wt_="ExtraBold")
    text(c, "COLD, DEEP DOWN", W / 2 - 60, SY1 - 160, 44, COLD, seg(t, T_SOUTH - 0.2, T_SOUTH + 0.1), wt_="ExtraBold")
    cap(c, "THE AMOC", t, S[1], S[2] - 0.08, 330, 130, WHITE)


def therm(c, x, y, lv, colr, a=1.0, h=360):
    stroke(c, line((x, y), (x, y - h)), WHITE, 30, a, 0.3)
    fill(c, circle(x, y + 24, 34), colr, a)
    stroke(c, line((x, y), (x, y - h * clamp(lv))), colr, 16, a, 0.8)


def sun_icon(c, x, y, a):
    fill(c, circle(x, y, 34), GOLD, a)
    for i in range(8):
        an = i * math.pi / 4
        stroke(c, line((x + math.cos(an) * 48, y + math.sin(an) * 48), (x + math.cos(an) * 66, y + math.sin(an) * 66)), GOLD, 5, a, 0.5)


def flake(c, x, y, a, r=46):
    for i in range(3):
        an = i * math.pi / 3
        stroke(c, line((x - math.cos(an) * r, y - math.sin(an) * r), (x + math.cos(an) * r, y + math.sin(an) * r)), COLD, 6, a, 0.6)


def sc_milder(c, t):
    stage(c, t, ground=False)
    stroke(c, line((60, 900), (1020, 900)), DIM, 3, 0.6, 0.2, dash=[14, 12])
    text(c, "SAME LATITUDE", W / 2, 860, 36, DIM, 1.0, wt_="ExtraBold")
    a1 = seg(t, T_EUR - 0.2, T_EUR + 0.1); a2 = seg(t, T_CAN - 0.2, T_CAN + 0.1)
    therm(c, 300, 1500, 0.7, WARMC, a1); sun_icon(c, 300, 1020, a1)
    text(c, "NW EUROPE", 300, 1640, 54, WARMC, a1); text(c, "MILDER", 300, 1710, 40, WHITE, a1, wt_="ExtraBold")
    therm(c, 780, 1500, 0.3, COLD, a2); flake(c, 780, 1020, a2)
    text(c, "CANADA", 780, 1640, 54, COLD, a2); text(c, "COLDER", 780, 1710, 40, WHITE, a2, wt_="ExtraBold")
    cap(c, "A FREE HEATER", t, S[2], S[3] - 0.08, 330, 104, WHITE)


def sc_shut(c, t):
    stage(c, t, ground=False)
    stop = seg(t, T_SHUT - 0.1, T_SHUT + 0.6)
    c.save(); c.translate(W / 2, 600); c.scale(0.55, 0.55); c.translate(-W / 2, -SY0)
    ocean_box(c, t, 1 - stop, 1.0, False)
    c.restore()
    if stop > 0:
        stroke(c, line((W / 2 - 120, 560), (W / 2 + 120, 900)), RED, 12, stop, 0.9)
        stroke(c, line((W / 2 + 120, 560), (W / 2 - 120, 900)), RED, 12, stop, 0.9)
    lv = 0.7 - 0.35 * eout(seg(t, T_COOL - 0.3, T_COOL + 0.6))
    therm(c, 300, 1620, lv, COLD if lv < 0.5 else WARMC, 1.0, 420)
    text(c, "NW EUROPE", 300, 1760, 48, WHITE, 1.0, wt_="ExtraBold")
    text(c, "SEVERAL °C", 640, 1320, 64, COLD, seg(t, T_COOL - 0.2, T_COOL + 0.1))
    text(c, "COLDER", 640, 1400, 50, COLD, seg(t, T_COOL, T_COOL + 0.2))
    if t >= T_RAIN - 0.3:
        a = seg(t, T_RAIN - 0.3, T_RAIN)
        cl = N.cloud_path(800 + 60 * a, 1540, 0.55) if hasattr(N, "cloud_path") else circle(800, 1540, 60)
        fill(c, cl, DIM, 0.35 * a); stroke(c, cl, WHITE, 4, a, 0.4)
        text(c, "RAIN BELTS SHIFT", 760, 1720, 44, WHITE, a, wt_="ExtraBold")
    cap(c, "IF IT SHUT DOWN", t, S[3], S[4] - 0.08, 330, 100, RED)


def sc_ipcc(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1150, 300
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), 180, 180)
    stroke(c, p, DIM, 26, 0.6, 0.2)
    k = eout(seg(t, S[4] + 0.2, T_LIKELY + 0.3))
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), 180, 180 * 0.92 * k)
    stroke(c, q, GOLD, 26, 1.0, 0.8)
    ang = math.radians(180 + 180 * 0.92 * k)
    stroke(c, line((cx, cy), (cx + math.cos(ang) * r * 0.8, cy + math.sin(ang) * r * 0.8)), WHITE, 8, 1.0, 0.5)
    fill(c, circle(cx, cy, 16), WHITE, 1.0)
    text(c, "VERY LIKELY", cx, cy + 110, 80, GOLD, seg(t, T_LIKELY - 0.2, T_LIKELY + 0.1))
    text(c, "TO WEAKEN THIS CENTURY", cx, cy + 200, 46, WHITE, seg(t, T_LIKELY, T_LIKELY + 0.3), wt_="ExtraBold")
    text(c, "IPCC (UN CLIMATE PANEL)", cx, 700, 44, DIM, seg(t, S[4], S[4] + 0.3), wt_="ExtraBold")
    cap(c, "THE FORECAST", t, S[4], S[5] - 0.08, 330, 110, WHITE)


def sc_calm(c, t):
    stage(c, t, ground=False)
    c.save(); c.translate(W / 2, 640); c.scale(0.55, 0.55); c.translate(-W / 2, -SY0)
    ocean_box(c, t, 0.6, 1.0, False)
    c.restore()
    text(c, "SUDDEN COLLAPSE BEFORE 2100", W / 2, 1150, 50, WHITE, seg(t, T_COLL - 0.2, T_COLL + 0.1), wt_="ExtraBold")
    text(c, "UNLIKELY", W / 2, 1260, 110, SAFE, seg(t, T_UNL - 0.2, T_UNL + 0.1))
    if t >= T_CUT - 0.2:
        a = seg(t, T_CUT - 0.2, T_CUT + 0.1)
        stroke(c, line((140, 1440), (140, 1620)), SAFE, 10, a, 0.8)
        stroke(c, poly((90, 1570), (140, 1630), (190, 1570), close=False), SAFE, 10, a, 0.8)
        text(c, "LESS CO₂ = LOWER RISK", 640, 1540, 56, SAFE, a)
    cap(c, "NOT A SUDDEN STOP", t, S[5], S[6] - 0.02, 330, 96, SAFE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_loop), (S[2] - 0.04, sc_milder), (S[3] - 0.04, sc_shut),
          (S[4] - 0.04, sc_ipcc), (S[5] - 0.04, sc_calm)]


def cues():
    return sorted([(0.02, "open"), (T_SLOW, "no"), (S[1] - 0.04, "cut"), (T_SINK, "ding"), (S[2] - 0.04, "cut"),
                   (T_CAN, "ding2"), (S[3] - 0.04, "cut"), (T_SHUT, "drop"), (S[4] - 0.04, "cut"), (T_LIKELY, "ding"),
                   (S[5] - 0.04, "cut"), (T_UNL, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Am"), (S[4], S[5], "G"), (S[5], END + 1, "C")],
    riser=(T_COLL, T_UNL), hush=(T_SHUT - 0.05, T_SHUT + 0.6),
    sheet=[0.0, T_SLOW + 0.4, T_SINK + 0.4, T_SOUTH + 0.4, T_CAN + 0.4, T_COOL + 0.6, T_RAIN + 0.3, T_LIKELY + 0.4,
           T_UNL + 0.3, T_CUT + 0.5])
