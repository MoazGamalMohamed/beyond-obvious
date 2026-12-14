# -*- coding: utf-8 -*-
"""WL-N12 (neon ultra, March 2027): count every cell in your body and about half of them aren't human.

Fact: a reference adult has about 30 trillion human cells (84% of them red blood cells) and about 38 trillion
bacteria, mostly in the colon: a ratio of about 1.3 to 1, so roughly half the cells in and on you are microbes.
(They are tiny, so together they weigh only about 0.2 kg.)
Source: Sender R., Fuchs S. & Milo R., "Revised estimates for the number of human and bacteria cells in the
body", PLoS Biology 14, e1002533 (2016).
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N12", "half-your-cells"
TITLE = "What If You Counted Every Cell in Your Body? 🦠"
LINES = ["Count every cell in your body.", "About half of them aren't even human!"]
GAP = [0.36, 0.0]
HOOK = [("COUNT EVERY CELL", WHITE), ("IN YOUR BODY", GOLD)]
CHORDS = [K.Am, K.F, K.C]
GREEN = (120, 240, 150)
RS = np.random.RandomState(4)
PTS = RS.rand(260, 3)


def HOOK_OUT(): return K.S[1] - 0.12


def T_HALF(): return K.wt("half", after=K.S[1])


def T_HUMAN(): return K.wt("aren", "even", after=K.S[1])


def body_pts():
    """dots spread over Watt's outline (s = 2.6): round head, torso, legs"""
    out = []
    for u, v, w in PTS:
        if w < 0.2:
            a, r = u * 2 * math.pi, 100 * math.sqrt(v); x, y = 540 + r * math.cos(a), 760 + r * math.sin(a)
        elif w < 0.78: x, y = 540 + (u - 0.5) * (200 + 140 * v), 890 + v * 270
        else: x, y = 540 + (-1 if u < 0.5 else 1) * (30 + 50 * abs(u - 0.5) * 2), 1170 + v * 120
        out.append((x, y))
    return out


def sc_count(c, t):
    K.stage(c, t)
    pts = body_pts()
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, 0, t):
        K.watt(c, 540, G, 2.6, t, a=0.45)
        n = int(len(pts) * smooth(seg(t, 0.2, K.S[1] - 0.1)))
        for i, (x, y) in enumerate(pts[:n]):
            fill(c, circle(x, y, 9), GOLD, 0.9)
        K.counter_text(c, 30e12 * n / len(pts) / 1e12, W / 2, 1470, 96, GOLD, seg(t, 0.3, 0.6), suffix=" TRILLION")


def sc_split(c, t):
    K.stage(c, t)
    pts = body_pts()
    th = T_HALF(); tu = T_HUMAN()
    k = smooth(seg(t, th - 0.1, th + 0.5))
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, th, 10), t):
        K.watt(c, 540, G, 2.6, t, a=0.45)
        for i, (x, y) in enumerate(pts):
            if i % 2 == 0 and k > 0:                              # bacteria: green rods that wiggle
                a = math.sin(t * 6 + i) * 0.5
                K.stroke(c, line((x - 12 * math.cos(a), y - 12 * math.sin(a)), (x + 12 * math.cos(a), y + 12 * math.sin(a))),
                         GREEN, 9, k, 0.9)
                fill(c, circle(x, y, 9), GOLD, 0.9 * (1 - k))
            else:
                fill(c, circle(x, y, 9), GOLD, 0.9)
        kb = eout(seg(t, tu - 0.1, tu + 0.4))                     # the tally, to scale: 30 vs 38 trillion
        if kb > 0.01:
            x0, y0, wpx = 110, 1420, 860
            w1 = wpx * 30 / 68 * kb; w2 = wpx * 38 / 68 * kb
            r1 = K.skia.Path(); r1.addRect(K.skia.Rect.MakeXYWH(x0, y0, w1, 70)); fill(c, r1, GOLD, 0.7)
            r2 = K.skia.Path(); r2.addRect(K.skia.Rect.MakeXYWH(x0 + w1 + 8, y0, w2, 70)); fill(c, r2, GREEN, 0.7)
            K.text(c, "YOU: 30 T", x0 + w1 / 2, y0 + 130, 56, GOLD, kb, wt_="ExtraBold")
            K.text(c, "BACTERIA: 38 T", x0 + w1 + 8 + w2 / 2, y0 + 130, 56, GREEN, kb, wt_="ExtraBold")


def shots():
    return [(0.0, sc_count), (K.S[1] - 0.04, sc_split)]


def captions(c, t):
    th = T_HALF()
    K.cap(c, "ABOUT HALF", t, th, K.NUDGE_T - 0.08, 300, 120, WHITE)
    K.cap(c, "ARE BACTERIA", t, T_HUMAN(), K.NUDGE_T - 0.08, 430, 104, (120, 240, 150))


def cues():
    return [(0.02, "open"), (K.S[1], "cut"), (T_HALF(), "land"), (T_HUMAN(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
