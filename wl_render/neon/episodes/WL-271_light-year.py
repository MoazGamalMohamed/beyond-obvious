# -*- coding: utf-8 -*-
"""WL-271 "Why Does a Light-Year Measure Distance, Not Time?" — Feb 22 2027, A slot. Neon kit episode.

Spine: a light-year sounds like time but is a distance -> light in one year -> 300,000 km/s -> ~9.46x10^12 km -> 10 ly away = light left 10 years ago -> payoff: looking out is looking back in time.
"""
SPEC = {
    "id": "WL-271", "slug": "light-year",
    "title": "Why Does a Light-Year Measure Distance, Not Time?",
    "lines": [
        "A light-year sounds like a unit of time, but it measures distance.",
        "It is simply how far light travels in one year.",
        "Light covers three hundred thousand kilometres every single second.",
        "Keep that up for a whole year, and you get nearly ten trillion kilometres.",
        "So a star ten light-years away shows you light that left it ten years ago.",
        "Every time you look at the night sky, you are looking back in time.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "IAU: 1 light-year = distance light travels in vacuum in one Julian year = 9.4607x10^15 m",
        "Speed of light c = 299,792.458 km/s (exact, SI definition)",
        "c x 365.25 d x 86,400 s = 9.46x10^12 km (nearly ten trillion km)",
        "Light from an object d light-years away left it d years ago (look-back time)",
    ],
    "next_tease": "WHAT IF THE SUN WERE A GRAIN OF SAND?",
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


# ---- cue words (lowercase prefixes) ----
T_DIST = CW("distance", S[0], S[0] + 3.0)
T_YEAR = CW("year", S[1] + 0.8, S[1] + 2.0)
T_SEC = CW("second", S[2], S[2] + 2.4)
T_TRIL = CW("trillion", S[3], S[3] + 2.8)
T_LEFT = CW("left", S[4], S[4] + 2.6)
T_BACK = CW("back", S[5], S[5] + 2.4)

BEAM = (255, 236, 160)
EARTHC = (70, 120, 200)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def clock(c, x, y, r, t, a=1.0, color=WHITE):
    stroke(c, circle(x, y, r), color, 6, a, 0.5)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82),
                       (x + math.cos(ang) * r * 0.92, y + math.sin(ang) * r * 0.92)), color, 3, a, 0.2)
    ang = t * 2.0
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.7, y + math.sin(ang) * r * 0.7)), color, 6, a, 0.4)
    stroke(c, line((x, y), (x + math.cos(-1.2) * r * 0.45, y + math.sin(-1.2) * r * 0.45)), color, 7, a, 0.4)


def ruler(c, x0, x1, y, a=1.0, color=CYAN):
    rrect(c, (x0 + x1) / 2, y, x1 - x0, 70, 10, color, 0.18 * a, True, 4, 0.5)
    n = 16
    for i in range(n + 1):
        xx = x0 + (x1 - x0) * i / n
        h = 30 if i % 4 == 0 else 16
        stroke(c, line((xx, y - 35), (xx, y - 35 + h)), color, 3, a, 0.2)


def earth(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(EARTHC, a)))
    stroke(c, circle(x, y, r), (130, 180, 245), 3, a, 0.3)


def star(c, x, y, r, a=1.0, color=GOLD):
    glow_blob(c, x, y, r * 2.2, color, 0.25 * a)
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    p = poly(*pts)
    fill(c, p, color, a); stroke(c, p, color, 2, a, 0.4)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, 0.1, 0.5)
    clock(c, 300, 900, 150, t, a1 * (1 - 0.6 * seg(t, T_DIST, T_DIST + 0.4)))
    text(c, "TIME?", 300, 1110, 48, WHITE, a1 * (1 - 0.6 * seg(t, T_DIST, T_DIST + 0.4)), wt_="Black")
    if t >= T_DIST:
        k = seg(t, T_DIST, T_DIST + 0.3)
        stroke(c, line((160, 760), (440, 1040)), RED, 10, k, 0.6, trim=(0, k))
    a2 = seg(t, T_DIST - 0.2, T_DIST + 0.3)
    if a2 > 0:
        ruler(c, 600, 980, 900, a2)
        text(c, "DISTANCE", 790, 1010, 52, CYAN, a2, wt_="Black")
    cap(c, "A LIGHT-YEAR IS A DISTANCE", t, 0.1, S[1] - 0.08, 300, 56, WHITE)


def sc_def(c, t):
    stage(c, t, ground=False)
    earth(c, 140, 960, 44, seg(t, S[1], S[1] + 0.3))
    k = seg(t, S[1] + 0.2, T_YEAR + 0.6)
    x = 200 + 760 * eout(k)
    stroke(c, line((200, 960), (x, 960)), BEAM, 8, 1.0, 1.0)
    if k > 0:
        c.drawCircle(x, 960, 12, skia.Paint(AntiAlias=True, Color=col(BEAM, 1.0)))
    dim_arrow(c, 200, 960, 1080, "1 YEAR OF TRAVEL", GOLD, seg(t, T_YEAR, T_YEAR + 0.5), px=44)
    cap(c, "HOW FAR LIGHT GOES IN A YEAR", t, S[1], S[2] - 0.08, 300, 54, WHITE)


