# -*- coding: utf-8 -*-
"""WL-384 "What If a Meteorite Crashed Through Your Roof?" -- Apr 19 2027, B slot. Neon kit episode.

Spine: hook (1954: a meteorite smashed through a roof in Alabama and hit a woman on her couch) -> the rock (~3.9 kg,
"almost four kilograms") -> it bounced off a radio into her hip: big bruise, she was fine -> 2021, Canada: one landed
on a woman's pillow next to her head -> she is still the first person confirmed hurt by a meteorite -> calm payoff:
most fall into ocean or empty land; your roof is a tiny target. Slate "4 kg" kept as "almost four kilograms" (3.86 kg).
"""
SPEC = {
    "id": "WL-384", "slug": "meteorite-roof",
    "title": "What If a Meteorite Crashed Through Your Roof? ☄️",
    "lines": ["In 1954, a meteorite smashed through a roof in Alabama, and hit a woman napping on her couch.",
              "It was a black space rock weighing almost four kilograms.",
              "It bounced off her radio and slammed into her hip. She got a huge bruise, and she was fine.",
              "In 2021, in Canada, another one landed on a woman's pillow, right next to her head.",
              "Ann Hodges is still the first person confirmed to be hurt by a meteorite.",
              "Most space rocks fall into the ocean or empty land. Your roof is a really tiny target.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Sylacauga meteorite, 30 Nov 1954, Alabama: 3.86 kg (8.5 lb) H4 chondrite crashed through Ann Hodges' roof, bounced off a radio and bruised her hip while she napped on the couch (Alabama Museum of Natural History; NASA)",
                "Golden, British Columbia, 3 Oct 2021: a ~1.3 kg meteorite landed on Ruth Hamilton's pillow beside her head; uninjured (CBC; Western University)",
                "Hodges: first well-documented human injured by a meteorite; ~71% of Earth is ocean and most land is empty, so a single roof is a tiny target"],
    "next_tease": "WHY DOES THIS ICICLE FREEZE EVERYTHING IT TOUCHES?",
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


T_SMASH = CW("smashed", S[0], S[0] + 1.6)
T_ROOF = CW("roof", S[0], S[0] + 2.4)
T_WOMAN = CW("woman", S[0], S[0] + 3.6)
T_COUCH = CW("couch", S[0], S[0] + 4.6)
T_BLACK = CW("black", S[1], S[1] + 0.6)
T_KG = CW("kilograms", S[1], S[1] + 2.6)
T_RADIO = CW("radio", S[2], S[2] + 0.9)
T_HIP = CW("hip", S[2], S[2] + 2.0)
T_BRUISE = CW("bruise", S[2], S[2] + 3.2)
T_FINE = CW("fine", S[2] + 3.0, S[2] + 4.4)
T_CANADA = CW("canada", S[3], S[3] + 1.4)
T_PILLOW = CW("pillow", S[3], S[3] + 3.0)
T_HEAD = CW("head", S[3] + 2.0, S[3] + 4.0)
T_FIRST = CW("first", S[4], S[4] + 1.6)
T_CONF = CW("confirmed", S[4], S[4] + 2.0)
T_OCEAN = CW("ocean", S[5], S[5] + 1.6)
T_TINY = CW("tiny", S[5] + 2.0, S[5] + 4.0)

FIRE = (255, 140, 50); ROCKC = (170, 160, 180); HOUSE = WHITE; BRU = (190, 110, 255); GREEN = (110, 230, 140)
FLOOR = 1500


def rock_path(r, seed=3):
    rs = np.random.RandomState(seed); p = skia.Path(); n = 11
    for i in range(n):
        a = 2 * math.pi * i / n; rr = r * (0.78 + 0.3 * rs.rand())
        (p.moveTo if i == 0 else p.lineTo)(math.cos(a) * rr, math.sin(a) * rr)
    p.close(); return p


def rock(c, x, y, r, t, a=1.0, hot=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    if hot > 0: glow_blob(c, 0, 0, r * 2.6, FIRE, 0.35 * hot * a)
    p = rock_path(r)
    fill(c, p, (30, 28, 36), a); stroke(c, p, FIRE if hot > 0.5 else ROCKC, max(3, r * 0.08), a, 0.8)
    for dx, dy in ((-0.3, -0.2), (0.25, 0.1), (-0.05, 0.35)):
        stroke(c, circle(dx * r, dy * r, r * 0.12), ROCKC, 2.5, 0.6 * a, 0.2)
    c.restore()


def trail(c, x0, y0, x1, y1, a=1.0):
    if a <= 0: return
    stroke(c, line((x0, y0), (x1, y1)), FIRE, 26, 0.25 * a, 1.4)
    stroke(c, line(((x0 + x1) / 2, (y0 + y1) / 2), (x1, y1)), GOLD, 8, 0.8 * a, 1.0)


def house(c, t, hole=0.0, a=1.0):
    p = poly((200, FLOOR), (200, 1100), (540, 830), (880, 1100), (880, FLOOR))
    fill(c, p, (22, 26, 60), 0.6 * a)
    stroke(c, p, HOUSE, 6, a, 0.6)
    stroke(c, line((200, 1100), (880, 1100)), DIM, 4, 0.8 * a, 0.3)            # ceiling
    stroke(c, line((-20, FLOOR), (W + 20, FLOOR)), DIM, 5, a, 0.5)
    if hole > 0:
        fill(c, circle(560, 960, 34 * hole), BG1, a); stroke(c, circle(560, 960, 34 * hole), FIRE, 4, a * hole, 0.8)
        fill(c, circle(560, 1100, 26 * hole), BG1, a)


def couch(c, x, y, a=1.0):
    p = poly((x - 170, y), (x - 170, y - 110), (x - 140, y - 110), (x - 140, y - 60), (x + 140, y - 60),
             (x + 140, y - 110), (x + 170, y - 110), (x + 170, y))
    fill(c, p, (90, 60, 140), 0.5 * a); stroke(c, p, PINK, 5, a, 0.6)
    stroke(c, poly((x - 140, y - 60), (x - 140, y - 170), (x + 140, y - 170), (x + 140, y - 60), close=False), PINK, 5, a, 0.6)


def radio(c, x, y, a=1.0, hit=0.0):
    stroke(c, poly((x - 50, y), (x - 50, y - 70), (x + 50, y - 70), (x + 50, y)), CYAN, 5, a, 0.7)
    stroke(c, circle(x - 18, y - 35, 18), CYAN, 3, a, 0.3)
    for i in range(3): stroke(c, line((x + 12, y - 55 + i * 14), (x + 38, y - 55 + i * 14)), CYAN, 3, a, 0.2)
    stroke(c, line((x, y), (x, y + 60)), DIM, 4, a, 0.2)                     # little table
    stroke(c, line((x - 60, y), (x + 60, y)), DIM, 5, a, 0.2)


def sky_stars(c, t):
    stage(c, t, ground=False)


def sc_hook(c, t):
    sky_stars(c, t)
    k = seg(t, -0.6, T_SMASH)                                   # flight to the roof (already under way on frame 0)
    x = lerp(800, 560, ein(k) * 0.6 + k * 0.4); y = lerp(680, 960, ein(k) * 0.6 + k * 0.4)
    sh = punch(t, T_SMASH, 16)
    with cam(c, 1.0 + 0.04 * seg(t, T_SMASH, S[1]), W / 2, H / 2, sh, t):
        house(c, t, hole=seg(t, T_SMASH, T_SMASH + 0.1))
        couch(c, 540, FLOOR)
        watt(c, 470, FLOOR - 60, 0.85, t, legs=False, look=0.4 if t < T_SMASH else -0.8, fear=seg(t, T_SMASH, T_SMASH + 0.2))
        if t < T_SMASH:
            trail(c, x + 150, y - 190, x, y); rock(c, x, y, 36, t, 1.0, 1.0, t * 200)
        else:
            k2 = seg(t, T_SMASH, T_SMASH + 0.5)
            yy = lerp(960, 1180, eout(k2))
            if yy < 1100 or True: rock(c, 560, yy, 32, t, 1.0, 1 - k2, t * 200)
            sparks(c, 560, 960, t, T_SMASH, 16, FIRE, 280)
    if t >= T_WOMAN - 0.2:
        text(c, "NAPPING ON HER COUCH", W / 2, 1640, 50, PINK, seg(t, T_WOMAN - 0.2, T_WOMAN + 0.1), wt_="ExtraBold")
    text(c, "ALABAMA, 1954", W / 2, 1720, 40, DIM, 1.0, wt_="ExtraBold")
    cap(c, "A SPACE ROCK", t, -0.4, S[1] - 0.08, 300, 104, WHITE)
    cap(c, "THROUGH THE ROOF", t, -0.4, S[1] - 0.08, 428, 104, FIRE)


def sc_rock(c, t):
    stage(c, t, ground=False)
    rock(c, W / 2, 820, 170, t, 1.0, 0.0, t * 12)
    text(c, "METEORITE", W / 2, 1050, 48, ROCKC, seg(t, T_BLACK, T_BLACK + 0.3), wt_="ExtraBold")
    # a dial scale that swings to almost 4 kg
    cx, cy, r = W / 2, 1420, 200
    stroke(c, circle(cx, cy, r), WHITE, 6, 1.0, 0.5)
    for i in range(6):
        ang = math.radians(-210 + 240 * i / 5)
        stroke(c, line((cx + math.cos(ang) * r * 0.82, cy + math.sin(ang) * r * 0.82),
                       (cx + math.cos(ang) * r * 0.95, cy + math.sin(ang) * r * 0.95)), WHITE, 4, 0.8, 0.2)
        text(c, "%d" % i, cx + math.cos(ang) * r * 0.66, cy + math.sin(ang) * r * 0.66, 34, DIM, 1.0, wt_="ExtraBold")
    v = 3.86 * back(seg(t, S[1] + 0.2, T_KG + 0.1), 1.2)
    ang = math.radians(-210 + 240 * v / 5)
    stroke(c, line((cx, cy), (cx + math.cos(ang) * r * 0.8, cy + math.sin(ang) * r * 0.8)), GOLD, 7, 1.0, 0.9)
    fill(c, circle(cx, cy, 12), GOLD, 1.0)
    text(c, "kg", cx, cy + 90, 36, DIM, 1.0, wt_="ExtraBold")
    if t >= T_KG:
        text(c, "3.86 kg", cx, cy + 300, 72, GOLD, seg(t, T_KG, T_KG + 0.25))
    cap(c, "ALMOST 4 kg", t, S[1], S[2] - 0.08, 330, 112, WHITE)


def sc_bounce(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.7, 560, 1370, punch(t, T_HIP, 12) + punch(t, T_RADIO, 8), t):
        c.save(); c.clipRect(skia.Rect.MakeLTRB(-200, 1075, W + 200, H))
        house(c, t, hole=1.0)
        couch(c, 540, FLOOR)
        radio(c, 790, 1420)
        bx, by = 470, FLOOR - 60
        watt(c, bx, by, 0.85, t, legs=False, look=0.7, fear=seg(t, T_HIP, T_HIP + 0.2) * (1 - seg(t, T_FINE, T_FINE + 0.3)))
        p = skia.Path(); p.moveTo(560, 1100); p.lineTo(780, 1350); p.quadTo(700, 1240, 515, 1400)
        m = skia.PathMeasure(p, False); Lp = m.getLength(); L1 = math.hypot(220, 250)
        if t < T_RADIO: u = L1 * seg(t, S[2] - 0.04, T_RADIO)
        else: u = L1 + (Lp - L1) * eout(seg(t, T_RADIO, T_HIP))
        stroke(c, p, FIRE, 4, 0.6, 0.6, dash=[14, 12], trim=(0, max(0.004, u / Lp)))
        pos, _ = m.getPosTan(min(u, Lp - 0.1))
        rock(c, pos.x() if t < T_HIP + 0.05 else 560, pos.y() if t < T_HIP + 0.05 else 1470, 24, t, 1.0, 0.0, t * 300)
        ring(c, 780, 1350, t, T_RADIO, 90, CYAN)
        if t >= T_BRUISE - 0.2:
            fill(c, circle(512, 1405, 22), BRU, 0.7 * seg(t, T_BRUISE - 0.2, T_BRUISE + 0.2))
        c.restore()
    if t >= T_RADIO - 0.1: text(c, "OFF THE RADIO", W / 2, 1320, 50, CYAN, seg(t, T_RADIO - 0.1, T_RADIO + 0.2), wt_="ExtraBold")
    if t >= T_HIP: text(c, "INTO HER HIP", W / 2, 1400, 50, FIRE, seg(t, T_HIP, T_HIP + 0.2), wt_="ExtraBold")
    if t >= T_FINE - 0.1:
        a = seg(t, T_FINE - 0.1, T_FINE + 0.2)
        p = poly((230, 1600), (280, 1650), (380, 1540), close=False)
        stroke(c, p, GREEN, 12, a, 1.0)
        text(c, "SHE WAS FINE", 640, 1600, 64, GREEN, a)
    cap(c, "A HUGE BRUISE", t, T_BRUISE - 0.1, S[3] - 0.08, 330, 104, BRU)
    cap(c, "BOUNCE!", t, S[2], T_BRUISE - 0.25, 330, 120, WHITE)


def sc_pillow(c, t):
    stage(c, t, ground=False)
    y = 1300
    c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 470, W, H))
    with cam(c, 1.7, 420, y - 60, punch(t, T_PILLOW, 12), t):
        stroke(c, poly((120, y + 160), (120, y - 140), (160, y - 140), (160, y), (960, y), (960, y + 160), close=False), WHITE, 6, 1.0, 0.5)
        stroke(c, line((120, y), (960, y)), WHITE, 6, 1.0, 0.5)
        pil = skia.Path(); pil.addRoundRect(skia.Rect.MakeLTRB(180, y - 80, 520, y), 40, 40)
        fill(c, pil, CYAN, 0.25); stroke(c, pil, CYAN, 5, 1.0, 0.6)
        bl = skia.Path(); bl.moveTo(470, y); bl.cubicTo(520, y - 110, 900, y - 110, 950, y)
        fill(c, bl, (60, 70, 150), 0.5); stroke(c, bl, DIM, 5, 1.0, 0.4)
        fill(c, circle(440, y - 90, 54), WHITE, 1.0)                               # the sleeper's head
        for dx in (-14, 14): fill(c, circle(440 + dx, y - 92, 5), (24, 26, 32), 1.0)
        k = seg(t, T_PILLOW - 0.5, T_PILLOW)
        ry = lerp(400, y - 70, ein(k))
        if k < 1: trail(c, 270, ry - 300, 270, ry, 0.7 * k)
        rock(c, 270, ry, 46, t, 1.0, 0.0 if k >= 1 else 0.6, t * 90 * (1 - k))
        sparks(c, 270, y - 70, t, T_PILLOW, 10, CYAN, 160)
        if t >= T_HEAD:
            dim_arrow(c, 316, 386, y - 170, "", GOLD, seg(t, T_HEAD, T_HEAD + 0.4), px=30, tick=12)
    c.restore()
    if t >= T_HEAD: text(c, "CENTIMETERS FROM HER HEAD", W / 2, 1420, 50, GOLD, seg(t, T_HEAD, T_HEAD + 0.3), wt_="ExtraBold")
    text(c, "CANADA, 2021", W / 2, 1640, 52, CYAN, seg(t, T_CANADA - 0.2, T_CANADA + 0.1))
    cap(c, "ON HER PILLOW", t, S[3], S[4] - 0.08, 330, 104, WHITE)


