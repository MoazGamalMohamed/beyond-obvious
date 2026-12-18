# -*- coding: utf-8 -*-
"""WL-315 "Why Can Some Birds Sleep While Flying?" -- Mar 16 2027, A slot. Neon kit episode.

Spine: hook (frigatebirds stay airborne for weeks and sleep while flying) -> test (EEG loggers on birds over the
ocean, Galapagos) -> result (sleep in ~10-second bursts, often one brain half at a time) -> the awake half keeps one
eye open, looking where they fly -> total <1 h/day in flight (~42 min) vs >12 h/day on land -> name: unihemispheric
slow-wave sleep; dolphins do it too. Source: Rattenborg et al., Nat. Commun. 7, 12468 (2016).
"""
SPEC = {
    "id": "WL-315", "slug": "sleep-flying",
    "title": "Why Can Some Birds Sleep While Flying?",
    "lines": [
        "Frigatebirds can stay in the air for weeks, and they sleep while flying.",
        "Scientists fitted them with tiny brain sensors, and tracked them over the ocean.",
        "In flight, they slept in bursts of about ten seconds, often with just half the brain.",
        "The awake half keeps one eye open, watching where they're going.",
        "In total, under an hour of sleep a day, compared with twelve hours on land.",
        "It's called half-brain sleep, and dolphins do it too.",
        "Follow for a new what if, every day.",
    ],
    "say": {0: "Frigate birds can stay in the air for weeks, and they sleep while flying."},
    "gaps": [0.30, 0.32, 0.30, 0.30, 0.30, 0.32],
    "speed": 1.0,
    "sources": [
        "Rattenborg et al., Nat. Commun. 7, 12468 (2016): EEG on great frigatebirds (Fregata minor) flying for days over the ocean",
        "In flight: sleep in bouts averaging ~12 s, often unihemispheric, ~42 min/day total; on land >12 h/day",
        "During one-hemisphere sleep the eye linked to the awake hemisphere stayed open, often looking in the direction of flight",
        "Unihemispheric slow-wave sleep is also known in dolphins and other cetaceans",
    ],
    "next_tease": "WHAT IF A RAINDROP COULD TRAP YOU?",
}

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


# ---- cue words ----
T_WEEKS = CW("weeks", S[0], S[0] + 1.6)
T_SLEEP = CW("sleep", S[0], S[0] + 2.6)
T_SENS = CW("sensors", S[1], S[1] + 2.0)
T_OCEAN = CW("ocean", S[1], S[1] + 3.6)
T_BURST = CW("bursts", S[2], S[2] + 1.0)
T_HALF = CW("half", S[2], S[2] + 3.0)
T_EYE = CW("eye", S[3], S[3] + 1.4)
T_WATCH = CW("watching", S[3], S[3] + 2.4)
T_HOUR = CW("hour", S[4], S[4] + 1.6)
T_LAND = CW("land", S[4], S[4] + 3.6)
T_NAME = CW("brain", S[5], S[5] + 1.6)
T_DOLPH = CW("dolphins", S[5], S[5] + 2.6)

BIRD = (40, 44, 60)
BIRDE = (200, 210, 235)
POUCH = (235, 60, 70)
SEA = (40, 90, 160)
ZZ = (160, 190, 255)


