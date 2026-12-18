# -*- coding: utf-8 -*-
"""WL-260 "What If You Stood in Saturn's Rings?" — Feb 16 2027, B slot. Neon kit episode.

Spine: hook (Saturn's rings look like a solid glowing band) -> fact (fly in and you could float between the
pieces) -> they're countless chunks of ice, from snowballs to houses -> spread across ~280,000 km of width
-> yet the whole sheet is only about ten metres thick -> value (a band wider than most planets, thinner
than a house). Follow + UP NEXT. Source: NASA Cassini. Ring particles are mostly water ice, mm to ~10 m;
main rings span ~280,000 km edge to edge but average only ~10 m thick (a width:thickness ratio ~ 10^7).
"""
SPEC = {
    "id": "WL-260", "slug": "saturn-rings",
    "title": "What If You Stood in Saturn's Rings?",
    "lines": [
        "Saturn's rings look like one solid, glowing band.",
        "But fly in close and you could float right between the pieces.",
        "They are countless chunks of ice, from snowballs to houses.",
        "The band spreads across two hundred eighty thousand kilometers.",
        "Yet the whole sheet is only about ten meters thick.",
        "A band wider than most planets, and thinner than a house.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Saturn's rings are not solid: countless orbiting particles with gaps between them (NASA Cassini)",
        "Mostly water ice; sizes from dust/snowballs to ~house-sized boulders (up to ~10 m)",
        "Main rings span ~280,000 km edge to edge but average only ~10 m thick",
        "Width:thickness ratio ~10^7 -- a sheet far wider than planets yet thinner than a house",
    ],
    "next_tease": "HOW BRITAIN LOST 11 DAYS?",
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
T_BAND = CW("band", S[0], S[0] + 1.3)
T_FLOAT = CW("float", S[1], S[1] + 1.2)
T_PIECES = CW("pieces", S[1], S[1] + 1.8)
T_ICE = CW("ice", S[2], S[2] + 0.8)
T_HOUSES = CW("houses", S[2], S[2] + 1.9)
T_WIDE = CW("spreads", S[3], S[3] + 0.9)
T_THIN = CW("thick", S[4], S[4] + 1.5)
T_WIDER = CW("wider", S[5], S[5] + 0.7)
T_THINNER = CW("thinner", S[5], S[5] + 1.6)

ICEC = (205, 235, 250)
ICED = (140, 190, 220)
SATC = (225, 200, 150)
RINGC = (210, 200, 185)


# ------------------------------------------------------------------ local props
def saturn(c, x, y, r, t, a=1.0, edge=False):
    glow_blob(c, x, y, r * 1.6, SATC, 0.18 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(SATC, a)))
    stroke(c, circle(x, y, r), (200, 175, 125), 3, a, 0.5)
    for i in range(3):                                                           # bands
        yy = y - r * 0.4 + i * r * 0.4
        stroke(c, line((x - r * 0.9, yy), (x + r * 0.9, yy)), (205, 180, 130), 4, a, 0.3)
    if edge:
        stroke(c, line((x - r * 2.4, y), (x + r * 2.4, y)), RINGC, 4, a, 0.9)    # rings edge-on: a line
    else:
        for rr, w in ((2.3, 10), (2.0, 14), (1.65, 8)):
            rp = skia.Path(); rp.addOval(skia.Rect.MakeLTRB(x - r * rr, y - r * rr * 0.34, x + r * rr, y + r * rr * 0.34))
            stroke(c, rp, RINGC, w, a, 0.8)


