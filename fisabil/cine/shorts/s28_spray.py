# -*- coding: utf-8 -*-
"""Physics of Danger daily short J28: an aerosol can next to a lit stove. Heat raises the pressure, the can bursts,
the propellant burns.
    python fisabil/cine/shorts/s28_spray.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire, fireball
from s12_fryer import kitchen, thermo, TOPY, PX
from s14_jumpstart import car_side
from s23_heater import heater

SCRIPT = os.path.join(HERE, "films", "shorts", "S28_spray_can.md")
PRE = "FS-P028"; SECTION = {3, 6, 10}
GAS = (190, 230, 255); HEAT = (255, 140, 60)
CANX = 930                                                  # the can on the worktop, beside the burner
_R = np.random.default_rng(28).random((80, 4))


def can(c, x, y, s=1.0, a=1.0, swell=0.0, ang=0.0, color=CYAN, burst=0.0):
    """Aerosol can standing on (x, y). swell bulges the walls; burst tears the top seam open."""
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    w = 60; h = 230; bw = w + 26 * swell
    b = skia.Path(); b.moveTo(-w, 0); b.cubicTo(-bw - 10 * swell, -h * 0.3, -bw - 10 * swell, -h * 0.7, -w, -h)
    b.lineTo(w, -h); b.cubicTo(bw + 10 * swell, -h * 0.7, bw + 10 * swell, -h * 0.3, w, 0); b.close()
    fill(c, b, (24, 26, 34), a); stroke(c, b, lerp_c(color, RED, swell), 6, a, glow=0.6 + swell)
    stroke(c, line((-w + 8, -h * 0.35), (w - 8, -h * 0.35)), WHITE, 3, 0.4 * a, glow=0)
    if burst < 0.05:
        dm = skia.Path(); dm.moveTo(-w, -h); dm.quadTo(0, -h - 60, w, -h); stroke(c, dm, WHITE, 5, a)
        nz = skia.Path(); nz.addRect(skia.Rect.MakeLTRB(-16, -h - 82, 16, -h - 50)); fill(c, nz, WHITE, a)
    else:
        for j in range(5):
            an = math.radians(-160 + 35 * j)
            stroke(c, line((0, -h), (60 * math.cos(an) * (1 + burst), -h + 60 * math.sin(an) * (1 + burst))), WHITE, 5, a)
    c.restore()

def lerp_c(p, q, k): return tuple(int(lerp(p[j], q[j], clamp(k))) for j in range(3))

def heatwaves(c, x, y, t, k, a=1.0, n=3, spread=50):
    for j in range(n):
        ph = (t * 0.9 + j / n) % 1.0; xx = x + (j - (n - 1) / 2) * spread
        p = skia.Path(); p.moveTo(xx, y)
        for m in range(1, 6): p.lineTo(xx + 12 * math.sin(m * 1.4 + t * 5), y - 36 * m * (0.4 + ph))
        stroke(c, p, HEAT, 5, k * a * math.sin(ph * math.pi), glow=1.0)

def cutaway(c, t, heat=0.0, a=1.0, cx=CX, cy=1450, s=2.4, swell=0.0, burst=0.0):
    """Inside the can: liquid at the bottom, gas above it, molecules hitting the walls faster as it heats."""
    can(c, cx, cy, s, a, swell=swell, burst=burst, color=lerp_c(CYAN, RED, heat))
    top = cy - 230 * s + 30; liq = cy - 70 * s
    lq = skia.Path(); lq.addRect(skia.Rect.MakeLTRB(cx - 54 * s, liq, cx + 54 * s, cy - 8)); fill(c, lq, CYAN, 0.25 * a)
    stroke(c, line((cx - 54 * s, liq), (cx + 54 * s, liq)), CYAN, 4, a, glow=0.8)
    sp = 1.0 + 3.0 * heat; n = int(14 + 14 * heat)
    for j in range(n):
        q = _R[j]; w_ = (54 + 20 * swell) * s - 20; hgt = liq - top - 20
        x = cx - w_ + abs(((q[0] * 2 * w_ + t * 180 * sp * (0.5 + q[2])) % (4 * w_)) - 2 * w_)
        y = top + abs(((q[1] * 2 * hgt + t * 160 * sp * (0.5 + q[3])) % (2 * hgt)) - hgt)
        c.drawCircle(x, y, 10, skia.Paint(AntiAlias=True, Color=col(lerp_c(GAS, HEAT, heat), a)))
    return top, liq

def kitchen_can(c, t, swell=0.0, a=1.0, burst=0.0, warm=1.0):
    kitchen(c, t, a)
    if burst < 0.05: can(c, CANX, TOPY, 1.0, a, swell=swell)
    heatwaves(c, CANX - 120, TOPY - 40, t, warm, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a spray can left next to the lit stove
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.3, 1.6, k), 800, 1180, t=t); kitchen_can(c, t)
        man(c, 260, t, facing=-1, walk=0.9 * (1 - seg(u, 0.0, 0.7 * d)), a=lerp(1.0, 0.0, seg(u, 0.5 * d, d)))
    elif i == 1:                                 # minutes later: it bursts
        k = seg(u, 0.0, 0.65 * d); b = seg(u, 0.65 * d, d)
        cam(c, lerp(1.9, 2.3, k), CANX - 40, TOPY - 160, t=t, shake=10 * (1 - b) * (b > 0)); kitchen_can(c, t, swell=k, burst=b)
        text(c, ar_num(3 + int(7 * k)) + " دقايق", CANX - 165, TOPY - 290, 38, YEL, 1.0 - b, maxw=300)
        if b > 0: fireball(c, CANX, TOPY - 160, b, t)
    elif i == 2:                                 # fire sprays across the whole kitchen
        k = seg(u, 0.0, d)
        cam(c, 1.2, 700, 1150, t=t, shake=6 * (1 - k)); kitchen(c, t)
        fire(c, CANX - 60, TOPY, 420, 420 + 120 * math.sin(t * 3), t)
        fire(c, 520, TOPY, 260, 260, t, seed=3); fire(c, 560, FL, 200, 200 * seg(u, 0.2 * d, 0.6 * d), t, seed=5)
        for j in range(16):
            q = _R[j]; ph = (t * 0.7 + q[0]) % 1.0
            c.drawCircle(lerp(CANX, -100, ph * (0.5 + 0.5 * q[1])), TOPY - 300 * q[2] + 500 * ph * ph, 8, skia.Paint(AntiAlias=True, Color=col(ORANGE, 1 - ph)))
        figure(c, hip(380), PS, t, 1.0, facing=1, lean=-12, fear=1.0, arm_len=52, hands=(at(380, 1, 60, -200, lean=-12), at(380, 1, 80, -170, lean=-12)))
    elif i == 3:                                 # inside the can: gas under pressure
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        top, liq = cutaway(c, t, 0.0)
        for sg in (-1, 1):
            for m in range(3): arrow(c, CX + sg * 60, top + 80 + 120 * m, CX + sg * 150, top + 80 + 120 * m, GAS, 6, 0.8, head=18)
    elif i == 4:                                 # as it heats, the gas pushes the walls harder
        k = smooth(seg(u, 0.05 * d, 0.9 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        top, liq = cutaway(c, t, k, swell=0.4 * k, cx=CX - 60)
        for sg in (-1, 1):
            for m in range(3): arrow(c, CX - 60 + sg * 90, top + 80 + 120 * m, CX - 60 + sg * lerp(170, 260, k), top + 80 + 120 * m, lerp_c(GAS, RED, k), lerp(6, 14, k), 1.0, head=lerp(18, 34, k))
        heatwaves(c, CX - 60, 1520, t, 1.0, n=4, spread=70)
        thermo(c, 850, 1350, 520, 0.2 + 0.75 * k, " ", lerp_c(YEL, RED, k))
        tx(c, "°" + ar_num(int(lerp(25, 60, k))), 850, 1470, 70, lerp_c(YEL, RED, k), 1.0, 1, maxw=300)
    elif i == 5:                                 # until it gives way, and the gas burns
        k = seg(u, 0.0, 0.45 * d); b = seg(u, 0.45 * d, 0.85 * d)
        cam(c, 1.0, CX, 1000, t=t, shake=8 * k * (b == 0)); dark(c)
        if b == 0: cutaway(c, t, 1.0, swell=0.4 + 0.6 * k)
        else:
            can(c, CX, 1450, 2.4, 1.0 - 0.5 * b, swell=1.0, burst=b)
            fireball(c, CX, 1450 - 520, b, t)
            fire(c, CX, 1450 - 500, 500, 500 * b, t)
    elif i == 6:                                 # one: keep sprays away from the stove and the heater
        k = smooth(seg(u, 0.15 * d, 0.6 * d))
        cam(c, 1.0, CX, 1150, t=t); kitchen(c, t)
        heater(c, t, x=170)
        x = lerp(CANX - 60, 1010, k)
        can(c, x, TOPY, 1.0)
        arrow(c, 830, TOPY - 330, 1000, TOPY - 330, GREEN, 10, seg(u, 0.1 * d, 0.3 * d), head=28)
        stroke(c, circle(PX, TOPY - 40, 220), RED, 5, 0.6 * seg(u, 0.5 * d, 0.7 * d), glow=0.8, dash=(24, 16), phase=-t * 50)
        stroke(c, circle(170, FL - 200, 230), RED, 5, 0.6 * seg(u, 0.5 * d, 0.7 * d), glow=0.8, dash=(24, 16), phase=-t * 50)
        check(c, 860, TOPY - 200, 60, seg(u, 0.6 * d, 0.85 * d))
    elif i == 7:                                 # two: not in the car in the sun
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.0, CX, 1000, t=t); dark(c); floor(c, FL)
        glow_blob(c, 860, 620, 220, ORANGE, 0.5); stroke(c, circle(860, 620, 80), YEL, 10, 1.0, glow=1.2)
        for j in range(8):
            an = math.radians(j * 45 + t * 20)
            stroke(c, line((860 + 110 * math.cos(an), 620 + 110 * math.sin(an)), (860 + 150 * math.cos(an), 620 + 150 * math.sin(an))), YEL, 6, 1.0)
        car_side(c, CX, FL, 1.5, t)
        can(c, CX + 80, FL - 230, 0.45, swell=0.6 * k)
        glow_blob(c, CX + 80, FL - 260, 120, RED, 0.4 * k)
        xmark(c, CX + 80, FL - 520, 80, seg(u, 0.4 * d, 0.65 * d), 1.0, w=14)
    elif i == 8:                                 # three: never spray toward a flame
        k = seg(u, 0.1 * d, 0.5 * d)
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(80, 1300, 1000, 1330)); stroke(c, tb, WHITE, 6, 1.0)
        cd = skia.Path(); cd.addRect(skia.Rect.MakeLTRB(760, 1120, 820, 1300)); stroke(c, cd, WHITE, 6, 1.0)
        fire(c, 790, 1115, 50, 90, t)
        can(c, 300, 1220, 1.0, ang=70)
        for j in range(10):
            ph = (t * 1.6 + j / 10) % 1.0
            c.drawCircle(lerp(420, 740, ph), 1170 + 40 * (_R[j][0] - 0.5) * ph, 6 + 14 * ph, skia.Paint(AntiAlias=True, Color=col(GAS, 0.5 * k * (1 - ph))))
        xmark(c, 600, 900, 100, seg(u, 0.4 * d, 0.65 * d), 1.0, w=16)
    elif i == 9:                                 # never pierce an empty can or throw it in a fire
        cam(c, 1.0, CX, 1000, t=t); dark(c); floor(c, FL)
        k = seg(u, 0.05 * d, 0.35 * d)
        can(c, 300, FL, 1.4)
        stroke(c, line((lerp(80, 180, k), FL - 230), (lerp(-30, 70, k), FL - 330)), WHITE, 10, 1.0)
        xmark(c, 300, FL - 600, 90, seg(u, 0.25 * d, 0.45 * d), 1.0, w=14)
        fire(c, 790, FL, 260, 280, t)
        f2 = seg(u, 0.45 * d, 0.7 * d)
        can(c, 790, lerp(FL - 600, FL - 150, f2), 0.8, ang=200 * f2)
        xmark(c, 790, FL - 700, 90, seg(u, 0.65 * d, 0.85 * d), 1.0, w=14)
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("بخاخة جنب البوتاجاز", -1.0, px=100)
    elif i == 1: C("وبعد دقايق… فرقعت", 0.0, color=ORANGE, px=100)
    elif i == 2: C("نار في المطبخ كله", 0.0, color=RED, px=104)
    elif i == 3: C("جوه العلبة غاز مضغوط", 0.0, color=CYAN, px=96)
    elif i == 4: C("كل ما تسخن… الغاز يزق أكتر", 0.0, color=ORANGE, px=84)
    elif i == 5: C("تنفجر… والغاز بيولع", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("ابعدها عن البوتاجاز والدفاية", 0.3, color=GREEN, px=84)
    elif i == 7: step(c, u, 2); C("مش في العربية في الشمس", 0.3, color=RED, px=90)
    elif i == 8: step(c, u, 3); C("عمرك ما ترش ناحية نار", 0.3, color=RED, px=92)
    elif i == 9: C("ولا تخرمها… ولا ترميها في النار", 0.0, color=RED, px=76)


def cfg():
    return cfg_default("urgent", sfx=[(when(1, 0.3), "tick", 0.08), (when(1, 0.5), "tick", 0.08), (when(1, 0.65), "boom", 0.16),
                                       (when(1, 0.65), "crackle", 0.12), (when(2, 0.0), "crackle", 0.10), (when(5, 0.45), "boom", 0.14)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s28", cfg=cfg)
