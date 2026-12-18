# -*- coding: utf-8 -*-
"""WL-337 "Why Is There a Garbage Patch You Can't Even See?" — Mar 27 2027, A slot. Neon kit episode.

Spine: hook (the Great Pacific Garbage Patch isn't an island; you could sail through it) -> ~1.6 million km2,
over twice Texas -> most pieces are microplastics, < 5 mm -> ~1.8 trillion pieces -> held by the North Pacific
gyre -> value: less trash island, more pepper stirred into soup. Lebreton et al., Sci. Rep. (2018); NOAA.
"""
SPEC = {'id': 'WL-337', 'slug': 'garbage-patch', 'title': "Why Is There a Garbage Patch You Can't Even See?", 'lines': ["The Great Pacific Garbage Patch isn't an island. You could sail right through it.", 'It spreads over one point six million square kilometres, more than twice the size of Texas.', 'But most of its pieces are microplastics, specks smaller than five millimetres.', 'Scientists estimate about one point eight trillion of them, trapped in the water.', 'A giant loop of currents called a gyre holds them, like a slow whirlpool.', "It's less like a trash island, and more like pepper stirred into soup.", 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['Lebreton et al., Sci. Rep. 8, 4666 (2018): GPGP ~1.6 million km2, ~1.8 trillion pieces, ~79,000 t; microplastics ~94% of pieces', 'NOAA Marine Debris Program: not a solid island; mostly small particles, often likened to pepper flakes in soup', 'Held by the North Pacific Subtropical Gyre; Texas ~0.7 million km2'], 'next_tease': 'WHAT IF YOU SHRANK TO THE SIZE OF A VIRUS?'}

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


T_ISLAND = CW("island", S[0], S[0] + 2.2)
T_SAIL = CW("sail", S[0], S[0] + 3.2)
T_MILL = CW("million", S[1], S[1] + 1.6)
T_TEXAS = CW("texas", S[1], S[1] + 3.6)
T_MICRO = CW("microplastics", S[2], S[2] + 1.6)
T_FIVE = CW("smaller", S[2], S[2] + 2.8)
T_TRIL = CW("trillion", S[3], S[3] + 1.6)
T_GYRE = CW("gyre", S[4], S[4] + 2.0)
T_PEPPER = CW("pepper", S[5], S[5] + 2.4)

SEA = (40, 110, 200); PLAS = (255, 120, 180); WY = 1080


def water(c, t, a=1.0):
    p = skia.Path(); p.moveTo(-20, WY)
    for xx in range(0, int(W) + 40, 20):
        p.lineTo(xx, WY + 10 * math.sin(xx * 0.02 + t * 2))
    p.lineTo(W + 20, 1700); p.lineTo(-20, 1700); p.close()
    fill(c, p, SEA, 0.28 * a); stroke(c, p, (120, 190, 255), 4, a, 0.5)


def specks(c, t, n, x0, x1, y0, y1, a=1.0, seed=2, r=4):
    rs = np.random.RandomState(seed)
    for i in range(n):
        x = rs.uniform(x0, x1) + 6 * math.sin(t * 1.3 + i); y = rs.uniform(y0, y1) + 4 * math.cos(t + i)
        c.drawCircle(x, y, r * rs.uniform(0.5, 1.2), skia.Paint(AntiAlias=True, Color=col(PLAS if i % 4 else WHITE, a * 0.85)))


def boat(c, x, y, s, a=1.0):
    hull = poly((x - 110 * s, y - 20 * s), (x + 120 * s, y - 20 * s), (x + 80 * s, y + 20 * s), (x - 80 * s, y + 20 * s))
    fill(c, hull, WHITE, 0.2 * a); stroke(c, hull, WHITE, 4, a, 0.5)
    stroke(c, line((x, y - 20 * s), (x, y - 200 * s)), WHITE, 4, a, 0.3)
    sail = poly((x + 6 * s, y - 195 * s), (x + 6 * s, y - 35 * s), (x + 110 * s, y - 35 * s))
    fill(c, sail, CYAN, 0.25 * a); stroke(c, sail, CYAN, 4, a, 0.7)
    sail2 = poly((x - 6 * s, y - 170 * s), (x - 6 * s, y - 35 * s), (x - 80 * s, y - 35 * s))
    fill(c, sail2, CYAN, 0.15 * a); stroke(c, sail2, CYAN, 3, a, 0.5)


def sc_hook(c, t):
    stage(c, t, ground=False)
    water(c, t)
    specks(c, t, 90, 20, W - 20, WY + 30, 1650, 1.0)
    boat(c, 200 + 120 * t / max(1, S[1]), WY + 6, 1.1)
    text(c, "TRASH ISLAND?", W / 2, 680, 66, WHITE, 1.0, wt_="Black")
    if t >= T_ISLAND:
        stroke(c, line((W / 2 - 250, 680), (W / 2 + 250, 680)), RED, 9, seg(t, T_ISLAND, T_ISLAND + 0.3), 0.8)
    if t >= T_SAIL:
        text(c, "YOU'D SAIL RIGHT THROUGH", W / 2, 790, 46, CYAN, seg(t, T_SAIL, T_SAIL + 0.4), wt_="Black")
    cap(c, "THE INVISIBLE GARBAGE PATCH", t, 0.0, S[1] - 0.08, 300, 58, WHITE)


def sc_area(c, t):
    stage(c, t, ground=False)
    # squares to scale: patch 1.6e6 km2 (side 1265 km) vs Texas 0.70e6 km2 (side 836 km); 1 km = 0.33 px
    ka = eout(seg(t, T_MILL - 0.2, T_MILL + 0.4)); kb = eout(seg(t, T_TEXAS - 0.2, T_TEXAS + 0.4))
    s1, s2 = 1265 * 0.33 * ka, 836 * 0.33 * kb
    y = 1300
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(320 - s1 / 2, y - s1, 320 + s1 / 2, y)); fill(c, p, PLAS, 0.18); stroke(c, p, PLAS, 5, ka, 0.8)
    q = skia.Path(); q.addRect(skia.Rect.MakeLTRB(800 - s2 / 2, y - s2, 800 + s2 / 2, y)); fill(c, q, GOLD, 0.15); stroke(c, q, GOLD, 5, kb, 0.8)
    text(c, "THE PATCH", 320, y + 50, 40, PLAS, ka, wt_="Black")
    text(c, "1.6\u00d710\u2076 km\u00b2", 320, y + 105, 36, WHITE, ka, wt_="ExtraBold")
    text(c, "TEXAS", 800, y + 50, 40, GOLD, kb, wt_="Black")
    text(c, "0.7\u00d710\u2076 km\u00b2", 800, y + 105, 36, WHITE, kb, wt_="ExtraBold")
    if t >= T_TEXAS:
        text(c, "MORE THAN 2\u00d7 TEXAS", W / 2, 700, 62, GOLD, seg(t, T_TEXAS, T_TEXAS + 0.4), wt_="Black")
    cap(c, "1.6 MILLION km\u00b2", t, S[1], S[2] - 0.08, 300, 66, PLAS)


