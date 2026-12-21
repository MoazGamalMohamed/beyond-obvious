# -*- coding: utf-8 -*-
"""WL-385 "Why Does This Icicle Freeze Everything It Touches?" -- Apr 20 2027, A slot. Neon kit episode.

Spine: hook (under Antarctic sea ice an ice finger grows down to the seafloor and freezes what it touches) -> name
(brinicle = brine icicle) -> why (freezing sea water pushes salt out into super-cold, extra-salty brine) -> brine is
denser, sinks, freezes the normal sea water around it into a hollow ice tube -> at the bottom it spreads a web of ice
that traps starfish and sea urchins -> first filmed in 2011 (time-lapse, a few hours). Slate fact checked.
"""
SPEC = {
    "id": "WL-385", "slug": "brinicle",
    "title": "Why Does This Icicle Freeze Everything It Touches? 🧊",
    "lines": ["Under Antarctic sea ice, a finger of ice grows all the way down to the seafloor, and freezes everything it touches.",
              "It's called a brinicle, a brine icicle.",
              "When sea water freezes, the salt gets squeezed out into super cold, extra salty brine.",
              "That brine is heavier, so it sinks, and freezes the sea water around it into a hollow tube of ice.",
              "At the bottom, it spreads out in a web of ice, trapping starfish and sea urchins.",
              "In 2011, a film crew caught one growing on camera for the first time.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "say": {1: "It's called a brinnicle, a brine icicle."},
    "sources": ["Brinicles: brine rejected from forming sea ice is colder than the sea's freezing point and denser, sinks and freezes surrounding sea water into a hollow tube (Martin 1974, J. Glaciology; Cartwright et al. 2013, Langmuir)",
                "Reaching the seabed it spreads a 'web of ice' that kills slow animals such as starfish and sea urchins",
                "First filmed by BBC Frozen Planet crew (H. Miller, D. Fox) in 2011 at Little Razorback Island, Antarctica, time-lapse over several hours"],
    "next_tease": "WHAT IF YOU HICCUPED FOR 68 YEARS?",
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


T_FING = CW("finger", S[0], S[0] + 1.6)
T_FLOOR = CW("floor", S[0], S[0] + 4.0)
T_FREEZE = CW("freezes", S[0], S[0] + 4.8)
T_BRIN = CW("brinicle", S[1], S[1] + 0.8)
T_ICIC = CW("icicle", S[1] + 1.0, S[1] + 2.0)
T_SALT = CW("salt", S[2], S[2] + 1.6)
T_SQ = CW("squeezed", S[2], S[2] + 2.0)
T_BRINE = CW("brine", S[2] + 1.5, S[2] + 4.0)
T_HEAVY = CW("heavier", S[3], S[3] + 0.6)
T_SINK = CW("sinks", S[3], S[3] + 1.4)
T_HOLLOW = CW("hollow", S[3] + 2.0, S[3] + 4.2)
T_BOTTOM = CW("bottom", S[4], S[4] + 0.5)
T_WEB = CW("web", S[4], S[4] + 1.6)
T_STAR = CW("starfish", S[4] + 1.5, S[4] + 3.2)
T_FILM = CW("film", S[5], S[5] + 1.6)
T_CAM = CW("camera", S[5], S[5] + 3.2)
T_FIRSTT = CW("first", S[5] + 2.5, S[5] + 3.8)

ICE = (200, 240, 255); SEA0, SEA1 = (10, 40, 70), (2, 8, 22); BRINE = GOLD; STAR = (255, 120, 90); URCH = (200, 120, 255)
ICE_Y, FLOOR_Y, TX = 600, 1640, 540


def sea(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, ICE_Y), (0, H)], [col(SEA0), col(SEA1)])
    c.drawRect(skia.Rect.MakeLTRB(0, ICE_Y, W, H), skia.Paint(Shader=sh))
    fill(c, skia.Rect.MakeLTRB(-20, 500, W + 20, ICE_Y) and poly((-20, 500), (W + 20, 500), (W + 20, ICE_Y), (700, ICE_Y + 18), (380, ICE_Y + 10), (-20, ICE_Y)), ICE, 0.25)
    stroke(c, poly((-20, ICE_Y), (380, ICE_Y + 10), (700, ICE_Y + 18), (W + 20, ICE_Y), close=False), ICE, 5, 0.9, 0.6)
    text(c, "SEA ICE", 900, 550, 34, ICE, 0.8, wt_="ExtraBold")
    p = skia.Path(); p.moveTo(-20, FLOOR_Y)
    for i in range(1, 13): p.lineTo(-20 + i * 95, FLOOR_Y + 14 * math.sin(i * 1.7))
    stroke(c, p, DIM, 5, 0.9, 0.4)


