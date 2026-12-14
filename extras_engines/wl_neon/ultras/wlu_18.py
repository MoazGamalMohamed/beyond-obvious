# -*- coding: utf-8 -*-
"""WL-N18 (neon ultra, March 2027): on a dark night your eyes could spot one candle flame almost 3 km away.

Fact: measurements of a candle's brightness and of the faintest light a dark-adapted eye can detect put the limit
for seeing a single candle flame at about 2.6 km (2,580-2,760 m), on a clear, moonless night.
Source: Krisciunas K. & Carona D., "At what distance can the human eye detect a candle flame?",
arXiv:1507.06270 (2015).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N18", "candle-three-kilometres"
TITLE = "How Far Away Could You See One Candle? 🕯️"
LINES = ["Light one candle on a dark night.", "You could spot it almost three kilometres away!"]
GAP = [0.45, 0.0]
HOOK = [("LIGHT ONE CANDLE", WHITE), ("ON A DARK NIGHT", GOLD)]
CHORDS = [K.Dm, K.Am, K.C]


def HOOK_OUT(): return K.S[1] - 0.12


def T_THREE(): return K.wt("three", "3", after=K.S[1])


def candle(c, x, y, s, t, a=1.0):
    fl = 1 + 0.08 * math.sin(t * 17) + 0.05 * math.sin(t * 29)
    K.glow_blob(c, x, y - 150 * s, 170 * s * fl, GOLD, 0.55 * a)
    p = K.skia.Path(); p.addRect(K.skia.Rect.MakeXYWH(x - 38 * s, y - 120 * s, 76 * s, 120 * s))
    fill(c, p, WHITE, 0.15 * a); K.stroke(c, p, WHITE, 6 * s, a, 0.7)
    f = K.skia.Path(); f.moveTo(x, y - (230 * fl) * s)
    f.quadTo(x + 34 * s, y - 160 * s, x, y - 128 * s); f.quadTo(x - 34 * s, y - 160 * s, x, y - (230 * fl) * s)
    fill(c, f, GOLD, 0.6 * a); K.stroke(c, f, GOLD, 5 * s, a, 1.2)


def sc_near(c, t):
    K.stage(c, t)
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, 0, t):
        candle(c, 420, G, 2.0, t)
        K.watt(c, 800, G, 1.1, t, look=-0.7)


def sc_far(c, t):
    """the camera pulls back over a dark landscape: Watt at the left, the candle a pinprick 2.6 km away"""
    K.stage(c, t, ground=False)
    tt = T_THREE()
    k = eout(seg(t, K.S[1], tt))
    with K.cam(c, 1.0, W / 2, 960, K.punch(t, tt, 8), t):
        K.stroke(c, line((-40, 1180), (W + 40, 1180)), DIM, 4, 0.75, 0.7, core=False)
        for i in range(9):                                       # far hills
            x = i * 140 - 40
            K.stroke(c, K.poly((x, 1180), (x + 70, 1180 - 40 - (i % 3) * 18), (x + 140, 1180), close=False), DIM, 3, 0.5, 0.4, core=False)
        K.watt(c, 140, 1180, 0.8, t, look=1.0)
        cx = lerp(420, 960, k); cs = lerp(1.0, 0.08, k)
        candle(c, cx, 1180, cs, t)
        K.glow_blob(c, cx, 1180 - 18, 40, GOLD, 0.8 * k)
        fill(c, circle(cx, 1180 - 14, 5), GOLD, k)
        K.dim_arrow(c, 220, 960, 1300, "2.6 km", GOLD, seg(t, tt - 0.05, tt + 0.4), px=72)


def shots():
    return [(0.0, sc_near), (K.S[1] - 0.04, sc_far)]


def captions(c, t):
    tt = T_THREE()
    K.cap(c, "YOUR EYES COULD SPOT IT", t, K.S[1], tt - 0.04, 300, 88, WHITE)
    K.cap(c, "ALMOST 3 KM AWAY", t, tt, K.NUDGE_T - 0.08, 330, 120, GOLD)


def cues():
    tt = T_THREE()
    return [(0.02, "open"), (K.S[1], "cut"), (tt, "land"), (tt + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
