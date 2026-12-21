# -*- coding: utf-8 -*-
"""WL-389 "How Does an Eel Make 860 Volts?" -- Apr 22 2027, A slot. Neon kit episode.

Spine: hook (one fish zaps 860 V, more than any other animal) -> who (Volta's electric eel, said as 'the electric eel of the Amazon', Amazon; really a
knifefish, not a true eel) -> how (body mostly electrocytes, each only a fraction of a volt ~0.15 V) -> thousands
stacked in series like batteries -> volts add up; stuns prey and can leap out of the water to shock a threat ->
scale (a US wall socket = 120 V; 860 V is more than 7x). Slate fact checked.
"""
SPEC = {
    "id": "WL-389", "slug": "electric-eel",
    "title": "How Does an Eel Make 860 Volts? ⚡",
    "lines": ["One fish can zap you with eight hundred and sixty volts, more than any other animal.",
              "It's the electric eel of the Amazon, and it isn't even a true eel. It's a knifefish.",
              "Its body is packed with cells called electrocytes. Each one makes only a fraction of a volt.",
              "But thousands are stacked in a row, like batteries in a flashlight, so their voltages add up.",
              "It stuns fish with it, and can even leap out of the water to shock a threat.",
              "A US wall socket gives a hundred and twenty volts. This fish beats it more than seven times.",
              "Follow for a new what if, every day."],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.97,
    "sources": ["Electrophorus voltai discharges up to ~860 V, the strongest known bioelectric discharge (de Santana et al. 2019, Nature Communications)",
                "Electric eels are gymnotiform knifefish, not true eels (Anguilliformes)",
                "Electrocytes ~0.15 V each, thousands stacked in series in the main organ, ~80% of body length (Catania; Xu & Lavan 2008)",
                "Leaping attack on partly submerged threats (Catania 2016, PNAS)", "US mains 120 V; 860/120 = 7.2"],
    "next_tease": "WHAT IF A SPECK OF DUST HIT YOU AT LIGHT SPEED?",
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


T_ZAP = CW("zap", S[0], S[0] + 0.8)
T_860 = CW("860", S[0], S[0] + 1.6)
T_ANIM = CW("animal", S[0] + 1.5, S[0] + 3.4)
T_EEL = CW("eel", S[1], S[1] + 0.8)
T_TRUE = CW("true", S[1], S[1] + 2.8)
T_KNIFE = CW("knife", S[1] + 2.5, S[1] + 4.2)
T_CELLS = CW("cells", S[2], S[2] + 1.0)
T_ELEC = CW("electro", S[2], S[2] + 1.6)
T_FRAC = CW("fraction", S[2] + 1.5, S[2] + 3.2)
T_THOU = CW("thousands", S[3], S[3] + 0.3)
T_STACK = CW("stacked", S[3], S[3] + 1.0)
T_BATT = CW("batteries", S[3], S[3] + 2.0)
T_ADD = CW("add", S[3] + 2.5, S[3] + 4.2)
T_STUN = CW("stuns", S[4], S[4] + 0.4)
T_LEAP = CW("leap", S[4] + 1.0, S[4] + 2.6)
T_SHOCK = CW("shock", S[4] + 2.0, S[4] + 3.8)
T_SOCK = CW("socket", S[5], S[5] + 1.0)
T_120 = CW("120", S[5], S[5] + 2.0)
T_SEVEN = CW("seven", S[5] + 2.0, S[5] + 4.6)

ZAP = (230, 255, 90); EELC = (120, 220, 170); RIV0, RIV1 = (10, 50, 45), (2, 12, 14); WATER_Y = 560


def river(c, t, top=WATER_Y):
    stage(c, t, ground=False)
    sh = skia.GradientShader.MakeLinear([(0, top), (0, H)], [col(RIV0), col(RIV1)])
    c.drawRect(skia.Rect.MakeLTRB(0, top, W, H), skia.Paint(Shader=sh))
    p = skia.Path()
    for i in range(41):
        x = -20 + (W + 40) * i / 40; y = top + 7 * math.sin(x / 45 + t * 2.4)
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    stroke(c, p, (120, 220, 200), 4, 0.8, 0.5)
    for i in range(7):                                    # slow bubbles
        x = (i * 157 + 40) % W; y = H - ((t * 60 + i * 230) % (H - top))
        stroke(c, circle(x, y, 6 + i % 3 * 3), (140, 220, 210), 2, 0.4, 0.2)


def eel_path(L, t, wave=1.0):
    """electric-eel side silhouette, head at x=0 (left), length L, body undulating"""
    n = 40; top = []; bot = []
    for i in range(n + 1):
        u = i / n; x = u * L
        h = L * 0.08 * (1.0 if u < 0.12 else (1 - 0.85 * ((u - 0.12) / 0.88) ** 1.3))
        if u < 0.08: h *= 0.65 + 0.35 * math.sqrt(u / 0.08)
        yc = math.sin(u * 7 - t * 5) * L * 0.018 * u * wave
        top.append((x, yc - h)); bot.append((x, yc + h * 0.9))
    p = skia.Path(); p.moveTo(*top[0])
    for q in top[1:]: p.lineTo(*q)
    for q in reversed(bot): p.lineTo(*q)
    p.close()
    fin = skia.Path()                                     # the long ribbon fin under the body (knifefish signature)
    for i in range(6, n + 1):
        u = i / n; x, y = bot[i]
        y2 = y + L * 0.025 * (1 - u) + math.sin(u * 40 - t * 14) * L * 0.006
        (fin.moveTo if i == 6 else fin.lineTo)(x, y2)
    return p, fin, top, bot


def eel(c, x, y, L, t, a=1.0, rot=0.0, charge=0.0, wave=1.0):
    c.save(); c.translate(x, y); c.rotate(rot)
    p, fin, top, bot = eel_path(L, t, wave)
    if charge > 0: glow_blob(c, L * 0.5, 0, L * 0.6, ZAP, 0.25 * charge * a)
    fill(c, p, (30, 70, 60), 0.9 * a); stroke(c, p, EELC, max(3, L * 0.007), a, 0.8)
    stroke(c, fin, EELC, max(2, L * 0.004), 0.8 * a, 0.5)
    fill(c, circle(L * 0.035, -L * 0.012, max(3, L * 0.006)), WHITE, a)
    stroke(c, line((L * 0.002, L * 0.012), (L * 0.03, L * 0.016)), EELC, max(2, L * 0.003), 0.8 * a, 0.2)
    c.restore()


def zaps(c, cx, cy, rx, ry, t, a=1.0, n=7, seed=0):
    if a <= 0: return
    rs = np.random.RandomState(int(t * 14) + seed)
    for i in range(n):
        ang = rs.uniform(0, 2 * math.pi); r0 = rs.uniform(0.5, 0.8)
        x0, y0 = cx + math.cos(ang) * rx * r0, cy + math.sin(ang) * ry * r0
        x1, y1 = cx + math.cos(ang) * rx * 1.25, cy + math.sin(ang) * ry * 1.4
        N.bolt(c, x0, y0, x1, y1, 1.0, a * 0.9, seed=rs.randint(99), color=ZAP, w=5)


def sc_hook(c, t):
    river(c, t)
    eel(c, 90, 1080, 900, t, 1.0, charge=1.0)
    zaps(c, 540, 1080, 460, 120, t, 1.0)
    text(c, "860 V", W / 2, 1460, 170, ZAP, 1.0, 1.0 + 0.05 * math.sin(t * 20) * seg(t, T_860, T_860 + 0.3))
    text(c, "STRONGEST SHOCK OF ANY ANIMAL", W / 2, 1620, 42, WHITE, seg(t, T_ANIM - 0.3, T_ANIM), wt_="ExtraBold")
    cap(c, "860 VOLTS", t, -0.4, S[1] - 0.08, 300, 120, ZAP)
    cap(c, "FROM A FISH", t, -0.4, S[1] - 0.08, 428, 100, WHITE)


def sc_knife(c, t):
    river(c, t)
    eel(c, 120, 1000, 840, t, 1.0)
    text(c, "AMAZON RIVER", W / 2, 700, 44, DIM, seg(t, S[1] + 0.1, S[1] + 0.4), wt_="ExtraBold")
    if t >= T_TRUE - 0.2:
        b = seg(t, T_TRUE - 0.2, T_TRUE + 0.1) * (1 - seg(t, T_KNIFE - 0.2, T_KNIFE))
        text(c, "NOT A TRUE EEL", W / 2, 1300, 70, RED, b)
    if t >= T_KNIFE - 0.2:
        a = seg(t, T_KNIFE - 0.2, T_KNIFE + 0.1)
        text(c, "A KNIFEFISH", W / 2, 1340, 90, EELC, a)
        stroke(c, line((700, 1150), (640, 1090)), WHITE, 4, a, 0.3)
        text(c, "RIBBON FIN", 800, 1185, 42, WHITE, a, wt_="ExtraBold")
    cap(c, "THE ELECTRIC EEL", t, S[1], S[2] - 0.08, 330, 100, WHITE)


def sc_cells(c, t):
    river(c, t)
    z = 1.0 + 1.6 * eout(seg(t, T_ELEC - 0.2, T_ELEC + 0.6))
    with cam(c, z, lerp(540, 560, seg(z, 1, 2.6)), 1000, 0, t):
        eel(c, 120, 1000, 840, t, 1.0, wave=0.0)
        c.save()
        p, _, top, bot = eel_path(840, t, 0.0)
        c.translate(120, 1000); c.clipPath(p, doAntiAlias=True)
        for i in range(70):                                    # the electric organ: stacked plates over ~80% of the body
            x = 180 + i * 9.5
            stroke(c, line((x, -60), (x, 60)), ZAP, 2.2, 0.8 * seg(t, T_CELLS - 0.2, T_CELLS + 0.3), 0.6)
        c.restore()
    text(c, "ELECTROCYTES", W / 2, 1380, 74, ZAP, seg(t, T_ELEC - 0.2, T_ELEC + 0.1))
    if t >= T_FRAC - 0.2:
        text(c, "EACH: ~0.15 V", W / 2, 1480, 60, WHITE, seg(t, T_FRAC - 0.2, T_FRAC + 0.1))
    cap(c, "LIVING BATTERY CELLS", t, S[2], S[3] - 0.08, 330, 86, WHITE)


def batt(c, x, y, w, h, a, lit):
    p = poly((x - w / 2, y + h / 2), (x + w / 2, y + h / 2), (x + w / 2, y - h / 2), (x - w / 2, y - h / 2))
    fill(c, p, ZAP if lit else DIM, (0.35 if lit else 0.15) * a); stroke(c, p, ZAP if lit else DIM, 3, a, 0.5 if lit else 0.1)
    stroke(c, line((x + w / 2, y - h * 0.2), (x + w / 2 + 8, y - h * 0.2)), ZAP if lit else DIM, 4, a, 0.2)


def sc_stack(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_THOU - 0.1, T_ADD + 0.5)
    rows, cols = 16, 6; n = rows * cols; lit = int(n * eout(k))
    for i in range(n):
        r, q = divmod(i, cols)
        x = 230 + q * 124; y = 560 + r * 54
        batt(c, x, y, 100, 36, 1.0, i < lit)
    v = 860 * eout(k)
    text(c, "%d V" % round(v), W / 2, 1520, 150, ZAP, 1.0)
    text(c, "IN A ROW, LIKE BATTERIES", W / 2, 1660, 50, WHITE, seg(t, T_BATT - 0.2, T_BATT + 0.1), wt_="ExtraBold")
    text(c, "THOUSANDS OF CELLS", W / 2, 1740, 44, DIM, seg(t, T_THOU, T_THOU + 0.3), wt_="ExtraBold")
    cap(c, "THEY ADD UP", t, S[3], S[4] - 0.08, 330, 112, WHITE)


def small_fish(c, x, y, s, a=1.0, flip=False, stunned=0.0):
    c.save(); c.translate(x, y); c.rotate(180 * stunned)
    p = skia.Path(); p.moveTo(-40 * s, 0); p.quadTo(0, -26 * s, 40 * s, 0); p.quadTo(0, 26 * s, -40 * s, 0); p.close()
    tl = poly((40 * s, 0), (66 * s, -20 * s), (66 * s, 20 * s))
    cc = (200, 210, 230)
    fill(c, p, cc, 0.3 * a); stroke(c, p, cc, 3, a, 0.4); stroke(c, tl, cc, 3, a, 0.4)
    fill(c, circle(-24 * s, -4 * s, 4 * s), WHITE, a)
    c.restore()


def sc_leap(c, t):
    river(c, t, top=1100)
    ls = seg(t, T_LEAP - 0.3, T_SHOCK + 0.2)
    if ls <= 0:
        eel(c, 150, 1450, 700, t, 1.0, charge=seg(t, T_STUN - 0.1, T_STUN + 0.1))
        st = seg(t, T_STUN, T_STUN + 0.4)
        for i, (x, y) in enumerate(((870, 1380), (930, 1520), (820, 1600))):
            small_fish(c, x, y - 60 * st, 1.0, stunned=st)
        zaps(c, 860, 1480, 120, 120, t, seg(t, T_STUN - 0.1, T_STUN + 0.1) * (1 - seg(t, T_STUN + 0.6, T_STUN + 0.9)))
        text(c, "STUNS PREY", W / 2, 1800, 58, ZAP, seg(t, T_STUN, T_STUN + 0.2))
    else:
        ang = lerp(10, -48, eout(ls))
        hx, hy = lerp(260, 640, eout(ls)), lerp(1300, 880, eout(ls))
        eel(c, hx - 420 * math.cos(math.radians(ang)), hy - 420 * math.sin(math.radians(ang)), 620, t, 1.0, rot=ang, charge=1.0, wave=0.3)
        x0 = 760; stroke(c, line((x0, 1100), (x0 + 90, 640)), (200, 170, 140), 12, 1.0, 0.4)   # a threat: a stick poking in
        text(c, "THREAT", x0 + 130, 600, 44, (200, 170, 140), 1.0, wt_="ExtraBold")
        if t >= T_SHOCK - 0.1:
            zaps(c, x0 + 40, 860, 140, 160, t, seg(t, T_SHOCK - 0.1, T_SHOCK + 0.1))
            text(c, "ZAP!", 360, 720, 110, ZAP, seg(t, T_SHOCK - 0.1, T_SHOCK + 0.1))
        text(c, "IT LEAPS OUT OF THE WATER", W / 2, 1800, 50, WHITE, seg(t, T_LEAP - 0.2, T_LEAP + 0.1), wt_="ExtraBold")
    cap(c, "IT HUNTS WITH IT", t, S[4], S[5] - 0.08, 330, 100, WHITE)


def socket(c, x, y, a=1.0):
    r = skia.RRect.MakeRectXY(skia.Rect.MakeLTRB(x - 110, y - 150, x + 110, y + 150), 26, 26); p = skia.Path(); p.addRRect(r)
    fill(c, p, WHITE, 0.08 * a); stroke(c, p, WHITE, 5, a, 0.5)
    for yy in (y - 70, y + 50):
        for dx in (-30, 30):
            stroke(c, line((x + dx, yy - 22), (x + dx, yy + 22)), WHITE, 9, a, 0.2)
        q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - 14, yy + 34, x + 14, yy + 62), 180, 180); q.close()
        fill(c, q, WHITE, a)


