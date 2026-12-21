# -*- coding: utf-8 -*-
"""WL-387 "Why Do Shooting Stars Come Back on the Same Night Every Year?" -- Apr 21 2027 (eve of the Lyrids peak),
A slot. Neon kit episode. Kept evergreen: the "tonight" angle lives only in the caption.

Spine: hook (every April shooting stars return on about the same nights; watched for ~2,700 years) -> name (Lyrids:
dust from a comet, not stars) -> comet Thatcher (~415-yr orbit) leaves a dust trail along its orbit -> Earth crosses
that trail at the same point of its own orbit -> same dates every year -> tiny grains (most smaller than sand) hit the air at
~49 km/s and burn up -> oldest record: China, 687 BC, "stars fell like rain". Slate fact checked.
"""
SPEC = {
    "id": "WL-387", "slug": "shooting-star-dates",
    "title": "Why Do Shooting Stars Come Back on the Same Night Every Year? 🌠",
    "lines": ["Every April, shooting stars return on almost the same nights, and people have watched them for about twenty seven hundred years.",
              "They're called the Lyrids, and they aren't stars at all. They're dust from a comet.",
              "Comet Thatcher loops the Sun every four hundred years or so, leaving a trail of dust behind it.",
              "Earth crosses that trail at the same point in its orbit, so the show returns on the same dates.",
              "The grains are tiny, but they hit our air at forty nine kilometers a second, and burn up as streaks of light.",
              "The oldest record is from China, in 687 BC: stars fell like rain.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.04,
    "say": {1: "They're called the Lie rids, and they aren't stars at all. They're dust from a comet.", 5: "The oldest record is from China, in six eighty seven B C: stars fell like rain."},
    "sources": ["Lyrids: active ~Apr 16-25, peak ~Apr 22; parent comet C/1861 G1 (Thatcher), period ~415 yr (NASA; IMO)",
                "Meteor showers recur on the same dates because Earth crosses the comet's debris stream at the same point of its orbit each year (NASA)",
                "Lyrid meteoroids enter at ~49 km/s; most meteoroids are sand-grain sized or smaller (NASA / AMS)",
                "Oldest record: Chinese chronicle (Zuo Zhuan), 687 BC, 'stars fell like rain' -> ~2,700 years (NASA)"],
    "next_tease": "WHAT IF YOU GOT CAUGHT IN AN AVALANCHE?",
}

import os, sys, math
import numpy as np
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_APR = CW("april", S[0], S[0] + 0.4)
T_NIGHTS = CW("nights", S[0], S[0] + 3.0)
T_YEARS = CW("years", S[0] + 3.0, S[0] + 6.4)
T_ARENT = CW("aren", S[1], S[1] + 1.6)
T_DUST = CW("dust", S[1], S[1] + 3.0)
T_THAT = CW("thatcher", S[2], S[2] + 0.5)
T_LOOPS = CW("loops", S[2], S[2] + 0.9)
T_TRAIL = CW("trail", S[2] + 2.0, S[2] + 3.8)
T_CROSS = CW("crosses", S[3], S[3] + 0.4)
T_POINT = CW("point", S[3], S[3] + 1.6)
T_DATES = CW("dates", S[3] + 2.5, S[3] + 4.6)
T_TINY = CW("tiny", S[4], S[4] + 0.8)
T_KM = CW("kilometers", S[4], S[4] + 2.6)
T_STREAK = CW("streaks", S[4] + 2.5, S[4] + 4.4)
T_CHINA = CW("china", S[5], S[5] + 1.6)
T_RAIN = CW("rain", S[5] + 2.0, S[5] + 4.2)

VIO = (170, 130, 255); MET = (255, 236, 200); RAD = (880, 640)     # the shower's radiant (upper right)
EARTHC = (90, 170, 255)


def meteors(c, t, n=14, a=1.0, seed=3, rate=1.0, rx=RAD[0], ry=RAD[1], spread=900):
    """streaks radiating from one point in the sky (the radiant): the visual signature of a shower"""
    rs = np.random.RandomState(seed)
    for i in range(n):
        per = rs.uniform(1.6, 3.2) / rate; ph = ((t + rs.uniform(0, per)) % per) / per
        if ph > 0.35: continue
        k = ph / 0.35
        ang = math.radians(rs.uniform(110, 250)); d0 = rs.uniform(120, spread * 0.6); ln = rs.uniform(160, 320)
        x0, y0 = rx + math.cos(ang) * d0, ry - math.sin(ang) * d0 * -1
        x1, y1 = x0 + math.cos(ang) * ln * eout(k), y0 + math.sin(ang) * ln * eout(k) * 1
        stroke(c, line((x0 + math.cos(ang) * ln * max(0, k - 0.4), y0 + math.sin(ang) * ln * max(0, k - 0.4)), (x1, y1)),
               MET, 5, a * (1 - k) ** 0.5, 1.2)


def hills(c, a=1.0):
    p = poly((-20, 1560), (200, 1450), (420, 1500), (640, 1400), (860, 1470), (W + 20, 1420), (W + 20, H), (-20, H))
    fill(c, p, (6, 8, 20), a); stroke(c, poly((-20, 1560), (200, 1450), (420, 1500), (640, 1400), (860, 1470), (W + 20, 1420), close=False), VIO, 4, 0.8 * a, 0.5)
    for x in (150, 300, 760):                                                   # pine silhouettes
        y = 1480 if x != 760 else 1450
        tp = poly((x, y - 120), (x - 40, y), (x + 40, y)); fill(c, tp, (6, 8, 20), a); stroke(c, tp, VIO, 3, 0.7 * a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    glow_blob(c, *RAD, 220, VIO, 0.25)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 500, W, H))
    meteors(c, t + 0.7, 26, 1.0, rate=1.5)
    c.restore()
    hills(c)
    watt(c, 520, 1430, 0.7, t, look=0.8)
    text(c, "APRIL", 200, 1700, 56, GOLD, 1.0)
    if t >= T_YEARS - 0.2:
        text(c, "~2,700 YEARS", 760, 1700, 56, VIO, seg(t, T_YEARS - 0.2, T_YEARS + 0.1))
    cap(c, "SAME NIGHTS", t, -0.4, S[1] - 0.08, 300, 104, WHITE)
    cap(c, "EVERY YEAR", t, -0.4, S[1] - 0.08, 428, 118, GOLD)


