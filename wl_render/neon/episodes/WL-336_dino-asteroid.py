# -*- coding: utf-8 -*-
"""WL-336 "What If You Could Watch the Dinosaurs' Asteroid Hit?" — Mar 26 2027, B slot. Neon kit episode.

Spine: hook (the dinosaur-killing impact released the energy of billions of atomic bombs, ~1e23 J) -> a ~10 km
rock (taller than Everest) hit Mexico's Yucatan 66 Myr ago -> at ~20 km/s it blasted the ~180 km Chicxulub
crater -> re-entering debris made the whole sky glow hot -> soot blocked the Sun for years, ~3/4 of species
vanished -> value: one rock, one morning, the age of dinosaurs over. Schulte et al., Science (2010).
"""
SPEC = {'id': 'WL-336', 'slug': 'dino-asteroid', 'title': "What If You Could Watch the Dinosaurs' Asteroid Hit?", 'lines': ['The asteroid that ended the dinosaurs hit with the force of billions of atomic bombs.', 'A rock about ten kilometres wide slammed into Mexico, sixty six million years ago.', 'At twenty kilometres a second, it blasted a crater a hundred and eighty kilometres wide.', 'Debris fell back across the whole planet, and the sky itself glowed hot.', 'Then soot blocked the Sun for years, and three quarters of all species vanished.', 'One rock, one morning, and the age of the dinosaurs was over.', 'Follow for a new what if, every day.'], 'gaps': [0.3, 0.32, 0.3, 0.3, 0.3, 0.32], 'speed': 1.0, 'sources': ['Schulte et al., Science 327, 1214 (2010): Chicxulub impact, ~66 Myr ago, ~10-15 km impactor, ~180 km crater', 'Impact energy ~1e23 J (~1e8 megatons TNT) = billions of Hiroshima-size (15 kt) bombs', "Re-entering ejecta heated the atmosphere; soot/sulfate 'impact winter'; ~75% of species went extinct"], 'next_tease': "WHY CAN'T YOU SEE THE GARBAGE PATCH?"}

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


T_BOMBS = CW("billions", S[0], S[0] + 3.0)
T_ROCK = CW("rock", S[1], S[1] + 0.3)
T_MEX = CW("mexico", S[1], S[1] + 2.2)
T_SEC = CW("second", S[2], S[2] + 1.0)
T_CRATER = CW("crater", S[2], S[2] + 2.0)
T_DEBRIS = CW("debris", S[3], S[3] + 0.2)
T_GLOW = CW("glowed", S[3], S[3] + 2.4)
T_SOOT = CW("soot", S[4], S[4] + 0.4)
T_SPEC = CW("species", S[4], S[4] + 3.0)
T_OVER = CW("over", S[5], S[5] + 2.6)

FIRE = (255, 120, 40); ROCKC = (170, 150, 140); EARTHC = (60, 120, 210); GREENL = (90, 190, 120)


def rock(c, x, y, r, a=1.0, rot=0.0):
    pts = []
    for i in range(11):
        an = i / 11 * 2 * math.pi + rot
        rr = r * (0.82 + 0.18 * math.sin(i * 2.7 + 1.3))
        pts.append((x + math.cos(an) * rr, y + math.sin(an) * rr))
    p = poly(*pts)
    fill(c, p, ROCKC, 0.45 * a); stroke(c, p, ROCKC, 4, a, 0.4)
    for (dx, dy, cr) in ((-0.3, -0.2, 0.18), (0.25, 0.2, 0.13)):
        stroke(c, circle(x + dx * r, y + dy * r, cr * r), (120, 105, 100), 2.5, a, 0.0)


def fireball(c, x, y, r, dx, dy, a=1.0):
    for i in range(10):
        k = i / 10
        glow_blob(c, x - dx * k * 5, y - dy * k * 5, r * (1.4 - k), FIRE, 0.30 * a * (1 - k))
    rock(c, x, y, r, a)


def globe(c, cx, cy, r, a=1.0, dark=0.0, glow=0.0, land=1.0):
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=col(EARTHC, a)))
    c.save(); pth = skia.Path(); pth.addCircle(cx, cy, r); c.clipPath(pth, doAntiAlias=True)
    for (dx, dy, rr) in ((-0.45, -0.15, 0.32), (-0.15, 0.35, 0.22), (0.4, -0.3, 0.28), (0.45, 0.3, 0.2)):
        c.drawCircle(cx + dx * r, cy + dy * r, rr * r * land, skia.Paint(AntiAlias=True, Color=col(GREENL, a)))
    if glow > 0: c.drawRect(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), skia.Paint(Color=col(FIRE, 0.45 * glow * a)))
    if dark > 0: c.drawRect(skia.Rect.MakeLTRB(cx - r, cy - r, cx + r, cy + r), skia.Paint(Color=col((30, 30, 38), 0.85 * dark * a)))
    c.restore()
    stroke(c, circle(cx, cy, r), (140, 190, 255) if glow < 0.3 else FIRE, 4, a, 0.5 + glow)


