# -*- coding: utf-8 -*-
"""WL-240 "At Light Speed, One Second = Thousands of Years" — Feb 6 2027, B slot. Neon kit episode.

RE-CUT of winner WL-116 (light speed). Sharper cold-open: open ON the payoff (you blink once; a thousand years
pass on Earth), THEN explain. Spine: payoff split -> you were near light speed, and time slows -> your clock runs
slow, but only to those you left -> one breath for you, centuries for them -> the closer to c, the wider the gap
(time dilation) -> a sprint near light speed is a one-way ticket into the future. Follow + UP NEXT.
Named physics: time dilation (special relativity). No false specific gamma - the multiplier is left illustrative.
"""
SPEC = {
    "id": "WL-240", "slug": "lightspeed-time",
    "title": "At Light Speed, One Second = Thousands of Years",
    "lines": [
        "You blink once. Back on Earth, a thousand years have passed.",
        "You were flying at almost the speed of light, and near that speed, time slows down.",
        "Your clock, your heartbeat, everything runs slow, but only to the people you left behind.",
        "To you, one breath. To them, centuries.",
        "The closer to light speed you push, the wider the gap. Physicists call it time dilation.",
        "So a sprint near light speed is a one-way ticket into the far future.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.32, 0.30, 0.30, 0.32, 0.30, 0.34],
    "speed": 1.00,
    "sources": [
        "Special relativity, time dilation: a moving clock runs slow by the Lorentz factor gamma = 1/sqrt(1 - v^2/c^2)",
        "As v -> c, gamma -> infinity, so a finite proper time maps to an unbounded time in the rest frame",
        "Nothing with mass reaches c; the effect grows without limit only as speed approaches it (Einstein 1905)",
    ],
    "next_tease": "PLUTO'S HEART OF FROZEN NITROGEN?",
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
T_ONCE = CW("once", S[0], S[0] + 0.5)
T_PASS = CW("passed", S[0], S[0] + 1.5)
T_LIGHT = CW("light", S[1], S[1] + 0.6)
T_SLOWS = CW("slows", S[1], S[1] + 2.2)
T_HEART = CW("heartbeat", S[2], S[2] + 0.5)
T_BEHIND = CW("behind", S[2], S[2] + 2.0)
T_BREATH = CW("breath", S[3], S[3] + 0.4)
T_CENT = CW("centuries", S[3], S[3] + 1.0)
T_GAP = CW("gap", S[4], S[4] + 1.2)
T_DIL = CW("dilation", S[4], S[4] + 2.3)
T_FUT = CW("future", S[5], S[5] + 1.6)

SHIPC = CYAN
BEAM = (255, 240, 150)


# ------------------------------------------------------------------ local props
def clockface(c, x, y, r, frac, a=1.0, color=WHITE, glow=0.0):
    """a clock; frac = fraction of a full turn the minute hand has swept (can exceed 1 -> spun round)"""
    if glow > 0: glow_blob(c, x, y, r * 1.5, color, 0.12 * glow)
    stroke(c, circle(x, y, r), color, 6, a, 0.85)
    for i in range(12):
        ang = i * math.pi / 6
        stroke(c, line((x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82),
                       (x + math.cos(ang) * r * 0.95, y + math.sin(ang) * r * 0.95)), color, 3, a, 0.6)
    ang = -math.pi / 2 + frac * 2 * math.pi
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.72, y + math.sin(ang) * r * 0.72)), color, 7, a, 0.95)
    stroke(c, line((x, y), (x + math.cos(ang * 0.6) * r * 0.45, y + math.sin(ang * 0.6) * r * 0.45)), color, 5, a, 0.8)
    c.drawCircle(x, y, 7, skia.Paint(AntiAlias=True, Color=col(color, a)))


