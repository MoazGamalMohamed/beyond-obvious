# -*- coding: utf-8 -*-
"""WL-234 "What If the Earth Were a Cube?" — Feb 3 2027, B slot. Neon kit episode.

Spine: hook (Earth as a cube) -> why it matters (gravity pulls to the center of mass, and the face centers
sit closest) -> result (water drains to the faces into round seas; edges and corners tower up into airless
space) -> value (walk toward a corner and you climb the tallest mountain there could be; same gravity, new
shape). Follow nudge + UP NEXT handled by the kit.
"""
SPEC = {
    "id": "WL-234", "slug": "cube-earth",
    "title": "What If the Earth Were a Cube?",
    "lines": [
        "What if the Earth were a giant cube, not a ball?",
        "Gravity always pulls toward the center. On a cube, the face centers sit closest.",
        "So the water would drain to the middle of each face, into six round seas.",
        "The edges and corners would tower tens of kilometers up, into airless space.",
        "Walk toward a corner and you'd be climbing the tallest mountain there could be.",
        "Same gravity, same planet. Just a shape that pools the oceans into six.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Gravity points to the center of mass; on a cube the face centers are the closest surface points, corners the farthest (corner ~1.7x the face-center distance)",
        "Water settles to the lowest gravitational potential -> pools over the six face centers; edges/corners stand far above any sea level",
        "Corner-to-face height difference would far exceed the atmosphere's scale height -> corners reach near-vacuum (popular-physics analyses)",
    ],
    "next_tease": "WHY IS THERE A HEXAGON ON SATURN?",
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
T_CUBE = CW("cube", 0.0, S[0] + 0.5)
T_BALL = CW("ball", S[0], S[0] + 1.6)
T_CENTER = CW("center", S[1], S[1] + 0.6)
T_CLOSE = CW("closest", S[1], S[1] + 2.0)
T_DRAIN = CW("drain", S[2], S[2] + 0.6)
T_SEAS = CW("seas", S[2], S[2] + 2.2)
T_CORNER1 = CW("corners", S[3], S[3] + 0.6)
T_SPACE = CW("space", S[3], S[3] + 2.0)
T_WALK = CW("walk", S[4], S[4] + 0.1)
T_CLIMB = CW("climbing", S[4], S[4] + 1.4)
T_SHAPE = CW("shape", S[5], S[5] + 1.6)

EARTH = (70, 150, 210)
LANDG = (90, 180, 120)
SEA = CYAN


# ------------------------------------------------------------------ local props
def cube_earth(c, x, y, a, t, al=1.0):
    """a cube-Earth: the kit cube in ocean blue + a couple of green landmasses on the front face"""
    cube(c, x - a / 2, y + a / 2, a, t, al, solid=1.0, color=EARTH, w=8)
    c.save(); cl = poly((x - a / 2, y + a / 2), (x + a / 2, y + a / 2), (x + a / 2, y - a / 2), (x - a / 2, y - a / 2))
    c.clipPath(cl, doAntiAlias=True)
    for lx, ly, lr in ((-0.18, 0.1, 0.26), (0.2, -0.22, 0.17), (0.05, 0.3, 0.12)):
        blob = skia.Path(); blob.addOval(skia.Rect.MakeLTRB(x + (lx - lr) * a, y + (ly - lr) * a, x + (lx + lr) * a, y + (ly + lr) * a))
        fill(c, blob, LANDG, 0.8 * al)
    c.restore()


def cross(c, cx, cy, h, t, a=1.0, water=0.0, sea=0.0, arrows=0.0):
    """2D cube cross-section: square + center of mass; a 'sea level' circle; water pooled where surface < sea level"""
    R = h * 1.2                                              # between face (h) and corner (h*sqrt2) so corners stay dry
    if water > 0:
        c.save(); clip = skia.Path(); clip.addRect(skia.Rect.MakeLTRB(cx - h, cy - h, cx + h, cy + h)); c.clipPath(clip, doAntiAlias=True)
        wc = skia.Path(); wc.addCircle(cx, cy, R * (0.6 + 0.4 * water)); fill(c, wc, SEA, 0.5 * a)
        c.restore()
    if sea > 0:
        stroke(c, circle(cx, cy, R), SEA, 4, a * sea, 0.7, dash=[16, 12])
    stroke(c, poly((cx - h, cy - h), (cx + h, cy - h), (cx + h, cy + h), (cx - h, cy + h)), WHITE, 6, a, 0.85)
    c.drawCircle(cx, cy, 9, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))
    if arrows > 0:                                            # surface points pulled toward the center of mass
        pts = [(cx, cy - h, "face"), (cx + h, cy - h, "corner"), (cx + h, cy, "face"), (cx + h, cy + h, "corner"),
               (cx, cy + h, "face"), (cx - h, cy + h, "corner"), (cx - h, cy, "face"), (cx - h, cy - h, "corner")]
        for px, py, kind in pts:
            dx, dy = cx - px, cy - py; L = math.hypot(dx, dy); ux, uy = dx / L, dy / L
            seglen = 60 * arrows
            x1, y1 = px + ux * seglen, py + uy * seglen
            col_ = GOLD if kind == "face" else RED
            stroke(c, line((px, py), (x1, y1)), col_, 6, a, 0.9)
            ah = 14
            p = poly((x1, y1), (x1 - ux * ah - uy * ah * 0.6, y1 - uy * ah + ux * ah * 0.6),
                     (x1 - ux * ah + uy * ah * 0.6, y1 - uy * ah - ux * ah * 0.6))
            stroke(c, p, col_, 6, a, 0.9)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.04 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_CUBE, 14, 0.35), t):
        cube_earth(c, W / 2, 940, 420, t)
        if t < T_BALL - 0.3:
            qmark(c, W / 2 + 320, 640, 100, t, seg(t, T_CUBE + 0.2, T_CUBE + 0.6), GOLD)
    cap(c, "EARTH... AS A CUBE?", t, S[0] + 0.1, T_BALL - 0.1, 300, 100, EARTH)
    cap(c, "WHAT WOULD CHANGE?", t, T_BALL, S[1] - 0.08, 300, 100, GOLD)


