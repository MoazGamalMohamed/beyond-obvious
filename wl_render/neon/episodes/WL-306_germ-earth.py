# -*- coding: utf-8 -*-
"""WL-306 "How One Germ Could Outweigh the Earth in Two Days" -- Mar 11 2027, B slot. SEQUEL <- WL-102 (paper to the Moon).

Spine: hook (one germ could outweigh the Earth in under two days) -> fact (E. coli splits ~every 20 min) -> link
(same doubling that folds paper to the Moon) -> day one (72 doublings ~ 2^72 x 1 pg ~ 5,000 tonnes) -> day two
(~61 more doublings -> heavier than Earth, 6x10^24 kg) -> value (food and space run out first: exponential growth
always hits a limit). Math: E. coli ~1 pg = 10^-15 kg; 2^n x 10^-15 >= 6x10^24 -> n ~ 133 -> 133 x 20 min ~ 44 h.
"""
SPEC = {
    "id": "WL-306", "slug": "germ-earth",
    "title": "How One Germ Could Outweigh the Earth in Two Days",
    "lines": [
        "One germ, left alone, could outweigh the whole Earth in under two days.",
        "A single E. coli cell splits in two about every twenty minutes.",
        "It's the same doubling that folds paper to the Moon.",
        "After one day, that's seventy-two doublings, and about five thousand tonnes of bacteria.",
        "Sixty more doublings, and the pile is heavier than the planet.",
        "It never happens, because food and space run out long before. Exponential growth always hits a wall.",
        "Follow for a new what if, every day.",
    ],
    "say": {1: "A single E coli cell splits in two about every twenty minutes."},
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "E. coli divides about every 20 minutes in ideal conditions; one cell ~1 picogram (10^-15 kg)",
        "2^72 x 10^-15 kg ~ 4.7x10^6 kg (~5,000 t) after 24 h; 2^133 x 10^-15 kg ~ 10^25 kg > Earth's 6x10^24 kg after ~44 h",
        "Growth stalls when nutrients and space run out (logistic growth)",
    ],
    "next_tease": "WHY DOES RAIN HAVE A SMELL?",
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
T_OUT = CW("outweigh", S[0], S[0] + 1.4)
T_EARTH = CW("earth", S[0], S[0] + 2.4)
T_SPLIT = CW("splits", S[1], S[1] + 1.6)
T_DOUBLE = CW("doubling", S[2], S[2] + 1.0)
T_MOON = CW("moon", S[2], S[2] + 2.2)
T_DAY = CW("day", S[3], S[3] + 0.6)
T_TONS = CW("tons", S[3], S[3] + 3.4)
T_HEAVY = CW("heavier", S[4], S[4] + 1.8)
T_FOOD = CW("food", S[5], S[5] + 1.4)
T_WALL = CW("wall", S[5], S[5] + 4.6)

GERM = (140, 240, 170)
EARTHB = (70, 120, 200)


def germ(c, x, y, s, t, a=1.0, ang=0.0, split=0.0):
    """rod-shaped bacterium (E. coli) with wavy flagella; `split` pinches it into two"""
    if a <= 0: return
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for i, (fx, fy) in enumerate(((-70, -10), (-70, 12), (-60, 24))):
        p = skia.Path(); p.moveTo(fx, fy)
        for k in range(1, 9):
            p.lineTo(fx - k * 14, fy + 7 * math.sin(k * 1.4 + t * 9 + i))
        stroke(c, p, GERM, 3, 0.7 * a, 0.3)
    gap = 14 * split
    for side in ((-1,) if split <= 0 else (-1, 1)):
        if split <= 0:
            r = skia.Rect.MakeLTRB(-72, -26, 72, 26)
        else:
            r = skia.Rect.MakeLTRB(-72 - gap if side < 0 else gap * 0.5 + 2, -26, -gap * 0.5 - 2 if side < 0 else 72 + gap, 26)
        p = skia.Path(); p.addRoundRect(r, 26, 26)
        fill(c, p, (40, 110, 70), 0.9 * a); stroke(c, p, GERM, 4, a, 0.8)
        c.drawOval(skia.Rect.MakeLTRB(r.left() + 18, -8, r.right() - 18, 8), skia.Paint(AntiAlias=True, Color=col(GERM, 0.35 * a)))
    c.restore()


