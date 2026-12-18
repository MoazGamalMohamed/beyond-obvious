# -*- coding: utf-8 -*-
"""WL-297 "Why Does Lightning Turn Sand Into Glass?" — Mar 7 2027, A slot. Neon kit episode.

Spine: hook (lightning hitting sand can leave a buried tube of glass) -> heat (the channel reaches ~30,000 °C
in a split second) -> melt (quartz sand melts near ~1,700 °C, so every grain along the path fuses) -> shape (the
melt freezes into a hollow, branching glass tube shaped like the strike) -> name (fulgurites; some are metres
long) -> value (dig one up: a lightning bolt turned to glass). Follow + UP NEXT.
Named: fulgurite.
Sources: lightning channel ~30,000 K-class temperatures (NOAA/NWS); quartz (SiO₂) melts ~1,700 °C;
Pasek, Block & Pasek, Contrib. Mineral. Petrol. / Geology (2012) on fulgurite formation; fulgurites up to
several metres long have been excavated.
"""
SPEC = {
    "id": "WL-297", "slug": "lightning-glass",
    "title": "Why Does Lightning Turn Sand Into Glass?",
    "lines": [
        "When lightning hits sand, it can leave a tube of glass buried in the ground.",
        "The bolt heats the sand to around thirty thousand degrees, in a split second.",
        "Sand melts at about seventeen hundred, so every grain along its path fuses.",
        "The melt freezes into a hollow, branching glass tube, shaped like the strike.",
        "They're called fulgurites, and some are several metres long.",
        "Dig one up, and you're holding a lightning bolt, turned into glass.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "Fulgurite: natural glass tube formed when lightning fuses sand or soil",
        "Lightning channel temperature ~30,000 °C (NOAA / National Weather Service)",
        "Quartz sand (SiO2) melts at ~1,700 °C; the melt freezes in about a second",
        "Pasek et al. (2012): fulgurite formation conditions; excavated fulgurites reach several metres",
    ],
    "next_tease": "WHAT IF THE CONTINENTS MERGED AGAIN?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_HITS = CW("hits", S[0], S[0] + 0.7)
T_GLASS = CW("glass", S[0], S[0] + 2.4)
T_HEAT = CW("heats", S[1], S[1] + 0.5)
T_SPLIT = CW("split", S[1], S[1] + 3.0)
T_MELT = CW("melts", S[2], S[2] + 0.5)
T_FUSE = CW("fuses", S[2], S[2] + 3.2)
T_FREEZE = CW("freezes", S[3], S[3] + 0.6)
T_SHAPE = CW("shaped", S[3], S[3] + 2.8)
T_CALL = CW("called", S[4], S[4] + 0.4)
T_LONG = CW("long", S[4], S[4] + 2.6)
T_DIG = CW("dig", S[5], S[5] + 0.2)
T_BOLT = CW("bolt", S[5], S[5] + 2.4)

SAND = (214, 180, 120)
SAND_D = (120, 92, 58)
HOTC = (255, 120, 40)
GLASSC = (190, 235, 210)
YELB = (255, 236, 120)
GY = 820   # ground line


def tube_paths(x, y, depth, seed=29):
    """branching root-like tube: main trunk + side branches (list of (path, width))"""
    import random as _r
    rnd = _r.Random(seed)
    out = []
    p = skia.Path(); p.moveTo(x, y)
    pts = [(x, y)]
    n = 9
    for i in range(1, n + 1):
        px = x + (rnd.random() - 0.5) * 70; py = y + depth * i / n
        p.lineTo(px, py); pts.append((px, py))
    out.append((p, 26))
    for j in (2, 4, 5, 7):
        bx, by = pts[j]
        q = skia.Path(); q.moveTo(bx, by)
        sgn = 1 if j % 2 else -1
        cx, cy = bx, by
        for k in range(4):
            cx += sgn * (30 + rnd.random() * 30); cy += 30 + rnd.random() * 25
            q.lineTo(cx, cy)
        out.append((q, 12))
    return out


TUBE = tube_paths(W / 2, GY, 680)


def sand_bg(c, a=1.0, cut=1.0):
    sh = skia.GradientShader.MakeLinear([(0, GY), (0, H)], [col(SAND, 0.55 * a * cut), col(SAND_D, 0.75 * a * cut)])
    c.drawRect(skia.Rect.MakeLTRB(0, GY, W, H), skia.Paint(Shader=sh))
    import random as _r
    rnd = _r.Random(5)
    for i in range(140):
        c.drawCircle(rnd.random() * W, GY + 10 + rnd.random() * (H - GY), 2 + rnd.random() * 2,
                     skia.Paint(AntiAlias=True, Color=col((240, 215, 160), 0.35 * a * cut)))
    stroke(c, line((0, GY), (W, GY)), SAND, 5, a, 0.6)


def draw_tube(c, k, color, a=1.0, glow=1.0):
    if k <= 0.01: return
    for i, (p, w) in enumerate(TUBE):
        kk = k if i == 0 else seg(k, 0.3, 1.0)
        if kk <= 0.01: continue
        stroke(c, p, color, w, a, glow, trim=(0, kk))
        if color == GLASSC:   # hollow core
            stroke(c, p, (40, 50, 60), w * 0.35, a, 0.0, trim=(0, kk), core=False)


def strike(c, t, t0, a=1.0):
    if t < t0: return
    g = seg(t, t0, t0 + 0.18)
    fl = 1 - seg(t, t0 + 0.15, t0 + 0.7)
    if g > 0.01 and fl > 0:
        N.bolt(c, W / 2 - 60, 600, W / 2, GY, g, a * fl, seed=11, color=YELB, w=12)
    if fl > 0:
        c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col(WHITE, 0.25 * fl * (1 - g * 0.5))))


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    sand_bg(c, seg(t, 0.05, 0.3))
    N.cloud(c, W / 2 - 40, 560, t, seg(t, 0.05, 0.3), 1.0, flick=1 - seg(t, T_HITS + 0.2, T_HITS + 0.8) if t >= T_HITS else 0)
    strike(c, t, T_HITS)
    draw_tube(c, seg(t, T_HITS + 0.1, T_GLASS + 0.3), HOTC if t < T_GLASS else GLASSC, 1.0, 1.0)
    if t >= T_GLASS:
        text(c, "GLASS, UNDERGROUND", W / 2, 1720, 50, GLASSC, seg(t, T_GLASS, T_GLASS + 0.4), wt_="Black")
    cap(c, "LIGHTNING + SAND = GLASS", t, 0.1, S[1] - 0.08, 300, 58, WHITE)


