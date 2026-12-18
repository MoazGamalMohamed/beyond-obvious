# -*- coding: utf-8 -*-
"""WL-267 "Why Is the Geographic South Pole Always Moving?" — Feb 20 2027, A slot. Neon kit episode.

Spine: hook (the sign marking the exact South Pole is always wrong) -> fact (it drifts ~10 m from the true
pole each year) -> why1 (the pole itself is fixed, locked to Earth's spin axis) -> why2 (but the sign sits
on ice, and the ice sheet flows) -> fix (every New Year a fresh marker is planted at the real spot) ->
value (the ground is moving out from under the bottom of the world). Follow + UP NEXT. Source: US Antarctic
Program (Amundsen-Scott Station). The ice at the pole flows ~10 m/yr, so the marker is re-surveyed and
re-planted each Jan 1.
"""
SPEC = {
    "id": "WL-267", "slug": "south-pole",
    "title": "Why Is the Geographic South Pole Always Moving?",
    "lines": [
        "The exact South Pole has a sign marking it, and that sign is always wrong.",
        "It drifts about 10 metres from the true pole every single year.",
        "The pole itself never moves. It is locked to the Earth's spin axis.",
        "But the sign sits on ice, and the whole ice sheet is slowly flowing.",
        "So every New Year, scientists plant a fresh marker at the real spot.",
        "The ground is sliding out from under the bottom of the world.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "The geographic South Pole (90 S) is fixed by Earth's rotation axis -- it does not move",
        "The marker sits on the ice sheet, which flows ~10 m per year, carrying the sign off the true pole",
        "Each Jan 1 the US Antarctic Program surveys the true pole and plants a new marker (old ones trail off)",
        "Distinct from the ceremonial pole; this is the surveyed geographic marker at Amundsen-Scott Station",
    ],
    "next_tease": "GRAND CANYON ON MARS?",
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
T_WRONG = CW("wrong", S[0], S[0] + 2.6)
T_DRIFT = CW("drifts", S[1], S[1] + 0.9)
T_TEN = CW("metres", S[1], S[1] + 1.7)
T_AXIS = CW("axis", S[2], S[2] + 2.2)
T_ICE = CW("ice", S[3], S[3] + 0.9)
T_FLOW = CW("flowing", S[3], S[3] + 2.2)
T_NEWYEAR = CW("plant", S[4], S[4] + 1.6)
T_SLIDE = CW("sliding", S[5], S[5] + 1.0)

ICE = (190, 220, 245)
POLEC = (255, 198, 58)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def ice_ground(c, y, t, a=1.0):
    import math as _m
    p = skia.Path(); p.moveTo(-20, y)
    for xx in range(0, int(W) + 40, 60):
        p.lineTo(xx, y + 8 * _m.sin(xx * 0.01))
    p.lineTo(W + 20, y + 300); p.lineTo(-20, y + 300); p.close()
    fill(c, p, ICE, 0.12 * a); stroke(c, p, ICE, 2, a, 0.25)


def marker(c, x, y, s, t, a=1.0, color=POLEC):
    # a striped pole with a little sign
    stroke(c, line((x, y), (x, y - s)), (210, 210, 220), max(3, s * 0.08), a, 0.2)
    for i in range(4):
        yy = y - s + i * s / 4.0
        stroke(c, line((x, yy), (x, yy - s / 8.0)), color, max(3, s * 0.1), a, 0.4)
    c.drawCircle(x, y - s, s * 0.12, skia.Paint(AntiAlias=True, Color=col(color, a)))


def truepole(c, x, y, s, t, a=1.0):
    # a crisp cross marking the true axis point
    stroke(c, line((x - s, y), (x + s, y)), CYAN, 4, a, 0.5)
    stroke(c, line((x, y - s), (x, y + s)), CYAN, 4, a, 0.5)
    c.drawCircle(x, y, 7, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    ice_ground(c, 1180, t, seg(t, 0.15, 0.5))
    marker(c, W / 2, 1180, 260, t, seg(t, 0.2, 0.6))
    if t >= T_WRONG:
        text(c, "THE EXACT SOUTH POLE", W / 2, 700, 42, WHITE, seg(t, T_WRONG - 0.3, T_WRONG + 0.2), wt_="Black")
        text(c, "...IS ALWAYS WRONG", W / 2, 760, 42, RED, seg(t, T_WRONG, T_WRONG + 0.4), wt_="Black")
    cap(c, "THE SOUTH POLE SIGN IS WRONG", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    ice_ground(c, 1180, t, 1.0)
    truepole(c, 360, 1180, 70, t, seg(t, S[1] + 0.1, S[1] + 0.5))
    text(c, "TRUE POLE", 360, 1300, 26, CYAN, seg(t, S[1] + 0.1, S[1] + 0.5), wt_="ExtraBold")
    if t >= T_DRIFT:
        dx = seg(t, T_DRIFT, T_TEN + 0.3) * 360
        marker(c, 360 + dx, 1180, 220, t, 1.0)
        stroke(c, line((360, 1120), (360 + dx, 1120)), RED, 4, seg(t, T_DRIFT, T_DRIFT + 0.4), 0.4, dash=[10, 8])
    if t >= T_TEN:
        text(c, "~10 m / YEAR", W / 2, 760, 54, RED, seg(t, T_TEN, T_TEN + 0.4), wt_="Black")
    cap(c, "IT DRIFTS ~10 m EVERY YEAR", t, S[1], S[2] - 0.08, 300, 58, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # Earth with spin axis; true pole fixed; ice flowing
    cx, cy, r = W / 2, 980, 200
    glow_blob(c, cx, cy, r * 1.4, (90, 150, 230), 0.12 * seg(t, S[2] + 0.1, S[2] + 0.5))
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=col((70, 120, 200), seg(t, S[2] + 0.1, S[2] + 0.5))))
    stroke(c, circle(cx, cy, r), (120, 170, 240), 3, seg(t, S[2] + 0.1, S[2] + 0.5), 0.3)
    # spin axis
    stroke(c, line((cx, cy - r - 120), (cx, cy + r + 120)), WHITE, 3, seg(t, S[2] + 0.2, S[2] + 0.6), 0.3, dash=[12, 12])
    if t >= T_AXIS:
        truepole(c, cx, cy + r, 50, t, seg(t, T_AXIS, T_AXIS + 0.4))
        text(c, "POLE: LOCKED TO THE AXIS", W / 2, 640, 38, CYAN, seg(t, T_AXIS, T_AXIS + 0.4), wt_="Black")
    if t >= T_ICE:
        a2 = seg(t, T_ICE, T_ICE + 0.5)
        for i in range(3):
            yy = cy + r + 40 + i * 44
            stroke(c, line((cx - 160, yy), (cx + 160, yy)), ICE, 4, a2, 0.3)
            text(c, ">", cx + 180 + 6 * i, yy - 20, 40, ICE, a2, wt_="Black")
    if t >= T_FLOW:
        text(c, "ICE: FLOWING ~10 m/yr", W / 2, 1420, 36, ICE, seg(t, T_FLOW, T_FLOW + 0.4), wt_="Black")
    cap(c, "POLE FIXED, BUT THE ICE FLOWS", t, S[2], S[4] - 0.08, 300, 56, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    ice_ground(c, 1180, t, 1.0)
    truepole(c, 820, 1180, 60, t, seg(t, S[4] + 0.1, S[4] + 0.5))
    # a trail of yearly markers leading away from the true pole
    years = ["'24", "'25", "'26"]
    for i, yr in enumerate(years):
        g = seg(t, T_NEWYEAR + i * 0.18, T_NEWYEAR + 0.5 + i * 0.18)
        mx = 300 + i * 200
        marker(c, mx, 1180, 180, t, g)
        text(c, yr, mx, 1300, 26, POLEC, g, wt_="ExtraBold")
    if t >= T_NEWYEAR:
        text(c, "A NEW MARKER EVERY NEW YEAR", W / 2, 720, 36, POLEC, seg(t, T_NEWYEAR, T_NEWYEAR + 0.4), wt_="Black")
    if t >= T_SLIDE:
        text(c, "THE GROUND SLIDES AWAY", W / 2, 800, 38, WHITE, seg(t, T_SLIDE, T_SLIDE + 0.4), wt_="Black")
    cap(c, "A FRESH MARKER EACH JANUARY", t, S[4], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_WRONG, "cut"), (S[1] - 0.04, "cut"), (T_TEN, "ding"), (S[2] - 0.04, "cut"),
         (T_FLOW, "whoosh"), (S[4] - 0.04, "cut"), (T_NEWYEAR, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_DRIFT - 0.3, T_TEN + 0.3), hush=(T_AXIS - 0.1, T_AXIS + 0.4),
    sheet=[0.0, T_WRONG + 0.4, S[1] + 0.3, T_TEN + 0.4, S[2] + 0.3, T_AXIS + 0.4,
           T_FLOW + 0.4, T_NEWYEAR + 0.5, T_SLIDE + 0.4])
