# -*- coding: utf-8 -*-
"""WL-396 "What If a Volcano Grew in Your Backyard?" -- Apr 25 2027, B slot (W). Neon kit episode.

Spine: hook (Feb 20 1943, a Mexican farmer's cornfield cracks open and smokes) -> next day a ~50 m cone ->
Paricutin -> it grew for nine years to 424 m, taller than the Eiffel Tower (330 m) -> lava buried two villages;
a church tower still stands out of the rock -> the first time scientists watched a volcano's whole life, birth to end.
"""
SPEC = {
    "id": "WL-396", "slug": "volcano-backyard",
    "title": "What If a Volcano Grew in Your Backyard? 🌋",
    "lines": ["On February 20th, 1943, a farmer in Mexico saw his cornfield crack open and start to smoke.",
              "By the next day, a volcano about 50 meters tall stood where his corn had been.",
              "They named it Parícutin, after the village nearby.",
              "It kept growing for nine years, to 424 meters. Taller than the Eiffel Tower.",
              "Its lava buried two villages. Only a church tower still sticks out of the rock.",
              "It was the first time scientists watched a volcano's whole life, from birth to the end.",
              "Follow for a new what if, every day."],
    "gaps": [0.24, 0.22, 0.24, 0.24, 0.22, 0.26],
    "speed": 1.04,
    "say": {2: "They named it Pah ree koo teen, after the village nearby."},
    "sources": ["Paricutin opened 20 Feb 1943 in Dionisio Pulido's cornfield, Michoacan; ~50 m high after the first day; 424 m above the field when activity ended in 1952 (Smithsonian GVP; USGS) - checked Dec 21 2026",
                "Lava buried the villages of Paricutin and San Juan Parangaricutiro; the San Juan church towers still stand out of the flow (Smithsonian GVP)",
                "First volcano whose complete life cycle (birth to extinction, 1943-1952) scientists documented (Smithsonian GVP); Eiffel Tower 330 m with antennas"],
    "next_tease": "WHY IS THE SUNLIGHT ON YOUR FACE SO OLD?",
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


T_FEB = CW("february", 0.0, 0.42)
T_CORN = CW("cornfield", S[0], S[0] + 4.9)
T_CRACK = CW("crack", S[0], S[0] + 5.5)
T_SMOKE = CW("smoke", S[0], S[0] + 6.9)
T_NEXT = CW("next", S[1], S[1] + 0.2)
T_50 = CW("50", S[1], S[1] + 2.0)
T_CORN2 = CW("corn", S[1] + 2.5, S[1] + 3.8)
T_NAMED = CW("named", S[2], S[2] + 0.1)
T_VILL = CW("village", S[2], S[2] + 2.3)
T_NINE = CW("nine", S[3], S[3] + 0.8)
T_424 = CW("424", S[3], S[3] + 1.9)
T_EIF = CW("eiffel", S[3], S[3] + 4.6)
T_LAVA = CW("lava", S[4], S[4] + 0.1)
T_TWO = CW("two", S[4], S[4] + 0.8)
T_CHURCH = CW("church", S[4], S[4] + 2.5)
T_FIRST = CW("first", S[5], S[5] + 0.3)
T_BIRTH = CW("birth", S[5], S[5] + 3.7)
T_END = CW("end", T_BIRTH, S[5] + 4.4)

LAVA = (255, 112, 40); EMBER = (255, 60, 50); CORN = (150, 220, 90); ASH = (150, 150, 165); EIF = CYAN
GY = 1450


def dusk(c, t, glow=0.0):
    sh = skia.GradientShader.MakeLinear([(0, 0), (0, H)], [col((24, 14, 40)), col((6, 4, 14))])
    c.drawRect(skia.Rect.MakeWH(W, H), skia.Paint(Shader=sh))
    for i, (sx, sy, sr, sp) in enumerate(K._STARS[:50]):
        c.drawCircle(sx * W, sy * 900, 1.2 + 2 * sr, skia.Paint(AntiAlias=True, Color=col((255, 220, 200), 0.3 * (0.5 + 0.5 * math.sin(t * (1 + sp) + i)))))
    if glow > 0: glow_blob(c, W / 2, 1000, 900, LAVA, 0.18 * glow)


def field(c, t, gy=GY, a=1.0, shake=0.0):
    """ploughed furrows in perspective + a row of corn stalks"""
    fill(c, poly((-300, gy), (W + 300, gy), (W + 300, H + 600), (-300, H + 600)), (40, 26, 20), 0.9 * a)
    for i in range(-8, 9):
        stroke(c, line((W / 2 + i * 40, gy), (W / 2 + i * 260, H + 40)), (120, 80, 50), 3, 0.5 * a, 0.2)
    stroke(c, line((-20, gy), (W + 20, gy)), (180, 120, 80), 4, 0.8 * a, 0.6)


def stalk(c, x, y, h, t, a=1.0, color=CORN, burn=0.0):
    if a <= 0.003: return
    sw = math.sin(t * 1.6 + x * 0.01) * 6
    color = tuple(int(lerp(color[i], (90, 60, 40)[i], burn)) for i in range(3))
    p = skia.Path(); p.moveTo(x, y); p.quadTo(x + sw * 0.5, y - h * 0.5, x + sw, y - h)
    stroke(c, p, color, 5, a, 0.4)
    for k, s_ in ((0.35, -1), (0.5, 1), (0.66, -1), (0.8, 1)):          # long arching leaves
        bx, by = x + sw * k, y - h * k
        l = skia.Path(); l.moveTo(bx, by); l.quadTo(bx + s_ * h * 0.22, by - h * 0.16, bx + s_ * h * 0.34, by + h * 0.04)
        stroke(c, l, color, 4, a, 0.3)
    ear = skia.Path(); ear.addOval(skia.Rect.MakeLTRB(x + sw * 0.55 + 4, y - h * 0.62, x + sw * 0.55 + 18, y - h * 0.44))
    fill(c, ear, GOLD, 0.7 * a * (1 - burn))
    for d in (-10, 0, 10):                                            # tassel
        stroke(c, line((x + sw, y - h), (x + sw + d, y - h - 22)), GOLD, 3, a * (1 - burn), 0.3)


def puff(c, x, y, t, t0, a=1.0, n=6, spread=1.0, color=ASH):
    if t < t0: return
    for i in range(n):
        ph = ((t - t0) * 0.45 + i / n) % 1.0
        r = 30 + 160 * ph * spread
        fill(c, circle(x + math.sin(i * 2.1 + t) * 40 * ph * spread, y - 600 * ph * spread, r), color, 0.22 * (1 - ph) * a * seg(t, t0, t0 + 0.4))


def cone(c, x, gy, h, t, a=1.0, hot=1.0, hw=0.55):
    """cinder cone with a glowing crater; hot 0..1 = how much lava glow"""
    if h < 2: return
    top = 0.12 * h
    p = poly((x - h * hw, gy), (x - top, gy - h), (x + top, gy - h), (x + h * hw, gy))
    hc = tuple(int(lerp(ASH[i], LAVA[i], hot)) for i in range(3))
    fill(c, p, (60, 40, 40), 0.9 * a); fill(c, p, hc, 0.18 * a); stroke(c, p, hc, 6, a, 0.9)
    for k in range(3):                                                # lava streaks down the flank
        sx = x + (k - 1) * top * 0.6
        q = skia.Path(); q.moveTo(sx, gy - h); q.quadTo(sx + (k - 1) * h * 0.12, gy - h * 0.5, sx + (k - 1) * h * 0.30, gy)
        stroke(c, q, LAVA, 4, 0.7 * a * hot, 0.8, trim=(0, 0.55 + 0.25 * math.sin(t * 2 + k)))
    glow_blob(c, x, gy - h, max(60, h * 0.35), LAVA, 0.45 * a * hot)


def bombs(c, x, y, t, a=1.0, n=7, reach=260, seed=4):
    rs = np.random.RandomState(seed)
    for i in range(n):
        vx = rs.uniform(-1, 1) * reach; vy = rs.uniform(0.7, 1.2) * reach * 2.2; ph = (t * 0.9 + rs.rand()) % 1.0
        px, py = x + vx * ph, y - vy * ph + 2.2 * reach * ph * ph * 1.4
        qx, qy = x + vx * (ph - 0.06), y - vy * (ph - 0.06) + 2.2 * reach * (ph - 0.06) ** 2 * 1.4
        stroke(c, line((qx, qy), (px, py)), LAVA, 6, a * (1 - ph), 1.0)


def eiffel(c, x, gy, h, a=1.0, color=EIF):
    """lattice tower silhouette (a famous 330 m landmark), base centre (x, gy)"""
    if a <= 0.003: return
    L_ = [(-0.19, 0), (-0.13, -0.20), (-0.085, -0.36), (-0.03, -0.62), (-0.012, -0.92), (0, -1.0)]
    p = skia.Path(); p.moveTo(x + L_[0][0] * h, gy)
    for u, v in L_[1:]: p.lineTo(x + u * h, gy + v * h)
    for u, v in reversed(L_[:-1]): p.lineTo(x - u * h, gy + v * h)
    p.close()
    fill(c, p, color, 0.16 * a); stroke(c, p, color, 4, a, 0.8)
    arch = skia.Path(); arch.moveTo(x - 0.11 * h, gy); arch.quadTo(x, gy - 0.20 * h, x + 0.11 * h, gy)
    stroke(c, arch, color, 4, a, 0.6)
    for v, u in ((-0.20, 0.13), (-0.36, 0.085)):                      # the two platforms
        stroke(c, line((x - u * h * 1.1, gy + v * h), (x + u * h * 1.1, gy + v * h)), color, 5, a, 0.8)
    for k in range(6):                                                # a hint of lattice
        v0 = -0.04 - k * 0.1
        u0 = lerp(0.19, 0.03, -v0 / 0.62) if -v0 < 0.62 else 0.03
        stroke(c, line((x - u0 * h, gy + v0 * h), (x + u0 * h * 0.6, gy + (v0 - 0.06) * h)), color, 2, 0.45 * a, 0.2)


def vmeasure(c, x, y0, y1, label, color, k, px=56, side=1):
    """vertical measured span that draws on from the bottom, label beside it"""
    if k <= 0: return
    k = eout(k); yy = lerp(y0, y1, k)
    p = skia.Path(); p.moveTo(x, y0); p.lineTo(x, yy)
    p.moveTo(x - 20, y0); p.lineTo(x + 20, y0); p.moveTo(x - 20, yy); p.lineTo(x + 20, yy)
    stroke(c, p, color, 5, 1.0, 0.9)
    text(c, label, x + side * 40, (y0 + yy) / 2, px, color, seg(k, 0.5, 1.0), rot=-90 * side)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    k = seg(t, T_CRACK - 0.1, T_CRACK + 0.5)
    dusk(c, t, k)
    with cam(c, 1.0 + 0.02 * t, W / 2, 1200, punch(t, T_CRACK, 10), t):
        field(c, t)
        for i, x in enumerate((90, 200, 300, 790, 880, 990)):
            stalk(c, x, GY + 6, 260 + 30 * (i % 3), t, 1.0)
        watt(c, 220, GY + 140, 0.55, t, look=1.0, fear=0.4 * k)
        if k > 0:
            cr = skia.Path(); cr.moveTo(540 - 150 * k, GY + 30)
            for j, (dx, dy) in enumerate(((-90, 8), (-40, -6), (0, 12), (50, -4), (100, 10), (150, 0))):
                cr.lineTo(540 + dx * k, GY + 30 + dy)
            glow_blob(c, 540, GY + 30, 220 * k, LAVA, 0.6 * k)
            stroke(c, cr, LAVA, 9, k, 1.4)
        puff(c, 540, GY + 10, t, T_CRACK + 0.3, 1.0, 7, 0.9)
    text(c, "FEB 20, 1943 · MEXICO", W / 2, 470, 46, GOLD, 1.0, wt_="ExtraBold")
    cap(c, "A CORNFIELD CRACKS OPEN", t, -1.0, S[1] - 0.06, 320, 84, WHITE)


def sc_day1(c, t):
    dusk(c, t, 1.0)
    gy = 1450; h = 600 * eout(seg(t, S[1], T_50 + 0.3))
    with cam(c, 1.0, W / 2, H / 2, punch(t, T_50, 8), t):
        field(c, t, gy)
        cone(c, 600, gy, h, t)
        bombs(c, 600, gy - h, t, seg(t, S[1], S[1] + 0.3), 7, 140)
        stalk(c, 140, gy + 4, 34, t, 1.0, burn=0.7)                        # the field, to scale: corn ~2.5 m
        watt(c, 190, gy, 0.085, t, look=1.0)                                # a person ~1.7 m at 12 px/m
        if t >= T_50 - 0.2:
            vmeasure(c, 990, gy, gy - 600, "ABOUT 50 M", GOLD, seg(t, T_50 - 0.2, T_50 + 0.4), 56, -1)
    text(c, "DAY 1", W / 2, 520, 92, LAVA, seg(t, T_NEXT - 0.1, T_NEXT + 0.2))
    text(c, "FARMER (TO SCALE)", 200, gy + 70, 34, WHITE, seg(t, T_CORN2 - 0.6, T_CORN2 - 0.3), wt_="ExtraBold")
    cap(c, "BY THE NEXT DAY", t, S[1], S[2] - 0.06, 320, 104, WHITE)


def sc_name(c, t):
    dusk(c, t, 1.0)
    gy = 1500
    with cam(c, 1.25 - 0.05 * (t - S[2]), 540, 1150, 0, t):
        field(c, t, gy)
        cone(c, 540, gy, 520, t)
        bombs(c, 540, gy - 520, t, 1.0, 9, 200, 7)
    for i, x in enumerate((140, 210, 270)):                               # village houses (small, far left)
        hp = poly((x - 26, 1660), (x + 26, 1660), (x + 26, 1630), (x, 1606), (x - 26, 1630))
        stroke(c, hp, GOLD, 3, seg(t, T_VILL - 0.2, T_VILL + 0.2), 0.6)
    if t >= T_VILL - 0.2:
        text(c, "THE VILLAGE OF PARÍCUTIN", 330, 1730, 36, GOLD, seg(t, T_VILL - 0.2, T_VILL + 0.2), wt_="ExtraBold")
    text(c, "PARÍCUTIN", W / 2, 560, 120, LAVA, seg(t, T_NAMED + 0.2, T_NAMED + 0.5), 0.8 + 0.2 * back(seg(t, T_NAMED + 0.2, T_NAMED + 0.55)))
    cap(c, "THEY NAMED IT", t, S[2], S[3] - 0.06, 320, 96, WHITE)


def sc_grow(c, t):
    """nine years in a few seconds: year counter + the cone rising past a 330 m tower, heights to scale (2 px/m)"""
    dusk(c, t, 0.7)
    gy = 1560; k = smooth(seg(t, S[3] + 0.2, T_424 + 0.3)); hm = lerp(50, 424, k)
    year = int(round(lerp(1943, 1952, k)))
    tilt = lerp(80, 0, k)
    with cam(c, 1.0, W / 2, H / 2 - tilt, 0, t):
        field(c, t, gy)
        eiffel(c, 905, gy, 660, seg(t, T_EIF - 0.4, T_EIF))
        cone(c, 330, gy, hm * 2, t, 1.0, 1 - 0.4 * k)
        if t >= T_EIF - 0.4:
            text(c, "330 M", 905, gy - 700, 48, EIF, seg(t, T_EIF - 0.4, T_EIF))
        text(c, "%d M" % round(hm), 330, gy - hm * 2 - 70, 64, GOLD, 1.0)
    text(c, str(year), W / 2, 1720, 84, WHITE, 1.0)
    text(c, "HEIGHTS TO SCALE", W / 2, 1810, 36, DIM, seg(t, T_EIF, T_EIF + 0.3), wt_="ExtraBold")
    cap(c, "9 YEARS OF GROWING", t, S[3], T_EIF - 0.05, 320, 90, WHITE)
    cap(c, "TALLER THAN THE EIFFEL TOWER", t, T_EIF, S[4] - 0.06, 320, 66, GOLD)


def church(c, x, gy, s, a=1.0, color=WHITE):
    """church front: a nave gable + one bell tower with an arched opening and a small dome"""
    p = poly((x - 70 * s, gy), (x - 70 * s, gy - 110 * s), (x - 10 * s, gy - 160 * s), (x + 50 * s, gy - 110 * s), (x + 50 * s, gy))
    tw = poly((x + 50 * s, gy), (x + 50 * s, gy - 250 * s), (x + 120 * s, gy - 250 * s), (x + 120 * s, gy))
    d = skia.Path(); d.addArc(skia.Rect.MakeLTRB(x + 55 * s, gy - 290 * s, x + 115 * s, gy - 230 * s), 180, 180)
    win = skia.Path(); win.addRRect(skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x + 70 * s, gy - 225 * s, x + 100 * s, gy - 175 * s), 15 * s, 15 * s))
    for q in (p, tw): fill(c, q, color, 0.12 * a); stroke(c, q, color, 4, a, 0.7)
    stroke(c, d, color, 4, a, 0.7); stroke(c, win, color, 3, a, 0.5)
    stroke(c, line((x + 85 * s, gy - 290 * s), (x + 85 * s, gy - 330 * s)), color, 4, a, 0.6)
    stroke(c, line((x + 70 * s, gy - 315 * s), (x + 100 * s, gy - 315 * s)), color, 4, a, 0.6)


