# -*- coding: utf-8 -*-
"""WL-327 "Why Do Jupiter and Saturn Have Auroras Too?" — Mar 22 2027, A slot. Neon kit episode.

Jupiter's auroral ovals are larger than Earth (Hubble UV; Juno). Jupiter's field ~4 G at the cloud tops vs ~0.3-0.6 G on Earth (>10x); Io's volcanoes supply sulfur and oxygen ions to the magnetosphere. Jovian auroras emit hundreds of times more power than Earth's, mostly in UV/X-ray. Saturn has polar auroras too (Hubble, Cassini).
"""
SPEC = {
    "id": 'WL-327', "slug": 'giant-auroras',
    "title": 'Why Do Jupiter and Saturn Have Auroras Too?',
    "lines": [
        "The northern lights aren't just ours. Jupiter's are bigger than the whole Earth.",
        "Auroras glow when charged particles rain down along a planet's magnetic field.",
        "Jupiter's field is the strongest of any planet, over ten times stronger than ours at its cloud tops.",
        'And its moon Io, the most volcanic place we know, feeds it sulfur and oxygen.',
        "So its auroras blaze with hundreds of times more power than Earth's, mostly in ultraviolet.",
        "Saturn's poles glow too. Air plus a magnetic field can light up any planet.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "Jupiter's auroral ovals exceed Earth's diameter (NASA Hubble UV, Juno)",
        'Jupiter surface field ~4 G vs Earth ~0.3-0.6 G',
        "Io's volcanism supplies sulfur/oxygen ions (Io plasma torus)",
        "Jovian auroral power hundreds of times Earth's, mostly UV/X-ray; Saturn auroras imaged by Hubble/Cassini",
    ],
    "next_tease": 'WHAT IF YOU LIVED ON PLUTO FOR A DAY?',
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


T_BIGGER = CW("bigger", S[0], S[0] + 3.0)
T_RAIN = CW("rain", S[1], S[1] + 2.0)
T_STRONG = CW("strongest", S[2], S[2] + 1.6)
T_TEN = CW("stronger", S[2], S[2] + 3.6)
T_VOLC = CW("volcanic", S[3], S[3] + 1.6)
T_SULF = CW("sulfur", S[3], S[3] + 3.2)
T_POWER = CW("power", S[4], S[4] + 2.4)
T_UV = CW("ultraviolet", S[4], S[4] + 3.8)
T_SAT = CW("saturn", S[5], S[5] + 0.5)
T_AIR = CW("air", S[5], S[5] + 2.0)

JB = [(225, 200, 170), (190, 140, 100), (235, 220, 195), (170, 120, 90), (230, 205, 175), (200, 160, 120)]
AUR = (190, 110, 255); AURG = (90, 255, 160); SATC = (230, 210, 160)


def jupiter(c, cx, cy, r, a=1.0):
    c.save(); cp = skia.Path(); cp.addCircle(cx, cy, r); c.clipPath(cp, doAntiAlias=True)
    n = 12
    for i in range(n):
        y0 = cy - r + 2 * r * i / n
        bp = skia.Path(); bp.addRect(skia.Rect.MakeLTRB(cx - r, y0, cx + r, y0 + 2 * r / n + 1))
        fill(c, bp, JB[i % len(JB)], a)
    spot = skia.Path(); spot.addOval(skia.Rect.MakeLTRB(cx + r * 0.1, cy + r * 0.28, cx + r * 0.45, cy + r * 0.46))
    fill(c, spot, (200, 90, 60), a)
    sh = skia.GradientShader.MakeRadial((cx - r * 0.3, cy - r * 0.3), r * 1.5, [col(WHITE, 0.0), col(BG1, 0.0), col(BG1, 0.55 * a)], [0.0, 0.55, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    c.restore()


def aurora_oval(c, cx, cy, rx, ry, colr, a, t):
    if a <= 0: return
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(cx - rx, cy - ry, cx + rx, cy + ry))
    glow_blob(c, cx, cy, rx * 1.2, colr, 0.35 * a)
    stroke(c, p, colr, 10 + 3 * math.sin(t * 7), a, 1.0)


def earth_small(c, x, y, r, a=1.0):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((50, 110, 200), a)))
    blob = skia.Path(); blob.addOval(skia.Rect.MakeLTRB(x - r * 0.5, y - r * 0.4, x + r * 0.1, y + r * 0.3)); fill(c, blob, (90, 170, 110), a)
    stroke(c, circle(x, y, r), (140, 190, 255), 2, a, 0.3)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1050, 380
    jupiter(c, cx, cy, r)
    aurora_oval(c, cx, cy - r * 0.86, 190, 46, AUR, seg(t, 0.0, 0.6), t)
    if t >= T_BIGGER:
        a2 = seg(t, T_BIGGER, T_BIGGER + 0.4)
        ex, ey = cx + 330, cy - r * 0.86 - 200
        earth_small(c, ex, ey, 80, a2)
        stroke(c, line((ex - 70, ey + 60), (cx + 150, cy - r * 0.86 - 30)), WHITE, 3, a2, 0.3)
        text(c, "EARTH", ex - 20, ey - 120, 30, WHITE, a2, wt_="Black")
        text(c, "JUPITER'S AURORA > ALL OF EARTH", W / 2, 1530, 40, AUR, a2, wt_="Black")
    cap(c, "NORTHERN LIGHTS ON JUPITER", t, 0.0, S[1] - 0.08, 300, 56, WHITE)


