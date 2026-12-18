# -*- coding: utf-8 -*-
"""WL-238 "What If You Weighed Yourself at Earth's Center?" — Feb 5 2027, B slot. Neon kit episode.

Spine: hook (ride to the exact center) -> fact (a scale reads zero; you weigh nothing) -> why (gravity only
pulls toward mass, and the whole planet now surrounds you) -> every pull is matched by an equal pull opposite
-> they cancel (Newton's shell theorem) -> value (the center is the one place a whole planet's gravity cancels
itself out). Follow + UP NEXT. Named physics: Newton's shell theorem.
"""
SPEC = {
    "id": "WL-238", "slug": "earth-center",
    "title": "What If You Weighed Yourself at Earth's Center?",
    "lines": [
        "Ride an elevator down to the exact center of the Earth.",
        "Step on a scale. It reads zero. You weigh nothing at all.",
        "Gravity only pulls you toward mass, and now the whole planet surrounds you.",
        "Every pull is matched by an equal pull the opposite way.",
        "They cancel. By Newton's shell theorem, the mass around you adds up to nothing.",
        "So the center is the one place a whole planet's gravity cancels itself out.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.34, 0.34],
    "speed": 1.00,
    "sources": [
        "Newton's shell theorem: a uniform spherical shell exerts no net gravitational force on a body inside it",
        "At the geometric centre, mass is symmetric in every direction, so the net gravitational force is exactly zero (independent of the density profile)",
        "Halliday, Resnick & Walker, Fundamentals of Physics - gravitation inside a spherical mass distribution",
    ],
    "next_tease": "A LAKE THAT TURNS ANIMALS TO STONE?",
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
T_CENTER = CW("center", S[0], S[0] + 1.6)
T_ZERO = CW("zero", S[1], S[1] + 1.1)
T_MASS = CW("mass", S[2], S[2] + 0.4)
T_SURR = CW("surrounds", S[2], S[2] + 1.9)
T_OPP = CW("opposite", S[3], S[3] + 1.0)
T_CANCEL = CW("cancel", S[4], S[4] + 0.3)
T_SHELL = CW("theorem", S[4], S[4] + 1.3)   # whisper writes "shell" as "shelf"; key off the next clean word
T_SELF = CW("cancels", S[5], S[5] + 1.5)

EARTH = (70, 150, 210)
CORE = (255, 150, 70)


# ------------------------------------------------------------------ local props
def earth_cross(c, cx, cy, R, t, a=1.0, core=True):
    """Earth cross-section: mantle circle + glowing core + center of mass dot"""
    glow_blob(c, cx, cy, R * 1.15, EARTH, 0.10 * a)
    stroke(c, circle(cx, cy, R), EARTH, 7, a, 0.85)
    stroke(c, circle(cx, cy, R * 0.72), EARTH, 3, a, 0.4, dash=[14, 12])      # mantle band
    if core:
        cc = skia.Path(); cc.addCircle(cx, cy, R * 0.38)
        fill(c, cc, (60, 30, 20), 0.55 * a); stroke(c, cc, CORE, 5, a, 0.7)
    c.drawCircle(cx, cy, 10, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))  # center of mass


def varrow(c, px, py, ux, uy, length, color, a, w=6, head=16):
    """directional arrow from (px,py) along unit (ux,uy)"""
    x1, y1 = px + ux * length, py + uy * length
    stroke(c, line((px, py), (x1, y1)), color, w, a, 0.9)
    p = poly((x1, y1), (x1 - ux * head - uy * head * 0.6, y1 - uy * head + ux * head * 0.6),
             (x1 - ux * head + uy * head * 0.6, y1 - uy * head - ux * head * 0.6))
    stroke(c, p, color, w, a, 0.9)


def scale_box(c, x, y, reading, a, k=1.0):
    """a bathroom scale with a digital readout, k = draw-on"""
    plat = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 95, y, 190, 36), 10, 10)
    p = skia.Path(); p.addRRect(plat); fill(c, p, (26, 30, 56), 0.9 * a); stroke(c, p, WHITE, 5, a, 0.8)
    win = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 56, y - 2, 112, 30), 6, 6)
    q = skia.Path(); q.addRRect(win); fill(c, q, (6, 8, 18), 0.9 * a)
    text(c, reading, x, y + 13, 40, GOLD if reading != "0" else CYAN, seg(k, 0.3, 1.0), wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_dig(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 1020, 440
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), cx, cy, punch(t, 0.02, 10, 0.4) + punch(t, T_ZERO, 14, 0.35), t):
        earth_cross(c, cx, cy, R, t)
        # a shaft from the surface (top) down to the centre
        stroke(c, line((cx, cy - R), (cx, cy)), DIM, 4, 0.6, 0.5, dash=[10, 10])
        prog = seg(t, S[0] + 0.3, T_CENTER)                   # the rider descends to the centre
        ry = (cy - R + 60) * (1 - prog) + cy * prog
        if t < T_ZERO:
            N.character(c, cx, ry, 0.78, t, 1.0, look=0.1)
        else:                                                 # at the centre, on a scale
            scale_box(c, cx, cy + 40, "0", 1.0, seg(t, T_ZERO, T_ZERO + 0.4))
            N.character(c, cx, cy - 4, 0.82, t, 1.0)
            ring(c, cx, cy, t, T_ZERO, 150, CYAN, 0.6)
    cap(c, "DOWN TO THE EXACT CENTER", t, S[0] + 0.1, T_ZERO - 0.1, 300, 84, EARTH)
    cap(c, "THE SCALE READS ZERO", t, T_ZERO, S[2] - 0.08, 300, 92, CYAN)


