# -*- coding: utf-8 -*-
"""WL-270 "What If You Could Feel Neutrinos?" — Feb 21 2027, B slot. Neon kit episode.

Spine: hook (trillions of ghost particles are flying through your body right now) -> fact (~100 trillion
pass through you every second) -> source (they stream from the Sun's core, straight through the Earth) ->
why (they almost never hit anything -- they barely feel matter) -> scale (one could cross a light-year of
lead and likely pass clean) -> value (you are flooded with them and never feel a thing). Follow + UP NEXT.
Source: Super-Kamiokande; solar neutrinos. ~6.5e10 solar neutrinos/cm^2/s -> ~1e14 through a human body/s.
"""
SPEC = {
    "id": "WL-270", "slug": "neutrinos",
    "title": "What If You Could Feel Neutrinos?",
    "lines": [
        "Right now, trillions of ghost particles are flying through your body.",
        "About 100 trillion of them pass through you every single second.",
        "They stream out of the Sun's core, and straight through the Earth.",
        "They almost never hit anything. They barely feel solid matter at all.",
        "One could cross a light-year of solid lead and likely come out clean.",
        "You are flooded with them every moment, and never feel a thing.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "~100 trillion (1e14) solar neutrinos pass through a human body every second",
        "They are produced by fusion in the Sun's core and pass straight through the Earth",
        "Neutrinos interact only via the weak force -- they almost never hit anything",
        "A neutrino could cross ~a light-year of lead with only ~50% odds of being stopped (Super-Kamiokande)",
    ],
    "next_tease": "IS A LIGHT-YEAR TIME?",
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
T_GHOST = CW("ghost", S[0], S[0] + 1.5)
T_TRIL = CW("trillion", S[1], S[1] + 1.3)
T_SUN = CW("Sun", S[2], S[2] + 1.2)
T_EARTH = CW("Earth", S[2], S[2] + 2.2)
T_HIT = CW("hit", S[3], S[3] + 1.2)
T_LEAD = CW("lead", S[4], S[4] + 1.5)
T_FLOOD = CW("flooded", S[5], S[5] + 0.9)

NU = (150, 230, 255)
LEADC = (120, 128, 150)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def nu_streaks(c, t, a=1.0, n=22, seed=270):
    import random as _r
    rnd = _r.Random(seed)
    for i in range(n):
        y0 = 500 + rnd.random() * 1000
        ph = (t * 0.9 + rnd.random()) % 1.0
        x0 = -40 + ph * (W + 80)
        stroke(c, line((x0, y0), (x0 + 60, y0 - 10)), NU, 3, a * 0.6, 0.4)


def person(c, x, y, s, t, a=1.0):
    c.drawCircle(x, y - s, s * 0.45, skia.Paint(AntiAlias=True, Color=col((245, 248, 252), a)))
    rrect(c, x, y + s * 0.2, s * 0.9, s * 1.5, s * 0.3, (245, 248, 252), 0.9 * a, True, 0, 0)


def sun_small(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 1.7, GOLD, 0.22 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))
    for i in range(10):
        import math as _m
        ang = i * _m.pi / 5
        stroke(c, line((x + _m.cos(ang) * r * 1.2, y + _m.sin(ang) * r * 1.2),
                       (x + _m.cos(ang) * r * 1.6, y + _m.sin(ang) * r * 1.6)), GOLD, 3, a, 0.4)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    person(c, W / 2, 1020, 150, t, seg(t, 0.15, 0.6))
    nu_streaks(c, t, seg(t, 0.3, 0.8))
    if t >= T_GHOST:
        text(c, "GHOST PARTICLES", W / 2, 700, 46, NU, seg(t, T_GHOST, T_GHOST + 0.4), wt_="Black")
        text(c, "PASSING RIGHT THROUGH YOU", W / 2, 1380, 32, DIM, seg(t, T_GHOST + 0.1, T_GHOST + 0.5), wt_="ExtraBold")
    cap(c, "GHOSTS FLY THROUGH YOU", t, 0.1, S[1] - 0.08, 300, 60, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    person(c, W / 2, 1060, 140, t, 1.0)
    nu_streaks(c, t, 1.0, n=30)
    if t >= T_TRIL:
        text(c, "~100,000,000,000,000", W / 2, 640, 44, NU, seg(t, T_TRIL, T_TRIL + 0.4), wt_="Black")
        text(c, "= 10¹⁴ EVERY SECOND", W / 2, 710, 36, WHITE, seg(t, T_TRIL + 0.15, T_TRIL + 0.55), wt_="Black")
    cap(c, "~100 TRILLION PER SECOND", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_source(c, t):
    stage(c, t, ground=False)
    sun_small(c, 230, 760, 90, t, seg(t, S[2] + 0.1, S[2] + 0.5))
    # earth
    if t >= T_EARTH - 0.3:
        c.drawCircle(820, 1120, 150, skia.Paint(AntiAlias=True, Color=col((70, 120, 200), seg(t, T_EARTH - 0.3, T_EARTH + 0.2))))
        stroke(c, circle(820, 1120, 150), (120, 170, 240), 3, seg(t, T_EARTH - 0.3, T_EARTH + 0.2), 0.3)
    if t >= T_SUN:
        a2 = seg(t, T_SUN, T_SUN + 0.5)
        for i in range(5):
            yy = 760 + (i - 2) * 50
            stroke(c, line((320, 760), (820, 1120 + (i - 2) * 40)), NU, 3, a2 * 0.6, 0.4, dash=[10, 12])
        text(c, "FROM THE SUN'S CORE", W / 2, 560, 38, GOLD, a2, wt_="Black")
    if t >= T_EARTH:
        text(c, "STRAIGHT THROUGH EARTH", W / 2, 1380, 36, NU, seg(t, T_EARTH, T_EARTH + 0.4), wt_="Black")
    cap(c, "STRAIGHT FROM THE SUN", t, S[2], S[3] - 0.08, 300, 56, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    # a thick lead wall; a neutrino passing clean through
    rrect(c, W / 2, 1000, 420, 520, 10, LEADC, 0.35 * seg(t, S[3] + 0.1, S[3] + 0.5), True, 0, 0)
    rrect(c, W / 2, 1000, 420, 520, 10, LEADC, seg(t, S[3] + 0.1, S[3] + 0.5), False, 3, 0.3)
    # atoms grid inside
    for ix in range(4):
        for iy in range(5):
            c.drawCircle(W / 2 - 150 + ix * 100, 790 + iy * 105, 16,
                         skia.Paint(AntiAlias=True, Color=col(LEADC, 0.6 * seg(t, S[3] + 0.1, S[3] + 0.5))))
    if t >= T_HIT:
        a2 = seg(t, T_HIT, T_LEAD + 0.3)
        xx = 120 + a2 * 840
        stroke(c, line((xx - 70, 1000), (xx, 1000)), NU, 4, 1.0, 0.5)
        c.drawCircle(xx, 1000, 8, skia.Paint(AntiAlias=True, Color=col(NU, 1.0)))
        text(c, "PASSES CLEAN THROUGH", W / 2, 640, 36, NU, seg(t, T_HIT, T_HIT + 0.4), wt_="Black")
    if t >= T_LEAD:
        text(c, "A LIGHT-YEAR OF LEAD:", W / 2, 1360, 32, WHITE, seg(t, T_LEAD, T_LEAD + 0.4), wt_="ExtraBold")
        text(c, "~50% CHANCE TO STOP ONE", W / 2, 1420, 36, GOLD, seg(t, T_LEAD + 0.1, T_LEAD + 0.5), wt_="Black")
    cap(c, "THEY BARELY TOUCH MATTER", t, S[3], S[5] - 0.08, 300, 56, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    person(c, W / 2, 1020, 150, t, 1.0)
    nu_streaks(c, t, 1.0, n=34)
    if t >= T_FLOOD:
        text(c, "YOU NEVER FEEL A THING", W / 2, 700, 42, NU, seg(t, T_FLOOD, T_FLOOD + 0.4), wt_="Black")
    cap(c, "FLOODED, YET YOU FEEL NOTHING", t, S[5], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_source), (S[3] - 0.04, sc_why),
          (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_GHOST, "ding"), (S[1] - 0.04, "cut"), (T_TRIL, "land"), (S[2] - 0.04, "cut"),
         (T_SUN, "whoosh"), (S[3] - 0.04, "cut"), (T_LEAD, "ding"), (S[5] - 0.04, "cut"), (T_FLOOD, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_SUN - 0.3, T_SUN + 0.4), hush=(T_FLOOD - 0.1, T_FLOOD + 0.5),
    sheet=[0.0, T_GHOST + 0.4, S[1] + 0.3, T_TRIL + 0.4, T_SUN + 0.4, T_EARTH + 0.4,
           T_HIT + 0.4, T_LEAD + 0.4, T_FLOOD + 0.4])