_LAND = [[(-0.55, -0.35), (-0.2, -0.55), (0.05, -0.3), (-0.1, 0.05), (-0.35, 0.25), (-0.6, 0.0)],
         [(0.2, -0.1), (0.5, -0.25), (0.65, 0.1), (0.45, 0.45), (0.2, 0.35)],
         [(-0.25, 0.5), (0.0, 0.45), (0.05, 0.7), (-0.2, 0.75)]]


def earth(c, x, y, r, t, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(EARTHB, a)))
    c.save(); cp = skia.Path(); cp.addCircle(x, y, r); c.clipPath(cp, doAntiAlias=True)
    for land in _LAND:
        p = skia.Path(); p.moveTo(x + land[0][0] * r, y + land[0][1] * r)
        n = len(land)
        for i in range(n):
            (x0, y0), (x1, y1) = land[i], land[(i + 1) % n]
            p.quadTo(x + (x0 + x1) / 2 * r * 1.12, y + (y0 + y1) / 2 * r * 1.12, x + x1 * r, y + y1 * r)
        fill(c, p, (90, 190, 130), 0.92 * a)
    c.restore()
    stroke(c, circle(x, y, r), (120, 170, 240), 4, a, 0.5)


def scale(c, cx, cy, tilt, left, right, t, a=1.0):
    """a balance; tilt > 0 drops the LEFT pan"""
    ang = -0.22 * tilt
    lx, ly = cx - 300 * math.cos(ang), cy + 300 * math.sin(-ang) * -1
    rx, ry = cx + 300 * math.cos(ang), cy - 300 * math.sin(-ang) * -1
    ly = cy + 300 * math.sin(0.22 * tilt); ry = cy - 300 * math.sin(0.22 * tilt)
    stroke(c, poly((cx - 90, cy + 430), (cx, cy + 10), (cx + 90, cy + 430)), DIM, 6, a, 0.5)
    stroke(c, line((lx, ly), (rx, ry)), WHITE, 7, a, 0.8)
    c.drawCircle(cx, cy, 14, skia.Paint(AntiAlias=True, Color=col(GOLD, a)))
    for px, py, fn in ((lx, ly, left), (rx, ry, right)):
        stroke(c, line((px, py), (px - 90, py + 140)), DIM, 3, a, 0.3)
        stroke(c, line((px, py), (px + 90, py + 140)), DIM, 3, a, 0.3)
        stroke(c, line((px - 120, py + 140), (px + 120, py + 140)), WHITE, 6, a, 0.7)
        fn(c, px, py + 140)


def mound(c, x, y, w, h, t, a=1.0):
    p = skia.Path(); p.moveTo(x - w / 2, y); p.cubicTo(x - w / 3, y - h * 1.2, x + w / 3, y - h * 1.2, x + w / 2, y); p.close()
    fill(c, p, (40, 110, 70), 0.9 * a); stroke(c, p, GERM, 4, a, 0.8)
    rs = np.random.RandomState(6)
    for i in range(60):
        u, v = rs.uniform(-0.45, 0.45), rs.uniform(0.05, 0.85)
        if v * h < h * (1 - (2 * u) ** 2) * 0.9:
            c.drawOval(skia.Rect.MakeLTRB(x + u * w - 9, y - v * h - 4, x + u * w + 9, y - v * h + 4),
                       skia.Paint(AntiAlias=True, Color=col(GERM, 0.7 * a)))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    tip = smooth(seg(t, T_EARTH, T_EARTH + 0.8))
    with cam(c, 1.0, W / 2, 960, punch(t, T_EARTH + 0.5, 12, 0.35), t):
        scale(c, W / 2, 760, -1 + 2 * tip,
              lambda c_, x, y: (germ(c_, x, y - 40, 0.7, t) if tip < 0.5 else mound(c_, x, y - 4, 220, 170, t)),
              lambda c_, x, y: earth(c_, x, y - 110, 105, t), t)
        if t >= T_EARTH + 0.6:
            text(c, "IN UNDER 2 DAYS", W / 2, 1420, 62, GERM, seg(t, T_EARTH + 0.6, T_EARTH + 1.0), wt_="Black")
    cap(c, "ONE GERM vs THE EARTH", t, 0.1, S[1] - 0.08, 300, 88, WHITE)


