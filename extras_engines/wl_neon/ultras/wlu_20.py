# -*- coding: utf-8 -*-
"""WL-N20 (neon ultra, April 2027, WL-E40): up to half the water on Earth is older than the Sun.

Fact: modelling the chemistry of the young solar system, Cleeves et al. found the Sun's disc could not have made all
of the heavy water we see; 30-50 % of Earth's water must have formed as ice in the cold interstellar cloud before the
Sun was born, about 4.6 billion years ago.
Source: Cleeves L. I. et al., "The ancient heritage of water ice in the solar system", Science 345, 1590 (2014);
University of Michigan news, "The water in your bottle might be older than the Sun" (Sep 2014).
New this episode: a timeline reveal: the glass's molecules fly back past the Sun's birth into a cold cloud.
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N20", "water-older-than-sun"
TITLE = "What If Your Water Was Older Than the Sun? 💧"
LINES = ["Up to half the water in your glass", "formed in space before the Sun was born!"]
GAP = [0.45, 0.0]
SPEED = 0.86
HOOK = [("WHAT IF YOUR WATER", WHITE), ("WAS OLDER THAN THE SUN?", GOLD)]
CHORDS = [K.Em, K.C, K.Am]
FOLLOW_REASON = "NEXT: THE LONGEST TRIP IN NATURE"
_R = np.random.RandomState(20).rand(26, 3)


def HOOK_OUT(): return K.S[0] + 0.1


def T_HALF(): return K.wt("half", after=K.S[0])
def T_SUN(): return K.wt("sun", after=K.S[1])
def T_BEFORE(): return K.wt("before", after=K.S[1])


def molecule(c, x, y, s, a=1.0, rot=0.0):
    """H2O in neon: one oxygen, two hydrogens at 104.5 degrees"""
    for ang in (-52.25, 52.25):
        r = math.radians(ang + rot - 90)
        hx, hy = x + math.cos(r) * 34 * s, y - math.sin(r) * 34 * s
        K.stroke(c, line((x, y), (hx, hy)), WHITE, 3 * s, a, 0.5, core=False)
        K.stroke(c, circle(hx, hy, 9 * s), WHITE, 3 * s, a, 0.8)
    fill(c, circle(x, y, 15 * s), CYAN, 0.25 * a); K.stroke(c, circle(x, y, 15 * s), CYAN, 4 * s, a, 1.0)


def glass(c, x, y, s, t, a=1.0):
    p = K.poly((x - 120 * s, y - 330 * s), (x - 95 * s, y), (x + 95 * s, y), (x + 120 * s, y - 330 * s), close=False)
    K.stroke(c, p, WHITE, 6 * s, a, 0.9)
    wl = y - 250 * s + 6 * math.sin(t * 3) * s
    w = K.poly((x - 114 * s, wl), (x - 95 * s, y), (x + 95 * s, y), (x + 114 * s, wl))
    fill(c, w, CYAN, 0.18 * a); K.stroke(c, line((x - 114 * s, wl), (x + 114 * s, wl)), CYAN, 5 * s, a, 1.0)
    return wl


def sc_glass(c, t):
    """a glass of water; on 'half' the left half of its molecules light up gold"""
    K.stage(c, t)
    th = T_HALF()
    with K.cam(c, 1.0 + 0.06 * seg(t, 0, K.S[1]), W / 2, 980, K.punch(t, th, 6), t):
        glass(c, W / 2, G, 1.6, t)
        kh = seg(t, th - 0.05, th + 0.3)
        for i, (u, v, r) in enumerate(_R[:16]):
            x = W / 2 + (u - 0.5) * 300; y = G - 40 - v * 340
            old = i % 2 == 0 and kh > 0
            molecule(c, x + 6 * math.sin(t * 2 + i), y + 6 * math.cos(t * 2.4 + i), 1.0, 1.0, r * 360 + t * 40)
            if old:
                K.glow_blob(c, x, y, 50, GOLD, 0.6 * kh)
        K.text(c, "UP TO HALF", W / 2, G + 110, 64, GOLD, kh, wt_="ExtraBold")


def sc_time(c, t):
    """a timeline: today on the right, the Sun's birth 4.6 billion years ago, and a cold cloud of ice even earlier"""
    K.stage(c, t, ground=False)
    ts = T_SUN()
    k = eout(seg(t, K.S[1], ts + 0.2))
    with K.cam(c, 1.0, W / 2, 960, K.punch(t, ts, 10), t):
        y = 1180
        K.stroke(c, line((80, y), (1000, y)), DIM, 5, 0.9, 0.6, core=False)
        xs = 600                                                         # the Sun's birth
        K.text(c, "TODAY", 930, y + 70, 40, WHITE, 1.0, wt_="ExtraBold")
        ks = seg(t, T_BEFORE() - 0.1, T_BEFORE() + 0.3)
        K.glow_blob(c, xs, y - 200, 200 * ks, GOLD, 0.7 * ks)
        K.stroke(c, circle(xs, y - 200, 90 * back(ks)), GOLD, 7, ks, 1.2)
        K.text(c, "SUN IS BORN", xs, y + 70, 44, GOLD, ks, wt_="ExtraBold")
        K.text(c, "4.6 BILLION YEARS AGO", xs, y + 124, 38, GOLD, ks, wt_="ExtraBold")
        K.stroke(c, line((xs, y - 22), (xs, y + 22)), GOLD, 5, ks, 0.9)
        for i, (u, v, r) in enumerate(_R):                                # ice cloud at the far left, older still
            cx = 90 + u * 240; cy = y - 120 - v * 340
            fill(c, circle(cx, cy, 8 + r * 8), CYAN, 0.35 * k)
        K.glow_blob(c, 210, y - 290, 240, CYAN, 0.25 * k)
        K.text(c, "COLD CLOUD", 210, y - 520, 44, CYAN, k, wt_="ExtraBold")
        K.text(c, "OF ICE", 210, y - 468, 44, CYAN, k, wt_="ExtraBold")
        # a molecule flies from today back to the cloud
        mx = lerp(930, 210, k); my = y - 160 - 140 * math.sin(math.pi * k)
        molecule(c, mx, my, 1.2, 1.0, t * 90)
        K.glow_blob(c, mx, my, 60, GOLD, 0.6)


def shots():
    return [(0.0, sc_glass), (K.S[1] - 0.04, sc_time)]


def captions(c, t):
    K.cap(c, "MADE BEFORE THE SUN", t, T_BEFORE(), K.NUDGE_T - 0.08, 330, 104, GOLD)


def cues():
    return [(0.02, "open"), (T_HALF(), "land"), (K.S[1], "cut"), (T_SUN(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
