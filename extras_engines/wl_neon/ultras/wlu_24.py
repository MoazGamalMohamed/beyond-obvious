# -*- coding: utf-8 -*-
"""WL-N24 (neon ultra, April 2027, WL-E44): a tiny chameleon's tongue goes from 0 to 97 km/h in a hundredth of a second.

Fact: in the rhinoceros chameleon Rhampholeon spinosus (about 5 cm long) the tongue reached a peak acceleration of
264 g, i.e. 0 to 60 mph (97 km/h) in about one hundredth of a second; smaller chameleons have the fastest tongues.
A fast road car needs about 2.5 s for 0-100 km/h.
Source: Anderson C.V., "Off like a shot: scaling of ballistic tongue projection reveals extremely high performance in
small chameleons", Scientific Reports 6, 18625 (2016); Brown University news release, 4 Jan 2016.
New this episode: a two-lane drag race (supercar vs tongue) where one lane is finished before the other starts.
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wl_neon_kit as K
from wl_neon_kit import W, H, G, WHITE, GOLD, CYAN, DIM, PINK, RED, seg, smooth, eout, back, lerp, line, circle, fill

ID, SLUG = "WL-N24", "chameleon-tongue"
TITLE = "What If Your Tongue Beat a Supercar? 🦎"
LINES = ["A tiny chameleon's tongue goes from 0 to 97 kilometres an hour", "in one hundredth of a second!"]
GAP = [0.25, 0.0]
SPEED = 1.16
HOOK = [("WHAT IF YOUR TONGUE", WHITE), ("BEAT A SUPERCAR?", GOLD)]
CHORDS = [K.C, K.Em, K.Am]
FOLLOW_REASON = "NEXT: A DEADLY FLECK OF PAINT"
GREEN = (120, 240, 140)


def HOOK_OUT(): return K.S[0] + 0.1


def T_97(): return K.wt("97", "ninety", after=K.S[0])
def T_HUN(): return K.wt("hundred", "100", "1/100", after=K.S[1])


CX, CY, CS = 450, 1050, 1.5
MOUTH = (CX + 175 * CS, CY - 40 * CS)
FLY = (930, 800)


def chameleon(c, x, y, s, t, a=1.0):
    """side-on neon chameleon on a branch: casque head, big turret eye, curled tail, gripping feet"""
    body = K.skia.Path(); body.moveTo(x - 150 * s, y)
    body.quadTo(x - 60 * s, y - 150 * s, x + 90 * s, y - 70 * s)                       # back hump to the neck
    body.lineTo(x + 150 * s, y - 110 * s); body.lineTo(x + 175 * s, y - 40 * s)           # casque + snout
    body.quadTo(x + 60 * s, y + 40 * s, x - 150 * s, y); body.close()
    fill(c, body, GREEN, 0.14 * a); K.stroke(c, body, GREEN, 6 * s, a, 1.0)
    tail = K.skia.Path(); tail.moveTo(x - 150 * s, y)
    tail.cubicTo(x - 250 * s, y + 20 * s, x - 260 * s, y + 140 * s, x - 190 * s, y + 140 * s)
    tail.cubicTo(x - 140 * s, y + 140 * s, x - 150 * s, y + 80 * s, x - 185 * s, y + 90 * s)
    K.stroke(c, tail, GREEN, 6 * s, a, 1.0)
    for lx in (-80, 50):                                                                  # legs gripping the branch
        K.stroke(c, line((x + lx * s, y - 10 * s), (x + (lx - 15) * s, y + 60 * s), (x + (lx + 10) * s, y + 62 * s)),
                 GREEN, 5 * s, a, 0.9)
    ex, ey = x + 115 * s, y - 70 * s                                                       # turret eye that tracks the fly
    K.stroke(c, circle(ex, ey, 26 * s), GREEN, 5 * s, a, 1.0)
    ang = math.atan2(FLY[1] - ey, FLY[0] - ex)
    fill(c, circle(ex + 10 * s * math.cos(ang), ey + 10 * s * math.sin(ang), 9 * s), WHITE, a)


def fly(c, x, y, t, a=1.0):
    flap = 0.6 + 0.4 * abs(math.sin(t * 40))
    for sg in (-1, 1):
        w = K.skia.Path(); w.addOval(K.skia.Rect.MakeXYWH(x - 12 + sg * 6, y - 44 * flap, 36, 44 * flap))
        K.stroke(c, w, CYAN, 3, 0.8 * a, 0.7, core=False)
    fill(c, circle(x, y, 18), WHITE, a)


def sc_strike(c, t):
    """the branch, the chameleon locks on, and the tongue shoots out on '97'"""
    K.stage(c, t, ground=False)
    t97 = T_97()
    k = seg(t, t97 - 0.02, t97 + 0.06)                                                    # the shot itself: 4 frames
    z = 1.0 + 0.08 * smooth(seg(t, 0, t97)) - 0.05 * eout(seg(t, t97, t97 + 0.4))
    with K.cam(c, z, W / 2, 980, K.punch(t, t97, 16), t):
        K.stroke(c, line((-200, 1150), (W + 200, 1110)), (150, 110, 70), 14, 1.0, 0.5)          # branch
        chameleon(c, CX, CY, CS, t)
        fx = FLY[0] + 18 * math.sin(t * 7); fy = FLY[1] + 14 * math.cos(t * 5)
        if k < 1:
            fly(c, fx, fy, t)
        if k > 0:
            tx = lerp(MOUTH[0], fx, k if t < t97 + 0.5 else 1 - seg(t, t97 + 0.5, t97 + 0.7))
            ty = lerp(MOUTH[1], fy, k if t < t97 + 0.5 else 1 - seg(t, t97 + 0.5, t97 + 0.7))
            K.stroke(c, line(MOUTH, (tx, ty)), PINK, 12, 1.0, 1.2)
            fill(c, circle(tx, ty, 22), PINK, 1.0)
            if t < t97 + 0.5:
                fly(c, tx, ty, t)
            for i in range(5):                                                            # speed streaks behind the tip
                yy = ty - 50 + i * 25
                K.stroke(c, line((tx - 80 - 60 * (i % 2), yy), (tx - 30, yy)), WHITE, 3, 0.6 * (1 - seg(t, t97, t97 + 0.5)), 0.5,
                         core=False)
        K.ring(c, FLY[0], FLY[1], t, t97 + 0.05, 150, PINK, 0.5)
        K.sparks(c, FLY[0], FLY[1], t, t97 + 0.05, 12, GOLD, 200, 4)
    K.text(c, "ONLY ABOUT 5 CM LONG", W / 2, 1340, 50, DIM, seg(t, 0.3, 0.6), wt_="ExtraBold")


def car(c, x, y, s, a=1.0):
    p = K.poly((x - 120 * s, y), (x - 120 * s, y - 34 * s), (x - 40 * s, y - 44 * s), (x - 5 * s, y - 80 * s),
               (x + 60 * s, y - 80 * s), (x + 110 * s, y - 40 * s), (x + 130 * s, y - 30 * s), (x + 130 * s, y))
    fill(c, p, RED, 0.12 * a); K.stroke(c, p, RED, 6 * s, a, 1.0)
    for wx in (-70, 80):
        K.stroke(c, circle(x + wx * s, y + 4 * s, 26 * s), WHITE, 6 * s, a, 0.9)


def sc_race(c, t):
    """drag race to 97 km/h: the tongue lane is done in 0.01 s, the supercar is still rolling"""
    K.stage(c, t, ground=False)
    t0 = K.S[1]
    th = T_HUN()
    x0, x1 = 150, 930
    with K.cam(c, 1.0 + 0.03 * seg(t, t0, K.END), W / 2, 960, K.punch(t, th, 10), t):
        for yy in (880, 1240):                                                             # lane lines + finish
            K.stroke(c, line((x0 - 40, yy + 60), (x1 + 40, yy + 60)), DIM, 4, 0.8, 0.5, core=False)
        K.stroke(c, line((x1, 680), (x1, 1330)), WHITE, 5, 0.9, 0.7, dash=[20, 16])
        K.text(c, "97 KM/H", x1, 645, 44, WHITE, 1.0, wt_="ExtraBold")
        kc = seg(t, t0 + 0.1, t0 + 0.1 + 2.5)                                                 # car: 2.5 s to the line
        car(c, lerp(x0 + 80, x1 - 130, kc * kc), 910, 0.9)
        K.text(c, "SUPERCAR: 2.5 s", 330, 1010, 46, RED, 1.0, wt_="ExtraBold")
        kt = seg(t, th - 0.02, th + 0.04)                                                   # tongue: done at once
        tip = lerp(x0, x1, kt)
        K.stroke(c, line((x0 - 60, 1250), (max(x0 - 60, tip), 1250)), PINK, 12, 1.0 if kt > 0 else 0.4, 1.2)
        fill(c, circle(max(x0 - 60, tip), 1250, 22), PINK, 1.0)
        K.text(c, "CHAMELEON TONGUE: 0.01 s", 380, 1360, 46, PINK, 1.0, wt_="ExtraBold")
        K.sparks(c, x1, 1250, t, th + 0.05, 12, PINK, 220, 5)
        K.ring(c, x1, 1250, t, th + 0.05, 160, PINK, 0.5)


def shots():
    return [(0.0, sc_strike), (K.S[1] - 0.04, sc_race)]


def captions(c, t):
    K.cap(c, "0 TO 97 KM/H", t, T_97(), K.S[1] - 0.1, 330, 116, GOLD)
    K.cap(c, "IN 0.01 SECONDS", t, T_HUN(), K.NUDGE_T - 0.08, 330, 116, GOLD)


def cues():
    return [(0.02, "open"), (T_97(), "drop"), (K.S[1], "cut"), (T_HUN(), "ding")]


if __name__ == "__main__":
    K.main(sys.modules[__name__])
