# -*- coding: utf-8 -*-
"""Physics of Danger daily short J42: clothes against the side of an escalator. The steps move, the side panel does not,
and the small gap between them catches cloth and laces; the comb at the end drags anything caught down.
    python fisabil/cine/shorts/s42_escalator.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from s39_balcony import kid

SCRIPT = os.path.join(HERE, "films", "shorts", "S42_escalator.md")
PRE = "FS-P042"; SECTION = {3, 6, 10}
B0, B1 = (-200, 1900), (860, 1060)                          # escalator incline (bottom-left to top landing)
TOPY = B1[1]; SW = 96                                       # landing height; step width along x
SPEED = 70                                                  # px/s along x
CLOTH = (255, 120, 160)
_R = np.random.default_rng(42).random((40, 4))


def inc_y(x):
    k = (x - B0[0]) / (B1[0] - B0[0]); return lerp(B0[1], B1[1], clamp(k))

def escalator(c, t, a=1.0, run=1.0, stop_t=None, rail=True):
    dark(c)
    tt = t if stop_t is None else min(t, stop_t)
    off = (tt * SPEED * run) % SW
    p = skia.Path(); x = B0[0] - SW + off; p.moveTo(x, inc_y(x))
    while x < B1[0]:
        y = inc_y(x); p.lineTo(x, y - (inc_y(x) - inc_y(x + SW))); p.lineTo(min(x + SW, B1[0]), inc_y(x + SW)); x += SW
    p.lineTo(W + 300, TOPY)
    q = skia.Path(p); q.lineTo(W + 300, H + 500); q.lineTo(B0[0] - SW, H + 500); q.close()
    fill(c, q, (22, 22, 30), a); stroke(c, p, WHITE, 6, a, glow=0.4)
    sk = skia.Path(); sk.moveTo(B0[0], B0[1] + 40); sk.lineTo(B1[0], B1[1] + 40); sk.lineTo(W + 300, TOPY + 40)   # side panel edge
    stroke(c, sk, DIM, 5, a)
    hr = skia.Path(); hr.moveTo(B0[0], B0[1] - 330); hr.lineTo(B1[0], B1[1] - 330); hr.quadTo(B1[0] + 120, B1[1] - 330, B1[0] + 140, B1[1] - 200)
    if rail: stroke(c, hr, ORANGE, 10, a, glow=0.7)
    comb(c, B1[0], TOPY, a)

def comb(c, x, y, a=1.0, s=1.0):
    stroke(c, line((x - 6 * s, y), (x + 140 * s, y)), YEL, 7, a, glow=0.7)
    for j in range(6): stroke(c, line((x + j * 14 * s, y), (x - 10 * s + j * 14 * s, y + 18 * s)), YEL, 4, a)

def rider(c, x, t, a=1.0, lean=0.0, fear=0.0, gaze=0.5, s=1.6, hands=(None, None)):
    """A person standing on the moving steps (feet on the tread at x)."""
    y = inc_y(x + SW / 2) - (inc_y(x) - inc_y(x + SW))
    hp = (x + 20, y - LEG * s)
    figure(c, hp, s, t, a, facing=1, lean=lean, fear=fear, gaze=gaze, hands=hands)
    return hp

def hem(c, hp, s, to, t, a=1.0, taut=0.0, color=CLOTH):
    """A long coat hem / scarf end from the body to a point (to)."""
    p0 = point(hp, s, 1, 0, -30, -40)
    mid = (lerp(p0[0], to[0], 0.5) - 30 * (1 - taut), lerp(p0[1], to[1], 0.5) + 40 * (1 - taut) + 6 * math.sin(t * 3))
    p = skia.Path(); p.moveTo(*p0); p.quadTo(mid[0], mid[1], *to)
    stroke(c, p, color, 12, a, glow=0.8)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # on the escalator, the hem of your clothes against the side
        k = seg(u, 0.0, d)
        x = lerp(200, 330, k)
        cam(c, lerp(1.0, 1.25, smooth(k)), x + 140, inc_y(x) - 350, t=t); escalator(c, t)
        hp = rider(c, x, t)
        tip = (x - 70, inc_y(x - 70) + 30)
        hem(c, hp, 1.6, tip, t)
        stroke(c, circle(*tip, 40), RED, 5, seg(u, 0.4 * d, 0.6 * d), glow=0.8)
    elif i == 1:                                 # the escalator pulls... and you do not notice
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        x = 330 + 50 * seg(u, 0, d)
        cam(c, 1.5, x + 40, inc_y(x) - 330, t=t); escalator(c, t)   # head clear of the caption
        hp = rider(c, x, t, gaze=0.8)
        tip = (x - 70 - 60 * k, inc_y(x - 70 - 60 * k) + 34)
        hem(c, hp, 1.6, tip, t, taut=k)
        for j in range(3):
            ph = (u * 1.2 + j / 3) % 1.0
            arrow(c, tip[0] + 10 - 60 * ph, tip[1] + 30 + 40 * ph, tip[0] - 40 - 60 * ph, tip[1] + 70 + 40 * ph, RED, 5, k * (1 - ph), head=14)
    elif i == 2:                                 # ...until you reach the end
        k = smooth(seg(u, 0.05 * d, 0.7 * d))
        x = lerp(560, 700, k)
        cam(c, 1.5, 760, TOPY - 200, t=t, shake=6 * seg(k, 0.85, 1.0)); escalator(c, t)
        hp = rider(c, x, t, lean=-25 * seg(k, 0.6, 1.0), fear=seg(k, 0.5, 1.0), gaze=-0.3)
        tip = (B1[0] + 6, TOPY + 8)
        hem(c, hp, 1.6, tip, t, taut=1.0)
        glow_blob(c, *tip, 110, RED, 0.6 * seg(k, 0.6, 1.0))
    elif i == 3:                                 # the steps move, the side is fixed, a small gap between them
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = seg(u, 0.0, 0.3 * d)
        sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(80, 720, 1000, 1000)); fill(c, sk, (40, 40, 50), k); stroke(c, sk, WHITE, 6, k)
        off = (t * 120) % 180
        for j in range(-1, 7):
            x0 = 80 + j * 180 + off
            st = skia.Path(); st.addRect(skia.Rect.MakeLTRB(max(80, x0 + 6), 1040, min(1000, x0 + 174), 1300))
            if x0 + 174 > 80 and x0 < 1000: fill(c, st, (30, 30, 40), k); stroke(c, st, CYAN, 5, k, glow=0.6)
        arrow(c, 300, 1380, 780, 1380, CYAN, 7, seg(u, 0.2 * d, 0.4 * d), head=22)
        stroke(c, line((80, 1020), (1000, 1020)), YEL, 4, seg(u, 0.4 * d, 0.6 * d), glow=1.0)
        for yy in (1000, 1040): stroke(c, line((960, yy), (1020, yy)), YEL, 5, seg(u, 0.5 * d, 0.7 * d))
    elif i == 4:                                 # cloth or a shoelace slips in, and the motor does not stop
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        sk = skia.Path(); sk.addRect(skia.Rect.MakeLTRB(80, 720, 1000, 1000)); fill(c, sk, (40, 40, 50)); stroke(c, sk, WHITE, 6)
        off = (t * 120) % 180
        for j in range(-1, 7):
            x0 = 80 + j * 180 + off
            st = skia.Path(); st.addRect(skia.Rect.MakeLTRB(max(80, x0 + 6), 1040, min(1000, x0 + 174), 1300))
            if x0 + 174 > 80 and x0 < 1000: fill(c, st, (30, 30, 40)); stroke(c, st, CYAN, 5, 1.0, glow=0.6)
        lace = skia.Path(); lace.moveTo(200, 1250); lace.quadTo(360, 1150, lerp(420, 700, k), 1020)
        stroke(c, lace, WHITE, 8, 1.0, glow=0.6); stroke(c, line((lerp(420, 700, k), 1020), (lerp(420, 900, k), 1020)), RED, 8, k, glow=1.0)
        gx, gy = 540, 1560                        # the motor's gear keeps turning
        g = skia.Path()
        for m in range(16):
            an = t * 3 + m * math.pi / 8; r = 110 if m % 2 == 0 else 85
            (g.moveTo if m == 0 else g.lineTo)(gx + r * math.cos(an), gy + r * math.sin(an))
        g.close(); stroke(c, g, ORANGE, 6, 1.0, glow=0.8); stroke(c, circle(gx, gy, 30), ORANGE, 5, 1.0)
    elif i == 5:                                 # at the end, the comb drags anything caught down
        k = smooth(seg(u, 0.1 * d, 0.8 * d))
        cam(c, 2.2, B1[0] + 20, TOPY + 20, t=t); escalator(c, t, rail=False)
        cl = skia.Path(); cl.moveTo(B1[0] - 150, TOPY - 60); cl.quadTo(B1[0] - 40, TOPY - 30, B1[0] + 4, lerp(TOPY - 4, TOPY + 90, k))
        stroke(c, cl, CLOTH, 12, 1.0, glow=0.8)
        arrow(c, B1[0] + 60, TOPY + 30, B1[0] + 60, TOPY + 120, RED, 6, seg(u, 0.3 * d, 0.5 * d), head=16)
        comb(c, B1[0], TOPY)
    elif i == 6:                                 # one: stand in the middle of the step, away from the sides
        cam(c, 1.0, CX, 1060, t=t); dark(c)
        st = skia.Path(); st.addRoundRect(skia.Rect.MakeLTRB(240, 800, 840, 1500), 20, 20); fill(c, st, (30, 30, 40)); stroke(c, st, WHITE, 6)
        for j in range(14): stroke(c, line((280 + j * 40, 840), (280 + j * 40, 1460)), DIM, 3, 0.6)
        for x0 in (240, 780):
            r = skia.Path(); r.addRect(skia.Rect.MakeLTRB(x0, 800, x0 + 60, 1500)); fill(c, r, RED, 0.25 * seg(u, 0.2 * d, 0.4 * d))
        g = skia.Path(); g.addRect(skia.Rect.MakeLTRB(400, 820, 680, 1480)); fill(c, g, GREEN, 0.18 * seg(u, 0.4 * d, 0.6 * d))
        for dx in (-50, 50):
            fp = skia.Path(); fp.addOval(skia.Rect.MakeLTRB(540 + dx - 40, 1040, 540 + dx + 40, 1260)); fill(c, fp, WHITE, seg(u, 0.4 * d, 0.6 * d))
        check(c, 540, 700, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 7:                                 # two: tie your laces and gather the hem of your clothes
        cam(c, 1.0, CX, 1060, t=t); dark(c); floor(c, 1500)
        k = smooth(seg(u, 0.1 * d, 0.5 * d))
        sh = skia.Path(); sh.moveTo(180, 1500); sh.lineTo(180, 1330); sh.quadTo(300, 1300, 420, 1360); sh.lineTo(620, 1420); sh.quadTo(680, 1450, 660, 1500); sh.close()
        fill(c, sh, (30, 30, 40)); stroke(c, sh, WHITE, 7, 1.0, glow=0.5)
        if k < 1:
            for sgn in (-1, 1):
                lp = skia.Path(); lp.moveTo(380, 1360); lp.quadTo(380 + 60 * sgn, 1430, 360 + 90 * sgn * (1 - k), 1500 - 60 * k)
                stroke(c, lp, WHITE, 6, 1.0)
        for sgn in (-1, 1):
            bw = skia.Path(); bw.addOval(skia.Rect.MakeLTRB(380 + (0 if sgn > 0 else -60), 1300, 380 + (60 if sgn > 0 else 0), 1350))
            stroke(c, bw, GREEN, 6, k, glow=0.8)
        check(c, 880, 760, 45, seg(u, 0.7 * d, 0.9 * d))
    elif i == 8:                                 # three: if someone is caught, press the red stop button
        k = seg(u, 0.25 * d, 0.35 * d)
        cam(c, 1.3, 760, TOPY - 60, t=t); escalator(c, t, stop_t=K.T[8] - K.CUT + 0.35 * d)
        bx, by = B1[0] + 160, TOPY - 120
        nb = skia.Path(); nb.addRoundRect(skia.Rect.MakeLTRB(bx - 50, by - 60, bx + 50, TOPY), 12, 12); stroke(c, nb, WHITE, 5, 1.0)
        c.drawCircle(bx, by, 26, skia.Paint(AntiAlias=True, Color=col(RED)))
        glow_blob(c, bx, by, 80, RED, 0.4 + 0.4 * k)
        palm(c, lerp(bx + 220, bx + 30, smooth(seg(u, 0.05 * d, 0.3 * d))), by + 10, 0.9, ang=180)
        check(c, bx - 190, by - 70, 42, seg(u, 0.5 * d, 0.7 * d))
    elif i == 9:                                 # and children: their hand in yours
        k = seg(u, 0.0, d)
        x = lerp(220, 330, k)
        cam(c, 1.3, x + 100, inc_y(x) - 340, t=t); escalator(c, t)
        hp = rider(c, x, t, gaze=0.6, hands=(None, None))
        kx = x + SW + 20
        ky = inc_y(kx + SW / 2) - (inc_y(kx) - inc_y(kx + SW))
        kid(c, (kx + 10, ky - 44 * 1.1), 1.1, t, f=1, hands=(None, None))
        h = ((hp[0] + kx) / 2 + 20, hp[1] - 20)
        figure(c, hp, 1.6, t, 1.0, facing=1, gaze=0.6, hands=(None, h), parts="front")
        glow_blob(c, h[0], h[1], 60, GREEN, 0.5 * seg(u, 0.2 * d, 0.4 * d))
    else:
        outro(c, u, d, i, t)
    c.restore()

    if i == 0: C("طرف هدومك لازق في جنب السلم", -1.0, px=84)
    elif i == 1: C("السلم بيشد… وانت مش واخد بالك", 0.0, color=RED, px=80)
    elif i == 2: C("لحد ما توصل لآخره", 0.0, color=RED, px=104)
    elif i == 3: C("السلالم بتتحرك… والجنب ثابت", 0.0, color=YEL, px=84)
    elif i == 4: C("والموتور ما بيقفش", 0.0, color=RED, px=104)
    elif i == 5: C("بيسحب أي حاجة لتحت", 0.0, color=RED, px=100)
    elif i == 6: step(c, u, 1); C("اقف في نص السلم… بعيد عن الجنب", 0.3, color=GREEN, px=80)
    elif i == 7: step(c, u, 2); C("اربط رباط جزمتك… ولم هدومك", 0.3, color=GREEN, px=82)
    elif i == 8: step(c, u, 3); C("زرار الوقوف الأحمر", 0.3, color=GREEN, px=100)
    elif i == 9: C("الأطفال… إيدهم في إيدك", 0.0, color=GREEN, px=96)


def cfg():
    return cfg_default("urgent", sfx=[(when(2, 0.6), "boom", 0.07), (when(8, 0.3), "click", 0.12)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s42", cfg=cfg)
