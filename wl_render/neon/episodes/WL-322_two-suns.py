# -*- coding: utf-8 -*-
"""WL-322 "What If You Lived on a Planet With Two Suns?" — Mar 19 2027, B slot. Neon kit episode.

Kepler-16b (Doyle et al., Science 2011): first confirmed circumbinary planet, Saturn-mass, orbits an orange K dwarf + red M dwarf pair every ~229 days. With two suns: two shadows, double sunsets. >12 transiting circumbinary planets found since (Kepler/TESS). Swapped in for slate 'tallest cliff' (falling angle repeats WL-278/WL-330).
"""
SPEC = {
    "id": 'WL-322', "slug": 'two-suns',
    "title": 'What If You Lived on a Planet With Two Suns?',
    "lines": [
        'Some planets have two suns, so you would cast two shadows at once.',
        "In twenty eleven, NASA's Kepler telescope found one, called Kepler sixteen b.",
        'It circles a pair of stars that orbit each other, one orange and one red.',
        'Stand there, and every sunset happens twice, one sun dipping after the other.',
        'Your shadow splits in two, and the pair slide around as the stars swing.',
        'Since then, more than a dozen worlds like it have been found.',
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Kepler-16b: first confirmed circumbinary planet (Doyle et al., Science 333, 1602 (2011))',
        'Host stars: a K dwarf (orange) and an M dwarf (red) orbiting each other every 41 days; planet orbit ~229 days',
        'Two suns -> two shadows and double sunsets',
        'Over a dozen transiting circumbinary planets now known (Kepler, TESS)',
    ],
    "next_tease": 'WHY DOES THE SUN FLIP ITS POLES?',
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


T_SHAD = CW("shadows", S[0], S[0] + 3.2)
T_FOUND = CW("found", S[1], S[1] + 2.4)
T_KEP = CW("called", S[1], S[1] + 3.0)
T_PAIR = CW("pair", S[2], S[2] + 1.0)
T_ORANGE = CW("orange", S[2], S[2] + 2.6)
T_SUNSET = CW("sunset", S[3], S[3] + 1.4)
T_TWICE = CW("twice", S[3], S[3] + 2.0)
T_SPLITS = CW("splits", S[4], S[4] + 1.0)
T_DOZEN = CW("dozen", S[5], S[5] + 1.4)

ORA = (255, 160, 60); RD = (255, 80, 70); GROUNDC = (130, 108, 150); PLAN = (215, 190, 150)
HZ = 1250


def sun(c, x, y, r, colr, a=1.0):
    glow_blob(c, x, y, r * 2.2, colr, 0.28 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(colr, a)))


def landscape(c, a=1.0):
    gp = skia.Path(); gp.moveTo(0, HZ)
    for xx in range(0, int(W) + 40, 40): gp.lineTo(xx, HZ - 18 * math.sin(xx * 0.006) - 10 * math.sin(xx * 0.019))
    gp.lineTo(W, H); gp.lineTo(0, H); gp.close()
    fill(c, gp, GROUNDC, a); stroke(c, gp, (140, 120, 170), 3, a, 0.3)


def person(c, x, y, s, a=1.0):
    c.drawCircle(x, y - s * 1.55, s * 0.32, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.35, y - s * 1.15, x + s * 0.35, y - s * 0.2), s * 0.2, s * 0.2)
    fill(c, bp, WHITE, a)
    stroke(c, line((x - s * 0.15, y - s * 0.25), (x - s * 0.2, y)), WHITE, s * 0.16, a, 0.0)
    stroke(c, line((x + s * 0.15, y - s * 0.25), (x + s * 0.2, y)), WHITE, s * 0.16, a, 0.0)


