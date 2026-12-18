# -*- coding: utf-8 -*-
"""WL-273 "Why Can't Humans Run on Water?" — Feb 23 2027, A slot. Neon kit episode.

Spine (spare swapped in for 'sound in space', which repeated WL-258): to run on water like a basilisk you'd need ~100 km/h -> slap + air pocket -> foot out before it closes -> Bolt 44 km/h -> in Moon-like gravity people did run on water (Minetti 2012) -> gravity is the catch.
"""
SPEC = {
    "id": "WL-273", "slug": "run-on-water",
    "title": "Why Can't Humans Run on Water?",
    "lines": [
        "To run on water like a basilisk lizard, you'd have to sprint about a hundred kilometres an hour.",
        "The lizard slaps its feet down so hard it punches a pocket of air into the water.",
        "It pulls each foot out before that pocket closes, so it never sinks.",
        "Usain Bolt tops out at about forty-four kilometres an hour. Not even close.",
        "But in Moon-like gravity, scientists found people really can run on water.",
        "Weaker gravity, and a swimming pool turns into a running track.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Glasheen & McMahon, Nature 380, 340 (1996): basilisk slap-stroke-recovery; a human would need ~30 m/s (~108 km/h)",
        "Air cavity: foot withdrawn before the cavity seals",
        "Usain Bolt peak speed ~12.4 m/s (44.7 km/h), 2009",
        "Minetti et al., PLoS ONE 7, e37300 (2012): humans ran in place on water at simulated 10-22% g",
    ],
    "next_tease": "WHAT IF YOU SAW LIKE A MANTIS SHRIMP?",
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


T_HUND = CW("hundred", S[0], S[0] + 3.5)
T_SLAP = CW("slaps", S[1], S[1] + 1.0)
T_POCK = CW("pocket", S[1], S[1] + 2.6)
T_CLOSE = CW("closes", S[2], S[2] + 2.4)
T_BOLT = CW("bolt", S[3], S[3] + 0.6)
T_MOON = CW("moon", S[4], S[4] + 0.6)
T_TRACK = CW("track", S[5], S[5] + 2.6)

WATER = (60, 150, 230)
LIZ = (120, 220, 130)
LIZ_PTS = [(1.0, -0.55), (0.85, -0.72), (0.68, -0.70), (0.52, -0.46), (0.20, -0.40), (-0.30, -0.36),
           (-1.00, -0.26), (-1.62, -0.14), (-1.60, -0.08), (-1.00, -0.14), (-0.30, -0.16), (-0.24, 0.02),
           (-0.46, 0.46), (-0.30, 0.48), (-0.10, 0.04), (0.30, -0.12), (0.42, -0.08), (0.66, 0.22),
           (0.54, 0.27), (0.34, 0.00), (0.55, -0.26), (0.95, -0.46)]


def lizard(c, x, y, s, a=1.0):
    p = poly(*[(x + u * s, y + v * s) for u, v in LIZ_PTS])
    fill(c, p, LIZ, 0.9 * a); stroke(c, p, LIZ, 2, a, 0.4)
    c.drawCircle(x + 0.82 * s, y - 0.6 * s, s * 0.04, skia.Paint(AntiAlias=True, Color=col(BG1, a)))


def water(c, y, t, a=1.0, x0=0, x1=W):
    p = skia.Path(); p.moveTo(x0, y)
    for i in range(41):
        xx = x0 + (x1 - x0) * i / 40
        p.lineTo(xx, y + 8 * math.sin(xx / 60 + t * 3))
    p.lineTo(x1, y + 700); p.lineTo(x0, y + 700); p.close()
    fill(c, p, WATER, 0.22 * a)
    q = skia.Path(); q.moveTo(x0, y)
    for i in range(41):
        xx = x0 + (x1 - x0) * i / 40
        q.lineTo(xx, y + 8 * math.sin(xx / 60 + t * 3))
    stroke(c, q, WATER, 4, a, 0.5)


def person(c, x, y, s, a=1.0, color=WHITE):
    c.drawCircle(x, y - s, s * 0.42, skia.Paint(AntiAlias=True, Color=col(color, a)))
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.42, y - s * 0.5, x + s * 0.42, y + s * 0.8), s * 0.3, s * 0.3)
    fill(c, p, color, 0.9 * a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    water(c, 1100, t, seg(t, 0.05, 0.4))
    bob = 10 * abs(math.sin(t * 9))
    lizard(c, 520 + 40 * math.sin(t * 0.8), 960 - bob, 230, seg(t, 0.1, 0.5))
    for i in range(3):
        ring(c, 380 + i * 60, 1104, t, 0.3 + i * 0.35 + (int(t / 1.05)) * 1.05, r=50, color=WATER, life=0.5, w=4)
    if t >= T_HUND:
        text(c, "≈ 100 km/h", W / 2, 700, 110, GOLD, seg(t, T_HUND, T_HUND + 0.3),
             0.8 + 0.2 * back(seg(t, T_HUND, T_HUND + 0.35)), wt_="Black")
        text(c, "TO DO IT AS A HUMAN", W / 2, 800, 40, WHITE, seg(t, T_HUND + 0.15, T_HUND + 0.5), wt_="ExtraBold")
    cap(c, "BASILISK LIZARD: RUNS ON WATER", t, 0.1, S[1] - 0.08, 300, 52, WHITE)


def foot_scene(c, t, closing=False):
    wy = 1000
    water(c, wy, t, 1.0)
    if not closing:
        k = seg(t, S[1] + 0.1, T_SLAP + 0.15)
        fy = 700 + (wy - 60 - 700) * ein(k)
        cav = seg(t, T_SLAP + 0.1, T_POCK + 0.3)
    else:
        k = seg(t, S[2] + 0.1, T_CLOSE)
        fy = wy - 60 - 260 * eout(k)
        cav = 1.0 - 0.85 * seg(t, T_CLOSE - 0.2, T_CLOSE + 0.6)
    # cavity
    if cav > 0:
        r = skia.Rect.MakeLTRB(W / 2 - 110 * cav, wy - 10, W / 2 + 110 * cav, wy + 360 * cav)
        p = skia.Path(); p.addOval(r)
        fill(c, p, BG1, 0.95); stroke(c, p, CYAN, 3, 0.9, 0.5)
    # webbed-toe foot
    toes = [(-70, 40), (-25, 55), (25, 55), (70, 40)]
    for dx, dy in toes:
        stroke(c, line((W / 2, fy - 20), (W / 2 + dx, fy + dy)), LIZ, 14, 1.0, 0.4)
    stroke(c, line((W / 2, fy - 20), (W / 2, fy - 260)), LIZ, 20, 1.0, 0.4)


def sc_slap(c, t):
    stage(c, t, ground=False)
    foot_scene(c, t, False)
    if t >= T_SLAP:
        sparks(c, W / 2, 990, t, T_SLAP + 0.05, n=14, color=WATER, spread=240, seed=3)
        text(c, "SLAP!", 830, 760, 70, GOLD, seg(t, T_SLAP, T_SLAP + 0.2), wt_="Black")
    if t >= T_POCK:
        text(c, "AIR POCKET", W / 2, 1450, 52, CYAN, seg(t, T_POCK, T_POCK + 0.35), wt_="Black")
    cap(c, "SLAP THE WATER HARD", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_out(c, t):
    stage(c, t, ground=False)
    foot_scene(c, t, True)
    if t >= T_CLOSE - 0.3:
        text(c, "OUT BEFORE IT CLOSES", W / 2, 1450, 50, GOLD, seg(t, T_CLOSE - 0.3, T_CLOSE + 0.1), wt_="Black")
    cap(c, "PULL OUT, NEVER SINK", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_bolt(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, S[3] + 0.1, S[3] + 0.4)
    k1 = seg(t, S[3] + 0.2, S[3] + 0.9)
    k2 = seg(t, T_BOLT, T_BOLT + 0.6)
    full = 800
    for (y, w, colr, lab, k) in ((850, full, GOLD, "NEEDED: ~100 km/h", k1), (1130, full * 0.447, CYAN, "USAIN BOLT: 44 km/h", k2)):
        if k > 0:
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(140, y - 45, 140 + w * eout(k), y + 45), 14, 14)
            fill(c, p, colr, 0.85)
            text(c, lab, 540, y - 90, 44, colr, seg(k, 0.3, 1.0), wt_="Black")
    if t >= T_BOLT + 0.8:
        text(c, "NOT EVEN HALF", W / 2, 1360, 56, RED, seg(t, T_BOLT + 0.8, T_BOLT + 1.1), wt_="Black")
    cap(c, "THE FASTEST HUMAN", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_moon(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[4] + 0.1, S[4] + 0.5)
    c.drawCircle(880, 460, 80, skia.Paint(AntiAlias=True, Color=col((225, 228, 240), a)))
    for dx, dy, r in ((-30, -20, 18), (25, 30, 12), (35, -35, 9)):
        c.drawCircle(880 + dx, 460 + dy, r, skia.Paint(AntiAlias=True, Color=col((175, 180, 200), a)))
    water(c, 1150, t, a)
    bob = 18 * abs(math.sin(t * 7))
    person(c, 480 + 30 * math.sin(t), 1010 - bob, 120, a)
    for i in range(3):
        ring(c, 430 + i * 50, 1154, t, S[4] + 0.3 + i * 0.4 + int((t - S[4]) / 1.2) * 1.2, r=45, color=WATER, life=0.5, w=4)
    if t >= T_MOON:
        text(c, "MOON-LIKE GRAVITY", W / 2, 640, 50, WHITE, seg(t, T_MOON, T_MOON + 0.3), wt_="Black")
        text(c, "≈ 1/6 g: PEOPLE DID IT", W / 2, 710, 40, GOLD, seg(t, T_MOON + 0.2, T_MOON + 0.5), wt_="ExtraBold")
    cap(c, "LOWER GRAVITY CHANGES IT", t, S[4], S[5] - 0.08, 300, 56, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_TRACK - 0.3, T_TRACK + 0.4)
    for i in range(5):
        y = 760 + i * 150
        colr = tuple(int(WATER[j] * (1 - k) + (220, 90, 70)[j] * k) for j in range(3))
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(120, y, 960, y + 120), 10, 10)
        fill(c, p, colr, 0.3); stroke(c, p, colr, 3, 0.9, 0.3)
    if t >= T_TRACK:
        text(c, "POOL → RUNNING TRACK", W / 2, 1600, 50, GOLD, seg(t, T_TRACK, T_TRACK + 0.35), wt_="Black")
    cap(c, "GRAVITY IS THE CATCH", t, S[5], S[6] - 0.02, 300, 60, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_slap), (S[2] - 0.04, sc_out), (S[3] - 0.04, sc_bolt),
          (S[4] - 0.04, sc_moon), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HUND, "ding"), (S[1] - 0.04, "cut"), (T_SLAP, "land"), (S[2] - 0.04, "cut"),
         (T_CLOSE, "whoosh"), (S[3] - 0.04, "cut"), (T_BOLT, "ding"), (S[4] - 0.04, "cut"), (T_MOON, "ding"),
         (S[5] - 0.04, "cut"), (T_TRACK, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "F")],
    riser=(T_MOON - 0.6, T_MOON), hush=(T_TRACK - 0.1, T_TRACK + 0.5),
    sheet=[0.6, T_HUND + 0.6, T_SLAP + 0.3, T_POCK + 0.6, T_CLOSE + 0.2, T_BOLT + 1.2, T_MOON + 0.7, T_TRACK + 0.5])
