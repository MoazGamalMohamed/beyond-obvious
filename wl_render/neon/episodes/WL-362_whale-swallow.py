# -*- coding: utf-8 -*-
"""WL-362 "What If a Whale Swallowed You?" -- Apr 08 2027, B slot. Neon kit episode.

Spine: hook (2021: a humpback scooped up a lobster diver; ~30 s inside its mouth) -> dark, squeezed, never
swallowed -> the mouth holds tons of water -> but the throat is only about grapefruit-wide -> built for krill and
small fish -> it surfaced, shook its head and spat him out (calm true payoff). The diver is not named on screen.
Slate said "30-40 s"; his own account says ~30-40 s, voiced as "about thirty seconds".
"""
SPEC = {
    "id": "WL-362", "slug": "whale-swallow",
    "title": "What If a Whale Swallowed You? 🐋",
    "lines": ["In 2021, a humpback whale scooped up a diver, and he spent about thirty seconds inside its mouth.",
              "It was pitch black, and he felt the whale squeezing, but he was never swallowed.",
              "A humpback's mouth can hold tons of seawater in one gulp.",
              "But its throat is only about as wide as a grapefruit.",
              "It's built for krill and little fish, not people.",
              "So the whale surfaced, shook its head, and spat him out, bruised but alive.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.30, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": ["June 11 2021, off Provincetown, Massachusetts: lobster diver caught in a lunge-feeding humpback's mouth ~30-40 s, then expelled when it surfaced and shook its head; bruised, no broken bones (Cape Cod Times; AP; his own account)",
                "Humpback engulfment volume: tens of tonnes of water per lunge (Goldbogen et al. 2017, Annu Rev Mar Sci)",
                "Humpback oesophagus ~ grapefruit-to-fist width; cannot swallow a person (Center for Coastal Studies; Woods Hole whale biologists quoted 2021)",
                "Diet: krill and small schooling fish"],
    "next_tease": "WHY WILL MOON FOOTPRINTS LAST MILLIONS OF YEARS?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import numpy as np


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_HUMP = CW("humpback", S[0], S[0] + 1.9)
T_SCOOP = CW("scooped", S[0], S[0] + 2.7)
T_30 = CW("30", S[0], S[0] + 5.0)
T_MOUTH = CW("mouth", S[0], S[0] + 6.6)
T_BLACK = CW("black", S[1], S[1] + 0.3)
T_SQZ = CW("squeezing", S[1], S[1] + 2.0)
T_NEVER = CW("never", S[1], S[1] + 3.2)
T_TONS = CW("tons", S[2], S[2] + 1.1)
T_GULP = CW("gulp", S[2], S[2] + 2.6)
T_THROAT = CW("throat", S[3], S[3] + 0.1)
T_GRAPE = CW("grapefruit", S[3], S[3] + 2.3)
T_KRILL = CW("krill", S[4], S[4] + 0.5)
T_FISH = CW("fish", S[4], S[4] + 1.2)
T_PEOPLE = CW("people", S[4], S[4] + 2.1)
T_SURF = CW("surfaced", S[5], S[5] + 0.3)
T_SHOOK = CW("shook", S[5], S[5] + 1.4)
T_SPAT = CW("spat", S[5], S[5] + 2.1)
T_ALIVE = CW("bruised", S[5], S[5] + 3.0)

SEA = (60, 200, 200)
WH = (150, 200, 255)
FIN = (225, 240, 255)
GRAPE = (255, 150, 90)
OK = (90, 230, 140)


def sea_bg(c, t, surf=None):
    stage(c, t, ground=False)
    top = surf if surf is not None else 0
    sh = skia.GradientShader.MakeLinear([(0, top), (0, H)], [col((10, 60, 80), 0.85), col((2, 10, 22), 0.95)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, W, H), skia.Paint(Shader=sh))
    for i in range(6):                                           # light shafts
        x = 120 + i * 180 + 40 * math.sin(t * 0.3 + i)
        fill(c, poly((x - 30, top), (x + 30, top), (x + 120, top + 900), (x + 40, top + 900)), (120, 220, 230), 0.05)
    if surf is not None:
        p = skia.Path()
        for i in range(61):
            x = -20 + (W + 40) * i / 60; y = surf + 10 * math.sin(x / 60 + t * 2.4)
            (p.moveTo if i == 0 else p.lineTo)(x, y)
        stroke(c, p, SEA, 5, 0.9, 0.8)


def whale(c, x, y, L, t, a=1.0, gape=0.0, rot=0.0, pleat=0.0):
    """humpback, side view facing right: long white pectoral fin, throat pleats, knobbly head, small hump, flukes.
    (x, y) = jaw hinge; L = body length in px; gape opens the lower jaw (radians)."""
    if a <= 0.003: return
    ca, sa = math.cos(rot), math.sin(rot)
    sw = math.sin(t * 2.0) * 0.012
    def P(u, v):                                             # body coords: u along the body (0 tail .. 1 snout), v down
        v += sw * (0.8 - u) ** 2 * 3 if u < 0.8 else 0
        X = (u - 0.8) * L; Y = v * L
        return (x + X * ca - Y * sa, y + X * sa + Y * ca)
    def J(u, v):                                             # lower-jaw coords, rotated about the hinge by `gape`
        X = (u - 0.8) * L; Y = v * L
        g = gape; X, Y = X * math.cos(g) - Y * math.sin(g), X * math.sin(g) + Y * math.cos(g)
        return (x + X * ca - Y * sa, y + X * sa + Y * ca)
    def path(F, pts):
        p = skia.Path(); p.moveTo(*F(*pts[0]))
        for i in range(1, len(pts), 3):
            p.cubicTo(*F(*pts[i]), *F(*pts[i + 1]), *F(*pts[i + 2]))
        return p
    bulge = 0.06 * pleat
    body = path(P, [(0.12, 0.0), (0.30, -0.06), (0.50, -0.085), (0.60, -0.09), (0.75, -0.095), (0.92, -0.08), (1.0, -0.02),
                    (0.95, -0.005), (0.88, 0.0), (0.80, 0.0), (0.62, 0.10 + bulge), (0.40, 0.08), (0.12, 0.0)])
    body.close()
    fill(c, body, (20, 40, 70), 0.9 * a); stroke(c, body, WH, 5, a, 0.8)
    hump = skia.Path(); hump.moveTo(*P(0.40, -0.075)); hump.lineTo(*P(0.36, -0.105)); hump.lineTo(*P(0.33, -0.07))
    stroke(c, hump, WH, 5, a, 0.8)
    fl = skia.Path(); fl.moveTo(*P(0.12, 0.0)); fl.cubicTo(*P(0.06, -0.02), *P(0.02, -0.08), *P(-0.02, -0.10))
    fl.cubicTo(*P(0.0, -0.04), *P(0.02, -0.01), *P(0.03, 0.0)); fl.cubicTo(*P(0.02, 0.01), *P(0.0, 0.04), *P(-0.02, 0.10))
    fl.cubicTo(*P(0.02, 0.08), *P(0.06, 0.02), *P(0.12, 0.0)); fl.close()
    fill(c, fl, (20, 40, 70), 0.9 * a); stroke(c, fl, WH, 5, a, 0.8)
    jaw = path(J, [(0.80, 0.0), (0.88, 0.0), (0.96, 0.0), (1.0, -0.01), (0.97, 0.05), (0.88, 0.07 + bulge * 0.6), (0.80, 0.03)])
    jaw.close()
    if gape > 0.02:                                          # the open mouth: a dark cavity with baleen plates
        cav = skia.Path(); cav.moveTo(*P(0.80, 0.0)); cav.lineTo(*P(1.0, -0.02)); cav.lineTo(*J(1.0, -0.01)); cav.close()
        fill(c, cav, (5, 8, 16), a)
        for k in range(8):
            u = 0.82 + k * 0.022
            stroke(c, line(P(u, -0.004 - 0.002 * k), P(u, 0.02)), (200, 190, 150), 2, 0.6 * a, 0.2)
    fill(c, jaw, (30, 55, 90), 0.95 * a); stroke(c, jaw, WH, 5, a, 0.8)
    for k in range(4):                                       # throat pleats
        pl = skia.Path(); pl.moveTo(*J(0.95, 0.015 + k * 0.012)); pl.lineTo(*P(0.62, 0.05 + k * 0.012 + bulge * 0.6))
        stroke(c, pl, WH, 2, 0.5 * a, 0.2)
    for k in range(4):                                       # knobs (tubercles) on the head
        fill(c, circle(*P(0.86 + k * 0.03, -0.075 + k * 0.012), L * 0.004), FIN, a)
    fill(c, circle(*P(0.81, -0.015), L * 0.006), FIN, a)     # eye
    pf = skia.Path(); pf.moveTo(*P(0.74, 0.05)); pf.cubicTo(*P(0.66, 0.12), *P(0.56, 0.19), *P(0.46, 0.22))
    pf.cubicTo(*P(0.55, 0.16), *P(0.64, 0.10), *P(0.70, 0.06)); pf.close()
    fill(c, pf, FIN, 0.5 * a); stroke(c, pf, FIN, 4, a, 0.7)


def diver(c, x, y, s, t, a=1.0, rot=0.0):
    """a scuba diver seen from the side: head + mask, tank on the back, two fins"""
    if a <= 0.003: return
    c.save(); c.translate(x, y); c.rotate(rot)
    k = math.sin(t * 6) * 8 * s
    body = skia.Path(); body.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-60 * s, -14 * s, 40 * s, 14 * s), 14 * s, 14 * s))
    fill(c, body, WHITE, a)
    fill(c, circle(56 * s, -2 * s, 16 * s), WHITE, a)
    fill(c, skia.Path().addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(60 * s, -10 * s, 74 * s, 4 * s), 4 * s, 4 * s)), CYAN, a)
    tank = skia.Path(); tank.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(-40 * s, -30 * s, 20 * s, -14 * s), 8 * s, 8 * s))
    fill(c, tank, GOLD, 0.9 * a)
    for d in (-1, 1):
        leg = line((-60 * s, d * 6 * s), (-110 * s, d * 6 * s + k * d))
        stroke(c, leg, WHITE, 11 * s, a, 0.3)
        fn = poly((-110 * s, d * 6 * s + k * d), (-150 * s, d * 14 * s + k * d * 1.6), (-146 * s, d * 2 * s + k * d))
        fill(c, fn, CYAN, a)
    stroke(c, line((20 * s, 10 * s), (70 * s, 24 * s)), WHITE, 10 * s, a, 0.3)
    c.restore()


