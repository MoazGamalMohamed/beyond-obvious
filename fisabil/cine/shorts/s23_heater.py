# -*- coding: utf-8 -*-
"""Physics of Danger daily short J23: a gas heater in a closed room burns the oxygen and makes CO while you sleep.
    python fisabil/cine/shorts/s23_heater.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S23_butane_heater.md")
PRE = "FS-P023"; SECTION = {3, 6, 10}
CEIL = 600; HX = 760                                       # heater x
WIN = (120, 400, 780, 1060)
O2C = (120, 220, 255); COC = (255, 90, 90)
_R = np.random.default_rng(23).random((80, 4))


def heater(c, t, on=1.0, yellow=0.0, a=1.0, x=HX):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 110, FL - 330, x + 110, FL), 16, 16); fill(c, b, (26, 24, 22), a); stroke(c, b, WHITE, 6, a)
    g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(x - 80, FL - 290, x + 80, FL - 130)); stroke(c, g, DIM, 4, a)
    if on > 0:
        colr = (int(lerp(110, 255, yellow)), int(lerp(170, 190, yellow)), int(lerp(255, 60, yellow)))
        for j in range(5):
            fx = x - 60 + 30 * j; h = (40 + 30 * yellow) * (1 + 0.15 * math.sin(t * 13 + j))
            p = skia.Path(); p.moveTo(fx - 12, FL - 140); p.quadTo(fx, FL - 140 - h * 1.6, fx + 12, FL - 140); p.close()
            fill(c, p, colr, 0.35 * on * a); stroke(c, p, colr, 4, on * a, glow=1.2)
        glow_blob(c, x, FL - 200, 220, ORANGE if yellow > 0.5 else CYAN, 0.25 * on * a)
    c.drawCircle(x + 70, FL - 60, 16, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))

def room(c, t, a=1.0, win=0.0, bed=True, dim=0.0, window=True):
    dark(c); floor(c, FL, a)
    stroke(c, line((-300, CEIL), (W + 300, CEIL)), WHITE, 6, a, glow=0.3)
    x0, x1, y0, y1 = WIN
    if window:
        w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(x0, y0, x1, y1)); fill(c, w, (14, 20, 34), a); stroke(c, w, CYAN, 6, a, glow=0.6)
    hw = (x1 - x0) / 2 * (1 - 0.35 * win)
    for sg, xx in (((1, x0), (-1, x1)) if window else ()):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(min(xx, xx + sg * hw), y0, max(xx, xx + sg * hw), y1)); fill(c, p, CYAN, 0.08 * a); stroke(c, p, CYAN, 4, 0.8 * a, glow=0.6)
    if bed:
        b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(60, FL - 170, 560, FL - 80)); fill(c, b, (24, 26, 34), a); stroke(c, b, WHITE, 6, a)
        for xx in (60, 560): stroke(c, line((xx, FL - 80), (xx, FL)), WHITE, 6, a)
        stroke(c, line((60, FL - 170), (60, FL - 330)), WHITE, 6, a)
    if dim > 0: c.drawRect(skia.Rect.MakeLTRB(-400, -400, W + 400, H + 400), skia.Paint(Color=col((0, 0, 0), dim)))

def sleeper(c, t, a=1.0, eyes=0.0, red=0.0):
    hp = (300, FL - 196)
    figure(c, hp, 1.4, t, a, facing=-1, lean=-90, gaze=0.0, eyes=eyes, red=red, arm_len=52, leg_len=38,
           feet=((520, FL - 186), (530, FL - 192)), hands=((210, FL - 180), (240, FL - 176)))
    return hp

def zzz(c, x, y, t, a=1.0):
    for j in range(3):
        ph = (t * 0.5 + j / 3) % 1.0
        tx(c, "z", x + 40 * ph * 3, y - 200 * ph, 40 + 30 * ph, WHITE, a * math.sin(ph * math.pi), 1, maxw=80)

def mol(c, x, y, kind, s=1.0, a=1.0):
    colr = O2C if kind == "O2" else COC
    for dx in ((-18, 18) if kind == "O2" else (-16,)):
        c.drawCircle(x + dx * s, y, 22 * s, skia.Paint(AntiAlias=True, Color=col(colr, 0.85 * a)))
    if kind == "CO": c.drawCircle(x + 18 * s, y, 20 * s, skia.Paint(AntiAlias=True, Color=col((90, 90, 100), 0.9 * a)))
    text(c, "O2" if kind == "O2" else "CO", x, y + 2, 22 * s, (20, 20, 30), a, maxw=60 * s)

def meter(c, x, y, frac, label, colr, a=1.0, h=520):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 40, y - h, x + 40, y), 20, 20); stroke(c, b, WHITE, 5, a)
    c.drawRect(skia.Rect.MakeLTRB(x - 28, y - (h - 12) * frac, x + 28, y - 8), skia.Paint(Color=col(colr, 0.8 * a)))
    text(c, label, x, y + 60, 46, colr, a, maxw=200)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # cold: he lights the gas heater and shuts the window
        w = 0.45 * d; k = smooth(seg(u, w, d - 0.2))
        cam(c, 1.15, CX, 1060, t=t); room(c, t, win=1 - k)
        heater(c, t, on=seg(u, 0.25 * d, 0.35 * d))
        if u < w:
            man(c, 600, t, s=1.7, facing=1, lean=24, hands=(None, (HX + 70, FL - 60)), tremble=0.3)
        else:
            x0, x1, y0, y1 = WIN; hw = (x1 - x0) / 2 * (1 - 0.35 * (1 - k))
            man(c, 520, t, s=1.7, facing=-1, hands=((x0 + hw, 920), (x1 - hw, 920)), arm_len=64)
    elif i == 1:                                 # asleep, the heater still burning
        cam(c, 1.2, 480, 1080, t=t); room(c, t, dim=0.25)
        heater(c, t, on=1.0); sleeper(c, t)
        zzz(c, 300, FL - 300, t)
    elif i == 2:                                 # the last sleep for many
        k = seg(u, 0, d)
        cam(c, lerp(1.3, 1.45, k), 380, 1150, t=t); room(c, t, dim=0.4 + 0.2 * k)
        heater(c, t, on=1.0, yellow=0.7); sleeper(c, t, red=0.3 * k)
        for j in range(12):
            q = _R[j]; mol(c, 120 + 700 * q[0] + 30 * math.sin(t + j), 700 + 600 * q[1], "CO", 1.0, 0.25 * k)
    elif i == 3:                                 # the flame eats the room's oxygen
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 1.0, CX, 1000, t=t); room(c, t, bed=False)
        heater(c, t, on=1.0, x=600)
        for j in range(14):
            q = _R[j + 20]; ph = (t * 0.35 + q[0]) % 1.0
            sx, sy = 120 + 760 * q[1], 700 + 500 * q[2]
            x, y = lerp(sx, 600, ph), lerp(sy, FL - 220, ph)
            mol(c, x, y, "O2", 1.3, (1 - ph) * (1 - 0.6 * k))
        meter(c, 930, 1300, 1 - 0.55 * k, "O2", O2C)
    elif i == 4:                                 # less oxygen: the flame goes yellow and makes carbon monoxide
        k = smooth(seg(u, 0.1 * d, 0.7 * d))
        cam(c, 1.0, CX, 1000, t=t); room(c, t, bed=False)
        heater(c, t, on=1.0, yellow=k, x=600)
        for j in range(14):
            q = _R[j + 40]; ph = (t * 0.3 + q[0]) % 1.0
            mol(c, 600 + (q[1] - 0.5) * 500 * ph, FL - 340 - 600 * ph, "CO", 1.4, k * math.sin(ph * math.pi))
        meter(c, 930, 1300, 0.45, "O2", O2C); meter(c, 150, 1300, 0.7 * k, "CO", COC)
    elif i == 5:                                 # no colour, no smell; asleep you feel nothing
        cam(c, 1.2, 480, 1080, t=t); room(c, t, dim=0.3)
        heater(c, t, on=1.0, yellow=1.0); sleeper(c, t, red=0.2)
        k = seg(u, 0.2 * d, 0.6 * d)
        for j in range(16):
            q = _R[j]; mol(c, 80 + 900 * q[0] + 20 * math.sin(t + j), 700 + 700 * q[1], "CO", 1.0, 0.8 * (1 - k) + 0.08)
        for j, lab in enumerate(("لون", "ريحة")):
            xx = 330 + 380 * j
            tx(c, lab, xx, 820, 60, WHITE, seg(u, 0.5 * d, 0.7 * d), 1, maxw=200); xmark(c, xx, 820, 70, seg(u, 0.6 * d, 0.8 * d), 1.0, w=10)
    elif i == 6:                                 # one: never sleep with it on: turn it off before bed
        k = smooth(seg(u, 0.25 * d, 0.6 * d))
        cam(c, 1.2, 620, 1100, t=t); room(c, t)
        heater(c, t, on=1 - k)
        man(c, 560, t, s=1.7, facing=1, lean=26, hands=(None, (HX + 70, FL - 60)))
        if k > 0.9: check(c, 900, 900, 70, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: while it's on, a window open a crack
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        cam(c, 1.1, CX, 1040, t=t); room(c, t, win=k * 0.25 / 0.35, bed=False)
        heater(c, t, on=1.0, x=760)
        for j in range(5):
            ph = (t * 0.6 + j / 5) % 1.0
            mol(c, lerp(260, 700, ph), lerp(880, 1100 + 40 * j, ph), "O2", 1.2, k * math.sin(ph * math.pi))
        man(c, 420, t, s=1.7, facing=-1, hands=((WIN[0] + 110, 920), None))
    elif i == 8:                                 # three: headache or dizziness: out to fresh air at once
        k = smooth(seg(u, 0.35 * d, 0.95 * d))
        cam(c, 1.1, CX, 1040, t=t); room(c, t, bed=False)
        heater(c, t, on=1.0, yellow=0.6, x=200)
        dr = skia.Path(); dr.addRect(skia.Rect.MakeLTRB(860, FL - 560, 1040, FL)); fill(c, dr, (20, 30, 24)); stroke(c, dr, GREEN, 5, 1.0, glow=0.8)
        x = lerp(500, 980, k)
        hd = point(hip(x, s=1.7), 1.7, 1, 6, -4, -200)
        man(c, x, t, s=1.7, facing=1, walk=1.0 if u > 0.35 * d else 0.0, lean=6 + 4 * math.sin(t * 3), fear=0.4, hands=(hd, (hd[0] + 20, hd[1] - 10)),
            a=1 - seg(x, 940, 990))
        for j in range(3):
            ph = (t + j / 3) % 1.0; stroke(c, circle(hd[0], hd[1] - 50, 40 + 50 * ph), YEL, 3, (1 - ph) * (1 - k), glow=0.8)
    elif i == 9:                                 # and a CO alarm costs less than anything
        cam(c, 1.0, CX, 960, t=t); dark(c)
        b = skia.Path(); b.addCircle(CX, 1080, 240); fill(c, b, (26, 26, 32)); stroke(c, b, WHITE, 8, 1.0)
        bl = math.sin(t * 6) > 0 and u > 0.3 * d
        c.drawCircle(CX, 990, 28, skia.Paint(AntiAlias=True, Color=col(RED if bl else (80, 30, 30))))
        if bl: glow_blob(c, CX, 990, 120, RED, 0.6)
        text(c, "CO", CX, 1150, 90, WHITE, 1.0, maxw=200)
        for j in range(3):
            ph = (t * 1.2 + j / 3) % 1.0; r = 280 + 120 * ph
            p = skia.Path(); p.addArc(skia.Rect.MakeLTRB(CX - r, 1080 - r, CX + r, 1080 + r), -40, 80); stroke(c, p, RED, 6, (1 - ph) * seg(u, 0.3 * d, 0.4 * d), glow=1.0)
        check(c, CX, 1470, 70, seg(u, 0.6 * d, 0.85 * d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("دفاية غاز… وشباك مقفول", -1.0, px=94)
    elif i == 1: C("ونمت… وهي شغالة", 0.0, color=YEL, px=104)
    elif i == 2: C("آخر نوم ناس كتير", 0.0, color=RED, px=104)
    elif i == 3: C("النار بتاكل الأكسجين", 0.0, color=O2C, px=96)
    elif i == 4: C("أول أكسيد الكربون", 0.0, color=COC, px=100)
    elif i == 5: C("لا لون ولا ريحة", 0.0, color=RED, px=108)
    elif i == 6: step(c, u, 1); C("ما تنامش وهي شغالة", 0.3, color=GREEN, px=96)
    elif i == 7: step(c, u, 2); C("فتحة صغيرة في الشباك", 0.3, color=GREEN, px=94)
    elif i == 8: step(c, u, 3); C("صداع أو دوخة؟ اطلع", 0.3, color=YEL, px=94)
    elif i == 9: C("جهاز إنذار للغاز", 0.3, color=GREEN, px=104)


def cfg():
    return cfg_default("dark", sfx=[(when(0, 0.3), "click", 0.12), (when(0, 0.6), "whoosh", 0.06), (when(2, 0.1), "rise", 0.08),
                                     (when(4, 0.3), "rise", 0.08), (when(6, 0.4), "click", 0.12), (when(9, 0.3), "alarm", 0.10), (when(9, 0.6), "alarm", 0.08)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s23", cfg=cfg)
