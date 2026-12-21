# -*- coding: utf-8 -*-
"""WL-398 "What If You Saw an Asteroid Fly Below Our Satellites?" -- Apr 26 2027, B slot (R/F). Neon kit episode.

Spine: hook (13 Apr 2029: a ~340 m asteroid flies closer than some satellites) -> Apophis, ~32,000 km above the
ground -> geostationary satellites at ~35,800 km (to-scale Earth + rings) -> visible without a telescope from
Europe/Africa -> fear beat answered: NASA rules out any impact for at least 100 years -> payoff: a free close-up,
and a NASA spacecraft (OSIRIS-APEX) will meet it.
"""
SPEC = {
    "id": "WL-398", "slug": "apophis-2029",
    "title": "What If You Saw an Asteroid Fly Below Our Satellites? ☄️",
    "lines": ["On April 13th, 2029, a 340-meter asteroid will fly closer to Earth than some of our satellites.",
              "It's called Apophis. It will pass about 32,000 kilometers above the ground.",
              "TV and weather satellites orbit higher, at nearly 36,000.",
              "From Europe and Africa, you'll see it without a telescope, a dot of light sliding across the stars.",
              "Scary? NASA ran the numbers. There's no risk of it hitting Earth for at least 100 years.",
              "Instead, we get a close look at a real space rock, and a NASA spacecraft will meet it.",
              "Follow for a new what if, every day."],
    "gaps": [0.26, 0.24, 0.24, 0.26, 0.24, 0.26],
    "speed": 1.04,
    "say": {1: "It's called uh-POFF-iss. It will pass about 32,000 kilometers above the ground."},
    "sources": ["99942 Apophis closest approach 13 Apr 2029, ~31,600 km (~32,000 km) above Earth's surface; ~340 m across; visible to the naked eye from the Eastern Hemisphere (NASA/JPL CNEOS, ESA) - checked Dec 21 2026",
                "Geostationary orbit 35,786 km altitude (nearly 36,000 km)",
                "NASA 2021: radar refined the orbit; no impact risk for at least 100 years. OSIRIS-APEX (the redirected OSIRIS-REx) to rendezvous with Apophis after the 2029 flyby (NASA)"],
    "next_tease": "WHY DOES THE SUN FLASH GREEN AS IT SETS?",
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


T_340 = CW("340", S[0], S[0] + 3.4)
T_CLOSER = CW("closer", S[0], S[0] + 6.2)
T_SATS = CW("satellites", S[0], S[0] + 8.2)
T_NAME = CW("apophis", S[1], S[1] + 0.3)
T_32 = CW("32", S[1], S[1] + 2.8)
T_GROUND = CW("ground", S[1], S[1] + 5.0)
T_TV = CW("tv", S[2], S[2])
T_HIGH = CW("higher", S[2], S[2] + 1.8)
T_36 = CW("36", S[2], S[2] + 3.1)
T_EUR = CW("europe", S[3], S[3] + 0.1)
T_TELE = CW("telescope", S[3], S[3] + 2.5)
T_DOT = CW("dot", S[3], S[3] + 3.8)
T_SCARY = CW("scary", S[4], S[4])
T_NO = CW("no", S[4] + 1.5, S[4] + 2.5)
T_100 = CW("100", S[4], S[4] + 4.3)
T_CLOSE = CW("close", S[5], S[5] + 0.8)
T_CRAFT = CW("spacecraft", S[5], S[5] + 3.5)

ROCK = (210, 190, 255); EARTHC = (80, 150, 255); GEO = CYAN; SAFE = (110, 235, 150)
EX, EY = W / 2, 1060
KM = 485.0 / 42164.0                                   # px per km: the geostationary ring (42,164 km from centre) = 485 px


def rock_path(r, seed=2):
    """a lumpy peanut-shaped asteroid outline"""
    rs = np.random.RandomState(seed); p = skia.Path(); n = 26
    for i in range(n + 1):
        a = i / n * 2 * math.pi
        rr = r * (1 + 0.32 * math.cos(2 * a) - 0.12 * abs(math.sin(a)) + 0.07 * rs.uniform(-1, 1))
        x, y = math.cos(a) * rr * 1.25, math.sin(a) * rr * 0.75
        (p.moveTo if i == 0 else p.lineTo)(x, y)
    p.close(); return p


def asteroid(c, x, y, r, t, a=1.0, rot=0.0, tail=None):
    if a <= 0.003: return
    if tail:
        stroke(c, line(tail, (x, y)), ROCK, max(3, r * 0.3), 0.35 * a, 1.0)
    c.save(); c.translate(x, y); c.rotate(rot)
    glow_blob(c, 0, 0, r * 2.4, ROCK, 0.22 * a)
    p = rock_path(r)
    fill(c, p, (70, 60, 100), 0.9 * a); fill(c, p, ROCK, 0.15 * a); stroke(c, p, ROCK, max(2.5, r * 0.08), a, 0.9)
    for cx, cy, cr in ((-0.5, -0.1, 0.22), (0.45, 0.15, 0.16), (0.05, 0.25, 0.1)):
        stroke(c, circle(cx * r, cy * r, cr * r), ROCK, max(1.5, r * 0.04), 0.6 * a, 0.3)
    c.restore()


def earth(c, x, y, r, t, a=1.0, land=True):
    glow_blob(c, x, y, r * 1.8, EARTHC, 0.30 * a)
    fill(c, circle(x, y, r), (20, 50, 120), a)
    if not land:
        for k in range(1, 5):
            stroke(c, circle(x, y, r * (1 - 0.05 * k)), EARTHC, 2, 0.25 / k, 0.2)
        stroke(c, circle(x, y, r), EARTHC, max(3, r * 0.012), a, 1.2); return
    c.save(); c.clipPath(circle(x, y, r), doAntiAlias=True)
    for dx, dy, rx, ry in ((-0.3, -0.25, 0.35, 0.22), (0.35, 0.1, 0.25, 0.35), (-0.1, 0.45, 0.3, 0.14)):
        o = skia.Path(); sh = (t * 0.05 * r) % (2 * r)
        o.addOval(skia.Rect.MakeLTRB(x + (dx - rx) * r + sh - r * 0.3, y + (dy - ry) * r, x + (dx + rx) * r + sh - r * 0.3, y + (dy + ry) * r))
        fill(c, o, (90, 190, 120), 0.75 * a)
    c.restore()
    stroke(c, circle(x, y, r), EARTHC, max(3, r * 0.03), a, 1.0)


def satellite(c, x, y, s, a=1.0, ang=0.0, color=GEO):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    fill(c, poly((-8, -8), (8, -8), (8, 8), (-8, 8)), color, 0.6 * a)
    for sg in (-1, 1):
        pnl = poly((sg * 12, -6), (sg * 36, -6), (sg * 36, 6), (sg * 12, 6))
        fill(c, pnl, color, 0.25 * a); stroke(c, pnl, color, 2.5 / s, a, 0.6)
        stroke(c, line((sg * 8, 0), (sg * 12, 0)), color, 2.5 / s, a, 0.4)
    c.restore()


def geo_ring(c, t, a=1.0, n=10, hl=0.0):
    r = 42164 * KM
    stroke(c, circle(EX, EY, r), GEO, 3 + 3 * hl, a * (0.6 + 0.4 * hl), 0.6 + 0.6 * hl, dash=[14, 12], phase=-t * 30)
    for i in range(n):
        ang = i / n * 2 * math.pi + t * 0.15
        satellite(c, EX + math.cos(ang) * r, EY + math.sin(ang) * r, 0.9, a, math.degrees(ang) + 90)


def flyby_pt(u):
    """Apophis' path on the to-scale map: a near-straight line whose closest point is 37,970 km from Earth's centre"""
    d = 37971 * KM
    return EX - d * 0.55 + u * 1400 * 0.0 + (u - 0.5) * 1500 * 0.83, EY - d * 0.83 + (u - 0.5) * 1500 * -0.55 * -1


def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.02 * t, W / 2, 1180, 0, t):
        earth(c, W / 2, 2050, 760, t, land=False)                                    # big Earth below (not to scale: the hook)
        for i in range(5):
            ang = math.radians(-150 + i * 30 + t * 3)
            satellite(c, W / 2 + math.cos(ang) * 1120, 2050 + math.sin(ang) * 1120, 1.6, 1.0, math.degrees(ang) + 90)
        stroke(c, circle(W / 2, 2050, 1120), GEO, 3, 0.5, 0.5, dash=[16, 12], phase=-t * 30)
        k = (t * 0.06) % 1.0
        x = lerp(-60, 1140, 0.15 + 0.7 * seg(t, 0, S[1])); y = 2050 - 980 + 60 * ((x - W / 2) / 600) ** 2
        asteroid(c, x, y, 46, t, 1.0, t * 30, tail=(x - 260, y - 60))
    text(c, "APRIL 13, 2029", W / 2, 470, 52, GOLD, 1.0, wt_="ExtraBold")
    if t >= T_340:
        text(c, "ABOUT 340 M WIDE", W / 2, 1600, 54, ROCK, seg(t, T_340, T_340 + 0.3))
    cap(c, "BELOW OUR SATELLITES", t, -1.0, S[1] - 0.06, 320, 90, WHITE)