def sc_hook(c, t):
    sea_bg(c, t, 520)
    k = eout(seg(t, -0.2, T_MOUTH))
    gape = 0.55 * (1 - seg(t, T_MOUTH - 0.4, T_MOUTH + 0.4)) + 0.05
    whale(c, lerp(640, 720, k), lerp(1200, 1080, k), 860, t, 1.0, gape, -0.55)
    dx = lerp(720, 710, k); dy = lerp(860, 1010, seg(t, T_SCOOP - 0.2, T_SCOOP + 0.6))
    diver(c, dx, dy, 0.8, t, 1.0 - seg(t, T_MOUTH - 0.3, T_MOUTH), 0.3)
    n = int(lerp(0, 30, seg(t, T_SCOOP, T_30 + 0.4)))
    text(c, "0:%02d" % n, W / 2, 1700, 110, GOLD, seg(t, T_SCOOP - 0.3, T_SCOOP))
    text(c, "INSIDE A WHALE'S MOUTH", W / 2, 1810, 46, WHITE, seg(t, T_30, T_30 + 0.3), wt_="ExtraBold")
    cap(c, "SCOOPED UP BY A WHALE", t, -0.4, S[1] - 0.08, 330, 78, WHITE)
    text(c, "2021", W / 2, 440, 58, SEA, 1.0 - seg(t, S[1] - 0.3, S[1]))


