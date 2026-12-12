# -*- coding: utf-8 -*-
"""WL-N09 (neon ultra, February 2027): the Sun holds about 99.8% of all the mass in the solar system.

Fact: NASA Science, "Sun: Facts": the Sun accounts for about 99.8% of the solar system's total mass (1.989e30 kg;
the planets together are ~2.7e27 kg, Jupiter ~1.9e27 kg). The grid in the second shot is 500 dots: 499 for the Sun
(99.8%) and 1 for everything else (0.2%), which is the planets, moons, asteroids and comets together.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N09", "sun-mass-share"
TITLE = "What If You Weighed the Whole Solar System? ☀️"
LINES = ["Weigh the whole solar system.", "The Sun alone is ninety-nine point eight percent!"]
GAP = [0.36, 0.0]
HOOK = [("WEIGH THE WHOLE", WHITE), ("SOLAR SYSTEM", GOLD)]
CHORDS = [K.Am, K.F, K.C]
PLANETS = [(0.9, (200, 200, 210)), (1.6, (255, 200, 120)), (1.7, (70, 150, 255)), (1.2, (255, 110, 80)),
           (5.2, (240, 190, 140)), (4.5, (250, 220, 150)), (3.0, (120, 220, 255)), (2.9, (90, 130, 255))]


def HOOK_OUT(): return K.wt("system") - 0.12


def T_PCT(): return K.wt("ninety", "99", after=K.S[1])


def balance(c, t, tilt, sun_k, pl_k):
    """a neon balance: the Sun in the left pan, all eight planets in the right; tilt in radians (+ = left down)"""
    px, py, arm = 470, 760, 300
    K.stroke(c, line((px, py), (px, G)), DIM, 10, 0.9, 0.6)
    K.stroke(c, K.poly((px - 90, G), (px + 90, G), (px, G - 60)), DIM, 6, 0.9, 0.6)
    ca, sa = math.cos(tilt), math.sin(tilt)
    lx, ly = px - arm * ca, py + arm * sa
    rx, ry = px + arm * ca, py - arm * sa
    K.stroke(c, line((lx, ly), (rx, ry)), WHITE, 9, 1.0, 0.8)
    fill(c, circle(px, py, 14), GOLD, 1.0)
    for x, y in ((lx, ly), (rx, ry)):                                       # chains and pans
        K.stroke(c, line((x, y), (x - 90, y + 200)), DIM, 3, 0.8, 0.3, core=False)
        K.stroke(c, line((x, y), (x + 90, y + 200)), DIM, 3, 0.8, 0.3, core=False)
        p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(x - 120, y + 150, 240, 100), 0, 180)
        K.stroke(c, p, CYAN, 7, 1.0, 0.9)
    if sun_k > 0.01:                                                         # the Sun drops into the left pan
        sy = lerp(ly - 700, ly + 120, eout(sun_k))
        K.glow_blob(c, lx, sy, 220, GOLD, 0.55)
        fill(c, circle(lx, sy, 100), GOLD, 0.35); K.stroke(c, circle(lx, sy, 100), GOLD, 8, 1.0, 1.2)
    for i, (r, colr) in enumerate(PLANETS):                                  # the planets, a little heap
        k = seg(pl_k, i * 0.08, i * 0.08 + 0.4)
        if k <= 0: continue
        x = rx - 84 + (i % 4) * 56 + (14 if i >= 4 else 0)
        y = lerp(ry - 600, ry + 186 - (i // 4) * 34 - r * 3, eout(k))
        K.ball(c, x, y, 7 + r * 3, colr, 1.0, 4)


def sc_scale(c, t):
    """the planets drop into one pan; on 'system' the Sun drops into the other and the beam slams down to its side"""
    K.stage(c, t)
    ts = K.wt("system")
    pl = seg(t, 0.15, ts - 0.1)
    sun = seg(t, ts - 0.15, ts + 0.2)
    tilt = 0.32 * back(seg(t, ts + 0.12, ts + 0.5)) - 0.05 * pl * (1 - sun)
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 980, K.punch(t, ts + 0.15, 14), t):
        balance(c, t, tilt, sun, pl)
        K.watt(c, 985, G, 0.95, t, look=-0.8)
        if t > ts + 0.15:
            K.ring(c, 470 - 300 * math.cos(tilt), 760 + 300 * math.sin(tilt) + 120, t, ts + 0.15, 240, GOLD, 0.6)


def sc_grid(c, t):
    """500 dots: 499 gold for the Sun, one cyan dot for everything else; a magnifier ring finds the one dot"""
    K.stage(c, t, ground=False)
    tp = T_PCT()
    cols, rows, gap = 25, 20, 38
    x0, y0 = W / 2 - (cols - 1) * gap / 2, 640
    k = seg(t, K.S[1] - 0.04, tp + 0.3)
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 980, K.punch(t, tp + 0.3, 8), t):
        for j in range(rows):
            for i in range(cols):
                n = j * cols + i
                a = smooth(seg(k * 520, n * 0.9, n * 0.9 + 30))
                if a <= 0: continue
                x, y = x0 + i * gap, y0 + j * gap
                if n == 499:
                    fill(c, circle(x, y, 12), CYAN, a); K.glow_blob(c, x, y, 40, CYAN, 0.7 * a)
                else:
                    fill(c, circle(x, y, 12), GOLD, 0.85 * a)
        lx, ly = x0 + 24 * gap, y0 + 19 * gap
        ka = back(seg(t, tp + 0.4, tp + 0.7))
        if ka > 0.01:
            K.stroke(c, circle(lx, ly, 46 * ka), WHITE, 6, 1.0, 1.0)
            K.stroke(c, line((lx - 30, ly + 36), (lx - 90, ly + 96)), WHITE, 3, 0.8 * ka, 0.4, core=False)
            K.text(c, "PLANETS, MOONS", lx - 300, ly + 112, 44, CYAN, seg(t, tp + 0.5, tp + 0.8), wt_="ExtraBold")
            K.text(c, "AND ROCKS: 0.2%", lx - 300, ly + 164, 44, CYAN, seg(t, tp + 0.5, tp + 0.8), wt_="ExtraBold")


def shots():
    return [(0.0, sc_scale), (K.S[1] - 0.04, sc_grid)]


def captions(c, t):
    tp = T_PCT()
    K.cap(c, "THE SUN ALONE", t, K.S[1], K.NUDGE_T - 0.08, 300, 112, WHITE)
    K.cap(c, "99.8%", t, tp, K.NUDGE_T - 0.08, 428, 140, GOLD)


def cues():
    ts = K.wt("system")
    return [(0.02, "open"), (ts + 0.15, "drop"), (K.S[1], "cut"), (T_PCT() + 0.3, "land"), (T_PCT() + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
