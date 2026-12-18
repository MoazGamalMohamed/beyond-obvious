# -*- coding: utf-8 -*-
"""WL-287 "Why Do Octopuses Have Blue Blood?" — Mar 2 2027, A slot. Neon kit episode.

Spine: hook (an octopus bleeds blue) -> contrast (our blood carries oxygen on iron, which makes it red) ->
fact (octopus blood uses copper instead: hemocyanin) -> colour (copper + oxygen = blue) -> why (hemocyanin works
better in cold, low-oxygen water) -> extra (to pump the thick blue blood, an octopus has three hearts).
Follow + UP NEXT.
Sources: hemocyanin = copper-based oxygen carrier dissolved in cephalopod blood; oxygenated hemocyanin is blue
(Cu(II)-O2 complex), deoxygenated is colourless. Oellermann et al., Front. Zool. 12, 6 (2015): octopus hemocyanin
supports oxygen supply at low temperature/low O2. Octopuses have 3 hearts (2 branchial + 1 systemic).
"""
SPEC = {
    "id": "WL-287", "slug": "octopus-blood",
    "title": "Why Do Octopuses Have Blue Blood?",
    "lines": [
        "An octopus bleeds blue.",
        "Our blood carries oxygen on iron, and that's what makes it red.",
        "Octopus blood uses copper instead, inside a molecule called hemocyanin.",
        "When copper grabs oxygen, it turns blue.",
        "Copper carries oxygen better in cold, low oxygen water, perfect for the deep sea.",
        "And to pump that thick blue blood around, an octopus has three hearts.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.34, 0.32, 0.30, 0.32, 0.32, 0.32],
    "speed": 1.07,
    "sources": [
        "Hemocyanin: copper-based oxygen carrier in octopus/squid blood; blue when oxygenated",
        "Hemoglobin: iron-based; oxygenated blood is red",
        "Oellermann et al., Frontiers in Zoology 12:6 (2015): hemocyanin aids O2 supply in the cold",
        "Octopuses have three hearts: two branchial hearts + one systemic heart",
    ],
    "next_tease": "WHAT IF THE SUN BECAME A BLACK HOLE?",
}

import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_BLUE0 = CW("blue", S[0], S[0] + 1.0)
T_IRON = CW("iron", S[1], S[1] + 1.4)
T_RED = CW("red", S[1], S[1] + 2.8)
T_COPPER = CW("copper", S[2], S[2] + 1.0)
T_HEMO = CW("molecule", S[2], S[2] + 2.6)
T_GRABS = CW("grabs", S[3], S[3] + 0.6)
T_TURNS = CW("turns", S[3], S[3] + 1.4)
T_COLD = CW("cold", S[4], S[4] + 1.6)
T_DEEP = CW("deep", S[4], S[4] + 3.6)
T_PUMP = CW("pump", S[5], S[5] + 0.4)
T_THREE = CW("three", S[5], S[5] + 2.8)

OCT = (230, 120, 160)
BLUEB = (60, 140, 255)
REDB = (220, 40, 60)
COPPER = (220, 130, 70)
IRON = (170, 175, 190)


def octopus(c, x, y, s, t, a=1.0, color=OCT):
    """front-ish view: bulbous mantle, two eyes, eight curling tapered arms"""
    for i in range(8):
        base = -1.0 + i * (2.0 / 7)
        sway = math.sin(t * 2.2 + i * 0.9)
        x0 = x + base * 70 * s
        y0 = y + 40 * s
        pts = []
        for k in range(12):
            u = k / 11.0
            px = x0 + base * 150 * s * u + 40 * s * math.sin(u * 3.2 + sway + i) * u
            py = y0 + 230 * s * u - 60 * s * (u ** 2) * (1 if i % 2 else -0.4)
            pts.append((px, py))
        for k in range(11):
            w = (22 - 18 * k / 11.0) * s
            stroke(c, line(pts[k], pts[k + 1]), color, w, a, 0.15, core=False)
        # tip curl
        stroke(c, circle(pts[-1][0] + 8 * s, pts[-1][1] - 6 * s, 8 * s), color, 3 * s, a, 0.0)
    p = skia.Path(); p.addOval(skia.Rect.MakeXYWH(x - 120 * s, y - 210 * s, 240 * s, 270 * s))
    fill(c, p, color, a); stroke(c, p, (255, 170, 200), 3, a, 0.4)
    for sx in (-1, 1):
        c.drawCircle(x + sx * 50 * s, y + 10 * s, 22 * s, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
        c.drawRoundRect(skia.Rect.MakeXYWH(x + sx * 50 * s - 12 * s, y + 4 * s, 24 * s, 10 * s), 5 * s, 5 * s,
                        skia.Paint(AntiAlias=True, Color=col((20, 20, 30), a)))


def drop(c, x, y, r, color, a=1.0):
    p = skia.Path(); p.moveTo(x, y - 1.8 * r)
    p.cubicTo(x + 0.4 * r, y - 1.0 * r, x + r, y - 0.4 * r, x + r, y + 0.2 * r)
    p.cubicTo(x + r, y + 0.8 * r, x + 0.55 * r, y + 1.1 * r, x, y + 1.1 * r)
    p.cubicTo(x - 0.55 * r, y + 1.1 * r, x - r, y + 0.8 * r, x - r, y + 0.2 * r)
    p.cubicTo(x - r, y - 0.4 * r, x - 0.4 * r, y - 1.0 * r, x, y - 1.8 * r); p.close()
    glow_blob(c, x, y, r * 2.0, color, 0.25 * a)
    fill(c, p, color, a); stroke(c, p, WHITE, 3, 0.5 * a, 0.3)


def atom(c, x, y, r, color, label, a=1.0, o2=0.0):
    glow_blob(c, x, y, r * 1.8, color, 0.3 * a)
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col(color, a)))
    text(c, label, x, y, r * 0.9, (20, 20, 30), a, wt_="Black")
    if o2 > 0:
        for dx in (-26, 26):
            c.drawCircle(x + dx, y - r - 40, 28, skia.Paint(AntiAlias=True, Color=col((255, 90, 90), o2)))
            text(c, "O", x + dx, y - r - 40, 30, WHITE, o2, wt_="Black")


