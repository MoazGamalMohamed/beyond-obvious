# -*- coding: utf-8 -*-
"""WL-N23 (neon ultra, April 2027, WL-E43): the fastest wind gust ever measured: 408 km/h, Barrow Island, 1996.

Fact: the WMO world record for the highest surface wind gust (3-second, not tornado) is 113.2 m/s (408 km/h,
253 mph), measured on Barrow Island, Australia, on 10 April 1996 during Tropical Cyclone Olivia. For scale, Japan's
fastest Shinkansen trains run at up to 320 km/h.
Source: WMO Archive of Weather and Climate Extremes, "Maximum surface wind gust (3-second)" (wmo.int);
Courtney J. et al., Aust. Meteorol. Oceanogr. J. 62, 1 (2012).
New this episode: a neon speedometer that sweeps past the bullet-train mark to 408.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N23", "fastest-wind"
TITLE = "What If You Stood in the Fastest Wind Ever Measured? 🌀"
LINES = ["In 1996, an Australian cyclone", "blew a gust of 408 kilometres an hour!"]
GAP = [0.2, 0.0]
SPEED = 1.14
HOOK = [("WHAT IF YOU STOOD IN", WHITE), ("THE FASTEST WIND EVER?", GOLD)]
CHORDS = [K.Am, K.Dm, K.Em]
FOLLOW_REASON = "NEXT: THE FASTEST TONGUE"


def HOOK_OUT(): return K.S[0] + 0.1


def T_CYC(): return K.wt("cyclone", after=K.S[0])
def T_408(): return K.wt("408", "four", after=K.S[1])


def palm(c, x, y, s, bend, t, a=1.0):
    p = K.skia.Path(); p.moveTo(x, y); p.quadTo(x + 40 * s * bend, y - 220 * s, x + 160 * s * bend, y - 380 * s)
    K.stroke(c, p, (90, 230, 140), 9 * s, a, 0.8)
    tx, ty = x + 160 * s * bend, y - 380 * s
    for i in range(6):
        ang = math.radians(-160 + i * 28) + 0.9 * bend + 0.15 * math.sin(t * 13 + i)
        K.stroke(c, line((tx, ty), (tx + math.cos(ang) * 150 * s, ty + math.sin(ang) * 90 * s + 40 * s)), (90, 230, 140), 6 * s, a, 0.8)


def sc_island(c, t):
    """a small island at night; the cyclone arrives and the palm bends flat"""
    K.stage(c, t, ground=False)
    tc = T_CYC()
    gust = smooth(seg(t, tc - 0.1, tc + 0.8))
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 980, 6 * gust * abs(math.sin(t * 7)), t):
        p = K.skia.Path(); p.moveTo(120, G); p.quadTo(W / 2, G - 150, W - 120, G)
        K.stroke(c, p, GOLD, 6, 0.9, 0.8)
        for i in range(5):
            K.stroke(c, line((40 + i * 200, G + 40 + 12 * math.sin(t * 3 + i)), (140 + i * 200, G + 40 + 12 * math.sin(t * 3 + i + 1))), CYAN, 4, 0.7, 0.6, core=False)
        palm(c, 470, G - 120, 1.2, lerp(0.15, 1.6, gust), t)
        for i in range(14):                                                # wind streaks
            yy = 560 + i * 48; ph = (t * (2.2 + 0.3 * (i % 4)) + i * 0.37) % 1.0
            x0 = lerp(-200, W + 100, ph)
            K.stroke(c, line((x0, yy), (x0 + 220, yy)), WHITE, 3, 0.65 * gust, 0.6, core=False)
        K.text(c, "BARROW ISLAND, AUSTRALIA", W / 2, G + 140, 44, DIM, seg(t, tc, tc + 0.3), wt_="ExtraBold")


def sc_dial(c, t):
    """a neon speedometer 0-450 km/h: the needle passes the bullet-train mark (320) and pins at 408"""
    K.stage(c, t, ground=False)
    t4 = T_408()
    k = eout(seg(t, K.S[1] + 0.1, t4 + 0.35))
    v = 408 * k
    cx, cy, R = W / 2, 1120, 380
    a0, a1 = math.radians(200), math.radians(-20)
    def ang(val): return a0 + (a1 - a0) * val / 450.0
    with K.cam(c, 1.0, W / 2, 980, K.punch(t, t4, 10), t):
        arc = K.skia.Path(); arc.addArc(K.skia.Rect.MakeXYWH(cx - R, cy - R, 2 * R, 2 * R), -200, 220)
        K.stroke(c, arc, DIM, 8, 0.9, 0.7)
        for val in range(0, 451, 50):
            aa = ang(val)
            K.stroke(c, line((cx + math.cos(aa) * (R - 30), cy - math.sin(aa) * (R - 30)), (cx + math.cos(aa) * R, cy - math.sin(aa) * R)), WHITE, 4, 0.9, 0.6, core=False)
            if val % 100 == 0:
                K.text(c, str(val), cx + math.cos(aa) * (R - 85), cy - math.sin(aa) * (R - 85), 40, DIM, 1.0, wt_="ExtraBold")
        at = ang(320)                                                       # bullet-train mark
        K.stroke(c, line((cx + math.cos(at) * (R + 10), cy - math.sin(at) * (R + 10)), (cx + math.cos(at) * (R + 60), cy - math.sin(at) * (R + 60))), CYAN, 6, 1.0, 1.0)
        K.text(c, "BULLET TRAIN 320", cx + math.cos(at) * (R + 60), cy - math.sin(at) * (R + 60) - 70, 38, CYAN, 1.0, wt_="ExtraBold")
        av = ang(v)
        K.stroke(c, line((cx, cy), (cx + math.cos(av) * (R - 135), cy - math.sin(av) * (R - 135))), RED, 9, 1.0, 1.3)
        fill(c, circle(cx, cy, 22), RED, 1.0)
        K.counter_text(c, v, cx, cy + 150, 150, GOLD, 1.0)
        K.text(c, "KM/H", cx, cy + 260, 54, GOLD, 1.0, wt_="ExtraBold")


def shots():
    return [(0.0, sc_island), (K.S[1] - 0.04, sc_dial)]


def captions(c, t):
    K.cap(c, "TROPICAL CYCLONE OLIVIA", t, T_CYC(), K.S[1] - 0.06, 300, 88, WHITE)
    K.cap(c, "408 KM/H GUST", t, T_408(), K.NUDGE_T - 0.08, 330, 120, GOLD)


def cues():
    return [(0.02, "open"), (T_CYC(), "drop"), (K.S[1], "cut"), (T_408(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
