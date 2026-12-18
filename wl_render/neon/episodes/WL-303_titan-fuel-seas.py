# -*- coding: utf-8 -*-
"""WL-303 "Why Does Titan Have Seas You Could Sail — of Fuel?" — Mar 10 2027, A slot. Neon kit episode.

Spine: hook (Saturn's moon Titan has rivers, lakes and seas, but not of water) -> what (liquid methane and
ethane, gases we burn as fuel) -> why liquid (Titan is about −180 °C, so they rain down and flow; a methane
cycle like Earth's water cycle) -> scale (its biggest sea, Kraken Mare, is larger than the Caspian Sea) -> twist
(it can't burn: Titan's air has almost no oxygen) -> value (a sea of fuel no spark can light). Follow + UP NEXT.
Named: methane cycle (Titan's 'hydrological' cycle).
Sources: NASA/ESA Cassini-Huygens; surface ~94 K (−179 °C), 1.5 bar N₂ atmosphere, essentially no free O₂;
Kraken Mare ~400,000 km² vs Caspian Sea ~371,000 km².
"""
SPEC = {
    "id": "WL-303", "slug": "titan-fuel-seas",
    "title": "Why Does Titan Have Seas You Could Sail — of Fuel?",
    "lines": [
        "Saturn's moon Titan has rain, rivers and seas, but none of it is water.",
        "It's liquid methane and ethane, the same gases we burn as fuel.",
        "Titan is about minus one hundred and eighty degrees, so those gases fall as rain.",
        "Its biggest sea, Kraken Mare, is even larger than the Caspian Sea.",
        "And it would never catch fire, because Titan's air has almost no oxygen.",
        "A whole sea of fuel, and not a single spark could light it.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Titan's lakes and seas are liquid methane and ethane (NASA/ESA Cassini-Huygens)",
        "Surface temperature ~94 K (-179 °C); methane rains, flows in rivers and evaporates: a methane cycle",
        "Kraken Mare ~400,000 km2, larger than the Caspian Sea (~371,000 km2)",
        "Atmosphere ~95% nitrogen at ~1.5 bar, with essentially no free oxygen, so hydrocarbons can't burn",
    ],
    "next_tease": "WHAT IF YOU COULD SEE EVERY KIND OF LIGHT?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_TITAN = CW("titan", S[0], S[0] + 1.0)
T_SEAS = CW("seas", S[0], S[0] + 2.6)
T_WATER = CW("water", S[0], S[0] + 3.6)
T_METH = CW("methane", S[1], S[1] + 0.8)
T_FUEL = CW("fuel", S[1], S[1] + 3.0)
T_MINUS = CW("minus", S[2], S[2] + 1.2)
T_RAIN = CW("rain", S[2], S[2] + 4.0)
T_KRAKEN = CW("kraken", S[3], S[3] + 1.4)
T_CASP = CW("caspian", S[3], S[3] + 3.4)
T_FIRE = CW("fire", S[4], S[4] + 1.6)
T_OXY = CW("oxygen", S[4], S[4] + 3.6)
T_SPARK = CW("spark", S[5], S[5] + 2.6)

HAZE = (226, 160, 70)
SEA = (40, 30, 30)
SEA_EDGE = (255, 170, 80)
FLAME = (255, 120, 40)


def haze_sky(c, a=1.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, 1250)], [col((90, 55, 25), 0.0), col((120, 70, 30), 0.6 * a), col(HAZE, 0.85 * a)], [0.0, 0.45, 1.0])
    c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 1250), skia.Paint(Shader=sh))


def shore(c, t, a=1.0, sea_y=1250):
    # dark sea + low hills
    p = skia.Path(); p.moveTo(-20, sea_y)
    for i in range(7):
        p.quadTo(i * 180 + 90, sea_y - 60 - 30 * (i % 2), i * 180 + 180, sea_y)
    p.lineTo(W + 20, sea_y); p.lineTo(W + 20, sea_y + 20); p.lineTo(-20, sea_y + 20); p.close()
    fill(c, p, (120, 80, 50), 0.8 * a)
    c.drawRect(skia.Rect.MakeLTRB(0, sea_y + 10, W, H), skia.Paint(Color=col(SEA, 0.92 * a)))
    for i in range(8):
        y = sea_y + 60 + i * 80
        p2 = skia.Path(); p2.moveTo(0, y)
        for j in range(12):
            p2.quadTo(j * 90 + 45, y - 8 * math.sin(t * 1.5 + j + i), j * 90 + 90, y)
        stroke(c, p2, SEA_EDGE, 2, a * 0.25, 0.3)