def field_lines(c, cx, cy, r, a, t, flow=0.0):
    for k in (1.6, 2.1, 2.7):
        for sd in (-1, 1):
            p = skia.Path()
            for i in range(41):
                th = -1.25 + 2.5 * i / 40
                rr = max(r, r * k * math.cos(th) ** 2)
                q = (cx + sd * rr * math.cos(th), cy + rr * math.sin(th))
                p.moveTo(*q) if i == 0 else p.lineTo(*q)
            stroke(c, p, CYAN, 3, 0.45 * a, 0.4)
            if flow > 0:
                for j in range(3):
                    u = ((t * 0.5 + j / 3 + k) % 1.0)
                    th = -1.25 * (1 - u)
                    rr = max(r, r * k * math.cos(th) ** 2)
                    c.drawCircle(cx + sd * rr * math.cos(th), cy + rr * math.sin(th), 7, skia.Paint(AntiAlias=True, Color=col(GOLD, flow)))


def sc_rain(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1050, 230
    field_lines(c, cx, cy, r, 1.0, t, flow=seg(t, T_RAIN - 0.3, T_RAIN + 0.3))
    jupiter(c, cx, cy, r)
    aurora_oval(c, cx, cy - r * 0.88, 110, 28, AUR, seg(t, T_RAIN, T_RAIN + 0.8), t)
    if t >= T_RAIN:
        text(c, "CHARGED PARTICLES FOLLOW THE FIELD", W / 2, 520, 36, GOLD, seg(t, T_RAIN, T_RAIN + 0.4), wt_="Black")
        text(c, "...AND HIT THE AIR AT THE POLES", W / 2, 1460, 36, AUR, seg(t, T_RAIN + 0.3, T_RAIN + 0.7), wt_="Black")
    cap(c, "HOW AURORAS GLOW", t, S[1], S[2] - 0.08, 300, 64, WHITE)


def sc_field(c, t):
    stage(c, t, ground=False)
    k = eout(seg(t, T_STRONG - 0.2, T_TEN + 0.4))
    x0 = 170
    for i, (lab, v, colr) in enumerate((("EARTH ~0.5 G", 0.5, (90, 170, 255)), ("JUPITER ~4+ G", 4.3, AUR))):
        y = 900 + i * 220
        w = 720 * v / 4.3 * (k if i else 1.0)
        bp = skia.Path(); bp.addRoundRect(skia.Rect.MakeLTRB(x0, y, x0 + max(w, 10), y + 90), 18, 18)
        fill(c, bp, colr, 0.85); text(c, lab, x0 + 150, y - 34, 34, colr, 1.0, wt_="Black")
    if t >= T_TEN:
        text(c, "10× STRONGER AT THE CLOUD TOPS", W / 2, 1420, 38, WHITE, seg(t, T_TEN, T_TEN + 0.4), wt_="Black")
    text(c, "MAGNETIC FIELD AT THE SURFACE", W / 2, 600, 38, CYAN, seg(t, S[2], S[2] + 0.4), wt_="Black")
    cap(c, "THE STRONGEST FIELD", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def io(c, x, y, r, a, t):
    c.drawCircle(x, y, r, skia.Paint(AntiAlias=True, Color=col((235, 200, 70), a)))
    for u, v, s_ in ((-0.3, -0.2, 0.18), (0.25, 0.3, 0.15), (0.3, -0.35, 0.1)):
        c.drawCircle(x + u * r, y + v * r, s_ * r, skia.Paint(AntiAlias=True, Color=col((150, 70, 30), a)))
    pl = skia.Path(); px, py = x + r * 0.15, y - r * 0.98
    pl.moveTo(px - 10, py); pl.cubicTo(px - 50, py - 80, px + 50, py - 120, px + 10, py - 150 - 10 * math.sin(t * 4))
    stroke(c, pl, (255, 230, 120), 8, 0.8 * a, 0.8)


def sc_io(c, t):
    stage(c, t, ground=False)
    cx, cy, r = 360, 1080, 220
    torus = skia.Path(); torus.addOval(skia.Rect.MakeLTRB(cx - 560, cy - 120, cx + 560, cy + 120))
    stroke(c, torus, (255, 220, 90), 14, 0.5 * seg(t, T_SULF - 0.3, T_SULF + 0.4), 0.9, dash=[24, 14], phase=-t * 60)
    jupiter(c, cx, cy, r)
    aurora_oval(c, cx, cy - r * 0.88, 100, 26, AUR, 1.0, t)
    io(c, 860, 900, 90, seg(t, S[3], S[3] + 0.4), t)
    if t >= T_VOLC:
        text(c, "IO: THE MOST VOLCANIC WORLD", W / 2, 560, 42, (255, 220, 90), seg(t, T_VOLC, T_VOLC + 0.4), wt_="Black")
    if t >= T_SULF:
        text(c, "FEEDS SULFUR + OXYGEN IONS", W / 2, 1420, 38, WHITE, seg(t, T_SULF, T_SULF + 0.4), wt_="Black")
    cap(c, "A VOLCANIC MOON HELPS", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_power(c, t):
    stage(c, t, ground=False)
    cx, cy, r = W / 2, 1100, 360
    jupiter(c, cx, cy, r)
    k = seg(t, T_POWER - 0.2, T_UV + 0.4)
    aurora_oval(c, cx, cy - r * 0.86, 180 + 30 * k, 44 + 8 * k, (150 + int(60 * k), 110, 255), 1.0, t)
    if t >= T_POWER:
        text(c, "HUNDREDS × EARTH'S AURORA POWER", W / 2, 540, 40, AUR, seg(t, T_POWER, T_POWER + 0.4), wt_="Black")
    if t >= T_UV:
        text(c, "MOSTLY ULTRAVIOLET (HUBBLE, JUNO)", W / 2, 600, 32, WHITE, seg(t, T_UV, T_UV + 0.4), wt_="ExtraBold")
    cap(c, "A BLAZE OF POWER", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def saturn(c, cx, cy, r, a, t):
    ring = skia.Path(); ring.addOval(skia.Rect.MakeLTRB(cx - r * 2.1, cy - r * 0.45, cx + r * 2.1, cy + r * 0.45))
    stroke(c, ring, SATC, r * 0.18, 0.7 * a, 0.3, core=False)
    sh = skia.GradientShader.MakeRadial((cx - r * 0.3, cy - r * 0.3), r * 1.4, [col((250, 235, 195), a), col(SATC, a), col((120, 100, 70), a)], [0.0, 0.55, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    c.save(); cl = skia.Path(); cl.addRect(skia.Rect.MakeLTRB(cx - r * 2.3, cy, cx + r * 2.3, cy + r)); c.clipPath(cl, doAntiAlias=True)
    stroke(c, ring, SATC, r * 0.18, 0.85 * a, 0.3, core=False)
    c.restore()


def sc_saturn(c, t):
    stage(c, t, ground=False)
    saturn(c, 620, 1050, 220, seg(t, T_SAT - 0.2, T_SAT + 0.3), t)
    aurora_oval(c, 620, 1050 - 0.9 * 220, 90, 22, AUR, seg(t, T_SAT, T_SAT + 0.5), t)
    earth_small(c, 200, 760, 70, seg(t, T_AIR - 0.2, T_AIR + 0.3))
    aurora_oval(c, 200, 760 - 0.9 * 70, 34, 9, AURG, seg(t, T_AIR, T_AIR + 0.4), t)
    if t >= T_AIR:
        text(c, "AIR + MAGNETIC FIELD = AURORA", W / 2, 1460, 40, WHITE, seg(t, T_AIR, T_AIR + 0.4), wt_="Black")
    cap(c, "SATURN GLOWS TOO", t, S[5], S[6] - 0.02, 300, 66, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_rain), (S[2] - 0.04, sc_field), (S[3] - 0.04, sc_io),
          (S[4] - 0.04, sc_power), (S[5] - 0.04, sc_saturn)]


def cues():
    return sorted([(0.02, "open"), (T_BIGGER, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_TEN, "ding"),
                   (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_POWER, "ding"), (S[5] - 0.04, "cut"), (T_AIR, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[3], "C"), (S[3], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_POWER - 0.4, T_UV + 0.2), hush=(T_VOLC - 0.1, T_VOLC + 0.4),
    sheet=[0.06, T_BIGGER + 0.8, T_RAIN + 1.0, T_TEN + 0.6, T_SULF + 0.8, T_UV + 0.6, T_AIR + 0.8])
