# -*- coding: utf-8 -*-
"""WL-326 "What If You Could Swim in Liquid Metal?" — Mar 21 2027, B slot. Neon kit episode.

Mercury: liquid at room temperature (mp -38.8 C), density 13.5 g/cm3; human body ~1.0 g/cm3 -> floats with ~1/13.5 = 7.4% submerged (Archimedes' principle). Gallium melts at 29.8 C (6.1 g/cm3). Mercury vapor is toxic.
"""
SPEC = {
    "id": 'WL-326', "slug": 'liquid-metal',
    "title": 'What If You Could Swim in Liquid Metal?',
    "lines": [
        "Fall into a pool of liquid mercury, and you wouldn't sink. You'd float like a cork.",
        'Mercury is a metal that stays liquid at room temperature.',
        "It's over thirteen times denser than water, and your body is about as dense as water.",
        'So only about seven percent of you would dip below the surface.',
        "You couldn't swim down if you tried. The metal would push you right back up.",
        "Just don't stay long. Its vapor is toxic.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Mercury: melting point -38.8 C, density 13.5 g/cm3 (CRC Handbook)',
        "Human body density ~1.0 g/cm3 -> floats with ~1/13.5 = 7% submerged (Archimedes' principle)",
        'Mercury vapor is toxic (WHO)',
    ],
    "next_tease": 'WHY DO JUPITER AND SATURN HAVE AURORAS?',
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SINK = CW("sink", S[0], S[0] + 2.4)
T_CORK = CW("cork", S[0], S[0] + 3.6)
T_ROOM = CW("room", S[1], S[1] + 1.8)
T_DENSER = CW("denser", S[2], S[2] + 1.6)
T_BODY = CW("body", S[2], S[2] + 2.6)
T_SEVEN = CW("below", S[3], S[3] + 2.0)
T_SWIM = CW("swim", S[4], S[4] + 0.6)
T_PUSH = CW("push", S[4], S[4] + 2.4)
T_VAPOR = CW("vapor", S[5], S[5] + 1.0)
T_TOXIC = CW("toxic", S[5], S[5] + 1.4)

HG = (200, 206, 220); HG2 = (120, 128, 150); SKIN = (255, 196, 160)
SURF = 1150


def pool(c, t, a=1.0):
    p = skia.Path(); p.moveTo(0, SURF)
    for xx in range(0, int(W) + 20, 20): p.lineTo(xx, SURF + 6 * math.sin(xx * 0.02 + t * 2))
    p.lineTo(W, H); p.lineTo(0, H); p.close()
    sh = skia.GradientShader.MakeLinear([(0, SURF), (0, H)], [col(HG, a), col(HG2, a), col((50, 55, 75), a)], [0.0, 0.3, 1.0])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    for i in range(5):
        y = SURF + 40 + i * 70
        stroke(c, line((80 + (t * 40 + i * 130) % 300, y), (380 + (t * 40 + i * 130) % 300, y)), WHITE, 3, 0.25 * a, 0.2)
    stroke(c, p, WHITE, 3, 0.8 * a, 0.5)


def floater(c, x, y, s, a=1.0, sub=0.07):
    # a person lying flat; `sub` = fraction of body thickness below the surface line y
    th = s * 0.5
    top = y - th * (1 - sub)
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(x - s * 1.6, top, x + s * 0.9, top + th), th / 2, th / 2)
    fill(c, body, SKIN, a)
    c.drawCircle(x + s * 1.25, top + th * 0.5, th * 0.62, skia.Paint(AntiAlias=True, Color=col(SKIN, a)))
    for sd in (-1, 1):
        stroke(c, line((x - s * 0.1, top + th * 0.3), (x + s * 0.25, top - th * 0.9 * (0.6 + 0.4 * sd))), SKIN, th * 0.35, a, 0.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    bob = 6 * math.sin(t * 2.2)
    floater(c, W / 2, SURF + bob, 200, 1.0, 0.07)
    pool(c, t)
    if t >= T_SINK:
        text(c, "LIQUID MERCURY", W / 2, 1500, 48, HG, seg(t, T_SINK, T_SINK + 0.4), wt_="Black")
    if t >= T_CORK:
        text(c, "YOU'D FLOAT LIKE A CORK", W / 2, 620, 48, GOLD, seg(t, T_CORK, T_CORK + 0.4), wt_="Black")
    cap(c, "A POOL OF METAL", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def drop(c, x, y, r, a=1.0):
    sh = skia.GradientShader.MakeRadial((x - r * 0.35, y - r * 0.4), r * 1.3, [col(WHITE, a), col(HG, a), col(HG2, a)], [0.0, 0.35, 1.0])
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.7, x + r, y + r * 0.7))
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))


def sc_room(c, t):
    stage(c, t, ground=False)
    tbl = skia.Path(); tbl.addRect(skia.Rect.MakeLTRB(80, 1180, 1000, 1200)); fill(c, tbl, DIM, 0.8)
    rnd = random.Random(8)
    for i in range(7):
        r = rnd.uniform(30, 90)
        drop(c, 180 + i * 125 + rnd.uniform(-20, 20), 1180 - r * 0.7, r, seg(t, S[1] + i * 0.08, S[1] + 0.3 + i * 0.08))
    if t >= T_ROOM:
        text(c, "LIQUID AT ROOM TEMPERATURE", W / 2, 600, 42, HG, seg(t, T_ROOM, T_ROOM + 0.4), wt_="Black")
        text(c, "MELTS AT −39 °C", W / 2, 670, 38, WHITE, seg(t, T_ROOM + 0.2, T_ROOM + 0.6), wt_="Black")
    cap(c, "A METAL THAT FLOWS", t, S[1], S[2] - 0.08, 300, 62, WHITE)


