# -*- coding: utf-8 -*-
"""WL-268 "What If You Dropped the Grand Canyon on Mars?" — Feb 20 2027, B slot. Neon kit episode.

Spine: hook (Mars has a canyon that makes the Grand Canyon a scratch) -> fact (Valles Marineris ~4,000 km
long) -> comparison (as wide as the continental US, coast to coast) -> depth (up to ~7 km deep, ~4x the
Grand Canyon) -> payoff (the Grand Canyon would vanish in one side channel) -> value (the biggest canyon in
the solar system isn't on Earth). Follow + UP NEXT. Source: NASA; Valles Marineris.
Valles Marineris ~4,000 km long, up to ~200 km wide, up to ~7 km deep. Grand Canyon ~446 km long, ~1.8 km
deep. So ~10x longer and ~4x deeper.
"""
SPEC = {
    "id": "WL-268", "slug": "valles-marineris",
    "title": "What If You Dropped the Grand Canyon on Mars?",
    "lines": [
        "Mars has a canyon that makes the Grand Canyon look like a scratch.",
        "Valles Marineris runs about four thousand kilometres long.",
        "That is as wide as the whole United States, coast to coast.",
        "It plunges up to seven kilometres deep, four times the Grand Canyon.",
        "Our Grand Canyon would simply vanish inside one of its side channels.",
        "The biggest canyon in the solar system isn't on Earth at all.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Valles Marineris (Mars) ~4,000 km long -- the largest canyon in the solar system (NASA)",
        "~4,000 km ~ the width of the continental USA (coast to coast ~4,500 km)",
        "Up to ~7 km deep vs the Grand Canyon's ~1.8 km -- roughly 4x deeper, ~10x longer",
        "Grand Canyon (~446 km long) would fit inside a single tributary channel of Valles Marineris",
    ],
    "next_tease": "WHY MEASURE ENGINES IN HORSES?",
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
T_SCRATCH = CW("scratch", S[0], S[0] + 2.4)
T_LONG = CW("long", S[1], S[1] + 2.0)
T_US = CW("United", S[2], S[2] + 1.4)
T_DEEP = CW("deep", S[3], S[3] + 1.5)
T_FOUR = CW("times", S[3], S[3] + 2.1)
T_VANISH = CW("vanish", S[4], S[4] + 1.6)
T_BIG = CW("biggest", S[5], S[5] + 0.9)

MARS = (220, 110, 70)
MARSD = (150, 70, 50)
GC = (255, 198, 58)


def rrect(c, x, y, w, h, r, color, a=1.0, fillit=True, sw=4, glow=0.6):
    rect = skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2)
    p = skia.Path(); p.addRoundRect(rect, r, r)
    if fillit:
        fill(c, p, color, a)
    stroke(c, p, color, sw, a, glow)


def mars(c, x, y, r, t, a=1.0, gash=False):
    glow_blob(c, x, y, r * 1.5, MARS, 0.18 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(MARS, a)))
    for (dx, dy, cr) in ((-0.4, -0.3, 0.18), (0.3, 0.35, 0.14), (0.45, -0.2, 0.1)):
        c.drawCircle(x + dx * r, y + dy * r, cr * r, skia.Paint(AntiAlias=True, Color=col(MARSD, a * 0.8)))
    if gash:
        p = skia.Path(); p.moveTo(x - r * 0.85, y - r * 0.1)
        p.lineTo(x - r * 0.2, y - r * 0.02); p.lineTo(x + r * 0.5, y + r * 0.05); p.lineTo(x + r * 0.85, y - r * 0.02)
        p.lineTo(x + r * 0.85, y + r * 0.12); p.lineTo(x - r * 0.85, y + r * 0.06); p.close()
        fill(c, p, (40, 20, 18), 0.9 * a); stroke(c, p, (90, 45, 35), 2, a, 0.3)
    stroke(c, circle(x, y, r), (255, 150, 110), 3, a, 0.3)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    mars(c, W / 2, 960, 230, t, seg(t, 0.15, 0.6), gash=(t >= T_SCRATCH - 0.4))
    if t >= T_SCRATCH:
        text(c, "A CANYON THIS BIG", W / 2, 1360, 42, MARS, seg(t, T_SCRATCH, T_SCRATCH + 0.4), wt_="Black")
    cap(c, "MARS DWARFS THE GRAND CANYON", t, 0.1, S[1] - 0.08, 300, 58, WHITE)


