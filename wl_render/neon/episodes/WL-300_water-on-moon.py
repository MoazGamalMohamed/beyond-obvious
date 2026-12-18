# -*- coding: utf-8 -*-
"""WL-300 "What If You Poured Water on the Moon?" — Mar 8 2027, B slot. Neon kit episode.

Spine: hook (pour a cup of water on the Moon: it boils and freezes at the same time) -> why (almost no air, so
nothing presses on the water) -> boiling point depends on pressure: with none, water boils even when ice-cold
-> boiling steals heat fast (evaporative cooling), so what is left chills and freezes -> result (a fizzing
cloud of vapour plus a crust of ice, in seconds) -> value (on the Moon, liquid water can't last). Follow + UP NEXT.
Named: boiling point vs pressure; evaporative cooling (latent heat).
Sources: lunar surface pressure ~3×10⁻¹⁰ Pa (NASA); water's triple point 611 Pa — below it liquid water
cannot persist; boiling point 100 °C at 1 atm, ~70 °C on Everest.
"""
SPEC = {
    "id": "WL-300", "slug": "water-on-moon",
    "title": "What If You Poured Water on the Moon?",
    "lines": [
        "Pour a cup of water on the Moon, and it boils and freezes at the same time.",
        "There's almost no air up there, so nothing presses down on the water.",
        "With no pressure, water boils at almost any temperature, even ice cold.",
        "But boiling steals heat, fast, so the water left behind chills and freezes.",
        "In seconds, your cup becomes a fizzing cloud of vapour and a crust of ice.",
        "On the Moon, liquid water just can't last.",
        "Follow for a new what if, every day.",
    ],
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.00,
    "sources": [
        "The Moon's surface pressure is ~3e-10 Pa, essentially a vacuum (NASA)",
        "Boiling point falls with pressure: 100 °C at 1 atm, ~70 °C atop Everest; below water's triple point (611 Pa) liquid can't persist",
        "Evaporation removes latent heat, so the remaining water cools rapidly and freezes",
        "Result: violent boiling plus ice formation within seconds",
    ],
    "next_tease": "IS THERE A LAKE HIDDEN UNDER ANTARCTICA?",
}

import os, sys, math
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import wl_kit as K
K.begin(SPEC, __file__)
from wl_kit import *


def CW(prefix, after=0.0, fb=None):
    try:
        return wt(prefix, after)
    except KeyError:
        return fb if fb is not None else after


T_POUR = CW("pour", S[0], S[0] + 0.2)
T_BOILS = CW("boils", S[0], S[0] + 2.6)
T_FREEZ = CW("freezes", S[0], S[0] + 3.4)
T_AIR = CW("air", S[1], S[1] + 1.0)
T_PRESS = CW("presses", S[1], S[1] + 2.4)
T_NOP = CW("pressure", S[2], S[2] + 0.6)
T_COLD = CW("cold", S[2], S[2] + 3.2)
T_STEAL = CW("steals", S[3], S[3] + 1.0)
T_CHILL = CW("chills", S[3], S[3] + 2.8)
T_SEC = CW("seconds", S[4], S[4] + 0.6)
T_ICE = CW("crust", S[4], S[4] + 3.6)
T_LAST = CW("last", S[5], S[5] + 1.8)

MOON = (160, 165, 180)
WATER = (84, 170, 255)
ICE = (210, 240, 255)
STEAM = (220, 230, 245)
GYm = 1300


def moon_ground(c, a=1.0):
    p = skia.Path(); p.moveTo(-20, GYm)
    for i in range(12):
        x = i * 100
        p.quadTo(x + 50, GYm - 12 * math.sin(i * 1.7), x + 100, GYm)
    p.lineTo(W + 20, H); p.lineTo(-20, H); p.close()
    fill(c, p, MOON, 0.45 * a)
    stroke(c, p, MOON, 4, a, 0.5)
    for x, y, r in ((180, 1450, 60), (620, 1560, 90), (930, 1400, 45), (380, 1720, 70)):
        c.drawOval(skia.Rect.MakeLTRB(x - r, y - r * 0.35, x + r, y + r * 0.35),
                   skia.Paint(AntiAlias=True, Color=col((90, 95, 110), 0.7 * a)))
        stroke(c, _oval(x, y, r), MOON, 3, a * 0.8, 0.2)


def _oval(x, y, r):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - r, y - r * 0.35, x + r, y + r * 0.35)); return p


def cup(c, x, y, tilt, a=1.0, level=1.0):
    c.save(); c.translate(x, y); c.rotate(tilt)
    body = poly((-70, -150), (-58, 0), (58, 0), (70, -150), close=False)
    if level > 0:
        fill(c, poly((-64 + 6 * (1 - level), -150 * level + 10), (-58, 0), (58, 0), (64 - 6 * (1 - level), -150 * level + 10)),
             WATER, 0.6 * a)
    stroke(c, body, WHITE, 6, a, 0.6)
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(52, -120, 112, -40), -90, 180)
    stroke(c, q, WHITE, 6, a, 0.4)
    c.restore()


