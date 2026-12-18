# -*- coding: utf-8 -*-
"""WL-266 "What If You Could Freeze Solid and Thaw Like a Frog?" — Feb 19 2027, B slot. Neon kit episode.

Spine: hook (the wood frog freezes into a block of ice each winter) -> fact (heart stops, no breathing --
clinically dead) -> detail (up to two-thirds of its body water turns to ice) -> why (it floods its cells
with sugar as antifreeze) -> mechanism (so ice forms around cells, never inside them) -> value (in spring
it thaws, the heart restarts, it hops away). Follow + UP NEXT. Source: Costanzo & Lee, J. Exp. Biol. (2013).
Wood frog (Lithobates sylvaticus): ~65-70% body water freezes (extracellular); liver glycogen -> glucose
cryoprotectant protects cells; heart stops, then restarts on thaw.
"""
SPEC = {
    "id": "WL-266", "slug": "wood-frog",
    "title": "What If You Could Freeze Solid and Thaw Like a Frog?",
    "lines": [
        "Every winter, the wood frog freezes into a solid block of ice.",
        "Its heart stops, it stops breathing. By any measure, it is dead.",
        "Up to two-thirds of the water in its body turns to ice.",
        "The trick: it floods its cells with sugar, a natural antifreeze.",
        "So ice forms around its cells, but never inside them.",
        "Come spring it thaws, its heart restarts, and it hops away.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "The wood frog (Lithobates sylvaticus) survives freezing solid each winter (Costanzo & Lee, 2013)",
        "Heart stops, no breathing, no measurable brain activity -- then restarts on thawing",
        "Up to ~2/3 (65-70%) of body water freezes, but only OUTSIDE the cells (extracellular)",
        "Liver converts glycogen -> glucose as a cryoprotectant that keeps ice from forming inside cells",
    ],
    "next_tease": "WHERE IS THE REAL SOUTH POLE?",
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
T_FREEZE = CW("ice", S[0], S[0] + 2.0)
T_HEART = CW("stops", S[1], S[1] + 0.8)
T_DEAD = CW("dead", S[1], S[1] + 2.2)
T_TWO = CW("ice", S[2], S[2] + 2.0)
T_SUGAR = CW("sugar", S[3], S[3] + 1.5)
T_OUT = CW("around", S[4], S[4] + 0.9)
T_IN = CW("inside", S[4], S[4] + 1.8)
T_THAW = CW("thaws", S[5], S[5] + 1.0)
T_HOP = CW("hops", S[5], S[5] + 2.0)

ICE = (150, 210, 245)
FROGC = (120, 200, 120)
SUGARC = (255, 198, 58)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def frog(c, x, y, s, t, a=1.0, cold=False):
    cc = ICE if cold else FROGC
    # body
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - s, y - s * 0.7, x + s, y + s * 0.7))
    fill(c, p, cc, 0.85 * a); stroke(c, p, cc, 3, a, 0.4)
    # eyes
    for dx in (-0.5, 0.5):
        c.drawCircle(x + dx * s, y - s * 0.6, s * 0.22, skia.Paint(AntiAlias=True, Color=col((245, 248, 252), a)))
        c.drawCircle(x + dx * s, y - s * 0.6, s * 0.1, skia.Paint(AntiAlias=True, Color=col(BG1, a)))
    # legs
    for dx in (-1, 1):
        stroke(c, line((x + dx * s * 0.8, y + s * 0.5), (x + dx * s * 1.3, y + s * 0.9)), cc, max(3, s * 0.1), a, 0.3)


