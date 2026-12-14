# -*- coding: utf-8 -*-
"""Physics of Danger daily short J19: a heater falls into the bath. Touching him closes the circuit: cut the power first.
    python fisabil/cine/shorts/s19_bath.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j01 import phone

SCRIPT = os.path.join(HERE, "films", "shorts", "S19_heater_bath.md")
PRE = "FS-P019"; SECTION = {3, 6, 10}
TUB = (420, 1020, FL - 300)                                # x0 x1 rim
WTR = FL - 200                                             # water level in the tub
SOCK = (980, 1000)
ELEC = (120, 220, 255)
_R = np.random.default_rng(19).random((60, 4))
BS = 1.5                                                    # the brother in the tub


def current(c, pts, t, a=1.0, w=9):
    p = skia.Path(); p.moveTo(*pts[0])
    for q in pts[1:]: p.lineTo(*q)
    stroke(c, p, ELEC, w, a, glow=1.4, dash=(34, 30), phase=-t * 500)

def heater(c, x, y, ang, t, a=1.0, on=1.0):
    c.save(); c.translate(x, y); c.rotate(ang)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-80, -60, 80, 60), 10, 10); fill(c, b, (30, 24, 20), a); stroke(c, b, WHITE, 5, a)
    for j in range(3): stroke(c, line((-60, -30 + 30 * j), (60, -30 + 30 * j)), ORANGE, 6, a * on, glow=1.2)
    c.restore()

def bathroom(c, t, a=1.0, lights=1.0):
    dark(c)
    for k in range(10): stroke(c, line((-200, 600 + k * 85), (W + 200, 600 + k * 85)), DIM, 2, 0.10 * a * lights, glow=0, core=False)
    floor(c, FL, a)
    s = skia.Path(); s.addRoundRect(skia.Rect.MakeLTRB(SOCK[0] - 36, SOCK[1] - 50, SOCK[0] + 36, SOCK[1] + 50), 8, 8); stroke(c, s, WHITE, 5, a)
    for dy in (-16, 16): c.drawCircle(SOCK[0], SOCK[1] + dy, 6, skia.Paint(AntiAlias=True, Color=col(WHITE, a)))
    glow_blob(c, CX, 560, 300, YEL, 0.12 * lights * a)

def tub_back(c, a=1.0):
    x0, x1, r = TUB
    p = skia.Path(); p.moveTo(x0, r); p.lineTo(x0 + 30, FL - 20); p.lineTo(x1 - 30, FL - 20); p.lineTo(x1, r); fill(c, p, (20, 24, 32), a)

def tub_front(c, t, a=1.0, live=0.0):
    x0, x1, r = TUB
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(x0 + 14, WTR, x1 - 14, FL - 24)); fill(c, w, CYAN, 0.22 * a)
    stroke(c, line((x0 + 14, WTR + 3 * math.sin(t * 3)), (x1 - 14, WTR - 3 * math.sin(t * 3))), CYAN, 5, a, glow=0.8)
    if live > 0:
        for j in range(10):
            q = _R[j]; ph = (t * 2 + q[0]) % 1.0
            xx = lerp(x0 + 40, x1 - 40, q[1]); yy = lerp(WTR + 20, FL - 40, q[2])
            stroke(c, line((xx, yy), (xx + 30 * math.cos(t * 9 + j), yy + 30 * math.sin(t * 7 + j))), ELEC, 4, live * a * math.sin(ph * math.pi), glow=1.4)
        c.drawRect(skia.Rect.MakeLTRB(x0 + 14, WTR, x1 - 14, FL - 24), skia.Paint(Color=col(ELEC, 0.10 * live * a * (0.6 + 0.4 * math.sin(t * 20)))))
    p = skia.Path(); p.moveTo(x0 - 20, r); p.lineTo(x0 + 30, FL - 20); p.lineTo(x1 - 30, FL - 20); p.lineTo(x1 + 20, r); p.close()
    stroke(c, p, WHITE, 7, a)
    for xx in (x0 + 50, x1 - 50): stroke(c, line((xx, FL - 20), (xx, FL)), WHITE, 7, a)

def brother(c, t, a=1.0, fear=0.0, trem=0.0, arm=None):
    hp = (TUB[0] + 180, WTR + 60)
    figure(c, hp, BS, t, a, facing=1, lean=-28, gaze=0.4, fear=fear, tremble=trem, arm_len=52,
           feet=((TUB[1] - 120, WTR + 70), (TUB[1] - 100, WTR + 60)), knee=(1, 1),
           hands=((hp[0] + 40, WTR + 20), arm or (hp[0] + 120, WTR + 10)))
    return hp

def cord(c, hx, hy, a=1.0, live=0.0, t=0.0):
    p = skia.Path(); p.moveTo(SOCK[0], SOCK[1] + 30); p.cubicTo(SOCK[0] - 40, SOCK[1] + 200, hx + 120, hy - 200, hx, hy)
    stroke(c, p, WHITE, 5, a, glow=0.2)
    if live > 0: stroke(c, p, ELEC, 7, live * a, glow=1.4, dash=(30, 26), phase=-t * 500)

def panel(c, x, y, s, k, t, a=1.0):
    """Breaker panel; k 0..1 flips the main switch down (off)."""
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 170 * s, y - 230 * s, x + 170 * s, y + 230 * s), 14, 14); fill(c, b, (22, 24, 30), a); stroke(c, b, WHITE, 6, a)
    for j in range(6):
        bx = x - 110 * s + (j % 3) * 110 * s; by = y + 30 * s + (j // 3) * 110 * s
        r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(bx - 30 * s, by - 40 * s, bx + 30 * s, by + 40 * s)); stroke(c, r, DIM, 4, a)
        stroke(c, line((bx, by - 20 * s), (bx, by + 10 * s)), DIM, 8, a)
    mx, my = x, y - 120 * s
    r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(mx - 70 * s, my - 70 * s, mx + 70 * s, my + 70 * s)); stroke(c, r, RED if k < 0.5 else GREEN, 6, a, glow=1.0)
    ly = lerp(my - 40 * s, my + 40 * s, smooth(k))
    stroke(c, line((mx, my), (mx, ly)), WHITE, 18 * s, a)
    return (mx, ly)

def rcd(c, x, y, s, k, t, a=1.0):
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(x - 150 * s, y - 220 * s, x + 150 * s, y + 220 * s), 16, 16); fill(c, b, (24, 26, 32), a); stroke(c, b, WHITE, 6, a)
    stroke(c, circle(x + 70 * s, y + 120 * s, 26 * s), YEL, 5, a, glow=0.8); text(c, "T", x + 70 * s, y + 122 * s, 28 * s, YEL, a, maxw=40)
    ly = lerp(y - 110 * s, y - 20 * s, smooth(k))
    stroke(c, line((x - 40 * s, y - 60 * s), (x - 40 * s, ly)), GREEN if k > 0.5 else RED, 26 * s, a, glow=0.8)
    text(c, "قاطع التسريب", x, y + 290 * s, 46 * s, WHITE, a, maxw=420)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the heater slides off the edge into the bath, with him in it
        k = ein(seg(u, 0.15 * d, 0.5 * d)); live = seg(u, 0.5 * d, 0.6 * d)
        cam(c, 1.3, 700, 1010, t=t, shake=6 * live * (1 - seg(u, 0.6 * d, d))); bathroom(c, t, lights=1 - 0.3 * live)
        tub_back(c); brother(c, t, fear=live, trem=live)
        hx, hy = lerp(TUB[1] - 60, TUB[1] - 200, k), lerp(TUB[2] - 70, WTR + 60, k)
        cord(c, hx, hy, live=live, t=t); heater(c, hx, hy, lerp(0, 70, k), t)
        tub_front(c, t, live=live)
        if 0.5 * d < u < 0.7 * d: splash(c, hx, WTR, seg(u, 0.5 * d, 0.7 * d))
    elif i == 1:                                 # your hand goes to pull him out
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 1.2, 560, 980, t=t); bathroom(c, t, lights=0.7)
        tub_back(c); hp = brother(c, t, fear=1.0, trem=1.0, arm=(TUB[0] + 120, WTR - 120))
        heater(c, TUB[1] - 200, WTR + 60, 70, t); cord(c, TUB[1] - 200, WTR + 60, live=1.0, t=t)
        tub_front(c, t, live=1.0)
        hand = mix((280, 1100), (TUB[0] + 130, WTR - 120), k)
        man(c, 220, t, s=1.8, facing=1, lean=12 * k, fear=0.4, hands=(None, hand))
    elif i == 2:                                 # touch him and the current runs through you too
        cam(c, 1.2, 560, 980, t=t, shake=4); bathroom(c, t, lights=0.6)
        tub_back(c); brother(c, t, fear=1.0, trem=1.0, arm=(TUB[0] + 120, WTR - 120))
        heater(c, TUB[1] - 200, WTR + 60, 70, t); cord(c, TUB[1] - 200, WTR + 60, live=1.0, t=t)
        tub_front(c, t, live=1.0)
        hand = (TUB[0] + 130, WTR - 120)
        man(c, 220, t, s=1.8, facing=1, lean=12, fear=1.0, red=0.4, tremble=1.0, hands=(None, hand))
        k = seg(u, 0.1 * d, 0.4 * d)
        current(c, [(TUB[0] + 180, WTR + 40), hand, at(220, 1, 20, -110, s=1.8, lean=12), (220, FL - 50), (230, FL)], t, a=k)
        glow_blob(c, 220, FL, 160, ELEC, 0.5 * k)
    elif i == 3:                                 # water with salts in it conducts
        cam(c, 1.0, CX, 960, t=t); dark(c)
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(120, 760, 960, 1640), 30, 30); fill(c, b, CYAN, 0.12); stroke(c, b, CYAN, 6, 1.0, glow=0.8)
        for j in range(14):
            q = _R[j + 20]; drift = (t * 120 * (1 if j % 2 else -1)) % 760
            x = 160 + (q[0] * 760 + drift) % 760; y = 820 + q[1] * 760
            pos = j % 2 == 0; colr = ORANGE if pos else ELEC
            stroke(c, circle(x, y, 34), colr, 5, 1.0, glow=0.9); text(c, "+" if pos else "−", x, y + 2, 44, colr, 1.0, maxw=60)
        k = seg(u, 0.4 * d, 0.6 * d)
        current(c, [(60, 1200), (1020, 1200)], t, a=k, w=12)
    elif i in (4, 5):                            # the water and his body are now part of the circuit (and so is whoever touches him)
        cam(c, 1.1, 560, 1000, t=t); bathroom(c, t, lights=0.6)
        tub_back(c); brother(c, t, fear=1.0, trem=1.0, arm=(TUB[0] + 120, WTR - 120))
        heater(c, TUB[1] - 200, WTR + 60, 70, t)
        tub_front(c, t, live=1.0)
        k = seg(u, 0.1 * d, 0.5 * d)
        current(c, [(SOCK[0], SOCK[1] + 40), (SOCK[0] - 40, SOCK[1] + 250), (TUB[1] - 200, WTR + 40), (TUB[0] + 220, WTR + 30), (TUB[0] + 200, FL - 30), (TUB[0] + 160, FL), (-50, FL)], t, a=k)
        if i == 5:
            v = smooth(seg(u, 0.25 * d, 0.6 * d)); hand = (TUB[0] + 130, WTR - 120)
            man(c, 220, t, s=1.8, facing=1, lean=12, fear=v, red=0.4 * v, tremble=v, hands=(None, mix((280, 1100), hand, v)))
            if v > 0.95: current(c, [hand, at(220, 1, 20, -110, s=1.8, lean=12), (220, FL)], t)
            stroke(c, circle(240, FL - 280, 270), RED, 6, seg(u, 0.6 * d, 0.7 * d), glow=1.0)
    elif i == 6:                                 # one: run to the panel and switch off the main breaker
        k = smooth(seg(u, 0.35 * d, 0.6 * d))
        cam(c, 1.0, CX, 1000, t=t); dark(c); floor(c, FL)
        sw = panel(c, 650, 1060, 1.3, k, t)
        man(c, 300, t, s=1.8, facing=1, lean=8, hands=(None, mix(at(300, 1, 40, -80, s=1.8), (sw[0] - 10, sw[1] + 10), smooth(seg(u, 0.05 * d, 0.35 * d)))))
        if k > 0.5: glow_blob(c, 650, 900, 200, GREEN, 0.4 * k)
        text(c, "طبلون", 650, 1440, 56, WHITE, 1.0, maxw=300)
    elif i == 7:                                 # two: only once the power is off: lift him out, call the ambulance
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 1.2, 560, 980, t=t); bathroom(c, t, lights=0.0)
        tub_back(c)
        hp = brother(c, t, fear=0.3, arm=mix((TUB[0] + 120, WTR - 120), (TUB[0] + 60, WTR - 300), k))
        heater(c, TUB[1] - 200, WTR + 60, 70, t, on=0.0); tub_front(c, t)
        man(c, 220, t, s=1.8, facing=1, lean=lerp(12, -6, k), hands=(mix((TUB[0] + 120, WTR - 120), (TUB[0] + 60, WTR - 300), k), mix((TUB[0] + 130, WTR - 120), (TUB[0] + 70, WTR - 300), k)))
        phone(c, 880, 1000, 1.2, t, ringing=seg(u, 0.6 * d, d))
        text(c, "١٢٣", 880, 1160, 60, RED, seg(u, 0.6 * d, 0.8 * d), maxw=200)
    elif i == 8:                                 # three: fit an RCD, it trips in under a second
        k = seg(u, 0.45 * d, 0.55 * d)
        cam(c, 1.0, CX, 960, t=t); dark(c)
        rcd(c, 380, 1100, 1.4, k, t)
        r = seg(u, 0.1 * d, 0.45 * d)
        ring(c, 790, 1100, 150, 1 - r if k < 1 else 0.0, "", YEL, 1.0)
        tx(c, "< ١ ثانية", 790, 1100, 66, GREEN if k >= 1 else YEL, 1.0, 1, maxw=290)
        check(c, 790, 1380, 70, seg(u, 0.6 * d, 0.85 * d))
    elif i == 9:                                 # no electrical device near the bath
        cam(c, 1.1, 560, 1000, t=t); bathroom(c, t)
        tub_back(c); tub_front(c, t)
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        for j, (x0, y0) in enumerate(((TUB[1] - 80, TUB[2] - 60), (TUB[0] + 40, TUB[2] - 60))):
            x = lerp(x0, -200 + 0 * j, k) if j == 0 else lerp(x0, -260, k)
            heater(c, x, y0, 0, t) if j == 0 else phone(c, x, y0 - 30, 0.9, t)
        for xx in (TUB[0] - 60, TUB[1] + 60):
            xmark(c, xx, TUB[2] - 120, 60, seg(u, 0.6 * d, 0.8 * d), 1.0, w=10)
        stroke(c, circle(CX, TUB[2] + 40, 380), RED, 5, seg(u, 0.55 * d, 0.7 * d), glow=0.8, dash=(26, 18))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("الدفاية وقعت في البانيو", -1.0, px=96)
    elif i == 1: C("تشده من المية؟", 0.0, color=YEL, px=104)
    elif i == 2: C("الكهربا هتعدي فيك", 0.0, color=RED, px=100)
    elif i == 3: C("المية بالأملاح بتوصل", 0.0, color=ELEC, px=96)
    elif i == 4: C("المية وجسمه = الدايرة", 0.0, color=ELEC, px=96)
    elif i == 5: C("اللي يلمسه يقفل الدايرة", 0.0, color=RED, px=90)
    elif i == 6: step(c, u, 1); C("اقفل السكينة الرئيسية", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("بعد ما تتقطع… طلعه", 0.3, color=GREEN, px=96)
    elif i == 8: step(c, u, 3); C("قاطع التسريب", 0.3, color=GREEN, px=110)
    elif i == 9: C("ولا جهاز جنب البانيو", 0.3, color=RED, px=96)


def cfg():
    return cfg_default("dark", sfx=[(when(0, 0.5), "drop", 0.16), (when(0, 0.52), "crackle", 0.16), (when(2, 0.1), "crackle", 0.14),
                                     (when(3, 0.4), "rise", 0.08), (when(6, 0.4), "click", 0.16), (when(6, 0.45), "boom", 0.06),
                                     (when(8, 0.5), "click", 0.16)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s19", cfg=cfg)
