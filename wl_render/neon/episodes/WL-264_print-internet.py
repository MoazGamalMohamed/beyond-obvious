# -*- coding: utf-8 -*-
"""WL-264 "What If You Printed the Whole Internet?" — Feb 18 2027, B slot. Neon kit episode.

Spine: hook (printing every web page ~ 136 billion sheets) -> stack (taller than Earth is wide) ->
area (lay them flat, they blanket a small country) -> cost (~16 million trees) -> caveat (most of the
internet -- video, photos -- can't be printed) -> value (the web is too vast to hold). Follow + UP NEXT.
Source: University of Leicester students' estimate (2015).
136e9 A4 sheets x 0.1 mm = 1.36e7 m = 13,600 km stacked (Earth diameter 12,742 km). Flat: 136e9 x
0.0623 m^2 = 8.5e9 m^2 = 8,500 km^2 (~ a small country). ~16 million trees.
"""
SPEC = {
    "id": "WL-264", "slug": "print-internet",
    "title": "What If You Printed the Whole Internet?",
    "lines": [
        "Printing every page on the web would take about 136 billion sheets.",
        "Stack them up, and the pile is taller than the Earth is wide.",
        "Lay them flat, and they would blanket a whole small country.",
        "That is around 16 million trees turned into paper.",
        "And most of it, every video and photo, can't even be printed.",
        "The web is simply too vast to ever hold in your hands.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Printing the indexed web ~ 136 billion A4 sheets (Univ. of Leicester students, 2015)",
        "136e9 sheets x 0.1 mm = 13,600 km stacked -- taller than Earth's 12,742 km diameter",
        "Laid flat: 136e9 x 0.0623 m^2 = ~8,500 km^2, about the area of a small country; ~16M trees",
        "Most of the internet (video, images, databases) is not printable text -- the web keeps growing",
    ],
    "next_tease": "A RIVER THAT BOILS YOU?",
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


# ---- cue words ----
T_SHEETS = CW("billion", S[0], S[0] + 2.4)
T_STACK = CW("taller", S[1], S[1] + 1.6)
T_FLAT = CW("flat", S[2], S[2] + 0.9)
T_COUNTRY = CW("country", S[2], S[2] + 2.1)
T_TREES = CW("trees", S[3], S[3] + 1.6)
T_VIDEO = CW("video", S[4], S[4] + 1.5)
T_VAST = CW("vast", S[5], S[5] + 1.3)

PAPER = (236, 238, 245)
TREEC = (90, 190, 130)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def earth_small(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.5, (90, 150, 230), 0.14 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((70, 120, 200), a)))
    for (dx, dy, s) in ((-0.3, -0.2, 0.4), (0.35, 0.1, 0.45)):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x + (dx - s * 0.5) * r, y + (dy - s * 0.4) * r,
                                                      x + (dx + s * 0.5) * r, y + (dy + s * 0.4) * r))
        fill(c, p, (90, 190, 130), 0.9 * a)
    stroke(c, circle(x, y, r), (120, 170, 240), 3, a, 0.4)


def printer(c, x, y, t, a=1.0):
    rrect(c, x, y, 260, 150, 18, (70, 80, 120), 0.9 * a, True, 0, 0)
    rrect(c, x, y, 260, 150, 18, CYAN, a, False, 4, 0.4)
    # sheet coming out
    rrect(c, x, y + 110, 180, 120, 6, PAPER, a, True, 2, 0.3)


def tree(c, x, y, s, t, a=1.0):
    stroke(c, line((x, y), (x, y - s * 0.5)), (150, 110, 80), max(3, s * 0.08), a, 0.2)
    p = skia.Path()
    p.moveTo(x, y - s); p.lineTo(x - s * 0.5, y - s * 0.4); p.lineTo(x + s * 0.5, y - s * 0.4); p.close()
    fill(c, p, TREEC, 0.9 * a); stroke(c, p, TREEC, 2, a, 0.3)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    printer(c, W / 2, 820, t, seg(t, 0.15, 0.6))
    if t >= T_SHEETS:
        a2 = seg(t, T_SHEETS, T_SHEETS + 0.4)
        text(c, "136,000,000,000", W / 2, 1180, 58, PAPER, a2, wt_="Black")
        text(c, "SHEETS OF PAPER", W / 2, 1250, 38, DIM, a2, wt_="ExtraBold")
        text(c, "= 1.36 × 10¹¹", W / 2, 1330, 32, CYAN, seg(t, T_SHEETS + 0.15, T_SHEETS + 0.55), wt_="ExtraBold")
    cap(c, "PRINT EVERY PAGE ON THE WEB", t, 0.1, S[1] - 0.08, 300, 66, WHITE)