def sc_hook(c, t):
    stage(c, t, ground=False)
    octopus(c, W / 2, 880, 1.6, t, 1.0)
    if t >= T_BLUE0:
        g = seg(t, T_BLUE0, T_BLUE0 + 0.4)
        drop(c, W / 2 + 260, 1380 + 40 * eout(g), 60, BLUEB, g)
        text(c, "BLUE BLOOD", W / 2, 1600, 70, BLUEB, g, wt_="Black")
    cap(c, "AN OCTOPUS BLEEDS BLUE", t, 0.0, S[1] - 0.08, 300, 64, WHITE)


def sc_iron(c, t):
    stage(c, t, ground=False)
    g = seg(t, S[1], S[1] + 0.4)
    drop(c, 300, 960, 110, REDB, g)
    text(c, "US", 300, 1200, 50, REDB, g, wt_="Black")
    if t >= T_IRON:
        gi = seg(t, T_IRON, T_IRON + 0.4)
        atom(c, 760, 960, 90, IRON, "Fe", gi, seg(t, T_IRON + 0.3, T_IRON + 0.7))
        text(c, "IRON", 760, 1120, 44, IRON, gi, wt_="Black")
        text(c, "HEMOGLOBIN", 760, 1180, 32, WHITE, gi, wt_="ExtraBold")
    if t >= T_RED:
        text(c, "IRON + OXYGEN = RED", W / 2, 1420, 56, REDB, seg(t, T_RED, T_RED + 0.4), wt_="Black")
    cap(c, "OURS RUNS ON IRON", t, S[1], S[2] - 0.08, 300, 72, WHITE)