def sc_dark(c, t):
    stage(c, t, ground=False)
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Color=col((2, 3, 8), 0.85)))
    sq = 0.5 + 0.5 * math.sin((t - T_SQZ) * 6) if t >= T_SQZ else 0.0
    for i in range(5):                                       # the mouth walls closing in
        r = 760 - i * 70 - 40 * sq
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(W / 2 - r, 1000 - r * 0.6, W / 2 + r, 1000 + r * 0.6))
        stroke(c, p, (120, 70, 90), 4, 0.25 + 0.1 * i, 0.6)
    for k in range(12):                                      # baleen plates hanging from above
        x = 140 + k * 72
        stroke(c, line((x, 560), (x + 6, 760 + 30 * math.sin(k))), (200, 190, 150), 4, 0.5, 0.3)
    diver(c, W / 2, 1000 + 6 * math.sin(t * 2), 1.3, t, 0.9, 0.1 * math.sin(t * 3))
    if t >= T_SQZ:
        text(c, "SQUEEZE", W / 2, 1380, 64, PINK, seg(t, T_SQZ, T_SQZ + 0.25) * (1 - seg(t, T_NEVER - 0.2, T_NEVER)))
    if t >= T_NEVER:
        text(c, "NEVER SWALLOWED", W / 2, 1380, 72, OK, seg(t, T_NEVER, T_NEVER + 0.25))
    cap(c, "PITCH BLACK INSIDE", t, S[1], S[2] - 0.08, 330, 80, WHITE)


