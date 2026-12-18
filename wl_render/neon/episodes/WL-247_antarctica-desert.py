# -*- coding: utf-8 -*-
"""WL-247 "Why Is Antarctica a Desert?" — Feb 10 2027, A slot. Neon kit episode.

Spine: hook (Antarctica is the biggest desert on Earth) -> fact (buried in ice, yet one of the driest places) ->
why (a desert is defined by how little falls, not by heat) -> the Antarctic interior gets less moisture than the
Sahara -> some valleys there haven't seen rain in millions of years -> value (the coldest place is also the
largest desert). Follow + UP NEXT. British Antarctic Survey; desert = precipitation-defined. Dry Valleys.
"""
SPEC = {
    "id": "WL-247", "slug": "antarctica-desert",
    "title": "Why Is Antarctica a Desert?",
    "lines": [
        "Antarctica is the single biggest desert on Earth.",
        "It's buried under ice, yet it's one of the driest places anywhere.",
        "A desert isn't about heat. It's about how little falls from the sky.",
        "The Antarctic interior gets less moisture than the Sahara gets rain.",
        "And some valleys there haven't seen a drop in millions of years.",
        "So the coldest place on the planet is also its largest desert.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.32, 0.34],
    "speed": 1.00,
    "sources": [
        "A desert is defined by precipitation (<250 mm/yr), not temperature",
        "Antarctic interior ~<50 mm/yr water-equivalent; the McMurdo Dry Valleys ~ no rain for ~2 Myr (British Antarctic Survey)",
        "Antarctica ~14.2 million km^2 - the largest desert on Earth (bigger than the Sahara's ~9.2 million km^2)",
    ],
    "next_tease": "FLY TO A STAR AND COME HOME?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


# ---- cue words ----
T_BIG = CW("biggest", S[0], S[0] + 0.6)
T_DESERT = CW("desert", S[0], S[0] + 1.4)
T_ICE = CW("ice", S[1], S[1] + 0.5)
T_DRY = CW("driest", S[1], S[1] + 1.6)
T_HEAT = CW("heat", S[2], S[2] + 0.5)
T_SKY = CW("sky", S[2], S[2] + 1.9)
T_INT = CW("interior", S[3], S[3] + 0.5)
T_SAH = CW("Sahara", S[3], S[3] + 1.5)
T_DROP = CW("drop", S[4], S[4] + 0.9)
T_COLD = CW("coldest", S[5], S[5] + 0.6)
T_LARGE = CW("largest", S[5], S[5] + 1.5)

ICEW = (210, 232, 245)
SAND = (224, 184, 110)


# ------------------------------------------------------------------ local props
def antarctica(c, x, y, s, t, a=1.0):
    """a rough white ice-continent blob"""
    rs = np.random.RandomState(15); body = skia.Path(); N = 20
    for i in range(N + 1):
        ang = i / N * 2 * math.pi
        rr = s * (210 + 40 * math.sin(ang * 3 + 0.6) + 24 * math.sin(ang * 7))
        px = x + math.cos(ang) * rr; py = y + math.sin(ang) * rr * 0.82
        (body.moveTo if i == 0 else body.lineTo)(px, py)
    body.close(); glow_blob(c, x, y, s * 280, ICEW, 0.08 * a)
    fill(c, body, (36, 54, 72), 0.9 * a); stroke(c, body, ICEW, 6 * s, a, 0.85)
    c.save(); c.clipPath(body, doAntiAlias=True)
    for _ in range(6):
        px = x + rs.uniform(-200, 200) * s; py = y + rs.uniform(-150, 150) * s
        stroke(c, line((px, py), (px + rs.uniform(40, 120) * s, py)), ICEW, 3, a, 0.3)   # ice striations
    c.restore()


def gauge_bar(c, x, y, w, label, val, frac, color, k, a=1.0):
    stroke(c, line((x, y), (x + w, y)), DIM, 3, a, 0.4)
    stroke(c, line((x, y), (x + max(w * clamp(frac), 6), y)), color, 14, k * a, 0.9)
    text(c, label, x + w * 0.32, y - 42, 36, DIM, k * a, 1.0, wt_="ExtraBold", maxw=w * 0.72)
    text(c, val, x + w * 0.9, y - 42, 40, color, seg(k, 0.3, 1.0) * a, wt_="Black")


def raindrop(c, x, y, s, a, color):
    p = skia.Path(); p.moveTo(x, y - 20 * s)
    p.quadTo(x + 14 * s, y, x, y + 14 * s); p.quadTo(x - 14 * s, y, x, y - 20 * s); p.close()
    fill(c, p, color, 0.6 * a); stroke(c, p, color, 3, a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, 0, S[1]), W / 2, 980, punch(t, 0.02, 10, 0.4) + punch(t, T_DESERT, 14, 0.35), t):
        antarctica(c, W / 2, 1020, 1.0, t, 1.0)
        if t >= T_DESERT:
            text(c, "BIGGEST DESERT ON EARTH", W / 2, 1420, 56, SAND, seg(t, T_DESERT, T_DESERT + 0.4), wt_="Black")
            ring(c, W / 2, 1020, t, T_DESERT, 240, SAND, 0.6)
    cap(c, "ANTARCTICA?", t, S[0] + 0.1, T_DESERT - 0.1, 300, 100, ICEW)
    cap(c, "A DESERT MADE OF ICE", t, T_DESERT, S[1] - 0.08, 300, 92, SAND)


def sc_def(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 980, punch(t, T_HEAT, 12, 0.3) + punch(t, T_SKY, 12, 0.3), t):
        # NOT heat: a sun crossed out. YES: how little falls.
        sd = skia.Path(); sd.addCircle(360, 880, 80); fill(c, sd, (255, 190, 70), 0.9); stroke(c, sd, GOLD, 5, 1.0, 0.8)
        for i in range(8):
            ang = i * math.pi / 4
            stroke(c, line((360 + math.cos(ang) * 96, 880 + math.sin(ang) * 96), (360 + math.cos(ang) * 130, 880 + math.sin(ang) * 130)), GOLD, 5, 1.0, 0.7)
        if t >= T_HEAT:
            N.xmark(c, 360, 880, 110, back(seg(t, T_HEAT, T_HEAT + 0.25)), 1.0, 12)
        # a rain gauge filling very little
        gx = 760
        tube = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(gx - 34, 760, 68, 320), 16, 16)
        p = skia.Path(); p.addRRect(tube); stroke(c, p, ICEW, 5, 1.0, 0.8)
        lvl = 30 * seg(t, T_SKY, T_SKY + 0.5)
        if lvl > 0:
            wtr = skia.Path(); wtr.addRect(skia.Rect.MakeLTRB(gx - 30, 1080 - lvl, gx + 30, 1076)); fill(c, wtr, CYAN, 0.7)
        if t >= T_SKY: raindrop(c, gx, 700, 1.0, seg(t, T_SKY, T_SKY + 0.4), CYAN)
    cap(c, "A DESERT ISN'T ABOUT HEAT", t, S[2], T_SKY - 0.1, 300, 80, GOLD)
    cap(c, "IT'S HOW LITTLE FALLS FROM THE SKY", t, T_SKY, S[3] - 0.08, 300, 62, CYAN)


