# -*- coding: utf-8 -*-
"""Physics of Danger daily short J14: the last jump lead sparks; a battery gives off hydrogen; connect it away from the battery.
    python fisabil/cine/shorts/s14_jumpstart.py sheet - OUT.png [a b] | render - OUT.mp4 | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from neon_short import *                                   # noqa: F401,F403
import numpy as np

SCRIPT = os.path.join(HERE, "films", "shorts", "S14_jumpstart_spark.md")
PRE = "FS-P014"; SECTION = {3, 6, 10}
ACID = (190, 255, 90); H2C = (150, 220, 255)
_R = np.random.default_rng(14).random((60, 4))
DEAD, GOOD, BLOCK = (300, 1120), (780, 1120), (300, 1560)


def car_side(c, x, y, s, t, flip=1, a=1.0, lights=1.0, hood=0.0):
    """Neon car (film rig), wheels on y, nose toward +x (flip=-1: toward -x). hood 0..1 lifts the bonnet."""
    c.save(); c.translate(x, y); c.scale(s * flip, s); c.translate(0, -G)
    N.car(c, 0, t, a=a * (0.55 + 0.45 * lights), occupant=False)
    if hood > 0:
        c.save(); c.translate(0, G); c.scale(N.CS, N.CS)
        hp = skia.Path(); hp.moveTo(204, -197); hp.lineTo(204 + 130 * math.cos(math.radians(-55 * hood)), -197 + 130 * math.sin(math.radians(-55 * hood)) - 10)
        stroke(c, hp, WHITE, 7, a); c.restore()
    c.restore()

def battery(c, x, y, s, t, a=1.0, dead=False, label=None, crack=0.0):
    c.save(); c.translate(x, y); c.scale(s, s)
    b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(-150, -100, 150, 100), 14, 14); fill(c, b, (22, 24, 30), a); stroke(c, b, WHITE, 6, a)
    for sg, colr, sym in ((-1, RED, "+"), (1, DIM if dead else CYAN, "−")):
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(sg * 90 - 22, -140, sg * 90 + 22, -100)); fill(c, p, colr, 0.5 * a); stroke(c, p, colr, 5, a, glow=0.8)
        text(c, sym, sg * 90, -40, 70, colr, a, maxw=80)
    lv = 0.15 if dead else 0.9
    c.drawRect(skia.Rect.MakeLTRB(-60, 50, -60 + 120 * lv, 72), skia.Paint(Color=col(RED if dead else GREEN, a)))
    stroke(c, line((-62, 48), (62, 48), (62, 74), (-62, 74), (-62, 48)), DIM, 3, a, glow=0)
    if crack > 0:
        for j in range(5):
            an = -2.6 + j * 0.5; stroke(c, line((0, -100), (160 * math.cos(an) * crack, -100 + 120 * math.sin(an) * crack)), WHITE, 4, a, glow=0.8)
    c.restore()
    if label: text(c, label, x, y + 150 * s, 48, RED if dead else GREEN, a, maxw=300)

def post(bat, sg, s=1.0): return (bat[0] + sg * 90 * s, bat[1] - 140 * s)

def clamp_(c, x, y, colr, a=1.0, ang=0.0, s=1.0, open_=0.0):
    c.save(); c.translate(x, y); c.rotate(ang); c.scale(s, s)
    for sg in (-1, 1):
        p = skia.Path(); p.moveTo(0, 0); p.lineTo(sg * (18 + 14 * open_), -70); p.lineTo(sg * (10 + 10 * open_), -110)
        stroke(c, p, colr, 12, a, glow=0.8)
    c.restore()

def cable(c, p0, p1, colr, a=1.0, k=1.0, sag=120):
    p = skia.Path(); p.moveTo(*p0); p.cubicTo(p0[0], p0[1] - sag, p1[0], p1[1] - sag, p1[0], p1[1])
    stroke(c, p, colr, 10, a, glow=0.9, trim=(0, k))

def spark(c, x, y, t, k, a=1.0, r=120):
    if k <= 0: return
    glow_blob(c, x, y, r * 1.6, YEL, 0.7 * k * a); glow_blob(c, x, y, r * 0.7, WHITE, 0.8 * k * a)
    for j in range(14):
        an = j * 0.45 + 3 * t; rr = r * (0.5 + _R[j][0])
        stroke(c, line((x, y), (x + rr * math.cos(an), y + rr * math.sin(an))), YEL, 4, k * a, glow=1.2)

def h2(c, x, y, s, a=1.0):
    for dx in (-18, 18): c.drawCircle(x + dx * s, y, 22 * s, skia.Paint(AntiAlias=True, Color=col(H2C, 0.85 * a)))
    text(c, "H", x - 18 * s, y + 2, 22 * s, (10, 20, 40), a, maxw=40 * s); text(c, "H", x + 18 * s, y + 2, 22 * s, (10, 20, 40), a, maxw=40 * s)

def engine_block(c, x, y, a=1.0, hi=0.0):
    p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(x - 170, y - 110, x + 170, y + 110), 20, 20); fill(c, p, (24, 26, 32), a); stroke(c, p, WHITE, 6, a)
    for j in range(4): stroke(c, circle(x - 105 + 70 * j, y - 40, 22), DIM, 4, a, glow=0)
    stroke(c, circle(x + 110, y + 50, 18), YEL if hi else DIM, 6, a, glow=hi)
    text(c, "حديد الموتور", x, y + 170, 46, WHITE, a, maxw=360)

def diagram(c, t, stage, u, d, a=1.0):
    """Top-down hook-up: dead battery (left), engine metal (below it), good battery (right).
    stage 1: red + to +; 2: black on the good battery -; 3: last black on the engine metal; 4: unhook in reverse."""
    battery(c, *DEAD, 1.0, t, a, dead=True, label="فاضية"); battery(c, *GOOD, 1.0, t, a, label="سليمة")
    engine_block(c, *BLOCK, a, hi=1.0 if stage >= 3 else 0.0)
    k = smooth(seg(u, 0.25 * d, 0.75 * d))
    red_k = 1.0 if stage > 1 else k; blk_k = (1.0 if stage > 2 else k) if stage >= 2 else 0.0
    last_k = k if stage == 3 else (1.0 if stage > 3 else 0.0)
    if stage == 4:                                   # reverse: last black off first
        r = seg(u, 0.1 * d, 0.9 * d); last_k = 1 - seg(r, 0.0, 0.3); blk_k = 1 - seg(r, 0.3, 0.6); red_k = 1 - seg(r, 0.6, 0.95)
    if red_k > 0:
        cable(c, post(DEAD, -1), post(GOOD, -1), RED, a, red_k, sag=260)
        clamp_(c, *post(DEAD, -1), RED, a); clamp_(c, *post(GOOD, -1), RED, a * seg(red_k, 0.95, 1.0))
    if blk_k > 0:
        b0 = post(GOOD, 1); b1 = (b0[0] - 40, b0[1] + 380)
        clamp_(c, *b0, CYAN, a); cable(c, b0, (BLOCK[0] + 110, BLOCK[1] + 50) if last_k > 0 else b1, CYAN, a, blk_k if stage == 2 else 1.0, sag=-60)
    if last_k > 0 and stage >= 3:
        bp = (BLOCK[0] + 110, BLOCK[1] + 50)
        clamp_(c, *bp, CYAN, a * seg(last_k, 0.9, 1.0), ang=0.4)
        if stage == 3: spark(c, bp[0], bp[1], t, seg(u, 0.72 * d, 0.8 * d) * (1 - seg(u, 0.85 * d, d)), a, r=60)
    for n_, pnt, on in ((1, post(DEAD, -1), red_k), (2, post(GOOD, -1), red_k), (3, post(GOOD, 1), blk_k), (4, (BLOCK[0] + 110, BLOCK[1] + 50), last_k)):
        if on > 0.95: tx(c, ar_num(n_), pnt[0] + 60, pnt[1] - 70, 56, YEL, a, 1, maxw=80)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # two cars nose to nose; he brings the cables from the neighbour's car
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, lerp(1.7, 1.85, k), CX, 1240, t=t); dark(c); sky(c, t, 0.6); floor(c, FL)
        car_side(c, 250, FL, 0.42, t, 1, lights=0.0, hood=1.0)
        car_side(c, 830, FL, 0.42, t, -1, lights=1.0, hood=1.0)
        x = lerp(800, 610, k)
        man(c, x, t, facing=-1, s=1.25, walk=1.0 * (k < 1), hands=(at(x, -1, 30, -70, s=1.25), at(x, -1, 34, -66, s=1.25)))
        h = at(x, -1, 34, -66, s=1.25)
        for sg, colr in ((-1, RED), (1, CYAN)):
            p = skia.Path(); p.moveTo(h[0], h[1]); p.cubicTo(h[0] + sg * 40, h[1] + 90, h[0] + sg * 60, h[1] + 90, h[0] + sg * 70, h[1] + 10)
            stroke(c, p, colr, 8, 1.0, glow=0.8)
    elif i == 1:                                 # the last clamp goes on the battery post: spark
        k = smooth(seg(u, 0.05 * d, 0.55 * d)); sp = seg(u, 0.55 * d, 0.62 * d) * (1 - 0.6 * seg(u, 0.7 * d, d))
        cam(c, 1.0, CX, 1000, t=t, shake=5 * sp); dark(c)
        battery(c, CX, 1380, 2.0, t, dead=True)
        tgt = (CX + 180, 1380 - 280)
        cp = (lerp(tgt[0] + 260, tgt[0], k), lerp(tgt[1] - 260, tgt[1], k))
        cable(c, (W + 200, 700), cp, CYAN, 1.0, 1.0, sag=-100)
        forearm(c, (cp[0] + 420, cp[1] - 420), (cp[0] + 40, cp[1] - 90), 1.4)
        clamp_(c, *cp, CYAN, 1.0, s=1.6, open_=1 - k)
        spark(c, tgt[0], tgt[1], t, sp, r=160)
    elif i == 2:                                 # the battery bursts toward his face
        k = eout(seg(u, 0.05 * d, 0.5 * d)); r = smooth(seg(u, 0.05 * d, 0.5 * d))
        cam(c, 1.3, 560, 1150, t=t, shake=8 * (1 - seg(u, 0.2 * d, 0.7 * d))); dark(c); floor(c, FL)
        bt = (700, 1180)
        stroke(c, line((520, 1280), (W + 100, 1280)), WHITE, 6, 1.0)
        battery(c, *bt, 0.8, t, dead=True, crack=k)
        glow_blob(c, bt[0], bt[1] - 120, 300 * k, ORANGE, 0.6 * (1 - seg(u, 0.4 * d, d)))
        for j in range(18):
            q = _R[j]; an = math.radians(-170 + 110 * q[0]); v = 520 * (0.4 + q[1]) * k
            c.drawCircle(bt[0] + v * math.cos(an), bt[1] - 110 + v * math.sin(an) + 300 * k * k, 8, skia.Paint(AntiAlias=True, Color=col(ACID, 1 - seg(u, 0.6 * d, d))))
        x = lerp(470, 360, r)
        man(c, x, t, facing=1, lean=lerp(30, -14, r), fear=1.0, hands=(at(x, 1, 60, -230, lean=-14), at(x, 1, 76, -196, lean=-14)))
    elif i == 3:                                 # charging battery bubbles hydrogen out of its vents
        cam(c, 1.0, CX, 960, t=t); dark(c)
        bx, by = CX, 1400
        b = skia.Path(); b.addRoundRect(skia.Rect.MakeLTRB(bx - 380, by - 380, bx + 380, by + 200), 20, 20); fill(c, b, (18, 20, 26)); stroke(c, b, WHITE, 7, 1.0)
        lq = skia.Path(); lq.addRect(skia.Rect.MakeLTRB(bx - 370, by - 280, bx + 370, by + 190)); fill(c, lq, ACID, 0.12)
        for j in range(6):
            px = bx - 300 + j * 120; stroke(c, line((px, by - 260), (px, by + 170)), (RED if j % 2 else DIM), 10, 1.0, glow=0.4)
        bubbles(c, bx - 120, by + 120, t, n=12, rise=380, spread=300, sp=1.4)
        for j in range(3): stroke(c, circle(bx - 240 + j * 240, by - 380, 26), WHITE, 5, 1.0)
        for j in range(8):
            ph = (t * 0.35 + j / 8) % 1.0
            h2(c, bx - 240 + 240 * (j % 3) + 70 * math.sin(j + t), lerp(by - 420, 520, ph), 1.6, math.sin(ph * math.pi))
        arrow(c, W - 140, 1300, W - 140, 1150, GREEN, 8, 1.0); text(c, "شحن", W - 140, 1360, 46, GREEN, 1.0, maxw=200)
    elif i == 4:                                 # the smallest spark lights it
        cam(c, 1.0, CX, 960, t=t); dark(c)
        fl = seg(u, 0.5 * d, 0.6 * d) * (1 - seg(u, 0.7 * d, d))
        for j in range(12):
            q = _R[j + 20]; h2(c, CX - 330 + 660 * q[0] + 20 * math.sin(t + j), 820 + 600 * q[1], 1.5, 1 - seg(u, 0.5 * d, 0.6 * d))
        spark(c, CX, 1150, t, seg(u, 0.2 * d, 0.3 * d) * (1 - seg(u, 0.6 * d, 0.65 * d)), r=50)
        if fl > 0:
            glow_blob(c, CX, 1100, 700 * fl, ORANGE, 0.7 * fl); glow_blob(c, CX, 1100, 380 * fl, YEL, 0.8 * fl)
    elif i == 5:                                 # the last clamp always closes the circuit: that's where the spark is
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        battery(c, 300, 1250, 0.9, t, dead=True); battery(c, 780, 1250, 0.9, t)
        cable(c, (300 - 81, 1250 - 126), (780 - 81, 1250 - 126), RED, 1.0, 1.0, sag=200)
        k = smooth(seg(u, 0.1 * d, 0.55 * d))
        cable(c, (780 + 81, 1250 - 126), (lerp(560, 300 + 81, k), lerp(900, 1250 - 126, k)), CYAN, 1.0, 1.0, sag=200)
        sp = seg(u, 0.55 * d, 0.6 * d) * (1 - 0.5 * seg(u, 0.7 * d, d))
        spark(c, 300 + 81, 1124, t, sp, r=110)
        if sp > 0:
            loop = skia.Path(); loop.addRoundRect(skia.Rect.MakeLTRB(220, 980, 860, 1320), 60, 60)
            stroke(c, loop, YEL, 6, sp, glow=1.2, dash=(30, 26), phase=-t * 300)
        tx(c, "آخر طرف", 300 + 81, 880, 60, YEL, seg(u, 0.6 * d, 0.75 * d), 1, maxw=400)
    elif i in (6, 7, 8, 9):                      # the right order, step by step
        cam(c, 1.0, CX, 1000, t=t); dark(c)
        if i == 9:
            diagram(c, t, 4, u, d)
        else:
            diagram(c, t, i - 5, u, d)
        if i == 8: check(c, BLOCK[0] + 330, BLOCK[1] - 40, 70, seg(u, 0.8 * d, d))
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("البطارية فاضية… وكابلات من جارك", -1.0, px=80)
    elif i == 1: C("آخر طرف… وشرارة", 0.0, color=YEL, px=100)
    elif i == 2: C("ممكن تفجر البطارية في وشك", 0.0, color=RED, px=84)
    elif i == 3: C("غاز الهيدروجين", 0.0, color=H2C, px=110)
    elif i == 4: C("بيولع من أصغر شرارة", 0.0, color=ORANGE, px=96)
    elif i == 5: C("آخر طرف = الشرارة", 0.0, color=YEL, px=100)
    elif i == 6: step(c, u, 1); C("الأحمر على الموجب", 0.3, color=RED, px=96)
    elif i == 7: step(c, u, 2); C("الأسود على السالب… السليمة", 0.3, color=CYAN, px=80)
    elif i == 8: step(c, u, 3); C("آخر طرف على حديد الموتور", 0.3, color=GREEN, px=84)
    elif i == 9: C("فك بالعكس… ووشك بعيد", 0.3, color=WHITE, px=92)


def cfg():
    return cfg_default("dark", sfx=[(when(1, 0.55), "crackle", 0.16), (when(1, 0.55), "click", 0.12), (when(2, 0.05), "boom", 0.16),
                                     (when(4, 0.25), "crackle", 0.08), (when(4, 0.5), "boom", 0.12), (when(5, 0.55), "crackle", 0.12),
                                     (when(6, 0.75), "click", 0.1), (when(7, 0.75), "click", 0.1), (when(8, 0.75), "click", 0.1)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s14", cfg=cfg)