def sc_density(c, t):
    stage(c, t, ground=False)
    x0, yb, full = 160, 1350, 760
    rows = [("WATER", 1.0, (90, 170, 255)), ("YOU", 1.0, SKIN), ("MERCURY", 13.5, HG)]
    full = 740
    for i, (lab, d, colr) in enumerate(rows):
        y = 820 + i * 190
        k = eout(seg(t, (T_DENSER if i == 2 else S[2]) - 0.2 + (0 if i == 2 else i * 0.15), (T_DENSER if i == 2 else S[2]) + 0.6))
        w = full * d / 13.5 * k
        bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x0, y, x0 + max(w, 8), y + 80), 16, 16)
        fill(c, bp, colr, 0.85)
        text(c, lab, x0 + 90, y - 30, 30, colr, 1.0, wt_="Black")
        text(c, "%.1f g/cm³" % d, min(x0 + max(w, 8) + 120, x0 + max(w, 8) - 130 if d > 2 else 9999), y + 40, 32, BG1 if d > 2 else WHITE, seg(k, 0.6, 1.0), wt_="Black")
    if t >= T_DENSER:
        text(c, "13.5× DENSER THAN WATER", W / 2, 600, 48, GOLD, seg(t, T_DENSER, T_DENSER + 0.4), wt_="Black")
    cap(c, "DENSITY", t, S[2], S[3] - 0.08, 300, 70, WHITE)


def sc_seven(c, t):
    stage(c, t, ground=False)
    floater(c, W / 2, SURF, 230, 1.0, 0.07)
    pool(c, t)
    if t >= T_SEVEN:
        a2 = seg(t, T_SEVEN, T_SEVEN + 0.4)
        stroke(c, line((120, SURF), (960, SURF)), RED, 4, a2, 0.6, dash=[14, 10])
        text(c, "ONLY ~7% BELOW THE SURFACE", W / 2, 640, 44, GOLD, a2, wt_="Black")
        text(c, "1 ÷ 13.5 ≈ 0.07", W / 2, 1500, 44, WHITE, a2, wt_="Black")
    cap(c, "RIDING HIGH", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_push(c, t):
    stage(c, t, ground=False)
    dive = math.sin(seg(t, T_SWIM, T_PUSH + 0.6) * math.pi) * 0.25
    floater(c, W / 2, SURF, 230, 1.0, 0.07 + dive)
    pool(c, t)
    if t >= T_PUSH:
        a2 = seg(t, T_PUSH, T_PUSH + 0.3)
        for dx in (-160, 0, 160):
            stroke(c, line((W / 2 + dx, SURF + 330), (W / 2 + dx, SURF + 80)), CYAN, 10, a2, 0.8)
            fill(c, poly((W / 2 + dx - 26, SURF + 100), (W / 2 + dx + 26, SURF + 100), (W / 2 + dx, SURF + 50)), CYAN, a2)
        text(c, "BUOYANCY PUSHES YOU UP", W / 2, 600, 44, CYAN, a2, wt_="Black")
        text(c, "ARCHIMEDES' PRINCIPLE", W / 2, 660, 34, WHITE, a2, wt_="ExtraBold")
    cap(c, "YOU CAN'T DIVE", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_toxic(c, t):
    stage(c, t, ground=False)
    floater(c, W / 2, SURF, 200, 1.0, 0.07)
    pool(c, t)
    if t >= T_VAPOR:
        a2 = seg(t, T_VAPOR, T_VAPOR + 0.5)
        for i in range(6):
            x = 150 + i * 160
            wp = skia.Path(); wp.moveTo(x, SURF - 10)
            ph = t * 2 + i
            wp.cubicTo(x + 40 * math.sin(ph), SURF - 120, x - 40 * math.sin(ph), SURF - 220, x + 20 * math.sin(ph), SURF - 320)
            stroke(c, wp, (180, 255, 190), 6, 0.6 * a2, 0.8)
    if t >= T_TOXIC:
        text(c, "⚠ TOXIC VAPOR", W / 2, 620, 60, RED, seg(t, T_TOXIC, T_TOXIC + 0.3), wt_="Black")
    cap(c, "DON'T STAY LONG", t, S[5], S[6] - 0.02, 300, 66, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_room), (S[2] - 0.04, sc_density), (S[3] - 0.04, sc_seven),
          (S[4] - 0.04, sc_push), (S[5] - 0.04, sc_toxic)]


def cues():
    return sorted([(0.02, "open"), (T_CORK, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_DENSER, "ding"),
                   (S[3] - 0.04, "cut"), (T_SEVEN, "ding"), (S[4] - 0.04, "cut"), (T_PUSH, "land"), (S[5] - 0.04, "cut"), (T_TOXIC, "no")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "Em")],
    riser=(T_DENSER - 0.3, T_BODY + 0.2), hush=(T_ROOM - 0.1, T_ROOM + 0.4),
    sheet=[0.06, T_CORK + 0.6, T_ROOM + 0.8, T_BODY + 0.6, T_SEVEN + 0.8, T_PUSH + 0.6, T_TOXIC + 0.6])
