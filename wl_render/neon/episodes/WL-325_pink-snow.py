# -*- coding: utf-8 -*-
"""WL-325 "Why Is There Snow That's Bright Pink?" — Mar 21 2027, A slot. Neon kit episode.

Watermelon snow: snow algae (Chlamydomonas nivalis / Sanguina nivaloides) - green algae that make the red carotenoid astaxanthin as a UV sunscreen; faint watermelon scent. Darker snow lowers albedo and speeds melt: Ganey et al., Nat. Geosci. 10, 754 (2017): algae raised snowmelt ~17% on Alaska's Harding Icefield; Lutz et al., Nat. Commun. 2016: albedo cut ~13%. Not safe to eat (reported digestive upset).
"""
SPEC = {
    "id": 'WL-325', "slug": 'pink-snow',
    "title": "Why Is There Snow That's Bright Pink?",
    "lines": [
        'High on some mountains, the snow turns bright pink, and it even smells a little like watermelon.',
        'The color comes from tiny algae that live right in the snow.',
        "They're actually green algae, but they make a red pigment as a sunscreen.",
        'Red snow reflects less sunlight, so it soaks up more heat and melts faster.',
        'On one Alaskan icefield, the algae sped up melting by about a sixth.',
        "So the prettiest snow on the mountain is quietly melting it. And no, don't eat it.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Watermelon snow: snow algae Chlamydomonas nivalis / Sanguina nivaloides',
        'Red carotenoid astaxanthin shields the algae from UV; faint watermelon scent',
        "Ganey et al., Nature Geoscience 10, 754 (2017): ~17% more snowmelt on Alaska's Harding Icefield",
        'Lutz et al., Nature Communications 7, 11968 (2016): red algae cut snow albedo by ~13%',
    ],
    "next_tease": 'WHAT IF YOU COULD SWIM IN LIQUID METAL?',
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_PINK = CW("pink", S[0], S[0] + 2.0)
T_MELON = CW("watermelon", S[0], S[0] + 4.6)
T_ALGAE = CW("algae", S[1], S[1] + 1.6)
T_GREEN = CW("green", S[2], S[2] + 1.0)
T_SUNSCR = CW("sunscreen", S[2], S[2] + 3.4)
T_REFL = CW("reflects", S[3], S[3] + 0.6)
T_MELTS = CW("melts", S[3], S[3] + 3.4)
T_SPED = CW("sped", S[4], S[4] + 2.0)
T_SIXTH = CW("sixth", S[4], S[4] + 3.4)
T_PRETTY = CW("prettiest", S[5], S[5] + 0.6)
T_EAT = CW("eat", S[5], S[5] + 4.0)

SNOW = (240, 244, 255); PNK = (255, 120, 160); ALG_G = (90, 200, 110)


def mountains(c, a=1.0, pink=0.0):
    peaks = [((-60, G), (300, 640), (680, G)), ((380, G), (760, 760), (1140, G))]
    for (l, p, r) in peaks:
        m = poly(l, p, r)
        fill(c, m, (70, 80, 120), a); stroke(c, m, (140, 150, 200), 3, a, 0.3)
        snow = poly(p, (p[0] - (p[0] - l[0]) * 0.55, p[1] + (G - p[1]) * 0.55), (p[0] - 40, p[1] + (G - p[1]) * 0.42),
                    (p[0] + 30, p[1] + (G - p[1]) * 0.58), (p[0] + (r[0] - p[0]) * 0.55, p[1] + (G - p[1]) * 0.55))
        fill(c, snow, SNOW, a)
    if pink > 0:
        rnd = random.Random(25)
        c.save()
        for (l, p, r) in peaks:
            snow = poly(p, (p[0] - (p[0] - l[0]) * 0.55, p[1] + (G - p[1]) * 0.55), (p[0] - 40, p[1] + (G - p[1]) * 0.42),
                        (p[0] + 30, p[1] + (G - p[1]) * 0.58), (p[0] + (r[0] - p[0]) * 0.55, p[1] + (G - p[1]) * 0.55))
            c.save(); c.clipPath(snow, doAntiAlias=True)
            for i in range(14):
                x = p[0] + rnd.uniform(-200, 200); y = p[1] + rnd.uniform(60, 330)
                g = seg(pink, i * 0.05, i * 0.05 + 0.4)
                glow_blob(c, x, y, 70 * g, PNK, 0.9 * g)
                c.drawCircle(x, y, 40 * g, skia.Paint(AntiAlias=True, Color=col(PNK, 0.75 * g)))
            c.restore()
        c.restore()


def melon(c, x, y, s, a=1.0):
    rind = skia.Path(); rind.moveTo(x - s, y); rind.arcTo(skia.Rect.MakeLTRB(x - s, y - s, x + s, y + s), 0, 180, False); rind.close()
    c.save(); c.translate(0, 0)
    fill(c, rind, (60, 170, 80), a)
    inner = skia.Path(); r2 = s * 0.86
    inner.moveTo(x - r2, y); inner.arcTo(skia.Rect.MakeLTRB(x - r2, y - r2, x + r2, y + r2), 0, 180, False); inner.close()
    fill(c, inner, (255, 90, 110), a)
    for i in range(5):
        ang = math.radians(30 + i * 30)
        c.drawOval(skia.Rect.MakeXYWH(x + math.cos(ang) * s * 0.5 - 6, y + math.sin(ang) * s * 0.5 - 10, 12, 20), skia.Paint(AntiAlias=True, Color=col(BG1, a)))
    c.restore()


def sc_hook(c, t):
    stage(c, t, ground=False)
    mountains(c, 1.0, pink=0.35 + 0.65 * seg(t, 0.0, T_PINK + 0.8))
    if t >= T_MELON:
        melon(c, W / 2, 1450, 110, seg(t, T_MELON, T_MELON + 0.3))
        text(c, "SMELLS LIKE WATERMELON", W / 2, 1640, 38, PNK, seg(t, T_MELON, T_MELON + 0.4), wt_="Black")
    cap(c, "PINK SNOW IS REAL", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def cell(c, x, y, r, red, a=1.0):
    colr = (int(ALG_G[0] + (230 - ALG_G[0]) * red), int(ALG_G[1] + (50 - ALG_G[1]) * red), int(ALG_G[2] + (70 - ALG_G[2]) * red))
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(colr, 0.9 * a)))
    stroke(c, circle(x, y, r), (255, 255, 255), 2, 0.5 * a, 0.3)
    c.drawCircle(x - r * 0.3, y - r * 0.3, r * 0.25, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.35 * a)))