def ice_chunk(c, x, y, s, seed, a=1.0):
    import random as _r
    rnd = _r.Random(seed); n = 7; p = skia.Path()
    for i in range(n):
        ang = i * 2 * math.pi / n; rr = s * (0.7 + 0.4 * rnd.random())
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * rr, y + math.sin(ang) * rr)
    p.close()
    fill(c, p, ICEC, 0.92 * a); stroke(c, p, ICED, 3, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_BAND, 12, 0.3), t):
        saturn(c, W / 2, 980, 190, t, 1.0)
        if t >= T_BAND:
            text(c, "LOOKS SOLID", W / 2, 1420, 46, RINGC, seg(t, T_BAND, T_BAND + 0.4), wt_="Black")
    cap(c, "SATURN'S RINGS LOOK SOLID", t, S[0] + 0.1, S[1] - 0.08, 300, 76, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FLOAT, 12, 0.3) + punch(t, T_HOUSES, 12, 0.3), t):
        # zoomed in: ice boulders with gaps, a tiny person floating among them
        chunks = [(260, 760, 70, 1), (520, 640, 40, 2), (820, 820, 95, 3), (360, 1180, 55, 4),
                  (720, 1240, 120, 5), (900, 1120, 48, 6), (180, 1020, 38, 7), (560, 980, 30, 8)]
        for (cx, cy, cs, sd) in chunks:
            ice_chunk(c, cx, cy, cs, sd, seg(t, S[1], S[1] + 0.5))
        if t >= T_FLOAT:
            N.character(c, 540, 1000, 0.5, t, seg(t, T_FLOAT, T_FLOAT + 0.4))     # person floating between
        if t >= T_HOUSES:
            text(c, "SNOWBALL → HOUSE-SIZED ICE", W / 2, 1440, 40, ICEC, seg(t, T_HOUSES, T_HOUSES + 0.4), wt_="Black")
    cap(c, "FLOAT BETWEEN THE PIECES", t, S[1], T_HOUSES - 0.1, 300, 82, ICEC)
    cap(c, "CHUNKS OF ICE, BIG AND SMALL", t, T_HOUSES, S[3] - 0.08, 300, 68, ICEC)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_THIN, 16, 0.4), t):
        # edge-on: the rings as a razor-thin line; width vs thickness to scale (ratio ~10^7)
        saturn(c, 280, 980, 120, t, 1.0, edge=True)
        stroke(c, line((W / 2 - 440, 980), (W / 2 + 460, 980)), RINGC, 3, 1.0, 0.9)
        if t >= T_WIDE:
            text(c, "280,000 km WIDE", W / 2 + 40, 900, 44, WHITE, seg(t, T_WIDE, T_WIDE + 0.4), wt_="Black")
        if t >= T_THIN:
            text(c, "~10 m THICK", W / 2 + 40, 1080, 48, GOLD, seg(t, T_THIN, T_THIN + 0.4), wt_="Black")
            text(c, "(a sheet thinner than a house)", W / 2 + 40, 1140, 32, DIM, seg(t, T_THIN, T_THIN + 0.4), wt_="ExtraBold")
    cap(c, "A BAND SPREAD VAST AND WIDE", t, S[3], T_THIN - 0.1, 300, 68, WHITE)
    cap(c, "BUT ALMOST NO THICKNESS", t, T_THIN, S[5] - 0.08, 300, 74, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_THINNER, 14, 0.35), t):
        saturn(c, W / 2, 980, 180, t, 1.0)
        if t >= T_WIDER:
            text(c, "WIDER THAN PLANETS", W / 2, 640, 46, RINGC, seg(t, T_WIDER, T_WIDER + 0.4), wt_="Black")
        if t >= T_THINNER:
            text(c, "THINNER THAN A HOUSE", W / 2, 1420, 46, GOLD, seg(t, T_THINNER, T_THINNER + 0.4), wt_="Black")
    cap(c, "WIDER THAN PLANETS...", t, S[5], T_THINNER - 0.1, 300, 80, WHITE)
    cap(c, "...THINNER THAN A HOUSE", t, T_THINNER, T_NEXT - 0.1 if TEASE else END, 300, 76, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BAND, "ding"), (S[1] - 0.04, "cut"), (T_FLOAT, "whoosh"), (S[3] - 0.04, "cut"),
         (T_THIN, "land"), (S[5] - 0.04, "cut"), (T_THINNER, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_FLOAT - 0.3, T_FLOAT + 0.3), hush=(T_THIN - 0.1, T_THIN + 0.4),
    sheet=[0.0, T_BAND + 0.4, S[1] + 0.3, T_FLOAT + 0.4, T_HOUSES + 0.4, S[3] + 0.3,
           T_WIDE + 0.4, T_THIN + 0.4, S[5] + 0.3, T_THINNER + 0.4])
