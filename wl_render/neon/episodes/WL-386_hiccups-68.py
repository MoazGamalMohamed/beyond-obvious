# -*- coding: utf-8 -*-
"""WL-386 "What If You Hiccuped for 68 Years?" -- Apr 20 2027, B slot. Neon kit episode.

Spine: hook (one man hiccuped for 68 years, 1922 to 1990) -> count (~430 million hiccups) -> rate (~40 a minute at
first, later ~20) -> what a hiccup is (a sudden diaphragm spasm) -> gasp, then ~35 ms later the vocal cords snap shut =
the "hic" -> payoff: his stopped on its own in 1990, about a year before he died. Slate fact checked.
"""
SPEC = {
    "id": "WL-386", "slug": "hiccups-68",
    "title": "What If You Hiccuped for 68 Years? 😮",
    "lines": ["One man hiccuped for sixty eight years straight, from nineteen twenty two to nineteen ninety.",
              "Charles Osborne hiccuped an estimated four hundred and thirty million times.",
              "At first, about forty times a minute. Later, it slowed to around twenty.",
              "A hiccup is a sudden spasm of your diaphragm, the big muscle under your lungs.",
              "You gasp in air, and a split second later your vocal cords snap shut. That's the hic.",
              "His hiccups finally stopped on their own, about a year before he died.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Charles Osborne (Iowa, USA) hiccuped from 1922 to Feb 1990, about 68 years; ~430 million hiccups; died May 1991 (Guinness World Records)",
                "Rate ~40 a minute at first, later ~20 a minute (Guinness World Records)",
                "Hiccup (singultus): involuntary diaphragm contraction; the glottis closes ~35 ms later, making the 'hic' sound (Kahrilas & Shi 1997, Gut)"],
    "next_tease": "WHY DO SHOOTING STARS COME BACK EVERY YEAR?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_68 = CW("68", S[0], S[0] + 1.2)
T_1922 = CW("1922", S[0], S[0] + 2.6)
T_1990 = CW("1990", S[0] + 2.0, S[0] + 3.8)
T_OSB = CW("osborne", S[1], S[1] + 0.6)
T_MIL = CW("million", S[1], S[1] + 3.2)
T_40 = CW("40", S[2], S[2] + 1.0)
T_SLOW = CW("slowed", S[2], S[2] + 2.6)
T_20 = CW("20", S[2] + 2.0, S[2] + 3.6)
T_SPASM = CW("spasm", S[3], S[3] + 1.0)
T_DIA = CW("diaphragm", S[3], S[3] + 1.6)
T_LUNG = CW("lungs", S[3] + 1.5, S[3] + 3.6)
T_GASP = CW("gasp", S[4], S[4] + 0.3)
T_SNAP = CW("snap", S[4] + 1.0, S[4] + 3.0)
T_HIC = CW("hic", S[4] + 2.6, S[4] + 4.0)
T_STOP = CW("stopped", S[5], S[5] + 1.2)
T_YEAR = CW("year", S[5] + 1.0, S[5] + 2.6)

LUNG = (255, 120, 170); DIAC = GOLD; AIR = CYAN


def hic_t(t, period=1.5):
    """time since the last hiccup jolt (Watt hiccups on a steady beat)"""
    return t % period


def hic_bubble(c, x, y, t, t0, px=64, color=PINK):
    if t < t0 or t > t0 + 0.7: return
    k = (t - t0) / 0.7
    text(c, "HIC!", x + 30 * k, y - 120 * eout(k), px, color, 1 - seg(k, 0.6, 1.0), 0.7 + 0.4 * back(seg(k, 0, 0.4)))


def sc_hook(c, t):
    stage(c, t)
    ph = hic_t(t + 0.9)
    jolt = math.exp(-ph / 0.08) * 40
    watt(c, 540, G - jolt * 0.0, 1.5, t, look=0.0, squash=0.25 * math.exp(-ph / 0.1))
    k0 = t - ph + 1.5 - 0.9
    hic_bubble(c, 700, 760 - jolt, t, t - ph)
    yr = int(lerp(1922, 1990, eout(seg(t, 0.0, T_1990 + 0.4))))
    text(c, str(yr), W / 2, 1520, 140, GOLD, 1.0)
    text(c, "1922 → 1990", W / 2, 1650, 48, DIM, seg(t, T_1922 - 0.2, T_1922 + 0.1), wt_="ExtraBold")
    cap(c, "HICCUPS FOR", t, -0.4, S[1] - 0.08, 300, 100, WHITE)
    cap(c, "68 YEARS", t, -0.4, S[1] - 0.08, 428, 130, PINK)


def odometer(c, x, y, val, digits, px, color):
    s = "{:,}".format(int(val)).rjust(digits)
    text(c, s, x, y, px, color, 1.0)


def sc_count(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[1] + 0.2, T_MIL + 0.4)
    v = 430e6 * (k ** 3 if k < 1 else 1)
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(70, 760, W - 70, 980), 40, 40); p = skia.Path(); p.addRRect(r)
    fill(c, p, BG1, 0.7); stroke(c, p, PINK, 6, 1.0, 0.8)
    odometer(c, W / 2, 870, v, 11, 120, WHITE if k < 1 else GOLD)
    text(c, "HICCUPS", W / 2, 1070, 60, PINK, 1.0)
    ring(c, W / 2, 870, t, T_MIL + 0.4, 420, GOLD)
    text(c, "CHARLES OSBORNE", W / 2, 1300, 56, WHITE, seg(t, T_OSB - 0.2, T_OSB + 0.1))
    text(c, "IOWA, USA", W / 2, 1380, 40, DIM, seg(t, T_OSB, T_OSB + 0.3), wt_="ExtraBold")
    watt(c, 540, 1760, 0.8, t, look=0.3, squash=0.25 * math.exp(-hic_t(t) / 0.1))
    cap(c, "430 MILLION HICCUPS", t, S[1], S[2] - 0.08, 330, 86, WHITE)