def sc_bury(c, t):
    dusk(c, t, 0.4)
    gy = 1500
    k = smooth(seg(t, T_LAVA - 0.1, T_CHURCH - 0.1))                    # the flow front crosses the town
    front = lerp(-100, W + 200, k); lvl = lerp(0, 190, k)
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        field(c, t, gy)
        for i, x in enumerate((140, 260, 380, 820, 940)):
            hp = poly((x - 44, gy), (x + 44, gy), (x + 44, gy - 60), (x, gy - 100), (x - 44, gy - 60))
            stroke(c, hp, GOLD, 4, 1.0 - 0.8 * seg(front, x - 40, x + 80), 0.6)
        church(c, 560, gy, 1.2, 1.0)
        fl = skia.Path(); fl.moveTo(-40, gy + 10)
        for i in range(30):
            xx = -40 + (front + 40) * i / 29
            fl.lineTo(xx, gy - lvl - 10 * math.sin(i * 1.3 + t * 2) * (i < 29))
        fl.lineTo(front, gy + 10); fl.close()
        fill(c, fl, (40, 30, 34), 0.95); stroke(c, fl, LAVA, 6, 0.9, 1.1)
        glow_blob(c, front, gy - lvl / 2, 160, LAVA, 0.5 * (1 - seg(t, T_CHURCH, T_CHURCH + 1)))
    if t >= T_CHURCH:
        ring(c, 662, gy - 330, t, T_CHURCH + 0.05, 150, GOLD, 0.6)
        text(c, "THE CHURCH TOWER STILL STANDS", W / 2, 1640, 46, GOLD, seg(t, T_CHURCH, T_CHURCH + 0.3))
    if t >= T_TWO:
        text(c, "2 VILLAGES BURIED", W / 2, 560, 60, LAVA, seg(t, T_TWO, T_TWO + 0.3) * (1 - seg(t, T_CHURCH - 0.2, T_CHURCH)))
    cap(c, "LAVA TAKES THE TOWN", t, S[4], S[5] - 0.06, 320, 86, WHITE)