def sc_copper(c, t):
    stage(c, t, ground=False)
    octopus(c, 280, 940, 0.8, t, 1.0)
    if t >= T_COPPER:
        g = seg(t, T_COPPER, T_COPPER + 0.4)
        atom(c, 760, 940, 100, COPPER, "Cu", g)
        text(c, "COPPER", 760, 1110, 50, COPPER, g, wt_="Black")
    if t >= T_HEMO:
        text(c, "HEMOCYANIN", W / 2, 1380, 76, BLUEB, seg(t, T_HEMO, T_HEMO + 0.4), wt_="Black")
    cap(c, "THEIRS RUNS ON COPPER", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_turn(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_TURNS - 0.1, T_TURNS + 0.5)
    o2 = seg(t, T_GRABS, T_GRABS + 0.4)
    atom(c, W / 2, 880, 110, COPPER, "Cu", 1.0, o2)
    cc = tuple(int(lerp(a_, b_, k)) for a_, b_ in zip((200, 210, 225), BLUEB))
    drop(c, W / 2, 1330, 100, cc, 1.0)
    text(c, "COPPER + OXYGEN = BLUE", W / 2, 1560, 54, BLUEB, k, wt_="Black")
    cap(c, "GRAB OXYGEN, TURN BLUE", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_deep(c, t):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, 500), (0, 1900)], [col((20, 60, 120), 0.0), col((2, 8, 30), 0.95)])
    c.drawRect(skia.Rect.MakeLTRB(0, 500, W, H), skia.Paint(Shader=sh))
    octopus(c, W / 2, 1150, 1.0, t, 1.0, (150, 160, 230))
    if t >= T_COLD:
        g = seg(t, T_COLD, T_COLD + 0.4)
        text(c, "COLD", 260, 700, 64, CYAN, g, wt_="Black")
        text(c, "LOW OXYGEN", 780, 700, 52, CYAN, seg(t, T_COLD + 0.2, T_COLD + 0.6), wt_="Black")
    if t >= T_DEEP:
        text(c, "COPPER WORKS BETTER HERE", W / 2, 1640, 44, BLUEB, seg(t, T_DEEP, T_DEEP + 0.4), wt_="Black")
    cap(c, "BUILT FOR THE DEEP", t, S[4], S[5] - 0.08, 300, 72, WHITE)


def heart(c, x, y, s, color, a=1.0, beat=0.0):
    s = s * (1 + 0.08 * beat)
    p = skia.Path(); p.moveTo(x, y + 60 * s)
    p.cubicTo(x - 90 * s, y, x - 60 * s, y - 70 * s, x, y - 30 * s)
    p.cubicTo(x + 60 * s, y - 70 * s, x + 90 * s, y, x, y + 60 * s); p.close()
    glow_blob(c, x, y, 90 * s, color, 0.3 * a)
    fill(c, p, color, a); stroke(c, p, WHITE, 3, 0.5 * a, 0.3)


def sc_hearts(c, t):
    stage(c, t, ground=False)
    octopus(c, W / 2, 1380, 0.9, t, 0.45)
    for i, x in enumerate((300, 540, 780)):
        g = seg(t, T_THREE + i * 0.15, T_THREE + 0.35 + i * 0.15) if t >= T_THREE else 0.0
        b = max(0.0, math.sin((t - i * 0.2) * 7))
        heart(c, x, 820, 1.1 if i == 1 else 0.85, BLUEB, g, b)
    if t >= T_THREE:
        text(c, "3 HEARTS", W / 2, 1000, 90, BLUEB, seg(t, T_THREE, T_THREE + 0.3), 0.8 + 0.2 * back(seg(t, T_THREE, T_THREE + 0.3)))
        text(c, "2 FOR THE GILLS · 1 FOR THE BODY", W / 2, 1090, 34, WHITE, seg(t, T_THREE + 0.3, T_THREE + 0.7), wt_="ExtraBold")
    cap(c, "THICK BLOOD, MORE PUMPS", t, S[5], S[6] - 0.02, 300, 62, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_iron), (S[2] - 0.04, sc_copper), (S[3] - 0.04, sc_turn),
          (S[4] - 0.04, sc_deep), (S[5] - 0.04, sc_hearts)]


def cues():
    c = [(0.02, "open"), (T_BLUE0, "drop"), (S[1] - 0.04, "cut"), (T_RED, "ding"), (S[2] - 0.04, "cut"),
         (T_HEMO, "ding2"), (S[3] - 0.04, "cut"), (T_TURNS, "pick"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"),
         (T_THREE, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[2], "Em"), (S[2], S[4], "C"), (S[4], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_GRABS - 0.4, T_TURNS + 0.2), hush=(T_HEMO - 0.1, T_HEMO + 0.4),
    sheet=[0.06, T_BLUE0 + 0.5, T_RED + 0.5, T_HEMO + 0.5, T_TURNS + 0.6, T_DEEP + 0.5, T_THREE + 0.8])
