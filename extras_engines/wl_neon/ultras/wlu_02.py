# -*- coding: utf-8 -*-
"""WL-N02 (neon ultra, February 2027): shrink Earth to a basketball and the Moon is a tennis ball 7 m away.

Facts (NASA planetary fact sheets): Earth diameter 12,742 km, Moon diameter 3,474.8 km (0.273 x Earth),
mean Earth-Moon distance 384,400 km = 30.2 Earth diameters. Basketball (size 7) ~24 cm -> Moon 6.5 cm
(a tennis ball is 6.5-6.9 cm) at 30.2 x 0.24 m = 7.2 m. Drawn to scale in the reveal: 125 px per metre,
Watt 1.8 m tall.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N02", "moon-tennis-ball"
TITLE = "If Earth Were a Basketball, Where's the Moon? 🌍"
LINES = ["Shrink Earth down to a basketball.", "The Moon? A tennis ball.", "Seven metres away!"]
GAP = [0.26, 0.24, 0.0]
HOOK = [("SHRINK EARTH TO A", WHITE), ("BASKETBALL", GOLD)]
CHORDS = [K.Am, K.F, K.C]
PPM = 125.0                                    # reveal scale: pixels per metre
BLUE = (70, 150, 255)


def HOOK_OUT(): return K.S[1] - 0.12


def T_TENNIS(): return K.wt("tennis")


def T_SEVEN(): return K.wt("seven", "7", after=K.S[2] - 0.05)


def earth(c, x, y, r, t, a=1.0):
    """Earth as a basketball: blue sphere, two neon continents, gold basketball seams"""
    K.ball(c, x, y, r, BLUE, a, max(3, r * 0.035))
    c.save(); c.clipPath(circle(x, y, r * 0.97), doAntiAlias=True)
    rot = (t * 0.08) % 1.0
    for cx0, cy0, s0 in ((-0.35, -0.25, 0.42), (0.3, 0.2, 0.34), (0.75, -0.35, 0.25)):
        cx = x + ((cx0 + rot * 2 + 1) % 2 - 1) * r * 1.1; cy = y + cy0 * r; s = s0 * r
        p = K.poly((cx - s, cy), (cx - s * 0.4, cy - s * 0.7), (cx + s * 0.5, cy - s * 0.5), (cx + s, cy + s * 0.1),
                   (cx + s * 0.2, cy + s * 0.8), (cx - s * 0.6, cy + s * 0.5))
        fill(c, p, (90, 220, 140), 0.35 * a)
        K.stroke(c, p, (90, 220, 140), max(2, r * 0.02), 0.8 * a, 0.5, core=False)
    c.restore()
    c.save(); c.clipPath(circle(x, y, r), doAntiAlias=True)
    for sg in (-1, 1):                                          # basketball seams, bulging toward the middle
        p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(x + sg * r * 1.3 - r * 0.9, y - r, r * 1.8, 2 * r),
                                    (180 if sg > 0 else 0) - 55, 110)
        K.stroke(c, p, GOLD, max(2.5, r * 0.03), 0.85 * a, 0.6, core=False)
    c.restore()
    K.stroke(c, line((x - r, y), (x + r, y)), GOLD, max(2.5, r * 0.03), 0.85 * a, 0.6, core=False)


def moon(c, x, y, r, a=1.0):
    K.ball(c, x, y, r, (225, 235, 120), a, max(2.5, r * 0.07), seams="tennis")


def sc_hook(c, t):
    """wide: a big Earth shrinks down to basketball size in front of Watt"""
    K.stage(c, t)
    k = smooth(seg(t, 0.35, HOOK_OUT()))
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 980, K.punch(t, 0.02, 9, 0.35), t):
        r = lerp(250, 175, k)
        earth(c, 600, 880, r, t)
        K.ring(c, 600, 880, t, 0.4, 330, CYAN, 0.6)
        K.watt(c, 220, G, 1.0, t, look=0.8, arm=(600 - r * 0.9, 960 - 10 * math.sin(t * 3)))


def sc_tennis(c, t):
    """close-up: Earth ball on the left, the Moon pops in on the right at the right size (0.27 x)"""
    K.stage(c, t)
    tt = T_TENNIS()
    with K.cam(c, 1.08 + 0.04 * seg(t, K.S[1], K.S[2]), W / 2, 900, K.punch(t, tt, 10), t):
        earth(c, 340, 900, 170, t)
        km = back(seg(t, tt - 0.12, tt + 0.22))
        moon(c, 800, 900, 46.4 * km)
        K.ring(c, 800, 900, t, tt, 160, CYAN, 0.5)
        K.text(c, "MOON", 800, 1135, 52, CYAN, seg(t, tt + 0.1, tt + 0.3), wt_="ExtraBold")
        K.text(c, "EARTH", 340, 1135, 52, BLUE, 1.0, wt_="ExtraBold")


def sc_reveal(c, t):
    """the to-scale reveal: camera pulls back from the ball to show the whole 7.2 m, Watt for scale"""
    K.stage(c, t)
    t7 = T_SEVEN()
    x0, x1, y = 78, 78 + 7.2 * PPM, G - 1.35 * PPM
    zk = eout(seg(t, K.S[2] - 0.04, K.S[2] + 0.75))
    z = lerp(4.2, 1.0, zk)                                        # pull back while the ball slides to its place
    sx, sy = lerp(W / 2, x0, zk), lerp(H / 2, H / 2 + y - 1060, zk)
    fx, fy = x0 - (sx - W / 2) / z, y - (sy - H / 2) / z
    with K.cam(c, z, fx, fy, K.punch(t, t7, 8), t):
        rE, rM = 0.12 * PPM, 0.0325 * PPM                        # 24 cm and 6.5 cm balls
        K.watt(c, 190, G, 1.8 * PPM / K.WATT_H, t, look=1.0, arm=(x0 + rE * 0.7, y + 8))
        earth(c, x0, y, rE, t)
        K.glow_blob(c, x1, y, 60, (225, 235, 120), 0.5)
        moon(c, x1, y, rM)
        K.stroke(c, line((x1, y + rM + 4), (x1, G)), DIM, 3, 0.7, 0.4, dash=(10, 8), core=False)   # the stand
        K.ring(c, x1, y, t, t7 + 0.1, 90, CYAN, 0.6, 5)
        K.dim_arrow(c, x0, x1, G + 70, "7 METRES", GOLD, seg(t, K.S[2] + 0.6, K.S[2] + 1.1), 58)
        K.text(c, "MOON", x1 - 34, y - 60, 40, CYAN, seg(t, t7 + 0.2, t7 + 0.4), wt_="ExtraBold")


def shots():
    return [(0.0, sc_hook), (K.S[1] - 0.04, sc_tennis), (K.S[2] - 0.04, sc_reveal)]


def captions(c, t):
    tm, tt, t7 = K.wt("moon"), T_TENNIS(), T_SEVEN()
    K.cap(c, "THE MOON?", t, tm, tt - 0.1, 300, 118, WHITE)
    K.cap(c, "A TENNIS", t, tt, K.S[2] - 0.12, 300, 118, WHITE)
    K.cap(c, "BALL", t, tt + 0.15, K.S[2] - 0.12, 428, 126, CYAN)
    K.cap(c, "7 METRES", t, t7, K.NUDGE_T - 0.08, 300, 126, GOLD)
    K.cap(c, "AWAY!", t, t7 + 0.3, K.NUDGE_T - 0.08, 428, 118, WHITE)


def cues():
    return [(0.02, "open"), (0.4, "ding2"), (K.S[1], "cut"), (T_TENNIS(), "ding"), (K.S[2], "cut"), (T_SEVEN(), "land")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