def sc_why(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    with cam(c, 1.0 + 0.04 * seg(t, S[2], S[4]), cx, cy, punch(t, T_SURR, 12, 0.3) + punch(t, T_OPP, 14, 0.3), t):
        glow_blob(c, cx, cy, 360, EARTH, 0.08)
        stroke(c, circle(cx, cy, 300), EARTH, 4, seg(t, T_MASS, T_MASS + 0.5), 0.35, dash=[16, 14])  # the surrounding mass
        N.character(c, cx, cy + 10, 0.9, t, 1.0)
        # eight arrows pulling OUTWARD toward the surrounding mass (gravity toward mass on every side)
        ak = seg(t, T_MASS, T_SURR + 0.3)
        if ak > 0:
            for i in range(8):
                ang = i * math.pi / 4 - math.pi / 2
                ux, uy = math.cos(ang), math.sin(ang)
                lit = (i % 4 == 0)                            # the vertical/horizontal pairs read cleanest
                varrow(c, cx + ux * 70, cy + uy * 70, ux, uy, 150 * ak, EARTH, min(1.0, ak), 6)
        if t >= T_OPP:                                        # highlight one opposing pair cancelling
            ok = seg(t, T_OPP, T_OPP + 0.5)
            varrow(c, cx, cy - 80, 0, -1, 170 * ok, CYAN, ok, 8)
            varrow(c, cx, cy + 80, 0, 1, 170 * ok, CYAN, ok, 8)
            N.xmark(c, cx + 300, cy, 46, back(ok), 1 - seg(t, S[4] - 0.2, S[4]), 10)
    cap(c, "MASS SURROUNDS YOU ON EVERY SIDE", t, S[2], T_OPP - 0.1, 300, 70, EARTH)
    cap(c, "EVERY PULL HAS ITS EQUAL OPPOSITE", t, T_OPP, S[4] - 0.08, 300, 66, CYAN)


def sc_shell(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 1010, 400
    with cam(c, 1.0 + 0.03 * seg(t, S[4], S[5]), cx, cy, punch(t, T_CANCEL, 14, 0.3), t):
        stroke(c, circle(cx, cy, R), EARTH, 7, 1.0, 0.7)
        stroke(c, circle(cx, cy, R * 0.9), EARTH, 20, 0.5 * seg(t, T_SHELL, T_SHELL + 0.5), 0.3)  # the SHELL
        N.character(c, cx, cy + 6, 0.8, t, 1.0)
        # many short arrows from the shell toward you, summing to nothing
        sk = seg(t, T_CANCEL, T_CANCEL + 0.6)
        if sk > 0:
            for i in range(14):
                ang = i * 2 * math.pi / 14
                ux, uy = math.cos(ang), math.sin(ang)
                varrow(c, cx + ux * R * 0.86, cy + uy * R * 0.86, -ux, -uy, 90 * sk, EARTH, 0.7 * sk, 4)
        if t >= T_SHELL:
            nk = seg(t, T_SHELL + 0.1, T_SHELL + 0.5)
            scale_box(c, cx, cy + 90, "0", 1.0, nk)
    text(c, "NEWTON'S SHELL THEOREM", W / 2, 470, 60, GOLD,
         seg(t, T_SHELL, T_SHELL + 0.4) * (1 - seg(t, S[5] - 0.15, S[5])), wt_="ExtraBold")
    cap(c, "THEY ALL CANCEL TO NOTHING", t, S[4], T_SHELL - 0.1, 300, 80, EARTH)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 980, punch(t, T_SELF, 14, 0.3), t):
        # left: at the SURFACE, pulled one way -> weight; right: at the CENTER, pulled every way -> zero
        lx, rx, y = 320, 760, 1040
        stroke(c, circle(lx, y, 150), EARTH, 6, 1.0, 0.7)
        N.character(c, lx, y - 150, 0.6, t, 1.0)             # standing on the surface
        varrow(c, lx, y - 150, 0, 1, 120, RED, 1.0, 7)       # one big pull down = weight
        text(c, "SURFACE", lx, y + 210, 44, RED, 1.0, wt_="ExtraBold")
        text(c, "FULL WEIGHT", lx, y + 262, 36, DIM, 1.0, wt_="ExtraBold")
        earth_cross(c, rx, y, 150, t, 1.0)
        N.character(c, rx, y - 4, 0.56, t, 1.0)
        for i in range(8):                                   # pulled every way = zero
            ang = i * math.pi / 4
            varrow(c, rx + math.cos(ang) * 46, y + math.sin(ang) * 46, math.cos(ang), math.sin(ang), 70, CYAN, 0.8, 4)
        text(c, "CENTER", rx, y + 210, 44, CYAN, 1.0, wt_="ExtraBold")
        text(c, "ZERO", rx, y + 262, 36, DIM, 1.0, wt_="ExtraBold")
    cap(c, "GRAVITY NEEDS A DIRECTION", t, S[5], T_SELF - 0.1, 300, 84, EARTH)
    cap(c, "AT THE CENTER, THERE IS NONE", t, T_SELF, T_NEXT - 0.1 if TEASE else END, 300, 80, CYAN)


SCENES = [(0.0, sc_dig), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_shell), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ZERO, "ding"), (S[2] - 0.04, "cut"), (T_OPP, "drop"), (S[4] - 0.04, "cut"),
         (T_CANCEL, "no"), (S[5] - 0.04, "cut"), (T_SELF, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Am"), (S[2], S[4], "F"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=None, hush=(T_ZERO - 0.15, T_ZERO + 0.4),
    sheet=[0.0, T_CENTER + 0.3, T_ZERO + 0.5, S[2] + 0.3, T_SURR + 0.3, T_OPP + 0.4, S[4] + 0.3,
           T_SHELL + 0.4, T_SELF + 0.3])
