# -*- coding: utf-8 -*-
"""WL-321 "Why Do Satellites Dodge a Hole in Earth's Shield?" — Mar 19 2027, A slot. Neon kit episode.

South Atlantic Anomaly: Earth's field is weakest over the S. Atlantic/S. America (~22,000 nT vs ~60,000 nT near the poles) because the dipole is tilted and offset; the inner Van Allen belt dips to ~200 km altitude there. Satellites suffer single-event upsets; Hubble suspends observations in SAA passes. ESA Swarm: the SAA is drifting west and splitting into two lobes.
"""
SPEC = {
    "id": 'WL-321', "slug": 'south-atlantic',
    "title": "Why Do Satellites Dodge a Hole in Earth's Shield?",
    "lines": [
        "Over the South Atlantic there's a weak spot in Earth's magnetic shield, and it fries satellites.",
        'Normally our magnetic field holds the radiation belts far out in space.',
        'But here the field is weaker, so the inner belt dips to just a few hundred kilometres up.',
        'Satellites flying through get hit by charged particles that flip bits and crash computers.',
        'The Hubble telescope even pauses its observations every time it passes over.',
        "It's called the South Atlantic Anomaly, and it's slowly growing and splitting in two.",
        'Follow for a new what if, every day.',
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 0.98,
    "sources": [
        "South Atlantic Anomaly: weakest region of Earth's field (~22,000 nT vs ~60,000 nT at high latitudes)",
        'Inner Van Allen belt dips to ~200 km altitude over the SAA',
        'Spacecraft single-event upsets; Hubble does not observe during SAA passages (STScI/NASA)',
        'ESA Swarm (2020): the SAA is drifting west and splitting into two lobes',
    ],
    "next_tease": 'WHAT IF YOU LIVED ON A PLANET WITH TWO SUNS?',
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


T_WEAK = CW("weak", S[0], S[0] + 2.2)
T_FRIES = CW("fries", S[0], S[0] + 4.4)
T_BELTS = CW("radiation", S[1], S[1] + 2.0)
T_DIPS = CW("dips", S[2], S[2] + 3.0)
T_HUND = CW("hundred", S[2], S[2] + 4.0)
T_HIT = CW("charged", S[3], S[3] + 1.8)
T_CRASH = CW("crash", S[3], S[3] + 3.4)
T_HUBBLE = CW("hubble", S[4], S[4] + 0.6)
T_PAUSE = CW("pauses", S[4], S[4] + 1.8)
T_ANOM = CW("anomaly", S[5], S[5] + 1.6)
T_SPLIT = CW("splitting", S[5], S[5] + 3.6)

OCEAN = (40, 90, 170); LAND = (90, 170, 110); BELT = (255, 110, 180)
SAM = [(-77, 8), (-72, 12), (-62, 10), (-52, 5), (-50, 0), (-44, -2), (-35, -6), (-35, -9), (-39, -15), (-41, -22), (-48, -26),
       (-53, -34), (-58, -38), (-63, -41), (-65, -45), (-68, -50), (-69, -55), (-72, -52), (-74, -45), (-73, -37), (-71, -30),
       (-70, -18), (-76, -14), (-81, -5), (-80, 0), (-78, 3)]
AFR = [(-17, 14), (-16, 22), (-10, 29), (0, 35), (10, 36), (20, 32), (32, 31), (35, 25), (43, 12), (51, 11), (40, -5), (40, -15),
       (32, -29), (25, -34), (18, -34), (15, -27), (12, -18), (13, -12), (12, -6), (9, -1), (10, 4), (4, 6), (-5, 5), (-12, 8)]
LON0, LAT0 = math.radians(-35), math.radians(-12)


def proj(lon, lat, cx, cy, r):
    lo, la = math.radians(lon), math.radians(lat)
    x = math.cos(la) * math.sin(lo - LON0)
    y = math.cos(LAT0) * math.sin(la) - math.sin(LAT0) * math.cos(la) * math.cos(lo - LON0)
    return cx + r * x, cy - r * y


def earth(c, cx, cy, r, a=1.0, saa=0.0, split=0.0):
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Color=col(OCEAN, a)))
    c.save(); cp = skia.Path(); cp.addCircle(cx, cy, r); c.clipPath(cp, doAntiAlias=True)
    for pts in (SAM, AFR):
        fill(c, poly(*[proj(lo, la, cx, cy, r) for lo, la in pts]), LAND, 0.95 * a)
    if saa > 0:
        for k, (lo, la) in enumerate([(-45 - 22 * split, -25), (-30 + 24 * split, -28)]):
            x, y = proj(lo, la, cx, cy, r)
            glow_blob(c, x, y, r * (0.55 - 0.15 * split), RED, 0.45 * saa)
    c.restore()
    sh = skia.GradientShader.MakeRadial((cx - r * 0.4, cy - r * 0.4), r * 1.6, [col(WHITE, 0.18 * a), col(BG1, 0.0), col(BG1, 0.45 * a)], [0.0, 0.5, 1.0])
    c.drawCircle(cx, cy, r, skia.Paint(AntiAlias=True, Shader=sh))
    stroke(c, circle(cx, cy, r), (140, 190, 255), 3, a, 0.4)


