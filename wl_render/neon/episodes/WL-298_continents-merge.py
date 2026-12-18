# -*- coding: utf-8 -*-
"""WL-298 "What If the Continents Merged Again?" — Mar 7 2027, B slot. Neon kit episode.

Spine: hook (in ~250 million years the continents crash back into one) -> now (plates drift a few cm a year,
about as fast as fingernails grow) -> run the clock: the Atlantic closes -> the Americas, Africa and Eurasia
fuse into one supercontinent -> name (Pangaea Ultima; a vast hot desert interior) -> value (it happened before:
Pangaea broke apart ~200 Myr ago, and the map is coming back together). Follow + UP NEXT.
Named: plate tectonics; supercontinent cycle; Pangaea Ultima (Scotese).
Sources: C. R. Scotese, PALEOMAP (Pangaea Ultima/Proxima, ~250 Myr ahead); plate speeds ~2-5 cm/yr (USGS);
Farnsworth et al., Nature Geoscience (2023): a hot, largely uninhabitable supercontinent interior.
"""
SPEC = {
    "id": "WL-298", "slug": "continents-merge",
    "title": "What If the Continents Merged Again?",
    "lines": [
        "In about two hundred and fifty million years, the continents will crash back into one.",
        "They're drifting right now, a few centimetres a year, about as fast as your fingernails grow.",
        "Run the clock forward, and the Atlantic Ocean closes up again.",
        "The Americas, Africa and Eurasia fuse into one giant supercontinent.",
        "Scientists call it Pangaea Ultima, with a huge, scorching desert at its heart.",
        "It's happened before. Pangaea broke apart, and the map is coming back together.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": [
        "Supercontinent cycle: Scotese's PALEOMAP projects 'Pangaea Ultima' (Proxima) in ~250 million years",
        "Plates move ~2-5 cm per year, roughly fingernail growth (USGS)",
        "In that model the Atlantic closes and the Americas collide with Africa and Eurasia",
        "Farnsworth et al., Nature Geoscience 16, 901 (2023): a hot, arid interior on the next supercontinent",
    ],
    "next_tease": "WHY DO SOME BEACHES SING?",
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


T_CRASH = CW("crash", S[0], S[0] + 3.4)
T_ONE = CW("one", S[0] + 2.5, S[0] + 4.2)
T_DRIFT = CW("drifting", S[1], S[1] + 0.6)
T_NAIL = CW("fingernail", S[1], S[1] + 3.8)
T_CLOCK = CW("clock", S[2], S[2] + 0.6)
T_ATL = CW("atlantic", S[2], S[2] + 1.8)
T_FUSE = CW("fuse", S[3], S[3] + 2.0)
T_GIANT = CW("giant", S[3], S[3] + 2.6)
T_NAME = CW("ultima", S[4], S[4] + 2.0)
T_DESERT = CW("desert", S[4], S[4] + 3.6)
T_BEFORE = CW("before", S[5], S[5] + 0.8)
T_BACK = CW("together", S[5], S[5] + 3.6)

OCEAN = (30, 70, 150)
LAND = (110, 200, 140)
HOTL = (255, 150, 60)

# rough continent outlines in (lon, lat)
NAM = [(-165, 64), (-155, 71), (-130, 70), (-110, 73), (-90, 72), (-80, 64), (-65, 60), (-55, 52), (-66, 44),
       (-76, 35), (-81, 31), (-80, 25), (-82, 28), (-90, 29), (-97, 27), (-97, 21), (-90, 21), (-87, 16),
       (-83, 10), (-78, 8), (-86, 12), (-92, 15), (-105, 20), (-110, 24), (-117, 32), (-124, 40), (-124, 48),
       (-135, 58), (-150, 60), (-165, 55)]
GRL = [(-73, 78), (-60, 82), (-30, 83), (-20, 80), (-22, 70), (-43, 60), (-50, 64), (-55, 70), (-70, 76)]
SAM = [(-78, 8), (-72, 12), (-62, 10), (-50, 1), (-35, -6), (-39, -14), (-41, -22), (-48, -27), (-58, -35),
       (-62, -40), (-66, -46), (-68, -54), (-74, -50), (-73, -40), (-71, -30), (-70, -18), (-76, -14), (-81, -5),
       (-80, 1), (-77, 4)]
AFR = [(-17, 21), (-16, 12), (-12, 7), (-5, 5), (5, 5), (9, 4), (10, -3), (12, -12), (12, -18), (15, -26),
       (18, -34), (25, -34), (33, -27), (35, -20), (40, -15), (40, -5), (51, 11), (43, 12), (37, 20), (33, 30),
       (25, 32), (11, 33), (10, 37), (-2, 35), (-10, 32), (-16, 25)]
EUR = [(-10, 36), (-9, 43), (-2, 44), (-5, 48), (5, 52), (8, 57), (5, 62), (15, 69), (28, 71), (40, 67), (60, 69),
       (80, 73), (100, 77), (120, 73), (140, 72), (160, 70), (178, 66), (170, 60), (160, 58), (156, 50),
       (140, 46), (141, 40), (122, 40), (122, 30), (110, 20), (106, 10), (100, 13), (98, 8), (100, 3), (98, 16),
       (92, 22), (80, 15), (77, 8), (72, 20), (66, 25), (57, 25), (56, 27), (50, 30), (48, 29), (52, 24),
       (56, 18), (44, 12), (35, 28), (36, 36), (28, 37), (26, 41), (23, 36), (20, 40), (13, 45), (16, 38),
       (12, 38), (9, 44), (3, 43), (-1, 37)]
AUS = [(114, -22), (114, -34), (123, -34), (131, -31), (138, -35), (146, -39), (150, -37), (153, -28),
       (153, -25), (146, -19), (142, -11), (136, -12), (131, -12), (125, -15), (121, -19)]

SC = 2.7
CX, CY = W / 2, 1020


def proj(lon, lat):
    return CX + lon * SC * 0.92, CY - lat * SC


# final offsets (px) for the merged supercontinent (Atlantic closes: Americas swing east into Africa/Europe)
MOVE = {"NAM": (215, 20, 0), "GRL": (195, 30, 0), "SAM": (225, -5, -14), "AFR": (-15, 20, 0),
        "EUR": (-40, 0, 0), "AUS": (-75, -95, 0)}
SHAPES = [("NAM", NAM), ("GRL", GRL), ("SAM", SAM), ("AFR", AFR), ("EUR", EUR), ("AUS", AUS)]


def land_path(pts, dx=0.0, dy=0.0, rot=0.0):
    P = [proj(*p) for p in pts]
    mx = sum(p[0] for p in P) / len(P); my = sum(p[1] for p in P) / len(P)
    cr, sr = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    Q = [(mx + (x - mx) * cr - (y - my) * sr + dx, my + (x - mx) * sr + (y - my) * cr + dy) for x, y in P]
    return poly(*Q)


def world(c, k, t, a=1.0, hot=0.0, glow_all=0.0, zoom=1.0):
    c.save(); c.translate(W / 2, CY); c.scale(zoom, zoom); c.translate(-W / 2, -CY)
    for name, pts in SHAPES:
        dx, dy, rot = MOVE[name]
        p = land_path(pts, dx * k, dy * k, rot * k)
        cl = tuple(int(lerp(LAND[i], HOTL[i], hot)) for i in range(3))
        fill(c, p, cl, 0.55 * a)
        stroke(c, p, cl, 4, a, 0.7 + glow_all)
    c.restore()


def ocean_box(c, a=1.0):
    r = skia.Rect.MakeLTRB(40, CY - 420, W - 40, CY + 420)
    p = skia.Path(); p.addRoundRect(r, 30, 30)
    fill(c, p, OCEAN, 0.35 * a)
    stroke(c, p, CYAN, 3, 0.5 * a, 0.4)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    ocean_box(c, seg(t, 0.05, 0.4))
    k = smooth(seg(t, 0.6, T_ONE + 0.3))
    world(c, k, t, seg(t, 0.05, 0.4), glow_all=0.6 * seg(t, T_ONE, T_ONE + 0.4))
    if t >= T_CRASH:
        text(c, "+250 MILLION YEARS", W / 2, 1530, 56, GOLD, seg(t, T_CRASH, T_CRASH + 0.4), wt_="Black")
    cap(c, "ALL CONTINENTS AS ONE", t, 0.1, S[1] - 0.08, 300, 62, WHITE)


def sc_now(c, t):
    stage(c, t, ground=False)
    ocean_box(c)
    world(c, 0.0, t, 1.0)
    if t >= T_DRIFT:
        a2 = seg(t, T_DRIFT, T_DRIFT + 0.4)
        for name, (x, y) in (("NAM", (-100, 45)), ("SAM", (-60, -15)), ("AFR", (20, 5)), ("AUS", (134, -25))):
            px, py = proj(x, y)
            dx = 1 if name in ("AFR", "AUS") else -1
            stroke(c, line((px, py), (px + dx * 70, py)), WHITE, 5, a2, 0.6)
            fill(c, poly((px + dx * 90, py), (px + dx * 66, py - 14), (px + dx * 66, py + 14)), WHITE, a2)
        text(c, "2\u20135 cm PER YEAR", W / 2, 520, 60, CYAN, a2, wt_="Black")
    if t >= T_NAIL:
        text(c, "\u2248 HOW FAST YOUR NAILS GROW", W / 2, 1530, 44, WHITE, seg(t, T_NAIL, T_NAIL + 0.4), wt_="Black")
    cap(c, "DRIFTING RIGHT NOW", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_close(c, t):
    stage(c, t, ground=False)
    ocean_box(c)
    k = 0.55 * smooth(seg(t, T_CLOCK, S[3]))
    world(c, k, t, 1.0)
    if t >= T_CLOCK:
        my = int(150 * smooth(seg(t, T_CLOCK, S[3])))
        text(c, "+%d MILLION YEARS" % my, W / 2, 520, 56, GOLD, seg(t, T_CLOCK, T_CLOCK + 0.3), wt_="Black")
    if t >= T_ATL:
        ax, ay = proj(-35, 15)
        text(c, "ATLANTIC CLOSING", ax + 60 * k, ay + 300, 40, CYAN, seg(t, T_ATL, T_ATL + 0.4), wt_="Black")
    cap(c, "THE ATLANTIC SHRINKS", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_fuse(c, t):
    stage(c, t, ground=False)
    ocean_box(c)
    k = 0.55 + 0.45 * smooth(seg(t, S[3], T_GIANT + 0.3))
    world(c, k, t, 1.0, glow_all=0.8 * seg(t, T_GIANT, T_GIANT + 0.4))
    text(c, "+250 MILLION YEARS", W / 2, 520, 56, GOLD, seg(t, S[3], S[3] + 0.3), wt_="Black")
    if t >= T_FUSE:
        ring(c, W / 2, CY, t, T_FUSE, 380, GOLD, 0.7)
    if t >= T_GIANT:
        text(c, "ONE SUPERCONTINENT", W / 2, 1530, 54, WHITE, seg(t, T_GIANT, T_GIANT + 0.4), wt_="Black")
    cap(c, "EVERYTHING FUSES", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    ocean_box(c)
    hot = seg(t, T_DESERT, T_DESERT + 0.6)
    world(c, 1.0, t, 1.0, hot=hot, glow_all=0.4)
    if hot > 0:
        glow_blob(c, W / 2 + 40, CY - 40, 260, HOTL, 0.45 * hot)
        text(c, "SCORCHING DESERT CORE", W / 2, 1530, 46, HOTL, hot, wt_="Black")
    if t >= T_NAME:
        text(c, "PANGAEA ULTIMA", W / 2, 520, 76, GOLD, seg(t, T_NAME, T_NAME + 0.4), wt_="Black")
    cap(c, "MEET THE NEXT PANGAEA", t, S[4], S[5] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    ocean_box(c)
    # cycle: today's map -> merged, looping (supercontinent cycle)
    k = 0.5 - 0.5 * math.cos(seg(t, T_BEFORE, S[6]) * math.pi * 2)
    world(c, k, t, 1.0, glow_all=0.3)
    if t >= T_BEFORE:
        text(c, "PANGAEA \u2192 TODAY \u2192 PANGAEA ULTIMA", W / 2, 520, 40, GOLD, seg(t, T_BEFORE, T_BEFORE + 0.4), wt_="Black")
    if t >= T_BACK:
        text(c, "THE SUPERCONTINENT CYCLE", W / 2, 1530, 46, CYAN, seg(t, T_BACK, T_BACK + 0.4), wt_="Black")
    cap(c, "IT HAPPENED BEFORE", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_now), (S[2] - 0.04, sc_close), (S[3] - 0.04, sc_fuse),
          (S[4] - 0.04, sc_name), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ONE, "land"), (S[1] - 0.04, "cut"), (T_NAIL, "ding"), (S[2] - 0.04, "cut"),
         (T_ATL, "whoosh"), (S[3] - 0.04, "cut"), (T_FUSE, "land"), (S[4] - 0.04, "cut"), (T_NAME, "ding"),
         (S[5] - 0.04, "cut"), (T_BACK, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_ATL - 0.3, T_ATL + 0.4), hush=(T_BACK - 0.1, T_BACK + 0.5),
    sheet=[0.4, T_ONE + 0.5, T_DRIFT + 0.5, T_NAIL + 0.6, T_CLOCK + 0.8, T_ATL + 0.8, T_FUSE + 0.4,
           T_GIANT + 0.6, T_NAME + 0.6, T_DESERT + 0.8, T_BEFORE + 0.6, T_BACK + 0.6])
