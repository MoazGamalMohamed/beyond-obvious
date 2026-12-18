# -*- coding: utf-8 -*-
"""WL-243 "How We Weighed the Entire Earth" — Feb 8 2027, A slot. Neon kit episode.

Spine: hook (in 1798 one man weighed the whole Earth in a shed) -> fact (no rockets: just two small lead balls on
a beam) -> big lead weights tugged them with a gravity so faint it barely twisted the wire -> from that twist he
measured how strongly any two masses pull -> scale it to the planet and out comes Earth's mass, 6 x 10^24 kg ->
value (he never left his shed, yet he weighed a world). Follow + UP NEXT. Cavendish (1798), the torsion balance.
"""
SPEC = {
    "id": "WL-243", "slug": "weigh-earth",
    "title": "How We Weighed the Entire Earth",
    "lines": [
        "In 1798, one man weighed the entire Earth from a garden shed.",
        "No rockets, no satellites. Just two small lead balls on a beam.",
        "Bigger lead weights tugged them with a gravity so faint it barely twisted a wire.",
        "From that tiny twist, he measured how strongly any two masses pull.",
        "Scale it up to the planet, and out comes Earth's mass: six with twenty-four zeros, kilograms.",
        "He never left his shed, yet he weighed a world.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Henry Cavendish (1798): torsion balance measured the tiny force between lead masses -> Earth's density/mass",
        "Earth's mass ~5.97 x 10^24 kg (~6 x 10^24 kg); the experiment effectively yields the gravitational constant G",
        "A torsion fibre twists by a minute angle under a femto-scale force; the angle calibrates the force",
    ],
    "next_tease": "UNSPOOL ALL YOUR DNA?",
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
T_WEIGH = CW("weighed", S[0], S[0] + 1.3)
T_BALLS = CW("balls", S[1], S[1] + 1.6)
T_TUG = CW("tugged", S[2], S[2] + 0.5)
T_TWIST = CW("twisted", S[2], S[2] + 2.1)
T_TINY = CW("tiny", S[3], S[3] + 0.4)
T_PULL = CW("pull", S[3], S[3] + 1.8)
T_SCALE = CW("Scale", S[4], S[4] + 0.3)
T_MASS = CW("mass", S[4], S[4] + 1.7)
T_SHED = CW("shed", S[5], S[5] + 0.7)
T_WORLD = CW("world", S[5], S[5] + 1.4)

LEAD = (170, 178, 196)
WIRE = (200, 210, 230)


# ------------------------------------------------------------------ local props
def shed(c, x, y, w, h, a=1.0):
    """a simple shed outline (walls + pitched roof)"""
    walls = skia.Path(); walls.addRect(skia.Rect.MakeLTRB(x - w / 2, y - h, x + w / 2, y))
    stroke(c, walls, DIM, 5, a, 0.6)
    roof = poly((x - w / 2 - 20, y - h), (x, y - h - 90), (x + w / 2 + 20, y - h), close=False)
    stroke(c, roof, DIM, 5, a, 0.6)


def torsion(c, cx, cy, s, t, a=1.0, twist=0.0, bigballs=0.0):
    """a torsion balance: a wire down to a horizontal beam with two small lead balls; two big balls nearby.
    twist in radians rotates the beam."""
    stroke(c, line((cx, cy - 220 * s), (cx, cy)), WIRE, 3, a, 0.7)   # suspension fibre
    c.save(); c.translate(cx, cy); c.rotate(math.degrees(twist))
    stroke(c, line((-150 * s, 0), (150 * s, 0)), WHITE, 5, a, 0.85)  # beam
    for sgn in (-1, 1):                                              # small lead balls
        bp = skia.Path(); bp.addCircle(sgn * 150 * s, 0, 22 * s); fill(c, bp, (70, 76, 92), 0.9 * a); stroke(c, bp, LEAD, 4 * s, a, 0.8)
    c.restore()
    if bigballs > 0:                                                 # big attracting masses, offset to drive the twist
        for sgn in (-1, 1):
            BX = sgn * 230 * s; BY = -sgn * 70 * s
            bp = skia.Path(); bp.addCircle(cx + BX, cy + BY, 46 * s); fill(c, bp, (54, 60, 78), bigballs * a); stroke(c, bp, LEAD, 5 * s, bigballs * a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_WEIGH, 14, 0.35), t):
        shed(c, W / 2, 1360, 560, 420, 1.0)
        torsion(c, W / 2, 1120, 1.0, t, 1.0, twist=0.0, bigballs=0.0)
        if t >= T_WEIGH:
            globe_small(c, W / 2 + 330, 760, 90, t, seg(t, T_WEIGH, T_WEIGH + 0.4))
        text(c, "1798", W / 2, 640, 70, GOLD, seg(t, 0.3, 0.7) * (1 - seg(t, T_WEIGH, T_WEIGH + 0.3)), wt_="Black")
    cap(c, "HE WEIGHED THE ENTIRE EARTH", t, S[0] + 0.1, T_WEIGH - 0.1, 300, 74, GOLD)
    cap(c, "FROM A GARDEN SHED", t, T_WEIGH, S[1] - 0.08, 300, 84, WHITE)


