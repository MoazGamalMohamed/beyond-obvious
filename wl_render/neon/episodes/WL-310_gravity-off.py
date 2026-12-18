# -*- coding: utf-8 -*-
"""WL-310 "What If Gravity Switched Off for Five Seconds?" -- Mar 13 2027, B slot. Neon kit episode (spare swapped in
for the slate's lightning-heat topic, which repeated WL-297 lightning a week earlier).

Spine: hook (you wouldn't fly off into space) -> inertia (you keep Earth's spin, ~465 m/s at the equator, in a straight
line) -> ground curves away: rise ~ (v t)^2 / 2R = (465 x 5)^2 / (2 x 6.37e6) ~ 0.4 m -> the real problem: air
pressure was balancing gravity -> gravity gone: the pressure gradient lifts air at ~g, ~49 m/s (~175 km/h) after 5 s,
hurricane-force updraft that drags you along -> gravity back: everything falls. Named: Newton's first law (inertia).
"""
SPEC = {
    "id": "WL-310", "slug": "gravity-off",
    "title": "What If Gravity Switched Off for Five Seconds?",
    "lines": [
        "If gravity switched off for five seconds, you wouldn't fly off into space.",
        "You'd keep moving with the spinning Earth, in a straight line.",
        "The ground curves away beneath you, so alone you'd drift up only about forty centimeters.",
        "The real problem is the air. Its own pressure was always pushing up against gravity.",
        "With gravity gone, the air surges upward at hurricane speed, and drags you with it.",
        "Five seconds later, gravity snaps back, and everything that flew up comes crashing down.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Newton's first law: with no gravity you continue in a straight line at Earth's rotation speed (~465 m/s at the equator)",
        "Separation from the curved surface after t: ~(v t)^2 / 2R = (465 m/s x 5 s)^2 / (2 x 6.37x10^6 m) ~ 0.4 m",
        "The atmosphere is in hydrostatic balance (dp/dz = -rho g); remove g and the pressure gradient accelerates air upward at ~g: ~49 m/s (~175 km/h) after 5 s",
    ],
    "next_tease": "WHY DID MOON DUST SMELL LIKE GUNPOWDER?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_OFF = CW("switched", S[0], S[0] + 0.8)
T_SPACE = CW("space", S[0], S[0] + 3.0)
T_SPIN = CW("spinning", S[1], S[1] + 1.2)
T_STRAIGHT = CW("straight", S[1], S[1] + 2.4)
T_CURVES = CW("curves", S[2], S[2] + 0.6)
T_DRIFT = CW("drift", S[2], S[2] + 2.6)
T_AIR = CW("air", S[3], S[3] + 1.2)
T_PUSH = CW("pushing", S[3], S[3] + 3.4)
T_SURGE = CW("surges", S[4], S[4] + 1.4)
T_DRAGS = CW("drags", S[4], S[4] + 3.4)
T_SNAP = CW("snaps", S[5], S[5] + 1.6)
T_CRASH = CW("crashing", S[5], S[5] + 3.6)

EARTHB = (70, 120, 200)
AIRC = (120, 200, 255)


def person(c, x, y, s, t, a=1.0, arm=None):
    N.character(c, x, y, s, t, a, arm=arm)


def timer(c, x, y, val, a=1.0, color=GOLD):
    stroke(c, circle(x, y, 70), color, 6, a, 0.8)
    text(c, "%d" % val, x, y + 4, 80, color, a, wt_="Black")


def flat_ground(c, y, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-40, y, W + 40, H + 40))
    fill(c, p, (35, 50, 90), 0.9 * a); stroke(c, line((-40, y), (W + 40, y)), (120, 170, 240), 5, a, 0.6)


def secs_left(t):
    return max(0, 5 - int(seg(t, T_OFF, S[5]) * 5))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_OFF, 12, 0.35), t):
        flat_ground(c, 1300)
        person(c, W / 2, 1300, 1.3, t)
        timer(c, W / 2, 640, 5, seg(t, T_OFF, T_OFF + 0.3))
        if t >= T_SPACE:
            a = seg(t, T_SPACE, T_SPACE + 0.3)
            stroke(c, line((W / 2, 1000), (W / 2, 780)), DIM, 6, a, 0.5, dash=[16, 12])
            N.xmark(c, W / 2, 880, 60, a, a)
            text(c, "NO FLYING OFF INTO SPACE", W / 2, 1500, 50, WHITE, a, wt_="Black")
    cap(c, "GRAVITY OFF FOR 5 SECONDS", t, 0.1, S[1] - 0.08, 300, 76, WHITE)


