# -*- coding: utf-8 -*-
"""WL-320 "What If You Could See Heat Like a Snake?" — Mar 18 2027, B slot. Neon kit episode.

Pit vipers (rattlesnakes) have loreal pit organs between eye and nostril: a thin membrane suspended over an air chamber, packed with TRPA1 heat-sensitive channels (Gracheva et al., Nature 2010). Infrared from warm prey heats the membrane by tiny fractions of a degree; the signal is merged with vision in the optic tectum, giving a thermal image even in total darkness.
"""
SPEC = {
    "id": 'WL-320', "slug": 'snake-heat',
    "title": 'What If You Could See Heat Like a Snake?',
    "lines": [
        'A rattlesnake can spot a mouse in total darkness, just by its heat.',
        'Between its eyes and nostrils sit two tiny pits.',
        'Each pit holds a thin membrane, stretched like a drum skin over a pocket of air.',
        "The mouse's infrared glow warms that membrane by a tiny fraction of a degree.",
        'Heat sensors fire, and the brain lays a heat picture over what the eyes see.',
        'So even in pitch black, dinner glows.',
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Pit organ of pit vipers: membrane suspended over an air chamber between eye and nostril',
        "Heat detected by TRPA1 channels in the pit's nerve endings (Gracheva et al., Nature 464, 1006 (2010))",
        'Infrared from prey warms the membrane by milli-degrees; signal merges with vision in the optic tectum',
    ],
    "next_tease": "A HOLE IN EARTH'S SHIELD?",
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


T_DARK = CW("darkness", S[0], S[0] + 2.4)
T_HEAT = CW("heat", S[0], S[0] + 3.4)
T_PITS = CW("pits", S[1], S[1] + 2.0)
T_MEMB = CW("membrane", S[2], S[2] + 1.0)
T_AIR = CW("air", S[2], S[2] + 3.4)
T_IR = CW("infrared", S[3], S[3] + 1.0)
T_FRAC = CW("fraction", S[3], S[3] + 2.6)
T_SENS = CW("sensors", S[4], S[4] + 0.6)
T_PIC = CW("picture", S[4], S[4] + 2.0)
T_BLACK = CW("black", S[5], S[5] + 0.8)
T_GLOW = CW("glows", S[5], S[5] + 1.6)

SNAKE = (150, 190, 110); HOT = (255, 120, 40); WARM = (255, 210, 60)


def mouse(c, x, y, s, a=1.0, thermal=False):
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(x - s, y - s * 0.55, x + s * 0.7, y + s * 0.5))
    head = skia.Path()
    head.moveTo(x + s * 0.4, y - s * 0.4); head.cubicTo(x + s * 0.9, y - s * 0.55, x + s * 1.25, y - s * 0.1, x + s * 1.35, y + s * 0.05)
    head.cubicTo(x + s * 1.1, y + s * 0.25, x + s * 0.7, y + s * 0.35, x + s * 0.4, y + s * 0.3); head.close()
    if thermal:
        glow_blob(c, x, y, s * 1.8, HOT, 0.35 * a)
        sh = skia.GradientShader.MakeRadial((x + s * 0.2, y - s * 0.05), s * 1.3, [col(WHITE, a), col(WARM, a), col(HOT, a), col((200, 30, 60), a)], [0.0, 0.25, 0.6, 1.0])
        pnt = skia.Paint(AntiAlias=True, Shader=sh)
        c.drawPath(body, pnt); c.drawPath(head, pnt)
        ear_c = HOT
    else:
        fill(c, body, (150, 140, 150), a); fill(c, head, (150, 140, 150), a); ear_c = (190, 170, 180)
    c.drawCircle(x + s * 0.55, y - s * 0.5, s * 0.22, skia.Paint(AntiAlias=True, Color=col(ear_c, a)))
    tail = skia.Path(); tail.moveTo(x - s * 0.95, y + s * 0.1)
    tail.cubicTo(x - s * 1.6, y + s * 0.6, x - s * 2.0, y - s * 0.3, x - s * 2.3, y + s * 0.2)
    stroke(c, tail, (200, 60, 70) if thermal else (170, 150, 160), 5, a, 0.3)
    c.drawCircle(x + s * 0.95, y - s * 0.15, s * 0.06, skia.Paint(AntiAlias=True, Color=col(BG1, a)))


