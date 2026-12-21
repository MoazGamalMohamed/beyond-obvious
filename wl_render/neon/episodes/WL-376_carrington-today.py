# -*- coding: utf-8 -*-
"""WL-376 "What If the 1859 Solar Storm Hit Today?" -- Apr 15 2027, B slot (F). Neon kit episode.

Spine: hook (1859: telegraph wires sparked, and some lines kept working with their batteries unplugged) -> the
Carrington Event: the blast reached Earth in under 18 hours -> today: the storm drives currents into long power lines
and can overheat big transformers -> cost: one insurance-market study, up to $2.6 trillion for the US -> fear peak:
in 2012 a storm that strong left the Sun and missed Earth by about nine days -> calm payoff: satellites watch the Sun
nonstop; grid operators get warnings and can protect the grid.
New for this episode: a 'telegraph tape' that types the story, and a USA power-grid map whose lines flare node by node.
Slate facts kept: telegraph sparks + battery-free operation (Loomis 1860 reports); US cost $0.6-2.6 trillion
(Lloyd's 2013) -- said 'up to 2.6 trillion'. Brand rule: the insurer is not named on screen ('an insurance study').
"""
SPEC = {
    "id": "WL-376", "slug": "carrington-today",
    "title": "What If the 1859 Solar Storm Hit Today? ☀️",
    "lines": ["In 1859, a solar storm made telegraph wires spark, and some kept working with their batteries unplugged.",
              "That's the Carrington Event. Its blast reached Earth in under eighteen hours.",
              "Today, it would push huge currents into long power lines, and could overheat giant transformers.",
              "One study put the cost to the US at up to two point six trillion dollars.",
              "In 2012, a storm that strong did blast off the Sun. It missed Earth by about nine days.",
              "But now satellites watch the Sun nonstop, so power grids get warned in time to protect themselves.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.22,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Carrington Event Sept 1-2 1859: telegraph sparks and operation on auroral current alone, batteries disconnected (Loomis 1860, Am. J. Sci.; NASA)",
                "CME transit ~17.6 h (Carrington 1859; Cliver & Svalgaard 2004)",
                "Geomagnetically induced currents can overheat and damage high-voltage transformers (NOAA SWPC; 1989 Quebec storm)",
                "US cost estimate $0.6-2.6 trillion (Lloyd's & AER, 'Solar Storm Risk to the North American Electric Grid', 2013)",
                "July 23 2012 CME of Carrington class missed Earth's position by ~9 days (Baker et al. 2013, Space Weather; NASA 2014)",
                "Space-weather watch: SOHO/DSCOVR/GOES; NOAA SWPC issues watches 1-3 days ahead and warnings ~15-60 min ahead from L1"],
    "next_tease": "HOW CAN A JELLYFISH SEE WITH 24 EYES AND NO BRAIN?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SPARK = CW("spark", S[0], S[0] + 2.6)
T_UNPL = CW("unplugged", S[0], S[0] + 5.6)
T_CARR = CW("carrington", S[1], S[1] + 0.6)
T_REACH = CW("reached", S[1], S[1] + 3.0)
T_18 = CW("18", S[1], S[1] + 4.2)
T_CURR = CW("currents", S[2], S[2] + 1.8)
T_LINES = CW("lines", S[2], S[2] + 3.0)
T_TRANS = CW("transformers", S[2], S[2] + 5.0)
T_COST = CW("cost", S[3], S[3] + 1.6)
T_TRIL = CW("trillion", S[3], S[3] + 4.0)
T_2012 = CW("2012", S[4], S[4] + 0.4)
T_MISS = CW("missed", S[4], S[4] + 3.4)
T_NINE = CW("nine", S[4], S[4] + 4.4)
T_SAT = CW("satellites", S[5], S[5] + 0.8)
T_WARN = CW("warned", S[5], S[5] + 3.6)
T_PROT = CW("protect", S[5], S[5] + 5.0)

EL = (150, 200, 255)          # electric blue-white
SUNC = (255, 170, 60)
WIRE = (200, 170, 120)


def zig(c, x0, y0, x1, y1, t, a=1.0, color=EL, seed=1, w=5):
    rs = np.random.RandomState(seed + int(t * 20))
    p = skia.Path(); p.moveTo(x0, y0); n = 7
    for i in range(1, n):
        u = i / n
        p.lineTo(lerp(x0, x1, u) + rs.uniform(-18, 18), lerp(y0, y1, u) + rs.uniform(-18, 18))
    p.lineTo(x1, y1)
    stroke(c, p, color, w, a, 1.2)


def telegraph_key(c, x, y, s, t, a=1.0, spark=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    base = poly((-200, 0), (200, 0), (200, -40), (-200, -40))
    fill(c, base, WIRE, 0.25 * a); stroke(c, base, WIRE, 5 / s, a, 0.5)
    lever = poly((-170, -70), (150, -95), (150, -80), (-170, -55))
    fill(c, lever, (220, 220, 230), 0.7 * a); stroke(c, lever, WHITE, 4 / s, a, 0.5)
    stroke(c, line((-60, -40), (-60, -70)), WHITE, 6 / s, a, 0.4)
    fill(c, circle(160, -110, 30), (30, 30, 40), a); stroke(c, circle(160, -110, 30), WHITE, 4 / s, a, 0.5)
    stroke(c, line((120, -40), (120, -80)), WHITE, 6 / s, a, 0.4)
    c.restore()
    if spark > 0:
        for i in range(3):
            zig(c, x + 120 * s, y - 70 * s, x + (60 + 100 * i) * s, y - (200 + 60 * i) * s, t, spark, EL, seed=i)


def sc_hook(c, t):
    stage(c, t, ground=False)
    c.save()                                                   # slow push-in toward the sparking key
    z = 1.0 + 0.10 * smooth(seg(t, 0.3, S[1]))
    c.translate(W / 2, 1300); c.scale(z, z); c.translate(-W / 2, -1300)
    _hook_world(c, t)
    c.restore()
    text(c, "1859", W / 2, 1600, 80, WHITE, 1.0)
    if t >= T_UNPL - 0.1:
        b = seg(t, T_UNPL - 0.1, T_UNPL + 0.2)
        text(c, "BATTERIES UNPLUGGED.", W / 2, 1710, 50, EL, b)
        text(c, "STILL WORKING.", W / 2, 1790, 50, EL, b)
    cap(c, "WIRES THAT SPARKED", t, -0.4, S[1] - 0.08, 330, 84, WHITE)


def _hook_world(c, t):
    # telegraph pole line with sagging wires, aurora above, a key sparking below
    for k in range(3):
        sg = skia.Path(); sg.moveTo(-20, 780 + k * 30)
        for i in range(4):
            x0 = -20 + i * 370
            sg.quadTo(x0 + 185, 860 + k * 30, x0 + 370, 780 + k * 30)
        fl = 0.5 + 0.5 * abs(math.sin(t * 13 + k))
        stroke(c, sg, EL, 4, 0.5 + 0.5 * fl, 0.4 + fl)
    for i in range(4):
        x = -20 + i * 370
        stroke(c, line((x, 760), (x, 1250)), WIRE, 10, 1.0, 0.3)
        stroke(c, line((x - 60, 780), (x + 60, 780)), WIRE, 8, 1.0, 0.3)
    for j in range(3):                                         # red/green aurora curtain
        p = skia.Path()
        for i in range(31):
            x = -20 + (W + 40) * i / 30
            y = 560 + j * 34 + 30 * math.sin(x / 120 + t * 1.3 + j)
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        stroke(c, p, [(120, 255, 160), (255, 90, 120), (120, 255, 160)][j], 10, 0.35, 1.4)
    telegraph_key(c, W / 2, 1460, 1.4, t, 1.0, 0.6 + 0.4 * abs(math.sin(t * 9)))


def sun(c, x, y, r, t, a=1.0):
    glow_blob(c, x, y, r * 2.0, SUNC, 0.4 * a)
    fill(c, circle(x, y, r), SUNC, 0.85 * a); stroke(c, circle(x, y, r), (255, 220, 150), 5, a, 0.8)


def earth(c, x, y, r, a=1.0):
    fill(c, circle(x, y, r), (40, 110, 220), 0.85 * a); stroke(c, circle(x, y, r), (140, 200, 255), 4, a, 0.7)
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - r * 0.5, y - r * 0.6, x + r * 0.1, y + r * 0.1)); fill(c, o, (90, 180, 110), 0.8 * a)


