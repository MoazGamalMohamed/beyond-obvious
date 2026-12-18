# -*- coding: utf-8 -*-
"""WL-231 "Why Does the Nile Flow North?" — Feb 2 2027, A slot. Neon kit episode.

Spine: hook (the Nile flows north, "up" the map) -> question (why the "wrong" way?) -> why (rivers follow
gravity, not the map -> downhill) -> the reason (Africa is higher in the south than the north, so downhill = north)
-> value (north was never "up"; it's a direction we drew on a page). Follow nudge + UP NEXT handled by the kit.
"""
SPEC = {
    "id": "WL-231", "slug": "nile-north",
    "title": "Why Does the Nile Flow North?",
    "lines": [
        "The Nile flows north, up the map, from deep in Africa to the sea.",
        "So why does it run the wrong way?",
        "Because rivers don't follow the map. They follow gravity, downhill.",
        "And Africa is simply higher in the south than it is in the north.",
        "The water just rolls downhill, which here happens to be north.",
        "North was never up. It's only a direction we drew on a page.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "The Nile flows ~6,650 km generally south-to-north into the Mediterranean (USGS; encyclopaedic geography)",
        "Headwaters in the East African highlands / Lake Victoria basin ~1,130 m; Mediterranean outlet at sea level",
        "Water flows down the gravitational gradient regardless of map orientation; 'north = up' is a cartographic convention",
    ],
    "next_tease": "WHAT IF YOU FELL INTO JUPITER?",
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
T_NILE = CW("nile", 0.0, S[0] + 0.3)
T_NORTH1 = CW("north", S[0], S[0] + 0.7)
T_WRONG = CW("wrong", S[1], S[1] + 0.7)
T_GRAV = CW("gravity", S[2], S[2] + 1.6)
T_DOWN1 = CW("downhill", S[2], S[2] + 2.0)
T_HIGHER = CW("higher", S[3], S[3] + 1.0)
T_SOUTH = CW("south", S[3], S[3] + 1.6)
T_ROLL = CW("rolls", S[4], S[4] + 0.6)
T_NORTH2 = CW("north", S[4] + 1.0, S[4] + 2.0)
T_UP = CW("up", S[5], S[5] + 0.6)
T_PAGE = CW("page", S[5], S[5] + 2.2)

RIVER = CYAN
LAND = (90, 150, 110)
HIGH = GOLD


# ------------------------------------------------------------------ local props
def compass(c, x, y, r, t, spin=0.0, a=1.0):
    stroke(c, circle(x, y, r), WHITE, 5, a, 0.9)
    for lab, ang in (("N", -90), ("S", 90), ("E", 0), ("W", 180)):
        aa = math.radians(ang + spin)
        text(c, lab, x + math.cos(aa) * (r + 34), y + math.sin(aa) * (r + 34), 44,
             HIGH if lab == "N" else DIM, a, wt_="ExtraBold")
    aa = math.radians(-90 + spin)
    p = poly((x, y - r * 0.7), (x - 14, y), (x, y + r * 0.2), (x + 14, y))
    c.save(); c.translate(x, y); c.rotate(spin); c.translate(-x, -y)
    fill(c, p, RED, a); c.restore()


def mapframe(c, t, a=1.0):
    """a map panel with a wiggly Nile running bottom(Africa) -> top(sea), flow dots moving UP"""
    x0, y0, w, h = 260, 360, 560, 1080
    rr = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x0, y0, w, h), 28, 28)
    p = skia.Path(); p.addRRect(rr); fill(c, p, (18, 24, 56), 0.75 * a); stroke(c, p, DIM, 4, 0.8 * a, 0.7)
    # the river
    riv = skia.Path(); cx = x0 + w / 2
    pts = [(cx + 70 * math.sin(i * 0.9), y0 + h - 40 - i * (h - 80) / 9) for i in range(10)]
    riv.moveTo(*pts[0])
    for i in range(1, 10): riv.lineTo(*pts[i])
    stroke(c, riv, RIVER, 12, a, 0.9)
    # flow dots travel UP the river
    for i in range(7):
        ph = (t * 0.33 + i / 7) % 1.0
        idx = ph * 9; lo = int(idx); fr = idx - lo
        if lo >= 9: continue
        px = lerp(pts[lo][0], pts[lo + 1][0], fr); py = lerp(pts[lo][1], pts[lo + 1][1], fr)
        c.drawCircle(px, py, 9, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.9 * a)))
    text(c, "AFRICA", cx, y0 + h - 2, 40, DIM, 0.8 * a, wt_="ExtraBold")
    text(c, "SEA", cx, y0 + 40, 40, DIM, 0.8 * a, wt_="ExtraBold")


