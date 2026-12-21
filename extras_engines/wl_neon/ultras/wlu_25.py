# -*- coding: utf-8 -*-
"""WL-N25 (neon ultra, April 2027, WL-E45): a fleck of paint thinner than a hair chipped a window of the space station.

Fact: in 2016 ESA astronaut Tim Peake photographed a 7 mm wide chip in a Cupola window of the International Space
Station; ESA said it was probably made by a paint flake or a small metal fragment no bigger than a few thousandths of a
millimetre across (a human hair is about 0.07 mm wide). At the station's orbital speed (about 28,000 km/h) even such a
speck hits hard; debris over 1 cm could pierce a shielded module.
Source: ESA, "Impact chip" (Space in Images, 12 May 2016); NASA ISS facts (orbital speed ~7.66 km/s).
New this episode: a magnifier inset (a hair beside the fleck) then a window close-up where the chip bursts in.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N25", "paint-fleck-iss-window"
TITLE = "What If Paint Could Chip Space Glass? 🛰️"
LINES = ["A fleck of paint thinner than a hair", "chipped a window on the space station!"]
GAP = [0.4, 0.0]
SPEED = 0.8
HOOK = [("WHAT IF PAINT COULD", WHITE), ("CHIP SPACE GLASS?", GOLD)]
CHORDS = [K.Gm, K.Dm, K.F]
FOLLOW_REASON = "NEXT: 18 MINUTES WITHOUT AIR"
BLUE = (60, 120, 255)


def HOOK_OUT(): return K.S[0] + 0.1


def T_THIN(): return K.wt("thin", after=K.S[0])
def T_CHIP(): return K.wt("chip", after=K.S[1])


def iss(c, x, y, s, a=1.0):
    """neon space station: a long truss, four solar wings, the module stack in the middle"""
    K.stroke(c, line((x - 300 * s, y), (x + 300 * s, y)), WHITE, 6 * s, a, 0.9)
    for px in (-250, -150, 150, 250):
        for sg in (-1, 1):
            r = K.skia.Path(); r.addRect(K.skia.Rect.MakeXYWH(x + (px - 38) * s, y + (sg * 20 - (110 if sg < 0 else 0)) * s,
                                                             76 * s, 110 * s))
            fill(c, r, CYAN, 0.12 * a); K.stroke(c, r, CYAN, 4 * s, a, 0.9)
    m = K.skia.Path(); m.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 30 * s, y - 70 * s, 60 * s, 140 * s),
                                                          14 * s, 14 * s))
    fill(c, m, WHITE, 0.1 * a); K.stroke(c, m, WHITE, 5 * s, a, 0.9)


def sc_orbit(c, t):
    """the station glides over Earth; a magnifier shows a hair beside the paint fleck"""
    K.stage(c, t, ground=False)
    tt = T_THIN()
    p = K.skia.Path(); p.addArc(K.skia.Rect.MakeXYWH(-700, 1180, W + 1400, 1400), 200, 140)            # Earth's limb
    K.stroke(c, p, BLUE, 10, 1.0, 1.4)
    with K.cam(c, 1.0 + 0.04 * seg(t, 0, K.S[1]), W / 2, 900, 0, t):
        iss(c, lerp(470, 600, seg(t, 0, K.S[1])), 1000, 0.95)
    k = back(seg(t, tt - 0.1, tt + 0.25))                                                          # magnifier inset
    if k > 0:
        mx, my, R = 540, 640, 210 * k
        fill(c, circle(mx, my, R), (8, 10, 30), 0.92)
        K.stroke(c, circle(mx, my, R), WHITE, 6, 1.0, 1.0)
        K.stroke(c, line((mx + R * 0.7, my + R * 0.7), (mx + R * 1.05, my + R * 1.05)), WHITE, 12, 1.0, 0.8)
        if k > 0.6:
            K.stroke(c, line((mx - 120, my + 60), (mx + 120, my - 110)), (190, 150, 110), 34, 1.0, 0.4)   # a hair
            K.text(c, "HAIR", mx - 70, my - 70, 40, (210, 170, 130), 1.0, wt_="ExtraBold")
            fill(c, circle(mx + 90, my + 70, 5), GOLD, 1.0)                                           # the fleck
            K.glow_blob(c, mx + 90, my + 70, 30, GOLD, 0.6)
            K.text(c, "PAINT", mx + 70, my + 125, 40, GOLD, 1.0, wt_="ExtraBold")


def window(c, x, y, r, a=1.0):
    pts = [(x + r * math.cos(math.radians(60 * i)), y + r * math.sin(math.radians(60 * i))) for i in range(6)]
    p = K.poly(*pts)
    fill(c, p, BLUE, 0.10 * a)
    c.save(); c.clipPath(p, doAntiAlias=True)
    for i in range(3):                                                                        # Earth's curve seen through it
        q = K.skia.Path(); q.addArc(K.skia.Rect.MakeXYWH(x - 2.2 * r, y + 0.5 * r + i * 40, 4.4 * r, 3 * r), 230, 80)
        K.stroke(c, q, BLUE, 6, 0.6 * a, 1.0, core=False)
    c.restore()
    K.stroke(c, p, WHITE, 12, a, 1.0)


def sc_window(c, t):
    """the Cupola window close-up: the chip bursts in on 'chipped'"""
    K.stage(c, t, ground=False)
    tc = T_CHIP()
    wx, wy, R = W / 2, 940, 380
    cx, cy = wx + 60, wy - 110
    with K.cam(c, 1.0 + 0.06 * eout(seg(t, tc, tc + 0.6)), W / 2, 960, K.punch(t, tc, 14), t):
        window(c, wx, wy, R)
        if t < tc:                                                                            # the speck streaking in
            k = seg(t, K.S[1] - 0.45, tc)
            sx, sy = lerp(-60, cx, k), lerp(cy - 300, cy, k)
            K.glow_blob(c, sx, sy, 40, GOLD, 0.7)
            fill(c, circle(sx, sy, 8), WHITE, 1.0)
            K.stroke(c, line((sx - 260, sy - 100), (sx, sy)), GOLD, 4, 0.8, 0.8)
        else:
            kk = eout(seg(t, tc, tc + 0.25))
            for i in range(9):                                                                # chip: star of short cracks
                ang = i * 2 * math.pi / 9 + 0.3
                rr = (50 + 30 * (i % 3)) * kk
                K.stroke(c, line((cx, cy), (cx + rr * math.cos(ang), cy + rr * math.sin(ang))), WHITE, 4, 1.0, 1.0)
            K.stroke(c, circle(cx, cy, 30 * kk), WHITE, 5, 1.0, 1.0)
            K.dim_arrow(c, cx - 30, cx + 30, cy + 110, "7 MM", GOLD, seg(t, tc + 0.25, tc + 0.6), px=60)
            K.ring(c, cx, cy, t, tc, 200, GOLD, 0.5)
            K.sparks(c, cx, cy, t, tc, 12, GOLD, 220, 6)
    K.text(c, "SPACE STATION WINDOW", W / 2, 1380, 54, WHITE, seg(t, K.S[1] - 0.4, K.S[1] - 0.1), wt_="ExtraBold")
    K.text(c, "ORBIT SPEED: 28,000 KM/H", W / 2, 1460, 46, DIM, seg(t, K.S[1] - 0.4, K.S[1] - 0.1), wt_="ExtraBold")


def shots():
    return [(0.0, sc_orbit), (K.S[1] - 0.45, sc_window)]


def captions(c, t):
    K.cap(c, "THINNER THAN A HAIR", t, T_THIN(), K.S[1] - 0.3, 330, 104, GOLD)
    K.cap(c, "7 MM CHIP", t, T_CHIP(), K.NUDGE_T - 0.08, 330, 116, GOLD)


def cues():
    return [(0.02, "open"), (T_THIN(), "ask"), (K.S[1], "cut"), (T_CHIP(), "drop")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