def sc_straight(c, t):
    stage(c, t, ground=False)
    R, cy = 700, 1900
    with cam(c, 1.0, W / 2, 960, punch(t, T_STRAIGHT, 10, 0.3), t):
        c.drawCircle(W / 2, cy, R, skia.Paint(AntiAlias=True, Color=col(EARTHB, 0.85)))
        stroke(c, circle(W / 2, cy, R), (120, 170, 240), 5, 1.0, 0.6)
        # spin arrow
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(W / 2 - R - 60, cy - R - 60, W / 2 + R + 60, cy + R + 60), 220, 100)
        stroke(c, arc, CYAN, 5, seg(t, T_SPIN, T_SPIN + 0.4), 0.7, trim=(0, seg(t, T_SPIN, T_SPIN + 0.6)))
        person(c, W / 2, cy - R, 0.9, t)
        k = seg(t, T_STRAIGHT, T_STRAIGHT + 0.6)
        stroke(c, line((W / 2, cy - R - 60), (W / 2 + 420 * eout(k), cy - R - 60)), GOLD, 7, k, 1.0)
        if k > 0:
            text(c, "465 m/s AT THE EQUATOR", W / 2, 820, 46, GOLD, k, wt_="Black")
            text(c, "NEWTON'S FIRST LAW", W / 2, 720, 52, WHITE, seg(t, T_STRAIGHT + 0.3, T_STRAIGHT + 0.7), wt_="Black")
    cap(c, "YOU KEEP EARTH'S SPIN", t, S[1], S[2] - 0.08, 300, 84, WHITE)


def sc_curve(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_CURVES, T_DRIFT + 0.6))
    with cam(c, 1.0, W / 2, 960, punch(t, T_DRIFT, 10, 0.3), t):
        # exaggerated: the ground bends away under a straight path
        g = skia.Path(); g.moveTo(80, 1200)
        for i in range(1, 41):
            x = lerp(80, 1000, i / 40); g.lineTo(x, 1200 + 0.0006 * (x - 80) ** 2)
        g.lineTo(1000, H + 40); g.lineTo(80, H + 40); g.close()
        fill(c, g, (35, 50, 90), 0.9); stroke(c, g, (120, 170, 240), 5, 1.0, 0.6)
        stroke(c, line((80, 1200), (1000, 1200)), GOLD, 5, 1.0, 0.8, dash=[18, 12])
        px = lerp(200, 880, k)
        person(c, px, 1200, 0.8, t)
        gy = 1200 + 0.0006 * (px - 80) ** 2
        if px > 300:
            dim_arrow_v = skia.Path(); dim_arrow_v.moveTo(px + 70, 1200); dim_arrow_v.lineTo(px + 70, gy)
            stroke(c, dim_arrow_v, CYAN, 5, 1.0, 0.8)
        if t >= T_DRIFT:
            text(c, "≈ 40 cm GAP IN 5 s", W / 2, 760, 60, CYAN, seg(t, T_DRIFT, T_DRIFT + 0.4), wt_="Black")
            text(c, "(CURVE EXAGGERATED)", W / 2, 840, 34, DIM, seg(t, T_DRIFT, T_DRIFT + 0.4), wt_="ExtraBold")
    cap(c, "THE GROUND FALLS AWAY", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def air_column(c, t, up=1.0, down=1.0, rise=0.0, a=1.0):
    rs = np.random.RandomState(1); a0 = a
    for i in range(30):
        x = rs.uniform(120, 960); y0 = rs.uniform(520, 1250)
        y = y0 - rise * rs.uniform(500, 800)
        a = a0 * seg(y, 430, 560)
        c.drawCircle(x, y, 12, skia.Paint(AntiAlias=True, Color=col(AIRC, 0.7 * a)))
        if rise > 0.05:
            stroke(c, line((x, y + 14), (x, y + 14 + 160 * min(1, rise * 3))), AIRC, 3, 0.5 * a, 0.5)
    a = a0
    for x in (260, 540, 820):
        if up > 0:
            stroke(c, line((x - 40, 1180), (x - 40, 1040)), CYAN, 8, up * a, 0.9)
            stroke(c, poly((x - 62, 1060), (x - 40, 1020), (x - 18, 1060), close=False), CYAN, 8, up * a, 0.9)
        if down > 0:
            stroke(c, line((x + 40, 1040), (x + 40, 1180)), RED, 8, down * a, 0.9)
            stroke(c, poly((x + 18, 1160), (x + 40, 1200), (x + 62, 1160), close=False), RED, 8, down * a, 0.9)


def sc_air(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_PUSH, 10, 0.3), t):
        flat_ground(c, 1300)
        air_column(c, t, seg(t, T_PUSH, T_PUSH + 0.4), seg(t, T_AIR, T_AIR + 0.4))
        if t >= T_AIR:
            text(c, "GRAVITY ↓", 760, 1380, 40, RED, seg(t, T_AIR, T_AIR + 0.3), wt_="Black")
        if t >= T_PUSH:
            text(c, "AIR PRESSURE ↑", 300, 1380, 40, CYAN, seg(t, T_PUSH, T_PUSH + 0.3), wt_="Black")
            text(c, "IN BALANCE", W / 2, 1520, 56, WHITE, seg(t, T_PUSH + 0.3, T_PUSH + 0.7), wt_="Black")
    cap(c, "THE AIR IS THE PROBLEM", t, S[3], S[4] - 0.08, 300, 84, WHITE)