def sc_algae(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 1000, 340
    lens = skia.Path(); lens.addCircle(cx, cy, R)
    fill(c, lens, SNOW, 0.18); stroke(c, lens, WHITE, 8, 1.0, 0.6)
    stroke(c, line((cx + R * 0.72, cy + R * 0.72), (cx + R * 1.15, cy + R * 1.15)), WHITE, 26, 1.0, 0.3)
    rnd = random.Random(3)
    for i in range(16):
        x = cx + rnd.uniform(-0.7, 0.7) * R; y = cy + rnd.uniform(-0.7, 0.7) * R
        if math.hypot(x - cx, y - cy) > R * 0.8: continue
        cell(c, x, y, rnd.uniform(26, 44), 1.0, seg(t, T_ALGAE - 0.3 + i * 0.03, T_ALGAE + i * 0.03))
    if t >= T_ALGAE:
        text(c, "SNOW ALGAE", W / 2, 560, 56, PNK, seg(t, T_ALGAE, T_ALGAE + 0.4), wt_="Black")
    cap(c, "TINY ALGAE", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_pigment(c, t):
    stage(c, t, ground=False)
    red = seg(t, T_GREEN + 0.5, T_SUNSCR)
    cell(c, W / 2, 1020, 200, red, 1.0)
    # sun rays bouncing off the red shell
    for i in range(5):
        x = 260 + i * 140
        stroke(c, line((x, 640), (x + 60, 780)), GOLD, 5, seg(t, T_SUNSCR - 0.4, T_SUNSCR), 0.6)
    glow_blob(c, 180, 560, 90, GOLD, 0.4); c.drawCircle(180, 560, 50, skia.Paint(AntiAlias=True, Color=col(GOLD, 1.0)))
    if t >= T_GREEN:
        text(c, "A GREEN ALGA...", W / 2, 1340, 40, ALG_G, seg(t, T_GREEN, T_GREEN + 0.4), wt_="Black")
    if t >= T_SUNSCR:
        text(c, "...WITH RED SUNSCREEN: ASTAXANTHIN", W / 2, 1400, 34, PNK, seg(t, T_SUNSCR, T_SUNSCR + 0.4), wt_="Black")
    cap(c, "A RED SUNSCREEN", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_albedo(c, t):
    stage(c, t, ground=False)
    for side, colr, lab, bounce in ((-1, SNOW, "WHITE SNOW", 1.0), (1, PNK, "PINK SNOW", 0.0)):
        x = W / 2 + side * 250
        blk = skia.Path(); blk.addRoundRect(skia.Rect.MakeLTRB(x - 190, 1150, x + 190, 1330), 20, 20)
        fill(c, blk, colr, 0.9)
        text(c, lab, x, 1390, 34, colr, 1.0, wt_="Black")
        k = seg(t, T_REFL - 0.3, T_REFL + 0.5)
        stroke(c, line((x - 120, 700), (x - 120 + 100 * k, 700 + 440 * k)), GOLD, 6, 1.0, 0.6)
        if k >= 1:
            if bounce:
                kb = seg(t, T_REFL + 0.5, T_REFL + 1.1)
                stroke(c, line((x - 20, 1140), (x - 20 + 100 * kb, 1140 - 440 * kb)), GOLD, 6, 1.0, 0.6)
            else:
                glow_blob(c, x - 20, 1200, 120, (255, 80, 40), 0.6 * seg(t, T_REFL + 0.5, T_REFL + 1.0))
    if t >= T_MELTS:
        text(c, "LESS REFLECTED = MORE HEAT = FASTER MELT", W / 2, 560, 32, WHITE, seg(t, T_MELTS, T_MELTS + 0.4), wt_="Black")
        text(c, "(LOWER ALBEDO)", W / 2, 615, 30, DIM, seg(t, T_MELTS, T_MELTS + 0.4), wt_="ExtraBold")
    cap(c, "PINK SNOW SOAKS UP SUN", t, S[3], S[4] - 0.08, 300, 58, WHITE)


def sc_melt(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_SPED - 0.2, T_SIXTH + 0.4))
    x0, yb = 180, 1250
    for i, (lab, v, colr) in enumerate((("CLEAN SNOW", 1.0, SNOW), ("WITH ALGAE", 1.17, PNK))):
        y = 900 + i * 190
        w = 560 * v * (k if i else 1.0)
        bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x0, y, x0 + w, y + 80), 18, 18)
        fill(c, bp, colr, 0.85); text(c, lab, x0 + 10 + 130, y - 30, 30, colr, 1.0, wt_="Black")
    if t >= T_SIXTH:
        text(c, "+17% MELT ≈ ONE SIXTH MORE", W / 2, 1400, 40, PNK, seg(t, T_SIXTH, T_SIXTH + 0.4), wt_="Black")
        text(c, "HARDING ICEFIELD, ALASKA (2017)", W / 2, 1460, 30, DIM, seg(t, T_SIXTH + 0.2, T_SIXTH + 0.6), wt_="ExtraBold")
    cap(c, "MELTING FASTER", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_eat(c, t):
    stage(c, t, ground=False)
    mountains(c, 1.0, pink=1.0)
    if t >= T_EAT:
        a2 = seg(t, T_EAT, T_EAT + 0.3)
        melon(c, W / 2, 1450, 90, a2)

        stroke(c, line((W / 2 - 110, 1330), (W / 2 + 110, 1530)), RED, 16, a2, 0.7)
        stroke(c, line((W / 2 + 110, 1330), (W / 2 - 110, 1530)), RED, 16, a2, 0.7)
        text(c, "DON'T EAT IT", W / 2, 1640, 44, RED, a2, wt_="Black")
    cap(c, "PRETTY, AND MELTING", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_algae), (S[2] - 0.04, sc_pigment), (S[3] - 0.04, sc_albedo),
          (S[4] - 0.04, sc_melt), (S[5] - 0.04, sc_eat)]


def cues():
    return sorted([(0.02, "open"), (T_MELON, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_SUNSCR, "ding"),
                   (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_SIXTH, "ding"), (S[5] - 0.04, "cut"), (T_EAT, "no")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[3], "F"), (S[3], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_SPED - 0.3, T_SIXTH + 0.2), hush=(T_ALGAE - 0.1, T_ALGAE + 0.4),
    sheet=[0.06, T_MELON + 0.6, T_ALGAE + 0.9, T_SUNSCR + 0.6, T_REFL + 1.3, T_MELTS + 0.6, T_SIXTH + 0.6, T_EAT + 0.6])