def person_shape(c, x, y, s, colr, a):
    c.drawCircle(x, y - s * 1.55, s * 0.32, skia.Paint(AntiAlias=True, Color=col(colr, a)))
    bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.35, y - s * 1.15, x + s * 0.35, y - s * 0.2), s * 0.2, s * 0.2)
    fill(c, bp, colr, a)
    for sd in (-1, 1):
        lp = skia.Path(); lp.addRect(skia.Rect.MakeLTRB(x + sd * s * 0.1 - s * 0.08, y - s * 0.25, x + sd * s * 0.1 + s * 0.08, y))
        fill(c, lp, colr, a)


def shadow(c, x, y, sunx, suny, s, colr, a):
    elev = max(0.18, (HZ - suny) / 500.0)
    r = min(2.6, 0.9 / elev)
    sign = 1.0 if x > sunx else -1.0
    c.save(); c.translate(x, y)
    c.concat(skia.Matrix.MakeAll(1, -sign * r * 0.7, 0, 0, -0.5, 0, 0, 0, 1))
    person_shape(c, 0, 0, s, colr, a)
    c.restore()


def sky_scene(c, t, s1, s2, show_shadow=1.0):
    landscape(c)
    sun(c, s1[0], s1[1], 70, ORA); sun(c, s2[0], s2[1], 45, RD)
    px, py = W / 2, HZ + 120
    shadow(c, px, py, s1[0], s1[1], 130, (35, 25, 55), 0.8 * show_shadow)
    shadow(c, px, py, s2[0], s2[1], 130, (35, 25, 55), 0.8 * show_shadow)
    person(c, px, py, 130)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sky_scene(c, t, (300 + 10 * math.sin(t), 700), (820, 820 + 10 * math.cos(t)), 1.0)
    if t >= T_SHAD:
        text(c, "TWO SUNS → TWO SHADOWS", W / 2, 540, 46, GOLD, seg(t, T_SHAD, T_SHAD + 0.4), wt_="Black")
    cap(c, "A WORLD WITH TWO SUNS", t, 0.0, S[1] - 0.08, 300, 60, WHITE)


def gas_giant(c, x, y, r, a=1.0):
    sh = skia.GradientShader.MakeRadial((x - r * 0.3, y - r * 0.3), r * 1.4, [col((240, 220, 190), a), col(PLAN, a), col((110, 90, 70), a)], [0.0, 0.55, 1.0])
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); cp = skia.Path(); cp.addCircle(x, y, r); c.clipPath(cp, doAntiAlias=True)
    for k in range(6):
        yy = y - r + (k + 0.6) * r / 3.2
        stroke(c, line((x - r, yy), (x + r, yy + 6)), (180, 150, 110), r * 0.08, 0.6 * a, 0.0)
    c.restore()