def globe_small(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 40, 70), 0.9 * a); stroke(c, gl, (70, 150, 210), 5, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    land = skia.Path(); land.addOval(skia.Rect.MakeLTRB(x - r * 0.6, y - r * 0.4, x - r * 0.0, y + r * 0.2)); fill(c, land, (60, 150, 110), 0.6 * a)
    c.restore()


def sc_balance(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.1 + 0.05 * seg(t, S[1], S[3]), W / 2, 1040, punch(t, T_TUG, 12, 0.3), t):
        tw = -0.14 * seg(t, T_TUG, T_TWIST + 0.4)                   # the beam twists toward the big masses
        torsion(c, W / 2, 1060, 1.3, t, 1.0, twist=tw, bigballs=seg(t, T_TUG - 0.3, T_TUG + 0.4))
        text(c, "TORSION BALANCE", W / 2, 680, 54, LEAD, seg(t, S[1] + 0.2, S[1] + 0.6) * (1 - seg(t, T_TWIST, T_TWIST + 0.4)), wt_="ExtraBold")
        if t >= T_TWIST:
            text(c, "A HAIR'S TWIST", W / 2, 680, 54, GOLD, seg(t, T_TWIST, T_TWIST + 0.4), wt_="Black")
    cap(c, "TWO SMALL BALLS ON A BEAM", t, S[1], T_TUG - 0.1, 300, 80, WHITE)
    cap(c, "GRAVITY BARELY TWISTS THE WIRE", t, T_TUG, S[3] - 0.08, 300, 72, LEAD)


def sc_measure(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_PULL, 12, 0.3) + punch(t, T_MASS, 16, 0.4), t):
        # two masses tugging -> a force -> scale to Earth
        for sgn in (-1, 1):
            bp = skia.Path(); bp.addCircle(W / 2 + sgn * 170, 860, 40); fill(c, bp, (54, 60, 78), 0.9); stroke(c, bp, LEAD, 5, 1.0, 0.8)
        pk = seg(t, T_TINY, T_PULL + 0.3)
        if pk > 0:
            for sgn in (-1, 1):
                dim_dir(c, W / 2 + sgn * 130, 860, -sgn, 0, 70 * pk, GOLD, pk)
            text(c, "HOW HARD MASSES PULL", W / 2, 680, 48, GOLD, seg(t, T_PULL, T_PULL + 0.4) * (1 - seg(t, S[4], S[4] + 0.3)), wt_="ExtraBold")
        if t >= T_SCALE:
            globe_small(c, W / 2, 1140, 180, t, seg(t, T_SCALE, T_SCALE + 0.4))
        if t >= T_MASS:
            box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 300, 1420, 600, 112), 20, 20)
            p = skia.Path(); p.addRRect(box); fill(c, p, (16, 20, 38), 0.92); stroke(c, p, GOLD, 5, seg(t, T_MASS, T_MASS + 0.4), 0.85)
            text(c, "EARTH = 6 × 10²⁴ kg", W / 2, 1478, 56, GOLD, seg(t, T_MASS, T_MASS + 0.4), wt_="Black")
    cap(c, "FROM A TINY TWIST, A UNIVERSAL PULL", t, S[3], T_MASS - 0.1, 300, 62, LEAD)
    cap(c, "SCALE IT UP TO THE WHOLE PLANET", t, T_MASS, S[5] - 0.08, 300, 66, GOLD)


def dim_dir(c, px, py, ux, uy, length, color, a, w=6, head=14):
    x1, y1 = px + ux * length, py + uy * length
    stroke(c, line((px, py), (x1, y1)), color, w, a, 0.9)
    p = poly((x1, y1), (x1 - ux * head - uy * head * 0.6, y1 - uy * head + ux * head * 0.6),
             (x1 - ux * head + uy * head * 0.6, y1 - uy * head - ux * head * 0.6))
    stroke(c, p, color, w, a, 0.9)


def sc_value(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.03 * seg(t, S[5], END), W / 2, 1040, punch(t, T_WORLD, 14, 0.3), t):
        shed(c, 360, 1280, 360, 300, 1.0)
        N.character(c, 360, 1280, 0.7, t, 1.0)
        globe_small(c, 820, 1060, 200, t, 1.0)
        if seg(t, T_WORLD, T_WORLD + 0.3) > 0:
            dim_dir(c, 560, 1180, 1, -0.3, 160, GOLD, seg(t, T_WORLD, T_WORLD + 0.4))
    cap(c, "HE NEVER LEFT HIS SHED...", t, S[5], T_WORLD - 0.1, 300, 80, WHITE)
    cap(c, "...YET HE WEIGHED A WORLD", t, T_WORLD, T_NEXT - 0.1 if TEASE else END, 300, 82, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_balance), (S[3] - 0.04, sc_measure), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_WEIGH, "ding"), (S[1] - 0.04, "cut"), (T_TUG, "whoosh"), (T_TWIST, "ding"),
         (S[3] - 0.04, "cut"), (T_MASS, "land"), (S[5] - 0.04, "cut"), (T_WORLD, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[3], "Am"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_TINY, T_MASS), hush=(T_MASS - 0.1, T_MASS + 0.4),
    sheet=[0.0, T_WEIGH + 0.4, S[1] + 0.3, T_TUG + 0.4, T_TWIST + 0.4, S[3] + 0.3, T_PULL + 0.4,
           T_MASS + 0.4, T_WORLD + 0.4])
