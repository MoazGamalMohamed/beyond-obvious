# -*- coding: utf-8 -*-
"""WL-N07 (neon ultra, February 2027): the deepest hole ever dug is 12 km deep and never got through Earth's crust.

Facts: the Kola Superdeep Borehole (SG-3, Russia) reached 12,262 m in 1989, still the deepest artificial point on Earth
(Guinness World Records; Kozlovsky Ye.A. (ed.), The Superdeep Well of the Kola Peninsula, Springer 1987). Continental
crust there is about 35-45 km thick (USGS / Kola seismic profiles), so the hole went roughly a third of the way through it,
and 12.3 / 6,371 km = 0.19% of the way to Earth's centre. Mount Everest: 8,849 m (2020 survey). Shot 1 is to scale.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N07", "deepest-hole"
TITLE = "What If You Dug the Deepest Hole on Earth? 🕳️"
LINES = ["The deepest hole ever dug goes twelve kilometres down.", "It didn't even get through Earth's crust!"]
GAP = [0.32, 0.0]
HOOK = [("THE DEEPEST HOLE", WHITE), ("EVER DUG", GOLD)]
CHORDS = [K.Am, K.F, K.C]
SURF, PPK, HX = 760, 80.0, 640                                 # surface y, px per km, hole x
ROCK = (150, 120, 95); ORANGE = (255, 140, 60)


def HOOK_OUT(): return K.wt("twelve", "12") - 0.12


def T_12(): return K.wt("twelve", "12")


def rig(c, x, y, a=1.0):
    K.stroke(c, K.poly((x - 46, y), (x, y - 170), (x + 46, y)), GOLD, 6, a, 0.9)
    for k in (0.33, 0.66):
        yy = y - 170 * (1 - k); hw = 46 * k
        K.stroke(c, line((x - hw, yy), (x + hw, yy)), GOLD, 4, 0.8 * a, 0.5, core=False)


def sc_hole(c, t):
    """cross-section, to scale: the drill goes down 12.3 km; Everest, upside down beside it, is shorter"""
    K.stage(c, t, ground=False)
    t12 = T_12()
    d = 12.262 * smooth(seg(t, 0.25, t12 + 0.3))
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 980, K.punch(t, t12 + 0.3, 10), t):
        g = K.skia.GradientShader.MakeLinear([(0, SURF), (0, H)], [K.col(ROCK, 0.22), K.col(ROCK, 0.05)])
        c.drawRect(K.skia.Rect.MakeLTRB(-200, SURF, W + 200, H + 200), K.skia.Paint(Shader=g))
        for k in range(1, 7):                                                # rock strata
            yy = SURF + k * 190 + 14 * math.sin(k * 1.7)
            K.stroke(c, line((-40, yy), (W + 40, yy + 10 * math.sin(k))), ROCK, 2.5, 0.35, 0.2, core=False)
        K.stroke(c, line((-40, SURF), (W + 40, SURF)), DIM, 5, 0.9, 0.7)
        rig(c, HX, SURF)
        K.watt(c, 860, SURF, 0.75, t, look=-0.7)
        yb = SURF + d * PPK
        K.stroke(c, line((HX, SURF), (HX, yb)), CYAN, 7, 1.0, 1.0)
        K.glow_blob(c, HX, yb, 40, GOLD, 0.9); fill(c, circle(HX, yb, 9), WHITE, 1.0)
        K.text(c, f"{int(round(d * 1000)):,} M", HX + 150, yb, 50, GOLD, 1.0, wt_="ExtraBold")
        ke = seg(t, t12 - 0.1, t12 + 0.3)                                   # Everest, flipped, for scale
        if ke > 0.01:
            ev = 8.849 * PPK
            p = K.poly((180, SURF), (250, SURF + ev * 0.55), (300, SURF + ev * 0.8), (340, SURF + ev), (390, SURF + ev * 0.7),
                       (460, SURF + ev * 0.45), (520, SURF))
            fill(c, p, WHITE, 0.06 * ke)
            K.stroke(c, p, WHITE, 4, 0.75 * ke, 0.5, dash=(14, 10), core=False)
            K.text(c, "EVEREST", 350, SURF + 120, 44, WHITE, 0.9 * ke, wt_="ExtraBold")
            K.text(c, "UPSIDE DOWN", 350, SURF + 170, 34, DIM, 0.9 * ke, wt_="ExtraBold")


def sc_earth(c, t):
    """the whole planet in slice: crust, mantle, core; a magnifier on the surface shows the hole stops a third of the way into the crust"""
    K.stage(c, t, ground=False)
    tt = K.wt("through", after=K.S[1])
    ex, ey, R = 540, 1700, 560
    with K.cam(c, 1.0 + 0.04 * seg(t, K.S[1], K.NUDGE_T), W / 2, 980, K.punch(t, tt, 9), t):
        K.glow_blob(c, ex, ey, R * 1.2, ORANGE, 0.25)
        fill(c, circle(ex, ey, R), ROCK, 0.35); K.stroke(c, circle(ex, ey, R), GOLD, 6, 1.0, 1.0)       # crust = the rim line
        fill(c, circle(ex, ey, R * 0.99), ORANGE, 0.22)                                                  # mantle
        fill(c, circle(ex, ey, R * 0.546), GOLD, 0.45); K.stroke(c, circle(ex, ey, R * 0.546), GOLD, 4, 0.8, 0.6, core=False)
        fill(c, circle(ex, ey, R * 0.19), WHITE, 0.6)
        K.text(c, "MANTLE", ex - 270, ey - 280, 40, ORANGE, 0.9, wt_="ExtraBold")
        K.text(c, "CORE", ex, ey - 200, 40, GOLD, 0.9, wt_="ExtraBold")
        sx, sy = ex, ey - R                                                                              # the hole's spot
        mk = back(seg(t, K.S[1] + 0.1, K.S[1] + 0.45))
        if mk > 0.01:
            mx, my, mr = 540, 830, 270 * mk
            K.stroke(c, line((sx, sy), (mx, my + mr)), WHITE, 3, 0.7 * mk, 0.4, core=False)
            c.save(); c.clipPath(circle(mx, my, mr), doAntiAlias=True)
            fill(c, circle(mx, my, mr), (10, 14, 36), 0.95)
            top, cr = my - mr * 0.62, mr * 1.25                                                    # crust band, 40 km tall
            g = K.skia.Path(); g.addRect(K.skia.Rect.MakeLTRB(mx - mr, top, mx + mr, top + cr)); fill(c, g, ROCK, 0.35)
            K.stroke(c, line((mx - mr, top), (mx + mr, top)), DIM, 4, 1.0, 0.6)
            K.stroke(c, line((mx - mr, top + cr), (mx + mr, top + cr)), ORANGE, 4, 0.9, 0.7, dash=(12, 10), core=False)
            hb = top + cr * 12.262 / 40.0 * smooth(seg(t, K.S[1] + 0.3, tt + 0.2))
            K.stroke(c, line((mx - 60, top), (mx - 60, hb)), CYAN, 6, 1.0, 1.0)
            fill(c, circle(mx - 60, hb, 7), WHITE, 1.0)
            K.text(c, "12 KM", mx + 50, hb, 48, GOLD, seg(t, tt - 0.1, tt + 0.2), wt_="ExtraBold")
            K.text(c, "CRUST", mx + 60, top + cr * 0.78, 48, WHITE, 0.9, wt_="ExtraBold")
            c.restore()
            K.stroke(c, circle(mx, my, mr), WHITE, 7, mk, 0.9)
        K.ring(c, 540, 830, t, tt + 0.2, 330, GOLD, 0.6)


def shots():
    return [(0.0, sc_hole), (K.S[1] - 0.04, sc_earth)]


def captions(c, t):
    t12 = T_12()
    K.cap(c, "12 KM DOWN", t, t12, K.S[1] - 0.12, 300, 126, GOLD)
    K.cap(c, "NOT EVEN THROUGH", t, K.S[1], K.NUDGE_T - 0.08, 300, 108, WHITE)
    K.cap(c, "THE CRUST!", t, K.wt("through", after=K.S[1]), K.NUDGE_T - 0.08, 428, 122, GOLD)


def cues():
    return [(0.02, "open"), (T_12() + 0.3, "land"), (K.S[1], "cut"), (K.S[1] + 0.12, "ask"),
            (K.wt("through", after=K.S[1]) + 0.2, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