def heart(c, x, y, s, t, color, a=1.0):
    p = skia.Path()
    p.moveTo(x, y + s * 0.6)
    p.cubicTo(x - s, y - s * 0.3, x - s * 0.5, y - s, x, y - s * 0.4)
    p.cubicTo(x + s * 0.5, y - s, x + s, y - s * 0.3, x, y + s * 0.6)
    p.close()
    fill(c, p, color, 0.85 * a); stroke(c, p, color, 2, a, 0.4)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    frog(c, W / 2, 980, 150, t, seg(t, 0.15, 0.6), cold=(t >= T_FREEZE))
    if t >= T_FREEZE:
        a2 = seg(t, T_FREEZE, T_FREEZE + 0.5)
        rrect(c, W / 2, 980, 420, 420, 30, ICE, a2 * 0.9, False, 5, 0.5)
        text(c, "FROZEN SOLID", W / 2, 1320, 46, ICE, a2, wt_="Black")
    cap(c, "A FROG THAT FREEZES TO ICE", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_dead(c, t):
    stage(c, t, ground=False)
    frog(c, W / 2, 940, 130, t, 1.0, cold=True)
    rrect(c, W / 2, 940, 380, 380, 28, ICE, 0.5, False, 4, 0.4)
    # flatline
    if t >= T_HEART:
        a2 = seg(t, T_HEART, T_HEART + 0.4)
        heart(c, 320, 1300, 40, t, DIM, a2)
        stroke(c, line((400, 1300), (960, 1300)), RED, 4, a2, 0.4)
        text(c, "NO HEARTBEAT", W / 2, 1400, 40, RED, seg(t, T_DEAD - 0.2, T_DEAD + 0.3), wt_="Black")
    cap(c, "HEART STOPPED. NO BREATH.", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_ice(c, t):
    stage(c, t, ground=False)
    # bar: 2/3 of body water frozen
    rrect(c, W / 2, 1000, 620, 120, 20, (40, 48, 86), 0.9 * seg(t, S[2] + 0.1, S[2] + 0.5), True, 0, 0)
    g = seg(t, S[2] + 0.2, T_TWO + 0.3)
    rrect(c, W / 2 - 310 + (620 * 0.667 * g) / 2, 1000, max(2, 620 * 0.667 * g), 120, 20, ICE, 0.9, True, 0, 0)
    rrect(c, W / 2, 1000, 620, 120, 20, WHITE, seg(t, S[2] + 0.1, S[2] + 0.5), False, 3, 0.3)
    if t >= T_TWO:
        text(c, "~2/3 TURNS TO ICE", W / 2, 820, 48, ICE, seg(t, T_TWO, T_TWO + 0.4), wt_="Black")
        text(c, "65-70% OF ITS BODY WATER", W / 2, 1160, 32, DIM, seg(t, T_TWO, T_TWO + 0.4), wt_="ExtraBold")
    cap(c, "TWO-THIRDS OF IT FREEZES", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # two cells; sugar inside; ice crystals only in the gap between them
    for cx in (360, 720):
        c.drawCircle(cx, 960, 150, skia.Paint(AntiAlias=True, Color=col((40, 60, 80), 0.6 * seg(t, S[3] + 0.1, S[3] + 0.5))))
        stroke(c, circle(cx, 960, 150), FROGC, 4, seg(t, S[3] + 0.1, S[3] + 0.5), 0.4)
    if t >= T_SUGAR:
        a2 = seg(t, T_SUGAR, T_SUGAR + 0.5)
        import random as _r
        rnd = _r.Random(266)
        for cx in (360, 720):
            for i in range(7):
                sx = cx + (rnd.random() - 0.5) * 220; sy = 960 + (rnd.random() - 0.5) * 220
                c.drawCircle(sx, sy, 10, skia.Paint(AntiAlias=True, Color=col(SUGARC, a2)))
        text(c, "SUGAR = ANTIFREEZE", W / 2, 700, 42, SUGARC, a2, wt_="Black")
    if t >= T_IN:
        a3 = seg(t, T_IN, T_IN + 0.4)
        # ice crystals in the gap between the cells only (small drawn diamonds)
        for i in range(3):
            yy = 880 + i * 80
            for (ddx, ddy) in ((0, -14), (14, 0), (0, 14), (-14, 0)):
                stroke(c, line((540, yy), (540 + ddx, yy + ddy)), ICE, 4, a3, 0.4)
        text(c, "ICE OUTSIDE, NEVER INSIDE", W / 2, 1280, 38, ICE, a3, wt_="Black")
    cap(c, "SUGAR SHIELDS THE CELLS", t, S[3], S[5] - 0.08, 300, 58, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    frog(c, W / 2, 960, 150, t, 1.0, cold=(t < T_THAW))
    if t >= T_THAW:
        a2 = seg(t, T_THAW, T_THAW + 0.4)
        heart(c, 320, 740, 44, t, RED, a2)
        text(c, "HEART RESTARTS", 560, 740, 36, RED, a2, wt_="Black")
    if t >= T_HOP:
        text(c, "HOPS AWAY IN SPRING", W / 2, 1280, 44, FROGC, seg(t, T_HOP, T_HOP + 0.4), wt_="Black")
    cap(c, "SPRING: IT THAWS AND HOPS OFF", t, S[5], S[6] - 0.02, 300, 56, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dead), (S[2] - 0.04, sc_ice), (S[3] - 0.04, sc_why),
          (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_FREEZE, "land"), (S[1] - 0.04, "cut"), (T_DEAD, "hush"), (S[2] - 0.04, "cut"),
         (T_TWO, "ding"), (S[3] - 0.04, "cut"), (T_SUGAR, "ding"), (S[5] - 0.04, "cut"), (T_THAW, "whoosh")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_THAW - 0.3, T_HOP + 0.3), hush=(T_HEART - 0.1, T_DEAD + 0.3),
    sheet=[0.0, T_FREEZE + 0.4, T_HEART + 0.4, T_DEAD + 0.3, T_TWO + 0.4, T_SUGAR + 0.4,
           T_IN + 0.4, T_THAW + 0.4, T_HOP + 0.4])
