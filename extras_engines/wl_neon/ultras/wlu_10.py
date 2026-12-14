# -*- coding: utf-8 -*-
"""WL-N10 (neon ultra, March 2027): crush all of Earth into a black hole and it would be the size of a marble.

Fact: the Schwarzschild radius of a mass M is r = 2GM/c^2. For Earth (M = 5.97e24 kg) r = 8.87 mm, so the event
horizon would be about 1.8 cm across, a marble. Source: NASA Goddard, "Black holes" (Earth-mass black hole
about the size of a marble); NASA planetary fact sheet (Earth mass 5.972e24 kg).
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N10", "earth-black-hole-marble"
TITLE = "What If Earth Became a Black Hole? 🕳️"
LINES = ["Crush Earth into a black hole.", "It would be the size of a marble!"]
GAP = [0.6, 0.0]
HOOK = [("CRUSH EARTH INTO", WHITE), ("A BLACK HOLE", GOLD)]
CHORDS = [K.Dm, K.Am, K.F]
BLUE = (70, 150, 255)


def HOOK_OUT(): return K.S[1] - 0.12


def T_BLACK(): return K.wt("black")


def T_SIZE(): return K.wt("size", after=K.S[1])


def earth(c, x, y, r, t, a=1.0):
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


def hole(c, x, y, r, t, a=1.0):
    """a black hole: a dark disc inside a glowing gold accretion ring"""
    K.glow_blob(c, x, y, r * 4.0, GOLD, 0.35 * a)
    c.save(); c.translate(x, y); c.rotate(-12)
    p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(-r * 2.6, -r * 0.7, r * 5.2, r * 1.4))
    K.stroke(c, p, GOLD, max(3, r * 0.22), a, 1.4)
    c.restore()
    fill(c, circle(x, y, r), (0, 0, 0), a)
    K.stroke(c, circle(x, y, r), (255, 230, 170), max(2, r * 0.08), a, 0.8, core=False)


def sc_crush(c, t):
    """Earth fills the frame; arrows squeeze it; on 'black' it collapses into a black hole"""
    K.stage(c, t)
    tb = T_BLACK()
    k = smooth(seg(t, 0.25, tb))
    r = lerp(330, 120, k)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, tb, 16), t):
        if t < tb:
            earth(c, W / 2, 860, r, t)
            for i in range(8):                                   # squeeze arrows all around
                ang = i * math.pi / 4 + 0.2; d = r + 90 - 30 * math.sin(t * 8 + i)
                x0, y0 = W / 2 + math.cos(ang) * (d + 90), 860 + math.sin(ang) * (d + 90)
                x1, y1 = W / 2 + math.cos(ang) * d, 860 + math.sin(ang) * d
                K.stroke(c, line((x0, y0), (x1, y1)), CYAN, 7, 0.9 * seg(t, 0.2, 0.6), 0.8)
        else:
            hole(c, W / 2, 860, lerp(120, 34, eout(seg(t, tb, tb + 0.35))), t)
            K.ring(c, W / 2, 860, t, tb, 420, GOLD, 0.6)
            K.sparks(c, W / 2, 860, t, tb, 16, GOLD, 380, 3)
        K.watt(c, 900, G, 0.9, t, look=-0.6)


def sc_marble(c, t):
    """close-up: the whole Earth, now a marble-sized black hole, next to Watt's hand; a 1.8 cm span under it"""
    K.stage(c, t)
    ts = T_SIZE()
    with K.cam(c, 1.0 + 0.04 * seg(t, K.S[1], K.NUDGE_T), W / 2, 960, K.punch(t, ts, 10), t):
        K.watt(c, 330, G + 120, 2.3, t, look=0.8)
        hx, hy = 660, 820
        hole(c, hx, hy, 40, t)
        K.dim_arrow(c, hx - 40, hx + 40, hy + 150, "1.8 cm", CYAN, seg(t, ts - 0.1, ts + 0.4), px=60)
        K.ring(c, hx, hy, t, ts, 160, CYAN, 0.5)


def shots():
    return [(0.0, sc_crush), (K.S[1] - 0.04, sc_marble)]


def captions(c, t):
    ts = T_SIZE()
    K.cap(c, "ALL OF EARTH", t, K.S[1], ts - 0.04, 300, 112, WHITE)
    K.cap(c, "A MARBLE", t, ts, K.NUDGE_T - 0.08, 330, 140, GOLD)


def cues():
    tb = T_BLACK()
    return [(0.02, "open"), (tb, "drop"), (K.S[1], "cut"), (T_SIZE(), "land"), (T_SIZE() + 0.4, "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
