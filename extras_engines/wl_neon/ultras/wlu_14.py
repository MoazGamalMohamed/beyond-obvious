# -*- coding: utf-8 -*-
"""WL-N14 (neon ultra, March 2027): the light we see from the Andromeda galaxy is 2.5 million years old, older
than our species.

Fact: the Andromeda galaxy (M31) is about 2.5 million light-years away, so its light left it about 2.5 million
years ago. Homo sapiens appeared about 300,000 years ago (Jebel Irhoud fossils).
Source: NASA Science, "Andromeda Galaxy (M31)"; Hublin J.-J. et al., "New fossils from Jebel Irhoud, Morocco and
the pan-African origin of Homo sapiens", Nature 546, 289 (2017).
"""
import math, os, sys
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N14", "andromeda-old-light"
TITLE = "How Old Is the Light From Andromeda? 🌌"
LINES = ["Andromeda's light is two and a half million years old.", "Older than our species!"]
GAP = [0.5, 0.0]
HOOK = [("ANDROMEDA'S LIGHT", WHITE), ("IS ANCIENT", GOLD)]
CHORDS = [K.Em, K.C, K.Am]
RS = np.random.RandomState(11); ST = RS.rand(420, 3)


def HOOK_OUT(): return K.wt("two", after=0.3) - 0.12


def T_TWO(): return K.wt("two", after=0.3)


def T_OLDER(): return K.wt("older", after=K.S[1])


def galaxy(c, x, y, s, t, a=1.0):
    K.glow_blob(c, x, y, 260 * s, (255, 220, 170), 0.5 * a)
    for u, v, w in ST:                                          # two spiral arms, tilted like M31
        arm = 0 if w < 0.5 else math.pi
        th = u * 3.4; r = 30 + th * 70
        ang = th + arm + t * 0.05 + (v - 0.5) * 0.5
        px, py = math.cos(ang) * r * s, math.sin(ang) * r * s * 0.38
        q = math.radians(-28)
        X = x + px * math.cos(q) - py * math.sin(q); Y = y + px * math.sin(q) + py * math.cos(q)
        fill(c, circle(X, Y, 2.5 + 2.5 * w), (200, 215, 255) if w > 0.3 else (255, 210, 160), (0.5 + 0.5 * v) * a)
    fill(c, circle(x, y, 22 * s), (255, 240, 210), a)


def sc_light(c, t):
    """Andromeda at the top; a beam of light travels down to a tiny Earth and Watt"""
    K.stage(c, t)
    tt = T_TWO()
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, tt, 10), t):
        galaxy(c, 520, 700, 1.7, t)
        for i in range(6):                                      # light pulses on their way
            ph = (t * 0.45 + i / 6) % 1.0
            y = lerp(800, 1200, ph)
            K.stroke(c, line((560, y), (560, y + 40)), GOLD, 7, 0.9 * (1 - ph * 0.3), 0.9)
        K.ball(c, 560, 1230, 34, (70, 150, 255), 1.0, 4)
        K.watt(c, 860, G, 0.9, t, look=-0.6)
        K.text(c, "2,500,000 YEARS", W / 2, 1460, 84, GOLD, seg(t, tt, tt + 0.3), wt_="Black")


def sc_timeline(c, t):
    """a timeline from 2.5 million years ago to today; our species shows up only near the very end"""
    K.stage(c, t, ground=False)
    to = T_OLDER()
    x0, x1, y = 90, 990, 960
    with K.cam(c, 1.0 + 0.03 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, to, 10), t):
        K.stroke(c, line((x0, y), (x1, y)), DIM, 6, 1.0, 0.6)
        galaxy(c, x0 + 90, y - 190, 0.5, t)
        K.text(c, "LIGHT LEAVES", x0 + 160, y + 90, 56, GOLD, 1.0, wt_="ExtraBold")
        K.text(c, "2.5 MILLION YEARS AGO", x0 + 260, y + 150, 46, DIM, 1.0, wt_="ExtraBold")
        K.ball(c, x1 - 30, y - 140, 44, (70, 150, 255), 1.0, 5)
        K.text(c, "TODAY", x1 - 80, y + 90, 56, CYAN, 1.0, wt_="ExtraBold")
        k = seg(t, K.S[1], K.NUDGE_T - 0.2)                     # the light crawls along the line
        xl = lerp(x0, x1, smooth(k))
        K.stroke(c, line((x0, y), (xl, y)), GOLD, 14, 1.0, 1.3)
        xs = x1 - (x1 - x0) * 0.3 / 2.5                          # 300,000 years ago
        ks = back(seg(t, to - 0.1, to + 0.25))
        if ks > 0.01:
            K.stroke(c, line((xs, y - 30), (xs, y + 30)), PINK, 6, 1.0, 0.9)
            K.watt(c, xs, y - 40, 0.9 * ks, t)
            K.text(c, "OUR SPECIES", xs - 60, y + 230, 60, PINK, seg(t, to, to + 0.3), wt_="ExtraBold")
            K.text(c, "300,000 YEARS AGO", xs - 100, y + 295, 48, PINK, seg(t, to, to + 0.3), wt_="ExtraBold")


def shots():
    return [(0.0, sc_light), (K.S[1] - 0.04, sc_timeline)]


def captions(c, t):
    K.cap(c, "2.5 MILLION YEARS OLD", t, T_TWO(), K.S[1] - 0.1, 300, 96, GOLD)
    K.cap(c, "OLDER THAN US", t, T_OLDER(), K.NUDGE_T - 0.08, 330, 130, GOLD)


def cues():
    return [(0.02, "open"), (T_TWO(), "drop"), (K.S[1], "cut"), (T_OLDER(), "land"), (T_OLDER() + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