def sc_long(c, t):
    stage(c, t, ground=False)
    # length bars: Valles Marineris vs Grand Canyon
    y1 = 900
    g = seg(t, S[1] + 0.2, T_LONG + 0.3)
    rrect(c, 120 + (840 * g) / 2, y1, max(2, 840 * g), 70, 16, MARS, 0.9, True, 0, 0)
    text(c, "VALLES MARINERIS", 540, y1 - 70, 34, MARS, seg(t, S[1] + 0.2, S[1] + 0.6), wt_="Black")
    if t >= T_LONG:
        text(c, "~4,000 km LONG", 540, y1 + 2, 40, BG1, seg(t, T_LONG, T_LONG + 0.4), wt_="Black")
    # grand canyon bar (tiny, ~1/9)
    g2 = seg(t, T_LONG + 0.2, T_LONG + 0.7)
    rrect(c, 120 + (93 * g2) / 2, 1120, max(2, 93 * g2), 50, 12, GC, 0.9, True, 0, 0)
    text(c, "GRAND CANYON  ~446 km", 430, 1120, 28, GC, g2, wt_="ExtraBold")
    cap(c, "4,000 km LONG", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_us(c, t):
    stage(c, t, ground=False)
    # a US outline spanning the length
    if t >= S[2] + 0.1:
        a2 = seg(t, S[2] + 0.1, S[2] + 0.5)
        p = skia.Path()
        ll = [(-124.7, 48.4), (-124.0, 46.3), (-124.1, 43.0), (-124.2, 40.4), (-122.4, 37.8), (-120.6, 34.6),
              (-117.1, 32.5), (-114.7, 32.7), (-111.0, 31.3), (-108.2, 31.3), (-106.5, 31.8), (-104.5, 29.6),
              (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.4, 25.9), (-97.4, 27.8), (-94.0, 29.6),
              (-90.0, 29.1), (-89.2, 30.3), (-85.4, 29.7), (-83.0, 29.0), (-82.6, 27.5), (-81.0, 25.2),
              (-80.1, 26.5), (-80.5, 28.5), (-81.4, 30.7), (-81.0, 32.0), (-78.0, 33.9), (-75.5, 35.3),
              (-76.0, 37.0), (-75.0, 38.5), (-74.0, 40.5), (-72.0, 41.0), (-70.0, 41.6), (-70.6, 42.6),
              (-70.2, 43.7), (-67.0, 44.8), (-67.8, 47.1), (-69.2, 47.4), (-71.5, 45.0), (-74.9, 45.0),
              (-76.5, 44.2), (-79.0, 43.3), (-79.2, 42.5), (-82.5, 41.7), (-83.5, 42.0), (-82.5, 43.0),
              (-82.4, 45.3), (-84.6, 46.5), (-88.0, 48.0), (-89.6, 48.0), (-95.2, 49.0), (-123.0, 49.0)]
        pts = [(150 + (lo + 124.7) * 13.86, 930 - (la - 37.0) * 17.8) for lo, la in ll]
        p.moveTo(*pts[0])
        for q in pts[1:]:
            p.lineTo(*q)
        p.close()
        fill(c, p, (70, 110, 200), 0.18 * a2)
        stroke(c, p, WHITE, 4, a2, 0.4)
    if t >= T_US:
        a3 = seg(t, T_US, T_US + 0.4)
        stroke(c, line((150, 1180), (950, 1180)), MARS, 6, a3, 0.4)
        c.drawCircle(150, 1180, 9, skia.Paint(AntiAlias=True, Color=col(MARS, a3)))
        c.drawCircle(950, 1180, 9, skia.Paint(AntiAlias=True, Color=col(MARS, a3)))
        text(c, "COAST TO COAST", W / 2, 1260, 42, MARS, a3, wt_="Black")
    cap(c, "AS WIDE AS THE WHOLE USA", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_depth(c, t):
    stage(c, t, ground=False)
    # depth comparison: two downward bars
    top = 740
    g = seg(t, S[3] + 0.2, T_DEEP + 0.3)
    rrect(c, 360, top + (560 * g) / 2, 150, max(4, 560 * g), 0, MARS, 0.85, True, 0, 0)
    text(c, "7 km", 360, top - 50, 40, MARS, seg(t, S[3] + 0.2, S[3] + 0.6), wt_="Black")
    text(c, "VALLES MARINERIS", 360, 1360, 26, MARS, seg(t, S[3] + 0.2, S[3] + 0.6), wt_="ExtraBold")
    g2 = seg(t, T_DEEP, T_DEEP + 0.4)
    rrect(c, 720, top + (144 * g2) / 2, 150, max(4, 144 * g2), 0, GC, 0.85, True, 0, 0)
    text(c, "1.8 km", 720, top - 50, 34, GC, g2, wt_="Black")
    text(c, "GRAND CANYON", 720, 1360, 26, GC, g2, wt_="ExtraBold")
    if t >= T_FOUR:
        text(c, "4× DEEPER", W / 2, 620, 44, WHITE, seg(t, T_FOUR, T_FOUR + 0.4), wt_="Black")
    cap(c, "AND 4× DEEPER TOO", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    mars(c, W / 2, 960, 230, t, 1.0, gash=True)
    if t >= T_VANISH:
        a2 = seg(t, T_VANISH, T_VANISH + 0.4)
        # a tiny GC notch inside the gash
        c.drawCircle(W / 2 + 40, 955, 6, skia.Paint(AntiAlias=True, Color=col(GC, a2)))
        text(c, "GRAND CANYON", W / 2 + 230, 900, 24, GC, a2, wt_="ExtraBold")
        stroke(c, line((W / 2 + 120, 915), (W / 2 + 50, 952)), GC, 2, a2, 0.3)
    if t >= T_BIG:
        text(c, "BIGGEST IN THE SOLAR SYSTEM", W / 2, 1360, 36, MARS, seg(t, T_BIG, T_BIG + 0.4), wt_="Black")
    cap(c, "OUR CANYON VANISHES INSIDE IT", t, S[4], S[6] - 0.02, 300, 54, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_long), (S[2] - 0.04, sc_us), (S[3] - 0.04, sc_depth),
          (S[4] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_SCRATCH, "ding"), (S[1] - 0.04, "cut"), (T_LONG, "land"), (S[2] - 0.04, "cut"),
         (T_US, "whoosh"), (S[3] - 0.04, "cut"), (T_DEEP, "land"), (S[4] - 0.04, "cut"), (T_BIG, "ding")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], END + 1, "G")],
    riser=(T_US - 0.3, T_US + 0.4), hush=(T_VANISH - 0.1, T_VANISH + 0.4),
    sheet=[0.0, T_SCRATCH + 0.4, S[1] + 0.3, T_LONG + 0.5, T_US + 0.4, S[3] + 0.3,
           T_FOUR + 0.4, T_VANISH + 0.4, T_BIG + 0.4])
