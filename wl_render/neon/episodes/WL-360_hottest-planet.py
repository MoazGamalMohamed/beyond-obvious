# -*- coding: utf-8 -*-
"""WL-360 "What If You Stood on a Planet Hotter Than Most Stars?" -- Apr 07 2027, B slot. Neon kit episode.

Spine: hook (a planet whose dayside is ~4,300 C, hotter than most stars) -> KELT-9b, 1.5-day orbit round a blazing
star -> no ground, anything boils -> iron and titanium are gas in its sky -> thermometer: most stars are red dwarfs,
many cooler than 3,000 C; KELT-9b beats them -> its star is boiling its air off into space.
"""
SPEC = {
    "id": "WL-360", "slug": "hottest-planet",
    "title": "What If You Stood on a Planet Hotter Than Most Stars? 🔥",
    "lines": ["There's a planet hotter than most stars. Its dayside reaches about four thousand three hundred degrees Celsius.",
              "It's called KELT nine b, and it whips around its blazing star in just a day and a half.",
              "There's no ground to stand on. Anything you brought would boil away into gas.",
              "Even iron and titanium float in its sky as vapor.",
              "Most stars in our galaxy are red dwarfs, and many are cooler than three thousand degrees.",
              "This planet beats them, and its own star is blasting its air off into space.",
              "Follow for a new what if, every day."],
    "say": {1: "It's called Kelt nine b, and it whips around its blazing star in just a day and a half."},
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["KELT-9b dayside ~4,600 K (~4,300 C), orbital period 1.48 d, host star ~10,170 K (Gaudi et al. 2017, Nature 546, 514)",
                "Neutral and ionised iron and ionised titanium in its atmosphere (Hoeijmakers et al. 2018, Nature 560, 453)",
                "Red dwarfs (M dwarfs) are ~3/4 of stars near the Sun; surface ~2,300-3,800 K (~2,000-3,500 C)",
                "Extended hydrogen atmosphere escaping (Yan & Henning 2018, Nature Astronomy)"],
    "next_tease": "WHERE DOES LIGHTNING STRIKE 260 NIGHTS A YEAR?",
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


T_STARS = CW("stars", S[0], S[0] + 1.5)
T_DAY = CW("day", S[0], S[0] + 2.9)
T_4300 = CW("4", S[0], S[0] + 4.2)
T_KELT = CW("kelt", S[1], S[1] + 0.4)
T_BLAZ = CW("blazing", S[1], S[1] + 3.0)
T_HALF = CW("half", S[1], S[1] + 4.9)
T_GROUND = CW("ground", S[2], S[2] + 0.4)
T_BOIL = CW("boil", S[2], S[2] + 3.2)
T_IRON = CW("iron", S[3], S[3] + 0.0)
T_TI = CW("titanium", S[3], S[3] + 0.7)
T_VAPOR = CW("vapor", S[3], S[3] + 2.9)
T_RED = CW("red", S[4], S[4] + 1.7)
T_COOL = CW("cooler", S[4], S[4] + 3.5)
T_BEATS = CW("beats", S[5], S[5] + 0.5)
T_BLAST = CW("blasting", S[5], S[5] + 2.7)
T_SPACE = CW("space", S[5], S[5] + 4.1)

HOT = (255, 130, 40)
WHITEHOT = (255, 235, 190)
STARB = (170, 210, 255)                    # KELT-9: a hot blue-white star
RDW = (255, 80, 60)


def planet(c, x, y, r, t, a=1.0, lit=1.0, light_dx=-1.0):
    """gas giant with a white-hot dayside facing the star (to the left) and a dark-red nightside"""
    glow_blob(c, x + light_dx * r * 0.4, y, r * 1.8, HOT, 0.35 * a * lit)
    sh = skia.GradientShader.MakeRadial((x + light_dx * r * 0.55, y - r * 0.1), r * 1.6,
                                        [col(WHITEHOT, a), col(HOT, a), col((150, 30, 20), a), col((30, 6, 10), a)],
                                        [0.0, 0.25 * lit + 0.05, 0.6, 1.0])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
    for k in range(5):                                       # bands
        yy = y - r * 0.6 + k * r * 0.3 + 4 * math.sin(t * 1.5 + k)
        hw = math.sqrt(max(0, r * r - (yy - y) ** 2))
        stroke(c, line((x - hw * 0.92, yy), (x + hw * 0.92, yy)), (255, 200, 120), 3, 0.25 * a, 0.3)
    stroke(c, circle(x, y, r), HOT, 4, 0.8 * a, 0.9)


def star(c, x, y, r, t, color=STARB, a=1.0):
    glow_blob(c, x, y, r * 2.6, color, 0.45 * a)
    for i in range(12):
        ang = i * math.pi / 6 + t * 0.4
        r1 = r * (1.25 + 0.12 * math.sin(t * 5 + i))
        stroke(c, line((x + math.cos(ang) * r * 1.08, y + math.sin(ang) * r * 1.08), (x + math.cos(ang) * r1, y + math.sin(ang) * r1)), color, 5, 0.8 * a, 0.9)
    fill(c, circle(x, y, r), color, a)
    fill(c, circle(x - r * 0.25, y - r * 0.25, r * 0.5), WHITE, 0.5 * a)


def thermo(c, x, y0, y1, frac, t, a=1.0):
    """a lab thermometer: bulb at the bottom, the red column rises to `frac`"""
    p = skia.Path(); p.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 26, y1 - 26, x + 26, y0), 26, 26))
    stroke(c, p, WHITE, 5, a, 0.6)
    fill(c, circle(x, y0 + 30, 54), RED, a); stroke(c, circle(x, y0 + 30, 54), WHITE, 5, a, 0.6)
    yy = lerp(y0, y1, frac)
    fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 14, yy, x + 14, y0 + 20), 14, 14)), RED, a)
    glow_blob(c, x, yy, 60, RED, 0.5 * a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    star(c, -60, 900, 190, t)
    planet(c, 520, 960, 270 + 6 * math.sin(t * 1.2), t, 1.0, 0.8 + 0.2 * math.sin(t * 3))
    k = seg(t, T_DAY - 0.3, T_4300 + 0.6)
    thermo(c, 930, 1500, 640, 0.93 + 0.04 * math.sin(t * 5), t)
    text(c, "≈ 4,300 °C", 540, 1480, 110, WHITEHOT, 1.0, 1.0 + 0.12 * back(seg(t, T_4300, T_4300 + 0.3)) * (1 - seg(t, T_4300 + 0.3, T_4300 + 0.6)))
    text(c, "ON THE DAYSIDE", 540, 1590, 48, HOT, 1.0, wt_="ExtraBold")
    cap(c, "HOTTER THAN MOST STARS", t, -0.4, S[1] - 0.08, 330, 80, WHITE)


def sc_orbit(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 980
    star(c, cx, cy, 120, t, a=seg(t, S[1] - 0.04, S[1] + 0.3))
    stroke(c, circle(cx, cy, 330), DIM, 3, 0.7, 0.3, dash=[12, 12], phase=-t * 40)
    ang = (t - S[1]) * 2.2
    px, py = cx + math.cos(ang) * 330, cy + math.sin(ang) * 330
    # comet-style trail
    for i in range(14):
        aa = ang - i * 0.05
        fill(c, circle(cx + math.cos(aa) * 330, cy + math.sin(aa) * 330, 30 - i * 1.8), HOT, 0.25 * (1 - i / 14))
    planet(c, px, py, 46, t, 1.0, 1.0, -1.0)
    if t >= T_KELT:
        text(c, "KELT-9b", W / 2, 560, 110, HOT, seg(t, T_KELT, T_KELT + 0.25), 0.8 + 0.2 * back(seg(t, T_KELT, T_KELT + 0.3)))
    if t >= T_BLAZ:
        text(c, "STAR: ≈ 10,000 °C", W / 2, 1420, 52, STARB, seg(t, T_BLAZ, T_BLAZ + 0.25), wt_="ExtraBold")
    if t >= T_HALF:
        text(c, "1 YEAR = 1.5 DAYS", W / 2, 1530, 76, WHITE, seg(t, T_HALF - 0.2, T_HALF + 0.1))
    cap(c, "ITS NAME IS KELT-9b", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def probe(c, x, y, s, a, melt, t):
    """a little lander probe (body, dish, two legs) that breaks up into glowing gas"""
    rs = np.random.RandomState(5)
    body = poly((x - 70 * s, y), (x + 70 * s, y), (x + 50 * s, y - 80 * s), (x - 50 * s, y - 80 * s))
    if melt < 1:
        aa = a * (1 - melt)
        fill(c, body, (180, 190, 210), 0.3 * aa); stroke(c, body, WHITE, 5, aa, 0.6)
        dish = skia.Path(); dish.moveTo(x - 40 * s, y - 80 * s); dish.quadTo(x, y - 140 * s, x + 40 * s, y - 80 * s)
        stroke(c, dish, WHITE, 5, aa, 0.6)
        for d in (-1, 1):
            stroke(c, line((x + d * 50 * s, y), (x + d * 90 * s, y + 60 * s)), WHITE, 5, aa, 0.6)
    for i in range(70):
        px, py = x + rs.uniform(-80, 80) * s, y + rs.uniform(-130, 50) * s
        k = melt
        fill(c, circle(px + rs.uniform(-1, 1) * 260 * k, py - 420 * k * rs.uniform(0.4, 1.0), 6 * (1 - 0.5 * k)), HOT, a * seg(melt, 0.0, 0.2) * (1 - 0.6 * k))


def sc_gas(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 500), (0, H)], [col((60, 10, 10), 0.0), col((200, 70, 20), 0.55)])
    c.drawRect(skia.Rect.MakeLTRB(0, 500, W, H), skia.Paint(Shader=sh))
    for i in range(7):                                       # swirling hot cloud bands, no surface below
        y = 1250 + i * 90
        p = skia.Path(); p.moveTo(-20, y)
        for k in range(1, 23):
            x = k * 50; p.lineTo(x, y + 18 * math.sin(x / 90 + t * (1.4 + 0.2 * i) + i))
        stroke(c, p, HOT if i % 2 else WHITEHOT, 4, 0.5, 0.6)
    yy = lerp(700, 1000, seg(t, S[2], T_BOIL))
    probe(c, W / 2, yy, 1.3, 1.0, seg(t, T_BOIL - 0.2, T_BOIL + 1.4), t)
    if t >= T_GROUND:
        text(c, "NO SURFACE", W / 2, 1480, 64, WHITEHOT, seg(t, T_GROUND, T_GROUND + 0.25) * (1 - seg(t, T_BOIL, T_BOIL + 0.2)))
    if t >= T_BOIL:
        text(c, "METAL → GAS", W / 2, 1480, 72, HOT, seg(t, T_BOIL, T_BOIL + 0.25))
    cap(c, "NOTHING TO STAND ON", t, S[2], S[3] - 0.08, 330, 80, WHITE)


def atom(c, x, y, sym, color, t, a=1.0, ph=0.0):
    for k in range(2):
        c.save(); c.translate(x, y); c.rotate(math.degrees(t * 1.2 + ph) + k * 70); c.scale(1.0, 0.42)
        stroke(c, circle(0, 0, 70), color, 3, 0.7 * a, 0.5); c.restore()
    fill(c, circle(x, y, 40), color, 0.25 * a)
    text(c, sym, x, y, 46, WHITE, a)


def sc_iron(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 400), (0, H)], [col((120, 30, 20), 0.15), col((255, 110, 40), 0.35)])
    c.drawRect(skia.Rect.MakeLTRB(0, 400, W, H), skia.Paint(Shader=sh))
    rs = np.random.RandomState(3)
    for i in range(9):
        sym, cc, t0 = ("Fe", (255, 170, 90), T_IRON) if i % 2 == 0 else ("Ti", (170, 220, 255), T_TI)
        x = 140 + (i % 3) * 400 + rs.uniform(-60, 60); y0 = 620 + (i // 3) * 330
        y = y0 + 20 * math.sin(t * 1.6 + i) - 30 * (t - S[3])
        atom(c, x, y, sym, cc, t, seg(t, t0 + 0.05 * i, t0 + 0.05 * i + 0.3), i)
    if t >= T_IRON:
        text(c, "IRON (Fe)", 300, 1640, 54, (255, 170, 90), seg(t, T_IRON, T_IRON + 0.25))
    if t >= T_TI:
        text(c, "TITANIUM (Ti)", 760, 1640, 54, (170, 220, 255), seg(t, T_TI, T_TI + 0.25))
    if t >= T_VAPOR:
        text(c, "FLOATING AS GAS", W / 2, 1760, 60, WHITEHOT, seg(t, T_VAPOR, T_VAPOR + 0.25))
    cap(c, "METAL IN THE AIR", t, S[3], S[4] - 0.08, 330, 82, WHITE)


# the temperature ladder: 0 .. 6,000 C, bottom to top
LX, LY0, LY1 = 300, 1640, 560
def ly(tc): return lerp(LY0, LY1, tc / 6000.0)


def ladder(c, t, show_k9):
    stroke(c, line((LX, LY0), (LX, LY1)), DIM, 5, 0.8, 0.4)
    for v in range(0, 6001, 1000):
        stroke(c, line((LX - 16, ly(v)), (LX + 16, ly(v)), ), DIM, 3, 0.7, 0.2)
        text(c, "{:,} °C".format(v), LX - 130, ly(v), 32, DIM, 0.9, wt_="ExtraBold")
    marks = [(1150, "LAVA", (255, 150, 70), S[4] - 0.04), (2862, "IRON BOILS", (255, 170, 90), S[4] - 0.04),
             (5500, "OUR SUN", GOLD, S[4] - 0.04)]
    for v, nm, cc, t0 in marks:
        stroke(c, line((LX, ly(v)), (LX + 60, ly(v))), cc, 4, 0.9, 0.6)
        text(c, nm, LX + 230, ly(v), 40, cc, 1.0, wt_="ExtraBold")
    # red dwarfs: a band ~2,000-3,500 C
    a = seg(t, T_RED - 0.1, T_RED + 0.3)
    band = poly((LX - 8, ly(2000)), (LX + 8, ly(2000)), (LX + 8, ly(3500)), (LX - 8, ly(3500)))
    fill(c, band, RDW, 0.8 * a)
    star(c, LX + 530, ly(2750), 46, t, RDW, a)
    text(c, "RED DWARFS", LX + 530, ly(2750) + 110, 40, RDW, a, wt_="ExtraBold")
    text(c, "≈ 2,000-3,500 °C", LX + 530, ly(2750) + 158, 32, RDW, a, wt_="ExtraBold")
    if show_k9:
        k = eout(seg(t, S[5], T_BEATS + 0.3))
        yy = ly(4300 * k)
        fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(LX + 30, yy, LX + 80, LY0), 10, 10)), HOT, 0.85)
        glow_blob(c, LX + 55, yy, 80, HOT, 0.6)
        if k > 0.98:
            planet(c, LX + 530, ly(4300), 54, t)
            text(c, "KELT-9b ≈ 4,300 °C", LX + 450, ly(4300) - 100, 50, HOT, seg(t, T_BEATS, T_BEATS + 0.3))