def bubbles(c, x, y, w, t, a=1.0, n=26, seed=1):
    import random as _r
    rnd = _r.Random(seed)
    for i in range(n):
        ph = (t * (1.2 + rnd.random()) + rnd.random()) % 1.0
        bx = x + (rnd.random() - 0.5) * w; by = y - ph * 420
        c.drawCircle(bx + 10 * math.sin(t * 5 + i), by, 6 + 12 * rnd.random(),
                     skia.Paint(AntiAlias=True, Color=col(STEAM, 0.5 * a * (1 - ph))))


def ice_crust(c, x, y, w, k, a=1.0):
    if k <= 0: return
    import random as _r
    rnd = _r.Random(8)
    for i in range(int(14 * k)):
        cx = x + (rnd.random() - 0.5) * w; cy = y - rnd.random() * 30
        r = 18 + rnd.random() * 22
        pts = [(cx + r * math.cos(j * math.pi / 3), cy + r * 0.6 * math.sin(j * math.pi / 3)) for j in range(6)]
        fill(c, poly(*pts), ICE, 0.55 * a)
        stroke(c, poly(*pts), ICE, 3, a, 0.8)


def puddle(c, x, y, w, a=1.0):
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - w / 2, y - 26, x + w / 2, y + 26))
    fill(c, p, WATER, 0.6 * a); stroke(c, p, WATER, 4, a, 0.8)


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    moon_ground(c, seg(t, 0.05, 0.3))
    tilt = 110 * eout(seg(t, T_POUR, T_POUR + 0.8))
    cup(c, 420, 900, tilt, seg(t, 0.05, 0.3), 1 - seg(t, T_POUR + 0.3, T_BOILS))
    pour = seg(t, T_POUR + 0.3, T_POUR + 0.6)
    if pour > 0 and t < T_BOILS + 0.4:
        stroke(c, line((560, 930), (600, GYm - 20)), WATER, 18, pour * (1 - seg(t, T_BOILS, T_BOILS + 0.4)), 0.8)
    if t >= T_BOILS - 0.3:
        puddle(c, 620, GYm - 10, 300, 1 - seg(t, T_FREEZ, T_FREEZ + 0.6) * 0.5)
        bubbles(c, 620, GYm - 20, 280, t, seg(t, T_BOILS, T_BOILS + 0.3))
    if t >= T_BOILS:
        text(c, "BOILS", 360, 560, 76, STEAM, seg(t, T_BOILS, T_BOILS + 0.3), wt_="Black")
    if t >= T_FREEZ:
        ice_crust(c, 620, GYm - 10, 280, seg(t, T_FREEZ, T_FREEZ + 0.8))
        text(c, "+ FREEZES", 720, 660, 76, ICE, seg(t, T_FREEZ, T_FREEZ + 0.3), wt_="Black")
    cap(c, "WATER ON THE MOON", t, 0.1, S[1] - 0.08, 300, 66, WHITE)


def gauge(c, x, y, r, frac, label, color, a=1.0):
    q = skia.Path(); q.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180, 180)
    stroke(c, q, DIM, 10, a, 0.3)
    q2 = skia.Path(); q2.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 180, 180 * max(0.002, frac))
    stroke(c, q2, color, 12, a, 1.0)
    ang = math.radians(180 + 180 * frac)
    stroke(c, line((x, y), (x + math.cos(ang) * r * 0.85, y + math.sin(ang) * r * 0.85)), WHITE, 6, a, 0.6)
    text(c, label, x, y + 70, 36, color, a, wt_="Black")


def sc_air(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[1], S[1] + 0.3)
    gauge(c, 290, 900, 180, 1.0, "EARTH: 1 atm", CYAN, a)
    gauge(c, 790, 900, 180, 0.0, "MOON: ~10\u207b\u00b9\u2075 atm", GOLD, seg(t, T_AIR, T_AIR + 0.4))
    if t >= T_PRESS:
        puddle(c, W / 2, 1400, 380, seg(t, T_PRESS, T_PRESS + 0.3))
        text(c, "NOTHING PRESSING DOWN", W / 2, 1530, 46, WHITE, seg(t, T_PRESS, T_PRESS + 0.4), wt_="Black")
    cap(c, "ALMOST NO AIR", t, S[1], S[2] - 0.08, 300, 70, WHITE)


def sc_boil(c, t):
    stage(c, t, ground=False)
    a = seg(t, S[2], S[2] + 0.3)
    # boiling point vs pressure: three rows
    rows = [("SEA LEVEL", "100 \u00b0C", CYAN), ("MT EVEREST", "~70 \u00b0C", WHITE), ("THE MOON", "BELOW 0 \u00b0C", GOLD)]
    for i, (where, bp, cl) in enumerate(rows):
        y = 700 + i * 200
        ai = a if i < 2 else seg(t, T_COLD - 0.6, T_COLD)
        text(c, where, 320, y, 44, cl, ai, wt_="Black")
        text(c, bp, 800, y, 56, cl, ai, wt_="Black")
    if t >= T_NOP:
        text(c, "BOILING POINT FALLS WITH PRESSURE", W / 2, 520, 38, WHITE, seg(t, T_NOP, T_NOP + 0.4), wt_="ExtraBold")
    if t >= T_COLD:
        bubbles(c, W / 2, 1600, 500, t, seg(t, T_COLD, T_COLD + 0.3), n=30, seed=3)
        text(c, "BOILS EVEN ICE-COLD", W / 2, 1300, 52, GOLD, seg(t, T_COLD, T_COLD + 0.4), wt_="Black")
    cap(c, "NO PRESSURE, NO LIMIT", t, S[2], S[3] - 0.08, 300, 64, WHITE)