def flyby(c, t, t0, t1, a=1.0):
    d = 37971 * KM; nx, ny = -0.6, -0.8                                  # closest point direction (up-left)
    px, py = EX + nx * d, EY + ny * d; dx, dy = -ny, nx                  # path runs perpendicular to it
    u0 = -900; u1 = -900 + 900 * eout(seg(t, t0, T_32)) + 900 * seg(t, T_32, t1)
    stroke(c, line((px + dx * u0, py + dy * u0), (px + dx * u1, py + dy * u1)), ROCK, 4, 0.8 * a, 0.8, dash=[10, 8])
    asteroid(c, px + dx * u1, py + dy * u1, 16, t, a, t * 40)
    return (px, py)


def sc_map(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, H / 2, 0, t):
        earth(c, EX, EY, 6371 * KM, t)
        geo_ring(c, t, 1.0)
        cp = flyby(c, t, S[1] - 0.2, S[3] - 0.3)
        if t >= T_32 - 0.2:
            k = eout(seg(t, T_32 - 0.2, T_32 + 0.4)); nx, ny = -0.6, -0.8
            a0 = (EX + nx * 6371 * KM, EY + ny * 6371 * KM)
            stroke(c, line(a0, (lerp(a0[0], cp[0], k), lerp(a0[1], cp[1], k))), GOLD, 5, 1.0, 1.0)
            text(c, "32,000 KM", EX + 20, EY - 330, 46, GOLD, seg(t, T_32, T_32 + 0.3))
    text(c, "EARTH AND ORBITS TO SCALE", W / 2, 1640, 38, DIM, seg(t, S[1], S[1] + 0.4), wt_="ExtraBold")
    cap(c, "MEET APOPHIS", t, S[1], S[2] - 0.06, 320, 100, ROCK)


