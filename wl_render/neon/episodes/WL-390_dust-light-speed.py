# -*- coding: utf-8 -*-
"""WL-390 "What If a Speck of Dust Hit You at Light Speed?" -- Apr 22 2027, B slot. Neon kit episode.

Spine: hook (1 mg speck at 99% of light speed hits like ~130 t of TNT) -> at normal speeds it wouldn't sting ->
near light speed energy explodes: at 0.99c gamma ~7.09, kinetic energy = (gamma-1) mc^2 ~ 6.1x its whole mass-energy ->
~5.5x10^11 J (about 550 billion joules) in one spot -> why fast starships need a front shield -> payoff: space isn't
empty; at light speed even dust is a bomb. Slate numbers checked: 1e-6 kg * 9e16 * 6.09 = 5.48e11 J / 4.184e9 = 131 t TNT.
"""
SPEC = {
    "id": "WL-390", "slug": "dust-light-speed",
    "title": "What If a Speck of Dust Hit You at Light Speed? 💥",
    "lines": ["A speck of dust weighing one milligram, hitting you at ninety nine percent of light speed, would blast like a hundred and thirty tons of TNT.",
              "At normal speeds, that speck wouldn't even sting.",
              "But near light speed, energy shoots up. At ninety nine percent, the speck packs six times more energy than its own E equals m c squared.",
              "That's about five hundred and fifty billion joules, all in one spot.",
              "So any future starship that fast would need a thick shield at the front.",
              "Space is never empty. At light speed, even dust is a bomb.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": ["Relativistic kinetic energy KE = (gamma - 1) m c^2; at v = 0.99c, gamma = 7.09 -> KE = 6.09 mc^2",
                "m = 1 mg = 1e-6 kg: mc^2 = 9.0e10 J -> KE = 5.48e11 J; 1 t TNT = 4.184e9 J -> ~131 t TNT",
                "Interstellar dust impacts are the main hazard for relativistic probes; shields needed (e.g. Hoang et al. 2017, ApJ, Breakthrough Starshot)"],
    "next_tease": "WHERE CAN YOU TOUCH TWO CONTINENTS AT ONCE?",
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


T_MG = CW("milligram", S[0], S[0] + 1.6)
T_99 = CW("99", S[0], S[0] + 3.4)
T_BLAST = CW("blast", S[0] + 4.0, S[0] + 5.8)
T_TNT = CW("tnt", S[0] + 6.0, S[0] + 8.3)
T_NORM = CW("normal", S[1], S[1] + 0.2)
T_STING = CW("sting", S[1] + 1.0, S[1] + 2.3)
T_SHOOT = CW("shoots", S[2], S[2] + 1.6)
T_6 = CW("6", S[2] + 3.0, S[2] + 5.0)
T_EMC = CW("squared", S[2] + 6.0, S[2] + 8.4)
T_550 = CW("550", S[3], S[3] + 0.4)
T_JOU = CW("joules", S[3], S[3] + 1.9)
T_SPOT = CW("spot", S[3] + 2.5, S[3] + 3.6)
T_SHIP = CW("starship", S[4], S[4] + 0.5)
T_SHIELD = CW("shield", S[4] + 2.0, S[4] + 2.9)
T_EMPTY = CW("empty", S[5], S[5] + 0.7)
T_BOMB = CW("bomb", S[5] + 2.5, S[5] + 3.6)

SPK = (255, 120, 220); ENER = (255, 180, 60); BLUE = (120, 170, 255)


def speck(c, x, y, t, r=7, a=1.0, trail=0.0, ang=0.0):
    if trail > 0:
        dx, dy = math.cos(ang), math.sin(ang)
        stroke(c, line((x - dx * trail, y - dy * trail), (x, y)), SPK, 10, 0.4 * a, 1.6)
        stroke(c, line((x - dx * trail * 0.5, y - dy * trail * 0.5), (x, y)), WHITE, 3, 0.9 * a, 0.8)
    glow_blob(c, x, y, r * 6, SPK, 0.5 * a)
    fill(c, circle(x, y, r), WHITE, a)


def blast(c, x, y, t, t0, R=520):
    if t < t0: return
    k = seg(t, t0, t0 + 0.7)
    glow_blob(c, x, y, R * eout(k) * 1.3, ENER, 0.6 * (1 - k * 0.6))
    fill(c, circle(x, y, R * 0.45 * eout(k)), (255, 240, 200), 0.85 * (1 - k))
    for i in range(3):
        ring(c, x, y, t, t0 + i * 0.12, R * (0.6 + 0.25 * i), ENER, 0.7)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, -0.4, T_BLAST)
    x, y = lerp(220, 640, ein(k)), lerp(780, 1240, ein(k))
    watt(c, 720, 1500, 1.1, t, look=-0.9, fear=seg(t, T_99, T_99 + 0.3) * (1 - seg(t, T_BLAST, T_BLAST + 0.2)))
    if t < T_BLAST:
        speck(c, x, y, t, 7, 1.0, 140 + 400 * k, math.atan2(560, 500))
        text(c, "1 mg", x - 70, y + 40, 44, SPK, 1.0, wt_="ExtraBold")
        text(c, "99% OF LIGHT SPEED", W / 2, 1720, 54, BLUE, seg(t, T_99 - 0.2, T_99 + 0.1))
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_BLAST, 22, 0.5), t):
        blast(c, 660, 1260, t, T_BLAST)
    if t >= T_TNT - 0.8:
        text(c, "≈ 130 t OF TNT", W / 2, 1720, 82, ENER, seg(t, T_TNT - 0.8, T_TNT - 0.5))
    cap(c, "ONE SPECK OF DUST", t, -0.4, S[1] - 0.08, 300, 92, WHITE)
    cap(c, "AT LIGHT SPEED", t, -0.4, S[1] - 0.08, 428, 104, SPK)


