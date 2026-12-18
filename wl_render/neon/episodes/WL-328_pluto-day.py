# -*- coding: utf-8 -*-
"""WL-328 "What If You Lived on Pluto for a Day?" — Mar 22 2027, B slot. Neon kit episode.

Pluto rotation 6.39 Earth days (6 d 9 h). Distance 30-49 AU (~35 AU in 2020s); sunlight at noon ~1/1000 of Earth's, comparable to Earth's light shortly after sunset - NASA's 'Pluto Time' (solarsystem.nasa.gov). Surface ~ -230 C (New Horizons).
"""
SPEC = {
    "id": 'WL-328', "slug": 'pluto-day',
    "title": 'What If You Lived on Pluto for a Day?',
    "lines": [
        'A single day on Pluto lasts more than six Earth days.',
        'It spins once every six days and nine hours, so the Sun crawls across the sky.',
        'And that Sun is just a dazzling point, over thirty times farther away than from Earth.',
        'Noon on Pluto is about as bright as Earth just after sunset.',
        'NASA even calls that moment Pluto Time, and you can step outside to see it.',
        "Stand there at noon, and it's still minus two hundred and thirty degrees Celsius.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        'Pluto rotation period 6.39 Earth days (6 d 9 h)',
        "Distance ~30-49 AU; noon sunlight ~1/1000 of Earth's",
        "NASA 'Pluto Time': Earth's light level just after sunset matches noon on Pluto",
        'Surface temperature ~ -230 C (New Horizons)',
    ],
    "next_tease": 'THE OCEAN ZONE SUNLIGHT NEVER REACHES?',
}

import os, sys, math, random
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_SIX = CW("lasts", S[0], S[0] + 1.6)
T_SPINS = CW("spins", S[1], S[1] + 0.5)
T_CRAWL = CW("crawls", S[1], S[1] + 3.6)
T_POINT = CW("dazzling", S[2], S[2] + 1.2)
T_FAR = CW("farther", S[2], S[2] + 3.4)
T_NOON = CW("noon", S[3], S[3] + 0.6)
T_SUNSET = CW("sunset", S[3], S[3] + 3.0)
T_PTIME = CW("pluto", S[4], S[4] + 2.2)
T_STEP = CW("step", S[4], S[4] + 3.6)
T_MINUS = CW("minus", S[5], S[5] + 2.4)

PL = (215, 190, 160); PL2 = (245, 230, 210); PLD = (130, 95, 75)


