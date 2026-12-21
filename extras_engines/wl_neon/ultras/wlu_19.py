# -*- coding: utf-8 -*-
"""WL-N19 (neon ultra, April 2027, WL-E39): a flea jumps about 160 times its body length; at your size that is ~270 m.

Fact: in tests on hundreds of unfed cat fleas (Ctenocephalides felis, body under 3 mm), the longest horizontal jump was
48 cm, about 160 body lengths (average about 20 cm). 160 x a 1.7 m person = about 270 m, roughly two and a half
football pitches (105 m each).
Source: fleascience.com summary of cat-flea jumping studies (450 fleas, horizontal 2-48 cm; 1,500 fleas, height);
Sutton G. P. & Burrows M., J. Exp. Biol. 214, 836 (2011) (how fleas jump).
New this episode: a pinball-style tick ruler under the flea, then the same arc scaled up over three neon pitches.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N19", "flea-jump"
TITLE = "What If You Could Jump Like a Flea? 🤯"
LINES = ["A flea can jump 160 times its length.", "At your size, that's 270 metres!"]
GAP = [0.35, 0.0]
SPEED = 1.06                     # number-heavy lines: keeps the pace at 160-175 spoken wpm (April bar)
HOOK = [("WHAT IF YOU COULD", WHITE), ("JUMP LIKE A FLEA?", GOLD)]
CHORDS = [K.C, K.Am, K.F]
FOLLOW_REASON = "NEXT: THE OLDEST THING YOU DRINK"


def HOOK_OUT(): return K.S[0] + 0.15


def T_160(): return K.wt("160", "one", "hundred", after=K.S[0])
def T_270(): return K.wt("270", "two", after=K.S[1])


def flea(c, x, y, s, t, a=1.0, crouch=0.0):
    """side-on neon flea: humped body, small head, long folded back legs"""
    body = K.skia.Path(); body.addOval(K.skia.Rect.MakeXYWH(x - 60 * s, y - 70 * s, 120 * s, 70 * s))
    fill(c, body, PINK, 0.18 * a); K.stroke(c, body, PINK, 6 * s, a, 1.0)
    K.stroke(c, circle(x + 70 * s, y - 40 * s, 18 * s), PINK, 5 * s, a, 1.0)
    for dx in (-25, 5, 35):                                                  # body segments
        K.stroke(c, line((x + dx * s, y - 66 * s), (x + (dx - 8) * s, y - 4 * s)), PINK, 3 * s, 0.7 * a, 0.5, core=False)
    K.stroke(c, line((x + 82 * s, y - 52 * s), (x + 112 * s, y - 86 * s)), PINK, 3 * s, a, 0.7)        # antenna
    k = 1 - 0.4 * crouch
    for dx, L in ((-40, 1.0), (-10, 0.8), (20, 0.7)):                       # legs (back pair longest)
        knee = (x + dx * s - 20 * s, y - 10 * s - 50 * L * k * s)
        K.stroke(c, line((x + dx * s, y - 10 * s), knee, (x + dx * s - 45 * L * s, y)), WHITE, 4 * s, a, 0.6)


def sc_flea(c, t):
    """close on a crouched flea at the start of a ruler of its own body lengths; it springs along 160 ticks and
    the camera pulls back to show the whole arc"""
    K.stage(c, t)
    t1 = T_160()
    x0, x1 = 120, 900
    zk = smooth(seg(t, t1 - 0.25, t1 + 0.7))
    z = lerp(2.3, 1.0, zk); fx = lerp(x0 + 60, W / 2, zk); fy = lerp(G - 120, 980, zk)
    with K.cam(c, z, fx, fy, K.punch(t, t1, 8), t):
        n = 160
        for i in range(0, n + 1, 4):                                        # body-length ruler (every 4th tick)
            x = lerp(x0, x1, i / n); hgt = 40 if i % 40 == 0 else 18
            K.stroke(c, line((x, G), (x, G + hgt)), DIM, 3, 0.85, 0.4, core=False)
            if i % 40 == 0:
                K.text(c, str(i), x, G + 78, 40, DIM, 0.9, wt_="ExtraBold")
        k = eout(seg(t, t1 - 0.2, t1 + 0.9))
        fxx = lerp(x0, x1, k); fyy = G - 520 * math.sin(math.pi * k)
        if 0 < k:
            p = K.skia.Path(); p.moveTo(x0, G)
            for j in range(1, 41):
                u = k * j / 40
                p.lineTo(lerp(x0, x1, u), G - 520 * math.sin(math.pi * u))
            K.stroke(c, p, GOLD, 5, 0.9, 1.0, dash=[18, 14])
        flea(c, fxx, fyy, 1.3, t, crouch=1.0 if t < t1 - 0.2 else 0.0)
    # screen space, so the zoomed-in opening never cuts it at the frame edge
    K.text(c, "1 TICK = 1 FLEA LENGTH", W / 2, G + 300, 46, DIM, seg(t, 0.3, 0.6), wt_="ExtraBold")


def sc_you(c, t):
    """Watt takes the same leap at human size: 270 m, over three neon football pitches"""
    K.stage(c, t, ground=False)
    tt = T_270()
    k = eout(seg(t, K.S[1] + 0.1, tt + 0.7))
    with K.cam(c, 1.0, W / 2, 980, K.punch(t, tt, 10), t):
        for i in range(3):                                                  # pitches, each 105 m: 1 m = 3.0 px
            x = 90 + i * 315
            r = K.skia.Path(); r.addRect(K.skia.Rect.MakeXYWH(x, G - 60, 300, 120))
            K.stroke(c, r, (90, 230, 140), 4, 0.85, 0.7)
            K.stroke(c, line((x + 150, G - 60), (x + 150, G + 60)), (90, 230, 140), 3, 0.7, 0.5, core=False)
        x0, x1 = 90, 90 + 270 * 3.0
        wx = lerp(x0, x1, k); wy = G - 60 - 560 * math.sin(math.pi * k)
        p = K.skia.Path(); p.moveTo(x0, G - 60)
        for j in range(1, 41):
            u = k * j / 40
            p.lineTo(lerp(x0, x1, u), G - 60 - 560 * math.sin(math.pi * u))
        K.stroke(c, p, GOLD, 5, 0.9, 1.0, dash=[18, 14])
        K.watt(c, wx, wy, 0.55, t)
        K.text(c, "1 PITCH = 105 m", 240, G + 100, 40, (90, 230, 140), seg(t, K.S[1], K.S[1] + 0.3), wt_="ExtraBold")
        K.dim_arrow(c, x0, x1, G + 190, "270 m", GOLD, seg(t, tt - 0.05, tt + 0.45), px=74)


def shots():
    return [(0.0, sc_flea), (K.S[1] - 0.04, sc_you)]


def captions(c, t):
    K.cap(c, "160\u00d7 ITS BODY LENGTH", t, T_160(), K.S[1] - 0.06, 300, 96, WHITE)
    K.cap(c, "270 METRES IN ONE JUMP", t, T_270(), K.NUDGE_T - 0.08, 330, 100, GOLD)


def cues():
    return [(0.02, "open"), (T_160(), "land"), (K.S[1], "cut"), (T_270(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