def star5(cx, cy, r):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; rr = r if i % 2 == 0 else r * 0.42
        (p.moveTo if i == 0 else p.lineTo)(cx + math.cos(ang) * rr, cy + math.sin(ang) * rr)
    p.close(); return p


def sc_dust(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_DUST - 0.2, T_DUST + 0.5)
    sp = star5(W / 2, 960, 260)
    fill(c, sp, GOLD, 0.25 * (1 - k)); stroke(c, sp, GOLD, 8, 1 - k, 1.0)
    if t >= T_ARENT - 0.1:
        kk = seg(t, T_ARENT - 0.1, T_ARENT + 0.2) * (1 - k)
        stroke(c, line((W / 2 - 300, 700), (W / 2 - 300 + 600 * kk, 1220)), RED, 14, 1 - k, 1.0)
    rs = np.random.RandomState(9)
    for i in range(60):
        ang = rs.uniform(0, 2 * math.pi); r = rs.uniform(30, 330)
        x = W / 2 + math.cos(ang + t * 0.2) * r * eout(k); y = 960 + math.sin(ang + t * 0.2) * r * 0.7 * eout(k)
        fill(c, circle(x, y, rs.uniform(3, 8)), VIO if i % 3 else WHITE, k)
    text(c, "NOT STARS", W / 2, 1400, 70, RED, seg(t, T_ARENT, T_ARENT + 0.2) * (1 - k))
    text(c, "COMET DUST", W / 2, 1400, 80, VIO, k)
    cap(c, "THE LYRIDS", t, S[1], S[2] - 0.08, 330, 120, WHITE)


SUNP = (540, 760)


def comet_pos(u):
    """comet Thatcher's long ellipse (Sun at one focus), u in [0, 1)"""
    a, e = 360.0, 0.82
    E = 2 * math.pi * u
    x = a * (math.cos(E) - e); y = a * math.sqrt(1 - e * e) * math.sin(E)
    ca, sa = math.cos(math.radians(-90)), math.sin(math.radians(-90))
    return SUNP[0] + x * ca - y * sa, SUNP[1] + x * sa + y * ca