def sc_cme(c, t):
    stage(c, t, ground=False)
    sun(c, 150, 1000, 160, t)
    earth(c, 930, 1000, 50)
    k = smooth(seg(t, S[1] + 0.3, T_18 + 0.4))
    for i in range(3):                                         # expanding CME shell
        rr = 160 + (760 - 160) * k - i * 40
        if rr <= 160: continue
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(150 - rr, 1000 - rr, 150 + rr, 1000 + rr), -24, 48)
        stroke(c, arc, SUNC, 10 - i * 3, (1 - 0.3 * i), 1.2)
    # clock to 17.6 h
    h = 17.6 * k
    cx, cy, r = W / 2, 1420, 110
    stroke(c, circle(cx, cy, r), WHITE, 5, 1.0, 0.5)
    ang = -math.pi / 2 + 2 * math.pi * (h / 12.0)
    stroke(c, line((cx, cy), (cx + math.cos(ang) * r * 0.8, cy + math.sin(ang) * r * 0.8)), GOLD, 6, 1.0, 0.8)
    text(c, "%.1f h" % h, cx, cy + 180, 64, GOLD, 1.0)
    if t >= T_CARR - 0.1:
        text(c, "THE CARRINGTON EVENT", W / 2, 540, 60, SUNC, seg(t, T_CARR - 0.1, T_CARR + 0.2))
    if t >= T_18:
        text(c, "UNDER 18 HOURS", W / 2, 1740, 52, WHITE, seg(t, T_18, T_18 + 0.3))
    cap(c, "SUN TO EARTH, FAST", t, S[1], S[2] - 0.08, 330, 84, WHITE)


