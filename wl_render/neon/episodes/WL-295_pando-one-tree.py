# -*- coding: utf-8 -*-
"""WL-295 "Why Is This Whole Forest Actually One Tree?" — Mar 6 2027, A slot. Neon kit episode.

Spine: hook (this whole forest in Utah is one single living tree) -> name (Pando: ~47,000 aspen trunks) ->
how (every trunk sprouts from the same root system) -> proof (same DNA: one clone, a 'clonal colony') ->
scale (~6,000 tonnes = 6×10⁶ kg, perhaps tens of thousands of years old) -> value (walking through Pando you
are inside one living thing). Follow + UP NEXT.
Named: clonal colony (quaking aspen, Populus tremuloides, spreads by root suckers).
Sources: USDA Forest Service, Fishlake NF — Pando: ~47,000 stems on ~43 ha, ~6,000 t; Mitton & Grant,
BioScience (1996); age estimates range widely (thousands to tens of thousands of years).
"""
SPEC = {
    "id": "WL-295", "slug": "pando-one-tree",
    "title": "Why Is This Whole Forest Actually One Tree?",
    "lines": [
        "This whole forest in Utah is actually one single living tree.",
        "It's called Pando. About forty seven thousand aspen trunks.",
        "Underground, every trunk sprouts from the same giant root system.",
        "Each one has identical DNA. It's one clone, growing again and again.",
        "Together it weighs about six thousand tonnes, and may be tens of thousands of years old.",
        "Walk through Pando, and you're walking inside a single living thing.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Pando (Fishlake National Forest, Utah): one quaking-aspen clone, ~47,000 stems over ~43 ha (USDA Forest Service)",
        "All stems share one root system and one genome (Mitton & Grant, BioScience 1996): a clonal colony",
        "Estimated mass ~6,000 t (6e6 kg), among the heaviest known organisms",
        "Age estimates vary widely, from thousands to tens of thousands of years",
    ],
    "next_tease": "WHAT IF YOUR STRAW WERE 20 METRES LONG?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_FOREST = CW("forest", S[0], S[0] + 0.6)
T_ONE = CW("single", S[0], S[0] + 2.4)
T_PANDO = CW("pan", S[1], S[1] + 0.6)
T_TRUNK = CW("aspen", S[1], S[1] + 2.4)
T_UNDER = CW("underground", S[2], S[2] + 0.2)
T_ROOT = CW("root", S[2], S[2] + 2.6)
T_DNA = CW("identical", S[3], S[3] + 0.8)
T_CLONE = CW("clone", S[3], S[3] + 2.6)
T_WEIGH = CW("weighs", S[4], S[4] + 0.6)
T_OLD = CW("tens", S[4], S[4] + 3.4)
T_WALK = CW("walk", S[5], S[5] + 0.2)
T_LIVING = CW("living", S[5], S[5] + 2.6)

BARK = (236, 238, 230)
LEAF = (255, 205, 70)
ROOT = (255, 176, 60)
SOIL = (60, 40, 30)
GY = 1150   # ground line


def aspen(c, x, base, h, t, a=1.0, sway_seed=0.0, glow=0.0):
    """quaking aspen: slim white trunk with dark 'eye' marks, a rounded golden crown"""
    if a <= 0.003: return
    w = 0.06 * h + 6
    sw = math.sin(t * 1.4 + sway_seed) * 6
    top = base - h
    p = poly((x - w / 2, base), (x + w / 2, base), (x + w / 2 * 0.7 + sw * 0.5, top + h * 0.25), (x - w / 2 * 0.7 + sw * 0.5, top + h * 0.25))
    fill(c, p, BARK, 0.92 * a)
    for k in range(4):
        yy = base - h * (0.18 + 0.15 * k)
        c.drawOval(skia.Rect.MakeLTRB(x - w * 0.32, yy - 3, x + w * 0.22, yy + 3),
                   skia.Paint(AntiAlias=True, Color=col((40, 40, 50), 0.8 * a)))
    cx, cy = x + sw, top + h * 0.2
    r = h * 0.22
    for dx, dy, rr in ((0, 0, 1.0), (-0.55, 0.35, 0.72), (0.55, 0.35, 0.72), (0, -0.45, 0.7)):
        c.drawCircle(cx + dx * r, cy + dy * r, rr * r, skia.Paint(AntiAlias=True, Color=col(LEAF, 0.78 * a)))
    if glow > 0:
        stroke(c, circle(cx, cy, r * 1.25), LEAF, 4, glow * a, 0.9)


TREES = [(80, 300), (190, 420), (300, 340), (410, 470), (520, 380), (630, 450), (740, 360), (850, 430),
         (960, 330), (140, 250), (360, 260), (580, 280), (800, 250), (1000, 270)]


def forest(c, t, a=1.0, glow=0.0, n=None):
    order = sorted(TREES, key=lambda p: p[1])
    for i, (x, h) in enumerate(order[:n] if n else order):
        aspen(c, x, GY - (0 if h > 300 else 30), h * 0.95, t, a, x * 0.01, glow)


def roots(c, t, k, a=1.0):
    """one shared root network linking every trunk base"""
    if k <= 0: return
    xs = sorted(x for x, h in TREES)
    main = skia.Path(); main.moveTo(xs[0], GY + 120)
    for x in xs[1:]:
        main.quadTo(x - 50, GY + 170 + 30 * math.sin(x), x, GY + 120)
    stroke(c, main, ROOT, 7, a, 1.0, trim=(0, k))
    for x, h in TREES:
        p = line((x, GY - (0 if h > 300 else 30)), (x + 8, GY + 120))
        stroke(c, p, ROOT, 5, a * seg(k, 0.2, 0.8), 0.8)
    for i, x in enumerate(xs):
        q = skia.Path(); q.moveTo(x, GY + 150)
        q.quadTo(x + 30, GY + 260, x - 20 + 40 * (i % 2), GY + 330)
        stroke(c, q, ROOT, 3, a * seg(k, 0.4, 1.0) * 0.8, 0.5)


def ground(c, a=1.0, cut=0.0):
    c.drawRect(skia.Rect.MakeLTRB(0, GY, W, H), skia.Paint(Color=col(SOIL, (0.35 + 0.35 * cut) * a)))
    stroke(c, line((0, GY), (W, GY)), DIM, 4, a, 0.6)


def helix(c, x, y, s, t, a=1.0):
    for i in range(12):
        yy = y - 60 * s + i * 10 * s
        ph = t * 3 + i * 0.55
        x1 = x + math.sin(ph) * 22 * s; x2 = x - math.sin(ph) * 22 * s
        stroke(c, line((x1, yy), (x2, yy)), CYAN, 2, a * 0.7, 0.2)
        c.drawCircle(x1, yy, 4 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))
        c.drawCircle(x2, yy, 4 * s, skia.Paint(AntiAlias=True, Color=col(PINK, a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    ground(c, seg(t, 0.05, 0.3))
    forest(c, t, seg(t, 0.05, 0.4), glow=seg(t, T_ONE, T_ONE + 0.4))
    if t >= T_ONE:
        text(c, "= ONE TREE", W / 2, 560, 84, GOLD, seg(t, T_ONE, T_ONE + 0.4), wt_="Black")
    cap(c, "THIS FOREST?", t, 0.1, S[1] - 0.08, 300, 72, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    ground(c)
    forest(c, t, 1.0)
    if t >= T_PANDO:
        text(c, "PANDO \u00b7 UTAH", W / 2, 520, 68, LEAF, seg(t, T_PANDO, T_PANDO + 0.4), wt_="Black")
    if t >= T_TRUNK:
        n = int(47000 * eout(seg(t, T_TRUNK, T_TRUNK + 1.0)))
        text(c, "~%s ASPEN TRUNKS" % format(n, ","), W / 2, 1400, 52, WHITE, seg(t, T_TRUNK, T_TRUNK + 0.3), wt_="Black")
    cap(c, "MEET PANDO", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_roots(c, t):
    stage(c, t, ground=False)
    cut = seg(t, T_UNDER, T_UNDER + 0.5)
    ground(c, 1.0, cut)
    forest(c, t, 1.0)
    roots(c, t, seg(t, T_UNDER + 0.2, T_ROOT + 0.8))
    if t >= T_ROOT:
        text(c, "ONE SHARED ROOT SYSTEM", W / 2, 1600, 50, ROOT, seg(t, T_ROOT, T_ROOT + 0.4), wt_="Black")
    cap(c, "LOOK UNDERGROUND", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_clone(c, t):
    stage(c, t, ground=False)
    ground(c, 1.0, 1.0)
    forest(c, t, 1.0)
    roots(c, t, 1.0, 0.8)
    if t >= T_DNA:
        a2 = seg(t, T_DNA, T_DNA + 0.4)
        for i, x in enumerate((190, 410, 630, 850)):
            helix(c, x, 1440, 1.0, t, a2)
        text(c, "SAME DNA IN EVERY TRUNK", W / 2, 520, 50, CYAN, a2, wt_="Black")
    if t >= T_CLONE:
        text(c, "ONE CLONE: A \u201cCLONAL COLONY\u201d", W / 2, 1630, 44, GOLD, seg(t, T_CLONE, T_CLONE + 0.4), wt_="Black")
    cap(c, "IDENTICAL DNA", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def sc_scale(c, t):
    stage(c, t, ground=False)
    ground(c, 1.0, 1.0)
    forest(c, t, 0.55)
    roots(c, t, 1.0, 0.5)
    if t >= T_WEIGH:
        a2 = seg(t, T_WEIGH, T_WEIGH + 0.4)
        text(c, "\u2248 6 \u00d7 10\u2076 kg", W / 2, 560, 96, WHITE, a2, 0.85 + 0.15 * back(a2), wt_="Black")
        text(c, "(~6,000 TONNES)", W / 2, 650, 40, DIM, a2, wt_="ExtraBold")
    if t >= T_OLD:
        a3 = seg(t, T_OLD, T_OLD + 0.4)
        text(c, "AGE: TENS OF THOUSANDS OF YEARS?", W / 2, 1450, 42, GOLD, a3, wt_="Black")
        text(c, "(ESTIMATES VARY WIDELY)", W / 2, 1510, 30, DIM, a3, wt_="ExtraBold")
    cap(c, "ONE OF EARTH'S HEAVIEST LIVING THINGS", t, S[4], S[5] - 0.08, 300, 50, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    ground(c, 1.0, 0.6)
    forest(c, t, 1.0, glow=seg(t, T_LIVING, T_LIVING + 0.4))
    roots(c, t, 1.0, 0.6 + 0.4 * seg(t, T_LIVING, T_LIVING + 0.4))
    x = lerp(120, 900, seg(t, T_WALK, S[6]))
    watt(c, x, GY, 0.55, t, 1.0)
    if t >= T_LIVING:
        text(c, "YOU'RE INSIDE ONE ORGANISM", W / 2, 540, 48, GOLD, seg(t, T_LIVING, T_LIVING + 0.4), wt_="Black")
    cap(c, "INSIDE ONE LIVING THING", t, S[5], S[6] - 0.02, 300, 60, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_roots), (S[3] - 0.04, sc_clone),
          (S[4] - 0.04, sc_scale), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ONE, "ding"), (S[1] - 0.04, "cut"), (T_TRUNK, "land"), (S[2] - 0.04, "cut"),
         (T_ROOT, "whoosh"), (S[3] - 0.04, "cut"), (T_CLONE, "ding"), (S[4] - 0.04, "cut"), (T_WEIGH, "land"),
         (S[5] - 0.04, "cut"), (T_LIVING, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "Dm"),
          (S[5], END + 1, "G")],
    riser=(T_ROOT - 0.3, T_ROOT + 0.4), hush=(T_LIVING - 0.1, T_LIVING + 0.5),
    sheet=[0.4, T_ONE + 0.5, T_PANDO + 0.5, T_TRUNK + 1.1, T_UNDER + 0.6, T_ROOT + 0.8, T_DNA + 0.5,
           T_CLONE + 0.6, T_WEIGH + 0.6, T_OLD + 0.6, T_WALK + 0.8, T_LIVING + 0.6])
