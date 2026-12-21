# -*- coding: utf-8 -*-
"""WL-N26 (neon ultra, April 2027, WL-E46): naked mole-rats survive 18 minutes with zero oxygen.

Fact: in the lab, naked mole-rats survived 18 minutes of total oxygen deprivation (anoxia) without apparent injury.
Without oxygen their bodies release fructose into the blood and their brain and heart burn it through a
fructose-driven glycolysis pathway that does not need oxygen (a trick otherwise known from plants).
Source: Park T.J. et al., "Fructose-driven glycolysis supports anoxia resistance in the naked mole-rat",
Science 356, 307-311 (2017); PBS NewsHour, "Naked mole rats can survive 18 minutes without oxygen" (20 Apr 2017).
New this episode: a burrow scene where the oxygen gauge drains while a clock runs to 18:00, then a brain fuel swap.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N26", "mole-rat-no-oxygen"
TITLE = "What If You Could Live 18 Minutes Without Air? 🐀"
LINES = ["Naked mole-rats can survive 18 minutes with zero oxygen.", "Their brains switch to a different sugar!"]
GAP = [0.3, 0.0]
SPEED = 1.1
HOOK = [("WHAT IF YOU COULD LIVE", WHITE), ("18 MINUTES WITHOUT AIR?", GOLD)]
CHORDS = [K.Am, K.C, K.Dm]
FOLLOW_REASON = "NEXT: INVISIBLE RAIN FROM SPACE"
SOIL = (150, 110, 70)


def HOOK_OUT(): return K.S[0] + 0.1


def T_18(): return K.wt("18", "eight", after=K.S[0])
def T_ZERO(): return K.wt("zero", "0", after=K.S[0])
def T_DIFF(): return K.wt("diff", after=K.S[1])


def molerat(c, x, y, s, t, a=1.0):
    """wrinkly neon naked mole-rat: long body, tiny eyes, two big front teeth"""
    b = K.skia.Path(); b.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(x - 190 * s, y - 80 * s, 380 * s, 150 * s),
                                                          75 * s, 75 * s))
    fill(c, b, PINK, 0.12 * a); K.stroke(c, b, PINK, 6 * s, a, 1.0)
    for i in range(5):                                                                    # skin wrinkles
        wx = x - 110 * s + i * 50 * s
        q = K.skia.Path(); q.moveTo(wx, y - 70 * s); q.quadTo(wx + 14 * s, y - 5 * s, wx, y + 60 * s)
        K.stroke(c, q, PINK, 3 * s, 0.5 * a, 0.4, core=False)
    K.stroke(c, circle(x + 130 * s, y - 30 * s, 6 * s), WHITE, 4 * s, a, 0.8)             # tiny eye
    for dx in (0, 16):                                                                    # the two front teeth
        tth = K.skia.Path(); tth.addRect(K.skia.Rect.MakeXYWH(x + (176 + dx) * s, y - 4 * s, 12 * s, 40 * s))
        fill(c, tth, WHITE, a); K.stroke(c, tth, WHITE, 2 * s, a, 0.6)
    tail = K.skia.Path(); tail.moveTo(x - 190 * s, y); tail.quadTo(x - 250 * s, y + 10 * s, x - 270 * s, y - 20 * s)
    K.stroke(c, tail, PINK, 5 * s, a, 0.9)
    K.glow_blob(c, x + 200 * s, y - 10 * s, 14 * s, PINK, 0.8 * a)                              # nose
    for sg in (-1, 1):                                                                    # whiskers
        K.stroke(c, line((x + 190 * s, y - 10 * s), (x + 250 * s, y - 10 * s + sg * 26 * s)), WHITE, 2.5 * s, 0.7 * a, 0.4,
                 core=False)
    breathe = 4 * math.sin(t * 3)
    for lx in (-120, -40, 60, 130):
        K.stroke(c, line((x + lx * s, y + 66 * s), (x + (lx + 6) * s, y + (96 + breathe) * s)), PINK, 5 * s, a, 0.8)


def sc_burrow(c, t):
    """a burrow: the oxygen gauge drains to 0 % while a clock runs to 18:00"""
    K.stage(c, t, ground=False)
    t18, t0 = T_18(), T_ZERO()
    with K.cam(c, 1.0 + 0.05 * seg(t, 0, K.S[1]), W / 2, 960, K.punch(t, t0, 10), t):
        tun = K.skia.Path(); tun.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(40, 860, W - 80, 300), 150, 150))
        K.stroke(c, tun, SOIL, 8, 1.0, 0.6)
        for i in range(9):                                                                # soil pebbles
            K.stroke(c, circle(90 + i * 115, 800 - 30 * (i % 2), 10 + 4 * (i % 3)), SOIL, 4, 0.6, 0.4, core=False)
        molerat(c, lerp(470, 560, seg(t, 0, K.S[1])), 1010, 1.0, t)
    ko = smooth(seg(t, 0.25, t18 - 0.15))                                                   # O2 gauge drains first
    gx, gy, gw = 250, 1330, 360
    r = K.skia.Path(); r.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(gx - gw / 2, gy - 30, gw, 60), 30, 30))
    K.stroke(c, r, CYAN, 5, 1.0, 0.8)
    lvl = (1 - ko) * (gw - 20)
    if lvl > 2:
        f = K.skia.Path(); f.addRRect(K.skia.RRect.MakeRectXY(K.skia.Rect.MakeXYWH(gx - gw / 2 + 10, gy - 20, lvl, 40), 20, 20))
        fill(c, f, CYAN, 0.8)
    K.text(c, f"OXYGEN {int(round(100 * (1 - ko)))}%", gx, gy + 80, 46, CYAN if ko < 1 else RED, 1.0, wt_="ExtraBold")
    kt = seg(t, t18 - 0.2, t18 + 0.5)                                                       # clock runs to 18:00
    if True:
        m = 18 * smooth(kt)
        K.text(c, f"{int(m)} MIN", 800, 1330, 96, GOLD, 1.0, 1.0 + 0.1 * back(seg(t, t18 + 0.5, t18 + 0.8)))
        K.text(c, "AND STILL OK", 800, 1410, 40, DIM, seg(t, t18 + 0.5, t18 + 0.8), wt_="ExtraBold")


def hexa(c, x, y, r, color, a=1.0):
    p = K.poly(*[(x + r * math.cos(math.radians(30 + 60 * i)), y + r * math.sin(math.radians(30 + 60 * i))) for i in range(6)])
    fill(c, p, color, 0.15 * a); K.stroke(c, p, color, 6, a, 1.0)


def pent(c, x, y, r, color, a=1.0):
    p = K.poly(*[(x + r * math.cos(math.radians(-90 + 72 * i)), y + r * math.sin(math.radians(-90 + 72 * i))) for i in range(5)])
    fill(c, p, color, 0.15 * a); K.stroke(c, p, color, 6, a, 1.0)


def sc_brain(c, t):
    """the brain swaps fuel: glucose (crossed out) -> fructose lights up"""
    K.stage(c, t, ground=False)
    td = T_DIFF()
    bx, by = W / 2, 820
    with K.cam(c, 1.0, W / 2, 960, K.punch(t, td, 10), t):
        for sg in (-1, 1):                                                                # brain: two lobes + folds
            p = K.skia.Path(); p.addOval(K.skia.Rect.MakeXYWH(bx + sg * 112 - 120, by - 170, 240, 300))
            K.stroke(c, p, PINK, 7, 1.0, 1.0)
            for i in range(3):
                q = K.skia.Path(); q.moveTo(bx + sg * 40, by - 110 + i * 80)
                q.quadTo(bx + sg * 130, by - 150 + i * 80, bx + sg * 190, by - 90 + i * 80)
                K.stroke(c, q, PINK, 4, 0.6, 0.5, core=False)
        kx = seg(t, K.S[1] + 0.2, td)
        hexa(c, 300, 1240, 80, DIM if kx > 0.5 else WHITE)
        K.text(c, "GLUCOSE", 300, 1370, 46, DIM if kx > 0.5 else WHITE, 1.0, wt_="ExtraBold")
        if kx > 0.05:
            for s2 in (1, -1):
                K.stroke(c, line((300 - 90 * kx, 1240 - 90 * s2 * kx), (300 + 90 * kx, 1240 + 90 * s2 * kx)), RED, 9, 1.0, 1.0)
        kf = back(seg(t, td, td + 0.3))
        if kf > 0:
            pent(c, 780, 1240, 85 * kf, GOLD)
            K.text(c, "FRUCTOSE", 780, 1370, 46, GOLD, min(1, kf), wt_="ExtraBold")
            ka = eout(seg(t, td + 0.1, td + 0.5))
            K.stroke(c, line((780, 1150), (lerp(780, bx + 60, ka), lerp(1150, by + 150, ka))), GOLD, 6, 1.0, 1.0, dash=[16, 12])
            K.glow_blob(c, bx, by, 300, GOLD, 0.35 * ka)
            K.sparks(c, bx, by - 60, t, td + 0.45, 12, GOLD, 240, 7)
        K.stroke(c, line((bx, by + 120), (bx + 10, by + 200)), PINK, 8, 1.0, 1.0)
        K.text(c, "MOLE-RAT BRAIN", bx, by - 230, 46, DIM, 1.0, wt_="ExtraBold")


def shots():
    return [(0.0, sc_burrow), (K.S[1] - 0.04, sc_brain)]


def captions(c, t):
    K.cap(c, "ZERO OXYGEN", t, T_ZERO(), K.S[1] - 0.3, 330, 116, GOLD)
    K.cap(c, "IT RUNS ON FRUCTOSE", t, T_DIFF(), K.NUDGE_T - 0.08, 330, 104, GOLD)


def cues():
    return [(0.02, "open"), (T_18(), "tick"), (T_ZERO(), "no"), (K.S[1], "cut"), (T_DIFF(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
