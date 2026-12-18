# -*- coding: utf-8 -*-
"""WL-317 "Why Does This Desert Fill With Turquoise Lakes?" — Mar 17 2027, A slot. Neon kit episode.

Lençóis Maranhenses NP, Brazil: ~1,500 km² of white dunes; rains Jan–Jun; an impermeable rock layer under the sand traps rainwater in the dune hollows; lagoons up to ~3 m deep, peak Jul–Sep; trahira fish survive the dry season in damp mud. Gets ~1,200 mm rain/yr, so a 'desert' only in looks.
"""
SPEC = {
    "id": 'WL-317', "slug": 'turquoise-dunes',
    "title": 'Why Does This Desert Fill With Turquoise Lakes?',
    "lines": [
        'In Brazil, a desert of white sand dunes fills up with thousands of blue lakes every year.',
        'Each rainy season, rain pours into the hollows between the dunes.',
        'Normally sand would drink it all. But just below the sand lies a layer of hard rock.',
        "The water can't drain away, so it pools into clear lagoons, some three metres deep.",
        'Some fish even survive the dry months, buried in damp mud.',
        "It only looks like a desert. It's really a giant rain catcher.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Lençóis Maranhenses National Park, Maranhão, Brazil (~1,500 km² dune field)',
        'Rainy season Jan-Jun; lagoons peak Jul-Sep, up to ~3 m deep',
        'An impermeable rock layer beneath the sand keeps rainwater from draining',
        'Trahira (wolf fish) survive the dry season dormant in damp mud; ~1,200 mm rain/yr -> not a true desert',
    ],
    "next_tease": "WHAT IF YOU RODE VENUS'S SUPER-WINDS?",
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "kit"))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_LAKES = CW("blue", S[0], S[0] + 3.5)
T_RAIN = CW("rain", S[1], S[1] + 1.0)
T_HOLLOW = CW("hollows", S[1], S[1] + 2.2)
T_DRINK = CW("drink", S[2], S[2] + 1.0)
T_ROCK = CW("rock", S[2], S[2] + 3.4)
T_POOL = CW("pools", S[3], S[3] + 1.6)
T_DEEP = CW("deep", S[3], S[3] + 3.4)
T_FISH = CW("fish", S[4], S[4] + 0.6)
T_MUD = CW("mud", S[4], S[4] + 2.6)
T_LOOKS = CW("looks", S[5], S[5] + 0.4)
T_CATCH = CW("catcher", S[5], S[5] + 2.6)

SAND = (242, 232, 205); TURQ = (60, 222, 210); ROCK = (96, 92, 112)


def blob_path(x, y, rx, ry, seed, n=14, j=0.10):
    rnd = random.Random(seed); p = skia.Path()
    ks = [1 + rnd.uniform(-j, j) for _ in range(n)]
    for i in range(n + 1):
        a = 2 * math.pi * i / n; k = ks[i % n]
        q = (x + math.cos(a) * rx * k, y + math.sin(a) * ry * k)
        p.moveTo(*q) if i == 0 else p.lineTo(*q)
    p.close(); return p


POOLS = []
_r = random.Random(317)
for row in range(6):
    for col_ in range(5):
        x = 170 + col_ * 185 + (row % 2) * 90 + _r.uniform(-25, 25)
        y = 620 + row * 125 + _r.uniform(-15, 15)
        if 120 < x < 960:
            POOLS.append((x, y, _r.uniform(55, 90), _r.uniform(22, 36), _r.randint(0, 999), _r.random()))


def aerial(c, t, a, grow):
    rect = skia.Rect.MakeLTRB(90, 540, 990, 1340)
    c.save(); p = skia.Path(); p.addRoundRect(rect, 40, 40); c.clipPath(p, doAntiAlias=True)
    fill(c, p, SAND, 0.20 * a)
    # sand ridges (crescent dune crests) as soft bands
    for row in range(8):
        yy = 560 + row * 125 - 62
        rp = skia.Path(); rp.moveTo(60, yy)
        for xx in range(60, 1040, 30):
            rp.lineTo(xx, yy + 22 * math.sin(xx * 0.017 + row * 1.3))
        stroke(c, rp, SAND, 10, 0.55 * a, 0.25)
    for x, y, rx, ry, sd, d in POOLS:
        g = seg(grow, d * 0.6, d * 0.6 + 0.4)
        if g <= 0: continue
        bp = blob_path(x, y, rx * (0.4 + 0.6 * g), ry * (0.4 + 0.6 * g), sd)
        fill(c, bp, TURQ, 0.75 * a * g); stroke(c, bp, (170, 255, 245), 2, 0.8 * a * g, 0.4)
    c.restore()
    stroke(c, p, SAND, 3, 0.5 * a, 0.3)


