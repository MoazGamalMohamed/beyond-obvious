# -*- coding: utf-8 -*-
"""WL-299 "Why Do Some Sand Dunes Sing?" — Mar 8 2027, A slot. Neon kit episode.

Spine: hook (some dunes sing: slide down one and it hums like an organ) -> loud (deep, steady note heard
kilometres away) -> condition (only dry, round grains all about the same size) -> mechanism (an avalanche: the
grains collide in sync and the sliding layer vibrates like a loudspeaker) -> name (booming dunes, ~100 Hz)
-> value (the desert isn't silent). Follow + UP NEXT.
Named: booming (singing) dunes; synchronized grain collisions in a shear avalanche.
Sources: Andreotti, PRL 93, 238001 (2004); Douady et al., PRL 97, 018002 (2006); Vriend et al., GRL (2007);
booming frequencies ~70-105 Hz, audible up to ~10 km; ~35 booming dunes known worldwide.
"""
SPEC = {
    "id": "WL-299", "slug": "singing-dunes",
    "title": "Why Do Some Sand Dunes Sing?",
    "lines": [
        "Some sand dunes sing. Slide down one, and it hums like a giant organ.",
        "The note is deep and steady, and can be heard kilometres away.",
        "It only works with dry, round grains, almost all the same size.",
        "When the sand avalanches, the grains collide in sync, and the whole layer vibrates.",
        "They're called booming dunes, and they hum at around a hundred hertz.",
        "So the desert isn't silent. Some of it is quietly singing.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Booming dunes emit a loud low hum during sand avalanches (Andreotti, PRL 2004; Douady et al., PRL 2006)",
        "Typical frequency ~70-105 Hz; audible up to ~10 km",
        "Requires dry, well-sorted, rounded grains; ~35 booming dunes known worldwide",
        "Mechanism: synchronized grain collisions in the sliding layer make it vibrate like a loudspeaker",
    ],
    "next_tease": "WHAT IF YOU POURED WATER ON THE MOON?",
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


T_SING = CW("sing", S[0], S[0] + 1.0)
T_SLIDE = CW("slide", S[0], S[0] + 1.6)
T_HUM = CW("hums", S[0], S[0] + 3.0)
T_DEEP = CW("deep", S[1], S[1] + 0.8)
T_KM = CW("heard", S[1], S[1] + 2.4)
T_DRY = CW("dry", S[2], S[2] + 1.2)
T_SAME = CW("same", S[2], S[2] + 3.0)
T_AVAL = CW("avalanche", S[3], S[3] + 1.0)
T_SYNC = CW("sync", S[3], S[3] + 2.6)
T_VIB = CW("vibrates", S[3], S[3] + 4.0)
T_BOOM = CW("booming", S[4], S[4] + 1.0)
T_HZ = CW("hertz", S[4], S[4] + 3.2) - 0.5
T_SILENT = CW("silent", S[5], S[5] + 1.4)
T_QUIET = CW("quietly", S[5], S[5] + 3.0)

SAND = (236, 190, 110)
SAND_D = (176, 126, 70)


def dune_path(base=1500, peak=(620, 820)):
    p = skia.Path(); p.moveTo(-40, base)
    p.cubicTo(200, base - 60, 420, peak[1] + 60, peak[0], peak[1])
    p.lineTo(W + 40, base - 10)
    p.lineTo(W + 40, H); p.lineTo(-40, H); p.close()
    return p


def dune(c, a=1.0, glow=0.0):
    p = dune_path()
    sh = skia.GradientShader.MakeLinear([(0, 820), (0, H)], [col(SAND, 0.85 * a), col(SAND_D, 0.9 * a)])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    crest = skia.Path(); crest.moveTo(-40, 1500); crest.cubicTo(200, 1440, 420, 880, 620, 820); crest.lineTo(W + 40, 1490)
    stroke(c, crest, (255, 225, 160), 5, a, 0.8 + glow)


def slip_point(k):
    """a point on the slip face (right side), k 0 = crest, 1 = base"""
    return lerp(620, W + 40, k), lerp(820, 1490, k)


def sound_rings(c, x, y, t, a=1.0, n=4, speed=0.8, rmax=520, color=GOLD):
    for i in range(n):
        ph = ((t * speed) + i / n) % 1.0
        stroke(c, circle(x, y, 60 + rmax * ph), color, 5, a * (1 - ph), 0.8, core=False)


def avalanche(c, t, t0, a=1.0, vib=0.0):
    """a sheet of sand sliding down the slip face; vib = visible vibration of the layer"""
    k = seg(t, t0, t0 + 2.0)
    if k <= 0: return
    p = skia.Path()
    n = 24
    for i in range(n + 1):
        f = i / n * k
        x, y = slip_point(f)
        off = -26 + vib * 12 * math.sin(t * 40 + i * 1.3)
        if i == 0: p.moveTo(x, y + off)
        else: p.lineTo(x, y + off)
    stroke(c, p, (255, 232, 170), 12, a, 1.0)


def wave(c, x0, x1, y, amp, cycles, t, a=1.0, color=GOLD):
    p = skia.Path()
    for i in range(201):
        f = i / 200
        xx = lerp(x0, x1, f); yy = y + amp * math.sin(2 * math.pi * cycles * f - t * 8)
        if i == 0: p.moveTo(xx, yy)
        else: p.lineTo(xx, yy)
    stroke(c, p, color, 6, a, 1.0)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    dune(c, seg(t, 0.05, 0.3))
    k = seg(t, T_SLIDE, S[1])
    x, y = slip_point(0.05 + 0.55 * ein(k))
    watt(c, x, y - 6, 0.6, t, seg(t, 0.1, 0.4))
    avalanche(c, t, T_SLIDE)
    if t >= T_HUM:
        sound_rings(c, x, y - 60, t, seg(t, T_HUM, T_HUM + 0.4))
        text(c, "HMMMMMMMM\u2026", W / 2, 560, 70, GOLD, seg(t, T_HUM, T_HUM + 0.4), wt_="Black")
    cap(c, "THIS DUNE SINGS", t, 0.1, S[1] - 0.08, 300, 70, WHITE)


def sc_loud(c, t):
    stage(c, t, ground=False)
    dune(c)
    avalanche(c, t, S[1] - 2.0, 1.0, 1.0)
    sound_rings(c, 900, 1100, t, 1.0, n=5, speed=0.6, rmax=900)
    if t >= T_DEEP:
        wave(c, 120, 960, 560, 40, 3, t, seg(t, T_DEEP, T_DEEP + 0.4))
        text(c, "DEEP + STEADY", W / 2, 680, 48, GOLD, seg(t, T_DEEP, T_DEEP + 0.4), wt_="Black")
    if t >= T_KM:
        text(c, "HEARD UP TO ~10 km AWAY", W / 2, 1720, 46, WHITE, seg(t, T_KM, T_KM + 0.4), wt_="Black")
    cap(c, "LOUD AND LOW", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_grains(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.3)
    import random as _r
    rnd = _r.Random(3)
    # left: mixed grains (silent); right: round, same-size grains (sings)
    for i in range(30):
        x = 140 + rnd.random() * 300; y = 760 + rnd.random() * 560
        r = 14 + rnd.random() * 30
        pts = [(x + r * math.cos(k * 1.2566 + rnd.random() * 0.6) * (0.7 + 0.5 * rnd.random()),
                y + r * math.sin(k * 1.2566 + rnd.random() * 0.6) * (0.7 + 0.5 * rnd.random())) for k in range(5)]
        fill(c, poly(*pts), SAND_D, 0.8 * a)
    for ix in range(6):
        for iy in range(10):
            x = 640 + ix * 56 + (iy % 2) * 28; y = 770 + iy * 56
            c.drawCircle(x, y, 24, skia.Paint(AntiAlias=True, Color=col(SAND, a)))
    text(c, "MIXED, JAGGED", 290, 1420, 36, DIM, a, wt_="ExtraBold")
    text(c, "SILENT", 290, 1480, 44, DIM, a, wt_="Black")
    if t >= T_DRY:
        a2 = seg(t, T_DRY, T_DRY + 0.4)
        text(c, "DRY, ROUND, SAME SIZE", 780, 1420, 36, SAND, a2, wt_="ExtraBold")
        text(c, "SINGS", 780, 1480, 44, GOLD, a2, wt_="Black")
    if t >= T_SAME:
        ring(c, 780, 1050, t, T_SAME, 300, GOLD, 0.6)
    cap(c, "ONLY THE RIGHT SAND", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_mech(c, t):
    stage(c, t, ground=False)
    # zoom on the sliding layer: rows of grains shearing over a still bed, moving in lockstep
    a = seg(t, S[3], S[3] + 0.3)
    syncd = seg(t, T_SYNC, T_SYNC + 0.4)
    for iy in range(6):
        moving = iy < 3
        for ix in range(12):
            off = ((t * 160) % 64) if moving else 0
            jit = (1 - syncd) * 10 * math.sin(ix * 7.3 + iy * 3.1 + t * 13) if moving else 0
            bob = syncd * 10 * math.sin(t * 2 * math.pi * 4) if moving else 0
            x = 60 + ix * 64 + off + (iy % 2) * 32 + jit
            y = 760 + iy * 64 + bob
            cl = (255, 225, 150) if moving else SAND_D
            c.drawCircle(x, y, 28, skia.Paint(AntiAlias=True, Color=col(cl, a)))
    if t >= T_AVAL:
        stroke(c, line((120, 680), (900, 680)), WHITE, 5, seg(t, T_AVAL, T_AVAL + 0.3), 0.6)
        fill(c, poly((930, 680), (890, 660), (890, 700)), WHITE, seg(t, T_AVAL, T_AVAL + 0.3))
        text(c, "SLIDING LAYER", W / 2, 620, 40, WHITE, seg(t, T_AVAL, T_AVAL + 0.3), wt_="ExtraBold")
    if t >= T_SYNC:
        text(c, "COLLISIONS IN SYNC", W / 2, 1300, 50, GOLD, syncd, wt_="Black")
    if t >= T_VIB:
        text(c, "\u2192 THE LAYER VIBRATES LIKE A SPEAKER", W / 2, 1380, 34, WHITE, seg(t, T_VIB, T_VIB + 0.4), wt_="ExtraBold")
    cap(c, "GRAINS IN LOCKSTEP", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    dune(c, 1.0, 0.5)
    avalanche(c, t, S[4] - 2.0, 1.0, 1.0)
    if t >= T_BOOM:
        text(c, "BOOMING DUNES", W / 2, 520, 84, GOLD, seg(t, T_BOOM, T_BOOM + 0.4), wt_="Black")
    if t >= T_HZ:
        a2 = seg(t, T_HZ, T_HZ + 0.4)
        wave(c, 120, 960, 630, 30, 5, t, a2, CYAN)
        text(c, "\u2248 100 Hz", W / 2, 720, 60, CYAN, a2, wt_="Black")
    cap(c, "THEY HAVE A NAME", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    dune(c, 1.0)
    a2 = seg(t, T_SILENT, T_SILENT + 0.4)
    sound_rings(c, 620, 820, t, 0.6 * a2, n=4, speed=0.4, rmax=700)
    if t >= T_QUIET:
        text(c, "THE DESERT IS SINGING", W / 2, 560, 58, GOLD, seg(t, T_QUIET, T_QUIET + 0.4), wt_="Black")
    cap(c, "NOT SILENT AT ALL", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_loud), (S[2] - 0.04, sc_grains), (S[3] - 0.04, sc_mech),
          (S[4] - 0.04, sc_name), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HUM, "ding"), (S[1] - 0.04, "cut"), (T_KM, "land"), (S[2] - 0.04, "cut"),
         (T_SAME, "ding"), (S[3] - 0.04, "cut"), (T_SYNC, "whoosh"), (S[4] - 0.04, "cut"), (T_BOOM, "land"),
         (S[5] - 0.04, "cut"), (T_QUIET, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_SYNC - 0.3, T_SYNC + 0.4), hush=(T_QUIET - 0.1, T_QUIET + 0.5),
    sheet=[0.4, T_HUM + 0.6, T_DEEP + 0.5, T_KM + 0.6, T_DRY + 0.5, T_SAME + 0.6, T_AVAL + 0.5,
           T_VIB + 0.6, T_BOOM + 0.5, T_HZ + 0.6, T_SILENT + 0.5, T_QUIET + 0.6])