def sauropod(c, x, y, s, a=1.0, color=GREENL):
    """long-neck dinosaur silhouette facing right"""
    p = skia.Path()
    p.moveTo(x - 260 * s, y - 40 * s)                                     # tail tip
    p.quadTo(x - 150 * s, y - 120 * s, x - 60 * s, y - 130 * s)           # tail to back
    p.quadTo(x + 40 * s, y - 150 * s, x + 90 * s, y - 120 * s)            # back
    p.quadTo(x + 150 * s, y - 230 * s, x + 190 * s, y - 330 * s)          # neck up
    p.quadTo(x + 220 * s, y - 360 * s, x + 255 * s, y - 345 * s)          # head top
    p.lineTo(x + 262 * s, y - 330 * s)
    p.quadTo(x + 230 * s, y - 325 * s, x + 210 * s, y - 310 * s)          # jaw
    p.quadTo(x + 160 * s, y - 200 * s, x + 110 * s, y - 70 * s)           # neck front
    p.lineTo(x + 110 * s, y); p.lineTo(x + 75 * s, y); p.lineTo(x + 70 * s, y - 50 * s)   # front leg
    p.lineTo(x - 40 * s, y - 50 * s); p.lineTo(x - 45 * s, y); p.lineTo(x - 80 * s, y)  # back leg
    p.lineTo(x - 90 * s, y - 70 * s)
    p.quadTo(x - 170 * s, y - 70 * s, x - 260 * s, y - 40 * s)
    p.close()
    fill(c, p, color, 0.25 * a); stroke(c, p, color, 4, a, 0.6)


def sc_hook(c, t):
    stage(c, t, ground=False)
    k = seg(t, 0.0, T_BOMBS + 0.6)
    globe(c, W / 2, 2000, 900, 1.0, 0.0, seg(t, T_BOMBS + 0.4, T_BOMBS + 0.9), 0.35)
    x = lerp(980, 560, k); y = lerp(560, 1000, k)
    if k < 1: fireball(c, x, y, 70, -60, 63)
    else:
        glow_blob(c, 560, 1010, 300, (255, 230, 160), 0.6 * (1 - seg(t, T_BOMBS + 0.6, T_BOMBS + 1.6)))
    if t >= T_BOMBS:
        text(c, "BILLIONS OF ATOMIC BOMBS", W / 2, 1280 - 600, 52, FIRE, seg(t, T_BOMBS, T_BOMBS + 0.4), wt_="Black")
        text(c, "~10\u00b2\u00b3 JOULES", W / 2, 750, 40, WHITE, seg(t, T_BOMBS + 0.2, T_BOMBS + 0.6), wt_="Black")
    cap(c, "THE DINOSAUR KILLER", t, 0.0, S[1] - 0.08, 300, 66, FIRE)


def sc_size(c, t):
    stage(c, t, ground=False)
    gy = 1300
    stroke(c, line((-40, gy), (W + 40, gy)), DIM, 4, 0.8, 0.5)
    # Everest (8.8 km) vs the impactor (~10 km), same scale: 1 km = 60 px
    EV = [(80, gy), (205, gy - 317), (263, gy - 275), (320, gy - 440), (403, gy - 250), (480, gy)]
    ev = poly(*EV, close=False)
    fill(c, poly(*EV), (200, 210, 230), 0.15)
    stroke(c, ev, (200, 210, 230), 5, 1.0, 0.4)
    text(c, "EVEREST 8.8 km", 280, gy + 60, 32, WHITE, 1.0, wt_="ExtraBold")
    g = seg(t, T_ROCK, T_ROCK + 0.4)
    rock(c, 790, gy - 250, 250 * eout(g), 1.0)
    text(c, "THE ROCK ~10 km", 790, gy + 60, 32, FIRE, g, wt_="Black")
    if t >= T_MEX:
        text(c, "HIT MEXICO, 66 MILLION YEARS AGO", W / 2, 1480, 42, WHITE, seg(t, T_MEX, T_MEX + 0.4), wt_="Black")
    cap(c, "BIGGER THAN EVEREST", t, S[1], S[2] - 0.08, 300, 66, WHITE)


def sc_crater(c, t):
    stage(c, t, ground=False)
    gy = 1100
    k = eout(seg(t, S[2] + 0.2, T_CRATER + 0.4))
    p = skia.Path(); p.moveTo(-40, gy); p.lineTo(W / 2 - 440 * k, gy)
    p.quadTo(W / 2, gy + 260 * k, W / 2 + 440 * k, gy); p.lineTo(W + 40, gy)
    stroke(c, p, (200, 170, 140), 6, 1.0, 0.5)
    glow_blob(c, W / 2, gy, 500 * k + 10, FIRE, 0.45 * (1 - seg(t, T_CRATER, T_CRATER + 2.0)))
    sparks(c, W / 2, gy, t, S[2] + 0.3, 18, FIRE, 420, 3, 0.9)
    text(c, "~20 km/s", W / 2, 640, 70, FIRE, seg(t, T_SEC - 0.4, T_SEC), wt_="Black")
    if t >= T_CRATER:
        dim_arrow(c, W / 2 - 440, W / 2 + 440, gy + 330, "CRATER ~180 km WIDE", GOLD, seg(t, T_CRATER, T_CRATER + 0.5), px=46)
    cap(c, "A 180 km CRATER", t, S[2], S[3] - 0.08, 300, 66, WHITE)