# simplified contiguous-US outline (fit in ~880 px wide)
US = [(-440, -120), (-380, -200), (-200, -215), (0, -205), (130, -200), (210, -160), (290, -170), (360, -230), (430, -210),
      (420, -150), (350, -100), (340, -20), (300, 40), (310, 120), (260, 150), (200, 90), (90, 90), (0, 140), (-60, 180),
      (-110, 110), (-230, 80), (-330, 30), (-410, -20)]
NODES = [(-330, -110), (-200, -40), (-60, -120), (60, -60), (180, -100), (290, -120), (240, 20), (90, 40), (-90, 60), (-230, 10), (360, -180)]
EDGES = [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 10), (4, 6), (6, 7), (7, 3), (7, 8), (8, 9), (9, 1), (8, 2)]


def us_map(c, cx, cy, s, t, flare=0.0, a=1.0):
    p = poly(*[(cx + x * s, cy + y * s) for x, y in US])
    fill(c, p, (30, 40, 80), 0.6 * a); stroke(c, p, DIM, 4, a, 0.4)
    for i, (u, v) in enumerate(EDGES):
        (x0, y0), (x1, y1) = NODES[u], NODES[v]
        lit = clamp(flare * len(EDGES) - i)
        stroke(c, line((cx + x0 * s, cy + y0 * s), (cx + x1 * s, cy + y1 * s)), EL if lit < 0.5 else RED, 4 + 3 * lit, a, 0.5 + lit)
    for x, y in NODES:
        fill(c, circle(cx + x * s, cy + y * s, 8), WHITE, a)


