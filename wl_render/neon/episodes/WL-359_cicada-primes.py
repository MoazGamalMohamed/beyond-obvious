# -*- coding: utf-8 -*-
"""WL-359 "Why Do Cicadas Wait Exactly 13 or 17 Years?" -- Apr 07 2027, A slot. Neon kit episode.

Spine: hook (17 years underground, then up to ~1.5 million per acre come out together) -> 13 and 17 are prime ->
proof picture: a predator that peaks every 4 years; a 12-year brood hits every peak, a 17-year brood meets it only
once in 68 years (lcm) -> and when they do come out, there are too many to eat (predator satiation).
Slate said "emerge in one night"; softened to "together" (a brood emerges over a few nights). The prime idea is a
leading hypothesis, not proven, so the voice says "may be".
"""
SPEC = {
    "id": "WL-359", "slug": "cicada-primes",
    "title": "Why Do Cicadas Wait Exactly 13 or 17 Years? 🦗",
    "lines": ["Some cicadas hide underground for seventeen years, then up to one and a half million per acre crawl out together.",
              "Others wait thirteen years. Both numbers are prime, and that may be their secret.",
              "Say a predator booms every four years.",
              "A twelve-year cicada would land on its peak every single time.",
              "A seventeen-year cicada meets it only once every sixty-eight years.",
              "And when they do come out, there are so many that predators simply can't eat them all.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.28, 0.30, 0.32, 0.32],
    "speed": 1.00,
    "sources": ["Periodical cicadas (Magicicada): 13- and 17-year life cycles, broods emerge en masse (Williams & Simon 1995, Annu Rev Entomol)",
                "Densities up to ~370 per m2 (~1.5 million per acre), Dybas & Davis 1962 (Ecology)",
                "Prime cycles avoid syncing with shorter predator/parasite cycles: hypothesis (Lloyd & Dybas 1966; Goles, Schulz & Markus 2001); lcm(4,17)=68, lcm(4,12)=12",
                "Predator satiation: birds cannot eat enough to dent a brood (Williams, Smith & Stephen 1993, Ecology)"],
    "next_tease": "COULD A PLANET BE HOTTER THAN A STAR?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_17 = CW("17", S[0], S[0] + 2.1)
T_MIL = CW("million", S[0], S[0] + 4.7)
T_CRAWL = CW("crawl", S[0], S[0] + 5.7)
T_13 = CW("13", S[1], S[1] + 0.3)
T_PRIME = CW("prime", S[1], S[1] + 2.7)
T_PRED = CW("predator", S[2], S[2] + 0.2)
T_FOUR = CW("four", S[2], S[2] + 1.3)
T_12 = CW("12", S[3], S[3] + 0.1)
T_PEAK = CW("peak", S[3], S[3] + 1.9)
T_SEV = CW("17", S[4], S[4] + 0.1)
T_ONCE = CW("once", S[4], S[4] + 2.7)
T_68 = CW("68", S[4], S[4] + 3.5)
T_OUT = CW("out", S[5], S[5] + 0.9)
T_MANY = CW("many", S[5], S[5] + 2.1)
T_EAT = CW("eat", S[5], S[5] + 4.0)

LEAF = (120, 230, 140)
SOIL = (120, 80, 50)
EYE = (255, 80, 70)
SURF = 760                                  # ground line in the hook


def cicada(c, x, y, s, a=1.0, rot=0.0, wing=0.0):
    """periodical cicada seen from above, head up: wide head with red eyes, clear veined wings folded like a roof"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    for d in (-1, 1):                                       # wings (clear, veined), opened by `wing`
        c.save(); c.translate(d * 10, -18); c.rotate(d * (8 + 40 * wing))
        p = skia.Path(); p.moveTo(0, 0)
        p.cubicTo(d * 30, 10, d * 34, 90, d * 12, 128); p.cubicTo(d * 2, 136, d * -6, 120, 0, 0); p.close()
        fill(c, p, (190, 230, 255), 0.16 * a); stroke(c, p, (200, 235, 255), 3.0, a, 0.6)
        v = skia.Path(); v.moveTo(d * 4, 10); v.quadTo(d * 18, 60, d * 10, 118)
        v.moveTo(d * 10, 40); v.lineTo(d * 24, 70)
        stroke(c, v, LEAF, 2.0, 0.8 * a, 0.3)
        c.restore()
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-18, -24, 18, 70))
    fill(c, body, (30, 34, 40), a); stroke(c, body, LEAF, 3.5, a, 0.7)
    for k in range(4):
        stroke(c, line((-14, 22 + k * 11), (14, 22 + k * 11)), LEAF, 2, 0.5 * a, 0.2)
    head = skia.Path(); head.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-24, -44, 24, -22), 11, 11))
    fill(c, head, (30, 34, 40), a); stroke(c, head, LEAF, 3.5, a, 0.7)
    for d in (-1, 1):
        glow_blob(c, d * 24, -33, 16, EYE, 0.5 * a)
        fill(c, circle(d * 24, -33, 8), EYE, a)
    c.restore()


def nymph(c, x, y, s, a=1.0, t=0.0):
    """the brown nymph curled in its soil cell"""
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - 34 * s, y - 20 * s, x + 34 * s, y + 20 * s))
    stroke(c, circle(x, y, 52 * s), SOIL, 3, 0.7 * a, 0.3, dash=[6, 8], phase=t * 10)
    fill(c, p, (150, 105, 60), 0.5 * a); stroke(c, p, (230, 170, 100), 3.5, a, 0.6)
    for k in range(3):
        stroke(c, line((x - 14 * s + k * 14 * s, y - 18 * s), (x - 14 * s + k * 14 * s, y + 18 * s)), (230, 170, 100), 2, 0.6 * a, 0.2)
    fill(c, circle(x - 30 * s, y - 4 * s, 5 * s), EYE, a)


def bird(c, x, y, s, a=1.0, t=0.0, color=CYAN):
    """a bird seen from below, wings spread (swallow-like): body, forked tail, long swept wings that flap"""
    if a <= 0.003: return
    f = math.sin(t * 9)
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path()
    b.moveTo(0, -34); b.cubicTo(9, -34, 10, -20, 9, -10)
    b.cubicTo(30, -12 - 6 * f, 70, -26 - 18 * f, 96, -22 - 30 * f)          # right wing leading edge
    b.cubicTo(70, -8 - 14 * f, 36, 4, 9, 6)                                  # right wing trailing edge
    b.lineTo(8, 22); b.lineTo(18, 46); b.lineTo(0, 30); b.lineTo(-18, 46); b.lineTo(-8, 22)   # forked tail
    b.lineTo(-9, 6); b.cubicTo(-36, 4, -70, -8 - 14 * f, -96, -22 - 30 * f)
    b.cubicTo(-70, -26 - 18 * f, -30, -12 - 6 * f, -9, -10); b.cubicTo(-10, -20, -9, -34, 0, -34); b.close()
    fill(c, b, color, 0.35 * a); stroke(c, b, color, 3.5, a, 0.8)
    c.restore()


def soil(c, t, surf=SURF):
    sh = skia.GradientShader.MakeLinear([(0, surf), (0, H)], [col((60, 38, 22)), col((18, 10, 6))])
    c.drawRect(skia.Rect.MakeLTRB(0, surf, W, H), skia.Paint(Shader=sh))
    stroke(c, line((-20, surf), (W + 20, surf)), LEAF, 5, 0.9, 0.8)
    rs = np.random.RandomState(4)
    for i in range(14):                                     # grass tufts
        gx = rs.uniform(30, W - 30)
        stroke(c, poly((gx - 10, surf), (gx - 4, surf - 26 - 4 * math.sin(t * 2 + i)), (gx + 2, surf), close=False), LEAF, 3, 0.7, 0.4)


def sc_hook(c, t):
    stage(c, t, ground=False)
    soil(c, t)
    rs = np.random.RandomState(2)
    up = seg(t, T_CRAWL - 0.6, T_CRAWL + 0.9)
    pts = [(rs.uniform(110, W - 110), rs.uniform(1000, 1700), rs.uniform(-0.3, 0.3)) for _ in range(9)]
    for i, (x, y, r) in enumerate(pts):                     # nymphs waiting under the soil, then climbing out
        k = eout(clamp(up * 1.4 - i * 0.05))
        if k < 0.6: nymph(c, x, lerp(y, SURF + 40, k), 0.9, 1.0, t)
    for i, (x, y, r) in enumerate(pts):
        k = eout(clamp(up * 1.4 - i * 0.05))
        if k >= 0.6: cicada(c, x, SURF - 90 - 260 * (k - 0.6) - 30 * (i % 3), 0.9, 1.0, r * 40, 0.3 * seg(k, 0.8, 1.0))
    cicada(c, W / 2, 590 + 6 * math.sin(t * 2), 2.0, 1.0 - seg(t, T_CRAWL - 0.4, T_CRAWL), 0.0, 0.4 + 0.1 * math.sin(t * 3))
    # the year counter (frame 0 shows the cover: 17 YEARS)
    n = int(lerp(1, 17, seg(t, 0.2, T_17 + 0.1)))
    text(c, "YEAR %d" % n, W / 2, 1760, 64, (230, 170, 100), 1.0 - seg(t, T_MIL - 0.2, T_MIL))
    if t >= T_MIL:
        a = seg(t, T_MIL, T_MIL + 0.25)
        glow_blob(c, W / 2, 1740, 420, (0, 0, 0), 0.6 * a)
        text(c, "UP TO 1,500,000", W / 2, 1700, 92, GOLD, a, 0.8 + 0.2 * back(seg(t, T_MIL, T_MIL + 0.3)))
        text(c, "CICADAS PER ACRE", W / 2, 1800, 50, WHITE, a, wt_="ExtraBold")
    cap(c, "17 YEARS UNDERGROUND", t, -0.4, S[1] - 0.08, 330, 82, WHITE)


def dot_grid(c, n, cols, cx, cy, gap, color, a, k):
    rows = (n + cols - 1) // cols
    for i in range(n):
        r, q = divmod(i, cols)
        x = cx + (q - (cols - 1) / 2) * gap; y = cy + (r - (rows - 1) / 2) * gap
        if seg(k, i / n * 0.7, i / n * 0.7 + 0.3) > 0:
            fill(c, circle(x, y, gap * 0.32 * back(seg(k, i / n * 0.7, i / n * 0.7 + 0.3))), color, a)


def sc_prime(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[1] + 0.1, T_PRIME)
    # 12 dots fold into a neat 3 x 4 block; 13 and 17 can only make one long row
    text(c, "12", 200, 620, 100, DIM, 1.0)
    dot_grid(c, 12, 4, 200, 840, 58, DIM, 0.9, k)
    text(c, "3 × 4", 200, 1040, 52, DIM, seg(t, T_PRIME - 0.6, T_PRIME - 0.3), wt_="ExtraBold")
    for (num, y, t0) in ((13, 1210, T_13), (17, 1450, T_SEV if False else T_13 + 0.6)):
        a = seg(t, t0 - 0.2, t0 + 0.2)
        text(c, str(num), 200, y, 100, GOLD, a)
        for i in range(num):
            x = 340 + i * 40
            fill(c, circle(x, y, 13 * back(seg(t, t0 + i * 0.03, t0 + i * 0.03 + 0.25))), GOLD, a)
    if t >= T_PRIME:
        a = seg(t, T_PRIME, T_PRIME + 0.25)
        text(c, "ONLY 1 × 13 AND 1 × 17", 640, 1600, 50, WHITE, a, wt_="ExtraBold")
        text(c, "PRIME", 690, 840, 150, GOLD, a, 0.8 + 0.2 * back(seg(t, T_PRIME, T_PRIME + 0.3)))
        ring(c, 690, 840, t, T_PRIME, 260, GOLD)
    cap(c, "13 AND 17 ARE PRIME", t, S[1], S[2] - 0.08, 330, 82, WHITE)


X0, X1 = 90, 990
YRS = 68
def xy(yr): return X0 + (X1 - X0) * yr / YRS
PY, Y12, Y17 = 960, 1260, 1300                             # rows: predator peaks, 12-year brood, 17-year brood


def axis(c, t, y, a=1.0):
    stroke(c, line((X0, y), (X1, y)), DIM, 4, 0.7 * a, 0.3)
    for yr in range(0, YRS + 1, 4):
        stroke(c, line((xy(yr), y - 8), (xy(yr), y + 8)), DIM, 2, 0.6 * a, 0.1)


def predator_row(c, t, k, zoom=False):
    axis(c, t, PY)
    for yr in range(4, YRS + 1, 4):
        if yr / YRS <= k:
            x = xy(yr)
            stroke(c, poly((x - 22, PY), (x, PY - 70), (x + 22, PY), close=False), CYAN, 4, 0.9, 0.7)
    text(c, "PREDATOR BOOM: EVERY 4 YEARS", W / 2, PY - 120, 40, CYAN, seg(k, 0.0, 0.2), wt_="ExtraBold")


def brood_row(c, t, every, y, t0, color, label, hitlabel):
    axis(c, t, y)
    text(c, label, W / 2, y + 80, 48, color, seg(t, t0 - 0.2, t0 + 0.1), wt_="ExtraBold")
    for i, yr in enumerate(range(every, YRS + 1, every)):
        ti = t0 + 0.35 + i * (2.0 / (YRS // every))
        if t < ti: continue
        x = xy(yr); hit = yr % 4 == 0
        cc = RED if hit else color
        fill(c, circle(x, y, 17 * back(seg(t, ti, ti + 0.25))), cc, 1.0)
        if hit:
            stroke(c, line((x, PY + 10), (x, y - 22)), RED, 4, 0.9 * seg(t, ti, ti + 0.2), 0.8, dash=[10, 10])
            ring(c, x, y, t, ti, 70, RED, 0.5)
        text(c, str(yr), x, y - 50, 36, cc, seg(t, ti, ti + 0.2), wt_="ExtraBold")


def sc_pred(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_PRED - 0.1, T_FOUR + 0.9)
    predator_row(c, t, k)
    for i in range(3):
        bird(c, 300 + i * 240 + 20 * math.sin(t * 1.3 + i), 600 + 30 * math.sin(t * 2 + i * 2), 1.2, seg(t, T_PRED - 0.1, T_PRED + 0.3), t + i)
    cap(c, "A PREDATOR EVERY 4 YEARS", t, S[2], S[3] - 0.08, 330, 72, WHITE)


def sc_12(c, t):
    stage(c, t, ground=False)
    predator_row(c, t, 1.0)
    brood_row(c, t, 12, Y12, T_12, DIM, "12-YEAR CICADA", "")
    if t >= T_PEAK + 0.5:
        text(c, "EATEN EVERY TIME", W / 2, 1620, 66, RED, seg(t, T_PEAK + 0.5, T_PEAK + 0.8))
    cap(c, "12 YEARS: ALWAYS CAUGHT", t, S[3], S[4] - 0.08, 330, 72, WHITE)


def sc_17(c, t):
    stage(c, t, ground=False)
    predator_row(c, t, 1.0)
    brood_row(c, t, 17, Y17, T_SEV - 0.2, GOLD, "17-YEAR CICADA", "")
    if t >= T_68:
        a = seg(t, T_68, T_68 + 0.25)
        text(c, "FIRST CLASH: YEAR 68", W / 2, 1640, 66, GOLD, a, 0.8 + 0.2 * back(seg(t, T_68, T_68 + 0.3)))
    cap(c, "17 YEARS: ALMOST NEVER", t, S[4], S[5] - 0.08, 330, 72, WHITE)


def sc_swarm(c, t):
    stage(c, t, ground=False)
    rs = np.random.RandomState(9)
    n = int(lerp(8, 70, seg(t, S[5], T_MANY + 0.5)))
    for i in range(n):
        x0, y0, ph = rs.uniform(40, W - 40), rs.uniform(520, 1500), rs.uniform(0, 6.3)
        x = x0 + 18 * math.sin(t * 2.2 + ph); y = y0 + 12 * math.cos(t * 1.7 + ph)
        cicada(c, x, y, 0.5, 0.95, ph * 30, 0.5 + 0.5 * abs(math.sin(t * 14 + ph)))
    # one bird, already full
    bx = 540 + 60 * math.sin(t * 0.8)
    bird(c, bx, 1660, 1.6, 1.0, t, CYAN)
    if t >= T_EAT:
        a = seg(t, T_EAT, T_EAT + 0.25)
        text(c, "TOO MANY TO EAT", W / 2, 1830, 60, GOLD, a)
    if t >= T_MANY:
        text(c, "FULL", bx + 270, 1640, 44, CYAN, seg(t, T_MANY, T_MANY + 0.25), wt_="ExtraBold")
    cap(c, "SAFETY IN NUMBERS", t, S[5], S[6] - 0.02, 330, 82, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_prime), (S[2] - 0.04, sc_pred), (S[3] - 0.04, sc_12),
          (S[4] - 0.04, sc_17), (S[5] - 0.04, sc_swarm)]


def cues():
    return sorted([(0.02, "open"), (T_MIL, "ding"), (S[1] - 0.04, "cut"), (T_PRIME, "land"), (S[2] - 0.04, "cut"),
                   (T_FOUR, "pick"), (S[3] - 0.04, "cut"), (T_PEAK, "no"), (S[4] - 0.04, "cut"), (T_68, "ding"),
                   (S[5] - 0.04, "cut"), (T_MANY, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "F"), (S[5], END + 1, "Am")],
    riser=(T_68 - 0.8, T_68 + 0.1), hush=(T_EAT - 0.1, T_EAT + 0.4),
    sheet=[0.0, T_CRAWL + 0.6, T_MIL + 1.2, T_PRIME + 0.6, T_FOUR + 0.8, T_PEAK + 0.9, T_ONCE, T_68 + 0.6, T_MANY + 0.4, T_EAT + 0.5])
