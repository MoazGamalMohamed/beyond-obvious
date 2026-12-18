# -*- coding: utf-8 -*-
"""WL-278 "What If Hail Grew as Big as a Volleyball?" — Feb 25 2027, B slot. Neon kit episode.

Spine: record hailstone nearly volleyball-sized -> Vivian SD 2010, 20 cm, ~0.9 kg -> updrafts toss it up repeatedly -> each trip adds a layer (accretion) -> holding it needs updrafts > 160 km/h -> it lands at highway speed.
"""
SPEC = {
    "id": "WL-278", "slug": "giant-hail",
    "title": "What If Hail Grew as Big as a Volleyball?",
    "lines": [
        "The biggest hailstone ever measured was nearly the size of a volleyball.",
        "It fell in South Dakota in 2010: twenty centimetres wide, and almost a kilogram.",
        "Hail grows inside a storm, tossed up again and again by roaring updrafts.",
        "Each trip up freezes on a new layer of ice, like the rings of an onion.",
        "To hold up a stone that big, the wind inside must blow upward at over a hundred and sixty kilometres an hour.",
        "When it finally falls, it slams into the ground at highway speed.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "US record hailstone, Vivian SD, 23 Jul 2010: 8.0 in (20.3 cm) diameter, 1.94 lb (0.88 kg) (NOAA/NWS)",
        "Hail grows by accretion of supercooled water while carried up and down by updrafts; layered like onion rings",
        "Very large hail requires updrafts in excess of ~100 mph (160 km/h) (NOAA NSSL)",
        "Large hailstones can fall faster than 100 mph (160 km/h)",
    ],
    "next_tease": "HOW DO YOU BUILD A CAPITAL FROM NOTHING?",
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


T_VOL = CW("volleyball", S[0], S[0] + 3.2)
T_DAK = CW("dakota", S[1], S[1] + 1.2)
T_UPD = CW("updrafts", S[2], S[2] + 3.0)
T_ONION = CW("onion", S[3], S[3] + 3.0)
T_UPW = CW("upward", S[4], S[4] + 3.2)
T_HWY = CW("highway", S[5], S[5] + 2.2)

ICE = (225, 240, 255)
STORM = (90, 100, 140)


def hailstone(c, x, y, r, a=1.0, rings=0):
    pts = []
    for i in range(24):
        ang = i * math.pi / 12
        rr = r * (1.0 + 0.08 * math.sin(i * 2.7) + 0.05 * math.cos(i * 5.3))
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    p = poly(*pts)
    fill(c, p, ICE, 0.85 * a); stroke(c, p, WHITE, 3, a, 0.5)
    for k in range(rings):
        stroke(c, circle(x, y, r * (0.85 - k * 0.15)), (70, 110, 180), 7, a, 0.2)


def volleyball(c, x, y, r, a=1.0):
    stroke(c, circle(x, y, r), GOLD, 5, a, 0.5, dash=[14, 10])
    for d in (-0.45, 0.0, 0.45):
        p = skia.Path(); p.moveTo(x - r * 0.95, y + d * r)
        p.quadTo(x, y + d * r - r * 0.35, x + r * 0.95, y + d * r)
        stroke(c, p, GOLD, 3, a * 0.7, 0.2)


def thundercloud(c, x, y, s, a=1.0):
    p = poly((x - s * 1.1, y + s * 0.4), (x - s * 0.9, y - s * 0.1), (x - s * 0.5, y - s * 0.6), (x - s * 0.9, y - s * 0.95),
             (x + s * 1.0, y - s * 0.95), (x + s * 0.55, y - s * 0.6), (x + s * 0.9, y - s * 0.1), (x + s * 1.1, y + s * 0.4))
    fill(c, p, STORM, 0.45 * a); stroke(c, p, (150, 160, 200), 4, a, 0.4)


def up_arrow(c, x, y0, y1, color, w=10, a=1.0):
    stroke(c, line((x, y0), (x, y1)), color, w, a, 0.6)
    stroke(c, poly((x - 30, y1 + 40), (x, y1), (x + 30, y1 + 40), close=False), color, w, a, 0.6)


def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.1, 0.5)
    hailstone(c, 330, 980, 170, a)
    text(c, "RECORD HAILSTONE", 330, 1220, 38, ICE, a, wt_="Black")
    if t >= T_VOL - 0.3:
        a2 = seg(t, T_VOL - 0.3, T_VOL + 0.1)
        volleyball(c, 770, 980, 180, a2)
        text(c, "VOLLEYBALL", 770, 1220, 38, GOLD, a2, wt_="Black")
    cap(c, "HAIL THE SIZE OF A BALL", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_record(c, t):
    stage(c, t, ground=False)
    hailstone(c, W / 2, 960, 260, 1.0)
    dim_arrow(c, W / 2 - 260, W / 2 + 260, 1300, "20 cm WIDE · 0.88 kg", GOLD, seg(t, S[1] + 0.8, S[1] + 1.5), px=46)
    if t >= T_DAK - 0.3:
        text(c, "VIVIAN, SOUTH DAKOTA · 2010", W / 2, 600, 40, WHITE, seg(t, T_DAK - 0.3, T_DAK + 0.1), wt_="Black")
    cap(c, "THE RECORD", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_storm(c, t):
    stage(c, t, ground=False)
    thundercloud(c, W / 2, 1050, 420, seg(t, S[2], S[2] + 0.4))
    for x in (380, 540, 700):
        up_arrow(c, x, 1300, 1050 - 120 * ((t * 1.5 + x / 300) % 1.0), CYAN, 7, 0.7 * seg(t, T_UPD - 0.4, T_UPD))
    ph = (t - S[2]) * 1.4
    hailstone(c, W / 2 + 150 * math.sin(ph), 950 + 220 * math.cos(ph * 0.5), 26, 1.0)
    if t >= T_UPD:
        text(c, "UPDRAFTS TOSS IT UP AGAIN", W / 2, 1450, 44, CYAN, seg(t, T_UPD, T_UPD + 0.3), wt_="Black")
    cap(c, "BORN INSIDE THE STORM", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_onion(c, t):
    stage(c, t, ground=False)
    n = int(1 + 5 * seg(t, S[3] + 0.2, T_ONION + 0.2))
    hailstone(c, W / 2, 980, 280, 1.0, n)
    if t >= T_ONION:
        text(c, "LAYER BY LAYER, LIKE AN ONION", W / 2, 1380, 44, GOLD, seg(t, T_ONION, T_ONION + 0.3), wt_="Black")
    cap(c, "EACH TRIP ADDS ICE", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_updraft(c, t):
    stage(c, t, ground=False)
    up_arrow(c, 230, 1500, 760, CYAN, 26, seg(t, S[4] + 0.1, S[4] + 0.5))
    hailstone(c, 230, 680 + 10 * math.sin(t * 5), 90, 1.0)
    if t >= T_UPW - 0.2:
        text(c, "> 160 km/h", 660, 1050, 100, GOLD, seg(t, T_UPW - 0.2, T_UPW + 0.2),
             0.8 + 0.2 * back(seg(t, T_UPW - 0.2, T_UPW + 0.25)), wt_="Black")
        text(c, "UPWARD WIND TO HOLD IT", 660, 1160, 40, WHITE, seg(t, T_UPW + 0.2, T_UPW + 0.5), wt_="ExtraBold")
    cap(c, "A HURRICANE, POINTING UP", t, S[4], S[5] - 0.08, 300, 58, WHITE)


def sc_fall(c, t):
    stage(c, t, ground=True)
    k = seg(t, S[5] + 0.2, T_HWY + 0.2)
    y = 500 + (G - 120 - 500) * ein(k)
    for i in range(6):
        stroke(c, line((W / 2 - 50 + i * 20, y - 260), (W / 2 - 50 + i * 20, y - 120)), ICE, 3, 0.5 * (1 - k * 0.3), 0.3)
    hailstone(c, W / 2, y, 70, 1.0)
    if t >= T_HWY:
        sparks(c, W / 2, G - 60, t, T_HWY + 0.2, n=14, color=ICE, spread=260, seed=9)
        text(c, "≈ HIGHWAY SPEED", W / 2, 700, 64, RED, seg(t, T_HWY, T_HWY + 0.3), wt_="Black")
    cap(c, "THEN IT FALLS", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_record), (S[2] - 0.04, sc_storm), (S[3] - 0.04, sc_onion),
          (S[4] - 0.04, sc_updraft), (S[5] - 0.04, sc_fall)]


def cues():
    c = [(0.02, "open"), (T_VOL, "ding"), (S[1] - 0.04, "cut"), (T_DAK, "land"), (S[2] - 0.04, "cut"),
         (T_UPD, "whoosh"), (S[3] - 0.04, "cut"), (T_ONION, "ding"), (S[4] - 0.04, "cut"), (T_UPW, "land"),
         (S[5] - 0.04, "cut"), (T_HWY + 0.2, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "Dm"), (S[3], S[4], "F"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_UPW - 0.6, T_UPW), hush=None,
    sheet=[0.8, T_VOL + 0.5, T_DAK + 1.0, T_UPD + 0.6, T_ONION + 0.5, T_UPW + 0.6, T_HWY + 0.5])
