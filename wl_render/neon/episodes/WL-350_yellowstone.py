# -*- coding: utf-8 -*-
"""WL-350 "What If Yellowstone's Supervolcano Erupted Tomorrow?" -- Apr 2 2027, B slot. Neon kit episode. SENSITIVE.

Spine: fear beat (about 1,000 km3 of rock and ash) -> it did that ~631,000 years ago -> ash: centimeters in the
Midwest, millimeters on the coasts (USGS ash model) -> calm payoff: yearly odds ~1 in 730,000 -> only ~5-15% of the
magma is molten, too little for a super-eruption -> likeliest next eruption is a lava flow. No victims, no gore.
"""
SPEC = {
    "id": "WL-350", "slug": "yellowstone",
    "title": "What If Yellowstone's Supervolcano Erupted Tomorrow? 🌋",
    "lines": ["If Yellowstone's supervolcano erupted tomorrow, it could hurl out about a thousand cubic kilometers of rock and ash.",
              "The last time it did that was about six hundred thirty thousand years ago.",
              "Ash would drift across the country: centimeters in the Midwest, just millimeters on both coasts.",
              "But here's the calm part. The chance in any year is about one in seven hundred thirty thousand.",
              "Most of the magma below is solid. Only about a tenth is melted, far too little for a super eruption.",
              "The likeliest next eruption is a slow lava flow, not a blast.",
              "Follow for a new what if, every day."],
    "gaps": [0.32, 0.32, 0.34, 0.32, 0.32, 0.32],
    "speed": 1.06,
    "say": {6: "Follow for uh new what if, every day."},
    "sources": ['USGS Yellowstone Volcano Observatory: Lava Creek super-eruption ~631,000 yr ago, ~1,000 km3 of material',
                'Mastin et al. 2014 (G-cubed) / USGS: a super-eruption ash cloud gives cm of ash in the upper Midwest, mm on the East and West coasts',
                'USGS YVO FAQ: annual probability of another super-eruption ~1 in 730,000 (0.00014%)',
                'USGS: upper-crust magma reservoir only ~5-15% melt (Farrell et al. 2014; Huang et al. 2015); large eruptions need far more',
                'USGS YVO: most likely next eruption at Yellowstone is a lava flow'],
    "next_tease": "HOW DOES A BEETLE FIRE BOILING SPRAY?",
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


T_ERUPT = CW("erupted", S[0], S[0] + 1.6)
T_CUBIC = CW("cubic", S[0], S[0] + 5.2)
T_ASH0 = CW("ash", S[0] + 5.0, S[0] + 7.2)
T_LAST = CW("last", S[1], S[1] + 0.2)
T_630 = CW("630", S[1], S[1] + 1.8)
T_DRIFT = CW("drift", S[2], S[2] + 0.4)
T_CM = CW("centimeters", S[2], S[2] + 2.6)
T_MM = CW("millimeters", S[2], S[2] + 4.2)
T_CALM = CW("calm", S[3], S[3] + 0.6)
T_730 = CW("730", S[3], S[3] + 4.2)
T_SOLID = CW("solid", S[4], S[4] + 1.4)
T_TENTH = CW("tenth", S[4], S[4] + 3.0)
T_FAR = CW("far", S[4], S[4] + 4.4)
T_LAVA = CW("lava", S[5], S[5] + 1.9)
T_BLAST = CW("blast", S[5], S[5] + 3.3)

MAG = (255, 110, 50)
ASH = (170, 165, 170)
CALM = (120, 235, 170)
LAND = (110, 200, 140)


def hookcap(c, t, l1, l2, t1, c2=MAG, px=80):
    a = 1 - seg(t, t1, t1 + 0.16)
    text(c, l1, W / 2, 300, px, WHITE, a)
    text(c, l2, W / 2, 404, px, c2, a)


def crust(c, t, gy=860, a=1.0, pulse=1.0):
    """cutaway: ground line with pines and a geyser, the magma reservoir glowing below"""
    fill(c, poly((-20, gy), (W + 20, gy), (W + 20, H + 20), (-20, H + 20)), (34, 26, 40), a)
    stroke(c, line((-20, gy), (W + 20, gy)), LAND, 5, a, 0.6)
    for x in (90, 160, 830, 900, 980):
        tr = poly((x, gy - 90), (x - 26, gy - 20), (x - 12, gy - 20), (x - 30, gy), (x + 30, gy), (x + 12, gy - 20), (x + 26, gy - 20))
        fill(c, tr, (40, 90, 60), a); stroke(c, tr, LAND, 3, a, 0.4)
    for i in range(6):                                   # a geyser puffing
        k = ((t * 0.9 + i / 6) % 1.0)
        glow_blob(c, 640 + math.sin(i * 3) * 10 * k, gy - 30 - 220 * k, 30 + 40 * k, WHITE, 0.25 * (1 - k) * a)
    sh = skia.GradientShader.MakeRadial((W / 2, gy + 520), 420, [col(MAG, 0.95 * a), col((150, 30, 20), 0.6 * a), col(MAG, 0)], [0, 0.7, 1])
    o = skia.Rect.MakeLTRB(W / 2 - 420, gy + 360, W / 2 + 420, gy + 660)
    c.drawOval(o, skia.Paint(AntiAlias=True, Shader=sh))
    p = skia.Path(); p.addOval(o)
    stroke(c, p, MAG, 5, (0.6 + 0.3 * math.sin(t * 3)) * a * pulse, 1.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    sh_ = punch(t, T_ERUPT, 10, 0.5)
    with cam(c, 1.0, W / 2, H / 2, sh_, t):
        crust(c, t)
    text(c, "YELLOWSTONE", W / 2, 1110, 48, LAND, 1.0, wt_="ExtraBold")
    text(c, "MAGMA RESERVOIR", W / 2, 1385, 40, WHITE, 0.85, wt_="ExtraBold")
    if t >= T_CUBIC - 1.0:
        k = seg(t, T_CUBIC - 1.0, T_CUBIC - 0.6)
        text(c, "≈ 1,000 km³", W / 2, 620, 110, MAG, k, 0.8 + 0.2 * back(k))
        text(c, "OF ROCK AND ASH", W / 2, 730, 44, ASH, seg(t, T_ASH0 - 0.3, T_ASH0), wt_="ExtraBold")
    hookcap(c, t, "WHAT IF YELLOWSTONE", "ERUPTED TOMORROW?", S[1] - 0.1, MAG, 74)


def sc_time(c, t):
    stage(c, t, ground=False)
    y = 1000; x0, x1 = 100, 980                         # 2.1 Myr ago .. now
    def xs(kyr): return x1 - (x1 - x0) * kyr / 2100.0
    a = seg(t, S[1], S[1] + 0.3)
    stroke(c, line((x0, y), (x1, y)), WHITE, 6, a, 0.5)
    for kyr, lab in ((2080, "2.1 MILLION"), (1300, "1.3 MILLION")):
        fill(c, circle(xs(kyr), y, 16), MAG, 0.6 * a)
        text(c, lab, xs(kyr), y + 70, 34, DIM, a, wt_="ExtraBold")
    text(c, "NOW", x1, y + 70, 40, CYAN, a)
    fill(c, circle(x1, y, 14), CYAN, a)
    k = seg(t, T_630 - 0.3, T_630 + 0.2)
    if k > 0:
        fill(c, circle(xs(631), y, 26), MAG, k); ring(c, xs(631), y, t, T_630, 120, MAG)
        text(c, "≈ 630,000", W / 2, 740, 120, MAG, k, 0.8 + 0.2 * back(k))
        text(c, "YEARS AGO", W / 2, 850, 56, WHITE, k)
        stroke(c, line((xs(631), y - 40), (xs(631), 900)), MAG, 3, k, 0.5, dash=[10, 10])
    text(c, "PAST SUPER-ERUPTIONS", W / 2, 1220, 40, DIM, a, wt_="ExtraBold")
    cap(c, "THE LAST TIME", t, S[1], S[2] - 0.08, 320, 100, WHITE)


US = [(-124.7, 48.4), (-123.9, 46.2), (-124.1, 42.0), (-124.2, 40.4), (-122.4, 37.8), (-120.6, 34.6), (-117.1, 32.5),
      (-114.7, 32.7), (-111.0, 31.3), (-108.2, 31.3), (-106.5, 31.8), (-104.5, 29.6), (-103.0, 29.0), (-101.4, 29.8),
      (-99.5, 27.5), (-97.4, 25.9), (-97.2, 27.8), (-94.7, 29.4), (-91.0, 29.2), (-89.4, 29.1), (-89.6, 30.2), (-88.0, 30.7),
      (-86.0, 30.4), (-84.0, 30.1), (-82.7, 28.0), (-81.8, 26.1), (-80.4, 25.2), (-80.1, 26.8), (-81.3, 30.5), (-81.0, 32.0),
      (-79.0, 33.6), (-75.5, 35.2), (-76.0, 37.0), (-75.2, 38.6), (-74.0, 40.5), (-72.0, 41.0), (-70.0, 41.7), (-70.6, 42.7),
      (-70.2, 43.7), (-67.0, 44.8), (-67.8, 47.1), (-69.2, 47.4), (-71.5, 45.0), (-74.9, 45.0), (-76.8, 43.6), (-79.2, 43.3),
      (-79.0, 42.8), (-82.4, 41.7), (-83.1, 42.2), (-82.5, 43.0), (-82.4, 45.3), (-84.6, 45.9), (-84.4, 46.5), (-87.0, 46.5),
      (-89.6, 48.0), (-95.2, 49.0), (-123.3, 49.0)]
YS = (-110.6, 44.5)


def usp(lon, lat): return W / 2 + (lon + 96.5) * 0.788 * 20.5, 1060 - (lat - 37.5) * 20.5


def sc_ash(c, t):
    stage(c, t, ground=False)
    p = skia.Path(); p.moveTo(*usp(*US[0]))
    for q in US[1:]: p.lineTo(*usp(*q))
    p.close()
    fill(c, p, (30, 50, 50), 0.9); stroke(c, p, LAND, 4, 1.0, 0.5)
    yx, yy = usp(*YS)
    k = eout(seg(t, T_DRIFT - 0.3, T_MM + 0.6))
    c.save(); c.clipPath(p, skia.ClipOp.kIntersect, True)
    for rr, al in ((1.0, 0.25), (0.62, 0.35), (0.3, 0.55)):            # thickest near the volcano
        R = 1000 * rr * k
        sh = skia.GradientShader.MakeRadial((yx + 0.25 * R, yy + 0.05 * R), max(1, R), [col(ASH, al), col(ASH, al * 0.6), col(ASH, 0)], [0, 0.7, 1])
        c.drawCircle(yx + 0.25 * R, yy + 0.05 * R, max(1, R), skia.Paint(AntiAlias=True, Shader=sh))
    c.restore()
    fill(c, circle(yx, yy, 13), MAG, 1.0); glow_blob(c, yx, yy, 60, MAG, 0.6)
    text(c, "YELLOWSTONE", yx, yy - 50, 32, MAG, 1.0, wt_="ExtraBold")
    if t >= T_CM - 0.2:
        mx, my = usp(-91.5, 42.5)
        b = seg(t, T_CM - 0.2, T_CM + 0.2)
        fill(c, circle(mx, my, 9), WHITE, b)
        text(c, "MIDWEST: cm", mx + 40, my - 120, 50, WHITE, b)
        stroke(c, line((mx, my - 14), (mx + 20, my - 86)), WHITE, 3, b, 0.3)
    if t >= T_MM - 0.2:
        b = seg(t, T_MM - 0.2, T_MM + 0.2)
        for lon, lat in ((-122.4, 37.8), (-74.0, 40.7)):
            x, y = usp(lon, lat); fill(c, circle(x, y, 9), CYAN, b)
        text(c, "COASTS: mm", W / 2, 1450, 56, CYAN, b)
    cap(c, "ASH ACROSS THE COUNTRY", t, S[2], S[3] - 0.08, 320, 70, WHITE)


def sc_odds(c, t):
    stage(c, t, ground=False)
    glow_blob(c, W / 2, 900, 700, CALM, 0.10)
    a = seg(t, T_CALM - 0.2, T_CALM + 0.2)
    text(c, "THE CHANCE IN ANY YEAR", W / 2, 640, 50, CALM, a, wt_="ExtraBold")
    k = seg(t, T_730 - 0.4, T_730 + 0.2)
    if k > 0:
        text(c, "1 IN", W / 2, 800, 90, WHITE, k)
        text(c, "730,000", W / 2, 950, 170, CALM, k, 0.8 + 0.2 * back(k))
        text(c, "≈ 0.00014% PER YEAR", W / 2, 1090, 46, DIM, seg(t, T_730 + 0.3, T_730 + 0.6), wt_="ExtraBold")
    # Watt, relaxed, with a slow breathing glow
    watt(c, W / 2, 1600, 1.1, t, look=0.0, glow=0.6 + 0.3 * math.sin(t * 1.5))
    cap(c, "THE CALM PART", t, S[3], S[4] - 0.08, 320, 96, WHITE)


def sc_mush(c, t):
    stage(c, t, ground=False)
    cx, cy, R = W / 2, 980, 360
    # NEW: a magnified "crystal mush": solid crystals with thin glowing melt in between
    sh = skia.GradientShader.MakeRadial((cx, cy), R, [col(MAG, 0.85), col((160, 40, 20), 0.85)])
    c.drawCircle(cx, cy, R, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); clip = circle(cx, cy, R); c.clipPath(clip, skia.ClipOp.kIntersect, True)
    rs = __import__("random").Random(11)
    ks = seg(t, S[4] + 0.1, T_SOLID + 0.3)
    for i in range(70):
        x = cx + rs.uniform(-R, R); y = cy + rs.uniform(-R, R); r = rs.uniform(46, 70); rot = rs.uniform(0, 1)
        pts = [(x + math.cos(2 * math.pi * (j / 6 + rot)) * r, y + math.sin(2 * math.pi * (j / 6 + rot)) * r * 0.86) for j in range(6)]
        hx = poly(*pts)
        fill(c, hx, (90, 86, 96), ks); stroke(c, hx, (190, 185, 200), 3, ks, 0.0, core=False)
    c.restore()
    stroke(c, circle(cx, cy, R), WHITE, 5, 1.0, 0.6)
    text(c, "MAGNIFIED", cx, cy + R + 50, 32, DIM, 1.0, wt_="ExtraBold")
    if t >= T_SOLID:
        text(c, "MOSTLY SOLID CRYSTAL", cx, 555, 52, ASH, seg(t, T_SOLID, T_SOLID + 0.3))
    # melt meter
    if t >= T_TENTH - 0.3:
        b = seg(t, T_TENTH - 0.3, T_TENTH + 0.1)
        x0, x1, y = 160, 920, 1530
        stroke(c, line((x0, y), (x1, y)), DIM, 26, b, 0.2, core=False)
        stroke(c, line((x0, y), (lerp(x0, x1, 0.10 * eout(seg(t, T_TENTH - 0.2, T_TENTH + 0.4))), y)), MAG, 26, b, 0.8)
        text(c, "MELTED: ~10%", x0 + 150, y + 70, 42, MAG, b, wt_="ExtraBold")
    if t >= T_FAR:
        text(c, "FAR TOO LITTLE TO ERUPT BIG", W / 2, 1680, 46, CALM, seg(t, T_FAR, T_FAR + 0.3))
    cap(c, "NOT READY TO BLOW", t, S[4], S[5] - 0.08, 320, 84, WHITE)


def sc_lava(c, t):
    stage(c, t, ground=False)
    gy = 1250
    fill(c, poly((-20, gy), (W + 20, gy), (W + 20, H + 20), (-20, H + 20)), (34, 26, 40), 1.0)
    stroke(c, line((-20, gy), (W + 20, gy)), LAND, 5, 1.0, 0.6)
    for x in (620, 720, 860, 980):
        tr = poly((x, gy - 110), (x - 30, gy - 30), (x - 14, gy - 30), (x - 36, gy), (x + 36, gy), (x + 14, gy - 30), (x + 30, gy - 30))
        fill(c, tr, (40, 90, 60), 1.0); stroke(c, tr, LAND, 3, 1.0, 0.4)
    k = seg(t, S[5], END)                                # creeps at walking pace (slow)
    front = lerp(300, 560, k)
    p = skia.Path(); p.moveTo(-20, gy)
    p.lineTo(-20, gy - 130); p.cubicTo(front * 0.5, gy - 150, front - 60, gy - 130, front, gy)
    p.close()
    fill(c, p, (150, 40, 20), 1.0); stroke(c, p, MAG, 6, 1.0, 1.0)
    for i in range(5):
        x = 40 + i * (front - 60) / 5
        stroke(c, line((x, gy - 100), (x + 50, gy - 60)), (255, 200, 80), 4, 0.6 + 0.3 * math.sin(t * 3 + i), 0.8)
    if t >= T_LAVA - 0.2:
        text(c, "A SLOW LAVA FLOW", W / 2, 820, 72, MAG, seg(t, T_LAVA - 0.2, T_LAVA + 0.1))
    if t >= T_BLAST - 0.2:
        text(c, "NOT A BLAST", W / 2, 940, 72, CALM, seg(t, T_BLAST - 0.2, T_BLAST + 0.1))
    watt(c, 900, gy, 0.6, t, look=-0.8)
    cap(c, "WHAT'S MORE LIKELY", t, S[5], S[6] - 0.02, 320, 84, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_time), (S[2] - 0.04, sc_ash), (S[3] - 0.04, sc_odds), (S[4] - 0.04, sc_mush),
          (S[5] - 0.04, sc_lava)]


def cues():
    return sorted([(0.02, "open"), (T_ERUPT, "drop"), (T_CUBIC - 1.0, "land"), (S[1] - 0.04, "cut"), (T_630, "ding"),
                   (S[2] - 0.04, "cut"), (T_CM, "pick"), (T_MM, "pick"), (S[3] - 0.04, "cut"), (T_730, "land"),
                   (S[4] - 0.04, "cut"), (T_TENTH, "ding"), (S[5] - 0.04, "cut"), (T_BLAST, "ding2"), (S[6], "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "Dm"), (S[3], S[4], "C"), (S[4], S[5], "F"), (S[5], END + 1, "C")],
    riser=(T_730 - 0.8, T_730 + 0.1), hush=(T_CALM - 0.1, T_CALM + 0.4),
    sheet=[0.0, T_ERUPT + 0.6, T_CUBIC + 1.0, T_630 + 0.6, T_CM + 0.5, T_MM + 0.8, T_CALM + 0.6, T_730 + 0.8, T_SOLID + 0.6, T_TENTH + 0.8, T_FAR + 0.8, T_LAVA + 0.5, T_BLAST + 0.4])