def pluto(c, cx, cy, r, a=1.0, rot=0.0):
    sh = skia.GradientShader.MakeRadial((cx - r * 0.3, cy - r * 0.3), r * 1.4, [col(PL2, a), col(PL, a), col((90, 70, 60), a)], [0.0, 0.55, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); cp = skia.Path(); cp.addCircle(cx, cy, r); c.clipPath(cp, doAntiAlias=True)
    hx = cx + r * 0.9 * math.sin(rot); vis = math.cos(rot)
    if vis > 0:
        s = r * 0.42
        hp = skia.Path(); hy = cy + r * 0.1
        hp.moveTo(hx, hy + s * 0.9)
        hp.cubicTo(hx - s * 1.3 * vis, hy + s * 0.2, hx - s * 1.0 * vis, hy - s * 0.9, hx, hy - s * 0.35)
        hp.cubicTo(hx + s * 1.0 * vis, hy - s * 0.9, hx + s * 1.3 * vis, hy + s * 0.2, hx, hy + s * 0.9)
        fill(c, hp, (255, 248, 235), 0.85 * a * vis)
        dk = skia.Path(); dk.addOval(skia.Rect.MakeLTRB(hx - r * 1.3 * vis - r * 0.2, cy - r * 0.1, hx - r * 0.5 * vis, cy + r * 0.6))
        fill(c, dk, PLD, 0.7 * a * vis)
    c.restore()


def ground(c, a=1.0):
    gp = skia.Path(); gp.moveTo(0, 1250)
    pts = [(0, 1250), (120, 1180), (230, 1230), (330, 1120), (470, 1240), (620, 1200), (760, 1090), (900, 1230), (1080, 1170)]
    for p in pts: gp.lineTo(*p)
    gp.lineTo(W, H); gp.lineTo(0, H); gp.close()
    fill(c, gp, (150, 130, 120), a); stroke(c, gp, (220, 200, 190), 3, a, 0.3)


def tiny_sun(c, x, y, a=1.0):
    glow_blob(c, x, y, 60, WHITE, 0.35 * a)
    c.drawCircle(x, y, 7, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    for i in range(4):
        ang = i * math.pi / 4
        stroke(c, line((x - 28 * math.cos(ang), y - 28 * math.sin(ang)), (x + 28 * math.cos(ang), y + 28 * math.sin(ang))), WHITE, 2, 0.7 * a, 0.5)


def sc_hook(c, t):
    stage(c, t, ground=False)
    tiny_sun(c, 300 + (t - 0) * 4, 700)
    ground(c)
    if t >= T_SIX:
        text(c, "1 PLUTO DAY ≈ 6.4 EARTH DAYS", W / 2, 540, 44, GOLD, seg(t, T_SIX, T_SIX + 0.4), wt_="Black")
    text(c, "NOON ON PLUTO", W / 2, 1420, 40, PL2, 1.0, wt_="Black")
    cap(c, "A WEEK-LONG DAY", t, 0.0, S[1] - 0.08, 300, 66, WHITE)


def sc_spin(c, t):
    stage(c, t, ground=False)
    k = seg(t, T_SPINS, T_CRAWL + 1.0)
    pluto(c, W / 2, 1000, 300, 1.0, rot=-1.2 + 2.4 * k)
    days = 6.39 * k
    d = int(days); h = int((days - d) * 24)
    text(c, "%d DAYS %d HOURS" % (d, h), W / 2, 1420, 50, WHITE, seg(t, T_SPINS, T_SPINS + 0.3), wt_="Black")
    if t >= T_CRAWL:
        text(c, "THE SUN CRAWLS ACROSS THE SKY", W / 2, 560, 40, GOLD, seg(t, T_CRAWL, T_CRAWL + 0.4), wt_="Black")
    cap(c, "ONE SLOW SPIN", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_far(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, S[2], S[2] + 0.4)
    glow_blob(c, 300, 1000, 260, GOLD, 0.3 * a1)
    c.drawCircle(300, 1000, 170, skia.Paint(AntiAlias=True, Color=col(GOLD, a1)))
    text(c, "SUN FROM EARTH", 300, 1260, 32, GOLD, a1, wt_="Black")
    if t >= T_POINT:
        a2 = seg(t, T_POINT, T_POINT + 0.4)
        tiny_sun(c, 800, 1000, a2)
        text(c, "SUN FROM PLUTO", 800, 1260, 32, WHITE, a2, wt_="Black")
    if t >= T_FAR:
        text(c, "~35× FARTHER AWAY", W / 2, 560, 50, WHITE, seg(t, T_FAR, T_FAR + 0.4), wt_="Black")
        text(c, "≈ 1/1000 OF EARTH'S SUNLIGHT", W / 2, 630, 36, DIM, seg(t, T_FAR + 0.2, T_FAR + 0.6), wt_="ExtraBold")
    cap(c, "A TINY SUN", t, S[2], S[3] - 0.08, 300, 70, WHITE)


def panel(c, x, y, w, h, top, bot, a):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - w / 2, y - h / 2, x + w / 2, y + h / 2), 26, 26)
    sh = skia.GradientShader.MakeLinear([(0, y - h / 2), (0, y + h / 2)], [col(top, a), col(bot, a)])
    c.drawPath(p, skia.Paint(AntiAlias=True, Shader=sh))
    return p


def sc_dusk(c, t):
    stage(c, t, ground=False)
    a1 = seg(t, S[3], S[3] + 0.3)
    p1 = panel(c, 290, 1000, 400, 500, (40, 60, 120), (230, 140, 90), a1)
    stroke(c, p1, WHITE, 3, a1, 0.3)
    text(c, "EARTH, JUST AFTER SUNSET", 290, 1300, 28, (230, 160, 110), a1, wt_="Black")
    a2 = seg(t, T_SUNSET - 0.2, T_SUNSET + 0.3)
    p2 = panel(c, 790, 1000, 400, 500, (40, 60, 120), (230, 140, 90), a2)
    stroke(c, p2, WHITE, 3, a2, 0.3)
    tiny_sun(c, 790, 860, a2)
    text(c, "PLUTO AT NOON", 790, 1300, 28, PL2, a2, wt_="Black")
    if t >= T_SUNSET:
        text(c, "SAME BRIGHTNESS", W / 2, 600, 54, GOLD, seg(t, T_SUNSET, T_SUNSET + 0.4), wt_="Black")
    cap(c, "NOON = DUSK", t, S[3], S[4] - 0.08, 300, 70, WHITE)


def person(c, x, y, s, a=1.0):
    c.drawCircle(x, y - s * 1.55, s * 0.32, skia.Paint(AntiAlias=True, Color=col(BG1, a)))
    bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.35, y - s * 1.15, x + s * 0.35, y - s * 0.2), s * 0.2, s * 0.2)
    fill(c, bp, BG1, a)
    stroke(c, line((x - s * 0.15, y - s * 0.25), (x - s * 0.2, y)), BG1, s * 0.16, a, 0.0)
    stroke(c, line((x + s * 0.15, y - s * 0.25), (x + s * 0.2, y)), BG1, s * 0.16, a, 0.0)