def tube(c, t, y1, a=1.0, w0=46):
    """the brinicle from the ice down to y1 (tapers, frosty edges)"""
    if y1 <= ICE_Y + 4: return
    p = skia.Path()
    p.moveTo(TX - w0, ICE_Y + 10)
    p.cubicTo(TX - w0 * 0.7, ICE_Y + 200, TX - 26, y1 - 200, TX - 16, y1)
    p.lineTo(TX + 16, y1)
    p.cubicTo(TX + 26, y1 - 200, TX + w0 * 0.7, ICE_Y + 200, TX + w0, ICE_Y + 10)
    p.close()
    glow_blob(c, TX, (ICE_Y + y1) / 2, 260, ICE, 0.16 * a)
    fill(c, p, ICE, 0.32 * a); stroke(c, p, ICE, 5, a, 0.9)
    rs = np.random.RandomState(2)
    for i in range(int((y1 - ICE_Y) / 40)):
        yy = ICE_Y + 30 + i * 40; s = 1 if i % 2 else -1
        x0 = TX + s * (16 + (w0 - 16) * (1 - (yy - ICE_Y) / max(1, y1 - ICE_Y)) * 0.8)
        stroke(c, line((x0, yy), (x0 + s * (14 + 10 * rs.rand()), yy - 10)), WHITE, 3, 0.7 * a, 0.3)


def starfish(c, x, y, s, t, frost=0.0, a=1.0):
    p = skia.Path()
    for i in range(10):
        ang = -math.pi / 2 + i * math.pi / 5; r = s if i % 2 == 0 else s * 0.42
        (p.moveTo if i == 0 else p.lineTo)(x + math.cos(ang) * r, y + math.sin(ang) * r * 0.55)
    p.close()
    cc = tuple(int(lerp(STAR[j], ICE[j], frost)) for j in range(3))
    fill(c, p, cc, 0.45 * a); stroke(c, p, cc, 4, a, 0.7)


def urchin(c, x, y, s, t, frost=0.0, a=1.0):
    cc = tuple(int(lerp(URCH[j], ICE[j], frost)) for j in range(3))
    p = skia.Path()
    for i in range(14):
        ang = math.pi + i * math.pi / 13
        p.moveTo(x + math.cos(ang) * s * 0.9, y + math.sin(ang) * s * 0.9)
        p.lineTo(x + math.cos(ang) * s * 1.6, y + math.sin(ang) * s * 1.6)
    stroke(c, p, cc, 3, a, 0.5)
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - s, y - s, x + s, y + s), 180, 180); q.close()
    fill(c, q, cc, 0.5 * a); stroke(c, q, cc, 4, a, 0.6)


WEB = [(-1, 0.0), (1, 0.0), (-1, 0.35), (1, 0.3), (-1, -0.2), (1, -0.25)]


def web(c, k, a=1.0):
    for j, (sdir, cur) in enumerate(WEB):
        p = skia.Path(); p.moveTo(TX, FLOOR_Y)
        L = 460 + 40 * (j % 3)
        p.quadTo(TX + sdir * L * 0.5, FLOOR_Y + 20 + cur * 60, TX + sdir * L, FLOOR_Y + 6 + cur * 30)
        stroke(c, p, ICE, 7, a, 1.0, trim=(0, max(0.004, k)))


CRIT = [(260, 1630, "s"), (800, 1636, "u"), (130, 1650, "u"), (950, 1640, "s")]


def critters(c, t, frost_of):
    for x, y, kind in CRIT:
        f = frost_of(x)
        (starfish if kind == "s" else urchin)(c, x, y, 52 if kind == "s" else 34, t, f)
        if f > 0.5: text(c, "❄", x, y - 70, 30, ICE, 0.0)