def snake_head(c, x, y, s, a=1.0, pit=0.0):
    bd = skia.Path(); bd.moveTo(x - s * 1.3, y + s * 0.02)
    bd.cubicTo(x - s * 2.3, y + s * 0.0, x - s * 2.2, y + s * 1.1, x - s * 3.4, y + s * 1.2)
    stroke(c, bd, (60, 90, 50), s * 0.72, a, 0.0, core=False)
    stroke(c, bd, SNAKE, s * 0.72, 0.35 * a, 0.3, core=False)
    stroke(c, bd, (200, 225, 150), s * 0.22, 0.55 * a, 0.0, dash=[s * 0.25, s * 0.2], core=False)
    p = skia.Path()
    p.moveTo(x - s * 1.6, y - s * 0.35)
    p.cubicTo(x - s * 0.6, y - s * 0.75, x + s * 0.6, y - s * 0.7, x + s * 1.25, y - s * 0.25)
    p.cubicTo(x + s * 1.45, y - s * 0.12, x + s * 1.45, y + s * 0.08, x + s * 1.25, y + s * 0.15)
    p.cubicTo(x + s * 0.6, y + s * 0.4, x - s * 0.4, y + s * 0.45, x - s * 1.6, y + s * 0.4)
    stroke(c, p, SNAKE, 6, a, 0.6); fill(c, p, (60, 90, 50), 0.6 * a)
    stroke(c, line((x - s * 0.1, y + s * 0.12), (x + s * 1.3, y + s * 0.02)), SNAKE, 3, 0.6 * a, 0.2)
    c.drawCircle(x + s * 0.25, y - s * 0.3, s * 0.15, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))
    stroke(c, line((x + s * 0.25, y - s * 0.42), (x + s * 0.25, y - s * 0.18)), BG1, 4, a, 0.0)
    c.drawCircle(x + s * 1.18, y - s * 0.14, s * 0.05, skia.Paint(AntiAlias=True, Color=col(BG1, a)))
    if pit > 0:
        px, py = x + s * 0.75, y - s * 0.12
        c.drawCircle(px, py, s * 0.09, skia.Paint(AntiAlias=True, Color=col(BG1, a)))
        stroke(c, circle(px, py, s * 0.09 + 10 + 8 * math.sin(pit * 12)), HOT, 4, a * pit, 0.8)


