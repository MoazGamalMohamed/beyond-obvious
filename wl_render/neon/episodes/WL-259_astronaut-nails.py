# -*- coding: utf-8 -*-
"""WL-259 "Why Do Astronauts' Fingernails Fall Off?" — Feb 16 2027, A slot. Neon kit episode.

Spine: hook (some astronauts lose their fingernails on spacewalks) -> fact (a few even have them removed
first, on purpose) -> blame the glove: in vacuum the suit is pressurized and stiff -> every finger bend
fights that pressure, crushing the nail for hours -> over enough spacewalks the nail lifts and falls off
(onycholysis) -> value (the hardest part of a spacewalk isn't the void, it's the gloves). Follow + UP NEXT.
Named: onycholysis (nail separation). Source: Opperman et al., Aviat. Space Environ. Med. 81, 1115 (2010):
EVA-glove fit predicts fingernail delamination; pressurized glove (~4.3 psi) is rigid and hard to flex.
"""
SPEC = {
    "id": "WL-259", "slug": "astronaut-nails",
    "title": "Why Do Astronauts' Fingernails Fall Off?",
    "lines": [
        "Some astronauts lose their fingernails on spacewalks.",
        "A few even have them removed first, on purpose.",
        "Blame the glove. In a vacuum, the whole suit is pressurized and stiff.",
        "Every finger bend fights that pressure, crushing the nail for hours.",
        "Over enough spacewalks, the nail just lifts and falls off.",
        "The hardest part of a spacewalk isn't the void. It's the gloves.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Onycholysis: the fingernail separates from its bed; a documented EVA injury in astronauts",
        "Cause: the pressurized EVA glove (~4.3 psi above vacuum) is rigid and hard to flex",
        "Opperman et al., Aviat. Space Environ. Med. 81, 1115 (2010): tight glove fit predicts nail delamination",
        "Some astronauts have nails removed before long EVAs to avoid the painful lift-off",
    ],
    "next_tease": "STAND INSIDE SATURN'S RINGS?",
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
T_LOSE = CW("lose", S[0], S[0] + 0.6)
T_NAILS = CW("fingernails", S[0], S[0] + 1.2)
T_REMOVE = CW("removed", S[1], S[1] + 0.8)
T_GLOVE = CW("glove", S[2], S[2] + 0.4)
T_STIFF = CW("stiff", S[2], S[2] + 2.0)
T_BEND = CW("bend", S[3], S[3] + 0.6)
T_CRUSH = CW("crushing", S[3], S[3] + 1.4)
T_LIFT = CW("lifts", S[4], S[4] + 1.4)
T_HARD = CW("hardest", S[5], S[5] + 0.6)
T_GLOVES = CW("gloves", S[5], S[5] + 1.8)

GLOVEC = (235, 235, 240)
GLOVED = (170, 175, 190)
SKINC = (235, 185, 150)
NAILC = (250, 225, 215)
WARN = RED


# ------------------------------------------------------------------ local props
def glove(c, x, y, s, t, a=1.0):
    """A bulky EVA glove (back of hand + four fingers + thumb)."""
    c.save(); c.translate(x, y); c.scale(s, s)
    palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(-110, -40, 110, 180), 50, 50)
    fill(c, palm, GLOVEC, 0.96 * a); stroke(c, palm, GLOVED, 6, a, 0.7)
    for i, fx in enumerate((-78, -26, 26, 78)):
        fh = 150 - abs(i - 1.5) * 18
        fp = skia.Path(); fp.addRoundRect(skia.Rect.MakeLTRB(fx - 24, -40 - fh, fx + 24, -10), 24, 24)
        fill(c, fp, GLOVEC, 0.96 * a); stroke(c, fp, GLOVED, 5, a, 0.7)
        stroke(c, line((fx - 14, -40 - fh * 0.5), (fx + 14, -40 - fh * 0.5)), GLOVED, 3, a, 0.5)  # knuckle seam
    tp = skia.Path(); tp.addRoundRect(skia.Rect.MakeLTRB(-150, -10, -100, 110), 26, 26)             # thumb
    fill(c, tp, GLOVEC, 0.96 * a); stroke(c, tp, GLOVED, 5, a, 0.7)
    c.restore()