def sc_slow(c, t):
    stage(c, t)
    watt(c, 600, G, 1.4, t, look=-0.6)
    k = seg(t, S[1], T_STING - 0.1)
    x = lerp(120, 520, k); y = lerp(820, 960, k)
    if t < T_STING - 0.1: speck(c, x, y, t, 6, 1.0, 40)
    else: fill(c, circle(520 - 60 * seg(t, T_STING - 0.1, T_STING + 0.6), 960 + 300 * ein(seg(t, T_STING - 0.1, T_STING + 0.6)), 6), WHITE, 1.0)
    text(c, "*tink*", 420, 880, 46, WHITE, seg(t, T_STING - 0.1, T_STING + 0.1) * (1 - seg(t, T_STING + 0.6, T_STING + 0.9)), wt_="ExtraBold")
    text(c, "AT NORMAL SPEED", W / 2, 1500, 56, BLUE, seg(t, T_NORM - 0.1, T_NORM + 0.2))
    cap(c, "NOT EVEN A STING", t, S[1], S[2] - 0.08, 330, 100, WHITE)


GX0, GX1, GY0, GY1 = 160, 940, 1500, 640       # energy graph: x = speed 0..c, y = KE / mc^2 0..7


def gx(b): return GX0 + (GX1 - GX0) * b
def gy(e): return GY0 + (GY1 - GY0) * e / 7.0


def ke(b): return 1 / math.sqrt(1 - b * b) - 1


def sc_curve(c, t):
    stage(c, t, ground=False)
    stroke(c, poly((GX0, GY1 - 30), (GX0, GY0), (GX1 + 30, GY0), close=False), WHITE, 5, 0.9, 0.3)
    stroke(c, line((gx(1.0), GY0), (gx(1.0), GY1 - 30)), RED, 3, 0.8, 0.4, dash=[14, 10])
    text(c, "LIGHT SPEED", gx(1.0) - 30, GY0 + 50, 34, RED, 1.0, wt_="ExtraBold")
    text(c, "SPEED →", W / 2 - 80, GY0 + 50, 34, DIM, 1.0, wt_="ExtraBold")
    text(c, "ENERGY", GX0 + 40, GY1 - 70, 34, DIM, 1.0, wt_="ExtraBold")
    k = seg(t, S[2] + 0.1, T_6 - 0.1)
    bmax = 0.99 * eout(k)
    p = skia.Path(); n = 140
    for i in range(n + 1):
        b = bmax * i / n
        (p.moveTo if i == 0 else p.lineTo)(gx(b), gy(min(7.2, ke(b))))
    if bmax > 0.01: stroke(c, p, ENER, 8, 1.0, 1.0)
    fill(c, circle(gx(bmax), gy(ke(bmax)), 14), WHITE, 1.0)
    if t >= T_SHOOT - 0.1:
        text(c, "SHOOTS UP", 520, 1150, 54, ENER, seg(t, T_SHOOT - 0.1, T_SHOOT + 0.2) * (1 - seg(t, T_6 - 0.3, T_6)))
    if t >= T_6 - 0.2:
        a = seg(t, T_6 - 0.2, T_6 + 0.1)
        text(c, "99%: × 6", 560, gy(6.1) + 10, 80, ENER, a)
        text(c, "ITS OWN E = mc²", 560, gy(6.1) + 100, 50, WHITE, seg(t, T_EMC - 0.6, T_EMC - 0.3), wt_="ExtraBold")
    cap(c, "ENERGY EXPLODES", t, S[2], S[3] - 0.08, 330, 100, WHITE)


def crate(c, x, y, s, a):
    p = poly((x - s, y - s), (x + s, y - s), (x + s, y + s), (x - s, y + s))
    fill(c, p, RED, 0.35 * a); stroke(c, p, RED, 2.5, a, 0.4)


def sc_joules(c, t):
    stage(c, t, ground=False)
    v = 550e9 * eout(seg(t, S[3], T_JOU + 0.2))
    text(c, "{:,} J".format(int(round(v / 1e9)) * 10 ** 9), W / 2, 640, 74, ENER, 1.0)
    k = seg(t, T_JOU, T_SPOT + 0.3)
    n = int(130 * eout(k))
    for i in range(n):                                          # 130 crates = 130 tonnes of TNT
        r, q = divmod(i, 10)
        crate(c, 225 + q * 70, 800 + r * 62, 26, 1.0)
    text(c, "= 130 TONNES OF TNT", W / 2, 1700, 60, RED, seg(t, T_JOU + 0.2, T_JOU + 0.5))
    text(c, "1 BOX = 1 TONNE", W / 2, 1780, 38, DIM, seg(t, T_JOU + 0.4, T_JOU + 0.7), wt_="ExtraBold")
    cap(c, "550 BILLION JOULES", t, S[3], S[4] - 0.08, 330, 90, WHITE)


