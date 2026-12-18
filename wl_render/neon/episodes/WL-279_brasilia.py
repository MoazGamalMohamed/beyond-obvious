# -*- coding: utf-8 -*-
"""WL-279 "How Do You Build a Capital From Nothing?" — Feb 26 2027, A slot. Neon kit episode.

Spine: Brazil built a new capital on empty land in <4 years -> 1956 bare cerrado ~1,000 km from Rio -> Costa's airplane-shaped Plano Piloto -> ~60,000 workers (candangos) -> inaugurated 21 Apr 1960; millions live there now -> a capital drawn on paper.
"""
SPEC = {
    "id": "WL-279", "slug": "brasilia",
    "title": "How Do You Build a Capital From Nothing?",
    "lines": [
        "Brazil built a whole new capital city on empty land in under four years.",
        "In 1956 the site was bare scrubland, about a thousand kilometres from the old capital, Rio.",
        "The plan was drawn in the shape of an airplane: government in the body, homes in the wings.",
        "Tens of thousands of workers poured in and built it almost day and night.",
        "In April 1960 it opened as the capital, and today millions of people live there.",
        "A city drawn on paper, then poured onto an empty plateau.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Brasilia built 1956-1960, inaugurated 21 April 1960 as Brazil's capital (UNESCO World Heritage, 1987)",
        "Site on the central plateau (cerrado), ~1,000 km from Rio de Janeiro",
        "Lucio Costa's Plano Piloto: Monumental Axis (government) crossed by curved residential wings, an airplane/bird shape; Oscar Niemeyer architect",
        "~60,000 workers (candangos); Federal District population ~2.8 million (IBGE)",
    ],
    "next_tease": "WHAT IF YOU STOOD ON A WHITE DWARF?",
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


T_YEARS = CW("years", S[0], S[0] + 3.4)
T_SCRUB = CW("scrubland", S[1], S[1] + 2.0)
T_PLANE = CW("airplane", S[2], S[2] + 1.8)
T_WORK = CW("workers", S[3], S[3] + 1.0)
T_APR = CW("april", S[4], S[4] + 0.3)
T_PAPER = CW("paper", S[5], S[5] + 1.0)

LAND = (150, 110, 70)
CITY = (255, 210, 120)


def shrubs(c, a=1.0, n=14):
    rs = np.random.RandomState(4)
    for i in range(n):
        x = 80 + rs.rand() * 920; y = 1150 + rs.rand() * 40
        fill(c, circle(x, y, 10 + rs.rand() * 8), (90, 140, 80), 0.8 * a)


def plan(c, cx, cy, s, a=1.0, k=1.0, color=CITY):
    # Plano Piloto: straight Monumental Axis (body) crossed by the curved residential wings
    stroke(c, line((cx - s * 1.0, cy + s * 0.05), (cx + s * 1.1, cy - s * 0.05)), color, 10, a, 0.6, trim=(0, k))
    p = skia.Path(); p.moveTo(cx - s * 0.15, cy - s * 1.0)
    p.quadTo(cx + s * 0.45, cy, cx - s * 0.15, cy + s * 1.0)
    stroke(c, p, color, 14, a, 0.6, trim=(0, k))
    # triangle "cockpit": Three Powers Square at the east end
    tri = poly((cx + s * 1.1, cy - s * 0.05), (cx + s * 0.95, cy - s * 0.16), (cx + s * 0.95, cy + s * 0.07))
    fill(c, tri, color, a * k)


def towers(c, x, y, s, a=1.0, h=1.0):
    for dx in (-0.12, 0.12):
        r = skia.Rect.MakeLTRB(x + dx * s - s * 0.07, y - s * 1.2 * h, x + dx * s + s * 0.07, y)
        p = skia.Path(); p.addRect(r); fill(c, p, CITY, 0.35 * a); stroke(c, p, CITY, 3, a, 0.4)
    # dome and bowl of the Congress
    d = skia.Path(); d.addArc(skia.Rect.MakeLTRB(x - s * 0.75, y - s * 0.25, x - s * 0.35, y + s * 0.15), 180, 180)
    stroke(c, d, CITY, 5, a, 0.4)
    b = skia.Path(); b.addArc(skia.Rect.MakeLTRB(x + s * 0.35, y - s * 0.3, x + s * 0.8, y + s * 0.1), 0, 180)
    stroke(c, b, CITY, 5, a, 0.4)
    stroke(c, line((x - s * 0.9, y), (x + s * 0.95, y)), CITY, 4, a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.4, T_YEARS + 0.4)
    yr = 1956 + int(round(4 * k))
    text(c, str(yr), W / 2, 760, 150, GOLD, seg(t, 0.1, 0.4), wt_="Black")
    stroke(c, line((80, 1250), (1000, 1250)), LAND, 5, 1.0, 0.3)
    towers(c, W / 2, 1250, 300, seg(t, 0.3, 0.8), eout(k))
    if t >= T_YEARS:
        text(c, "UNDER 4 YEARS", W / 2, 1400, 60, WHITE, seg(t, T_YEARS, T_YEARS + 0.3), wt_="Black")
    cap(c, "A CAPITAL FROM SCRATCH", t, 0.1, S[1] - 0.08, 300, 58, WHITE)


def sc_scrub(c, t):
    stage(c, t, ground=False)
    stroke(c, line((60, 1180), (1020, 1180)), LAND, 6, 1.0, 0.3)
    shrubs(c, seg(t, S[1] + 0.1, S[1] + 0.5))
    text(c, "1956: EMPTY PLATEAU", W / 2, 700, 50, WHITE, seg(t, S[1] + 0.1, S[1] + 0.4), wt_="Black")
    if t >= T_SCRUB:
        dim_arrow(c, 160, 920, 900, "~1,000 km FROM RIO", CYAN, seg(t, T_SCRUB + 0.4, T_SCRUB + 1.2), px=44)
    cap(c, "NOTHING BUT SCRUB", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_plane(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[2] + 0.1, T_PLANE + 0.3)
    plan(c, 500, 980, 380, 1.0, k)
    if t >= T_PLANE:
        a = seg(t, T_PLANE + 0.4, T_PLANE + 0.8)
        text(c, "GOVERNMENT", 800, 870, 36, GOLD, a, wt_="Black")
        text(c, "HOMES", 560, 620, 40, CYAN, a, wt_="Black")
        text(c, "HOMES", 560, 1340, 40, CYAN, a, wt_="Black")
    cap(c, "SHAPED LIKE AN AIRPLANE", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_work(c, t):
    stage(c, t, ground=False)
    stroke(c, line((60, 1300), (1020, 1300)), LAND, 6, 1.0, 0.3)
    rs = np.random.RandomState(8)
    for i in range(9):
        x = 140 + i * 100
        h = (180 + rs.rand() * 320) * eout(seg(t, S[3] + 0.1 + i * 0.12, S[3] + 1.6 + i * 0.12))
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x - 35, 1300 - h, x + 35, 1300))
        fill(c, p, CITY, 0.25); stroke(c, p, CITY, 3, 1.0, 0.3)
    for i in range(22):
        x = 100 + i * 41 + 6 * math.sin(t * 4 + i)
        c.drawCircle(x, 1330, 7, skia.Paint(AntiAlias=True, Color=col(WHITE, seg(t, T_WORK - 0.2, T_WORK + 0.2))))
    if t >= T_WORK:
        text(c, "~60,000 WORKERS", W / 2, 1450, 56, GOLD, seg(t, T_WORK, T_WORK + 0.3), wt_="Black")
    cap(c, "BUILT DAY AND NIGHT", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_open(c, t):
    stage(c, t, ground=False)
    towers(c, W / 2, 1200, 360, seg(t, S[4], S[4] + 0.4), 1.0)
    if t >= T_APR:
        text(c, "21 APRIL 1960", W / 2, 640, 70, GOLD, seg(t, T_APR, T_APR + 0.3), wt_="Black")
        text(c, "BRASÍLIA, CAPITAL OF BRAZIL", W / 2, 730, 40, WHITE, seg(t, T_APR + 0.2, T_APR + 0.5), wt_="Black")
        text(c, "≈ 2.8 MILLION PEOPLE TODAY", W / 2, 1380, 44, CYAN, seg(t, T_APR + 1.4, T_APR + 1.8), wt_="Black")
    cap(c, "OPEN FOR BUSINESS", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_paper(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[5], S[5] + 0.3)
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(150, 640, 930, 1320), 16, 16)
    fill(c, p, (235, 235, 245), 0.12 * a); stroke(c, p, WHITE, 4, a, 0.3)
    glow = seg(t, T_PAPER, T_PAPER + 0.8)
    plan(c, 520, 980, 280, a, 1.0, tuple(int(DIM[i] * (1 - glow) + CITY[i] * glow) for i in range(3)))
    cap(c, "FROM PAPER TO CITY", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_scrub), (S[2] - 0.04, sc_plane), (S[3] - 0.04, sc_work),
          (S[4] - 0.04, sc_open), (S[5] - 0.04, sc_paper)]


def cues():
    c = [(0.02, "open"), (T_YEARS, "ding"), (S[1] - 0.04, "cut"), (T_SCRUB, "whoosh"), (S[2] - 0.04, "cut"),
         (T_PLANE, "ding"), (S[3] - 0.04, "cut"), (T_WORK, "land"), (S[4] - 0.04, "cut"), (T_APR, "ding"),
         (S[5] - 0.04, "cut"), (T_PAPER, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "C"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "F")],
    riser=(T_APR - 0.6, T_APR), hush=(T_PAPER - 0.1, T_PAPER + 0.5),
    sheet=[0.8, T_YEARS + 0.5, T_SCRUB + 1.3, T_PLANE + 0.9, T_WORK + 0.8, T_APR + 1.9, T_PAPER + 0.9])
