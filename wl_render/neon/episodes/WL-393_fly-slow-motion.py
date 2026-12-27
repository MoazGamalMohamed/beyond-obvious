# -*- coding: utf-8 -*-
"""WL-393 "Why Is It So Hard to Swat a Fly?" -- Apr 24 2027, A slot. Neon kit episode.

Spine: hook (to a fly your hand moves in slow motion: ~250 images a second vs our ~60) -> so your swat looks about 4x
slower -> near all-round vision from thousands of tiny lenses -> in ~0.1 s it works out where the threat comes from and
sets its legs to jump the other way -> launches away before the hand arrives -> value (scientists' tip: aim a little
ahead of it). Slate fact checked ("frames" = flicker-fusion rate; fly ~250 Hz is for fast flies like blowflies/
houseflies, human ~60 Hz), so said as "about".
"""
SPEC = {
    "id": "WL-393", "slug": "fly-slow-motion",
    "title": "Why Is It So Hard to Swat a Fly? 🪰",
    "lines": ["To a fly, your hand moves in slow motion. Its eyes take in about two hundred and fifty images a second. Yours, about sixty.",
              "So your fastest swat looks about four times slower to the fly.",
              "It also sees almost all the way around, with thousands of tiny lenses in each eye.",
              "In about a tenth of a second, it works out where your hand is coming from, and sets its legs to jump the other way.",
              "By the time your hand lands, it's already gone.",
              "Scientists' tip: don't aim at the fly. Aim a little ahead of it, where it's about to jump.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": ["Flicker-fusion frequency: fast flies (blowfly/housefly) up to ~250 Hz vs humans ~50-60 Hz (Autrum 1958; Healy et al. 2013, Animal Behaviour)",
                "Housefly compound eyes: ~4,000-6,000 ommatidia each, near-panoramic view",
                "Fruit flies compute threat direction and adjust posture to jump away within ~100-200 ms; tip: aim slightly ahead of the fly (Card & Dickinson 2008, Current Biology; Caltech press release)"],
    "next_tease": "WHAT IF THE ATLANTIC'S GIANT CURRENT STOPPED?",
}

import os, sys, math
import numpy as np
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


T_SLOW = CW("slow", S[0], S[0] + 2.0)
T_250 = CW("250", S[0] + 2.0, S[0] + 4.8)
T_60 = CW("60", S[0] + 5.0, S[0] + 8.6)
T_FOUR = CW("four", S[1], S[1] + 1.6)
T_AROUND = CW("around", S[2], S[2] + 1.8)
T_LENS = CW("lenses", S[2] + 2.0, S[2] + 4.0)
T_TENTH = CW("tenth", S[3], S[3] + 0.5)
T_WHERE = CW("where", S[3] + 1.0, S[3] + 2.5)
T_LEGS = CW("legs", S[3] + 3.0, S[3] + 5.1)
T_JUMP = CW("jump", S[3] + 4.0, S[3] + 5.8)
T_LANDS = CW("lands", S[4], S[4] + 1.4)
T_GONE = CW("gone", S[4] + 1.0, S[4] + 2.8)
T_DONT = CW("don", S[5], S[5] + 0.8)
T_AHEAD = CW("ahead", S[5] + 2.0, S[5] + 3.1)

FLYC = (170, 255, 120); EYE = (255, 80, 90); HANDC = (255, 205, 170); TABLE = 1450


def fly(c, x, y, s, t, a=1.0, ang=0.0, buzz=0.0):
    """housefly from above: big red eyes, striped thorax, two wings, six legs; head points along ang"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for side in (-1, 1):
        for i, (lx, ly) in enumerate(((-6, 26), (8, 34), (22, 30))):
            p = skia.Path(); p.moveTo(-4 + i * 12, side * 8)
            p.quadTo(lx, side * ly, lx - 12 + i * 6, side * (ly + 14))
            stroke(c, p, FLYC, 2.5, a, 0.3)
    flap = math.sin(t * 90) * buzz
    for side in (-1, 1):
        w = skia.Path(); w.addOval(skia.Rect.MakeLTRB(-46, -9, 6, 9))
        c.save(); c.rotate(side * (28 + 12 * flap)); c.translate(-2, side * 16)
        fill(c, w, (200, 230, 255), 0.25 * a); stroke(c, w, (200, 230, 255), 2, 0.8 * a, 0.3)
        c.restore()
    ab = skia.Path(); ab.addOval(skia.Rect.MakeLTRB(-44, -14, -6, 14))
    fill(c, ab, (40, 60, 30), a); stroke(c, ab, FLYC, 3, a, 0.5)
    for k in (-34, -24, -14): stroke(c, line((k, -11), (k, 11)), FLYC, 2, 0.6 * a, 0.0)
    th = skia.Path(); th.addOval(skia.Rect.MakeLTRB(-10, -13, 14, 13))
    fill(c, th, (50, 70, 40), a); stroke(c, th, FLYC, 3, a, 0.5)
    for side in (-1, 1):
        e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(12, side * 2 - 11 + side * 3, 32, side * 2 + 9 + side * 3))
        fill(c, e, EYE, 0.9 * a)
    c.restore()


def hand(c, x, y, s, a=1.0, ang=0.0):
    """an open hand seen from above, fingertips pointing along -y before rotation; (x, y) = palm centre"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    palm = skia.Path(); palm.addRoundRect(skia.Rect.MakeLTRB(-70, -60, 70, 80), 40, 40)
    fill(c, palm, HANDC, 0.25 * a); stroke(c, palm, HANDC, 5, a, 0.6)
    for i, (fx, L) in enumerate(((-52, 80), (-18, 100), (18, 104), (52, 86))):
        f = skia.Path(); f.addRoundRect(skia.Rect.MakeLTRB(fx - 15, -60 - L, fx + 15, -50), 15, 15)
        fill(c, f, HANDC, 0.25 * a); stroke(c, f, HANDC, 5, a, 0.6)
    th = skia.Path(); th.addRoundRect(skia.Rect.MakeLTRB(-130, -10, -80, 20), 15, 15)
    c.save(); c.rotate(-30); fill(c, th, HANDC, 0.25 * a); stroke(c, th, HANDC, 5, a, 0.6); c.restore()
    c.restore()


def table(c, a=1.0):
    stroke(c, line((-20, TABLE), (W + 20, TABLE)), DIM, 5, a, 0.4)


def sc_hook(c, t):
    stage(c, t, ground=False)
    table(c)
    # side view: the swat drifts down in slow motion
    k = seg(t, -0.6, S[1] + 0.2) * 0.75
    hand(c, 540, lerp(700, 1150, k), 1.6, 1.0, 180)
    stroke(c, line((300, 600), (300, 1100)), HANDC, 3, 0.3, 0.2, dash=[10, 14])
    fly(c, 540, TABLE - 20, 2.2, t, 1.0, -90)
    a1 = seg(t, T_250 - 0.2, T_250 + 0.1); a2 = seg(t, T_60 - 0.2, T_60 + 0.1)
    text(c, "FLY: ~250 IMAGES / s", W / 2, 1620, 54, FLYC, a1)
    text(c, "YOU: ~60 / s", W / 2, 1710, 54, PINK, a2)
    cap(c, "YOUR HAND IS IN", t, -0.4, S[1] - 0.08, 300, 92, WHITE)
    cap(c, "SLOW MOTION", t, -0.4, S[1] - 0.08, 428, 116, FLYC)


def strip(c, y, n, color, label, a, t):
    stroke(c, line((90, y), (990, y)), color, 3, 0.5 * a, 0.2)
    for i in range(n):
        x = 90 + 900 * (i + 0.5) / n
        stroke(c, line((x, y - 34), (x, y + 34)), color, 2.6 if n > 100 else 5, a, 0.4)
    text(c, label, W / 2, y + 90, 50, color, a)


def sc_frames(c, t):
    stage(c, t, ground=False)
    text(c, "ONE SECOND", W / 2, 620, 44, DIM, 1.0, wt_="ExtraBold")
    strip(c, 800, 60, PINK, "YOU: ~60", 1.0, t)
    strip(c, 1100, 250, FLYC, "FLY: ~250", seg(t, S[1] + 0.2, S[1] + 0.5), t)
    if t >= T_FOUR - 0.2:
        text(c, "≈ 4× SLOWER", W / 2, 1450, 110, GOLD, seg(t, T_FOUR - 0.2, T_FOUR + 0.1))
        text(c, "YOUR SWAT, TO A FLY", W / 2, 1570, 48, WHITE, seg(t, T_FOUR, T_FOUR + 0.3), wt_="ExtraBold")
    cap(c, "MORE IMAGES PER SECOND", t, S[1], S[2] - 0.08, 330, 76, WHITE)


def sc_eyes(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1050
    k = seg(t, S[2] + 0.1, T_AROUND + 0.3)
    p = skia.Path(); p.moveTo(cx, cy); p.arcTo(skia.Rect.MakeLTRB(cx - 420, cy - 420, cx + 420, cy + 420), 105, 330 * eout(k), False); p.close()
    fill(c, p, FLYC, 0.10); stroke(c, p, FLYC, 3, 0.7, 0.4)
    fly(c, cx, cy, 3.4, t, 1.0, 90)
    text(c, "BLIND SPOT", cx, cy + 470, 36, DIM, seg(t, T_AROUND, T_AROUND + 0.3), wt_="ExtraBold")
    if t >= T_LENS - 0.3:                                       # inset: the eye as a honeycomb of tiny lenses
        a = seg(t, T_LENS - 0.3, T_LENS)
        ix, iy, R = 820, 640, 130
        stroke(c, circle(ix, iy, R), EYE, 5, a, 0.8)
        c.save(); c.clipPath(circle(ix, iy, R), doAntiAlias=True)
        for r in range(-8, 9):
            for q in range(-8, 9):
                hx = ix + q * 26 + (13 if r % 2 else 0); hy = iy + r * 22
                h = skia.Path()
                for j in range(6):
                    an = math.radians(60 * j + 30)
                    (h.moveTo if j == 0 else h.lineTo)(hx + 12 * math.cos(an), hy + 12 * math.sin(an))
                h.close(); stroke(c, h, EYE, 2, a, 0.2)
        c.restore()
        text(c, "THOUSANDS OF LENSES", W / 2, 1640, 54, EYE, a)
    cap(c, "ALMOST 360° VISION", t, S[2], S[3] - 0.08, 330, 92, WHITE)


def sc_plan(c, t):
    stage(c, t, ground=False)
    fx, fy = 600, 1050
    hk = seg(t, S[3], S[4]) * 0.35
    hand(c, lerp(120, 260, hk), fy, 0.9, 1.0, 90)
    fly(c, fx, fy, 3.0, t, 1.0, 0)
    if t >= T_WHERE - 0.2:
        a = seg(t, T_WHERE - 0.2, T_WHERE + 0.2)
        stroke(c, line((330, fy), (520, fy)), RED, 5, a, 0.6, dash=[16, 10], phase=-t * 60)
        text(c, "THREAT FROM HERE", 380, fy - 120, 40, RED, a, wt_="ExtraBold")
    if t >= T_LEGS - 0.2:
        a = seg(t, T_LEGS - 0.2, T_LEGS + 0.2)
        p = skia.Path(); p.moveTo(fx + 60, fy); p.quadTo(fx + 220, fy - 200, fx + 360, fy - 120)
        stroke(c, p, FLYC, 7, a, 0.9, trim=(0, max(0.004, seg(t, T_LEGS, T_JUMP + 0.2))))
        text(c, "JUMP AWAY", fx + 240, fy - 260, 50, FLYC, seg(t, T_JUMP - 0.2, T_JUMP + 0.1))
    v = 0.1 * seg(t, T_TENTH - 0.2, T_JUMP)
    text(c, "%.2f s" % v, W / 2, 1500, 110, GOLD, 1.0)
    cap(c, "A PLAN IN 0.1 s", t, S[3], S[4] - 0.08, 330, 104, WHITE)


def sc_gone(c, t):
    stage(c, t, ground=False)
    table(c)
    k = eout(seg(t, S[4], T_LANDS))
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_LANDS, 16), t):
        fk = seg(t, S[4] - 0.1, T_LANDS - 0.1)
        fly(c, lerp(560, 960, fk), lerp(TABLE - 20, 700, eout(fk)), 2.0, t, 1.0, -40, buzz=1.0)
        hand(c, 520, lerp(700, TABLE - 150, k), 1.5, 1.0, 180)
        if t >= T_LANDS: sparks(c, 520, TABLE, t, T_LANDS, 12, HANDC, 220)
    if t >= T_GONE - 0.3:
        text(c, "MISSED.", W / 2, 1650, 100, RED, seg(t, T_GONE - 0.3, T_GONE))
    cap(c, "ALREADY GONE", t, S[4], S[5] - 0.08, 330, 104, WHITE)


