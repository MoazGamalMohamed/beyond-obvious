# -*- coding: utf-8 -*-
"""WL-N16 (neon ultra, March 2027): weigh every mammal on Earth and wild ones are just 4 percent.

Fact: by biomass (carbon), the mammals on Earth are about 60% livestock (mostly cattle and pigs), 36% humans and
only 4% wild mammals.
Source: Bar-On Y. M., Phillips R. & Milo R., "The biomass distribution on Earth", PNAS 115, 6506 (2018).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N16", "wild-mammals-four-percent"
TITLE = "What If You Weighed Every Mammal on Earth? 🐘"
LINES = ["Weigh every mammal on Earth.", "Wild ones make up just four percent!"]
GAP = [0.5, 0.0]
HOOK = [("WEIGH EVERY", WHITE), ("MAMMAL ON EARTH", GOLD)]
CHORDS = [K.Am, K.F, K.C]
GREEN = (120, 240, 150)


def HOOK_OUT(): return K.S[1] - 0.12


def T_FOUR(): return K.wt("four", "4", after=K.S[1])


def kind(n):
    return "wild" if n >= 96 else ("human" if n >= 60 else "farm")


COL = {"farm": CYAN, "human": GOLD, "wild": GREEN}


def sc_pile(c, t):
    """100 blocks drop onto a giant scale: every mammal on Earth, by weight"""
    K.stage(c, t)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, 0, t):
        K.stroke(c, line((190, 1210), (890, 1210)), WHITE, 9, 1.0, 0.8)
        K.stroke(c, K.poly((540, 1210), (480, G), (600, G)), DIM, 6, 0.9, 0.6)
        for n in range(100):
            k = seg(t, 0.15 + n * 0.022, 0.45 + n * 0.022)
            if k <= 0: continue
            i, j = n % 10, n // 10
            x = 230 + i * 62; y = lerp(300, 1170 - j * 62, eout(k))
            r = K.skia.Path(); r.addRect(K.skia.Rect.MakeXYWH(x, y - 54, 54, 54))
            fill(c, r, WHITE, 0.25); K.stroke(c, r, WHITE, 3, 0.8, 0.4, core=False)
        K.watt(c, 930, G, 0.8, t, look=-0.7)


def sc_grid(c, t):
    """the same 100 blocks, coloured: 60 livestock, 36 humans, 4 wild"""
    K.stage(c, t, ground=False)
    tf = T_FOUR()
    k = seg(t, K.S[1], tf - 0.1)
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, tf, 10), t):
        for n in range(100):
            i, j = n % 10, n // 10
            x = 230 + i * 62; y = 1170 - j * 62
            kd = kind(n); on = seg(k * 110, n, n + 8)
            r = K.skia.Path(); r.addRect(K.skia.Rect.MakeXYWH(x, y - 54, 54, 54))
            colr = COL[kd] if on > 0 else WHITE
            fill(c, r, colr, 0.25 + 0.45 * on)
            K.stroke(c, r, colr, 3 + 2 * on, 0.8, 0.6, core=False)
        kl = seg(t, K.S[1] + 0.3, K.S[1] + 0.6)
        K.text(c, "LIVESTOCK 60%", 360, 1290, 48, CYAN, kl, wt_="ExtraBold")
        K.text(c, "HUMANS 36%", 760, 1290, 48, GOLD, seg(t, K.S[1] + 0.6, K.S[1] + 0.9), wt_="ExtraBold")
        K.text(c, "WILD 4%", W / 2, 1390, 72, GREEN, seg(t, tf, tf + 0.3), wt_="Black")
        kw = back(seg(t, tf - 0.05, tf + 0.3))
        if kw > 0.01:
            x, y = 230 + 6 * 62 + 62, 1170 - 9 * 62 - 27
            K.stroke(c, circle(x + 27, y, 150 * kw), WHITE, 6, 1.0, 1.0)
            K.ring(c, x + 27, y, t, tf, 260, GREEN, 0.55)


def shots():
    return [(0.0, sc_pile), (K.S[1] - 0.04, sc_grid)]


def captions(c, t):
    tf = T_FOUR()
    K.cap(c, "WILD ONES?", t, K.S[1], tf - 0.04, 300, 112, WHITE)
    K.cap(c, "JUST 4%", t, tf, K.NUDGE_T - 0.08, 330, 150, GREEN)


def cues():
    tf = T_FOUR()
    return [(0.02, "open")] + [(0.45 + n * 0.22, "tick") for n in range(0, 10)] + [(K.S[1], "cut"), (tf, "land"), (tf + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
