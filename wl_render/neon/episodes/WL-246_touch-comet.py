# -*- coding: utf-8 -*-
"""WL-246 "What If You Touched a Comet?" — Feb 9 2027, B slot. Neon kit episode.

Spine: hook (land on a comet, give a gentle hop) -> fact (you'd drift right off it into space, never to return)
-> a comet like 67P has barely any gravity -> its escape speed is about a meter per second, slower than a walk
-> this dirty snowball of ice and dust is only a few kilometers across -> value (on a comet, a jump isn't a jump,
it's a launch). Follow + UP NEXT. ESA Rosetta/Philae at 67P (2014). Named physics: escape velocity.
"""
SPEC = {
    "id": "WL-246", "slug": "touch-comet",
    "title": "What If You Touched a Comet?",
    "lines": [
        "Stand on a comet and give one gentle hop.",
        "You'd drift right off it, out into space, and never come back.",
        "A comet like 67P has barely any gravity to hold you down.",
        "Its escape speed is about a meter per second, slower than a casual walk.",
        "This dirty snowball of ice and dust is just a few kilometers across.",
        "So on a comet, a jump isn't a jump. It's a launch.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "ESA Rosetta/Philae at comet 67P/Churyumov-Gerasimenko (2014): ~4 km across, mass ~1e13 kg",
        "67P escape velocity ~1 m/s (a slow walking pace); Philae bounced on landing because gravity is so weak",
        "Escape velocity v = sqrt(2GM/R); tiny M and small R make it metres per second vs Earth's 11.2 km/s",
    ],
    "next_tease": "ANTARCTICA IS A DESERT?",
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
T_HOP = CW("hop", S[0], S[0] + 1.3)
T_DRIFT = CW("drift", S[1], S[1] + 0.4)
T_BACK = CW("back", S[1], S[1] + 1.8)
T_67P = CW("barely", S[2], S[2] + 0.9)
T_HOLD = CW("hold", S[2], S[2] + 1.6)
T_ESC = CW("escape", S[3], S[3] + 0.4)
T_WALK = CW("walk", S[3], S[3] + 1.9)
T_SNOW = CW("snowball", S[4], S[4] + 0.6)
T_KM = CW("kilometers", S[4], S[4] + 1.5)
T_LAUNCH = CW("launch", S[5], S[5] + 1.2)

ICEG = (180, 210, 225)
DUSTC = (120, 110, 100)


# ------------------------------------------------------------------ local props
def comet(c, x, y, s, t, a=1.0, jets=0.0):
    """an irregular lumpy dirty snowball with craters + faint jets"""
    rs = np.random.RandomState(12)
    body = skia.Path()
    N = 22
    for i in range(N + 1):
        ang = i / N * 2 * math.pi
        rr = s * (150 + 36 * math.sin(ang * 2.0 + 1) + 22 * math.sin(ang * 5.0))
        px = x + math.cos(ang) * rr; py = y + math.sin(ang) * rr * 0.8
        (body.moveTo if i == 0 else body.lineTo)(px, py)
    body.close(); fill(c, body, (46, 48, 54), 0.92 * a); stroke(c, body, ICEG, 6 * s, a, 0.8)
    c.save(); c.clipPath(body, doAntiAlias=True)
    for _ in range(7):
        cr = rs.uniform(10, 34) * s; px = x + rs.uniform(-140, 140) * s; py = y + rs.uniform(-110, 110) * s
        cp = skia.Path(); cp.addCircle(px, py, cr); fill(c, cp, (32, 34, 40), 0.7 * a); stroke(c, cp, (90, 94, 104), 2, a, 0.4)
    c.restore()
    if jets > 0:                                              # a couple of sublimation jets
        for jx, jy, dirx, diry in ((x - 60 * s, y - 120 * s, -0.3, -1), (x + 90 * s, y - 80 * s, 0.5, -1)):
            for k in range(6):
                f = k / 6
                stroke(c, line((jx + dirx * f * 120, jy + diry * f * 120), (jx + dirx * (f + 0.15) * 120, jy + diry * (f + 0.15) * 120)),
                       ICEG, 3, jets * (1 - f) * a, 0.5)


def hopper_fig(c, x, y, s, t, a=1.0, crouch=0.0):
    N.character(c, x, y, s, t, a, squash=crouch * 0.3)


def esc_bar(c, x, y, w, label, val, frac, color, k, a=1.0):
    """a horizontal comparison bar"""
    stroke(c, line((x, y), (x + w, y)), DIM, 3, a, 0.4)
    fillw = w * clamp(frac)
    stroke(c, line((x, y), (x + max(fillw, 6), y)), color, 12, k * a, 0.9)
    text(c, label, x, y - 44, 38, DIM, k * a, 1.0, wt_="ExtraBold", maxw=w)
    text(c, val, x + w, y - 44, 42, color, seg(k, 0.3, 1.0) * a, wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 1100, punch(t, 0.02, 10, 0.4) + punch(t, T_HOP, 12, 0.3), t):
        comet(c, W / 2, 1300, 1.0, t, 1.0, jets=0.0)
        cr = seg(t, S[0] + 0.3, T_HOP)                        # crouch before the hop
        hopper_fig(c, W / 2, 1150, 0.7, t, 1.0, crouch=cr * (1 - seg(t, T_HOP, T_HOP + 0.2)))
        if t >= T_HOP:
            dim_dir(c, W / 2 + 70, 1120, 0, -1, 90 * seg(t, T_HOP, T_HOP + 0.3), CYAN, seg(t, T_HOP, T_HOP + 0.4))
    cap(c, "STAND ON A COMET AND HOP", t, S[0] + 0.1, T_HOP - 0.1, 300, 84, ICEG)
    cap(c, "ONE GENTLE PUSH...", t, T_HOP, S[1] - 0.08, 300, 92, CYAN)


def dim_dir(c, px, py, ux, uy, length, color, a, w=6, head=14):
    x1, y1 = px + ux * length, py + uy * length
    stroke(c, line((px, py), (x1, y1)), color, w, a, 0.9)
    p = poly((x1, y1), (x1 - ux * head - uy * head * 0.6, y1 - uy * head + ux * head * 0.6),
             (x1 - ux * head + uy * head * 0.6, y1 - uy * head - ux * head * 0.6))
    stroke(c, p, color, w, a, 0.9)


def sc_float(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 - 0.04 * seg(t, S[1], S[2]), W / 2, 1100, punch(t, T_DRIFT, 12, 0.3), t):
        comet(c, W / 2, 1480, 0.9, t, 1.0, jets=0.0)
        rise = seg(t, T_DRIFT, T_BACK + 0.4)                  # the figure drifts up and away
        fy = 1300 - 680 * rise; fx = W / 2 + 120 * rise
        hopper_fig(c, fx, fy, 0.62, t, 1.0)
        if rise > 0:
            stroke(c, line((W / 2 + 30, 1300), (fx, fy + 40)), CYAN, 3, 0.5 * rise, 0.5, dash=[12, 12])
        if t >= T_BACK:
            text(c, "NEVER COMING BACK", W / 2, 700, 54, CYAN, seg(t, T_BACK, T_BACK + 0.4), wt_="Black")
    cap(c, "YOU'D DRIFT OFF INTO SPACE", t, S[1], T_BACK - 0.1, 300, 78, ICEG)
    cap(c, "AND NEVER RETURN", t, T_BACK, S[2] - 0.08, 300, 88, CYAN)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_ESC, 12, 0.3) + punch(t, T_WALK, 12, 0.3), t):
        comet(c, W / 2, 820, 0.5, t, 1.0, jets=0.0)
        text(c, "ESCAPE SPEED", W / 2, 1080, 46, DIM, seg(t, T_ESC, T_ESC + 0.4), wt_="ExtraBold")
        esc_bar(c, 170, 1240, 760, "COMET 67P", "≈ 1 m/s", 0.02, CYAN, seg(t, T_ESC, T_ESC + 0.4))
        if t >= T_WALK:
            esc_bar(c, 170, 1420, 760, "EARTH", "11,200 m/s", 1.0, GOLD, seg(t, T_WALK, T_WALK + 0.4))
    cap(c, "BARELY ANY GRAVITY TO HOLD YOU", t, S[2], T_WALK - 0.1, 300, 72, ICEG)
    cap(c, "ESCAPE SPEED: SLOWER THAN A WALK", t, T_WALK, S[4] - 0.08, 300, 62, CYAN)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[4], END), W / 2, 1100, punch(t, T_LAUNCH, 16, 0.35), t):
        comet(c, W / 2 - 40, 1260, 0.95, t, 1.0, jets=seg(t, S[4], S[4] + 0.6))
        if t >= S[4] + 0.2:
            text(c, "ICE + DUST · A FEW KM WIDE", W / 2, 720, 44, DIM, seg(t, T_KM, T_KM + 0.4) * (1 - seg(t, S[5], S[5] + 0.3)), wt_="ExtraBold")
        lk = seg(t, T_LAUNCH, T_LAUNCH + 0.5)
        if lk > 0:
            fy = 1150 - 560 * lk; fx = W / 2 + 180 * lk
            hopper_fig(c, fx, fy, 0.6, t, 1.0)
            dim_dir(c, W / 2 + 60, 1160, 0.5, -1, 150 * lk, GOLD, lk, 7)
    cap(c, "A JUMP ISN'T A JUMP...", t, S[4], T_LAUNCH - 0.1, 300, 92, ICEG)
    cap(c, "...IT'S A LAUNCH", t, T_LAUNCH, T_NEXT - 0.1 if TEASE else END, 300, 100, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_float), (S[2] - 0.04, sc_why), (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HOP, "whoosh"), (S[1] - 0.04, "cut"), (T_BACK, "ding"), (S[2] - 0.04, "cut"),
         (T_WALK, "drop"), (S[4] - 0.04, "cut"), (T_LAUNCH, "whoosh")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[4], "F"), (S[4], END + 1, "G")],
    riser=(T_HOP - 0.2, T_HOP + 0.2), hush=(T_HOP - 0.1, T_HOP + 0.3),
    sheet=[0.0, T_HOP + 0.3, S[1] + 0.3, T_BACK + 0.4, S[2] + 0.3, T_ESC + 0.4, T_WALK + 0.4,
           S[4] + 0.3, T_LAUNCH + 0.5])