def sc_first(c, t):
    stage(c, t, ground=False)
    a = back(seg(t, S[4], S[4] + 0.35))
    cx, cy = W / 2, 980
    for i in range(16):
        ang = 2 * math.pi * i / 16 + t * 0.3
        stroke(c, line((cx + math.cos(ang) * 290, cy + math.sin(ang) * 290), (cx + math.cos(ang) * 360, cy + math.sin(ang) * 360)), GOLD, 5, 0.5, 0.5)
    stroke(c, circle(cx, cy, 250 * a), GOLD, 10, 1.0, 1.0)
    stroke(c, circle(cx, cy, 220 * a), GOLD, 3, 0.6, 0.3)
    text(c, "ANN HODGES", cx, cy - 90, 60, WHITE, seg(t, S[4] + 0.1, S[4] + 0.4))
    text(c, "1ST", cx, cy + 20, 130, GOLD, seg(t, T_FIRST - 0.1, T_FIRST + 0.2), 0.8 + 0.2 * back(seg(t, T_FIRST - 0.1, T_FIRST + 0.2)))
    text(c, "CONFIRMED INJURY", cx, cy + 130, 40, WHITE, seg(t, T_CONF, T_CONF + 0.3), wt_="ExtraBold")
    ring(c, cx, cy, t, T_FIRST, 380, GOLD)
    cap(c, "STILL THE ONLY ONE", t, S[4], S[5] - 0.08, 330, 92, WHITE) if False else cap(c, "THE FIRST, EVER", t, S[4], S[5] - 0.08, 330, 104, WHITE)