def sc_hook(c, t):
    sea(c, t)
    y1 = lerp(1250, FLOOR_Y, eout(seg(t, 0.0, T_FLOOR)))
    tube(c, t, y1)
    k = seg(t, T_FREEZE - 0.2, T_FREEZE + 1.4)
    web(c, k)
    critters(c, t, lambda x: seg(k, abs(x - TX) / 520 - 0.05, abs(x - TX) / 520 + 0.15))
    text(c, "ANTARCTICA", W / 2, 1780, 44, DIM, 1.0, wt_="ExtraBold")
    cap(c, "AN ICICLE THAT", t, -0.4, S[1] - 0.08, 300, 100, WHITE)
    cap(c, "FREEZES THE SEA", t, -0.4, S[1] - 0.08, 428, 104, CYAN)


def sc_name(c, t):
    stage(c, t, ground=False); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 480, W, H))
    with cam(c, 1.8, TX, 860, 0, t):
        sea(c, t); tube(c, t, FLOOR_Y)
    c.restore()
    a = seg(t, T_BRIN - 0.2, T_BRIN + 0.1)
    text(c, "BRINE +", 230, 1300, 70, GOLD, seg(t, T_ICIC - 0.3, T_ICIC))
    text(c, "ICICLE", 850, 1300, 70, ICE, seg(t, T_ICIC - 0.1, T_ICIC + 0.2))
    cap(c, "A BRINICLE", t, S[1], S[2] - 0.08, 330, 120, ICE)


def sc_salt(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[2] + 0.1, T_SQ + 0.6)
    rs = np.random.RandomState(4)
    for i in range(6):                       # hex ice lattice (water)
        for j in range(5):
            x = 200 + i * 110 + (55 if j % 2 else 0); y = 720 + j * 95
            stroke(c, circle(x, y, 22), CYAN, 4, 1.0, 0.5)
            if i < 5: stroke(c, line((x + 22, y), (x + 88, y)), CYAN, 3, 0.5 * k, 0.3)
    for i in range(14):                      # salt squeezed out downward
        x0 = 200 + (i % 7) * 110 + 55; y0 = 760 + (i // 7) * 190
        x1 = 260 + (i % 7) * 90 + rs.rand() * 30; y1 = 1330 + (i // 7) * 60 + rs.rand() * 30
        kk = eout(seg(t, T_SQ - 0.3 + i * 0.03, T_SQ + 0.5 + i * 0.03))
        fill(c, circle(lerp(x0, x1, kk), lerp(y0, y1, kk), 13), GOLD, 1.0)
    text(c, "FREEZING SEA WATER", W / 2, 610, 48, CYAN, seg(t, S[2] + 0.1, S[2] + 0.4), wt_="ExtraBold")
    text(c, "SALT", W / 2, 1210, 44, GOLD, seg(t, T_SALT - 0.1, T_SALT + 0.2))
    if t >= T_BRINE - 0.3:
        b = seg(t, T_BRINE - 0.3, T_BRINE)
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(200, 1280, 880, 1480), 50, 50); p = skia.Path(); p.addRRect(r)
        stroke(c, p, GOLD, 5, b, 0.8, dash=[18, 12], phase=-t * 40)
        text(c, "BRINE: SUPER COLD, EXTRA SALTY", W / 2, 1580, 44, GOLD, b, wt_="ExtraBold")
    cap(c, "SALT GETS SQUEEZED OUT", t, S[2], S[3] - 0.08, 330, 76, WHITE)


def sc_sink(c, t):
    stage(c, t, ground=False); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 480, W, H))
    pan = eout(seg(t, S[3], S[4] - 0.2))
    with cam(c, 1.5, TX, lerp(980, 1300, pan), 0, t):
        sea(c, t)
        y1 = lerp(900, FLOOR_Y, eout(seg(t, S[3], T_HOLLOW + 0.6)))
        tube(c, t, y1, w0=60)
        for i in range(10):                  # brine falling down the core
            yy = ICE_Y + ((t * 220 + i * 110) % max(60, y1 - ICE_Y))
            stroke(c, line((TX, yy), (TX, yy + 40)), GOLD, 7, seg(t, T_SINK - 0.4, T_SINK), 0.9)
    c.restore()
    if t >= T_HEAVY - 0.2: text(c, "HEAVY BRINE SINKS", W / 2, 1740, 56, GOLD, seg(t, T_HEAVY - 0.2, T_HEAVY + 0.1))
    if t >= T_HOLLOW - 0.2: text(c, "ICE GROWS AROUND IT", W / 2, 1820, 50, ICE, seg(t, T_HOLLOW - 0.2, T_HOLLOW + 0.1), wt_="ExtraBold")
    cap(c, "A HOLLOW ICE TUBE", t, S[3], S[4] - 0.08, 330, 96, WHITE)