def sc_geo(c, t):
    stage(c, t, ground=False)
    z = lerp(1.0, 1.9, smooth(seg(t, S[2] + 0.2, T_HIGH + 0.4)))
    d = 37971 * KM; nx, ny = -0.6, -0.8
    with cam(c, z, lerp(W / 2, EX + nx * d, seg(z, 1.0, 1.9)), lerp(H / 2, EY + ny * d, seg(z, 1.0, 1.9)), 0, t):
        earth(c, EX, EY, 6371 * KM, t)
        geo_ring(c, t, 1.0, 10, seg(t, T_TV, T_TV + 0.4))
        flyby(c, t, S[1] - 0.2, S[3] - 0.3)
    text(c, "GEOSTATIONARY RING", W / 2, 1460, 52, GEO, seg(t, T_TV, T_TV + 0.3))
    text(c, "35,786 KM UP", W / 2, 1540, 64, GEO, seg(t, T_36, T_36 + 0.3))
    text(c, "APOPHIS PASSES INSIDE IT", W / 2, 1640, 44, ROCK, seg(t, T_36 + 0.3, T_36 + 0.6), wt_="ExtraBold")
    cap(c, "SATELLITES ORBIT HIGHER", t, S[2], S[3] - 0.06, 320, 80, GEO)


