# -*- coding: utf-8 -*-
"""WL-N17 (neon ultra, March 2027): add up every hair on your head and together they grow about 30 metres a day.

Fact: a scalp has about 100,000 hairs; at any time about 85-90% are growing, at roughly 0.35-0.4 mm a day
(about 1 cm a month, 15 cm a year). 100,000 x 0.9 x 0.35 mm = about 31 m of new hair every day.
Source: American Academy of Dermatology (about 100,000 scalp hairs; hair grows about 6 inches a year);
Cleveland Clinic, "Hair growth cycle" (85-90% of hairs in the growth phase).
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N17", "hair-thirty-metres"
TITLE = "What If You Added Up Every Hair on Your Head? 💇"
LINES = ["Add up every hair on your head.", "Together they grow about thirty metres a day!"]
GAP = [0.45, 0.0]
HOOK = [("ADD UP EVERY HAIR", WHITE), ("ON YOUR HEAD", GOLD)]
CHORDS = [K.F, K.Am, K.C]
RS = np.random.RandomState(5); HR = RS.rand(46, 2)
PPM = 30.0                                                     # reveal scale: pixels per metre


def HOOK_OUT(): return K.S[1] - 0.12


def T_THIRTY(): return K.wt("thirty", "30", after=K.S[1])


def sc_head(c, t):
    """Watt grows a mop of glowing hair; a counter climbs to 100,000"""
    K.stage(c, t)
    k = smooth(seg(t, 0.2, K.S[1] - 0.1))
    s = 2.4; hx, hy = 540, G - (52 + 118 + 46 * 0.72) * s
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 900, 0, t):
        for u, v in HR:                                          # hairs sprout from the crown
            ang = math.radians(-160 + u * 140); L = (80 + 120 * v) * k
            x0, y0 = hx + math.cos(ang) * 105, hy + math.sin(ang) * 105
            sway = 0.08 * math.sin(t * 3 + u * 9)
            x1, y1 = x0 + math.cos(ang + sway) * L, y0 + math.sin(ang + sway) * L
            K.stroke(c, line((x0, y0), (x1, y1)), GOLD, 5, 0.9 * min(1, k * 3), 0.7, core=False)
        K.watt(c, 540, G, s, t, glow=0.4)
        K.counter_text(c, 100000 * k, W / 2, 1470, 96, GOLD, seg(t, 0.25, 0.5), suffix=" HAIRS")


def bus(c, x, y, a):
    """a 12 m city bus outline at PPM (360 x 100 px)"""
    r = K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x, y - 100, 360, 100), 14, 14)
    p = K.skia.Path(); p.addRRect(r); K.stroke(c, p, WHITE, 5, a, 0.7)
    for i in range(6):
        w = K.skia.Path(); w.addRect(K.skia.Rect.MakeXYWH(x + 18 + i * 56, y - 84, 42, 36)); K.stroke(c, w, CYAN, 3, a, 0.5, core=False)
    for wx in (x + 70, x + 290):
        K.stroke(c, circle(wx, y, 20), WHITE, 5, a, 0.6)


def sc_line(c, t):
    """one day of growth laid end to end: a 30 m gold line beside two and a half buses (to scale)"""
    K.stage(c, t)
    tt = T_THIRTY()
    k = eout(seg(t, K.S[1], tt + 0.2))
    x0 = 90; L = 30 * PPM * k
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, tt, 10), t):
        for i in range(3):
            bus(c, x0 + i * 360, G - 20, 0.8 if i < 2 else 0.4)
        K.stroke(c, line((x0, 990), (x0 + L, 990)), GOLD, 14, 1.0, 1.2)
        K.dim_arrow(c, x0, x0 + 900, 820, "30 m", GOLD, seg(t, tt - 0.05, tt + 0.4), px=72)
        K.text(c, "ONE DAY OF NEW HAIR", W / 2, 1095, 52, GOLD, seg(t, K.S[1] + 0.2, K.S[1] + 0.5), wt_="ExtraBold")
        K.watt(c, 1000, G - 20, 0.55, t, look=-0.6)


def shots():
    return [(0.0, sc_head), (K.S[1] - 0.04, sc_line)]


def captions(c, t):
    tt = T_THIRTY()
    K.cap(c, "TOGETHER", t, K.S[1], tt - 0.04, 300, 112, WHITE)
    K.cap(c, "30 METRES A DAY", t, tt, K.NUDGE_T - 0.08, 330, 116, GOLD)


def cues():
    tt = T_THIRTY()
    return [(0.02, "open"), (K.S[1], "cut"), (tt, "land"), (tt + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
