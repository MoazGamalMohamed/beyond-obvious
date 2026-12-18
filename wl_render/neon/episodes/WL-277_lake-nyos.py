# -*- coding: utf-8 -*-
"""WL-277 "How Did a Lake Suffocate a Village?" — Feb 25 2027, A slot. Neon kit episode.

Spine: 1986 Lake Nyos killed ~1,700 people silently -> CO2 from magma soaks into deep water -> pressurised like a sealed soda -> limnic eruption -> CO2 heavier than air rolls down valleys -> degassing pipes now vent it slowly.
"""
SPEC = {
    "id": "WL-277", "slug": "lake-nyos",
    "title": "How Did a Lake Suffocate a Village?",
    "lines": [
        "In one night in 1986, a lake in Cameroon killed over seventeen hundred people, without a sound.",
        "Lake Nyos had been soaking up carbon dioxide leaking from magma far below.",
        "The gas built up in its deep water, like a sealed bottle of soda.",
        "Then the lake burped. A huge cloud of gas burst out all at once.",
        "Carbon dioxide is heavier than air, so it rolled down the valleys and smothered the villages.",
        "Today, pipes vent the gas slowly, so it can't build up like that again.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Lake Nyos disaster, 21 Aug 1986: ~1,746 people and ~3,500 livestock killed (Kling et al., Science 236, 169, 1987)",
        "Magmatic CO2 dissolves into the lake's deep, pressurised water",
        "Limnic eruption: sudden overturn released an estimated ~1 km^3 of CO2",
        "CO2 (~1.5x denser than air) flowed downhill up to ~25 km; degassing pipes installed from 2001",
    ],
    "next_tease": "WHAT IF HAIL GREW AS BIG AS A VOLLEYBALL?",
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


T_SOUND = CW("sound", S[0], S[0] + 4.0)
T_MAGMA = CW("magma", S[1], S[1] + 3.0)
T_SODA = CW("soda", S[2], S[2] + 3.0)
T_BURP = CW("burped", S[3], S[3] + 1.2)
T_HEAVY = CW("heavier", S[4], S[4] + 1.6)
T_PIPE = CW("pipes", S[5], S[5] + 0.6)

LAKE = (40, 120, 190)
GAS = (190, 200, 215)
MAG = (255, 110, 60)


def valley(c, a=1.0):
    p = poly((0, 1000), (240, 820), (380, 900), (700, 900), (840, 820), (1080, 1000), (1080, 1500), (0, 1500))
    fill(c, p, (30, 40, 70), a); stroke(c, p, DIM, 3, a, 0.2)


def lake_bowl(c, a=1.0, layer=0.0, t=0.0):
    p = skia.Path(); p.moveTo(380, 900); p.quadTo(540, 1240, 700, 900); p.close()
    fill(c, p, LAKE, 0.55 * a); stroke(c, p, LAKE, 4, a, 0.5)
    if layer > 0:
        rs = np.random.RandomState(5)
        for i in range(int(40 * layer)):
            x = 440 + rs.rand() * 200; y = 1010 + rs.rand() * 90
            c.drawCircle(x, y + 3 * math.sin(t * 3 + i), 6, skia.Paint(AntiAlias=True, Color=col(GAS, a * 0.9)))


def house(c, x, y, s, a=1.0):
    p = poly((x - s, y), (x - s, y - s), (x, y - s * 1.6), (x + s, y - s), (x + s, y))
    fill(c, p, (50, 60, 100), a); stroke(c, p, DIM, 3, a, 0.2)


def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.1, 0.5)
    valley(c, a); lake_bowl(c, a)
    for x, y in ((150, 1000), (230, 960), (900, 990), (980, 1040)):
        house(c, x, y, 26, a)
    text(c, "1986 · LAKE NYOS, CAMEROON", W / 2, 640, 42, WHITE, a, wt_="Black")
    if t >= T_SOUND - 1.2:
        text(c, "~1,700 LIVES, ONE NIGHT", W / 2, 1360, 50, RED, seg(t, T_SOUND - 1.2, T_SOUND - 0.8), wt_="Black")
        text(c, "NO FIRE. NO NOISE.", W / 2, 1440, 40, DIM, seg(t, T_SOUND, T_SOUND + 0.3), wt_="Black")
    cap(c, "A LAKE THAT KILLED", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_magma(c, t):
    stage(c, t, ground=False)
    valley(c); lake_bowl(c, 1.0, seg(t, T_MAGMA, S[2]), t)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(300, 1300, 780, 1480))
    fill(c, p, MAG, 0.6 * seg(t, S[1] + 0.1, S[1] + 0.4))
    text(c, "MAGMA", 540, 1395, 40, WHITE, seg(t, S[1] + 0.1, S[1] + 0.4), wt_="Black")
    if t >= T_MAGMA - 0.4:
        for i in range(6):
            ph = ((t - S[1]) * 0.7 + i / 6) % 1.0
            c.drawCircle(470 + i * 28, 1290 - ph * 200, 7, skia.Paint(AntiAlias=True, Color=col(GAS, 1 - ph)))
        text(c, "CO₂ SEEPS UP", W / 2, 700, 50, GAS, seg(t, T_MAGMA - 0.4, T_MAGMA), wt_="Black")
    cap(c, "GAS FROM BELOW", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def bottle(c, x, y, s, a=1.0):
    p = poly((x - s * 0.35, y + s), (x - s * 0.35, y - s * 0.2), (x - s * 0.12, y - s * 0.6), (x - s * 0.12, y - s),
             (x + s * 0.12, y - s), (x + s * 0.12, y - s * 0.6), (x + s * 0.35, y - s * 0.2), (x + s * 0.35, y + s))
    fill(c, p, (80, 200, 140), 0.25 * a); stroke(c, p, (110, 230, 170), 4, a, 0.5)
    for i in range(7):
        c.drawCircle(x - s * 0.2 + (i % 3) * s * 0.2, y + s * 0.8 - i * s * 0.18, 5,
                     skia.Paint(AntiAlias=True, Color=col(WHITE, a * 0.8)))


def sc_soda(c, t):
    stage(c, t, ground=False)
    valley(c); lake_bowl(c, 1.0, 1.0, t)
    if t >= T_SODA - 0.3:
        a = seg(t, T_SODA - 0.3, T_SODA + 0.1)
        bottle(c, 900, 1260, 130, a)
        text(c, "PRESSURISED, LIKE SODA", W / 2, 700, 46, GOLD, a, wt_="Black")
    cap(c, "TRAPPED IN THE DEEP", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def cloud(c, x, y, s, a=1.0):
    for dx, dy, r in ((-0.6, 0.1, 0.45), (-0.2, -0.2, 0.55), (0.3, -0.1, 0.5), (0.7, 0.15, 0.4), (0.05, 0.2, 0.5)):
        fill(c, circle(x + dx * s, y + dy * s, r * s), GAS, 0.55 * a)


def sc_burp(c, t):
    stage(c, t, ground=False)
    valley(c); lake_bowl(c, 1.0, 1.0 - seg(t, T_BURP, T_BURP + 0.5), t)
    if t >= T_BURP - 0.1:
        k = seg(t, T_BURP - 0.1, T_BURP + 1.2)
        cloud(c, 540, 900 - 200 * eout(k), 120 + 220 * eout(k), k)
        text(c, "LIMNIC ERUPTION", W / 2, 1380, 56, GOLD, seg(t, T_BURP, T_BURP + 0.3), wt_="Black")
    cap(c, "THE LAKE BURPED", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_heavy(c, t):
    stage(c, t, ground=False)
    valley(c)
    for x, y in ((150, 1000), (230, 960), (900, 990), (980, 1040)):
        house(c, x, y, 26, 1.0)
    k = seg(t, S[4] + 0.1, S[5] - 0.2)
    cloud(c, 540 - 330 * k, 820 + 130 * k, 140, 1.0)
    cloud(c, 540 + 330 * k, 820 + 130 * k, 140, 1.0)
    if t >= T_HEAVY:
        text(c, "CO₂ IS HEAVIER THAN AIR", W / 2, 640, 46, GAS, seg(t, T_HEAVY, T_HEAVY + 0.3), wt_="Black")
        text(c, "IT FLOWED DOWNHILL", W / 2, 1360, 46, RED, seg(t, T_HEAVY + 0.4, T_HEAVY + 0.7), wt_="Black")
    cap(c, "A RIVER OF GAS", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_pipes(c, t):
    stage(c, t, ground=False)
    valley(c); lake_bowl(c, 1.0, 0.25, t)
    if t >= T_PIPE - 0.2:
        a = seg(t, T_PIPE - 0.2, T_PIPE + 0.2)
        stroke(c, line((540, 1100), (540, 760)), WHITE, 10, a, 0.4)
        for i in range(10):
            ph = ((t - T_PIPE) * 1.2 + i / 10) % 1.0
            ang = -math.pi / 2 + (i - 4.5) * 0.12
            c.drawCircle(540 + math.cos(ang) * 200 * ph, 760 + math.sin(ang) * 200 * ph + 260 * ph * ph, 8,
                         skia.Paint(AntiAlias=True, Color=col(GAS, a * (1 - ph))))
        text(c, "DEGASSING PIPES", W / 2, 1380, 54, CYAN, a, wt_="Black")
        text(c, "LET THE GAS OUT SLOWLY", W / 2, 1450, 38, WHITE, seg(t, T_PIPE + 0.3, T_PIPE + 0.6), wt_="ExtraBold")
    cap(c, "DEFUSING THE LAKE", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_magma), (S[2] - 0.04, sc_soda), (S[3] - 0.04, sc_burp),
          (S[4] - 0.04, sc_heavy), (S[5] - 0.04, sc_pipes)]


def cues():
    c = [(0.02, "open"), (T_SOUND, "hush"), (S[1] - 0.04, "cut"), (T_MAGMA, "whoosh"), (S[2] - 0.04, "cut"),
         (T_SODA, "ding"), (S[3] - 0.04, "cut"), (T_BURP, "land"), (S[4] - 0.04, "cut"), (T_HEAVY, "ding"),
         (S[5] - 0.04, "cut"), (T_PIPE, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(T_BURP - 0.6, T_BURP), hush=(T_SOUND - 0.1, T_SOUND + 0.5),
    sheet=[0.8, T_SOUND + 0.4, T_MAGMA + 0.6, T_SODA + 0.5, T_BURP + 0.8, T_HEAVY + 1.0, T_PIPE + 0.8])
