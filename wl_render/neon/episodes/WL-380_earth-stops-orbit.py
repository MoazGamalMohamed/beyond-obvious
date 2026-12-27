# -*- coding: utf-8 -*-
"""WL-380 "What If Earth Stopped Moving Around the Sun?" -- Apr 17 2027, B slot (F). Neon kit episode.

Spine: hook (stop Earth's orbit and it falls straight in: ~65 days) -> month one feels almost normal (only ~1/10 of
the way) -> day ~41 crosses Venus's orbit, sunlight about twice as strong -> day ~57 Mercury's; the final day covers
the last ~11 million km -> calm payoff: it can't happen: Earth moves sideways at ~30 km/s and nothing can brake it
-> an orbit is falling toward the Sun forever and always missing.
Numbers from a radial free-fall integration (GM_sun = 1.327e20, start 1 AU from rest, end at the solar surface):
64.6 days total; day 28 at 0.88 AU; Venus orbit (0.723 AU) at day ~41; Mercury orbit (0.387 AU) at day ~57;
last 24 h from 0.074 AU (~11 million km). Sunlight at 0.72 AU = 1/0.72² ≈ 1.9x. Slate fact (~64.5 days) kept.
New for this episode: a radial 'fall track' with a day counter that speeds up, then a cannonball-orbit reveal.
"""
SPEC = {
    "id": "WL-380", "slug": "earth-stops-orbit",
    "title": "What If Earth Stopped Moving Around the Sun? 🌍",
    "lines": ["If Earth stopped moving around the Sun, it would fall straight in, and hit it in about sixty five days.",
              "The first month would feel almost normal. We'd fall only about a tenth of the way.",
              "Around day forty one, we'd cross Venus's orbit, with sunlight twice as strong.",
              "Then Mercury's. And the very last day would cover eleven million kilometers.",
              "But it can't happen. Earth moves sideways at thirty kilometers a second, and nothing out there can brake it.",
              "That's what an orbit is: falling toward the Sun forever, and always missing.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.05,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Radial free-fall time from 1 AU to the Sun = P/(4*sqrt 2) ≈ 64.6 days (Kepler; checked by numerical integration)",
                "Distance vs time from the same integration: day 28 -> 0.88 AU; Venus orbit 0.723 AU at ~day 41; Mercury 0.387 AU at ~day 57; final 24 h from 0.074 AU",
                "Sunlight scales as 1/r²: at 0.72 AU ≈ 1.9x",
                "Earth's mean orbital speed 29.8 km/s (NASA Earth fact sheet)"],
    "next_tease": "WHY DO THE BIGGEST TREES ON EARTH NEED FIRE?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_STOP = CW("stopped", S[0], S[0] + 0.8)
T_FALL = CW("fall", S[0], S[0] + 2.4)
T_65 = CW("65", S[0], S[0] + 4.4)
T_MONTH = CW("month", S[1], S[1] + 0.8)
T_TENTH = CW("tenth", S[1], S[1] + 3.6)
T_41 = CW("41", S[2], S[2] + 1.0)
T_VENUS = CW("venus", S[2], S[2] + 2.0)
T_TWICE = CW("twice", S[2], S[2] + 3.4)
T_MERC = CW("mercury", S[3], S[3] + 0.6)
T_LAST = CW("last", S[3], S[3] + 1.8)
T_11 = CW("11", S[3], S[3] + 3.4)
T_CANT = CW("can't", S[4], S[4] + 0.8)
T_30 = CW("30", S[4], S[4] + 2.6)
T_BRAKE = CW("br", S[4], S[4] + 5.2)
T_ORBIT = CW("orbit", S[5], S[5] + 1.0)
T_MISS = CW("missing", S[5], S[5] + 3.6)

SUNC = (255, 170, 60)
EBL = (70, 150, 255)

# r(t) table from the free-fall integration (days -> AU)
_TAB = [(0, 1.0), (7, 0.993), (14, 0.971), (21, 0.933), (28, 0.879), (35, 0.806), (42, 0.71), (49, 0.586), (56, 0.416),
        (60, 0.284), (63, 0.144), (64, 0.074), (64.6, 0.0047)]


def r_of(d):
    for (d0, r0), (d1, r1) in zip(_TAB, _TAB[1:]):
        if d <= d1: return lerp(r0, r1, clamp((d - d0) / (d1 - d0)))
    return _TAB[-1][1]


def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.2, SUNC, 0.45 * a)
    fill(c, circle(x, y, r), SUNC, 0.9 * a); stroke(c, circle(x, y, r), (255, 225, 150), 5, a, 0.8)


