# -*- coding: utf-8 -*-
"""WL-340 "What If You Tried to Surf a Tsunami?" -- Mar 28 2027, B slot. Neon kit episode.

Spine: hook (out at sea you would not even notice it) -> size (about a meter tall, over a hundred km long)
-> speed (shallow-water wave speed sqrt(g*d): ~700 km/h over 4 km deep ocean, jet speed) -> shoaling (near shore
it slows and the water piles up) -> twist (no curling face: a flood that keeps coming for minutes) -> value
(nothing to ride: head for high ground). Follow + UP NEXT.
"""
SPEC = {
    "id": "WL-340", "slug": "surf-tsunami",
    "title": "What If You Tried to Surf a Tsunami?",
    "lines": ["If you tried to surf a tsunami out at sea, you wouldn't even notice it.",
              "In deep water it's only about a meter tall, but over a hundred kilometers long.",
              "And it races along as fast as a jet plane, about seven hundred kilometers an hour.",
              "Near the shore it slows down, and all that water piles up into a wall.",
              "But it usually doesn't curl like a surf wave. It's a flood that keeps coming for minutes.",
              "So there's nothing to ride. If you ever see the sea pull back, head for high ground.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["Open-ocean tsunami amplitude typically < 1 m, wavelength 100-500 km (NOAA/NWS Tsunami Program)",
                "Shallow-water wave speed v = sqrt(g d): d = 4000 m -> ~200 m/s ~ 710 km/h (jetliner speed)",
                "Shoaling: speed drops in shallow water, height grows; arrives as a fast-rising surge/bore lasting minutes, "
                "often preceded by the sea drawing back (NOAA, ITIC 'Tsunami Glossary')"],
    "next_tease": "WHY DO CLOUDS SOMETIMES LOOK LIKE OCEAN WAVES?",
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


T_NOTICE = CW("notice", S[0], S[0] + 2.6)
T_METER = CW("meter", S[1], S[1] + 1.6)
T_HUND = CW("100", S[1], S[1] + 3.0)
T_JET = CW("jet", S[2], S[2] + 1.8)
T_SEVEN = CW("700", S[2], S[2] + 3.0)
T_SLOW = CW("slows", S[3], S[3] + 1.0)
T_WALL = CW("wall", S[3], S[3] + 3.4)
T_CURL = CW("curl", S[4], S[4] + 1.2)
T_FLOOD = CW("flood", S[4], S[4] + 3.0)
T_MIN = CW("minutes", S[4], S[4] + 4.4)
T_RIDE = CW("ride", S[5], S[5] + 1.2)
T_PULL = CW("pull", S[5], S[5] + 2.6)
T_HIGH = CW("high", S[5], S[5] + 3.6)

SEA = (40, 140, 230)
FOAM = (220, 240, 255)
SAND = (225, 190, 120)
SEA_Y = 1240


def sea_path(y0, bump_x, bump_h, bump_w, t, chop=6.0, x0=-40, x1=W + 40, floor=H + 40):
    """ocean surface with a broad Gaussian swell centred at bump_x; filled down to floor"""
    p = skia.Path(); n = 140
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        y = y0 - bump_h * math.exp(-((x - bump_x) / bump_w) ** 2) + chop * math.sin(x / 38 + t * 3.1)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.lineTo(x1, floor); p.lineTo(x0, floor); p.close()
    return p


def surface_y(x, y0, bump_x, bump_h, bump_w, t, chop=6.0):
    return y0 - bump_h * math.exp(-((x - bump_x) / bump_w) ** 2) + chop * math.sin(x / 38 + t * 3.1)


def draw_sea(c, p, a=1.0):
    fill(c, p, SEA, 0.28 * a)
    stroke(c, p, FOAM, 6, a, 0.8)


def board(c, x, y, a=1.0, rot=0.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    o = skia.Path(); o.addOval(skia.Rect.MakeLTRB(-120, -14, 120, 14))
    fill(c, o, GOLD, 0.55 * a); stroke(c, o, GOLD, 5, a, 0.8)
    c.restore()


def surfer(c, x, y, t, a=1.0, rot=0.0, look=0.0):
    board(c, x, y, a, rot)
    watt(c, x, y - 12, 0.72, t, a, look=look)


def jet(c, x, y, s, a=1.0, color=WHITE):
    """side view of an airliner pointing right, nose at x + 190 s"""
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 190 * s, y - 24 * s, x + 190 * s, y + 24 * s), 24 * s, 24 * s))
    wing = poly((x - 20 * s, y + 6 * s), (x + 50 * s, y + 6 * s), (x - 60 * s, y + 92 * s), (x - 110 * s, y + 92 * s))
    tail = poly((x - 186 * s, y - 10 * s), (x - 140 * s, y - 10 * s), (x - 180 * s, y - 92 * s), (x - 214 * s, y - 92 * s))
    for p in (wing, tail, body):
        fill(c, p, color, 0.18 * a); stroke(c, p, color, 5, a, 0.8)
    for i in range(6):
        c.drawCircle(x + (120 - 34 * i) * s, y - 4 * s, 6 * s, skia.Paint(AntiAlias=True, Color=col(CYAN, a)))