def sc_web(c, t):
    stage(c, t, ground=False); c.save(); c.clipRect(skia.Rect.MakeLTRB(0, 480, W, H))
    with cam(c, 1.1, TX, 1250, punch(t, T_WEB, 6), t):
        sea(c, t); tube(c, t, FLOOR_Y)
        k = seg(t, T_WEB - 0.3, T_STAR + 0.8)
        web(c, k)
        critters(c, t, lambda x: seg(k, abs(x - TX) / 520 - 0.05, abs(x - TX) / 520 + 0.15))
    c.restore()
    text(c, "TRAPPED IN ICE", W / 2, 1800, 50, ICE, seg(t, T_STAR, T_STAR + 0.3), wt_="ExtraBold")
    cap(c, "A WEB OF ICE", t, S[4], S[5] - 0.08, 330, 110, ICE)


def sc_film(c, t):
    sea(c, t)
    y1 = lerp(ICE_Y + 40, FLOOR_Y, eout(seg(t, S[5], S[6] - 0.3)))
    tube(c, t, y1)
    m, L, a = 120, 70, 1.0                   # camera viewfinder
    for (x, y, sx, sy) in ((m, 520, 1, 1), (W - m, 520, -1, 1), (m, 1720, 1, -1), (W - m, 1720, -1, -1)):
        stroke(c, poly((x, y + sy * L), (x, y), (x + sx * L, y), close=False), WHITE, 6, a, 0.6)
    if (t * 2) % 2 < 1.3: fill(c, circle(m + 40, 1660, 14), RED, 1.0)
    text(c, "REC", m + 110, 1660, 36, RED, 1.0, wt_="ExtraBold")
    text(c, "TIME-LAPSE", W - m - 140, 1660, 36, WHITE, 1.0, wt_="ExtraBold")
    if t >= T_FIRSTT - 0.2:
        r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(150, 1040, W - 150, 1160), 30, 30); bp = skia.Path(); bp.addRRect(r)
        fill(c, bp, BG1, 0.85 * seg(t, T_FIRSTT - 0.2, T_FIRSTT + 0.1)); stroke(c, bp, GOLD, 4, seg(t, T_FIRSTT - 0.2, T_FIRSTT + 0.1), 0.6)
        text(c, "FIRST TIME ON CAMERA", W / 2, 1100, 56, GOLD, seg(t, T_FIRSTT - 0.2, T_FIRSTT + 0.1))
    cap(c, "FILMED IN 2011", t, S[5], S[6] - 0.02, 330, 108, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_name), (S[2] - 0.04, sc_salt), (S[3] - 0.04, sc_sink),
          (S[4] - 0.04, sc_web), (S[5] - 0.04, sc_film)]


def cues():
    return sorted([(0.02, "open"), (T_FREEZE, "ding"), (S[1] - 0.04, "cut"), (T_ICIC, "land"), (S[2] - 0.04, "cut"),
                   (T_BRINE, "ding"), (S[3] - 0.04, "cut"), (T_SINK, "pick"), (T_HOLLOW, "ding2"), (S[4] - 0.04, "cut"),
                   (T_WEB, "drop"), (S[5] - 0.04, "cut"), (T_FIRSTT, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"), (S[5], END + 1, "C")],
    riser=(T_SINK, T_HOLLOW), hush=(T_WEB - 0.05, T_WEB + 0.5),
    sheet=[0.0, T_FREEZE + 0.8, T_ICIC + 0.5, T_SQ + 0.4, T_BRINE + 0.5, T_SINK + 0.5, T_HOLLOW + 0.6, T_WEB + 0.4,
           T_STAR + 0.8, T_CAM + 0.2, T_FIRSTT + 0.5])
