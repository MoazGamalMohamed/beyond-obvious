# -*- coding: utf-8 -*-
"""WL-274 "What If You Saw Like a Mantis Shrimp?" — Feb 23 2027, B slot. Neon kit episode.

Spine (fresh topic swapped in for 'ride a light beam', which repeated WL-271/240): 12 colour-receptor types vs our 3 -> expect super-colour -> tested: worse at telling close colours apart -> we resolve a few nm, it needs ~25 nm -> barcode-scanner eye -> more sensors, faster answers, not a richer rainbow.
"""
SPEC = {
    "id": "WL-274", "slug": "mantis-shrimp-eyes",
    "title": "What If You Saw Like a Mantis Shrimp?",
    "lines": [
        "A mantis shrimp has twelve kinds of colour sensors in its eyes. You have just three.",
        "So surely it sees a rainbow of colours we can't even imagine?",
        "Scientists tested it. It's actually worse at telling similar colours apart.",
        "You can spot a difference of a few nanometres. It needs about twenty-five.",
        "Its eye works like a barcode scanner, naming each colour instantly instead of comparing.",
        "More sensors, faster answers, but not a richer rainbow.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Stomatopods have 12 photoreceptor types for colour (Marshall); humans have 3 cone types",
        "Thoen et al., Science 343, 411 (2014): mantis shrimp fail to discriminate wavelengths 12-25 nm apart",
        "Humans discriminate ~1-4 nm across much of the spectrum",
        "Proposed: colour recognised by which receptor fires (a scan), not by comparing opponent channels",
    ],
    "next_tease": "WHY IS WI-FI BANNED IN ONE US TOWN?",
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


T_THREE = CW("three", S[0], S[0] + 3.6)
T_RAIN = CW("rainbow", S[1], S[1] + 1.8)
T_WORSE = CW("worse", S[2], S[2] + 1.6)
T_NM = CW("nanomet", S[3], S[3] + 2.0)
T_25 = CW("25", S[3] + 1.5, S[3] + 3.0)
T_BAR = CW("barcode", S[4], S[4] + 1.6)
T_RICH = CW("richer", S[5], S[5] + 2.4)

SHR = (255, 120, 110)


def hue(i, n):
    import colorsys
    r, g, b = colorsys.hsv_to_rgb(0.83 * i / max(1, n - 1), 0.75, 1.0)
    return (int(r * 255), int(g * 255), int(b * 255))


def shrimp(c, x, y, s, a=1.0):
    # segmented mantis shrimp, side view facing right
    top = [(x + s * 0.30, y - s * 0.05), (x + s * 0.15, y - s * 0.32), (x - s * 0.4, y - s * 0.36),
           (x - s * 1.2, y - s * 0.30), (x - s * 2.0, y - s * 0.20), (x - s * 2.45, y - s * 0.12)]
    bot = [(x - s * 2.45, y + s * 0.10), (x - s * 2.0, y + s * 0.18), (x - s * 1.2, y + s * 0.26),
           (x - s * 0.4, y + s * 0.28), (x + s * 0.15, y + s * 0.22), (x + s * 0.30, y + s * 0.05)]
    body = poly(*(top + bot))
    fill(c, body, SHR, 0.88 * a); stroke(c, body, (255, 170, 150), 3, a, 0.3)
    for i in range(6):
        xx = x - s * (0.45 + i * 0.33)
        stroke(c, line((xx, y - s * (0.33 - i * 0.03)), (xx + s * 0.08, y + s * (0.26 - i * 0.02))), (200, 80, 75), 3, a, 0.0)
    for i in range(5):
        xx = x - s * (0.5 + i * 0.35)
        stroke(c, line((xx, y + s * 0.25), (xx - s * 0.05, y + s * 0.42)), SHR, 4, a, 0.1)
    tail = poly((x - 2.4 * s, y), (x - 2.9 * s, y - 0.38 * s), (x - 2.8 * s, y), (x - 2.9 * s, y + 0.38 * s))
    fill(c, tail, SHR, 0.85 * a)
    # eye stalks + banded eyes
    for dx in (0.05, 0.2):
        stroke(c, line((x + s * 0.2, y - s * 0.2), (x + s * (0.35 + dx), y - s * 0.75)), SHR, 6, a, 0.2)
        ex, ey = x + s * (0.35 + dx), y - s * 0.85
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(ex - s * 0.14, ey - s * 0.2, ex + s * 0.14, ey + s * 0.2))
        fill(c, p, (80, 220, 160), a)
        stroke(c, line((ex - s * 0.11, ey), (ex + s * 0.11, ey)), (40, 30, 60), 5, a, 0.0)
    # raptorial claw
    stroke(c, line((x + s * 0.15, y + s * 0.15), (x + s * 0.55, y + s * 0.45)), SHR, 10, a, 0.3)
    stroke(c, line((x + s * 0.55, y + s * 0.45), (x + s * 0.75, y + s * 0.1)), SHR, 10, a, 0.3)


def bars(c, x, y, n, w, a=1.0, lit=None):
    bw = w / n
    for i in range(n):
        colr = hue(i, n)
        al = a if (lit is None or lit == i) else a * 0.25
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x + i * bw + 3, y - 60, x + (i + 1) * bw - 3, y + 60), 8, 8)
        fill(c, p, colr, 0.85 * al)