def sc_heat(c, t):
    stage(c, t, ground=False)
    sand_bg(c)
    strike(c, t, T_HEAT - 0.05)
    draw_tube(c, seg(t, T_HEAT, T_SPLIT + 0.3), HOTC, 1.0, 1.4)
    glow_blob(c, W / 2, GY + 60, 260, HOTC, 0.5 * seg(t, T_HEAT, T_HEAT + 0.3))
    if t >= T_HEAT:
        n = int(30000 * eout(seg(t, T_HEAT, T_HEAT + 0.9)))
        text(c, "~%s \u00b0C" % format(n, ","), W / 2, 560, 110, HOTC, seg(t, T_HEAT, T_HEAT + 0.2), wt_="Black")
    if t >= T_SPLIT:
        text(c, "\u2248 5\u00d7 THE SUN'S SURFACE", W / 2, 680, 40, WHITE, seg(t, T_SPLIT, T_SPLIT + 0.4), wt_="ExtraBold")
    cap(c, "HOTTER THAN THE SUN", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def grain(c, x, y, r, a, melt=0.0):
    cl = (int(lerp(SAND[0], HOTC[0], melt)), int(lerp(SAND[1], HOTC[1], melt)), int(lerp(SAND[2], HOTC[2], melt)))
    c.drawCircle(x, y, r * (1 + 0.25 * melt), skia.Paint(AntiAlias=True, Color=col(cl, a)))
    stroke(c, circle(x, y, r * (1 + 0.25 * melt)), WHITE, 2, a * 0.4, 0.2)


def sc_melt(c, t):
    stage(c, t, ground=False)
    # close-up: grains along the path melt and merge
    a = seg(t, S[2], S[2] + 0.3)
    m = seg(t, T_FUSE - 0.3, T_FUSE + 0.6)
    for ix in range(7):
        for iy in range(9):
            x = 180 + ix * 120 + (iy % 2) * 60; y = 640 + iy * 110
            onpath = abs(x - W / 2) < 150
            grain(c, x, y, 46, a, m if onpath else 0.0)
    if m > 0:
        rr = skia.Path(); rr.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 150, 600, W / 2 + 150, 1600), 60, 60)
        fill(c, rr, HOTC, 0.45 * m)
        stroke(c, rr, HOTC, 6, m, 1.0)
    if t >= T_MELT:
        text(c, "QUARTZ MELTS AT ~1,700 \u00b0C", W / 2, 470, 48, GOLD, seg(t, T_MELT, T_MELT + 0.4), wt_="Black")
    if t >= T_FUSE:
        text(c, "THE GRAINS FUSE", W / 2, 1720, 52, HOTC, seg(t, T_FUSE, T_FUSE + 0.4), wt_="Black")
    cap(c, "THE SAND MELTS", t, S[2], S[3] - 0.08, 300, 70, WHITE)


