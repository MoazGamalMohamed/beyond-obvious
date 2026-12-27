# -*- coding: utf-8 -*-
"""WL-373 "Why Does a Tiny Moon of Saturn Spray Water Into Space?" -- Apr 14 2027, A slot (W). Neon kit episode.

Spine: hook (a moon only ~500 km wide sprays ~200 kg of water into space every second) -> a full bathtub every
second -> source: four 'tiger stripe' cracks at the south pole with 100+ jets -> why: a salty ocean under the ice,
kept liquid as Saturn's pull flexes the moon -> the spray builds Saturn's faint E ring -> Cassini flew through it
(Oct 2015, 49 km up) and tasted the ocean without landing.
New for this episode: a tidal 'squeeze' (the moon visibly flexes as it orbits) and a cutaway that slides the ice off.
Slate facts kept (~200 kg/s; tiger stripes; E ring; ocean under the ice, Cassini).
"""
SPEC = {
    "id": "WL-373", "slug": "enceladus-geysers",
    "title": "Why Does a Tiny Moon of Saturn Spray Water Into Space? 💧",
    "lines": ["A moon of Saturn just five hundred kilometers wide sprays about two hundred kilograms of water into space every second.",
              "That's like a full bathtub, every second.",
              "It blasts out of four long cracks at its south pole, called tiger stripes, from more than a hundred jets.",
              "Under the ice hides a salty ocean, kept liquid because Saturn's gravity keeps squeezing the moon.",
              "The spray even feeds one of Saturn's rings, the wide, faint E ring.",
              "In 2015, the Cassini spacecraft flew right through it, and tasted an alien ocean without landing.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.10,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ["Enceladus mean diameter ~504 km (NASA Enceladus facts)",
                "Plume water output ~200 kg/s (Hansen et al. 2006 Science; Hansen et al. 2020: 200-300 kg/s); bathtub ~150-200 L",
                "Four south-polar 'tiger stripe' fractures ~130 km long; 101 geysers catalogued (Porco et al. 2014 AJ)",
                "Global subsurface salty ocean (Thomas et al. 2016); tidal flexing heats the interior (NASA/JPL)",
                "Plume particles supply Saturn's E ring (Cassini; Kempf et al.)",
                "Cassini deepest plume pass E21, Oct 28 2015, ~49 km above the south pole (NASA JPL)"],
    "next_tease": "HOW HOT CAN THE GROUND GET?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))) + "/kit")
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *
import neon as N
import skia


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_WIDE = CW("wide", S[0], S[0] + 2.2)
T_SPRAY = CW("spray", S[0], S[0] + 2.6)
T_200 = CW("200", S[0], S[0] + 3.4)
T_SECOND = CW("second", S[0] + 3.0, S[0] + 6.0)
T_TUB = CW("bathtub", S[1], S[1] + 1.0)
T_CRACK = CW("cracks", S[2], S[2] + 1.4)
T_TIGER = CW("tiger", S[2], S[2] + 3.2)
T_JETS = CW("jets", S[2], S[2] + 5.4)
T_OCEAN = CW("ocean", S[3], S[3] + 1.6)
T_PULL = CW("gravity", S[3], S[3] + 3.6)
T_SQZ = CW("squeez", S[3], S[3] + 4.4)
T_RING = CW("rings", S[4], S[4] + 1.6)
T_E = CW("faint", S[4], S[4] + 3.0)
T_CAS = CW("cassini", S[5], S[5] + 1.0)
T_THRU = CW("through", S[5], S[5] + 2.2)
T_TASTE = CW("tasted", S[5], S[5] + 3.0)

ICE = (225, 240, 255)
ICE2 = (160, 190, 255)
STRIPE = (110, 160, 255)
SPR = (200, 230, 255)
VIO = (170, 130, 255)
SAT = (235, 200, 140)


def moon(c, x, y, r, t, a=1.0, sx=1.0, sy=1.0):
    c.save(); c.translate(x, y); c.scale(sx, sy)
    glow_blob(c, 0, 0, r * 1.5, ICE, 0.22 * a)
    sh = skia.GradientShader.MakeRadial((-r * 0.35, -r * 0.4), r * 1.5, [col(WHITE, a), col(ICE2, a)])
    c.drawCircle(0, 0, r, skia.Paint(Shader=sh, AntiAlias=True))
    for (dx, dy, rr) in ((-0.55, -0.15, 0.09), (0.15, -0.6, 0.07), (0.58, -0.3, 0.06), (-0.2, -0.42, 0.05)):
        stroke(c, circle(dx * r, dy * r, rr * r), ICE2, max(2, r * 0.012), 0.6 * a, 0.2)
    c.restore()


def stripes(c, x, y, r, a=1.0, k=1.0):
    """four parallel tiger-stripe cracks near the bottom (south pole) of the disc"""
    for i in range(4):
        off = (i - 1.5) * 0.16
        p = skia.Path()
        x0, x1 = x - r * 0.42, x + r * 0.42
        yy = y + r * (0.60 + off * 0.45)
        p.moveTo(x0, yy + r * 0.05); p.cubicTo(x0 + r * 0.25, yy - r * 0.05, x1 - r * 0.25, yy + r * 0.08, x1, yy - r * 0.02)
        stroke(c, p, STRIPE, max(3, r * 0.02), a, 1.0, trim=(0, max(0.01, k)))


def jets(c, x, y, r, t, a=1.0, n=14, length=1.0, seed=2):
    rs = np.random.RandomState(seed)
    for i in range(n):
        u = rs.uniform(-0.38, 0.38); v = rs.uniform(0.5, 0.72)
        bx, by = x + u * r, y + v * r
        ang = math.pi / 2 + u * 1.1 + rs.uniform(-0.15, 0.15)
        L_ = r * length * rs.uniform(0.7, 1.3)
        for j in range(6):
            ph = ((t * 0.9 + j / 6 + rs.rand()) % 1.0)
            px, py = bx + math.cos(ang) * L_ * ph, by + math.sin(ang) * L_ * ph
            fill(c, circle(px, py, max(1.5, r * 0.012) * (1 + ph)), SPR, a * (1 - ph) * 0.8)
        p = skia.Path(); p.moveTo(bx, by); p.lineTo(bx + math.cos(ang - 0.12) * L_, by + math.sin(ang - 0.12) * L_)
        p.lineTo(bx + math.cos(ang + 0.12) * L_, by + math.sin(ang + 0.12) * L_); p.close()
        fill(c, p, SPR, 0.10 * a, blur=r * 0.03)


def saturn(c, x, y, r, a=1.0):
    ring_ = skia.Path(); ring_.addOval(skia.Rect.MakeLTRB(x - r * 1.9, y - r * 0.42, x + r * 1.9, y + r * 0.42))
    stroke(c, ring_, SAT, 6, 0.7 * a, 0.6)
    fill(c, circle(x, y, r), SAT, 0.5 * a); stroke(c, circle(x, y, r), SAT, 5, a, 0.6)
    for k in (-0.4, 0.1, 0.45):
        stroke(c, line((x - r * math.sqrt(1 - k * k) * 0.95, y + k * r), (x + r * math.sqrt(1 - k * k) * 0.95, y + k * r)), (200, 160, 110), 4, 0.6 * a, 0.2)


def sc_hook(c, t):
    stage(c, t, ground=False)
    saturn(c, 850, 620, 100, 0.7)
    with cam(c, 1.0 + 0.04 * t / 6, W / 2, 900, 0, t):
        moon(c, W / 2, 820, 250, t)
        stripes(c, W / 2, 820, 250)
        jets(c, W / 2, 820, 250, t, 1.0, 16, 1.6)
    text(c, "~500 km WIDE", W / 2, 520, 44, ICE, 1.0 if t < 0.3 else 0.6 + 0.4 * seg(t, T_WIDE - 0.2, T_WIDE + 0.2), wt_="ExtraBold")
    if t >= T_200 - 0.1:
        b = seg(t, T_200 - 0.1, T_200 + 0.2)
        text(c, "≈ 200 kg OF WATER", W / 2, 1500, 76, SPR, b, 0.9 + 0.1 * back(b))
        text(c, "EVERY SECOND", W / 2, 1590, 56, VIO, seg(t, T_SECOND - 0.1, T_SECOND + 0.2))
    cap(c, "A MOON THAT SPRAYS WATER", t, -0.4, S[1] - 0.08, 330, 72, WHITE)


def bathtub(c, x, y, w, a=1.0, level=1.0, t=0.0):
    h = w * 0.36
    p = skia.Path(); p.moveTo(x - w / 2, y - h); p.lineTo(x + w / 2, y - h)
    p.cubicTo(x + w / 2, y - h * 0.2, x + w * 0.42, y, x + w * 0.3, y); p.lineTo(x - w * 0.3, y)
    p.cubicTo(x - w * 0.42, y, x - w / 2, y - h * 0.2, x - w / 2, y - h)
    c.save(); c.clipPath(p, doAntiAlias=True)
    yy = y - h * level + 6 * math.sin(t * 5)
    fill(c, poly((x - w, yy), (x + w, yy), (x + w, y + 10), (x - w, y + 10)), SPR, 0.55 * a)
    c.restore()
    stroke(c, p, WHITE, 6, a, 0.6)
    stroke(c, line((x - w * 0.36, y), (x - w * 0.36, y + 40)), WHITE, 6, a, 0.3); stroke(c, line((x + w * 0.36, y), (x + w * 0.36, y + 40)), WHITE, 6, a, 0.3)


def sc_tub(c, t):
    stage(c, t)
    # tubs keep filling and flying up: one per second
    rel = t - S[1]
    for i in range(4):
        ph = (rel + i) % 1.0 if rel > 0 else 0
        idx = int(rel + i)
        y = G - 60 - ph * ph * 900 if i > 0 else G - 60
        bathtub(c, W / 2, y, 420 * (1 - 0.3 * ph * (i > 0)), (1 - ph) if i > 0 else 1.0, 1.0, t)
    text(c, "≈ 200 LITERS", W / 2, G + 120, 60, SPR, seg(t, T_TUB - 0.2, T_TUB + 0.1))
    text(c, "1 FULL TUB / SECOND", W / 2, G + 210, 48, WHITE, seg(t, T_TUB, T_TUB + 0.3), wt_="ExtraBold")
    cap(c, "A BATHTUB A SECOND", t, S[1], S[2] - 0.08, 330, 84, WHITE)


def sc_stripes(c, t):
    stage(c, t, ground=False)
    # macro camera tilts to the south pole
    z = lerp(0.8, 1.0, eout(seg(t, S[2], S[2] + 1.2)))
    with cam(c, z, W / 2, 1010, 0, t):
        moon(c, W / 2, 1200, 380, t)
        stripes(c, W / 2, 1200, 380, 1.0, seg(t, T_CRACK - 0.2, T_TIGER + 0.4))
        jets(c, W / 2, 1200, 380, t, seg(t, T_JETS - 0.3, T_JETS + 0.2), 26, 0.55, seed=5)
    if t >= T_TIGER:
        text(c, "4 'TIGER STRIPES'", W / 2, 520, 56, STRIPE, seg(t, T_TIGER, T_TIGER + 0.3))
        text(c, "EACH ~130 km LONG", W / 2, 590, 38, DIM, seg(t, T_TIGER, T_TIGER + 0.3), wt_="ExtraBold")
    if t >= T_JETS - 0.2:
        text(c, "100+ JETS", W / 2, 1800, 70, SPR, seg(t, T_JETS - 0.2, T_JETS + 0.1))
    cap(c, "THE SOUTH POLE CRACKS", t, S[2], S[3] - 0.08, 330, 78, WHITE)


def sc_ocean(c, t):
    stage(c, t, ground=False)
    # Saturn's pull squeezes the moon: the moon flexes (exaggerated) as the tide stretches it
    sq = 0.06 * math.sin((t - S[3]) * 5.0) * seg(t, T_PULL - 0.3, T_PULL + 0.2)
    mx, my, r = 600, 1020, 300
    saturn(c, 175, 1020, 90, 0.8)
    if t >= T_PULL - 0.2:
        for i in range(3):
            xx = 300 + i * 40 + 20 * math.sin(t * 6 + i)
            stroke(c, line((xx, 1020), (xx + 30, 1020)), SAT, 5, seg(t, T_PULL - 0.2, T_PULL + 0.2) * 0.8, 0.6)
    c.save(); c.translate(mx, my); c.scale(1 + sq, 1 - sq); c.translate(-mx, -my)
    # cutaway: the ice shell slides open on the right half, revealing the ocean and the rocky core
    k = eout(seg(t, S[3] + 0.1, T_OCEAN + 0.4))
    fill(c, circle(mx, my, r), (40, 110, 230), 0.85)                              # ocean
    fill(c, circle(mx, my, r * 0.62), (150, 120, 100), 0.95)                       # rocky core
    stroke(c, circle(mx, my, r * 0.62), (210, 180, 150), 4, 1.0, 0.3)
    c.save(); p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(mx - r - 10 + k * 0, my - r - 10, mx + r + 10, my + r + 10))
    c.clipPath(p, doAntiAlias=True)
    shell = skia.Path(); shell.addCircle(mx, my, r); shell.addCircle(mx, my, r * 0.86)
    shell.setFillType(skia.PathFillType.kEvenOdd)
    fill(c, shell, ICE, 0.9)
    c.restore()
    # the slice: a wedge of ice that is not there (cut-away quarter)
    c.save(); c.translate(mx, my); c.rotate(-90 * k)
    c.restore()
    if k < 1:
        cover = skia.Path(); cover.moveTo(mx, my); cover.arcTo(skia.Rect.MakeLTRB(mx - r, my - r, mx + r, my + r), -90, 360 * (1 - k), False); cover.close()
        fill(c, cover, ICE, 0.95)
    c.restore()
    if t >= T_OCEAN - 0.1:
        b = seg(t, T_OCEAN - 0.1, T_OCEAN + 0.2)
        text(c, "SALTY OCEAN", 800, 640, 52, (90, 170, 255), b)
        stroke(c, line((800, 670), (mx + 0.7 * r * 0.93, my - 0.5 * r * 0.93)), (90, 170, 255), 4, b, 0.4)
        text(c, "ICE SHELL", 860, 1440, 44, ICE, b, wt_="ExtraBold")
    if t >= T_SQZ:
        text(c, "SATURN'S GRAVITY FLEXES IT → HEAT", W / 2, 1620, 44, SAT, seg(t, T_SQZ, T_SQZ + 0.3))
    cap(c, "AN OCEAN UNDER THE ICE", t, S[3], S[4] - 0.08, 330, 76, WHITE)