def house(c, x, y, s=1.0, a=1.0):
    p = poly((x - 50 * s, y), (x + 50 * s, y), (x + 50 * s, y - 70 * s), (x, y - 120 * s), (x - 50 * s, y - 70 * s))
    fill(c, p, WHITE, 0.12 * a); stroke(c, p, WHITE, 5, a, 0.6)


def clock(c, x, y, r, t, a=1.0):
    stroke(c, circle(x, y, r), WHITE, 5, a, 0.6)
    ang = -math.pi / 2 + t * 3.0
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.8, y + math.sin(ang) * r * 0.8)), GOLD, 5, a, 0.6)
    stroke(c, line((x, y), (x, y - r * 0.5)), WHITE, 5, a, 0.6)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    bx = -500 + (t - 0.0) * 260                                # a broad, low swell sliding under the surfer
    p = sea_path(SEA_Y, bx, 70, 420, t)
    draw_sea(c, p)
    sx = W / 2; sy = surface_y(sx, SEA_Y, bx, 70, 420, t)
    surfer(c, sx, sy - 6, t, 1.0, rot=0.0)
    if t >= T_NOTICE - 0.1:
        text(c, "YOU WOULDN'T EVEN NOTICE", W / 2, 1520, 56, GOLD, seg(t, T_NOTICE - 0.1, T_NOTICE + 0.2))
    cap(c, "SURF A TSUNAMI?", t, 0.1, S[1] - 0.08, 330, 104, WHITE)


def sc_size(c, t):
    stage(c, t, ground=False)
    p = sea_path(1180, W / 2, 60, 300, t, chop=2.0)
    draw_sea(c, p)
    if t >= T_METER - 0.2:
        k = seg(t, T_METER - 0.2, T_METER + 0.3)
        stroke(c, line((W / 2, 1180), (W / 2, 1180 - 60 * eout(k))), GOLD, 6, 1.0, 0.9)
        text(c, "≈ 1 m TALL", W / 2, 1010, 64, GOLD, k)
    dim_arrow(c, 70, W - 70, 1380, "> 100 km LONG", CYAN, seg(t, T_HUND - 0.2, T_HUND + 0.5), px=64)
    cap(c, "OUT IN DEEP WATER", t, S[1], S[2] - 0.08, 330, 92, WHITE)
    text(c, "(not to scale: it is far flatter than this)", W / 2, 1600, 34, DIM, seg(t, T_HUND + 0.4, T_HUND + 0.8), wt_="ExtraBold")


def sc_speed(c, t):
    stage(c, t, ground=False)
    k = t - S[2]
    p = sea_path(1300, -200 + k * 330, 50, 320, t, chop=3.0)
    draw_sea(c, p)
    if t >= T_JET - 0.3:
        a = seg(t, T_JET - 0.3, T_JET + 0.1)
        jx = lerp(W + 300, W / 2 + 60, eout(seg(t, T_JET - 0.3, T_JET + 0.4)))
        jet(c, jx, 700 + 6 * math.sin(t * 3), 1.0, a)
        for i in range(4):
            y = 680 + 28 * i; off = (t * 900 + 140 * i) % 300
            stroke(c, line((jx - 260 - 220 - off, y), (jx - 260 - off, y)), CYAN, 4, 0.5 * a, 0.6)
    if t >= T_SEVEN - 0.1:
        a = seg(t, T_SEVEN - 0.1, T_SEVEN + 0.25)
        text(c, "≈ 700 km/h", W / 2, 1000, 110, GOLD, a, 0.8 + 0.2 * back(a))
        text(c, "v = √(g·d),  d ≈ 4 km of ocean", W / 2, 1110, 44, WHITE, seg(t, T_SEVEN + 0.6, T_SEVEN + 0.9), wt_="ExtraBold")
    cap(c, "AS FAST AS A JET", t, S[2], S[3] - 0.08, 330, 96, WHITE)