def dots_row(c, y, n_per_min, t, t0, color, label):
    """one minute squeezed into 2.4 s: a dot per hiccup marching across"""
    if t < t0: return
    a = seg(t, t0, t0 + 0.2)
    stroke(c, line((90, y), (990, y)), DIM, 3, 0.6 * a, 0.2)
    k = seg(t, t0, t0 + 1.2); n = int(n_per_min * k)
    for i in range(n):
        fill(c, circle(100 + 880 * (i + 0.5) / n_per_min, y, 9), color, a)
    text(c, label, W / 2, y + 80, 56, color, a)


def sc_rate(c, t):
    stage(c, t, ground=False)
    text(c, "ONE MINUTE", W / 2, 640, 44, DIM, 1.0, wt_="ExtraBold")
    dots_row(c, 820, 40, t, T_40 - 0.3, PINK, "40 A MINUTE")
    dots_row(c, 1180, 20, t, T_SLOW, CYAN, "20 A MINUTE")
    if t >= T_SLOW: text(c, "LATER", W / 2, 1080, 40, DIM, seg(t, T_SLOW, T_SLOW + 0.3), wt_="ExtraBold")
    watt(c, 540, 1760, 0.8, t, look=-0.3, squash=0.25 * math.exp(-hic_t(t, 1.5 if t < T_SLOW else 3.0) / 0.1))
    cap(c, "NONSTOP", t, S[2], S[3] - 0.08, 330, 120, WHITE)


def torso(c, t, spasm=0.0, cords=None):
    """big cutaway: a body outline with lungs + diaphragm dome; spasm 0..1 pulls the dome down"""
    cx = W / 2
    body = skia.Path(); body.moveTo(cx - 120, 560); body.cubicTo(cx - 140, 640, cx - 330, 660, cx - 340, 820)
    body.lineTo(cx - 330, 1700); body.moveTo(cx + 120, 560); body.cubicTo(cx + 140, 640, cx + 330, 660, cx + 340, 820)
    body.lineTo(cx + 330, 1700)
    stroke(c, body, WHITE, 6, 0.8, 0.4)
    stroke(c, line((cx, 560), (cx, 860)), AIR, 18, 0.35, 0.3)            # windpipe
    dy = 120 * spasm
    for s in (-1, 1):
        lp = skia.Path(); x0 = cx + s * 40
        lp.moveTo(x0, 880); lp.cubicTo(x0 + s * 260, 760, x0 + s * 300, 1180 + dy, x0 + s * 250, 1270 + dy)
        lp.quadTo(x0 + s * 120, 1230 + dy, x0, 1260 + dy); lp.close()
        fill(c, lp, LUNG, 0.22 + 0.1 * spasm); stroke(c, lp, LUNG, 5, 0.9, 0.6)
    d = skia.Path(); d.moveTo(cx - 330, 1380); d.quadTo(cx, 1120 + dy * 2.6, cx + 330, 1380 + dy * 0.4)
    stroke(c, d, DIAC, 10, 1.0, 1.0)


def sc_dia(c, t):
    stage(c, t, ground=False)
    sp = 0.0
    for t0 in (T_SPASM, T_SPASM + 1.6, T_LUNG + 0.3):
        if t >= t0: sp = max(sp, math.exp(-(t - t0) / 0.12))
    with cam(c, 1.0, W / 2, H / 2, 10 * sp, t):
        torso(c, t, sp)
    text(c, "DIAPHRAGM", W / 2, 1460, 60, DIAC, seg(t, T_DIA - 0.2, T_DIA + 0.1))
    text(c, "LUNGS", W / 2, 1000, 50, LUNG, seg(t, T_LUNG - 0.2, T_LUNG + 0.1))
    if t >= T_SPASM: text(c, "SPASM!", W / 2, 1580, 52, WHITE, seg(t, T_SPASM, T_SPASM + 0.2) * (0.6 + 0.4 * sp), wt_="ExtraBold")
    cap(c, "A MUSCLE SPASM", t, S[3], S[4] - 0.08, 330, 104, WHITE)