def sc_ering(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    k = seg(t, S[4] + 0.2, T_E + 0.8)
    # wide view: Saturn with its main rings and, outside, the faint E ring built by the spray
    saturn(c, cx, cy, 150, 1.0)
    rs = np.random.RandomState(9)
    for i in range(int(420 * k)):
        th = rs.uniform(0, 2 * math.pi); rr = rs.uniform(430, 520)
        x = cx + math.cos(th + t * 0.05) * rr; y = cy + math.sin(th + t * 0.05) * rr * 0.22
        fill(c, circle(x, y, 2.2), VIO, 0.55)
    th = t * 0.25
    ex, ey = cx + math.cos(th) * 475, cy + math.sin(th) * 475 * 0.22
    moon(c, ex, ey, 22, t)
    jets(c, ex, ey, 22, t, 1.0, 8, 3.0)
    if t >= T_RING:
        text(c, "THE E RING", W / 2, 1360, 70, VIO, seg(t, T_RING, T_RING + 0.3))
        text(c, "MADE FROM THE SPRAY", W / 2, 1450, 44, WHITE, seg(t, T_E, T_E + 0.3), wt_="ExtraBold")
    cap(c, "IT BUILDS A RING", t, S[4], S[5] - 0.08, 330, 90, WHITE)


def craft(c, x, y, s, a=1.0):
    """Cassini-like orbiter: big dish on top, long body, side boom"""
    c.save(); c.translate(x, y); c.scale(s, s)
    dish = skia.Path(); dish.addArc(skia.Rect.MakeLTRB(-60, -90, 60, -30), 180, 180); dish.close()
    fill(c, dish, WHITE, 0.85 * a); stroke(c, dish, WHITE, 4 / s, a, 0.6)
    body = poly((-26, -60), (26, -60), (22, 60), (-22, 60))
    fill(c, body, (200, 170, 90), 0.8 * a); stroke(c, body, WHITE, 3 / s, a, 0.4)
    stroke(c, line((22, 0), (110, 30)), WHITE, 3 / s, a, 0.3)
    fill(c, poly((-14, 60), (14, 60), (8, 84), (-8, 84)), DIM, a)
    c.restore()


def sc_cassini(c, t):
    stage(c, t, ground=False)
    mx, my, r = W / 2, 760, 320
    moon(c, mx, my, r, t)
    stripes(c, mx, my, r)
    jets(c, mx, my, r, t, 1.0, 30, 1.3, seed=7)
    k = smooth(seg(t, S[5] + 0.2, T_TASTE + 0.6))
    px, py = lerp(-120, W + 120, k), my + r * 1.05 + 60 * math.sin(k * math.pi)
    tr = skia.Path(); tr.moveTo(-120, my + r * 1.05); tr.lineTo(px, py)
    stroke(c, tr, CYAN, 3, 0.6, 0.4, dash=[12, 10], phase=-t * 60)
    craft(c, px, py, 0.9, 1.0)
    if t >= T_CAS:
        text(c, "CASSINI, OCT 2015", W / 2, 1520, 56, CYAN, seg(t, T_CAS, T_CAS + 0.3))
        text(c, "49 km ABOVE THE JETS", W / 2, 1600, 42, WHITE, seg(t, T_THRU, T_THRU + 0.3), wt_="ExtraBold")
    if t >= T_TASTE:
        text(c, "WATER, SALT, SILICA, HYDROGEN", W / 2, 1700, 40, SPR, seg(t, T_TASTE, T_TASTE + 0.3), wt_="ExtraBold")
    cap(c, "A TASTE OF ALIEN OCEAN", t, S[5], S[6] - 0.02, 330, 74, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_tub), (S[2] - 0.04, sc_stripes), (S[3] - 0.04, sc_ocean),
          (S[4] - 0.04, sc_ering), (S[5] - 0.04, sc_cassini)]


def cues():
    return sorted([(0.02, "open"), (T_200, "ding"), (S[1] - 0.04, "cut"), (T_TUB, "land"), (S[2] - 0.04, "cut"),
                   (T_JETS, "ding2"), (S[3] - 0.04, "cut"), (T_OCEAN, "land"), (S[4] - 0.04, "cut"), (T_RING, "ding"),
                   (S[5] - 0.04, "cut"), (T_TASTE, "hush")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "F"), (S[2], S[3], "Am"), (S[3], S[4], "G"), (S[4], S[5], "C"), (S[5], END + 1, "Dm")],
    riser=(T_OCEAN - 0.8, T_OCEAN + 0.1), hush=(T_TASTE - 0.1, T_TASTE + 0.5),
    sheet=[0.0, T_SECOND + 0.6, T_TUB + 0.6, T_TIGER + 0.6, T_JETS + 0.5, T_OCEAN + 0.6, T_SQZ + 0.6, T_E + 0.6, T_THRU + 0.6, T_TASTE + 0.6])