def sc_stack(c, t):
    stage(c, t, ground=False)
    earth_small(c, 790, 1120, 170, t, seg(t, S[1] + 0.1, S[1] + 0.5))
    text(c, "EARTH", 790, 1330, 30, DIM, seg(t, S[1] + 0.1, S[1] + 0.5), wt_="ExtraBold")
    text(c, "12,742 km WIDE", 790, 1378, 28, (120, 170, 240), seg(t, S[1] + 0.2, S[1] + 0.6), wt_="ExtraBold")
    if t >= T_STACK:
        g = seg(t, T_STACK, T_STACK + 0.9)
        top = 1290 - g * 740
        rrect(c, 300, (1290 + top) / 2, 120, max(4, 1290 - top), 6, PAPER, 0.9, True, 2, 0.3)
        # faint stripes to read as a stack
        import math as _m
        n = int(14 * g)
        for i in range(n):
            yy = 1280 - i * (720 / 14.0)
            stroke(c, line((244, yy), (356, yy)), (160, 168, 196), 1, 0.5, 0.1)
        text(c, "13,600 km TALL", 300, max(top - 60, 520), 34, GOLD,
             seg(t, T_STACK + 0.3, T_STACK + 0.8), wt_="Black")
    cap(c, "A STACK TALLER THAN EARTH IS WIDE", t, S[1], S[2] - 0.08, 300, 56, WHITE)


def sc_area(c, t):
    stage(c, t, ground=False)
    # a country outline blanketed in paper, plus the tree cost
    if t >= T_FLAT:
        a2 = seg(t, T_FLAT, T_FLAT + 0.5)
        p = skia.Path()
        pts = [(300, 760), (640, 720), (840, 880), (780, 1120), (520, 1180), (300, 1040)]
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        fill(c, p, PAPER, 0.22 * a2); stroke(c, p, PAPER, 4, a2, 0.4)
        text(c, "~8,500 km²", W / 2, 960, 48, GOLD, seg(t, T_COUNTRY, T_COUNTRY + 0.4), wt_="Black")
        text(c, "A SMALL COUNTRY", W / 2, 1020, 32, DIM, seg(t, T_COUNTRY, T_COUNTRY + 0.4), wt_="ExtraBold")
    if t >= T_TREES:
        a3 = seg(t, T_TREES, T_TREES + 0.4)
        for i in range(6):
            tree(c, 230 + i * 130, 1340, 70, t, a3)
        text(c, "16 MILLION TREES", W / 2, 1420, 38, TREEC, a3, wt_="Black")
    cap(c, "FLAT, IT BLANKETS A COUNTRY", t, S[2], T_TREES - 0.08, 300, 58, WHITE)
    cap(c, "AND COSTS 16 MILLION TREES", t, T_TREES, S[4] - 0.08, 300, 58, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    if t >= T_VIDEO:
        a2 = seg(t, T_VIDEO, T_VIDEO + 0.4)
        # a play-button and an image icon, crossed out
        rrect(c, 360, 900, 220, 220, 24, DIM, a2, False, 4, 0.4)
        p = skia.Path(); p.moveTo(330, 860); p.lineTo(330, 940); p.lineTo(400, 900); p.close()
        fill(c, p, DIM, 0.8 * a2)
        rrect(c, 720, 900, 220, 220, 24, DIM, a2, False, 4, 0.4)
        c.drawCircle(690, 870, 20, skia.Paint(AntiAlias=True, Color=col(DIM, a2)))
        xx, yy, s = W / 2, 900, 120
        stroke(c, line((xx - s, yy - s), (xx + s, yy + s)), RED, 8, a2, 0.5)
        text(c, "CAN'T BE PRINTED", W / 2, 1120, 40, RED, a2, wt_="Black")
    if t >= T_VAST:
        text(c, "TOO VAST TO HOLD", W / 2, 1260, 44, GOLD, seg(t, T_VAST, T_VAST + 0.4), wt_="Black")
    cap(c, "MOST OF IT ISN'T EVEN PRINTABLE", t, S[4], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_stack), (S[2] - 0.04, sc_area), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SHEETS, "ding"), (S[1] - 0.04, "cut"), (T_STACK, "whoosh"), (S[2] - 0.04, "cut"),
         (T_COUNTRY, "land"), (S[4] - 0.04, "cut"), (T_VAST, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_STACK - 0.3, T_STACK + 0.5), hush=(T_VIDEO - 0.1, T_VIDEO + 0.4),
    sheet=[T_SHEETS + 0.4, S[1] + 0.3, T_STACK + 0.7, T_FLAT + 0.4, T_COUNTRY + 0.4, T_TREES + 0.4,
           S[4] + 0.3, T_VIDEO + 0.4, T_VAST + 0.4])
