# -*- coding: utf-8 -*-
"""WL-N06 (neon ultra, February 2027): about forty tonnes of space dust fall on Earth every day; some lands on roofs.

Facts: NASA puts the meteoritic material falling on Earth at about 44 tonnes (48.5 US tons) a day (NASA Science,
"Meteors & Meteorites: Facts"); Rojas et al., Earth Planet. Sci. Lett. 560, 116794 (2021) measure ~15,000 t/yr of
extraterrestrial dust in total (about 41 t a day), 5,200 t/yr of it reaching the ground as micrometeorites.
Rooftops: Genge et al., Geology 45(2), 119 (2017) found 500 micrometeorites (about 0.3 mm across) in roof gutters in
Oslo, Paris and Berlin.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N06", "space-dust"
TITLE = "What Falls on Your Roof From Space Every Day? ✨"
LINES = ["Every day, forty tonnes of space dust hit Earth.", "Some is probably on your roof!"]
GAP = [0.34, 0.0]
HOOK = [("SPACE DUST FALLS", WHITE), ("EVERY DAY", GOLD)]
CHORDS = [K.Am, K.F, K.C]
BLUE = (70, 150, 255)
EX, EY, ER = 540, 930, 250                                     # Earth on screen
_P = np.random.RandomState(11).rand(70, 3)                     # dust: angle, rate, phase


def HOOK_OUT(): return K.wt("forty", "40") - 0.12


def T_ROOF(): return K.wt("your", after=K.S[1])


def T_PROB(): return K.wt("probably", after=K.S[1])


def earth(c, t, a=1.0):
    K.glow_blob(c, EX, EY, ER * 1.5, BLUE, 0.35 * a)
    K.ball(c, EX, EY, ER, BLUE, a, 7)
    for k, yy in ((0.55, -0.45), (0.85, 0.0), (0.55, 0.45)):                 # latitude lines
        p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(EX - ER * k, EY + ER * yy - ER * 0.12, 2 * ER * k, ER * 0.24))
        K.stroke(c, p, BLUE, 3, 0.35 * a, 0.3, core=False)
    sw = math.sin(t * 0.8)                                                  # a turning meridian
    p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(EX - ER * abs(sw), EY - ER, 2 * ER * abs(sw) + 1, 2 * ER))
    K.stroke(c, p, BLUE, 3, 0.35 * a, 0.3, core=False)
    K.stroke(c, circle(EX, EY, ER + 22), CYAN, 3, 0.45 * a, 0.6, core=False)   # the atmosphere


def dust(c, t, a=1.0):
    """grains streak in from every side and flare as they hit the air"""
    for ang, rate, ph in _P:
        u = (t * (0.35 + 0.45 * rate) + ph) % 1.0
        th = ang * 2 * math.pi
        d = lerp(440, ER + 22, u)
        ca, sa = math.cos(th), math.sin(th)
        x, y = EX + ca * d, EY + sa * d
        if u < 0.96:
            fa = a * smooth(seg(u, 0.0, 0.3))
            K.stroke(c, line((x + ca * 34, y + sa * 34), (x, y)), GOLD, 3, 0.8 * fa, 0.7, core=False)
            fill(c, circle(x, y, 3.2), WHITE, 0.9 * fa)
        else:
            f = (u - 0.96) / 0.04
            K.glow_blob(c, x, y, 26, GOLD, 0.8 * (1 - f) * a)


def clock(c, x, y, k, a=1.0):
    K.stroke(c, circle(x, y, 46), WHITE, 5, 0.85 * a, 0.6)
    th = -math.pi / 2 + k * 2 * math.pi
    K.stroke(c, line((x, y), (x + 34 * math.cos(th), y + 34 * math.sin(th))), GOLD, 6, a, 0.8)
    fill(c, circle(x, y, 6), WHITE, a)


def sc_earth(c, t):
    """Earth with dust raining in from every side; a 24-hour clock sweeps once while the tonnes add up to 40"""
    K.stage(c, t, ground=False)
    t40 = K.wt("forty", "40")
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, t40, 10), t):
        dust(c, t)
        earth(c, t)
        k = smooth(seg(t, 0.2, t40 + 0.25))
        clock(c, 330, 1400, k)
        K.text(c, f"{int(round(40 * k))} TONNES", 620, 1400, 72, GOLD, 1.0, wt_="ExtraBold")
        K.text(c, "IN 24 H", 620, 1470, 40, DIM, seg(t, 0.2, 0.5), wt_="ExtraBold")
        K.ring(c, EX, EY, t, t40, ER + 120, GOLD, 0.6)


HX, HW, HB, HT = 650, 340, G, 1060                             # house: centre x, width, base, eaves
ROOF = [(HX - HW / 2 - 30, HT), (HX, 870), (HX + HW / 2 + 30, HT)]
_R = np.random.RandomState(5).rand(14, 2)


def roof_pt(u):
    (x0, y0), (x1, y1), (x2, y2) = ROOF
    return (lerp(x0, x1, u * 2), lerp(y0, y1, u * 2)) if u < 0.5 else (lerp(x1, x2, u * 2 - 1), lerp(y1, y2, u * 2 - 1))


def house(c, a=1.0):
    p = K.skia.Path(); p.addRect(K.skia.Rect.MakeLTRB(HX - HW / 2, HT, HX + HW / 2, HB))
    fill(c, p, CYAN, 0.06 * a); K.stroke(c, p, CYAN, 6, a, 0.9)
    K.stroke(c, K.poly(*ROOF, close=False), GOLD, 8, a, 1.0)
    d = K.skia.Path(); d.addRect(K.skia.Rect.MakeLTRB(HX - 40, HB - 130, HX + 40, HB))
    K.stroke(c, d, CYAN, 5, 0.8 * a, 0.6, core=False)
    w = K.skia.Path(); w.addRect(K.skia.Rect.MakeLTRB(HX + 70, HT + 50, HX + 140, HT + 115))
    K.stroke(c, w, GOLD, 4, 0.7 * a, 0.6, core=False)


def grain(c, x, y, r, a=1.0):
    """a micrometeorite: a melted, rounded grain with a pitted skin"""
    K.glow_blob(c, x, y, r * 1.6, GOLD, 0.35 * a)
    fill(c, circle(x, y, r), (60, 66, 90), 0.95 * a)
    K.stroke(c, circle(x, y, r), WHITE, 5, a, 0.8)
    for dx, dy, rr in ((-0.35, -0.3, 0.16), (0.3, -0.1, 0.12), (-0.1, 0.35, 0.14), (0.38, 0.38, 0.09), (0.0, -0.05, 0.08)):
        K.stroke(c, circle(x + dx * r, y + dy * r, rr * r), DIM, 3, 0.9 * a, 0.3, core=False)


def sc_roof(c, t):
    """a house, Watt beside it; glints settle on the roof; a magnifier shows one grain, 0.3 mm across"""
    K.stage(c, t)
    tr = T_ROOF()
    with K.cam(c, 1.0 + 0.05 * seg(t, K.S[1], K.NUDGE_T), W / 2, 1000, K.punch(t, tr, 9), t):
        house(c)
        K.watt(c, 220, G, 1.25, t, look=0.8)
        for i, (u, ph) in enumerate(_R):                                    # grains settling on the roof
            x, y = roof_pt(0.08 + 0.84 * u)
            t0 = K.S[1] - 0.04 + 0.12 * i
            k = seg(t, t0, t0 + 0.55)
            if k <= 0: continue
            if k < 1:
                yy = lerp(y - 520, y - 6, k * k)
                K.stroke(c, line((x, yy - 44), (x, yy)), GOLD, 4, 0.9, 0.8, core=False)
                fill(c, circle(x, yy, 4), WHITE, 0.9)
            else:
                tw = 0.5 + 0.5 * math.sin(t * 9 + ph * 6)
                fill(c, circle(x, y - 7, 6), GOLD, 0.7 + 0.3 * tw)
                K.glow_blob(c, x, y - 7, 26, GOLD, 0.5 * tw)
        mk = back(seg(t, tr - 0.05, tr + 0.3))                                # the magnifier
        if mk > 0.01:
            gx, gy = roof_pt(0.66)
            mx, my, mr = 860, 720, 140 * mk
            K.stroke(c, line((gx, gy - 8), (mx - mr * 0.6, my + mr * 0.8)), WHITE, 4, 0.7 * mk, 0.5, core=False)
            fill(c, circle(mx, my, mr), (10, 14, 36), 0.85)
            K.stroke(c, circle(mx, my, mr), WHITE, 7, mk, 0.9)
            grain(c, mx, my, 62 * mk, mk)
            K.text(c, "0.3 MM", mx, my + 200, 50, WHITE, seg(t, tr + 0.15, tr + 0.4), wt_="ExtraBold")
            K.ring(c, mx, my, t, tr + 0.1, 220, GOLD, 0.55)


def shots():
    return [(0.0, sc_earth), (K.S[1] - 0.04, sc_roof)]


def captions(c, t):
    K.cap(c, "40 TONNES", t, K.wt("forty", "40"), K.S[1] - 0.12, 300, 126, GOLD)
    K.cap(c, "OF SPACE DUST", t, K.wt("space"), K.S[1] - 0.12, 428, 104, WHITE)
    K.cap(c, "SOME IS", t, K.S[1], K.NUDGE_T - 0.08, 300, 112, WHITE)
    K.cap(c, "ON YOUR ROOF!", t, T_PROB(), K.NUDGE_T - 0.08, 428, 118, GOLD)


def cues():
    c = [(0.02, "open"), (K.wt("forty", "40"), "land"), (K.S[1], "cut"), (T_ROOF(), "ding")]
    for i in (0, 3, 6, 9):
        c.append((K.S[1] - 0.04 + 0.12 * i + 0.55, "tick"))
    return c


if __name__ == "__main__":
    K.main(sys.modules[__name__])
