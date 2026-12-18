# -*- coding: utf-8 -*-
"""WL-272 "What If the Sun Were a Grain of Sand?" — Feb 22 2027, B slot. Neon kit episode.

Spine: Sun = 1 mm grain -> nearest star ~29 km away -> Earth a dust speck ~11 cm away -> Neptune ~3 m -> then nothing for 30 km -> Proxima Centauri -> space is almost perfectly empty. Scale 1 mm : 1.39x10^6 km = 7.2x10^-13.
"""
SPEC = {
    "id": "WL-272", "slug": "sun-sand-grain",
    "title": "What If the Sun Were a Grain of Sand?",
    "lines": [
        "If the Sun were a grain of sand, the nearest star would be thirty kilometres away.",
        "Shrink everything to match, and Earth is a speck of dust ten centimetres from it.",
        "Neptune, the farthest planet, circles just three metres out.",
        "Then nothing. No grains, no dust, for thirty kilometres.",
        "Only then do you reach the next grain, Proxima Centauri.",
        "Space isn't crowded with stars. It is almost perfectly empty.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Sun diameter 1.39x10^6 km -> 1 mm grain gives scale 7.2x10^-13",
        "Earth-Sun 1 AU = 1.496x10^8 km -> 10.8 cm; Earth (12,742 km) -> 0.009 mm speck",
        "Neptune ~30 AU -> ~3.2 m",
        "Proxima Centauri 4.24 ly = 4.0x10^13 km -> ~29 km (NASA)",
    ],
    "next_tease": "WHY CAN'T HUMANS RUN ON WATER?",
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


T_STAR = CW("star", S[0], S[0] + 2.4)
T_SPECK = CW("speck", S[1], S[1] + 2.4)
T_NEP = CW("neptune", S[2], S[2] + 0.4)
T_NOTH = CW("nothing", S[3], S[3] + 0.4)
T_PROX = CW("proxima", S[4], S[4] + 1.8)
T_EMPTY = CW("empty", S[5], S[5] + 2.2)

SAND = (255, 206, 110)
EARTHC = (90, 150, 230)


def grain(c, x, y, r, a=1.0, color=SAND):
    glow_blob(c, x, y, r * 3.0, color, 0.28 * a)
    p = poly(*[(x + math.cos(i * math.pi / 4 + 0.3) * r * (1.0 if i % 2 else 0.82),
                y + math.sin(i * math.pi / 4 + 0.3) * r * (0.9 if i % 2 else 1.0)) for i in range(8)])
    fill(c, p, color, a); stroke(c, p, color, 2, a, 0.5)


def sc_hook(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, 0.1, 0.5)
    grain(c, 170, 960, 22, a1)
    text(c, "THE SUN", 170, 880, 40, SAND, a1, wt_="Black")
    text(c, "= 1 GRAIN OF SAND", 260, 1040, 32, WHITE, a1, wt_="ExtraBold")
    if t >= T_STAR - 0.3:
        k = seg(t, T_STAR - 0.3, T_STAR + 0.6)
        stroke(c, line((220, 960), (220 + 760 * eout(k), 960)), WHITE, 4, 0.8, 0.4, dash=[16, 14])
        text(c, "NEAREST STAR →", 790, 880, 40, CYAN, seg(t, T_STAR, T_STAR + 0.4), wt_="Black")
        text(c, "30 km AWAY", 790, 1040, 52, GOLD, seg(t, T_STAR + 0.2, T_STAR + 0.6), wt_="Black")
    cap(c, "SHRINK THE SUN TO A GRAIN", t, 0.1, S[1] - 0.08, 300, 56, WHITE)


def sc_earth(c, t):
    stage(c, t, ground=False)
    grain(c, 200, 980, 60, seg(t, S[1], S[1] + 0.3))
    text(c, "SUN (1 mm)", 200, 1110, 36, SAND, seg(t, S[1], S[1] + 0.3), wt_="Black")
    dim_arrow(c, 270, 880, 860, "10 cm", CYAN, seg(t, S[1] + 0.3, S[1] + 1.0), px=48)
    if t >= T_SPECK - 0.2:
        a = seg(t, T_SPECK - 0.2, T_SPECK + 0.2)
        c.drawCircle(880, 980, 3, skia.Paint(AntiAlias=True, Color=col(EARTHC, a)))
        stroke(c, circle(880, 980, 46 + 8 * math.sin(t * 6)), EARTHC, 3, a, 0.5)
        text(c, "EARTH", 880, 1090, 40, EARTHC, a, wt_="Black")
        text(c, "A DUST SPECK, 0.01 mm", 700, 1160, 32, WHITE, seg(t, T_SPECK + 0.2, T_SPECK + 0.6), wt_="ExtraBold")
    cap(c, "EARTH: A SPECK OF DUST", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_nep(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 960
    grain(c, cx, cy, 10, 1.0)
    for i, r in enumerate((40, 70, 110, 160, 260, 330, 380, 420)):
        a = seg(t, S[2] + 0.1 + i * 0.08, S[2] + 0.4 + i * 0.08)
        stroke(c, circle(cx, cy, r), CYAN if i == 7 else DIM, 4 if i == 7 else 2, a * (1.0 if i == 7 else 0.6), 0.3)
    if t >= T_NEP:
        a = seg(t, T_NEP, T_NEP + 0.4)
        c.drawCircle(cx + 420 * 0.707, cy - 420 * 0.707, 9, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))
        text(c, "NEPTUNE: 3 m OUT", W / 2, 1460, 50, CYAN, a, wt_="Black")
    cap(c, "THE WHOLE SOLAR SYSTEM", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_void(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_NOTH, S[4] - 0.1)
    km = int(round(30 * eout(k)))
    text(c, "%d km" % km, W / 2, 960, 140, WHITE, seg(t, S[3], S[3] + 0.3), wt_="Black")
    text(c, "OF NOTHING AT ALL", W / 2, 1110, 44, DIM, seg(t, T_NOTH, T_NOTH + 0.4), wt_="Black")
    cap(c, "THEN... NOTHING", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_prox(c, t):
    stage(c, t, ground=False)
    grain(c, 150, 1000, 18, 1.0, SAND)
    text(c, "SUN", 150, 930, 36, SAND, 1.0, wt_="Black")
    dim_arrow(c, 190, 890, 1110, "≈ 30 km", GOLD, seg(t, S[4] + 0.1, S[4] + 0.8), px=48)
    if t >= T_PROX - 0.2:
        a = seg(t, T_PROX - 0.2, T_PROX + 0.3)
        grain(c, 930, 1000, 15, a, (255, 150, 120))
        text(c, "PROXIMA CENTAURI", 760, 900, 40, (255, 150, 120), a, wt_="Black")
    cap(c, "THE NEXT GRAIN", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    for i, (x, y) in enumerate(((180, 700), (900, 820), (420, 1250), (760, 1500), (260, 1560))):
        grain(c, x, y, 9, seg(t, S[5] + 0.1 + i * 0.1, S[5] + 0.4 + i * 0.1))
    if t >= T_EMPTY:
        text(c, "SPACE IS", W / 2, 960, 60, WHITE, seg(t, T_EMPTY, T_EMPTY + 0.3), wt_="Black")
        text(c, "ALMOST EMPTY", W / 2, 1050, 80, GOLD, seg(t, T_EMPTY, T_EMPTY + 0.35),
             0.8 + 0.2 * back(seg(t, T_EMPTY, T_EMPTY + 0.4)), wt_="Black")
    cap(c, "GRAINS, KILOMETRES APART", t, S[5], S[6] - 0.02, 300, 56, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_earth), (S[2] - 0.04, sc_nep), (S[3] - 0.04, sc_void),
          (S[4] - 0.04, sc_prox), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_STAR, "ding"), (S[1] - 0.04, "cut"), (T_SPECK, "ding"), (S[2] - 0.04, "cut"),
         (T_NEP, "whoosh"), (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_PROX, "land"),
         (S[5] - 0.04, "cut"), (T_EMPTY, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_PROX - 0.6, T_PROX), hush=(T_EMPTY - 0.1, T_EMPTY + 0.5),
    sheet=[0.6, T_STAR + 0.7, T_SPECK + 0.7, T_NEP + 0.5, S[4] - 0.3, T_PROX + 0.5, T_EMPTY + 0.5])
