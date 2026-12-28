# -*- coding: utf-8 -*-
"""Physics of Danger daily short J56: a sandstorm on the desert highway. Visibility drops to a few metres in seconds; a
car that slows or stops in the lane is hit by the one behind (it cannot stop in time), and drivers follow the tail
lights ahead even when that car has stopped. Rules ("pull aside, stay alive"): pull right off the road, lights off and
foot off the brake so nobody follows you, stay inside with the belt on, wait for it to pass.
    python fisabil/cine/shorts/s56_sandstorm.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side
from neon_j07 import car_top
from s49_drowsy import face, torso

SCRIPT = os.path.join(HERE, "films", "shorts", "S56_sandstorm.md")
PRE = "FS-P056"; SECTION = {3, 6, 10}
RDY = 1400                                                  # road surface (side views)
DUST = (190, 130, 70)
_R = np.random.default_rng(56).random((80, 4))


def desert(c, t, a=1.0):
    dark(c)
    sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-3000, -2000, 4000, RDY)); fill(c, sk, (40, 30, 24), a)
    dn = skia.Path(); dn.moveTo(-3000, RDY)
    for x in range(-3000, 4001, 100): dn.lineTo(x, RDY - 90 - 60 * math.sin(x * 0.004) - 30 * math.sin(x * 0.011 + 1))
    dn.lineTo(4000, RDY); dn.close(); fill(c, dn, (70, 50, 34), a)
    rd = skia.Path(); rd.addRect(skia.Rect.MakeLTRB(-3000, RDY, 4000, RDY + 2400)); fill(c, rd, (28, 26, 26), a)
    stroke(c, line((-3000, RDY), (4000, RDY)), DIM, 6, a, glow=0.3)
    for k in range(-14, 20): stroke(c, line((k * 220 + 40, RDY + 30), (k * 220 + 140, RDY + 30)), DIM, 4, 0.4 * a, glow=0)


def haze(c, k, t, x0=-3000, x1=4000):
    """Blowing dust: a flat sandy veil plus drifting streaks. k = density 0..1 (drawn in world space)."""
    if k <= 0.01: return
    p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(x0, -3000, x1, 4000)); fill(c, p, DUST, 0.82 * k)
    for j in range(40):
        q = _R[j]; ph = (t * (0.4 + 0.5 * q[0]) + q[1]) % 1.0
        x = lerp(x1, x0, ph); y = 400 + 1600 * q[2]
        stroke(c, line((x, y), (x + 160 + 200 * q[3], y + 10)), (240, 190, 130), 4, 0.45 * k, glow=0.3, core=False)


def tail(c, x, y, a=1.0, r=60):
    if a <= 0.01: return
    glow_blob(c, x, y, r * 2.2, RED, 0.6 * a); c.drawCircle(x, y, r * 0.3, skia.Paint(AntiAlias=True, Color=col(RED, a)))


def side_car(c, x, t, s=0.7, lights=1.0, tl=1.0):
    car_side(c, x, RDY, s, t, lights=lights)
    tail(c, x - 335 * 1.16 * s, RDY - 150 * 1.16 * s, tl)


def top_road(c, t, a=1.0):
    dark(c)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(-200, 0, W + 200, H)); fill(c, g, (70, 50, 34), a)
    r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(200, -200, 700, H + 200)); fill(c, r, (30, 28, 28), a)
    stroke(c, line((200, -200), (200, H + 200)), WHITE, 6, a, glow=0.3); stroke(c, line((700, -200), (700, H + 200)), WHITE, 6, a, glow=0.3)
    for k in range(-2, 14): stroke(c, line((450, k * 180 + (t * 400) % 180), (450, k * 180 + 90 + (t * 400) % 180)), DIM, 6, 0.6 * a, glow=0)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # on the desert highway, and the dust shut everything out
        k = smooth(seg(u, 0.1 * d, 0.95 * d))
        cam(c, 0.7, 600, 1250, t=t); desert(c, t)
        wall_x = lerp(2200, 300, k)
        side_car(c, 400 + 80 * u, t)
        wp = skia.Path(); wp.moveTo(wall_x, RDY + 400)
        for m in range(13): wp.lineTo(wall_x - 140 * math.sin(m * 0.9 + t), RDY + 400 - m * 140)
        wp.lineTo(4000, -1000); wp.lineTo(4000, RDY + 400); wp.close()
        fill(c, wp, DUST, 0.9); stroke(c, wp, (240, 190, 130), 6, 0.7, glow=0.6)
        haze(c, 0.5 * k, t)
    elif i == 1:                                 # you can't see five metres in front of you
        k = seg(u, 0.0, 0.6 * d)
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        for m in range(8):
            ph = (t * 1.0 + m / 8) % 1.0; y = lerp(900, 1700, ph * ph)
            stroke(c, line((CX - 6 - 40 * ph, y), (CX - 6 - 40 * ph, y + 50 * ph)), WHITE, 6 + 10 * ph, 0.8 * ph, glow=0.6)
        haze(c, 0.6 + 0.35 * k, t)
        stroke(c, line((-100, 1500), (W + 100, 1500)), WHITE, 6, 0.6, glow=0.2)
        stroke(c, line((300, 1560), (780, 1560)), YEL, 6, seg(u, 0.4 * d, 0.6 * d), glow=0.8)
        for xx in (300, 780): stroke(c, line((xx, 1530), (xx, 1590)), YEL, 6, seg(u, 0.4 * d, 0.6 * d), glow=0.8)
        text(c, ar_num(5) + " متر", CX, 1660, 90, YEL, seg(u, 0.4 * d, 0.6 * d), maxw=500)
        stroke(c, line((-50, 1800), (W + 50, 1800)), DIM, 30, 1.0, glow=0)
    elif i == 2:                                 # you slowed in the middle of the road, and the car behind can't see you
        k = seg(u, 0.0, 0.9 * d)
        cam(c, 0.62, 700, 1250, t=t, shake=0.8 * seg(u, 0.85 * d, 0.95 * d)); desert(c, t)
        side_car(c, 1100, t, tl=0.6)
        xb = lerp(-900, 540, k)
        side_car(c, xb, t, lights=1.0)
        haze(c, 0.78, t)
        glow_blob(c, 900, RDY - 120, 260, RED, 0.6 * seg(u, 0.85 * d, 0.9 * d))
    elif i == 3:                                 # dust shuts the view down in seconds
        k = smooth(seg(u, 0.05 * d, 0.85 * d))
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        L = lerp(820, 30, k)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(240, 1060, 240 + L * 0.85, 1140), 20, 20); fill(c, b, YEL, 0.5); stroke(c, b, YEL, 6, 1.0, glow=1.0)
        stroke(c, line((240, 1000), (240, 1200)), WHITE, 6, 1.0, glow=0.3)
        car_top(c, 140, 1100, 0, s=0.5)
        ring(c, CX, 1520, 110, k, None, RED)
        haze(c, 0.25 * k, t)
    elif i == 4:                                 # the car behind keeps its speed and can't brake in time
        k = seg(u, 0.1 * d, 0.9 * d)
        cam(c, 0.62, 700, 1250, t=t); desert(c, t)
        side_car(c, 1250, t, tl=0.6)
        xb = lerp(-300, 200, k); side_car(c, xb, t)
        stroke(c, line((xb + 260, RDY + 200), (xb + 260 + 1350, RDY + 200)), RED, 8, seg(u, 0.3 * d, 0.5 * d), glow=0.9)
        for xx in (xb + 260, xb + 260 + 1350): stroke(c, line((xx, RDY + 160), (xx, RDY + 240)), RED, 8, seg(u, 0.3 * d, 0.5 * d), glow=0.9)
        stroke(c, line((xb + 260, RDY + 330), (1250 - 335 * 0.81, RDY + 330)), GREEN, 8, seg(u, 0.5 * d, 0.7 * d), glow=0.9)
        haze(c, 0.55, t)
    elif i == 5:                                 # every driver follows the lights ahead, even when that car has stopped
        k = seg(u, 0.0, d)
        cam(c, 0.55, 800, 1250, t=t); desert(c, t)
        haze(c, 0.85, t)
        tail(c, 1500, RDY - 120, 1.0, r=70)
        for j in range(3):
            xx = lerp(-900 + 500 * j, 600 + 300 * j, k * 0.6)
            glow_blob(c, xx + 280, RDY - 120, 160, (255, 230, 150), 0.7)
            arrow(c, xx + 380, RDY - 120, xx + 600, RDY - 120, YEL, 7, 0.8, head=20)
    elif i == 6:                                 # one: pull right off the road, to the right
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 1.0, CX, 1060, t=t); top_road(c, t)
        x = lerp(570, 900, k); y = lerp(1500, 1050, k); ang = -90 + 40 * math.sin(k * math.pi)
        car_top(c, x, y, ang, s=0.9)
        check(c, 900, 1500, 50, seg(u, 0.8 * d, 0.95 * d))
        haze(c, 0.35, t, -200, W + 200)
    elif i == 7:                                 # two: lights off, foot off the brake, so nobody follows you
        k = smooth(seg(u, 0.15 * d, 0.5 * d))
        cam(c, 1.0, CX, 1060, t=t); top_road(c, t)
        car_top(c, 900, 1050, -90, s=0.9)
        tail(c, 870, 1050 + 160, 1 - k, r=40); tail(c, 930, 1050 + 160, 1 - k, r=40)
        yb = lerp(2000, 720, seg(u, 0.4 * d, d)); car_top(c, 450, yb, -90, s=0.9)
        haze(c, 0.35, t, -200, W + 200)
        check(c, 900, 1500, 50, seg(u, 0.75 * d, 0.92 * d))
    elif i == 8:                                 # three: stay in the car, belt on
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        torso(c, CX, 1080, 170); face(c, CX, 1080, 170, t, lid=0.0)
        stroke(c, line((CX + 230, 1250), (lerp(CX + 230, CX - 220, k), lerp(1250, 1700, k))), GREEN, 26, 1.0, glow=1.0)
        haze(c, 0.35, t)
        check(c, 860, 1500, 50, seg(u, 0.7 * d, 0.9 * d))
    elif i == 9:                                 # and wait until the storm has passed
        k = seg(u, 0.1 * d, 0.95 * d)
        cam(c, 0.7, 600, 1250, t=t); desert(c, t)
        side_car(c, 600, t, lights=0.2, tl=0.0)
        haze(c, 0.8 * (1 - smooth(k)), t)
        ring(c, 600, 700, 160, k, None, CYAN)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i in (1, 2, 4, 5, 6, 7, 8):                           # quiet band behind the caption: no road line or dust colour under the words
        c.drawRect(skia.Rect.MakeLTRB(0, 0, W, 560), skia.Paint(Shader=skia.GradientShader.MakeLinear(
            [(0, 0), (0, 560)], [col((12, 10, 10), 0.9), col((12, 10, 10), 0.9), col((12, 10, 10), 0.0)], [0.0, 0.72, 1.0])))
    if i == 0: C("والتراب قفل الدنيا", -1.0, px=104)
    elif i == 1: C("مش شايف قدامك ٥ متر", 0.0, px=100)
    elif i == 2: C("هديت… واللي وراك مش شايفك", 0.0, color=RED, px=88)
    elif i == 3: C("التراب بيقفل الرؤية في ثواني", 0.0, color=YEL, px=86)
    elif i == 4: C("اللي وراك مش هيلحق يفرمل", 0.0, color=RED, px=90)
    elif i == 5: C("كل سواق بيمشي ورا النور اللي قدامه", 0.0, color=YEL, px=76)
    elif i == 6: step(c, u, 1); C("اطلع خالص برا الطريق", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("اطفي النور… وشيل رجلك من الفرامل", 0.3, color=GREEN, px=78)
    elif i == 8: step(c, u, 3); C("خليك في العربية… والحزام عليك", 0.3, color=GREEN, px=84)
    elif i == 9: C("واستنى لحد ما العاصفة تعدي", 0.0, color=CYAN, px=88)


def cfg():
    return cfg_default("tense", sfx=[(when(2, 0.86), "boom", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s56", cfg=cfg)