def sc_ladder(c, t):
    stage(c, t, ground=False)
    ladder(c, t, False)
    cap(c, "MOST STARS: RED DWARFS", t, S[4], S[5] - 0.08, 330, 76, WHITE)


def sc_blast(c, t):
    stage(c, t, ground=False)
    if t < T_BLAST - 0.1:                                    # first beat: the planet's bar beats the red dwarfs
        ladder(c, t, True)
    else:
        star(c, 40, 1000, 200, t)
        px, py = 520, 1000
        rs = np.random.RandomState(8)
        for i in range(90):                                  # gas tail streaming away from the star
            ph = (t * 0.6 + rs.uniform()) % 1.0
            x = px + 60 + ph * 560; y = py + rs.uniform(-1, 1) * (80 + ph * 220)
            fill(c, circle(x, y, 6 + 6 * ph), (255, 180, 120), 0.6 * (1 - ph) * seg(t, T_BLAST - 0.1, T_BLAST + 0.4))
        planet(c, px, py, 130, t, 1.0, 1.0)
        if t >= T_SPACE:
            text(c, "ITS AIR IS ESCAPING", W / 2, 1460, 64, WHITEHOT, seg(t, T_SPACE, T_SPACE + 0.25))
    cap(c, "THE PLANET WINS", t, S[5], S[6] - 0.02, 330, 82, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_orbit), (S[2] - 0.04, sc_gas), (S[3] - 0.04, sc_iron),
          (S[4] - 0.04, sc_ladder), (S[5] - 0.04, sc_blast), (T_BLAST - 0.1, sc_blast)]


def cues():
    return sorted([(0.02, "open"), (T_4300, "ding"), (S[1] - 0.04, "cut"), (T_HALF, "ding2"), (S[2] - 0.04, "cut"),
                   (T_BOIL, "no"), (S[3] - 0.04, "cut"), (T_VAPOR, "pick"), (S[4] - 0.04, "cut"), (T_RED, "land"),
                   (S[5] - 0.04, "cut"), (T_BEATS, "ding"), (T_BLAST - 0.1, "cut")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "Am"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], END + 1, "Dm")],
    riser=(T_BEATS - 0.8, T_BEATS + 0.1), hush=(T_SPACE - 0.1, T_SPACE + 0.4),
    sheet=[0.0, T_4300 + 0.8, T_KELT + 0.6, T_HALF + 0.4, T_GROUND + 0.6, T_BOIL + 0.8, T_TI + 0.6, T_VAPOR + 0.5, T_COOL + 0.4, T_BEATS + 0.6, T_SPACE + 0.4])