def sc_speed(c, t):
    stage(c, t, ground=False)
    earth(c, W / 2, 960, 200, seg(t, S[2], S[2] + 0.3))
    if t >= S[2] + 0.2:
        ang = (t - S[2]) * 2 * math.pi * 1.6
        px, py = W / 2 + math.cos(ang) * 250, 960 + math.sin(ang) * 250
        for j in range(8):
            a0 = ang - j * 0.09
            c.drawCircle(W / 2 + math.cos(a0) * 250, 960 + math.sin(a0) * 250, 11 - j,
                         skia.Paint(AntiAlias=True, Color=col(BEAM, 1 - j / 8)))
    if t >= T_SEC - 0.6:
        a2 = seg(t, T_SEC - 0.6, T_SEC - 0.2)
        text(c, "300,000 km EVERY SECOND", W / 2, 1320, 46, GOLD, a2, wt_="Black")
        text(c, "≈ 7.5 TIMES AROUND EARTH", W / 2, 1390, 34, DIM, seg(t, T_SEC, T_SEC + 0.4), wt_="ExtraBold")
    cap(c, "LIGHT IS FAST", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_year(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[3] + 0.1, T_TRIL + 0.2)
    ruler(c, 120, 120 + 840 * eout(k) + 1, 900, 1.0, BEAM)
    for i in range(12):
        if k * 12 > i:
            text(c, "JFMAMJJASOND"[i], 155 + i * 70, 990, 30, DIM, 1.0, wt_="ExtraBold")
    if t >= T_TRIL:
        text(c, "9.46 × 10¹² km", W / 2, 1180, 92, GOLD, seg(t, T_TRIL, T_TRIL + 0.3),
             0.8 + 0.2 * back(seg(t, T_TRIL, T_TRIL + 0.35)), wt_="Black")
        text(c, "≈ 10 TRILLION km", W / 2, 1290, 40, WHITE, seg(t, T_TRIL + 0.15, T_TRIL + 0.5), wt_="ExtraBold")
    cap(c, "1 LIGHT-YEAR", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_star(c, t):
    stage(c, t, ground=False)
    earth(c, 160, 1000, 50, 1.0)
    star(c, 920, 1000, 60, seg(t, S[4], S[4] + 0.3))
    k = seg(t, S[4] + 0.2, S[5] - 0.3)
    x = 860 - 640 * k
    stroke(c, line((860, 1000), (x, 1000)), BEAM, 6, 0.8, 0.8, dash=[18, 14])
    c.drawCircle(x, 1000, 12, skia.Paint(AntiAlias=True, Color=col(BEAM, 1.0)))
    dim_arrow(c, 210, 860, 1130, "10 LIGHT-YEARS", CYAN, seg(t, S[4] + 0.3, S[4] + 0.8), px=42)
    if t >= T_LEFT:
        text(c, "THIS LIGHT LEFT", W / 2, 760, 46, WHITE, seg(t, T_LEFT, T_LEFT + 0.3), wt_="Black")
        text(c, "10 YEARS AGO", W / 2, 830, 60, GOLD, seg(t, T_LEFT + 0.1, T_LEFT + 0.4), wt_="Black")
    cap(c, "OLD LIGHT", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    items = [(250, 720, "PROXIMA: 4 YEARS AGO", WHITE, 0.0), (760, 900, "BETELGEUSE: ~550 YEARS", (255, 150, 110), 0.3),
             (420, 1150, "ANDROMEDA: 2.5 MILLION YEARS", CYAN, 0.6)]
    for (x, y, lab, colr, d) in items:
        a = seg(t, S[5] + 0.1 + d, S[5] + 0.4 + d)
        star(c, x, y, 34, a, colr)
        text(c, lab, min(max(x, 300), 780), y + 74, 38, colr, a, wt_="Black")
    if t >= T_BACK:
        text(c, "LOOKING BACK IN TIME", W / 2, 1420, 50, GOLD, seg(t, T_BACK, T_BACK + 0.35), wt_="Black")
    cap(c, "THE SKY IS A TIME MACHINE", t, S[5], S[6] - 0.02, 300, 56, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_def), (S[2] - 0.04, sc_speed), (S[3] - 0.04, sc_year),
          (S[4] - 0.04, sc_star), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_DIST, "ding"), (S[1] - 0.04, "cut"), (T_YEAR, "whoosh"), (S[2] - 0.04, "cut"),
         (T_SEC, "ding"), (S[3] - 0.04, "cut"), (T_TRIL, "land"), (S[4] - 0.04, "cut"), (T_LEFT, "ding"),
         (S[5] - 0.04, "cut"), (T_BACK, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "F")],
    riser=(T_TRIL - 0.6, T_TRIL), hush=(T_BACK - 0.1, T_BACK + 0.5),
    sheet=[0.6, T_DIST + 0.5, T_YEAR + 0.7, T_SEC + 0.4, T_TRIL + 0.6, T_LEFT + 0.5, S[5] + 1.0, T_BACK + 0.5])
