# -*- coding: utf-8 -*-
"""WL-N04 (neon ultra, February 2027): on Mercury a year is 88 days, so four birthdays every Earth year.

Fact: Mercury's orbital period is 87.97 Earth days (NASA Mercury fact sheet); 365.25 / 87.97 = 4.15 Mercury
years per Earth year. Orbits are drawn schematically (radii not to scale); the 4:1 lap ratio is exact enough.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N04", "mercury-birthdays"
TITLE = "What If You Lived on Mercury? 🎂"
LINES = ["On Mercury, a whole year lasts just eighty-eight days.", "You'd have four birthdays every Earth year!"]
GAP = [0.26, 0.0]
HOOK = [("A YEAR ON MERCURY", WHITE), ("88 DAYS", GOLD)]
CHORDS = [K.Am, K.F, K.C]
SX, SY = 540, 990
BLUE = (70, 150, 255); MERC = (205, 200, 215)


def HOOK_OUT(): return K.wt("eighty", "88") - 0.12


def T_FOUR(): return K.wt("four", "4", after=K.S[1])


def system(c, t, laps_m, laps_e, rm=220, re=380, a=1.0, sun=1.0):
    K.glow_blob(c, SX, SY, 260, GOLD, 0.45 * sun * a)
    fill(c, circle(SX, SY, 95), GOLD, 0.25 * a); K.stroke(c, circle(SX, SY, 95), GOLD, 7, a, 1.1)
    for r, colr in ((rm, MERC), (re, BLUE)):
        K.stroke(c, circle(SX, SY, r), colr, 3, 0.55 * a, 0.4, dash=(14, 12), phase=-t * 30, core=False)
    am = -math.pi / 2 + laps_m * 2 * math.pi; ae = -math.pi / 2 + laps_e * 2 * math.pi
    mx, my = SX + rm * math.cos(am), SY + rm * math.sin(am)
    ex, ey = SX + re * math.cos(ae), SY + re * math.sin(ae)
    p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(SX - rm, SY - rm, 2 * rm, 2 * rm), math.degrees(am) - 70, 70)
    K.stroke(c, p, MERC, 8, 0.5 * a, 0.8, core=False)                       # Mercury's light trail
    K.ball(c, mx, my, 26, MERC, a, 5); K.ball(c, ex, ey, 34, BLUE, a, 5)
    return (mx, my), (ex, ey)


def cake(c, x, y, s, t, a=1.0):
    """a neon birthday cake with one candle"""
    if a <= 0.01 or s <= 0.02: return
    w, h = 120 * s, 70 * s
    r = K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - w / 2, y - h, w, h), 12 * s, 12 * s)
    p = K.skia.Path(); p.addRRect(r)
    fill(c, p, PINK, 0.2 * a); K.stroke(c, p, PINK, 5 * s, a, 0.9)
    K.stroke(c, line((x - w / 2, y - h * 0.5), (x + w / 2, y - h * 0.5)), WHITE, 3 * s, 0.7 * a, 0.4, core=False)
    K.stroke(c, line((x, y - h), (x, y - h - 40 * s)), WHITE, 6 * s, a, 0.6)
    fl = 1 + 0.15 * math.sin(t * 23)
    K.glow_blob(c, x, y - h - 52 * s, 40 * s, GOLD, 0.7 * a)
    fill(c, circle(x, y - h - 52 * s, 10 * s * fl), GOLD, a)


def sc_year(c, t):
    """the Sun and two orbits; Mercury runs one full lap while '88 days' is said"""
    K.stage(c, t, ground=False)
    t88 = K.wt("eighty", "88")
    lap = smooth(seg(t, 0.3, t88 + 0.6))
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, t88 + 0.6, 10), t):
        (mx, my), _ = system(c, t, lap, lap / 4.15)
        K.ring(c, SX, SY - 220, t, t88 + 0.6, 140, GOLD, 0.55)
        K.text(c, f"DAY {int(round(lap * 88))}", SX, SY + 470, 64, MERC, 1.0, wt_="ExtraBold")
        K.text(c, "MERCURY", mx, my + 62, 38, MERC, seg(t, 0.2, 0.5), wt_="ExtraBold")
        K.watt(c, 905, 1640, 1.05, t, look=-0.8)


def sc_birthdays(c, t):
    """wide: Mercury laps four times while Earth laps once; a cake pops on every Mercury lap"""
    K.stage(c, t, ground=False)
    t4 = T_FOUR()
    u = smooth(seg(t, K.S[1] - 0.04, K.L[-1]["end"] + 0.1))
    with K.cam(c, 0.9, W / 2, 900, K.punch(t, t4, 9), t):
        _, (ex, ey) = system(c, t, 4.0 * u, u)
        K.text(c, "EARTH", ex, ey + 70, 38, (70, 150, 255), 1.0, wt_="ExtraBold")
        for i in range(4):
            tb = K.S[1] - 0.04 + (K.L[-1]["end"] + 0.1 - K.S[1] + 0.04) * (i + 1) / 4 * 0.97
            ka = back(seg(t, tb - 0.05, tb + 0.25))
            cake(c, 150 + i * 185, 1640, 1.1 * ka, t, seg(t, tb - 0.05, tb + 0.1))
            K.sparks(c, 150 + i * 185, 1530, t, tb, 10, GOLD, 170, i + 2, 0.5)
        K.watt(c, 935, 1640, 1.05, t, look=-0.8, squash=0.25 * K.punch(t, t4, 1.0) if False else 0.0)


def shots():
    return [(0.0, sc_year), (K.S[1] - 0.04, sc_birthdays)]


def captions(c, t):
    t4 = T_FOUR()
    K.cap(c, "88 DAYS", t, K.wt("eighty", "88"), K.S[1] - 0.12, 300, 126, GOLD)
    K.cap(c, "= 1 YEAR", t, K.wt("eighty", "88") + 0.35, K.S[1] - 0.12, 428, 118, WHITE)
    K.cap(c, "4 BIRTHDAYS", t, t4, K.NUDGE_T - 0.08, 300, 122, GOLD)
    K.cap(c, "EVERY YEAR", t, t4 + 0.35, K.NUDGE_T - 0.08, 428, 112, WHITE)


def cues():
    t88 = K.wt("eighty", "88")
    c = [(0.02, "open"), (t88 + 0.6, "land"), (K.S[1], "cut"), (T_FOUR(), "ding")]
    for i in range(4):
        c.append((K.S[1] - 0.04 + (K.L[-1]["end"] + 0.1 - K.S[1] + 0.04) * (i + 1) / 4 * 0.97, "ding2" if i == 3 else "tick"))
    return c


if __name__ == "__main__":
    K.main(sys.modules[__name__])