def sc_tip(c, t):
    stage(c, t, ground=False)
    fx, fy = 400, 1100
    fly(c, fx, fy, 3.0, t, 1.0, 0)
    stroke(c, circle(fx, fy, 90), RED, 5, seg(t, T_DONT - 0.2, T_DONT) * (1 - seg(t, T_AHEAD - 0.2, T_AHEAD)), 0.6)
    if t >= T_DONT:
        k = seg(t, T_DONT, T_DONT + 0.25) * (1 - seg(t, T_AHEAD - 0.2, T_AHEAD))
        stroke(c, line((fx - 80, fy - 80), (fx + 80, fy + 80)), RED, 10, k, 0.8)
    if t >= T_AHEAD - 0.3:
        a = seg(t, T_AHEAD - 0.3, T_AHEAD)
        tx, ty = 720, 1000
        stroke(c, circle(tx, ty, 110), GREEN if False else (110, 230, 140), 7, a, 1.0)
        stroke(c, circle(tx, ty, 40), (110, 230, 140), 5, a, 0.6)
        for d in ((-1, 0), (1, 0), (0, -1), (0, 1)):
            stroke(c, line((tx + d[0] * 130, ty + d[1] * 130), (tx + d[0] * 70, ty + d[1] * 70)), (110, 230, 140), 6, a, 0.6)
        text(c, "AIM HERE", tx, ty + 190, 64, (110, 230, 140), a)
    cap(c, "SCIENTISTS' TIP", t, S[5], S[6] - 0.02, 330, 104, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_frames), (S[2] - 0.04, sc_eyes), (S[3] - 0.04, sc_plan),
          (S[4] - 0.04, sc_gone), (S[5] - 0.04, sc_tip)]


def cues():
    return sorted([(0.02, "open"), (T_250, "ding"), (T_60, "ding2"), (S[1] - 0.04, "cut"), (T_FOUR, "land"),
                   (S[2] - 0.04, "cut"), (T_LENS, "ding"), (S[3] - 0.04, "cut"), (T_JUMP, "pick"), (S[4] - 0.04, "cut"),
                   (T_LANDS, "drop"), (T_GONE, "no"), (S[5] - 0.04, "cut"), (T_AHEAD, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "G"), (S[2], S[3], "Am"), (S[3], S[4], "F"), (S[4], S[5], "Em"), (S[5], END + 1, "C")],
    riser=(T_TENTH, T_JUMP), hush=(T_GONE - 0.05, T_GONE + 0.5),
    sheet=[0.0, T_250 + 0.3, T_60 + 0.4, T_FOUR + 0.5, T_AROUND + 0.4, T_LENS + 0.5, T_WHERE + 0.4, T_JUMP + 0.3,
           T_LANDS + 0.1, T_GONE + 0.3, T_DONT + 0.4, T_AHEAD + 0.5])
