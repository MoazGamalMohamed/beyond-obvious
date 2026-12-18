# -*- coding: utf-8 -*-
"""WL-302 "What If You Walked on Jupiter's Volcano Moon?" — Mar 9 2027, B slot. Neon kit episode.

Spine: hook (on Io, volcanoes blast plumes hundreds of km into space) -> fact (most volcanic world known,
400+ active volcanoes) -> puzzle (Io is about the size of our Moon, which went cold long ago) -> cause
(Jupiter's gravity squeezes and stretches it every orbit, like a stress ball) -> tidal heating melts rock
that bursts out -> value (standing there, the ground rises and falls by up to ~100 m). Follow + UP NEXT.
Named: tidal heating (kept going by Io's orbital resonance with Europa and Ganymede).
Sources: NASA Galileo / Juno; Pele plume ~300-400 km high; >400 active volcanoes; Io radius 1,822 km vs Moon
1,737 km; solid-body tide on Io up to ~100 m (Peale, Cassen & Reynolds, Science 1979).
"""
SPEC = {
    "id": "WL-302", "slug": "io-volcano-moon",
    "title": "What If You Walked on Jupiter's Volcano Moon?",
    "lines": [
        "On Jupiter's moon Io, volcanoes blast plumes hundreds of kilometres up into space.",
        "It's the most volcanic world we know, with over four hundred active volcanoes.",
        "Yet Io is only about the size of our Moon, which went cold long ago.",
        "The secret is Jupiter. Its gravity squeezes and stretches Io every orbit, like a stress ball.",
        "All that flexing heats its insides, until molten rock bursts out.",
        "Stand there, and the ground beneath you rises and falls by up to a hundred metres.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.02,
    "sources": [
        "Io: the most volcanically active body known, 400+ active volcanoes (NASA Galileo/Juno)",
        "Plumes such as Pele reach ~300-400 km high",
        "Io radius 1,822 km vs the Moon's 1,737 km",
        "Tidal heating from Jupiter, sustained by the Io-Europa-Ganymede resonance; surface tides up to ~100 m (Peale et al., Science 1979)",
    ],
    "next_tease": "COULD YOU SAIL ON A SEA OF FUEL?",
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


T_IO = CW("io", S[0], S[0] + 1.2)
T_BLAST = CW("blast", S[0], S[0] + 2.4)
T_SPACE = CW("space", S[0], S[0] + 4.4)
T_MOST = CW("most", S[1], S[1] + 0.8)
T_400 = CW("active", S[1], S[1] + 3.4)
T_SIZE = CW("size", S[2], S[2] + 1.6)
T_COLD = CW("cold", S[2], S[2] + 3.4)
T_JUP = CW("jupiter", S[3], S[3] + 1.2)
T_SQ = CW("squeezes", S[3], S[3] + 2.8)
T_BALL = CW("stress", S[3], S[3] + 4.6)
T_FLEX = CW("flexing", S[4], S[4] + 1.0)
T_BURST = CW("bursts", S[4], S[4] + 3.0)
T_STAND = CW("stand", S[5], S[5] + 0.2)
T_RISE = CW("rises", S[5], S[5] + 2.0)
T_HUND = CW("falls", S[5], S[5] + 3.4) + 0.3

IOY = (240, 210, 90)
IOO = (230, 140, 50)
LAVA = (255, 90, 40)
JUP1 = (225, 190, 150)
JUP2 = (180, 120, 90)
MOONC = (170, 175, 190)


def io_disk(c, x, y, r, t, a=1.0, sx=1.0, sy=1.0, glow=0.0):
    c.save(); c.translate(x, y); c.scale(sx, sy)
    glow_blob(c, 0, 0, r * 1.3, IOO, (0.25 + glow) * a)
    sh = skia.GradientShader.MakeRadial((-r * 0.3, -r * 0.3), r * 1.3, [col(IOY, a), col(IOO, a)])
    c.drawCircle(0, 0, r, skia.Paint(AntiAlias=True, Shader=sh))
    for dx, dy, rr in ((-0.4, 0.1, 0.12), (0.3, -0.35, 0.09), (0.2, 0.4, 0.14), (-0.1, -0.5, 0.07), (0.55, 0.1, 0.08)):
        c.drawCircle(dx * r, dy * r, rr * r, skia.Paint(AntiAlias=True, Color=col((70, 40, 30), 0.8 * a)))
        if glow > 0:
            c.drawCircle(dx * r, dy * r, rr * r * 0.5, skia.Paint(AntiAlias=True, Color=col(LAVA, glow * a)))
    c.restore()


def jupiter(c, x, y, r, a=1.0):
    c.save()
    p = skia.Path(); p.addCircle(x, y, r); c.clipPath(p, doAntiAlias=True)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(JUP1, a)))
    for i in range(-5, 6):
        yy = y + i * r * 0.17
        c.drawRect(skia.Rect.MakeLTRB(x - r, yy, x + r, yy + r * 0.07 + (i % 2) * r * 0.03),
                   skia.Paint(Color=col(JUP2, 0.75 * a)))
    c.drawOval(skia.Rect.MakeLTRB(x + r * 0.15, y + r * 0.3, x + r * 0.45, y + r * 0.45),
               skia.Paint(AntiAlias=True, Color=col((200, 90, 60), a)))
    c.restore()
    stroke(c, circle(x, y, r), JUP1, 4, a, 0.6)


