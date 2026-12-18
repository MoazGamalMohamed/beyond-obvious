# -*- coding: utf-8 -*-
"""WL-333 "Why Does a Compass Go Haywire at the Poles?" — Mar 25 2027, A slot. Neon kit episode.

Spine: hook (near the magnetic north pole a compass needle tries to point straight down) -> field lines dive
into the ground there -> a compass only swings sideways, so with no horizontal pull it wanders -> magnetic dip
(inclination) hits 90 degrees at the dip pole -> the pole itself drifts dozens of km a year (WMM) -> value:
where north should be clearest, the compass is most lost. Follow + UP NEXT.
"""
SPEC = {'id': 'WL-333', 'slug': 'compass-poles', 'title': 'Why Does a Compass Go Haywire at the Poles?', 'lines': ['Near the magnetic north pole, a compass needle tries to point straight down.', "Earth's magnetic field lines don't run flat. Up there, they dive into the ground.", 'A compass can only swing sideways, so it loses its grip and wanders.', 'That tilt is called magnetic dip, and at the pole it hits ninety degrees.', 'And the pole itself is on the move, drifting dozens of kilometres a year.', 'Right where north should be clearest, a compass is most lost.', 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['NOAA NCEI / World Magnetic Model: at the north dip pole the inclination is 90 degrees and the horizontal field vanishes', 'A compass senses only the horizontal component, so near the dip pole it becomes erratic', 'The north magnetic pole has drifted ~35-55 km/yr toward Siberia in recent decades (WMM 2025)'], 'next_tease': 'WHAT IF YOU STOOD INSIDE THE BIGGEST KNOWN STAR?'}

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


T_DOWN = CW("straight", S[0], S[0] + 3.0)
T_DIVE = CW("dive", S[1], S[1] + 2.6)
T_SIDE = CW("sideways", S[2], S[2] + 1.2)
T_WANDER = CW("wanders", S[2], S[2] + 2.6)
T_DIP = CW("dip", S[3], S[3] + 1.4)
T_90 = CW("degrees", S[3], S[3] + 2.8)
T_MOVE = CW("move", S[4], S[4] + 1.2)
T_DOZ = CW("dozens", S[4], S[4] + 2.2)
T_LOST = CW("lost", S[5], S[5] + 2.4)

NEEDLE_N = RED; NEEDLE_S = (220, 225, 240)
EARTHC = (60, 120, 210)


def side_needle(c, x, y, L, ang_deg, a=1.0):
    """side view: pivot + needle tilted ang_deg below horizontal (red end = north-seeking)"""
    an = math.radians(ang_deg)
    dx, dy = math.cos(an) * L, math.sin(an) * L
    stroke(c, line((x, y - 120), (x, y + 120)), DIM, 4, 0.6 * a, 0.2)
    p = poly((x + dx, y + dy), (x - dy * 0.08, y + dx * 0.08), (x - dx, y - dy), (x + dy * 0.08, y - dx * 0.08))
    q = poly((x + dx, y + dy), (x - dy * 0.08, y + dx * 0.08), (x + dy * 0.08, y - dx * 0.08))
    fill(c, p, NEEDLE_S, a); fill(c, q, NEEDLE_N, a)
    c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))


def compass_top(c, x, y, r, ang, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((20, 26, 60), a)))
    stroke(c, circle(x, y, r), GOLD, 6, a, 0.8)
    for i, lab in enumerate("NESW"):
        an = -math.pi / 2 + i * math.pi / 2
        text(c, lab, x + math.cos(an) * r * 0.78, y + math.sin(an) * r * 0.78, int(r * 0.18), WHITE if lab != "N" else RED, a, wt_="Black")
    for i in range(36):
        an = i * math.pi / 18
        stroke(c, line((x + math.cos(an) * r * 0.9, y + math.sin(an) * r * 0.9), (x + math.cos(an) * r * 0.96, y + math.sin(an) * r * 0.96)), DIM, 2, a, 0.0)
    an = math.radians(ang) - math.pi / 2
    dx, dy = math.cos(an) * r * 0.62, math.sin(an) * r * 0.62
    w = r * 0.08
    fill(c, poly((x + dx, y + dy), (x - dy / r / 0.62 * w, y + dx / r / 0.62 * w), (x + dy / r / 0.62 * w, y - dx / r / 0.62 * w)), NEEDLE_N, a)
    fill(c, poly((x - dx, y - dy), (x - dy / r / 0.62 * w, y + dx / r / 0.62 * w), (x + dy / r / 0.62 * w, y - dx / r / 0.62 * w)), NEEDLE_S, a)
    c.drawCircle(x, y, r * 0.05, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))


