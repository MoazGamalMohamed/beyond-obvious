# -*- coding: utf-8 -*-
"""WL-235 "Why Is There a Giant Hexagon on Saturn?" — Feb 4 2027, A slot. Neon kit episode.

Spine: hook (a perfect six-sided shape on Saturn) -> it's a storm locked over the north pole -> scale (two
Earths across) -> question (how does a storm make straight edges?) -> why (a jet stream bent into six by the
planet's spin) -> value (spin fluid in a lab and the same polygon appears). Follow nudge + UP NEXT by the kit.
"""
SPEC = {
    "id": "WL-235", "slug": "saturn-hexagon",
    "title": "Why Is There a Giant Hexagon on Saturn?",
    "lines": [
        "There's a giant hexagon on Saturn. A perfect six-sided shape.",
        "It's a storm, locked over the north pole, and it is huge.",
        "You could line up two whole Earths across it.",
        "So how does a storm make straight edges and sharp corners?",
        "It's a jet stream, a river of wind, bent into six by the planet's spin.",
        "Spin a bowl of fluid in the lab, and you get the same polygon.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Saturn's north-polar hexagon: a persistent hexagonal jet-stream pattern ~29,000 km across (NASA Cassini, 2013; first seen by Voyager 1981)",
        "Earth diameter ~12,742 km, so the hexagon spans a bit over two Earths; it rotates with the planet",
        "Rotating-tank lab experiments reproduce polygonal jets, supporting the jet-stream explanation (Barbosa Aguiar et al., Icarus 2010)",
    ],
    "next_tease": "A FLASHLIGHT AT LIGHT SPEED?",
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
T_HEX = CW("hexagon", 0.0, S[0] + 0.4)
T_SIX = CW("six", S[0], S[0] + 1.8)
T_POLE = CW("pole", S[1], S[1] + 0.8)
T_HUGE = CW("huge", S[1], S[1] + 1.6)
T_EARTHS = CW("earths", S[2], S[2] + 1.2)
T_EDGES = CW("edges", S[3], S[3] + 1.2)
T_JET = CW("jet", S[4], S[4] + 0.2)
T_SPIN = CW("spin", S[4], S[4] + 2.6)
T_BOWL = CW("bowl", S[5], S[5] + 0.6)
T_POLY = CW("polygon", S[5], S[5] + 2.0)

SAT = (226, 198, 140)
RING = (200, 180, 150)
WIND = CYAN


# ------------------------------------------------------------------ local props
def hexagon(c, cx, cy, r, t, a=1.0, spin=0.0, color=WIND, w=8, fillc=None):
    pts = [(cx + r * math.cos(math.radians(60 * i - 90 + spin)), cy + r * math.sin(math.radians(60 * i - 90 + spin))) for i in range(6)]
    p = poly(*pts)
    if fillc is not None: fill(c, p, fillc, 0.3 * a)
    stroke(c, p, color, w, a, 0.9)
    return pts


def saturn(c, cx, cy, r, t, a=1.0, hexa=0.0):
    glow_blob(c, cx, cy, r * 1.8, SAT, 0.2 * a)
    # rings (two ellipses behind + in front, split by the body)
    for rr, al in ((r * 2.0, 0.8), (r * 1.6, 0.5)):
        c.save(); c.translate(cx, cy); c.rotate(-16)
        ov = skia.Path(); ov.addOval(skia.Rect.MakeLTRB(-rr, -rr * 0.3, rr, rr * 0.3))
        stroke(c, ov, RING, 7, al * a, 0.6); c.restore()
    c.save(); cl = skia.Path(); cl.addCircle(cx, cy, r); c.clipPath(cl, doAntiAlias=True)
    for i in range(7):                                    # banded body
        yy = cy - r + i * 2 * r / 7
        cc = SAT if i % 2 else (206, 176, 120)
        c.drawRect(skia.Rect.MakeLTRB(cx - r, yy, cx + r, yy + 2 * r / 7 + 2), skia.Paint(Color=col(cc, a)))
    c.restore()
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Style=skia.Paint.kStroke_Style, StrokeWidth=5,
                                       Color=col((245, 225, 170), a)))
    if hexa > 0:                                          # the polar hexagon sits at the top
        hexagon(c, cx, cy - r * 0.62, r * 0.42 * hexa, t, a * hexa, spin=t * 8, color=WIND, w=6)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.06 * seg(t, 0, S[1]), W / 2, 760, punch(t, 0.02, 10, 0.4) + punch(t, T_HEX, 14, 0.35), t):
        saturn(c, W / 2, 900, 300, t, 1.0, hexa=eout(seg(t, T_HEX, T_HEX + 0.6)))
        if t >= T_HEX:
            ring(c, W / 2, 900 - 300 * 0.62, t, T_HEX, 260, WIND, 0.6)
    cap(c, "A HEXAGON ON SATURN", t, S[0] + 0.1, T_SIX - 0.1, 300, 92, WIND)
    cap(c, "SIX PERFECT SIDES", t, T_SIX, S[1] - 0.08, 300, 100, GOLD)