def ship(c, x, y, s, t, a=1.0, shield=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = skia.Path(); body.moveTo(160, 0); body.cubicTo(110, -40, -80, -46, -200, -40); body.lineTo(-230, -70)
    body.lineTo(-260, -70); body.lineTo(-240, -30); body.lineTo(-240, 30); body.lineTo(-260, 70); body.lineTo(-230, 70)
    body.lineTo(-200, 40); body.cubicTo(-80, 46, 110, 40, 160, 0); body.close()
    fill(c, body, (40, 60, 120), 0.8 * a); stroke(c, body, BLUE, 4 / s, a, 0.7)
    for i in range(3): fill(c, circle(-60 + i * 60, -6, 9), CYAN, 0.8 * a)
    glow_blob(c, -270, 0, 90, CYAN, 0.4 * a)
    if shield > 0:
        sp = skia.Path(); sp.addArc(skia.Rect.MakeLTRB(170, -150, 290, 150), -80, 160)
        stroke(c, sp, GOLD, 22 / s, shield * a, 1.0)
    c.restore()


def sc_ship(c, t):
    stage(c, t * 6, ground=False)
    sh = seg(t, T_SHIELD - 0.2, T_SHIELD + 0.2)
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        ship(c, 430, 1050, 1.5, t, 1.0, sh)
        rs = np.random.RandomState(3)
        for i in range(10):                                   # dust streaming at the ship
            ph = (t * 1.3 + rs.rand()) % 1.0
            y = 1050 + rs.uniform(-160, 160)
            x = lerp(W + 40, 860 if sh > 0.5 else 520, ph)
            speck(c, x, y, t, 4, 0.9, 120, math.pi)
            if ph > 0.9 and sh > 0.5: ring(c, 860, y, ph, 0.9, 50, GOLD, 0.1)
    text(c, "THICK FRONT SHIELD", W / 2, 1460, 60, GOLD, sh)
    text(c, "FUTURE STARSHIP", W / 2, 760, 48, BLUE, seg(t, T_SHIP - 0.2, T_SHIP + 0.1), wt_="ExtraBold")
    cap(c, "SHIELDS UP", t, S[4], S[5] - 0.08, 330, 116, WHITE)


def sc_bomb(c, t):
    stage(c, t, ground=False)
    rs = np.random.RandomState(11)
    for i in range(46):
        x = (rs.rand() * W + t * 20 * (0.5 + rs.rand())) % W; y = 520 + rs.rand() * 1300
        if 900 < y < 1200: y += 330
        b = seg(t, T_BOMB - 0.1 + rs.rand() * 0.3, T_BOMB + 0.2 + rs.rand() * 0.3)
        speck(c, x, y, t, 3 + 3 * b, 0.6 + 0.4 * b)
        if b > 0: glow_blob(c, x, y, 70 * b, ENER, 0.5 * b * (1 - seg(t, T_BOMB + 0.6, T_BOMB + 1.2)))
    text(c, "SPACE IS NEVER EMPTY", W / 2, 1000, 62, WHITE, seg(t, T_EMPTY - 0.3, T_EMPTY))
    if t >= T_BOMB - 0.1:
        text(c, "EVEN DUST IS A BOMB", W / 2, 1120, 66, ENER, seg(t, T_BOMB - 0.1, T_BOMB + 0.2))
    cap(c, "AT LIGHT SPEED...", t, S[5], S[6] - 0.02, 330, 100, SPK)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_slow), (S[2] - 0.04, sc_curve), (S[3] - 0.04, sc_joules),
          (S[4] - 0.04, sc_ship), (S[5] - 0.04, sc_bomb)]


def cues():
    return sorted([(0.02, "open"), (T_BLAST, "drop"), (T_TNT, "ding"), (S[1] - 0.04, "cut"), (T_STING, "pick"),
                   (S[2] - 0.04, "cut"), (T_6, "land"), (S[3] - 0.04, "cut"), (T_SPOT, "ding"), (S[4] - 0.04, "cut"),
                   (T_SHIELD, "ding2"), (S[5] - 0.04, "cut"), (T_BOMB, "drop")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "G"), (S[5], END + 1, "Em")],
    riser=(T_99, T_BLAST), hush=(T_STING - 0.05, T_STING + 0.5),
    sheet=[0.0, T_99 + 0.3, T_BLAST + 0.2, T_TNT + 0.3, T_STING + 0.3, T_SHOOT + 0.3, T_EMC + 0.3, T_JOU + 0.4,
           T_SPOT + 0.6, T_SHIELD + 0.5, T_EMPTY + 0.2, T_BOMB + 0.4])
