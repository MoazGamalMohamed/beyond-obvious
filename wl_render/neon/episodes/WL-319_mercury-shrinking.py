# -*- coding: utf-8 -*-
"""WL-319 "Why Is Mercury Slowly Shrinking?" — Mar 18 2027, A slot. Neon kit episode.

MESSENGER: Mercury's radius has contracted by up to ~7 km since its crust formed (Byrne et al., Nat. Geosci. 2014); lobate scarps (thrust-fault cliffs) e.g. Enterprise Rupes ~1,000 km long, up to ~3 km high; small young scarps imply ongoing contraction (Watters et al., Nat. Geosci. 2016). Cause: cooling of a huge iron core (~85% of radius).
"""
SPEC = {
    "id": 'WL-319', "slug": 'mercury-shrinking',
    "title": 'Why Is Mercury Slowly Shrinking?',
    "lines": [
        'The smallest planet in our solar system is still getting smaller.',
        "Mercury's huge iron core is slowly cooling, and as it cools, it shrinks.",
        'The rocky crust has to follow, so it cracks and shoves itself up into giant cliffs.',
        'Some of these cliffs run a thousand kilometres, and stand three kilometres tall.',
        'In all, Mercury has lost about seven kilometres off its radius.',
        'Like an apple drying out, the whole planet is wrinkling.',
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'NASA MESSENGER: Mercury radius contracted by up to ~7 km (Byrne et al., Nature Geoscience 2014)',
        'Lobate scarps (thrust faults), e.g. Enterprise Rupes ~1,000 km long, up to ~3 km high',
        'Small, young scarps -> still contracting today (Watters et al., Nature Geoscience 2016)',
        "Iron core ~85% of Mercury's radius; cooling core contracts the planet",
    ],
    "next_tease": 'WHAT IF YOU COULD SEE HEAT LIKE A SNAKE?',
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


T_SMALL = CW("smaller", S[0], S[0] + 3.0)
T_CORE = CW("iron", S[1], S[1] + 1.0)
T_SHRINK = CW("shrinks", S[1], S[1] + 3.2)
T_CRACK = CW("cracks", S[2], S[2] + 1.8)
T_CLIFF = CW("cliffs", S[2], S[2] + 3.6)
T_RUN = CW("run", S[3], S[3] + 0.8)
T_TALL = CW("tall", S[3], S[3] + 3.0)
T_LOST = CW("lost", S[4], S[4] + 1.0)
T_RAD = CW("radius", S[4], S[4] + 3.0)
T_APPLE = CW("apple", S[5], S[5] + 0.6)
T_WRINK = CW("wrinkling", S[5], S[5] + 2.6)

MER = (170, 168, 178); MER2 = (214, 212, 222); IRON = (230, 120, 60)
CRATERS = [(-0.4, -0.3, 0.16), (0.3, -0.45, 0.1), (0.15, 0.2, 0.2), (-0.5, 0.35, 0.09), (0.55, 0.15, 0.08), (-0.1, 0.6, 0.12), (-0.2, -0.05, 0.07)]


def mercury(c, cx, cy, r, a=1.0, scarp=0.0):
    sh = skia.GradientShader.MakeRadial((cx - r * 0.35, cy - r * 0.35), r * 1.4, [col(MER2, a), col(MER, a), col((80, 78, 92), a)], [0.0, 0.6, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    for u, v, s in CRATERS:
        x, y, rr = cx + u * r, cy + v * r, s * r
        c.drawCircle(x, y, rr, skia.Paint(AntiAlias=True, Color=col((120, 118, 132), 0.8 * a)))
        stroke(c, circle(x, y, rr), MER2, 2, 0.6 * a, 0.0)
    if scarp > 0:
        p = skia.Path(); first = True
        for i in range(31):
            u = -0.75 + 1.4 * i / 30
            v = -0.15 + 0.35 * math.sin(u * 2.3) + 0.04 * math.sin(u * 17)
            q = (cx + u * r, cy + v * r)
            p.moveTo(*q) if first else p.lineTo(*q); first = False
        stroke(c, p, GOLD, 6, a, 0.8, trim=(0, scarp))
    stroke(c, circle(cx, cy, r), MER2, 3, a, 0.3)


def apple(c, cx, cy, s, a=1.0, wr=0.0):
    p = skia.Path()
    p.moveTo(cx, cy - s * 0.62)
    p.cubicTo(cx + s * 0.35, cy - s * 0.95, cx + s * 1.05, cy - s * 0.7, cx + s * 0.95, cy + s * 0.05)
    p.cubicTo(cx + s * 0.9, cy + s * 0.7, cx + s * 0.45, cy + s * 1.0, cx, cy + s * 0.82)
    p.cubicTo(cx - s * 0.45, cy + s * 1.0, cx - s * 0.9, cy + s * 0.7, cx - s * 0.95, cy + s * 0.05)
    p.cubicTo(cx - s * 1.05, cy - s * 0.7, cx - s * 0.35, cy - s * 0.95, cx, cy - s * 0.62)
    p.close()
    k = 1 - 0.12 * wr
    c.save(); c.translate(cx, cy); c.scale(k, k); c.translate(-cx, -cy)
    colr = (int(220 - 60 * wr), int(60 + 20 * wr), int(60 + 10 * wr))
    fill(c, p, colr, 0.9 * a); stroke(c, p, (255, 140, 130), 3, a, 0.4)
    stroke(c, line((cx, cy - s * 0.62), (cx + s * 0.08, cy - s * 0.95)), (150, 100, 60), 7, a, 0.2)
    lf = skia.Path(); lf.moveTo(cx + s * 0.08, cy - s * 0.85)
    lf.cubicTo(cx + s * 0.3, cy - s * 1.1, cx + s * 0.55, cy - s * 0.95, cx + s * 0.5, cy - s * 0.85)
    lf.cubicTo(cx + s * 0.35, cy - s * 0.72, cx + s * 0.18, cy - s * 0.78, cx + s * 0.08, cy - s * 0.85); lf.close()
    fill(c, lf, (90, 200, 110), a)
    if wr > 0:
        rnd = random.Random(9)
        for i in range(9):
            x0 = cx + rnd.uniform(-0.6, 0.6) * s; y0 = cy + rnd.uniform(-0.3, 0.6) * s
            wp = skia.Path(); wp.moveTo(x0, y0)
            wp.cubicTo(x0 + 20, y0 - 18, x0 + 40, y0 + 18, x0 + 60, y0 - 4)
            stroke(c, wp, (90, 30, 35), 4, a * wr, 0.0)
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.0, T_SMALL + 0.6)
    r0, r1 = 330, 300
    stroke(c, circle(W / 2, 1000, r0), DIM, 4, 0.9, 0.3, dash=[16, 12])
    mercury(c, W / 2, 1000, r0 - (r0 - r1) * eout(k), 1.0)
    text(c, "MERCURY", W / 2, 1420, 40, MER2, 1.0, wt_="Black")
    if t >= T_SMALL:
        text(c, "STILL SHRINKING TODAY", W / 2, 580, 48, GOLD, seg(t, T_SMALL, T_SMALL + 0.4), wt_="Black")
    cap(c, "A PLANET THAT SHRINKS", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def sc_core(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 320
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=col((110, 108, 120), 1.0)))
    k = seg(t, T_SHRINK - 0.2, T_SHRINK + 1.0)
    rc = r * 0.85 * (1 - 0.06 * k)
    glow_blob(c, cx, cy, rc * 1.05, IRON, 0.18 * (1 - k))
    c.drawCircle(cx, cy, rc, skia.Paint(AntiAlias=True, Color=col((int(230 - 80 * k), int(120 - 30 * k), int(60 + 20 * k)), seg(t, T_CORE - 0.2, T_CORE + 0.3))))
    stroke(c, circle(cx, cy, r), MER2, 3, 1.0, 0.3)
    if t >= T_CORE:
        text(c, "IRON CORE: ~85% OF THE RADIUS", W / 2, 580, 40, IRON, seg(t, T_CORE, T_CORE + 0.4), wt_="Black")
    if t >= T_SHRINK:
        for i in range(8):
            th = i * math.pi / 4
            x0, y0 = cx + math.cos(th) * rc * 0.95, cy + math.sin(th) * rc * 0.95
            x1, y1 = cx + math.cos(th) * rc * 0.7, cy + math.sin(th) * rc * 0.7
            stroke(c, line((x0, y0), (x1, y1)), WHITE, 5, seg(t, T_SHRINK, T_SHRINK + 0.3), 0.4)
        text(c, "COOLS → CONTRACTS", W / 2, 1420, 40, WHITE, seg(t, T_SHRINK, T_SHRINK + 0.4), wt_="Black")
    cap(c, "A COOLING IRON HEART", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_fault(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_CRACK - 0.2, T_CLIFF + 0.3))
    # left crust block pushed up and over the right block (thrust fault)
    y = 1100; h = 160
    rb = poly((560, y), (1040, y), (1040, y + h), (480, y + h))
    fill(c, rb, MER, 0.9); stroke(c, rb, MER2, 3, 1.0, 0.3)
    dx = 70 * k; dy = -110 * k
    lb = poly((40 + dx, y + dy), (560 + dx, y + dy), (480 + dx, y + h + dy), (40 + dx, y + h + dy))
    fill(c, lb, (150, 148, 160), 0.95); stroke(c, lb, MER2, 3, 1.0, 0.3)
    stroke(c, line((520, y + h + 40), (590, y - 40)), RED, 4, seg(t, T_CRACK, T_CRACK + 0.3), 0.5, dash=[12, 8])
    for i in range(3):
        yy = y + 40 + i * 40
        stroke(c, line((60, yy + dy), (200, yy + dy)), WHITE, 5, seg(t, T_CRACK, T_CRACK + 0.3) * 0.8, 0.4)
        stroke(c, line((200, yy + dy), (180, yy + dy - 14)), WHITE, 5, seg(t, T_CRACK, T_CRACK + 0.3) * 0.8, 0.4)
        stroke(c, line((200, yy + dy), (180, yy + dy + 14)), WHITE, 5, seg(t, T_CRACK, T_CRACK + 0.3) * 0.8, 0.4)
    if t >= T_CLIFF:
        text(c, "CLIFF", 640, y - 160, 44, GOLD, seg(t, T_CLIFF, T_CLIFF + 0.4), wt_="Black")
        text(c, "THRUST FAULT: CRUST SHOVED UP", W / 2, 1420, 36, WHITE, seg(t, T_CLIFF, T_CLIFF + 0.4), wt_="Black")
    cap(c, "THE CRUST BUCKLES", t, S[2], S[3] - 0.08, 300, 62, WHITE)


def sc_scarp(c, t):
    stage(c, t, ground=False)
    mercury(c, W / 2, 1000, 320, 1.0, scarp=seg(t, T_RUN - 0.2, T_RUN + 1.0))
    if t >= T_RUN:
        text(c, "LOBATE SCARPS", W / 2, 560, 54, GOLD, seg(t, T_RUN, T_RUN + 0.4), wt_="Black")
    if t >= T_TALL:
        text(c, "~1,000 km LONG · ~3 km TALL", W / 2, 1420, 40, WHITE, seg(t, T_TALL, T_TALL + 0.4), wt_="Black")
    cap(c, "GIANT CLIFFS", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_lost(c, t):
    stage(c, t, ground=False)
    stroke(c, circle(W / 2, 1000, 340), DIM, 4, 0.9, 0.3, dash=[16, 12])
    mercury(c, W / 2, 1000, 310, 1.0, scarp=1.0)
    if t >= T_LOST:
        a2 = seg(t, T_LOST, T_LOST + 0.4)
        stroke(c, line((W / 2 + 312, 1000), (W / 2 + 338, 1000)), RED, 6, a2, 0.6)
        text(c, "UP TO 7 km SHAVED OFF", W / 2, 580, 48, RED, a2, wt_="Black")
    if t >= T_RAD:
        text(c, "OF ITS RADIUS (NASA MESSENGER)", W / 2, 640, 34, WHITE, seg(t, T_RAD, T_RAD + 0.4), wt_="ExtraBold")
    cap(c, "7 km SMALLER", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_apple(c, t):
    stage(c, t, ground=False)
    wr = seg(t, T_APPLE, T_WRINK + 0.6)
    apple(c, 330, 1020, 190, seg(t, S[5], S[5] + 0.3), wr)
    mercury(c, 790, 1030, 190 * (1 - 0.06 * wr), 1.0, scarp=1.0)
    if t >= T_WRINK:
        text(c, "DRYING APPLE  ≈  COOLING PLANET", W / 2, 1420, 36, WHITE, seg(t, T_WRINK, T_WRINK + 0.4), wt_="Black")
    cap(c, "A WRINKLING PLANET", t, S[5], S[6] - 0.02, 300, 62, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_core), (S[2] - 0.04, sc_fault), (S[3] - 0.04, sc_scarp),
          (S[4] - 0.04, sc_lost), (S[5] - 0.04, sc_apple)]


def cues():
    return sorted([(0.02, "open"), (T_SMALL, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_CLIFF, "land"),
                   (S[3] - 0.04, "cut"), (T_TALL, "ding"), (S[4] - 0.04, "cut"), (T_LOST, "ding"), (S[5] - 0.04, "cut")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Dm"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_CRACK - 0.4, T_CLIFF + 0.2), hush=(T_SHRINK - 0.1, T_SHRINK + 0.4),
    sheet=[0.06, T_SMALL + 0.6, T_SHRINK + 0.8, T_CLIFF + 0.5, T_TALL + 0.6, T_RAD + 0.6, T_WRINK + 0.8])