def sc_micro(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 1000, 330
    c.save(); pth = skia.Path(); pth.addCircle(cx, cy, R); c.clipPath(pth, doAntiAlias=True)
    c.drawRect(skia.Rect.MakeLTRB(cx - R, cy - R, cx + R, cy + R), skia.Paint(Color=col(SEA, 0.35)))
    specks(c, t, 40, cx - R, cx + R, cy - R, cy + R, 1.0, 7, 14)
    c.restore()
    stroke(c, circle(cx, cy, R), WHITE, 10, 1.0, 0.6)
    stroke(c, line((cx + R * 0.72, cy + R * 0.72), (cx + R * 1.15, cy + R * 1.15)), WHITE, 22, 1.0, 0.4)
    if t >= T_MICRO:
        text(c, "MICROPLASTICS", W / 2, 600, 66, PLAS, seg(t, T_MICRO, T_MICRO + 0.4), wt_="Black")
    if t >= T_FIVE:
        dim_arrow(c, W / 2 - 80, W / 2 + 80, 1450, "< 5 mm EACH", WHITE, seg(t, T_FIVE, T_FIVE + 0.4), px=48)
    cap(c, "MOSTLY TINY SPECKS", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_count(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[3], T_TRIL + 0.6)
    n = int(20 + 700 * k * k)
    rs = np.random.RandomState(9)
    for i in range(n):
        x, y = rs.uniform(80, W - 80), rs.uniform(640, 1460)
        c.drawCircle(x, y, 3.2, skia.Paint(AntiAlias=True, Color=col(PLAS if i % 3 else WHITE, 0.85)))
    if t >= T_TRIL:
        g = seg(t, T_TRIL, T_TRIL + 0.4)
        c.drawRect(skia.Rect.MakeLTRB(120, 1520, W - 120, 1660), skia.Paint(Color=col(BG1, 0.8 * g)))
        text(c, "~1.8\u00d710\u00b9\u00b2 PIECES", W / 2, 1590, 66, PLAS, g, wt_="Black")
    cap(c, "1.8 TRILLION PIECES", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_gyre(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1020
    for i, r in enumerate((150, 260, 370)):
        ph = t * (0.8 - 0.15 * i)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeXYWH(cx - r, cy - r * 0.8, 2 * r, 1.6 * r), math.degrees(ph), 290)
        stroke(c, arc, CYAN, 5, 0.9, 0.7)
        an = ph + math.radians(290)
        hx, hy = cx + r * math.cos(an), cy + 0.8 * r * math.sin(an)
        tx, ty = -math.sin(an), 0.8 * math.cos(an); nn = math.hypot(tx, ty); tx, ty = tx / nn, ty / nn
        stroke(c, poly((hx - tx * 26 - ty * 16, hy - ty * 26 + tx * 16), (hx, hy), (hx - tx * 26 + ty * 16, hy - ty * 26 - tx * 16), close=False), CYAN, 5, 0.9, 0.7)
    rs = np.random.RandomState(4)
    for i in range(70):
        r0 = rs.uniform(40, 400); a0 = rs.uniform(0, 2 * math.pi)
        an = a0 + t * (1.6 - r0 / 400)
        c.drawCircle(cx + r0 * math.cos(an), cy + 0.8 * r0 * math.sin(an), 4, skia.Paint(AntiAlias=True, Color=col(PLAS, 0.85)))
    if t >= T_GYRE:
        text(c, "NORTH PACIFIC GYRE", W / 2, 1480, 56, CYAN, seg(t, T_GYRE, T_GYRE + 0.4), wt_="Black")
    cap(c, "A SLOW WHIRLPOOL", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1050
    bowl = skia.Path(); bowl.moveTo(cx - 340, cy); bowl.cubicTo(cx - 330, cy + 300, cx + 330, cy + 300, cx + 340, cy)
    fill(c, bowl, WHITE, 0.10); stroke(c, bowl, WHITE, 5, 1.0, 0.5)
    rim = skia.Path(); rim.addOval(skia.Rect.MakeXYWH(cx - 340, cy - 70, 680, 140))
    fill(c, rim, (230, 160, 70), 0.35); stroke(c, rim, WHITE, 5, 1.0, 0.5)
    rs = np.random.RandomState(12)
    for i in range(60):
        an = rs.uniform(0, 2 * math.pi); rr = math.sqrt(rs.uniform(0, 1))
        x, y = cx + 300 * rr * math.cos(an + t * 0.4), cy + 55 * rr * math.sin(an + t * 0.4)
        c.drawCircle(x, y, 3.5, skia.Paint(AntiAlias=True, Color=col((30, 30, 30), 0.9)))
    stroke(c, line((cx + 220, cy - 10), (cx + 380, cy - 230)), (200, 200, 210), 10, 1.0, 0.3)
    if t >= T_PEPPER:
        text(c, "PEPPER IN SOUP,", W / 2, 640, 62, WHITE, seg(t, T_PEPPER, T_PEPPER + 0.4), wt_="Black")
        text(c, "NOT AN ISLAND", W / 2, 720, 62, PLAS, seg(t, T_PEPPER + 0.2, T_PEPPER + 0.6), wt_="Black")
    cap(c, "NOT A TRASH ISLAND", t, S[5], S[6] - 0.02, 300, 66, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_area), (S[2] - 0.04, sc_micro), (S[3] - 0.04, sc_count),
          (S[4] - 0.04, sc_gyre), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_ISLAND, "no"), (S[1] - 0.04, "cut"), (T_TEXAS, "ding"), (S[2] - 0.04, "cut"),
         (T_MICRO, "pick"), (S[3] - 0.04, "cut"), (T_TRIL, "land"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_PEPPER, "ding2")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Em"), (S[5], END + 1, "C")],
    riser=(S[3], T_TRIL), hush=(T_ISLAND - 0.05, T_ISLAND + 0.4),
    sheet=[0.05, T_SAIL + 0.6, T_TEXAS + 0.6, T_MICRO + 0.5, T_FIVE + 0.6, T_TRIL + 0.6, T_GYRE + 0.6, T_PEPPER + 0.7])