def earth(c, x, y, r, a=1.0, heat=0.0):
    cc = tuple(int(lerp(EBL[i], (255, 120, 60)[i], heat)) for i in range(3))
    fill(c, circle(x, y, r), cc, 0.9 * a); stroke(c, circle(x, y, r), (160, 210, 255), 4, a, 0.7)
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - r * 0.55, y - r * 0.5, x + r * 0.05, y + r * 0.2)); fill(c, o, (90, 180, 110), 0.8 * a * (1 - heat))


# the fall track: Sun at top, Earth at bottom (1 AU = 1100 px)
SX, SY, PX = W / 2, 520, 900


def track(c, t, day, a=1.0):
    sun(c, SX, SY, 70, t, a)
    stroke(c, line((SX, SY + 80), (SX, SY + PX)), WHITE, 3, 0.4 * a, 0.2, dash=[12, 10])
    for rr, nm, cc in ((0.723, "VENUS'S ORBIT", (240, 200, 140)), (0.387, "MERCURY'S ORBIT", (200, 200, 200))):
        y = SY + PX * rr
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(SX - PX * rr, SY - PX * rr, SX + PX * rr, y), 35, 110)
        stroke(c, arc, cc, 3, 0.7 * a, 0.3, dash=[10, 8])
        text(c, nm, SX + 270, y - 20, 30, cc, 0.8 * a, wt_="ExtraBold")
    r = r_of(day)
    ey = SY + PX * r
    earth(c, SX, ey, 34, a, clamp((1 - r) * 1.3))
    return ey


def day_counter(c, day, a=1.0, x=W / 2, y=1780):
    text(c, "DAY %d" % int(day), x, y, 84, WHITE, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    day = 64.6 * smooth(seg(t, T_FALL, T_65 + 0.4)) * 0.25
    ey = track(c, t, day)
    # stop sign: the sideways arrow crossed out
    a = 1.0 - seg(t, T_FALL - 0.2, T_FALL + 0.4)
    stroke(c, line((SX + 50, ey), (SX + 260, ey)), EBL, 8, a, 1.0)
    fill(c, poly((SX + 280, ey), (SX + 250, ey - 20), (SX + 250, ey + 20)), EBL, a)
    stroke(c, line((SX + 120, ey - 60), (SX + 220, ey + 60)), RED, 10, a, 1.0)
    text(c, "≈ 65 DAYS", W / 2, 1590, 110, SUNC, 1.0 if t < 0.3 else 0.8 + 0.2 * seg(t, T_65 - 0.1, T_65 + 0.2))
    text(c, "STRAIGHT INTO THE SUN", W / 2, 1700, 50, WHITE, 1.0, wt_="ExtraBold")
    cap(c, "EARTH STOPS ORBITING", t, -0.4, S[1] - 0.08, 330, 82, WHITE)


def sc_month(c, t):
    stage(c, t, ground=False)
    day = lerp(0, 28, seg(t, S[1] + 0.1, T_TENTH + 0.3))
    track(c, t, day)
    day_counter(c, day)
    if t >= T_TENTH - 0.1:
        text(c, "ONLY ~1/10 OF THE WAY", W / 2, 1680, 52, EBL, seg(t, T_TENTH - 0.1, T_TENTH + 0.2))
    cap(c, "MONTH ONE: CALM", t, S[1], S[2] - 0.08, 330, 90, WHITE)


def sc_venus(c, t):
    stage(c, t, ground=False)
    day = lerp(28, 41.5, seg(t, S[2] + 0.1, T_VENUS + 0.2))
    ey = track(c, t, day)
    day_counter(c, day)
    glow_blob(c, SX, ey, 200, SUNC, 0.2 * seg(t, T_TWICE - 0.3, T_TWICE + 0.3))
    if t >= T_TWICE - 0.1:
        text(c, "SUNLIGHT ×2", W / 2, 1660, 66, SUNC, seg(t, T_TWICE - 0.1, T_TWICE + 0.2))
    cap(c, "PAST VENUS", t, S[2], S[3] - 0.08, 330, 100, WHITE)


def sc_last(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_11, 10, 0.5), t):
        day = lerp(41.5, 64.0, smooth(seg(t, S[3] + 0.1, T_LAST + 0.4)))
        ey = track(c, t, day)
        if t >= T_LAST:
            stroke(c, line((SX - 140, SY + PX * 0.074), (SX - 140, SY + 80)), RED, 6, seg(t, T_LAST, T_LAST + 0.3), 1.0)
        day_counter(c, day)
    if t >= T_11 - 0.1:
        text(c, "LAST DAY: 11 MILLION km", W / 2, 1670, 52, RED, seg(t, T_11 - 0.1, T_11 + 0.2))
    cap(c, "FASTER AND FASTER", t, S[3], S[4] - 0.08, 330, 86, WHITE)