def globe(c, x, y, r, t, a=1.0):
    """a small Earth: circle + two latitude arcs + a landmass blob"""
    gl = skia.Path(); gl.addCircle(x, y, r); fill(c, gl, (16, 34, 62), 0.85 * a); stroke(c, gl, (70, 150, 210), 6, a, 0.85)
    c.save(); clip = skia.Path(); clip.addCircle(x, y, r); c.clipPath(clip, doAntiAlias=True)
    for dy in (-0.4, 0.3):
        stroke(c, circle(x, y + dy * r, r * 0.9), (70, 150, 210), 3, a, 0.4)
    l1 = skia.Path(); l1.addOval(skia.Rect.MakeLTRB(x - r * 0.72, y - r * 0.55, x - r * 0.05, y + r * 0.05))  # off-centre continent
    fill(c, l1, (60, 150, 110), 0.6 * a)
    l2 = skia.Path(); l2.addOval(skia.Rect.MakeLTRB(x + r * 0.1, y + r * 0.1, x + r * 0.6, y + r * 0.7))       # second landmass
    fill(c, l2, (60, 150, 110), 0.55 * a)
    c.restore()


def ship(c, x, y, s, t, a=1.0):
    body = poly((x - 90 * s, y - 32 * s), (x + 70 * s, y - 32 * s), (x + 120 * s, y),
                (x + 70 * s, y + 32 * s), (x - 90 * s, y + 32 * s))
    fill(c, body, (18, 24, 56), 0.9 * a); stroke(c, body, SHIPC, 6 * s, a, 0.85)
    stroke(c, poly((x - 90 * s, y - 32 * s), (x - 128 * s, y - 66 * s), (x - 60 * s, y - 32 * s), close=False), SHIPC, 6 * s, a, 0.8)
    c.drawCircle(x + 24 * s, y, 16 * s, skia.Paint(AntiAlias=True, Color=col(SHIPC, 0.5 * a)))


def speedlines(c, t, a=1.0, n=14, y0=760, y1=1480):
    rs = np.random.RandomState(5)
    for i in range(n):
        yy = rs.uniform(y0, y1); ln = rs.uniform(120, 300); x = (W + 300 - (t * 2600 + i * 220) % (W + 600))
        stroke(c, line((x, yy), (x + ln, yy)), WHITE, 3, 0.5 * a, 0.5)


def dial(c, x, y, r, frac, a=1.0):
    """a speed gauge, needle climbing toward c"""
    stroke(c, circle(x, y, r), DIM, 5, a, 0.6)
    ang = math.radians(150) - frac * math.radians(120)       # needle sweeps left->right toward c
    col_ = RED if frac > 0.9 else CYAN
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.8, y - math.sin(ang) * r * 0.8)), col_, 7, a, 0.95)
    text(c, "c", x + r * 0.72, y - r * 0.5, 44, BEAM, a, wt_="Black")
    c.drawCircle(x, y, 6, skia.Paint(AntiAlias=True, Color=col(col_, a)))


# ------------------------------------------------------------------ scenes
def sc_cold(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 12, 0.4) + punch(t, T_PASS, 16, 0.4), t):
        stroke(c, line((W / 2, 560), (W / 2, 1500)), DIM, 3, 0.4, 0.4, dash=[12, 12])
        # LEFT: you, one slow tick
        N.character(c, 300, 1180, 0.9, t, 1.0)
        yfrac = 0.02 * seg(t, T_ONCE, T_PASS)
        clockface(c, 300, 820, 120, yfrac, 1.0, CYAN, glow=seg(t, T_ONCE, T_ONCE + 0.4))
        text(c, "YOU", 300, 1340, 46, CYAN, seg(t, 0.3, 0.7), wt_="ExtraBold")
        # RIGHT: Earth, clock spinning through a thousand years
        globe(c, 780, 1140, 150, t, 1.0)
        efrac = 6.0 * seg(t, T_ONCE, T_PASS)                 # spins many turns
        clockface(c, 780, 760, 120, efrac, 1.0, GOLD, glow=seg(t, T_PASS, T_PASS + 0.4))
        if t >= T_PASS:
            text(c, "+1000 YEARS", 780, 1360, 50, GOLD, seg(t, T_PASS, T_PASS + 0.4), wt_="Black")
    cap(c, "YOU BLINK ONCE...", t, S[0] + 0.1, T_PASS - 0.1, 300, 100, CYAN)
    cap(c, "A THOUSAND YEARS PASS ON EARTH", t, T_PASS, S[1] - 0.08, 300, 74, GOLD)