def shield(c, cx, cy, R, a, dent=0.0):
    p = skia.Path()
    for i in range(121):
        th = 2 * math.pi * i / 120
        d = dent * 0.32 * math.exp(-((th - 2.2) ** 2) / 0.12)
        rr = R * (1 - d)
        q = (cx + rr * math.cos(th), cy + rr * math.sin(th))
        p.moveTo(*q) if i == 0 else p.lineTo(*q)
    p.close()
    stroke(c, p, CYAN, 6, a, 0.9, dash=[22, 12])


def satellite(c, x, y, s, a=1.0, hit=0.0, t=0.0):
    body = skia.Path(); body.addRoundRect(skia.Rect.MakeLTRB(x - s * 0.35, y - s * 0.3, x + s * 0.35, y + s * 0.3), 6, 6)
    fill(c, body, (210, 210, 225), a)
    for sd in (-1, 1):
        pn = skia.Path(); pn.addRect(skia.Rect.MakeLTRB(x + sd * s * 0.45, y - s * 0.22, x + sd * s * 1.25, y + s * 0.22) if sd > 0 else skia.Rect.MakeLTRB(x - s * 1.25, y - s * 0.22, x - s * 0.45, y + s * 0.22))
        fill(c, pn, (60, 110, 200), a); stroke(c, pn, CYAN, 2, a, 0.3)
        stroke(c, line((x + sd * s * 0.35, y), (x + sd * s * 0.45, y)), WHITE, 3, a, 0.0)
    if hit > 0:
        sparks(c, x, y, t, t - (t % 0.5), n=10, color=RED, spread=s * 1.6, seed=int(t * 2))


def hubble(c, x, y, s, a=1.0):
    tube = skia.Path(); tube.addRoundRect(skia.Rect.MakeLTRB(x - s * 1.2, y - s * 0.32, x + s * 0.9, y + s * 0.32), 12, 12)
    fill(c, tube, (200, 200, 210), a); stroke(c, tube, WHITE, 3, a, 0.3)
    ap = skia.Path(); ap.addRect(skia.Rect.MakeLTRB(x + s * 0.9, y - s * 0.36, x + s * 1.15, y + s * 0.36))
    fill(c, ap, (150, 150, 165), a)
    for sd in (-1, 1):
        pn = skia.Path(); pn.addRect(skia.Rect.MakeLTRB(x - s * 0.5, y + sd * s * 0.45, x + s * 0.2, y + sd * s * 1.35) if sd > 0 else skia.Rect.MakeLTRB(x - s * 0.5, y - s * 1.35, x + s * 0.2, y - s * 0.45))
        fill(c, pn, (60, 110, 200), a); stroke(c, pn, CYAN, 2, a, 0.3)
    for k in range(4):
        stroke(c, line((x - s * 1.1 + k * s * 0.45, y - s * 0.32), (x - s * 1.1 + k * s * 0.45, y + s * 0.32)), (150, 150, 165), 2, a, 0.0)


