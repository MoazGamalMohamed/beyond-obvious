# -*- coding: utf-8 -*-
"""Physics of Danger daily short J29: heatstroke. Sweat cools by evaporation; when it stops, core heat passes 40 C.
    python fisabil/cine/shorts/s29_heatstroke.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s12_fryer import thermo

SCRIPT = os.path.join(HERE, "films", "shorts", "S29_heatstroke.md")
PRE = "FS-P029"; SECTION = {3, 6, 10}
HEAT = (255, 140, 60); ICE = (150, 220, 255)
_R = np.random.default_rng(29).random((80, 4))


def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def sun(c, x, y, t, a=1.0, r=90):
    glow_blob(c, x, y, r * 3, ORANGE, 0.5 * a); stroke(c, circle(x, y, r), YEL, 10, a, glow=1.2)
    for j in range(10):
        an = math.radians(j * 36 + t * 15)
        stroke(c, line((x + (r + 25) * math.cos(an), y + (r + 25) * math.sin(an)), (x + (r + 65) * math.cos(an), y + (r + 65) * math.sin(an))), YEL, 7, a)

def street(c, t, a=1.0, haze=1.0):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([(0, 400), (0, FL)], [col((50, 30, 20)), col((16, 12, 12))])))
    floor(c, FL, a)
    for j in range(5):                                       # heat shimmer over the ground
        y = FL - 30 - 26 * j; p = skia.Path(); p.moveTo(-100, y)
        for m in range(1, 30): p.lineTo(-100 + m * 45, y + 6 * math.sin(m * 0.9 + t * 4 + j))
        stroke(c, p, HEAT, 3, 0.25 * haze * a, glow=0.6, core=False)

def brain(c, x, y, s, heat=0.0, a=1.0, t=0.0):
    col_ = lerp_c((255, 170, 200), RED, heat)
    p = skia.Path(); p.moveTo(x - 150 * s, y + 40 * s)
    p.cubicTo(x - 200 * s, y - 80 * s, x - 90 * s, y - 170 * s, x, y - 130 * s)
    p.cubicTo(x + 90 * s, y - 170 * s, x + 200 * s, y - 80 * s, x + 150 * s, y + 40 * s)
    p.cubicTo(x + 110 * s, y + 110 * s, x - 110 * s, y + 110 * s, x - 150 * s, y + 40 * s); p.close()
    fill(c, p, col_, (0.12 + 0.3 * heat) * a); stroke(c, p, col_, 7, a, glow=0.7 + heat)
    stroke(c, line((x, y - 130 * s), (x, y + 80 * s)), col_, 5, 0.8 * a)
    for sg in (-1, 1):
        for m in range(3):
            q = skia.Path(); q.moveTo(x + sg * 30 * s, y - (90 - 50 * m) * s)
            q.quadTo(x + sg * 90 * s, y - (120 - 50 * m) * s, x + sg * 130 * s, y - (60 - 50 * m) * s); stroke(c, q, col_, 4, 0.8 * a)
    if heat > 0: glow_blob(c, x, y - 30 * s, 260 * s, RED, 0.45 * heat * a * (0.8 + 0.2 * math.sin(t * 6)))

def hero(c, x, t, a=1.0, sway=0.0, red=0.0, **kw):
    ln = sway * 9 * math.sin(t * 2.2)
    man(c, x, t, a=a, lean=ln, red=red, **kw)

def drop(c, x, y, r, a=1.0, color=CYAN):
    p = skia.Path(); p.moveTo(x, y - 1.8 * r); p.quadTo(x + r * 1.2, y - 0.2 * r, x, y + r); p.quadTo(x - r * 1.2, y - 0.2 * r, x, y - 1.8 * r)
    fill(c, p, color, 0.3 * a); stroke(c, p, color, 4, a, glow=0.8)

def ice(c, x, y, s=1.0, a=1.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 40 * s, y - 30 * s, x + 40 * s, y + 30 * s), 12 * s, 12 * s)
    fill(c, p, ICE, 0.3 * a); stroke(c, p, ICE, 5, a, glow=1.0)

def tree(c, x, y, a=1.0):
    stroke(c, line((x, y), (x, y - 380)), (150, 110, 70), 18, a, glow=0.3)
    for j, (dx, dy, r) in enumerate(((0, -480, 170), (-130, -400, 120), (130, -400, 120))):
        stroke(c, circle(x + dx, y + dy, r), GREEN, 7, a, glow=0.8)

def fan(c, x, y, t, a=1.0, s=1.0):
    stroke(c, circle(x, y, 110 * s), WHITE, 5, a)
    for j in range(3):
        an = t * 12 + j * 2.094
        p = skia.Path(); p.moveTo(x, y); p.quadTo(x + 90 * s * math.cos(an + 0.5), y + 90 * s * math.sin(an + 0.5), x + 95 * s * math.cos(an), y + 95 * s * math.sin(an)); p.close()
        fill(c, p, WHITE, 0.4 * a); stroke(c, p, WHITE, 4, a)
    stroke(c, line((x, y + 110 * s), (x, y + 300 * s)), WHITE, 6, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # standing in the sun since morning, the world starts to spin
        k = smooth(seg(u, 0.3 * d, d))
        cam(c, lerp(1.3, 1.6, k), CX, 1180, t=t); street(c, t)
        c.save(); c.translate(CX, 1100); c.rotate(14 * k * math.sin(t * 1.8)); c.translate(-CX, -1100)
        sun(c, 800, 900, t); c.restore()
        hero(c, 480, t, sway=k, fear=0.3 * k, eyes=1 - 0.4 * k)
        for j in range(4):                       # dizzy stars round his head
            an = t * 3 + j * 1.57; hd = at(480, 1, 0, -193)
            c.drawCircle(hd[0] + 90 * math.cos(an), hd[1] - 70 + 26 * math.sin(an), 8, skia.Paint(AntiAlias=True, Color=col(YEL, k)))
    elif i == 1:                                 # your friend talks to you and you cannot follow
        cam(c, 1.4, CX, 1160, t=t); street(c, t)
        hero(c, 380, t, sway=0.8, facing=1, eyes=0.6, gaze=-0.2)
        man(c, 760, t, facing=-1, hands=(None, at(760, -1, 60, -120)))
        bx, by = 650, 920
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(bx - 170, by - 70, bx + 170, by + 70), 40, 40); fill(c, b, (20, 20, 28), 0.9); stroke(c, b, WHITE, 5, 1.0)
        for m in range(3):
            p = skia.Path(); p.moveTo(bx - 120, by - 30 + 30 * m)
            for q in range(1, 12): p.lineTo(bx - 120 + 22 * q, by - 30 + 30 * m + 9 * math.sin(q * 2.3 + t * 9 + m))
            stroke(c, p, DIM, 4, 0.9, glow=0.3)
        hd = at(380, 1, 0, -193)
        tx(c, "؟", hd[0] - 90, hd[1] - 60, 120, YEL, seg(u, 0.3 * d, 0.5 * d), 1, maxw=200)
    elif i == 2:                                 # it is not tiredness: the brain is heating up
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        hd = (CX, 1080)
        stroke(c, circle(*hd, 330), WHITE, 6, 0.7)
        brain(c, CX, 1110, 1.4, heat=k, t=t)
        for j in range(5):
            ph = (t * 0.8 + j / 5) % 1.0
            stroke(c, line((CX - 260 + 130 * j, 700 - 120 * ph), (CX - 250 + 130 * j, 660 - 120 * ph)), HEAT, 6, k * math.sin(ph * math.pi), glow=1.0)
    elif i == 3:                                 # sweat evaporates and carries the heat away
        cam(c, 1.0, CX, 960, t=t); dark(c)
        sk = skia.Path(); sk.moveTo(-100, 1350)
        for m in range(1, 14): sk.lineTo(-100 + 100 * m, 1350 + 10 * math.sin(m * 1.3))
        sk.lineTo(W + 100, H + 300); sk.lineTo(-100, H + 300); sk.close()
        fill(c, sk, (60, 40, 36), 0.6); stroke(c, line(*[(-100 + 100 * m, 1350 + 10 * math.sin(m * 1.3)) for m in range(14)]), (255, 190, 160), 6, 1.0)
        for j in range(6):
            x = 140 + 160 * j; ph = (t * 0.6 + j / 6) % 1.0
            if ph < 0.4: drop(c, x, 1310, 40, 1.0 - ph)
            else:
                pp = (ph - 0.4) / 0.6
                for m in range(4): c.drawCircle(x + 30 * math.sin(pp * 8 + m), 1300 - 600 * pp - 50 * m, 12, skia.Paint(AntiAlias=True, Color=col(CYAN, 0.8 * (1 - pp))))
                arrow(c, x + 55, 1260 - 500 * pp, x + 55, 1170 - 500 * pp, HEAT, 9, 1 - pp, head=26)
    elif i == 4:                                 # too hot, or no water left in the body: the cooling stops
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(-100, 1350, W + 100, H + 300)); fill(c, sk, (60, 40, 36), 0.6)
        stroke(c, line((-100, 1350), (W + 100, 1350)), (255, 190, 160), 6, 1.0)
        for j in range(4):
            x = 140 + 160 * j
            drop(c, x, 1310, 40 * (1 - k) + 6, 1.0 - k)
        tank = (860, 1150)
        tb = skia.Path(); tb.addRoundRect(skia.Rect.MakeLTRB(tank[0] - 90, tank[1] - 260, tank[0] + 90, tank[1] + 60), 30, 30); stroke(c, tb, WHITE, 6, 1.0)
        lv = lerp(tank[1] - 230, tank[1] + 40, k)
        c.drawRect(skia.Rect.MakeLTRB(tank[0] - 70, lv, tank[0] + 70, tank[1] + 40), skia.Paint(Color=col(CYAN, 0.6)))
        drop(c, tank[0], tank[1] - 340, 30)
        glow_blob(c, 400, 1340, 320, RED, 0.4 * k)
        xmark(c, 400, 1050, 90, seg(u, 0.6 * d, 0.85 * d), 1.0, w=14)
    elif i == 5:                                 # body heat passes 40 degrees and the brain is harmed
        k = smooth(seg(u, 0.05 * d, 0.8 * d))
        cam(c, 1.0, CX, 960, t=t); dark(c)
        brain(c, 400, 1150, 1.0, heat=seg(k, 0.5, 1.0), t=t)
        thermo(c, 860, 1400, 640, 0.25 + 0.7 * k, "°" + ar_num(int(lerp(37, 41, k))), lerp_c(YEL, RED, seg(k, 0.4, 1.0)))
        y40 = 1400 - (640 - 30) * (0.25 + 0.7 * 0.75)
        stroke(c, line((760, y40), (960, y40)), RED, 4, 0.8, glow=0.8, dash=(16, 10))
    elif i == 6:                                 # one: call an ambulance, and get him into the shade at once
        k = smooth(seg(u, 0.3 * d, 0.95 * d))
        cam(c, 1.2, CX, 1180, t=t); street(c, t)
        tree(c, 300, FL)
        sh = skia.Path(); sh.addOval(skia.Rect.MakeLTRB(100, FL - 30, 520, FL + 30)); fill(c, sh, (10, 30, 20), 0.8)
        x = lerp(780, 400, k)
        man(c, x + 160, t, facing=-1, walk=1.0 if 0 < k < 1 else 0.0, hands=(at(x + 160, -1, 70, -120), at(x + 160, -1, -6, -196)))
        hero(c, x - 20, t, facing=-1, eyes=0.4, red=0.6, walk=0.6 if 0 < k < 1 else 0.0, hands=(None, None))
        ph = at(x + 160, -1, -6, -196)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(ph[0] - 18, ph[1] - 34, ph[0] + 18, ph[1] + 34), 8, 8); fill(c, p, WHITE, 0.9)
        for j in range(3):
            stroke(c, circle(ph[0], ph[1], 40 + 20 * ((t * 2 + j / 3) % 1.0) * 2), GREEN, 3, 0.5 * (1 - (t * 2 + j / 3) % 1.0))
    elif i == 7:                                 # two: cool him fast: cold water on the skin, air on him
        cam(c, 1.0, CX, 1100, t=t); dark(c); floor(c, FL)
        hp = (CX - 40, FL - 34 * 1.8)
        figure(c, hp, 1.8, t, 1.0, facing=1, lean=88, arm_len=52, leg_len=34, eyes=0.5, red=0.4,
               feet=((hp[0] - 260, FL - 8), (hp[0] - 250, FL - 4)), hands=((hp[0] + 40, FL - 10), (hp[0] + 60, FL - 30)))
        bx = 620; by = 1040
        cup = skia.Path(); cup.moveTo(bx - 50, by - 60); cup.lineTo(bx - 40, by + 50); cup.lineTo(bx + 40, by + 50); cup.lineTo(bx + 50, by - 60)
        c.save(); c.translate(bx, by); c.rotate(110); c.translate(-bx, -by); stroke(c, cup, WHITE, 6, 1.0); c.restore()
        for j in range(10):
            ph = (t * 2 + j / 10) % 1.0
            c.drawCircle(bx + 60 - 20 * ph, by + 40 + 300 * ph, 8, skia.Paint(AntiAlias=True, Color=col(CYAN, 1 - 0.5 * ph)))
        fan(c, 900, FL - 520, t)
        for j in range(3):
            ph = (t * 1.5 + j / 3) % 1.0
            arrow(c, 780 - 300 * ph, FL - 520 + 80 * j - 80, 720 - 300 * ph, FL - 500 + 80 * j - 80, ICE, 6, math.sin(ph * math.pi), head=18)
    elif i == 8:                                 # three: ice at the neck and under the armpits
        k = seg(u, 0.1 * d, 0.7 * d)
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        s = 2.6; hp = (CX, 1620 - LEG * s)
        figure(c, hp, s, t, 1.0, facing=1, eyes=0.6, red=0.4 * (1 - k), arm_len=50,
               hands=(point(hp, s, 1, 0, -60, -20), point(hp, s, 1, 0, 70, -20)))
        pts = (point(hp, s, 1, 0, 4, -126), point(hp, s, 1, 0, -40, -88), point(hp, s, 1, 0, 50, -88))
        for j, p in enumerate(pts):
            a_ = seg(k, j / 3, j / 3 + 0.25)
            if a_ > 0: ice(c, p[0], p[1], 1.0, a_); glow_blob(c, p[0], p[1], 90, ICE, 0.4 * a_)
    elif i == 9:                                 # if he is awake: small sips of water
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        s = 2.6; hp = (CX - 60, 1620 - LEG * s)
        ph = (t * 0.7) % 1.0; sip = smooth(seg(ph, 0.2, 0.45)) * (1 - smooth(seg(ph, 0.65, 0.9)))
        mo = point(hp, s, 1, 0, 42, -166)
        cp = mix(point(hp, s, 1, 0, 80, -60), (mo[0] + 30, mo[1] + 10), sip)
        figure(c, hp, s, t, 1.0, facing=1, eyes=1.0, arm_len=50, hands=(None, cp))
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(cp[0] - 4, cp[1] - 70, cp[0] + 70, cp[1] + 40))
        stroke(c, g, WHITE, 6, 1.0)
        c.drawRect(skia.Rect.MakeLTRB(cp[0], cp[1] - 20, cp[0] + 66, cp[1] + 36), skia.Paint(Color=col(CYAN, 0.5)))
        for j in range(3): drop(c, 900, 900 + 130 * j, 22, 0.4 + 0.6 * (j <= int(t * 1.5) % 3))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الدنيا لفت بيك", -1.0, px=110)
    elif i == 1: C("مش فاهم هو بيقول إيه", 0.0, px=96)
    elif i == 2: C("ده مخك بيسخن", 0.0, color=RED, px=110)
    elif i == 3: C("العرق بيتبخر وياخد الحرارة", 0.0, color=CYAN, px=84)
    elif i == 4: C("التبريد ده بيقف", 0.0, color=RED, px=104)
    elif i == 5: C("تعدّي أربعين درجة", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("الإسعاف… والضل فورا", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("مية ساقعة… وهوا عليه", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("تلج عند الرقبة وتحت الباط", 0.3, color=GREEN, px=84)
    elif i == 9: C("لو فايق… مية شوية شوية", 0.0, color=CYAN, px=92)


def cfg():
    return cfg_default("drive", sfx=[(when(2, 0.1), "boom", 0.07), (when(5, 0.7), "alarm", 0.07), (when(6, 0.1), "alarm", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s29", cfg=cfg)
