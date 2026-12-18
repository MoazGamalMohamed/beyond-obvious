# -*- coding: utf-8 -*-
"""WL-257 "Why Do Hurricanes Spin Opposite Ways North and South?" — Feb 15 2027, A slot. Neon kit episode.

Spine: hook (hurricanes spin counter-clockwise up north, clockwise down south) -> fact (and none can form
right on the equator) -> the spinning Earth nudges moving air sideways, the Coriolis effect -> up north it
bends right, down south it bends left, setting each spin -> at the equator the nudge drops to zero, so no
storm can wind up -> value (the same force, two mirror-image storms, a calm line between). Follow + UP NEXT.
Named: Coriolis effect. (Deliberately NOT the sink/toilet 'drain' myth -- Coriolis is negligible at that
scale; it only organises large, long-lived systems like cyclones.)
"""
SPEC = {
    "id": "WL-257", "slug": "hurricane-spin",
    "title": "Why Do Hurricanes Spin Opposite Ways North and South?",
    "lines": [
        "North of the equator, hurricanes spin counter-clockwise. South of it, clockwise.",
        "And none of them can form right on the equator itself.",
        "The spinning Earth nudges any moving air sideways. That's the Coriolis effect.",
        "Up north the wind bends right; down south it bends left, setting each spin.",
        "On the equator that nudge drops to zero, so no storm can wind up.",
        "One force, two mirror-image storms, and a dead-calm line between.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.28, 0.30, 0.28, 0.28, 0.28, 0.30],
    "speed": 1.04,
    "sources": [
        "Coriolis effect: Earth's rotation deflects moving air (right in the N hemisphere, left in the S)",
        "=> cyclones rotate counter-clockwise (N) / clockwise (S) around a low-pressure centre",
        "Coriolis parameter f = 2*Omega*sin(lat) -> zero at the equator, so cyclones don't form there (~5 deg band)",
        "NOT the sink/toilet 'drain direction' myth: Coriolis is negligible at small scales; only large systems",
    ],
    "next_tease": "COULD YOU HEAR THE SUN?",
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
T_CCW = CW("spin", S[0], S[0] + 1.2)     # whisper merges "counter-clockwise"; key off "spin"
T_CW = CW("south", S[0], S[0] + 2.4)      # SH swirl at "South of it, clockwise"
T_NONE = CW("none", S[1], S[1] + 0.5)
T_EQ = CW("equator", S[1], S[1] + 1.4)
T_NUDGE = CW("nudges", S[2], S[2] + 0.8)
T_COR = CW("Coriolis", S[2], S[2] + 2.3)
T_RIGHT = CW("right", S[3], S[3] + 0.6)
T_LEFT = CW("left", S[3], S[3] + 1.5)
T_ZERO = CW("zero", S[4], S[4] + 1.3)
T_MIRROR = CW("mirror", S[5], S[5] + 0.9)

STORMC = (120, 190, 235)
EQC = (255, 220, 140)


def globe(c, x, y, r, t, a=1.0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 44, 80), 0.95 * a); stroke(c, gl, (70, 150, 210), 4, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    for la in (-0.6, 0.6):                                                       # faint parallels
        yy = y + math.sin(la) * r
        stroke(c, line((x - r, yy), (x + r, yy)), (70, 150, 210), 1.5, 0.4 * a, 0.4)
    c.restore()


def swirl(c, x, y, r, t, ccw=True, a=1.0, color=STORMC, spin=0.0):
    d = 1 if ccw else -1
    p = skia.Path()
    for i in range(70):
        f = i / 69.0
        ang = spin * d + d * f * 7.0
        rr = r * (0.12 + 0.88 * f)
        px, py = x + math.cos(ang) * rr, y + math.sin(ang) * rr
        (p.moveTo if i == 0 else p.lineTo)(px, py)
    stroke(c, p, color, 6, a, 0.9)
    # arrowhead at the outer end
    f = 1.0; ang = spin * d + d * f * 7.0; rr = r
    ex, ey = x + math.cos(ang) * rr, y + math.sin(ang) * rr
    tang = ang + d * math.pi / 2
    for da in (2.3, -2.3):
        stroke(c, line((ex, ey), (ex + math.cos(tang + da) * 22, ey + math.sin(tang + da) * 22)), color, 6, a, 0.9)
    c.drawCircle(x, y, 7, skia.Paint(AntiAlias=True, Color=col(color, a)))        # eye


def deflect(c, x0, y0, dirx, bend, t, a=1.0, color=STORMC, label=None):
    """An air parcel moving up that bends right(+1) or left(-1)."""
    p = skia.Path(); p.moveTo(x0, y0)
    for i in range(30):
        f = i / 29.0
        px = x0 + bend * dirx * 180 * f * f
        py = y0 - 300 * f
        p.lineTo(px, py)
    stroke(c, p, color, 6, a, 0.85)
    ex, ey = x0 + bend * dirx * 180, y0 - 300
    stroke(c, poly((ex, ey), (ex - dirx * 20, ey + 24), (ex + dirx * 6, ey + 28), close=False), color, 6, a, 0.85)
    if label:
        text(c, label, x0, y0 + 50, 34, color, a, wt_="ExtraBold")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, T_CW, 12, 0.3), t):
        globe(c, W / 2, 980, 300, t, 1.0)
        stroke(c, line((W / 2 - 300, 980), (W / 2 + 300, 980)), EQC, 3, 0.7, 0.6)   # equator
        if t >= T_CCW:
            swirl(c, W / 2, 800, 110, t, ccw=True, a=seg(t, T_CCW, T_CCW + 0.4), spin=t * 1.5)
            text(c, "CCW", W / 2 + 210, 790, 34, STORMC, seg(t, T_CCW, T_CCW + 0.4), wt_="ExtraBold")
        if t >= T_CW:
            swirl(c, W / 2, 1160, 110, t, ccw=False, a=seg(t, T_CW, T_CW + 0.4), spin=t * 1.5)
            text(c, "CW", W / 2 + 210, 1170, 34, STORMC, seg(t, T_CW, T_CW + 0.4), wt_="ExtraBold")
    cap(c, "NORTH SPINS ONE WAY...", t, S[0] + 0.1, T_CW - 0.1, 300, 80, WHITE)
    cap(c, "...SOUTH THE OTHER", t, T_CW, S[1] - 0.08, 300, 92, STORMC)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_EQ, 14, 0.35), t):
        globe(c, W / 2, 980, 300, t, 1.0)
        swirl(c, W / 2, 800, 90, t, ccw=True, a=1.0, spin=t * 1.5)
        swirl(c, W / 2, 1160, 90, t, ccw=False, a=1.0, spin=t * 1.5)
        stroke(c, line((W / 2 - 320, 980), (W / 2 + 320, 980)), EQC, 6, 1.0, 0.9)   # equator highlighted
        text(c, "EQUATOR", W / 2 + 330, 980, 34, EQC, seg(t, S[1], S[1] + 0.4), wt_="ExtraBold")
        if t >= T_EQ:
            text(c, "NO STORMS HERE", W / 2, 1420, 48, EQC, seg(t, T_EQ, T_EQ + 0.4), wt_="Black")
    cap(c, "NONE FORM ON THE EQUATOR", t, S[1], S[2] - 0.08, 300, 74, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_COR, 14, 0.35), t):
        stroke(c, line((150, 980), (W - 150, 980)), EQC, 4, 0.8, 0.6)
        text(c, "N", 120, 640, 40, DIM, 1.0, wt_="Black"); text(c, "S", 120, 1340, 40, DIM, 1.0, wt_="Black")
        if t >= T_RIGHT:
            deflect(c, 360, 900, +1, seg(t, T_RIGHT, T_RIGHT + 0.5), t, 1.0, STORMC, "BENDS RIGHT")
        if t >= T_LEFT:
            deflect(c, 760, 1060, -1, seg(t, T_LEFT, T_LEFT + 0.5), t, 1.0, (235, 160, 120), "BENDS LEFT")
        if t >= T_COR:
            text(c, "CORIOLIS EFFECT", W / 2, 700, 48, WHITE, seg(t, T_COR, T_COR + 0.4), wt_="Black")
    cap(c, "THE SPINNING EARTH BENDS THE WIND", t, S[2], T_COR - 0.1, 300, 56, STORMC)
    cap(c, "RIGHT UP NORTH, LEFT DOWN SOUTH", t, T_COR, S[4] - 0.08, 300, 58, STORMC)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[4], END), W / 2, 980, punch(t, T_ZERO, 12, 0.3) + punch(t, T_MIRROR, 12, 0.3), t):
        globe(c, W / 2, 980, 300, t, 1.0)
        swirl(c, W / 2, 800, 100, t, ccw=True, a=1.0, spin=t * 1.5)
        swirl(c, W / 2, 1160, 100, t, ccw=False, a=1.0, spin=t * 1.5)
        stroke(c, line((W / 2 - 320, 980), (W / 2 + 320, 980)), EQC, 6, 1.0, 0.9)
        if t >= T_ZERO and t < S[5]:
            text(c, "ZERO SPIN", W / 2, 1050, 38, EQC, seg(t, T_ZERO, T_ZERO + 0.4), wt_="Black")
        if t >= T_MIRROR:
            text(c, "TWO MIRROR STORMS", W / 2, 640, 48, STORMC, seg(t, T_MIRROR, T_MIRROR + 0.4), wt_="Black")
    cap(c, "A CALM LINE BETWEEN...", t, S[4], T_MIRROR - 0.1, 300, 78, WHITE)
    cap(c, "...TWO MIRROR STORMS", t, T_MIRROR, T_NEXT - 0.1 if TEASE else END, 300, 82, STORMC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_CCW, "whoosh"), (T_CW, "whoosh"), (S[1] - 0.04, "cut"), (T_EQ, "ding"),
         (S[2] - 0.04, "cut"), (T_COR, "land"), (S[4] - 0.04, "cut"), (T_MIRROR, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "Dm"), (S[4], END + 1, "G")],
    riser=(T_EQ - 0.3, T_EQ + 0.3), hush=(T_COR - 0.1, T_COR + 0.4),
    sheet=[0.0, T_CCW + 0.4, T_CW + 0.4, S[1] + 0.3, T_EQ + 0.4, S[2] + 0.3,
           T_RIGHT + 0.5, T_COR + 0.4, S[4] + 0.3, T_MIRROR + 0.4])
