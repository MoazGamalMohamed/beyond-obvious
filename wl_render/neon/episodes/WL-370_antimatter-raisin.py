# -*- coding: utf-8 -*-
"""WL-370 "What If a Raisin of Antimatter Touched Earth?" -- Apr 12 2027, B slot. Neon kit episode (fear beat,
calm end).

Spine: hook (one raisin-sized gram of antimatter touching Earth = about three Hiroshima bombs) -> matter + antimatter
both vanish into energy -> E = mc^2: 2 g -> 1.8 x 10^14 J -> ~43 kilotonnes of TNT -> calm: CERN has made less than ten
billionths of a gram (<10 ng), ever -> all of it would light one bulb for a few minutes (CERN).
"""
SPEC = {
    "id": "WL-370", "slug": "antimatter-raisin",
    "title": "What If a Raisin of Antimatter Touched Earth? 💣",
    "lines": ["One raisin-sized gram of antimatter touching Earth would blast like about three Hiroshima bombs.",
              "When antimatter meets normal matter, both vanish completely, turning into pure energy.",
              "E equals m c squared. Two grams gone release about one hundred and eighty trillion joules.",
              "That's about forty-three thousand tonnes of TNT.",
              "But in all its history, CERN has made less than ten billionths of a gram.",
              "All of it together would light a single light bulb for just a few minutes.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.07,
    "sources": ["E = mc^2: 1 g antimatter + 1 g matter = 0.002 kg x (3.0e8 m/s)^2 = 1.8e14 J",
                "1 kt TNT = 4.184e12 J -> 1.8e14 J ~ 43 kt; Hiroshima ~15 kt (DOE/OSTI) -> ~3 times",
                "CERN: total antimatter ever produced is ~10 nanograms; 'all the antimatter we've ever made ... would light a single electric light bulb for a few minutes' (CERN, Angels & Demons FAQ)"],
    "next_tease": "WHY IS THE SUN'S AIR HOTTER THAN ITS SURFACE?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_RAISIN = CW("raisin", S[0], S[0])
T_ANTI = CW("antimatter", S[0], S[0] + 1.6)
T_THREE = CW("three", S[0], S[0] + 4.3)
T_HIRO = CW("hiroshima", S[0], S[0] + 4.7)
T_MEETS = CW("meets", S[1], S[1] + 0.6)
T_VANISH = CW("vanish", S[1], S[1] + 2.4)
T_ENERGY = CW("energy", S[1], S[1] + 4.7)
T_EQ = CW("equals", S[2], S[2])
T_GRAMS = CW("grams", S[2], S[2] + 2.4)
T_180 = CW("180", S[2], S[2] + 3.8)
T_43 = CW("43", S[3], S[3] + 0.3)
T_TNT = CW("tnt", S[3], S[3] + 1.9)
T_CERN = CW("cern", S[4], S[4] + 1.4)
T_10 = CW("10", S[4], S[4] + 2.6)
T_BULB = CW("bulb", S[5], S[5] + 2.9)
T_MINS = CW("minutes", S[5], S[5] + 4.0)

ANTI = (230, 90, 255)            # antimatter: magenta-violet
MATT = GOLD
GAMMA = (255, 240, 200)


def raisin(c, x, y, r, t, a=1.0, glow=1.0):
    glow_blob(c, x, y, r * 2.8, ANTI, 0.45 * a * glow * (0.8 + 0.2 * math.sin(t * 5)))
    p = skia.Path()
    for i in range(40):
        ang = i / 40 * 2 * math.pi
        rr = r * (1 + 0.06 * math.sin(ang * 7) + 0.04 * math.sin(ang * 3))
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * rr * 1.25, y + math.sin(ang) * rr * 0.9)
    p.close()
    fill(c, p, (70, 30, 80), a); stroke(c, p, ANTI, 5, a, 1.0)
    for k in range(5):                                       # wrinkles
        yy = y - r * 0.5 + k * r * 0.25
        w = r * 0.9 * math.sqrt(max(0, 1 - ((yy - y) / r) ** 2))
        pp = skia.Path(); pp.moveTo(x - w, yy); pp.quadTo(x, yy + r * 0.12 * (1 if k % 2 else -1), x + w, yy)
        stroke(c, pp, ANTI, 2.5, 0.7 * a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=True)
    raisin(c, W / 2, 860 + 14 * math.sin(t * 1.6), 110, t)
    text(c, "1 g OF ANTIMATTER", W / 2, 1060, 50, ANTI, 1.0, wt_="ExtraBold")
    stroke(c, line((W / 2, 1100), (W / 2, G - 20)), ANTI, 3, 0.5, 0.4, dash=[12, 12], phase=-t * 40)
    if t >= T_THREE:
        a = seg(t, T_THREE, T_THREE + 0.25)
        text(c, "≈ 3 × HIROSHIMA", W / 2, 1500, 92, GOLD, a, 0.8 + 0.2 * back(seg(t, T_THREE, T_THREE + 0.3)))
    cap(c, "A RAISIN OF ANTIMATTER", t, -0.4, S[1] - 0.08, 330, 78, WHITE)


def sc_annihilate(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[1], T_VANISH)
    cx, cy = W / 2, 1000
    if k < 1:
        d = lerp(380, 30, ein(k))
        fill(c, circle(cx - d, cy, 60), MATT, 1.0); text(c, "MATTER", cx - d, cy + 120, 38, MATT, 1.0, wt_="ExtraBold")
        fill(c, circle(cx + d, cy, 60), ANTI, 1.0); text(c, "ANTIMATTER", cx + d, cy + 120, 38, ANTI, 1.0, wt_="ExtraBold")
        text(c, "+", cx - d, cy, 70, (40, 30, 10), 1.0); text(c, "−", cx + d, cy, 70, (40, 10, 50), 1.0)
    else:
        e = seg(t, T_VANISH, T_VANISH + 1.4)
        glow_blob(c, cx, cy, 500 * e + 50, GAMMA, 0.6 * (1 - e))
        for i in range(12):                                  # gamma rays: wavy lines flying out
            ang = i * math.pi / 6
            p = skia.Path()
            for j in range(30):
                r = 40 + j * 10 * (0.3 + e)
                w = 10 * math.sin(j * 1.2 - t * 20)
                x = cx + math.cos(ang) * r - math.sin(ang) * w; y = cy + math.sin(ang) * r + math.cos(ang) * w
                (p.moveTo if j == 0 else p.lineTo)(x, y)
            stroke(c, p, GAMMA, 4, 0.9 * (1 - 0.5 * e), 1.0)
    if t >= T_VANISH:
        text(c, "BOTH VANISH", W / 2, 1520, 76, WHITE, seg(t, T_VANISH, T_VANISH + 0.25))
    if t >= T_ENERGY:
        text(c, "100% ENERGY", W / 2, 1630, 60, GAMMA, seg(t, T_ENERGY, T_ENERGY + 0.25))
    cap(c, "WHEN THEY MEET", t, S[1], S[2] - 0.08, 330, 92, WHITE)


def sc_emc(c, t):
    stage(c, t, ground=False)
    text(c, "E = mc²", W / 2, 720, 170, WHITE, seg(t, T_EQ - 0.3, T_EQ), 0.8 + 0.2 * back(seg(t, T_EQ - 0.3, T_EQ)))
    if t >= T_GRAMS - 0.2:
        text(c, "m = 2 g = 0.002 kg", W / 2, 960, 58, ANTI, seg(t, T_GRAMS - 0.2, T_GRAMS + 0.1))
        text(c, "c = 300,000,000 m/s", W / 2, 1060, 58, CYAN, seg(t, T_GRAMS, T_GRAMS + 0.3))
    if t >= T_180:
        a = seg(t, T_180, T_180 + 0.25)
        text(c, "E ≈ 1.8 × 10¹⁴ J", W / 2, 1300, 100, GOLD, a, 0.8 + 0.2 * back(seg(t, T_180, T_180 + 0.3)))
        text(c, "180 TRILLION JOULES", W / 2, 1420, 48, WHITE, seg(t, T_180 + 0.3, T_180 + 0.6), wt_="ExtraBold")
    cap(c, "THE FAMOUS EQUATION", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def sc_tnt(c, t):
    stage(c, t, ground=False)
    base = 1500; ppk = 16                                    # 16 px per kilotonne
    k = eout(seg(t, S[3], T_43 + 0.4))
    for i in range(3):                                       # three Hiroshima bars of ~15 kt
        x = 200 + i * 150; h = 15 * ppk * seg(t, S[3] + i * 0.15, S[3] + 0.4 + i * 0.15)
        b = poly((x - 50, base), (x + 50, base), (x + 50, base - h), (x - 50, base - h))
        fill(c, b, DIM, 0.6); stroke(c, b, WHITE, 3, 0.8, 0.3)
        text(c, "15 kt", x, base - h - 40, 34, DIM, seg(t, S[3] + 0.4, S[3] + 0.7), wt_="ExtraBold")
    text(c, "HIROSHIMA ×3", 350, base + 60, 40, DIM, 1.0, wt_="ExtraBold")
    x = 820; h = 43 * ppk * k
    b = poly((x - 80, base), (x + 80, base), (x + 80, base - h), (x - 80, base - h))
    fill(c, b, ANTI, 0.55); stroke(c, b, ANTI, 5, 1.0, 1.0)
    text(c, "1 g ANTIMATTER", x, base + 60, 40, ANTI, 1.0, wt_="ExtraBold")
    if t >= T_43:
        text(c, "≈ 43 kt", x, base - 43 * ppk - 60, 76, ANTI, seg(t, T_43, T_43 + 0.25))
    stroke(c, line((80, base), (1000, base)), WHITE, 4, 0.7, 0.3)
    cap(c, "≈ 43,000 TONNES OF TNT", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def sc_cern(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 980, 300
    stroke(c, circle(cx, cy, r), CYAN, 10, 0.8, 0.9)
    for i in range(24):                                      # magnets round the ring
        ang = i * math.pi / 12
        x, y = cx + math.cos(ang) * r, cy + math.sin(ang) * r
        fill(c, poly((x - 10, y - 10), (x + 10, y - 10), (x + 10, y + 10), (x - 10, y + 10)), CYAN, 0.5)
    ang = t * 3.0
    fill(c, circle(cx + math.cos(ang) * r, cy + math.sin(ang) * r, 14), ANTI, 1.0)
    glow_blob(c, cx + math.cos(ang) * r, cy + math.sin(ang) * r, 60, ANTI, 0.6)
    # a tiny dot in the middle = every speck of antimatter ever made
    fill(c, circle(cx, cy, 3), ANTI, seg(t, T_10 - 0.2, T_10 + 0.2))
    ring(c, cx, cy, t, T_10, 120, ANTI, 0.6)
    if t >= T_CERN:
        text(c, "ALL ANTIMATTER EVER MADE", W / 2, 1420, 50, WHITE, seg(t, T_CERN, T_CERN + 0.25), wt_="ExtraBold")
    if t >= T_10:
        text(c, "< 0.00000001 g", W / 2, 1530, 84, ANTI, seg(t, T_10, T_10 + 0.25))
        text(c, "(LESS THAN 10 BILLIONTHS OF A GRAM)", W / 2, 1630, 38, DIM, seg(t, T_10 + 0.2, T_10 + 0.5), wt_="ExtraBold")
    cap(c, "BUT IT'S NEARLY IMPOSSIBLE", t, S[4], S[5] - 0.08, 330, 72, WHITE)


def bulb(c, x, y, s, on, t):
    glow_blob(c, x, y, 260 * s, GOLD, 0.5 * on)
    p = skia.Path(); p.moveTo(x - 40 * s, y + 70 * s)
    p.cubicTo(x - 40 * s, y + 30 * s, x - 110 * s, y - 10 * s, x - 110 * s, y - 80 * s)
    p.cubicTo(x - 110 * s, y - 200 * s, x + 110 * s, y - 200 * s, x + 110 * s, y - 80 * s)
    p.cubicTo(x + 110 * s, y - 10 * s, x + 40 * s, y + 30 * s, x + 40 * s, y + 70 * s); p.close()
    fill(c, p, GOLD, 0.15 + 0.35 * on); stroke(c, p, WHITE if on < 0.5 else GOLD, 6, 1.0, 0.8 + on)
    for k in range(3):
        stroke(c, line((x - 42 * s, y + (86 + k * 22) * s), (x + 42 * s, y + (86 + k * 22) * s)), WHITE, 8 * s, 0.9, 0.3)
    fil = skia.Path(); fil.moveTo(x - 20 * s, y + 60 * s); fil.lineTo(x - 20 * s, y - 60 * s)
    for k in range(5): fil.lineTo(x - 20 * s + (k + 1) * 8 * s, y - 60 * s - (10 if k % 2 else -10) * s)
    fil.lineTo(x + 20 * s, y + 60 * s)
    stroke(c, fil, GOLD, 3, 0.5 + 0.5 * on, 1.0)


def sc_bulb(c, t):
    stage(c, t, ground=False)
    on = seg(t, T_BULB - 0.2, T_BULB + 0.1) * (1 - seg(t, S[6] - 0.3, S[6]) * 0.0)
    bulb(c, W / 2, 1000, 1.8, on, t)
    if t >= T_MINS:
        text(c, "FOR A FEW MINUTES", W / 2, 1480, 72, GOLD, seg(t, T_MINS, T_MINS + 0.25))
        text(c, "NO DANGER TO EARTH", W / 2, 1590, 50, CYAN, seg(t, T_MINS + 0.3, T_MINS + 0.6), wt_="ExtraBold")
    cap(c, "ALL OF IT: ONE LIGHT BULB", t, S[5], S[6] - 0.02, 330, 74, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_annihilate), (S[2] - 0.04, sc_emc), (S[3] - 0.04, sc_tnt),
          (S[4] - 0.04, sc_cern), (S[5] - 0.04, sc_bulb)]


def cues():
    return sorted([(0.02, "open"), (T_THREE, "land"), (S[1] - 0.04, "cut"), (T_VANISH, "ding"), (S[2] - 0.04, "cut"),
                   (T_180, "ding2"), (S[3] - 0.04, "cut"), (T_43, "land"), (S[4] - 0.04, "cut"), (T_10, "pick"),
                   (S[5] - 0.04, "cut"), (T_BULB, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "F")],
    riser=(T_VANISH - 0.8, T_VANISH + 0.1), hush=(T_10 - 0.1, T_10 + 0.4),
    sheet=[0.0, T_THREE + 0.6, T_MEETS + 0.4, T_VANISH + 0.4, T_ENERGY + 0.4, T_GRAMS + 0.6, T_180 + 0.7, T_43 + 0.6, T_10 + 0.7, T_BULB + 0.4, T_MINS + 0.6])
