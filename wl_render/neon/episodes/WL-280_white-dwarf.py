# -*- coding: utf-8 -*-
"""WL-280 "What If You Stood on a White Dwarf?" — Feb 26 2027, B slot. Neon kit episode.

Spine (kept distinct from the WL-162 neutron-star teaspoon: this is about standing/weight): Sun's mass in an Earth-sized ball -> surface gravity ~350,000 g -> 70 kg person weighs ~25,000 tonnes -> escape speed ~7,000 km/s -> our Sun becomes one -> the Sun's future, Earth-sized ember.
"""
SPEC = {
    "id": "WL-280", "slug": "white-dwarf",
    "title": "What If You Stood on a White Dwarf?",
    "lines": [
        "A white dwarf packs the mass of the Sun into a ball the size of Earth.",
        "Stand on one, and gravity pulls about three hundred and fifty thousand times harder than here.",
        "A seventy kilogram person would weigh about twenty-five thousand tonnes.",
        "To escape it, you would have to launch at nearly seven thousand kilometres per second.",
        "It's what is left when a star like our Sun runs out of fuel, and one day ours will become one.",
        "Our Sun's future: a glowing ember, the size of the planet you're standing on.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Sirius B: ~1.02 solar masses, radius ~5,800 km (~0.9 Earth radii) (Bond et al., ApJ 2017)",
        "Surface gravity log g ~8.57 (cgs) -> ~3.7x10^6 m/s^2 ~ 3.5-3.8x10^5 g",
        "70 kg x 3.5x10^5 ~ 2.5x10^7 kg-weight ~ 25,000 tonnes",
        "Escape velocity sqrt(2GM/R) ~ 6,800 km/s; the Sun will end as a white dwarf in ~5-7 billion years; held up by electron degeneracy pressure",
    ],
    "next_tease": "WHY DID WE LOSE THE ORIGINAL METER BAR?",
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


T_EARTH = CW("earth", S[0], S[0] + 3.4)
T_HARD = CW("harder", S[1], S[1] + 3.6)
T_TON = CW("ton", S[2], S[2] + 3.4)
T_ESC = CW("kilomet", S[3], S[3] + 3.0)
T_FUEL = CW("star", S[4], S[4] + 1.4)
T_EMBER = CW("ember", S[5], S[5] + 2.0)

WD = (225, 235, 255)
SUNC = (255, 198, 58)
EARTHC = (70, 120, 200)


def wdwarf(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2.4, WD, 0.35 * a)
    fill(c, circle(x, y, r), WD, a)


def earth(c, x, y, r, a=1.0):
    fill(c, circle(x, y, r), EARTHC, a); stroke(c, circle(x, y, r), (130, 180, 245), 3, a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.5, T_EARTH - 0.6)
    r = 330 * (1 - k) + 70 * k
    col_ = tuple(int(SUNC[i] * (1 - k) + WD[i] * k) for i in range(3))
    glow_blob(c, 380, 960, r * 1.6, col_, 0.25)
    fill(c, circle(380, 960, r), col_, 1.0)
    text(c, "THE SUN'S MASS", 380, 960 - r - 60, 40, col_, seg(t, 0.1, 0.4), wt_="Black")
    if t >= T_EARTH - 0.9:
        a = seg(t, T_EARTH - 0.9, T_EARTH - 0.5)
        earth(c, 760, 960, 74, a)
        text(c, "EARTH", 760, 1080, 38, (130, 180, 245), a, wt_="Black")
        text(c, "SAME SIZE", W / 2, 1300, 60, WHITE, seg(t, T_EARTH - 0.4, T_EARTH - 0.1), wt_="Black")
        text(c, "HELD UP BY ELECTRON DEGENERACY PRESSURE", W / 2, 1370, 30, DIM, seg(t, T_EARTH - 0.2, T_EARTH + 0.1), wt_="ExtraBold")
    cap(c, "A WHITE DWARF", t, 0.1, S[1] - 0.08, 300, 70, WHITE)


def sc_grav(c, t):
    stage(c, t, ground=False)
    wdwarf(c, W / 2, 1500, 260, 1.0)
    for i, x in enumerate((300, 540, 780)):
        ph = ((t - S[1]) * 1.5 + i * 0.3) % 1.0
        y0 = 700 + ph * 300
        stroke(c, line((x, y0), (x, y0 + 120)), WHITE, 8, 1 - ph, 0.6)
        stroke(c, poly((x - 26, y0 + 90), (x, y0 + 125), (x + 26, y0 + 90), close=False), WHITE, 8, 1 - ph, 0.6)
    if t >= T_HARD - 1.0:
        text(c, "350,000 × EARTH'S PULL", W / 2, 600, 60, GOLD, seg(t, T_HARD - 1.0, T_HARD - 0.6), wt_="Black")
        text(c, "≈ 3.5 × 10⁵ g", W / 2, 680, 44, WHITE, seg(t, T_HARD - 0.6, T_HARD - 0.2), wt_="Black")
    cap(c, "GRAVITY, TURNED UP", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_weight(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2] + 0.1, S[2] + 0.4)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(300, 1180, 780, 1300), 20, 20)
    fill(c, p, (40, 50, 90), a); stroke(c, p, WHITE, 4, a, 0.4)
    fill(c, circle(W / 2, 960, 42), WHITE, a)
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 45, 1010, W / 2 + 45, 1180), 30, 30); fill(c, q, WHITE, 0.9 * a)
    text(c, "70 kg PERSON", W / 2, 860, 42, WHITE, a, wt_="Black")
    if t >= T_TON - 0.6:
        text(c, "≈ 25,000 TONNES", W / 2, 1420, 70, RED, seg(t, T_TON - 0.6, T_TON - 0.2),
             0.8 + 0.2 * back(seg(t, T_TON - 0.6, T_TON - 0.1)), wt_="Black")
    cap(c, "YOUR WEIGHT THERE", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_escape(c, t):
    stage(c, t, ground=False)
    wdwarf(c, W / 2, 1550, 240, 1.0)
    k = seg(t, S[3] + 0.3, T_ESC + 0.5)
    y = 1250 - 700 * eout(k)
    stroke(c, line((W / 2, y + 160), (W / 2, y)), GOLD, 10, 1.0, 0.8)
    stroke(c, poly((W / 2 - 30, y + 40), (W / 2, y), (W / 2 + 30, y + 40), close=False), GOLD, 10, 1.0, 0.8)
    if t >= T_ESC - 0.5:
        text(c, "ESCAPE: ≈ 7,000 km/s", 300 if False else W / 2, 1060, 52, GOLD, seg(t, T_ESC - 0.5, T_ESC - 0.1), wt_="Black")
        text(c, "EARTH: 11 km/s", W / 2, 1130, 40, CYAN, seg(t, T_ESC, T_ESC + 0.3), wt_="Black")
    cap(c, "ALMOST NO WAY OUT", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_future(c, t):
    stage(c, t, ground=False)
    items = [(200, 140, SUNC, "SUN TODAY"), (540, 230, (255, 120, 80), "RED GIANT"), (880, 40, WD, "WHITE DWARF")]
    for i, (x, r, colr, lab) in enumerate(items):
        a = seg(t, S[4] + 0.2 + i * 0.6, S[4] + 0.5 + i * 0.6)
        rr = r * 0.55 if i else r * 0.7
        glow_blob(c, x, 980, rr * 1.6, colr, 0.25 * a)
        fill(c, circle(x, 980, rr), colr, a)
        text(c, lab, x, 1180, 36, colr, a, wt_="Black")
    if t >= T_FUEL:
        text(c, "IN ~5 BILLION YEARS", W / 2, 700, 48, WHITE, seg(t, T_FUEL, T_FUEL + 0.3), wt_="Black")
    cap(c, "OUR SUN'S FATE", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_ember(c, t):
    stage(c, t, ground=False)
    wdwarf(c, 380, 980, 90, seg(t, S[5], S[5] + 0.3))
    earth(c, 720, 980, 94, seg(t, S[5] + 0.2, S[5] + 0.5))
    if t >= T_EMBER:
        text(c, "A GLOWING EMBER", W / 2, 700, 60, GOLD, seg(t, T_EMBER, T_EMBER + 0.3), wt_="Black")
        text(c, "THE SIZE OF EARTH", W / 2, 1240, 52, WHITE, seg(t, T_EMBER + 0.3, T_EMBER + 0.6), wt_="Black")
    cap(c, "THE SUN, ONE DAY", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_grav), (S[2] - 0.04, sc_weight), (S[3] - 0.04, sc_escape),
          (S[4] - 0.04, sc_future), (S[5] - 0.04, sc_ember)]


def cues():
    c = [(0.02, "open"), (T_EARTH, "ding"), (S[1] - 0.04, "cut"), (T_HARD, "land"), (S[2] - 0.04, "cut"),
         (T_TON, "land"), (S[3] - 0.04, "cut"), (T_ESC, "whoosh"), (S[4] - 0.04, "cut"), (T_FUEL, "ding"),
         (S[5] - 0.04, "cut"), (T_EMBER, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(T_ESC - 0.6, T_ESC), hush=(T_EMBER - 0.1, T_EMBER + 0.5),
    sheet=[0.8, T_EARTH + 1.0, T_HARD + 0.3, T_TON + 0.4, T_ESC + 0.6, T_FUEL + 1.0, T_EMBER + 0.7])