def sc_scale(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[1], S[3]), W / 2, 980, punch(t, T_EARTHS, 14, 0.3), t):
        pts = hexagon(c, W / 2, 940, 420, t, 1.0, spin=t * 6, color=WIND, w=8, fillc=(30, 50, 80))
        ek = seg(t, T_EARTHS, T_EARTHS + 0.5)
        if ek > 0:                                        # two Earths dropped in, side by side
            for ex in (W / 2 - 150, W / 2 + 150):
                c.drawCircle(ex, 940, 140 * ek, skia.Paint(AntiAlias=True, Color=col((70, 140, 200), 0.9 * ek)))
                stroke(c, circle(ex, 940, 140 * ek), CYAN, 4, ek, 0.8)
            text(c, "EARTH", W / 2 - 150, 940, 36, WHITE, ek, wt_="ExtraBold")
            text(c, "EARTH", W / 2 + 150, 940, 36, WHITE, ek, wt_="ExtraBold")
    cap(c, "LOCKED OVER THE POLE", t, S[1], T_EARTHS - 0.1, 300, 92)
    cap(c, "TWO EARTHS WIDE", t, T_EARTHS, S[3] - 0.08, 300, 104, GOLD)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_JET, 14, 0.3), t):
        pts = hexagon(c, W / 2, 940, 420, t, 1.0, spin=0, color=WHITE, w=6)
        jk = seg(t, T_JET, T_JET + 0.5)
        if jk > 0:                                        # wind flowing ALONG the six sides = the jet stream
            for i in range(6):
                a0 = pts[i]; a1 = pts[(i + 1) % 6]
                for d in range(3):
                    ph = (t * 0.5 + i / 6 + d / 3) % 1.0
                    px = lerp(a0[0], a1[0], ph); py = lerp(a0[1], a1[1], ph)
                    ux, uy = (a1[0] - a0[0]), (a1[1] - a0[1]); L = math.hypot(ux, uy)
                    c.drawCircle(px, py, 8 * jk, skia.Paint(AntiAlias=True, Color=col(WIND, 0.8 * jk)))
        text(c, "JET STREAM", W / 2, 940, 56, WIND, seg(t, T_SPIN, T_SPIN + 0.4), wt_="ExtraBold")
    cap(c, "HOW SO STRAIGHT?", t, S[3], T_JET - 0.1, 300, 104, GOLD)
    cap(c, "WIND BENT BY THE SPIN", t, T_JET, S[5] - 0.08, 300, 96, WIND)


def sc_lab(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.05 * seg(t, S[5], END), W / 2, 980, punch(t, T_POLY, 14, 0.3), t):
        # a spinning bowl of fluid, a hexagon forming inside
        stroke(c, circle(W / 2, 940, 360), DIM, 6, 1.0, 0.7)
        for i in range(10):
            ang = t * 1.5 + i / 10 * 2 * math.pi
            c.drawCircle(W / 2 + math.cos(ang) * 300, 940 + math.sin(ang) * 300, 6, skia.Paint(AntiAlias=True, Color=col(WIND, 0.5)))
        hk = eout(seg(t, T_BOWL, T_POLY + 0.3))
        hexagon(c, W / 2, 940, 240 * hk, t, hk, spin=t * 10, color=GOLD, w=7, fillc=(40, 46, 30))
        for ang in range(0, 360, 45):                     # it's spinning
            aa = math.radians(ang + t * 60)
            stroke(c, line((W / 2 + math.cos(aa) * 370, 940 + math.sin(aa) * 370),
                           (W / 2 + math.cos(aa) * 400, 940 + math.sin(aa) * 400)), WIND, 4, 0.5, 0.7)
    cap(c, "THE LAB MAKES ONE TOO", t, S[5], T_POLY - 0.1, 300, 92)
    cap(c, "JUST ADD SPIN", t, T_POLY, T_NEXT - 0.1 if TEASE else END, 300, 104, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_scale), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_lab)]


def cues():
    c = [(0.02, "open"), (T_HEX, "ding"), (T_SIX, "ding2"), (S[1] - 0.04, "cut"), (T_EARTHS, "pick"),
         (S[3] - 0.04, "cut"), (T_JET, "pick"), (S[5] - 0.04, "cut"), (T_POLY, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "G"), (S[5], END + 1, "Am")],
    riser=None, hush=None,
    sheet=[0.0, T_HEX + 0.5, T_SIX + 0.3, S[1] + 0.4, T_EARTHS + 0.5, S[3] + 0.4, T_JET + 0.5,
           S[5] + 0.4, T_BOWL + 0.6, T_POLY + 0.3])
