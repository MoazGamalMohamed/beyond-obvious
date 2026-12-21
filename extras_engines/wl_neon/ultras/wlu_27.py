# -*- coding: utf-8 -*-
"""WL-N27 (neon ultra, April 2027, WL-E47): muons from space rain through you; one or two cross your hand every second.

Fact: cosmic rays hit the upper atmosphere (about 15 km up) and make showers of particles; the muons among them reach the
ground at about one per square centimetre per minute. A palm is roughly 100 square centimetres, so one or two muons
pass through your hand every second, harmlessly.
Source: Live Science, "What are muons?" (quoting physicist Lu Lu, University of Wisconsin-Madison); Particle Data
Group, "Cosmic rays" review (sea-level muon flux ~1 cm^-2 min^-1).
New this episode: a particle shower that falls through Watt, then a giant hand with muons ticking through it.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N27", "muon-rain"
TITLE = "What If Invisible Rain Fell Right Through You? 🌌"
LINES = ["Particles from space called muons pass right through you.", "One or two zip through your hand every second!"]
GAP = [0.4, 0.0]
SPEED = 1.0
HOOK = [("WHAT IF IT RAINED", WHITE), ("THROUGH YOUR BODY?", GOLD)]
CHORDS = [K.F, K.Am, K.Em]
VIOLET = (170, 120, 255)
_RS = np.random.RandomState(27).rand(40, 3)


def HOOK_OUT(): return K.S[0] + 0.1


def T_MUON(): return K.wt("muon", after=K.S[0])
def T_HAND(): return K.wt("hand", after=K.S[1])


def sc_sky(c, t):
    """a cosmic ray hits the air high up; the shower falls through Watt"""
    K.stage(c, t)
    tm = T_MUON()
    hit = 0.5
    with K.cam(c, 1.0, W / 2, 960, K.punch(t, hit, 8), t):
        p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(-900, 560, W + 1800, 1600), 200, 140)    # top of the air
        K.stroke(c, p, CYAN, 6, 0.8, 1.0, core=False)
        K.text(c, "AIR, 15 KM UP", 200, 700, 40, CYAN, 1.0, wt_="ExtraBold")
        if t < hit:                                                                         # the cosmic ray
            k = seg(t, 0.0, hit)
            x, y = lerp(760, 600, k), lerp(-40, 600, k)
            K.glow_blob(c, x, y, 40, GOLD, 0.8); fill(c, circle(x, y, 10), WHITE, 1.0)
        K.ring(c, 600, 610, t, hit, 140, GOLD, 0.5)
        for i, (u, v, w) in enumerate(_RS[:24]):                                            # the shower, looping down
            x_end = 600 + (u - 0.5) * 900
            ph = ((t - hit) * (0.9 + 0.5 * v) + w) % 1.0 if t > hit else -1
            if ph < 0: continue
            yy = lerp(610, G + 60, ph); xx = lerp(600, x_end, ph)
            K.stroke(c, line((xx - (x_end - 600) * 0.08, yy - 90), (xx, yy)), VIOLET, 4, 0.9, 1.0)
        K.watt(c, 600, G, 0.85, t)
        if t > tm:
            K.text(c, "MUONS", 880, 820, 60, VIOLET, seg(t, tm, tm + 0.2), 0.8 + 0.2 * back(seg(t, tm, tm + 0.3)))


def hand(c, x, y, s, a=1.0):
    """big open palm, fingers up"""
    palm = K.skia.Path(); palm.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 150 * s, y - 60 * s, 300 * s, 300 * s),
                                                                70 * s, 70 * s))
    fill(c, palm, PINK, 0.08 * a); K.stroke(c, palm, PINK, 7 * s, a, 1.0)
    for i, (dx, hgt) in enumerate(((-110, 200), (-37, 250), (37, 240), (110, 190))):
        f = K.skia.Path(); f.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x + (dx - 32) * s, y - (60 + hgt) * s,
                                                                                  64 * s, (hgt + 40) * s), 32 * s, 32 * s))
        fill(c, f, PINK, 0.08 * a); K.stroke(c, f, PINK, 6 * s, a, 1.0)
    K.stroke(c, line((x - 150 * s, y + 120 * s), (x - 250 * s, y - 10 * s)), PINK, 60 * s, 0.25 * a, 0.4, core=False)
    K.stroke(c, line((x - 150 * s, y + 120 * s), (x - 250 * s, y - 10 * s)), PINK, 6 * s, a, 1.0)


def sc_hand(c, t):
    """a giant hand: muons tick straight through it, one or two each second"""
    K.stage(c, t, ground=False)
    th = T_HAND()
    t0 = K.S[1]
    with K.cam(c, 1.0 + 0.04 * seg(t, t0, K.END), W / 2, 960, K.punch(t, th, 8), t):
        hand(c, W / 2 + 40, 1000, 1.45)
        hits = [t0 + 0.15, th, th + 0.55, th + 1.4]                                          # one or two a second
        xs = [500, 640, 560, 690]
        n = 0
        for hx_, tt in zip(xs, hits):
            k = seg(t, tt - 0.25, tt + 0.25)
            if 0 < k < 1:
                yy = lerp(480, 1420, k)
                K.stroke(c, line((hx_, yy - 140), (hx_, yy)), VIOLET, 6, 1.0, 1.2)
                fill(c, circle(hx_, yy, 9), WHITE, 1.0)
            if t >= tt:
                n += 1
                K.ring(c, hx_, 1000, t, tt, 90, VIOLET, 0.4)
    K.text(c, "HARMLESS, AND ALWAYS ON", W / 2, 1500, 46, DIM, seg(t, th + 0.4, th + 0.7), wt_="ExtraBold")


def shots():
    return [(0.0, sc_sky), (K.S[1] - 0.04, sc_hand)]


def captions(c, t):
    K.cap(c, "MUON RAIN", t, T_MUON(), K.S[1] - 0.3, 330, 116, GOLD)
    K.cap(c, "1 OR 2 EVERY SECOND", t, T_HAND(), K.NUDGE_T - 0.08, 330, 104, GOLD)


def cues():
    return [(0.02, "open"), (0.5, "land"), (T_MUON(), "ding"), (K.S[1], "cut"), (T_HAND(), "ding2")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