def boat(c, x, y, t, a=1.0):
    bob = 6 * math.sin(t * 2)
    hull = poly((x - 90, y + bob), (x + 90, y + bob), (x + 60, y + 40 + bob), (x - 60, y + 40 + bob))
    fill(c, hull, WHITE, 0.25 * a); stroke(c, hull, WHITE, 5, a, 0.6)
    stroke(c, line((x, y + bob), (x, y - 150 + bob)), WHITE, 5, a, 0.4)
    sail = poly((x + 6, y - 145 + bob), (x + 6, y - 20 + bob), (x + 90, y - 20 + bob))
    fill(c, sail, GOLD, 0.35 * a); stroke(c, sail, GOLD, 4, a, 0.8)


def molecule(c, x, y, s, a=1.0, carbons=1):
    """ball-and-stick: CH4 (carbons=1) or C2H6 (carbons=2)"""
    cs = [(x - (carbons - 1) * 40 * s, y), (x + 40 * s, y)][:carbons] if carbons == 2 else [(x, y)]
    if carbons == 2:
        stroke(c, line(cs[0], cs[1]), WHITE, 6 * s, a, 0.3)
    for cx, cy in cs:
        for ang in (45, 135, 225, 315):
            hx = cx + math.cos(math.radians(ang)) * 62 * s; hy = cy + math.sin(math.radians(ang)) * 62 * s
            stroke(c, line((cx, cy), (hx, hy)), WHITE, 5 * s, a, 0.3)
            c.drawCircle(hx, hy, 18 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
        c.drawCircle(cx, cy, 30 * s, skia.Paint(AntiAlias=True, Color=col((70, 70, 80), a)))
        stroke(c, circle(cx, cy, 30 * s), WHITE, 3, a, 0.4)


def rain(c, t, a=1.0, top=420, bot=1250):
    import random as _r
    rnd = _r.Random(4)
    for i in range(70):
        x = rnd.random() * W; ph = (t * 0.5 + rnd.random()) % 1.0
        y = top + ph * (bot - top)
        stroke(c, line((x, y), (x - 6, y + 40)), SEA_EDGE, 3, 0.55 * a, 0.3)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    haze_sky(c, seg(t, 0.05, 0.4))
    shore(c, t, seg(t, 0.05, 0.4))
    boat(c, 560, 1300, t, seg(t, T_SEAS, T_SEAS + 0.4))
    if t >= T_TITAN:
        text(c, "TITAN", W / 2, 520, 96, HAZE, seg(t, T_TITAN, T_TITAN + 0.4), wt_="Black")
    if t >= T_WATER:
        a2 = seg(t, T_WATER, T_WATER + 0.3)
        text(c, "NOT WATER", W / 2, 640, 58, WHITE, a2, wt_="Black")
        stroke(c, line((W / 2 - 170, 640), (W / 2 + 170, 640)), RED, 8, a2, 1.0)
    cap(c, "SEAS ON A MOON", t, 0.1, S[1] - 0.08, 300, 70, WHITE)


def sc_what(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, T_METH, T_METH + 0.4)
    molecule(c, 300, 900, 1.3, a1, 1)
    text(c, "METHANE  CH\u2084", 300, 1120, 44, WHITE, a1, wt_="Black")
    a2 = seg(t, T_METH + 0.6, T_METH + 1.0)
    molecule(c, 760, 900, 1.1, a2, 2)
    text(c, "ETHANE  C\u2082H\u2086", 760, 1120, 44, WHITE, a2, wt_="Black")
    if t >= T_FUEL:
        a3 = seg(t, T_FUEL, T_FUEL + 0.4)
        # a gas-stove flame
        for i in range(5):
            x = W / 2 - 160 + i * 80
            fl = skia.Path(); fl.moveTo(x - 22, 1450)
            fl.quadTo(x - 26, 1390, x, 1330 - 14 * math.sin(t * 9 + i)); fl.quadTo(x + 26, 1390, x + 22, 1450); fl.close()
            fill(c, fl, (90, 160, 255), 0.7 * a3); stroke(c, fl, (150, 200, 255), 3, a3, 0.8)
        text(c, "THE GAS WE BURN AS FUEL", W / 2, 1560, 46, GOLD, a3, wt_="Black")
    cap(c, "A SEA OF NATURAL GAS", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_cold(c, t):
    stage(c, t, ground=False)
    haze_sky(c)
    shore(c, t)
    rain(c, t, seg(t, T_RAIN, T_RAIN + 0.4))
    if t >= T_MINUS:
        text(c, "\u2248 \u2212180 \u00b0C", W / 2, 560, 110, (170, 220, 255), seg(t, T_MINUS, T_MINUS + 0.4), wt_="Black")
    if t >= T_RAIN:
        text(c, "IT RAINS METHANE", W / 2, 700, 50, WHITE, seg(t, T_RAIN, T_RAIN + 0.4), wt_="Black")
        text(c, "A METHANE CYCLE, LIKE OUR WATER CYCLE", W / 2, 1700, 34, GOLD, seg(t, T_RAIN + 0.3, T_RAIN + 0.7), wt_="ExtraBold")
    cap(c, "COLD ENOUGH TO RAIN GAS", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def blob(c, cx, cy, s, pts, color, a, label, sub):
    P = [(cx + x * s, cy + y * s) for x, y in pts]
    p = poly(*P)
    fill(c, p, color, 0.55 * a); stroke(c, p, color, 5, a, 0.9)
    text(c, label, cx, cy + 290, 44, color, a, wt_="Black")
    text(c, sub, cx, cy + 345, 32, WHITE, a, wt_="ExtraBold")


KRAKEN = [(-60, -230), (20, -200), (60, -120), (40, -40), (100, 20), (80, 120), (130, 200), (60, 240), (0, 170),
          (-40, 80), (-90, 30), (-70, -60), (-110, -150)]
CASPIAN = [(-20, -230), (40, -200), (50, -120), (20, -60), (70, 0), (90, 90), (60, 200), (10, 230), (-10, 150),
           (-60, 90), (-50, 0), (-80, -70), (-50, -150)]


def sc_scale(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, S[3] + 0.05, S[3] + 0.45)
    blob(c, 300, 960, 1.08, KRAKEN, SEA_EDGE, a1, "KRAKEN MARE", "~400,000 km\u00b2")
    a2 = seg(t, T_CASP, T_CASP + 0.4)
    blob(c, 780, 960, 1.0, CASPIAN, CYAN, a2, "CASPIAN SEA", "~371,000 km\u00b2")
    if t >= T_CASP:
        text(c, "TITAN'S SEA WINS", W / 2, 520, 60, GOLD, seg(t, T_CASP + 0.3, T_CASP + 0.7), wt_="Black")
    cap(c, "BIGGER THAN THE CASPIAN", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_fire(c, t):
    stage(c, t, ground=False)
    haze_sky(c)
    shore(c, t)
    # a match dropped: flickers out
    k = seg(t, S[4] + 0.2, T_OXY)
    mx, my = 560, lerp(700, 1240, ein(k))
    stroke(c, line((mx, my), (mx + 10, my + 90)), (230, 200, 160), 8, 1.0, 0.3)
    fa = 1 - seg(t, T_OXY - 0.2, T_OXY + 0.3)
    if fa > 0:
        fl = skia.Path(); fl.moveTo(mx - 16, my + 6); fl.quadTo(mx - 18, my - 30, mx, my - 56)
        fl.quadTo(mx + 18, my - 30, mx + 16, my + 6); fl.close()
        fill(c, fl, FLAME, 0.85 * fa); glow_blob(c, mx, my - 20, 60, FLAME, 0.4 * fa)
    if t >= T_FIRE:
        text(c, "WON'T BURN", W / 2, 520, 72, WHITE, seg(t, T_FIRE, T_FIRE + 0.4), wt_="Black")
    if t >= T_OXY:
        text(c, "O\u2082 \u2248 0", W / 2, 640, 80, RED, seg(t, T_OXY, T_OXY + 0.4), wt_="Black")
        text(c, "FIRE NEEDS OXYGEN", W / 2, 1700, 44, GOLD, seg(t, T_OXY, T_OXY + 0.4), wt_="Black")
    cap(c, "NO OXYGEN, NO FIRE", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    haze_sky(c)
    shore(c, t)
    boat(c, 560, 1300, t, 1.0)
    if t >= T_SPARK:
        text(c, "A SEA OF FUEL", W / 2, 560, 76, SEA_EDGE, seg(t, T_SPARK, T_SPARK + 0.4), wt_="Black")
        text(c, "THAT CAN'T BE LIT", W / 2, 660, 50, WHITE, seg(t, T_SPARK + 0.1, T_SPARK + 0.5), wt_="Black")
    cap(c, "SAIL IT, SAFELY", t, S[5], S[6] - 0.02, 300, 70, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_what), (S[2] - 0.04, sc_cold), (S[3] - 0.04, sc_scale),
          (S[4] - 0.04, sc_fire), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_WATER, "ding"), (S[1] - 0.04, "cut"), (T_FUEL, "land"), (S[2] - 0.04, "cut"),
         (T_RAIN, "whoosh"), (S[3] - 0.04, "cut"), (T_CASP, "ding"), (S[4] - 0.04, "cut"), (T_OXY, "land"),
         (S[5] - 0.04, "cut"), (T_SPARK, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "Dm"), (S[3], S[4], "F"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_RAIN - 0.3, T_RAIN + 0.4), hush=(T_SPARK - 0.1, T_SPARK + 0.5),
    sheet=[0.4, T_TITAN + 0.6, T_WATER + 0.5, T_METH + 1.2, T_FUEL + 0.6, T_MINUS + 0.5, T_RAIN + 0.8,
           T_KRAKEN + 0.6, T_CASP + 0.8, T_FIRE + 0.4, T_OXY + 0.6, T_SPARK + 0.6])