def sc_see(c, t):
    stage(c, t, ground=True)
    for i in range(12):                                                  # a few bright stars
        x = (i * 397 % 1000) + 40; y = 520 + (i * 211 % 600)
        fill(c, circle(x, y, 4), WHITE, 0.7)
    k = seg(t, S[3] - 0.04, S[4] - 0.1)
    x = lerp(980, 120, k); y = lerp(560, 900, k)
    stroke(c, line((x + 160, y - 63), (x, y)), ROCK, 4, 0.5, 1.0)
    fill(c, circle(x, y, 8), WHITE, 1.0); glow_blob(c, x, y, 50, ROCK, 0.6)
    watt(c, 300, G, 1.0, t, look=1.0, arm=(430, G - 330))
    watt(c, 760, G, 0.8, t, look=-0.5, blink_seed=1.3)
    text(c, "EUROPE · AFRICA · W. ASIA", W / 2, 1420, 46, GOLD, seg(t, T_EUR, T_EUR + 0.3), wt_="ExtraBold")
    text(c, "NO TELESCOPE NEEDED", W / 2, 1520, 56, WHITE, seg(t, T_TELE, T_TELE + 0.3))
    cap(c, "LOOK UP", t, S[3], T_DOT - 0.05, 320, 110, WHITE)
    cap(c, "A MOVING STAR", t, T_DOT, S[4] - 0.06, 320, 100, ROCK)


def sc_safe(c, t):
    stage(c, t, ground=False)
    calm = seg(t, T_NO - 0.1, T_NO + 0.4)
    earth(c, W / 2, 1000, 210, t)
    if calm < 1:
        stroke(c, line((W / 2 - 520, 520), (W / 2 - 150, 860)), RED, 6, 1 - calm, 1.0, dash=[18, 12], phase=-t * 80)
        asteroid(c, W / 2 - 520, 520, 34, t, 1 - calm, t * 30)
        text(c, "IMPACT?", W / 2, 1360, 90, RED, (1 - calm) * seg(t, T_SCARY, T_SCARY + 0.2))
    if calm > 0:
        p = skia.Path(); p.moveTo(W / 2 - 520, 560); p.quadTo(W / 2 - 300, 640, W / 2 + 520, 520)
        stroke(c, p, SAFE, 6, calm, 1.0, dash=[18, 12], phase=-t * 80)
        asteroid(c, W / 2 + 420 * calm, 560, 30, t, calm, t * 30)
        N.check(c, W / 2, 1000, 120, seg(t, T_NO, T_NO + 0.4), 1.0)
        text(c, "NO RISK FOR 100+ YEARS", W / 2, 1360, 64, SAFE, seg(t, T_100, T_100 + 0.3))
        text(c, "NASA, 2021", W / 2, 1450, 40, DIM, seg(t, T_100 + 0.2, T_100 + 0.5), wt_="ExtraBold")
    cap(c, "SCARY?", t, S[4], T_NO - 0.05, 320, 110, RED)
    cap(c, "IT WILL MISS US", t, T_NO, S[5] - 0.06, 320, 104, SAFE)


