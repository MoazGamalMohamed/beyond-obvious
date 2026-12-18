# -*- coding: utf-8 -*-
"""WL-276 "What If the Oceans Were Fresh Water?" — Feb 24 2027, B slot. Neon kit episode.

Spine: fresh oceans -> most sea life can't survive (osmosis) -> salty cold water sinking near Greenland drives the ocean conveyor (thermohaline circulation, AMOC) -> no salt, sinking weakens, conveyor stalls -> Europe could cool by several degrees -> salt runs the weather.
"""
SPEC = {
    "id": "WL-276", "slug": "fresh-oceans",
    "title": "What If the Oceans Were Fresh Water?",
    "lines": [
        "Make every ocean fresh water, and most sea life couldn't survive it.",
        "Their bodies are tuned to salt, so fresh water floods into their cells.",
        "Then the climate breaks. Near Greenland, cold salty water sinks, driving a giant ocean conveyor.",
        "Take away the salt, and that sinking weakens until the conveyor stalls.",
        "Europe, kept mild by that current, could cool by several degrees.",
        "The salt in the sea is quietly running the weather.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Marine organisms are osmotically adapted to ~35 g/L salinity; fresh water causes osmotic shock (osmosis)",
        "Thermohaline circulation: dense cold, salty water sinks in the North Atlantic, driving the AMOC (NOAA)",
        "Freshwater-hosing model studies: AMOC weakens/collapses when surface water freshens",
        "AMOC collapse cools NW Europe by several degrees (e.g. van Westen et al., Sci. Adv. 2024)",
    ],
    "next_tease": "HOW DID A LAKE SUFFOCATE A VILLAGE?",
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


T_SURV = CW("survive", S[0], S[0] + 3.0)
T_FLOOD = CW("floods", S[1], S[1] + 2.2)
T_SINK = CW("sinks", S[2], S[2] + 3.4)
T_STALL = CW("stalls", S[3], S[3] + 3.0)
T_EUR = CW("europe", S[4], S[4] + 0.2)
T_WEATH = CW("weather", S[5], S[5] + 2.4)

SEA = (40, 140, 200)
WARM = (255, 150, 70)
COLD = (90, 170, 255)
FISH = (255, 190, 90)


def fish(c, x, y, s, a=1.0, color=FISH, dead=0.0):
    pts = [(1.0, 0.0), (0.7, -0.38), (0.1, -0.5), (-0.5, -0.32), (-0.8, -0.05), (-1.25, -0.45), (-1.15, 0.0),
           (-1.25, 0.45), (-0.8, 0.05), (-0.5, 0.32), (0.1, 0.5), (0.7, 0.38)]
    p = poly(*[(x + u * s, y + v * s) for u, v in pts])
    colr = tuple(int(color[i] * (1 - dead) + DIM[i] * dead) for i in range(3))
    fill(c, p, colr, 0.9 * a); stroke(c, p, colr, 2, a, 0.4)
    ex, ey = x + 0.6 * s, y - 0.12 * s
    if dead > 0.5:
        stroke(c, line((ex - 12, ey - 12), (ex + 12, ey + 12)), BG1, 5, a, 0.0)
        stroke(c, line((ex - 12, ey + 12), (ex + 12, ey - 12)), BG1, 5, a, 0.0)
    else:
        c.drawCircle(ex, ey, s * 0.07, skia.Paint(AntiAlias=True, Color=col(BG1, a)))


def arrow(c, p0, p1, color, w=8, a=1.0):
    stroke(c, line(p0, p1), color, w, a, 0.6)
    ang = math.atan2(p1[1] - p0[1], p1[0] - p0[0])
    for d in (2.6, -2.6):
        stroke(c, line(p1, (p1[0] + 34 * math.cos(ang + d), p1[1] + 34 * math.sin(ang + d))), color, w, a, 0.6)


def conveyor(c, t, a=1.0, flow=1.0, broken=0.0):
    # Atlantic loop: warm surface north (top), sinks at Greenland (right top), cold deep south (bottom)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(160, 700, 920, 1300), 60, 60)
    fill(c, p, SEA, 0.12 * a)
    text(c, "GREENLAND", 830, 650, 34, WHITE, a, wt_="Black")
    text(c, "EQUATOR", 230, 1350, 30, DIM, a, wt_="ExtraBold")
    arrow(c, (240, 800), (800, 800), WARM, 10, a * flow)
    text(c, "WARM SURFACE WATER", 520, 745, 36, WARM, a * flow, wt_="Black")
    arrow(c, (850, 840), (850, 1150), COLD, 10, a * flow * (1 - broken))
    arrow(c, (800, 1200), (240, 1200), COLD, 10, a * flow)
    text(c, "COLD DEEP WATER", 520, 1260, 36, COLD, a * flow, wt_="Black")
    k = (t * 0.5) % 1.0
    if flow > 0.3:
        c.drawCircle(240 + 560 * k, 800, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a * flow)))
        c.drawCircle(800 - 560 * k, 1200, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a * flow)))