def sc_bars(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[3], S[5]), W / 2, 980, punch(t, T_SAH, 12, 0.3) + punch(t, T_DROP, 12, 0.3), t):
        text(c, "YEARLY MOISTURE", W / 2, 700, 46, DIM, seg(t, S[3], S[3] + 0.4), wt_="ExtraBold")
        gauge_bar(c, 170, 900, 760, "SAHARA", "~100 mm", 0.55, SAND, seg(t, S[3] + 0.1, S[3] + 0.5))
        if t >= T_SAH:
            gauge_bar(c, 170, 1080, 760, "ANTARCTIC INTERIOR", "<50 mm", 0.24, ICEW, seg(t, T_SAH, T_SAH + 0.4))
        if t >= T_DROP:
            box = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(W / 2 - 300, 1260, 600, 150), 18, 18)
            p = skia.Path(); p.addRRect(box); fill(c, p, (16, 20, 38), 0.9); stroke(c, p, ICEW, 5, seg(t, T_DROP, T_DROP + 0.4), 0.85)
            text(c, "DRY VALLEYS", W / 2, 1320, 54, ICEW, seg(t, T_DROP, T_DROP + 0.4), wt_="Black")
            text(c, "NO RAIN IN ~2 MILLION YEARS", W / 2, 1378, 40, DIM, seg(t, T_DROP + 0.1, T_DROP + 0.5), wt_="ExtraBold")
    cap(c, "DRIER THAN THE SAHARA", t, S[3], T_DROP - 0.1, 300, 88, ICEW)
    cap(c, "SOME VALLEYS: BONE-DRY FOR AGES", t, T_DROP, S[5] - 0.08, 300, 64, SAND)


def sc_value(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.03 * seg(t, S[5], END), W / 2, 980, punch(t, T_LARGE, 14, 0.3), t):
        antarctica(c, W / 2, 1020, 1.0, t, 1.0)
        if t >= T_COLD:
            text(c, "COLDEST = DRIEST", W / 2, 1420, 58, ICEW, seg(t, T_LARGE, T_LARGE + 0.4), wt_="Black")
    cap(c, "THE COLDEST PLACE ON EARTH...", t, S[5], T_LARGE - 0.1, 300, 74, CYAN)
    cap(c, "...IS ALSO ITS LARGEST DESERT", t, T_LARGE, T_NEXT - 0.1 if TEASE else END, 300, 70, SAND)


SCENES = [(0.0, sc_hook), (S[2] - 0.04, sc_def), (S[3] - 0.04, sc_bars), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_DESERT, "ding"), (S[2] - 0.04, "cut"), (T_HEAT, "no"), (T_SKY, "drop"),
         (S[3] - 0.04, "cut"), (T_DROP, "ding"), (S[5] - 0.04, "cut"), (T_LARGE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "C"), (S[2], S[3], "Am"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=None, hush=(T_DESERT - 0.15, T_DESERT + 0.4),
    sheet=[0.0, T_DESERT + 0.4, S[2] + 0.3, T_HEAT + 0.4, T_SKY + 0.4, S[3] + 0.3, T_SAH + 0.4,
           T_DROP + 0.4, T_LARGE + 0.4])
