# -*- coding: utf-8 -*-
"""WL-356 "What If You Could Breathe Underwater, in Liquid?" -- Apr 5 2027, B slot. Neon kit episode.

Spine: hook (1966: a mouse breathed liquid for hours) -> perfluorocarbon holds ~20x more oxygen than water ->
lungs filled, oxygen still reached the blood -> the catch: carbon dioxide, and thick liquid is hard work to move ->
doctors later trialled liquid ventilation for premature babies with stiff lungs (1989-90s).
No suffering shown; the mouse is drawn calm. Kylstra's 1960s saline-under-pressure mice in the source list.
"""
SPEC = {
    "id": "WL-356", "slug": "breathe-liquid",
    "title": "What If You Could Breathe Underwater, in Liquid? 🫁",
    "lines": ["In 1966, a mouse was lowered into a beaker of liquid, and breathed it, for hours.",
              "The liquid was a perfluorocarbon. It can hold about twenty times more oxygen than water.",
              "Its lungs filled completely, yet oxygen still reached its blood.",
              "The hard part is carbon dioxide. And liquid is thick, so pushing it in and out is exhausting.",
              "Doctors later tried liquid breathing to help tiny premature babies with stiff lungs.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.17,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ['Clark & Gollan 1966, Science 152:1755: mice breathed oxygenated fluorocarbon liquid for hours at normal pressure',
                'Kylstra et al. 1962: mice breathing oxygenated saline under pressure',
                'Perfluorocarbons dissolve ~40-50 mL O2 per 100 mL vs ~2-3 mL for water -> about 20x',
                'CO2 elimination and the work of moving a dense, viscous liquid limit total liquid ventilation',
                'Greenspan et al. 1990 (J Pediatr): first liquid ventilation in premature infants; partial liquid ventilation trials in the 1990s'],
    "next_tease": "WHY HAS THIS CRATER BURNED FOR 50 YEARS?",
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


T_1966 = CW("1966", 0.0, 0.4)
T_MOUSE = CW("mouse", S[0], S[0] + 1.9)
T_BREATH = CW("breathed", S[0], S[0] + 4.5)
T_HOURS = CW("hours", S[0], S[0] + 5.3)
T_PFC = CW("perfluoro", S[1], S[1] + 0.8)
T_20 = CW("20", S[1], S[1] + 3.0)
T_FILLED = CW("filled", S[2], S[2] + 0.3)
T_BLOOD = CW("blood", S[2], S[2] + 3.2)
T_CO2 = CW("carbon", S[3], S[3] + 0.8)
T_THICK = CW("thick", S[3], S[3] + 3.0)
T_EXH = CW("exhausting", S[3], S[3] + 5.0)
T_DOC = CW("doctors", S[4], S[4])
T_BABY = CW("babies", S[4], S[4] + 3.0)
T_STIFF = CW("stiff", S[4], S[4] + 4.0)

AQUA = (90, 230, 230)
PFC = (150, 210, 255)
O2C = (255, 255, 255)
LUNG = (255, 140, 170)
CO2C = (255, 190, 90)


def mouse(c, x, y, s, t, a=1.0):
    """calm mouse, side view facing right, centre (x, y)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-90, 10)
    p.cubicTo(-90, -50, -20, -70, 40, -45); p.cubicTo(70, -35, 95, -15, 110, 5)
    p.quadTo(100, 18, 70, 22); p.cubicTo(20, 34, -60, 36, -90, 10); p.close()
    fill(c, p, (200, 200, 215), a); stroke(c, p, WHITE, 3 / s, a, 0.5)
    fill(c, circle(40, -50, 20), (220, 180, 200), a); stroke(c, circle(40, -50, 20), WHITE, 2.5 / s, a, 0.4)
    fill(c, circle(78, -12, 5), (20, 20, 30), a); fill(c, circle(110, 5, 5), LUNG, a)
    tl = skia.Path(); tl.moveTo(-88, 12); tl.cubicTo(-150, 30, -170, -30, -210, -10 + 6 * math.sin(t * 2))
    stroke(c, tl, (220, 180, 200), 4 / s, a, 0.3)
    for fx in (-50, 40):
        stroke(c, line((fx, 28), (fx + 6, 44)), (220, 180, 200), 5 / s, a, 0.2)
    c.restore()


def beaker(c, x, y, w, h, t, a=1.0, liquid=PFC, level=0.85):
    """lab beaker, bottom centre (x, y)"""
    lv = y - h * level
    fill(c, poly((x - w / 2 + 8, y - 8), (x + w / 2 - 8, y - 8), (x + w / 2 - 8, lv), (x - w / 2 + 8, lv)), liquid, 0.30 * a)
    wv = skia.Path()
    for i in range(31):
        xx = x - w / 2 + 8 + (w - 16) * i / 30
        (wv.moveTo if i == 0 else wv.lineTo)(xx, lv + 5 * math.sin(xx / 30 + t * 2))
    stroke(c, wv, liquid, 3, a, 0.5)
    p = poly((x - w / 2 - 20, y - h), (x - w / 2, y - h + 20), (x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h), close=False)
    stroke(c, p, WHITE, 6, a, 0.6)
    for i in range(1, 4):
        stroke(c, line((x + w / 2 - 50, y - h * i / 4), (x + w / 2 - 10, y - h * i / 4)), WHITE, 3, 0.6 * a, 0.2)


def hookcap(c, t, l1, l2, t1, c2=AQUA, px=84):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    beaker(c, W / 2, 1500, 600, 820, t)
    mouse(c, W / 2 - 10, 1250 + 8 * math.sin(t * 1.3), 1.25, t)
    for i in range(14):                                       # dissolved oxygen drifting (not bubbles)
        u = (i * 0.37 + t * 0.07) % 1.0
        fill(c, circle(W / 2 - 260 + (i * 97) % 520, 1480 - u * 640, 6), O2C, 0.5)
    if t >= T_1966 - 0.1:
        text(c, "1966", W / 2, 580, 80, AQUA, seg(t, T_1966 - 0.1, T_1966 + 0.2))
    if t >= T_HOURS - 0.2:
        text(c, "FOR HOURS", W / 2, 1640, 70, AQUA, seg(t, T_HOURS - 0.2, T_HOURS + 0.1))
    hookcap(c, t, "A MOUSE BREATHED", "LIQUID", S[1] - 0.1, AQUA, 84)


def sc_pfc(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[1], S[1] + 0.25)
    beaker(c, 290, 1400, 340, 520, t, a, (90, 160, 255), 0.8)
    beaker(c, 790, 1400, 340, 520, t, a, PFC, 0.8)
    text(c, "WATER", 290, 1480, 46, (90, 160, 255), a)
    text(c, "PERFLUOROCARBON", 790, 1480, 40, PFC, seg(t, T_PFC - 0.2, T_PFC + 0.1))
    fill(c, circle(290, 1200, 11), O2C, a)
    k = seg(t, T_20 - 0.5, T_20 + 0.3)
    for i in range(int(20 * eout(k))):
        r_, c_ = divmod(i, 5)
        fill(c, circle(700 + c_ * 45, 1050 + r_ * 70 + 4 * math.sin(t * 2 + i), 11), O2C, 1.0)
    text(c, "O₂", 290, 1130, 40, O2C, a, wt_="ExtraBold")
    if t >= T_20 - 0.2:
        b = seg(t, T_20 - 0.2, T_20 + 0.2)
        text(c, "≈ 20× THE OXYGEN", W / 2, 700, 90, AQUA, b, 0.8 + 0.2 * back(b))
    cap(c, "A SPECIAL LIQUID", t, S[1], S[2] - 0.08, 320, 90, WHITE)


def lungs_path(side):
    s = side
    p = skia.Path(); p.moveTo(s * 40, 640)
    p.cubicTo(s * 160, 600, s * 300, 760, s * 320, 1050)
    p.cubicTo(s * 330, 1250, s * 260, 1330, s * 150, 1300)
    p.cubicTo(s * 70, 1280, s * 50, 1200, s * 45, 1050)
    p.close()
    return p


def sc_lungs(c, t):
    stage(c, t, ground=False)
    c.save(); c.translate(W / 2, 0)
    # NEW reveal: the lungs fill with liquid from the bottom up
    k = seg(t, T_FILLED - 0.3, T_FILLED + 1.2)
    lvl = lerp(1320, 620, eout(k))
    for side in (-1, 1):
        lp = lungs_path(side)
        c.save(); c.clipPath(lp, skia.ClipOp.kIntersect, True)
        c.drawRect(skia.Rect.MakeLTRB(-600, lvl, 600, 1400), skia.Paint(Color=col(PFC, 0.55)))
        c.restore()
        stroke(c, lp, LUNG, 6, 1.0, 0.8)
        br = skia.Path(); br.moveTo(0, 640); br.lineTo(s_ := side * 40, 700); br.lineTo(side * 150, 860); br.moveTo(side * 40, 700); br.lineTo(side * 120, 1000)
        stroke(c, br, LUNG, 4, 0.7, 0.3)
    stroke(c, line((0, 470), (0, 640)), LUNG, 12, 1.0, 0.5)
    c.restore()
    if t >= T_BLOOD - 0.4:                                     # oxygen crossing into the blood
        b = seg(t, T_BLOOD - 0.4, T_BLOOD)
        vy = 1450
        stroke(c, line((120, vy), (960, vy)), RED, 14, b, 0.8)
        for i in range(8):
            u = (i / 8 + t * 0.5) % 1.0
            x = 200 + i * 95
            fill(c, circle(x, lerp(1260, vy, u), 9), O2C, b * (1 - u * 0.4))
        text(c, "O₂ → BLOOD", W / 2, 1560, 64, WHITE, b)
    cap(c, "LUNGS FULL OF LIQUID", t, S[2], S[3] - 0.08, 320, 78, WHITE)


def sc_hard(c, t):
    stage(c, t, ground=False)
    # CO2 stuck in a thick liquid: the dots barely move; a syringe plunger strains
    a = seg(t, S[3], S[3] + 0.25)
    box = poly((140, 560), (940, 560), (940, 1060), (140, 1060))
    fill(c, box, PFC, 0.25 * a); stroke(c, box, PFC, 5, a, 0.5)
    rs = __import__("random").Random(5)
    for i in range(22):
        x = rs.uniform(180, 900) + 6 * math.sin(t * 0.5 + i); y = rs.uniform(600, 1020)
        fill(c, circle(x, y, 13), CO2C, a)
    text(c, "CO₂", 540, 1120, 56, CO2C, seg(t, T_CO2 - 0.2, T_CO2 + 0.1))
    if t >= T_THICK - 0.3:
        b = seg(t, T_THICK - 0.3, T_THICK + 0.1)
        push = 0.5 + 0.5 * math.sin((t - T_THICK) * 1.2)
        x0, y = 160, 1400
        barrel = poly((x0, y - 70), (x0 + 560, y - 70), (x0 + 560, y + 70), (x0, y + 70))
        fill(c, poly((x0, y - 66), (x0 + 560 - push * 200, y - 66), (x0 + 560 - push * 200, y + 66), (x0, y + 66)), PFC, 0.5 * b)
        stroke(c, barrel, WHITE, 5, b, 0.5)
        px = x0 + 560 - push * 200
        stroke(c, line((px, y - 66), (px, y + 66)), WHITE, 10, b, 0.6)
        stroke(c, line((px, y), (px + 300, y)), WHITE, 10, b, 0.5)
        stroke(c, line((px + 300, y - 60), (px + 300, y + 60)), WHITE, 10, b, 0.5)
        watt(c, 960, 1680, 0.6, t, a=b, fear=0.6 * b)
        text(c, "THICK = HARD WORK", W / 2, 1600, 58, WHITE, b)
    cap(c, "THE CATCH", t, S[3], S[4] - 0.08, 320, 104, WHITE)


def incubator(c, x, y, t, a=1.0):
    """neonatal incubator: clear hood on a cart, two hand ports, a little blanket shape inside"""
    hood = skia.Path(); hood.addRoundRect(skia.Rect.MakeLTRB(x - 330, y - 300, x + 330, y), 60, 60)
    fill(c, hood, AQUA, 0.10 * a); stroke(c, hood, AQUA, 6, a, 0.8)
    for px in (x - 170, x + 170):
        stroke(c, circle(px, y - 150, 46), WHITE, 5, a, 0.5)
    base = poly((x - 360, y), (x + 360, y), (x + 360, y + 90), (x - 360, y + 90))
    fill(c, base, (40, 60, 80), a); stroke(c, base, WHITE, 5, a, 0.4)
    for lx in (x - 300, x + 300):
        stroke(c, line((lx, y + 90), (lx, y + 300)), WHITE, 6, a, 0.3)
        stroke(c, circle(lx, y + 320, 18), WHITE, 5, a, 0.3)
    bl = skia.Path(); bl.addRoundRect(skia.Rect.MakeLTRB(x - 120, y - 80, x + 110, y - 20), 30, 30)
    fill(c, bl, LUNG, 0.6 * a)
    fill(c, circle(x - 140, y - 60, 30), (255, 220, 200), a)
    glow_blob(c, x, y - 150, 300, LUNG, 0.12 * a * (0.7 + 0.3 * math.sin(t * 2.5)))


def sc_babies(c, t):
    stage(c, t, ground=False)
    b = seg(t, T_DOC - 0.2, T_DOC + 0.2)
    incubator(c, W / 2, 1200, t, b)
    if t >= T_BABY - 0.2:
        text(c, "PREMATURE BABIES", W / 2, 700, 72, LUNG, seg(t, T_BABY - 0.2, T_BABY + 0.1))
    if t >= T_STIFF - 0.2:
        text(c, "WITH STIFF LUNGS", W / 2, 800, 60, WHITE, seg(t, T_STIFF - 0.2, T_STIFF + 0.1))
        text(c, "TRIALS FROM 1989 ON", W / 2, 1700, 44, DIM, seg(t, T_STIFF, T_STIFF + 0.3), wt_="ExtraBold")
    cap(c, "A REAL MEDICAL USE", t, S[4], S[5] - 0.02, 320, 82, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_pfc), (S[2] - 0.04, sc_lungs), (S[3] - 0.04, sc_hard), (S[4] - 0.04, sc_babies)]


def cues():
    return sorted([(0.02, "open"), (T_HOURS, "ding"), (S[1] - 0.04, "cut"), (T_20, "land"), (S[2] - 0.04, "cut"),
                   (T_BLOOD, "ding"), (S[3] - 0.04, "cut"), (T_THICK, "no"), (S[4] - 0.04, "cut"), (T_BABY, "ding2"),
                   (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], END + 1, "C")],
    riser=(T_20 - 0.8, T_20 + 0.1), hush=(T_DOC - 0.1, T_DOC + 0.4),
    sheet=[0.0, T_MOUSE + 0.6, T_HOURS + 0.4, T_PFC + 0.6, T_20 + 0.6, T_FILLED + 0.8, T_BLOOD + 0.4, T_CO2 + 0.6, T_THICK + 0.8,
           T_BABY + 0.3, T_STIFF + 0.5])
