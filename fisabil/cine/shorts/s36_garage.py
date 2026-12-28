# -*- coding: utf-8 -*-
"""Physics of Danger daily short J36: an engine running in a closed garage. Exhaust carbon monoxide has no colour or
smell, binds to haemoglobin in place of oxygen, and reaches a deadly level in a closed space within minutes.
    python fisabil/cine/shorts/s36_garage.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s14_jumpstart import car_side

SCRIPT = os.path.join(HERE, "films", "shorts", "S36_garage_engine.md")
PRE = "FS-P036"; SECTION = {3, 6, 10}
CEIL = 760; GX0, GX1 = 60, 1020                             # garage walls
CO = (170, 170, 185); O2 = (120, 200, 255)
CARX = 520
_R = np.random.default_rng(36).random((120, 4))


def garage(c, t, a=1.0, door=0.0, fill_=0.0, top=CEIL):
    """Garage seen from the side: door on the left (door 0 closed .. 1 open), gas filling from the ceiling down."""
    dark(c); floor(c, FL, a)
    g = skia.Path(); g.moveTo(GX0, FL); g.lineTo(GX0, CEIL); g.lineTo(GX1, CEIL); g.lineTo(GX1, FL); stroke(c, g, WHITE, 7, a)
    dh = lerp(FL - CEIL - 20, 30, door)
    dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(GX0 - 14, CEIL + 10, GX0 + 14, CEIL + 10 + dh)); fill(c, dr, (40, 40, 48), a); stroke(c, dr, DIM, 4, a)
    if fill_ > 0:
        low = lerp(CEIL, FL, fill_)
        for j in range(40):
            q = _R[j]; x = lerp(GX0 + 30, GX1 - 30, q[0]) + 20 * math.sin(t * 0.7 + j)
            y = lerp(top + 20, low, q[1])
            stroke(c, circle(x, y, 16 + 10 * q[2]), CO, 3, 0.45 * a, glow=0.3, core=False, dash=(6, 8))

def exhaust(c, x, y, t, a=1.0, n=8):
    for j in range(n):
        ph = (t * 0.7 + j / n) % 1.0
        stroke(c, circle(x - 200 * ph, y - 60 * ph, 14 + 40 * ph), CO, 3, a * (1 - ph) * 0.8, glow=0.3, core=False, dash=(8, 8))

def car(c, t, x=CARX, a=1.0, driver=True, eyes=1.0, slump=0.0, run=1.0):
    car_side(c, x, FL, 1.0, t)
    if driver:
        hp = (x + 50, FL - 140)
        figure(c, hp, 0.7, t, a, facing=1, lean=lerp(0, 35, slump), eyes=eyes, arm_len=50, knee=(1, 1),
               feet=((hp[0] + 50, hp[1] + 40), (hp[0] + 56, hp[1] + 42)), hands=(point(hp, 0.7, 1, 0, 90, -90), None))
    if run > 0: exhaust(c, x - 330, FL - 60, t, run * a)

def cell(c, x, y, r, t, k, a=1.0):
    """A red blood cell with four binding spots: oxygen (cyan) replaced by the exhaust gas (grey) as k goes 0..1."""
    stroke(c, circle(x, y, r), RED, 8, a, glow=0.8); stroke(c, circle(x, y, r * 0.55), RED, 4, 0.5 * a)
    for j in range(4):
        an = math.radians(45 + 90 * j); px = x + r * 0.78 * math.cos(an); py = y + r * 0.78 * math.sin(an)
        taken = k > (j + 0.5) / 4
        c.drawCircle(px, py, 30, skia.Paint(AntiAlias=True, Color=col(CO if taken else O2, a)))
        stroke(c, circle(px, py, 30), WHITE, 3, 0.6 * a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # you start the car in the garage, the door shut
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.15, 1.25, k), 520, 1160, t=t); garage(c, t)
        car(c, t)
        stroke(c, line((CARX - 330, FL - 60), (CARX - 360, FL - 40)), WHITE, 6, 1.0)
    elif i == 1:                                 # just five minutes to warm it up
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); garage(c, t, fill_=0.1 * k)
        car(c, t)
        clk = (850, 960)
        fill(c, circle(*clk, 90), (16, 16, 22)); stroke(c, circle(*clk, 90), WHITE, 6, 1.0)
        an = math.radians(-90 + 360 * 5 * k)
        stroke(c, line(clk, (clk[0] + 70 * math.cos(an), clk[1] + 70 * math.sin(an))), YEL, 8, 1.0, glow=1.0)
        tx(c, ar_num(5) + " د", clk[0], clk[1] + 140, 54, YEL, 1.0, 1, maxw=200)
    elif i == 2:                                 # a little later, your head grows heavy and you fall asleep
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 2.0, CARX + 40, 1300, t=t); garage(c, t, fill_=0.6, top=1030)   # gas below the caption
        car(c, t, eyes=1 - k, slump=k)
        for j in range(3):
            an = t * 2 + j * 2.1; hd = (CARX + 80, FL - 300)
            c.drawCircle(hd[0] + 60 * math.cos(an), hd[1] - 40 + 18 * math.sin(an), 6, skia.Paint(AntiAlias=True, Color=col(YEL, k * 0.8)))
    elif i == 3:                                 # the exhaust gives off a gas with no colour and no smell
        cam(c, 1.0, CX, 1050, t=t); dark(c)
        pp = skia.Path(); pp.addRoundRect(skia.Rect.MakeLTRB(700, 1180, 1100, 1260), 30, 30); fill(c, pp, (40, 40, 48)); stroke(c, pp, WHITE, 7, 1.0)
        for j in range(14):
            ph = (t * 0.5 + j / 14) % 1.0; q = _R[j]
            stroke(c, circle(680 - 520 * ph, 1220 - 300 * ph * q[0] + 60 * math.sin(t + j), 20 + 50 * ph), CO, 3, 0.6 * (1 - ph), glow=0.2, core=False, dash=(8, 8))
        ey = skia.Path(); ey.moveTo(190, 800); ey.quadTo(300, 700, 410, 800); ey.quadTo(300, 900, 190, 800); ey.close()
        k1 = seg(u, 0.15 * d, 0.25 * d); stroke(c, ey, WHITE, 7, k1); stroke(c, circle(300, 800, 30), WHITE, 7, k1)          # an eye: no colour
        nz = skia.Path(); nz.moveTo(690, 700); nz.quadTo(700, 800, 780, 860); nz.quadTo(790, 910, 700, 900)
        stroke(c, nz, WHITE, 7, seg(u, 0.4 * d, 0.5 * d))                                                                  # a nose: no smell
        xmark(c, 440, 900, 42, seg(u, 0.3 * d, 0.45 * d), 1.0, w=10)
        xmark(c, 860, 900, 42, seg(u, 0.55 * d, 0.7 * d), 1.0, w=10)
    elif i == 4:                                 # it grabs the blood instead of oxygen
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.0, CX, 1050, t=t); dark(c)
        cell(c, CX, 1150, 230, t, k)
        for j in range(6):
            ph = (t * 0.6 + j / 6) % 1.0
            x = lerp(80, 300, ph); y = 820 + 90 * j
            c.drawCircle(x, y, 14, skia.Paint(AntiAlias=True, Color=col(CO if j % 2 else O2, math.sin(ph * math.pi))))
    elif i == 5:                                 # in a closed space it reaches a deadly level in minutes
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); garage(c, t, fill_=0.2 + 0.75 * k)
        car(c, t, eyes=0.0, slump=1.0)
        mx = 940; base = 1380; hgt = 480
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(mx - 30, base - hgt, mx + 30, base), 30, 30); stroke(c, b, WHITE, 5, 1.0)
        lv = base - hgt * (0.15 + 0.85 * k)
        c.drawRect(skia.Rect.MakeLTRB(mx - 16, lv, mx + 16, base - 10), skia.Paint(Color=col(RED if k > 0.6 else YEL)))
        stroke(c, line((mx - 50, base - hgt * 0.6), (mx + 50, base - hgt * 0.6)), RED, 4, 0.8, glow=0.8, dash=(12, 8))
    elif i == 6:                                 # one: never run an engine in a closed space
        cam(c, 1.1, 540, 1200, t=t); garage(c, t)
        car(c, t, driver=False)
        xmark(c, CARX, 1000, 90, seg(u, 0.2 * d, 0.45 * d), 1.0, w=14)
    elif i == 7:                                 # two: even with the door open, back the car out first
        k = smooth(seg(u, 0.25 * d, 0.95 * d))
        cam(c, 1.0, 400, 1200, t=t); garage(c, t, door=seg(u, 0.0, 0.25 * d))
        sky_k = 1.0
        car(c, t, x=lerp(CARX, -260, k))
        arrow(c, 400, 1000, 120, 1000, GREEN, 10, seg(u, 0.2 * d, 0.4 * d), head=28)
        check(c, 160, 1180, 50, seg(u, 0.8 * d, 1.0 * d))
    elif i == 8:                                 # three: headache and dizziness: out into fresh air at once
        k = smooth(seg(u, 0.35 * d, 0.95 * d))
        cam(c, 1.0, 420, 1200, t=t); garage(c, t, door=1.0, fill_=0.4)
        x = lerp(520, -120, k)
        hp = hip(x)
        man(c, x, t, facing=-1, walk=1.0 if 0 < k < 1 else 0.0, fear=0.4 * (1 - k),
            hands=(point(hp, PS, -1, 0, -28, -214), None) if k < 0.3 else (None, None))   # far hand to the head: no arm over the face
        for j in range(3):
            ph = (t * 0.8 + j / 3) % 1.0
            arrow(c, -100 + 140 * ph, 1000 + 80 * j, -20 + 140 * ph, 1000 + 80 * j, O2, 6, math.sin(ph * math.pi), head=18)
    elif i == 9:                                 # someone asleep who will not wake: get him out, call the ambulance
        k = smooth(seg(u, 0.15 * d, 0.85 * d))
        cam(c, 1.0, 400, 1200, t=t); garage(c, t, door=1.0, fill_=0.5)
        x = lerp(560, 40, k)
        hp = (x + 120, FL - 34 * 1.5)
        figure(c, hp, 1.5, t, 1.0, facing=-1, lean=-88, eyes=0.0, arm_len=50, leg_len=34,
               feet=((hp[0] + 250, FL - 8), (hp[0] + 240, FL - 4)), hands=((hp[0] - 220, FL - 120), (hp[0] - 200, FL - 110)))
        man(c, x - 160, t, facing=-1, lean=-20, walk=0.6 if 0 < k < 1 else 0.0, hands=((hp[0] - 220, FL - 120), (hp[0] - 200, FL - 110)))
        ph = point(hip(x - 160), PS, -1, -20, -6, -196)
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(ph[0] - 16, ph[1] - 30, ph[0] + 16, ph[1] + 30), 8, 8); fill(c, p, WHITE, seg(u, 0.85 * d, 0.95 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("شغلت الموتور… والباب مقفول", -1.0, px=86)
    elif i == 1: C("خمس دقايق بس… عشان تسخن", 0.0, color=YEL, px=96)
    elif i == 2: C("راسك تقلت ونمت", 0.0, color=RED, px=108)
    elif i == 3: C("غاز ما لوش لون ولا ريحة", 0.0, color=CO, px=92)
    elif i == 4: C("بيمسك في الدم بدل الأكسجين", 0.0, color=RED, px=84)
    elif i == 5: C("ممكن يقتلك في دقايق", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("عمرك ما تشغل موتور في مكان مقفول", 0.3, color=RED, px=74)
    elif i == 7: step(c, u, 2); C("ما تشغلش الموتور جوه", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("صداع ودوخة؟ اطلع في الهوا", 0.3, color=GREEN, px=84)
    elif i == 9: C("طلعه بره… واطلب الإسعاف", 0.0, color=GREEN, px=90)


def cfg():
    return cfg_default("dark", sfx=[(when(0, 0.15), "rise", 0.04), (when(1, 0.3), "tick", 0.08), (when(1, 0.6), "tick", 0.08), (when(5, 0.6), "alarm", 0.06)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s36", cfg=cfg)
