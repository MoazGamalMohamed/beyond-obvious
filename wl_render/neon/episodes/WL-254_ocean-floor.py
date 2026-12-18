# -*- coding: utf-8 -*-
"""WL-254 "What If You Dived to the Bottom of the Ocean?" — Feb 13 2027, B slot. Neon kit episode.

Spine: hook (dive seven miles to the ocean's deepest point) -> fact (the water above presses with over a
thousand times surface pressure) -> that's like ~50 jumbo jets spread across your body -> your air pockets,
lungs and sinuses, collapse first -> yet fish live down there, because they carry no air to crush -> value
(it isn't the weight that kills, it's the air inside you). Follow + UP NEXT. Named: hydrostatic pressure,
barotrauma. Challenger Deep ~10,935 m (~7 mi); ~1,086 bar ~ 1,071 atm; whole-body force ~ weight of ~50
Boeing 747s (~400 t each); on the CHEST alone it's ~2-3 jets, so the slate's 'on your chest' is corrected
to 'across your body'. Snailfish/amphipods survive via no gas-filled spaces + pressure-adapted proteins.
"""
SPEC = {
    "id": "WL-254", "slug": "ocean-floor",
    "title": "What If You Dived to the Bottom of the Ocean?",
    "lines": [
        "Dive seven miles down, to the deepest spot in the ocean.",
        "The water above presses on you with over a thousand times surface pressure.",
        "That is like fifty jumbo jets spread across your body.",
        "Your lungs and sinuses, the air pockets, would collapse first.",
        "Yet fish live down there, because they carry no air to crush.",
        "So it isn't the weight that kills. It is the air inside you.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.97,
    "sources": [
        "Challenger Deep ~10,935 m (~7 mi); pressure ~1,086 bar ~ 1,071x sea-level atmospheric",
        "Whole-body force ~ weight of ~50 Boeing 747s (~400 t each); 'on your chest' alone is only ~2-3 jets",
        "Danger is barotrauma: gas-filled spaces (lungs, sinuses) collapse; solid, water-filled tissue barely compresses",
        "Snailfish & amphipods live at full depth: no gas-filled spaces + pressure-adapted proteins (piezolytes)",
    ],
    "next_tease": "WHY THE KILOGRAM ISN'T METAL?",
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
T_SEVEN = CW("miles", S[0], S[0] + 0.6)
T_DEEP = CW("deepest", S[0], S[0] + 1.8)
T_PRESS = CW("presses", S[1], S[1] + 0.7)
T_THOUS = CW("thousand", S[1], S[1] + 2.2)
T_JETS = CW("jets", S[2], S[2] + 1.0)
T_LUNG = CW("lungs", S[3], S[3] + 0.7)
T_COLL = CW("collapse", S[3], S[3] + 1.9)
T_FISH = CW("fish", S[4], S[4] + 0.5)
T_NOAIR = CW("air", S[4], S[4] + 1.8)
T_INSIDE = CW("inside", S[5], S[5] + 1.5)

SEAC = (40, 120, 180)
DEEPC = (10, 30, 70)
FISHC = (150, 210, 230)
AIRC = (200, 230, 255)


# ------------------------------------------------------------------ local props
def depth_col(c, x, w, ytop, ybot, t, a=1.0):
    """A vertical ocean column, darkening with depth, with a few depth ticks."""
    steps = 18
    for i in range(steps):
        f0 = i / steps; f1 = (i + 1) / steps
        cc = (int(SEAC[0] * (1 - f0) + DEEPC[0] * f0), int(SEAC[1] * (1 - f0) + DEEPC[1] * f0), int(SEAC[2] * (1 - f0) + DEEPC[2] * f0))
        rect = skia.Path(); rect.addRect(skia.Rect.MakeLTRB(x - w / 2, ytop + (ybot - ytop) * f0, x + w / 2, ytop + (ybot - ytop) * f1))
        fill(c, rect, cc, 0.9 * a)
    stroke(c, line((x - w / 2, ytop), (x + w / 2, ytop)), AIRC, 3, a, 0.7)      # surface


def diver(c, x, y, s, t, a=1.0, squeeze=0.0):
    """Tiny diver glyph: helmet + body. `squeeze` presses the sides in."""
    sq = 1.0 - 0.18 * squeeze
    c.save(); c.translate(x, y); c.scale(sq, 1.0)
    c.drawCircle(0, -34 * s, 20 * s, skia.Paint(AntiAlias=True, Color=col(AIRC, a)))     # helmet
    stroke(c, circle(0, -34 * s, 20 * s), WHITE, 3, a, 0.6)
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(-16 * s, -14 * s, 16 * s, 34 * s), 10 * s, 10 * s)
    fill(c, body, (70, 150, 200), 0.9 * a); stroke(c, body, WHITE, 3, a, 0.5)
    c.restore()


def fish(c, x, y, s, t, a=1.0):
    bp = skia.Path(); bp.addOval(skia.Rect.MakeLTRB(x - 46 * s, y - 22 * s, x + 40 * s, y + 22 * s))
    fill(c, bp, FISHC, 0.9 * a); stroke(c, bp, WHITE, 2, a, 0.5)
    stroke(c, poly((x + 40 * s, y), (x + 70 * s, y - 24 * s), (x + 70 * s, y + 24 * s), close=True), FISHC, 3, a, 0.8)  # tail
    c.drawCircle(x - 30 * s, y - 4 * s, 4 * s, skia.Paint(AntiAlias=True, Color=col((20, 30, 40), a)))


def press_arrows(c, cx, cy, r, k, a=1.0):
    for i in range(8):
        ang = i * math.pi / 4
        ox, oy = cx + math.cos(ang) * r, cy + math.sin(ang) * r
        ix, iy = cx + math.cos(ang) * (r - 60 * k), cy + math.sin(ang) * (r - 60 * k)
        stroke(c, line((ox, oy), (ix, iy)), WHITE, 5, a, 0.7)
        for d in (ang + math.pi + 2.5, ang + math.pi - 2.5):
            stroke(c, line((ix, iy), (ix + math.cos(d) * 16, iy + math.sin(d) * 16)), WHITE, 5, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_DEEP, 12, 0.3), t):
        depth_col(c, W / 2, 520, 360, 1620, t, 1.0)
        dk = seg(t, S[0] + 0.3, T_DEEP + 0.3)                                    # diver sinks
        diver(c, W / 2, 440 + 1120 * dk, 1.1, t, 1.0)
        text(c, "SURFACE", W / 2 + 320, 370, 30, AIRC, seg(t, S[0] + 0.3, S[0] + 0.7), wt_="ExtraBold")
        if t >= T_DEEP:
            text(c, "7 MILES", W / 2 + 300, 1580, 44, WHITE, seg(t, T_DEEP, T_DEEP + 0.4), wt_="Black")
            text(c, "11 km", W / 2 + 300, 1630, 32, DIM, seg(t, T_DEEP, T_DEEP + 0.4), wt_="ExtraBold")
    cap(c, "THE DEEPEST SPOT IN THE SEA", t, S[0] + 0.1, S[1] - 0.08, 300, 70, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[1], S[3]), W / 2, 980, punch(t, T_THOUS, 14, 0.35) + punch(t, T_JETS, 12, 0.3), t):
        diver(c, W / 2, 1000, 1.5, t, 1.0, squeeze=seg(t, T_PRESS, T_THOUS + 0.5))
        press_arrows(c, W / 2, 970, 260, seg(t, T_PRESS, T_THOUS + 0.4), 1.0)
        if t >= T_THOUS:
            text(c, "1,100× SURFACE", W / 2, 640, 56, WHITE, seg(t, T_THOUS, T_THOUS + 0.4), wt_="Black")
        if t >= T_JETS:                                                          # the 50-jets comparison, across the whole body
            for i in range(10):
                plane(c, 230 + (i % 5) * 130, 1300 + (i // 5) * 70, 0.5, seg(t, T_JETS, T_JETS + 0.5))
            text(c, "≈ 50 JUMBO JETS ON YOU", W / 2, 1480, 44, GOLD, seg(t, T_JETS, T_JETS + 0.4), wt_="Black")
    cap(c, "OVER A THOUSAND ATMOSPHERES", t, S[1], T_JETS - 0.1, 300, 64, SEAC if False else WHITE)
    cap(c, "THE WEIGHT OF A FLEET", t, T_JETS, S[3] - 0.08, 300, 84, GOLD)


def plane(c, x, y, s, a=1.0):
    bp = skia.Path(); bp.addOval(skia.Rect.MakeLTRB(x - 34 * s, y - 9 * s, x + 34 * s, y + 9 * s))
    fill(c, bp, (210, 220, 235), 0.9 * a)
    stroke(c, line((x - 2 * s, y), (x - 20 * s, y - 20 * s)), (210, 220, 235), 4 * s, a, 0.8)
    stroke(c, line((x - 2 * s, y), (x - 20 * s, y + 20 * s)), (210, 220, 235), 4 * s, a, 0.8)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_COLL, 14, 0.35) + punch(t, T_NOAIR, 12, 0.3), t):
        # left: a lung / air pocket collapsing. right: a fish with no air, intact.
        crush = seg(t, T_LUNG, T_COLL + 0.4)
        lp = skia.Path(); lp.addOval(skia.Rect.MakeLTRB(240 - 90 * (1 - crush), 820, 480 + 90 * (1 - crush) - 180 * crush, 1080))
        fill(c, lp, AIRC, 0.8 * (1 - 0.5 * crush)); stroke(c, lp, WHITE, 4, 1.0, 0.7)
        text(c, "LUNGS", 360, 1150, 36, AIRC, seg(t, T_LUNG, T_LUNG + 0.4), wt_="ExtraBold")
        if t >= T_COLL:
            text(c, "COLLAPSE", 360, 760, 44, RED, seg(t, T_COLL, T_COLL + 0.4), wt_="Black")
        if t >= T_FISH:
            fish(c, 780, 960, 1.4, t, seg(t, T_FISH, T_FISH + 0.4))
            text(c, "NO AIR INSIDE", 780, 1120, 38, FISHC, seg(t, T_NOAIR, T_NOAIR + 0.4), wt_="Black")
            text(c, "FISH ARE FINE", 780, 1180, 32, DIM, seg(t, T_NOAIR, T_NOAIR + 0.4), wt_="ExtraBold")
    cap(c, "AIR POCKETS COLLAPSE FIRST", t, S[3], T_FISH - 0.1, 300, 70, RED)
    cap(c, "NO AIR? NO CRUSH", t, T_FISH, S[5] - 0.08, 300, 86, FISHC)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_INSIDE, 14, 0.35), t):
        depth_col(c, W / 2, 620, 500, 1500, t, 0.5)
        fish(c, 430, 900, 1.2, t, 1.0); fish(c, 720, 1120, 1.0, t, 1.0)
        if t >= T_INSIDE:
            text(c, "IT'S THE AIR IN YOU", W / 2, 680, 54, FISHC, seg(t, T_INSIDE, T_INSIDE + 0.4), wt_="Black")
    cap(c, "NOT THE WEIGHT...", t, S[5], T_INSIDE - 0.1, 300, 100, WHITE)
    cap(c, "...THE AIR INSIDE YOU", t, T_INSIDE, T_NEXT - 0.1 if TEASE else END, 300, 86, FISHC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_DEEP, "whoosh"), (S[1] - 0.04, "cut"), (T_THOUS, "land"), (T_JETS, "ding"),
         (S[3] - 0.04, "cut"), (T_COLL, "ding"), (T_FISH, "pop"), (S[5] - 0.04, "cut"), (T_INSIDE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "Dm"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_THOUS - 0.3, T_THOUS + 0.3), hush=(T_COLL - 0.1, T_COLL + 0.4),
    sheet=[0.0, T_DEEP + 0.4, S[1] + 0.3, T_THOUS + 0.4, T_JETS + 0.5, S[3] + 0.3,
           T_COLL + 0.4, T_NOAIR + 0.4, S[5] + 0.3, T_INSIDE + 0.4])
