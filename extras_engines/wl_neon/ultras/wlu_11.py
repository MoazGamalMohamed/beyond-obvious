# -*- coding: utf-8 -*-
"""WL-N11 (neon ultra, March 2027): shrink Earth to an apple and half of all its air would be thinner than a hair.

Fact: about half of the mass of Earth's atmosphere lies below about 5.5 km (the 500 hPa level). Earth's radius is
6,371 km. Shrink Earth to an apple 8 cm across (radius 4 cm): 5.5 / 6371 x 40 mm = 0.035 mm. A human hair is
about 0.05-0.1 mm thick (typically ~0.07 mm), so that layer is about half a hair's width.
Source: NOAA / NASA Earth Observatory (half the atmosphere's mass is below ~5.5 km); NASA planetary fact sheet.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N11", "apple-earth-air"
TITLE = "What If Earth Were the Size of an Apple? 🍎"
LINES = ["Shrink Earth to an apple.", "Half its air is thinner than a hair!"]
GAP = [0.6, 0.0]
HOOK = [("SHRINK EARTH TO", WHITE), ("AN APPLE", GOLD)]
CHORDS = [K.C, K.Am, K.F]
BLUE = (70, 150, 255); APPLE = (255, 80, 90); LEAF = (90, 220, 140)


def HOOK_OUT(): return K.S[1] - 0.12


def T_APPLE(): return K.wt("apple")


def T_THIN(): return K.wt("thinner", after=K.S[1])


def apple(c, x, y, r, t, k, a=1.0):
    """Earth (k=0) morphs into an apple (k=1)"""
    colr = tuple(lerp(b, p, k) for b, p in zip(BLUE, APPLE))
    K.ball(c, x, y, r, colr, a, max(3, r * 0.035))
    if k < 0.99:
        c.save(); c.clipPath(circle(x, y, r * 0.97), doAntiAlias=True)
        for cx0, cy0, s0 in ((-0.35, -0.25, 0.42), (0.3, 0.2, 0.34)):
            cx = x + cx0 * r; cy = y + cy0 * r; s = s0 * r
            p = K.poly((cx - s, cy), (cx - s * 0.4, cy - s * 0.7), (cx + s * 0.5, cy - s * 0.5), (cx + s, cy + s * 0.1),
                       (cx + s * 0.2, cy + s * 0.8), (cx - s * 0.6, cy + s * 0.5))
            fill(c, p, LEAF, 0.35 * a * (1 - k)); K.stroke(c, p, LEAF, max(2, r * 0.02), 0.8 * a * (1 - k), 0.5, core=False)
        c.restore()
    if k > 0.01:                                                  # stem + leaf
        K.stroke(c, line((x, y - r * 0.95), (x + r * 0.08, y - r * 1.25)), (170, 120, 70), max(3, r * 0.06), a * k, 0.6)
        p = K.skia.Path(); p.moveTo(x + r * 0.08, y - r * 1.15)
        p.quadTo(x + r * 0.45, y - r * 1.45, x + r * 0.55, y - r * 1.1); p.quadTo(x + r * 0.3, y - r * 1.0, x + r * 0.08, y - r * 1.15)
        fill(c, p, LEAF, 0.4 * a * k); K.stroke(c, p, LEAF, max(2, r * 0.03), a * k, 0.6)


def sc_apple(c, t):
    K.stage(c, t)
    ta = T_APPLE()
    k = smooth(seg(t, 0.3, ta + 0.2))
    r = lerp(330, 190, k)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, ta + 0.1, 12), t):
        apple(c, W / 2 - 60, 820, r, t, k)
        K.ring(c, W / 2 - 60, 820, t, ta + 0.1, 300, APPLE, 0.5)
        K.watt(c, 880, G, 0.9, t, look=-0.6)


def sc_edge(c, t):
    """zoom on the apple's edge: the half-of-the-air layer (cyan) next to one hair (gold), both to scale"""
    K.stage(c, t, ground=False)
    tt = T_THIN()
    R = 2400; cx, cy = W / 2, 1120 + R                            # a huge arc = the apple surface up close
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, tt, 10), t):
        fill(c, circle(cx, cy, R), APPLE, 0.18); K.stroke(c, circle(cx, cy, R), APPLE, 8, 1.0, 1.0)
        ka = eout(seg(t, K.S[1] + 0.1, K.S[1] + 0.6))
        air = 22                                                 # 0.035 mm at 630 px per mm
        K.stroke(c, circle(cx, cy, R + air / 2), CYAN, air * ka, 0.85, 1.2, core=False)
        K.text(c, "HALF THE AIR: 0.035 mm", W / 2, 1040, 60, CYAN, ka, wt_="ExtraBold")
        kh = eout(seg(t, tt - 0.15, tt + 0.35))                  # a hair, 0.07 mm = 44 px, lies across
        if kh > 0.01:
            y0 = 860
            K.stroke(c, line((140, y0), (140 + 800 * kh, y0 - 30 * kh)), GOLD, 44, 1.0, 1.0)
            K.text(c, "ONE HAIR: 0.07 mm", W / 2, y0 - 110, 60, GOLD, seg(t, tt, tt + 0.3), wt_="ExtraBold")


def shots():
    return [(0.0, sc_apple), (K.S[1] - 0.04, sc_edge)]


def captions(c, t):
    tt = T_THIN()
    K.cap(c, "HALF ITS AIR", t, K.S[1], tt - 0.04, 300, 112, WHITE)
    K.cap(c, "THINNER THAN A HAIR", t, tt, K.NUDGE_T - 0.08, 330, 104, GOLD)


def cues():
    return [(0.02, "open"), (T_APPLE() + 0.1, "drop"), (K.S[1], "cut"), (T_THIN(), "land"), (T_THIN() + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
