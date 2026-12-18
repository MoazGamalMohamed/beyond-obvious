# -*- coding: utf-8 -*-
"""WL-253 "Why Do Flamingos Stand on One Leg?" — Feb 13 2027, A slot. Neon kit episode.

Spine: hook (a flamingo sleeps on one leg for hours) -> fact (it costs LESS effort than two) -> its own
weight drops the joint into a locked, self-holding pose -> a flamingo that had died still balanced on one
leg in the lab -> the leg clicks into a catch like a kickstand, no muscle -> value (one leg isn't hard
work, it's how a flamingo rests). Follow + UP NEXT. Named idea: passive/gravitational stay mechanism.
Source: Chang & Ting, Biol. Lett. 13, 20160948 (2017): a cadaveric flamingo passively balances on one leg;
one-legged stance is passively stable and lowers muscular effort.
"""
SPEC = {
    "id": "WL-253", "slug": "flamingo-leg",
    "title": "Why Do Flamingos Stand on One Leg?",
    "lines": [
        "A flamingo can sleep standing on a single leg, for hours.",
        "And it takes less effort than standing on two.",
        "Its own weight drops the joint into a locked, self-holding pose.",
        "Scientists tested a flamingo that had died. It still balanced on one leg.",
        "The leg clicks into a catch, like a kickstand, needing no muscle.",
        "So one leg isn't hard work. It is how a flamingo rests.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Chang & Ting, Biol. Lett. 13, 20160948 (2017): one-legged flamingo stance is passively stable",
        "A cadaveric (dead) flamingo balanced on one leg with no muscle activity -> passive stay mechanism",
        "Body weight settles the joint into a locked, self-supporting configuration (like a kickstand catch)",
        "So one-legged standing lowers muscular effort vs two legs; a resting posture, not a strain",
    ],
    "next_tease": "DIVE TO THE OCEAN FLOOR?",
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
T_SLEEP = CW("sleep", S[0], S[0] + 0.5)
T_HOURS = CW("hours", S[0], S[0] + 2.0)
T_EFFORT = CW("effort", S[1], S[1] + 0.8)
T_WEIGHT = CW("weight", S[2], S[2] + 0.6)
T_LOCK = CW("locked", S[2], S[2] + 1.6)
T_DIED = CW("died", S[3], S[3] + 1.3)
T_BAL = CW("balanced", S[3], S[3] + 1.9)
T_CATCH = CW("catch", S[4], S[4] + 0.9)
T_KICK = CW("kickstand", S[4], S[4] + 1.3)
T_REST = CW("rests", S[5], S[5] + 1.6)

PINK = (242, 130, 172)
PINKD = (210, 95, 140)
BEAKC = (250, 210, 120)


# ------------------------------------------------------------------ local props
def flamingo(c, x, y, s, t, a=1.0, two=False, locked=0.0, glow=0.0):
    """Stylised flamingo on one leg (left), the other tucked; `two` drops the second leg down."""
    c.save(); c.translate(x, y); c.scale(s, s)
    gy = 0.0  # ground at local y=0; body sits above
    # standing leg
    lx = -20
    stroke(c, line((lx, gy), (lx, -210)), PINKD, 9, a, 0.9)
    c.drawCircle(lx, gy, 7, skia.Paint(AntiAlias=True, Color=col(PINKD, a)))        # foot
    if locked > 0.1:                                                                # the locking catch on the standing leg
        glow_blob(c, lx, -110, 34, (255, 230, 150), 0.5 * locked * a)
        c.drawCircle(lx, -110, 9, skia.Paint(AntiAlias=True, Color=col((255, 225, 140), locked * a)))
    # tucked leg (or dropped second leg)
    if two:
        stroke(c, line((16, -205), (16, gy)), PINKD, 9, a, 0.9)
        c.drawCircle(16, gy, 7, skia.Paint(AntiAlias=True, Color=col(PINKD, a)))
    else:
        stroke(c, poly((10, -205), (34, -150), (6, -160), close=False), PINKD, 8, a, 0.8)  # folded up
    # body
    bp = skia.Path(); bp.addOval(skia.Rect.MakeLTRB(-70, -270, 80, -175))
    if glow > 0:
        glow_blob(c, 0, -225, 110, PINK, 0.25 * glow * a)
    fill(c, bp, PINK, 0.95 * a); stroke(c, bp, PINKD, 4, a, 0.6)
    # tail
    stroke(c, poly((78, -230), (120, -210), (82, -205), close=False), PINK, 7, a, 0.8)
    # neck: S-curve up from body then down to head
    neck = skia.Path(); neck.moveTo(-50, -250)
    neck.cubicTo(-120, -320, -120, -430, -70, -470)
    neck.cubicTo(-30, -500, -30, -440, -60, -420)
    stroke(c, neck, PINK, 11, a, 0.9)
    # head + beak
    c.drawCircle(-64, -424, 16, skia.Paint(AntiAlias=True, Color=col(PINK, a)))
    stroke(c, poly((-78, -420), (-104, -404), (-96, -396), close=False), BEAKC, 7, a, 0.9)  # beak
    c.drawCircle(-82, -398, 4, skia.Paint(AntiAlias=True, Color=col((30, 20, 20), a)))       # black tip
    c.drawCircle(-66, -430, 3, skia.Paint(AntiAlias=True, Color=col((20, 20, 30), a)))        # eye
    c.restore()


def meter(c, x, y, frac, color, label, a=1.0):
    stroke(c, line((x, y), (x, y - 180)), DIM, 10, a, 0.5)
    stroke(c, line((x, y), (x, y - 180 * frac)), color, 10, a, 0.95)
    text(c, label, x, y + 44, 34, color, a, wt_="ExtraBold")


def zzz(c, x, y, t, a=1.0):
    for i in range(3):
        ph = (t * 0.8 + i * 0.4) % 1.0
        text(c, "z", x + 20 * i + 20 * ph, y - 50 * i - 40 * ph, 30 + 8 * i, WHITE, (1 - ph) * a, wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 1050, punch(t, 0.02, 10, 0.4), t):
        flamingo(c, W / 2, 1180, 1.0, t, 1.0, two=False)
        if t >= T_SLEEP:
            zzz(c, W / 2 - 180, 650, t, seg(t, T_SLEEP, T_SLEEP + 0.4))
    cap(c, "ASLEEP ON ONE LEG...", t, S[0] + 0.1, T_HOURS - 0.1, 300, 92, WHITE)
    cap(c, "...FOR HOURS", t, T_HOURS, S[1] - 0.08, 300, 100, PINK)


def sc_fact(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0, W / 2, 1050, punch(t, T_EFFORT, 12, 0.3), t):
        flamingo(c, 360, 1180, 0.8, t, 1.0, two=False)
        flamingo(c, 760, 1180, 0.8, t, 0.6, two=True)
        if t >= T_EFFORT:
            meter(c, 250, 940, 0.2, PINK, "1 LEG", seg(t, T_EFFORT, T_EFFORT + 0.4))
            meter(c, 870, 940, 0.75, RED, "2 LEGS", seg(t, T_EFFORT, T_EFFORT + 0.4))
            text(c, "LESS EFFORT", 250, 700, 44, PINK, seg(t, T_EFFORT + 0.2, T_EFFORT + 0.5), wt_="Black")
    cap(c, "ONE LEG COSTS LESS THAN TWO", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_why(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, S[2], S[5]), W / 2, 1050, punch(t, T_LOCK, 12, 0.3) + punch(t, T_DIED, 14, 0.35), t):
        flamingo(c, 380, 1180, 0.9, t, 1.0, two=False, locked=seg(t, T_LOCK, T_LOCK + 0.5))
        if t >= T_WEIGHT:                                                            # weight arrow pressing down
            stroke(c, line((380, 760), (380, 900)), GOLD, 7, seg(t, T_WEIGHT, T_WEIGHT + 0.4) * (1 - seg(t, S[3] - 0.2, S[3])), 0.85)
            text(c, "WEIGHT", 380, 720, 34, GOLD, seg(t, T_WEIGHT, T_WEIGHT + 0.4) * (1 - seg(t, S[3] - 0.2, S[3])), wt_="ExtraBold")
        if t >= S[3]:                                                                # the lab / cadaver fact as a tag
            text(c, "EVEN A DEAD FLAMINGO", 760, 820, 42, WHITE, seg(t, T_DIED, T_DIED + 0.4), wt_="Black")
            text(c, "STAYS BALANCED", 760, 880, 42, PINK, seg(t, T_BAL, T_BAL + 0.4), wt_="Black")
            text(c, "(no muscle)", 760, 940, 32, DIM, seg(t, T_BAL, T_BAL + 0.4), wt_="ExtraBold")
    cap(c, "ITS WEIGHT LOCKS THE JOINT", t, S[2], S[3] - 0.08, 300, 74, GOLD)
    cap(c, "A PASSIVE CATCH, LIKE A KICKSTAND", t, S[3], S[5] - 0.08, 300, 58, PINK)


def sc_value(c, t):
    stage(c, t, ground=True)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 1050, punch(t, T_REST, 12, 0.3), t):
        flamingo(c, W / 2, 1180, 1.0, t, 1.0, two=False, locked=1.0, glow=seg(t, S[5], S[5] + 0.6))
        if t >= T_REST:
            text(c, "ONE LEG = RESTING", W / 2, 680, 54, PINK, seg(t, T_REST, T_REST + 0.4), wt_="Black")
    cap(c, "NOT A STRAIN...", t, S[5], T_REST - 0.1, 300, 100, WHITE)
    cap(c, "...IT'S HOW IT RESTS", t, T_REST, T_NEXT - 0.1 if TEASE else END, 300, 92, PINK)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HOURS, "ding"), (S[1] - 0.04, "cut"), (T_EFFORT, "pop"), (S[2] - 0.04, "cut"),
         (T_LOCK, "ding"), (T_DIED, "whoosh"), (S[5] - 0.04, "cut"), (T_REST, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_HOURS - 0.3, T_HOURS + 0.3), hush=(T_DIED - 0.1, T_DIED + 0.4),
    sheet=[0.0, T_HOURS + 0.4, S[1] + 0.3, T_EFFORT + 0.4, S[2] + 0.3, T_LOCK + 0.4,
           T_DIED + 0.4, S[5] + 0.3, T_REST + 0.4])