def profile(x):
    return 1080 - 150 * (0.5 + 0.5 * math.cos(2 * math.pi * (x - 70) / 470))


def section(c, t, a, water=0.0, rain=0.0, seep=0.0, rock_lbl=0.0):
    # rock layer
    rk = skia.Path(); rk.addRect(skia.Rect.MakeLTRB(0, 1180, W, 1330))
    fill(c, rk, ROCK, 0.85 * a); stroke(c, line((0, 1180), (W, 1180)), (150, 145, 170), 3, a, 0.3)
    for i in range(14):
        xx = 40 + i * 78
        stroke(c, line((xx, 1200 + (i % 3) * 30), (xx + 40, 1220 + (i % 3) * 30)), (130, 126, 150), 3, 0.6 * a, 0.0)
    # water first (gets covered by sand outside the hollows)
    if water > 0:
        L = 1085 - 105 * water
        wp = skia.Path(); wp.addRect(skia.Rect.MakeLTRB(0, L, W, 1180))
        fill(c, wp, TURQ, 0.8 * a)
    sp = skia.Path(); sp.moveTo(0, profile(0))
    for xx in range(0, int(W) + 10, 10): sp.lineTo(xx, profile(xx))
    sp.lineTo(W, 1180); sp.lineTo(0, 1180); sp.close()
    fill(c, sp, SAND, 0.92 * a)
    stroke(c, sp, (255, 248, 225), 3, a, 0.3, trim=None)
    if rain > 0:
        rnd = random.Random(5)
        for i in range(40):
            x0 = rnd.uniform(20, W - 20); ph = (t * 1.6 + rnd.random()) % 1.0
            y0 = 520 + ph * 520
            if y0 < profile(x0):
                stroke(c, line((x0, y0), (x0 - 6, y0 + 26)), (150, 230, 255), 3, rain * 0.8, 0.3)
    if seep > 0:
        for hx in (305, 775):
            y1 = profile(hx) + 10
            yb = y1 + (1180 - y1 - 6) * seep
            stroke(c, line((hx, y1), (hx, yb)), (120, 210, 255), 6, a, 0.5, dash=[14, 10], phase=-t * 60)
            if seep > 0.95:
                stroke(c, line((hx - 30, 1172), (hx + 30, 1172)), RED, 6, a, 0.6)
    if rock_lbl > 0:
        text(c, "HARD ROCK: WATER CAN'T SINK", W / 2, 1258, 34, WHITE, rock_lbl, wt_="Black")


def fish(c, x, y, s, a, curl=0.0, color=(255, 170, 90)):
    p = skia.Path()
    p.moveTo(x - s, y)
    p.cubicTo(x - s * 0.5, y - s * 0.55, x + s * 0.45, y - s * 0.5, x + s * 0.8, y)
    p.cubicTo(x + s * 0.45, y + s * 0.5, x - s * 0.5, y + s * 0.55, x - s, y)
    p.close()
    tl = skia.Path(); tl.moveTo(x - s * 0.92, y); tl.lineTo(x - s * 1.45, y - s * 0.42 - curl * s * 0.2)
    tl.lineTo(x - s * 1.32, y); tl.lineTo(x - s * 1.45, y + s * 0.42 - curl * s * 0.2); tl.close()
    fill(c, tl, color, 0.9 * a); fill(c, p, color, 0.9 * a); stroke(c, p, color, 3, a, 0.4)
    dp = skia.Path(); dp.moveTo(x - s * 0.3, y - s * 0.4); dp.lineTo(x + s * 0.1, y - s * 0.75); dp.lineTo(x + s * 0.25, y - s * 0.42); dp.close()
    fill(c, dp, color, 0.8 * a)
    c.drawCircle(x + s * 0.5, y - s * 0.08, s * 0.08, skia.Paint(AntiAlias=True, Color=col(BG1, a)))


def sc_hook(c, t):
    stage(c, t, ground=False)
    aerial(c, t, 1.0, 0.35 + 0.65 * seg(t, 0.0, T_LAKES + 1.0))
    text(c, "BRAZIL", W / 2, 1410, 40, SAND, 1.0, wt_="Black")
    if t >= T_LAKES:
        text(c, "THOUSANDS OF LAGOONS", W / 2, 1470, 36, TURQ, seg(t, T_LAKES, T_LAKES + 0.4), wt_="Black")
    cap(c, "A DESERT FULL OF LAKES", t, 0.1, S[1] - 0.08, 300, 64, WHITE)


