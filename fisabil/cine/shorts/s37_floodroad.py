# -*- coding: utf-8 -*-
"""Physics of Danger daily short J37: water across the road at night. Flowing water eats the ground under the asphalt,
the surface mirrors the headlights so you cannot see the hole, and a car can float in seconds.
    python fisabil/cine/shorts/s37_floodroad.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side
from neon_j07 import car_top

SCRIPT = os.path.join(HERE, "films", "shorts", "S37_night_flooded_road.md")
PRE = "FS-P037"; SECTION = {3, 6, 10}
RD = 1400                                                   # road surface in the side views
WX0, WX1 = 560, W + 400                                     # flooded stretch
HOLE = (700, 900)                                           # washed-out hole under the water
MUDW = (190, 150, 90)
_R = np.random.default_rng(37).random((80, 4))


def road(c, t, a=1.0, hole=0.0, flood=1.0):
    dark(c); sky(c, t, 0.5)
    p = skia.Path(); p.moveTo(-600, RD); p.lineTo(HOLE[0], RD)
    if hole > 0: p.lineTo(HOLE[0] + 40, RD + 260 * hole); p.lineTo(HOLE[1] - 40, RD + 260 * hole)
    p.lineTo(HOLE[1], RD); p.lineTo(W + 600, RD)
    q = skia.Path(p); q.lineTo(W + 600, H + 600); q.lineTo(-600, H + 600); q.close(); fill(c, q, (26, 24, 24), a)
    stroke(c, p, DIM, 6, a, glow=0.3)
    for k in range(-3, 4): stroke(c, line((k * 220 + 40, RD + 30), (k * 220 + 140, RD + 30)), DIM, 4, 0.4 * a, glow=0)
    if flood > 0:
        water(c, RD - 40, t, a * flood, amp=6, x0=WX0, x1=WX1, fa=0.35, bottom=RD)
        if hole > 0:
            hp_ = skia.Path(); hp_.moveTo(HOLE[0], RD); hp_.lineTo(HOLE[0] + 40, RD + 260 * hole); hp_.lineTo(HOLE[1] - 40, RD + 260 * hole); hp_.lineTo(HOLE[1], RD); hp_.close()
            fill(c, hp_, (8, 36, 84), 0.6 * a * flood)
        for j in range(3):
            ph = (t * 0.9 + j / 3) % 1.0
            arrow(c, WX0 + 40 + 400 * ph, RD - 10, WX0 + 120 + 400 * ph, RD - 10, MUDW, 5, 0.6 * flood * math.sin(ph * math.pi), head=16)

def beams(c, x, y, a=1.0, flip=1):
    p = skia.Path(); p.moveTo(x, y); p.lineTo(x + flip * 700, y - 60); p.lineTo(x + flip * 700, y + 110); p.close()
    fill(c, p, YEL, 0.12 * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # at night, water across the road ahead
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.1, 1.3, k), 520, 1170, t=t); road(c, t)
        x = lerp(100, 260, k); car_side(c, x, RD, 0.75, t); beams(c, x + 240, RD - 90)
        for j in range(4):
            xx = 620 + 110 * j; stroke(c, line((xx, RD - 40), (xx + 60, RD - 40)), YEL, 4, 0.5 + 0.3 * math.sin(t * 3 + j), glow=1.0)
    elif i == 1:                                 # it looks shallow, so you keep going
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.3, 560, 1170, t=t); road(c, t)
        x = lerp(260, 540, k); car_side(c, x, RD, 0.75, t); beams(c, x + 240, RD - 90)
        if x > 380: splash(c, x + 200, RD - 40, (t * 1.5) % 1.0, 0.6)
    elif i == 2:                                 # suddenly the car drops into a hole you could not see
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.4, 700, 1230, t=t, shake=10 * k * (1 - seg(u, 0.5 * d, 0.9 * d))); road(c, t, hole=1.0)
        c.save(); c.translate(lerp(560, 640, k), RD + 140 * k); c.rotate(28 * k); car_side(c, 0, 0, 0.75, t); c.restore()
        splash(c, 820, RD - 40, seg(u, 0.4 * d, 0.8 * d))
    elif i == 3:                                 # running water eats the ground under the asphalt
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        top = 1100
        water(c, top - 140, t, 1.0, amp=8, fa=0.4, bottom=top)
        asp = skia.Path(); asp.addRect(skia.Rect.MakeLTRB(-100, top, W + 100, top + 50)); fill(c, asp, (50, 50, 56)); stroke(c, asp, WHITE, 5, 1.0)
        soil = skia.Path(); soil.moveTo(-100, top + 50); soil.lineTo(300, top + 50)
        soil.quadTo(540, top + 50 + 380 * k, 780, top + 50); soil.lineTo(W + 100, top + 50); soil.lineTo(W + 100, 1800); soil.lineTo(-100, 1800); soil.close()
        fill(c, soil, (60, 46, 30)); stroke(c, soil, SAND, 5, 1.0, glow=0.4)
        for j in range(16):
            q = _R[j]; ph = (t * 0.7 + q[0]) % 1.0
            c.drawCircle(300 + 600 * ph, top + 60 + 300 * k * q[1] * math.sin(ph * math.pi), 7, skia.Paint(AntiAlias=True, Color=col(MUDW, 0.8 * k)))
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            arrow(c, 200 + 600 * ph, top + 120 + 60 * j * k, 280 + 600 * ph, top + 120 + 60 * j * k, MUDW, 6, k * math.sin(ph * math.pi), head=18)
    elif i == 4:                                 # at night the surface mirrors the light, you see nothing below
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        water(c, 1150, t, 1.0, amp=6, fa=0.5, bottom=1700)
        hole = skia.Path(); hole.addOval(skia.Rect.MakeLTRB(540, 1380, 940, 1560)); fill(c, hole, (8, 8, 12), 0.5); stroke(c, hole, RED, 4, 0.15, dash=(12, 10))
        for j in range(4):
            x0 = 80; y0 = 820 + 40 * j; hx = 600 + 70 * j
            stroke(c, line((x0, y0), (hx, 1150)), YEL, 6, 0.9, glow=1.0)
            arrow(c, hx, 1150, hx + 260, 900 + 40 * j, YEL, 6, 0.9, head=18)
        glow_blob(c, 80, 860, 120, YEL, 0.6)
        tx(c, "؟", 740, 1470, 110, RED, seg(u, 0.4 * d, 0.6 * d), 1, maxw=200)
    elif i == 5:                                 # the car can float in seconds
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.2, 620, 1170, t=t); road(c, t, hole=1.0)
        water(c, RD - 40 - 120 * k, t, 1.0, amp=8, x0=-600, x1=W + 600, fa=0.4, bottom=RD)
        c.save(); c.translate(lerp(640, 760, k), RD + 60 - 180 * k + 8 * math.sin(t * 2)); c.rotate(lerp(28, -6, k) + 4 * math.sin(t * 1.5)); car_side(c, 0, 0, 0.75, t, lights=0.4); c.restore()
        arrow(c, 300, RD - 300, 500, RD - 300, MUDW, 8, k, head=24)
    elif i == 6:                                 # one: water on the road: turn back, take another way
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); dark(c)
        rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(330, 400, 750, 1900)); fill(c, rd, (26, 24, 24)); stroke(c, line((330, 400), (330, 1900)), DIM, 5, 1.0); stroke(c, line((750, 400), (750, 1900)), DIM, 5, 1.0)
        wt_ = skia.Path(); wt_.addRect(skia.Rect.MakeLTRB(330, 700, 750, 980)); fill(c, wt_, CYAN, 0.3); stroke(c, wt_, CYAN, 4, 0.8, glow=0.8)
        ang = lerp(-90, 90, k)
        cx_ = 540 + 120 * math.sin(math.radians(lerp(0, 180, k))); cy_ = lerp(1300, 1500, k)
        car_top(c, cx_, cy_, ang, s=0.7)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(420, 1200, 660, 1600), -90, 180)
        stroke(c, p, GREEN, 6, 0.8, glow=0.8, dash=(20, 12), phase=-t * 60)
        check(c, 880, 1500, 50, seg(u, 0.75 * d, 0.95 * d))
    elif i == 7:                                 # two: do not trust that a car crossed before you
        k = smooth(seg(u, 0.0, 0.45 * d)); col_ = seg(u, 0.5 * d, 0.7 * d)
        cam(c, 1.2, 620, 1170, t=t); road(c, t, hole=col_)
        car_side(c, lerp(500, 1300, k), RD, 0.6, t, a=1.0 - seg(u, 0.4 * d, 0.5 * d))
        car_side(c, 200, RD, 0.75, t); beams(c, 440, RD - 90, 0.6)
        xmark(c, 800, 1000, 70, seg(u, 0.6 * d, 0.8 * d), 1.0, w=12)
    elif i == 8:                                 # three: stalled and the water rising: get out to high ground at once
        k = smooth(seg(u, 0.2 * d, 0.9 * d))
        cam(c, 1.1, 560, 1170, t=t); road(c, t, flood=0.0)
        hill = skia.Path(); hill.moveTo(-200, RD); hill.lineTo(120, RD); hill.lineTo(320, 1050); hill.lineTo(-200, 1050); hill.close(); fill(c, hill, (36, 30, 26)); stroke(c, line((120, RD), (320, 1050), (-200, 1050)), SAND, 6, 1.0, glow=0.4)
        car_side(c, 680, RD, 0.75, t, lights=0.2)
        water(c, RD - 40 - 160 * k, t, 1.0, amp=7, x0=150, x1=W + 600, fa=0.4, bottom=RD)
        f = seg(u, 0.25 * d, 0.85 * d)
        x = lerp(520, 140, f); y = RD if x > 220 else lerp(1050, RD, (x - 120) / 100) if x > 120 else 1050
        y = min(RD, max(1050, RD - (220 - x) * 3.5)) if x < 220 else RD
        man(c, x, t, y=y, s=1.2, facing=-1, walk=1.0 if 0 < f < 1 else 0.0)
        check(c, 120, 880, 50, seg(u, 0.85 * d, 1.0 * d))
    elif i == 9:                                 # turn back: do not drown
        k = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(300, 900, 780, 1380), 0, -200 * k)
        stroke(c, p, GREEN, 26, 1.0, glow=1.2)
        if k > 0.95:
            an = math.radians(-200); ex = 540 + 240 * math.cos(an); ey = 1140 + 240 * math.sin(an)
            arrow(c, ex + 10, ey - 40, ex - 4, ey + 30, GREEN, 26, 1.0, head=60)
        water(c, 1560, t, 1.0, amp=8, fa=0.35, bottom=1900)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("بالليل… والطريق عليه مية", -1.0, px=90)
    elif i == 1: C("شكلها ضحلة… فكملت", 0.0, px=100)
    elif i == 2: C("حفرة ما كانتش باينة", 0.0, color=RED, px=100)
    elif i == 3: C("المية بتاكل التراب اللي تحت الأسفلت", 0.0, color=MUDW, px=72)
    elif i == 4: C("مش بتشوف اللي تحته", 0.0, color=YEL, px=100)
    elif i == 5: C("العربية ممكن تعوم في ثواني", 0.0, color=RED, px=86)
    elif i == 6: step(c, u, 1); C("ارجع وخد طريق تاني", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("ما تعتمدش إن في عربية عدّت قبلك", 0.3, color=RED, px=74)
    elif i == 8: step(c, u, 3); C("اطلع منها فورا على مكان عالي", 0.3, color=GREEN, px=80)
    elif i == 9: C("ارجع… ما تغرقش", 0.0, color=GREEN, px=120)


def cfg():
    return cfg_default("water", sfx=[(when(2, 0.15), "boom", 0.14), (when(2, 0.4), "drop", 0.12), (when(7, 0.55), "boom", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s37", cfg=cfg)