def transformer(c, x, y, s, t, heat=0.0, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = poly((-120, 0), (120, 0), (120, -200), (-120, -200))
    cc = tuple(int(lerp(EL[i], RED[i], heat)) for i in range(3))
    fill(c, body, cc, 0.25 * a); stroke(c, body, cc, 5 / s, a, 0.8)
    for i in range(5):
        stroke(c, line((-100 + i * 50, -20), (-100 + i * 50, -180)), cc, 4 / s, 0.6 * a, 0.3)   # cooling fins
    for dx in (-70, 0, 70):
        stroke(c, line((dx, -200), (dx, -270)), WHITE, 6 / s, a, 0.3)
        for j in range(4):
            stroke(c, line((dx - 16, -215 - j * 14), (dx + 16, -215 - j * 14)), WHITE, 4 / s, a, 0.3)   # bushings
    c.restore()
    if heat > 0.3:
        for i in range(3):
            ph = (t * 0.9 + i / 3) % 1.0
            stroke(c, line((x - 60 + i * 60, y - 290 * s - ph * 140), (x - 50 + i * 60 + 10 * math.sin(t * 6 + i), y - 290 * s - ph * 140 - 40)), RED, 4, (1 - ph) * heat, 0.5)


def sc_grid(c, t):
    stage(c, t, ground=False)
    fl = seg(t, T_CURR - 0.2, T_LINES + 1.0)
    us_map(c, W / 2, 860, 1.05, t, fl)
    heat = seg(t, T_TRANS - 0.4, T_TRANS + 0.6)
    transformer(c, W / 2, 1640, 1.1, t, heat)
    if t >= T_LINES - 0.1:
        text(c, "CURRENTS SURGE IN LONG LINES", W / 2, 1150, 44, EL, seg(t, T_LINES - 0.1, T_LINES + 0.2), wt_="ExtraBold")
    if t >= T_TRANS - 0.1:
        text(c, "TRANSFORMERS OVERHEAT", W / 2, 1720, 48, RED, seg(t, T_TRANS - 0.1, T_TRANS + 0.2))
    cap(c, "THE GRID IS THE TARGET", t, S[2], S[3] - 0.08, 330, 78, WHITE)


def sc_cost(c, t):
    stage(c, t, ground=False)
    # dark US map, a giant counter running up to 2.6 trillion
    us_map(c, W / 2, 1180, 1.05, t, 1.0, 0.35)
    k = eout(seg(t, S[3] + 0.2, T_TRIL + 0.3))
    v = 2.6 * k
    text(c, "UP TO", W / 2, 640, 50, WHITE, seg(t, S[3], S[3] + 0.3), wt_="ExtraBold")
    text(c, "$%.1f TRILLION" % v, W / 2, 760, 104, GOLD, seg(t, S[3], S[3] + 0.2))
    if t >= T_COST:
        text(c, "ESTIMATED US COST (2013 STUDY)", W / 2, 870, 38, DIM, seg(t, T_COST, T_COST + 0.3), wt_="ExtraBold")
    cap(c, "THE BILL", t, S[3], S[4] - 0.08, 330, 100, WHITE)


def sc_miss(c, t):
    stage(c, t, ground=False)
    # top-down: Sun at centre, Earth's orbit, the CME fires toward where Earth WAS 9 days later; Earth already past
    cx, cy, R = W / 2, 1020, 380
    sun(c, cx, cy, 70, t)
    stroke(c, circle(cx, cy, R), DIM, 3, 0.8, 0.3, dash=[10, 10])
    k = seg(t, S[4] + 0.2, T_MISS + 0.2)
    th_e = math.radians(-60 + 2 * k)                       # Earth moves on (a little)
    th_c = math.radians(-60 - 9 * 0.986)                   # CME aimed ~9 days behind Earth
    ex, ey = cx + math.cos(th_e) * R, cy + math.sin(th_e) * R
    earth(c, ex, ey, 28)
    rr = 70 + (R + 60 - 70) * k
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(cx - rr, cy - rr, cx + rr, cy + rr), math.degrees(th_c) - 18, 16)
    stroke(c, arc, RED, 10, 1.0, 1.3)
    text(c, "THE BLAST", cx + math.cos(th_c - 0.14) * (rr - 70), cy + math.sin(th_c - 0.14) * (rr - 70), 36, RED, seg(k, 0.15, 0.3), wt_="ExtraBold")
    text(c, "EARTH", ex + 90, ey + 50, 36, (140, 200, 255), 1.0, wt_="ExtraBold")
    if t >= T_MISS - 0.1:
        a = seg(t, T_MISS - 0.1, T_MISS + 0.2)
        text(c, "MISSED", W / 2, 1540, 96, RED, a, 0.9 + 0.1 * back(a))
    if t >= T_NINE - 0.1:
        text(c, "BY ABOUT 9 DAYS", W / 2, 1640, 60, WHITE, seg(t, T_NINE - 0.1, T_NINE + 0.2))
    text(c, "JULY 2012", W / 2, 500, 56, RED, seg(t, S[4], S[4] + 0.3))
    cap(c, "A NEAR MISS", t, S[4], S[5] - 0.08, 330, 96, WHITE)


