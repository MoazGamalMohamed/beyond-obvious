# -*- coding: utf-8 -*-
"""WL-251 "Why Does the Caspian Count as the World's Largest Lake?" — Feb 12 2027, A slot. Neon kit episode.

Spine: hook (on the map it's a 'sea' - but the Caspian is really a lake) -> fact (the largest lake on
Earth, bigger than all of Germany) -> it beats the next-biggest lake, Superior, more than four times over
-> why 'sea'? it is wide and salty, like one -> yet no river carries it to the ocean, and landlocked water
is a lake -> value (the biggest lake in the world, hiding behind the wrong name). Follow + UP NEXT.
Named concept: endorheic (closed) basin; a lake is defined by being landlocked, not by size or saltiness.
Caspian area ~371,000 km^2 (> Germany 357,000); Lake Superior ~82,100 km^2 -> ratio ~4.5x; salinity ~1.2%
(about a third of the ocean's 3.5%); the Volga flows IN, nothing flows out to the world ocean.
"""
SPEC = {
    "id": "WL-251", "slug": "caspian-lake",
    "title": "Why Does the Caspian Count as the World's Largest Lake?",
    "lines": [
        "On the map it is labelled a sea. But the Caspian is really a lake.",
        "It is the largest lake on Earth, wider than all of Germany.",
        "It beats the next biggest lake, Superior, more than four times over.",
        "So why call it a sea? It is broad and salty, just like one.",
        "Yet no river carries it out to the ocean, and landlocked water is a lake.",
        "The biggest lake in the world, hiding behind the wrong name.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.32, 0.34, 0.32, 0.32, 0.32, 0.34],
    "speed": 0.95,
    "sources": [
        "Caspian: world's largest inland water body, area ~371,000 km^2 (> Germany's ~357,000 km^2)",
        "Lake Superior ~82,100 km^2 -> Caspian is ~4.5x its area (the next-largest true lake)",
        "Called a 'sea' because it is large and brackish (~1.2% salinity, ~1/3 of ocean's 3.5%)",
        "Endorheic basin: the Volga and others flow IN; there is no outlet to the world ocean",
        "Definition: a lake is landlocked standing water; size and saltiness don't make a sea",
    ],
    "next_tease": "ALL PLANETS FIT TO THE MOON?",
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
T_SEA = CW("sea", S[0], S[0] + 0.6)
T_LAKE = CW("lake", S[0], S[0] + 1.9)
T_LARGE = CW("largest", S[1], S[1] + 0.6)
T_GERM = CW("Germany", S[1], S[1] + 1.8)
T_SUP = CW("Superior", S[2], S[2] + 1.2)
T_FOUR = CW("times", S[2], S[2] + 1.9)
T_SALT = CW("salty", S[3], S[3] + 1.4)
T_RIVER = CW("river", S[4], S[4] + 0.6)
T_LAND = CW("landlocked", S[4], S[4] + 2.0)
T_HIDE = CW("hiding", S[5], S[5] + 1.0)

WATERC = (60, 150, 210)
WATERF = (18, 60, 100)
SALTC = (230, 235, 245)
LANDC = (40, 60, 44)


# ------------------------------------------------------------------ local props
def blob(c, cx, cy, sx, sy, seed, a=1.0, fillc=WATERF, edgec=WATERC):
    """A lake-shaped closed blob; sx,sy set its extent so two blobs can be drawn to the same scale."""
    import random as _r
    rnd = _r.Random(seed)
    n = 14; pts = []
    for i in range(n):
        ang = i * 2 * math.pi / n
        rr = 0.80 + 0.28 * rnd.random()
        pts.append((cx + math.cos(ang) * sx * rr, cy + math.sin(ang) * sy * rr))
    p = skia.Path(); p.moveTo(*pts[0])
    for i in range(n):
        a0 = pts[i]; a1 = pts[(i + 1) % n]
        mx, my = (a0[0] + a1[0]) / 2, (a0[1] + a1[1]) / 2
        p.quadTo(a0[0], a0[1], mx, my)
    p.close()
    fill(c, p, fillc, 0.92 * a); stroke(c, p, edgec, 5, a, 0.9)
    return p


def rivers_in(c, cx, cy, sx, sy, t, a=1.0):
    """Short arrows pointing INTO the basin (feed, no outflow)."""
    for ang in (-2.4, -1.5, 2.6):
        ex = cx + math.cos(ang) * sx * 1.05; ey = cy + math.sin(ang) * sy * 1.05
        bx = cx + math.cos(ang) * sx * 1.55; by = cy + math.sin(ang) * sy * 1.55
        stroke(c, line((bx, by), (ex, ey)), WATERC, 5, a, 0.8)
        hx, hy = ex + math.cos(ang) * sx * 0.12, ey + math.sin(ang) * sy * 0.12
        for d in (ang + 2.5, ang - 2.5):
            stroke(c, line((ex, ey), (ex + math.cos(d) * 22, ey + math.sin(d) * 22)), WATERC, 5, a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_LAKE, 14, 0.4), t):
        blob(c, W / 2, 1000, 210, 320, 7, 1.0)                       # the Caspian: tall, narrow
        # the label on the map: "CASPIAN  SEA" -> SEA struck, LAKE stamped
        text(c, "CASPIAN", W / 2, 640, 70, WHITE, seg(t, S[0] + 0.1, S[0] + 0.5), wt_="Black")
        if t >= T_SEA:
            sx = seg(t, T_SEA, T_SEA + 0.3); lk = seg(t, T_LAKE, T_LAKE + 0.4)
            text(c, "SEA", W / 2 - 150, 730, 60, DIM if lk > 0 else WATERC, sx, wt_="Black")
            if lk > 0:
                stroke(c, line((W / 2 - 230, 730), (W / 2 - 70, 730)), RED, 6, lk, 0.9)
                text(c, "LAKE", W / 2 + 120, 730, 60, CYAN, lk, wt_="Black")
    cap(c, "THE MAP SAYS SEA...", t, S[0] + 0.1, T_LAKE - 0.1, 300, 92, WHITE)
    cap(c, "...BUT IT'S REALLY A LAKE", t, T_LAKE, S[1] - 0.08, 300, 84, CYAN)


def sc_scale(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FOUR, 14, 0.35), t):
        # to scale: Caspian ~4.5x Superior's area -> linear ~2.1x. Same unit for both blobs.
        u = 1.0  # px scale factor
        blob(c, 360, 980, 150 * u, 230 * u, 7, 1.0)                  # Caspian (tall)
        text(c, "CASPIAN", 360, 1280, 44, CYAN, seg(t, T_LARGE, T_LARGE + 0.4), wt_="ExtraBold")
        sk = seg(t, T_SUP, T_SUP + 0.5)
        if sk > 0:
            blob(c, 820, 1030, 150 * u / 2.12, 230 * u / 2.12, 19, sk, (40, 46, 70), (120, 150, 200))  # Superior (E-W-ish, 4.5x smaller area)
            text(c, "SUPERIOR", 820, 1150, 38, (150, 180, 220), sk, wt_="ExtraBold")
        if t >= T_FOUR:
            text(c, "4.5x BIGGER", 820, 760, 54, WHITE, seg(t, T_FOUR, T_FOUR + 0.4), wt_="Black")
    cap(c, "THE LARGEST LAKE ON EARTH", t, S[1], T_SUP - 0.1, 300, 80, WHITE)
    cap(c, "NEXT BIGGEST? NOT CLOSE", t, T_SUP, S[3] - 0.08, 300, 82, CYAN)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_LAND, 14, 0.4), t):
        bx, by, sx, sy = W / 2, 1000, 175, 265
        blob(c, bx, by, sx, sy, 7, 1.0)
        if t >= T_SALT and t < S[4]:                                 # salty + broad, 'like a sea'
            for i, (dx, dy) in enumerate([(-60, -80), (40, -30), (-20, 60), (70, 90), (-80, 30)]):
                r = 7 + 3 * (i % 2)
                poly_pts = [(bx + dx + math.cos(k * math.pi / 2) * r, by + dy + math.sin(k * math.pi / 2) * r) for k in range(4)]
                fill(c, (lambda pp: (pp.moveTo(*poly_pts[0]), [pp.lineTo(*q) for q in poly_pts[1:]], pp.close(), pp)[-1])(skia.Path()), SALTC, 0.85 * seg(t, T_SALT, T_SALT + 0.4))
            text(c, "SALTY, BROAD", bx, by + sy + 110, 40, SALTC, seg(t, T_SALT, T_SALT + 0.4), wt_="ExtraBold")
        if t >= S[4]:
            rivers_in(c, bx, by, sx, sy, t, 1.0)
            # a blocked path to a far-off ocean
            ox = W - 120
            stroke(c, line((bx + sx + 30, by - 160), (ox - 40, by - 160)), DIM, 5, seg(t, S[4], S[4] + 0.4), 0.6)
            stroke(c, line((ox - 140, by - 220), (ox - 60, by - 100)), RED, 8, seg(t, T_LAND, T_LAND + 0.3), 0.9)
            stroke(c, line((ox - 140, by - 100), (ox - 60, by - 220)), RED, 8, seg(t, T_LAND, T_LAND + 0.3), 0.9)
            text(c, "NO PATH TO THE OCEAN", bx, by + sy + 110, 44, RED, seg(t, T_LAND, T_LAND + 0.4), wt_="Black")
    cap(c, "BROAD AND SALTY, LIKE A SEA", t, S[3], T_RIVER - 0.1, 300, 76, SALTC)
    cap(c, "BUT LANDLOCKED = A LAKE", t, T_RIVER, S[5] - 0.08, 300, 84, RED)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_HIDE, 14, 0.35), t):
        blob(c, W / 2, 1010, 200, 300, 7, 1.0)
        if t >= T_HIDE:
            text(c, "WORLD'S LARGEST LAKE", W / 2, 640, 56, CYAN, seg(t, T_HIDE, T_HIDE + 0.4), wt_="Black")
    cap(c, "THE WRONG NAME...", t, S[5], T_HIDE - 0.1, 300, 96, WHITE)
    cap(c, "...ON THE BIGGEST LAKE ALIVE", t, T_HIDE, T_NEXT - 0.1 if TEASE else END, 300, 72, CYAN)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_scale), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_LAKE, "ding"), (S[1] - 0.04, "cut"), (T_SUP, "whoosh"), (T_FOUR, "land"),
         (S[3] - 0.04, "cut"), (T_LAND, "ding"), (S[5] - 0.04, "cut"), (T_HIDE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_SUP - 0.3, T_FOUR + 0.2), hush=(T_LAND - 0.1, T_LAND + 0.4),
    sheet=[0.0, T_SEA + 0.4, T_LAKE + 0.4, S[1] + 0.3, T_SUP + 0.4, T_FOUR + 0.4,
           S[3] + 0.4, T_LAND + 0.4, S[5] + 0.3, T_HIDE + 0.4])