def sc_gulp(c, t):
    sea_bg(c, t)
    pl = eout(seg(t, T_TONS - 0.3, T_GULP + 0.3))
    whale(c, 840, 1000, 960, t, 1.0, 0.12 * pl, 0.0, pl)
    # to scale: a 14 m humpback is 960 px here, so a 1.8 m diver is ~130 px
    diver(c, 260, 1500, 0.55, t, 1.0)
    text(c, "YOU", 260, 1580, 40, WHITE, 1.0, wt_="ExtraBold")
    dim_arrow(c, 72, 1032, 1700, "≈ 14 m", WH, seg(t, S[2] + 0.1, S[2] + 0.7), 52)
    if t >= T_TONS:
        text(c, "TONS OF SEAWATER", W / 2, 640, 64, SEA, seg(t, T_TONS, T_TONS + 0.25))
        text(c, "IN ONE GULP", W / 2, 720, 50, WHITE, seg(t, T_GULP - 0.2, T_GULP + 0.1), wt_="ExtraBold")
    cap(c, "A GIANT MOUTH", t, S[2], S[3] - 0.08, 330, 90, WHITE)


def grapefruit(c, x, y, r, a=1.0):
    fill(c, circle(x, y, r), GRAPE, 0.35 * a); stroke(c, circle(x, y, r), GRAPE, 6, a, 0.9)
    stroke(c, circle(x, y, r * 0.86), (255, 220, 190), 2, 0.7 * a, 0.2)
    for i in range(10):
        ang = i * math.pi / 5
        stroke(c, line((x, y), (x + math.cos(ang) * r * 0.82, y + math.sin(ang) * r * 0.82)), (255, 220, 190), 2.5, 0.6 * a, 0.2)


def tick(c, x, y, r, k, ok=True, a=1.0):
    if k <= 0: return
    if ok:
        stroke(c, line((x - r, y), (x - r * 0.25, y + r * 0.7), (x + r, y - r * 0.7)), OK, 12, a, 1.2, trim=(0, max(0.003, k)))
    else:
        stroke(c, line((x - r, y - r), (x + r, y + r)), RED, 14, a, 1.3, trim=(0, max(0.003, seg(k, 0, .5))))
        if k > 0.5: stroke(c, line((x + r, y - r), (x - r, y + r)), RED, 14, a, 1.3, trim=(0, max(0.003, seg(k, .5, 1))))


def sc_throat(c, t):
    stage(c, t, ground=False)
    # to scale (1 cm ~ 3.8 px): throat ~ grapefruit, ~12 cm; Watt's shoulders ~45 cm
    k = back(seg(t, T_THROAT - 0.1, T_THROAT + 0.3))
    grapefruit(c, W / 2, 820, 23 * k, 1.0)
    stroke(c, circle(W / 2, 820, 60), WH, 4, seg(t, T_THROAT, T_THROAT + 0.3), 0.8, dash=[10, 8], phase=-t * 30)
    text(c, "THE THROAT", W / 2, 620, 50, WH, seg(t, T_THROAT, T_THROAT + 0.3), wt_="ExtraBold")
    ka = seg(t, T_GRAPE - 0.2, T_GRAPE + 0.3)
    text(c, "≈ GRAPEFRUIT-WIDE", W / 2, 960, 56, GRAPE, ka)
    watt(c, W / 2, 1620, 1.6, t, 1.0)
    dim_arrow(c, W / 2 - 85, W / 2 + 85, 1700, "YOUR SHOULDERS ≈ 45 cm", WHITE, seg(t, T_GRAPE, T_GRAPE + 0.5), 44)
    tick(c, W / 2 + 300, 1300, 60, seg(t, T_GRAPE + 0.4, T_GRAPE + 0.9), False)
    cap(c, "BUT THE THROAT?", t, S[3], S[4] - 0.08, 330, 90, WHITE)


