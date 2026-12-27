# -*- coding: utf-8 -*-
"""WL-349 "How Is Voyager 1 Still Talking to Us From a Light-Day Away?" -- Apr 2 2027, A slot. Neon kit episode.

Spine: hook (one light-day away and still talking) -> a message takes over 24 h there and a day back -> ~22 W radio,
roughly a fridge light bulb -> arrives at < 1e-18 W -> caught by 70 m dishes, almost 50 years after launch.
Check: 23 W x 48 dBi (3.7 m HGA) EIRP 1.4e6 W at 2.6e13 m -> 1.7e-22 W/m2 x ~2,300 m2 effective (70 m) ~ 4e-19 W,
so "less than a billionth of a billionth of a watt" (1e-18) holds. Light-day = 25.9 billion km, passed Nov 2026 (NASA).
"""
SPEC = {
    "id": "WL-349", "slug": "voyager-light-day",
    "title": "How Is Voyager 1 Still Talking to Us From a Light-Day Away? 📡",
    "lines": ["Voyager 1 is now one whole light-day away from Earth, and it's still talking to us.",
              "A message at the speed of light takes over twenty-four hours to reach it, and another day for the reply.",
              "Its radio runs on about twenty-two watts, roughly a fridge light bulb.",
              "By the time that signal reaches Earth, it's less than a billionth of a billionth of a watt.",
              "Giant seventy-meter dishes still catch it, almost fifty years after launch.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.30, 0.32, 0.32],
    "speed": 1.04,
    "sources": ['NASA JPL: Voyager 1 launched Sep 5 1977; reaches one light-day (~25.9 billion km) from Earth in Nov 2026',
                'One-way light time > 24 h after Nov 2026; round trip > 48 h',
                'NASA: Voyager transmitter ~22-23 W, "about the power of a refrigerator light bulb"',
                'Link budget (see docstring): received power ~4e-19 W at a 70 m Deep Space Network antenna (< 1e-18 W)',
                'DSN 70 m dishes (Goldstone, Madrid, Canberra) track Voyager 1; Apr 2027 = 49.6 yr after launch'],
    "next_tease": "WHAT IF YELLOWSTONE ERUPTED TOMORROW?",
}

import os, sys, math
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


T_LDAY = CW("light", S[0], S[0] + 2.0)
T_TALK = CW("talking", S[0], S[0] + 4.2)
T_24 = CW("24", S[1], S[1] + 2.0)
T_REACH = CW("reach", S[1], S[1] + 3.4)
T_ANOTHER = CW("another", S[1], S[1] + 4.3)
T_REPLY = CW("reply", S[1], S[1] + 5.3)
T_22 = CW("22", S[2], S[2] + 1.3)
T_FRIDGE = CW("fridge", S[2], S[2] + 3.3)
T_SIGNAL = CW("signal", S[3], S[3] + 0.7)
T_BIL = CW("billionth", S[3], S[3] + 3.2)
T_WATT = CW("watt", S[3], S[3] + 4.8)
T_70 = CW("70", S[4], S[4] + 0.3)
T_CATCH = CW("catch", S[4], S[4] + 1.6)
T_50 = CW("50", S[4], S[4] + 3.0)

SIG = (110, 255, 200)
EARTHC = (80, 150, 255)


def voyager(c, x, y, s, t, a=1.0):
    """Voyager-style probe, 3/4 view: big high-gain dish, ten-sided bus, three booms"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.scale(s, s)
    w = 4 / s
    stroke(c, line((20, 40), (250, 196)), SILV, 3, a, 0.4)                       # long magnetometer boom
    for i in range(1, 7):
        px, py = 20 + i * 33, 40 + i * 22
        stroke(c, line((px - 6, py + 8), (px + 6, py - 8)), SILV, 2, 0.6 * a, 0.2)
    stroke(c, line((-30, 60), (-200, 180)), SILV, 5, a, 0.4)                     # RTG boom
    for i in range(3):
        cx_, cy_ = -110 - i * 38, 118 + i * 27
        p = poly((cx_ - 16, cy_ - 22), (cx_ + 16, cy_ - 2), (cx_ + 6, cy_ + 14), (cx_ - 26, cy_ - 6))
        fill(c, p, (90, 95, 120), a); stroke(c, p, GOLD, 3, a, 0.4)
    stroke(c, line((30, 70), (180, 120)), SILV, 5, a, 0.4)                       # science boom + scan platform
    sp = poly((170, 100), (220, 100), (220, 140), (170, 140)); fill(c, sp, (90, 95, 120), a); stroke(c, sp, SILV, 3, a, 0.4)
    bus = skia.Path()
    for i in range(10):
        ang = 2 * math.pi * i / 10
        px, py = math.cos(ang) * 62, 70 + math.sin(ang) * 26
        (bus.moveTo if i == 0 else bus.lineTo)(px, py)
    bus.close(); bus2 = skia.Path(bus); bus2.offset(0, 34)
    fill(c, bus2, (70, 60, 40), a); fill(c, bus, (120, 100, 50), a); stroke(c, bus, GOLD, 3, a, 0.5)
    d = skia.Path(); d.addOval(skia.Rect.MakeLTRB(-150, -90, 150, 50))           # the 3.7 m dish
    fill(c, d, (210, 215, 230), 0.9 * a); stroke(c, d, WHITE, w, a, 0.8)
    for k in (0.66, 0.33):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(-150 * k, -20 - 70 * k, 150 * k, -20 + 70 * k))
        stroke(c, o, (150, 160, 190), 2 / s, 0.8 * a, 0.0, core=False)
    for ex in (-90, 90, 0):
        stroke(c, line((ex, -20 + (60 if ex == 0 else 40)), (0, -110)), SILV, 2.5 / s, a, 0.2)
    fill(c, circle(0, -112, 9), SILV, a)
    c.restore()


SILV = (200, 208, 228)


def earth(c, x, y, r, a=1.0):
    glow_blob(c, x, y, r * 2.4, EARTHC, 0.35 * a)
    fill(c, circle(x, y, r), EARTHC, a)
    if r > 20:
        for dx, dy, rr in ((-0.3, -0.2, 0.35), (0.35, 0.25, 0.28)):
            fill(c, circle(x + dx * r, y + dy * r, rr * r), (90, 190, 120), 0.85 * a)


def hookcap(c, t, l1, l2, t1, c2=SIG, px=80):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    # NEW camera move: a long pull-back from the probe until Earth appears as a speck, a light-day away
    k = ein(seg(t, T_LDAY - 0.3, T_TALK - 0.3))
    s = lerp(1.9, 0.55, smooth(k))
    voyager(c, lerp(540, 820, smooth(k)), lerp(1000, 820, smooth(k)), s, t)
    if k > 0.2:
        b = seg(k, 0.2, 0.6)
        earth(c, 150, 1520, 7, b)
        text(c, "EARTH", 150, 1580, 36, EARTHC, b, wt_="ExtraBold")
        pth = line((170, 1505), (760, 880))
        stroke(c, pth, SIG, 3, 0.6 * b, 0.4, dash=[14, 14], phase=-t * 60)
        text(c, "1 LIGHT-DAY", 520, 1300, 64, GOLD, b, rot=-46)
    if t >= T_TALK:
        for i in range(3):
            r = ((t - T_TALK) * 140 + i * 50) % 150
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(760 - r, 760 - r, 760 + r, 760 + r), 120, 70)
            stroke(c, arc, SIG, 4, 1 - r / 150, 0.8)
    hookcap(c, t, "VOYAGER 1", "STILL TALKING", S[1] - 0.1)


def sc_light(c, t):
    stage(c, t, ground=False)
    y = 980; ex, vx = 130, 950
    earth(c, ex, y, 46); voyager(c, vx, y - 10, 0.42, t)
    stroke(c, line((ex + 60, y), (vx - 70, y)), DIM, 3, 0.6, 0.2, dash=[8, 10])
    text(c, "25.9 BILLION km", W / 2, y + 90, 40, DIM, seg(t, S[1], S[1] + 0.3), wt_="ExtraBold")
    go = seg(t, T_24 - 0.6, T_REACH + 0.3); back_ = seg(t, T_ANOTHER, T_REPLY + 0.2)
    px = lerp(ex + 60, vx - 70, go) if back_ <= 0 else lerp(vx - 70, ex + 60, back_)
    if 0 < go and (back_ < 1):
        glow_blob(c, px, y, 50, GOLD if back_ <= 0 else SIG, 0.8); fill(c, circle(px, y, 12), WHITE, 1.0)
    hours = 24 * go + 24 * back_
    text(c, "%d h" % round(hours), W / 2, 720, 150, GOLD if back_ <= 0 else SIG, seg(t, S[1], S[1] + 0.3))
    if t >= T_REACH:
        text(c, "THERE: OVER 24 h", W / 2, 1300, 54, GOLD, seg(t, T_REACH, T_REACH + 0.3))
    if t >= T_ANOTHER:
        text(c, "BACK: ANOTHER DAY", W / 2, 1390, 54, SIG, seg(t, T_ANOTHER, T_ANOTHER + 0.3))
    cap(c, "AT THE SPEED OF LIGHT", t, S[1], S[2] - 0.08, 320, 78, WHITE)


def fridge(c, x, y, a=1.0, t=0.0):
    """open fridge, bottom centre (x, y): body, open door, shelves and the little bulb"""
    w, h = 300, 560
    body = poly((x - w / 2, y), (x + w / 2, y), (x + w / 2, y - h), (x - w / 2, y - h))
    fill(c, body, (30, 40, 70), a)
    glow_blob(c, x + 80, y - h + 70, 220, (255, 236, 170), 0.45 * a)
    stroke(c, body, WHITE, 6, a, 0.6)
    for i in range(1, 4):
        stroke(c, line((x - w / 2 + 14, y - h + i * 130), (x + w / 2 - 14, y - h + i * 130)), DIM, 4, a, 0.3)
    door = poly((x - w / 2, y), (x - w / 2 - 150, y - 40), (x - w / 2 - 150, y - h + 40), (x - w / 2, y - h))
    fill(c, door, (24, 30, 56), a); stroke(c, door, WHITE, 6, a, 0.6)
    stroke(c, line((x - w / 2 - 125, y - h + 180), (x - w / 2 - 125, y - h + 300)), WHITE, 6, a, 0.4)
    bx, by = x + 80, y - h + 66                         # bulb
    fill(c, circle(bx, by, 20), (255, 240, 180), a)
    fill(c, poly((bx - 10, by - 18), (bx + 10, by - 18), (bx + 10, by - 34), (bx - 10, by - 34)), SILV, a)


def sc_watts(c, t):
    stage(c, t, ground=False)
    voyager(c, 270, 780, 0.8, t)
    a = seg(t, T_22 - 0.2, T_22 + 0.2)
    text(c, "≈ 22 W", 300, 1180, 110, GOLD, a, 0.8 + 0.2 * back(a))
    text(c, "RADIO POWER", 300, 1280, 40, WHITE, a, wt_="ExtraBold")
    b = seg(t, T_FRIDGE - 0.3, T_FRIDGE + 0.1)
    if b > 0:
        c.save(); c.translate(0, 30 * (1 - eout(b)))
        fridge(c, 820, 1500, b, t)
        c.restore()
        text(c, "= A FRIDGE BULB", 780, 1620, 50, (255, 236, 170), b)
    cap(c, "TINY POWER", t, S[2], S[3] - 0.08, 320, 104, WHITE)


def sc_faint(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[3], S[3] + 0.3)
    # NEW: the number writes itself on, one zero at a time, as the line says it
    digits = "0.000000000000000001"
    k = seg(t, T_SIGNAL, T_BIL + 1.0)
    n = max(1, int(len(digits) * k))
    text(c, digits[:n] + ("" if n < len(digits) else " W"), W / 2, 820, 76, SIG, a)
    if t >= T_WATT - 0.3:
        b = seg(t, T_WATT - 0.3, T_WATT + 0.1)
        text(c, "< 10⁻¹⁸ W", W / 2, 1000, 120, GOLD, b, 0.8 + 0.2 * back(b))
        text(c, "A BILLIONTH OF A BILLIONTH OF A WATT", W / 2, 1120, 38, WHITE, b, wt_="ExtraBold")
    earth(c, W / 2, 1450, 90, 1.0)
    for i in range(4):                                     # the faint whisper arriving
        r = ((t * 80) + i * 60) % 240
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(W / 2 - r - 120, 1450 - r - 120, W / 2 + r + 120, 1450 + r + 120), 230, 80)
        stroke(c, arc, SIG, 3, 0.35 * (r / 240), 0.4)
    cap(c, "WHEN IT REACHES EARTH", t, S[3], S[4] - 0.08, 320, 74, WHITE)


def big_dish(c, x, y, s, t, a=1.0):
    """70 m deep-space antenna: pedestal, alidade, big tilted paraboloid with a sub-reflector"""
    c.save(); c.translate(x, y); c.scale(s, s)
    ped = poly((-120, 0), (120, 0), (80, -220), (-80, -220)); fill(c, ped, (40, 50, 80), a); stroke(c, ped, SILV, 5, a, 0.5)
    alid = poly((-150, -220), (150, -220), (110, -360), (-110, -360)); fill(c, alid, (40, 50, 80), a); stroke(c, alid, SILV, 5, a, 0.5)
    c.save(); c.translate(0, -420); c.rotate(-28)
    bowl = skia.Path(); bowl.moveTo(-360, 0); bowl.quadTo(0, 260, 360, 0); bowl.close()
    fill(c, bowl, (70, 80, 115), a); stroke(c, bowl, SILV, 5, a, 0.5)
    rim = skia.Path(); rim.addOval(skia.Rect.MakeLTRB(-360, -100, 360, 100))
    fill(c, rim, (190, 200, 225), 0.9 * a); stroke(c, rim, WHITE, 6, a, 0.8)
    for k in (0.7, 0.4):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(-360 * k, -100 * k, 360 * k, 100 * k))
        stroke(c, o, (140, 150, 185), 3, 0.8 * a, 0.0, core=False)
    for sx, sy in ((-250, 70), (250, 70), (0, -100)):
        stroke(c, line((sx, sy), (0, -260)), SILV, 4, a, 0.3)
    fill(c, circle(0, -268, 22), SILV, a)
    c.restore(); c.restore()


def sc_dish(c, t):
    stage(c, t, ground=True)
    big_dish(c, 560, G, 1.0, t)
    watt(c, 900, G, 0.35, t, look=-0.8)
    if t >= T_70 - 0.2:
        b = seg(t, T_70 - 0.2, T_70 + 0.3)
        text(c, "70 m ACROSS", 540, 1430, 64, SILV, b)
    k = seg(t, T_CATCH - 0.2, T_CATCH + 0.6)
    if k > 0:
        for i in range(3):
            r = ((t * 120) + i * 70) % 210
            arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(300 - r, 480 - r, 300 + r, 480 + r), 20, 60)
            stroke(c, arc, SIG, 4, k * (1 - r / 210), 0.7)
    if t >= T_50 - 0.3:
        b = seg(t, T_50 - 0.3, T_50 + 0.2)
        yr = int(round(lerp(1977, 2027, eout(seg(t, T_50 - 0.3, T_50 + 0.6)))))
        text(c, "1977 → %d" % yr, W / 2, 1560, 84, GOLD, b)
        text(c, "ALMOST 50 YEARS", W / 2, 1660, 50, WHITE, seg(t, T_50 + 0.3, T_50 + 0.6))
    cap(c, "STILL LISTENING", t, S[4], S[5] - 0.02, 320, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_light), (S[2] - 0.04, sc_watts), (S[3] - 0.04, sc_faint), (S[4] - 0.04, sc_dish)]


def cues():
    return sorted([(0.02, "open"), (T_LDAY, "pick"), (T_TALK, "ding"), (S[1] - 0.04, "cut"), (T_REACH, "ding"),
                   (T_REPLY, "ding2"), (S[2] - 0.04, "cut"), (T_22, "land"), (T_FRIDGE, "pick"), (S[3] - 0.04, "cut"),
                   (T_WATT, "drop"), (S[4] - 0.04, "cut"), (T_50, "ding"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], END + 1, "Em")],
    riser=(T_WATT - 0.8, T_WATT + 0.1), hush=(T_BIL - 0.1, T_BIL + 0.4),
    sheet=[0.0, T_LDAY + 0.8, T_TALK + 0.4, T_REACH + 0.4, T_REPLY + 0.4, T_22 + 0.5, T_FRIDGE + 0.5, T_BIL + 0.3, T_WATT + 0.6, T_CATCH + 0.4, T_50 + 0.8])