def probe(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    body = poly((-40, -36), (40, -36), (40, 36), (-40, 36))
    fill(c, body, GOLD, 0.25 * a); stroke(c, body, GOLD, 4 / s, a, 0.8)
    for sg in (-1, 1):
        pnl = poly((sg * 50, -22), (sg * 170, -22), (sg * 170, 22), (sg * 50, 22))
        fill(c, pnl, CYAN, 0.2 * a); stroke(c, pnl, CYAN, 3 / s, a, 0.6)
        for j in range(1, 4): stroke(c, line((sg * (50 + 30 * j), -22), (sg * (50 + 30 * j), 22)), CYAN, 2 / s, 0.6 * a, 0.2)
        stroke(c, line((sg * 40, 0), (sg * 50, 0)), GOLD, 3 / s, a, 0.4)
    dish = skia.Path(); dish.addArc(skia.Rect.MakeLTRB(-46, -110, 46, -30), 200, 140)
    stroke(c, dish, WHITE, 4 / s, a, 0.6); stroke(c, line((0, -36), (0, -60)), WHITE, 3 / s, a, 0.4)
    c.restore()


def sc_probe(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0 + 0.04 * (t - S[5]), W / 2, 960, 0, t):
        asteroid(c, 640, 860, 170, t, 1.0, 8 + t * 4)
        k = seg(t, T_CRAFT - 0.6, S[6])
        probe(c, lerp(-200, 300, eout(k)), lerp(1500, 1180, eout(k)), 0.9, t)
    text(c, "A CLOSE LOOK AT A REAL SPACE ROCK", W / 2, 1560, 44, ROCK, seg(t, T_CLOSE, T_CLOSE + 0.3), wt_="ExtraBold")
    text(c, "NASA'S OSIRIS-APEX WILL MEET IT", W / 2, 1640, 44, GOLD, seg(t, T_CRAFT, T_CRAFT + 0.3), wt_="ExtraBold")
    cap(c, "A FREE CLOSE-UP", t, S[5], S[6] - 0.06, 320, 100, WHITE)


def sc_follow(c, t):
    stage(c, t, ground=False)
    earth(c, W / 2, 2050, 760, t, land=False)
    stroke(c, circle(W / 2, 2050, 1120), GEO, 3, 0.5, 0.5, dash=[16, 12], phase=-t * 30)
    asteroid(c, lerp(200, 900, seg(t, S[6] - 0.1, END)), 1120, 46, t, 1.0, t * 30)
    cap(c, "SEE YOU IN 2029", t, S[6], END, 320, 100, ROCK)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_map), (S[2] - 0.04, sc_geo), (S[3] - 0.04, sc_see),
          (S[4] - 0.04, sc_safe), (S[5] - 0.04, sc_probe), (S[6] - 0.04, sc_follow)]


def cues():
    return sorted([(0.02, "open"), (T_340, "ding"), (S[1] - 0.04, "cut"), (T_32, "land"), (S[2] - 0.04, "cut"),
                   (T_36, "ding2"), (S[3] - 0.04, "cut"), (T_TELE, "ding"), (S[4] - 0.04, "cut"), (T_SCARY, "no"),
                   (T_NO, "land"), (S[5] - 0.04, "cut"), (T_CRAFT, "ding"), (S[6] - 0.04, "follow")])


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Em"), (S[1], S[2], "C"), (S[2], S[3], "G"), (S[3], S[4], "Am"), (S[4], T_NO, "Dm"), (T_NO, S[6], "C"), (S[6], END + 1, "G")],
    riser=(T_32 - 0.8, T_32), hush=(T_SCARY - 0.1, T_NO),
    sheet=[0.0, T_340 + 0.6, T_SATS + 0.4, T_NAME + 0.5, T_32 + 0.6, T_HIGH + 0.4, T_36 + 0.8, T_TELE + 0.4, T_DOT + 0.6,
           T_SCARY + 0.3, T_100 + 0.6, T_CRAFT + 0.4, S[6] + 0.8])