def finger_cut(c, x, y, s, t, a=1.0, press=0.0, lift=0.0):
    """Cutaway of a fingertip inside the rigid glove wall, nail lifting as `lift` rises."""
    c.save(); c.translate(x, y); c.scale(s, s)
    # rigid glove wall (top), fixed
    stroke(c, line((-220, -150), (160, -150)), GLOVED, 16, a, 0.9)
    fill(c, (lambda p: (p.addRect(skia.Rect.MakeLTRB(-220, -200, 160, -150)), p)[1])(skia.Path()), GLOVEC, 0.5 * a)
    # finger pushed up against it
    fy = -60 + 30 * (1 - press)
    fp = skia.Path(); fp.addRoundRect(skia.Rect.MakeLTRB(-200, fy, 120, fy + 220), 70, 70)
    fill(c, fp, SKINC, 0.95 * a); stroke(c, fp, (190, 140, 110), 4, a, 0.5)
    # nail on top of the fingertip, lifting at the base
    nx0, nx1 = -40, 110
    np_ = skia.Path(); np_.moveTo(nx0, fy + 6)
    np_.quadTo(nx1 + 20, fy - 10 - 40 * lift, nx1, fy + 10 - 40 * lift)
    np_.quadTo(nx1 - 20, fy + 40, nx0, fy + 40)
    np_.close()
    fill(c, np_, NAILC, 0.95 * a); stroke(c, np_, (210, 180, 170), 3, a, 0.6)
    if lift > 0.2:
        text(c, "LIFTS", nx1 + 70, fy - 30, 40, WARN, lift, wt_="Black")
    if press > 0.1:                                                               # pressure arrows down
        for dx in (-120, -20, 80):
            stroke(c, line((dx, -220), (dx, -160)), WARN, 6, press * a, 0.8)
            for da in (2.5, -2.5):
                stroke(c, line((dx, -160), (dx + math.cos(1.57 + da) * 16, -160 + math.sin(1.57 + da) * 16)), WARN, 6, press * a, 0.8)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_NAILS, 12, 0.3), t):
        glove(c, W / 2, 760, 1.4, t, 1.0)
        if t >= T_NAILS:
            finger_cut(c, 700, 1240, 0.7, t, 1.0, press=0.0, lift=seg(t, T_NAILS, T_NAILS + 0.5))
    cap(c, "ASTRONAUTS LOSE FINGERNAILS", t, S[0] + 0.1, S[1] - 0.08, 300, 72, WHITE)


def sc_fact(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_REMOVE, 14, 0.35), t):
        finger_cut(c, W / 2, 1020, 1.0, t, 1.0, press=0.0, lift=0.0)
        if t >= T_REMOVE:
            # the nail scissored off, preemptively
            stroke(c, line((W / 2 + 40, 860), (W / 2 + 180, 920)), WARN, 7, seg(t, T_REMOVE, T_REMOVE + 0.4), 0.9)
            stroke(c, line((W / 2 + 40, 920), (W / 2 + 180, 860)), WARN, 7, seg(t, T_REMOVE, T_REMOVE + 0.4), 0.9)
            text(c, "REMOVED ON PURPOSE", W / 2, 1360, 46, WARN, seg(t, T_REMOVE, T_REMOVE + 0.4), wt_="Black")
    cap(c, "SOME HAVE THEM REMOVED FIRST", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[2], S[4]), W / 2, 980, punch(t, T_STIFF, 12, 0.3) + punch(t, T_CRUSH, 14, 0.35), t):
        glove(c, 320, 760, 0.8, t, 1.0)
        if t >= T_STIFF:
            text(c, "RIGID &", 320, 500, 40, GLOVED, seg(t, T_STIFF, T_STIFF + 0.4), wt_="Black")
            text(c, "PRESSURIZED", 320, 555, 40, GLOVED, seg(t, T_STIFF, T_STIFF + 0.4), wt_="Black")
        finger_cut(c, 740, 1060, 0.9, t, 1.0, press=seg(t, T_BEND, T_CRUSH + 0.4), lift=seg(t, T_CRUSH, S[4] + 0.6))
        if t >= T_CRUSH:
            text(c, "ONYCHOLYSIS", 740, 760, 40, WARN, seg(t, T_CRUSH, T_CRUSH + 0.4), wt_="Black")
    cap(c, "THE STIFF, PRESSURIZED GLOVE", t, S[2], T_CRUSH - 0.1, 300, 68, GLOVED)
    cap(c, "CRUSHES THE NAIL FOR HOURS", t, T_CRUSH, S[5] - 0.08, 300, 66, WARN)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_GLOVES, 14, 0.35), t):
        glove(c, W / 2, 900, 1.4, t, 1.0)
        if t >= T_GLOVES:
            text(c, "NOT THE VOID — THE GLOVES", W / 2, 1400, 44, GLOVED, seg(t, T_GLOVES, T_GLOVES + 0.4), wt_="Black")
    cap(c, "THE HARDEST PART...", t, S[5], T_GLOVES - 0.1, 300, 100, WHITE)
    cap(c, "...ISN'T THE VOID", t, T_GLOVES, T_NEXT - 0.1 if TEASE else END, 300, 92, GLOVED)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_fact), (S[2] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_NAILS, "ding"), (S[1] - 0.04, "cut"), (T_REMOVE, "whoosh"), (S[2] - 0.04, "cut"),
         (T_CRUSH, "ding"), (S[5] - 0.04, "cut"), (T_GLOVES, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_NAILS - 0.3, T_NAILS + 0.3), hush=(T_CRUSH - 0.1, T_CRUSH + 0.4),
    sheet=[0.0, T_NAILS + 0.4, S[1] + 0.3, T_REMOVE + 0.4, S[2] + 0.3, T_STIFF + 0.4,
           T_CRUSH + 0.4, S[5] + 0.3, T_GLOVES + 0.4])