def terrain(c, t, k, a=1.0):
    """side profile: land HIGH in the south (left) sloping DOWN to sea level in the north (right)"""
    x0, x1 = 150, 930; ytop = 740; ybot = 1300
    # sloping land surface (south high -> north low)
    surf = [(x0, ytop), (x0 + 240, ytop + 90), (x0 + 480, ytop + 320), (x1, ybot - 40)]
    land = skia.Path(); land.moveTo(x0, H)
    land.lineTo(*surf[0])
    for pnt in surf[1:]: land.lineTo(*pnt)
    land.lineTo(x1, H); land.close()
    fill(c, land, LAND, 0.4 * a);
    sp = skia.Path(); sp.moveTo(*surf[0])
    for pnt in surf[1:]: sp.lineTo(*pnt)
    stroke(c, sp, LAND, 6, a, 0.8)
    # sea at the north end
    sea = skia.Path(); sea.addRect(skia.Rect.MakeLTRB(x1 - 120, ybot - 40, x1 + 60, ybot + 40))
    fill(c, sea, RIVER, 0.5 * a)
    text(c, "SOUTH", x0 + 90, ytop - 40, 44, HIGH, a, wt_="ExtraBold")
    text(c, "NORTH", x1 - 40, ybot - 120, 44, RIVER, a, wt_="ExtraBold")
    text(c, "HIGH", x0 + 90, ytop + 8, 34, HIGH, a)
    text(c, "SEA LEVEL", x1 - 20, ybot + 72, 34, RIVER, a)
    # a water drop rolling DOWN the slope (south -> north) as k advances
    if k > 0:
        kk = eout(clamp(k))
        idx = kk * 3
        lo = min(int(idx), 2); fr = idx - lo
        dx = lerp(surf[lo][0], surf[lo + 1][0], fr); dy = lerp(surf[lo][1], surf[lo + 1][1], fr) - 22
        glow_blob(c, dx, dy, 60, RIVER, 0.5 * a)
        c.drawCircle(dx, dy, 24, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, 0, S[1]), W / 2, 900, punch(t, 0.02, 10, 0.4) + punch(t, T_NORTH1, 14, 0.35), t):
        mapframe(c, t)
        compass(c, 860, 480, 70, t)
        nk = seg(t, T_NORTH1, T_NORTH1 + 0.4)
        if nk > 0:                                   # a big arrow UP alongside the river
            ax = 540
            stroke(c, line((ax, 1360), (ax, 520)), HIGH, 9, nk, 0.9)
            p = poly((ax - 34, 560), (ax, 500), (ax + 34, 560))
            stroke(c, p, HIGH, 9, nk, 0.9)
    cap(c, "THE NILE FLOWS NORTH", t, S[0] + 0.1, T_WRONG - 0.1, 300, 96, RIVER)
    cap(c, "...THE WRONG WAY?", t, T_WRONG, S[2] - 0.08, 300, 100, RED)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[2], S[3]), W / 2, 980, punch(t, T_GRAV, 14, 0.3), t):
        terrain(c, t, 0.0)
        gk = seg(t, T_GRAV, T_GRAV + 0.5)
        if gk > 0:                                   # gravity points down
            gx = W / 2
            stroke(c, line((gx, 820), (gx, 1020)), HIG := HIGH, 7, gk, 0.9)
            text(c, "GRAVITY", gx, 760, 56, HIGH, seg(t, T_GRAV + 0.1, T_GRAV + 0.4), wt_="ExtraBold")
            p = poly((gx - 22, 980), (gx, 1030), (gx + 22, 980)); stroke(c, p, HIGH, 7, gk, 0.9)
    cap(c, "RIVERS FOLLOW GRAVITY", t, S[2], T_DOWN1 - 0.1, 300, 92)
    cap(c, "NOT THE MAP", t, T_DOWN1, S[3] - 0.08, 300, 104, HIGH)


def sc_downhill(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_SOUTH, 12, 0.3) + punch(t, T_ROLL, 12, 0.3), t):
        terrain(c, t, seg(t, T_ROLL, S[5] - 0.2))
        hk = seg(t, T_HIGHER, T_HIGHER + 0.4)
        if hk > 0:                                   # the drop from south-high to north-low (clear of the SOUTH label)
            dim_arrow(c, 360, 880, 900, "DOWNHILL = NORTH", RIVER, seg(t, T_ROLL, T_ROLL + 0.6), px=56)
    cap(c, "AFRICA IS HIGHER IN THE SOUTH", t, S[3], T_ROLL - 0.1, 300, 76)
    cap(c, "SO DOWNHILL IS NORTH", t, T_ROLL, S[5] - 0.08, 300, 92, RIVER)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 900, punch(t, T_UP, 14, 0.3), t):
        spin = eout(seg(t, T_UP, T_UP + 0.8)) * 90   # the compass slowly turns: "up" is arbitrary
        compass(c, W / 2, 820, 150, t, spin=spin)
        if seg(t, T_UP, T_UP + 0.3) > 0:
            qmark(c, W / 2 + 230, 700, 90, t, seg(t, T_UP + 0.1, T_UP + 0.5), HIGH)
    cap(c, "NORTH ISN'T 'UP'", t, S[5], T_PAGE - 0.1, 300, 104, HIGH)
    cap(c, "JUST A LINE WE DREW", t, T_PAGE, T_NEXT - 0.1 if TEASE else END, 300, 96, RIVER)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_why), (S[3] - 0.04, sc_downhill), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_NORTH1, "ding"), (T_WRONG, "ask"), (S[2] - 0.04, "cut"), (T_GRAV, "drop"),
         (S[3] - 0.04, "cut"), (T_ROLL, "pick"), (S[5] - 0.04, "cut"), (T_UP, "ding2")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Em"), (S[2], S[3], "C"), (S[3], S[5], "G"), (S[5], END + 1, "Am")],
    riser=None, hush=(T_WRONG - 0.15, T_WRONG + 0.4),
    sheet=[0.0, T_NORTH1 + 0.4, T_WRONG + 0.3, S[2] + 0.4, T_GRAV + 0.4, S[3] + 0.4, T_ROLL + 0.4,
           S[5] + 0.3, T_UP + 0.5, T_PAGE + 0.3])