def frigatebird(c, x, y, s, t, a=1.0, flap=0.0, ang=-12.0):
    """frigatebird seen from above, flying up-screen: long crooked (M-shaped) wings, hooked bill, deeply forked tail"""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    f = 14 * math.sin(flap)
    for sx in (-1, 1):
        w = skia.Path(); w.moveTo(sx * 14, -30)
        w.cubicTo(sx * 90, -70 - f, sx * 150, -50 - f, sx * 175, -30 - f)          # leading edge to the wrist
        w.cubicTo(sx * 240, -70 - f, sx * 310, -110 - f, sx * 360, -95 - f)        # hand, swept back to the tip
        w.lineTo(sx * 300, -62 - f); w.lineTo(sx * 315, -55 - f); w.lineTo(sx * 260, -30 - f); w.lineTo(sx * 270, -22 - f)
        w.cubicTo(sx * 220, -10 - f, sx * 190, 10 - f, sx * 165, 15 - f)          # trailing edge back to the wrist
        w.cubicTo(sx * 110, 0, sx * 60, 20, sx * 14, 25); w.close()
        fill(c, w, BIRD, 0.96 * a); stroke(c, w, BIRDE, 3, a, 0.5)
    tail = skia.Path(); tail.moveTo(-12, 60); tail.lineTo(-48, 215); tail.lineTo(-34, 218); tail.lineTo(0, 110)
    tail.lineTo(34, 218); tail.lineTo(48, 215); tail.lineTo(12, 60); tail.close()
    fill(c, tail, BIRD, 0.96 * a); stroke(c, tail, BIRDE, 3, a, 0.5)
    body = skia.Path(); body.addOval(skia.Rect.MakeLTRB(-24, -70, 24, 80))
    fill(c, body, BIRD, a); stroke(c, body, BIRDE, 3, a, 0.5)
    hd = skia.Path(); hd.addOval(skia.Rect.MakeLTRB(-18, -110, 18, -62)); fill(c, hd, BIRD, a); stroke(c, hd, BIRDE, 3, a, 0.5)
    bill = skia.Path(); bill.moveTo(-6, -104); bill.lineTo(-4, -168); bill.quadTo(0, -180, 8, -170); bill.lineTo(6, -104); bill.close()
    fill(c, bill, (160, 170, 190), a)
    c.drawOval(skia.Rect.MakeLTRB(-12, -72, 12, -46), skia.Paint(AntiAlias=True, Color=col(POUCH, 0.9 * a)))
    c.restore()


def bird_head(c, x, y, s, t, open_r=True, a=1.0):
    """side view head facing right: hooked bill, two eyes drawn as front/back (near eye open, far eye closed)"""
    c.save(); c.translate(x, y); c.scale(s, s)
    h = skia.Path(); h.addOval(skia.Rect.MakeLTRB(-160, -130, 120, 130))
    fill(c, h, BIRD, a); stroke(c, h, BIRDE, 5, a, 0.6)
    b = skia.Path(); b.moveTo(90, -30); b.lineTo(420, -10); b.quadTo(450, 0, 425, 40); b.lineTo(400, 20); b.lineTo(90, 30); b.close()
    fill(c, b, (150, 160, 180), a); stroke(c, b, WHITE, 3, a, 0.4)
    pch = skia.Path(); pch.moveTo(60, 60); pch.quadTo(160, 230, 0, 200); pch.quadTo(-60, 150, 60, 60); fill(c, pch, POUCH, 0.9 * a)
    c.drawCircle(20, -30, 30, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    c.drawCircle(28, -30, 16, skia.Paint(AntiAlias=True, Color=col((10, 10, 16), a)))
    c.restore()


def sea(c, y, t, a=1.0):
    p = skia.Path(); p.moveTo(-40, H + 40); p.lineTo(-40, y)
    for i in range(24):
        x0 = -40 + i * 50; p.quadTo(x0 + 25, y - 14 * math.sin(t * 2 + i), x0 + 50, y)
    p.lineTo(W + 40, H + 40); p.close()
    fill(c, p, SEA, 0.8 * a); stroke(c, p, CYAN, 4, a, 0.5)


def zzz(c, x, y, t, a=1.0):
    for i in range(3):
        ph = (t * 0.7 + i / 3) % 1.0
        text(c, "z", x + 30 * i + 20 * ph, y - 80 * ph - 30 * i, 40 + 14 * i, ZZ, a * (1 - ph), wt_="Black")


def brain(c, x, y, r, t, left_on, right_on, a=1.0):
    for sx, on in ((-1, left_on), (1, right_on)):
        p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x + (sx < 0) * -r * 0.98 + (sx > 0) * 6, y - r * 0.8,
                                                      x + (sx > 0) * r * 0.98 - (sx < 0) * 6, y + r * 0.8))
        colr = GOLD if on else (60, 70, 110)
        fill(c, p, colr, (0.55 if on else 0.6) * a); stroke(c, p, colr if on else ZZ, 5, a, 0.9 if on else 0.4)
        for k in range(3):
            g = skia.Path(); g.moveTo(x + sx * 30, y - r * 0.5 + k * r * 0.45)
            g.quadTo(x + sx * r * 0.5, y - r * 0.7 + k * r * 0.45, x + sx * r * 0.85, y - r * 0.4 + k * r * 0.45)
            stroke(c, g, WHITE, 3, 0.5 * a, 0.2)
        text(c, "AWAKE" if on else "ASLEEP", x + sx * r * 0.5, y + r + 50, 38, GOLD if on else ZZ, a, wt_="Black")