def sc_why(c, t):
    stage(c, t, ground=False)
    speedlines(c, t, seg(t, S[1], S[1] + 0.5))
    with cam(c, 1.0, W / 2, 980, punch(t, T_LIGHT, 12, 0.3), t):
        ship(c, W / 2 - 40, 1060, 1.1, t, 1.0)
        clockface(c, W / 2 - 40, 1060, 44, 0.05 * seg(t, T_LIGHT, T_SLOWS), 1.0, CYAN)  # onboard clock barely moves
        text(c, "99.9% c", W / 2 + 230, 820, 52, BEAM, seg(t, T_LIGHT, T_LIGHT + 0.4), wt_="Black")
    cap(c, "YOU WERE AT NEAR LIGHT SPEED", t, S[1], T_SLOWS - 0.1, 300, 78, CYAN)
    cap(c, "SO TIME ITSELF RUNS SLOW", t, T_SLOWS, S[3] - 0.08, 300, 84, BEAM)


def sc_gap(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_CENT, 14, 0.3) + punch(t, T_DIL, 12, 0.3), t):
        clockface(c, 300, 940, 150, 0.08 * seg(t, S[3], S[5]), 1.0, CYAN, glow=0.5)
        text(c, "YOU", 300, 1170, 48, CYAN, 1.0, wt_="ExtraBold")
        text(c, "ONE BREATH", 300, 1230, 36, DIM, seg(t, T_BREATH, T_BREATH + 0.4), wt_="ExtraBold")
        efrac = 9.0 * seg(t, S[3], S[5])
        clockface(c, 780, 940, 150, efrac, 1.0, GOLD, glow=0.5)
        text(c, "THEM", 780, 1170, 48, GOLD, 1.0, wt_="ExtraBold")
        text(c, "CENTURIES", 780, 1230, 36, DIM, seg(t, T_CENT, T_CENT + 0.4), wt_="ExtraBold")
        if t >= T_GAP:
            dial(c, W / 2, 1480, 90, seg(t, T_GAP, T_DIL), seg(t, T_GAP, T_GAP + 0.5))
        text(c, "TIME DILATION", W / 2, 640, 66, BEAM,
             seg(t, T_DIL, T_DIL + 0.4) * (1 - seg(t, S[5] - 0.15, S[5])), wt_="Black")
    cap(c, "ONE BREATH FOR YOU...", t, S[3], T_CENT - 0.1, 300, 92, CYAN)
    cap(c, "...CENTURIES FOR THEM", t, T_CENT, S[5] - 0.08, 300, 92, GOLD)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 1040, punch(t, T_FUT, 14, 0.3), t):
        globe(c, W / 2, 1180, 230, t, 1.0)
        N.character(c, W / 2, 870, 0.85, t, 1.0, look=0.1)
        if seg(t, T_FUT - 0.6, T_FUT) > 0:
            box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 150, 700, 300, 90), 16, 16)
            p = skia.Path(); p.addRRect(box); fill(c, p, (16, 20, 38), 0.9); stroke(c, p, GOLD, 5, seg(t, T_FUT - 0.6, T_FUT), 0.8)
            text(c, "YEAR 3027", W / 2, 755, 56, GOLD, seg(t, T_FUT - 0.5, T_FUT), wt_="Black")
    cap(c, "A ONE-WAY TICKET...", t, S[5], T_FUT - 0.1, 300, 100, CYAN)
    cap(c, "...TO THE FAR FUTURE", t, T_FUT, T_NEXT - 0.1 if TEASE else END, 300, 96, GOLD)


SCENES = [(0.0, sc_cold), (S[1] - 0.04, sc_why), (S[3] - 0.04, sc_gap), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_PASS, "land"), (S[1] - 0.04, "cut"), (T_LIGHT, "whoosh"), (S[3] - 0.04, "cut"),
         (T_CENT, "ding"), (T_DIL, "drop"), (S[5] - 0.04, "cut"), (T_FUT, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_ONCE, T_PASS), hush=(T_PASS - 0.1, T_PASS + 0.4),
    sheet=[0.0, T_ONCE + 0.3, T_PASS + 0.5, S[1] + 0.3, T_LIGHT + 0.5, S[3] + 0.3, T_CENT + 0.4,
           T_DIL + 0.4, T_FUT + 0.4])