def sc_cant(c, t):
    stage(c, t, ground=False)
    # Earth on its real orbit with a big sideways velocity arrow; a tiny 'brake' figure can't hold it
    cx, cy, R = W / 2, 1000, 380
    sun(c, cx, cy, 80, t)
    stroke(c, circle(cx, cy, R), DIM, 3, 0.7, 0.3, dash=[10, 10])
    th = -math.pi / 2 + (t - S[4]) * 0.25
    ex, ey = cx + math.cos(th) * R, cy + math.sin(th) * R
    earth(c, ex, ey, 40)
    tx, ty = -math.sin(th), math.cos(th)
    k = seg(t, T_30 - 0.4, T_30)
    stroke(c, line((ex + tx * 50, ey + ty * 50), (ex + tx * 300 * k, ey + ty * 300 * k)), CYAN, 10, k, 1.2)
    if k > 0.9:
        fill(c, poly((ex + tx * 320, ey + ty * 320), (ex + tx * 280 - ty * 24, ey + ty * 280 + tx * 24), (ex + tx * 280 + ty * 24, ey + ty * 280 - tx * 24)), CYAN, 1.0)
    if t >= T_30 - 0.1:
        text(c, "≈ 30 km EVERY SECOND", W / 2, 1520, 66, CYAN, seg(t, T_30 - 0.1, T_30 + 0.2))
    if t >= T_BRAKE - 0.1:
        text(c, "NOTHING CAN BRAKE THAT", W / 2, 1620, 50, WHITE, seg(t, T_BRAKE - 0.1, T_BRAKE + 0.2), wt_="ExtraBold")
    cap(c, "IT CAN'T HAPPEN", t, S[4], S[5] - 0.08, 330, 96, WHITE)


def sc_orbit(c, t):
    stage(c, t, ground=False)
    # cannonball reveal: each step Earth falls toward the Sun AND slides sideways -> traces the circle
    cx, cy, R = W / 2, 1000, 380
    sun(c, cx, cy, 80, t)
    k = seg(t, S[5] + 0.1, T_MISS + 0.6)
    n = int(24 * k)
    for i in range(n):
        th0 = -math.pi / 2 + i * 2 * math.pi / 24
        th1 = th0 + 2 * math.pi / 24
        p0 = (cx + math.cos(th0) * R, cy + math.sin(th0) * R)
        tang = (p0[0] - math.sin(th0) * R * 0.262, p0[1] + math.cos(th0) * R * 0.262)
        p1 = (cx + math.cos(th1) * R, cy + math.sin(th1) * R)
        stroke(c, line(p0, tang), CYAN, 3, 0.5, 0.3)          # sideways step
        stroke(c, line(tang, p1), SUNC, 3, 0.5, 0.3)          # the fall back in
        stroke(c, line(p0, p1), WHITE, 5, 1.0, 0.8)
    th = -math.pi / 2 + n * 2 * math.pi / 24
    earth(c, cx + math.cos(th) * R, cy + math.sin(th) * R, 36)
    text(c, "SIDEWAYS", 230, 1520, 48, CYAN, seg(t, S[5], S[5] + 0.3))
    text(c, "+ FALLING", 760, 1520, 48, SUNC, seg(t, S[5] + 0.3, S[5] + 0.6))
    if t >= T_MISS - 0.1:
        text(c, "= ALWAYS MISSING", W / 2, 1630, 70, WHITE, seg(t, T_MISS - 0.1, T_MISS + 0.2))
    cap(c, "AN ORBIT IS A FALL", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_month), (S[2] - 0.04, sc_venus), (S[3] - 0.04, sc_last),
          (S[4] - 0.04, sc_cant), (S[5] - 0.04, sc_orbit)]


def cues():
    return sorted([(0.02, "open"), (T_65, "ding"), (S[1] - 0.04, "cut"), (T_TENTH, "land"), (S[2] - 0.04, "cut"),
                   (T_TWICE, "ding2"), (S[3] - 0.04, "cut"), (T_11, "drop"), (S[4] - 0.04, "cut"), (T_30, "land"),
                   (S[5] - 0.04, "cut"), (T_MISS, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "Dm"), (S[3], S[4], "Am"), (S[4], S[5], "C"), (S[5], END + 1, "G")],
    riser=(T_11 - 0.8, T_11 + 0.1), hush=(T_MISS - 0.1, T_MISS + 0.5),
    sheet=[0.0, T_65 + 0.5, T_TENTH + 0.5, T_TWICE + 0.5, T_11 + 0.6, T_30 + 0.6, T_BRAKE + 0.5, T_MISS + 0.6])