def sc_hook(c, t):
    stage(c, t, ground=False)
    snake_head(c, 360, 1050, 170, 1.0)
    mouse(c, 820, 1130, 70, 1.0, thermal=True)
    if t >= T_HEAT:
        text(c, "SEEN BY ITS HEAT", W / 2, 620, 48, HOT, seg(t, T_HEAT, T_HEAT + 0.4), wt_="Black")
    cap(c, "HUNTING IN TOTAL DARK", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def sc_pits(c, t):
    stage(c, t, ground=False)
    snake_head(c, W / 2 - 40, 1000, 300, 1.0, pit=seg(t, T_PITS - 0.1, T_PITS + 2.0))
    if t >= T_PITS:
        text(c, "PIT ORGAN", W / 2 + 200, 760, 48, HOT, seg(t, T_PITS, T_PITS + 0.4), wt_="Black")
        stroke(c, line((W / 2 + 170, 790), (W / 2 + 165, 930)), HOT, 4, seg(t, T_PITS, T_PITS + 0.4), 0.5)
        text(c, "BETWEEN EYE AND NOSTRIL", W / 2, 1330, 36, WHITE, seg(t, T_PITS + 0.2, T_PITS + 0.6), wt_="Black")
    cap(c, "TWO TINY PITS", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def pit_section(c, t, a=1.0, memb=1.0, airlbl=0.0, warm=0.0):
    cx, cy = W / 2, 1040
    cup = skia.Path(); cup.moveTo(cx - 340, cy - 200)
    cup.cubicTo(cx - 330, cy + 220, cx + 330, cy + 220, cx + 340, cy - 200)
    stroke(c, cup, SNAKE, 10, a, 0.5)
    fill(c, poly((0, cy - 200), (cx - 340, cy - 200), (cx - 330, cy + 300), (0, cy + 300)), (60, 90, 50), 0.5 * a)
    fill(c, poly((W, cy - 200), (cx + 340, cy - 200), (cx + 330, cy + 300), (W, cy + 300)), (60, 90, 50), 0.5 * a)
    mcol = (int(150 + 105 * warm), int(200 - 60 * warm), int(255 - 200 * warm))
    mp = skia.Path(); mp.moveTo(cx - 300, cy - 10); mp.cubicTo(cx - 100, cy + 10 - 20 * warm, cx + 100, cy + 10 - 20 * warm, cx + 300, cy - 10)
    stroke(c, mp, mcol, 8, memb * a, 0.9, trim=(0, memb))
    if memb >= 1:
        text(c, "MEMBRANE ~15 µm THIN", cx, cy - 60, 34, mcol, a, wt_="Black")
    if airlbl > 0:
        text(c, "AIR POCKET", cx, cy + 90, 38, (150, 200, 255), airlbl * a, wt_="Black")


def sc_drum(c, t):
    stage(c, t, ground=False)
    pit_section(c, t, 1.0, memb=seg(t, T_MEMB - 0.2, T_MEMB + 0.6), airlbl=seg(t, T_AIR, T_AIR + 0.4))
    cap(c, "A DRUM SKIN OVER AIR", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_ir(c, t):
    stage(c, t, ground=False)
    pit_section(c, t, 1.0, memb=1.0, airlbl=1.0, warm=seg(t, T_IR + 0.4, T_FRAC + 0.4))
    mouse(c, 760, 620, 50, 1.0, thermal=True)
    if t >= T_IR:
        for i in range(4):
            ph = ((t - T_IR) * 1.2 + i * 0.25) % 1.0
            r = 40 + ph * 380
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(760 - r, 620 - r, 760 + r, 620 + r), 100, 60)
            stroke(c, arc, HOT, 5, (1 - ph) * 0.9, 0.6)
        text(c, "INFRARED", 300, 620, 44, HOT, seg(t, T_IR, T_IR + 0.4), wt_="Black")
    if t >= T_FRAC:
        text(c, "WARMS BY ~0.001 °C", W / 2, 1420, 46, WARM, seg(t, T_FRAC, T_FRAC + 0.4), wt_="Black")
    cap(c, "THE MOUSE'S HEAT ARRIVES", t, S[3], S[4] - 0.08, 300, 56, WHITE)


def sc_brain(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_PIC - 0.2, T_PIC + 0.8)
    # eye view (left) + heat view (right) slide together into one overlay
    for side, therm in ((-1, False), (1, True)):
        cx = W / 2 + side * 230 * (1 - k)
        rr = skia.Path(); rr.addRoundRect(skia.Rect.MakeLTRB(cx - 200, 820, cx + 200, 1160), 30, 30)
        fill(c, rr, (20, 24, 40), 0.85 if not therm else 0.35)
        stroke(c, rr, HOT if therm else DIM, 3, 1.0, 0.4)
        mouse(c, cx + 20, 1000, 60, 1.0 if not therm else 0.85, thermal=therm)
    if t >= T_SENS:
        text(c, "TRPA1 HEAT SENSORS FIRE", W / 2, 620, 42, HOT, seg(t, T_SENS, T_SENS + 0.4), wt_="Black")
    if t < T_PIC + 0.4:
        text(c, "EYES", W / 2 - 230, 1220, 32, DIM, 1 - k, wt_="Black")
        text(c, "HEAT", W / 2 + 230, 1220, 32, HOT, 1 - k, wt_="Black")
    if t >= T_PIC + 0.4:
        text(c, "ONE PICTURE: SIGHT + HEAT", W / 2, 1240, 38, WHITE, seg(t, T_PIC + 0.4, T_PIC + 0.8), wt_="Black")
    cap(c, "HEAT ON TOP OF SIGHT", t, S[4], S[5] - 0.08, 300, 58, WHITE)


def sc_glow(c, t):
    stage(c, t, ground=False)
    dark = skia.Path(); dark.addRect(skia.Rect.MakeWH(W, H)); fill(c, dark, BG1, 0.6)
    mouse(c, W / 2 + 40, 1000, 150, seg(t, S[5], S[5] + 0.4), thermal=True)
    if t >= T_GLOW:
        text(c, "DINNER GLOWS", W / 2, 1380, 60, HOT, seg(t, T_GLOW, T_GLOW + 0.4), wt_="Black")
    cap(c, "EVEN IN PITCH BLACK", t, S[5], S[6] - 0.02, 300, 60, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_pits), (S[2] - 0.04, sc_drum), (S[3] - 0.04, sc_ir),
          (S[4] - 0.04, sc_brain), (S[5] - 0.04, sc_glow)]


def cues():
    return sorted([(0.02, "open"), (T_HEAT, "ding"), (S[1] - 0.04, "cut"), (T_PITS, "ding"), (S[2] - 0.04, "cut"),
                   (S[3] - 0.04, "cut"), (T_FRAC, "ding"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_GLOW, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[3], "C"), (S[3], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_IR - 0.2, T_FRAC + 0.2), hush=(T_DARK - 0.1, T_DARK + 0.4),
    sheet=[0.06, T_HEAT + 0.6, T_PITS + 0.8, T_AIR + 0.6, T_FRAC + 0.6, T_PIC - 0.3, T_PIC + 1.0, T_GLOW + 0.6])