def sc_life(c, t):
    dusk(c, t, 0.3)
    y = 1200; x0, x1 = 140, 940
    k = seg(t, T_FIRST - 0.2, T_END + 0.2)
    stroke(c, line((x0, y), (x0 + (x1 - x0) * k, y)), GOLD, 6, 1.0, 1.0)
    for j, (x, yr, lab, tt) in enumerate(((x0, "1943", "BIRTH", T_FIRST), (x1, "1952", "THE END", T_END))):
        a = seg(t, tt - 0.2, tt + 0.1)
        cone(c, x, y - 30, 120, t, a, 1.0 if j == 0 else 0.0)
        text(c, yr, x, y + 70, 50, GOLD if j == 0 else ASH, a)
        text(c, lab, x, y + 130, 40, WHITE, a, wt_="ExtraBold")
    for j in range(1, 4):                                                    # growth along the line
        xx = lerp(x0, x1, j / 4)
        cone(c, xx, y - 30, 120 + j * 50, t, seg(t, lerp(T_FIRST, T_END, j / 4) - 0.2, lerp(T_FIRST, T_END, j / 4)), 1 - j / 4)
    watt(c, W / 2, 1720, 0.7, t, look=math.sin(t * 1.2))
    text(c, "A VOLCANO'S WHOLE LIFE, WATCHED", W / 2, 640, 50, GOLD, seg(t, T_FIRST, T_FIRST + 0.3))
    cap(c, "A FIRST FOR SCIENCE", t, S[5], S[6] - 0.06, 320, 96, WHITE)