def sc_glow(c, t):
    stage(c, t, ground=False)
    g = seg(t, T_GLOW - 0.4, T_GLOW + 0.4)
    globe(c, W / 2, 1000, 300, 1.0, 0.0, g)
    k = seg(t, S[3], T_GLOW + 0.6)
    n = int(6 + 30 * k)
    rs = np.random.RandomState(5)
    for i in range(36):
        an = rs.uniform(0, 2 * math.pi); ph = rs.uniform(0, 1)
        if i >= n: continue
        f = (t * 0.9 + ph) % 1.0
        r0 = 470 - 140 * f
        stroke(c, line((W / 2 + math.cos(an) * r0, 1000 + math.sin(an) * r0), (W / 2 + math.cos(an) * (r0 + 50), 1000 + math.sin(an) * (r0 + 50))), FIRE, 4, 0.9 * (1 - f * 0.5), 0.9)
    stroke(c, circle(W / 2, 1000, 330), FIRE, 10, g, 1.2, core=False)
    if t >= T_GLOW:
        text(c, "THE WHOLE SKY GLOWS HOT", W / 2, 1540, 50, FIRE, seg(t, T_GLOW, T_GLOW + 0.4), wt_="Black")
    cap(c, "DEBRIS RAINS EVERYWHERE", t, S[3], S[4] - 0.08, 300, 62, WHITE)


def sc_soot(c, t):
    stage(c, t, ground=False)
    d = seg(t, T_SOOT - 0.2, T_SOOT + 0.8)
    globe(c, W / 2, 900, 260, 1.0, d)
    if t >= T_SOOT:
        text(c, "SUN BLOCKED FOR YEARS", W / 2, 600, 50, WHITE, seg(t, T_SOOT, T_SOOT + 0.4), wt_="Black")
    x0, x1, y = 140, 940, 1330
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, y - 40, x1, y + 40)); stroke(c, p, DIM, 3, 1.0, 0.2)
    kk = eout(seg(t, T_SPEC - 0.3, T_SPEC + 0.6))
    c.drawRect(skia.Rect.MakeLTRB(x0 + 4, y - 36, x0 + 4 + (x1 - x0 - 8) * 0.75 * kk, y + 36), skia.Paint(Color=col(RED, 0.85)))
    if t >= T_SPEC:
        text(c, "~3/4 OF ALL SPECIES GONE", W / 2, 1450, 48, RED, seg(t, T_SPEC, T_SPEC + 0.4), wt_="Black")
    cap(c, "IMPACT WINTER", t, S[4], S[5] - 0.08, 300, 66, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    stroke(c, line((-40, 1250), (W + 40, 1250)), DIM, 4, 0.8, 0.5)
    fade = 1 - 0.75 * seg(t, T_OVER - 0.2, T_OVER + 0.6)
    sauropod(c, 470, 1250, 1.35, fade)
    fireball(c, 900, 640, 30, -40, 40, seg(t, S[5], S[5] + 0.3))
    if t >= T_OVER:
        text(c, "THE AGE OF DINOSAURS: OVER", W / 2, 1420, 48, WHITE, seg(t, T_OVER, T_OVER + 0.4), wt_="Black")
    cap(c, "ONE ROCK, ONE MORNING", t, S[5], S[6] - 0.02, 300, 64, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_size), (S[2] - 0.04, sc_crater), (S[3] - 0.04, sc_glow),
          (S[4] - 0.04, sc_soot), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BOMBS + 0.6, "drop"), (S[1] - 0.04, "cut"), (T_ROCK, "pick"), (S[2] - 0.04, "cut"),
         (S[2] + 0.3, "drop"), (T_CRATER, "ding"), (S[3] - 0.04, "cut"), (S[4] - 0.04, "cut"), (T_SPEC, "no"),
         (S[5] - 0.04, "cut"), (T_OVER, "land")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[2], "Am"), (S[2], S[3], "F"), (S[3], S[4], "C"), (S[4], S[5], "Dm"), (S[5], END + 1, "Am")],
    riser=(S[0] + 0.3, T_BOMBS + 0.5), hush=(T_SPEC - 0.05, T_SPEC + 0.4),
    sheet=[0.05, T_BOMBS + 0.7, T_MEX + 0.6, T_SEC + 0.3, T_CRATER + 0.7, T_GLOW + 0.6, T_SOOT + 0.6, T_SPEC + 0.6, T_OVER + 0.6])