def sc_split(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_SPLIT, S[2] - 0.1)
    gen = int(k * 4)                       # 0..3 -> 1, 2, 4, 8 cells
    frac = (k * 4) % 1.0
    n = 2 ** gen
    with cam(c, 1.0, W / 2, 960, punch(t, T_SPLIT, 10, 0.3), t):
        cols = 1 if n == 1 else 2
        for i in range(n):
            r, q = divmod(i, cols)
            x = W / 2 + (q - (cols - 1) / 2) * 330; y = 960 + (r - ((n // cols) - 1) / 2) * 140
            germ(c, x, y, 1.3 if n == 1 else 1.0, t, 1.0, split=smooth(seg(frac, 0.55, 1.0)) if gen < 3 else 0.0)
        text(c, "%d  CELL%s" % (n, "" if n == 1 else "S"), W / 2, 1500, 64, GERM, 1.0, wt_="Black")
        text(c, "ONE SPLIT ≈ EVERY 20 MIN", W / 2, 1590, 40, DIM, seg(t, T_SPLIT, T_SPLIT + 0.4), wt_="ExtraBold")
    cap(c, "E. COLI SPLITS IN TWO", t, S[1], S[2] - 0.08, 300, 84, WHITE)


def sc_paper(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_MOON, 10, 0.3), t):
        # doubling bars climbing toward a small Moon
        base = 1500
        for i in range(8):
            h = 6 * 2 ** i
            k = seg(t, S[2] + 0.15 * i, S[2] + 0.15 * i + 0.3)
            r = skia.Rect.MakeLTRB(160 + i * 95, base - h * eout(k), 225 + i * 95, base)
            p = skia.Path(); p.addRect(r)
            fill(c, p, WHITE, 0.25 * k); stroke(c, p, WHITE, 3, k, 0.6)
        c.drawCircle(900, 560, 70, skia.Paint(AntiAlias=True, Color=col((210, 214, 225), seg(t, T_MOON, T_MOON + 0.3))))
        stroke(c, line((880, 860), (880, 660)), GOLD, 4, seg(t, T_MOON, T_MOON + 0.3), 0.6, dash=[14, 12])
        text(c, "×2  ×2  ×2 ...", W / 2, 1600, 56, GOLD, seg(t, T_DOUBLE, T_DOUBLE + 0.3), wt_="Black")
    cap(c, "SAME DOUBLING AS PAPER → MOON", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_day1(c, t):
    stage(c, t, ground=False)
    k = smooth(seg(t, T_DAY, T_TONS + 0.4))
    with cam(c, 1.0, W / 2, 960, punch(t, T_TONS, 12, 0.35), t):
        mound(c, W / 2, 1230, 160 + 560 * k, 60 + 360 * k, t)
        text(c, "DAY 1", W / 2, 640, 72, GOLD, seg(t, T_DAY, T_DAY + 0.3), wt_="Black")
        text(c, "2⁷² CELLS ≈ 4.7×10²¹", W / 2, 1370, 56, GERM, seg(t, T_DAY + 0.3, T_DAY + 0.7), wt_="Black")
        text(c, "≈ 5,000 TONNES", W / 2, 1470, 66, WHITE, seg(t, T_TONS, T_TONS + 0.3), wt_="Black")
    cap(c, "72 DOUBLINGS IN 24 HOURS", t, S[3], S[4] - 0.08, 300, 76, WHITE)


def sc_day2(c, t):
    stage(c, t, ground=False)
    tip = smooth(seg(t, T_HEAVY, T_HEAVY + 0.8))
    with cam(c, 1.0, W / 2, 960, punch(t, T_HEAVY + 0.6, 14, 0.4), t):
        scale(c, W / 2, 760, tip, lambda c_, x, y: mound(c_, x, y - 4, 230, 180, t),
              lambda c_, x, y: earth(c_, x, y - 110, 105, t), t)
        text(c, "DAY 2", W / 2, 560, 72, GOLD, seg(t, S[4], S[4] + 0.3), wt_="Black")
        if t >= T_HEAVY:
            text(c, "2¹³³ CELLS > 6×10²⁴ kg", W / 2, 1420, 58, GERM, seg(t, T_HEAVY, T_HEAVY + 0.4), wt_="Black")
    cap(c, "HEAVIER THAN THE PLANET", t, S[4], S[5] - 0.08, 300, 80, WHITE)


def sc_wall(c, t):
    stage(c, t, ground=False)
    x0, y0, x1, y1 = 170, 1450, 910, 720
    with cam(c, 1.0, W / 2, 960, punch(t, T_WALL, 12, 0.35), t):
        stroke(c, line((x0, y0), (x1, y0)), DIM, 4, 1.0, 0.4)
        stroke(c, line((x0, y0), (x0, y1 - 40)), DIM, 4, 1.0, 0.4)
        k = seg(t, S[5], S[5] + 1.0)
        ex = skia.Path(); ex.moveTo(x0, y0)
        for i in range(1, 41):
            u = i / 40; ex.lineTo(lerp(x0, x1, u), y0 - (y0 - y1 + 300) * (math.exp(5 * u) - 1) / (math.exp(5) - 1))
        stroke(c, ex, RED, 5, 0.6, 0.6, dash=[18, 12], trim=(0, k))
        text(c, "EXPONENTIAL", 620, 700, 40, RED, seg(t, S[5] + 0.6, S[5] + 1.0), wt_="Black")
        ka = seg(t, T_FOOD, T_FOOD + 1.2)
        lg = skia.Path(); lg.moveTo(x0, y0)
        for i in range(1, 41):
            u = i / 40; lg.lineTo(lerp(x0, x1, u), y0 - (y0 - 980) / (1 + math.exp(-10 * (u - 0.45))))
        stroke(c, lg, GERM, 7, ka, 0.9, trim=(0, ka))
        stroke(c, line((x0, 980), (x1, 980)), GOLD, 5, seg(t, T_FOOD, T_FOOD + 0.4), 0.8, dash=[20, 14])
        text(c, "FOOD + SPACE RUN OUT", W / 2 - 60, 925, 40, GOLD, seg(t, T_FOOD, T_FOOD + 0.4), wt_="Black")
        text(c, "LOGISTIC GROWTH", W / 2, 1560, 52, GERM, seg(t, T_WALL, T_WALL + 0.4), wt_="Black")
    cap(c, "GROWTH ALWAYS HITS A WALL", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 76, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_split), (S[2] - 0.04, sc_paper), (S[3] - 0.04, sc_day1),
          (S[4] - 0.04, sc_day2), (S[5] - 0.04, sc_wall)]


def cues():
    c = [(0.02, "open"), (T_EARTH + 0.5, "land"), (S[1] - 0.04, "cut"), (T_SPLIT, "pick"), (S[2] - 0.04, "cut"),
         (T_MOON, "ding"), (S[3] - 0.04, "cut"), (T_TONS, "ding"), (S[4] - 0.04, "cut"), (T_HEAVY + 0.6, "land"),
         (S[5] - 0.04, "cut"), (T_WALL, "no")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_HEAVY - 0.4, T_HEAVY + 0.6), hush=(T_FOOD - 0.1, T_FOOD + 0.3),
    sheet=[0.0, T_EARTH + 1.0, T_SPLIT + 0.6, S[2] - 0.3, T_MOON + 0.4, T_TONS + 0.4, T_HEAVY + 1.0,
           T_FOOD + 1.0, T_WALL + 0.4])