def globe(c, cx, cy, r, a=1.0):
    fill(c, circle(cx, cy, r), (30, 80, 170), 0.7 * a); stroke(c, circle(cx, cy, r), CYAN, 5, a, 0.6)
    for dx, dy, rx, ry in ((-0.4, -0.3, 0.25, 0.32), (0.25, -0.45, 0.22, 0.16), (0.35, 0.15, 0.15, 0.3), (-0.15, 0.55, 0.2, 0.12)):
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(cx + (dx - rx) * r, cy + (dy - ry) * r, cx + (dx + rx) * r, cy + (dy + ry) * r))
        fill(c, o, (80, 170, 100), 0.75 * a)


def sc_odds(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1000, 380
    hx, hy = cx + 0.35 * r, cy + 0.15 * r            # the tiny house on a continent
    z = 1.0 + 4.5 * ein(seg(t, T_TINY - 0.6, T_TINY + 0.4))
    with cam(c, z, lerp(cx, hx, seg(z, 1, 3)), lerp(cy, hy, seg(z, 1, 3)), 0, t):
        globe(c, cx, cy, r)
        rs = np.random.RandomState(5)
        for i in range(34):
            ang = rs.rand() * 2 * math.pi; rr = math.sqrt(rs.rand()) * r * 0.95
            px, py = cx + math.cos(ang) * rr, cy + math.sin(ang) * rr
            tt = S[5] + 0.1 + i * 0.06
            if t >= tt and math.hypot(px - hx, py - hy) > 45: fill(c, circle(px, py, 7 * min(1.0, 1.6 / z)), FIRE, 0.9)
        p = poly((hx - 6, hy + 4), (hx - 6, hy - 2), (hx, hy - 7), (hx + 6, hy - 2), (hx + 6, hy + 4))
        stroke(c, p, WHITE, 1.2, 1.0, 0.4)
    if t < T_TINY - 0.3:
        text(c, "71% OF EARTH IS OCEAN", W / 2, 1520, 54, CYAN, seg(t, T_OCEAN - 0.2, T_OCEAN + 0.1))
    else:
        text(c, "YOUR ROOF", W / 2, 1520, 64, GOLD, seg(t, T_TINY - 0.1, T_TINY + 0.2))
    cap(c, "TINY TARGET", t, T_TINY - 0.1, S[6] - 0.02, 330, 112, GOLD)
    cap(c, "WHAT ARE THE ODDS?", t, S[5], T_TINY - 0.25, 330, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_rock), (S[2] - 0.04, sc_bounce), (S[3] - 0.04, sc_pillow),
          (S[4] - 0.04, sc_first), (S[5] - 0.04, sc_odds)]


def cues():
    return sorted([(0.02, "open"), (T_SMASH, "drop"), (S[1] - 0.04, "cut"), (T_KG, "ding"), (S[2] - 0.04, "cut"),
                   (T_RADIO, "pick"), (T_HIP, "drop"), (T_FINE, "ding2"), (S[3] - 0.04, "cut"), (T_PILLOW, "drop"),
                   (S[4] - 0.04, "cut"), (T_FIRST, "land"), (S[5] - 0.04, "cut"), (T_TINY, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=(T_TINY - 1.2, T_TINY), hush=(T_HIP - 0.05, T_HIP + 0.4),
    sheet=[0.0, T_SMASH + 0.15, T_COUCH + 0.3, T_KG + 0.5, T_RADIO + 0.2, T_BRUISE + 0.3, T_FINE + 0.4, T_PILLOW + 0.3,
           T_HEAD + 0.6, T_CONF + 0.5, T_OCEAN + 0.4, T_TINY + 0.6])
