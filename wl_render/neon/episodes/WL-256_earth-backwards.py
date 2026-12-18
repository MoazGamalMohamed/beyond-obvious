# -*- coding: utf-8 -*-
"""WL-256 "What If the Earth Spun Backwards?" — Feb 14 2027, B slot. Neon kit episode.

Spine: hook (spin the Earth the other way, east to west) -> fact (the winds and ocean currents all reverse)
-> and the map of deserts gets redrawn -> the Sahara, today's biggest hot desert, turns green -> while new
deserts rise where the Americas are now green -> value (same planet, same tilt, a completely different
climate). Follow + UP NEXT. Source: Mikolajewicz et al., Earth Syst. Dynam. 9, 1191 (2018), "The climate
of a retrograde rotating Earth": reversed circulation greens the Sahara and shifts deserts (e.g. new desert
in the SE United States); overturning circulation moves from the Atlantic toward the Pacific.
"""
SPEC = {
    "id": "WL-256", "slug": "earth-backwards",
    "title": "What If the Earth Spun Backwards?",
    "lines": [
        "Spin the Earth the other way, from east to west.",
        "The winds and the ocean currents would all reverse.",
        "And the map of the world's deserts gets redrawn.",
        "The Sahara, today's biggest hot desert, turns green.",
        "While new deserts rise where the Americas are lush now.",
        "Same planet, same tilt, yet a completely different climate.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Mikolajewicz et al., Earth Syst. Dynam. 9, 1191 (2018): climate of a retrograde-rotating Earth",
        "Reversed winds/currents green the Sahara; new deserts appear (e.g. SE United States)",
        "Deep overturning circulation shifts from the Atlantic toward the Pacific; land is slightly greener overall",
        "Same axial tilt and orbit; only the spin direction flips -> circulation redraws the climate map",
    ],
    "next_tease": "WHY HURRICANES SPIN TWO WAYS?",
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
T_OTHER = CW("other", S[0], S[0] + 0.8)
T_WEST = CW("west", S[0], S[0] + 1.6)
T_WIND = CW("winds", S[1], S[1] + 0.5)
T_REV = CW("reverse", S[1], S[1] + 1.7)
T_REDRAW = CW("redrawn", S[2], S[2] + 1.6)
T_SAH = CW("Sahara", S[3], S[3] + 0.5)
T_GREEN = CW("green", S[3], S[3] + 1.9)
T_NEW = CW("deserts", S[4], S[4] + 0.6)
T_LUSH = CW("lush", S[4], S[4] + 1.8)
T_SAME = CW("tilt", S[5], S[5] + 0.9)

OCEANF = (16, 48, 86)
OCEANE = (70, 150, 210)
DESERT = (225, 195, 120)
GREENL = (70, 165, 95)


def globe(c, x, y, r, t, a=1.0, backwards=False, spin_arrow=0):
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, OCEANF, 0.95 * a); stroke(c, gl, OCEANE, 4, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    # Africa (right-centre): Sahara patch on its north
    af = skia.Path(); af.addOval(skia.Rect.MakeLTRB(x + r * 0.02, y - r * 0.5, x + r * 0.62, y + r * 0.55))
    fill(c, af, GREENL, 0.85 * a)
    sah = skia.Path(); sah.addOval(skia.Rect.MakeLTRB(x + r * 0.06, y - r * 0.48, x + r * 0.58, y - r * 0.02))
    fill(c, sah, GREENL if backwards else DESERT, 0.95 * a)      # Sahara: desert now, green if backwards
    # Americas (left): lush now, desert patch if backwards
    am = skia.Path(); am.addOval(skia.Rect.MakeLTRB(x - r * 0.68, y - r * 0.55, x - r * 0.18, y + r * 0.6))
    fill(c, am, GREENL, 0.8 * a)
    amd = skia.Path(); amd.addOval(skia.Rect.MakeLTRB(x - r * 0.62, y - r * 0.4, x - r * 0.26, y + r * 0.05))
    fill(c, amd, DESERT if backwards else GREENL, 0.95 * a)      # Americas: green now, desert if backwards
    c.restore()
    # spin arrow around the equator
    if spin_arrow != 0:
        d = spin_arrow  # +1 normal (W->E, arrow to right on top), -1 backwards
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r - 40, y - r - 40, x + r + 40, y + r + 40), -150 if d > 0 else -30, 120 * d)
        col_ = CYAN if d > 0 else RED
        stroke(c, arc, col_, 7, a, 0.85)
        ax = x + (r + 40) * math.cos(math.radians(-30 if d > 0 else -150))
        ay = y + (r + 40) * math.sin(math.radians(-30 if d > 0 else -150))
        for da in (2.2, -2.2):
            ang = math.radians((-30 if d > 0 else -150)) + (math.pi / 2) * d
            stroke(c, line((ax, ay), (ax + math.cos(ang + da) * 26, ay + math.sin(ang + da) * 26)), col_, 7, a, 0.85)


