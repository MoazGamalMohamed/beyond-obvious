# -*- coding: utf-8 -*-
"""WL-358 "What If a Spider Web Were as Thick as a Pencil?" -- Apr 6 2027, B slot. Neon kit episode.

Spine: hook (pencil-thick web could catch a jumbo jet, by some estimates) -> dragline silk stronger than steel by
weight -> Darwin's bark spider silk ~10x tougher than aramid (bulletproof-vest) fiber -> tough = soaks up energy by stretching -> check: a
landing jumbo jet (~285 t at ~75 m/s, KE ~8e8 J) / bark-spider toughness ~354 MJ/m3 = ~2.3 m3 of silk = ~60 km of
7 mm (pencil) strand. Said as "about sixty kilometers", "a giant web, but not impossible" (my estimate, in the file).
"""
SPEC = {
    "id": "WL-358", "slug": "spider-web-plane",
    "title": "What If a Spider Web Were as Thick as a Pencil? 🕸️",
    "lines": ["Make a spider web with strands as thick as a pencil, and by some estimates, it could catch a jumbo jet.",
              "For its weight, spider silk is several times stronger than steel.",
              "And Darwin's bark spider makes silk about ten times tougher than the fiber in bulletproof vests.",
              "Tough means it soaks up energy by stretching, instead of snapping.",
              "Run the numbers, and stopping a landing jet takes about sixty kilometers of pencil-thick silk. A giant web, but not impossible.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.32, 0.32, 0.32],
    "speed": 1.06,
    "say": {5: "Follow for uh new what if, every day."},
    "sources": ['Dragline silk tensile strength ~1.1 GPa at density ~1.3 g/cm3 vs high-tensile steel ~1.6 GPa at 7.8 g/cm3 -> ~4x per weight',
                'Agnarsson, Kuntner & Blackledge 2010 PLoS ONE: Darwin\'s bark spider silk toughness ~354 MJ/m3, "over 10 times" tougher than aramid fiber (brand name kept off screen and out of the voice)',
                'Jumbo jet landing: ~285 t at ~75 m/s -> KE ~8e8 J; / 3.54e8 J/m3 -> ~2.3 m3 silk; 7 mm strand = 3.85e-5 m2 -> ~60 km (estimate)'],
    "next_tease": "WHY DO CICADAS WAIT 13 OR 17 YEARS?",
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


T_PENCIL = CW("pencil", S[0], S[0] + 2.4)
T_JET = CW("jumbo", S[0], S[0] + 5.4)
T_WEIGHT = CW("weight", S[1], S[1] + 0.2)
T_STEEL = CW("steel", S[1], S[1] + 3.0)
T_BARK = CW("bark", S[2], S[2] + 0.5)
T_TEN = CW("10", S[2], S[2] + 2.3)
T_VEST = CW("bulletproof", S[2], S[2] + 4.7)
T_TOUGH = CW("tough", S[3], S[3])
T_STRETCH = CW("stretching", S[3], S[3] + 1.8)
T_SNAP = CW("snapping", S[3], S[3] + 3.1)
T_NUM = CW("numbers", S[4], S[4] + 0.3)
T_60 = CW("60", S[4], S[4] + 3.1)
T_GIANT = CW("giant", S[4], S[4] + 6.3)
T_NOTIMP = CW("impossible", S[4], S[4] + 7.6)

SILK = (225, 230, 255)
JETC = (110, 220, 255)
STEELC = (160, 170, 190)


def web(c, cx, cy, R, t, a=1.0, sag=0.0, w=3.0):
    """orb web: 16 radials + spiral; sag pushes the hub away (a caught load)"""
    hx, hy = cx, cy + sag
    ends = []
    for i in range(16):
        ang = 2 * math.pi * i / 16 + 0.1
        ex, ey = cx + math.cos(ang) * R, cy + math.sin(ang) * R * 0.95
        ends.append((ang, ex, ey))
        stroke(c, line((hx, hy), (ex, ey)), SILK, w, 0.8 * a, 0.5)
    p = skia.Path(); first = True
    for j in range(16 * 14):
        k = j / (16 * 14)
        ang = 2 * math.pi * j / 16 + 0.1
        r = R * (0.08 + 0.9 * k)
        u = r / R
        x = lerp(hx, cx + math.cos(ang) * R, u); y = lerp(hy, cy + math.sin(ang) * R * 0.95, u)
        (p.moveTo if first else p.lineTo)(x, y); first = False
    stroke(c, p, SILK, w * 0.7, 0.6 * a, 0.3)
    for i in range(4):                                       # anchor threads to the frame edges
        ang = math.pi / 4 + i * math.pi / 2
        stroke(c, line((cx + math.cos(ang) * R, cy + math.sin(ang) * R * 0.95), (cx + math.cos(ang) * R * 1.5, cy + math.sin(ang) * R * 1.45)), SILK, w, 0.5 * a, 0.3)


def jet(c, x, y, s, a=1.0, rot=0.0):
    """four-engine wide-body airliner, top view, nose up (-y)"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s)
    fus = skia.Path(); fus.moveTo(0, -300); fus.cubicTo(28, -280, 30, -200, 30, -120); fus.lineTo(26, 220); fus.lineTo(0, 290)
    fus.lineTo(-26, 220); fus.lineTo(-30, -120); fus.cubicTo(-30, -200, -28, -280, 0, -300); fus.close()
    hump = skia.Path(); hump.addOval(skia.Rect.MakeLTRB(-22, -270, 22, -150))
    for sx in (-1, 1):
        wg = poly((sx * 28, -40), (sx * 300, 110), (sx * 300, 140), (sx * 28, 60))
        fill(c, wg, JETC, 0.25 * a); stroke(c, wg, JETC, 4 / s, a, 0.6)
        for ex in (110, 200):
            ey = -40 + (ex - 28) / 272 * 150
            eng = skia.Path(); eng.addRoundRect(skia.Rect.MakeLTRB(sx * ex - 13, ey - 10, sx * ex + 13, ey + 46), 10, 10)
            fill(c, eng, JETC, 0.6 * a)
        tp = poly((sx * 22, 200), (sx * 120, 260), (sx * 120, 276), (sx * 20, 250))
        fill(c, tp, JETC, 0.25 * a); stroke(c, tp, JETC, 4 / s, a, 0.6)
    fill(c, fus, (20, 40, 60), a); stroke(c, fus, JETC, 4 / s, a, 0.7)
    stroke(c, hump, JETC, 2.5 / s, 0.6 * a, 0.2)
    c.restore()


def hookcap(c, t, l1, l2, t1, c2=SILK, px=82):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.0, T_JET + 0.3)
    sag = 120 * eout(seg(t, T_JET - 0.2, T_JET + 0.5))
    web(c, W / 2, 1100, 440, t, 1.0, sag, 5)
    jy = lerp(1600, 1100 + sag, eout(k))
    jet(c, W / 2, jy, 0.8 * (1 + 0.15 * (1 - k)), 1.0)
    if t >= T_PENCIL - 0.2:
        b = seg(t, T_PENCIL - 0.2, T_PENCIL + 0.1)
        fill(c, poly((80, 1720), (420, 1720), (440, 1735), (420, 1750), (80, 1750)), GOLD, b)       # a pencil, for the strand size
        fill(c, poly((420, 1720), (470, 1735), (420, 1750)), (240, 210, 160), b)
        text(c, "STRAND = A PENCIL", 720, 1735, 44, GOLD, b, wt_="ExtraBold")
    hookcap(c, t, "A PENCIL-THICK WEB", "VS. A JUMBO JET", S[1] - 0.1, JETC, 78)


def sc_steel(c, t):
    stage(c, t, ground=True)
    a = seg(t, S[1], S[1] + 0.25)
    # same weight of thread, each holding up blocks: steel 1, silk several
    for x, colr, lab, n in ((300, STEELC, "STEEL", 1), (780, SILK, "SPIDER SILK", 4)):
        stroke(c, line((x, 560), (x, 900)), colr, 6 if n == 1 else 4, a, 0.7)
        stroke(c, line((x - 120, 560), (x + 120, 560)), WHITE, 8, a, 0.4)
        kk = seg(t, T_STEEL - 0.8, T_STEEL) if n > 1 else 1.0
        nn = 1 if n == 1 else 1 + int(round((n - 1) * eout(kk)))
        for i in range(nn):
            box = poly((x - 90, 900 + i * 92), (x + 90, 900 + i * 92), (x + 90, 984 + i * 92), (x - 90, 984 + i * 92))
            fill(c, box, colr, 0.25 * a); stroke(c, box, colr, 4, a, 0.5)
        text(c, lab, x, 1360, 50, colr, a)
    text(c, "SAME WEIGHT OF THREAD", W / 2, 1460, 40, DIM, seg(t, T_WEIGHT - 0.2, T_WEIGHT + 0.1), wt_="ExtraBold")
    if t >= T_STEEL - 0.2:
        text(c, "SEVERAL TIMES STRONGER", W / 2, 1560, 62, GOLD, seg(t, T_STEEL - 0.2, T_STEEL + 0.1))
    cap(c, "STRONGER THAN STEEL", t, S[1], S[2] - 0.08, 320, 80, WHITE)


def sc_tough(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.25)
    x0 = 140; y1, y2 = 900, 1250; full = 800
    k = eout(seg(t, T_TEN - 0.3, T_TEN + 0.6))
    kv = eout(seg(t, T_VEST - 0.5, T_VEST + 0.1))
    fill(c, poly((x0, y1 - 50), (x0 + full * k, y1 - 50), (x0 + full * k, y1 + 50), (x0, y1 + 50)), SILK, 0.7 * a)
    text(c, "DARWIN'S BARK SPIDER SILK", W / 2, y1 - 110, 46, SILK, seg(t, T_BARK - 0.2, T_BARK + 0.1))
    fill(c, poly((x0, y2 - 50), (x0 + full * 0.1 * kv, y2 - 50), (x0 + full * 0.1 * kv, y2 + 50), (x0, y2 + 50)), JETC, 0.8 * a)
    text(c, "BULLETPROOF-VEST FIBER", W / 2, y2 - 110, 46, JETC, seg(t, T_VEST - 0.3, T_VEST))
    if t >= T_TEN - 0.2:
        b = seg(t, T_TEN - 0.2, T_TEN + 0.1)
        text(c, "≈ 10× TOUGHER", W / 2, 1520, 100, GOLD, b, 0.8 + 0.2 * back(b))
    text(c, "TOUGHNESS: ENERGY IT CAN ABSORB", W / 2, 640, 36, DIM, a, wt_="ExtraBold")
    cap(c, "THE TOUGHEST SILK", t, S[2], S[3] - 0.08, 320, 84, WHITE)


def sc_stretch(c, t):
    stage(c, t, ground=False)
    # NEW: slow-motion catch: silk stretches into a deep V and holds; a stiff line snaps
    y = 800; xl, xr = 140, 940
    k = seg(t, T_STRETCH - 0.6, T_STRETCH + 0.6)
    dip = 360 * math.sin(math.pi / 2 * eout(k))
    bx, by = W / 2, y - 200 + (200 + dip) * eout(k)
    stroke(c, line((xl, y), (bx, y + dip), (xr, y)), SILK, 6, 1.0, 0.8)
    for xx in (xl, xr): fill(c, circle(xx, y, 14), WHITE, 1.0)
    fill(c, circle(bx, by - 40, 40), GOLD, 1.0)
    text(c, "STRETCHES, THEN HOLDS", W / 2, 1330, 58, SILK, seg(t, T_STRETCH, T_STRETCH + 0.3))
    y2 = 1560
    ks = seg(t, T_SNAP - 0.4, T_SNAP + 0.2)
    if ks < 0.6:
        stroke(c, line((xl, y2), (xr, y2)), STEELC, 6, 1.0, 0.5)
    else:
        stroke(c, line((xl, y2), (W / 2 - 20, y2 + 60)), STEELC, 6, 1.0, 0.5); stroke(c, line((xr, y2), (W / 2 + 20, y2 + 60)), STEELC, 6, 1.0, 0.5)
        sparks(c, W / 2, y2, t, T_SNAP - 0.16, 10, RED, 160)
    text(c, "BRITTLE: SNAPS", W / 2, 1720, 50, RED, seg(t, T_SNAP - 0.2, T_SNAP + 0.1))
    cap(c, "TOUGH = STRETCHY", t, S[3], S[4] - 0.08, 320, 92, WHITE)


def sc_math(c, t):
    stage(c, t, ground=False)
    sag = 230 * eout(seg(t, S[4] + 0.2, T_60 + 0.4))
    web(c, W / 2, 1050, 420, t, 1.0, sag, 6)
    jet(c, W / 2, 1050 + sag - 40, 0.55, 1.0)
    if t >= T_60 - 0.2:
        b = seg(t, T_60 - 0.2, T_60 + 0.2)
        text(c, "≈ 60 km OF", W / 2, 1590, 90, GOLD, b, 0.8 + 0.2 * back(b))
        text(c, "PENCIL-THICK SILK", W / 2, 1690, 62, GOLD, b)
    if t >= T_NOTIMP - 0.3:
        text(c, "GIANT, BUT POSSIBLE", W / 2, 560, 56, SILK, seg(t, T_NOTIMP - 0.3, T_NOTIMP))
    cap(c, "RUN THE NUMBERS", t, S[4], S[5] - 0.02, 320, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_steel), (S[2] - 0.04, sc_tough), (S[3] - 0.04, sc_stretch), (S[4] - 0.04, sc_math)]


def cues():
    return sorted([(0.02, "open"), (T_JET, "drop"), (S[1] - 0.04, "cut"), (T_STEEL, "ding"), (S[2] - 0.04, "cut"),
                   (T_TEN, "land"), (S[3] - 0.04, "cut"), (T_STRETCH, "pick"), (T_SNAP, "no"), (S[4] - 0.04, "cut"),
                   (T_60, "ding"), (T_NOTIMP, "ding2"), (S[5], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "G"), (S[2], S[3], "C"), (S[3], S[4], "Am"), (S[4], END + 1, "Em")],
    riser=(T_TEN - 0.8, T_TEN + 0.1), hush=(T_NUM - 0.1, T_NUM + 0.4),
    sheet=[0.0, T_PENCIL + 0.5, T_JET + 0.6, T_WEIGHT + 0.4, T_STEEL + 0.6, T_TEN + 0.6, T_VEST + 0.6, T_STRETCH + 0.5,
           T_SNAP + 0.4, T_60 + 0.6, T_NOTIMP + 0.6])