def wobble(t):
    return 70 * math.sin(t * 2.3) + 50 * math.sin(t * 5.1 + 1) + 30 * math.sin(t * 9.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, 0.0, T_DOWN + 0.3))
    side_needle(c, W / 2, 1000, 230, lerp(55, 90, k), 1.0)
    stroke(c, line((W / 2 - 330, 1000), (W / 2 + 330, 1000)), DIM, 3, 0.7, 0.3, dash=[12, 10])
    text(c, "COMPASS, SEEN FROM THE SIDE", W / 2, 640, 36, DIM, 1.0, wt_="ExtraBold")
    if t >= T_DOWN:
        text(c, "POINTS STRAIGHT DOWN", W / 2, 1400, 58, RED, seg(t, T_DOWN, T_DOWN + 0.4), wt_="Black")
    cap(c, "NEAR THE MAGNETIC POLE", t, 0.0, S[1] - 0.08, 300, 62, WHITE)


def field_line(c, cx, cy, R, scale, a):
    """one dipole field line r = L sin^2(theta), drawn above ground only"""
    p = skia.Path(); first = True
    for i in range(1, 120):
        th = i / 120 * math.pi
        r = R * scale * math.sin(th) ** 2
        if r < R: first = True; continue
        x, y = cx + r * math.sin(th), cy - r * math.cos(th)
        if first: p.moveTo(x, y); first = False
        else: p.lineTo(x, y)
    stroke(c, p, CYAN, 3.5, a, 0.6)
    p2 = skia.Path(); first = True
    for i in range(1, 120):
        th = i / 120 * math.pi
        r = R * scale * math.sin(th) ** 2
        if r < R: first = True; continue
        x, y = cx - r * math.sin(th), cy - r * math.cos(th)
        if first: p2.moveTo(x, y); first = False
        else: p2.lineTo(x, y)
    stroke(c, p2, CYAN, 3.5, a, 0.6)


def sc_lines(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 1050, 200
    for i, sc in enumerate((1.4, 1.9, 2.6, 3.6, 6.0, 12.0)):
        field_line(c, cx, cy, R, sc, seg(t, S[1] + 0.1 * i, S[1] + 0.4 + 0.1 * i))
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Color=col(EARTHC)))
    stroke(c, circle(cx, cy, R), (140, 190, 255), 3, 1.0, 0.4)
    text(c, "N", cx, cy - R - 34, 40, RED, 1.0, wt_="Black")
    if t >= T_DIVE:
        g = seg(t, T_DIVE, T_DIVE + 0.4)
        stroke(c, circle(cx, cy - R, 70), GOLD, 5, g, 0.9)
        text(c, "LINES DIVE STRAIGHT IN", W / 2, 1420, 50, GOLD, g, wt_="Black")
    cap(c, "FIELD LINES AREN'T FLAT", t, S[1], S[2] - 0.08, 300, 62, CYAN)


def sc_wander(c, t):
    stage(c, t, ground=False)
    calm = 1 - seg(t, T_SIDE - 0.2, T_SIDE + 0.6)
    compass_top(c, W / 2, 1000, 300, (1 - calm) * wobble(t) + calm * 0, 1.0)
    if t >= T_SIDE:
        text(c, "IT ONLY SWINGS SIDEWAYS", W / 2, 1420, 46, WHITE, seg(t, T_SIDE, T_SIDE + 0.4), wt_="Black")
    if t >= T_WANDER:
        text(c, "NO SIDEWAYS PULL = NO NORTH", W / 2, 1500, 40, RED, seg(t, T_WANDER, T_WANDER + 0.4), wt_="Black")
    cap(c, "IT LOSES ITS GRIP", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_dip(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, S[3] + 0.2, T_90 + 0.2))
    ang = 90 * k
    side_needle(c, W / 2, 1000, 230, ang, 1.0)
    stroke(c, line((W / 2 - 330, 1000), (W / 2 + 330, 1000)), DIM, 3, 0.7, 0.3, dash=[12, 10])
    arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(W / 2 - 130, 1000 - 130, 260, 260), 0, ang)
    stroke(c, arc, GOLD, 5, 1.0, 0.8)
    text(c, "%d\u00b0" % round(ang), W / 2 + 190, 1110, 60, GOLD, 1.0, wt_="Black")
    if t >= T_DIP:
        text(c, "MAGNETIC DIP", W / 2, 660, 66, CYAN, seg(t, T_DIP, T_DIP + 0.4), wt_="Black")
    cap(c, "THE DIP HITS 90\u00b0", t, S[3], S[4] - 0.08, 300, 66, GOLD)


