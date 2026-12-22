# -*- coding: utf-8 -*-
"""WL-355 "Why Is Jupiter's Storm Bigger Than Earth Shrinking?" -- Apr 5 2027, A slot. Neon kit episode.

Spine: hook (once ~3 Earths wide, shrinking for 140+ years) -> 1880s ~40,000 km -> now ~14,000 km, still wider than
Earth (12,742 km) -> winds ~430 km/h -> why: unknown; it may be swallowing fewer small storms (hypothesis).
"""
SPEC = {
    "id": "WL-355", "slug": "great-red-spot",
    "title": "Why Is Jupiter's Storm Bigger Than Earth Shrinking? 🌀",
    "lines": ["Jupiter's Great Red Spot was once three Earths wide, and it's been shrinking for over a hundred and forty years.",
              "In the eighteen eighties, it stretched about forty thousand kilometers across.",
              "Today it's about fourteen thousand. Still wider than our whole planet.",
              "Its winds whip around at about four hundred thirty kilometers per hour, and its roots reach hundreds of kilometers down.",
              "Why is it shrinking? Nobody knows for sure. It may be swallowing fewer small storms.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.10,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ['NASA / Hubble: Great Red Spot ~40,000 km (about 3 Earth diameters) in the late 1800s; observed continuously since at least 1831',
                'NASA Juno / Hubble: ~16,350 km in 2017, ~14,000 km by 2023 (Simon et al.); Earth diameter 12,742 km',
                'Hubble: outer winds ~430 km/h (some measurements higher)', 'Juno microwave radiometer (Bolton et al. 2021 Science): GRS extends ~350-500 km below the cloud tops',
                'Cause of shrinking unresolved; reduced feeding by small storms is one leading idea (Morales-Juberias et al. 2024, GRL)'],
    "next_tease": "WHAT IF YOU COULD BREATHE LIQUID?",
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


T_THREE = CW("three", S[0], S[0] + 1.9)
T_SHRINK = CW("shrinking", S[0], S[0] + 3.9)
T_1880 = CW("1880", S[1], S[1] + 0.2)
T_40 = CW("40", S[1], S[1] + 2.2)
T_TODAY = CW("today", S[2], S[2])
T_14 = CW("14", S[2], S[2] + 0.6)
T_WIDER = CW("wider", S[2], S[2] + 2.4)
T_WINDS = CW("winds", S[3], S[3])
T_430 = CW("430", S[3], S[3] + 1.4)
T_ROOTS = CW("roots", S[3], S[3] + 4.4)
T_WHY = CW("why", S[4], S[4])
T_NOBODY = CW("nobody", S[4], S[4] + 1.0)
T_SWAL = CW("swallowing", S[4], S[4] + 3.0)

PX = 900 / 40000.0                       # px per km: everything on this scale
SPOT = (225, 90, 70)
BAND1 = (215, 175, 130)
BAND2 = (170, 120, 90)
EARTHC = (80, 150, 255)


def bands(c, t, y0=480, y1=H, a=1.0):
    n = 9; h = (y1 - y0) / n
    for i in range(n):
        cc = BAND1 if i % 2 == 0 else BAND2
        fill(c, poly((-20, y0 + i * h), (W + 20, y0 + i * h), (W + 20, y0 + (i + 1) * h), (-20, y0 + (i + 1) * h)), cc, 0.22 * a)
        p = skia.Path()
        for j in range(41):
            x = -20 + (W + 40) * j / 40
            yy = y0 + i * h + 10 * math.sin(x / 70 + t * (0.4 + 0.1 * i) + i)
            (p.moveTo if j == 0 else p.lineTo)(x, yy)
        stroke(c, p, cc, 3, 0.5 * a, 0.3)


def spot(c, x, y, wkm, t, a=1.0, dashed=False, colr=SPOT):
    rx = wkm * PX / 2; ry = rx * 0.62
    o = skia.Rect.MakeLTRB(x - rx, y - ry, x + rx, y + ry)
    p = skia.Path(); p.addOval(o)
    if dashed:
        stroke(c, p, colr, 5, a, 0.6, dash=[18, 12], phase=-t * 40); return
    sh = skia.GradientShader.MakeRadial((x, y), rx, [col((250, 150, 110), a), col(colr, a), col((150, 50, 40), 0.9 * a)], [0, 0.6, 1])
    c.save(); c.translate(x, y); c.scale(1, 0.62); c.translate(-x, -y)
    c.drawCircle(x, y, rx, skia.Paint(AntiAlias=True, Shader=sh))
    for i in range(4):                                        # swirling streamlines
        r = rx * (0.3 + 0.17 * i)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), (t * (60 - i * 10) + i * 80) % 360, 200)
        stroke(c, arc, (255, 210, 180), 3, 0.6 * a, 0.3)
    c.restore()
    stroke(c, p, (255, 180, 150), 4, a, 0.6)


