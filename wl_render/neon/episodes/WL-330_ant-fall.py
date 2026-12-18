# -*- coding: utf-8 -*-
"""WL-330 "What If You Were Ant-Sized and Fell Off a Tower?" — Mar 23 2027, B slot. SEQUEL to WL-118 (shrink to
an ant). Neon kit episode.

Spine: hook (ant-sized, you could fall off a skyscraper and walk away) -> a person tops out near 200 km/h ->
an ant tops out at a few m/s, jogging speed -> shrink anything and weight (L^3) drops faster than surface (L^2)
-> drag wins: the square-cube law -> value: tiny turns a deadly fall into a soft landing. Follow + UP NEXT.
Haldane, "On Being the Right Size" (1926).
"""
SPEC = {'id': 'WL-330', 'slug': 'ant-fall', 'title': 'What If You Were Ant-Sized and Fell Off a Tower?', 'lines': ['Shrink to the size of an ant, and you could fall off a skyscraper and walk away.', 'A falling person tops out near two hundred kilometres an hour.', 'An ant tops out at just a few metres a second, about jogging speed.', 'Shrink anything, and its weight drops much faster than its surface.', "So air drag wins, and the landing barely hurts. It's the square cube law.", 'Being tiny turns a deadly fall into a soft landing.', 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ["Sequel to WL-118 (shrink to an ant). Haldane, 'On Being the Right Size' (1926): a mouse dropped down a mine shaft walks away", 'Human terminal velocity (belly-down) ~55 m/s ~ 200 km/h', 'Insects reach terminal speeds of only a few m/s: weight ~ L^3, drag area ~ L^2 (square-cube law)'], 'next_tease': "WHY ISN'T THE DARK SIDE OF THE MOON DARK?"}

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


T_WALK = CW("walk", S[0], S[0] + 3.0)
T_200 = CW("kilomet", S[1], S[1] + 2.2)
T_ANT = CW("ant", S[2], S[2] + 0.3)
T_JOG = CW("jogging", S[2], S[2] + 2.6)
T_WEIGHT = CW("weight", S[3], S[3] + 1.2)
T_SURF = CW("surface", S[3], S[3] + 2.4)
T_DRAG = CW("drag", S[4], S[4] + 0.6)
T_LAW = CW("square", S[4], S[4] + 2.6)
T_SOFT = CW("soft", S[5], S[5] + 2.0)

GREEN = (110, 240, 140)
ANTC = (210, 120, 70)
TX, TTOP, TBOT = 300, 560, 1500     # tower


def tower(c, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(TX - 110, TTOP, TX + 110, TBOT))
    fill(c, p, (60, 80, 140), 0.18 * a); stroke(c, p, (120, 150, 220), 4, a, 0.4)
    stroke(c, line((TX, TTOP), (TX, TTOP - 80)), (120, 150, 220), 4, a, 0.4)
    for r in range(14):
        for k in range(4):
            x = TX - 80 + k * 53; y = TTOP + 30 + r * 66
            c.drawRect(skia.Rect.MakeXYWH(x - 14, y, 28, 36), skia.Paint(Color=col((150, 180, 255), 0.25 * a)))
    stroke(c, line((-40, TBOT), (W + 40, TBOT)), DIM, 4, a, 0.6)


def ant(c, x, y, s, t, a=1.0, color=ANTC):
    """side-view ant facing right: head, thorax, big gaster, six jointed legs, elbowed antennae"""
    if a <= 0: return
    P = lambda: skia.Paint(AntiAlias=True, Color=col(color, a))
    c.drawOval(skia.Rect.MakeXYWH(x - 70 * s, y - 26 * s, 62 * s, 46 * s), P())          # gaster
    c.drawOval(skia.Rect.MakeXYWH(x - 12 * s, y - 16 * s, 40 * s, 22 * s), P())          # thorax
    c.drawCircle(x + 40 * s, y - 12 * s, 15 * s, P())                                     # head
    stroke(c, line((x - 10 * s, y - 2 * s), (x - 4 * s, y - 4 * s)), color, 6 * s, a, 0.2)  # waist
    ph = math.sin(t * 14) * 6 * s
    for i, lx in enumerate((x - 4 * s, x + 8 * s, x + 20 * s)):
        d = (i - 1) * 16 * s + (ph if i % 2 else -ph)
        stroke(c, line((lx, y), (lx + d * 0.6, y + 16 * s), (lx + d, y + 34 * s)), color, 3.5 * s, a, 0.2)
    stroke(c, line((x + 48 * s, y - 22 * s), (x + 58 * s, y - 44 * s), (x + 76 * s, y - 36 * s)), color, 3 * s, a, 0.2)


def dial(c, x, y, r, frac, label, sub, color, a=1.0):
    if a <= 0: return
    arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 180, 180)
    stroke(c, arc, DIM, 10, a, 0.3)
    k = skia.Path(); k.addArc(skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), 180, 180 * frac)
    stroke(c, k, color, 12, a, 0.9)
    ang = math.radians(180 + 180 * frac)
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.85, y + math.sin(ang) * r * 0.85)), WHITE, 7, a, 0.5)
    c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    text(c, label, x, y + 70, 64, color, a, wt_="Black")
    text(c, sub, x, y + 130, 32, WHITE, a, wt_="ExtraBold")


