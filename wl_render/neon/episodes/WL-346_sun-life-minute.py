# -*- coding: utf-8 -*-
"""WL-346 "What If You Watched the Sun's Whole Life in One Minute?" -- Mar 31 2027, B slot. Neon kit episode.

Spine: hook (squeeze the Sun's life into a minute: all human history lasts ~2 ms) -> scale (10 Gyr in 60 s,
1 s ~ 1.7e8 yr) -> dinosaurs ~1 s -> now: second ~28 -> end of the minute: red giant swallows Mercury and
Venus -> puffs off a planetary nebula, leaves an Earth-sized white dwarf (no supernova for a star this small).
Slate said "blow itself apart"; corrected (Sun-mass stars don't go supernova). Teases April opener.
"""
SPEC = {
    "id": "WL-346", "slug": "sun-life-minute",
    "title": "What If You Watched the Sun's Whole Life in One Minute?",
    "lines": ["Squeeze the Sun's life into one minute, and all of human history flashes by in two thousandths of a second.", 'The Sun shines for about ten billion years, so each second is around a hundred and seventy million years.', "The dinosaurs' whole reign? About one second.", "Right now, we're near second twenty-eight. Almost halfway.", 'At the end of the minute, it swells into a red giant, swallowing Mercury and Venus.', 'Then it puffs off its outer layers and fades to a white dwarf the size of Earth.', 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Sun main-sequence lifetime ~10 Gyr; age 4.6 Gyr -> 27.6 s of 60 s', '60 s <-> 1e10 yr: 1 s ~ 1.7e8 yr; Homo sapiens ~3e5 yr -> ~1.8 ms; non-avian dinosaurs ~165 Myr -> ~1 s', 'Red giant phase engulfs Mercury and Venus (Schroder & Smith 2008); ends as planetary nebula + white dwarf ~Earth-sized, no supernova'],
    "next_tease": "WHERE IS EARTH'S BIGGEST WATERFALL?",
}

import os, sys, math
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


T_MIN = CW("minute", S[0], S[0] + 2.0)
T_HIST = CW("history", S[0], S[0] + 3.4)
T_FLASH = CW("flashes", S[0], S[0] + 4.2)
T_BIL = CW("billion", S[1], S[1] + 2.0)
T_SEC = CW("second", S[1] + 2.0, S[1] + 3.6)
T_DINO = CW("dinosaurs", S[2], S[2] + 0.4)
T_ONE = CW("one", S[2], S[2] + 2.2)
T_NOW = CW("now", S[3], S[3] + 0.6)
T_HALF = CW("halfway", S[3], S[3] + 2.6)
T_GIANT = CW("giant", S[4], S[4] + 2.4)
T_MERC = CW("mercury", S[4], S[4] + 3.6)
T_PUFF = CW("puffs", S[5], S[5] + 0.4)
T_DWARF = CW("dwarf", S[5], S[5] + 3.2)

SUN = (255, 200, 70)
RG = (255, 90, 60)
X0, X1, BY = 110, 970, 1160          # the one-minute timeline


def xs(sec): return X0 + (X1 - X0) * sec / 60.0


def sun(c, x, y, r, t, a=1.0, color=SUN):
    glow_blob(c, x, y, r * 2.2, color, 0.35 * a)
    fill(c, circle(x, y, r), color, a)
    fill(c, circle(x - r * 0.3, y - r * 0.3, r * 0.45), (255, 240, 190), 0.35 * a)


def timeline(c, t, a=1.0, fillto=None):
    stroke(c, line((X0, BY), (X1, BY)), WHITE, 6, 0.8 * a, 0.5)
    for sec in range(0, 61, 10):
        stroke(c, line((xs(sec), BY - 18), (xs(sec), BY + 18)), WHITE, 3, 0.7 * a, 0.2)
        text(c, "%d s" % sec, xs(sec), BY + 60, 32, DIM, a, wt_="ExtraBold")
    if fillto is not None and fillto > 0:
        stroke(c, line((X0, BY), (xs(fillto), BY)), GOLD, 10, a, 0.9)


def stopwatch(c, x, y, r, frac, a=1.0):
    stroke(c, circle(x, y, r), WHITE, 6, a, 0.6)
    fill(c, poly((x - 22, y - r - 10), (x + 22, y - r - 10), (x + 22, y - r - 34), (x - 22, y - r - 34)), WHITE, 0.8 * a)
    ang = -math.pi / 2 + 2 * math.pi * frac
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.85, y + math.sin(ang) * r * 0.85)), GOLD, 6, a, 0.8)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sun(c, 300, 860, 150, t, seg(t, 0.05, 0.4))
    stopwatch(c, 790, 860, 170, clamp((t - 0.3) / 6.5), seg(t, 0.1, 0.5))
    if t >= T_MIN:
        text(c, "THE SUN'S LIFE = 1 MINUTE", W / 2, 1180, 50, GOLD, seg(t, T_MIN, T_MIN + 0.3))
    if t >= T_FLASH:
        text(c, "ALL HUMAN HISTORY:", W / 2, 1360, 46, WHITE, seg(t, T_FLASH, T_FLASH + 0.3))
        text(c, "≈ 0.002 s", W / 2, 1450, 84, CYAN, seg(t, T_FLASH + 0.1, T_FLASH + 0.4))
    cap(c, "THE SUN IN ONE MINUTE", t, 0.1, S[1] - 0.08, 330, 76, WHITE)


