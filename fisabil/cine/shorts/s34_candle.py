# -*- coding: utf-8 -*-
"""Physics of Danger daily short J34: a candle by an open window. The draft blows the curtain into the flame, thin
fabric ignites fast and the fire climbs to the ceiling, fed by the moving air.
    python fisabil/cine/shorts/s34_candle.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np
from neon_j04 import fire

SCRIPT = os.path.join(HERE, "films", "shorts", "S34_candle_window.md")
PRE = "FS-P034"; SECTION = {3, 6, 10}
CEIL = 620; WIN = (560, 960, 760, 1180)                     # window x0 x1 y0 y1 (sill at y1)
CANDLE = (520, 1180)                                        # candle on the sill-height shelf, left of the window
CURT = (WIN[0] - 40, WIN[0] + 140)                          # curtain x range when hanging still
_R = np.random.default_rng(34).random((60, 4))


def room(c, t, a=1.0, wind=1.0):
    dark(c); floor(c, FL, a)
    stroke(c, line((-200, CEIL), (W + 200, CEIL)), DIM, 5, 0.8 * a)
    w = skia.Path(); w.addRect(skia.Rect.MakeLTRB(WIN[0], WIN[1], WIN[2], WIN[3])); fill(c, w, (14, 18, 30), a); stroke(c, w, WHITE, 7, a)
    for j in range(4):                                       # night sky through the window
        x = WIN[0] + 60 + 90 * j; c.drawCircle(x, WIN[1] + 60 + 50 * (j % 2), 3, skia.Paint(AntiAlias=True, Color=col(WHITE, 0.6 * a)))
    stroke(c, line((WIN[0] - 80, WIN[1] - 20), (WIN[2] + 40, WIN[1] - 20)), WHITE, 6, a)      # curtain rod
    sh = skia.Path(); sh.addRect(skia.Rect.MakeLTRB(320, WIN[3], WIN[2] + 40, WIN[3] + 24)); fill(c, sh, (30, 28, 26), a); stroke(c, sh, WHITE, 5, a)
    for j in range(3):                                       # draft coming in
        ph = (t * 0.8 + j / 3) % 1.0
        arrow(c, WIN[2] - 40 - 300 * ph, WIN[1] + 120 + 110 * j, WIN[2] - 140 - 300 * ph, WIN[1] + 120 + 110 * j, CYAN, 5, 0.6 * wind * math.sin(ph * math.pi), head=16)

def curtain(c, t, sway=0.0, burn=0.0, a=1.0, top=None):
    """Curtain hanging from the rod; sway pulls its lower edge left toward the candle; burn 0..1 chars it from the bottom."""
    y0 = WIN[1] - 20; y1 = WIN[3] + 60
    for j in range(5):
        x0 = CURT[0] + 40 * j
        p = skia.Path(); p.moveTo(x0, y0)
        for m in range(1, 21):
            f = m / 20; y = lerp(y0, y1, f)
            p.lineTo(x0 + 14 * math.sin(f * 8 + t * 3 + j) - sway * 180 * f * f, y)
        col_ = RED if burn > 0.3 else (230, 220, 240)
        stroke(c, p, col_, 5, a, glow=0.3 + burn, trim=(clamp(burn * 0.9), 1.0) if burn > 0 else None)

def candle(c, x, y, t, a=1.0, lit=1.0, s=1.0, holder=True):
    b = skia.Path(); b.addRect(skia.Rect.MakeLTRB(x - 20 * s, y - 110 * s, x + 20 * s, y)); fill(c, b, (240, 230, 210), 0.25 * a); stroke(c, b, WHITE, 5, a)
    if holder: stroke(c, line((x - 50 * s, y), (x + 50 * s, y)), WHITE, 8, a)
    if lit > 0:
        fl = skia.Path(); h = 50 * s * (1 + 0.1 * math.sin(t * 13))
        fl.moveTo(x - 12 * s, y - 112 * s); fl.quadTo(x, y - 112 * s - 2 * h, x + 12 * s, y - 112 * s); fl.close()
        fill(c, fl, YEL, 0.5 * lit * a); stroke(c, fl, ORANGE, 4, lit * a, glow=1.2)
        glow_blob(c, x, y - 140 * s, 110 * s, ORANGE, 0.35 * lit * a)

def flames_on_curtain(c, t, k, a=1.0):
    if k <= 0: return
    h = lerp(80, WIN[3] + 60 - CEIL, k)
    fire(c, CURT[0] + 60 - 120 * (1 - k), WIN[3] + 60, 200, h, t, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # a lit candle next to an open window
        k = smooth(seg(u, 0.0, d))
        cam(c, lerp(1.9, 2.1, k), 620, 1010, t=t); room(c, t, wind=0.4)
        curtain(c, t, sway=0.15 * math.sin(t * 1.3)); candle(c, *CANDLE, t)
    elif i == 1:                                 # the draft moves the curtain toward the flame
        k = smooth(seg(u, 0.1 * d, 0.85 * d))
        cam(c, 2.1, 600, 1010, t=t); room(c, t, wind=1.0)
        curtain(c, t, sway=k); candle(c, *CANDLE, t)
    elif i == 2:                                 # in seconds the curtain is on fire
        k = seg(u, 0.0, d)
        cam(c, lerp(2.0, 1.6, k), 620, 980, t=t, shake=3 * k); room(c, t)
        curtain(c, t, sway=0.8, burn=0.3 * k); candle(c, *CANDLE, t)
        flames_on_curtain(c, t, 0.15 + 0.5 * k)
    elif i == 3:                                 # thin fabric catches fire very fast
        k = seg(u, 0.05 * d, 0.95 * d)
        cam(c, 1.0, CX, 1050, t=t); dark(c)
        for j in range(9):                                   # the weave, close up
            x = 160 + 95 * j; stroke(c, line((x, 700), (x, 1500)), (230, 220, 240), 6, 0.7)
            y = 760 + 85 * j; stroke(c, line((120, y), (960, y)), (230, 220, 240), 6, 0.7)
        fy = lerp(1500, 700, k)
        burnt = skia.Path(); burnt.addRect(skia.Rect.MakeLTRB(100, fy, 980, 1520)); fill(c, burnt, (20, 14, 12), 0.9)
        for j in range(8): fire(c, 160 + 110 * j, fy + 10, 90, 110 + 40 * math.sin(t * 5 + j), t, seed=j)
    elif i == 4:                                 # the fire climbs the curtain and the moving air feeds it
        k = smooth(seg(u, 0.0, d))
        cam(c, 1.6, 640, 960, t=t); room(c, t, wind=1.0)
        curtain(c, t, sway=0.5, burn=0.3 + 0.5 * k); candle(c, *CANDLE, t)
        flames_on_curtain(c, t, 0.5 + 0.4 * k)
        for j in range(3):
            ph = (t * 1.2 + j / 3) % 1.0
            arrow(c, 900 - 260 * ph, 1000 + 60 * j, 820 - 260 * ph, 1000 + 60 * j, CYAN, 7, math.sin(ph * math.pi), head=20)
    elif i == 5:                                 # it reaches the ceiling in under a minute
        k = seg(u, 0.0, d)
        cam(c, 1.4, 600, 960, t=t); room(c, t)
        curtain(c, t, sway=0.4, burn=1.0)
        flames_on_curtain(c, t, 1.0)
        sm = skia.Path(); sm.addRect(skia.Rect.MakeLTRB(-200, CEIL - 200, W + 200, CEIL + 120 * k)); fill(c, sm, (70, 70, 78), 0.7)
        clk = (330, 1020)
        fill(c, circle(*clk, 100), (16, 16, 22)); stroke(c, circle(*clk, 100), WHITE, 6, 1.0)
        arc = skia.Path(); arc.addArc(skia.Rect.MakeLTRB(clk[0] - 100, clk[1] - 100, clk[0] + 100, clk[1] + 100), -90, 359.9 * k * 0.9)
        stroke(c, arc, RED, 12, 1.0, glow=1.0)
        tx(c, ar_num(int(55 * k)) + " ث", clk[0], clk[1] + 10, 54, RED, 1.0, 1, maxw=180)
    elif i == 6:                                 # one: never leave a lit candle when you leave the room
        k = smooth(seg(u, 0.1 * d, 0.6 * d)); out = seg(u, 0.6 * d, 0.95 * d)
        cam(c, 1.55, 480, 1100, t=t); room(c, t, wind=0.3)
        curtain(c, t, sway=0.1); candle(c, *CANDLE, t, lit=1.0 - k)
        hx = lerp(330, 100, out)
        man(c, hx, t, facing=1 if out == 0 else -1, walk=1.0 if 0 < out < 1 else 0.0, lean=20 * k * (1 - out),
            hands=(None, at(hx, 1, 70, -150, lean=20 * k)) if out == 0 else (None, None))
        if out == 0 and 0 < k < 1:
            for j in range(3): stroke(c, line((420 + 20 * j, 1040), (470 + 20 * j, 1050)), CYAN, 4, 0.7, glow=0.5)
        check(c, 520, 860, 55, seg(u, 0.55 * d, 0.75 * d))
    elif i == 7:                                 # two: at least thirty centimetres from curtains and fabric
        k = smooth(seg(u, 0.1 * d, 0.6 * d))
        cam(c, 2.0, 520, 1040, t=t); room(c, t, wind=0.3)
        curtain(c, t, sway=0.1)
        cx = lerp(520, 380, k); candle(c, cx, CANDLE[1], t)
        a_ = seg(u, 0.5 * d, 0.7 * d)
        arrow(c, cx + 20, 1000, CURT[0] - 10, 1000, GREEN, 6, a_, head=16); arrow(c, CURT[0] - 10, 1000, cx + 20, 1000, GREEN, 6, a_, head=16)
        tx(c, ar_num(30) + " سم", (cx + CURT[0]) / 2, 930, 50, GREEN, a_, 1, maxw=240)
    elif i == 8:                                 # three: on something heavy that cannot tip
        k = seg(u, 0.1 * d, 0.6 * d)
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        tb = skia.Path(); tb.addRect(skia.Rect.MakeLTRB(80, 1300, 1000, 1330)); stroke(c, tb, WHITE, 6, 1.0)
        hb = skia.Path(); hb.addRoundRect(skia.Rect.MakeLTRB(220, 1230, 420, 1300), 16, 16); fill(c, hb, (60, 60, 68)); stroke(c, hb, GREEN, 6, 1.0, glow=0.8)
        candle(c, 320, 1230, t, s=1.3, holder=False)
        check(c, 320, 900, 60, seg(u, 0.3 * d, 0.5 * d))
        ang = 60 * ein(k)
        c.save(); c.translate(760, 1300); c.rotate(ang)
        stroke(c, line((0, 0), (0, -170)), WHITE, 5, 1.0); stroke(c, line((-30, 0), (30, 0)), WHITE, 5, 1.0)
        candle(c, 0, -170, t, s=1.0, holder=False); c.restore()
        xmark(c, 760, 900, 60, seg(u, 0.55 * d, 0.75 * d), 1.0, w=12)
    elif i == 9:                                 # and put it out before you sleep
        k = smooth(seg(u, 0.2 * d, 0.6 * d))
        cam(c, 1.5, 480, 1150, t=t); room(c, t, wind=0.2)
        bed = skia.Path(); bed.addRoundRect(skia.Rect.MakeLTRB(60, FL - 170, 480, FL - 80), 20, 20); stroke(c, bed, WHITE, 6, 1.0)
        curtain(c, t, sway=0.1); candle(c, *CANDLE, t, lit=1.0 - k)
        man(c, 420, t, facing=1, lean=15 * (1 - seg(u, 0.6 * d, d)), hands=(None, at(420, 1, 60, -140)))
        if k >= 1:
            for j in range(3):
                ph = (t * 0.5 + j / 3) % 1.0
                c.drawCircle(CANDLE[0] + 20 * math.sin(ph * 7), CANDLE[1] - 120 - 200 * ph, 10 + 20 * ph, skia.Paint(AntiAlias=True, Color=col((150, 150, 160), 0.4 * (1 - ph))))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("شمعة جنب شباك مفتوح", -1.0, px=100)
    elif i == 1: C("الهوا حرك الستارة… ناحية النار", 0.0, color=CYAN, px=82)
    elif i == 2: C("وفي ثواني، الستارة ولعت", 0.0, color=RED, px=92)
    elif i == 3: C("القماش الخفيف بيولع بسرعة أوي", 0.0, color=ORANGE, px=88)
    elif i == 4: C("والهوا بيغذيها", 0.0, color=RED, px=110)
    elif i == 5: C("للسقف في أقل من دقيقة", 0.0, color=RED, px=94)
    elif i == 6: step(c, u, 1); C("ما تسيب شمعة والعة", 0.3, color=GREEN, px=100)
    elif i == 7: step(c, u, 2); C("بعيد عن الستاير", 0.3, color=GREEN, px=104)
    elif i == 8: step(c, u, 3); C("على حاجة تقيلة ما تقعش", 0.3, color=GREEN, px=92)
    elif i == 9: C("وطفيها قبل ما تنام", 0.0, color=CYAN, px=100)


def cfg():
    return cfg_default("dark", sfx=[(when(2, 0.05), "crackle", 0.12), (when(2, 0.05), "boom", 0.07), (when(4, 0.2), "crackle", 0.10), (when(9, 0.6), "whoosh", 0.04)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s34", cfg=cfg)
