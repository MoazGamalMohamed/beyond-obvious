# -*- coding: utf-8 -*-
"""WL-237 "Why Can't Elephants Jump?" — Feb 5 2027, A slot. Neon kit episode.

Spine: hook (every animal jumps -> not the elephant) -> fact (the only mammal that never leaves the ground)
-> even running it keeps a foot down -> why (legs are weight-bearing pillars, not springs; the landing would
break its bones) -> value (the biggest land animal is the only one that never catches air). Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-237", "slug": "elephants-jump",
    "title": "Why Can't Elephants Jump?",
    "lines": [
        "Almost every animal can jump. Not the elephant.",
        "It's the only mammal that can never leave the ground.",
        "Even running flat out, it always keeps a foot down.",
        "Its legs are pillars, built to hold up tons of weight, not to spring.",
        "And at that size, the landing would shatter its own bones.",
        "So the biggest land animal is the only one that never catches air.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "Hutchinson et al., Nature 422, 493-494 (2003): even fast-moving elephants keep at least one foot on the ground (no aerial/suspended phase)",
        "Elephant limbs are near-columnar, load-bearing; limited elastic recoil and huge body mass make jumping impractical",
        "An aerial phase at multi-ton mass would impose bone-breaking landing forces",
    ],
    "next_tease": "WEIGH YOURSELF AT EARTH'S CENTER?",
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
T_JUMP = CW("jump", 0.0, S[0] + 0.5)
T_NOT = CW("not", S[0], S[0] + 1.4)
T_ONLY = CW("only", S[1], S[1] + 0.3)
T_GROUND = CW("ground", S[1], S[1] + 1.6)
T_RUN = CW("running", S[2], S[2] + 0.3)
T_FOOT = CW("foot", S[2], S[2] + 1.6)
T_PILLAR = CW("pillars", S[3], S[3] + 0.3)
T_WEIGHT = CW("weight", S[3], S[3] + 1.6)
T_SIZE = CW("size", S[4], S[4] + 0.3)
T_SHATTER = CW("shatter", S[4], S[4] + 1.0)
T_BIG = CW("biggest", S[5], S[5] + 0.3)
T_AIR = CW("air", S[5], S[5] + 1.8)

GREY = (150, 160, 185)
SPRING = GOLD


# ------------------------------------------------------------------ local props
def elephant(c, x, y, s, t, a=1.0, run=0.0, color=GREY, lift=0.0):
    """feet at (x, y). big body + 4 columnar legs + head/trunk/ear/tusk. run>0 cycles the legs."""
    bx, by = x, y - 150 * s
    # 4 thick pillar legs (one can lift slightly when run, but never all)
    lx = (-96, -40, 44, 100)
    for i, lxx in enumerate(lx):
        ph = math.sin(run * 2 + i * 1.3) if run else 0
        up = max(0, ph) * 26 * s * (1 if i != 0 else 0)          # never the front-left -> always a foot down
        leg = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(bx + lxx * s - 20 * s, by + 50 * s, 40 * s, (y - (by + 50 * s)) - up), 16 * s, 16 * s)
        p = skia.Path(); p.addRRect(leg); fill(c, p, (26, 30, 56), 0.9 * a); stroke(c, p, color, 6 * s, a, 0.8)
    # body
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(bx - 150 * s, by - 90 * s, bx + 150 * s, by + 70 * s), 80 * s, 80 * s))
    fill(c, body, (26, 30, 56), 0.92 * a); stroke(c, body, color, 7 * s, a, 0.85)
    # head at the front-right
    hx, hy = bx + 150 * s, by - 30 * s
    head = skia.Path(); head.addOval(skia.Rect.MakeLTRB(hx - 30 * s, hy - 70 * s, hx + 95 * s, hy + 70 * s))
    fill(c, head, (26, 30, 56), 0.92 * a); stroke(c, head, color, 6 * s, a, 0.85)
    ear = skia.Path(); ear.addOval(skia.Rect.MakeLTRB(hx - 44 * s, hy - 56 * s, hx + 24 * s, hy + 44 * s))
    fill(c, ear, (34, 40, 70), 0.9 * a); stroke(c, ear, color, 5 * s, a, 0.8)
    # trunk curving down
    trunk = skia.Path(); trunk.moveTo(hx + 78 * s, hy - 10 * s)
    trunk.quadTo(hx + 128 * s, hy + 60 * s, hx + 96 * s, hy + 150 * s)
    stroke(c, trunk, color, 22 * s, a, 0.8)
    stroke(c, line((hx + 86 * s, hy + 60 * s), (hx + 128 * s, hy + 74 * s)), WHITE, 7 * s, a, 0.8)   # tusk
    c.drawCircle(hx + 44 * s, hy - 14 * s, 6 * s, skia.Paint(AntiAlias=True, Color=col((18, 20, 40), a)))  # eye


def hopper(c, x, y, s, t, a=1.0):
    """a tiny springy animal mid-hop, for contrast"""
    yy = y - abs(math.sin(t * 3)) * 70 * s
    N.character(c, x, yy, s, t, a, squash=0.2)
    stroke(c, line((x - 10 * s, y + 6), (x + 10 * s, y + 6)), DIM, 4, 0.4 * a, 0.5)  # ground shadow


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_NOT, 14, 0.35), t):
        hopper(c, 230, 1200, 1.0, t, 1 - seg(t, T_NOT, T_NOT + 0.5))
        elephant(c, 640, 1240, 1.2, t, 1.0)
        if t >= T_NOT:
            N.xmark(c, 640, 760, 70, back(seg(t, T_NOT, T_NOT + 0.25)), 1 - seg(t, S[1] - 0.2, S[1]), 14)
            # a crossed-out jump arc over the elephant
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(500, 700, 820, 1000), 200, 140)
            stroke(c, arc, RED, 5, seg(t, T_NOT, T_NOT + 0.4), 0.7, dash=[16, 14])
    cap(c, "EVERYTHING JUMPS...", t, S[0] + 0.1, T_NOT - 0.1, 300, 100)
    cap(c, "EXCEPT ELEPHANTS", t, T_NOT, S[1] - 0.08, 300, 104, RED)


def sc_run(c, t):
    stage(c, t)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FOOT, 12, 0.3), t):
        elephant(c, W / 2, 1240, 1.25, t, 1.0, run=t * 4)
        fk = seg(t, T_FOOT, T_FOOT + 0.4)
        if fk > 0:                                            # spotlight the foot that stays down
            fx = W / 2 - 96 * 1.25
            ring(c, fx, 1240, t, T_FOOT, 120, CYAN, 0.5)
            text(c, "ALWAYS DOWN", fx, 1330, 46, CYAN, fk, wt_="ExtraBold")
    cap(c, "EVEN AT FULL SPEED", t, S[2], T_FOOT - 0.1, 300, 100)
    cap(c, "A FOOT STAYS GROUNDED", t, T_FOOT, S[3] - 0.08, 300, 92, CYAN)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_PILLAR, 12, 0.3) + punch(t, T_SHATTER, 14, 0.3), t):
        # pillar leg vs spring leg, side by side
        px = 360
        pil = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(px - 34, 620, 68, 620), 20, 20)
        p = skia.Path(); p.addRRect(pil); fill(c, p, (26, 30, 56), 0.9); stroke(c, p, GREY, 7, 1.0, 0.85)
        text(c, "PILLAR", px, 1310, 48, GREY, seg(t, T_PILLAR, T_PILLAR + 0.3), wt_="ExtraBold")
        text(c, "HOLDS TONS", px, 560, 44, GREY, seg(t, T_WEIGHT, T_WEIGHT + 0.3), wt_="ExtraBold")
        # heavy weight on the pillar
        wk = seg(t, T_WEIGHT, T_WEIGHT + 0.4)
        if wk > 0:
            for i in range(3): stroke(c, line((px - 60, 600 - i * 10), (px + 60, 600 - i * 10)), GREY, 6, wk, 0.7)
        sx = 760                                              # a coiled spring leg (what elephants DON'T have)
        spr = skia.Path(); spr.moveTo(sx - 40, 640)
        for i in range(8): spr.lineTo(sx + (40 if i % 2 else -40), 640 + i * 76)
        stroke(c, spr, SPRING, 6, 1.0, 0.8)
        text(c, "SPRING", sx, 1310, 48, SPRING, seg(t, T_PILLAR, T_PILLAR + 0.3), wt_="ExtraBold")
        if t >= T_SHATTER:
            N.xmark(c, sx, 940, 80, back(seg(t, T_SHATTER, T_SHATTER + 0.25)), 1 - seg(t, S[5] - 0.2, S[5]), 14)
    cap(c, "LEGS ARE PILLARS, NOT SPRINGS", t, S[3], T_SHATTER - 0.1, 300, 74, GREY)
    cap(c, "A JUMP WOULD BREAK BONES", t, T_SHATTER, S[5] - 0.08, 300, 84, RED)


def sc_value(c, t):
    stage(c, t)
    with cam(c, 1.0 + 0.04 * seg(t, S[5], END), W / 2, 980, punch(t, T_AIR, 14, 0.3), t):
        elephant(c, W / 2, 1240, 1.3, t, 1.0)
        hopper(c, 250, 1200, 0.9, t, 1.0)
        if seg(t, T_AIR, T_AIR + 0.3) > 0:
            stroke(c, line((W / 2 - 200, 1300), (W / 2 + 200, 1300)), CYAN, 5, seg(t, T_AIR, T_AIR + 0.4), 0.7)
            text(c, "0 cm OF AIR", W / 2, 760, 64, CYAN, seg(t, T_AIR, T_AIR + 0.4), wt_="ExtraBold")
    cap(c, "BIGGEST ON LAND", t, S[5], T_AIR - 0.1, 300, 100)
    cap(c, "NEVER CATCHES AIR", t, T_AIR, T_NEXT - 0.1 if TEASE else END, 300, 104, CYAN)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_run), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_NOT, "no"), (S[2] - 0.04, "cut"), (T_FOOT, "ding"), (S[3] - 0.04, "cut"),
         (T_WEIGHT, "drop"), (T_SHATTER, "cut"), (T_AIR, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=None, hush=(T_NOT - 0.15, T_NOT + 0.4),
    sheet=[0.0, T_NOT + 0.4, S[2] + 0.3, T_FOOT + 0.4, S[3] + 0.4, T_WEIGHT + 0.4, T_SHATTER + 0.3,
           S[5] + 0.3, T_AIR + 0.3])
