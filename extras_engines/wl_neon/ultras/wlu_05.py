# -*- coding: utf-8 -*-
"""WL-N05 (neon ultra, February 2027): squeeze the empty space out of every atom and all 8 billion humans fit in a sugar cube.

Physics: an atom's mass sits in a nucleus ~100,000 times narrower than the atom; nuclear matter has a density of about
2.3e17 kg/m3. About 8.2 billion people x ~60 kg (Walpole et al., BMC Public Health 12:439 (2012): global mean adult
body mass 62 kg; children pull the mean lower) is ~5e11 kg, which at nuclear density fills ~2 cm3: one sugar cube.
(A thought experiment: real matter can't be squeezed like this outside a neutron star.)
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N05", "humans-in-a-sugar-cube"
TITLE = "What If You Squeezed the Empty Space Out of Every Human? 🧊"
LINES = ["Squeeze the empty space out of our atoms.", "All of humanity fits in a sugar cube!"]
GAP = [0.5, 0.0]
HOOK = [("ALL 8 BILLION OF US", WHITE), ("IN A SUGAR CUBE", GOLD)]
CHORDS = [K.Am, K.F, K.C]
AX, AY, AR = 540, 900, 330                                      # the atom
_PPL = np.random.RandomState(4).rand(46, 3)


def HOOK_OUT(): return K.wt("empty") - 0.12


def T_ATOMS(): return K.wt("atoms")


def T_CUBE(): return K.wt("sugar", after=K.S[1])


def ein2(k): return k * k


def atom(c, t, r, a=1.0):
    """three electron orbits around a tiny gold nucleus; r = orbit size (shrinks on the squeeze)"""
    for i, rot in enumerate((0, 60, 120)):
        c.save(); c.translate(AX, AY); c.rotate(rot + t * 12)
        p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(-r, -r * 0.36, 2 * r, 0.72 * r))
        K.stroke(c, p, CYAN, 4, 0.75 * a, 0.6, core=False)
        ang = t * (2.6 + i * 0.7) + i * 2.1
        ex, ey = r * math.cos(ang), 0.36 * r * math.sin(ang)
        K.glow_blob(c, ex, ey, 26, CYAN, 0.8 * a); fill(c, circle(ex, ey, 8), WHITE, a)
        c.restore()
    K.glow_blob(c, AX, AY, 40, GOLD, 0.9 * a)
    fill(c, circle(AX, AY, 7), GOLD, a)


def sc_atom(c, t):
    """an atom is almost all empty space; on 'atoms' the orbits crush down onto the nucleus"""
    K.stage(c, t, ground=False)
    ta = T_ATOMS()
    sq = ein2(seg(t, ta - 0.05, ta + 0.35))
    with K.cam(c, 1.0 + 0.06 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, ta + 0.3, 14), t):
        atom(c, t, lerp(AR, 12, sq))
        te = K.wt("empty")
        k = seg(t, te, te + 0.3) * (1 - seg(t, ta - 0.05, ta + 0.1))
        if k > 0.01:                                                        # the empty space, lit up
            K.stroke(c, circle(AX, AY, AR + 30), WHITE, 3, 0.6 * k, 0.5, dash=(14, 14), phase=-t * 40, core=False)
            K.text(c, "EMPTY", AX, AY - 180, 64, WHITE, 0.85 * k, wt_="ExtraBold")
            K.text(c, "EMPTY", AX - 190, AY + 150, 48, DIM, 0.7 * k, wt_="ExtraBold")
            K.text(c, "EMPTY", AX + 200, AY + 120, 48, DIM, 0.7 * k, wt_="ExtraBold")
        K.ring(c, AX, AY, t, ta + 0.3, 200, GOLD, 0.55)
        K.sparks(c, AX, AY, t, ta + 0.3, 14, GOLD, 220, 2, 0.5)
        K.watt(c, 150, 1580, 1.0, t, look=0.7)


CX, CY, CS = 660, G - 38, 76                                    # the sugar cube (centre, side in px): tiny next to Watt


def person(c, x, y, s, colr, a=1.0):
    fill(c, circle(x, y - 46 * s, 11 * s), colr, a)
    p = K.skia.Path(); p.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 12 * s, y - 32 * s, 24 * s, 32 * s), 9 * s, 9 * s))
    fill(c, p, colr, a)


def cube(c, t, a=1.0, glow=0.0):
    K.glow_blob(c, CX, CY, CS * 1.3, WHITE, (0.12 + 0.35 * glow) * a)
    p = K.skia.Path(); p.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(CX - CS / 2, CY - CS / 2, CS, CS), 8, 8))
    fill(c, p, WHITE, 0.22 * a); K.stroke(c, p, WHITE, 5, a, 1.0)
    dd, hh = CS * 0.22, CS * 0.19
    top = K.poly((CX - CS / 2, CY - CS / 2), (CX - CS / 2 + dd, CY - CS / 2 - hh), (CX + CS / 2 + dd, CY - CS / 2 - hh), (CX + CS / 2, CY - CS / 2))
    K.stroke(c, top, WHITE, 5, 0.8 * a, 0.6, core=False)
    side = K.poly((CX + CS / 2, CY - CS / 2), (CX + CS / 2 + dd, CY - CS / 2 - hh), (CX + CS / 2 + dd, CY + CS / 2 - hh), (CX + CS / 2, CY + CS / 2))
    K.stroke(c, side, WHITE, 5, 0.8 * a, 0.6, core=False)
    rs = np.random.RandomState(9).rand(14, 2)                               # sugar crystals
    for u, v in rs:
        fill(c, circle(CX - CS / 2 + 10 + u * (CS - 20), CY - CS / 2 + 10 + v * (CS - 20), 2), WHITE, 0.6 * a)


def sc_cube(c, t):
    """crowds of people stream in from both sides and vanish into one glowing sugar cube; the label counts 8 billion"""
    K.stage(c, t)
    tc = T_CUBE()
    k_in = seg(t, K.S[1] - 0.04, tc + 0.15)
    with K.cam(c, 1.35 + 0.05 * seg(t, K.S[1], K.NUDGE_T), 560, 1150, K.punch(t, tc + 0.15, 12), t):
        K.watt(c, 420, G, 1.45, t, look=0.9)
        if k_in < 1:
            for i, (u, sd, ph) in enumerate(_PPL):                          # the crowd
                side = -1 if i % 2 else 1
                uu = (k_in * 1.6 + ph) % 1.0
                x = lerp(CX + side * (620 + 220 * sd), CX, uu)
                y = G - 6 - 40 * u * (1 - uu)
                s = lerp(1.6, 0.08, uu ** 1.5)
                colr = (GOLD, CYAN, PINK, WHITE)[i % 4]
                person(c, x, y, s, colr, 0.9 * (1 - seg(uu, 0.85, 1.0)))
        cube(c, t, 1.0, seg(t, tc, tc + 0.3) * (1 - seg(t, tc + 0.3, tc + 1.2)))
        K.ring(c, CX, CY, t, tc + 0.15, 150, GOLD, 0.6)
        K.sparks(c, CX, CY, t, tc + 0.15, 14, WHITE, 160, 6, 0.6)
        n = 8.2e9 * smooth(seg(t, K.S[1] - 0.04, tc + 0.15))
        K.counter_text(c, n, W / 2, 1450, 72, GOLD)
        K.text(c, "PEOPLE", W / 2, 1525, 42, DIM, 1.0, wt_="ExtraBold")
        K.text(c, "1 SUGAR CUBE", CX + 40, CY - CS / 2 - 80, 40, WHITE, seg(t, tc + 0.1, tc + 0.4), wt_="ExtraBold")


def shots():
    return [(0.0, sc_atom), (K.S[1] - 0.04, sc_cube)]


def captions(c, t):
    K.cap(c, "ATOMS ARE", t, K.wt("empty"), K.S[1] - 0.12, 300, 112, WHITE)
    K.cap(c, "MOSTLY EMPTY", t, K.wt("empty") + 0.2, K.S[1] - 0.12, 428, 118, CYAN)
    K.cap(c, "ALL OF HUMANITY", t, K.S[1], K.NUDGE_T - 0.08, 300, 112, WHITE)
    K.cap(c, "IN A SUGAR CUBE!", t, K.wt("fits", "fit", after=K.S[1]), K.NUDGE_T - 0.08, 428, 112, GOLD)


def cues():
    return [(0.02, "open"), (K.wt("empty"), "ask"), (T_ATOMS() + 0.3, "drop"), (K.S[1], "cut"), (T_CUBE() + 0.15, "land")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