def plume(c, x, y, h, k, t, a=1.0, ang=0.0):
    """an umbrella-shaped volcanic plume rising from (x, y), height h, growth k"""
    if k <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang)
    hh = h * eout(k)
    for i in range(14):
        f = (i / 13) - 0.5
        p = skia.Path(); p.moveTo(0, 0)
        p.quadTo(f * h * 0.3, -hh * 0.9, f * h * 1.0, -hh * (0.55 + 0.4 * (1 - abs(f) * 2) ** 0.5))
        stroke(c, p, (255, 210, 130), 3, a * 0.6, 0.6)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.05, 0.4)
    io_disk(c, W / 2, 1380, 420, t, a, glow=0.3)
    plume(c, W / 2 - 150, 1010, 400, seg(t, T_BLAST, T_BLAST + 1.0), t, a, -18)
    plume(c, W / 2 + 230, 1040, 300, seg(t, T_BLAST + 0.4, T_BLAST + 1.4), t, a, 25)
    if t >= T_IO:
        text(c, "IO", W / 2, 1450, 90, WHITE, seg(t, T_IO, T_IO + 0.3) * 0.9, wt_="Black")
    if t >= T_SPACE:
        text(c, "PLUMES ~400 km HIGH", W / 2, 520, 58, GOLD, seg(t, T_SPACE, T_SPACE + 0.4), wt_="Black")
    cap(c, "VOLCANOES INTO SPACE", t, 0.1, S[1] - 0.08, 300, 62, WHITE)