def sc_shoal(c, t):
    stage(c, t, ground=False)
    k = seg(t, S[3], T_WALL + 0.5)
    bx = lerp(100, 700, eout(k)); bh = lerp(50, 360, k ** 1.6); bw = lerp(300, 120, k)
    beach = poly((-40, 1700), (W + 40, 1250), (W + 40, H + 40), (-40, H + 40))
    p = sea_path(1300, bx, bh, bw, t, chop=3.0)
    c.save(); c.clipPath(beach, skia.ClipOp.kDifference, True); draw_sea(c, p); c.restore()
    fill(c, beach, SAND, 0.22); stroke(c, poly((-40, 1700), (W + 40, 1250), close=False), SAND, 6, 1.0, 0.7)
    text(c, "SEA FLOOR RISES", 760, 1520, 40, SAND, seg(t, S[3], S[3] + 0.3), wt_="ExtraBold", rot=-24)
    if t >= T_SLOW - 0.1:
        text(c, "SLOWS DOWN", W / 2, 640, 64, CYAN, seg(t, T_SLOW - 0.1, T_SLOW + 0.2))
    if t >= T_WALL - 0.2:
        a = seg(t, T_WALL - 0.2, T_WALL + 0.15)
        text(c, "...AND PILES UP", W / 2, 740, 64, GOLD, a)
    cap(c, "NEAR THE SHORE", t, S[3], S[4] - 0.08, 330, 96, WHITE)


def curl_icon(c, x, y, R, a=1.0):
    p = skia.Path(); p.moveTo(x - 2.0 * R, y + R); p.quadTo(x - 1.2 * R, y + R, x - R * 0.9, y)
    n = 40
    for i in range(n + 1):
        ph = math.pi + 1.6 * math.pi * i / n; r = R * (1 - 0.45 * i / n)
        p.lineTo(x + r * math.cos(ph), y + r * math.sin(ph))
    stroke(c, p, FOAM, 7, a, 0.8)


