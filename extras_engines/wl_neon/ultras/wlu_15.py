# -*- coding: utf-8 -*-
"""WL-N15 (neon ultra, March 2027): one hour of sunlight on Earth is about a whole year of human energy use.

Fact: Earth intercepts sunlight at about 173,000 TW (solar constant 1,361 W/m^2 x pi x (6,371 km)^2). In one hour
that is about 6.2 x 10^20 J = 620 EJ. Humanity's total primary energy use in 2023 was about 620 EJ.
Source: NASA (solar constant ~1,361 W/m^2); Energy Institute, Statistical Review of World Energy 2024
(global primary energy consumption 2023: ~620 EJ).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N15", "one-hour-of-sunlight"
TITLE = "What If We Caught One Hour of Sunlight? ☀️"
LINES = ["One hour of sunlight on Earth.", "That's a whole year of human energy use!"]
GAP = [0.6, 0.0]
HOOK = [("ONE HOUR OF", WHITE), ("SUNLIGHT ON EARTH", GOLD)]
CHORDS = [K.C, K.F, K.C]
BLUE = (70, 150, 255)


def HOOK_OUT(): return K.S[1] - 0.12


def T_YEAR(): return K.wt("year", after=K.S[1])


def sc_sun(c, t):
    """the Sun pours light onto Earth while a clock runs through one hour"""
    K.stage(c, t)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, 0, t):
        K.glow_blob(c, 160, 700, 420, GOLD, 0.6)
        fill(c, circle(160, 700, 170), GOLD, 0.35); K.stroke(c, circle(160, 700, 170), GOLD, 9, 1.0, 1.2)
        for i in range(7):
            ph = (t * 1.2 + i / 7) % 1.0
            y = 580 + i * 40
            x = lerp(340, 640, ph)
            K.stroke(c, line((x, y + (x - 340) * 0.25), (x + 60, y + (x + 60 - 340) * 0.25)), GOLD, 6, 1 - ph, 0.9)
        K.ball(c, 760, 880, 150, BLUE, 1.0, 6)
        cx, cy, r = 540, 1150, 100                               # the clock: one full turn = one hour
        k = smooth(seg(t, 0.2, K.S[1] - 0.1))
        K.stroke(c, circle(cx, cy, r), WHITE, 6, 1.0, 0.6)
        p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(cx - r, cy - r, 2 * r, 2 * r), -90, 360 * k)
        K.stroke(c, p, GOLD, 14, 1.0, 1.0)
        a = math.radians(-90 + 360 * k)
        K.stroke(c, line((cx, cy), (cx + math.cos(a) * r * 0.8, cy + math.sin(a) * r * 0.8)), WHITE, 7, 1.0, 0.6)
        K.text(c, f"{int(60 * k)} MIN", cx, cy + 160, 56, GOLD, 1.0, wt_="ExtraBold")


def bar(c, x, yb, h, colr, k):
    p = K.skia.Path(); p.addRect(K.skia.Rect.MakeXYWH(x - 110, yb - h * k, 220, h * k))
    fill(c, p, colr, 0.35); K.stroke(c, p, colr, 7, 1.0, 1.0)


def sc_compare(c, t):
    """two bars of energy that come out equal: 1 hour of sunlight vs 1 year of everything humans use"""
    K.stage(c, t)
    ty = T_YEAR()
    k1 = eout(seg(t, K.S[1], K.S[1] + 0.6)); k2 = eout(seg(t, ty - 0.3, ty + 0.4))
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, ty + 0.1, 10), t):
        bar(c, 320, 1230, 560, GOLD, k1)
        bar(c, 760, 1230, 560, CYAN, k2)
        K.text(c, "1 HOUR", 320, 1300, 64, GOLD, k1, wt_="Black")
        K.text(c, "OF SUNLIGHT", 320, 1360, 44, GOLD, k1, wt_="ExtraBold")
        K.text(c, "1 YEAR", 760, 1300, 64, CYAN, k2, wt_="Black")
        K.text(c, "OF HUMAN ENERGY", 760, 1360, 44, CYAN, k2, wt_="ExtraBold")
        if k2 > 0.95:
            K.stroke(c, line((180, 670), (900, 670)), WHITE, 4, 0.8, 0.6, dash=[18, 14])
            K.text(c, "SAME ENERGY: ~620 EJ", W / 2, 600, 64, WHITE, seg(t, ty + 0.3, ty + 0.6), wt_="Black")


def shots():
    return [(0.0, sc_sun), (K.S[1] - 0.04, sc_compare)]


def captions(c, t):
    K.cap(c, "A WHOLE YEAR", t, T_YEAR(), K.NUDGE_T - 0.08, 330, 130, GOLD)


def cues():
    return [(0.02, "open"), (K.S[1], "cut"), (T_YEAR() + 0.1, "land"), (T_YEAR() + 0.5, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
