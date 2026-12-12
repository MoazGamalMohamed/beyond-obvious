# -*- coding: utf-8 -*-
"""WL-N08 (neon ultra, February 2027): your body makes about 3.8 million new cells every second, ~330 billion a day.

Fact: Sender R. & Milo R., "The distribution of cellular turnover in the human body", Nature Medicine 27, 45-48 (2021):
about 0.33 trillion cells are replaced every day, roughly 3.8 million per second (most of them blood cells).
The first-shot counter runs in real time at 3.8 million per second from frame 0; the day clock lands on
3.8e6 x 86,400 = 328,320,000,000.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N08", "new-cells-every-second"
TITLE = "How Many New Cells Does Your Body Make Every Second? 🔬"
LINES = ["Your body makes about four million new cells every second.", "That's over three hundred billion a day!"]
GAP = [0.3, 0.0]
HOOK = [("NEW CELLS", WHITE), ("EVERY SECOND", GOLD)]
CHORDS = [K.Am, K.F, K.C]
RATE = 3.8e6
WX, WS = 540, 2.3                                              # Watt, big, centre stage
_C = np.random.RandomState(8).rand(260, 3)


def HOOK_OUT(): return K.wt("four", "4") - 0.12


def T_DAY(): return K.wt("billion", after=K.S[1])


def body_pt(u, v):
    """a point inside Watt's bell-shaped body/head (u, v in 0..1)"""
    s = WS; y_feet = G
    by = y_feet - 52 * s; ty = by - 118 * s; hy = ty - 46 * s * 0.72
    if v < 0.25:                                                     # head
        a = u * 2 * math.pi; r = 40 * s * math.sqrt(v / 0.25)
        return WX + math.cos(a) * r, hy + math.sin(a) * r
    yy = lerp(ty + 10 * s, by - 6 * s, (v - 0.25) / 0.75)
    half = lerp(22 * s, 46 * s, (yy - ty) / (by - ty))
    return WX + (u * 2 - 1) * half * 0.9, yy


def pops(c, t, t0, t1, n_per_s=26.0):
    """new cells switching on all over Watt: each a small glowing spark that flares and fades in 0.5 s"""
    for i, (u, v, ph) in enumerate(_C):
        tb = t0 + (i / n_per_s) % max(0.5, t1 - t0) + ph * 0.1
        k = (t - tb) / 0.5
        if not 0 <= k <= 1: continue
        x, y = body_pt(u, v)
        f = math.sin(k * math.pi)
        colr = GOLD if i % 3 else CYAN
        K.glow_blob(c, x, y, 26, colr, 0.55 * f)
        fill(c, circle(x, y, 3 + 3 * f), WHITE, 0.9 * f)


def sc_count(c, t):
    """Watt, big; new cells pop all over him; the live counter adds 3.8 million every second from frame 0"""
    K.stage(c, t)
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 980, K.punch(t, K.wt("four", "4"), 9), t):
        K.watt(c, WX, G, WS, t, look=0.0)
        pops(c, t, 0.0, K.S[1] + 0.5)
        K.counter_text(c, RATE * t, W / 2, 1430, 96, GOLD)
        K.text(c, "NEW CELLS SINCE THIS VIDEO STARTED", W / 2, 1515, 38, DIM, 1.0, wt_="ExtraBold")


def sc_day(c, t):
    """a 24-hour dial sweeps once; the count lands on 328,320,000,000"""
    K.stage(c, t, ground=False)
    td = T_DAY()
    k = smooth(seg(t, K.S[1] - 0.04, td + 0.2))
    x, y, r = 540, 900, 300
    with K.cam(c, 1.0 + 0.04 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, td + 0.2, 10), t):
        K.glow_blob(c, x, y, r * 1.4, GOLD, 0.18)
        K.stroke(c, circle(x, y, r), DIM, 5, 0.8, 0.5, core=False)
        for h in range(24):                                                 # hour ticks
            a = -math.pi / 2 + h / 24 * 2 * math.pi; l = 26 if h % 6 == 0 else 14
            K.stroke(c, line((x + math.cos(a) * (r - l), y + math.sin(a) * (r - l)), (x + math.cos(a) * r, y + math.sin(a) * r)),
                     WHITE, 4 if h % 6 == 0 else 2.5, 0.8, 0.4, core=False)
        if k > 0.002:
            p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(x - r, y - r, 2 * r, 2 * r), -90, 360 * k)
            K.stroke(c, p, GOLD, 14, 1.0, 1.1)
        a = -math.pi / 2 + k * 2 * math.pi
        K.stroke(c, line((x, y), (x + math.cos(a) * (r - 40), y + math.sin(a) * (r - 40))), WHITE, 8, 1.0, 0.7)
        fill(c, circle(x, y, 12), WHITE, 1.0)
        K.text(c, f"{int(k * 24)} H", x, y + 110, 56, WHITE, 1.0, wt_="ExtraBold")
        K.counter_text(c, RATE * 86400 * k, W / 2, 1330, 92, GOLD)
        K.text(c, "NEW CELLS", W / 2, 1410, 44, DIM, 1.0, wt_="ExtraBold")
        K.watt(c, 930, 1700, 1.0, t, look=-0.7)
        K.ring(c, x, y, t, td + 0.2, r + 140, GOLD, 0.6)


def shots():
    return [(0.0, sc_count), (K.S[1] - 0.04, sc_day)]


def captions(c, t):
    K.cap(c, "4 MILLION", t, K.wt("four", "4"), K.S[1] - 0.12, 300, 126, GOLD)
    K.cap(c, "EVERY SECOND", t, K.wt("second"), K.S[1] - 0.12, 428, 112, WHITE)
    K.cap(c, "OVER 300 BILLION", t, K.wt("three", "300", "$300", after=K.S[1]), K.NUDGE_T - 0.08, 300, 112, GOLD)
    K.cap(c, "A DAY!", t, T_DAY(), K.NUDGE_T - 0.08, 428, 118, WHITE)


def cues():
    c = [(0.02, "open"), (K.wt("four", "4"), "ding"), (K.S[1], "cut"), (T_DAY() + 0.2, "land")]
    return c


if __name__ == "__main__":
    K.main(sys.modules[__name__])