def sc_hook(c, t):
    stage(c, t, ground=False)
    a = seg(t, 0.1, 0.5)
    shrimp(c, 700, 780, 190, a)
    text(c, "MANTIS SHRIMP: 12 COLOUR SENSORS", W / 2, 1010, 40, SHR, a, wt_="Black")
    bars(c, 120, 1110, 12, 840, a)
    if t >= T_THREE - 0.4:
        a2 = seg(t, T_THREE - 0.4, T_THREE)
        text(c, "YOU: JUST 3", W / 2, 1290, 44, CYAN, a2, wt_="Black")
        p = None
        for i, colr in enumerate(((255, 80, 80), (80, 220, 100), (80, 130, 255))):
            q = skia.Path(); q.addRoundRect(skia.Rect.MakeLTRB(330 + i * 140, 1330, 330 + i * 140 + 130, 1450), 8, 8)
            fill(c, q, colr, 0.85 * a2)
    cap(c, "12 vs 3", t, 0.1, S[1] - 0.08, 300, 90, WHITE)


def sc_expect(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[1] + 0.1, T_RAIN + 0.2)
    for i in range(12):
        r = 420 - i * 22
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(W / 2 - r, 1150 - r, W / 2 + r, 1150 + r), 180, 180 * a)
        stroke(c, p, hue(i, 12), 18, 1.0, 0.6, core=False)
    if t >= T_RAIN:
        qmark(c, W / 2, 1000, 200, t, seg(t, T_RAIN, T_RAIN + 0.3))
    cap(c, "A SUPER RAINBOW?", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_test(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2] + 0.1, S[2] + 0.4)
    for (x, colr) in ((330, (255, 150, 40)), (750, (255, 175, 40))):
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 150, 780, x + 150, 1080), 20, 20)
        fill(c, p, colr, a)
    text(c, "TWO CLOSE COLOURS", W / 2, 700, 44, WHITE, a, wt_="Black")
    if t >= T_WORSE:
        text(c, "SHRIMP: CAN'T TELL THEM APART", W / 2, 1200, 44, RED, seg(t, T_WORSE, T_WORSE + 0.3), wt_="Black")
        text(c, "(Thoen et al., Science 2014)", W / 2, 1270, 32, DIM, seg(t, T_WORSE + 0.2, T_WORSE + 0.5), wt_="ExtraBold")
    cap(c, "THEN SCIENTISTS TESTED IT", t, S[2], S[3] - 0.08, 300, 56, WHITE)


def sc_nm(c, t):
    stage(c, t, ground=False)
    x0, x1, y = 120, 960, 960
    for i in range(60):
        colr = hue(i, 60)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0 + (x1 - x0) * i / 60, y - 40, x0 + (x1 - x0) * (i + 1) / 60 + 1, y + 40))
        fill(c, p, colr, 0.9)
    text(c, "400 nm", x0 + 40, y + 80, 30, DIM, 1.0, wt_="ExtraBold")
    text(c, "700 nm", x1 - 40, y + 80, 30, DIM, 1.0, wt_="ExtraBold")
    if t >= T_NM - 0.3:
        a = seg(t, T_NM - 0.3, T_NM + 0.1)
        dim_arrow(c, 500, 515, 820, "YOU: A FEW nm", CYAN, a, px=40, tick=16)
    if t >= T_25 - 0.2:
        dim_arrow(c, 450, 600, 1180, "SHRIMP: ~25 nm", SHR, seg(t, T_25 - 0.2, T_25 + 0.3), px=44)
    cap(c, "WHO SPLITS COLOURS FINER?", t, S[3], S[4] - 0.08, 300, 56, WHITE)


def sc_scan(c, t):
    stage(c, t, ground=False)
    k = (t - S[4]) * 2.2
    lit = int(k) % 12
    bars(c, 120, 960, 12, 840, 1.0, lit)
    bx = 120 + 840 * ((k % 12) / 12.0) + 35
    stroke(c, line((bx, 820), (bx, 1100)), RED, 6, 1.0, 1.0)
    if t >= T_BAR:
        text(c, "LIKE A BARCODE SCANNER", W / 2, 700, 48, GOLD, seg(t, T_BAR, T_BAR + 0.3), wt_="Black")
        text(c, "ONE SENSOR FIRES = THAT COLOUR", W / 2, 1200, 38, WHITE, seg(t, T_BAR + 0.3, T_BAR + 0.6), wt_="ExtraBold")
    cap(c, "INSTANT, NOT COMPARED", t, S[4], S[5] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    shrimp(c, 700, 900, 170, seg(t, S[5], S[5] + 0.3))
    if t >= T_RICH - 0.5:
        text(c, "MORE SENSORS", W / 2, 1150, 56, WHITE, seg(t, T_RICH - 0.5, T_RICH - 0.2), wt_="Black")
        text(c, "≠ RICHER RAINBOW", W / 2, 1240, 64, GOLD, seg(t, T_RICH, T_RICH + 0.3),
             0.8 + 0.2 * back(seg(t, T_RICH, T_RICH + 0.35)), wt_="Black")
    cap(c, "FASTER, NOT RICHER", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_expect), (S[2] - 0.04, sc_test), (S[3] - 0.04, sc_nm),
          (S[4] - 0.04, sc_scan), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_THREE, "ding"), (S[1] - 0.04, "cut"), (T_RAIN, "whoosh"), (S[2] - 0.04, "cut"),
         (T_WORSE, "land"), (S[3] - 0.04, "cut"), (T_25, "ding"), (S[4] - 0.04, "cut"), (T_BAR, "ding"),
         (S[5] - 0.04, "cut"), (T_RICH, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "G"), (S[5], END + 1, "Am")],
    riser=(T_WORSE - 0.6, T_WORSE), hush=(T_RICH - 0.1, T_RICH + 0.5),
    sheet=[0.8, T_THREE + 0.5, T_RAIN + 0.5, T_WORSE + 0.6, T_25 + 0.5, T_BAR + 0.7, T_RICH + 0.5])