def earth(c, x, y, a=1.0):
    r = 12742 * PX / 2
    fill(c, circle(x, y, r), EARTHC, a)
    for dx, dy, rr in ((-0.3, -0.2, 0.35), (0.35, 0.25, 0.28)):
        fill(c, circle(x + dx * r, y + dy * r, rr * r), (90, 190, 120), 0.85 * a)
    stroke(c, circle(x, y, r), WHITE, 3, 0.8 * a, 0.4)


def hookcap(c, t, l1, l2, t1, c2=SPOT, px=82):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    bands(c, t)
    cy = 1050
    w = lerp(40000, 14000, smooth(seg(t, T_SHRINK - 0.4, S[1] - 0.2)))   # it shrinks before your eyes
    spot(c, W / 2, cy, 40000, t, 0.8, dashed=True, colr=WHITE)
    spot(c, W / 2, cy, w, t, 1.0)
    k = seg(t, T_THREE - 0.3, T_THREE + 0.2) * (1 - seg(t, T_SHRINK, T_SHRINK + 0.4))
    for i in (-1, 0, 1):
        earth(c, W / 2 + i * 12742 * PX * 1.02, cy, k)
    if t >= T_THREE:
        text(c, "ONCE 3 EARTHS WIDE", W / 2, 1460, 60, WHITE, seg(t, T_THREE, T_THREE + 0.3))
    hookcap(c, t, "JUPITER'S GIANT STORM", "IS SHRINKING", S[1] - 0.1, SPOT, 76)


def sc_1880(c, t):
    stage(c, t, ground=False)
    bands(c, t, a=0.6)
    cy = 1050
    spot(c, W / 2, cy, 40000, t, 1.0, colr=(200, 110, 80))
    a = seg(t, T_1880 - 0.2, T_1880 + 0.2)
    text(c, "1880s", W / 2, 700, 110, (230, 200, 160), a)
    if t >= T_40 - 0.3:
        dim_arrow(c, W / 2 - 450, W / 2 + 450, cy + 330, "≈ 40,000 km", WHITE, seg(t, T_40 - 0.3, T_40 + 0.4), px=64)
    cap(c, "AT ITS BIGGEST", t, S[1], S[2] - 0.08, 320, 96, WHITE)


def sc_today(c, t):
    stage(c, t, ground=False)
    bands(c, t, a=0.6)
    cy = 1000
    spot(c, W / 2, cy, 40000, t, 0.5, dashed=True, colr=(230, 200, 160))
    text(c, "1880s", W / 2, cy - 330, 40, (230, 200, 160), 0.8, wt_="ExtraBold")
    spot(c, W / 2, cy, 14000, t, 1.0)
    if t >= T_14 - 0.3:
        dim_arrow(c, W / 2 - 7000 * PX, W / 2 + 7000 * PX, cy + 160, "≈ 14,000 km", GOLD, seg(t, T_14 - 0.3, T_14 + 0.3), px=56)
    if t >= T_WIDER - 0.2:
        b = seg(t, T_WIDER - 0.2, T_WIDER + 0.2)
        earth(c, W / 2, 1480, b)
        dim_arrow(c, W / 2 - 12742 * PX / 2, W / 2 + 12742 * PX / 2, 1660, "EARTH 12,742 km", EARTHC, b, px=44)
    cap(c, "TODAY", t, S[2], S[3] - 0.08, 320, 112, WHITE)