# ------------------------------------------------------------------ scenes
def sc_hook(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SLEEP, 12, 0.35), t):
        sea(c, 1460, t)
        bx = W / 2 + 60 * math.sin(t * 0.6)
        frigatebird(c, bx, 900 + 20 * math.sin(t * 0.9), 1.3, t, 1.0, 0.0)
        if t >= T_SLEEP:
            zzz(c, bx + 80, 760, t, seg(t, T_SLEEP, T_SLEEP + 0.3))
        if t >= T_WEEKS:
            text(c, "AIRBORNE FOR WEEKS", W / 2, 1300, 56, WHITE, seg(t, T_WEEKS, T_WEEKS + 0.3), wt_="Black")
    cap(c, "IT SLEEPS WHILE FLYING", t, 0.1, S[1] - 0.08, 300, 84, WHITE)


def sc_sensor(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_SENS, 10, 0.3), t):
        sea(c, 1500, t)
        frigatebird(c, W / 2, 820, 1.1, t)
        if t >= T_SENS:
            a = seg(t, T_SENS, T_SENS + 0.3)
            r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(W / 2 - 18, 720, W / 2 + 18, 742), 6, 6)
            fill(c, r, CYAN, a); ring(c, W / 2, 735, t, T_SENS, 70, CYAN, 0.6)
            text(c, "BRAIN SENSOR (EEG)", W / 2, 640, 42, CYAN, a, wt_="Black")
            p = skia.Path()
            for i in range(80):
                xx = lerp(150, 930, i / 80); yy = 1200 + 30 * math.sin(i * 1.3 + t * 8) * (1 if i % 9 else 2)
                (p.moveTo if i == 0 else p.lineTo)(xx, yy)
            stroke(c, p, CYAN, 4, a, 0.8, trim=(0, seg(t, T_SENS, T_SENS + 1.0)))
    cap(c, "BRAIN SENSORS IN FLIGHT", t, S[1], S[2] - 0.08, 300, 80, WHITE)


def sc_half(c, t):
    stage(c, t, ground=False)
    on_left = (int(t / 1.4) % 2 == 0)
    with cam(c, 1.0, W / 2, 960, punch(t, T_HALF, 10, 0.3), t):
        brain(c, W / 2, 900, 260, t, on_left if t >= T_HALF else True, (not on_left) if t >= T_HALF else True)
        if t >= T_BURST:
            text(c, "NAPS OF ~10 SECONDS", W / 2, 1420, 56, ZZ, seg(t, T_BURST, T_BURST + 0.3), wt_="Black")
        if t >= T_HALF:
            text(c, "OFTEN ONE HALF AT A TIME", W / 2, 1510, 44, WHITE, seg(t, T_HALF, T_HALF + 0.3), wt_="Black")
    cap(c, "HALF THE BRAIN SLEEPS", t, S[2], S[3] - 0.08, 300, 84, WHITE)


def sc_eye(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_EYE, 10, 0.3), t):
        bird_head(c, 380, 960, 1.2, t)
        if t >= T_EYE:
            ring(c, 404, 924, t, T_EYE, 80, GOLD, 0.6)
            text(c, "OPEN EYE", 404, 780, 44, GOLD, seg(t, T_EYE, T_EYE + 0.3), wt_="Black")
        if t >= T_WATCH:
            k = seg(t, T_WATCH, T_WATCH + 0.5)
            stroke(c, line((520, 1260), (520 + 420 * eout(k), 1260)), GOLD, 7, k, 0.9)
            stroke(c, poly((910, 1236), (940, 1260), (910, 1284), close=False), GOLD, 7, k, 0.9)
            text(c, "WATCHES THE WAY AHEAD", W / 2, 1380, 48, WHITE, k, wt_="Black")
    cap(c, "ONE EYE STAYS OPEN", t, S[3], S[4] - 0.08, 300, 92, WHITE)


