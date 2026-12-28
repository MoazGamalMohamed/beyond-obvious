# -*- coding: utf-8 -*-
"""Physics of Danger daily short J64: braking on a thin layer of sand on a desert road. What stops a car is the friction
between the tyres and the asphalt; loose sand rolls under the tyre like tiny ball bearings and cuts it. The braking
distance is d = v^2 / (2 mu g): halve the friction mu and the distance doubles.
Rules: slow down before the sand, not on it; keep a bigger gap; brake gently in a straight line, no hard steering; treat
a sandy road like a wet one.
    python fisabil/cine/shorts/s64_sandbrake.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side
from neon_j07 import car_top
from s56_sandstorm import desert, tail, top_road, RDY, DUST

SCRIPT = os.path.join(HERE, "films", "shorts", "S64_sand_braking.md")
PRE = "FS-P064"; SECTION = {3, 6, 10}
CS = 0.7                                                    # car scale (side views)
HL = 272                                                    # half car length at CS
SANDC = (214, 170, 110)
_R = np.random.default_rng(64).random((240, 4))


def sand(c, x0, x1, y=RDY, a=1.0, n=160, dy=10):
    """Thin layer of loose sand grains on the road between x0 and x1."""
    for j in range(n):
        q = _R[j % 240]; x = lerp(x0, x1, (q[0] + j * 0.618) % 1.0)
        c.drawCircle(x, y - 4 - dy * q[1], 4 + 3 * q[2], skia.Paint(AntiAlias=True, Color=col(SANDC, 0.85 * a)))


def spray(c, x, y, k, t, a=1.0):
    """Sand thrown back from a braking tyre at (x, y); k = strength."""
    if k <= 0.01: return
    for j in range(16):
        q = _R[100 + j]; ph = (t * 2.2 + q[0]) % 1.0
        px, py = x - 220 * ph * (0.6 + 0.4 * q[1]), y - 120 * ph * q[2] + 160 * ph * ph
        c.drawCircle(px, py, 5 + 3 * q[3], skia.Paint(AntiAlias=True, Color=col(SANDC, k * a * (1 - ph))))


def car(c, x, t, brake=0.0, a=1.0, shake=0.0):
    sx = math.sin(t * 50) * shake * 8
    car_side(c, x + sx, RDY, CS, t, a=a)
    tail(c, x + sx - 335 * 1.16 * CS, RDY - 150 * 1.16 * CS, 0.25 + 0.75 * brake, r=40 + 30 * brake)


def tyre(c, x, y, r, rot, a=1.0):
    """Big tyre close-up: rim, tread blocks turned by rot (radians)."""
    stroke(c, circle(x, y, r), WHITE, 14, a); fill(c, circle(x, y, r), (24, 24, 30), a)
    stroke(c, circle(x, y, 0.55 * r), DIM, 10, a, glow=0)
    for j in range(16):
        an = rot + j * 2 * math.pi / 16
        stroke(c, line((x + 0.82 * r * math.cos(an), y + 0.82 * r * math.sin(an)), (x + r * math.cos(an), y + r * math.sin(an))), WHITE, 9, a, glow=0.3)


def asphalt(c, y, a=1.0):
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-200, y, W + 200, y + 600)); fill(c, p, (34, 32, 32), a)
    stroke(c, line((-200, y), (W + 200, y)), WHITE, 6, a, glow=0.3)
    for j in range(60):
        q = _R[j]; c.drawCircle(-100 + 1300 * q[0], y + 20 + 400 * q[1], 4 + 4 * q[2], skia.Paint(AntiAlias=True, Color=col(DIM, 0.5 * a)))


def bracket(c, x0, x1, y, a=1.0, color=WHITE, label=None, px=56):
    if a <= 0.01: return
    stroke(c, line((x0, y), (x1, y)), color, 6, a, glow=0.6)
    for xx in (x0, x1): stroke(c, line((xx, y - 22), (xx, y + 22)), color, 6, a, glow=0.6)
    if label: text(c, label, (x0 + x1) / 2, y - 50, px, color, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the desert road has a thin layer of sand on it
        x = 200 + 700 * u / d
        cam(c, lerp(0.95, 1.1, smooth(seg(u, 0, d))), x + 320, RDY - 60, t=t); desert(c, t)
        sand(c, -800, 2600, n=240)
        car(c, x + 1300, t); car(c, x, t)
        for j in range(4): stroke(c, line((x - HL - 60 - 50 * j, RDY - 100 - 30 * j), (x - HL - 160 - 70 * j, RDY - 100 - 30 * j)), WHITE, 4, 0.35, glow=0)
    elif i == 1:                                 # the car ahead stopped suddenly, and you stamped on the brake
        kl = eout(seg(u, 0.0, 0.4 * d)); x = 300 + 300 * u / d; xl = 1300 + 200 * kl
        br = seg(u, 0.5 * d, 0.6 * d)
        cam(c, 0.95, 1000, RDY - 60, t=t); desert(c, t); sand(c, -800, 2600, n=240)
        car(c, xl, t, brake=seg(u, 0.0, 0.1 * d)); car(c, x, t, brake=br)
        spray(c, x - 0.62 * HL, RDY - 10, br, t)
    elif i == 2:                                 # and your car kept going... and hit it
        tau = u - 0.0; v, acc = 900.0, 600.0; tc = 0.466
        x = 600 + v * min(tau, tc) - 0.5 * acc * min(tau, tc) ** 2
        hit = seg(u, tc, tc + 0.15); push = 40 * eout(seg(u, tc, tc + 0.5))
        cam(c, 0.95, 1000, RDY - 60, t=t, shake=hit * (1 - seg(u, tc + 0.15, tc + 0.8))); desert(c, t); sand(c, -800, 2600, n=240)
        car(c, 1500 + push, t, brake=1.0, shake=hit * (1 - hit)); car(c, x, t, brake=1.0, shake=hit * (1 - hit))
        spray(c, x - 0.62 * HL, RDY - 10, 1.0 - seg(u, tc, tc + 0.2), t)
        if u > tc: glow_blob(c, 1500 - HL, RDY - 140, 260, RED, 0.5 * (1 - seg(u, tc, tc + 0.8)))
    elif i == 3:                                 # what stops the car is the friction between tyre and asphalt
        k = seg(u, 0.2 * d, 0.5 * d)
        cam(c, 1.0, CX, 1150, t=t); dark(c); asphalt(c, 1460)
        tyre(c, 540, 1200, 260, -t * 1.2 * (1 - smooth(seg(u, 0, 0.6 * d))))
        arrow(c, 560, 1475, 560 - 280 * k, 1475, YEL, 12, k, head=34)
        arrow(c, 540, 820, 540 + 260, 820, WHITE, 8, 0.6, head=26)
        for j in range(5): stroke(c, line((420 + 60 * j, 1462), (440 + 60 * j, 1446)), YEL, 6, k, glow=0.8)
    elif i == 4:                                 # sand rolls under the tyre like ball bearings, the friction drops
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c); asphalt(c, 1460)
        tyre(c, 540 + 30 * math.sin(t * 2), 1200 - 18 * k, 260, -t * 0.3)
        for j in range(9):                       # grains rolling between tyre and road
            gx = 300 + 60 * j + 30 * math.sin(t * 2); gr = 16
            c.drawCircle(gx, 1460 - gr, gr, skia.Paint(AntiAlias=True, Color=col(SANDC, k)))
            an = t * 6 + j
            stroke(c, line((gx, 1460 - gr), (gx + gr * math.cos(an), 1460 - gr + gr * math.sin(an))), (90, 60, 30), 4, k, glow=0)
        arrow(c, 560, 1520, 560 - lerp(280, 120, k), 1520, YEL, 12, 1.0, head=34)
    elif i == 5:                                 # if the friction halves, the braking distance doubles
        k = clamp(u / max(0.1, 0.7 * d)) * 2.96
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for row, (y, acc) in enumerate(((980, 338.0), (1440, 169.0))):
            road = skia.Path(); road.addRect(skia.Rect.MakeLTRB(0, y - 130, W, y + 130)); fill(c, road, (34, 32, 32))
            stroke(c, line((0, y - 130), (W, y - 130)), DIM, 4, 1.0, glow=0); stroke(c, line((0, y + 130), (W, y + 130)), DIM, 4, 1.0, glow=0)
            if row == 1:
                for j in range(90):
                    q = _R[j]; c.drawCircle(120 + 920 * q[0], y - 100 + 200 * q[1], 5, skia.Paint(AntiAlias=True, Color=col(SANDC, 0.8)))
            ts = 500.0 / acc; tt = min(k, ts); xx = 160 + 500 * tt - 0.5 * acc * tt * tt
            car_top(c, xx, y, 0, s=0.6)
            if k >= ts:
                bracket(c, 160, xx, y + 190, 1.0, GREEN if row == 0 else RED, None, px=60)
                if row == 1: text(c, "الضعف", (160 + xx) / 2, y + 290, 72, RED, 1.0)
    elif i == 6:                                 # one: slow down before you reach the sand, not while you're on it
        k = clamp(u / d); x = 200 + 900 * k - 380 * k * k
        cam(c, 0.95, x + 380, RDY - 60, t=t); desert(c, t); sand(c, 900, 3000, n=240)
        br = 1.0 if x < 820 and u > 0.1 * d else 0.0
        car(c, x, t, brake=br)
        check(c, x + 450, RDY - 420, 50, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: leave a bigger gap between you and the car ahead
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1150, t=t); top_road(c, t)
        yl = 820; yo = lerp(1180, 1560, k)
        car_top(c, 450, yl, -90, s=0.75); car_top(c, 450, yo, -90, s=0.75, color=CYAN)
        stroke(c, line((780, yl + 130), (780, yo - 130)), GREEN, 8, 1.0, glow=0.8)
        for yy in (yl + 130, yo - 130): stroke(c, line((750, yy), (810, yy)), GREEN, 8, 1.0, glow=0.8)
    elif i == 8:                                 # three: brake gently going straight, don't yank the steering wheel
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t); top_road(c, t * (1 - k))
        p = skia.Path(); p.moveTo(450, 1700)
        for m in range(1, 21):
            f = m / 20; p.lineTo(450 + 220 * math.sin(f * 3.3) * f, 1700 - 900 * f)
        stroke(c, p, RED, 6, 0.7 * seg(u, 0.05 * d, 0.3 * d), glow=0.6)
        xmark(c, 750, 900, 40, seg(u, 0.25 * d, 0.4 * d))
        stroke(c, line((450, 1700), (450, 800)), GREEN, 8, seg(u, 0.4 * d, 0.6 * d), glow=0.8)
        car_top(c, 450, lerp(1500, 1150, k), -90, s=0.75, color=CYAN)
        check(c, 260, 900, 40, seg(u, 0.75 * d, 0.9 * d))
    elif i == 9:                                 # treat a sandy road like a wet road
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        for (x0, wet) in ((90, False), (610, True)):
            r = skia.Path(); r.addRoundRect(skia.Rect.MakeLTRB(x0, 760, x0 + 380, 1560), 20, 20); fill(c, r, (34, 32, 32)); stroke(c, r, DIM, 5, 1.0, glow=0)
            if not wet:
                for j in range(140):
                    q = _R[j]; c.drawCircle(x0 + 20 + 340 * q[0], 780 + 760 * q[1], 5 + 2 * q[2], skia.Paint(AntiAlias=True, Color=col(SANDC, 0.85)))
            else:
                for j in range(5):
                    q = _R[150 + j]; px_, py_ = x0 + 70 + 240 * q[0], 840 + 620 * q[1]
                    pd = skia.Path(); pd.addOval(skia.Rect.MakeLTRB(px_ - 80, py_ - 34, px_ + 80, py_ + 34)); fill(c, pd, CYAN, 0.3 * k)
                    stroke(c, line((px_ - 40, py_), (px_ + 30, py_)), WHITE, 4, k * (0.5 + 0.5 * math.sin(t * 3 + j)), glow=0.6)
            car_top(c, x0 + 190, 1160, -90, s=0.6, color=CYAN if wet else WHITE)
        text(c, "=", 540, 1180, 150, YEL, k)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i in (7, 8):                           # quiet band behind the caption: no road line or dust colour under the words
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 560), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [(0, 0), (0, 560)], [col((12, 10, 10), 0.9), col((12, 10, 10), 0.9), col((12, 10, 10), 0.0)], [0.0, 0.72, 1.0])))
    if i == 0: C("طريق صحراوي… وعليه رملة خفيفة", -1.0, px=80)
    elif i == 1: C("عربية قدامك فرملت فجأة", 0.0, px=76)
    elif i == 2: C("عربيتك فضلت ماشية… وخبطت فيها", 0.0, color=RED, px=78)
    elif i == 3: C("الاحتكاك بين الكوتش والأسفلت", 0.0, color=YEL, px=82)
    elif i == 4: C("الرملة بتلف زي البلي… والاحتكاك يقل", 0.0, color=RED, px=74)
    elif i == 5: C("الاحتكاك النص… مسافة الفرامل الضعف", 0.0, color=YEL, px=74)
    elif i == 6: step(c, u, 1); C("هدي قبل الرملة… مش وانت عليها", 0.3, color=GREEN, px=78)
    elif i == 7: step(c, u, 2); C("سيب مسافة أكبر", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("فرمل بالراحة… وانت ماشي مستقيم", 0.3, color=GREEN, px=78)
    elif i == 9: C("الرملة زي الطريق المبلول", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("drive", sfx=[(when(1, 0.55), "click", 0.06), (when(2, 0.47), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s64", cfg=cfg)