def sc_scale(c, t):
    stage(c, t, ground=False)
    timeline(c, t, 1.0, 60 * seg(t, S[1] + 0.2, T_BIL + 0.6))
    sun(c, X0, BY - 160, 60, t, 1.0)
    if t >= T_BIL:
        text(c, "~10¹⁰ YEARS OF SUNSHINE", W / 2, 760, 54, GOLD, seg(t, T_BIL, T_BIL + 0.3))
    if t >= T_SEC:
        text(c, "1 SECOND ≈ 1.7 × 10⁸ YEARS", W / 2, 1420, 52, WHITE, seg(t, T_SEC, T_SEC + 0.3))
    cap(c, "60 SECONDS = 10 BILLION YEARS", t, S[1], S[2] - 0.08, 330, 62, WHITE)


def bracket(c, s0, s1, y, label, color, a=1.0, above=True):
    x0, x1 = xs(s0), xs(s1)
    d = -1 if above else 1
    p = poly((x0, y), (x0, y + d * 30), (x1, y + d * 30), (x1, y), close=False)
    stroke(c, p, color, 5, a, 0.7)
    text(c, label, (x0 + x1) / 2, y + d * 90, 46, color, a)


def sc_dino(c, t):
    stage(c, t, ground=False)
    timeline(c, t, 1.0, 27.6)
    k = seg(t, T_DINO, T_DINO + 0.3)
    fill(c, poly((xs(26.2), BY - 14), (xs(27.2), BY - 14), (xs(27.2), BY + 14), (xs(26.2), BY + 14)), (120, 230, 140), k)
    bracket(c, 26.2, 27.2, BY - 40, "DINOSAURS", (120, 230, 140), k)
    if t >= T_ONE:
        text(c, "≈ 1 SECOND", W / 2, 760, 80, (120, 230, 140), seg(t, T_ONE, T_ONE + 0.3))
        text(c, "(~1.65 × 10⁸ YEARS)", W / 2, 850, 40, DIM, seg(t, T_ONE + 0.1, T_ONE + 0.4), wt_="ExtraBold")
    cap(c, "THE DINOSAURS' WHOLE REIGN", t, S[2], S[3] - 0.08, 330, 66, WHITE)


def sc_now(c, t):
    stage(c, t, ground=False)
    timeline(c, t, 1.0, 27.6)
    x = xs(27.6)
    if t >= T_NOW - 0.2:
        a = seg(t, T_NOW - 0.2, T_NOW + 0.2)
        fill(c, poly((x, BY - 30), (x - 26, BY - 80), (x + 26, BY - 80)), CYAN, a)
        text(c, "YOU ARE HERE", x, BY - 140, 50, CYAN, a)
        text(c, "~27.6 s", x, BY - 210, 64, WHITE, a)
    if t >= T_HALF:
        text(c, "ALMOST HALFWAY", W / 2, 1420, 60, GOLD, seg(t, T_HALF, T_HALF + 0.3))
    sun(c, W / 2, 640, 90, t, 1.0)
    cap(c, "WE'RE NEAR SECOND 28", t, S[3], S[4] - 0.08, 330, 74, WHITE)