def sc_surge(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_SURGE - 0.2, S[5]))
    with cam(c, 1.0, W / 2, 960, 6 * seg(t, T_SURGE, T_SURGE + 0.3), t):
        flat_ground(c, 1300)
        air_column(c, t, 1.0, 1 - seg(t, S[4], T_SURGE), k)
        lift = 260 * smooth(seg(t, T_DRAGS, S[5]))
        person(c, W / 2, 1300 - lift, 1.0, t)
        if t >= T_SURGE:
            text(c, "≈ 175 km/h UPDRAFT", W / 2, 1460, 60, CYAN, seg(t, T_SURGE, T_SURGE + 0.4), wt_="Black")
            text(c, "HURRICANE FORCE", W / 2, 1550, 40, WHITE, seg(t, T_SURGE + 0.3, T_SURGE + 0.7), wt_="ExtraBold")
    cap(c, "THE AIR SHOOTS UP", t, S[4], S[5] - 0.08, 300, 92, CYAN)


def sc_snap(c, t):
    stage(c, t, ground=False)
    k = ein(seg(t, T_SNAP, T_CRASH + 0.3))
    with cam(c, 1.0, W / 2, 960, punch(t, T_CRASH + 0.3, 18, 0.5), t):
        flat_ground(c, 1300)
        person(c, W / 2, lerp(1040, 1300, k), 1.0, t)
        air_column(c, t, 1.0, seg(t, T_SNAP, T_SNAP + 0.2), 1 - k)
        timer(c, W / 2, 640, 0, 1.0, RED)
        if t >= T_SNAP:
            text(c, "GRAVITY BACK", W / 2, 1470, 64, RED, seg(t, T_SNAP, T_SNAP + 0.3), wt_="Black")
    cap(c, "THEN IT ALL COMES DOWN", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 80, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_straight), (S[2] - 0.04, sc_curve), (S[3] - 0.04, sc_air),
          (S[4] - 0.04, sc_surge), (S[5] - 0.04, sc_snap)]


def cues():
    c = [(0.02, "open"), (T_SPACE, "no"), (S[1] - 0.04, "cut"), (T_STRAIGHT, "ding"), (S[2] - 0.04, "cut"),
         (T_DRIFT, "pick"), (S[3] - 0.04, "cut"), (T_PUSH, "ding"), (S[4] - 0.04, "cut"), (T_SURGE, "pick"),
         (S[5] - 0.04, "cut"), (T_CRASH + 0.3, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_SURGE - 0.4, T_SURGE + 0.3), hush=(T_SNAP - 0.1, T_SNAP + 0.3),
    sheet=[0.0, T_SPACE + 0.5, T_STRAIGHT + 0.8, T_DRIFT + 0.6, T_PUSH + 0.6, T_SURGE + 0.6, T_DRAGS + 0.8,
           T_SNAP + 0.3, T_CRASH + 0.5])
