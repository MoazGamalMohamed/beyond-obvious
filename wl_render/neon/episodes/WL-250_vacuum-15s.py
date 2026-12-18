# -*- coding: utf-8 -*-
"""WL-250 "What If You Spent 15 Seconds in Space With No Suit?" — Feb 11 2027, B slot. Neon kit episode.

Spine: hook (tear your suit off in vacuum -> you would NOT pop like a balloon) -> fact (you would not
freeze solid either; ~15 useful seconds) -> your skin holds the pressure, blood stays liquid (not boiling)
-> the real enemy isn't cold or vacuum, it is simply no air (consciousness drains in ~15 s) -> one rule:
never hold your breath or the pressure tears your lungs -> value (pulled back inside within a minute, you
could walk away). Follow + UP NEXT. Grounded in the 1965 NASA vacuum-chamber accident (Jim LeBlanc,
~14 s to blackout) and Roth (1968) NASA review of rapid decompression; ebullism, time of useful consciousness.
"""
SPEC = {
    "id": "WL-250", "slug": "vacuum-15s",
    "title": "What If You Spent 15 Seconds in Space With No Suit?",
    "lines": [
        "Picture tearing your suit off in open space. You would not pop like a balloon.",
        "You would not freeze solid either. You would get about fifteen useful seconds.",
        "Your skin holds the pressure in, so your blood stays liquid, not boiling.",
        "The real enemy isn't the cold or the vacuum. It is simply no air.",
        "And never hold your breath, or the falling pressure tears your lungs apart.",
        "Pulled back inside within a minute, you could actually walk away.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "You don't explode: skin + tissue hold ~1 atm of internal pressure; no sudden rupture",
        "Time of useful consciousness in vacuum ~= 15 s (deoxygenated blood reaching the brain)",
        "Blood stays liquid (vascular pressure); ebullism only wets exposed surfaces (saliva, tears)",
        "1965 NASA chamber accident (Jim LeBlanc): ~14 s to blackout, recovered on recompression; Roth 1968",
        "Danger is anoxia, not cold/pressure; never hold breath (lung over-expansion); survivable if repressurized ~<1 min",
    ],
    "next_tease": "THE WORLD'S LARGEST LAKE?",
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
T_POP = CW("pop", S[0], S[0] + 1.9)
T_FREEZE = CW("freeze", S[1], S[1] + 0.4)
T_FIFTEEN = CW("useful", S[1], S[1] + 2.0)   # "fifteen" is written "15"; key off "useful"
T_BLOOD = CW("blood", S[2], S[2] + 1.1)
T_BOIL = CW("boiling", S[2], S[2] + 1.8)
T_ENEMY = CW("enemy", S[3], S[3] + 0.5)
T_AIR = CW("air", S[3], S[3] + 2.1)
T_BREATH = CW("breath", S[4], S[4] + 0.9)
T_LUNG = CW("lungs", S[4], S[4] + 2.0)
T_MIN = CW("inside", S[5], S[5] + 0.6)
T_WALK = CW("walk", S[5], S[5] + 1.9)

SKINC = CYAN
WARN = RED
O2C = (150, 210, 255)


# ------------------------------------------------------------------ local props
def astro(c, x, y, s, t, a=1.0, faint=0.0):
    """A suitless figure floating; 'faint' (0..1) droops the arms as consciousness drains."""
    N.character(c, x, y, s, t, a)
    # drifting limbs: lower them as faint rises
    for sgn in (-1, 1):
        ang = sgn * (0.5 - 0.4 * faint)
        x2 = x + sgn * 54 * s * math.cos(ang); y2 = y - 6 * s + 60 * s * (0.3 + 0.7 * faint)
        stroke(c, line((x + sgn * 26 * s, y - 10 * s), (x2, y2)), WHITE, 7 * s, a, 0.85)


def balloon(c, x, y, r, pop, a=1.0):
    """A balloon that bursts as pop(0..1) rises; drawn crossed out (what does NOT happen to you)."""
    if pop < 0.5:
        bl = skia.Path(); bl.addOval(skia.Rect.MakeLTRB(x - r, y - r * 1.15, x + r, y + r * 0.9))
        fill(c, bl, (120, 40, 60), 0.7 * a); stroke(c, bl, (230, 110, 140), 5, a, 0.8)
        stroke(c, line((x, y + r * 0.9), (x, y + r * 1.4)), (230, 110, 140), 4, a, 0.7)
    else:
        for i in range(10):
            ang = i * math.pi / 5; rr = r * (0.9 + 0.8 * (pop - 0.5) * 2)
            stroke(c, line((x, y), (x + math.cos(ang) * rr, y + math.sin(ang) * rr)), (230, 110, 140), 5, a * (1 - (pop - 0.5)), 0.7)
    # red "not you" slash over the balloon
    stroke(c, line((x - r * 1.3, y - r * 1.3), (x + r * 1.3, y + r * 1.3)), WARN, 7, a, 0.9)


def o2_glyph(c, x, y, s, a=1.0, crossed=0.0):
    for dx in (-26 * s, 26 * s):
        c.drawCircle(x + dx, y, 24 * s, skia.Paint(AntiAlias=True, Color=col(O2C, 0.85 * a)))
        stroke(c, circle(x + dx, y, 24 * s), WHITE, 3, a, 0.6)
    text(c, "O", x, y + 2, 34 * s, (10, 16, 36), a, wt_="Black")
    if crossed > 0:
        stroke(c, line((x - 60 * s, y - 60 * s), (x + 60 * s, y + 60 * s)), WARN, 8, crossed * a, 0.95)


def ring(c, x, y, r, frac, a=1.0, color=WHITE):
    stroke(c, circle(x, y, r), DIM, 7, 0.5 * a, 0.5)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), -90, 360 * frac)
    stroke(c, arc, color, 9, a, 0.95)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_POP, 14, 0.4), t):
        astro(c, 430, 980, 1.0, t, 1.0, faint=0.0)
        pk = seg(t, T_POP - 0.5, T_POP + 0.6)
        if pk > 0:
            balloon(c, 760, 840, 70, pk, pk)
            text(c, "NOT YOU", 760, 1000, 42, WARN, seg(t, T_POP + 0.1, T_POP + 0.5), wt_="Black")
    cap(c, "SUIT OFF IN OPEN SPACE", t, S[0] + 0.1, T_POP - 0.1, 300, 84, WHITE)
    cap(c, "YOU WOULDN'T POP LIKE A BALLOON", t, T_POP, S[1] - 0.08, 300, 66, SKINC)


