# -*- coding: utf-8 -*-
"""WL-343 "Why Does the North Star Change Over the Centuries?" -- Mar 30 2027, A slot. Neon kit episode.

Spine: hook (Polaris won't always be the North Star) -> why (Earth's axis wobbles like a top) -> the pole
traces a circle every ~26,000 years -> pyramid era: Thuban -> ~AD 14,000: Vega -> name (axial precession).
"""
SPEC = {
    "id": "WL-343", "slug": "north-star",
    "title": "Why Does the North Star Change Over the Centuries?",
    "lines": ["Polaris won't always be the North Star.", "Earth's axis slowly wobbles, like a spinning top.", 'It traces a full circle across the sky about every twenty-six thousand years.', 'When the pyramids were built, the pole star was a different one, called Thuban.', 'In about twelve thousand years, it will be bright Vega.', "It's called axial precession. Even the fixed stars take turns.", 'Follow for a new what if, every day.'],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ['Axial precession period ~25,800 yr (Hipparchus discovered precession of the equinoxes)', 'Thuban (alpha Draconis) was the pole star ~2700 BCE, era of the Giza pyramids', 'Vega will be near the north celestial pole around AD 14,000 (~12,000 years from now)'],
    "next_tease": "WHAT IF YOU COULD HOLD A PIECE OF A RAINBOW?",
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


T_POL = CW("Polaris", S[0], S[0] + 0.1)
T_NORTH = CW("North", S[0], S[0] + 1.6)
T_WOB = CW("wobbles", S[1], S[1] + 1.4)
T_TOP = CW("top", S[1], S[1] + 2.4)
T_CIRC = CW("circle", S[2], S[2] + 1.2)
T_YEARS = CW("years", S[2], S[2] + 3.6)
T_PYR = CW("pyramids", S[3], S[3] + 1.0)
T_THU = CW("called", S[3], S[3] + 3.6)
T_VEGA = CW("Vega", S[4], S[4] + 2.6)
T_PREC = CW("axial", S[5], S[5] + 1.0)

STARC = (220, 235, 255)
PC = (CX, CY, R) = (W / 2, 900, 330)


def star5(c, x, y, r, color, a=1.0, glow=True):
    if glow: glow_blob(c, x, y, r * 3.0, color, 0.3 * a)
    pts = []
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts.append((x + math.cos(ang) * rr, y + math.sin(ang) * rr))
    fill(c, poly(*pts), color, a)


# pole positions on the precession circle (angles on screen)
A_POL, A_THU, A_VEGA = -math.pi / 2, -math.pi / 2 - 2 * math.pi * 4700 / 25800, -math.pi / 2 + 2 * math.pi * 12000 / 25800


def on_circle(ang): return CX + math.cos(ang) * R, CY + math.sin(ang) * R


def trails(c, t, a=1.0):
    for i in range(7):
        r = 120 + i * 90
        st = t * 0.25 + i
        stroke(c, circle(CX, CY, r), STARC, 2, 0.25 * a, 0.2, trim=(0.0, 0.25))
        c.save(); c.translate(CX, CY); c.rotate(math.degrees(st)); c.translate(-CX, -CY)
        stroke(c, circle(CX, CY, r), STARC, 3, 0.5 * a, 0.3, trim=(0.0, 0.18))
        c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    trails(c, t, seg(t, 0.05, 0.5))
    star5(c, CX, CY, 34, STARC, 1.0)
    if t >= T_POL:
        text(c, "POLARIS", CX, CY + 90, 52, STARC, seg(t, T_POL, T_POL + 0.3))
    if t >= T_NORTH + 0.4:
        text(c, "NOT FOREVER", CX, 1500, 70, RED, seg(t, T_NORTH + 0.4, T_NORTH + 0.7))
    cap(c, "THE NORTH STAR WILL CHANGE", t, 0.1, S[1] - 0.08, 330, 66, WHITE)


def sc_wobble(c, t):
    stage(c, t, ground=False)
    ex, ey, er = W / 2, 1100, 230
    ph = (t - S[1]) * 2.2
    tilt = math.radians(23.4)
    tx = ex + math.sin(tilt) * math.cos(ph) * 420; ty = ey - math.cos(tilt) * 420 + math.sin(ph) * 40
    # cone traced by the axis
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(ex - 168, ey - 385 - 40, ex + 168, ey - 385 + 40))
    stroke(c, o, GOLD, 3, 0.8, 0.4, dash=[12, 10])
    fill(c, circle(ex, ey, er), (70, 120, 210), 0.6); stroke(c, circle(ex, ey, er), (130, 180, 255), 4, 1.0, 0.6)
    for (dx, dy, r) in ((-0.3, -0.2, 0.3), (0.3, 0.2, 0.22)):
        fill(c, circle(ex + dx * er, ey + dy * er, r * er), (90, 180, 110), 0.6)
    bx, by = ex - (tx - ex) * 0.62, ey - (ty - ey) * 0.62
    stroke(c, line((bx, by), (tx, ty)), WHITE, 5, 1.0, 0.6)
    fill(c, circle(tx, ty, 10), GOLD, 1.0)
    if t >= T_WOB:
        text(c, "THE AXIS WOBBLES", W / 2, 1460, 58, GOLD, seg(t, T_WOB, T_WOB + 0.3))
    if t >= T_TOP:
        text(c, "LIKE A SPINNING TOP", W / 2, 1530, 40, WHITE, seg(t, T_TOP, T_TOP + 0.3), wt_="ExtraBold")
    cap(c, "EARTH'S AXIS DRIFTS", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def pole_circle(c, t, ang, a=1.0, show=(True, False, False)):
    stroke(c, circle(CX, CY, R), GOLD, 4, 0.8 * a, 0.6, dash=[14, 12])
    labels = ((A_POL, "POLARIS", "TODAY"), (A_THU, "THUBAN", "~2700 BCE"), (A_VEGA, "VEGA", "~AD 14,000"))
    for (aa, nm, when), on in zip(labels, show):
        if not on: continue
        x, y = on_circle(aa)
        star5(c, x, y, 26, STARC, a)
        if nm == "POLARIS":
            text(c, nm + " (" + when + ")", x, y - 70, 38, STARC, a)
        else:
            dx = 1 if math.cos(aa) >= -0.05 else -1
            text(c, nm, x + dx * 150, y - 18, 38, STARC, a)
            text(c, when, x + dx * 150, y + 26, 30, DIM, a, wt_="ExtraBold")
    px, py = on_circle(ang)
    stroke(c, line((CX, CY), (px, py)), CYAN, 4, a, 0.6)
    fill(c, circle(px, py, 12), CYAN, a)
    text(c, "POLE", CX, CY + 40, 30, CYAN, 0.8 * a, wt_="ExtraBold")


def sc_circle(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_CIRC, T_YEARS + 0.5)
    pole_circle(c, t, A_POL + 2 * math.pi * eout(k), 1.0)
    if t >= T_YEARS - 0.2:
        text(c, "ONE LAP ≈ 26,000 YEARS", W / 2, 1420, 54, GOLD, seg(t, T_YEARS - 0.2, T_YEARS + 0.2))
    cap(c, "A SLOW CIRCLE", t, S[2], S[3] - 0.08, 330, 92, WHITE)


def pyramid(c, x, y, w, a=1.0):
    p = poly((x - w / 2, y), (x + w / 2, y), (x, y - w * 0.62))
    fill(c, p, (220, 180, 110), 0.35 * a); stroke(c, p, (240, 200, 130), 4, a, 0.6)
    stroke(c, line((x, y - w * 0.62), (x + w * 0.12, y)), (240, 200, 130), 3, 0.5 * a, 0.2)


def sc_past(c, t):
    stage(c, t, ground=True)
    k = seg(t, S[3] + 0.2, T_THU + 0.2)
    pole_circle(c, t, lerp(A_POL, A_THU, eout(k)), 1.0, (True, t >= T_THU - 0.2, False))
    if t >= T_PYR - 0.2:
        a = seg(t, T_PYR - 0.2, T_PYR + 0.2)
        pyramid(c, 150, G, 240, a); pyramid(c, 930, G, 220, a); pyramid(c, 1040, G, 120, a)
    cap(c, "THE PYRAMIDS' POLE STAR", t, S[3], S[4] - 0.08, 330, 72, WHITE)


def sc_future(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[4] + 0.2, T_VEGA + 0.2)
    pole_circle(c, t, lerp(A_POL, A_VEGA, eout(k)), 1.0, (True, True, t >= T_VEGA - 0.3))
    if t >= T_VEGA:
        text(c, "~12,000 YEARS FROM NOW", W / 2, 1420, 52, GOLD, seg(t, T_VEGA, T_VEGA + 0.3))
    cap(c, "THEN COMES VEGA", t, S[4], S[5] - 0.08, 330, 86, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    pole_circle(c, t, A_POL + (t - S[5]) * 0.5, 1.0, (True, True, True))
    if t >= T_PREC - 0.2:
        text(c, "AXIAL PRECESSION", W / 2, 1420, 66, GOLD, seg(t, T_PREC - 0.2, T_PREC + 0.2))
    cap(c, "STARS TAKE TURNS", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_wobble), (S[2] - 0.04, sc_circle), (S[3] - 0.04, sc_past),
          (S[4] - 0.04, sc_future), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_NORTH + 0.4, "ding"), (S[1] - 0.04, "cut"), (T_WOB, "whoosh"), (S[2] - 0.04, "cut"),
                   (T_YEARS, "land"), (S[3] - 0.04, "cut"), (T_THU, "ding"), (S[4] - 0.04, "cut"), (T_VEGA, "ding"),
                   (S[5] - 0.04, "cut"), (T_PREC, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_CIRC - 0.2, T_YEARS + 0.2), hush=(T_PREC - 0.1, T_PREC + 0.5),
    sheet=[0.0, T_NORTH + 0.9, T_TOP + 0.5, T_YEARS + 0.6, T_THU + 0.6, T_VEGA + 0.6, T_PREC + 0.6])