TRAIL = [(1900, 70.5, -96), (1950, 75.0, -101), (1975, 76.5, -101), (2000, 81.0, -110),
         (2010, 85.0, -132), (2020, 86.5, 162), (2025, 85.8, 139)]


def sc_drift(c, t):
    stage(c, t, ground=False)
    cx, cy, RR = W / 2, 1000, 430
    stroke(c, circle(cx, cy, RR), (120, 150, 220), 3, 1.0, 0.3)
    stroke(c, circle(cx, cy, RR * 0.5), DIM, 2, 0.6, 0.0, dash=[10, 10])
    for lon in range(0, 360, 45):
        an = math.radians(lon)
        stroke(c, line((cx, cy), (cx + math.cos(an) * RR, cy + math.sin(an) * RR)), DIM, 1.5, 0.4, 0.0)
    text(c, "CANADA", cx - 260, cy + 280, 34, DIM, 1.0, wt_="Black")
    text(c, "SIBERIA", cx + 300, cy - 120, 34, DIM, 1.0, wt_="Black")
    c.drawCircle(cx, cy, 10, skia.Paint(AntiAlias=True, Color=col(WHITE)))
    text(c, "NORTH POLE", cx, cy - 40, 28, WHITE, 1.0, wt_="ExtraBold")

    def xy(lat, lon):
        r = (90 - lat) / 25.0 * RR
        an = math.radians(lon + 231)        # rotate so Canada sits lower-left, Siberia upper-right
        return cx + math.cos(an) * r, cy + math.sin(an) * r
    k = seg(t, S[4] + 0.1, T_DOZ + 0.6)
    n = 1 + int(k * (len(TRAIL) - 1) + 1e-6)
    pts = [xy(la, lo) for _, la, lo in TRAIL[:n]]
    if len(pts) > 1:
        stroke(c, line(*pts), RED, 5, 1.0, 0.8)
    for i, (yr, la, lo) in enumerate(TRAIL[:n]):
        x, y = xy(la, lo)
        c.drawCircle(x, y, 9, skia.Paint(AntiAlias=True, Color=col(RED)))
        if yr in (1900, 2025):
            text(c, str(yr), x + (60 if yr == 2025 else -10), y - 34, 30, RED, 1.0, wt_="Black")
    if t >= T_DOZ:
        text(c, "DRIFTS ~35\u201355 km A YEAR", W / 2, 1530, 48, RED, seg(t, T_DOZ, T_DOZ + 0.4), wt_="Black")
    cap(c, "THE POLE IS MOVING", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    compass_top(c, W / 2, 1000, 300, wobble(t * 1.6) * 1.8, 1.0)
    text(c, "NORTH?", W / 2, 620, 70, RED, seg(t, S[5] + 0.1, S[5] + 0.4), wt_="Black")
    if t >= T_LOST:
        text(c, "THE COMPASS IS LOST", W / 2, 1420, 54, WHITE, seg(t, T_LOST, T_LOST + 0.4), wt_="Black")
    cap(c, "MOST LOST AT THE POLE", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_lines), (S[2] - 0.04, sc_wander), (S[3] - 0.04, sc_dip),
          (S[4] - 0.04, sc_drift), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_DOWN, "drop"), (S[1] - 0.04, "cut"), (T_DIVE, "ding"), (S[2] - 0.04, "cut"),
         (T_WANDER, "no"), (S[3] - 0.04, "cut"), (T_90, "ding2"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_LOST, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "Dm"), (S[3], S[4], "F"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_DIP, T_90), hush=(T_WANDER - 0.05, T_WANDER + 0.4),
    sheet=[0.05, T_DOWN + 0.6, T_DIVE + 0.6, T_SIDE + 0.5, T_WANDER + 0.6, T_90 + 0.5, T_DOZ + 0.7, T_LOST + 0.5])