def faller(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.rotate(170 + 8 * math.sin(t * 3)); c.translate(-x, -y)
    N.character(c, x, y, s, t, a, fear=1.0)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    tower(c, 1.0)
    # a tiny you drifting down beside the tower, then walking off
    land = T_WALK - 0.1
    k = seg(t, 0.0, land)
    y = lerp(TTOP + 40, TBOT - 4, smooth(k))
    if t < land:
        ant(c, TX + 220, y, 0.9, t, 1.0)
        for i in range(3):
            stroke(c, line((TX + 200 + i * 20, y - 60 - i * 18), (TX + 200 + i * 20, y - 120 - i * 18)), WHITE, 3, 0.5, 0.3)
    else:
        ant(c, TX + 220 + (t - land) * 160, TBOT - 4 - 30 * 0.9, 0.9, t, 1.0)
        text(c, "...AND WALK AWAY", 700, 1200, 52, GREEN, seg(t, land, land + 0.4), wt_="Black")
    text(c, "ANT-SIZED YOU", 800, 900, 44, ANTC, 1.0, wt_="Black")
    cap(c, "FALL OFF A SKYSCRAPER?", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def sc_human(c, t):
    stage(c, t, ground=False)
    faller(c, 280, 760 + 120 * seg(t, S[1], S[2]), 1.5, t, 1.0)
    for i in range(5):
        stroke(c, line((200 + i * 40, 520 - i * 10), (200 + i * 40, 620 - i * 10)), WHITE, 3, 0.4, 0.3)
    fr = 0.92 * eout(seg(t, S[1] + 0.1, T_200 + 0.3))
    dial(c, 740, 980, 190, fr, "~200 km/h", "A FALLING PERSON", RED, seg(t, S[1], S[1] + 0.3))
    cap(c, "A PERSON: ~200 km/h", t, S[1], S[2] - 0.08, 300, 64, RED)


def sc_ant(c, t):
    stage(c, t, ground=False)
    ant(c, 260, 900 + 60 * seg(t, S[2], S[3]), 2.2, t, 1.0)
    fr = 0.06 * eout(seg(t, S[2] + 0.1, T_JOG))
    dial(c, 740, 980, 190, max(0.02, fr), "A FEW m/s", "AN ANT", GREEN, seg(t, S[2], S[2] + 0.3))
    if t >= T_JOG:
        text(c, "= JOGGING SPEED", 740, 1260, 46, WHITE, seg(t, T_JOG, T_JOG + 0.4), wt_="Black")
    cap(c, "AN ANT: JOGGING SPEED", t, S[2], S[3] - 0.08, 300, 64, GREEN)


def sc_law(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[3], S[3] + 0.3)
    cube(c, 330, 1060, 300, t, a, 0.5, color=GOLD)
    k = seg(t, S[3] + 0.3, S[3] + 0.9)
    cube(c, 850, 1060, lerp(300, 90, eout(k)), t, a, 0.5, color=GOLD)
    text(c, "SHRINK 10x", 850, 720, 36, WHITE, k, wt_="Black")
    if t >= T_WEIGHT:
        text(c, "WEIGHT \u00f7 1000", W / 2, 1360, 50, RED, seg(t, T_WEIGHT, T_WEIGHT + 0.4), wt_="Black")
    if t >= T_SURF:
        text(c, "SURFACE \u00f7 100", W / 2, 1440, 50, CYAN, seg(t, T_SURF, T_SURF + 0.4), wt_="Black")
    if t >= T_DRAG:
        g = seg(t, T_DRAG, T_DRAG + 0.4)
        for dx in (-30, 30):
            stroke(c, line((850 + dx, 940), (850 + dx, 840)), CYAN, 6, g, 0.8)
            stroke(c, poly((850 + dx - 14, 860), (850 + dx, 835), (850 + dx + 14, 860), close=False), CYAN, 6, g, 0.8)
        text(c, "DRAG WINS", 850, 1250, 40, CYAN, g, wt_="Black")
    if t >= T_LAW:
        text(c, "SQUARE\u2013CUBE LAW", W / 2, 640, 62, GOLD, seg(t, T_LAW, T_LAW + 0.4), wt_="Black")
    cap(c, "WEIGHT SHRINKS FASTEST", t, S[3], S[5] - 0.08, 300, 62, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    tower(c, 0.8)
    land = S[5] + 1.0
    if t < land:
        ant(c, TX + 260, lerp(900, TBOT - 28, smooth(seg(t, S[5], land))), 1.2, t, 1.0)
    else:
        ant(c, TX + 260 + (t - land) * 140, TBOT - 28, 1.2, t, 1.0)
        ring(c, TX + 260, TBOT, t, land, 90, GREEN, 0.5, 5)
    if t >= T_SOFT:
        text(c, "DEADLY FALL", 740, 820, 50, RED, seg(t, T_SOFT - 0.6, T_SOFT - 0.2), wt_="Black")
        text(c, "\u2192 SOFT LANDING", 740, 900, 50, GREEN, seg(t, T_SOFT, T_SOFT + 0.4), wt_="Black")
    cap(c, "TINY = SAFE LANDING", t, S[5], S[6] - 0.02, 300, 66, GREEN)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_human), (S[2] - 0.04, sc_ant), (S[3] - 0.04, sc_law), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_WALK, "land"), (S[1] - 0.04, "cut"), (T_200, "no"), (S[2] - 0.04, "cut"),
         (T_JOG, "ding"), (S[3] - 0.04, "cut"), (T_LAW, "ding2"), (S[5] - 0.04, "cut"), (S[5] + 1.0, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_WEIGHT, T_LAW), hush=(T_200 - 0.05, T_200 + 0.4),
    sheet=[0.05, 1.5, T_WALK + 0.5, T_200 + 0.6, T_JOG + 0.6, T_WEIGHT + 0.5, T_DRAG + 0.5, T_LAW + 0.6,
           S[5] + 0.5, T_SOFT + 0.6])