def orbit_path():
    p = skia.Path()
    for i in range(201):
        x, y = comet_pos(i / 200)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close(); return p


def sun_(c, a=1.0):
    glow_blob(c, *SUNP, 120, GOLD, 0.5 * a); fill(c, circle(*SUNP, 38), GOLD, a)


def dust_trail(c, k, a=1.0):
    rs = np.random.RandomState(4)
    for i in range(int(220 * k)):
        u = i / 220
        x, y = comet_pos(u)
        fill(c, circle(x + rs.uniform(-12, 12), y + rs.uniform(-12, 12), 3.2), VIO, 0.8 * a)


def sc_comet(c, t):
    stage(c, t, ground=False)
    sun_(c)
    stroke(c, orbit_path(), VIO, 3, 0.6, 0.3, dash=[12, 12])
    k = seg(t, S[2] - 0.04, S[3] - 0.2)
    dust_trail(c, k * seg(t, T_TRAIL - 1.0, T_TRAIL + 0.3) * 1.0 + 0.0)
    u = 0.05 + 0.9 * eout(k)
    x, y = comet_pos(u)
    dx, dy = x - SUNP[0], y - SUNP[1]; d = math.hypot(dx, dy) + 1e-6
    stroke(c, line((x, y), (x + dx / d * 180, y + dy / d * 180)), CYAN, 16, 0.5, 1.4)          # tail points away from the Sun
    fill(c, circle(x, y, 16), WHITE, 1.0)
    text(c, "COMET THATCHER", W / 2, 1640, 58, CYAN, seg(t, T_THAT - 0.2, T_THAT + 0.1))
    text(c, "ONE LOOP: ~415 YEARS", W / 2, 1720, 44, WHITE, seg(t, T_LOOPS, T_LOOPS + 0.3), wt_="ExtraBold")
    cap(c, "A TRAIL OF DUST", t, S[2], S[3] - 0.08, 330, 100, WHITE)


def cross_point():
    best = None
    for i in range(2000):
        x, y = comet_pos(i / 2000)
        if abs(math.hypot(x - SUNP[0], y - SUNP[1]) - 230) < 3:
            if best is None or y < best[1]: best = (x, y)
    return best or (SUNP[0], SUNP[1] - 230)


CP = None


def sc_cross(c, t):
    global CP
    if CP is None: CP = cross_point()
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.08 * seg(t, T_POINT, S[4]), W / 2, 820, punch(t, T_POINT, 8), t):
        sun_(c)
        stroke(c, orbit_path(), VIO, 3, 0.5, 0.3, dash=[12, 12])
        dust_trail(c, 1.0)
        stroke(c, circle(*SUNP, 230), EARTHC, 4, 0.9, 0.5)
        a0 = math.atan2(CP[1] - SUNP[1], CP[0] - SUNP[0])
        ang = a0 - 2.2 + 2.2 * eout(seg(t, S[3], T_POINT))
        if t > T_POINT: ang = a0 + 0.35 * seg(t, T_POINT + 0.8, S[4])
        ex, ey = SUNP[0] + 230 * math.cos(ang), SUNP[1] + 230 * math.sin(ang)
        fill(c, circle(ex, ey, 18), EARTHC, 1.0)
        ring(c, *CP, t, T_POINT, 120, GOLD)
        if t >= T_POINT:
            fill(c, circle(*CP, 10), GOLD, 1.0)
    text(c, "EARTH'S ORBIT", W / 2, 600, 48, EARTHC, seg(t, T_CROSS - 0.2, T_CROSS + 0.1), wt_="ExtraBold")
    if t >= T_DATES - 0.4:
        text(c, "SAME SPOT = SAME DATES", W / 2, 1660, 58, GOLD, seg(t, T_DATES - 0.4, T_DATES))
    cap(c, "EARTH HITS THE TRAIL", t, S[3], S[4] - 0.08, 330, 88, WHITE)