def flow_arrows(c, x, y, r, k, backwards, a=1.0):
    d = -1 if backwards else 1
    for i in range(6):
        ang = i * math.pi / 3 + k * 0.6 * d
        ex = x + math.cos(ang) * r * 1.18; ey = y + math.sin(ang) * r * 1.18
        tang = ang + math.pi / 2 * d
        stroke(c, line((ex, ey), (ex + math.cos(tang) * 46, ey + math.sin(tang) * 46)), (170, 210, 240), 5, a, 0.7)
        for da in (2.3, -2.3):
            stroke(c, line((ex + math.cos(tang) * 46, ey + math.sin(tang) * 46),
                           (ex + math.cos(tang) * 46 + math.cos(tang + da) * 16, ey + math.sin(tang) * 46 + math.sin(tang + da) * 16)), (170, 210, 240), 5, a, 0.7)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, T_WEST, 14, 0.4), t):
        bw = t >= T_OTHER
        globe(c, W / 2, 980, 280, t, 1.0, backwards=False, spin_arrow=(-1 if bw else 1))
        if t >= T_WEST:
            text(c, "EAST ← WEST", W / 2, 1400, 46, RED, seg(t, T_WEST, T_WEST + 0.4), wt_="Black")
    cap(c, "SPIN IT THE OTHER WAY", t, S[0] + 0.1, S[1] - 0.08, 300, 84, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_REV, 12, 0.3), t):
        globe(c, W / 2, 980, 260, t, 1.0, backwards=True, spin_arrow=-1)
        flow_arrows(c, W / 2, 980, 260, t - S[1], True, seg(t, T_WIND, S[2]))
        if t >= T_REV:
            text(c, "WINDS + CURRENTS FLIP", W / 2, 1400, 46, OCEANE, seg(t, T_REV, T_REV + 0.4), wt_="Black")
    cap(c, "EVERYTHING REVERSES", t, S[1], S[2] - 0.08, 300, 84, OCEANE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_GREEN, 14, 0.35) + punch(t, T_LUSH, 12, 0.3), t):
        globe(c, 340, 980, 190, t, 1.0, backwards=False)
        text(c, "NOW", 340, 1230, 40, WHITE, seg(t, S[2], S[2] + 0.4), wt_="ExtraBold")
        bk = seg(t, T_SAH, T_SAH + 0.4)
        if bk > 0:
            globe(c, 760, 980, 190, t, bk, backwards=True)
            text(c, "BACKWARDS", 760, 1230, 40, RED, bk, wt_="ExtraBold")
        if t >= T_GREEN:
            text(c, "SAHARA → GREEN", W / 2, 640, 44, GREENL, seg(t, T_GREEN, T_GREEN + 0.4), wt_="Black")
        if t >= T_LUSH:
            text(c, "AMERICAS → DRY", W / 2, 700, 44, DESERT, seg(t, T_LUSH, T_LUSH + 0.4), wt_="Black")
    cap(c, "THE DESERTS GET REDRAWN", t, S[2], T_GREEN - 0.1, 300, 76, WHITE)
    cap(c, "A GREEN SAHARA", t, T_GREEN, S[5] - 0.08, 300, 90, GREENL)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_SAME, 12, 0.3), t):
        globe(c, W / 2, 980, 270, t, 1.0, backwards=True, spin_arrow=-1)
        if t >= T_SAME:
            text(c, "SAME PLANET, NEW CLIMATE", W / 2, 1400, 44, GREENL, seg(t, T_SAME, T_SAME + 0.4), wt_="Black")
    cap(c, "SAME TILT, SAME ORBIT...", t, S[5], T_SAME - 0.1, 300, 72, WHITE)
    cap(c, "...A DIFFERENT WORLD", t, T_SAME, T_NEXT - 0.1 if TEASE else END, 300, 86, GREENL)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_WEST, "whoosh"), (S[1] - 0.04, "cut"), (T_REV, "ding"), (S[2] - 0.04, "cut"),
         (T_GREEN, "pop"), (T_LUSH, "pop"), (S[5] - 0.04, "cut"), (T_SAME, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_WEST - 0.3, T_WEST + 0.3), hush=(T_GREEN - 0.1, T_GREEN + 0.4),
    sheet=[0.0, T_OTHER + 0.4, T_WEST + 0.4, S[1] + 0.3, T_REV + 0.4, S[2] + 0.3,
           T_GREEN + 0.4, T_LUSH + 0.4, S[5] + 0.3, T_SAME + 0.4])