def sc_freeze(c, t):
    stage(c, t, ground=False)
    sand_bg(c)
    k = seg(t, S[3], T_SHAPE + 0.4)
    cl = tuple(int(lerp(HOTC[i], GLASSC[i], k)) for i in range(3))
    draw_tube(c, 1.0, cl if k < 0.98 else GLASSC, 1.0, 1.0)
    if t >= T_FREEZE:
        text(c, "HOLLOW + BRANCHING", W / 2, 560, 56, GLASSC, seg(t, T_FREEZE, T_FREEZE + 0.4), wt_="Black")
    if t >= T_SHAPE:
        text(c, "A CAST OF THE STRIKE", W / 2, 640, 40, WHITE, seg(t, T_SHAPE, T_SHAPE + 0.4), wt_="ExtraBold")
    cap(c, "FROZEN INTO GLASS", t, S[3], S[4] - 0.08, 300, 66, WHITE)


def sc_name(c, t):
    stage(c, t, ground=False)
    # the dug-up fulgurite, lying flat, with a person for scale
    a = seg(t, S[4], S[4] + 0.4)
    c.save(); c.translate(W / 2 + 60, 1050); c.rotate(-90); c.translate(-W / 2, -GY - 340)
    draw_tube(c, 1.0, GLASSC, a, 1.0)
    c.restore()
    if t >= T_CALL:
        text(c, "FULGURITE", W / 2, 560, 96, GLASSC, seg(t, T_CALL, T_CALL + 0.4), wt_="Black")
    if t >= T_LONG:
        watt(c, 150, 1220, 0.55, t, seg(t, T_LONG, T_LONG + 0.4))
        dim_arrow(c, 120, 960, 1400, "SOME: SEVERAL METRES", GOLD, seg(t, T_LONG, T_LONG + 0.6), px=44)
    cap(c, "MEET THE FULGURITE", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    sand_bg(c, 1.0, 0.8)
    up = eout(seg(t, T_DIG, T_DIG + 1.0))
    c.save(); c.translate(0, -260 * up)
    draw_tube(c, 1.0, GLASSC, 1.0, 1.0 + 0.6 * seg(t, T_BOLT, T_BOLT + 0.4))
    c.restore()
    if t >= T_BOLT:
        text(c, "LIGHTNING, TURNED TO GLASS", W / 2, 1720, 52, GOLD, seg(t, T_BOLT, T_BOLT + 0.4), wt_="Black")
    cap(c, "DIG ONE UP", t, S[5], S[6] - 0.02, 300, 70, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_heat), (S[2] - 0.04, sc_melt), (S[3] - 0.04, sc_freeze),
          (S[4] - 0.04, sc_name), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_HITS, "land"), (T_GLASS, "ding"), (S[1] - 0.04, "cut"), (T_HEAT, "land"),
         (S[2] - 0.04, "cut"), (T_FUSE, "whoosh"), (S[3] - 0.04, "cut"), (T_SHAPE, "ding"), (S[4] - 0.04, "cut"),
         (T_CALL, "land"), (S[5] - 0.04, "cut"), (T_BOLT, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "Dm"), (S[4], S[5], "C"),
          (S[5], END + 1, "G")],
    riser=(T_FUSE - 0.3, T_FUSE + 0.4), hush=(T_BOLT - 0.1, T_BOLT + 0.5),
    sheet=[0.4, T_HITS + 0.1, T_GLASS + 0.6, T_HEAT + 1.0, T_SPLIT + 0.5, T_MELT + 0.5, T_FUSE + 0.8,
           T_FREEZE + 0.3, T_SHAPE + 0.6, T_CALL + 0.5, T_LONG + 0.7, T_DIG + 1.2, T_BOLT + 0.6])