def sc_found(c, t):
    stage(c, t, ground=False)
    gas_giant(c, W / 2, 1000, 230, seg(t, S[1], S[1] + 0.4))
    if t >= T_FOUND:
        text(c, "FOUND IN 2011 · NASA KEPLER", W / 2, 580, 40, WHITE, seg(t, T_FOUND, T_FOUND + 0.4), wt_="Black")
    if t >= T_KEP:
        text(c, "KEPLER-16b", W / 2, 1380, 64, GOLD, seg(t, T_KEP, T_KEP + 0.4), wt_="Black")
        text(c, "A COLD, SATURN-SIZED WORLD", W / 2, 1450, 32, DIM, seg(t, T_KEP + 0.2, T_KEP + 0.6), wt_="ExtraBold")
    cap(c, "IT'S REAL", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_orbit(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    ph = (t - S[2]) * 2.4
    a2 = seg(t, T_PAIR - 0.2, T_PAIR + 0.3)
    for rr, colr, rad, off in ((70, ORA, 50, 0.0), (120, RD, 32, math.pi)):
        stroke(c, circle(cx, cy, rr), colr, 2, 0.35 * a2, 0.2, dash=[8, 8])
        sun(c, cx + rr * math.cos(ph + off), cy + rr * 0.9 * math.sin(ph + off), rad, colr, a2)
    op = skia.Path(); op.addOval(skia.Rect.MakeLTRB(cx - 420, cy - 300, cx + 420, cy + 300))
    stroke(c, op, PLAN, 3, 0.6, 0.3, dash=[14, 10])
    pp = 0.35 * (t - S[2])
    gas_giant(c, cx + 420 * math.cos(pp - 0.6), cy + 300 * math.sin(pp - 0.6), 34, 1.0)
    if t >= T_ORANGE:
        text(c, "ORANGE STAR + RED STAR", W / 2, 560, 44, ORA, seg(t, T_ORANGE, T_ORANGE + 0.4), wt_="Black")
        text(c, "THE PLANET CIRCLES BOTH", W / 2, 1420, 36, PLAN, seg(t, T_ORANGE + 0.3, T_ORANGE + 0.7), wt_="Black")
    cap(c, "TWO STARS, ONE ORBIT", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_sunset(c, t):
    stage(c, t, ground=False)
    k1 = seg(t, T_SUNSET - 0.3, T_TWICE)
    k2 = seg(t, T_TWICE, S[4] - 0.1)
    s1 = (380, 900 + 420 * k1); s2 = (700, 820 + 480 * k2)
    sun(c, s1[0], s1[1], 70, ORA); sun(c, s2[0], s2[1], 45, RD)
    landscape(c)
    if t >= T_TWICE:
        text(c, "EVERY SUNSET HAPPENS TWICE", W / 2, 560, 44, GOLD, seg(t, T_TWICE, T_TWICE + 0.4), wt_="Black")
    cap(c, "DOUBLE SUNSET", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_shadows(c, t):
    stage(c, t, ground=False)
    ph = (t - S[4]) * 0.9
    s1 = (W / 2 - 330 * math.cos(ph), 760 + 60 * math.sin(ph)); s2 = (W / 2 + 330 * math.cos(ph * 1.3), 820)
    sky_scene(c, t, s1, s2, 1.0)
    if t >= T_SPLITS:
        text(c, "YOUR SHADOW SPLITS IN TWO", W / 2, 540, 44, WHITE, seg(t, T_SPLITS, T_SPLITS + 0.4), wt_="Black")
    cap(c, "TWO SHADOWS, ALWAYS MOVING", t, S[4], S[5] - 0.08, 300, 56, WHITE)


def sc_more(c, t):
    stage(c, t, ground=False)
    n = 13
    for i in range(n):
        g = seg(t, S[5] + 0.1 + i * 0.12, S[5] + 0.4 + i * 0.12)
        x = 190 + (i % 5) * 175; y = 800 + (i // 5) * 210
        gas_giant(c, x, y, 55, g)
        sun(c, x - 70, y - 60, 12, ORA, g); sun(c, x - 48, y - 70, 8, RD, g)
    if t >= T_DOZEN:
        text(c, "12+ TWO-SUN WORLDS FOUND", W / 2, 560, 48, GOLD, seg(t, T_DOZEN, T_DOZEN + 0.4), wt_="Black")
        text(c, "CIRCUMBINARY PLANETS", W / 2, 1460, 40, WHITE, seg(t, T_DOZEN + 0.2, T_DOZEN + 0.6), wt_="Black")
    cap(c, "AND THERE ARE MORE", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_found), (S[2] - 0.04, sc_orbit), (S[3] - 0.04, sc_sunset),
          (S[4] - 0.04, sc_shadows), (S[5] - 0.04, sc_more)]


def cues():
    return sorted([(0.02, "open"), (T_SHAD, "ding"), (S[1] - 0.04, "cut"), (T_KEP, "ding"), (S[2] - 0.04, "cut"),
                   (S[3] - 0.04, "cut"), (T_TWICE, "ding"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_DOZEN, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[3], "Am"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_SUNSET - 0.3, T_TWICE + 0.2), hush=(T_KEP - 0.1, T_KEP + 0.4),
    sheet=[0.06, T_SHAD + 0.6, T_KEP + 0.8, T_ORANGE + 0.8, T_TWICE - 0.2, T_TWICE + 1.0, T_SPLITS + 0.8, T_DOZEN + 0.8])
