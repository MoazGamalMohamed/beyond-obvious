# -*- coding: utf-8 -*-
"""Physics of Danger daily short J31: camping in a wadi bed. Rain on far mountains runs off hard desert ground, the
side valleys join, and a flash flood arrives in minutes under a clear sky.
    python fisabil/cine/shorts/s31_wadi.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
import neon as N
from neon_j04 import fire
from s14_jumpstart import car_side

SCRIPT = os.path.join(HERE, "films", "shorts", "S31_wadi_flood.md")
PRE = "FS-P031"; SECTION = {3, 6, 10}
MUDW = (190, 150, 90)                                       # muddy flood water
BANKY = 1000                                                # top of the wadi sides
_R = np.random.default_rng(31).random((80, 4))


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def wadi(c, t, a=1.0, lvl=0.0):
    """Cross-section: sand bed at FL, rock sides rising to BANKY. lvl 0..1 = flood water height in the bed."""
    dark(c); sky(c, t, 0.8)
    for sg, edge in ((-1, 230), (1, 850)):
        far = sg * 3000 + CX
        p = skia.Path(); p.moveTo(far, BANKY); p.lineTo(edge + sg * 90, BANKY); p.lineTo(edge, FL); p.lineTo(edge, H + 600); p.lineTo(far, H + 600); p.close()
        fill(c, p, (36, 30, 26), a); stroke(c, line((far, BANKY), (edge + sg * 90, BANKY), (edge, FL)), SAND, 6, a, glow=0.5)
    floor(c, FL, a)
    stroke(c, line((230, FL), (850, FL)), SAND, 6, a, glow=0.5)
    if lvl > 0:
        wy = lerp(FL, BANKY + 40, lvl)
        p = skia.Path(); p.moveTo(170 + 90 * (FL - wy) / (FL - BANKY) * 0 - 10, wy)
        water(c, wy, t, a, amp=10, x0=60, x1=1020, fa=0.5, bottom=FL)
        for j in range(5):
            ph = (t * 1.2 + j / 5) % 1.0
            arrow(c, 120 + 800 * ph, wy + 40 + 30 * (j % 3), 200 + 800 * ph, wy + 40 + 30 * (j % 3), MUDW, 6, math.sin(ph * math.pi), head=18)

def tent(c, x, y, s=1.0, a=1.0, tilt=0.0):
    c.save(); c.translate(x, y); c.rotate(tilt); c.scale(s, s)
    p = skia.Path(); p.moveTo(-150, 0); p.lineTo(0, -190); p.lineTo(150, 0); p.close()
    fill(c, p, (40, 34, 22), a); stroke(c, p, ORANGE, 7, a, glow=0.7)
    d = skia.Path(); d.moveTo(-40, 0); d.lineTo(0, -100); d.lineTo(40, 0); stroke(c, d, ORANGE, 4, a)
    c.restore()

def campfire(c, x, y, t, a=1.0, k=1.0):
    for j in range(3): stroke(c, line((x - 50 + 20 * j, y), (x + 30 - 20 * j, y - 20)), (150, 110, 70), 8, a)
    fire(c, x, y - 10, 80 * k, 110 * k, t, a)

def camper(c, x, t, s=1.3, a=1.0, **kw):
    man(c, x, t, y=FL, s=s, a=a, **kw)

def roar(c, x, y, t, a=1.0, sg=-1):
    for j in range(4):
        ph = (t * 1.3 + j / 4) % 1.0; r = 60 + 260 * ph
        p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(x - r, y - r, x + r, y + r), 140 if sg < 0 else -40, 80)
        stroke(c, p, MUDW, 6, a * (1 - ph), glow=0.8)

def mountains(c, t, a=1.0, y=1150, x0=-200):
    p = skia.Path(); p.moveTo(x0, y)
    for k_, (dx, dy) in enumerate(((150, -300), (300, -120), (480, -420), (650, -160), (800, -260), (1000, 0))):
        p.lineTo(x0 + dx, y + dy)
    stroke(c, p, DIM, 6, a, glow=0.3)

def flood_front(c, t, x, y=FL, h=300, a=1.0):
    """A muddy wall of water travelling to +x, front at x."""
    p = skia.Path(); p.moveTo(-600, y)
    p.lineTo(-600, y - h)
    for m in range(0, 40):
        xx = -600 + (x + 600) * m / 39
        p.lineTo(xx, y - h + 14 * math.sin(xx * 0.03 - t * 9))
    p.cubicTo(x + 60, y - h * 0.9, x + 80, y - h * 0.3, x + 30, y); p.close()
    fill(c, p, MUDW, 0.35 * a); stroke(c, p, MUDW, 7, a, glow=1.0)
    for j in range(14):                                     # spray off the front
        q = _R[j]; ph = (t * 1.4 + q[0]) % 1.0
        c.drawCircle(x + 40 + 140 * ph * q[1], y - h + 60 - 160 * ph + 260 * ph * ph, 6 + 6 * q[2], skia.Paint(AntiAlias=True, Color=col(MUDW, a * (1 - ph))))


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a tent and a fire in the middle of the wadi, the sky clear
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.25, 1.45, k), CX, 1230, t=t); wadi(c, t)
        tent(c, 380, FL, 1.0); campfire(c, 640, FL, t)
        camper(c, 790, t, facing=-1, hands=(None, at(790, -1, 60, -80, s=1.3)))
        glow_blob(c, 640, FL - 60, 200, ORANGE, 0.3)
    elif i == 1:                                 # suddenly, a roar from far away
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.3, CX, 1230, t=t); wadi(c, t)
        tent(c, 380, FL, 1.0); campfire(c, 640, FL, t)
        camper(c, 790, t, facing=-1, gaze=-0.5 * k, fear=0.6 * k, lean=-6 * k)
        roar(c, 60, 1100, t, a=k, sg=1)
    elif i == 2:                                 # a flood: rain fell on a mountain you never saw
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1100, t=t); dark(c); sky(c, t, 0.6)
        mountains(c, t, x0=-140, y=1180)
        N.cloud(c, 300, 760, t, s=1.1); N.rain(c, t, 0.9, x0=80, x1=560, top=840)
        floor(c, FL)
        tent(c, 860, FL, 0.6); campfire(c, 1000, FL, t, k=0.6)
        flood_front(c, t, lerp(-100, 700, ein(k)), h=280)
    elif i == 3:                                 # desert ground does not soak the rain up fast
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        gr = skia.Path(); gr.addRect(skia.Rect.MakeLTRB(-100, 1300, W + 100, H + 200)); fill(c, gr, (46, 38, 28)); stroke(c, line((-100, 1300), (W + 100, 1300)), SAND, 7, 1.0, glow=0.6)
        for m in range(6): stroke(c, line((-100, 1360 + 60 * m), (W + 100, 1360 + 60 * m)), SAND, 2, 0.25, glow=0)
        for j in range(18):
            q = _R[j]; ph = (t * 1.2 + q[0]) % 1.0; x = 60 + 960 * q[1]
            if ph < 0.6:
                y = lerp(700, 1290, ph / 0.6); stroke(c, line((x, y), (x - 6, y + 34)), CYAN, 4, 0.8, glow=0.5)
            else:
                pp = (ph - 0.6) / 0.4; c.drawCircle(x + 30 * pp, 1290 - 40 * math.sin(pp * math.pi), 6, skia.Paint(AntiAlias=True, Color=col(CYAN, 1 - pp)))
        for j in range(4):
            ph = (t * 0.9 + j / 4) % 1.0
            arrow(c, -40 + 1100 * ph, 1270, 60 + 1100 * ph, 1270, CYAN, 9, math.sin(ph * math.pi), head=26)
        stroke(c, line((CX, 1310), (CX, 1340)), CYAN, 6, 0.6, glow=0.6)
    elif i == 4:                                 # all the side valleys pour into one
        k = seg(u, 0.0, 0.9 * d)
        cam(c, 1.0, CX, 1050, t=t); dark(c)
        trunk = [(CX, 1750), (CX - 20, 1450), (CX + 30, 1200), (CX - 10, 950), (CX + 20, 700)]
        branches = [((CX - 20, 1450), (160, 1250), (60, 1050)), ((CX + 30, 1200), (850, 1000), (1000, 820)),
                    ((CX - 10, 950), (300, 780), (180, 600)), ((CX + 20, 700), (780, 560), (900, 460)), ((CX + 30, 1200), (260, 1060), (120, 900))]
        stroke(c, line(*trunk), SAND, 16, 1.0, glow=0.5)
        for b in branches: stroke(c, line(*b[::-1]), SAND, 9, 0.8, glow=0.4)
        for j, b in enumerate(branches):
            pts = list(b[::-1])
            for m in range(4):
                f = (t * 0.6 + m / 4 + j * 0.13) % 1.0
                seg_i = 0 if f < 0.5 else 1; ff = (f % 0.5) * 2
                p = mix(pts[seg_i], pts[seg_i + 1], ff)
                c.drawCircle(p[0], p[1], 10, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.9 * k)))
        for m in range(8):
            f = (t * 0.6 + m / 8) % 1.0; seg_i = int(f * 4); ff = f * 4 - seg_i
            p = mix(trunk[4 - seg_i], trunk[3 - seg_i], ff)
            c.drawCircle(p[0], p[1], 16, skia.Paint(AntiAlias=True, Color=col(MUDW, k)))
        tent(c, CX + 120, 1640, 0.45); glow_blob(c, CX, 1700, 180, RED, 0.4 * k)
    elif i == 5:                                 # it reaches you in minutes, as fast as a car
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        fx = lerp(-200, 760, k)
        flood_front(c, t, fx, h=260)
        car_side(c, fx + 220, FL + 120, 0.55, t, lights=1.0)
        for j in range(4): stroke(c, line((fx - 40 - 50 * j, FL + 10 + 25 * j), (fx + 60 - 50 * j, FL + 10 + 25 * j)), WHITE, 4, 0.6, glow=0.5)
        tent(c, 900, FL, 0.6)
        clk = (850, 830)
        fill(c, circle(*clk, 100), (16, 16, 22)); stroke(c, circle(*clk, 100), WHITE, 6, 1.0)
        an = math.radians(-90 + 360 * 5 * k)
        stroke(c, line(clk, (clk[0] + 75 * math.cos(an), clk[1] + 75 * math.sin(an))), RED, 8, 1.0, glow=1.0)
    elif i == 6:                                 # one: never camp in the bed, camp up high
        k = smooth(seg(u, 0.4 * d, 0.9 * d))
        cam(c, 1.0, CX, 1180, t=t); wadi(c, t, lvl=0.0)
        tent(c, 540, FL, 0.8, a=1.0 - 0.6 * k)
        xmark(c, 540, FL - 260, 70, seg(u, 0.1 * d, 0.35 * d), 1.0, w=12)
        tent(c, 990, BANKY, 0.5, a=k)
        check(c, 870, BANKY - 70, 50, seg(u, 0.7 * d, 0.95 * d))
        arrow(c, 640, FL - 120, 900, BANKY + 40, GREEN, 10, seg(u, 0.3 * d, 0.5 * d), head=28)
    elif i == 7:                                 # two: a roar or rising water: climb the side at once
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1180, t=t); wadi(c, t, lvl=0.55 * seg(u, 0.0, d))
        roar(c, 1020, 1080, t, a=0.8, sg=-1)
        sx = lerp(420, 100, k); sy = lerp(FL, BANKY, clamp(k * 1.1))
        figure(c, (sx, sy - LEG * 1.3), 1.3, t, 1.0, facing=-1, lean=lerp(25, 0, seg(k, 0.85, 1.0)), arm_len=50,
               feet=feetw(sx, t, 0.9 if k < 1 else 0.0, y=sy, s=1.3), hands=(point((sx, sy - LEG * 1.3), 1.3, -1, 25, 80, -60), None))
        arrow(c, 440, FL - 380, 180, BANKY - 160, GREEN, 9, seg(u, 0.0, 0.2 * d), head=26)
    elif i == 8:                                 # three: never cross running water, by car or on foot
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.5); floor(c, FL)
        water(c, FL - 30, t, 1.0, amp=8, x0=380, x1=W + 300, fa=0.5, bottom=FL + 40)
        for j in range(4):
            ph = (t * 1.2 + j / 4) % 1.0
            arrow(c, 420 + 600 * ph, FL - 10, 500 + 600 * ph, FL - 10, MUDW, 6, math.sin(ph * math.pi), head=18)
        car_side(c, 200, FL, 0.55, t)
        man(c, 360, t, s=1.2, facing=1)
        xmark(c, 700, 1080, 90, seg(u, 0.2 * d, 0.45 * d), 1.0, w=14)
        arrow(c, 300, 1250, 120, 1250, GREEN, 9, seg(u, 0.5 * d, 0.7 * d), head=26)
    elif i == 9:                                 # a hand-span of running water can carry a car away
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        wy = FL - 80
        water(c, wy, t, 1.0, amp=10, fa=0.55, bottom=FL + 40)
        car_side(c, lerp(380, 700, k), FL - 60 * k, 0.85, t, flip=1)
        c.save(); c.translate(0, 0)
        stroke(c, line((90, wy), (90, FL)), YEL, 6, 1.0, glow=0.8); stroke(c, line((60, wy), (120, wy)), YEL, 6, 1.0); stroke(c, line((60, FL), (120, FL)), YEL, 6, 1.0)
        palm_y = (wy + FL) / 2
        tx(c, "شبر", 200, palm_y, 56, YEL, 1.0, 1, maxw=200)
        c.restore()
        for j in range(3): arrow(c, 120 + 140 * j, FL - 130, 200 + 140 * j, FL - 130, MUDW, 7, 0.8, head=20)
        arrow(c, lerp(380, 700, k) - 20, FL - 380, lerp(380, 700, k) + 160, FL - 380, RED, 9, seg(u, 0.3 * d, 0.5 * d), head=26)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("خيمة ونار في قلب الوادي", -1.0, px=92)
    elif i == 1: C("صوت هدير جاي من بعيد", 0.0, color=ORANGE, px=94)
    elif i == 2: C("سيل… مطر على جبل ما شفتهوش", 0.0, color=RED, px=82)
    elif i == 3: C("أرض الصحرا مش بتشرب المطر", 0.0, color=CYAN, px=84)
    elif i == 4: C("كل الوديان تصب في وادي واحد", 0.0, color=ORANGE, px=80)
    elif i == 5: C("توصل لك في دقايق", 0.0, color=RED, px=104)
    elif i == 6: step(c, u, 1); C("خيم على مكان عالي", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("اطلع على الجنب فورا", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("ما تعدّيش مية جارية", 0.3, color=RED, px=96)
    elif i == 9: C("شبر مية جارية… يشيل عربية", 0.0, color=RED, px=86)


def cfg():
    return cfg_default("quake", sfx=[(when(1, 0.1), "rise", 0.06), (when(2, 0.6), "boom", 0.10), (when(5, 0.0), "rise", 0.05)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s31", cfg=cfg)