def sc_rain(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, water=0.0, rain=seg(t, T_RAIN - 0.2, T_RAIN + 0.3))
    if t >= T_HOLLOW:
        for hx in (305, 775):
            text(c, "HOLLOW", hx, 1130, 28, TURQ, seg(t, T_HOLLOW, T_HOLLOW + 0.4), wt_="ExtraBold")
    text(c, "RAINY SEASON: JAN–JUN", W / 2, 520, 34, (150, 230, 255), seg(t, T_RAIN, T_RAIN + 0.4), wt_="Black")
    cap(c, "RAIN FILLS THE HOLLOWS", t, S[1], S[2] - 0.08, 300, 60, WHITE)


def sc_rock(c, t):
    stage(c, t, ground=False)
    section(c, t, 1.0, rain=0.5, seep=seg(t, T_DRINK, T_ROCK + 0.2), rock_lbl=seg(t, T_ROCK, T_ROCK + 0.4))
    if t >= T_DRINK:
        text(c, "SAND SHOULD SOAK IT UP...", W / 2, 520, 36, SAND, seg(t, T_DRINK, T_DRINK + 0.4), wt_="Black")
    cap(c, "BUT ROCK LIES BENEATH", t, S[2], S[3] - 0.08, 300, 60, WHITE)


def sc_pool(c, t):
    stage(c, t, ground=False)
    w = seg(t, S[3] + 0.1, T_DEEP + 0.2)
    section(c, t, 1.0, water=w, rain=0.3 * (1 - w))
    if t >= T_DEEP:
        a2 = seg(t, T_DEEP, T_DEEP + 0.4)
        x = 775; y0 = 1085 - 105; y1 = 1082
        stroke(c, line((x + 150, y0), (x + 150, y1)), WHITE, 4, a2, 0.4)
        stroke(c, line((x + 135, y0), (x + 165, y0)), WHITE, 4, a2, 0.4)
        stroke(c, line((x + 135, y1), (x + 165, y1)), WHITE, 4, a2, 0.4)
        text(c, "UP TO ~3 m DEEP", W / 2, 560, 46, TURQ, a2, wt_="Black")
    cap(c, "CLEAR LAGOONS", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_fish(c, t):
    stage(c, t, ground=False)
    # damp mud bed with a dormant fish, then water returns
    mud = skia.Path(); mud.addRoundRect(skia.Rect.MakeLTRB(140, 980, 940, 1260), 60, 60)
    fill(c, mud, (120, 92, 70), 0.85); stroke(c, mud, (170, 135, 100), 3, 1.0, 0.3)
    wob = math.sin(t * 2.2) * 0.1
    fish(c, W / 2, 1110, 120, seg(t, T_FISH - 0.2, T_FISH + 0.3), curl=wob)
    if t >= T_MUD:
        text(c, "DORMANT IN DAMP MUD", W / 2, 1340, 36, (230, 190, 150), seg(t, T_MUD, T_MUD + 0.4), wt_="Black")
        text(c, "UNTIL THE RAINS RETURN", W / 2, 1395, 30, DIM, seg(t, T_MUD + 0.2, T_MUD + 0.6), wt_="ExtraBold")
    text(c, "TRAHIRA (WOLF FISH)", W / 2, 880, 34, (255, 170, 90), seg(t, T_FISH, T_FISH + 0.4), wt_="Black")
    cap(c, "FISH WAIT IN THE MUD", t, S[4], S[5] - 0.08, 300, 60, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    aerial(c, t, 0.5 + 0.5 * seg(t, S[5], S[5] + 0.3), 1.0)
    if t >= T_LOOKS:
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(150, 860, 930, 1060), 30, 30)
        fill(c, bx, BG1, 0.85 * seg(t, T_LOOKS, T_LOOKS + 0.3))
        text(c, "~1,200 mm OF RAIN A YEAR", W / 2, 920, 42, TURQ, seg(t, T_LOOKS, T_LOOKS + 0.4), wt_="Black")
        text(c, "A TRUE DESERT GETS UNDER 250 mm", W / 2, 990, 32, SAND, seg(t, T_LOOKS + 0.3, T_LOOKS + 0.7), wt_="ExtraBold")
    cap(c, "A GIANT RAIN CATCHER", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_rain), (S[2] - 0.04, sc_rock), (S[3] - 0.04, sc_pool),
          (S[4] - 0.04, sc_fish), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_LAKES, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_ROCK, "ding"),
                   (S[3] - 0.04, "cut"), (T_DEEP, "ding"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_CATCH, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "F"), (S[3], S[5], "C"), (S[5], END + 1, "G")],
    riser=(S[3] + 0.1, T_DEEP + 0.2), hush=(T_ROCK - 0.1, T_ROCK + 0.4),
    sheet=[0.0, T_LAKES + 1.2, T_RAIN + 0.8, T_HOLLOW + 0.6, T_ROCK + 0.6, T_DEEP + 0.6,
           T_MUD + 0.6, T_LOOKS + 0.8, T_CATCH + 0.4])
