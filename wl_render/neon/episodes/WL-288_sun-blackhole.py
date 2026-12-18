# -*- coding: utf-8 -*-
"""WL-288 "What If the Sun Became a Black Hole?" — Mar 2 2027, B slot. Neon kit episode.

Spine: hook (if the Sun became a black hole right now, Earth would NOT get sucked in) -> fact (same mass, same
pull: the orbit doesn't change) -> size (the whole Sun crushed into a ball ~6 km across: the Schwarzschild
radius ~3 km) -> rule (black holes only swallow what gets really close) -> picture (we keep circling on
schedule around a dark dot) -> value (the real problem: no sunlight, Earth freezes). Follow + UP NEXT.
Caveat on screen + caption: the Sun is far too light to ever actually become one.
Sources: Newtonian gravity depends only on mass and distance (shell theorem); Schwarzschild radius
r_s = 2GM/c^2 = 2.95 km for 1 solar mass; stars below ~20 solar masses don't form black holes (the Sun ends
as a white dwarf).
"""
SPEC = {
    "id": "WL-288", "slug": "sun-blackhole",
    "title": "What If the Sun Became a Black Hole?",
    "lines": [
        "If the Sun turned into a black hole right now, Earth would not get sucked in.",
        "Same mass means the same pull, so our orbit wouldn't change at all.",
        "The whole Sun would be crushed into a ball just six kilometres wide.",
        "Black holes only swallow what gets really close.",
        "We'd keep circling, right on schedule, around a dark dot.",
        "The real problem? No sunlight. Earth would freeze.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "Gravity at Earth depends only on the Sun's mass and distance (Newton; shell theorem)",
        "Schwarzschild radius r_s = 2GM/c^2 ~ 2.95 km for one solar mass (~6 km across)",
        "Earth's orbit (1 AU) and year would be unchanged; only sunlight would vanish",
        "In reality the Sun is too light to collapse to a black hole; it will end as a white dwarf",
    ],
    "next_tease": "WHY DOES THE WHOLE EARTH RING LIKE A BELL?",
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


T_HOLE = CW("black", S[0], S[0] + 1.6)
T_NOT = CW("not", S[0], S[0] + 3.2)
T_MASS = CW("mass", S[1], S[1] + 0.4)
T_ORBIT = CW("orbit", S[1], S[1] + 2.2)
T_CRUSH = CW("crushed", S[2], S[2] + 1.0)
T_SIX = CW("6", S[2], S[2] + 2.2)
T_CLOSE = CW("close", S[3], S[3] + 2.0)
T_SCHED = CW("schedule", S[4], S[4] + 1.4)
T_DOT = CW("dot", S[4], S[4] + 2.6)
T_NOSUN = CW("sunlight", S[5], S[5] + 1.4)
T_FREEZE = CW("freeze", S[5], S[5] + 2.6)

SUN = (255, 200, 70)
EARTH = (70, 140, 230)


def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.2, SUN, 0.45 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SUN, a)))
    for i in range(12):
        ang = i * math.pi / 6 + t * 0.3
        stroke(c, line((x + (r + 14) * math.cos(ang), y + (r + 14) * math.sin(ang)),
                       (x + (r + 40) * math.cos(ang), y + (r + 40) * math.sin(ang))), SUN, 5, a, 0.8)


def hole(c, x, y, r, t, a=1.0):
    # thin bright accretion ring + black disc
    stroke(c, circle(x, y, r * 1.6), (255, 150, 60), 5, 0.7 * a, 1.2)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((0, 0, 0), a)))
    stroke(c, circle(x, y, r), (120, 100, 200), 2, a, 0.6)


def earth(c, x, y, r, a=1.0, frozen=0.0):
    cc = tuple(int(lerp(e, f, frozen)) for e, f in zip(EARTH, (220, 235, 250)))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(cc, a)))
    stroke(c, circle(x, y, r), WHITE, 2, a, 0.3)


def orbit_scene(c, t, cx, cy, R, morph, a_earth=1.0, frozen=0.0, speed=0.9):
    stroke(c, circle(cx, cy, R), DIM, 3, 0.8, 0.3, dash=[12, 12])
    ang = t * speed
    ex, ey = cx + R * math.cos(ang), cy + R * math.sin(ang)
    if morph < 1.0:
        sun(c, cx, cy, 110 * (1 - morph) + 8, t, 1.0 - 0.3 * morph)
    if morph > 0.0:
        hole(c, cx, cy, 40, t, morph)
    earth(c, ex, ey, 34, a_earth, frozen)
    return ex, ey


def sc_hook(c, t):
    stage(c, t, ground=False)
    m = smooth(seg(t, T_HOLE - 0.2, T_HOLE + 0.8))
    orbit_scene(c, t, W / 2, 980, 360, m)
    if t >= T_NOT:
        text(c, "NOT SUCKED IN", W / 2, 1500, 80, GOLD, seg(t, T_NOT, T_NOT + 0.3), 0.8 + 0.2 * back(seg(t, T_NOT, T_NOT + 0.3)))
    cap(c, "SUN → BLACK HOLE", t, 0.0, S[1] - 0.08, 300, 76, WHITE)
    text(c, "(THE SUN CAN'T REALLY DO THIS)", W / 2, 1590, 28, DIM, seg(t, T_NOT, T_NOT + 0.4), wt_="ExtraBold")