def sc_winds(c, t):
    stage(c, t, ground=False)
    # NEW: a side cutaway: the storm's swirl on top, its roots plunging under the clouds
    top = 900
    fill(c, poly((-20, top), (W + 20, top), (W + 20, H + 20), (-20, H + 20)), (60, 40, 40), 0.6)
    stroke(c, line((-20, top), (W + 20, top)), BAND1, 4, 1.0, 0.5)
    text(c, "CLOUD TOPS", 160, top - 30, 32, BAND1, 1.0, wt_="ExtraBold")
    c.save(); c.translate(W / 2, top - 120); c.scale(1, 0.32)
    sh = skia.GradientShader.MakeRadial((0, 0), 320, [col((250, 150, 110)), col(SPOT), col((150, 50, 40), 0.9)], [0, 0.6, 1])
    c.drawCircle(0, 0, 320, skia.Paint(AntiAlias=True, Shader=sh))
    for i in range(5):
        r = 320 * (0.25 + 0.15 * i)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(-r, -r, r, r), (t * 220 + i * 70) % 360, 120)
        stroke(c, arc, WHITE, 8, 0.8, 0.6)
    c.restore()
    k = seg(t, T_ROOTS - 0.3, T_ROOTS + 0.6)
    if k > 0:
        root = skia.Path(); root.moveTo(W / 2 - 300, top); root.cubicTo(W / 2 - 220, top + 300 * k, W / 2 - 60, top + 500 * k, W / 2, top + 560 * k)
        root.cubicTo(W / 2 + 60, top + 500 * k, W / 2 + 220, top + 300 * k, W / 2 + 300, top); root.close()
        fill(c, root, SPOT, 0.35); stroke(c, root, SPOT, 4, 1.0, 0.6)
        text(c, "ROOTS: HUNDREDS OF km DOWN", W / 2, top + 660, 46, SPOT, seg(t, T_ROOTS, T_ROOTS + 0.3), wt_="ExtraBold")
    if t >= T_430 - 0.2:
        b = seg(t, T_430 - 0.2, T_430 + 0.2)
        text(c, "≈ 430 km/h", W / 2, 530, 110, WHITE, b, 0.8 + 0.2 * back(b))
    cap(c, "WINDS", t, S[3], S[4] - 0.08, 320, 112, WHITE)


def sc_why(c, t):
    stage(c, t, ground=False)
    bands(c, t, a=0.6)
    cy = 1050
    spot(c, W / 2, cy, 14000, t, 1.0)
    k = seg(t, T_SWAL - 0.4, S[5])
    for i, (ang, d) in enumerate(((0.3, 1.0), (2.4, 1.25), (4.2, 1.1))):     # small storms drifting in
        r = lerp(420 * d, 170, eout(k)) if i == 0 else 420 * d
        x, y = W / 2 + math.cos(ang + t * 0.2) * r, cy + math.sin(ang + t * 0.2) * r * 0.62
        o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(x - 40, y - 24, x + 40, y + 24))
        fill(c, o, WHITE, 0.6 * (1 - (seg(k, 0.85, 1.0) if i == 0 else 0))); stroke(c, o, WHITE, 3, 0.8, 0.4)
    if t >= T_NOBODY - 0.2:
        qmark(c, W / 2, 650, 160, t, seg(t, T_NOBODY - 0.2, T_NOBODY + 0.1), GOLD)
    if t >= T_SWAL:
        b = seg(t, T_SWAL, T_SWAL + 0.3)
        text(c, "FEWER SMALL STORMS", W / 2, 1460, 66, WHITE, b)
        text(c, "TO FEED ON?", W / 2, 1550, 66, GOLD, b)
    cap(c, "WHY?", t, S[4], S[5] - 0.02, 320, 120, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_1880), (S[2] - 0.04, sc_today), (S[3] - 0.04, sc_winds), (S[4] - 0.04, sc_why)]


def cues():
    return sorted([(0.02, "open"), (T_THREE, "pick"), (T_SHRINK, "drop"), (S[1] - 0.04, "cut"), (T_40, "ding"),
                   (S[2] - 0.04, "cut"), (T_WIDER, "land"), (S[3] - 0.04, "cut"), (T_430, "ding"), (S[4] - 0.04, "cut"),
                   (T_NOBODY, "ask"), (T_SWAL, "ding2"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], END + 1, "Dm")],
    riser=(T_WIDER - 0.8, T_WIDER + 0.1), hush=(T_NOBODY - 0.1, T_NOBODY + 0.4),
    sheet=[0.0, T_THREE + 0.5, T_SHRINK + 1.2, T_1880 + 0.4, T_40 + 0.8, T_14 + 0.6, T_WIDER + 0.6, T_430 + 0.5, T_ROOTS + 0.8,
           T_NOBODY + 0.4, T_SWAL + 0.8])