def sc_watch(c, t):
    stage(c, t, ground=False)
    sun(c, 160, 900, 140, t)
    earth(c, 920, 900, 60)
    # a sentinel satellite between them, a beam of data to Earth, a shield arc around Earth
    sx = 640
    body = poly((sx - 30, 880), (sx + 30, 880), (sx + 30, 920), (sx - 30, 920))
    fill(c, body, DIM, 1.0); stroke(c, body, WHITE, 3, 1.0, 0.4)
    for d in (-1, 1):
        pnl = poly((sx - 22, 900 + d * 30), (sx + 22, 900 + d * 30), (sx + 22, 900 + d * 110), (sx - 22, 900 + d * 110))
        fill(c, pnl, CYAN, 0.4); stroke(c, pnl, CYAN, 3, 1.0, 0.6)
    for i in range(4):
        ph = ((t - S[5]) * 1.2 + i / 4) % 1.0
        fill(c, circle(lerp(sx + 40, 860, ph), 900, 6), CYAN, 1 - ph)
    sh = seg(t, T_PROT - 0.4, T_PROT + 0.3)
    arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(920 - 120, 900 - 120, 920 + 120, 900 + 120), 120, 120)
    stroke(c, arc, CYAN, 8, sh, 1.3)
    if t >= T_SAT - 0.1:
        text(c, "WATCHING 24/7", W / 2, 1160, 60, CYAN, seg(t, T_SAT - 0.1, T_SAT + 0.2))
    if t >= T_WARN - 0.1:
        text(c, "WARNINGS: DAYS TO MINUTES AHEAD", W / 2, 1260, 42, WHITE, seg(t, T_WARN - 0.1, T_WARN + 0.2), wt_="ExtraBold")
    if t >= T_PROT - 0.1:
        text(c, "TIME TO PROTECT THE GRID", W / 2, 1360, 50, GOLD, seg(t, T_PROT - 0.1, T_PROT + 0.2))
    cap(c, "WE SEE IT COMING", t, S[5], S[6] - 0.02, 330, 90, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_cme), (S[2] - 0.04, sc_grid), (S[3] - 0.04, sc_cost),
          (S[4] - 0.04, sc_miss), (S[5] - 0.04, sc_watch)]


def cues():
    return sorted([(0.02, "open"), (T_UNPL, "ding"), (S[1] - 0.04, "cut"), (T_18, "land"), (S[2] - 0.04, "cut"),
                   (T_TRANS, "drop"), (S[3] - 0.04, "cut"), (T_TRIL, "ding"), (S[4] - 0.04, "cut"), (T_MISS, "no"),
                   (S[5] - 0.04, "cut"), (T_PROT, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "G"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(T_MISS - 0.8, T_MISS + 0.1), hush=(T_PROT - 0.1, T_PROT + 0.5),
    sheet=[0.0, T_UNPL + 0.6, T_18 + 0.5, T_LINES + 0.6, T_TRANS + 0.6, T_TRIL + 0.5, T_NINE + 0.5, T_WARN + 0.6, T_PROT + 0.6])