def cords(c, x, y, shut, a=1.0, w=230):
    """vocal cords seen from above: two white folds forming a V; shut 0 = open, 1 = closed"""
    g = w * 0.42 * (1 - shut)
    for s in (-1, 1):
        p = skia.Path(); p.moveTo(x, y - 200); p.quadTo(x + s * (w * 0.6), y, x, y + 200)
        p.quadTo(x + s * (g * 0.5 + 6), y, x, y - 200); p.close()
        fill(c, p, WHITE, 0.35 * a); stroke(c, p, WHITE, 5, a, 0.8)
    if shut < 0.95:
        o = skia.Path(); o.moveTo(x, y - 190); o.quadTo(x - g * 0.5, y, x, y + 190); o.quadTo(x + g * 0.5, y, x, y - 190)
        fill(c, o, BG1, a)


def sc_snap(c, t):
    stage(c, t, ground=False)
    shut = eout(seg(t, T_SNAP - 0.06, T_SNAP + 0.06))
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_SNAP, 14), t):
        stroke(c, circle(W / 2, 1000, 330), PINK, 6, 0.9, 0.6)
        cords(c, W / 2, 1000, shut)
        if T_GASP - 0.1 <= t < T_SNAP:
            for i in range(4):
                yy = 1340 - ((t - T_GASP) * 600 + i * 110) % 440
                stroke(c, line((W / 2, yy), (W / 2, yy - 70)), AIR, 8, 0.9, 0.9)
                stroke(c, poly((W / 2 - 22, yy - 50), (W / 2, yy - 78), (W / 2 + 22, yy - 50), close=False), AIR, 8, 0.9, 0.9)
    text(c, "VOCAL CORDS", W / 2, 1420, 54, WHITE, seg(t, S[4] + 0.1, S[4] + 0.4))
    text(c, "AIR RUSHES IN", W / 2, 1520, 44, AIR, seg(t, T_GASP, T_GASP + 0.2) * (1 - seg(t, T_SNAP, T_SNAP + 0.1)), wt_="ExtraBold")
    if t >= T_SNAP:
        text(c, "SNAP SHUT ~35 ms LATER", W / 2, 1520, 46, GOLD, seg(t, T_SNAP, T_SNAP + 0.15), wt_="ExtraBold")
    hic_bubble(c, 780, 760, t, T_HIC - 0.1, 110, PINK)
    sparks(c, W / 2, 1000, t, T_SNAP, 12, PINK, 300)
    cap(c, "THAT'S THE \"HIC\"", t, T_SNAP - 0.1, S[5] - 0.08, 330, 104, PINK)
    cap(c, "GASP...", t, S[4], T_SNAP - 0.25, 330, 110, WHITE)


def sc_stop(c, t):
    stage(c, t)
    X0, X1, Y = 120, 960, 900
    stroke(c, line((X0, Y), (X1, Y)), DIM, 6, 0.8, 0.3)
    stroke(c, line((X0, Y), (X1, Y)), PINK, 12, 1.0, 0.9)
    for x, lab in ((X0, "1922"), (X1, "1990")):
        stroke(c, line((x, Y - 26), (x, Y + 26)), WHITE, 5, 1.0, 0.3)
        text(c, lab, x, Y + 80, 52, WHITE, 1.0)
    text(c, "68 YEARS", W / 2, Y - 80, 60, PINK, 1.0)
    if t >= T_STOP - 0.1:
        a = seg(t, T_STOP - 0.1, T_STOP + 0.2)
        fill(c, circle(X1, Y, 22), GREEN if False else (110, 230, 140), a)
        text(c, "STOPPED ON THEIR OWN", W / 2, 1040, 54, (110, 230, 140), a)
    watt(c, 540, G, 0.8, t, look=0.0)                       # calm at last: no more jolts
    cap(c, "AND THEN... SILENCE", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_count), (S[2] - 0.04, sc_rate), (S[3] - 0.04, sc_dia),
          (S[4] - 0.04, sc_snap), (S[5] - 0.04, sc_stop)]


def cues():
    return sorted([(0.02, "open"), (T_1990, "ding"), (S[1] - 0.04, "cut"), (T_MIL + 0.4, "land"), (S[2] - 0.04, "cut"),
                   (T_40, "pick"), (T_20, "pick"), (S[3] - 0.04, "cut"), (T_SPASM, "drop"), (S[4] - 0.04, "cut"),
                   (T_SNAP, "drop"), (T_HIC, "ding2"), (S[5] - 0.04, "cut"), (T_STOP, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "Dm"), (S[5], END + 1, "C")],
    riser=(S[1] + 0.3, T_MIL + 0.4), hush=(T_STOP - 0.1, T_STOP + 0.6),
    sheet=[0.0, T_1990 + 0.4, T_MIL + 0.6, T_40 + 1.4, T_20 + 1.4, T_SPASM + 0.05, T_LUNG + 0.4, T_GASP + 0.3,
           T_HIC + 0.2, T_STOP + 0.5])
