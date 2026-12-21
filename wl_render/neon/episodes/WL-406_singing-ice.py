# -*- coding: utf-8 -*-
"""WL-406 "What If You Skated on Ice That Sings Like a Laser?" -- Apr 30 2027, B slot (W). Last April short. Neon kit.

Spine: hook (skate across a frozen lake and the ice fires back a sci-fi 'pew') -> a crack or flex sends ripples
(bending waves) through the sheet -> in a thin sheet the high-pitched part travels faster than the low part
(dispersion) -> high notes arrive first, then lower: a falling whistle -> the farther the crack, the longer the
slide: every crack becomes a laser shot -> safety payoff: only on ice at least 10 cm thick, tested by someone who
knows. End card: the channel promise (no next id).
"""
SPEC = {
    "id": "WL-406", "slug": "singing-ice",
    "title": "What If You Skated on Ice That Sings Like a Laser? ⛸️",
    "lines": ["Skate across a frozen lake, and the ice can fire back a sound like a sci-fi laser. Pew!",
              "When the ice cracks or bends, it sends ripples racing through the sheet.",
              "In thin ice, the high-pitched part of each ripple travels faster than the low part.",
              "So the high notes arrive first, then lower and lower ones. A falling whistle.",
              "The farther away the crack, the longer that slide gets. Every crack becomes a laser shot.",
              "Want to hear it? Only on ice at least 10 centimeters thick, tested by someone who knows.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.28, 0.28, 0.30, 0.28, 0.30],
    "speed": 1.02,
    "sources": ["Flexural (bending) waves in a floating ice sheet are dispersive: higher frequencies travel faster, so a distant crack or skate impulse arrives as a descending 'pew' chirp (e.g. acoustics of 'singing' lake ice; Physics Today / Acoustics Today explainers) - checked Dec 21 2026",
                "Ice safety: at least 10 cm (4 in) of clear, new ice for walking or skating (Minnesota DNR; Canadian Red Cross)"],
    "next_tease": "A NEW WHAT IF, EVERY DAY",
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


T_LASER = CW("laser", S[0], S[0] + 4.5)
T_PEW = CW("pew", S[0], S[0] + 5.5)
T_CRACK = CW("cracks", S[1], S[1] + 0.4)
T_RIPP = CW("ripples", S[1], S[1] + 2.3)
T_HIGH = CW("high", S[2], S[2] + 1.3)
T_FAST = CW("faster", S[2], S[2] + 3.3)
T_LOW = CW("low", S[2] + 3.0, S[2] + 4.1)
T_FIRST = CW("first", S[3], S[3] + 1.0)
T_LOWER = CW("lower", S[3], S[3] + 2.0)
T_WHIS = CW("whistle", S[3], S[3] + 4.3)
T_FAR = CW("farther", S[4], S[4] + 0.1)
T_LONG = CW("longer", S[4], S[4] + 1.8)
T_EVERY = CW("every", S[4], S[4] + 3.8)
T_HEAR = CW("hear", S[5], S[5] + 0.2)
T_10 = CW("10", S[5], S[5] + 2.3)
T_TEST = CW("tested", S[5], S[5] + 3.9)

ICEB = (170, 235, 255); PEWC = (255, 90, 210); PINE = (90, 200, 160); HZ = 860


def lake(c, t, a=1.0):
    stage(c, t, ground=False)
    for i in range(9):                                                      # far shore: a row of pines
        x = 60 + i * 120 + (i % 2) * 30; h = 120 + (i * 37 % 60)
        for k in range(3):
            w_ = 46 - k * 12; y0 = HZ - k * h * 0.28
            stroke(c, poly((x - w_, y0), (x, y0 - h * 0.45), (x + w_, y0)), PINE, 3, 0.7 * a, 0.4)
    sh = skia.GradientShader.MakeLinear([(0, HZ), (0, H)], [col((40, 70, 110)), col((10, 20, 40))])
    c.drawRect(skia.Rect.MakeLTRB(0, HZ, W, H), skia.Paint(Shader=sh))
    stroke(c, line((-20, HZ), (W + 20, HZ)), ICEB, 4, 0.9 * a, 0.8)
    for k in range(7):                                                      # glints / scratches in perspective
        y = HZ + 40 + k * k * 22
        stroke(c, line((120 + k * 30, y), (380 + k * 60, y + 6)), ICEB, 2, 0.25, 0.2)
        stroke(c, line((700 - k * 20, y + 10), (980 - k * 10, y + 2)), ICEB, 2, 0.2, 0.2)


def skater(c, x, y, s, t, a=1.0):
    watt(c, x, y, s, t, walk=t * 5, look=1.0)
    for sg in (-1, 1):                                                      # blades
        stroke(c, line((x + sg * 13 * s - 24 * s, y + 4 * s), (x + sg * 13 * s + 28 * s, y + 4 * s)), ICEB, 4, a, 0.8)


def pew(c, x0, y0, x1, y1, k, a=1.0):
    """a laser streak: bright head, fading tail"""
    if k <= 0: return
    hx, hy = lerp(x0, x1, k), lerp(y0, y1, k); tx, ty = lerp(x0, x1, max(0, k - 0.35)), lerp(y0, y1, max(0, k - 0.35))
    stroke(c, line((tx, ty), (hx, hy)), PEWC, 10, a, 1.8)
    glow_blob(c, hx, hy, 60, PEWC, 0.7 * a)


def sc_hook(c, t):
    lake(c, t)
    sx = lerp(200, 520, seg(t, 0, S[1]))
    skater(c, sx - 60, 1560, 1.0, t)
    k1 = ((t - 0.0) % 1.4) / 0.6 if t < T_PEW - 0.2 else seg(t, T_PEW - 0.1, T_PEW + 0.4)
    pew(c, 1100, 1150, 120, 1050, clamp(k1), 1.0)
    if t >= T_PEW - 0.1:
        text(c, "PEW!", W / 2 + 200, 1260, 150, PEWC, seg(t, T_PEW - 0.1, T_PEW + 0.1), 0.8 + 0.2 * back(seg(t, T_PEW - 0.1, T_PEW + 0.2)), rot=-8)
    text(c, "A FROZEN LAKE", W / 2, 470, 46, ICEB, 1.0, wt_="ExtraBold")
    cap(c, "ICE THAT SHOOTS LASERS", t, -1.0, S[1] - 0.06, 320, 84, WHITE)


def ice_top(c, t):
    sh = skia.GradientShader.MakeRadial((W / 2, 1050), 900, [col((50, 90, 140)), col((12, 22, 44))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for k in range(10):
        stroke(c, line((-20, 520 + k * 140), (W + 20, 560 + k * 140)), ICEB, 1.5, 0.12, 0.1)


def sc_ripple(c, t):
    ice_top(c, t)
    cx, cy = 300, 1100
    k = seg(t, T_CRACK - 0.1, T_CRACK + 0.3)
    cr = skia.Path(); cr.moveTo(cx - 160 * k, cy - 60 * k); cr.lineTo(cx - 40 * k, cy - 10 * k); cr.lineTo(cx, cy); cr.lineTo(cx + 60 * k, cy + 50 * k); cr.lineTo(cx + 170 * k, cy + 70 * k)
    stroke(c, cr, WHITE, 6, k, 1.2)
    if t >= T_RIPP - 0.4:
        for j in range(6):
            ph = ((t - T_RIPP + 0.4) * 0.6 + j / 6) % 1.0
            r = 40 + 900 * ph
            stroke(c, circle(cx, cy, r), PEWC, 5, (1 - ph) * seg(t, T_RIPP - 0.4, T_RIPP), 0.9)
    text(c, "RIPPLES RACE THROUGH THE ICE", W / 2, 1640, 46, PEWC, seg(t, T_RIPP, T_RIPP + 0.3), wt_="ExtraBold")
    cap(c, "A CRACK...", t, S[1], T_RIPP - 0.05, 320, 110, WHITE)
    cap(c, "...SENDS RIPPLES", t, T_RIPP, S[2] - 0.06, 320, 100, PEWC)


def wave(c, x0, x1, y, amp, wl, phase, color, a=1.0, w=6):
    p = skia.Path(); n = int((x1 - x0) / 4) + 1
    for i in range(n):
        x = x0 + i * 4
        env = math.sin(math.pi * (x - x0) / max(1, x1 - x0))
        yy = y + amp * env * math.sin(2 * math.pi * (x - phase) / wl)
        (p.moveTo if i == 0 else p.lineTo)(x, yy)
    stroke(c, p, color, w, a, 1.0)


def sc_race(c, t):
    """two lanes: the high note (short waves) pulls ahead of the low note (long waves)"""
    stage(c, t, ground=False)
    k = seg(t, T_HIGH - 0.2, S[3] - 0.1)
    for j, (lab, clr, wl, sp, y) in enumerate((("HIGH NOTE", PEWC, 40, 820, 860), ("LOW NOTE", CYAN, 150, 420, 1260))):
        stroke(c, line((40, y + 130), (W - 40, y + 130)), DIM, 3, 0.6, 0.2, dash=[20, 14])
        a = seg(t, (T_HIGH if j == 0 else T_LOW) - 0.3, (T_HIGH if j == 0 else T_LOW))
        head = 60 + sp * k
        wave(c, max(40, head - 360), head, y, 70, wl, t * 300, clr, max(a, 0.25))
        text(c, lab, 220, y - 120, 46, clr, max(a, 0.3), wt_="ExtraBold")
    fill(c, poly((W - 60, 700), (W - 50, 700), (W - 50, 1420), (W - 60, 1420)), WHITE, 0.6)
    text(c, "YOUR EAR", W - 120, 1490, 36, WHITE, 0.8, wt_="ExtraBold")
    text(c, "HIGH NOTES RUN FASTER", W / 2, 1640, 52, PEWC, seg(t, T_FAST, T_FAST + 0.3))
    cap(c, "A RACE IN THE ICE", t, S[2], S[3] - 0.06, 320, 96, WHITE)


def chirp(c, x0, y0, x1, y1, k, color, a=1.0, w=10):
    """pitch vs time: starts high, slides down (a 'pew')"""
    if k <= 0: return
    p = skia.Path(); n = 40
    for i in range(n + 1):
        u = i / n; x = lerp(x0, x1, u); y = lerp(y0, y1, 1 - (1 - u) ** 2.2)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    stroke(c, p, color, w, a, 1.4, trim=(0, k))


def axes(c, x0, y0, x1, y1, a=1.0):
    stroke(c, line((x0, y1), (x0, y0)), DIM, 3, a, 0.3); stroke(c, line((x0, y1), (x1, y1)), DIM, 3, a, 0.3)
    text(c, "PITCH", x0 + 70, y0 - 30, 36, DIM, a, wt_="ExtraBold")
    text(c, "TIME →", x1 - 80, y1 + 46, 36, DIM, a, wt_="ExtraBold")


def sc_arrive(c, t):
    stage(c, t, ground=False)
    axes(c, 120, 640, 960, 1360)
    k = seg(t, T_FIRST - 0.5, T_WHIS)
    chirp(c, 140, 680, 920, 1320, k, PEWC)
    text(c, "HIGH FIRST", 420, 700, 44, PEWC, seg(t, T_FIRST - 0.3, T_FIRST), wt_="ExtraBold")
    text(c, "THEN LOWER", 760, 1200, 44, CYAN, seg(t, T_LOWER, T_LOWER + 0.3), wt_="ExtraBold")
    watt(c, 900, 1830, 0.6, t, look=-1.0)
    text(c, "A FALLING WHISTLE", W / 2, 1520, 56, WHITE, seg(t, T_WHIS, T_WHIS + 0.3))
    cap(c, "WHAT YOU HEAR", t, S[3], S[4] - 0.06, 320, 104, WHITE)


def sc_far(c, t):
    stage(c, t, ground=False)
    axes(c, 120, 640, 960, 1360)
    chirp(c, 140, 700, 400, 1320, seg(t, S[4], S[4] + 0.6), CYAN, 0.9, 8)
    text(c, "NEAR CRACK", 280, 1470, 40, CYAN, seg(t, S[4], S[4] + 0.3), wt_="ExtraBold")
    chirp(c, 140, 680, 920, 1320, seg(t, T_FAR, T_LONG + 0.6), PEWC, 1.0, 10)
    text(c, "FAR CRACK: LONGER", 720, 1470, 40, PEWC, seg(t, T_LONG, T_LONG + 0.3), wt_="ExtraBold")
    if t >= T_EVERY:
        pew(c, 1100, 1600, -60, 1560, seg(t, T_EVERY, T_EVERY + 0.5), 1.0)
    text(c, "EVERY CRACK: A LASER SHOT", W / 2, 1720, 50, PEWC, seg(t, T_EVERY, T_EVERY + 0.3))
    cap(c, "FARTHER = LONGER", t, S[4], S[5] - 0.06, 320, 100, WHITE)


def sc_safe(c, t):
    stage(c, t, ground=False)
    top, th = 900, 300 * seg(t, T_10 - 0.4, T_10 + 0.3) + 60       # ice cross-section grows to 10 cm (drawn 30 px per cm)
    fill(c, poly((60, top), (W - 60, top), (W - 60, top + th), (60, top + th)), ICEB, 0.25)
    stroke(c, poly((60, top), (W - 60, top), (W - 60, top + th), (60, top + th)), ICEB, 5, 1, 0.9)
    fill(c, poly((60, top + th), (W - 60, top + th), (W - 60, 1700), (60, 1700)), (30, 60, 110), 0.6)
    text(c, "WATER", W / 2, top + th + 120, 40, (120, 170, 255), 0.8, wt_="ExtraBold")
    if t >= T_10 - 0.4:
        x = 230; stroke(c, line((x, top), (x, top + th)), GOLD, 6, 1, 1.0)
        for j in range(11):
            stroke(c, line((x, top + th * j / 10), (x + (24 if j % 5 == 0 else 14), top + th * j / 10)), GOLD, 3, 1, 0.5)
        text(c, "AT LEAST 10 CM", 560, top + th / 2, 64, GOLD, seg(t, T_10, T_10 + 0.3))
    watt(c, 820, top, 0.7, t, look=-1.0, arm=(740, top - 160))
    if t >= T_TEST:
        N.check(c, 540, 640, 70, seg(t, T_TEST, T_TEST + 0.4), 1.0)
        text(c, "CHECKED BY SOMEONE WHO KNOWS", W / 2, 1760, 42, (110, 255, 140), seg(t, T_TEST, T_TEST + 0.3), wt_="ExtraBold")
    cap(c, "SAFE ICE ONLY", t, S[5], S[6] - 0.06, 320, 104, GOLD)


def sc_follow(c, t):
    lake(c, t)
    skater(c, lerp(300, 700, seg(t, S[6], END)), 1500, 1.0, t)
    pew(c, 1100, 1150, 120, 1050, ((t - S[6]) % 1.2) / 0.6, 1.0)
    cap(c, "LISTEN TO THE ICE", t, S[6], END, 320, 100, PEWC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_ripple), (S[2] - 0.04, sc_race), (S[3] - 0.04, sc_arrive),
          (S[4] - 0.04, sc_far), (S[5] - 0.04, sc_safe), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_PEW, "ding2"), (S[1] - 0.04, "cut"), (T_CRACK, "drop"), (S[2] - 0.04, "cut"),
                   (T_FAST, "ding"), (S[3] - 0.04, "cut"), (T_WHIS, "ask"), (S[4] - 0.04, "cut"), (T_EVERY, "ding2"),
                   (S[5] - 0.04, "cut"), (T_TEST, "land"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], S[6], "C"), (S[6], END + 1, "G")],
    riser=(T_FIRST - 0.6, T_FIRST), hush=(T_CRACK - 0.1, T_CRACK + 0.5),
    sheet=[0.0, T_LASER + 0.2, T_PEW + 0.3, T_CRACK + 0.4, T_RIPP + 0.8, T_HIGH + 0.5, T_LOW + 0.4, T_FIRST + 0.3, T_LOWER + 0.5,
           T_WHIS + 0.4, T_FAR + 0.6, T_EVERY + 0.4, T_10 + 0.4, T_TEST + 0.5, S[6] + 0.8])