def sc_most(c, t):
    stage(c, t, ground=False)
    io_disk(c, W / 2, 1000, 380, t, 1.0)
    if t >= T_400:
        import random as _r
        rnd = _r.Random(2)
        n = int(60 * seg(t, T_400, T_400 + 1.0))
        for i in range(n):
            ang = rnd.random() * 2 * math.pi; rr = 340 * math.sqrt(rnd.random())
            x = W / 2 + math.cos(ang) * rr; y = 1000 + math.sin(ang) * rr
            c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col(LAVA, 0.95)))
            glow_blob(c, x, y, 26, LAVA, 0.3)
        text(c, "400+ ACTIVE VOLCANOES", W / 2, 1500, 52, LAVA, seg(t, T_400, T_400 + 0.4), wt_="Black")
    if t >= T_MOST:
        text(c, "MOST VOLCANIC WORLD KNOWN", W / 2, 520, 48, GOLD, seg(t, T_MOST, T_MOST + 0.4), wt_="Black")
    cap(c, "NUMBER ONE FOR VOLCANOES", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_size(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.3)
    io_disk(c, 320, 1000, 210, t, a)
    text(c, "IO", 320, 1280, 44, IOY, a, wt_="Black")
    text(c, "1,822 km", 320, 1340, 34, WHITE, a, wt_="ExtraBold")
    if t >= T_SIZE:
        a2 = seg(t, T_SIZE, T_SIZE + 0.4)
        c.drawCircle(780, 1000, 200, skia.Paint(AntiAlias=True, Color=col(MOONC, a2)))
        for dx, dy, rr in ((-0.3, -0.2, 0.18), (0.25, 0.3, 0.12), (0.3, -0.35, 0.1)):
            c.drawCircle(780 + dx * 200, 1000 + dy * 200, rr * 200, skia.Paint(AntiAlias=True, Color=col((120, 125, 140), a2)))
        text(c, "OUR MOON", 780, 1280, 44, MOONC, a2, wt_="Black")
        text(c, "1,737 km", 780, 1340, 34, WHITE, a2, wt_="ExtraBold")
    if t >= T_COLD:
        text(c, "SAME SIZE. ONE DEAD, ONE ERUPTING.", W / 2, 560, 40, GOLD, seg(t, T_COLD, T_COLD + 0.4), wt_="Black")
    cap(c, "SO WHY IS IO HOT?", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_squeeze(c, t):
    stage(c, t, ground=False)
    jupiter(c, 220, 1000, 330, seg(t, S[3], S[3] + 0.3))
    # Io on its orbit; it stretches toward Jupiter near closest approach
    ph = (t - S[3]) * 1.1
    ox, oy = 220 + math.cos(ph) * 640, 1000 + math.sin(ph) * 380
    d = math.hypot(ox - 220, oy - 1000)
    stretch = 1 + 0.35 * max(0, (700 - d) / 300) * seg(t, T_SQ, T_SQ + 0.4)
    orb = skia.Path(); orb.addOval(skia.Rect.MakeLTRB(220 - 640, 1000 - 380, 220 + 640, 1000 + 380))
    stroke(c, orb, DIM, 3, 0.5, 0.2, dash=[12, 12])
    c.save(); c.translate(ox, oy); c.rotate(math.degrees(math.atan2(oy - 1000, ox - 220)))
    io_disk(c, 0, 0, 90, t, 1.0, sx=stretch, sy=1 / stretch ** 0.5)
    c.restore()
    if t >= T_JUP:
        text(c, "JUPITER'S GRAVITY", W / 2, 520, 56, JUP1, seg(t, T_JUP, T_JUP + 0.4), wt_="Black")
    if t >= T_SQ:
        text(c, "SQUEEZE \u2194 STRETCH", W / 2, 1520, 52, GOLD, seg(t, T_SQ, T_SQ + 0.4), wt_="Black")
    if t >= T_BALL:
        text(c, "EVERY 1.8-DAY ORBIT", W / 2, 1590, 36, WHITE, seg(t, T_BALL, T_BALL + 0.4), wt_="ExtraBold")
    cap(c, "A COSMIC STRESS BALL", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_heat(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_FLEX, T_BURST + 0.4)
    sq = 1 + 0.12 * math.sin(t * 9) * (1 - seg(t, T_BURST, T_BURST + 0.6) * 0.5)
    io_disk(c, W / 2, 1050, 300, t, 1.0, sx=sq, sy=1 / sq, glow=0.8 * k)
    if t >= T_FLEX:
        text(c, "TIDAL HEATING", W / 2, 1470, 72, LAVA, seg(t, T_FLEX, T_FLEX + 0.4), wt_="Black")
    if t >= T_BURST:
        plume(c, W / 2 - 110, 770, 300, seg(t, T_BURST, T_BURST + 0.8), t, 1.0, -12)
        plume(c, W / 2 + 160, 800, 240, seg(t, T_BURST + 0.2, T_BURST + 1.0), t, 1.0, 20)
        text(c, "MOLTEN ROCK BURSTS OUT", W / 2, 1570, 46, GOLD, seg(t, T_BURST, T_BURST + 0.4), wt_="Black")
    cap(c, "FLEXING = HEAT", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    # Io's ground under Watt heaving up and down; a 100 m ruler
    bob = 120 * math.sin(seg(t, T_RISE - 0.2, S[6] + 1.0) * math.pi * 2.2)
    gy = 1300 - bob
    p = skia.Path(); p.moveTo(-20, gy + 20); p.quadTo(W / 2, gy - 40, W + 20, gy + 20)
    p.lineTo(W + 20, H); p.lineTo(-20, H); p.close()
    fill(c, p, IOO, 0.65); stroke(c, p, IOY, 5, 1.0, 0.8)
    watt(c, W / 2, gy - 10, 0.6, t, 1.0)
    plume(c, 880, gy + 10, 300, 1.0, t, 0.7, 15)
    if t >= T_RISE:
        a2 = seg(t, T_RISE, T_RISE + 0.4)
        x = 150
        stroke(c, line((x, 1180), (x, 1420)), WHITE, 5, a2, 0.5)
        for yy in (1180, 1420):
            stroke(c, line((x - 18, yy), (x + 18, yy)), WHITE, 5, a2, 0.5)
    if t >= T_HUND:
        text(c, "UP TO ~100 m OF TIDE", W / 2, 560, 58, GOLD, seg(t, T_HUND, T_HUND + 0.4), wt_="Black")
        text(c, "IN SOLID ROCK", W / 2, 640, 40, WHITE, seg(t, T_HUND + 0.1, T_HUND + 0.5), wt_="ExtraBold")
    cap(c, "THE GROUND BREATHES", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_most), (S[2] - 0.04, sc_size), (S[3] - 0.04, sc_squeeze),
          (S[4] - 0.04, sc_heat), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BLAST, "land"), (S[1] - 0.04, "cut"), (T_400, "ding"), (S[2] - 0.04, "cut"),
         (T_SIZE, "land"), (S[3] - 0.04, "cut"), (T_SQ, "whoosh"), (S[4] - 0.04, "cut"), (T_BURST, "land"),
         (S[5] - 0.04, "cut"), (T_HUND, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_SQ - 0.3, T_SQ + 0.4), hush=(T_HUND - 0.1, T_HUND + 0.5),
    sheet=[0.4, T_BLAST + 1.0, T_SPACE + 0.5, T_MOST + 0.5, T_400 + 1.0, T_SIZE + 0.6, T_COLD + 0.5,
           T_SQ + 0.6, T_BALL + 0.6, T_FLEX + 0.5, T_BURST + 0.8, T_RISE + 0.5, T_HUND + 0.6])