def sc_follow(c, t):
    dusk(c, t, 0.6)
    with cam(c, 1.0 + 0.03 * (t - S[6]), W / 2, H / 2, 0, t):
        field(c, t, 1500)
        cone(c, 540, 1500, 600, t, 1.0, 0.6)
        puff(c, 540, 900, t, S[6] - 2, 1.0, 6, 0.45)
        for x in (90, 180, 900, 990): stalk(c, x, 1506, 230, t)
    cap(c, "BORN IN A FIELD", t, S[6], END, 320, 100, LAVA)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_day1), (S[2] - 0.04, sc_name), (S[3] - 0.04, sc_grow),
          (S[4] - 0.04, sc_bury), (S[5] - 0.04, sc_life), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_CRACK, "drop"), (S[1] - 0.04, "cut"), (T_50, "land"), (S[2] - 0.04, "cut"),
                   (T_NAMED + 0.2, "ding"), (S[3] - 0.04, "cut"), (T_424, "land"), (T_EIF, "ding2"), (S[4] - 0.04, "cut"),
                   (T_CHURCH, "ding"), (S[5] - 0.04, "cut"), (T_END, "ding2"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "Dm"), (S[3], S[4], "G"), (S[4], S[5], "Em"), (S[5], S[6], "C"), (S[6], END + 1, "Am")],
    riser=(S[3] + 0.2, T_424), hush=(T_CHURCH - 0.1, T_CHURCH + 0.5),
    sheet=[0.0, T_CRACK + 0.8, T_NEXT + 0.3, T_50 + 0.6, T_NAMED + 0.8, T_VILL + 0.3, T_NINE + 0.4, T_424 + 0.4, T_EIF + 0.6,
           T_TWO + 0.3, T_CHURCH + 0.6, T_FIRST + 0.5, T_END + 0.4, S[6] + 0.6])