def sc_same(c, t):
    stage(c, t, ground=False)
    # balance: Sun vs black hole, equal mass
    g = seg(t, S[1], S[1] + 0.4)
    stroke(c, line((W / 2, 760), (W / 2, 1150)), WHITE, 6, g, 0.3)
    stroke(c, line((200, 820), (880, 820)), GOLD, 7, g, 0.8)
    for x in (200, 880):
        stroke(c, line((x - 110, 1000), (x + 110, 1000)), GOLD, 5, g, 0.6)
        stroke(c, line((x, 820), (x - 100, 1000)), DIM, 2, g, 0.0); stroke(c, line((x, 820), (x + 100, 1000)), DIM, 2, g, 0.0)
    sun(c, 200, 920, 60, t, g)
    hole(c, 880, 950, 22, t, g)
    if t >= T_MASS:
        text(c, "SAME MASS = SAME PULL", W / 2, 1300, 56, GOLD, seg(t, T_MASS, T_MASS + 0.4), wt_="Black")
    if t >= T_ORBIT:
        text(c, "ORBIT UNCHANGED", W / 2, 1390, 48, CYAN, seg(t, T_ORBIT, T_ORBIT + 0.4), wt_="Black")
    cap(c, "GRAVITY ONLY SEES MASS", t, S[1], S[2] - 0.08, 300, 62, WHITE)


def sc_crush(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_CRUSH - 0.2, T_CRUSH + 0.9))
    r = lerp(330, 8, k)
    sun(c, W / 2, 940, r, t, 1.0)
    if k > 0.95:
        hole(c, W / 2, 940, 10, t, 1.0)
    if t >= T_SIX:
        g = seg(t, T_SIX, T_SIX + 0.3)
        text(c, "~6 km ACROSS", W / 2, 1300, 84, WHITE, g, 0.8 + 0.2 * back(g))
        text(c, "SCHWARZSCHILD RADIUS ≈ 3 km", W / 2, 1390, 40, GOLD, seg(t, T_SIX + 0.2, T_SIX + 0.6), wt_="Black")
        text(c, "(THE SUN TODAY: 1.4 × 10⁶ km)", W / 2, 1460, 32, DIM, seg(t, T_SIX + 0.3, T_SIX + 0.7), wt_="ExtraBold")
    cap(c, "CRUSHED TO A CITY'S SIZE", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_close(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 960
    hole(c, cx, cy, 44, t, 1.0)
    # danger zone vs Earth far away
    g = seg(t, S[3], S[3] + 0.4)
    glow_blob(c, cx, cy, 120, RED, 0.35 * g)
    stroke(c, circle(cx, cy, 110), RED, 4, g, 0.8, dash=[10, 8])
    text(c, "DANGER ZONE", cx, cy - 150, 34, RED, g, wt_="Black")
    earth(c, 920, 1400, 34, 1.0)
    text(c, "EARTH: 150 MILLION km AWAY", W / 2, 1520, 36, CYAN, seg(t, T_CLOSE, T_CLOSE + 0.4), wt_="Black")
    cap(c, "ONLY IF YOU GET CLOSE", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_circle(c, t):
    stage(c, t, ground=False)
    ex, ey = orbit_scene(c, t, W / 2, 960, 360, 1.0)
    if t >= T_SCHED:
        text(c, "1 YEAR PER LAP, AS ALWAYS", W / 2, 1460, 44, CYAN, seg(t, T_SCHED, T_SCHED + 0.4), wt_="Black")
    cap(c, "STILL ORBITING", t, S[4], S[5] - 0.08, 300, 76, WHITE)


def sc_freeze(c, t):
    stage(c, t, ground=False)
    fr = smooth(seg(t, T_NOSUN, T_FREEZE + 0.8))
    earth(c, W / 2, 960, 260, 1.0, fr)
    for i in range(10):
        ang = i * 0.63 + t * 0.2
        r = 300 + 40 * math.sin(i)
        x, y = W / 2 + r * math.cos(ang), 960 + r * math.sin(ang)
        stroke(c, line((x - 14, y), (x + 14, y)), WHITE, 3, fr, 0.4)
        stroke(c, line((x, y - 14), (x, y + 14)), WHITE, 3, fr, 0.4)
    if t >= T_NOSUN:
        text(c, "NO SUNLIGHT", W / 2, 1360, 70, GOLD, seg(t, T_NOSUN, T_NOSUN + 0.3), wt_="Black")
    if t >= T_FREEZE:
        text(c, "EARTH FREEZES", W / 2, 1450, 70, CYAN, seg(t, T_FREEZE, T_FREEZE + 0.3), wt_="Black")
    cap(c, "THE REAL PROBLEM", t, S[5], S[6] - 0.02, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_same), (S[2] - 0.04, sc_crush), (S[3] - 0.04, sc_close),
          (S[4] - 0.04, sc_circle), (S[5] - 0.04, sc_freeze)]


def cues():
    c = [(0.02, "open"), (T_HOLE, "drop"), (T_NOT, "no"), (S[1] - 0.04, "cut"), (T_MASS, "ding"),
         (S[2] - 0.04, "cut"), (T_SIX, "ding2"), (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"),
         (S[5] - 0.04, "cut"), (T_FREEZE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[4], "Dm"), (S[4], S[5], "F"), (S[5], END + 1, "Em")],
    riser=(T_CRUSH - 0.4, T_SIX + 0.2), hush=(T_NOSUN - 0.1, T_NOSUN + 0.4),
    sheet=[0.06, T_NOT + 0.5, T_ORBIT + 0.5, T_SIX + 0.7, T_CLOSE + 0.5, T_SCHED + 0.5, T_FREEZE + 0.6])