def krill(c, x, y, s, a=1.0, t=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path(); b.moveTo(-30, 0); b.cubicTo(-20, -12, 20, -12, 32, -2); b.cubicTo(20, 8, -20, 10, -30, 0)
    stroke(c, b, (255, 140, 120), 3, a, 0.7)
    for k in range(5):
        stroke(c, line((-14 + k * 8, 6), (-18 + k * 8, 16 + 3 * math.sin(t * 12 + k))), (255, 140, 120), 2, a, 0.3)
    stroke(c, line((32, -2), (56, -16)), (255, 140, 120), 2, a, 0.3)
    c.restore()


def fish(c, x, y, s, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(40, 0); p.cubicTo(20, -20, -20, -18, -30, 0); p.cubicTo(-20, 18, 20, 20, 40, 0)
    p.moveTo(-30, 0); p.lineTo(-50, -14); p.lineTo(-50, 14); p.close()
    fill(c, p, CYAN, 0.3 * a); stroke(c, p, CYAN, 3, a, 0.7); fill(c, circle(26, -4, 3), WHITE, a)
    c.restore()


def sc_diet(c, t):
    stage(c, t, ground=False)
    grapefruit(c, W / 2, 1000, 120, 1.0)
    rs = np.random.RandomState(2)
    for i in range(16):                                      # krill streaming in through the ring
        ph = ((t - S[4]) * 0.5 + rs.uniform()) % 1.0
        x = lerp(80, W / 2, ph) + rs.uniform(-40, 40); y = 1000 + rs.uniform(-60, 60) * (1 - ph)
        krill(c, x, y, 0.9, seg(t, T_KRILL - 0.2, T_KRILL + 0.1) * (1 - ph), t + i)
    for i in range(4):
        ph = ((t - S[4]) * 0.4 + i * 0.25) % 1.0
        fish(c, lerp(W - 80, W / 2, ph), 1000 + (i - 1.5) * 30 * (1 - ph), 1.0, seg(t, T_FISH - 0.2, T_FISH + 0.1) * (1 - ph))
    rows = [("KRILL", T_KRILL, True), ("LITTLE FISH", T_FISH, True), ("PEOPLE", T_PEOPLE, False)]
    for i, (nm, t0, ok) in enumerate(rows):
        y = 1340 + i * 120
        text(c, nm, 420, y, 60, OK if ok else RED, seg(t, t0, t0 + 0.25))
        tick(c, 760, y, 36, seg(t, t0 + 0.1, t0 + 0.5), ok)
    cap(c, "BUILT FOR TINY FOOD", t, S[4], S[5] - 0.08, 330, 82, WHITE)


def sc_spat(c, t):
    surf = 1050
    sea_bg(c, t, surf)
    up = eout(seg(t, S[5], T_SURF + 0.6))
    shake = 0.12 * math.sin((t - T_SHOOK) * 18) * seg(t, T_SHOOK, T_SHOOK + 0.2) * (1 - seg(t, T_SPAT + 0.3, T_SPAT + 0.8))
    gape = 0.05 + 0.45 * seg(t, T_SPAT - 0.2, T_SPAT + 0.2)
    whale(c, lerp(560, 640, up), lerp(1500, 1120, up), 820, t, 1.0, gape, -0.5 + shake)
    k = seg(t, T_SPAT, T_SPAT + 1.0)                         # the diver tossed out, lands in the water and floats
    if k > 0:
        dx = lerp(700, 900, k); dy = lerp(900, surf + 10, k) - 260 * math.sin(math.pi * k)
        diver(c, dx, dy if k < 1 else surf + 10 + 6 * math.sin(t * 2), 0.8, t, 1.0, lerp(0.3, 0, k))
        if k >= 1: ring(c, 900, surf + 10, t, T_SPAT + 1.0, 120, SEA, 0.6)
    if t >= T_SPAT:
        text(c, "SPAT OUT", W / 2, 1600, 80, SEA, seg(t, T_SPAT, T_SPAT + 0.25))
    if t >= T_ALIVE:
        text(c, "BRUISED BUT ALIVE", W / 2, 1720, 70, OK, seg(t, T_ALIVE, T_ALIVE + 0.25))
    cap(c, "THE WHALE GAVE UP", t, S[5], S[6] - 0.02, 330, 82, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_dark), (S[2] - 0.04, sc_gulp), (S[3] - 0.04, sc_throat),
          (S[4] - 0.04, sc_diet), (S[5] - 0.04, sc_spat)]


def cues():
    return sorted([(0.02, "open"), (T_30, "ding"), (S[1] - 0.04, "cut"), (T_NEVER, "land"), (S[2] - 0.04, "cut"),
                   (T_GULP, "pick"), (S[3] - 0.04, "cut"), (T_GRAPE, "ding"), (S[4] - 0.04, "cut"), (T_PEOPLE, "no"),
                   (S[5] - 0.04, "cut"), (T_SPAT, "ding2")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "Dm"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "G"), (S[5], END + 1, "C")],
    riser=(T_GRAPE - 0.8, T_GRAPE + 0.1), hush=(T_PEOPLE - 0.1, T_PEOPLE + 0.4),
    sheet=[0.0, T_SCOOP + 0.6, T_30 + 0.6, T_SQZ + 0.4, T_NEVER + 0.5, T_GULP + 0.5, T_GRAPE + 0.8, T_FISH + 0.3, T_PEOPLE + 0.6, T_SHOOK + 0.2, T_SPAT + 0.5, T_ALIVE + 0.5])
