# -*- coding: utf-8 -*-
"""Physics of Danger daily short J91: a train cannot stop in time. Thousands of tonnes at speed, steel wheels on
steel rails (very little friction), so the stopping distance is more than a kilometre; a train also looks farther
and slower than it is. Cross only at the level crossing, wait while the lights flash, never walk on the tracks.
    python fisabil/cine/shorts/s91_train_stop.py sheet - OUT.png [a b] | render VO_DIR OUT.mp4
"""
import math, os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from apr_kit import *                                      # noqa: F401,F403

SCRIPT = os.path.join(HERE, "films", "shorts", "S91_train_stop.md")
PRE = "FS-P091"; SECTION = {3, 6, 10}
TS = 1.45                                                  # train scale next to an adult


def night(c, t, a=1.0):
    dark(c); sky(c, t, 0.7 * a)
    stroke(c, line((-400, FL - 260), (1500, FL - 300)), DIM, 3, 0.25 * a, glow=0)      # far hills
    floor(c, FL + 40, a)


def shot(c, i, u, d, t):
    C = lambda s, *a, **k: caption(c, u, d, s, *a, **k)
    c.save()
    if i == 0:                                   # the driver saw you on the rails... and hit the brakes
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); night(c, t); rails(c, FL, run=t * 0.0)
        train(c, lerp(-180, 330, k), FL, TS, t, sparks=seg(u, 0.6 * d, 0.85 * d))
        man(c, 840, t, facing=-1, fear=seg(u, 0.2 * d, 0.6 * d), gaze=-0.8)
        glow_blob(c, 840, FL - 300, 160, YEL, 0.25 * seg(u, 0.1 * d, 0.4 * d))
    elif i == 1:                                 # but the train kept going... and reached you
        k = smooth(seg(u, 0.0, 0.8 * d))
        cam(c, 1.0, CX, 1150, t=t, shake=8 * seg(u, 0.7 * d, 0.85 * d)); night(c, t); rails(c, FL)
        man(c, 840, t, facing=-1, fear=1.0, gaze=-0.8, hands=(at(840, -1, 40, -120), at(840, -1, 50, -100)))
        train(c, lerp(330, 760, k), FL, TS, t, sparks=1.0)
        hit = seg(u, 0.78 * d, 0.86 * d) * (1 - seg(u, 0.9 * d, d))
        if hit > 0: c.drawPaint(skia.Paint(Color=col(RED, 0.35 * hit)))
    elif i == 2:                                 # the train needs more than a whole kilometre to stop
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); night(c, t); rails(c, FL, sleepers=False)
        x0, x1 = 150, 980
        stroke(c, line((x0, FL - 330), (x0, FL - 20)), YEL, 6, 1.0, glow=0.8)
        label(c, "فرامل", x0, FL - 380, 58, YEL)
        stroke(c, line((x0, FL - 260), (lerp(x0, x1, k), FL - 260)), RED, 7, 1.0, glow=0.8, dash=(22, 14))
        if k > 0.05: arrow(c, lerp(x0, x1, k) - 10, FL - 260, lerp(x0, x1, k) + 30, FL - 260, RED, 7, 1.0)
        label(c, "أكتر من كيلو", (x0 + x1) / 2, FL - 560, 76, RED, seg(u, 0.4 * d, 0.6 * d))
        train(c, lerp(x0 + 90, x1, k), FL, 0.5, t, sparks=1.0 - seg(k, 0.9, 1.0), cars=6)
    elif i == 3:                                 # thousands of tonnes, at high speed
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); night(c, t); rails(c, FL, run=t * 3)
        speed_lines(c, FL - 600, FL - 60, t, 1.0, 12)
        train(c, 980, FL, TS, t)
        for j, x in enumerate((250, 520, 790)):
            a_ = seg(u, (0.15 + 0.15 * j) * d, (0.3 + 0.15 * j) * d)
            arrow(c, x, FL - 720, x, FL - 560, ORANGE, 12, a_, head=34)
        label(c, "آلاف الأطنان", CX, FL - 790, 96, ORANGE, seg(u, 0.1 * d, 0.3 * d))
    elif i == 4:                                 # steel wheel on a steel rail: very little friction
        cam(c, 1.0, CX, 1100, t=t); dark(c)
        wy = 1420; r = 300; cx_ = 540 + 40 * math.sin(t * 0.7)
        p = skia.Path(); p.addRect(skia.Rect.MakeLTRB(-300, wy, 1400, wy + 120)); fill(c, p, (40, 44, 56), 1.0); stroke(c, p, (170, 180, 200), 8, 1.0, glow=0.5)
        fill(c, circle(cx_, wy - r, r), (36, 40, 52), 1.0); stroke(c, circle(cx_, wy - r, r), WHITE, 10, 1.0, glow=0.6)
        stroke(c, circle(cx_, wy - r, r * 0.25), DIM, 6, 1.0, glow=0)
        for j in range(6):
            an = t * 3 + j * math.pi / 3
            stroke(c, line((cx_ + 0.25 * r * math.cos(an), wy - r + 0.25 * r * math.sin(an)), (cx_ + 0.85 * r * math.cos(an), wy - r + 0.85 * r * math.sin(an))), DIM, 6, 1.0, glow=0)
        glow_blob(c, cx_, wy, 90, ORANGE, 0.6 + 0.2 * math.sin(t * 20))
        for j in range(14):
            q = (t * 2.5 + j / 14) % 1.0
            stroke(c, line((cx_ - 10, wy - 4), (cx_ - 40 - 300 * q, wy - 4 - 140 * q * (0.4 + 0.6 * ((j * 7) % 5) / 5))), ORANGE, 3, 1 - q, glow=1.0)
        label(c, "حديد", cx_ + r + 110, wy - r - 120, 64, WHITE, seg(u, 0.1 * d, 0.3 * d))
        label(c, "حديد", 900, wy + 70, 58, (170, 180, 200), seg(u, 0.25 * d, 0.45 * d))
        bar(c, 290, 650, 500, 46, 0.12 * smooth(seg(u, 0.45 * d, 0.7 * d)), RED,
            seg(u, 0.4 * d, 0.55 * d), label="الاحتكاك", px=58, lc=WHITE)
    elif i == 5:                                 # and the train looks farther and slower than it really is
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6)
        vx, vy = CX, 1000
        floor(c, vy, 1.0)
        for s_ in (-1, 1):
            stroke(c, line((CX + s_ * 40, vy), (CX + s_ * 460, H + 200)), (170, 180, 200), 8, 1.0, glow=0.5)
        for j in range(1, 14):
            y = vy + 6 * j * j
            w_ = (y - vy) / (H + 200 - vy) * 520 + 50
            stroke(c, line((CX - w_, y), (CX + w_, y)), (60, 50, 40), 5, 0.8, glow=0)
        def front(sz, a_, color, dash=None):
            y = vy + sz * 0.3; w_ = sz
            p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(CX - w_, y - 1.6 * w_, CX + w_, y), 0.2 * w_, 0.2 * w_)
            if dash is None: fill(c, p, (26, 30, 44), a_)
            stroke(c, p, color, 6, a_, glow=0.7, dash=dash)
            if dash is None: glow_blob(c, CX, y - 0.5 * w_, 1.2 * w_, YEL, 0.5 * a_); fill(c, circle(CX, y - 0.5 * w_, 0.14 * w_), WHITE, a_)
        g = 70 + 25 * seg(u, 0.0, d)
        real = 70 + 230 * smooth(seg(u, 0.25 * d, 0.85 * d))
        front(real, seg(u, 0.25 * d, 0.45 * d), RED, dash=(18, 12))
        front(g, 1.0, WHITE)
        label(c, "الحقيقة", CX, vy + real * 0.3 - 1.6 * real + 70, 58, RED, seg(u, 0.5 * d, 0.7 * d))
    elif i == 6:                                 # one: cross only at the level crossing
        k = smooth(seg(u, 0.1 * d, 0.9 * d))
        cam(c, 1.0, CX, 1150, t=t); night(c, t)
        rp = skia.Path(); rp.addRect(skia.Rect.MakeLTRB(-300, FL + 40, 1400, FL + 160)); fill(c, rp, (30, 30, 36), 1.0)
        rails(c, FL)
        crossbuck(c, 220, FL)
        label(c, "المزلقان", 220, FL - 720, 62, WHITE, seg(u, 0.1 * d, 0.3 * d))
        man(c, lerp(380, 960, k), t, walk=1.0 if 0 < k < 1 else 0.0, facing=1)
        check(c, 860, 1040, 45, seg(u, 0.75 * d, 0.9 * d))
    elif i == 7:                                 # two: if the light flashes or the bell rings, wait
        cam(c, 1.0, CX, 1150, t=t); night(c, t); rails(c, FL)
        stroke(c, line((300, FL), (300, FL - 700)), WHITE, 9, 1.0, glow=0.4)
        lamps(c, 300, FL - 640, t, 1.0, 1.0)
        bell(c, 300, FL - 820, t, 1.0, seg(u, 0.1 * d, 0.3 * d))
        bk = smooth(seg(u, 0.05 * d, 0.35 * d))
        ang = lerp(-80, 0, bk)
        c.save(); c.translate(330, FL - 300); c.rotate(ang)
        bp = skia.Path(); bp.addRect(skia.Rect.MakeLTRB(0, -16, 560, 16)); fill(c, bp, WHITE, 1.0)
        for j in range(4):
            rq = skia.Path(); rq.addRect(skia.Rect.MakeLTRB(40 + 130 * j, -16, 100 + 130 * j, 16)); fill(c, rq, RED, 1.0)
        c.restore()
        man(c, 960, t, facing=-1, gaze=-0.6)
        check(c, 960, 860, 45, seg(u, 0.6 * d, 0.8 * d))
    elif i == 8:                                 # three: never walk on the rails, and not with headphones
        k = seg(u, 0.0, d)
        cam(c, 1.0, CX, 1150, t=t); night(c, t); rails(c, FL, run=t * 0.4)
        x = lerp(820, 680, k)
        man(c, x, t, walk=1.0, facing=-1, gaze=-0.3, head_tilt=-8)
        headphones(c, hip(x), PS, -1, 1.0)
        for j in range(3):
            q = (t * 1.5 + j / 3) % 1.0
            text(c, "♪", x + 120 + 60 * q, FL - 560 - 140 * q, 60, CYAN, 1 - q, maxw=80)
        glow_blob(c, 0, FL - 200, 300, YEL, 0.45 * seg(u, 0.3 * d, 0.8 * d))
        xmark(c, 300, 1000, 55, seg(u, 0.6 * d, 0.8 * d), 1.0, w=12)
    elif i == 9:                                 # the train will never turn for you
        cam(c, 1.0, CX, 1150, t=t); dark(c); sky(c, t, 0.6)
        vy = 1000; floor(c, vy, 1.0)
        for s_ in (-1, 1): stroke(c, line((CX + s_ * 40, vy), (CX + s_ * 460, H + 200)), (170, 180, 200), 8, 1.0, glow=0.5)
        sz = 80 + 120 * smooth(seg(u, 0.0, d))
        y = vy + sz * 0.3
        p = skia.Path(); p.addRoundRect(skia.Rect.MakeLTRB(CX - sz, y - 1.6 * sz, CX + sz, y), 0.2 * sz, 0.2 * sz)
        fill(c, p, (26, 30, 44), 1.0); stroke(c, p, WHITE, 6, 1.0, glow=0.7)
        glow_blob(c, CX, y - 0.5 * sz, 1.3 * sz, YEL, 0.55); fill(c, circle(CX, y - 0.5 * sz, 0.14 * sz), WHITE, 1.0)
        a_ = seg(u, 0.25 * d, 0.45 * d)
        cv = skia.Path(); cv.moveTo(CX, 1500); cv.quadTo(CX + 20, 1250, CX + 330, 1180)
        stroke(c, cv, YEL, 7, a_, glow=0.7, dash=(20, 14))
        arrow(c, CX + 300, 1188, CX + 340, 1178, YEL, 7, a_)
        xmark(c, CX + 260, 1260, 60, seg(u, 0.5 * d, 0.7 * d), 1.0, w=14)
    else:
        outro(c, u, d, i, t, teaser="بكره: خطر جديد")
    c.restore()

    if i == 0: C("السواق شافك… وداس فرامل", -1.0, px=92)
    elif i == 1: C("بس القطر كمل… ووصل لعندك", 0.0, color=RED, px=88)
    elif i == 2: C("أكتر من كيلو عشان يقف", 0.0, color=RED, px=96)
    elif i == 3: C("وماشي بسرعة كبيرة", 0.0, color=ORANGE, px=96)
    elif i == 4: C("الاحتكاك قليل أوي", 0.0, color=YEL, px=100)
    elif i == 5: C("بيبان أبعد وأبطأ من الحقيقة", 0.0, color=YEL, px=84)
    elif i == 6: step(c, u, 1); C("اعدي من المزلقان بس", 0.3, color=GREEN, px=92)
    elif i == 7: step(c, u, 2); C("لو النور بيرعش… استنى", 0.3, color=GREEN, px=92)
    elif i == 8: step(c, u, 3); C("عمرك ما تمشي على القضبان", 0.3, color=GREEN, px=84)
    elif i == 9: C("القطر عمره ما هيلف عشانك", 0.0, color=RED, px=88)


def cfg():
    return cfg_default("drive", sfx=[(when(0, 0.65), "whoosh", 0.08), (when(1, 0.8), "drop", 0.10), (when(7, 0.2), "click", 0.10)])


if __name__ == "__main__":
    run(sys.argv, shot, SCRIPT, PRE, SECTION, tag="s91", cfg=cfg)