def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.1, 0.5)
    d = seg(t, T_SURV - 0.3, T_SURV + 0.5)
    for i, (x, y, s) in enumerate(((380, 900, 110), (700, 1080, 90), (430, 1230, 70))):
        fish(c, x + 20 * math.sin(t * 1.5 + i) * (1 - d), y + 30 * d, s, a, FISH, d)
    text(c, "SALT", 820, 780, 44, CYAN, a * (1 - d), wt_="Black")
    if t >= T_SURV:
        text(c, "FRESH WATER", W / 2, 1420, 56, RED, seg(t, T_SURV, T_SURV + 0.3), wt_="Black")
    cap(c, "MAKE THE OCEANS FRESH", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_osmo(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_FLOOD - 0.4, T_FLOOD + 1.2)
    r = 190 + 80 * k
    fill(c, circle(W / 2, 980, r), FISH, 0.15); stroke(c, circle(W / 2, 980, r), FISH, 6, 1.0, 0.6)
    text(c, "SEA-ANIMAL CELL", W / 2, 980, 40, FISH, seg(t, S[1], S[1] + 0.3), wt_="Black")
    if t >= T_FLOOD - 0.4:
        for i in range(8):
            ang = i * math.pi / 4
            r0, r1 = r + 170, r + 40
            arrow(c, (W / 2 + math.cos(ang) * r0, 980 + math.sin(ang) * r0),
                  (W / 2 + math.cos(ang) * r1, 980 + math.sin(ang) * r1), CYAN, 6, seg(t, T_FLOOD - 0.4, T_FLOOD))
        text(c, "OSMOSIS: WATER RUSHES IN", W / 2, 1520, 46, CYAN, seg(t, T_FLOOD, T_FLOOD + 0.3), wt_="Black")
    cap(c, "BUILT FOR SALT", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_conv(c, t):
    stage(c, t, ground=False)
    conveyor(c, t, seg(t, S[2] + 0.1, S[2] + 0.5), 1.0)
    if t >= T_SINK:
        text(c, "SALTY + COLD = SINKS", 540, 1000, 42, GOLD, seg(t, T_SINK, T_SINK + 0.3), wt_="Black")
    cap(c, "THE OCEAN CONVEYOR", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_stall(c, t):
    stage(c, t, ground=False)
    f = 1.0 - 0.7 * seg(t, S[3] + 0.3, T_STALL + 0.3)
    conveyor(c, t, 1.0, f, seg(t, S[3] + 0.3, T_STALL))
    if t >= T_STALL - 0.2:
        text(c, "NO SALT: NO SINKING", 540, 1000, 42, RED, seg(t, T_STALL - 0.2, T_STALL + 0.2), wt_="Black")
        text(c, "CONVEYOR STALLS", W / 2, 1480, 56, RED, seg(t, T_STALL, T_STALL + 0.3), wt_="Black")
    cap(c, "THERMOHALINE CIRCULATION", t, S[3], S[4] - 0.08, 300, 56, WHITE)


def sc_europe(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[4] + 0.1, S[4] + 0.4)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 50, 650, W / 2 + 50, 1250), 50, 50)
    stroke(c, p, WHITE, 6, a, 0.4)
    c.drawCircle(W / 2, 1300, 95, skia.Paint(AntiAlias=True, Color=col(COLD, a)))
    lvl = 0.75 - 0.45 * seg(t, T_EUR, T_EUR + 1.6)
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 28, 1250 - 560 * lvl, W / 2 + 28, 1260), 28, 28)
    fill(c, q, COLD, a)
    if t >= T_EUR:
        text(c, "EUROPE", 820, 820, 50, WHITE, seg(t, T_EUR, T_EUR + 0.3), wt_="Black")
        text(c, "SEVERAL °C", 820, 900, 46, COLD, seg(t, T_EUR + 0.3, T_EUR + 0.6), wt_="Black")
        text(c, "COLDER", 820, 960, 46, COLD, seg(t, T_EUR + 0.3, T_EUR + 0.6), wt_="Black")
    cap(c, "A COLDER EUROPE", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    cube(c, W / 2 - 90, 1060, 170, t, seg(t, S[5], S[5] + 0.4), color=WHITE, w=6)
    if t >= T_WEATH - 0.4:
        text(c, "SALT RUNS", W / 2, 1320, 60, WHITE, seg(t, T_WEATH - 0.4, T_WEATH - 0.1), wt_="Black")
        text(c, "THE WEATHER", W / 2, 1410, 72, GOLD, seg(t, T_WEATH, T_WEATH + 0.3),
             0.8 + 0.2 * back(seg(t, T_WEATH, T_WEATH + 0.35)), wt_="Black")
    cap(c, "ONE PINCH, WHOLE PLANET", t, S[5], S[6] - 0.02, 300, 58, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_osmo), (S[2] - 0.04, sc_conv), (S[3] - 0.04, sc_stall),
          (S[4] - 0.04, sc_europe), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SURV, "land"), (S[1] - 0.04, "cut"), (T_FLOOD, "whoosh"), (S[2] - 0.04, "cut"),
         (T_SINK, "ding"), (S[3] - 0.04, "cut"), (T_STALL, "land"), (S[4] - 0.04, "cut"), (T_EUR, "ding"),
         (S[5] - 0.04, "cut"), (T_WEATH, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_STALL - 0.6, T_STALL), hush=(T_WEATH - 0.1, T_WEATH + 0.5),
    sheet=[0.8, T_SURV + 0.6, T_FLOOD + 0.6, T_SINK + 0.6, T_STALL + 0.6, T_EUR + 1.0, T_WEATH + 0.5])