def sc_ptime(c, t):
    stage(c, t, ground=False)
    sky = skia.Path(); sky.addRect(skia.Rect.MakeLTRB(0, 500, W, 1300))
    sh = skia.GradientShader.MakeLinear([(0, 500), (0, 1300)], [col((30, 40, 100), 1.0), col((240, 140, 80), 1.0)])
    c.drawPath(sky, skia.Paint(AntiAlias=True, Shader=sh))
    gr = skia.Path(); gr.addRect(skia.Rect.MakeLTRB(0, 1300, W, 1420)); fill(c, gr, (20, 18, 30), 1.0)
    person(c, W / 2, 1300, 160, 1.0)
    if t >= T_PTIME:
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 260, 560, W / 2 + 260, 680), 30, 30)
        fill(c, bx, BG1, 0.85 * seg(t, T_PTIME, T_PTIME + 0.3))
        text(c, "NASA: \"PLUTO TIME\"", W / 2, 620, 46, GOLD, seg(t, T_PTIME, T_PTIME + 0.4), wt_="Black")
    if t >= T_STEP:
        text(c, "STEP OUTSIDE AT DUSK", W / 2, 1500, 40, WHITE, seg(t, T_STEP, T_STEP + 0.4), wt_="Black")
    cap(c, "SEE PLUTO'S NOON", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_cold(c, t):
    stage(c, t, ground=False)
    tiny_sun(c, W / 2, 680)
    ground(c)
    x, yb, ht = W / 2, 1180, 420
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - 34, yb - ht, x + 34, yb), 34, 34)
    fill(c, tube, BG1, 0.7); stroke(c, tube, WHITE, 4, 1.0, 0.4)
    k = 1 - 0.85 * seg(t, T_MINUS - 0.3, T_MINUS + 0.6)
    lv = skia.Path(); lv.addRoundRect(skia.Rect.MakeLTRB(x - 18, yb - ht * k, x + 18, yb), 18, 18); fill(c, lv, CYAN, 1.0)
    c.drawCircle(x, yb + 30, 52, skia.Paint(AntiAlias=True, Color=col(CYAN, 1.0)))
    if t >= T_MINUS:
        text(c, "−230 °C AT NOON", W / 2, 1460, 56, CYAN, seg(t, T_MINUS, T_MINUS + 0.4), wt_="Black")
    cap(c, "AND FREEZING", t, S[5], S[6] - 0.02, 300, 70, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_spin), (S[2] - 0.04, sc_far), (S[3] - 0.04, sc_dusk),
          (S[4] - 0.04, sc_ptime), (S[5] - 0.04, sc_cold)]


def cues():
    return sorted([(0.02, "open"), (T_SIX, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_FAR, "ding"),
                   (S[3] - 0.04, "cut"), (T_SUNSET, "ding"), (S[4] - 0.04, "cut"), (S[5] - 0.04, "cut"), (T_MINUS, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[3], "Am"), (S[3], S[5], "C"), (S[5], END + 1, "Dm")],
    riser=(T_SPINS, T_CRAWL + 0.4), hush=(T_POINT - 0.1, T_POINT + 0.4),
    sheet=[0.06, T_SIX + 1.0, T_CRAWL + 1.0, T_FAR + 0.8, T_SUNSET + 0.6, T_STEP + 0.6, T_MINUS + 0.8])
