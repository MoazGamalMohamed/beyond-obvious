# -*- coding: utf-8 -*-
"""WL-283 "Why Is Earth Not a Perfect Sphere?" — Feb 28 2027, A slot. Neon kit episode.

Spine: hook (stand on the equator and you're 21 km farther from Earth's center than at the poles) -> fact
(Earth bulges around the middle: an oblate spheroid) -> why (its spin flings the equator outward, like
spinning pizza dough) -> twist (so Chimborazo in Ecuador, not Everest, is the summit farthest from Earth's
center) -> resolve (Everest is taller above sea level; Chimborazo rides the bulge) -> value (the 'top of the
world' depends on where you measure from). Follow + UP NEXT.
Sources: WGS-84 ellipsoid: equatorial radius 6,378.1 km, polar 6,356.8 km (difference 21.4 km; flattening
1/298). Chimborazo summit 6,384.4 km from Earth's center vs Everest 6,382.3 km (NOAA / Ecuador IGM 2016
survey); Everest 8,849 m above sea level vs Chimborazo 6,263 m.
"""
SPEC = {
    "id": "WL-283", "slug": "earth-bulge",
    "title": "Why Is Earth Not a Perfect Sphere?",
    "lines": [
        "Stand on the equator, and you're 21 kilometres farther from Earth's center than at the poles.",
        "Earth isn't a perfect ball. It bulges around the middle.",
        "Its spin flings the equator outward, like spinning pizza dough.",
        "That makes Chimborazo in Ecuador, not Everest, the peak farthest from Earth's center.",
        "Everest is taller above the sea, but Chimborazo rides the bulge.",
        "The top of the world depends on where you measure from.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.32],
    "speed": 1.00,
    "sources": [
        "WGS-84: equatorial radius 6,378.1 km, polar radius 6,356.8 km -> ~21 km difference (flattening 1/298)",
        "Rotation makes Earth an oblate spheroid (equatorial bulge)",
        "Chimborazo summit is ~6,384.4 km from Earth's center vs Everest ~6,382.3 km (NOAA; 2016 survey)",
        "Everest 8,849 m above sea level; Chimborazo 6,263 m",
    ],
    "next_tease": "COULD A PUDDLE TRAP AN ANT-SIZED YOU?",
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


T_21 = CW("kilomet", S[0], S[0] + 2.2)
T_POLES = CW("poles", S[0], S[0] + 4.4)
T_BALL = CW("ball", S[1], S[1] + 1.2)
T_BULGE1 = CW("bulges", S[1], S[1] + 2.0)
T_SPIN = CW("spin", S[2], S[2] + 0.3)
T_PIZZA = CW("pizza", S[2], S[2] + 2.4)
T_CHIMB = CW("ecuador", S[3], S[3] + 1.4)
T_EVER = CW("everest", S[3], S[3] + 2.4)
T_FAR = CW("farthest", S[3], S[3] + 3.6)
T_TALLER = CW("taller", S[4], S[4] + 0.8)
T_RIDES = CW("rides", S[4], S[4] + 2.4)
T_MEASURE = CW("measure", S[5], S[5] + 2.0)

OCEAN = (60, 120, 220)
LAND = (80, 200, 140)
DOUGH = (240, 210, 150)


def earth(c, cx, cy, rx, ry, t, a=1.0, rot=0.0):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    glow_blob(c, cx, cy, rx * 1.3, OCEAN, 0.14 * a)
    fill(c, p, OCEAN, a)
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    # drifting continents (simple organic blobs)
    for i, (u, v, s) in enumerate(((-0.35, -0.3, 0.42), (0.25, 0.15, 0.5), (-0.1, 0.45, 0.3), (0.55, -0.4, 0.28))):
        x = cx + ((u + rot) % 2.2 - 1.1) * rx
        y = cy + v * ry
        q = skia.Path()
        for k in range(14):
            ang = k * 2 * math.pi / 14
            rr = s * rx * (0.55 + 0.25 * math.sin(ang * 3 + i) + 0.12 * math.cos(ang * 5 + i * 2))
            px, py = x + rr * math.cos(ang), y + rr * 0.7 * math.sin(ang)
            q.moveTo(px, py) if k == 0 else q.lineTo(px, py)
        q.close(); fill(c, q, LAND, 0.85 * a)
    c.restore()
    stroke(c, p, (140, 190, 255), 4, a, 0.5)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 960
    rx, ry = 380, 330                      # bulge exaggerated for the eye
    earth(c, cx, cy, rx, ry, t, 1.0, t * 0.05)
    # equator and pole radii
    stroke(c, line((cx, cy), (cx + rx, cy)), GOLD, 6, 1.0, 0.8)
    stroke(c, line((cx, cy), (cx, cy - ry)), CYAN, 6, 1.0, 0.8)
    c.drawCircle(cx, cy, 9, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    text(c, "EQUATOR", cx + rx * 0.55, cy + 46, 32, GOLD, 1.0, wt_="Black")
    text(c, "POLE", cx - 70, cy - ry * 0.55, 32, CYAN, 1.0, wt_="Black")
    if t >= T_21:
        text(c, "+21 km", W / 2, 1420, 110, GOLD, seg(t, T_21, T_21 + 0.3), 0.8 + 0.2 * back(seg(t, T_21, T_21 + 0.3)))
    if t >= T_POLES:
        text(c, "FARTHER FROM THE CENTER AT THE EQUATOR", W / 2, 1530, 30, WHITE, seg(t, T_POLES, T_POLES + 0.4), wt_="ExtraBold")
    cap(c, "THE EQUATOR STICKS OUT", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def sc_shape(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 960
    k = smooth(seg(t, T_BULGE1 - 0.2, T_BULGE1 + 0.6))
    rx, ry = 340 + 50 * k, 340 - 30 * k
    # the perfect-sphere outline stays as a dashed reference
    stroke(c, circle(cx, cy, 340), WHITE, 3, 0.8, 0.3, dash=[12, 12])
    earth(c, cx, cy, rx, ry, t, 1.0, t * 0.05)
    if t >= T_BALL:
        text(c, "NOT A PERFECT BALL", W / 2, 1420, 52, WHITE, seg(t, T_BALL, T_BALL + 0.4), wt_="Black")
    if t >= T_BULGE1:
        text(c, "OBLATE SPHEROID", W / 2, 1500, 46, GOLD, seg(t, T_BULGE1, T_BULGE1 + 0.4), wt_="Black")
        text(c, "(BULGE EXAGGERATED)", W / 2, 1560, 26, DIM, seg(t, T_BULGE1, T_BULGE1 + 0.4), wt_="ExtraBold")
    cap(c, "IT BULGES AT THE MIDDLE", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_spin(c, t):
    stage(c, t, ground=False)
    # spinning pizza dough above, spinning Earth below
    k = seg(t, S[2], S[2] + 0.4)
    cy1 = 760
    sp = smooth(seg(t, T_SPIN, T_PIZZA + 0.6))
    rx = 200 + 120 * sp
    ry = 70 - 20 * sp
    if t >= T_PIZZA - 0.2:
        g = seg(t, T_PIZZA - 0.2, T_PIZZA + 0.2)
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 - rx, cy1 - ry, W / 2 + rx, cy1 + ry))
        fill(c, p, DOUGH, g * 0.9); stroke(c, p, (255, 230, 180), 4, g, 0.4)
        text(c, "PIZZA DOUGH", W / 2, cy1 - 120, 34, DOUGH, g, wt_="Black")
    earth(c, W / 2, 1180, 300 + 40 * sp, 300 - 25 * sp, t, k, t * 0.4)
    for s in (-1, 1):
        x = W / 2 + s * (350 + 40 * sp)
        stroke(c, line((x, 1180), (x + s * 90, 1180)), GOLD, 6, k * sp, 0.8)
        text(c, ">" if s > 0 else "<", x + s * 100, 1178, 52, GOLD, k * sp, wt_="Black")
    if t >= T_SPIN:
        text(c, "SPIN FLINGS THE MIDDLE OUT", W / 2, 1600, 40, GOLD, seg(t, T_SPIN, T_SPIN + 0.4), wt_="Black")
    cap(c, "BLAME THE SPIN", t, S[2], S[3] - 0.08, 300, 76, WHITE)


def mountain(c, x, base_y, h, w, color, a=1.0, label=None, ly=None):
    p = skia.Path(); p.moveTo(x - w / 2, base_y); p.lineTo(x - w * 0.12, base_y - h * 0.8)
    p.lineTo(x, base_y - h); p.lineTo(x + w * 0.15, base_y - h * 0.82); p.lineTo(x + w / 2, base_y); p.close()
    fill(c, p, color, 0.35 * a); stroke(c, p, color, 4, a, 0.6)
    s = skia.Path(); s.moveTo(x - w * 0.1, base_y - h * 0.84); s.lineTo(x, base_y - h); s.lineTo(x + w * 0.12, base_y - h * 0.86); s.close()
    fill(c, s, WHITE, 0.9 * a)


def sc_peaks(c, t):
    stage(c, t, ground=False)
    # close-up of the bulge (exaggerated): the equator sticks up, Everest sits lower on the curve
    cx, cy, AX, AY = W / 2, 2400, 700, 1300
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - AX, cy - AY, cx + AX, cy + AY))
    fill(c, p, OCEAN, 0.9); stroke(c, p, (140, 190, 255), 4, 1.0, 0.5)
    ga = seg(t, T_CHIMB - 0.2, T_CHIMB + 0.3)
    mountain(c, cx, cy - AY + 4, 170, 230, GOLD, ga)
    gb = seg(t, T_EVER - 0.2, T_EVER + 0.3)
    dx = 300; ey = cy - AY * math.sqrt(1 - (dx / AX) ** 2)
    mountain(c, cx + dx, ey + 4, 240, 250, RED, gb)
    text(c, "CHIMBORAZO", cx - 150, cy - AY - 230, 38, GOLD, ga, wt_="Black")
    text(c, "EVEREST", cx + dx + 40, ey - 300, 38, RED, gb, wt_="Black")
    text(c, "THE BULGE", cx, cy - AY + 200, 46, WHITE, ga * 0.9, wt_="Black")
    text(c, "(EQUATOR, CLOSE-UP)", cx, cy - AY + 260, 28, WHITE, ga * 0.7, wt_="ExtraBold")
    if t >= T_FAR:
        g = seg(t, T_FAR, T_FAR + 0.4)
        R = AY + 170
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), 236, 68)
        stroke(c, arc, GOLD, 4, g, 0.6, dash=[14, 12])
        text(c, "FARTHEST FROM EARTH'S CENTER", W / 2, 600, 40, GOLD, g, wt_="Black")
        text(c, "6,384 km  vs  6,382 km", W / 2, 680, 46, WHITE, g, wt_="Black")
    if t >= T_TALLER:
        g = seg(t, T_TALLER, T_TALLER + 0.4)
        text(c, "EVEREST: 8,849 m ABOVE SEA", W / 2, 1540, 38, RED, g, wt_="ExtraBold")
    if t >= T_RIDES:
        g = seg(t, T_RIDES, T_RIDES + 0.4)
        text(c, "CHIMBORAZO: SITS ON THE BULGE", W / 2, 1610, 38, GOLD, g, wt_="ExtraBold")
    cap(c, "NOT EVEREST", t, S[3], S[5] - 0.08, 300, 84, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 980
    earth(c, cx, cy, 330, 300, t, 1.0, t * 0.05)
    c.drawCircle(cx, cy, 9, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    stroke(c, line((cx, cy), (cx + 330, cy)), GOLD, 5, 1.0, 0.7)
    text(c, "FROM THE CENTER", W / 2, 1400, 44, GOLD, seg(t, T_MEASURE, T_MEASURE + 0.4), wt_="Black")
    text(c, "OR FROM THE SEA?", W / 2, 1470, 44, CYAN, seg(t, T_MEASURE + 0.2, T_MEASURE + 0.6), wt_="Black")
    cap(c, "WHERE'S THE TOP OF THE WORLD?", t, S[5], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_shape), (S[2] - 0.04, sc_spin), (S[3] - 0.04, sc_peaks),
          (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_21, "ding"), (S[1] - 0.04, "cut"), (T_BULGE1, "pick"), (S[2] - 0.04, "cut"),
         (T_PIZZA, "ding2"), (S[3] - 0.04, "cut"), (T_FAR, "drop"), (T_RIDES, "ding"), (S[5] - 0.04, "cut")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "C"), (S[2], S[3], "F"), (S[3], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_CHIMB - 0.6, T_FAR + 0.2), hush=(T_FAR - 0.1, T_FAR + 0.4),
    sheet=[0.06, T_21 + 0.4, T_POLES + 0.5, T_BULGE1 + 0.7, T_PIZZA + 0.6, T_EVER + 0.5, T_FAR + 0.6,
           T_RIDES + 0.6, T_MEASURE + 0.7])