def sc_speed(c, t):
    stage(c, t, ground=False)
    # the upper air as glowing bands; a sand-sized grain screams in and lights up
    for i, yy in enumerate((1250, 1340, 1430)):
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(-900, yy, W + 900, yy + 1600), 200, 140)
        stroke(c, p, CYAN, 3, 0.35 - 0.08 * i, 0.4)
    k = seg(t, S[4] + 0.2, T_STREAK)
    x, y = lerp(120, 840, k), lerp(660, 1380, k)
    hot = seg(t, T_KM, T_STREAK)
    if hot > 0:
        stroke(c, line((lerp(120, x, 1 - 0.55 * hot), lerp(660, y, 1 - 0.55 * hot)), (x, y)), MET, 6 + 14 * hot, hot, 1.6)
    fill(c, circle(x, y, 5 + 4 * hot), WHITE, 1.0)
    text(c, "GRAIN SMALLER THAN SAND", W / 2 + 40, 570, 44, WHITE, seg(t, T_TINY - 0.2, T_TINY + 0.1) * (1 - hot), wt_="ExtraBold")
    v = 49 * eout(seg(t, S[4] + 0.3, T_KM + 0.3))
    text(c, "%d km/s" % round(v), W / 2, 1650, 110, GOLD, seg(t, S[4] + 0.2, S[4] + 0.4))
    cap(c, "IT BURNS UP", t, T_STREAK - 0.1, S[5] - 0.08, 330, 112, MET)
    cap(c, "TINY BUT FAST", t, S[4], T_STREAK - 0.26, 330, 104, WHITE)


def sc_record(c, t):
    stage(c, t, ground=False)
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 520, W, H))
    meteors(c, t, 22, 0.8 * seg(t, T_RAIN - 0.6, T_RAIN), seed=8, rate=2.5, rx=540, ry=560, spread=1200)
    c.restore()
    x0, x1, y0, y1 = 210, 870, 700, 1380
    fill(c, poly((x0, y0), (x1, y0), (x1, y1), (x0, y1)), (60, 45, 30), 0.55)
    stroke(c, poly((x0, y0), (x1, y0), (x1, y1), (x0, y1)), GOLD, 5, 1.0, 0.6)
    for xx in (x0, x1):                                                     # rolled ends of a scroll
        rr = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(xx - 24, y0 - 40, xx + 24, y1 + 40), 22, 22); p = skia.Path(); p.addRRect(rr)
        fill(c, p, (90, 65, 40), 0.9); stroke(c, p, GOLD, 5, 1.0, 0.6)
    text(c, "CHINA", W / 2, 820, 60, WHITE, seg(t, T_CHINA - 0.2, T_CHINA + 0.1))
    text(c, "687 BC", W / 2, 960, 110, GOLD, seg(t, S[5] + 0.1, S[5] + 0.4))
    text(c, "\"STARS FELL", W / 2, 1140, 64, MET, seg(t, T_RAIN - 0.6, T_RAIN - 0.3))
    text(c, "LIKE RAIN\"", W / 2, 1230, 64, MET, seg(t, T_RAIN - 0.3, T_RAIN))
    cap(c, "THE OLDEST RECORD", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dust), (S[2] - 0.04, sc_comet), (S[3] - 0.04, sc_cross),
          (S[4] - 0.04, sc_speed), (S[5] - 0.04, sc_record)]


def cues():
    return sorted([(0.02, "open"), (T_YEARS, "ding"), (S[1] - 0.04, "cut"), (T_ARENT, "no"), (T_DUST, "ding2"),
                   (S[2] - 0.04, "cut"), (T_TRAIL, "ding"), (S[3] - 0.04, "cut"), (T_POINT, "land"), (S[4] - 0.04, "cut"),
                   (T_STREAK, "ding2"), (S[5] - 0.04, "cut"), (T_RAIN, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "F"), (S[1], S[2], "Dm"), (S[2], S[3], "Am"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], END + 1, "F")],
    riser=(T_CROSS, T_POINT), hush=(T_ARENT - 0.05, T_ARENT + 0.5),
    sheet=[0.0, T_YEARS + 0.4, T_ARENT + 0.3, T_DUST + 0.7, T_LOOPS + 0.5, T_TRAIL + 0.8, T_POINT + 0.3, T_DATES + 0.4,
           T_TINY + 0.3, T_STREAK + 0.3, T_RAIN + 0.4])