def sc_flood(c, t):
    stage(c, t, ground=False)
    land = poly((-40, 1360), (W + 40, 1280), (W + 40, H + 40), (-40, H + 40))
    fill(c, land, SAND, 0.18); stroke(c, poly((-40, 1360), (W + 40, 1280), close=False), SAND, 5, 0.9, 0.6)
    for i, hx in enumerate((300, 560, 820)):
        house(c, hx, 1330 - 7 * i, 1.0, 1.0)
    if t < T_FLOOD - 0.1:                                 # "a surf wave" curl, then crossed out
        a = seg(t, S[4], S[4] + 0.3) * (1 - seg(t, T_FLOOD - 0.3, T_FLOOD - 0.1))
        curl_icon(c, W / 2 + 60, 860, 150, a)
        if t >= T_CURL:
            N.xmark(c, W / 2, 860, 150, seg(t, T_CURL + 0.1, T_CURL + 0.45), a)
    else:
        rise = eout(seg(t, T_FLOOD - 0.1, T_MIN + 1.2))
        lvl = 1420 - 200 * rise
        p = skia.Path(); n = 120
        for i in range(n + 1):
            x = -40 + (W + 80) * i / n
            (p.moveTo if i == 0 else p.lineTo)(x, lvl + 8 * math.sin(x / 50 + t * 4))
        p.lineTo(W + 40, H + 40); p.lineTo(-40, H + 40); p.close()
        draw_sea(c, p)
        for j in range(5):                                 # flow arrows pointing inland (right)
            x = ((j / 5) * (W + 200) + t * 260) % (W + 200) - 100
            stroke(c, line((x, lvl + 90), (x + 90, lvl + 90)), FOAM, 6, 0.8, 0.7)
            fill(c, poly((x + 110, lvl + 90), (x + 86, lvl + 76), (x + 86, lvl + 104)), FOAM, 0.8)
        text(c, "A FLOOD THAT KEEPS COMING", W / 2, 760, 58, GOLD, seg(t, T_FLOOD - 0.1, T_FLOOD + 0.2))
    if t >= T_MIN - 0.2:
        a = seg(t, T_MIN - 0.2, T_MIN + 0.2)
        clock(c, 360, 900, 56, t, a)
        text(c, "FOR MINUTES", 640, 900, 52, WHITE, a)
    cap(c, "NO CURL TO RIDE", t, S[4], S[5] - 0.08, 330, 92, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    hill = skia.Path(); hill.moveTo(300, 1500); hill.quadTo(640, 1480, 780, 1060); hill.quadTo(880, 900, W + 40, 880)
    hill.lineTo(W + 40, H + 40); hill.lineTo(300, H + 40); hill.close()
    pull = seg(t, T_PULL, T_PULL + 1.0)
    shore = poly((-40, 1560), (300, 1500), (300, H + 40), (-40, H + 40))
    fill(c, shore, SAND, 0.22); stroke(c, poly((-40, 1560), (300, 1500), close=False), SAND, 5, 0.9, 0.6)
    lvl = 1470 + 60 * pull; edge = 340 - 260 * pull
    sp = skia.Path(); sp.moveTo(-40, lvl)
    for i in range(41):
        x = -40 + (edge + 40) * i / 40
        sp.lineTo(x, lvl + 6 * math.sin(x / 40 + t * 3))
    sp.lineTo(edge, H + 40); sp.lineTo(-40, H + 40); sp.close()
    top = skia.Path(); top.moveTo(-40, lvl)
    for i in range(41):
        x = -40 + (edge + 40) * i / 40
        top.lineTo(x, lvl + 6 * math.sin(x / 40 + t * 3))
    fill(c, sp, SEA, 0.28); stroke(c, top, FOAM, 6, 1.0, 0.8)
    ridge = skia.Path(); ridge.moveTo(300, 1500); ridge.quadTo(640, 1480, 780, 1060); ridge.quadTo(880, 900, W + 40, 880)
    fill(c, hill, (30, 60, 40), 0.9); stroke(c, ridge, (120, 220, 140), 5, 1.0, 0.6)
    if t >= T_PULL:
        text(c, "SEA PULLS BACK = WARNING", W / 2, 1760, 46, RED, seg(t, T_PULL, T_PULL + 0.25), wt_="ExtraBold")
    k = seg(t, T_HIGH - 0.4, T_HIGH + 1.6)
    hx = lerp(560, 930, eout(k)); hy = lerp(1420, 900, eout(k))
    watt(c, hx, hy, 0.8, t, 1.0, walk=t * 12 if 0 < k < 1 else 0.0, look=1.0)
    if t >= T_HIGH - 0.2:
        a = seg(t, T_HIGH - 0.2, T_HIGH + 0.15)
        text(c, "HEAD FOR HIGH GROUND", W / 2, 540, 70, GOLD, a, 0.8 + 0.2 * back(a))
    cap(c, "NOTHING TO RIDE", t, S[5], S[6] - 0.02, 330, 96, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_size), (S[2] - 0.04, sc_speed), (S[3] - 0.04, sc_shoal),
          (S[4] - 0.04, sc_flood), (S[5] - 0.04, sc_value)]


def cues():
    return sorted([(0.02, "open"), (T_NOTICE, "ding"), (S[1] - 0.04, "cut"), (T_HUND, "land"), (S[2] - 0.04, "cut"),
                   (T_JET, "whoosh"), (T_SEVEN, "ding"), (S[3] - 0.04, "cut"), (T_WALL, "land"), (S[4] - 0.04, "cut"),
                   (T_FLOOD, "whoosh"), (S[5] - 0.04, "cut"), (T_HIGH, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(T_SLOW - 0.3, T_WALL + 0.2), hush=(T_HIGH - 0.1, T_HIGH + 0.5),
    sheet=[0.0, T_NOTICE + 0.5, T_HUND + 0.8, T_SEVEN + 0.9, T_SLOW + 0.4, T_WALL + 0.6, T_CURL + 0.5, T_MIN + 0.6,
           T_PULL + 0.8, T_HIGH + 1.2])
