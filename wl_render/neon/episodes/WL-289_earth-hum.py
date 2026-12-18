# -*- coding: utf-8 -*-
"""WL-289 "Why Does the Whole Earth Ring Like a Bell?" — Mar 3 2027, A slot. Neon kit episode.

Spine: hook (the whole Earth is ringing like a bell, all the time) -> fact (it hums a note far too low to hear,
one wave every few minutes) -> proof (even on days with no earthquake, seismometers pick it up) -> cause (the
ocean: long waves pounding the seafloor) -> picture (each push sets the planet faintly vibrating, like tapping a
giant bell) -> name (Earth's 'hum', discovered in 1998). Follow + UP NEXT.
Sources: Nishida, Kobayashi & Fukao; Suda, Nawa & Fukao, Science 279 (1998): continuous free oscillations
('background free oscillations') of the Earth on earthquake-free days, periods ~2-7 min (2-7 mHz).
Rhie & Romanowicz, Nature 431 (2004): the hum is excited by ocean infragravity waves interacting with the
seafloor. Human hearing starts ~20 Hz, about 10,000x higher in pitch.
"""
SPEC = {
    "id": "WL-289", "slug": "earth-hum",
    "title": "Why Does the Whole Earth Ring Like a Bell?",
    "lines": [
        "The whole Earth is ringing like a bell, all the time.",
        "It hums a note far too low to hear, one wave every few minutes.",
        "Even on days without a single earthquake, seismometers still pick it up.",
        "The drummer is the ocean. Long waves pounding the seafloor.",
        "Each push sets the planet faintly vibrating, like tapping a giant bell.",
        "Scientists call it Earth's hum, and they only found it in 1998.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "Suda, Nawa & Fukao, Science 279, 2089 (1998); Nishida & Kobayashi: continuous free oscillations",
        "Periods ~2-7 minutes (frequencies ~2-7 mHz), far below hearing (~20 Hz)",
        "Rhie & Romanowicz, Nature 431, 552 (2004): excited by ocean infragravity waves on the seafloor",
        "Recorded on earthquake-free days by global seismometer networks",
    ],
    "next_tease": "WHAT IF YOU DROPPED A MAGNET DOWN A COPPER PIPE?",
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


T_BELL = CW("bell", S[0], S[0] + 2.0)
T_LOW = CW("low", S[1], S[1] + 1.2)
T_MIN = CW("minutes", S[1], S[1] + 3.0)
T_QUAKE = CW("earthquake", S[2], S[2] + 1.6)
T_SEIS = CW("seismo", S[2], S[2] + 2.8)
T_OCEAN = CW("ocean", S[3], S[3] + 1.0)
T_POUND = CW("pounding", S[3], S[3] + 2.4)
T_PUSH = CW("push", S[4], S[4] + 0.3)
T_TAP = CW("tapping", S[4], S[4] + 2.8)
T_HUM = CW("hum", S[5], S[5] + 1.4)
T_1998 = CW("1998", S[5], S[5] + 3.0)

OCEAN = (60, 120, 220)
LAND = (80, 200, 140)
BELLC = (255, 198, 58)


def earth(c, x, y, r, t, a=1.0, wob=0.0):
    rr = r * (1 + wob)
    ry = r * (1 - wob)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - rr, y - ry, x + rr, y + ry))
    glow_blob(c, x, y, r * 1.4, OCEAN, 0.15 * a)
    fill(c, p, OCEAN, a)
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for i, (u, v, s) in enumerate(((-0.35, -0.3, 0.42), (0.25, 0.15, 0.5), (-0.1, 0.5, 0.28))):
        q = skia.Path()
        for k in range(14):
            ang = k * 2 * math.pi / 14
            rk = s * r * (0.55 + 0.25 * math.sin(ang * 3 + i) + 0.12 * math.cos(ang * 5 + i * 2))
            px, py = x + u * r + rk * math.cos(ang), y + v * r + rk * 0.7 * math.sin(ang)
            q.moveTo(px, py) if k == 0 else q.lineTo(px, py)
        q.close(); fill(c, q, LAND, 0.85 * a)
    c.restore()
    stroke(c, p, (140, 190, 255), 4, a, 0.5)


