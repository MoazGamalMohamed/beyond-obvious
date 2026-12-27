# -*- coding: utf-8 -*-
"""WL-354 "What If a Rogue Planet Flew Through Our Solar System?" -- Apr 4 2027, B slot. Neon kit episode. SENSITIVE (fear).

Spine: hook (billions of starless planets drift through the galaxy) -> found only by microlensing (a passing planet
briefly brightens a background star, hours to days) -> imagine a Jupiter-mass one sweeping through -> its pull could
stretch Earth's orbit: year and seasons change -> calm payoff: space is mostly empty, nearest star > 4 light-years,
no rogue planet is known to be headed our way.
"""
SPEC = {
    "id": "WL-354", "slug": "rogue-planet",
    "title": "What If a Rogue Planet Flew Through Our Solar System? 🪐",
    "lines": ["Billions of planets drift through our galaxy with no star at all. Dark, cold, and invisible.",
              "We only catch one when it passes in front of a distant star, and bends its light for a few hours or days.",
              "Now imagine one as heavy as Jupiter, sweeping right through our solar system.",
              "Its gravity could tug Earth onto a stretched new orbit, changing the length of our year, and our seasons.",
              "The good news? Space is mostly empty. The nearest star is over four light-years away, and no rogue planet is known to be heading our way.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.34, 0.32],
    "speed": 1.04,
    "sources": ['Free-floating planets in the Milky Way likely number in the billions or more (microlensing: Sumi et al. 2011 Nature; Mroz et al. 2017 Nature; NASA Roman mission pages)',
                'Gravitational microlensing: a lens planet briefly magnifies a background star; planetary-mass events last hours to a few days',
                'A close passage of a massive body within a few AU can change Earth\'s eccentricity/semi-major axis (e.g. Kaib & Raymond 2024 on stellar flybys) -> year length and seasons',
                'Proxima Centauri 4.24 light-years; no known rogue planet on an approach to the Solar System'],
    "next_tease": "WHY IS JUPITER'S GIANT STORM SHRINKING?",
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


T_GAL = CW("galaxy", S[0], S[0] + 1.6)
T_NOSTAR = CW("star", S[0], S[0] + 2.5)
T_DARK = CW("dark", S[0], S[0] + 3.9)
T_INVIS = CW("invisible", S[0], S[0] + 5.3)
T_FRONT = CW("front", S[1], S[1] + 1.9)
T_BENDS = CW("bends", S[1], S[1] + 3.8)
T_HOURS = CW("hours", S[1], S[1] + 5.0)
T_JUP = CW("jupiter", S[2], S[2] + 2.1)
T_SWEEP = CW("sweeping", S[2], S[2] + 2.5)
T_TUG = CW("tug", S[3], S[3] + 0.8)
T_STRETCH = CW("stretched", S[3], S[3] + 1.9)
T_YEAR = CW("year", S[3], S[3] + 4.6)
T_SEASON = CW("seasons", S[3], S[3] + 5.5)
T_GOOD = CW("good", S[4], S[4])
T_EMPTY = CW("empty", S[4], S[4] + 2.0)
T_FOUR = CW("four", S[4], S[4] + 4.4)
T_ROGUE = CW("rogue", S[4], S[4] + 6.3)

VIO = (170, 120, 255)
ROGUE = (60, 40, 90)
SUNC = (255, 210, 90)
CALM = (120, 235, 170)


def rogue(c, x, y, r, t, a=1.0):
    """a dark, starless world: nearly black disk, thin violet rim light, faint bands"""
    if a <= 0.003: return
    glow_blob(c, x, y, r * 1.5, VIO, 0.18 * a)
    fill(c, circle(x, y, r), (14, 10, 26), a)
    c.save(); c.clipPath(circle(x, y, r), skia.ClipOp.kIntersect, True)
    for i in range(-3, 4):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - r * 1.2, y + i * r * 0.28 - r * 0.07, x + r * 1.2, y + i * r * 0.28 + r * 0.07))
        fill(c, o, ROGUE, 0.5 * a)
    c.restore()
    p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 200, 110)
    stroke(c, p, VIO, max(3, r * 0.04), a, 1.0)


def galaxy(c, cx, cy, s, t, a=1.0):
    for arm in range(2):
        p = skia.Path()
        for i in range(120):
            th = i / 120 * 3.4 * math.pi + arm * math.pi + t * 0.05
            r = 20 + 9 * i
            x, y = cx + math.cos(th) * r * s, cy + math.sin(th) * r * s * 0.45
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        stroke(c, p, (150, 170, 255), 7 * s, 0.6 * a, 1.0)
    glow_blob(c, cx, cy, 220 * s, (255, 230, 180), 0.6 * a)