def sc_total(c, t):
    stage(c, t, ground=False)
    x0, x1 = 200, 900
    with cam(c, 1.0, W / 2, 960, punch(t, T_LAND, 10, 0.3), t):
        ka = seg(t, T_HOUR - 0.2, T_HOUR + 0.4)
        stroke(c, line((x0, 860), (lerp(x0, x0 + (x1 - x0) * 0.058, eout(ka)), 860)), ZZ, 70, 1.0, 0.9, core=False)
        text(c, "IN FLIGHT: ~42 MIN / DAY", W / 2, 760, 46, ZZ, ka, wt_="Black")
        kb = seg(t, T_LAND - 0.2, T_LAND + 0.6)
        stroke(c, line((x0, 1160), (lerp(x0, x1, eout(kb)), 1160)), GOLD, 70, 1.0, 0.9, core=False)
        text(c, "ON LAND: 12+ H / DAY", W / 2, 1060, 46, GOLD, kb, wt_="Black")
    cap(c, "UNDER AN HOUR A DAY", t, S[4], S[5] - 0.08, 300, 88, WHITE)


def dolphin(c, x, y, s, t, a=1.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    p = skia.Path(); p.moveTo(-260, 0)
    p.cubicTo(-200, -60, -60, -95, 80, -80)          # back
    p.cubicTo(160, -72, 220, -40, 250, -10)          # melon
    p.lineTo(330, 0); p.lineTo(250, 18)              # beak
    p.cubicTo(180, 50, 40, 60, -80, 40)              # belly
    p.cubicTo(-160, 28, -220, 20, -260, 0); p.close()
    fin = poly((-20, -86), (40, -170), (60, -82))
    fl = poly((-260, 0), (-330, -60), (-300, 0), (-330, 60))
    fp = poly((80, 40), (40, 110), (130, 45))
    for q in (fl, p, fin, fp):
        fill(c, q, (70, 110, 160), 0.95 * a); stroke(c, q, CYAN, 4, a, 0.6)
    c.drawCircle(200, -20, 9, skia.Paint(AntiAlias=True, Color=col((10, 10, 16), a)))
    c.restore()


def sc_name(c, t):
    stage(c, t, ground=False)
    with cam(c, 1.0, W / 2, 960, punch(t, T_DOLPH, 12, 0.35), t):
        frigatebird(c, W / 2, 720, 0.8, t)
        sea(c, 1100, t, 0.8)
        dolphin(c, W / 2, 1300, 0.9, t, seg(t, T_DOLPH, T_DOLPH + 0.4))
        text(c, "UNIHEMISPHERIC SLEEP", W / 2, 960, 56, GOLD, seg(t, T_NAME, T_NAME + 0.3), wt_="Black")
        if t >= T_DOLPH:
            text(c, "DOLPHINS DO IT TOO", W / 2, 1560, 54, CYAN, seg(t, T_DOLPH, T_DOLPH + 0.3), wt_="Black")
    cap(c, "HALF-BRAIN SLEEP", t, S[5], T_NEXT - 0.1 if TEASE else END, 300, 92, WHITE)


SCENES = [(0.0, sc_hook), (S[1] - 0.04, sc_sensor), (S[2] - 0.04, sc_half), (S[3] - 0.04, sc_eye),
          (S[4] - 0.04, sc_total), (S[5] - 0.04, sc_name)]


def cues():
    c = [(0.02, "open"), (T_SLEEP, "ding"), (S[1] - 0.04, "cut"), (T_SENS, "pick"), (S[2] - 0.04, "cut"),
         (T_HALF, "ding"), (S[3] - 0.04, "cut"), (T_EYE, "pick"), (S[4] - 0.04, "cut"), (T_LAND, "land"),
         (S[5] - 0.04, "cut"), (T_DOLPH, "pick")]
    return sorted(c)


K.register(
    scenes=SCENES, cues=cues,
    plan=[(0, S[1], "Am"), (S[1], S[3], "C"), (S[3], S[5], "F"), (S[5], END + 1, "G")],
    riser=(T_HALF - 0.4, T_HALF + 0.2), hush=(T_HOUR - 0.1, T_HOUR + 0.3),
    sheet=[0.0, T_SLEEP + 0.5, T_SENS + 0.6, T_BURST + 0.5, T_HALF + 0.6, T_WATCH + 0.6, T_LAND + 0.6,
           T_NAME + 0.4, T_DOLPH + 0.5])