def rings(c, x, y, r0, t, a=1.0, color=GOLD, n=3, spd=0.6):
    for i in range(n):
        ph = ((t * spd + i / n) % 1.0)
        stroke(c, circle(x, y, r0 + 260 * ph), color, 4, a * (1 - ph), 0.8)


def bell(c, x, y, s, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    p = skia.Path(); p.moveTo(-40 * s, -120 * s)
    p.cubicTo(-50 * s, -150 * s, 50 * s, -150 * s, 40 * s, -120 * s)
    p.cubicTo(70 * s, -40 * s, 70 * s, 20 * s, 110 * s, 60 * s)
    p.lineTo(-110 * s, 60 * s)
    p.cubicTo(-70 * s, 20 * s, -70 * s, -40 * s, -40 * s, -120 * s); p.close()
    fill(c, p, BELLC, 0.35 * a); stroke(c, p, BELLC, 6, a, 1.0)
    c.drawCircle(0, 78 * s, 18 * s, skia.Paint(AntiAlias=True, Color=col(BELLC, a)))
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    w = 0.02 * math.sin(t * 9)
    earth(c, W / 2, 960, 300, t, 1.0, w)
    rings(c, W / 2, 960, 310, t, 1.0)
    if t >= T_BELL:
        bell(c, W / 2, 1480, 1.0, seg(t, T_BELL, T_BELL + 0.4), 8 * math.sin(t * 6))
    cap(c, "EARTH IS RINGING", t, 0.0, S[1] - 0.08, 300, 76, WHITE)


def sc_note(c, t):
    stage(c, t, ground=False)
    g = seg(t, S[1], S[1] + 0.4)
    # one very slow wave across the screen vs an audible buzz
    x0, x1, y = 90, 990, 880
    p = skia.Path(); p.moveTo(x0, y)
    for i in range(0, 901, 6):
        p.lineTo(x0 + i, y - 120 * math.sin(2 * math.pi * i / 900.0 + t * 0.4))
    stroke(c, p, GOLD, 6, g, 1.0)
    text(c, "EARTH'S NOTE: 1 WAVE / ~5 MIN", W / 2, 1060, 40, GOLD, g, wt_="Black")
    if t >= T_LOW:
        g2 = seg(t, T_LOW, T_LOW + 0.4)
        p2 = skia.Path(); p2.moveTo(x0, 1260)
        for i in range(0, 901, 3):
            p2.lineTo(x0 + i, 1260 - 40 * math.sin(2 * math.pi * i / 22.0))
        stroke(c, p2, CYAN, 3, g2, 0.6)
        text(c, "LOWEST SOUND YOU CAN HEAR: 20 Hz", W / 2, 1360, 34, CYAN, g2, wt_="Black")
    if t >= T_MIN:
        text(c, "~10⁴× TOO LOW TO HEAR", W / 2, 1480, 52, WHITE, seg(t, T_MIN, T_MIN + 0.4), wt_="Black")
    cap(c, "FAR TOO LOW TO HEAR", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def seismo(c, x, y, w, t, a=1.0, quake=False):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeXYWH(x - w / 2, y - 160, w, 320), 20, 20)
    fill(c, p, (20, 26, 50), a); stroke(c, p, WHITE, 4, a, 0.3)
    tr = skia.Path(); tr.moveTo(x - w / 2 + 20, y)
    for i in range(0, int(w) - 40, 4):
        amp = 30 * math.sin(i * 0.03 + t * 2) + 8 * math.sin(i * 0.4 + t * 9)
        tr.lineTo(x - w / 2 + 20 + i, y - amp)
    stroke(c, tr, GOLD, 4, a, 0.8)


def sc_proof(c, t):
    stage(c, t, ground=False)
    g = seg(t, S[2], S[2] + 0.4)
    seismo(c, W / 2, 960, 860, t, g)
    if t >= T_QUAKE:
        g2 = seg(t, T_QUAKE, T_QUAKE + 0.4)
        text(c, "EARTHQUAKES TODAY: 0", W / 2, 680, 54, RED, g2, wt_="Black")
    if t >= T_SEIS:
        text(c, "STILL HUMMING", W / 2, 1260, 70, GOLD, seg(t, T_SEIS, T_SEIS + 0.4), wt_="Black")
    cap(c, "NO QUAKE, STILL RINGING", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_ocean(c, t):
    stage(c, t, ground=False)
    # cross-section: long ocean waves pressing on the seafloor
    sea_top, floor = 760, 1350
    p = skia.Path(); p.moveTo(-20, sea_top)
    for xx in range(-20, W + 40, 20):
        p.lineTo(xx, sea_top + 40 * math.sin(xx * 0.008 - t * 2.0))
    p.lineTo(W + 20, floor); p.lineTo(-20, floor); p.close()
    fill(c, p, OCEAN, 0.45); stroke(c, p, (140, 190, 255), 4, 1.0, 0.5)
    rock = skia.Path(); rock.addRect(skia.Rect.MakeLTRB(-20, floor, W + 20, H + 20)); fill(c, rock, (70, 60, 80), 0.9)
    stroke(c, line((-20, floor), (W + 20, floor)), (160, 140, 170), 4, 1.0, 0.3)
    if t >= T_POUND:
        g = seg(t, T_POUND, T_POUND + 0.3)
        for i in range(5):
            x = 120 + i * 210
            ph = (t * 1.5 + i * 0.3) % 1.0
            stroke(c, line((x, floor - 160), (x, floor - 20)), GOLD, 6, g * (1 - ph), 0.8)
            text(c, "v", x, floor - 10, 44, GOLD, g * (1 - ph), wt_="Black")
            rings(c, x, floor, 10, t + i * 0.2, g * 0.25, GOLD, 1, 0.9)
    if t >= T_OCEAN:
        text(c, "THE OCEAN IS THE DRUMMER", W / 2, 600, 50, CYAN, seg(t, T_OCEAN, T_OCEAN + 0.4), wt_="Black")
    cap(c, "WAVES DRUM THE SEAFLOOR", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_tap(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_TAP, T_TAP + 0.2)
    w = 0.03 * math.sin(t * 12) * (0.4 + 0.6 * k)
    earth(c, W / 2, 900, 260, t, 1.0, w)
    rings(c, W / 2, 900, 270, t, 1.0)
    if t >= T_TAP:
        text(c, "ONE GIANT BELL", W / 2, 1360, 70, GOLD, seg(t, T_TAP, T_TAP + 0.4), wt_="Black")
    cap(c, "THE WHOLE PLANET VIBRATES", t, S[4], S[5] - 0.08, 300, 58, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    earth(c, W / 2, 900, 220, t, 1.0, 0.02 * math.sin(t * 9))
    rings(c, W / 2, 900, 230, t, 0.8)
    if t >= T_HUM:
        text(c, "EARTH'S HUM", W / 2, 1300, 100, GOLD, seg(t, T_HUM, T_HUM + 0.3), 0.8 + 0.2 * back(seg(t, T_HUM, T_HUM + 0.3)))
    if t >= T_1998:
        text(c, "DISCOVERED IN 1998", W / 2, 1410, 46, WHITE, seg(t, T_1998, T_1998 + 0.4), wt_="Black")
    cap(c, "IT HAS A NAME", t, S[5], S[6] - 0.02, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_note), (S[2] - 0.04, sc_proof), (S[3] - 0.04, sc_ocean),
          (S[4] - 0.04, sc_tap), (S[5] - 0.04, sc_name)]


def cues():
    c = [(0.02, "open"), (T_BELL, "ding"), (S[1] - 0.04, "cut"), (T_MIN, "pick"), (S[2] - 0.04, "cut"),
         (T_SEIS, "ding2"), (S[3] - 0.04, "cut"), (T_POUND, "land"), (S[4] - 0.04, "cut"), (T_TAP, "ding"),
         (S[5] - 0.04, "cut"), (T_HUM, "drop")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "C"), (S[2], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_TAP - 0.6, T_TAP + 0.2), hush=(T_HUM - 0.1, T_HUM + 0.4),
    sheet=[0.06, T_BELL + 0.6, T_MIN + 0.5, T_SEIS + 0.5, T_POUND + 0.6, T_TAP + 0.5, T_1998 + 0.5])