def hookcap(c, t, l1, l2, t1, c2=VIO, px=84):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    galaxy(c, W / 2, 860, 0.6, t)
    rs = __import__("random").Random(3)
    for i in range(40):                                  # starless wanderers
        x = (rs.uniform(0, W) + t * rs.uniform(-20, 20)) % W; y = rs.uniform(560, 1100)
        fill(c, circle(x, y, 5), VIO, 0.6)
    x = lerp(860, 300, seg(t, 0.0, S[1]))                # one drifts past the camera
    rogue(c, x, 1420, 230, t, 1.0)
    if t >= T_DARK - 0.2:
        b = seg(t, T_DARK - 0.2, T_DARK + 0.1)
        text(c, "NO SUN. NO LIGHT.", W / 2, 1760, 56, VIO, b)
    hookcap(c, t, "BILLIONS OF", "STARLESS PLANETS", S[1] - 0.1)


def sc_lens(c, t):
    stage(c, t, ground=False)
    sx, sy = W / 2, 820
    k = seg(t, S[1] + 0.2, T_HOURS + 0.4)
    px = lerp(150, 930, k)
    d = abs(px - sx) / 300.0
    mag = 1 + 2.5 * math.exp(-d * d * 6)
    glow_blob(c, sx, sy, 90 * mag, (255, 240, 200), 0.6); fill(c, circle(sx, sy, 10 * mag ** 0.5), WHITE, 1.0)
    text(c, "DISTANT STAR", sx, sy - 150, 36, DIM, 1.0, wt_="ExtraBold")
    rogue(c, px, sy + 40, 42, t, 1.0)
    # NEW: the light curve draws itself live as the planet crosses
    gx0, gx1, gy = 120, 960, 1520
    stroke(c, line((gx0, gy), (gx1, gy)), DIM, 3, 1.0, 0.2); stroke(c, line((gx0, gy), (gx0, gy - 330)), DIM, 3, 1.0, 0.2)
    text(c, "BRIGHTNESS", gx0 + 110, gy - 360, 32, DIM, 1.0, wt_="ExtraBold")
    text(c, "TIME →", gx1 - 60, gy + 46, 32, DIM, 1.0, wt_="ExtraBold")
    p = skia.Path(); n = 80
    for i in range(int(n * k) + 1):
        u = i / n; xx = lerp(150, 930, u); dd = abs(xx - sx) / 300.0
        m = 1 + 2.5 * math.exp(-dd * dd * 6)
        (p.moveTo if i == 0 else p.lineTo)(lerp(gx0, gx1, u), gy - 20 - (m - 1) * 110)
    stroke(c, p, GOLD, 6, 1.0, 0.9)
    if t >= T_BENDS - 0.2:
        text(c, "ITS GRAVITY BENDS THE LIGHT", W / 2, 1010, 48, GOLD, seg(t, T_BENDS - 0.2, T_BENDS + 0.1))
    if t >= T_HOURS - 0.2:
        text(c, "A BLIP OF HOURS TO DAYS", W / 2, 1650, 48, WHITE, seg(t, T_HOURS - 0.2, T_HOURS + 0.1), wt_="ExtraBold")
    cap(c, "HOW WE FIND THEM", t, S[1], S[2] - 0.08, 320, 86, WHITE)


ORB = [(90, (190, 190, 200)), (140, (240, 200, 140)), (200, (90, 160, 255)), (270, (230, 110, 70))]


def solar(c, cx, cy, t, a=1.0, earth_e=0.0):
    glow_blob(c, cx, cy, 120, SUNC, 0.6 * a); fill(c, circle(cx, cy, 34), SUNC, a)
    for i, (r, cc) in enumerate(ORB):
        rx = r * (1 + (0.35 * earth_e if i == 2 else 0)); ry = r * (1 - (0.25 * earth_e if i == 2 else 0))
        ox = cx + (0.3 * r * earth_e if i == 2 else 0)
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(ox - rx, cy - ry, ox + rx, cy + ry))
        stroke(c, o, cc, 3 if i != 2 else 4, 0.6 * a, 0.3)
        th = t * (1.4 - i * 0.25) + i * 1.7
        fill(c, circle(ox + math.cos(th) * rx, cy + math.sin(th) * ry, 13 if i == 2 else 9), cc, a)