def sc_cool(c, t):
    stage(c, t, ground=False)
    moon_ground(c)
    puddle(c, W / 2, GYm - 10, 420, 1.0)
    bubbles(c, W / 2, GYm - 20, 380, t, 1.0, n=30, seed=5)
    if t >= T_STEAL:
        a2 = seg(t, T_STEAL, T_STEAL + 0.4)
        for i in range(5):
            x = W / 2 - 160 + i * 80; y0 = GYm - 80 - ((t * 200 + i * 60) % 260)
            stroke(c, line((x, y0), (x, y0 - 70)), RED, 6, a2, 0.8)
            fill(c, poly((x - 14, y0 - 60), (x + 14, y0 - 60), (x, y0 - 90)), RED, a2)
        text(c, "VAPOUR CARRIES THE HEAT AWAY", W / 2, 620, 40, RED, a2, wt_="Black")
        text(c, "(EVAPORATIVE COOLING)", W / 2, 690, 34, WHITE, a2, wt_="ExtraBold")
    if t >= T_CHILL:
        ice_crust(c, W / 2, GYm - 10, 400, seg(t, T_CHILL, T_CHILL + 1.0))
        text(c, "WHAT'S LEFT FREEZES", W / 2, 1520, 48, ICE, seg(t, T_CHILL, T_CHILL + 0.4), wt_="Black")
    cap(c, "BOILING STEALS HEAT", t, S[3], S[4] - 0.08, 300, 64, WHITE)


def sc_result(c, t):
    stage(c, t, ground=False)
    moon_ground(c)
    k = seg(t, S[4], T_ICE + 0.6)
    glow_blob(c, W / 2, GYm - 300, 360, STEAM, 0.25 * (1 - 0.5 * k))
    bubbles(c, W / 2, GYm - 40, 500, t, 1.0 - 0.5 * k, n=40, seed=7)
    ice_crust(c, W / 2, GYm - 10, 420, 0.4 + 0.6 * k)
    if t >= T_SEC:
        text(c, "IN SECONDS", W / 2, 560, 70, WHITE, seg(t, T_SEC, T_SEC + 0.3), wt_="Black")
    if t >= T_ICE:
        text(c, "VAPOUR CLOUD + ICE CRUST", W / 2, 1520, 46, ICE, seg(t, T_ICE, T_ICE + 0.4), wt_="Black")
    cap(c, "FIZZ, THEN FROST", t, S[4], S[5] - 0.08, 300, 70, WHITE)


def sc_value(c, t):
    stage(c, t, ground=False)
    moon_ground(c)
    ice_crust(c, W / 2, GYm - 10, 420, 1.0)
    a2 = seg(t, T_LAST, T_LAST + 0.4)
    text(c, "SOLID", 260, 700, 52, ICE, a2, wt_="Black")
    text(c, "GAS", 820, 700, 52, STEAM, a2, wt_="Black")
    text(c, "LIQUID", W / 2, 840, 52, WATER, a2 * 0.8, wt_="Black")
    if a2 > 0:
        stroke(c, line((W / 2 - 130, 840), (W / 2 + 130, 840)), RED, 8, a2, 1.0)
    cap(c, "LIQUID CAN'T LAST", t, S[5], S[6] - 0.02, 300, 70, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_air), (S[2] - 0.04, sc_boil), (S[3] - 0.04, sc_cool),
          (S[4] - 0.04, sc_result), (S[5] - 0.04, sc_value)]


def cues():
    c = [(0.02, "open"), (T_BOILS, "ding"), (T_FREEZ, "land"), (S[1] - 0.04, "cut"), (T_AIR, "land"),
         (S[2] - 0.04, "cut"), (T_COLD, "ding"), (S[3] - 0.04, "cut"), (T_CHILL, "whoosh"), (S[4] - 0.04, "cut"),
         (T_SEC, "land"), (S[5] - 0.04, "cut"), (T_LAST, "hush")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[2], "C"), (S[2], S[3], "F"), (S[3], S[4], "Dm"), (S[4], S[5], "Am"),
          (S[5], END + 1, "G")],
    riser=(T_CHILL - 0.3, T_CHILL + 0.4), hush=(T_LAST - 0.1, T_LAST + 0.5),
    sheet=[0.4, T_POUR + 0.8, T_FREEZ + 0.8, T_AIR + 0.6, T_PRESS + 0.6, T_NOP + 0.5, T_COLD + 0.6,
           T_STEAL + 0.6, T_CHILL + 1.0, T_SEC + 0.5, T_ICE + 0.6, T_LAST + 0.6])