def sc_socket(c, t):
    stage(c, t, ground=False)
    socket(c, 220, 800)
    text(c, "120 V", 220, 1020, 64, WHITE, seg(t, T_120 - 0.2, T_120 + 0.1))
    PXV = 0.85                                    # px per volt: bars to scale
    base = 1700
    k = seg(t, T_120 - 0.2, T_120 + 0.2)
    fill(c, poly((470, base), (610, base), (610, base - 120 * PXV * k), (470, base - 120 * PXV * k)), WHITE, 0.7)
    text(c, "SOCKET", 540, base + 50, 36, DIM, 1.0, wt_="ExtraBold")
    k2 = eout(seg(t, T_SEVEN - 0.6, T_SEVEN + 0.3))
    fill(c, poly((720, base), (860, base), (860, base - 860 * PXV * k2), (720, base - 860 * PXV * k2)), ZAP, 0.8)
    text(c, "EEL", 790, base + 50, 36, ZAP, 1.0, wt_="ExtraBold")
    if k2 > 0.95:
        text(c, "860 V", 790, base - 860 * PXV - 60, 60, ZAP, 1.0)
        text(c, "OVER 7×", 540, 1300, 80, GOLD, seg(t, T_SEVEN, T_SEVEN + 0.2))
    cap(c, "MORE THAN 7 SOCKETS", t, S[5], S[6] - 0.02, 330, 86, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_knife), (S[2] - 0.04, sc_cells), (S[3] - 0.04, sc_stack),
          (S[4] - 0.04, sc_leap), (S[5] - 0.04, sc_socket)]


def cues():
    return sorted([(0.02, "open"), (T_860, "ding"), (S[1] - 0.04, "cut"), (T_TRUE, "no"), (T_KNIFE, "ding2"),
                   (S[2] - 0.04, "cut"), (T_ELEC, "pick"), (S[3] - 0.04, "cut"), (T_ADD, "land"), (S[4] - 0.04, "cut"),
                   (T_STUN, "pick"), (T_SHOCK, "drop"), (S[5] - 0.04, "cut"), (T_SEVEN, "land")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "F"), (S[2], S[3], "C"), (S[3], S[4], "G"), (S[4], S[5], "Em"), (S[5], END + 1, "Am")],
    riser=(T_THOU, T_ADD), hush=(T_TRUE - 0.05, T_TRUE + 0.5),
    sheet=[0.0, T_ANIM + 0.3, T_TRUE + 0.3, T_KNIFE + 0.5, T_ELEC + 0.7, T_FRAC + 0.5, T_BATT + 0.3, T_ADD + 0.5,
           T_STUN + 0.5, T_SHOCK + 0.3, T_120 + 0.4, T_SEVEN + 0.5])