def sc_body(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_FIFTEEN, 14, 0.35) + punch(t, T_BOIL, 10, 0.3), t):
        astro(c, 430, 1000, 1.0, t, 1.0, faint=0.0)
        ring(c, 430, 1000, 150, seg(t, T_FIFTEEN, S[2] + 1.2), 1.0, SKINC)
        if t >= T_FIFTEEN:
            text(c, "~15 s", 430, 1010, 70, WHITE, seg(t, T_FIFTEEN, T_FIFTEEN + 0.4), wt_="Black")
            text(c, "USEFUL", 430, 1075, 36, SKINC, seg(t, T_FIFTEEN, T_FIFTEEN + 0.4), wt_="ExtraBold")
        if t >= S[2]:   # blood stays liquid: a droplet on the skin, held, not bubbling
            dx, dy = 820, 900
            dp = skia.Path(); dp.moveTo(dx, dy - 34); dp.cubicTo(dx + 30, dy, dx + 20, dy + 34, dx, dy + 34)
            dp.cubicTo(dx - 20, dy + 34, dx - 30, dy, dx, dy - 34)
            fill(c, dp, (200, 60, 80), 0.85 * seg(t, S[2], S[2] + 0.4)); stroke(c, dp, (240, 120, 140), 3, seg(t, S[2], S[2] + 0.4), 0.8)
            text(c, "BLOOD STAYS LIQUID", 820, dy + 90, 36, (240, 150, 160),
                 seg(t, T_BLOOD, T_BLOOD + 0.4) * (1 - seg(t, S[3] - 0.3, S[3])), wt_="ExtraBold")
    cap(c, "NOT FROZEN. SKIN HOLDS YOU TOGETHER", t, S[1], S[2] - 0.08, 300, 60, WHITE)
    cap(c, "YOUR BLOOD DOESN'T BOIL", t, S[2], S[3] - 0.08, 300, 78, SKINC)


def sc_why(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_AIR, 16, 0.4) + punch(t, T_LUNG, 12, 0.3), t):
        astro(c, 430, 1000, 1.0, t, 1.0, faint=seg(t, T_AIR, S[4] + 1.0))
        o2_glyph(c, 820, 760, 1.3, 1.0, crossed=seg(t, T_AIR, T_AIR + 0.5))
        if t >= T_AIR:
            text(c, "NO OXYGEN", 820, 920, 46, WARN, seg(t, T_AIR, T_AIR + 0.4), wt_="Black")
        if t >= T_BREATH:   # the rule: don't hold your breath
            text(c, "DON'T HOLD YOUR BREATH", W / 2, 1360, 50, WARN,
                 seg(t, T_BREATH, T_BREATH + 0.4) * (1 - seg(t, S[5] - 0.3, S[5])), wt_="Black")
    cap(c, "THE ENEMY ISN'T COLD. IT'S NO AIR", t, S[3], T_BREATH - 0.1, 300, 62, WARN)
    cap(c, "HOLDING YOUR BREATH TEARS YOUR LUNGS", t, T_BREATH, S[5] - 0.08, 300, 54, WARN)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * seg(t, S[5], END), W / 2, 980, punch(t, T_WALK, 14, 0.35), t):
        astro(c, 430, 1000, 1.0, t, 1.0, faint=max(0.0, 0.7 - seg(t, S[5], T_WALK)))
        ring(c, 430, 1000, 150, 1.0 - seg(t, S[5], T_WALK), 1.0, SKINC)   # the clock winds back
        if t >= T_WALK:
            text(c, "BACK IN A MINUTE = ALIVE", W / 2, 700, 54, SKINC, seg(t, T_WALK, T_WALK + 0.4), wt_="Black")
    cap(c, "PULLED IN WITHIN A MINUTE...", t, S[5], T_WALK - 0.1, 300, 80, WHITE)
    cap(c, "...AND YOU WALK AWAY", t, T_WALK, T_NEXT - 0.1 if TEASE else END, 300, 86, SKINC)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_body), (S[3] - 0.04, sc_why), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_POP, "ding"), (S[1] - 0.04, "cut"), (T_FIFTEEN, "whoosh"), (S[2] - 0.04, "cut"),
         (T_AIR, "land"), (T_BREATH, "ding"), (S[5] - 0.04, "cut"), (T_WALK, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "Dm"), (S[5], END + 1, "G")],
    riser=(T_FIFTEEN - 0.3, T_FIFTEEN + 0.3), hush=(T_AIR - 0.1, T_AIR + 0.4),
    sheet=[0.0, T_POP + 0.4, S[1] + 0.3, T_FIFTEEN + 0.4, S[2] + 0.4, T_AIR + 0.4,
           T_BREATH + 0.4, S[5] + 0.3, T_WALK + 0.4])