def sc_sweep(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    solar(c, cx, cy, t)
    k = seg(t, S[2] + 0.2, S[3] + 0.2)
    rx, ry = lerp(-200, 1250, k), lerp(1500, 520, k)
    stroke(c, line((-200, 1500), (1250, 520)), VIO, 3, 0.5, 0.3, dash=[16, 14], phase=-t * 80)
    rogue(c, rx, ry, 70, t, 1.0)
    if t >= T_JUP - 0.2:
        text(c, "AS HEAVY AS JUPITER", W / 2, 1600, 60, VIO, seg(t, T_JUP - 0.2, T_JUP + 0.1))
    cap(c, "AN UNINVITED GUEST", t, S[2], S[3] - 0.08, 320, 80, WHITE)


def sc_orbit(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    e = eout(seg(t, T_STRETCH - 0.3, T_STRETCH + 1.0))
    solar(c, cx, cy, t, 1.0, e)
    if t >= T_STRETCH - 0.2:
        text(c, "EARTH'S ORBIT STRETCHED", W / 2, 1420, 54, (90, 160, 255), seg(t, T_STRETCH - 0.2, T_STRETCH + 0.1))
    if t >= T_YEAR - 0.2:
        b = seg(t, T_YEAR - 0.2, T_YEAR + 0.1)
        text(c, "A YEAR: 365 DAYS → ?", W / 2, 1540, 62, GOLD, b)
    if t >= T_SEASON - 0.2:
        text(c, "NEW SEASONS", W / 2, 1650, 56, WHITE, seg(t, T_SEASON - 0.2, T_SEASON + 0.1))
    cap(c, "A NEW ORBIT", t, S[3], S[4] - 0.08, 320, 100, WHITE)


def sc_calm(c, t):
    stage(c, t, ground=False)
    glow_blob(c, W / 2, 1000, 700, CALM, 0.08)
    y = 1000
    fill(c, circle(130, y, 22), SUNC, 1.0); glow_blob(c, 130, y, 80, SUNC, 0.5)
    text(c, "SUN", 130, y + 70, 36, SUNC, 1.0)
    k = seg(t, T_FOUR - 0.6, T_FOUR + 0.6)
    if k > 0:
        dim_arrow(c, 170, 910, y, "4.2 LIGHT-YEARS", WHITE, k, px=50)
        fill(c, circle(950, y, 14), (255, 140, 110), k); text(c, "NEAREST STAR", 880, y - 70, 34, (255, 140, 110), k, wt_="ExtraBold")
    if t >= T_EMPTY - 0.2:
        text(c, "SPACE IS MOSTLY EMPTY", W / 2, 700, 62, CALM, seg(t, T_EMPTY - 0.2, T_EMPTY + 0.1))
    if t >= T_ROGUE - 0.2:
        b = seg(t, T_ROGUE - 0.2, T_ROGUE + 0.1)
        text(c, "NO ROGUE PLANET IS KNOWN", W / 2, 1300, 52, WHITE, b)
        text(c, "TO BE HEADING OUR WAY", W / 2, 1375, 52, WHITE, b)
    watt(c, W / 2, 1720, 0.9, t, look=0.0, glow=0.7)
    cap(c, "THE GOOD NEWS", t, S[4], S[5] - 0.02, 320, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_lens), (S[2] - 0.04, sc_sweep), (S[3] - 0.04, sc_orbit), (S[4] - 0.04, sc_calm)]


def cues():
    return sorted([(0.02, "open"), (T_DARK, "pick"), (S[1] - 0.04, "cut"), (T_BENDS, "ding"), (S[2] - 0.04, "cut"),
                   (T_JUP, "drop"), (S[3] - 0.04, "cut"), (T_STRETCH, "no"), (S[4] - 0.04, "cut"), (T_EMPTY, "ding"),
                   (T_ROGUE, "land"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "Am"), (S[3], S[4], "Dm"), (S[4], END + 1, "C")],
    riser=(T_JUP - 0.8, T_JUP + 0.1), hush=(T_GOOD - 0.1, T_GOOD + 0.4),
    sheet=[0.0, T_DARK + 0.5, T_INVIS + 0.4, T_BENDS + 0.5, T_HOURS + 0.4, T_JUP + 0.4, T_SWEEP + 1.0, T_STRETCH + 0.9, T_SEASON + 0.4,
           T_EMPTY + 0.4, T_FOUR + 0.8, T_ROGUE + 0.8])