def orbit(c, r, a, color):
    stroke(c, circle(W / 2, 960, r), color, 3, 0.6 * a, 0.3, dash=[10, 10])


def sc_giant(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, S[4] + 0.3, T_MERC + 0.8))
    r = lerp(40, 300, k)
    col_ = tuple(int(lerp(SUN[i], RG[i], k)) for i in range(3))
    orbit(c, 120, 1.0, DIM); orbit(c, 220, 1.0, DIM); orbit(c, 320, 1.0, CYAN)
    sun(c, W / 2, 960, r, t, 1.0, col_)
    for (rr, nm, cc, ang) in ((120, "MERCURY", (200, 200, 200), 0.4), (220, "VENUS", (240, 200, 140), 2.2), (320, "EARTH", (90, 160, 255), 4.4)):
        if r > rr - 10 and nm != "EARTH": continue
        px, py = W / 2 + math.cos(ang + t * 0.3) * rr, 960 + math.sin(ang + t * 0.3) * rr
        fill(c, circle(px, py, 14), cc, 1.0)
        text(c, nm, px, py - 40, 30, cc, 1.0, wt_="ExtraBold")
    if t >= T_GIANT:
        text(c, "RED GIANT", W / 2, 1420, 76, RG, seg(t, T_GIANT, T_GIANT + 0.3))
    if t >= T_MERC + 0.6:
        text(c, "MERCURY & VENUS: SWALLOWED", W / 2, 1510, 40, WHITE, seg(t, T_MERC + 0.6, T_MERC + 0.9), wt_="ExtraBold")
    cap(c, "THE END OF THE MINUTE", t, S[4], S[5] - 0.08, 330, 74, WHITE)


def sc_dwarf(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_PUFF, T_PUFF + 1.6))
    for i in range(3):                                   # the shell drifting off (planetary nebula)
        rr = lerp(240, 360, k) + i * 22
        stroke(c, circle(W / 2, 900, rr), [PINK, RG, CYAN][i], 8, (1 - k * 0.5) * 0.8, 1.0)
    fill(c, circle(W / 2, 900, lerp(260, 0, k)), RG, 0.6 * (1 - k))
    glow_blob(c, W / 2, 900, 120, WHITE, 0.4)
    fill(c, circle(W / 2, 900, 22), WHITE, 1.0)
    if t >= T_PUFF:
        text(c, "PLANETARY NEBULA", W / 2, 470, 42, PINK, seg(t, T_PUFF, T_PUFF + 0.3))
    if t >= T_DWARF - 0.2:
        a = seg(t, T_DWARF - 0.2, T_DWARF + 0.2)
        text(c, "WHITE DWARF", W / 2, 1460, 70, WHITE, a)
        fill(c, circle(W / 2 - 90, 1580, 22), WHITE, a)
        fill(c, circle(W / 2 + 90, 1580, 23), (90, 160, 255), a)
        text(c, "≈", W / 2, 1580, 50, WHITE, a)
        text(c, "EARTH-SIZED", W / 2, 1660, 40, DIM, a, wt_="ExtraBold")
    cap(c, "NO EXPLOSION. IT FADES.", t, S[5], S[6] - 0.02, 330, 74, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_scale), (S[2] - 0.04, sc_dino), (S[3] - 0.04, sc_now),
          (S[4] - 0.04, sc_giant), (S[5] - 0.04, sc_dwarf)]


def cues():
    return sorted([(0.02, "open"), (T_FLASH, "ding"), (S[1] - 0.04, "cut"), (T_SEC, "land"), (S[2] - 0.04, "cut"),
                   (T_ONE, "ding"), (S[3] - 0.04, "cut"), (T_HALF, "ding"), (S[4] - 0.04, "cut"), (T_GIANT, "land"),
                   (S[5] - 0.04, "cut"), (T_DWARF, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_GIANT - 0.8, T_GIANT + 0.1), hush=(T_DWARF - 0.1, T_DWARF + 0.5),
    sheet=[0.0, T_FLASH + 0.6, T_SEC + 0.6, T_ONE + 0.6, T_HALF + 0.5, T_GIANT + 0.5, T_MERC + 1.0, T_DWARF + 0.6])