def sc_hook(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    shield(c, cx, cy, 420, 1.0, dent=seg(t, T_WEAK - 0.3, T_WEAK + 0.4))
    earth(c, cx, cy, 280, 1.0, saa=seg(t, T_WEAK - 0.2, T_WEAK + 0.4))
    th = 2.2 + 0.6 * math.sin(t * 0.8)
    sx, sy = cx + 340 * math.cos(2.2), cy + 340 * math.sin(2.2)
    satellite(c, sx, sy, 40, 1.0, hit=float(t >= T_FRIES), t=t)
    if t >= T_FRIES:
        text(c, "SATELLITES GET FRIED HERE", W / 2, 520, 42, RED, seg(t, T_FRIES, T_FRIES + 0.4), wt_="Black")
    cap(c, "A HOLE IN EARTH'S SHIELD", t, 0.0, S[1] - 0.08, 300, 58, WHITE)


def belts(c, cx, cy, r, a, dip=0.0):
    for sd in (-1, 1):
        for k, (d0, wd) in enumerate([(1.55, 0.25), (2.6, 0.45)]):
            p = skia.Path()
            for i in range(61):
                th = -1.0 + 2.0 * i / 60
                rr = r * d0 * math.cos(th) ** 2
                if k == 0 and sd < 0:
                    rr -= dip * r * 0.9 * math.exp(-((th - 0.45) ** 2) / 0.05)
                q = (cx + sd * rr * math.cos(th), cy + rr * math.sin(th))
                p.moveTo(*q) if i == 0 else p.lineTo(*q)
            stroke(c, p, BELT if k == 0 else (255, 170, 210), r * wd * 0.35, 0.45 * a, 0.6, core=False)


def sc_belts(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    belts(c, cx, cy, 200, seg(t, T_BELTS - 0.3, T_BELTS + 0.4))
    earth(c, cx, cy, 200, 1.0)
    if t >= T_BELTS:
        text(c, "VAN ALLEN RADIATION BELTS", W / 2, 520, 42, BELT, seg(t, T_BELTS, T_BELTS + 0.4), wt_="Black")
        text(c, "HELD FAR OUT BY THE FIELD", W / 2, 1480, 34, WHITE, seg(t, T_BELTS + 0.2, T_BELTS + 0.6), wt_="Black")
    cap(c, "THE FIELD HOLDS RADIATION", t, S[1], S[2] - 0.08, 300, 56, WHITE)


def sc_dip(c, t):
    stage(c, t, ground=False)
    cx, cy = W / 2, 1000
    belts(c, cx, cy, 200, 1.0, dip=seg(t, T_DIPS - 0.2, T_DIPS + 0.8))
    earth(c, cx, cy, 200, 1.0, saa=seg(t, T_DIPS, T_DIPS + 0.5))
    if t >= T_HUND:
        text(c, "INNER BELT DIPS TO ~200 km UP", W / 2, 520, 40, BELT, seg(t, T_HUND, T_HUND + 0.4), wt_="Black")
    cap(c, "HERE THE BELT SAGS LOW", t, S[2], S[3] - 0.08, 300, 58, WHITE)


def sc_hit(c, t):
    stage(c, t, ground=False)
    satellite(c, W / 2, 980, 120, 1.0, hit=float(t >= T_HIT), t=t)
    rnd = random.Random(int(t * 6))
    if t >= T_HIT:
        for i in range(14):
            x0 = rnd.uniform(0, W); y0 = rnd.uniform(650, 1350)
            stroke(c, line((x0, y0), (x0 + 50, y0 + 20)), BELT, 4, 0.7, 0.6)
    if t >= T_CRASH:
        text(c, "0 → 1  BIT FLIPS", W / 2, 1260, 48, RED, seg(t, T_CRASH - 0.4, T_CRASH), wt_="Black")
        text(c, "COMPUTERS CRASH", W / 2, 1330, 40, WHITE, seg(t, T_CRASH, T_CRASH + 0.4), wt_="Black")
    cap(c, "CHARGED PARTICLES HIT", t, S[3], S[4] - 0.08, 300, 60, WHITE)


def sc_hubble(c, t):
    stage(c, t, ground=False)
    hubble(c, W / 2, 1000, 170, 1.0)
    text(c, "HUBBLE SPACE TELESCOPE", W / 2, 1330, 36, WHITE, seg(t, T_HUBBLE, T_HUBBLE + 0.4), wt_="Black")
    if t >= T_PAUSE:
        bx = skia.Path(); bx.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 230, 560, W / 2 + 230, 660), 24, 24)
        fill(c, bx, RED, 0.85 * seg(t, T_PAUSE, T_PAUSE + 0.3))
        text(c, "❚❚  OBSERVING PAUSED", W / 2, 610, 40, WHITE, seg(t, T_PAUSE, T_PAUSE + 0.3), wt_="Black")
    cap(c, "EVEN HUBBLE STOPS", t, S[4], S[5] - 0.08, 300, 64, WHITE)


def sc_split(c, t):
    stage(c, t, ground=False)
    earth(c, W / 2, 1000, 330, 1.0, saa=1.0, split=seg(t, T_SPLIT - 0.3, T_SPLIT + 1.2))
    if t >= T_ANOM:
        text(c, "SOUTH ATLANTIC ANOMALY", W / 2, 540, 50, RED, seg(t, T_ANOM, T_ANOM + 0.4), wt_="Black")
    if t >= T_SPLIT:
        text(c, "GROWING · SPLITTING IN TWO (ESA SWARM)", W / 2, 1440, 32, WHITE, seg(t, T_SPLIT, T_SPLIT + 0.4), wt_="Black")
    cap(c, "AND IT'S CHANGING", t, S[5], S[6] - 0.02, 300, 64, GOLD)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_belts), (S[2] - 0.04, sc_dip), (S[3] - 0.04, sc_hit),
          (S[4] - 0.04, sc_hubble), (S[5] - 0.04, sc_split)]


def cues():
    return sorted([(0.02, "open"), (T_WEAK, "ding"), (S[1] - 0.04, "cut"), (S[2] - 0.04, "cut"), (T_HUND, "ding"),
                   (S[3] - 0.04, "cut"), (T_CRASH, "no"), (S[4] - 0.04, "cut"), (T_PAUSE, "ding"), (S[5] - 0.04, "cut"), (T_SPLIT, "ding")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Dm"), (S[1], S[3], "F"), (S[3], S[5], "Am"), (S[5], END + 1, "G")],
    riser=(T_DIPS - 0.3, T_HUND + 0.2), hush=(T_PAUSE - 0.1, T_PAUSE + 0.4),
    sheet=[0.06, T_FRIES + 0.6, T_BELTS + 0.8, T_HUND + 0.6, T_CRASH + 0.5, T_PAUSE + 0.6, T_ANOM + 0.4, T_SPLIT + 1.4])