def sc_gravity(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[1], S[2]), W / 2, 980, punch(t, T_CLOSE, 14, 0.3), t):
        cross(c, W / 2, 940, 300, t, 1.0, arrows=eout(seg(t, S[1] + 0.3, T_CLOSE + 0.2)))
        if seg(t, T_CLOSE, T_CLOSE + 0.4) > 0:
            text(c, "FACE = CLOSEST", W / 2, 560, 54, GOLD, seg(t, T_CLOSE, T_CLOSE + 0.4), wt_="ExtraBold")
            text(c, "CORNER = FARTHEST", W / 2, 1380, 50, RED, seg(t, T_CLOSE + 0.1, T_CLOSE + 0.5), wt_="ExtraBold")
    cap(c, "GRAVITY PULLS TO THE CENTER", t, S[1], T_CLOSE - 0.1, 300, 78)


def sc_seas(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[2], S[4]), W / 2, 980, punch(t, T_SEAS, 14, 0.3) + punch(t, T_SPACE, 12, 0.3), t):
        cross(c, W / 2, 940, 300, t, 1.0, water=seg(t, T_DRAIN, T_SEAS + 0.3), sea=seg(t, T_DRAIN, T_DRAIN + 0.5))
        sk = seg(t, T_SEAS, T_SEAS + 0.4)
        if sk > 0:
            for mx, my in ((W / 2, 1255), (W / 2 - 290, 940), (W / 2 + 290, 940)):
                text(c, "SEA", mx, my, 40, SEA, sk, wt_="ExtraBold")
        ck = seg(t, T_CORNER1, T_CORNER1 + 0.4)
        if ck > 0:
            for cxp, cyp in ((W / 2 - 300, 640), (W / 2 + 300, 640)):
                text(c, "SPACE", cxp, cyp, 42, WHITE, ck, wt_="ExtraBold")
                sparks(c, cxp, cyp + 20, t, T_CORNER1, 8, WHITE, 180, int(cxp), 0.6)
    cap(c, "OCEANS POOL AT THE FACES", t, S[2], T_SPACE - 0.1, 300, 80, SEA)
    cap(c, "CORNERS RISE INTO SPACE", t, T_SPACE, S[4] - 0.08, 300, 84)


def sc_value(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.05 * seg(t, S[4], END), W / 2, 980, punch(t, T_CLIMB, 14, 0.3) + punch(t, T_SHAPE, 12, 0.3), t):
        # a towering corner mountain, a tiny climber, atmosphere line, stars above
        peak = poly((300, 1360), (W / 2, 420), (W - 300, 1360))
        fill(c, peak, (40, 60, 110), 0.7); stroke(c, peak, WHITE, 6, 1.0, 0.85)
        atmo = 980
        stroke(c, line((160, atmo), (W - 160, atmo)), CYAN, 4, 0.6, 0.6, dash=[18, 14])
        text(c, "AIR ENDS HERE", W - 330, atmo - 20, 40, CYAN, seg(t, S[4] + 0.2, S[4] + 0.6))
        ck = eout(seg(t, T_WALK, T_CLIMB + 0.4))
        fxp = lerp(360, W / 2 - 60, ck); fyp = lerp(1300, 560, ck)
        N.character(c, fxp, fyp, 0.6, t, 1.0, fear=0.3 * ck)
        if ck > 0.7:
            for i in range(3): sparks(c, W / 2, 440, t, T_CLIMB, 6, WHITE, 160, i, 0.6)
    cap(c, "A CORNER IS A CLIMB TO SPACE", t, S[4], T_SHAPE - 0.1, 300, 78)
    cap(c, "SAME GRAVITY, NEW SHAPE", t, T_SHAPE, T_NEXT - 0.1 if TEASE else END, 300, 88, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_gravity), (S[2] - 0.04, sc_seas), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_CUBE, "pick"), (T_BALL, "ask"), (S[1] - 0.04, "cut"), (T_CLOSE, "ding"),
         (S[2] - 0.04, "cut"), (T_SEAS, "ding2"), (T_CORNER1, "drop"), (S[4] - 0.04, "cut"), (T_SHAPE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=None, hush=None,
    sheet=[0.0, T_CUBE + 0.4, T_BALL + 0.3, S[1] + 0.5, T_CLOSE + 0.4, T_DRAIN + 0.5, T_SEAS + 0.4,
           T_SPACE + 0.3, S[4] + 0.5, T_CLIMB + 0.4, T_SHAPE + 0.3])
